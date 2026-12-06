param(
    [switch]$DryRun,
    [switch]$Force,
    [switch]$KeepVirtualizationOff
)

# STEP 3: put protection back the way it was.
#
# Replays the snapshot saved by 1-PREPARE. Two hard rules, learned the hard way
# (0xC0000189 STATUS_TOO_LATE = boot failed because the hypervisor/VSM was
# started in the wrong order):
#   1. vsmlaunchtype and LsaCfgFlags=2 are never written; they are only replayed
#      if the snapshot proves the machine already had them.
#   2. VBS/HVCI are re-enabled only when the hardware can actually run them.

$ErrorActionPreference = 'Continue'
$root = if ($PSScriptRoot) { $PSScriptRoot } else { Split-Path -Parent $MyInvocation.MyCommand.Path }
$lib = Join-Path $root 'lib\Protection-State.ps1'
$snapshot = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'Hd2Kit\protection-backup.json'

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    if ($DryRun) { $argList += '-DryRun' }
    if ($Force) { $argList += '-Force' }
    if ($KeepVirtualizationOff) { $argList += '-KeepVirtualizationOff' }
    try {
        Start-Process powershell -Verb RunAs -ArgumentList $argList -ErrorAction Stop
    } catch {
        Write-Host 'Administrator rights were not granted. Protection was not changed.' -ForegroundColor Yellow
        Read-Host 'Press Enter to close'
    }
    exit
}

. $lib

Write-Host '=== STEP 3: restore protection ===' -ForegroundColor Cyan
if ($DryRun) { Write-Host '(dry run: nothing is changed)' -ForegroundColor Yellow }
Write-Host ''

$snap = Read-ProtectionSnapshot $snapshot
if (-not $snap) {
    Write-Host 'No snapshot found - nothing was recorded by 1-PREPARE on this machine.' -ForegroundColor Yellow
    Write-Host "Expected: $snapshot"
    Write-Host ''
    Write-Host 'Refusing to guess values: writing the wrong boot switches is exactly what' -ForegroundColor Yellow
    Write-Host 'breaks startup (0xC0000189). See RECOVERY.md for manual commands.' -ForegroundColor Yellow
    Read-Host 'Press Enter to close'
    exit
}

Write-Host ("snapshot from " + $snap.created_utc) -ForegroundColor Cyan
Write-Host 'recorded before 1-PREPARE:'
foreach ($n in $snap.bcd.PSObject.Properties) {
    "  bcd $($n.Name) : $(if ($null -eq $n.Value) { '(absent)' } else { $n.Value })"
}
foreach ($r in $snap.registry) {
    "  reg $($r.name) : $(if ($r.exists) { $r.value } else { '(absent)' })"
}
Write-Host ''
Write-Host 'current state:' -ForegroundColor Cyan
Show-ProtectionState
Write-Host ''

if ($DryRun) { Read-Host 'Press Enter to close'; exit }

# Hardware gate: never ask firmware to start a hypervisor it cannot start.
$cpu = Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | Select-Object -First 1
$fwVirt = [bool]$cpu.VirtualizationFirmwareEnabled
$slat = [bool]$cpu.SecondLevelAddressTranslationExtensions
$vbsWanted = $false
foreach ($r in $snap.registry) {
    if ($r.name -eq 'EnableVirtualizationBasedSecurity' -and $r.exists -and [int]$r.value -ne 0) { $vbsWanted = $true }
    if ($r.name -eq 'Enabled' -and $r.path -like '*HypervisorEnforcedCodeIntegrity*' -and $r.exists -and [int]$r.value -ne 0) { $vbsWanted = $true }
}
$hvWanted = ($snap.bcd.hypervisorlaunchtype -and $snap.bcd.hypervisorlaunchtype -notmatch '^off$')
$vsmWanted = ($snap.bcd.vsmlaunchtype)

if ($KeepVirtualizationOff) {
    Write-Host 'KeepVirtualizationOff: hypervisor and VBS will stay disabled.' -ForegroundColor Yellow
    $vbsWanted = $false; $hvWanted = $false; $vsmWanted = $false
}
if (($vbsWanted -or $hvWanted -or $vsmWanted) -and -not $Force) {
    if (-not $fwVirt -or -not $slat) {
        Write-Host 'hardware check failed:' -ForegroundColor Yellow
        "  VirtualizationFirmwareEnabled : $fwVirt"
        "  SLAT                          : $slat"
        Write-Host 'Enabling the hypervisor here is what produced 0xC0000189.' -ForegroundColor Yellow
        Write-Host 'Hypervisor and VBS will stay OFF. Enable VT-x/SVM in BIOS first,' -ForegroundColor Yellow
        Write-Host 'then run this file again, or pass -Force to override.' -ForegroundColor Yellow
        $vbsWanted = $false; $hvWanted = $false; $vsmWanted = $false
    }
}

