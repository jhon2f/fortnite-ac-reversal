#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Configure Windows Error Reporting LocalDumps for EAC/Fortnite processes.
    This ensures any crash (including a manually triggered bugcheck) produces
    a full memory dump under C:\CrashDumps for later analysis.
#>

$Base = 'HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps'
$DumpFolder = 'C:\CrashDumps'
New-Item -ItemType Directory -Force -Path $DumpFolder | Out-Null

$Targets = @(
    'FortniteClient-Win64-Shipping.exe'
    'FortniteLauncher.exe'
    'FortniteClient-Win64-Shipping_EAC_EOS.exe'
    'EasyAntiCheat_EOS.exe'
    'EasyAntiCheat_EOS_Setup.exe'
)

foreach ($proc in $Targets) {
    $key = Join-Path $Base $proc
    if (!(Test-Path $key)) {
        New-Item -Path $key -Force | Out-Null
    }
    Set-ItemProperty -Path $key -Name 'DumpType' -Value 2 -Type DWord       # 2 = full dump
    Set-ItemProperty -Path $key -Name 'DumpFolder' -Value $DumpFolder -Type String
    Set-ItemProperty -Path $key -Name 'DumpCount' -Value 10 -Type DWord
    Write-Host "[+] WER LocalDumps configured for $proc -> $DumpFolder"
}

Write-Host "`n[!] Reboot is NOT required for new processes."
Write-Host "[!] To remove later, delete the registry keys under:`n    $Base"
