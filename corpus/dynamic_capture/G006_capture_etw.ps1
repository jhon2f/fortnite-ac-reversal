<#
.SYNOPSIS
    G006 - ETW capture harness that identifies the PE module parsed by
    IOCTL 0x22E047 (section-header walker at EasyAntiCheat_EOS+0xCC729).

.DESCRIPTION
    Starts two ETW sessions via logman:
        * EAC_G006_File  -> Microsoft-Windows-Kernel-File  (keyword 0x3FF)
        * EAC_G006_Proc  -> Microsoft-Windows-Kernel-Process (keyword 0x50)
    Snapshots the rotating eac_usermode_*.dll stub set and a baseline
    process/driver list, prompts the operator to launch the game, waits
    DurationSeconds, stops both sessions, converts both ETLs to XML with
    tracerpt, then invokes G006_postprocess.py to rank candidate modules.

.PARAMETER DurationSeconds
    Capture window after the operator presses Enter. Default 180 s.

.PARAMETER OutputDir
    Destination directory for this run. Default:
        <script-dir>\captures\run_<yyyyMMdd_HHmmss>

.PARAMETER SkipPostProcess
    Only capture; do not run G006_postprocess.py at the end.

.EXAMPLE
    # Elevated PowerShell:
    .\G006_capture_etw.ps1
.EXAMPLE
    .\G006_capture_etw.ps1 -DurationSeconds 300
#>

[CmdletBinding()]
param(
    [int]$DurationSeconds = 180,
    [string]$OutputDir = $null,
    [switch]$SkipPostProcess
)

$ErrorActionPreference = 'Stop'

# ---- Admin gate (ETW kernel providers require elevation) ----
$id   = [Security.Principal.WindowsIdentity]::GetCurrent()
$prin = New-Object Security.Principal.WindowsPrincipal $id
if (-not $prin.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Error "[G006] Must be run as Administrator."
    exit 1
}

# ---- Resolve paths ----
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $OutputDir) {
    $ts = Get-Date -Format 'yyyyMMdd_HHmmss'
    $OutputDir = Join-Path $scriptDir ("captures\run_$ts")
}
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null

$fileEtl     = Join-Path $OutputDir 'kernel_file.etl'
$procEtl     = Join-Path $OutputDir 'kernel_proc.etl'
$fileXml     = Join-Path $OutputDir 'kernel_file.xml'
$procXml     = Join-Path $OutputDir 'kernel_proc.xml'
$baselineTxt = Join-Path $OutputDir 'baseline.txt'
$metaJson    = Join-Path $OutputDir 'capture_meta.json'
$stubCsv     = Join-Path $OutputDir 'stub_snapshot.csv'
$rankedMd    = Join-Path $OutputDir 'ranked_candidates.md'

Write-Host "[G006] Script dir       : $scriptDir"
Write-Host "[G006] Output dir       : $OutputDir"
Write-Host "[G006] Capture duration : $DurationSeconds s (after Enter)"

# ---- Rotating stub snapshot (eac_usermode_*.dll rotates per session) ----
$stubs = @(Get-ChildItem -Path 'C:\Windows\System32\eac_usermode_*.dll' -ErrorAction SilentlyContinue)
Write-Host "[G006] eac_usermode_*.dll present: $($stubs.Count)"
"FileName,SizeBytes,SHA256" | Set-Content -Path $stubCsv -Encoding ASCII
foreach ($s in $stubs) {
    $h = (Get-FileHash -Algorithm SHA256 -Path $s.FullName).Hash
    Write-Host "         $($s.Name)  size=$($s.Length)  sha256=$h"
    "$($s.Name),$($s.Length),$h" | Add-Content -Path $stubCsv -Encoding ASCII
}