Get-Process hd2mem -ErrorAction SilentlyContinue | ForEach-Object {
    try { Stop-Process -Id $_.Id -Force -ErrorAction Stop } catch {}
}
Start-Sleep -Seconds 2

# Every change is read back after writing. $changes records what the machine
# actually shows now, not what we intended; a write that did not take is logged
# as FAILED and warned about, instead of being reported as applied.
$changes = @()
$failed = @()
foreach ($n in @('hypervisorlaunchtype', 'vsmlaunchtype')) {
    $orig = $null
    if ($snap.bcd.PSObject.Properties.Name -contains $n) { $orig = $snap.bcd.$n }
    $cur = Get-BcdValue $n

    if ($n -eq 'hypervisorlaunchtype' -and -not $hvWanted) { $orig = 'off' }
    if ($n -eq 'vsmlaunchtype' -and -not $vsmWanted) { $orig = $null }

    if ($null -eq $orig) {
        if ($null -ne $cur) {
            Remove-BcdValue $n
            $now = Get-BcdValue $n
            if ($null -eq $now) { $changes += "bcd $n : $cur -> (deleted)" }
            else { Write-Warning "bcd $n was not deleted (still '$now')."; $failed += "bcd $n : delete FAILED (still '$now')" }
        }
    } elseif ($cur -ne $orig) {
        Set-BcdValue $n $orig
        $now = Get-BcdValue $n
        if ($now -eq $orig) { $changes += "bcd $n : $cur -> $orig" }
        else { Write-Warning "bcd $n did not take (now '$now', wanted '$orig')."; $failed += "bcd $n : FAILED ($cur -> wanted '$orig', got '$now')" }
    }
}
foreach ($r in $snap.registry) {
    $want = if ($r.exists) { [int]$r.value } else { $null }
    if (-not $vbsWanted -and ($r.name -eq 'EnableVirtualizationBasedSecurity' -or $r.path -like '*HypervisorEnforcedCodeIntegrity*')) {
        $want = 0
    }
    $cur = Get-RegValue $r.path $r.name
    if ($null -eq $want) {
        if ($null -ne $cur) {
            Remove-RegValue $r.path $r.name
            $now = Get-RegValue $r.path $r.name
            if ($null -eq $now) { $changes += "reg $($r.name) : $cur -> (deleted)" }
            else { Write-Warning "reg $($r.name) was not deleted (still '$now')."; $failed += "reg $($r.name) : delete FAILED (still '$now')" }
        }
    } elseif ($cur -ne $want) {
        Set-RegValue $r.path $r.name $want
        $now = Get-RegValue $r.path $r.name
        if ([string]$now -eq [string]$want) { $changes += "reg $($r.name) : $cur -> $want" }
        else { Write-Warning "reg $($r.name) did not take (now '$now', wanted '$want')."; $failed += "reg $($r.name) : FAILED ($cur -> wanted '$want', got '$now')" }
    }
}

if ($changes.Count -eq 0 -and $failed.Count -eq 0) {
    Write-Host 'nothing to change - settings already match the snapshot' -ForegroundColor Green
} else {
    if ($changes.Count) {
        Write-Host 'applied:' -ForegroundColor Green
        $changes | ForEach-Object { "  $_" }
    }
    if ($failed.Count) {
        Write-Host 'NOT applied (verify manually - see RECOVERY.md):' -ForegroundColor Red
        $failed | ForEach-Object { "  $_" }
    }
}

Write-Host ''
Write-Host 'state after restore:' -ForegroundColor Cyan
Show-ProtectionState
Write-Host ''
Write-Host 'Boot switches apply only after a reboot.' -ForegroundColor Yellow
Write-Host ''

$answer = Read-Host 'Reboot now? (Y/N)'
if ($answer -match '^[YyДд]') {
    Write-Host 'rebooting in 10 seconds...'
    Write-Host 'Run  shutdown /a  within 10 seconds to cancel.' -ForegroundColor Yellow
    shutdown /r /t 10 /c "protection restored"
} else {
    Write-Host 'Reboot later - the settings take effect only after a reboot.'
    Read-Host 'Press Enter to close'
}

# Non-zero exit when any write did not verify, so a caller can tell a clean
# restore from a partial one. Manual (double-click) use ignores this.
if ($failed.Count) { exit 2 }
