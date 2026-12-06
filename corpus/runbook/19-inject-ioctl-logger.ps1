#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Inject the EAC IOCTL logger into the running Fortnite process.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$Injector = Join-Path $EacDir 'tools\ioctl_logger\injector.exe'
$Dll = Join-Path $EacDir 'tools\ioctl_logger\ioctl_logger.dll'
$Log = Join-Path $EacDir 'traces\eac_ioctl_log.txt'

$proc = Get-Process -Name 'FortniteClient-Win64-Shipping' -ErrorAction SilentlyContinue | Select-Object -First 1
if (!$proc) {
    Write-Error 'FortniteClient-Win64-Shipping.exe is not running. Launch Fortnite first.'
    exit 1
}

Write-Host "[*] Injecting into FortniteClient-Win64-Shipping.exe (PID $($proc.Id))..."
& $Injector $proc.Id $Dll

Write-Host "[+] Log will be written to: $Log"
Write-Host "    Play until kick, then read the log."
