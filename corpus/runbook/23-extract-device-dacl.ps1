#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Extract the EasyAntiCheat_EOS device security descriptor from the LiveKD dump.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $EacDir 'traces\EAC_LiveDump.dmp'
$Out = Join-Path $EacDir 'traces\EAC_DEVICE_DACL.txt'

$Cmd = '.symfix; .reload; !sd ffffa88eac483de0; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out
Write-Host "[+] Wrote $Out"
