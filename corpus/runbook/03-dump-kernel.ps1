#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Capture the EAC kernel driver from live memory.

.PARAMETER Method
    'MemProcFS' = mount live memory via WinPMEM and copy the driver (fast, may be detected).
    'CrashDump' = trigger a controlled bugcheck and use WER full dump (clean, needs reboot).

.PARAMETER OutDir
    Directory to write the driver dump.
#>

param(
    [ValidateSet('MemProcFS','CrashDump')]
    [string]$Method = 'MemProcFS',
    [string]$OutDir = (Join-Path (Join-Path (Join-Path $PSScriptRoot '..') 'tools') 'dumps\driver')
)

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$MpfsDir = Join-Path $EacDir 'tools\memprocfs'
$Mount = 'M'
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

if ($Method -eq 'MemProcFS') {
    $PmemSys = Join-Path $MpfsDir 'winpmem_x64.sys'
    if (!(Test-Path $PmemSys)) {
        Write-Error "WinPMEM driver not found: $PmemSys"
        exit 1
    }

    # Stop any existing MemProcFS mount
    $existing = Get-Process -Name 'MemProcFS' -ErrorAction SilentlyContinue
    if ($existing) {
        Write-Host "[*] Stopping existing MemProcFS process..."
        $existing | Stop-Process -Force
        Start-Sleep -Seconds 2
    }

    Write-Host "[*] Starting MemProcFS with WinPMEM driver..."
    Write-Host "    Device: PMEM://$PmemSys"
    Write-Host "    Mount:  ${Mount}:"
    $mpfs = Start-Process -FilePath (Join-Path $MpfsDir 'MemProcFS.exe') `
        -ArgumentList "-device","PMEM://$PmemSys","-mount","$Mount","-disable-python" `
        -PassThru

    Start-Sleep -Seconds 10

    $driverSrc = "${Mount}:\sys\drivers\EasyAntiCheat_EOS.sys"
    $driverDst = Join-Path $OutDir 'EasyAntiCheat_EOS_runtime.sys'

    if (Test-Path $driverSrc) {
        Copy-Item -Path $driverSrc -Destination $driverDst -Force
        Write-Host "[+] Driver copied to $driverDst"
    } else {
        Write-Warning "Driver not found at $driverSrc; MemProcFS may still be initializing or EAC driver not loaded."
        Write-Host "[*] Available paths under ${Mount}:\sys\drivers:"
        Get-ChildItem "${Mount}:\sys\drivers" -ErrorAction SilentlyContinue | Select-Object -First 20 | ForEach-Object { Write-Host "    $_" }
    }

    Write-Host "[*] Stopping MemProcFS..."
    Stop-Process -Id $mpfs.Id -Force -ErrorAction SilentlyContinue

} elseif ($Method -eq 'CrashDump') {
    Write-Host "[*] Crash-dump method selected."
    Write-Host "    1. Ensure 01-setup-wer.ps1 was run (LocalDumps configured)."
    Write-Host "    2. Download Sysinternals NotMyFault64.exe if not present."
    Write-Host "    3. Launch Fortnite and wait until EAC driver is loaded."
    Write-Host "    4. Run: NotMyFault64.exe /crash"
    Write-Host "    5. System reboots; collect C:\CrashDumps\MEMORY.DMP"
    Write-Host "    6. Analyze with WinDbg: .reload /f EasyAntiCheat_EOS.sys=<path>"

    $notMyFault = Join-Path $EacDir 'tools\NotMyFault64.exe'
    if (!(Test-Path $notMyFault)) {
        Write-Host "`n[!] NotMyFault64.exe not found at $notMyFault"
        Write-Host "    Download from: https://learn.microsoft.com/en-us/sysinternals/downloads/notmyfault"
        Write-Host "    Place it in tools\ and re-run this script."
    } else {
        Write-Host "`n[+] NotMyFault64.exe found. When ready, run:"
        Write-Host "    $notMyFault /crash"
    }
}

Write-Host "`n[+] Kernel dump step complete. Output: $OutDir"
