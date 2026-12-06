<#
    META9_capture_policy_probe.ps1
    ------------------------------
    META9 -- Active server-policy probe.

    Captures the live config/policy blob that the EAC service and
    anticheat-launcher bootstrapper fetch from Epic's CDN before the
    game reaches the SystemConfigSanctionCheck phase at ready-up.

    Static reverse of these binaries only gets you to ~70-80% -- the
    URL template, the response schema, and the signed module cache
    (`easyanticheat_x64.eac` + `.metadata`) are all produced AT RUNTIME.
    This script hangs three independent taps on that runtime path:

      1. Schannel-bypass plaintext tap:
           netsh trace scenario=InternetClient
             + WinINet-Capture ETW provider
             (A70FF94F-570B-4979-BA5C-E59C9FEAB61B)
             + WinINet, WinHttp, WebIO, Schannel-Events providers
         These providers fire events with the HTTP request+response
         *before* and *after* Schannel encrypts them, so we obtain
         plaintext even though EAC pins its own TLS chain. Native,
         reversible, no cert install, no proxy.

      2. Ciphertext tap (pktmon TCP/UDP 443) with SSLKEYLOGFILE set
         in the current shell. Any child of this shell that honours
         SSLKEYLOGFILE (CEF-based Epic launcher, libcurl built with
         OpenSSL, Go runtime, Node) will emit master secrets we can
         later decrypt with tshark. The EAC *service* itself uses
         Schannel and will NOT emit keys here -- hence tap #1 exists.

      3. Filesystem-delta tap: SHA-256 the current
         `%APPDATA%\EasyAntiCheat\prod-fn\<deployment>\easyanticheat_x64.eac`
         and `.metadata` before the probe, copy them aside, then after
         the probe diff the bytes. Any change is server-pushed content
         (either a new signed module or an updated metadata blob -- the
         metadata blob is exactly the server policy we are hunting).

      4. Log-anchor tap: tail the live
         `anticheatlauncher.log` for the phase strings that gate ready-
         up:
            "Connecting to URL: https://modules-cdn.eac-prod..."
            "Connect result: No error (0) Response Code: ..."
            "Easy Anti-Cheat successfully loaded in-game"
            "Launcher finished with: 301"
         When each fires, we timestamp it. The capture window closes
         automatically ~15 s after the "loaded in-game" line unless
         -NoAutoStop is passed.

    All artifacts are written under
      C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>\
    Nothing persists outside that directory. No registry edits, no CA
    install, no service modifications.

    Reversibility:
      - `netsh trace stop`     runs in the always-execute cleanup.
      - `pktmon stop; pktmon reset` runs in the always-execute cleanup.
      - If the script is killed mid-run, run
          netsh trace stop
          pktmon stop
          pktmon reset
        manually. That restores system state fully.

    Verified on this host (2026-12-05):
      - EasyAntiCheat deployment:
          %APPDATA%\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\
      - Live launcher log line format (sample from this host):
          [09:24:06:460] [Windows] [EAC Bootstrapper] [Info]
          Connecting to URL: https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/win64
      - tshark :  C:\Program Files\Wireshark\tshark.exe
      - pktmon :  %SystemRoot%\System32\pktmon.exe  (native)
      - netsh  :  %SystemRoot%\System32\netsh.exe    (native)

    Requires: Administrator (netsh + pktmon).
#>

[CmdletBinding()]
param(
    [string]$CaptureRoot   = 'C:\Users\user\Downloads\eac\dynamic_capture\captures',
    [string]$EacCacheRoot  = (Join-Path $env:APPDATA 'EasyAntiCheat'),
    [string]$ProductId     = 'prod-fn',
    [string]$DeploymentId  = '',    # auto-detected if blank
    [int]$DurationSeconds  = 0,     # 0 = run until phase anchor completes or user hits ENTER
    [int]$PostAnchorWait   = 15,    # seconds to keep capturing after "loaded in-game"
    [switch]$NoAutoStop,            # ignore phase-anchor auto stop
    [switch]$SkipPktmon,            # skip the ciphertext tap (useful if pktmon driver absent)
    [switch]$SkipNetsh              # skip the plaintext tap (useful if netsh trace is already running)
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

# -----------------------------------------------------------------------------
#  helpers
# -----------------------------------------------------------------------------

function Say($msg) {
    Write-Host ("[META9 {0}] {1}" -f (Get-Date -Format 'HH:mm:ss.fff'), $msg)
}

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'META9: must run elevated (netsh trace + pktmon both require Admin).'
    }
}

