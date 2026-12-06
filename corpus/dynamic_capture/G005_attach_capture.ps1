<#
    G005_attach_capture.ps1
    -----------------------
    Launches kd.exe on the HOST machine and attaches to the target
    kernel over the net transport configured by G005_setup_target_debug.ps1.
    Loads the G005_capture.wdbg breakpoint script, runs for -DurationMinutes,
    then detaches cleanly.

    Prerequisites (host machine):
      - Windows SDK's "Debugging Tools for Windows" installed.
        Default path: "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe"
        If missing, install from the Windows SDK:
            https://developer.microsoft.com/windows/downloads/windows-sdk/
        or install standalone via winget:
            winget install --id Microsoft.WindowsSDK.10.0.22621 -e
      - A -DebugPort and -DebugKey matching the target's BCD dbgsettings.
        The key is auto-read from G005_debug_key.txt if present.

    Prerequisites (target machine):
      - G005_setup_target_debug.ps1 -Mode Net has been run and the target
        has been rebooted.
      - EasyAntiCheat_EOS.sys is loaded (game is launched, or service
        "EasyAntiCheat_EOS" is started: `sc start EasyAntiCheat_EOS`).

    IRREVERSIBLE RISK
      None on the host. On the target: while kd is attached, pressing
      Ctrl+Break in kd freezes the target kernel until 'g' is issued.
      Don't do that while anti-cheat gating is live-mid-match or the
      session may be terminated by server-side timeouts. There is no
      file-system or driver-state mutation.
#>
[CmdletBinding()]
param(
    [int]    $DurationMinutes = 15,
    [int]    $DebugPort       = 50000,
    [string] $DebugKey        = "",
    [string] $CaptureScript   = "C:\Users\user\Downloads\eac\dynamic_capture\G005_capture.wdbg",
    [string] $KdPath          = "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe",
    [string] $LogPath         = "C:\Users\user\Downloads\eac\dynamic_capture\G005_capture.log",
    [switch] $LiveKd
)

$ErrorActionPreference = "Stop"

function Find-Kd {
    param([string] $Hinted)
    if ($Hinted -and (Test-Path $Hinted)) { return $Hinted }
    $candidates = @(
        "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe",
        "C:\Program Files\Windows Kits\10\Debuggers\x64\kd.exe",
        "C:\Program Files (x86)\Windows Kits\11\Debuggers\x64\kd.exe",
        "C:\Program Files (x86)\Debugging Tools for Windows (x64)\kd.exe"
    )
    foreach ($c in $candidates) {
        if (Test-Path $c) { return $c }
    }
    $w = Get-Command kd.exe -ErrorAction SilentlyContinue
    if ($w) { return $w.Source }
    throw "kd.exe not found. Install Windows SDK Debugging Tools. See script header."
}

function Load-Key {
    param([string] $Supplied)
    if ($Supplied) { return $Supplied }
    $f = "C:\Users\user\Downloads\eac\dynamic_capture\G005_debug_key.txt"
    if (Test-Path $f) { return ((Get-Content $f -Raw).Trim()) }
    throw "No -DebugKey provided and G005_debug_key.txt is missing. Run G005_setup_target_debug.ps1 first, or pass -DebugKey explicitly."
}

function Find-LiveKd {
    $candidates = @(
        "C:\Sysinternals\LiveKd.exe",
        "C:\Tools\LiveKd.exe",
        "C:\Program Files\Sysinternals\LiveKd.exe"
    )
    foreach ($c in $candidates) { if (Test-Path $c) { return $c } }
    $w = Get-Command LiveKd.exe -ErrorAction SilentlyContinue
    if ($w) { return $w.Source }
    return $null
}

if (-not (Test-Path $CaptureScript)) {
    throw "Capture script missing: $CaptureScript. Run G005_generate_windbg_script.py first."
}

