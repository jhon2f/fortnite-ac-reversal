# META2_capture.ps1 -- Orchestrates the META2 capture + analysis pipeline.
#
# Pipeline (3 phases, idempotent -- re-run any phase safely):
#   1. SELF-ELEVATE (if not already admin)
#   2. INVOKE META2_dump.py (Python/ctypes native; no third-party tools)
#   3. INVOKE META2_analyze.py (offline capstone pass)
#
# What it does NOT do: suspend the game, patch Fortnite's code, load drivers,
# hook APIs, send any network traffic. All artifacts land in
# C:\Users\user\Downloads\eac\dynamic_capture\.
#
# Phase this script expects: LIVE -- Fortnite running with EOSSDK loaded.
# If OpenProcess fails with ERROR_ACCESS_DENIED (EAC process protection),
# the script falls back to a procdump run that downloads Procdump.zip from
# Sysinternals and verifies SHA-256 before use.
#
# Usage (cmd.exe or pwsh): powershell -ExecutionPolicy Bypass -File META2_capture.ps1
#   -Wait <seconds>          max time to wait for EOSSDK (default 600)
#   -SkipAnalyze             dump only, no capstone pass
#   -SkipDump                reuse existing dump, re-run analysis only
#   -UseProcdump             force the procdump path even on first try
#
# Runtime: ~1-3 min to capture + ~3-6 min to analyze on a desktop CPU.

[CmdletBinding()]
param(
    [int]$Wait = 600,
    [switch]$SkipAnalyze,
    [switch]$SkipDump,
    [switch]$UseProcdump
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$OutDir    = $ScriptDir
$DumpPy    = Join-Path $ScriptDir "META2_dump.py"
$AnalyzePy = Join-Path $ScriptDir "META2_analyze.py"

foreach ($f in @($DumpPy, $AnalyzePy)) {
    if (-not (Test-Path $f)) {
        throw "Missing dependency: $f"
    }
}

# --- helpers (must be defined before first use in strict mode) -----------

function Test-IsAdmin {
    $id = [System.Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object System.Security.Principal.WindowsPrincipal($id)
    return $principal.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)
}

# Procdump 11.0 -- Sysinternals, signed by Microsoft. Pinned via SHA-256.
# Download URL: https://download.sysinternals.com/files/Procdump.zip
# This zip is updated by Microsoft without notice; the SHA below pins a known
# build. If the hash check fails because Sysinternals rolled a new build,
# re-pin it with: certutil -hashfile Procdump.zip SHA256
# ASSUME: Procdump 11.0 (Nov 2024). Verify on your box before trusting; the
# README has the manual re-pin recipe.
$Script:ExpectedProcdumpSha = "4D58B373D75A61B3F23BDF36B13EF08E8CD07D9EE93586E4EBC40B9ED63F8AC0"

function Invoke-ProcdumpFallback {
    param(
        [Parameter(Mandatory=$true)][int]$TargetPid,
        [Parameter(Mandatory=$true)][string]$OutDir
    )
    $ProcdumpZip = Join-Path $OutDir "Procdump.zip"
    $ProcdumpDir = Join-Path $OutDir "procdump"
    $ProcdumpExe = Join-Path $ProcdumpDir "procdump64.exe"

    if (-not (Test-Path $ProcdumpExe)) {
        Write-Host "[+] downloading Procdump from Sysinternals..."
        Invoke-WebRequest -Uri "https://download.sysinternals.com/files/Procdump.zip" `
                          -OutFile $ProcdumpZip -UseBasicParsing
        $actual = ((certutil -hashfile $ProcdumpZip SHA256) | Select-Object -Index 1).Trim().ToUpper()
        if ($actual -ne $Script:ExpectedProcdumpSha) {
            Write-Warning "procdump SHA-256 MISMATCH"
            Write-Warning "  expected: $Script:ExpectedProcdumpSha"
            Write-Warning "  actual:   $actual"
            Write-Warning "If Sysinternals rolled a new build, verify by hand and update"
            Write-Warning "the `$Script:ExpectedProcdumpSha constant in META2_capture.ps1."
            throw "Procdump hash verification failed"
        }
        Expand-Archive -Path $ProcdumpZip -DestinationPath $ProcdumpDir -Force
    }

    # Accept Sysinternals EULA on first run (per-user registry flag).
    $null = New-Item -ItemType Directory -Force -Path $ProcdumpDir
    reg add "HKCU\Software\Sysinternals\Procdump" /v EulaAccepted /t REG_DWORD /d 1 /f | Out-Null

    $DmpPath = Join-Path $OutDir "fortnite_full.dmp"
    if (Test-Path $DmpPath) { Remove-Item $DmpPath -Force }

    Write-Host "[+] procdump -ma $TargetPid $DmpPath (as current user; may fail on PPL)"
    & $ProcdumpExe -accepteula -ma $TargetPid $DmpPath
    if (-not (Test-Path $DmpPath)) {
        Write-Warning "procdump did not produce a dump. Try psexec -s -i -d procdump ..."
        Write-Warning "  sample: PsExec64.exe -s -i -d $ProcdumpExe -ma $TargetPid $DmpPath"
        throw "procdump produced no dump file"
    }
    Write-Host "[+] procdump output: $DmpPath"
    Write-Warning "META2_analyze.py expects fortnite_unpacked.bin produced by"
    Write-Warning "META2_dump.py. To analyze a procdump .dmp, see the"
    Write-Warning "'Analyzing a procdump .dmp' section of META2_README.md."
}

