#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Capture a live kernel dump with LiveKD (no BSOD, no debug mode) and extract
    EAC minifilter registration with kd.exe !fltkd.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$LiveKd = Join-Path $EacDir 'tools\livekd\livekd64.exe'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'

New-Item -ItemType Directory -Force -Path $TraceDir | Out-Null

# LiveKD expects kd.exe alongside it or in PATH
$KdDir = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64'
$LiveKdDir = Split-Path $LiveKd
if (!(Test-Path (Join-Path $LiveKdDir 'kd.exe'))) {
    Copy-Item (Join-Path $KdDir 'kd.exe') $LiveKdDir -Force
    Copy-Item (Join-Path $KdDir 'dbghelp.dll') $LiveKdDir -Force
    Copy-Item (Join-Path $KdDir 'symsrv.dll') $LiveKdDir -Force -ErrorAction SilentlyContinue
}

Write-Host "[*] Creating live kernel dump (EAC driver must be loaded)..." -ForegroundColor Cyan
Write-Host "    Output: $Dump"

& $LiveKd -accepteula -ml -o "$Dump"

if (!(Test-Path $Dump)) {
    Write-Error "Dump not created. EAC may have blocked LiveKD or it failed."
    exit 1
}

Write-Host "[+] Dump created." -ForegroundColor Green
Write-Host "[*] Analyzing minifilter registration with kd.exe..." -ForegroundColor Cyan

$Out = Join-Path $TraceDir 'EAC_FLTKD.txt'
$Cmd = '.symfix; .reload; !fltkd.filters; !fltkd.instances; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out

Write-Host "[+] Analysis written to $Out" -ForegroundColor Green
