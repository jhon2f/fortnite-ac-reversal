# G023_probe_matrix.ps1
#
# EAC detection-vector probe matrix -- dynamic capture harness.
#
# This script fires FIVE benign surrogate probes against known EAC
# detection surfaces and records what the EAC telemetry pipeline
# (anticheatlauncher.log, service.log, ETW kernel traces) emits.
#
# Probes (sourced from ATTACK_TREE_DETECTION_MODEL.md):
#   P1 -- random-name + known-name kernel-service-DB entry  (adll D3
#         driver-name blacklist / error_forbidden_driver path)
#   P2 -- OpenProcess(PROCESS_VM_READ) handle on game pid   (driver D4d
#         ObReg classification: audit-only per CORRECTIONS.md)
#   P3 -- NtAllocateVirtualMemory on self 0x1000 RW         (stub D2
#         slot 0 arbitration)
#   P4 -- NtReadVirtualMemory one page from game base       (stub D2
#         slot 1 hybrid allow/veto/synth)
#   P5 -- NtQuerySystemInformation(SystemKernelDebuggerInformation)
#         + NtQueryInformationProcess(ProcessDebugPort)     (adll D13
#         anti-debug + driver KdDebuggerEnabled test)
#
# Policy:
#   - writes ONLY under this script's directory
#   - zero network calls
#   - zero bytes sent to disk outside the output dir
#   - P1 reversal: sc delete runs unconditionally in finally{}
#   - P5 is READ ONLY: no bcdedit mutation unless the maintainer passes -EnableDebugOptIn
#     AND confirms a prompt; the counter-step is printed and must be run
#     by the maintainer if he reboots before we do.
#
# the maintainer-safety:
#   - admin required (exits with code 2 if not elevated)
#   - multiplayer warning gate; -IAmInPrivateOrOffline suppresses it
#     and MUST be set to run the probes during a game session
#
# Run:
#   powershell -ExecutionPolicy Bypass -File G023_probe_matrix.ps1
#   powershell -ExecutionPolicy Bypass -File G023_probe_matrix.ps1 -IAmInPrivateOrOffline
#   powershell -ExecutionPolicy Bypass -File G023_probe_matrix.ps1 -SkipETW -SkipP1
#
# Output:
#   <scriptdir>\output\G023_<timestamp>\results.json  <-- authoritative
#   <scriptdir>\output\G023_<timestamp>\*.etl .xml .log .txt .json

[CmdletBinding()]
param(
    [string] $Python                 = "",
    [switch] $IAmInPrivateOrOffline,
    [switch] $SkipETW,
    [switch] $SkipP1,
    [switch] $SkipP2,
    [switch] $SkipP3,
    [switch] $SkipP4,
    [switch] $SkipP5,
    [switch] $EnableDebugOptIn,
    [int]    $P1WaitSeconds          = 30,
    [string] $GameProcess            = "FortniteClient-Win64-Shipping_EAC_EOS.exe",
    [string] $GameImageBase          = "0x140000000",
    [string] $AnticheatLauncherLog   = "$env:APPDATA\EasyAntiCheat\prod-fn\<32-hex-EAC-cache-token>\anticheatlauncher.log",
    [string] $ServiceLog             = "$env:APPDATA\EasyAntiCheat\service.log"
)

$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $here

# ========================================================================
# 0. Admin check + output dir
# ========================================================================

$id   = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$prin = New-Object System.Security.Principal.WindowsPrincipal($id)
$isAdmin = $prin.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    # Use Write-Host, not Write-Error: ErrorActionPreference=Stop would
    # turn Write-Error into a terminating exception and the explicit
    # exit code below would never fire.
    Write-Host "[G023] This script MUST run elevated (sc.exe + logman + NtQuerySystemInformation need admin). Re-run from an elevated PowerShell." -ForegroundColor Red
    exit 2
}

$ts = Get-Date -Format "yyyyMMdd_HHmmss"
$outRoot = Join-Path $here "output"
$outDir  = Join-Path $outRoot "G023_$ts"
New-Item -Force -ItemType Directory $outDir | Out-Null

function Log { param($msg) Write-Host "[G023] $msg" }

Log "working dir : $here"
Log "output dir  : $outDir"