# ---- Baseline process + driver state ----
Write-Host '[G006] Writing pre-capture baseline...'
"=== tasklist /V (CSV) ==="          | Set-Content -Path $baselineTxt -Encoding ASCII
tasklist /V /FO CSV                  | Add-Content -Path $baselineTxt -Encoding ASCII
""                                   | Add-Content -Path $baselineTxt
"=== driverquery /V (CSV) ==="       | Add-Content -Path $baselineTxt -Encoding ASCII
driverquery /V /FO CSV               | Add-Content -Path $baselineTxt -Encoding ASCII
""                                   | Add-Content -Path $baselineTxt
"=== sc query EasyAntiCheat_EOS ===" | Add-Content -Path $baselineTxt -Encoding ASCII
& sc.exe query EasyAntiCheat_EOS 2>&1| Add-Content -Path $baselineTxt -Encoding ASCII
""                                   | Add-Content -Path $baselineTxt
"=== sc qc EasyAntiCheat_EOS ==="    | Add-Content -Path $baselineTxt -Encoding ASCII
& sc.exe qc    EasyAntiCheat_EOS 2>&1| Add-Content -Path $baselineTxt -Encoding ASCII

# ---- Stop any stale sessions from a prior crashed run ----
Write-Host '[G006] Stopping any stale EAC_G006_* sessions...'
& logman stop EAC_G006_File -ets 2>$null | Out-Null
& logman stop EAC_G006_Proc -ets 2>$null | Out-Null
Start-Sleep -Milliseconds 300

# ---- Start Kernel-File session ----
# Microsoft-Windows-Kernel-File GUID {EDD08927-9CC4-4E65-B970-C2560FB5C289}
# Keyword mask 0x3FF (0b1111111111) selects FILENAME|FILEIO|OP_END|CREATE|
#   READ|WRITE|DELETE_PATH|RENAME_SETLINK_PATH|CREATE_NEW_FILE.
Write-Host '[G006] Starting Kernel-File session...'
$startFile = @(
    'start','EAC_G006_File',
    '-p','{EDD08927-9CC4-4E65-B970-C2560FB5C289}','0x3FF','5',
    '-o',  $fileEtl,
    '-nb', '64','128',
    '-bs', '1024',
    '-ets'
)
$fileOut = & logman @startFile 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host $fileOut
    Write-Error "[G006] logman start Kernel-File failed (exit $LASTEXITCODE)"
    exit 2
}
Write-Host $fileOut

# ---- Start Kernel-Process session ----
# Microsoft-Windows-Kernel-Process GUID {22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}
# Keyword 0x50 = PROCESS (0x10) + IMAGE (0x40).
Write-Host '[G006] Starting Kernel-Process session...'
$startProc = @(
    'start','EAC_G006_Proc',
    '-p','{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}','0x50','5',
    '-o',  $procEtl,
    '-nb', '32','64',
    '-bs', '1024',
    '-ets'
)
$procOut = & logman @startProc 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host $procOut
    Write-Warning "[G006] logman start Kernel-Process failed (exit $LASTEXITCODE). Stopping Kernel-File..."
    & logman stop EAC_G006_File -ets 2>$null | Out-Null
    exit 3
}
Write-Host $procOut

# ---- Prompt + wait ----
Write-Host ''
Write-Host '============================================================' -ForegroundColor Yellow
Write-Host '  Launch the game NOW.  Run it through the EAC splash and   ' -ForegroundColor Yellow
Write-Host '  into the main menu.  This is when 0x22E047 fires.         ' -ForegroundColor Yellow
Write-Host "  The trace will stop automatically $DurationSeconds s after you press Enter." -ForegroundColor Yellow
Write-Host '  Press [Enter] when the game is launched.                  ' -ForegroundColor Yellow
Write-Host '============================================================' -ForegroundColor Yellow
[void](Read-Host)

$startAt = Get-Date
Write-Host "[G006] Clock started at $($startAt.ToString('o'))"
Write-Host "[G006] Stop at          $((($startAt).AddSeconds($DurationSeconds)).ToString('o'))"

# Progress while we wait
$tick = 15
for ($elapsed = 0; $elapsed -lt $DurationSeconds; $elapsed += $tick) {
    $remain = [Math]::Min($tick, $DurationSeconds - $elapsed)
    Start-Sleep -Seconds $remain
    $pct = [Math]::Round((($elapsed + $remain) / $DurationSeconds) * 100.0)
    Write-Host "[G006]   capturing... $($elapsed + $remain)/$DurationSeconds s ($pct %)"
}

