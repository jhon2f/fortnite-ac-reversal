#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Extract the live, runtime-decrypted EAC driver image from EAC_LiveDump.dmp.
    This image contains the decrypted .rdata globals required for Triton emulation.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $EacDir 'traces\EAC_LiveDump.dmp'
$Out = Join-Path $EacDir 'binaries\EasyAntiCheat_EOS_live.bin'
$Base = 'fffff80674450000'
$Size = 0x2C57000
$End = 'fffff8067469c000'

$Cmd = ".writemem `"$Out`" $Base $End; q"
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath (Join-Path $EacDir 'traces\EAC_LIVE_EXTRACT.log')

if (Test-Path $Out) {
    $Hash = Get-FileHash $Out -Algorithm SHA256
    Write-Host "[+] Extracted $Out"
    Write-Host "    Size: $((Get-Item $Out).Length) bytes"
    Write-Host "    SHA256: $($Hash.Hash)"
} else {
    Write-Error 'Extraction failed; the live dump may not contain all driver pages.'
}
