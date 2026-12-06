#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Start a built-in WPR/ETW trace capturing file, registry, process, thread,
    image-load, and network activity. Uses only Windows built-in tools.
#>

param(
    [string]$OutDir = (Join-Path (Join-Path $PSScriptRoot '..') 'traces')
)

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Etl = Join-Path $OutDir 'EAC_Runtime_Trace.etl'

# Stop any running WPR session first
wpr -cancel 2>$null | Out-Null

Write-Host "[*] Starting WPR trace..."
Write-Host "    Output will be: $Etl"

wpr -start GeneralProfile -filemode

if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] WPR/ETW trace started."
    Write-Host "    Run 07-stop-traces.ps1 -EtlPath '$Etl' when Fortnite session ends."
} else {
    Write-Error "wpr -start failed with exit code $LASTEXITCODE"
}