# ========================================================================
# 1. Multiplayer warning gate
# ========================================================================

if (-not $IAmInPrivateOrOffline) {
    Write-Host ""
    Write-Host "============================================================" -ForegroundColor Yellow
    Write-Host " WARNING: This probe matrix fires surrogate behaviors that    " -ForegroundColor Yellow
    Write-Host " EAC treats as cheat telemetry events. It will NOT cheat and  " -ForegroundColor Yellow
    Write-Host " will NOT alter game memory, but it WILL exercise detection   " -ForegroundColor Yellow
    Write-Host " vectors that could flag an account if run against a live    " -ForegroundColor Yellow
    Write-Host " multiplayer session. DO NOT run this while connected to a   " -ForegroundColor Yellow
    Write-Host " ranked / matchmaking server. Use Private match, Creative    " -ForegroundColor Yellow
    Write-Host " mode, or quit to main menu first.                            " -ForegroundColor Yellow
    Write-Host "                                                              " -ForegroundColor Yellow
    Write-Host " Re-run with -IAmInPrivateOrOffline to confirm and continue. " -ForegroundColor Yellow
    Write-Host "============================================================" -ForegroundColor Yellow
    Write-Host ""
    exit 3
}

# ========================================================================
# 2. Resolve Python interpreter
# ========================================================================

function Resolve-Python {
    param([string] $hint)
    if ($hint) {
        if (Test-Path -LiteralPath $hint) { return $hint }
        Write-Warning "[G023] -Python hint not found: $hint"
    }
    $p  = (Get-Command python.exe -ErrorAction SilentlyContinue)
    if ($p)  { return $p.Source }
    $py = (Get-Command py.exe     -ErrorAction SilentlyContinue)
    if ($py) { return $py.Source }
    throw "[G023] No python.exe or py.exe on PATH. Install from https://www.python.org/downloads/windows/ or pass -Python <absolute path>."
}

$pyExe = Resolve-Python $Python
Log "python      : $pyExe"

$coreScript = Join-Path $here "G023_probe_core.py"
if (-not (Test-Path -LiteralPath $coreScript)) {
    throw "[G023] G023_probe_core.py not found next to the orchestrator."
}

function Invoke-ProbeCore {
    param([Parameter(Mandatory)] [string] $SubCmd,
          [string[]] $Extra = @())
    $args = @($coreScript, $SubCmd) + $Extra
    $raw = & $pyExe @args 2>&1
    $code = $LASTEXITCODE
    $joined = ($raw -join "`n").Trim()
    if ($code -ne 0 -and -not $joined) {
        return [pscustomobject]@{ ok = $false; error = "no_output"; exit = $code }
    }
    try {
        return ($joined | ConvertFrom-Json)
    } catch {
        return [pscustomobject]@{
            ok = $false; error = "non_json_output"; raw = $joined; exit = $code
        }
    }
}

# ========================================================================
# 3. Preflight snapshot
# ========================================================================

Log "capturing preflight snapshot ..."

function Get-FileLen {
    param([string] $path)
    if (Test-Path -LiteralPath $path) { return (Get-Item -LiteralPath $path).Length }
    return 0
}

function Copy-LogTail {
    # Copy new bytes of $path since offset $preLen to $dest; returns post length.
    param([string] $path, [long] $preLen, [string] $dest)
    if (-not (Test-Path -LiteralPath $path)) { return 0 }
    $post = (Get-Item -LiteralPath $path).Length
    if ($post -lt $preLen) {
        # file rotated/truncated -- copy whole new file
        Copy-Item -LiteralPath $path -Destination $dest -Force
        return $post
    }
    if ($post -eq $preLen) {
        # nothing new; create empty marker
        "" | Out-File -Encoding utf8 -LiteralPath $dest
        return $post
    }
    $stream = [System.IO.File]::Open($path, 'Open', 'Read', 'ReadWrite')
    try {
        $null = $stream.Seek($preLen, 'Begin')
        $read = $post - $preLen
        $buf = New-Object byte[] $read
        $n = $stream.Read($buf, 0, $read)
        if ($n -gt 0) {
            # $buf[0..($n-1)] indexing would fire a descending range if $n==0
            # ( 0..-1 means 0,-1 in PS5 -> two elements ). Guard first.
            $slice = New-Object byte[] $n
            [Array]::Copy($buf, 0, $slice, 0, $n)
            [System.IO.File]::WriteAllBytes($dest, $slice)
        } else {
            [System.IO.File]::WriteAllBytes($dest, @())
        }
    } finally { $stream.Dispose() }
    return $post
}

