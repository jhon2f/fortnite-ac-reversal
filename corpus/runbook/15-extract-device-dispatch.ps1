#Requires -RunAsAdministrator
$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'
$Out = Join-Path $TraceDir 'EAC_DEVICE_DISPATCH.txt'

$Cmd = '.symfix; .reload; !devobj ffffe282b1b7da70; dq ffffe282b1a10210+70 L1C; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out
Write-Host "[+] Wrote $Out"