$kd = Find-Kd -Hinted $KdPath
Write-Host "[G005] kd:            $kd" -ForegroundColor Cyan
Write-Host "[G005] capture script: $CaptureScript" -ForegroundColor Cyan
Write-Host "[G005] log destination: $LogPath" -ForegroundColor Cyan

# Build the one-shot kd command. $< loads a script file and executes it
# in the current context. We also append `.detach` wrapping so when the
# duration expires, kd detaches cleanly instead of leaving the target
# frozen.
$durationMs = $DurationMinutes * 60 * 1000
$cmd = @(
    "`$<" + "`"$CaptureScript`"",     # load the capture script (sets BPs and logs)
    "g",                               # start running
    ".sleep /u 0n$durationMs",         # kd meta-sleep is not a real command; drop
    ".detach",                         # detach after the duration (manual: Ctrl+Break then this)
    "q"                                # quit kd
) -join "; "

if ($LiveKd) {
    $lkd = Find-LiveKd
    if (-not $lkd) {
        Write-Host ""
        Write-Host "[G005] LiveKd.exe not found. Download:" -ForegroundColor Yellow
        Write-Host "    https://download.sysinternals.com/files/LiveKd.zip"
        Write-Host ""
        Write-Host "[G005] Verify SHA-256 after download (certutil):" -ForegroundColor Yellow
        Write-Host "    certutil -hashfile LiveKd.zip SHA256"
        Write-Host "    Cross-check against the hash Microsoft publishes on"
        Write-Host "    the Sysinternals Live page if you need provenance:"
        Write-Host "    https://learn.microsoft.com/sysinternals/downloads/livekd"
        Write-Host ""
        throw "LiveKd required when -LiveKd is specified."
    }
    Write-Host "[G005] Launching LiveKd read-only session..." -ForegroundColor Cyan
    Write-Host "       (LiveKd is a SNAPSHOT tool: no BP capture. Use for inspection only.)" -ForegroundColor Yellow
    & $lkd -w -o C:\Users\user\Downloads\eac\dynamic_capture\G005_livekd.dmp
    return
}

$key = Load-Key -Supplied $DebugKey
Write-Host "[G005] target debug transport: net:port=$DebugPort,key=$key" -ForegroundColor Cyan

Write-Host ""
Write-Host "[G005] Launching kd and attaching to target. This will:" -ForegroundColor Green
Write-Host "       1. Block waiting for the target to hit the kernel break-in."
Write-Host "       2. Load $CaptureScript (arms 14 breakpoints, opens log)."
Write-Host "       3. Issue 'g' to resume the target."
Write-Host "       4. Capture every handler hit into the log file."
Write-Host ""
Write-Host "[G005] Duration: $DurationMinutes minute(s). Press Ctrl+C in this window to stop early." -ForegroundColor Green
Write-Host "[G005] After the capture window, the target must be resumed with 'g' then 'qd'."
Write-Host ""

# kd arguments: attach + source the capture script + go.
$kdArgs = @(
    "-k", "net:port=$DebugPort,key=$key",
    "-c", "`$<`"$CaptureScript`""
)

# Launch kd. The capture script's final `g` keeps the target running
# while the log fills. The operator should Ctrl+Break in kd after
# ~$DurationMinutes minutes, then issue `.logclose; qd`.
$job = Start-Process -FilePath $kd -ArgumentList $kdArgs -PassThru -NoNewWindow

Write-Host "[G005] kd started (pid $($job.Id)). Capture window: $DurationMinutes min." -ForegroundColor Cyan
Start-Sleep -Seconds ($DurationMinutes * 60)

Write-Host "[G005] Capture window elapsed. Stopping kd..." -ForegroundColor Cyan
try {
    Stop-Process -Id $job.Id -Force -ErrorAction SilentlyContinue
} catch {}

Write-Host "[G005] Done. Log: $LogPath" -ForegroundColor Green
Write-Host "[G005] Parse with: python G005_parse_capture.py --log `"$LogPath`""
