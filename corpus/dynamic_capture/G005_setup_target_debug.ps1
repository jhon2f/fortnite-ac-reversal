<#
    G005_setup_target_debug.ps1
    ---------------------------
    Enables Windows kernel debugging on the TARGET machine (the one
    running EasyAntiCheat_EOS.sys). Must be run elevated.

    Modes:
      -Mode Net   : over-the-wire kernel debug (preferred; host attaches
                    via kd.exe -k net:port=<port>,key=<key>).
      -Mode Local : local-kernel debug only (kd -kl; READ-ONLY, cannot
                    set breakpoints — included for inspection runs).

    REVERSAL
      G005_setup_target_debug.ps1 -Revert        # restore the previous
                                                   boot entry state.

    IRREVERSIBLE RISK
      None. All changes go into the current BCD boot entry's debug
      settings and can be fully rolled back with -Revert. A reboot is
      required for changes to take effect.

    ASSUME: this is a research VM (snapshot taken before running).
    Kernel debugging disables PatchGuard safety nets and allows
    unsigned driver load -- do not run on a production desktop.
#>
[CmdletBinding()]
param(
    [ValidateSet("Net","Local","Revert")] [string] $Mode = "Net",
    [string] $HostIp = "10.0.0.10",
    [int]    $Port   = 50000,
    [string] $KeyOut = "C:\Users\user\Downloads\eac\dynamic_capture\G005_debug_key.txt"
)

$ErrorActionPreference = "Stop"

function Require-Admin {
    $id = [System.Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object System.Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw "This script must be run from an elevated PowerShell."
    }
}

function New-DebugKey {
    # bcdedit key format: four 0-9a-z groups separated by dots.
    $rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
    $buf = New-Object byte[] 16
    $rng.GetBytes($buf)
    $groups = @()
    for ($i = 0; $i -lt 4; $i++) {
        $chunk = ($buf[($i*4)..($i*4+3)] | ForEach-Object { '{0:x2}' -f $_ }) -join ''
        # Trim to 8 alphanumeric chars; bcdedit accepts [0-9a-z]+.
        $groups += ($chunk.Substring(0,8))
    }
    return ($groups -join ".")
}

Require-Admin

switch ($Mode) {
    "Net" {
        $key = New-DebugKey
        Write-Host "[G005] Generated kernel-debug key:" -ForegroundColor Cyan
        Write-Host "    $key"
        $key | Out-File -FilePath $KeyOut -Encoding ascii -Force
        Write-Host "[G005] Key saved to $KeyOut"
        Write-Host "[G005] Backing up current BCD..." -ForegroundColor Cyan
        $bcdBackup = "C:\Users\user\Downloads\eac\dynamic_capture\G005_bcd_backup.bcd"
        bcdedit /export $bcdBackup | Out-Null
        Write-Host "[G005] BCD backup saved: $bcdBackup (restore with: bcdedit /import $bcdBackup)"
        Write-Host "[G005] Configuring net kernel debug..." -ForegroundColor Cyan
        bcdedit /dbgsettings net hostip:$HostIp port:$Port key:$key | Write-Host
        bcdedit /debug on | Write-Host
        Write-Host ""
        Write-Host "[G005] On the HOST machine, attach with:" -ForegroundColor Green
        Write-Host "    kd.exe -k net:port=$Port,key=$key"
        Write-Host ""
        Write-Host "[G005] REBOOT the target now, then launch EasyAntiCheat and the game."
        Write-Host "[G005] The host's kd will catch the initial break-in; press 'g' there to continue."
    }
    "Local" {
        Write-Host "[G005] Enabling LOCAL kernel debug (read-only; cannot set execution breakpoints)" -ForegroundColor Yellow
        bcdedit /debug on | Write-Host
        bcdedit /dbgsettings local | Write-Host
        Write-Host "[G005] Reboot required. After reboot, host-side command is:"
        Write-Host "    kd.exe -kl"
    }
    "Revert" {
        $bcdBackup = "C:\Users\user\Downloads\eac\dynamic_capture\G005_bcd_backup.bcd"
        if (Test-Path $bcdBackup) {
            Write-Host "[G005] Restoring BCD from $bcdBackup" -ForegroundColor Cyan
            bcdedit /import $bcdBackup | Write-Host
        } else {
            Write-Host "[G005] No backup found; disabling debug flag manually." -ForegroundColor Yellow
            bcdedit /debug off | Write-Host
        }
        Write-Host "[G005] Revert complete. Reboot to drop kernel debug."
    }
}