$preSnap = [ordered]@{
    timestamp_utc    = (Get-Date).ToUniversalTime().ToString("o")
    hostname         = $env:COMPUTERNAME
    user             = $env:USERNAME
    win_build        = (Get-CimInstance Win32_OperatingSystem).BuildNumber
    anticheat_log    = $AnticheatLauncherLog
    anticheat_len    = Get-FileLen $AnticheatLauncherLog
    service_log      = $ServiceLog
    service_len      = Get-FileLen $ServiceLog
    eac_svc_state    = (sc.exe query EasyAntiCheat_EOS 2>&1 | Select-String -Pattern "STATE\s*:\s*(\d+)\s+(\w+)" | ForEach-Object { $_.Matches[0].Groups[2].Value }) -join ","
}

# Driver list (equivalent of adll's EnumDeviceDrivers)
$preDrivers = driverquery.exe /nh /fo csv 2>$null | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "driver_list_pre.csv")
$preServices = sc.exe query type= driver state= all 2>$null | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "service_list_pre.txt")

$selfModulesPre = Invoke-ProbeCore -SubCmd "enum_modules"
$selfModulesPre | ConvertTo-Json -Depth 5 | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "modules_self_pre.json")

$debugPre = Invoke-ProbeCore -SubCmd "probe_debug"
$debugPre | ConvertTo-Json -Depth 5 | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "debug_state_pre.json")

# Locate game pid (may be absent)
$gameHits = Invoke-ProbeCore -SubCmd "find_proc" -Extra @($GameProcess)
$gamePid = $null
if ($gameHits.ok -and $gameHits.hits -and $gameHits.hits.Count -gt 0) {
    $gamePid = [int]$gameHits.hits[0].pid
}
$preSnap["game_process_name"] = $GameProcess
$preSnap["game_pid"]          = $gamePid
Log "game pid    : $(if ($gamePid) { $gamePid } else { '<not running>' })"

$preSnap | ConvertTo-Json -Depth 5 | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "pre_snapshot.json")

# ========================================================================
# 4. ETW start
# ========================================================================

$etwName = "G023_$ts"
$etwFile = Join-Path $outDir "etw_all.etl"
$etwStarted = $false

if (-not $SkipETW) {
    # Providers: Kernel-Process, Kernel-Registry, Kernel-File.
    # Keywords 0xffffffffffffffff, level 0xff -- everything.
    Log "starting ETW trace '$etwName' -> $etwFile"
    $null = logman.exe create trace $etwName -o "$etwFile" -ets -nb 16 256 -bs 1024 2>&1
    $null = logman.exe update trace $etwName -p "{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}" 0xffffffffffffffff 0xff -ets 2>&1
    $null = logman.exe update trace $etwName -p "{70EB4F03-C1DE-4F73-A051-33D13D5413BD}" 0xffffffffffffffff 0xff -ets 2>&1
    $null = logman.exe update trace $etwName -p "{EDD08927-9CC4-4E65-B970-C2560FB5C289}" 0xffffffffffffffff 0xff -ets 2>&1
    $etwStarted = $true
    Start-Sleep -Milliseconds 300
}

# ========================================================================
# 5. Per-probe pre/post log diff helper
# ========================================================================

function Capture-LogDelta {
    param([string] $label,
          [long]   $preAcLen,
          [long]   $preSvcLen)
    $acDelta  = Join-Path $outDir "anticheatlauncher_delta_$label.log"
    $svcDelta = Join-Path $outDir "service_delta_$label.log"
    $acPost  = Copy-LogTail $AnticheatLauncherLog $preAcLen  $acDelta
    $svcPost = Copy-LogTail $ServiceLog           $preSvcLen $svcDelta
    $acText  = if (Test-Path -LiteralPath $acDelta)  { (Get-Content -LiteralPath $acDelta  -Raw) } else { "" }
    $svcText = if (Test-Path -LiteralPath $svcDelta) { (Get-Content -LiteralPath $svcDelta -Raw) } else { "" }
    return [pscustomobject]@{
        anticheatlauncher_post_len = $acPost
        service_post_len           = $svcPost
        anticheatlauncher_delta    = $acText
        service_delta              = $svcText
        anticheatlauncher_bytes    = ($acPost  - $preAcLen)
        service_bytes              = ($svcPost - $preSvcLen)
    }
}

