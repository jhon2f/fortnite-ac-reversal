# ============================================================================
# G024_capture_procmon.ps1
#
# Captures a filtered ProcMon trace focused on EasyAntiCheat_EOS artifacts
# so the companion analyzer can quantify EAC's internal scan cadence:
# how often it polls, scans memory, reads registry, fires file ops, etc.
#
#  INPUT   : -DurationSeconds (default 1800, i.e. 30 min)
#            -OutputDir       (default <script_dir>\captures\<timestamp>)
#            -NoFilter        (bypass .pmc; capture everything, filter in post)
#            -ProcMonPath     (override procmon.exe discovery)
#            -SkipAnalyze     (don't auto-run the analyzer after capture)
#
#  OUTPUT  : captures\<ts>\G024_eac.pml   (ProcMon binary log)
#            captures\<ts>\G024_eac.csv   (CSV export of the .pml)
#            captures\<ts>\G024_manifest.json
#            captures\<ts>\G024_result_* (produced by analyzer step)
#
#  RISK    : procmon loads a kernel driver (PROCMON24.SYS) under
#            HKLM\SYSTEM\CurrentControlSet\Services\PROCMON24. On exit procmon
#            unloads and unregisters the driver. /Terminate is idempotent.
#            No persistent system change beyond that.
#
#  PREREQS : run elevated (RunAsAdministrator).
#            Python 3 on PATH with procmon-parser + optional pandas/numpy for
#            the analyzer (analyzer stdlib-only path works without them).
#            Procmon.exe discoverable (winget install Microsoft.Sysinternals.ProcessMonitor
#            is the easy path; this script will download it if missing).
# ============================================================================

[CmdletBinding()]
param(
    [int]$DurationSeconds = 1800,
    [string]$OutputDir   = "",
    [string]$ProcMonPath = "",
    [switch]$NoFilter,
    [switch]$SkipAnalyze,
    [switch]$Help
)

$ErrorActionPreference = "Stop"

if ($Help) {
    Get-Help $PSCommandPath -Full
    exit 0
}

# ----- 1. constants ---------------------------------------------------------

$HERE        = Split-Path -Parent $MyInvocation.MyCommand.Path
$PMC_PATH    = Join-Path $HERE "G024_eac_filters.pmc"
$PMC_BUILDER = Join-Path $HERE "G024_build_pmc.py"
$ANALYZER    = Join-Path $HERE "G024_analyze_timing.py"
$DL_URL      = "https://download.sysinternals.com/files/ProcessMonitor.zip"

# ----- 2. elevation guard ---------------------------------------------------

