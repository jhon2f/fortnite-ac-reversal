# ===============================================================================
# G002_capture_adll_live.ps1
# ------------------------------------------------------------------------------
# Fresh runtime minidump of the live-loaded EasyAntiCheat.packed.dll ("adll").
#
# Flow:
#   1. Verify admin (procdump + EAC-protected process need SeDebugPrivilege).
#   2. Ensure procdump64.exe is present in .\tools\ (download + Authenticode
#      verify against Microsoft Corporation if missing).
#   3. Wait for a game/host process (default: FortniteClient-Win64-Shipping.exe,
#      with EOSSDK-Win64-Shipping.exe and EasyAntiCheat_EOS.exe as fallbacks).
#   4. Confirm EasyAntiCheat.packed.dll is mapped into the PID (listmods via WMI).
#   5. procdump64.exe -accepteula -ma -r <PID> <out.dmp>   (reflected clone;
#      target thread suspension is a one-shot PssCaptureSnapshot -- no debugger
#      attach, no DebugActiveProcess).
#   6. Compute SHA256 of the .dmp, append to manifest.json.
#   7. Invoke Python extractor to carve the adll module region to a flat image
#      and compute its SHA256.
#   8. Run byte-diff vs the on-disk packed DLL; emit top-N differing bytes.
#
# Outputs land in:  C:\Users\user\Downloads\eac\dynamic_capture\
#   adll_live_YYYYMMDD_HHMMSS.dmp         (procdump output)
#   adll_live_YYYYMMDD_HHMMSS.image.bin   (carved module region, size_of_image)
#   adll_live_YYYYMMDD_HHMMSS.manifest.json
#   adll_live_YYYYMMDD_HHMMSS.diff.txt
#   capture.log                            (append-only session log)
#
# Prerequisites:
#   - Run from an elevated PowerShell (admin). Non-admin exits early.
#   - PowerShell 5.1+ (shipped with Windows 10/11).
#   - Python 3.11 (or the install at C:\Program Files\Python311\python.exe).
#     The Python side needs `pefile` and `minidump` packages. Both are installed
#     on Sam's box -- a preflight check confirms.
#   - Internet access ONLY if procdump64.exe is missing from .\tools\.
#   - The game (or EOSSDK) must be running when this script fires. It will poll
#     up to -TimeoutSec seconds.
#
# Nothing in this script phones home. All artifacts stay in dynamic_capture\.
# No irreversible operation -- the target is only *read*, never written.
# ===============================================================================