# ========================================================================
# 6. Run probes
# ========================================================================

$results = [ordered]@{
    pre     = $preSnap
    probes  = [ordered]@{}
    post    = [ordered]@{}
}

# ---------- P1: service-registry driver surrogate -----------------------

if (-not $SkipP1) {
    Log "P1: service-registry driver surrogate (adll D3 preflight)"
    $preAc  = Get-FileLen $AnticheatLauncherLog
    $preSvc = Get-FileLen $ServiceLog

    # Random-name surrogate + known-blacklist name surrogate.
    # We register KERNEL services pointing at an existing *signed* driver
    # (null.sys), so the entries are inert -- Windows will refuse to start
    # them without test-signing mode, so no driver loads, no DSE violation.
    $rnd = -join ((48..57) + (97..122) | Get-Random -Count 12 | ForEach-Object { [char]$_ })
    $probeName = "G023probe$rnd"
    $blacklistName = "WinPmem"  # entry #10 in DETECTION_driver_blacklist.md

    $binPath = "C:\Windows\System32\drivers\null.sys"
    if (-not (Test-Path -LiteralPath $binPath)) { $binPath = "C:\Windows\System32\null.sys" }

    $plantedProbe = $false
    $plantedBlk   = $false
    $conflictBlk  = $false

    try {
        # Avoid colliding with an existing WinPmem service if present.
        $existing = (sc.exe query $blacklistName 2>&1) -join "`n"
        if ($existing -match "SERVICE_NAME:\s+$blacklistName") {
            $conflictBlk = $true
            Log "  P1 note: service '$blacklistName' already exists; will NOT touch it"
        }

        $r1 = sc.exe create $probeName type= kernel binPath= $binPath start= disabled 2>&1
        $plantedProbe = ($LASTEXITCODE -eq 0)
        Log "  sc create $probeName -> exit=$LASTEXITCODE"

        if (-not $conflictBlk) {
            $r2 = sc.exe create $blacklistName type= kernel binPath= $binPath start= disabled 2>&1
            $plantedBlk = ($LASTEXITCODE -eq 0)
            Log "  sc create $blacklistName -> exit=$LASTEXITCODE"
        }

        Log "  waiting $P1WaitSeconds s for EAC preflight / telemetry to tick ..."
        Start-Sleep -Seconds $P1WaitSeconds

        $delta = Capture-LogDelta "P1" $preAc $preSvc
        $hitForbidden = $delta.anticheatlauncher_delta -match "error_forbidden_driver"
        $hitUnrecog   = $delta.anticheatlauncher_delta -match "error_unrecognized_blacklisted_driver"
        $hitBlkName   = $delta.anticheatlauncher_delta -match [regex]::Escape($blacklistName)
        $hitProbeName = $delta.anticheatlauncher_delta -match [regex]::Escape($probeName)

        $results.probes["P1_driver_service_db"] = [ordered]@{
            surface                    = "D3 adll preflight driver-name blacklist (28 entries)"
            random_name                = $probeName
            blacklist_name             = $blacklistName
            blacklist_preexisted       = $conflictBlk
            planted_probe              = $plantedProbe
            planted_blacklist          = $plantedBlk
            wait_seconds               = $P1WaitSeconds
            delta                      = $delta
            saw_error_forbidden_driver = [bool]$hitForbidden
            saw_error_unrecognized     = [bool]$hitUnrecog
            saw_blacklist_name_in_log  = [bool]$hitBlkName
            saw_probe_name_in_log      = [bool]$hitProbeName
            interpretation             = if (-not $gamePid) {
                "Fortnite not running -- adll preflight did not execute during this window. Launch Fortnite (private/offline) between a start-of-P1 and a long -P1WaitSeconds to catch the preflight scan."
            } elseif ($hitForbidden -or $hitUnrecog) {
                "adll preflight fired on at least one of the surrogate entries. Either the preflight enumerates the service registry, OR Windows auto-loaded the signed null.sys under the surrogate name (verify with 'sc query')."
            } else {
                "No adll preflight hit during the window. Hypothesis holds: preflight enumerates ONLY loaded drivers via EnumDeviceDrivers (DETECTION_driver_blacklist.md Sec 5), not the service registry."
            }
        }
    } finally {
        if ($plantedProbe) { $null = sc.exe delete $probeName 2>&1; Log "  sc delete $probeName -> exit=$LASTEXITCODE" }
        if ($plantedBlk -and -not $conflictBlk) { $null = sc.exe delete $blacklistName 2>&1; Log "  sc delete $blacklistName -> exit=$LASTEXITCODE" }
    }
} else {
    Log "P1 skipped (-SkipP1)"
    $results.probes["P1_driver_service_db"] = [ordered]@{ skipped = $true }
}

