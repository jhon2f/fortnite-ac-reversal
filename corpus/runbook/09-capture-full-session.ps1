#Requires -RunAsAdministrator
<#
.SYNOPSIS
    One-script runtime capture: start focused ETW + network traces, launch Fortnite,
    wait for user to finish playing, stop traces, parse to text.

.PARAMETER PlayMinutes
    If set, automatically stop traces after N minutes. If 0 (default), waits
    for Enter key.
#>

param(
    [int]$PlayMinutes = 0,
    [switch]$UseGeneralProfile
)

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
New-Item -ItemType Directory -Force -Path $TraceDir | Out-Null

# Safety: warn if known detected drivers are still loaded
$bad = @('pmem','winpmem','livecloudkd','kdnic')
$loaded = Get-WmiObject Win32_SystemDriver | Where-Object {$_.State -eq 'Running' -and $bad -contains $_.Name}
if ($loaded) {
    Write-Warning "Detected potentially problematic drivers still running:"
    $loaded | ForEach-Object { Write-Warning "  $($_.Name)" }
    Write-Warning "Recommend rebooting first, or EAC may refuse to launch."
}

# 1. Start ETW trace (focused by default)
Write-Host "`n[1/5] Starting ETW trace..." -ForegroundColor Cyan
if ($UseGeneralProfile) {
    & (Join-Path $PSScriptRoot '05-start-etw-trace.ps1')
} else {
    & (Join-Path $PSScriptRoot '05b-start-focused-etw-trace.ps1')
}

# 2. Start network trace
Write-Host "`n[2/5] Starting network trace..." -ForegroundColor Cyan
& (Join-Path $PSScriptRoot '06-start-network-trace.ps1')

# 3. Launch Fortnite
Write-Host "`n[3/5] Launching Fortnite..." -ForegroundColor Cyan
$Launcher = 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe'
Start-Process -FilePath $Launcher -ArgumentList '-epicapp=Fortnite','-epicenv=Prod','-EpicPortal'

# 4. Wait
Write-Host "`n[4/5] Fortnite launched." -ForegroundColor Green
if ($PlayMinutes -gt 0) {
    Write-Host "Waiting $PlayMinutes minutes for EAC to run its checks..."
    Start-Sleep -Seconds ($PlayMinutes * 60)
} else {
    Write-Host "Get to lobby, play for a few minutes, then press ENTER here to stop traces." -ForegroundColor Yellow
    Read-Host
}

# 5. Stop traces
Write-Host "`n[5/5] Stopping traces..." -ForegroundColor Cyan
$Etl = Join-Path $TraceDir 'EAC_Runtime_Trace_Focused.etl'
if ($UseGeneralProfile) {
    $Etl = Join-Path $TraceDir 'EAC_Runtime_Trace.etl'
}
& (Join-Path $PSScriptRoot '07-stop-traces.ps1') -EtlPath $Etl

# 6. Parse
Write-Host "`n[*] Parsing traces to text..." -ForegroundColor Cyan
& (Join-Path $PSScriptRoot '10-parse-etl-targeted.ps1') -TraceDir $TraceDir

Write-Host "`n[+] Done. Outputs in $TraceDir" -ForegroundColor Green