[CmdletBinding()]
param(
    [string[]] $ProcessNames = @(
        'FortniteClient-Win64-Shipping.exe',
        'EOSSDK-Win64-Shipping.exe',
        'EasyAntiCheat_EOS.exe'
    ),
    [string]   $ModuleName = 'EasyAntiCheat.packed.dll',
    [string]   $OnDiskReference = 'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
    [int]      $TimeoutSec = 600,
    [int]      $PollIntervalSec = 2,
    [switch]   $SkipDiff,
    [switch]   $DryRun
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

# -------------------------------- paths ---------------------------------------
$ScriptDir   = Split-Path -Parent $PSCommandPath
$OutDir      = $ScriptDir
$ToolsDir    = Join-Path $ScriptDir 'tools'
$LogPath     = Join-Path $OutDir 'capture.log'
$Stamp       = Get-Date -Format 'yyyyMMdd_HHmmss'
$DmpPath     = Join-Path $OutDir "adll_live_${Stamp}.dmp"
$BinPath     = Join-Path $OutDir "adll_live_${Stamp}.image.bin"
$ManifestPath= Join-Path $OutDir "adll_live_${Stamp}.manifest.json"
$DiffPath    = Join-Path $OutDir "adll_live_${Stamp}.diff.txt"
$ExtractPy   = Join-Path $ScriptDir 'G002_extract_adll_from_dump.py'
$DiffPy      = Join-Path $ScriptDir 'G002_diff_adll.py'

# ------------------------------ logging ---------------------------------------
function Write-Log {
    param([string]$Level, [string]$Msg)
    $ts = Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff'
    $line = "[$ts][$Level] $Msg"
    Add-Content -LiteralPath $LogPath -Value $line
    switch ($Level) {
        'ERR'  { Write-Host $line -ForegroundColor Red }
        'WARN' { Write-Host $line -ForegroundColor Yellow }
        'OK'   { Write-Host $line -ForegroundColor Green }
        default{ Write-Host $line }
    }
}

New-Item -ItemType Directory -Force -Path $ToolsDir | Out-Null
Write-Log 'INFO' "session start; output dir=$OutDir"
Write-Log 'INFO' "stamp=$Stamp dmp=$DmpPath"

# ------------------------------ admin check -----------------------------------
$id  = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$prn = New-Object System.Security.Principal.WindowsPrincipal($id)
if (-not $prn.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Log 'ERR' 'Not elevated. Re-run from an admin shell. Aborting.'
    exit 2
}
Write-Log 'OK' 'elevated session confirmed'

# ---------------------------- python preflight --------------------------------
$Python = 'C:\Program Files\Python311\python.exe'
if (-not (Test-Path -LiteralPath $Python)) {
    # fall back to PATH
    $cmd = Get-Command python -ErrorAction SilentlyContinue
    if ($null -eq $cmd) {
        Write-Log 'ERR' 'Python not found at C:\Program Files\Python311\python.exe or on PATH.'
        exit 3
    }
    $Python = $cmd.Source
}
Write-Log 'INFO' "python=$Python"

$preflight = & $Python -c "import pefile, minidump; print('ok')" 2>&1
if ($LASTEXITCODE -ne 0 -or $preflight -ne 'ok') {
    Write-Log 'ERR' "python preflight failed: $preflight"
    Write-Log 'ERR' 'Install with:  python -m pip install --user pefile minidump'
    exit 4
}
Write-Log 'OK' 'python preflight (pefile + minidump) passed'

# ---------------------------- procdump preflight ------------------------------
$Procdump = Join-Path $ToolsDir 'procdump64.exe'
$ProcdumpZip = Join-Path $ToolsDir 'Procdump.zip'
# Sysinternals Procdump v11.0 and later ship procdump64.exe signed by
# "Microsoft Corporation". We verify Authenticode, not a zip hash, because
# Sysinternals re-signs on every release and a fixed sha256 goes stale.
$ProcdumpUrl = 'https://download.sysinternals.com/files/Procdump.zip'

function Test-MicrosoftAuthenticode {
    param([string]$Path)
    $sig = Get-AuthenticodeSignature -FilePath $Path
    if ($sig.Status -ne 'Valid') { return $false }
    $subject = $sig.SignerCertificate.Subject
    return ($subject -match 'O=Microsoft Corporation' -or $subject -match 'CN=Microsoft Corporation')
}

if (-not (Test-Path -LiteralPath $Procdump)) {
    Write-Log 'INFO' "procdump64.exe not found; downloading $ProcdumpUrl"
    try {
        # TLS1.2 for older Server builds; harmless on Win11.
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        Invoke-WebRequest -Uri $ProcdumpUrl -OutFile $ProcdumpZip -UseBasicParsing
        Expand-Archive -LiteralPath $ProcdumpZip -DestinationPath $ToolsDir -Force
        Remove-Item -LiteralPath $ProcdumpZip -Force
    } catch {
        Write-Log 'ERR' "procdump download failed: $($_.Exception.Message)"
        Write-Log 'ERR' "manual fetch: open $ProcdumpUrl in a browser, unzip into $ToolsDir"
        exit 5
    }
}

if (-not (Test-Path -LiteralPath $Procdump)) {
    Write-Log 'ERR' "procdump64.exe still missing in $ToolsDir after fetch"
    exit 5
}

if (-not (Test-MicrosoftAuthenticode -Path $Procdump)) {
    Write-Log 'ERR' "procdump64.exe Authenticode check did NOT resolve to Microsoft Corporation. Aborting."
    exit 6
}
$pdHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $Procdump).Hash
Write-Log 'OK' "procdump64.exe signed by Microsoft; sha256=$pdHash"

# ---------------------------- wait for target ---------------------------------
function Find-TargetPid {
    param([string[]]$Names)
    foreach ($n in $Names) {
        $p = Get-Process -Name ($n -replace '\.exe$','') -ErrorAction SilentlyContinue
        if ($p) { return @($p[0].Id, $n) }
    }
    return $null
}

Write-Log 'INFO' "waiting for one of: $($ProcessNames -join ', ')  (timeout=${TimeoutSec}s)"
$deadline = (Get-Date).AddSeconds($TimeoutSec)
$target = $null
while ((Get-Date) -lt $deadline) {
    $target = Find-TargetPid -Names $ProcessNames
    if ($target) { break }
    Start-Sleep -Seconds $PollIntervalSec
}
if (-not $target) {
    Write-Log 'ERR' "no target process appeared within ${TimeoutSec}s"
    exit 7
}
$TargetPid  = [int]$target[0]
$TargetName = [string]$target[1]
Write-Log 'OK' "target detected: $TargetName pid=$TargetPid"

