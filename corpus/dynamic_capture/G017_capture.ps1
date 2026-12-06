# G017_capture.ps1
# Windows-native orchestrator for the G017 EOSSDK AntiCheat API trace.
# Bootstraps Frida (pip install only; no admin required for the pip step
# under a user Python), waits for Fortnite, then hands off to the Python
# controller which writes the .jsonl.
#
# Policy: writes only under this directory. No network calls apart from
# `pip install frida frida-tools` on first run.
#
# Run:
#   powershell -ExecutionPolicy Bypass -File G017_capture.ps1
#   powershell -ExecutionPolicy Bypass -File G017_capture.ps1 -SkipWait
#   powershell -ExecutionPolicy Bypass -File G017_capture.ps1 -Python "C:\Program Files\Python311\python.exe"

[CmdletBinding()]
param(
    [string] $Python   = "",
    [string] $OutFile  = "",
    [switch] $SkipWait,
    [switch] $Quiet,
    [int]    $WaitSeconds = 300
)

$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $here

Write-Host "[G017] dir: $here"

# ---- 1. Resolve a Python interpreter --------------------------------------
function Resolve-Python {
    param([string] $hint)
    if ($hint) {
        if (Test-Path -LiteralPath $hint) { return $hint }
        Write-Warning "[G017] -Python hint not found: $hint"
    }
    # Prefer py.exe launcher if present (official recommendation)
    $py = (Get-Command py.exe -ErrorAction SilentlyContinue)
    if ($py) { return $py.Source }
    $p  = (Get-Command python.exe -ErrorAction SilentlyContinue)
    if ($p)  { return $p.Source }
    throw "[G017] No python.exe or py.exe on PATH. Install Python 3.9+ from https://www.python.org/downloads/windows/ or pass -Python <path>."
}

$pyExe = Resolve-Python $Python
Write-Host "[G017] using python: $pyExe"

# ---- 2. Ensure Frida is available -----------------------------------------
$fridaCheck = & $pyExe -c "import frida, sys; print(frida.__version__)" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[G017] frida not installed, running: pip install frida frida-tools"
    & $pyExe -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "[G017] pip upgrade failed" }
    & $pyExe -m pip install frida frida-tools
    if ($LASTEXITCODE -ne 0) { throw "[G017] pip install frida failed" }
    $fridaCheck = & $pyExe -c "import frida; print(frida.__version__)" 2>&1
    if ($LASTEXITCODE -ne 0) { throw "[G017] frida still not importable: $fridaCheck" }
}
Write-Host "[G017] frida version: $fridaCheck"

# ---- 3. Detect admin (Frida needs admin to attach to a game running as
# admin or protected by EAC's kernel driver). Warn-only.
$id   = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$prin = New-Object System.Security.Principal.WindowsPrincipal($id)
$isAdmin = $prin.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Warning "[G017] not running as Administrator. Frida attach to Fortnite will likely fail. Re-run from an elevated PowerShell."
}

# ---- 4. Wait for Fortnite -------------------------------------------------
$targets = @(
    "FortniteClient-Win64-Shipping_EAC_EOS",
    "FortniteClient-Win64-Shipping",
    "FortniteLauncher"
)

function Find-FortniteProc {
    foreach ($n in $targets) {
        $proc = Get-Process -Name $n -ErrorAction SilentlyContinue
        if ($proc) { return $proc | Select-Object -First 1 }
    }
    return $null
}

if (-not $SkipWait) {
    $proc = Find-FortniteProc
    if (-not $proc) {
        Write-Host "[G017] Fortnite not running. Waiting up to $WaitSeconds s. Launch Fortnite now."
        $deadline = (Get-Date).AddSeconds($WaitSeconds)
        while ((Get-Date) -lt $deadline) {
            Start-Sleep -Milliseconds 1000
            $proc = Find-FortniteProc
            if ($proc) { break }
        }
    }
    if (-not $proc) { throw "[G017] timed out waiting for Fortnite." }
    Write-Host "[G017] found $($proc.ProcessName) (pid=$($proc.Id))"
    # Give EAC/EOS a moment to finish loading EOSSDK before we attach.
    Start-Sleep -Seconds 3
}

# ---- 5. Build Python args and launch --------------------------------------
$pyArgs = @("G017_capture.py")
if ($OutFile) { $pyArgs += @("--out", $OutFile) }
if ($Quiet)   { $pyArgs += "--quiet" }

Write-Host "[G017] launching controller: $pyExe $($pyArgs -join ' ')"
& $pyExe @pyArgs
$code = $LASTEXITCODE
Write-Host "[G017] controller exit code: $code"
exit $code