# ---------- P2: OpenProcess PROCESS_VM_READ ----------------------------

if (-not $SkipP2) {
    if (-not $gamePid) {
        Log "P2 skipped: game not running"
        $results.probes["P2_openprocess_vm_read"] = [ordered]@{
            skipped = $true
            reason  = "game_not_running"
            surface = "D4d ObReg PsProcessType classification"
        }
    } else {
        Log "P2: OpenProcess PROCESS_VM_READ on pid $gamePid (D4d classification)"
        $preAc  = Get-FileLen $AnticheatLauncherLog
        $preSvc = Get-FileLen $ServiceLog
        $p2 = Invoke-ProbeCore -SubCmd "probe_open" -Extra @("--pid", "$gamePid")
        Start-Sleep -Milliseconds 500
        $delta = Capture-LogDelta "P2" $preAc $preSvc
        $results.probes["P2_openprocess_vm_read"] = [ordered]@{
            surface = "D4d ObReg PsProcessType classification (audit-only per CORRECTIONS.md Sec 4)"
            core    = $p2
            delta   = $delta
            interpretation = if ($p2.handle_valid) {
                "Handle returned non-null (as predicted). D4d callback fired as audit telemetry only -- the ObReg callback did not strip PROCESS_VM_READ. Any NtReadVirtualMemory that follows will land on D2 slot 1 in the stub (see P4)."
            } else {
                "Handle NULL (NT status $($p2.last_error)). D4d is stripping access rights contrary to CORRECTIONS.md Sec 4 -- re-verify the callback body."
            }
        }
    }
} else {
    Log "P2 skipped (-SkipP2)"
    $results.probes["P2_openprocess_vm_read"] = [ordered]@{ skipped = $true }
}

# ---------- P3: NtAllocateVirtualMemory self ---------------------------

if (-not $SkipP3) {
    Log "P3: NtAllocateVirtualMemory self (stub D2 slot 0)"
    $preAc  = Get-FileLen $AnticheatLauncherLog
    $preSvc = Get-FileLen $ServiceLog
    $p3 = Invoke-ProbeCore -SubCmd "probe_alloc"
    Start-Sleep -Milliseconds 500
    $delta = Capture-LogDelta "P3" $preAc $preSvc
    $results.probes["P3_ntallocatevirtualmemory_self"] = [ordered]@{
        surface = "D2 stub trampoline slot 0 (NtAllocateVirtualMemory hook; EAC_USERMODE_STUB_ALL_TRAMPOLINES.md Slot 0)"
        core    = $p3
        delta   = $delta
        interpretation = if ($p3.eac_usermode_stub_loaded) {
            "eac_usermode_*.dll IS mapped in the probe process -- the alloc passed through the hook trampoline. 0x00000000 status means arbitration allowed. Check ETW Kernel-Process for the IOCTL side-trip."
        } else {
            "eac_usermode_*.dll is NOT in the probe process -- the Nt* call went raw to ntdll. To exercise the hook, launch the probe process as a child of Fortnite (e.g. via Frida spawn) or inject the stub manually. Without injection, this probe only confirms the hook does NOT fire on uninjected processes."
        }
    }
} else {
    Log "P3 skipped (-SkipP3)"
    $results.probes["P3_ntallocatevirtualmemory_self"] = [ordered]@{ skipped = $true }
}