$principal = New-Object System.Security.Principal.WindowsPrincipal(
    [System.Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $principal.IsInRole(
        [System.Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Host "[G024] ERROR: this script must run elevated." -ForegroundColor Red
    Write-Host "       Right-click PowerShell -> Run as Administrator, then re-run."
    exit 1
}

# ----- 3. python guard ------------------------------------------------------

$py = (Get-Command -Name "python" -ErrorAction SilentlyContinue)
if (-not $py) {
    Write-Host "[G024] ERROR: python not on PATH." -ForegroundColor Red
    exit 1
}

# ----- 4. locate procmon ----------------------------------------------------

function Find-ProcMon {
    param([string]$Override)
    if ($Override -and (Test-Path $Override)) { return (Resolve-Path $Override).Path }

    $candidates = @(
        "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Microsoft.Sysinternals.ProcessMonitor_Microsoft.Winget.Source_8wekyb3d8bbwe\Procmon64.exe",
        "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Microsoft.Sysinternals.ProcessMonitor_Microsoft.Winget.Source_8wekyb3d8bbwe\Procmon.exe",
        "C:\Program Files\Sysinternals\Procmon64.exe",
        "C:\Program Files\Sysinternals\Procmon.exe",
        "C:\Tools\ProcessMonitor\Procmon64.exe",
        "C:\Tools\ProcessMonitor\Procmon.exe",
        (Join-Path $HERE "tools\ProcessMonitor\Procmon64.exe"),
        (Join-Path $HERE "tools\ProcessMonitor\Procmon.exe")
    )
    foreach ($c in $candidates) { if (Test-Path $c) { return $c } }

    $w = Get-Command -Name "Procmon64.exe" -ErrorAction SilentlyContinue
    if ($w) { return $w.Source }
    $w = Get-Command -Name "Procmon.exe" -ErrorAction SilentlyContinue
    if ($w) { return $w.Source }

    return $null
}

function Download-ProcMon {
    $dest = Join-Path $HERE "tools\ProcessMonitor"
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    $zip  = Join-Path $dest "ProcessMonitor.zip"

    Write-Host "[G024] Procmon.exe not found. Downloading from Sysinternals..."
    # Sysinternals rev their binary frequently so pinning a sha256 goes stale.
    # Trust path: HTTPS + Microsoft Authenticode signature on the extracted exe.
    Invoke-WebRequest -Uri $DL_URL -OutFile $zip -UseBasicParsing

    Expand-Archive -Path $zip -DestinationPath $dest -Force
    Remove-Item $zip -ErrorAction SilentlyContinue

    $exe = Join-Path $dest "Procmon64.exe"
    if (-not (Test-Path $exe)) { $exe = Join-Path $dest "Procmon.exe" }
    if (-not (Test-Path $exe)) { throw "download finished but Procmon*.exe not in zip" }

    $sig = Get-AuthenticodeSignature -FilePath $exe
    if ($sig.Status -ne "Valid") {
        throw "ProcMon binary signature invalid (Status=$($sig.Status)). Refusing to run."
    }
    if ($sig.SignerCertificate.Subject -notmatch "Microsoft") {
        throw "ProcMon binary not signed by Microsoft (signer=$($sig.SignerCertificate.Subject)). Refusing."
    }
    Write-Host "[G024]   signature OK, signer=$($sig.SignerCertificate.Subject)"
    return $exe
}

$procmon = Find-ProcMon -Override $ProcMonPath
if (-not $procmon) { $procmon = Download-ProcMon }
Write-Host "[G024] procmon : $procmon"

# ----- 5. build / refresh the .pmc ------------------------------------------

if (-not $NoFilter) {
    if (-not (Test-Path $PMC_PATH)) {
        Write-Host "[G024] building filter config..."
        & python $PMC_BUILDER
        if ($LASTEXITCODE -ne 0) { throw "G024_build_pmc.py failed (exit $LASTEXITCODE)" }
    }
    Write-Host "[G024] filter  : $PMC_PATH"
} else {
    Write-Host "[G024] filter  : (none, -NoFilter)"
}

# ----- 6. output layout -----------------------------------------------------

$ts = Get-Date -Format "yyyyMMdd_HHmmss"
if (-not $OutputDir) { $OutputDir = Join-Path $HERE "captures\$ts" }
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
$pml = Join-Path $OutputDir "G024_eac.pml"
$csv = Join-Path $OutputDir "G024_eac.csv"
Write-Host "[G024] output  : $OutputDir"

# ----- 7. terminate any stale procmon ---------------------------------------

Write-Host "[G024] terminating any stale ProcMon instance..."
try { & $procmon /AcceptEula /Terminate 2>$null | Out-Null } catch {}
Start-Sleep -Seconds 2

# ----- 8. launch capture ----------------------------------------------------

$startArgs = @(
    '/AcceptEula',
    '/Quiet',
    '/Minimized',
    '/BackingFile', $pml,
    '/Runtime',    "$DurationSeconds"
)
if (-not $NoFilter) {
    $startArgs = @('/LoadConfig', $PMC_PATH) + $startArgs
}

Write-Host "[G024] start-capture  (duration = $DurationSeconds s)..."
$t0 = Get-Date
$proc = Start-Process -FilePath $procmon -ArgumentList $startArgs -PassThru

Write-Host ""
Write-Host "  ProcMon is capturing. Expected workflow for the maintainer:" -ForegroundColor Cyan
Write-Host "    1. Leave game idle at the Fortnite main-menu / lobby for the whole window."
Write-Host "    2. If measuring in-match cadence, drop into a match and stay AFK."
Write-Host "    3. Do NOT touch the capture; /Runtime stops procmon automatically."
Write-Host ""
Write-Host "  Capturing until $((Get-Date).AddSeconds($DurationSeconds).ToString('HH:mm:ss'))..."

# /Runtime exits on its own. Wait for the launched procmon to go away.
$proc.WaitForExit()
$t1 = Get-Date

Write-Host "[G024] capture stopped after $(($t1 - $t0).TotalSeconds.ToString('0.0')) s"

if (-not (Test-Path $pml)) {
    throw "procmon did not produce the backing file: $pml"
}

$pmlSize = (Get-Item $pml).Length
Write-Host "[G024] .pml size: $([math]::Round($pmlSize / 1MB, 1)) MB"

# ----- 9. convert to CSV ----------------------------------------------------

Write-Host "[G024] converting .pml -> .csv ..."
$convArgs = @(
    '/AcceptEula',
    '/Quiet',
    '/OpenLog',    $pml,
    '/SaveAs',     $csv,
    '/Minimized',
    '/Terminate'
)
$conv = Start-Process -FilePath $procmon -ArgumentList $convArgs -PassThru -Wait

if (-not (Test-Path $csv)) {
    throw "procmon CSV export failed: $csv"
}
$csvSize = (Get-Item $csv).Length
Write-Host "[G024] .csv size: $([math]::Round($csvSize / 1MB, 1)) MB"

# ----- 10. manifest ---------------------------------------------------------

$manifest = [ordered]@{
    gap             = "G024"
    captured_at     = $t0.ToString("o")
    stopped_at      = $t1.ToString("o")
    duration_s_req  = $DurationSeconds
    duration_s_real = [math]::Round(($t1 - $t0).TotalSeconds, 2)
    host            = $env:COMPUTERNAME
    os              = [System.Environment]::OSVersion.VersionString
    procmon_path    = $procmon
    filter_pmc      = if ($NoFilter) { $null } else { $PMC_PATH }
    output_pml      = $pml
    output_csv      = $csv
    pml_bytes       = $pmlSize
    csv_bytes       = $csvSize
}
$manifestPath = Join-Path $OutputDir "G024_manifest.json"
$manifest | ConvertTo-Json -Depth 4 | Set-Content -Path $manifestPath -Encoding UTF8
Write-Host "[G024] manifest: $manifestPath"

# ----- 11. analyze ----------------------------------------------------------

if ($SkipAnalyze) {
    Write-Host "[G024] skipping analyzer (-SkipAnalyze)"
} else {
    if (-not (Test-Path $ANALYZER)) {
        Write-Host "[G024] analyzer script not found at $ANALYZER - skipping." -ForegroundColor Yellow
    } else {
        Write-Host "[G024] running analyzer..."
        & python $ANALYZER --csv $csv --out $OutputDir
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[G024] analyzer exit $LASTEXITCODE" -ForegroundColor Yellow
        }
    }
}

Write-Host ""
Write-Host "[G024] DONE." -ForegroundColor Green
Write-Host "       Artifacts in: $OutputDir"
