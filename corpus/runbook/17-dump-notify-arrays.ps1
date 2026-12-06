#Requires -RunAsAdministrator
$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'
$Out = Join-Path $TraceDir 'EAC_NOTIFY_ARRAYS.txt'

$Cmd = 'dq fffff8025beec7e0 L40; dq fffff8025beec3e0 L40; dq fffff8025beec5e0 L40; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out
Write-Host "[+] Wrote $Out"