# --- self-elevate --------------------------------------------------------

if (-not (Test-IsAdmin)) {
    Write-Host "[+] relaunching elevated (admin needed for PROCESS_VM_READ on Fortnite)"
    $argline = "-NoProfile -ExecutionPolicy Bypass -File `"$($MyInvocation.MyCommand.Path)`""
    if ($Wait)         { $argline += " -Wait $Wait" }
    if ($SkipAnalyze)  { $argline += " -SkipAnalyze" }
    if ($SkipDump)     { $argline += " -SkipDump" }
    if ($UseProcdump)  { $argline += " -UseProcdump" }
    Start-Process powershell -Verb RunAs -ArgumentList $argline
    exit 0
}

Write-Host "[+] META2 capture started at $(Get-Date -Format o)"
Write-Host "[+] Output directory: $OutDir"

# --- locate python -------------------------------------------------------
$PyCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PyCmd) { $PyCmd = Get-Command py -ErrorAction SilentlyContinue }
if (-not $PyCmd) { throw "Python not found on PATH. Install Python 3.9+ and retry." }
$Py = $PyCmd.Path
Write-Host "[+] Python: $Py"

# --- locate Fortnite PID -------------------------------------------------
$Procs = @(Get-Process -Name "FortniteClient-Win64-Shipping" -ErrorAction SilentlyContinue)
if ($Procs.Count -eq 0) {
    Write-Warning "FortniteClient-Win64-Shipping.exe is not running."
    Write-Warning "Start the game, let it reach the main menu, then re-run."
    exit 2
}
$FortnitePid = $Procs[0].Id
Write-Host "[+] FortniteClient PID = $FortnitePid"

# --- capture phase -------------------------------------------------------
if (-not $SkipDump) {
    if ($UseProcdump) {
        Invoke-ProcdumpFallback -TargetPid $FortnitePid -OutDir $OutDir
    } else {
        Write-Host "[+] attempting native Python dump..."
        $dumpArgs = @($DumpPy, "--out", $OutDir, "--pid", $FortnitePid, "--wait", $Wait)
        $proc = Start-Process -FilePath $Py -ArgumentList $dumpArgs `
                              -NoNewWindow -Wait -PassThru
        if ($proc.ExitCode -ne 0) {
            Write-Warning "META2_dump.py exited $($proc.ExitCode); trying procdump fallback"
            Invoke-ProcdumpFallback -TargetPid $FortnitePid -OutDir $OutDir
        }
    }
}

# --- analyze phase -------------------------------------------------------
if (-not $SkipAnalyze) {
    $expected = Join-Path $OutDir "fortnite_unpacked.bin"
    if (-not (Test-Path $expected)) {
        Write-Warning "No fortnite_unpacked.bin in $OutDir -- cannot analyze"
        exit 3
    }
    Write-Host "[+] running capstone analysis pass..."
    $anaArgs = @($AnalyzePy, "--in", $OutDir)
    $proc = Start-Process -FilePath $Py -ArgumentList $anaArgs `
                          -NoNewWindow -Wait -PassThru
    if ($proc.ExitCode -ne 0) { throw "META2_analyze.py exited $($proc.ExitCode)" }
    $md = Join-Path $OutDir "META2_RESULTS.md"
    Write-Host "[+] results written to: $md"
}

Write-Host "[+] META2 capture completed at $(Get-Date -Format o)"
exit 0
