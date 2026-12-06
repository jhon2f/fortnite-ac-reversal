#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Extract EAC driver object, device objects, and dispatch table from LiveKD dump.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$Kd = 'C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe'
$Dump = Join-Path $TraceDir 'EAC_LiveDump.dmp'
$Out = Join-Path $TraceDir 'EAC_DRIVER_OBJECTS.txt'

$Cmd = '.symfix; .reload; !drvobj ffffe282b1a10210; !devobj ffffe282b1a10210; dt nt!_DRIVER_OBJECT ffffe282b1a10210; q'
& $Kd -z "$Dump" -c $Cmd 2>&1 | Tee-Object -FilePath $Out

Write-Host "[+] Wrote $Out"
