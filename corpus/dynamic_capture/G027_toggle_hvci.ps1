<#
    G027_toggle_hvci.ps1
    --------------------
    Flip HVCI (Memory Integrity / Core Isolation) between enabled and disabled
    via the documented registry switches that Group Policy and the Settings UI
    both drive. REQUIRES A REBOOT to take effect. Fully reversible.

    What this touches:
      HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity
        Enabled                  (DWORD)  0 = off, 1 = on
        WasEnabledBy             (DWORD)  informational, left alone
        Locked                   (DWORD)  1 = UEFI-locked, soft toggle refused
      HKLM\SOFTWARE\Policies\Microsoft\Windows\DeviceGuard
        HypervisorEnforcedCodeIntegrity   (DWORD) GPO value; cleared on disable
                                                   to prevent GP from re-enabling
                                                   at next tick

    What this does NOT touch:
      * VBS master switch (EnableVirtualizationBasedSecurity). Keeping VBS on
        while HVCI is off is the clean A/B: the hypervisor is still live, only
        the kernel code-integrity enforcement differs. This isolates the exact
        variable G027 asks about.
      * Secure Boot. That lives in firmware; this script never attempts to
        change it. See G027_README.md for the Secure Boot test matrix if the maintainer
        later wants to do that run manually in BIOS.
      * Credential Guard, HVPT, SMM protection, VTL1 side.

    Safety:
      * UEFI lock is detected first. If Locked=1 we refuse and explain. Writing
        a value under a UEFI-locked scenario is silently ignored by Windows at
        boot; failing loud here is better than reporting the wrong answer.
      * Every value we overwrite is read first and copied to
        .\state_backups\hvci_backup_<timestamp>.json so Reset can undo even a
        very old change.
      * A reboot is NEVER triggered automatically. We print the exact shutdown
        command for the maintainer to run when he's ready.

    Usage:
      .\G027_toggle_hvci.ps1 -Action Disable          # turn HVCI off
      .\G027_toggle_hvci.ps1 -Action Enable           # turn HVCI back on
      .\G027_toggle_hvci.ps1 -Action Status           # show current state, do nothing
      .\G027_toggle_hvci.ps1 -Action Reset            # restore the most recent backup

    Requires: Administrator.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet('Status','Disable','Enable','Reset')]
    [string]$Action,

    [string]$BackupDir = ''
)

$ErrorActionPreference = 'Stop'

# Resolve default backup dir after param eval. Some PowerShell invocation
# forms (-File vs & file, 5.1 vs 7.x) evaluate param defaults in a scope
# where $PSScriptRoot is empty. Computing here is bulletproof.
if (-not $BackupDir) {
    $scriptRoot = $PSScriptRoot
    if (-not $scriptRoot) {
        $scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
    }
    if (-not $scriptRoot) {
        $scriptRoot = (Get-Location).Path
    }
    $BackupDir = Join-Path $scriptRoot 'state_backups'
}

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'G027_toggle_hvci: must run as Administrator.'
    }
}

$HvciKey = 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity'
$DgKey   = 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard'
$GpoKey  = 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\DeviceGuard'

function Read-Key([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return $null }
    $o = [ordered]@{}
    $v = Get-ItemProperty -LiteralPath $Path -ErrorAction Stop
    foreach ($p in $v.PSObject.Properties) {
        if ($p.Name -like 'PS*') { continue }
        $o[$p.Name] = $p.Value
    }
    return $o
}

