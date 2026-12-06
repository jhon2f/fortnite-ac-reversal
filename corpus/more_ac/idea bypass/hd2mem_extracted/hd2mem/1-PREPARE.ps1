param([switch]$DryRun, [switch]$Force)

# STEP 1: turn virtualization off for the memory driver, and SAVE the current
# settings first so 3-RESTORE can put back exactly what was there.

$ErrorActionPreference = 'Continue'
$root = if ($PSScriptRoot) { $PSScriptRoot } else { Split-Path -Parent $MyInvocation.MyCommand.Path }
$lib = Join-Path $root 'lib\Protection-State.ps1'
$snapshot = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'Hd2Kit\protection-backup.json'

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    if ($DryRun) { $argList += '-DryRun' }
    if ($Force)  { $argList += '-Force' }
    try {
        Start-Process powershell -Verb RunAs -ArgumentList $argList -ErrorAction Stop
    } catch {
        Write-Host 'Administrator rights were not granted. Nothing was changed.' -ForegroundColor Yellow
        Read-Host 'Press Enter to close'
    }
    exit
}

. $lib

Write-Host '=== STEP 1: virtualization off ===' -ForegroundColor Cyan
if ($DryRun) { Write-Host '(dry run: nothing is changed)' -ForegroundColor Yellow }
Write-Host ''

Write-Host 'current settings:' -ForegroundColor Cyan
Show-ProtectionState
Write-Host ''

if (-not $DryRun) {
    # 1. Save the exact current state. Restore replays this file.
    #
    # Guard against clobbering a GOOD baseline. Running 1-PREPARE a second time
    # before 3-RESTORE would otherwise record the already-disabled state as the
    # thing to restore to, so 3-RESTORE could never turn protection back on.
    # Rule: if a snapshot already exists AND protection already looks disabled,
    # keep the saved baseline. Re-snapshot only when protection is still on (a
    # genuine new baseline) or when -Force is passed.
    $protectionActive = Test-ProtectionActive
    $existing = if (Test-Path -LiteralPath $snapshot) { Read-ProtectionSnapshot $snapshot } else { $null }

    if ($existing -and -not $protectionActive -and -not $Force) {
        Write-Host ("keeping existing snapshot from " + $existing.created_utc) -ForegroundColor Green
        Write-Host 'protection already looks disabled - not overwriting the saved baseline.' -ForegroundColor Yellow
        Write-Host '(pass -Force to record the current state as the new baseline)' -ForegroundColor DarkGray
        $snap = $existing
    } else {
        if ($existing) {
            Write-Host ("existing snapshot from " + $existing.created_utc + " will be overwritten") -ForegroundColor Yellow
        }
        $snap = New-ProtectionSnapshot $snapshot
        Write-Host "snapshot saved: $snapshot" -ForegroundColor Green
    }
    Write-Host ''

    # 2. Disable virtualization. Deliberately nothing touches vsmlaunchtype:
    #    that is a boot-time VSM switch and flipping it on a machine that never
    #    had VSM is what breaks boot (0xC0000189 STATUS_TOO_LATE).
    Write-Host 'bcdedit:'
    Set-BcdValue 'hypervisorlaunchtype' 'off'
    $hvNow = Get-BcdValue 'hypervisorlaunchtype'
    Write-Host "  hypervisorlaunchtype = $hvNow"
    if ($hvNow -ne 'off') { Write-Warning 'hypervisorlaunchtype is not off after the write; check the bcdedit output above.' }

    Write-Host 'registry:'
    Set-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard' 'EnableVirtualizationBasedSecurity' 0
    Set-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity' 'Enabled' 0
    Set-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\CI\Config' 'VulnerableDriverBlocklistEnable' 0

    # Credential Guard: only clear it if it is set. LsaCfgFlags=2 means
    # "enabled with UEFI lock" and is left alone on purpose.
    $lsa = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\LSA' 'LsaCfgFlags'
    if ($null -ne $lsa -and [int]$lsa -eq 1) {
        Set-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\LSA' 'LsaCfgFlags' 0
        Write-Host '  LsaCfgFlags = 0 (was 1)'
    } elseif ([int]$lsa -eq 2) {
        Write-Host '  LsaCfgFlags = 2 (UEFI lock) - left untouched, Credential Guard stays on' -ForegroundColor Yellow
    } else {
        Write-Host '  LsaCfgFlags - nothing to change'
    }
    Write-Host ''
}

Write-Host 'state now:' -ForegroundColor Cyan
Show-ProtectionState
Write-Host ''
$vbs = Get-CimInstance -ClassName Win32_DeviceGuard -ErrorAction SilentlyContinue
if ($vbs) {
    "VBS status      : $($vbs.VirtualizationBasedSecurityStatus)  (0 = off)"
    "services        : $($vbs.SecurityServicesRunning -join ',')"
}
Write-Host ''

if ($DryRun) {
    Read-Host 'Press Enter to close'
    exit
}

$answer = Read-Host 'Reboot now? (Y/N)'
if ($answer -match '^[YyДд]') {
    Write-Host 'rebooting in 10 seconds...'
    Write-Host 'Run  shutdown /a  within 10 seconds to cancel.' -ForegroundColor Yellow
    shutdown /r /t 10 /c "virtualization off for memory driver"
} else {
    Write-Host 'Reboot later - the settings take effect only after a reboot.'
    Read-Host 'Press Enter to close'
}
