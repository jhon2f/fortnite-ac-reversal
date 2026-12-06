# G028 — wait for EasyAntiCheat_EOSSys driver to enter RUNNING state, then
# dump the DACL on \Device\EasyAntiCheat_EOS by invoking G028_dump_dacl.py.
#
# Usage (from an elevated PowerShell — the script self-elevates if not):
#   .\G028_wait_and_capture.ps1
#       starts the launcher/game yourself, then waits up to 10 minutes
#   .\G028_wait_and_capture.ps1 -TimeoutSec 1800
#       wait up to 30 minutes
#   .\G028_wait_and_capture.ps1 -PollMs 500
#       poll twice a second instead of every 2 seconds
#   .\G028_wait_and_capture.ps1 -NoWait
#       skip the wait; dump immediately (use if the driver is already running)
#   .\G028_wait_and_capture.ps1 -PythonExe "C:\Python311\python.exe"
#       override python.exe lookup
#
# Everything lands in the directory this script lives in.

[CmdletBinding()]
param(
    [int]    $TimeoutSec = 600,
    [int]    $PollMs     = 2000,
    [switch] $NoWait,
    [string] $PythonExe,
    [string] $ServiceName = "EasyAntiCheat_EOSSys"
)

$ErrorActionPreference = "Stop"
$here      = Split-Path -Parent $MyInvocation.MyCommand.Path
$script    = Join-Path $here "G028_dump_dacl.py"
$stamp     = Get-Date -Format "yyyyMMdd_HHmmss"
$transcript = Join-Path $here "G028_session_$stamp.log"

# ---- self-elevate ------------------------------------------------------------

$isAdmin = ([Security.Principal.WindowsPrincipal] `
            [Security.Principal.WindowsIdentity]::GetCurrent() `
           ).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    $argv = @(
        "-NoProfile", "-ExecutionPolicy", "Bypass",
        "-File", "`"$($MyInvocation.MyCommand.Path)`"",
        "-TimeoutSec", $TimeoutSec, "-PollMs", $PollMs,
        "-ServiceName", "`"$ServiceName`""
    )
    if ($NoWait)     { $argv += "-NoWait" }
    if ($PythonExe)  { $argv += @("-PythonExe", "`"$PythonExe`"") }
    Write-Host "[G028] Not elevated — relaunching as Administrator…"
    Start-Process -FilePath "powershell.exe" -ArgumentList $argv -Verb RunAs
    exit 0
}

Start-Transcript -Path $transcript -Force | Out-Null
try {

Write-Host "[G028] running elevated as $([Environment]::UserName) on $([Environment]::MachineName)"
Write-Host "[G028] output dir : $here"
Write-Host "[G028] python     : will resolve below"
Write-Host "[G028] script     : $script"
Write-Host "[G028] service    : $ServiceName"
Write-Host "[G028] transcript : $transcript"
Write-Host ""

if (-not (Test-Path $script)) {
    throw "G028_dump_dacl.py not found at $script"
}

# ---- resolve python ----------------------------------------------------------

function Resolve-Python {
    param([string]$Override)
    if ($Override) {
        if (-not (Test-Path $Override)) { throw "PythonExe override does not exist: $Override" }
        return $Override
    }
    $candidates = @()
    $cmd = Get-Command "python.exe" -ErrorAction SilentlyContinue
    if ($cmd) { $candidates += $cmd.Source }
    $cmd = Get-Command "py.exe" -ErrorAction SilentlyContinue
    if ($cmd) { $candidates += $cmd.Source }
    # Common install locations
    $candidates += @(
        "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe",
        "C:\Python312\python.exe", "C:\Python311\python.exe",
        "C:\Python310\python.exe"
    )
    foreach ($c in $candidates) {
        if ($c -and (Test-Path $c)) { return $c }
    }
    throw "No Python interpreter found. Pass -PythonExe <path>."
}

$python = Resolve-Python -Override $PythonExe
Write-Host "[G028] using python at $python"

# ---- wait for driver ---------------------------------------------------------

function Get-DriverState {
    param([string]$Name)
    $raw = & sc.exe query $Name 2>&1
    $rc  = $LASTEXITCODE
    if ($rc -ne 0) {
        return @{ Installed = $false; State = $null; Raw = $raw; ExitCode = $rc }
    }
    $stateLine = ($raw | Select-String -Pattern "^\s*STATE\s*:\s*(\d+)\s+(\w+)").Matches
    if ($stateLine.Count -gt 0) {
        $num  = [int] $stateLine[0].Groups[1].Value
        $name = $stateLine[0].Groups[2].Value
        return @{ Installed = $true; State = $name; StateNum = $num; Raw = $raw; ExitCode = 0 }
    }
    return @{ Installed = $true; State = "UNKNOWN"; Raw = $raw; ExitCode = 0 }
}

if (-not $NoWait) {
    Write-Host ""
    Write-Host "[G028] waiting up to $TimeoutSec s for $ServiceName to enter RUNNING state…"
    Write-Host "[G028] (start your game / EAC launcher now if it isn't up already)"
    $deadline = (Get-Date).AddSeconds($TimeoutSec)
    $last = ""
    while ((Get-Date) -lt $deadline) {
        $st = Get-DriverState -Name $ServiceName
        $tag = if (-not $st.Installed) { "NOT_INSTALLED" } else { $st.State }
        if ($tag -ne $last) {
            Write-Host ("[G028] {0:HH:mm:ss}  state = {1}" -f (Get-Date), $tag)
            $last = $tag
        }
        if ($st.Installed -and $st.State -eq "RUNNING") {
            Write-Host "[G028] driver is RUNNING — proceeding to dump."
            break
        }
        Start-Sleep -Milliseconds $PollMs
    }
    $st = Get-DriverState -Name $ServiceName
    if (-not ($st.Installed -and $st.State -eq "RUNNING")) {
        Write-Warning "[G028] driver did not reach RUNNING within $TimeoutSec s (final state = $($st.State))."
        Write-Warning "[G028] running the dump anyway so the per-path error codes land in the report."
    }
} else {
    Write-Host "[G028] -NoWait set — skipping the service poll."
}

# ---- fingerprint the live driver --------------------------------------------

Write-Host ""
Write-Host "[G028] driverquery snapshot (filtered):"
& driverquery.exe /v /fo list 2>$null |
    Select-String -Pattern "EasyAntiCheat_EOS" -Context 0,10 |
    ForEach-Object { $_.Line; $_.Context.PostContext } |
    Out-String | Write-Host

Write-Host "[G028] sc query $ServiceName:"
& sc.exe query $ServiceName 2>&1 | Write-Host
Write-Host ""
Write-Host "[G028] sc qc $ServiceName:"
& sc.exe qc $ServiceName 2>&1 | Write-Host
Write-Host ""

# ---- run the dumper ----------------------------------------------------------

Write-Host "[G028] running $python $script `"$here`""
& $python $script $here
$pyRc = $LASTEXITCODE
Write-Host ""
Write-Host "[G028] python exit code = $pyRc"

if ($pyRc -eq 0) {
    $latest = Get-ChildItem -Path $here -Filter "G028_dacl_*.txt" |
                Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($latest) {
        Write-Host ""
        Write-Host "[G028] latest text report: $($latest.FullName)"
    }
}

} finally {
    Stop-Transcript | Out-Null
    Write-Host ""
    Write-Host "[G028] transcript at $transcript"
    Write-Host "[G028] press any key to exit…"
    try { [void][Console]::ReadKey($true) } catch { Start-Sleep -Seconds 3 }
}