# ---------------------------- confirm adll mapped -----------------------------
$proc = Get-Process -Id $TargetPid
$modules = $null
try {
    $modules = $proc.Modules
} catch {
    Write-Log 'WARN' "Get-Process.Modules failed (expected under EAC kernel): $($_.Exception.Message)"
}
$mapped = $false
if ($modules) {
    foreach ($m in $modules) {
        if ($m.ModuleName -ieq $ModuleName) { $mapped = $true; break }
    }
}
if (-not $mapped) {
    # Fallback via WMI -- sometimes readable when Process.Modules is blocked.
    try {
        $cim = Get-CimInstance Win32_Process -Filter "ProcessId=$TargetPid" -ErrorAction Stop
        if ($cim.ExecutablePath) {
            Write-Log 'INFO' "process path (WMI): $($cim.ExecutablePath)"
        }
    } catch {}
    Write-Log 'WARN' "$ModuleName not confirmed mapped yet via Process.Modules; proceeding -- procdump -ma will capture whatever is mapped. Verify post-capture."
} else {
    Write-Log 'OK' "$ModuleName confirmed mapped in pid $TargetPid"
}

if ($DryRun) {
    Write-Log 'INFO' 'DryRun set -- skipping procdump invocation'
    exit 0
}

# ---------------------------- procdump -ma -r ---------------------------------
# -accepteula: silently accept EULA (first run).
# -ma:         full memory dump (we need the whole module region).
# -r:          reflect -- PssCaptureSnapshot clone, no DebugActiveProcess.
# Positional PID then output path. Output path's directory must exist.
$pdArgs = @('-accepteula','-ma','-r', $TargetPid.ToString(), $DmpPath)
Write-Log 'INFO' "exec: `"$Procdump`" $($pdArgs -join ' ')"
$pdStart = Get-Date
$pd = Start-Process -FilePath $Procdump -ArgumentList $pdArgs -NoNewWindow -Wait -PassThru -RedirectStandardOutput (Join-Path $OutDir "procdump_${Stamp}.stdout.log") -RedirectStandardError (Join-Path $OutDir "procdump_${Stamp}.stderr.log")
$pdDur = (Get-Date) - $pdStart
Write-Log 'INFO' "procdump exit=$($pd.ExitCode) duration=$([int]$pdDur.TotalMilliseconds)ms"
if ($pd.ExitCode -ne 0) {
    Write-Log 'ERR' "procdump failed; see procdump_${Stamp}.stderr.log"
    exit 8
}
if (-not (Test-Path -LiteralPath $DmpPath)) {
    Write-Log 'ERR' "procdump reports success but $DmpPath is missing"
    exit 9
}
$dmpInfo = Get-Item -LiteralPath $DmpPath
$dmpHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $DmpPath).Hash
Write-Log 'OK' "dump written size=$($dmpInfo.Length) sha256=$dmpHash"

# ---------------------------- extract module region ---------------------------
Write-Log 'INFO' "extract: $Python $ExtractPy --dump $DmpPath --module $ModuleName --out $BinPath --manifest $ManifestPath"
& $Python $ExtractPy `
    --dump $DmpPath `
    --module $ModuleName `
    --out   $BinPath `
    --manifest $ManifestPath `
    --dmp-sha256 $dmpHash `
    --procdump-sha256 $pdHash `
    --target-pid $TargetPid `
    --target-name $TargetName `
    --capture-stamp $Stamp
if ($LASTEXITCODE -ne 0) {
    Write-Log 'ERR' "extractor failed with exit $LASTEXITCODE"
    exit 10
}
Write-Log 'OK' "module region carved to $BinPath"

# ---------------------------- diff vs on-disk ---------------------------------
if ($SkipDiff) {
    Write-Log 'INFO' 'SkipDiff set -- not running diff'
} else {
    if (-not (Test-Path -LiteralPath $OnDiskReference)) {
        Write-Log 'WARN' "on-disk reference not found: $OnDiskReference -- diff skipped"
    } else {
        Write-Log 'INFO' "diff: $Python $DiffPy --disk `"$OnDiskReference`" --live $BinPath --out $DiffPath"
        & $Python $DiffPy `
            --disk  $OnDiskReference `
            --live  $BinPath `
            --out   $DiffPath `
            --max-report 256
        if ($LASTEXITCODE -ne 0) {
            Write-Log 'WARN' "diff exit=$LASTEXITCODE (non-fatal)"
        } else {
            Write-Log 'OK'  "diff report written: $DiffPath"
        }
    }
}

Write-Log 'OK' 'session complete'
Write-Host ''
Write-Host "=== artifacts ===" -ForegroundColor Cyan
Write-Host "dump      : $DmpPath"
Write-Host "image.bin : $BinPath"
Write-Host "manifest  : $ManifestPath"
Write-Host "diff      : $DiffPath"
Write-Host "log       : $LogPath"
exit 0
