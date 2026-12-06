# Shared helpers: record the machine's protection settings, restore them exactly.
# Nothing here guesses "stock" values - restore replays the saved snapshot.

$script:BcdValues = @('hypervisorlaunchtype', 'vsmlaunchtype')
$script:RegValues = @(
    @{ Path = 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard'; Name = 'EnableVirtualizationBasedSecurity' },
    @{ Path = 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity'; Name = 'Enabled' },
    @{ Path = 'HKLM:\SYSTEM\CurrentControlSet\Control\LSA'; Name = 'LsaCfgFlags' },
    @{ Path = 'HKLM:\SYSTEM\CurrentControlSet\Control\CI\Config'; Name = 'VulnerableDriverBlocklistEnable' }
)

function Get-BcdValue([string]$name) {
    $out = & bcdedit /enum '{current}' 2>$null
    foreach ($line in $out) {
        $m = [regex]::Match($line, '^\s*' + [regex]::Escape($name) + '\s+(\S+)\s*$')
        if ($m.Success) { return $m.Groups[1].Value }
    }
    return $null
}
function Set-BcdValue([string]$name, [string]$value) {
    & bcdedit /set '{current}' $name $value | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Warning ("bcdedit /set $name $value reported failure (exit $LASTEXITCODE); the setting may not have been written.")
    }
}
function Remove-BcdValue([string]$name) {
    & bcdedit /deletevalue '{current}' $name 2>$null | Out-Null
}
function Get-RegValue([string]$path, [string]$name) {
    $p = Get-ItemProperty -Path $path -Name $name -ErrorAction SilentlyContinue
    if ($null -eq $p) { return $null }
    return $p.$name
}
function Set-RegValue([string]$path, [string]$name, $value) {
    if (-not (Test-Path $path)) { New-Item -Path $path -Force | Out-Null }
    New-ItemProperty -Path $path -Name $name -PropertyType DWord -Value $value -Force | Out-Null
}
function Remove-RegValue([string]$path, [string]$name) {
    Remove-ItemProperty -Path $path -Name $name -ErrorAction SilentlyContinue
}

function New-ProtectionSnapshot([string]$path) {
    $bcd = @{}
    foreach ($n in $script:BcdValues) { $bcd[$n] = Get-BcdValue $n }
    $reg = @()
    foreach ($r in $script:RegValues) {
        $reg += [pscustomobject]@{ path = $r.Path; name = $r.Name; exists = ($null -ne (Get-RegValue $r.Path $r.Name)); value = (Get-RegValue $r.Path $r.Name) }
    }
    $snap = [pscustomobject]@{
        created_utc = [DateTime]::UtcNow.ToString('o')
        computer    = $env:COMPUTERNAME
        bcd         = $bcd
        registry    = $reg
    }
    $dir = Split-Path -Parent $path
    if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    $snap | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $path -Encoding UTF8
    return $snap
}

function Read-ProtectionSnapshot([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return $null }
    try { return (Get-Content -LiteralPath $path -Raw | ConvertFrom-Json) } catch { return $null }
}

function Show-ProtectionState {
    foreach ($n in $script:BcdValues) {
        $v = Get-BcdValue $n
        if ($null -eq $v) { "bcd  $n : (absent)" } else { "bcd  $n : $v" }
    }
    foreach ($r in $script:RegValues) {
        $v = Get-RegValue $r.Path $r.Name
        $short = ($r.Path -replace '^HKLM:\\SYSTEM\\CurrentControlSet\\Control\\', '') + '\' + $r.Name
        if ($null -eq $v) { "reg  $short : (absent)" } else { "reg  $short : $v" }
    }
}

# NOTE: restore logic lives inline in 3-RESTORE.ps1 because it needs the
# hardware gate (never re-enable VBS/hypervisor on a machine that cannot run
# them). A generic Restore-ProtectionSnapshot used to live here but had no gate
# and no callers, so it was removed to stop the two copies from drifting apart.

function Test-VirtualizationHardware {
    # Only used to warn: VBS cannot work without CPU virtualization in firmware.
    $cpu = Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $cpu) { return $null }
    return [bool]$cpu.VirtualizationFirmwareEnabled
}

function Test-ProtectionActive {
    # True when the machine currently shows ANY protection signal on. 1-PREPARE
    # uses this so a second run (before 3-RESTORE) does not save the already-
    # disabled state over a good baseline and make restore a no-op.
    $hv = Get-BcdValue 'hypervisorlaunchtype'
    if ($hv -and $hv -notmatch '^off$') { return $true }
    if ([int](Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard' 'EnableVirtualizationBasedSecurity') -ne 0) { return $true }
    if ([int](Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity' 'Enabled') -ne 0) { return $true }
    $lsa = Get-RegValue 'HKLM:\SYSTEM\CurrentControlSet\Control\LSA' 'LsaCfgFlags'
    if ($null -ne $lsa -and [int]$lsa -ne 0) { return $true }
    return $false
}