function Sha256 {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return $null }
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $Path).Hash.ToLower()
}

function Resolve-Deployment {
    param([string]$Product, [string]$Cache)
    $prodDir = Join-Path $Cache $Product
    if (-not (Test-Path -LiteralPath $prodDir)) {
        throw "META9: EAC cache dir not found: $prodDir  (has the game ever been launched?)"
    }
    $children = Get-ChildItem -LiteralPath $prodDir -Directory
    if ($children.Count -eq 0) {
        throw "META9: no deployment dirs under $prodDir"
    }
    # If exactly one, use it. Else require explicit -DeploymentId.
    if ($children.Count -eq 1) { return $children[0].Name }
    throw "META9: multiple deployments under $prodDir ; pass -DeploymentId <guid>."
}

# -----------------------------------------------------------------------------
#  preflight
# -----------------------------------------------------------------------------

Require-Admin

if (-not $DeploymentId) {
    $DeploymentId = Resolve-Deployment -Product $ProductId -Cache $EacCacheRoot
}
$deployDir = Join-Path (Join-Path $EacCacheRoot $ProductId) $DeploymentId
if (-not (Test-Path -LiteralPath $deployDir)) {
    throw "META9: deployment dir not found: $deployDir"
}

$launcherLog = Join-Path $deployDir 'anticheatlauncher.log'
$signedEac   = Join-Path $deployDir 'easyanticheat_x64.eac'
$metaBlob    = Join-Path $deployDir 'easyanticheat_x64.eac.metadata'

$sessionId   = (Get-Date -Format 'yyyyMMdd_HHmmss') + '_META9'
$sessionDir  = Join-Path $CaptureRoot $sessionId
$artifactsDir= Join-Path $sessionDir 'artifacts'
$baselineDir = Join-Path $sessionDir 'baseline'
$postDir     = Join-Path $sessionDir 'post_run'
$null = New-Item -ItemType Directory -Path $artifactsDir -Force
$null = New-Item -ItemType Directory -Path $baselineDir  -Force
$null = New-Item -ItemType Directory -Path $postDir      -Force

$etlNet     = Join-Path $sessionDir 'wininet.etl'
$etlPkt     = Join-Path $sessionDir 'pktmon.etl'
$pcapng     = Join-Path $sessionDir 'pktmon.pcapng'
$keylog     = Join-Path $sessionDir 'sslkeylog.txt'
$meta       = Join-Path $sessionDir 'session.json'
$logfile    = Join-Path $sessionDir 'META9.log'
$anchorsCsv = Join-Path $sessionDir 'phase_anchors.csv'

$tshark = 'C:\Program Files\Wireshark\tshark.exe'
if (-not (Test-Path -LiteralPath $tshark)) {
    Write-Warning "META9: tshark.exe not found at $tshark. Capture will still run; run META9_extract_policy_blob.py separately once tshark is installed."
    $tshark = $null
}

Start-Transcript -Path $logfile -Append | Out-Null
Say "session dir      : $sessionDir"
Say "deployment       : $DeploymentId"
Say "launcher log     : $launcherLog"
Say "signed module    : $signedEac"
Say "metadata blob    : $metaBlob"

# -----------------------------------------------------------------------------
#  tap #3 -- filesystem-delta baseline
# -----------------------------------------------------------------------------

$baseline = [ordered]@{
    signed_eac_hash = $null
    signed_eac_size = $null
    metadata_hash   = $null
    metadata_size   = $null
    log_size        = $null
}
if (Test-Path -LiteralPath $signedEac) {
    Copy-Item -LiteralPath $signedEac -Destination (Join-Path $baselineDir 'easyanticheat_x64.eac') -Force
    $baseline.signed_eac_hash = Sha256 $signedEac
    $baseline.signed_eac_size = (Get-Item -LiteralPath $signedEac).Length
    Say ("baseline signed_eac sha256 {0} size {1}" -f $baseline.signed_eac_hash, $baseline.signed_eac_size)
}
if (Test-Path -LiteralPath $metaBlob) {
    Copy-Item -LiteralPath $metaBlob -Destination (Join-Path $baselineDir 'easyanticheat_x64.eac.metadata') -Force
    $baseline.metadata_hash = Sha256 $metaBlob
    $baseline.metadata_size = (Get-Item -LiteralPath $metaBlob).Length
    Say ("baseline metadata   sha256 {0} size {1}" -f $baseline.metadata_hash, $baseline.metadata_size)
}
if (Test-Path -LiteralPath $launcherLog) {
    $baseline.log_size = (Get-Item -LiteralPath $launcherLog).Length
    Say ("baseline log size {0}" -f $baseline.log_size)
} else {
    Say "note: launcher log does not yet exist -- will appear when EAC bootstrapper runs"
}