function Get-HvciState {
    $hvci = Read-Key $HvciKey
    $dg   = Read-Key $DgKey
    $gpo  = Read-Key $GpoKey

    $running = $false
    try {
        $dgwmi = Get-CimInstance -ClassName Win32_DeviceGuard `
            -Namespace 'root\Microsoft\Windows\DeviceGuard' -ErrorAction Stop
        if ($dgwmi -and $dgwmi.SecurityServicesRunning -contains 2) { $running = $true }
    } catch {}

    $locked = $false
    if ($hvci -and $hvci.ContainsKey('Locked') -and [int]$hvci['Locked'] -eq 1) { $locked = $true }

    return [ordered]@{
        PersistentEnabled = if ($hvci -and $hvci.ContainsKey('Enabled')) { [int]$hvci['Enabled'] } else { $null }
        GpoEnabled        = if ($gpo  -and $gpo.ContainsKey('HypervisorEnforcedCodeIntegrity')) { [int]$gpo['HypervisorEnforcedCodeIntegrity'] } else { $null }
        UefiLocked        = $locked
        CurrentlyRunning  = $running
        HvciKey           = $hvci
        DgKey             = $dg
        GpoKey            = $gpo
    }
}

function Write-Backup([object]$state) {
    if (-not (Test-Path -LiteralPath $BackupDir)) {
        [void](New-Item -ItemType Directory -Path $BackupDir -Force)
    }
    $stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
    $path  = Join-Path $BackupDir ("hvci_backup_{0}.json" -f $stamp)
    ($state | ConvertTo-Json -Depth 10) | Set-Content -LiteralPath $path -Encoding UTF8
    Write-Host "[G027_toggle_hvci] backup -> $path"
    return $path
}

function Apply-Enabled([int]$value) {
    # Ensure HVCI scenario key exists.
    if (-not (Test-Path -LiteralPath $HvciKey)) {
        [void](New-Item -Path $HvciKey -Force)
    }
    Set-ItemProperty -LiteralPath $HvciKey -Name 'Enabled' -Value $value -Type DWord -Force

    # Mirror into GPO path only when disabling, to defeat a leftover policy that
    # would otherwise re-assert HVCI at next GP tick. When re-enabling we don't
    # touch GPO -- let the admin-defined GPO continue to drive it if present.
    if ($value -eq 0) {
        if (-not (Test-Path -LiteralPath $GpoKey)) {
            [void](New-Item -Path $GpoKey -Force)
        }
        Set-ItemProperty -LiteralPath $GpoKey -Name 'HypervisorEnforcedCodeIntegrity' -Value 0 -Type DWord -Force
    }
}

function Print-RebootHint([string]$note) {
    Write-Host ''
    Write-Host '==============================================================' -ForegroundColor Yellow
    Write-Host "  $note" -ForegroundColor Yellow
    Write-Host '  Reboot REQUIRED for HVCI change to apply.' -ForegroundColor Yellow
    Write-Host '  When ready, the maintainer, run this manually:' -ForegroundColor Yellow
    Write-Host '    shutdown /r /t 0' -ForegroundColor Cyan
    Write-Host '==============================================================' -ForegroundColor Yellow
}

Require-Admin

switch ($Action) {

    'Status' {
        $s = Get-HvciState
        $s | ConvertTo-Json -Depth 10
        Write-Host ''
        Write-Host ("Running : {0}" -f $s.CurrentlyRunning)
        Write-Host ("Persist : Enabled={0}  GpoEnabled={1}  UefiLocked={2}" -f `
            $s.PersistentEnabled, $s.GpoEnabled, $s.UefiLocked)
    }

    'Disable' {
        $s = Get-HvciState
        if ($s.UefiLocked) {
            throw @'
HVCI is UEFI-locked (Scenarios\HypervisorEnforcedCodeIntegrity\Locked = 1).
A registry-level disable will be ignored at boot. the maintainer has two options:
  1. Clear the lock using Microsoft's DG_Readiness_Tool (https://aka.ms/dgreadiness)
     with the -Disable switch, which handles the SMM-mitigation reset cycle.
  2. Disable from UEFI firmware (varies by OEM; usually under "Virtualization-
     Based Security" / "Memory Integrity").
This script refuses to pretend the toggle worked.
'@
        }
        $backup = Write-Backup $s
        Apply-Enabled 0
        $s2 = Get-HvciState
        Write-Host ("[G027_toggle_hvci] HVCI persistent Enabled: {0} -> {1}" -f $s.PersistentEnabled, $s2.PersistentEnabled)
        Write-Host ("[G027_toggle_hvci] GPO value              : {0} -> {1}" -f $s.GpoEnabled,        $s2.GpoEnabled)
        Print-RebootHint 'HVCI will be DISABLED on next boot.'
        Write-Host ("[G027_toggle_hvci] backup for reset: {0}" -f $backup)
    }

    'Enable' {
        $s = Get-HvciState
        $backup = Write-Backup $s
        Apply-Enabled 1
        $s2 = Get-HvciState
        Write-Host ("[G027_toggle_hvci] HVCI persistent Enabled: {0} -> {1}" -f $s.PersistentEnabled, $s2.PersistentEnabled)
        Print-RebootHint 'HVCI will be ENABLED on next boot.'
        Write-Host ("[G027_toggle_hvci] backup for reset: {0}" -f $backup)
    }

    'Reset' {
        if (-not (Test-Path -LiteralPath $BackupDir)) {
            throw "No backup directory at $BackupDir"
        }
        $latest = Get-ChildItem -LiteralPath $BackupDir -Filter 'hvci_backup_*.json' |
                  Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if (-not $latest) { throw "No hvci_backup_*.json in $BackupDir" }
        Write-Host "[G027_toggle_hvci] restoring from $($latest.FullName)"
        $data = Get-Content -LiteralPath $latest.FullName -Raw | ConvertFrom-Json

        # Restore HVCI scenario Enabled value (or delete it if it didn't exist before).
        if ($null -ne $data.PersistentEnabled) {
            if (-not (Test-Path -LiteralPath $HvciKey)) {
                [void](New-Item -Path $HvciKey -Force)
            }
            Set-ItemProperty -LiteralPath $HvciKey -Name 'Enabled' `
                -Value ([int]$data.PersistentEnabled) -Type DWord -Force
        } else {
            if (Test-Path -LiteralPath $HvciKey) {
                Remove-ItemProperty -LiteralPath $HvciKey -Name 'Enabled' `
                    -ErrorAction SilentlyContinue
            }
        }

        # Restore GPO value or clear it if absent in the backup.
        if ($null -ne $data.GpoEnabled) {
            if (-not (Test-Path -LiteralPath $GpoKey)) {
                [void](New-Item -Path $GpoKey -Force)
            }
            Set-ItemProperty -LiteralPath $GpoKey `
                -Name 'HypervisorEnforcedCodeIntegrity' `
                -Value ([int]$data.GpoEnabled) -Type DWord -Force
        } else {
            if (Test-Path -LiteralPath $GpoKey) {
                Remove-ItemProperty -LiteralPath $GpoKey `
                    -Name 'HypervisorEnforcedCodeIntegrity' `
                    -ErrorAction SilentlyContinue
            }
        }

        Print-RebootHint 'HVCI state restored from backup.'
    }
}
