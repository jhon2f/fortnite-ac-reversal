#Requires -RunAsAdministrator
$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'
$Out = Join-Path $TraceDir 'EAC_NOTIFY_FUNCTIONS.txt'

$blocks = @(
    'ffffe282a0272360','ffffe282a12ff9f0','ffffe282a1dffaf0','ffffe282a1dfff40',
    'ffffe282a7c89c50','ffffe282a7c8adc0','ffffe282a7ef6190','ffffe282a7ef7570',
    'ffffe282a7ef8b60','ffffe282b0ffaf20','ffffe282ada40230',
    'ffffe282a7ef6cd0','ffffe282a7ef8aa0','ffffe282ada40860',
    'ffffe282a7ef7660','ffffe282aedb5340','ffffe282ada407d0'
)

$Cmd = ($blocks | ForEach-Object { "dq $_ L2" }) -join '; '
$Cmd += '; q'

& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out
Write-Host "[+] Wrote $Out"