# -----------------------------------------------------------------------------
#  SSLKEYLOGFILE in-process (for ciphertext-tap decryption via children)
# -----------------------------------------------------------------------------

Set-Content -LiteralPath $keylog -Value '# NSS Key Log Format v1' -Encoding ASCII
$env:SSLKEYLOGFILE = $keylog
Say "SSLKEYLOGFILE set to $keylog (inherited by children of THIS shell only)"

# -----------------------------------------------------------------------------
#  tap #1 -- Schannel-bypass plaintext (netsh trace / WinINet-Capture)
# -----------------------------------------------------------------------------

$providers = @(
    '{A70FF94F-570B-4979-BA5C-E59C9FEAB61B}',  # WinINet-Capture (plaintext HTTP bodies)
    '{43D1A55C-76D6-4F7E-995C-64C711E5CAFE}',  # WinINet
    '{7D44233D-3055-4B9C-BA64-0D47CA40A232}',  # WinHttp
    '{50B3E73C-9370-461D-BB9F-26F32D68887D}',  # WebIO
    '{91CC1150-71AA-47E2-AE18-C96E61736B6F}'   # Schannel-Events (handshake metadata)
) -join ','

$netshStarted = $false
if (-not $SkipNetsh) {
    Say "starting netsh trace -> $etlNet"
    $netshArgs = @(
        'trace','start',
        'scenario=InternetClient',
        'capture=yes',
        'report=no',
        "tracefile=$etlNet",
        'maxSize=1024',
        'overwrite=yes',
        "provider=$providers"
    )
    $out = & netsh @netshArgs 2>&1
    $out | Tee-Object -FilePath (Join-Path $sessionDir 'netsh_start.log') | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Say ("netsh trace start FAILED (exit {0}) -- continuing without plaintext tap" -f $LASTEXITCODE)
    } else {
        $netshStarted = $true
        Say 'netsh trace started'
    }
}

# -----------------------------------------------------------------------------
#  tap #2 -- pktmon ciphertext
# -----------------------------------------------------------------------------

$pktmonStarted = $false
if (-not $SkipPktmon) {
    Say 'resetting pktmon state'
    & pktmon reset 2>&1 | Out-Null
    Say 'adding pktmon filter: TCP 443'
    & pktmon filter add 'META9_tls'  -t TCP -p 443 2>&1 | Out-Null
    Say 'adding pktmon filter: UDP 443 (QUIC)'
    & pktmon filter add 'META9_quic' -t UDP -p 443 2>&1 | Out-Null
    Say "starting pktmon capture -> $etlPkt"
    & pktmon start --capture --pkt-size 0 --file-name $etlPkt --comp all 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        $pktmonStarted = $true
        Say 'pktmon started'
    } else {
        Say ("pktmon start FAILED (exit {0}) -- continuing without ciphertext tap" -f $LASTEXITCODE)
    }
}

# -----------------------------------------------------------------------------
#  tap #4 -- phase-anchor tail (background)
# -----------------------------------------------------------------------------

# Phase anchor regexes (ordered by expected arrival).
$anchorRegexes = @(
    @{ name = 'policy_fetch_start';  regex = 'Connecting to URL:\s+(?<url>https?://\S+)' }
    @{ name = 'policy_fetch_result'; regex = 'Connect result:\s+(?<result>[^,]+?)\s+Response Code:\s+(?<code>\d+)' }
    @{ name = 'module_loaded';       regex = 'Easy Anti-Cheat successfully loaded in-game' }
    @{ name = 'launcher_finished';   regex = 'Launcher finished with:\s*(?<code>\d+)' }
    @{ name = 'readyup_error';       regex = '(?i)SystemConfigSanctionNotMet|error_system_configuration' }
)

