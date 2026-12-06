#Requires -RunAsAdministrator
$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'
$Out = Join-Path $TraceDir 'EAC_NOTIFY_SYMBOLS.txt'

$Cmd = '.symfix; .reload; x nt!PspCreateProcessNotifyRoutine; x nt!PspLoadImageNotifyRoutine; x nt!PspCreateThreadNotifyRoutine; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out
Write-Host "[+] Wrote $Out"