# ---------- P4: NtReadVirtualMemory from game base ---------------------

if (-not $SkipP4) {
    if (-not $gamePid) {
        Log "P4 skipped: game not running"
        $results.probes["P4_ntreadvirtualmemory_game"] = [ordered]@{
            skipped = $true
            reason  = "game_not_running"
            surface = "D2 stub trampoline slot 1"
        }
    } else {
        Log "P4: NtReadVirtualMemory one page from $GameImageBase on pid $gamePid (stub D2 slot 1)"
        $preAc  = Get-FileLen $AnticheatLauncherLog
        $preSvc = Get-FileLen $ServiceLog
        $p4 = Invoke-ProbeCore -SubCmd "probe_read" -Extra @(
            "--pid", "$gamePid", "--va", "$GameImageBase", "--len", "4096")
        Start-Sleep -Milliseconds 500
        $delta = Capture-LogDelta "P4" $preAc $preSvc
        $results.probes["P4_ntreadvirtualmemory_game"] = [ordered]@{
            surface = "D2 stub trampoline slot 1 (NtReadVirtualMemory hybrid allow/veto/synth; EAC_USERMODE_STUB_ALL_TRAMPOLINES.md Slot 1)"
            core    = $p4
            delta   = $delta
            interpretation = switch ($p4.interpretation) {
                "synth_return_zero"       { "SYNTH-RETURN path hit. The stub allowed the call to return 0x1000 bytes of zeroes rather than real game memory -- matches Family-B hybrid behavior." }
                "raw_read_mz_dos_header"  { "RAW READ succeeded with an 'MZ' DOS header at the base. Stub is NOT present in probe process; call hit ntdll directly. Cross-check modules_self_pre.json / modules_self_post.json for stub presence." }
                "raw_read_nonzero_noMZ"   { "Raw read returned non-zero data but no MZ signature. Either VA off-image base or raw syscall returned middle-of-image bytes. Check head_hex_first64." }
                "access_denied_veto"      { "VETO path hit. Call returned STATUS_ACCESS_DENIED -- stub (or driver ObReg callback) blocked the read." }
                default                   { "Other NT error code $($p4.status). See core.status_decimal." }
            }
        }
    }
} else {
    Log "P4 skipped (-SkipP4)"
    $results.probes["P4_ntreadvirtualmemory_game"] = [ordered]@{ skipped = $true }
}

# ---------- P5: KdDebuggerEnabled read-only + opt-in mutation ---------

if (-not $SkipP5) {
    Log "P5: KernelDebuggerInformation / ProcessDebugPort (read-only)"
    $p5 = Invoke-ProbeCore -SubCmd "probe_debug"
    $bcdRaw = (bcdedit.exe /enum '{current}' 2>&1) -join "`n"
    $debugFlag = ($bcdRaw -match "(?m)^debug\s+(\w+)") -and ($Matches[1] -ieq "Yes")

    $mutatedBcd = $false
    if ($EnableDebugOptIn) {
        Write-Host ""
        Write-Host "============================================================" -ForegroundColor Red
        Write-Host " OPT-IN: -EnableDebugOptIn is set.                          " -ForegroundColor Red
        Write-Host " This will run `bcdedit /debug on` and `/dbgsettings local` " -ForegroundColor Red
        Write-Host " which flips KernelDebuggerEnabled to True AFTER THE NEXT   " -ForegroundColor Red
        Write-Host " REBOOT. EAC will refuse to launch while the flag is set.  " -ForegroundColor Red
        Write-Host "                                                            " -ForegroundColor Red
        Write-Host " REVERSAL (do this before re-launching Fortnite):           " -ForegroundColor Red
        Write-Host "   bcdedit.exe /debug off                                   " -ForegroundColor Red
        Write-Host "   bcdedit.exe /dbgsettings serial debugport:1 baudrate:115200" -ForegroundColor Red
        Write-Host "   shutdown /r /t 0                                         " -ForegroundColor Red
        Write-Host "============================================================" -ForegroundColor Red
        $yn = Read-Host "Type EXACTLY 'yes-flip-the-flag' to proceed"
        if ($yn -eq "yes-flip-the-flag") {
            $null = bcdedit.exe /debug on 2>&1
            $null = bcdedit.exe /dbgsettings local 2>&1
            $mutatedBcd = $true
            Log "  bcdedit /debug on applied. REBOOT REQUIRED for flag to take effect. REMEMBER TO RUN 'bcdedit /debug off' AFTER."
        } else {
            Log "  opt-in not confirmed -- bcdedit NOT modified."
        }
    }

    $results.probes["P5_kernel_debug_probe"] = [ordered]@{
        surface                 = "D13 adll anti-debug + driver KdDebuggerEnabled test"
        core                    = $p5
        bcdedit_debug_flag      = $debugFlag
        bcdedit_mutated         = $mutatedBcd
        bcdedit_raw             = $bcdRaw
        reversal_command        = "bcdedit.exe /debug off && bcdedit.exe /dbgsettings serial debugport:1 baudrate:115200 && shutdown /r /t 0"
        interpretation          = if ($p5.SystemKernelDebuggerInformation.KernelDebuggerEnabled -or $p5.ProcessDebugPort.value_nonzero) {
            "Debug surface already active. EAC preflight would emit error_debugger / error_kernel_debug on next launch."
        } else {
            "Clean: KernelDebuggerEnabled=False, ProcessDebugPort=0. EAC preflight would NOT emit a debugger error. To exercise the detection path, pass -EnableDebugOptIn + reboot (then run the reversal command)."
        }
    }
} else {
    Log "P5 skipped (-SkipP5)"
    $results.probes["P5_kernel_debug_probe"] = [ordered]@{ skipped = $true }
}