# ---- Stop sessions ----
Write-Host '[G006] Stopping trace sessions...'
& logman stop EAC_G006_File -ets
& logman stop EAC_G006_Proc -ets
Start-Sleep -Milliseconds 500

# ---- Convert ETL -> XML via tracerpt (built-in) ----
# -of XML  : output format EventRecord XML
# -y       : overwrite without prompt
# -lr      : less restrictive (continue past missing-manifest warnings)
Write-Host '[G006] tracerpt kernel_file.etl -> kernel_file.xml ...'
$trcOut1 = & tracerpt.exe $fileEtl -o $fileXml -of XML -y -lr 2>&1
Write-Host $trcOut1
if ($LASTEXITCODE -ne 0) {
    Write-Warning "[G006] tracerpt Kernel-File conversion returned $LASTEXITCODE. XML may be partial."
}

Write-Host '[G006] tracerpt kernel_proc.etl -> kernel_proc.xml ...'
$trcOut2 = & tracerpt.exe $procEtl -o $procXml -of XML -y -lr 2>&1
Write-Host $trcOut2
if ($LASTEXITCODE -ne 0) {
    Write-Warning "[G006] tracerpt Kernel-Process conversion returned $LASTEXITCODE. XML may be partial."
}

$stopAt = Get-Date

# ---- Capture metadata ----
$meta = [ordered]@{
    run_dir       = $OutputDir
    started_utc   = $startAt.ToUniversalTime().ToString('o')
    stopped_utc   = $stopAt.ToUniversalTime().ToString('o')
    duration_sec  = [int]($stopAt - $startAt).TotalSeconds
    file_etl      = $fileEtl
    proc_etl      = $procEtl
    file_xml      = $fileXml
    proc_xml      = $procXml
    stub_count    = $stubs.Count
    stubs_seen    = @($stubs | ForEach-Object { $_.Name })
    file_etl_size = if (Test-Path $fileEtl) { (Get-Item $fileEtl).Length } else { 0 }
    proc_etl_size = if (Test-Path $procEtl) { (Get-Item $procEtl).Length } else { 0 }
    host          = $env:COMPUTERNAME
    os_build      = (Get-CimInstance Win32_OperatingSystem).BuildNumber
}
$meta | ConvertTo-Json -Depth 4 | Set-Content -Path $metaJson -Encoding UTF8

# ---- Run post-processor ----
if (-not $SkipPostProcess) {
    $pyScript = Join-Path $scriptDir 'G006_postprocess.py'
    if (-not (Test-Path $pyScript)) {
        Write-Warning "[G006] G006_postprocess.py missing beside PS1; skipping ranking."
    } else {
        $pyExe = $null
        foreach ($name in @('python','py','python3')) {
            $c = Get-Command $name -ErrorAction SilentlyContinue
            if ($c) { $pyExe = $c.Source; break }
        }
        if (-not $pyExe) {
            Write-Warning "[G006] python not on PATH. Run manually:  python $pyScript --capture-dir `"$OutputDir`""
        } else {
            Write-Host "[G006] Running post-processor via $pyExe ..."
            & $pyExe $pyScript --capture-dir $OutputDir
            if ($LASTEXITCODE -ne 0) {
                Write-Warning "[G006] post-processor exit code $LASTEXITCODE"
            }
        }
    }
}

Write-Host ''
Write-Host "[G006] Done."
Write-Host "[G006]  * run dir        : $OutputDir"
Write-Host "[G006]  * raw ETL        : $fileEtl, $procEtl"
Write-Host "[G006]  * decoded XML    : $fileXml, $procXml"
Write-Host "[G006]  * ranked report  : $rankedMd  (if post-processor ran)"
Write-Host "[G006]  * stub snapshot  : $stubCsv"
Write-Host "[G006]  * meta           : $metaJson"