# Write header to anchor CSV
'timestamp_utc,anchor,match' | Set-Content -LiteralPath $anchorsCsv -Encoding UTF8

# Launch tail as a background job so we can also accept Ctrl+C / ENTER on main thread.
$tailJob = Start-Job -ScriptBlock {
    param($log, $csv, $startAtOffset, $regexes)
    while (-not (Test-Path -LiteralPath $log)) { Start-Sleep -Milliseconds 500 }
    $fs = [IO.File]::Open($log, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
    try {
        if ($startAtOffset -gt 0 -and $startAtOffset -lt $fs.Length) {
            $fs.Seek($startAtOffset, [IO.SeekOrigin]::Begin) | Out-Null
        } else {
            $fs.Seek(0, [IO.SeekOrigin]::End) | Out-Null
        }
        $sr = New-Object IO.StreamReader($fs)
        while ($true) {
            $line = $sr.ReadLine()
            if ($null -eq $line) { Start-Sleep -Milliseconds 200; continue }
            foreach ($rx in $regexes) {
                if ($line -match $rx.regex) {
                    $ts = (Get-Date).ToUniversalTime().ToString('o')
                    $escaped = ($line -replace '"','""')
                    Add-Content -LiteralPath $csv -Value ('{0},{1},"{2}"' -f $ts, $rx.name, $escaped) -Encoding UTF8
                }
            }
        }
    } finally { $sr.Dispose(); $fs.Dispose() }
} -ArgumentList $launcherLog, $anchorsCsv, ([int64]($baseline.log_size | ForEach-Object { if ($_ -eq $null) { 0 } else { $_ } })), $anchorRegexes

Say "phase-anchor tail job started (id $($tailJob.Id))"

# -----------------------------------------------------------------------------
#  session metadata
# -----------------------------------------------------------------------------

$sessionMeta = [ordered]@{
    gap_id        = 'META9'
    tool          = 'META9_capture_policy_probe.ps1'
    session_id    = $sessionId
    started_utc   = (Get-Date).ToUniversalTime().ToString('o')
    deployment_id = $DeploymentId
    product_id    = $ProductId
    cache_root    = $EacCacheRoot
    deploy_dir    = $deployDir
    launcher_log  = $launcherLog
    signed_eac    = $signedEac
    metadata_blob = $metaBlob
    sslkeylogfile = $keylog
    netsh_etl     = $etlNet
    pktmon_etl    = $etlPkt
    pktmon_pcap   = $pcapng
    netsh_started = $netshStarted
    pktmon_started= $pktmonStarted
    baseline      = $baseline
    host          = $env:COMPUTERNAME
    user          = $env:USERNAME
    providers     = $providers -split ','
}
$sessionMeta | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $meta -Encoding UTF8

# -----------------------------------------------------------------------------
#  the actual capture window
# -----------------------------------------------------------------------------

Say ''
Say '*** CAPTURE ACTIVE ***'
Say ''
Say 'Next steps (do these in order):'
Say '  1. Open Epic Games Launcher'
Say '  2. Click PLAY on Fortnite (or any EAC-protected title using this deployment)'
Say '  3. Wait for the anti-cheat launcher window to appear / splash screen'
Say '  4. If the game would normally hit ready-up / matchmaking, let it get there'
Say ''
Say "This window will auto-stop ~$PostAnchorWait s after it sees 'module_loaded'"
Say "    (unless -NoAutoStop or -DurationSeconds is set)."
Say "Manual stop: press ENTER."
Say ''

$startWall = Get-Date
$stopNow   = $false
$seenModuleLoaded = $false
$moduleLoadedAt   = $null

while (-not $stopNow) {
    # 1. Manual duration cap
    if ($DurationSeconds -gt 0) {
        $elapsed = ((Get-Date) - $startWall).TotalSeconds
        if ($elapsed -ge $DurationSeconds) {
            Say "duration cap reached ($DurationSeconds s)"; break
        }
    }

    # 2. Check anchor CSV (grows via tail job)
    if (Test-Path -LiteralPath $anchorsCsv) {
        $csvContent = Get-Content -LiteralPath $anchorsCsv -ErrorAction SilentlyContinue
        if ($csvContent) {
            foreach ($row in $csvContent) {
                if ($row -match '^\d.*,module_loaded,') {
                    if (-not $seenModuleLoaded) {
                        $seenModuleLoaded = $true
                        $moduleLoadedAt   = Get-Date
                        Say '**** module_loaded anchor fired ****'
                    }
                }
            }
        }
    }

    # 3. Auto-stop after PostAnchorWait seconds past module_loaded
    if ($seenModuleLoaded -and -not $NoAutoStop) {
        $sinceLoaded = ((Get-Date) - $moduleLoadedAt).TotalSeconds
        if ($sinceLoaded -ge $PostAnchorWait) {
            Say ("auto-stop: {0} s elapsed since module_loaded" -f [int]$sinceLoaded)
            break
        }
    }

    # 4. Non-blocking ENTER key check (silently skipped if host has no console input).
    try {
        if ([Console]::KeyAvailable) {
            $k = [Console]::ReadKey($true)
            if ($k.Key -eq 'Enter') { Say 'ENTER received -- stopping capture'; break }
        }
    } catch [System.InvalidOperationException] {
        # Non-interactive host (ISE / VS Code terminal). Rely on DurationSeconds or auto-stop.
    }

    Start-Sleep -Milliseconds 400
}

# -----------------------------------------------------------------------------
#  always-execute cleanup / tap tear-down
# -----------------------------------------------------------------------------

Say ''
Say 'tearing down taps...'
try {
    if ($netshStarted) {
        Say 'stopping netsh trace (this can take 10-30s to finalise)...'
        & netsh trace stop 2>&1 | Tee-Object -FilePath (Join-Path $sessionDir 'netsh_stop.log') | Out-Null
    }
} catch { Say ("netsh trace stop WARN: {0}" -f $_.Exception.Message) }

try {
    if ($pktmonStarted) {
        Say 'stopping pktmon...'
        & pktmon stop 2>&1 | Out-Null
        Say 'resetting pktmon filter list...'
        & pktmon reset 2>&1 | Out-Null
    }
} catch { Say ("pktmon stop WARN: {0}" -f $_.Exception.Message) }

try {
    if ($tailJob) {
        Stop-Job -Job $tailJob -ErrorAction SilentlyContinue
        Receive-Job -Job $tailJob -ErrorAction SilentlyContinue | Out-Null
        Remove-Job -Job $tailJob -Force -ErrorAction SilentlyContinue
    }
} catch { }

# -----------------------------------------------------------------------------
#  post-run snapshot
# -----------------------------------------------------------------------------

$post = [ordered]@{
    signed_eac_hash = $null
    signed_eac_size = $null
    metadata_hash   = $null
    metadata_size   = $null
    log_size        = $null
}
if (Test-Path -LiteralPath $signedEac) {
    Copy-Item -LiteralPath $signedEac -Destination (Join-Path $postDir 'easyanticheat_x64.eac') -Force
    $post.signed_eac_hash = Sha256 $signedEac
    $post.signed_eac_size = (Get-Item -LiteralPath $signedEac).Length
}
if (Test-Path -LiteralPath $metaBlob) {
    Copy-Item -LiteralPath $metaBlob -Destination (Join-Path $postDir 'easyanticheat_x64.eac.metadata') -Force
    $post.metadata_hash = Sha256 $metaBlob
    $post.metadata_size = (Get-Item -LiteralPath $metaBlob).Length
}
if (Test-Path -LiteralPath $launcherLog) {
    $post.log_size = (Get-Item -LiteralPath $launcherLog).Length
    # Slice out just the lines that were appended during our window.
    $fs = [IO.File]::Open($launcherLog, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
    try {
        if ($baseline.log_size -and $baseline.log_size -lt $fs.Length) {
            $fs.Seek([int64]$baseline.log_size, [IO.SeekOrigin]::Begin) | Out-Null
        }
        $delta = (New-Object IO.StreamReader($fs)).ReadToEnd()
    } finally { $fs.Dispose() }
    Set-Content -LiteralPath (Join-Path $artifactsDir 'launcher_log_delta.txt') -Value $delta -Encoding UTF8
    Say ("launcher log delta: {0} bytes written to launcher_log_delta.txt" -f ($post.log_size - [int64]($baseline.log_size | ForEach-Object { if ($_ -eq $null) { 0 } else { $_ } })))
}

$changed_signed_eac = ($baseline.signed_eac_hash -ne $post.signed_eac_hash)
$changed_metadata   = ($baseline.metadata_hash   -ne $post.metadata_hash)
Say ("filesystem delta : signed_eac changed={0} metadata changed={1}" -f $changed_signed_eac, $changed_metadata)

# -----------------------------------------------------------------------------
#  pktmon ETL -> pcapng -> tshark decrypt pass
# -----------------------------------------------------------------------------

if ($pktmonStarted -and (Test-Path -LiteralPath $etlPkt)) {
    Say "converting pktmon ETL -> pcapng"
    Push-Location $sessionDir
    try {
        & pktmon etl2pcap $etlPkt -o $pcapng 2>&1 |
            Tee-Object -FilePath (Join-Path $sessionDir 'etl2pcap.log') | Out-Null
    } finally { Pop-Location }
}

if ($tshark -and (Test-Path -LiteralPath $pcapng)) {
    Say "tshark decrypt pass (keylog=$keylog)"
    $plaintextTxt = Join-Path $artifactsDir 'tls_plaintext.txt'
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        -2 -R 'http or http2 or json or tls.handshake.type eq 1 or tls.handshake.extensions_server_name' `
        -V 2>$null | Set-Content -LiteralPath $plaintextTxt -Encoding UTF8

    $objDir = Join-Path $artifactsDir 'http_objects'
    $null = New-Item -ItemType Directory -Path $objDir -Force
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        --export-objects "http,$objDir" -q 2>$null | Out-Null

    $sniList = Join-Path $artifactsDir 'sni_hosts.txt'
    & $tshark -r $pcapng `
        -Y 'tls.handshake.extensions_server_name' `
        -T fields -e tls.handshake.extensions_server_name 2>$null |
        Sort-Object -Unique | Set-Content -LiteralPath $sniList -Encoding UTF8

    $reqList = Join-Path $artifactsDir 'http_requests.tsv'
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        -Y 'http.request' `
        -T fields -E separator=`t `
        -e frame.time -e http.host -e http.request.method `
        -e http.request.full_uri -e http.user_agent 2>$null |
        Set-Content -LiteralPath $reqList -Encoding UTF8
}

# If the netsh ETL exists, run a first-pass tshark dump on it as well so the
# Python post-processor has both plaintext sources ready.
if ($tshark -and (Test-Path -LiteralPath $etlNet)) {
    Say 'tshark etwdump on netsh ETL (plaintext tap)'
    $winText = Join-Path $artifactsDir 'wininet_events.txt'
    & $tshark -r $etlNet -V 2>$null | Set-Content -LiteralPath $winText -Encoding UTF8

    $winCsv = Join-Path $artifactsDir 'wininet_payloads.tsv'
    & $tshark -r $etlNet `
        -Y 'etw.provider_id == a70ff94f-570b-4979-ba5c-e59c9feab61b' `
        -T fields -E separator=`t `
        -e frame.number -e frame.time -e etw.task -e etw.opcode -e etw.user_data 2>$null |
        Set-Content -LiteralPath $winCsv -Encoding UTF8
}

# -----------------------------------------------------------------------------
#  finalise session.json
# -----------------------------------------------------------------------------

$sessionMeta['stopped_utc']            = (Get-Date).ToUniversalTime().ToString('o')
$sessionMeta['post_run']               = $post
$sessionMeta['signed_eac_changed']     = $changed_signed_eac
$sessionMeta['metadata_changed']       = $changed_metadata
$sessionMeta['netsh_etl_bytes']        = (Get-Item -LiteralPath $etlNet -ErrorAction SilentlyContinue).Length
$sessionMeta['pktmon_etl_bytes']       = (Get-Item -LiteralPath $etlPkt -ErrorAction SilentlyContinue).Length
$sessionMeta['pcapng_bytes']           = (Get-Item -LiteralPath $pcapng -ErrorAction SilentlyContinue).Length
$sessionMeta['keylog_bytes']           = (Get-Item -LiteralPath $keylog -ErrorAction SilentlyContinue).Length
$sessionMeta | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $meta -Encoding UTF8

Say ''
Say 'DONE.'
Say ("session dir : {0}" -f $sessionDir)
Say ("session.json: {0}" -f $meta)
Say ''
Say 'Next step:'
Say ("  python `"{0}`" --session `"{1}`"" -f `
    'C:\Users\user\Downloads\eac\dynamic_capture\META9_extract_policy_blob.py', $sessionDir)
Say ''

Stop-Transcript | Out-Null
