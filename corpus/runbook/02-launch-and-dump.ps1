#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Launch Fortnite, wait for EAC processes, and dump them with PE-sieve + Hollows Hunter.

.PARAMETER OutDir
    Directory to write dumps. Default: ..\tools\dumps

.PARAMETER LaunchPath
    Path to the EAC launcher. Default: Epic Games Fortnite EAC launcher.
#>

param(
    [string]$OutDir = (Join-Path (Join-Path $PSScriptRoot '..') 'tools\dumps'),
    [string]$LaunchPath = 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe'
)

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$PESieve = Join-Path $EacDir 'tools\pe-sieve64.exe'
$Hollows = Join-Path $EacDir 'tools\hollows_hunter64.exe'

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Wait-ForProcess($Name, $TimeoutSec = 120) {
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    while ($sw.Elapsed.TotalSeconds -lt $TimeoutSec) {
        $p = Get-Process -Name $Name -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($p) { return $p }
        Start-Sleep -Milliseconds 500
    }
    return $null
}

function Dump-Process($proc, $tool, $out) {
    $base = Join-Path $out $proc.ProcessName
    New-Item -ItemType Directory -Force -Path $base | Out-Null
    if ($tool -match 'pe-sieve') {
        & $tool /pid $proc.Id /dir "$base" /quiet
    } else {
        & $tool /pid $proc.Id /dir "$base" /quiet
    }
    Write-Host "    -> dumped $($proc.ProcessName) pid=$($proc.Id) with $(Split-Path $tool -Leaf)"
}

Write-Host "[*] Launching Fortnite EAC launcher..."
Write-Host "    $LaunchPath"
$procLauncher = Start-Process -FilePath $LaunchPath -ArgumentList '-epicapp=Fortnite','-epicenv=Prod','-EpicPortal' -PassThru

Write-Host "[*] Waiting for EAC/Fortnite processes..."
$Targets = @('FortniteClient-Win64-Shipping','FortniteLauncher','EasyAntiCheat_EOS')
$Seen = @{}
$Timeout = 180
$sw = [System.Diagnostics.Stopwatch]::StartNew()

while ($sw.Elapsed.TotalSeconds -lt $Timeout) {
    foreach ($name in $Targets) {
        $procs = Get-Process -Name $name -ErrorAction SilentlyContinue
        foreach ($p in $procs) {
            if (!$Seen.ContainsKey($p.Id)) {
                $Seen[$p.Id] = $true
                Write-Host "[+] Found $name pid=$($p.Id)"
                Dump-Process $p $PESieve $OutDir
                Dump-Process $p $Hollows $OutDir
            }
        }
    }
    Start-Sleep -Milliseconds 800
}

Write-Host "`n[+] User-mode dumps written to $OutDir"
Write-Host "[*] Fortnite is still running. Log in to lobby if you want full EAC initialization."
Write-Host "[*] Next step: run 03-dump-kernel.ps1 to capture the driver."
