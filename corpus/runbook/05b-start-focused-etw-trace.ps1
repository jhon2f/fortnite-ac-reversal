#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Start a focused WPR trace capturing only Fortnite/EAC processes.
    Much smaller than GeneralProfile system-wide trace.
#>

param(
    [string]$OutDir = (Join-Path (Join-Path $PSScriptRoot '..') 'traces')
)

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Etl = Join-Path $OutDir 'EAC_Runtime_Trace_Focused.etl'
$Profile = Join-Path $PSScriptRoot 'EAC_Focused.wprp'

if (!(Test-Path $Profile)) {
    Write-Error "Focused profile not found: $Profile"
    exit 1
}

wpr -cancel 2>$null | Out-Null

Write-Host "[*] Starting focused WPR trace..."
Write-Host "    Profile: $Profile"
Write-Host "    Output:  $Etl"

wpr -start "`"$Profile`"!EACFocused" -filemode

if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] Focused ETW trace started."
} else {
    Write-Error "wpr -start failed with exit code $LASTEXITCODE"
}
