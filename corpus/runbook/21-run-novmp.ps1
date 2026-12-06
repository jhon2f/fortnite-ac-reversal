#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Run NoVmp on the EAC driver to devirtualize the 12 VMP IOCTL handlers.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$NoVmp = Join-Path $EacDir 'tools\NoVmp\build\Release\NoVmp.exe'
$Driver = Join-Path $EacDir 'EasyAntiCheat_EOS.sys'
$OutDir = Join-Path $EacDir 'novmp_output'

if (!(Test-Path $NoVmp)) {
    Write-Error "NoVmp.exe not found: $NoVmp"
    exit 1
}

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

Write-Host "[*] Running NoVmp on EAC driver..."
Write-Host "    This may take a while for a 45 MB virtualized driver."

& $NoVmp $Driver -base 0x140000000 2>&1 | Tee-Object -FilePath (Join-Path $OutDir 'novmp.log')

Write-Host "[+] Output in $OutDir"