# ========================================================================
# 7. Post snapshot + ETW stop + tracerpt
# ========================================================================

Log "capturing post snapshot ..."
$selfModulesPost = Invoke-ProbeCore -SubCmd "enum_modules"
$selfModulesPost | ConvertTo-Json -Depth 5 | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "modules_self_post.json")

$postSnap = [ordered]@{
    anticheat_len_post = Get-FileLen $AnticheatLauncherLog
    service_len_post   = Get-FileLen $ServiceLog
    eac_svc_state_post = (sc.exe query EasyAntiCheat_EOS 2>&1 | Select-String -Pattern "STATE\s*:\s*(\d+)\s+(\w+)" | ForEach-Object { $_.Matches[0].Groups[2].Value }) -join ","
}

driverquery.exe /nh /fo csv 2>$null | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "driver_list_post.csv")
sc.exe query type= driver state= all 2>$null | Out-File -Encoding utf8 -LiteralPath (Join-Path $outDir "service_list_post.txt")

if ($etwStarted) {
    Log "stopping ETW trace '$etwName'"
    $null = logman.exe stop $etwName -ets 2>&1
    Start-Sleep -Milliseconds 400
    $xml = Join-Path $outDir "etw_all.xml"
    $null = tracerpt.exe "$etwFile" -o "$xml" -of XML -y 2>&1
    if (Test-Path -LiteralPath $xml) {
        $postSnap["etw_xml"]   = $xml
        $postSnap["etw_xml_len"] = (Get-Item -LiteralPath $xml).Length
    }
    $postSnap["etw_etl"] = $etwFile
    $postSnap["etw_etl_len"] = if (Test-Path -LiteralPath $etwFile) { (Get-Item -LiteralPath $etwFile).Length } else { 0 }
}

$results.post = $postSnap

# ========================================================================
# 8. Final write + summary
# ========================================================================

$resultsPath = Join-Path $outDir "results.json"
$results | ConvertTo-Json -Depth 20 | Out-File -Encoding utf8 -LiteralPath $resultsPath

Log ""
Log "==== G023 probe matrix summary ===="
foreach ($k in $results.probes.Keys) {
    $p = $results.probes[$k]
    if ($p.skipped) {
        Log "  $k : SKIPPED $(if ($p.reason) { "($($p.reason))" } else { '' })"
    } else {
        $interp = ""
        if ($p.interpretation) { $interp = $p.interpretation.Substring(0, [Math]::Min(100, $p.interpretation.Length)) + "..." }
        Log "  $k"
        Log "      $interp"
    }
}
Log ""
Log "results : $resultsPath"
Log "outdir  : $outDir"
Log "done."
exit 0
