<#
    G026_capture_tls.ps1
    --------------------
    Primary TLS-decrypt capture for the EAC cloud detection-rules feed.

    Strategy:
      1. Resolve launcher / service binaries (Epic launcher + EAC_EOS service).
      2. Set SSLKEYLOGFILE in the current process so any child process we spawn
         inherits it. This captures TLS master secrets from any OpenSSL / BoringSSL
         / Chromium-CEF / Go / Node consumer. Epic's launcher (CEF-based) honours
         this; the native-Schannel service path does NOT (see G026_netsh_wininet.ps1
         fallback).
      3. Capture all port 443 traffic with pktmon (native Windows 11 kernel capture
         driver; no third-party install).
      4. On stop: convert ETL -> pcapng, run tshark with the keylog file to decrypt,
         export HTTP objects + JSON bodies into .\artifacts\.

    Verified on this host:
      - EpicGamesLauncher.exe  : C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe
      - EasyAntiCheat_EOS.exe  : C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe
      - Fortnite boot (EAC)    : C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe
      - tshark (v4.6.10)       : C:\Program Files\Wireshark\tshark.exe
      - pktmon                 : native, %SystemRoot%\System32\pktmon.exe

    Writes only under:
      C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>\

    Requires: Administrator (pktmon needs it). Writes NO data to any network host.
#>

[CmdletBinding()]
param(
    [ValidateSet('launcher','fortnite_boot','custom','none')]
    [string]$Target = 'launcher',

    [string]$CustomTargetPath = '',

    [int]$DurationSeconds = 0,     # 0 = run until Ctrl+C / manual stop

    [string]$CaptureRoot = 'C:\Users\user\Downloads\eac\dynamic_capture\captures',

    [switch]$NoLaunch              # just capture; user launches target themselves
)

$ErrorActionPreference = 'Stop'

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'G026: must run as Administrator (pktmon requirement). Re-launch an elevated PowerShell.'
    }
}

function Resolve-Target {
    param([string]$Name, [string]$Custom)
    switch ($Name) {
        'launcher'      { return 'C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe' }
        'fortnite_boot' { return 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe' }
        'custom'        {
            if (-not $Custom -or -not (Test-Path -LiteralPath $Custom)) {
                throw "G026: -CustomTargetPath not supplied or does not exist: $Custom"
            }
            return $Custom
        }
        'none'          { return $null }
    }
}

Require-Admin

$tshark = 'C:\Program Files\Wireshark\tshark.exe'
if (-not (Test-Path -LiteralPath $tshark)) {
    Write-Warning "G026: tshark.exe not found at $tshark. Capture will still run; decode step will be skipped and must be run separately with G026_decrypt_and_extract.py."
    $tshark = $null
}

# Session dir
$sessionId = (Get-Date -Format 'yyyyMMdd_HHmmss')
$sessionDir = Join-Path $CaptureRoot $sessionId
$artifactsDir = Join-Path $sessionDir 'artifacts'
$objectsDir = Join-Path $artifactsDir 'http_objects'
[void](New-Item -ItemType Directory -Path $artifactsDir -Force)
[void](New-Item -ItemType Directory -Path $objectsDir  -Force)

$keylog  = Join-Path $sessionDir 'sslkeylog.txt'
$etl     = Join-Path $sessionDir 'capture.etl'
$pcapng  = Join-Path $sessionDir 'capture.pcapng'
$meta    = Join-Path $sessionDir 'session.json'
$log     = Join-Path $sessionDir 'G026.log'

# Create empty keylog file so child processes can open for append
Set-Content -LiteralPath $keylog -Value '# NSS Key Log Format v1' -Encoding ASCII

# Set env var in CURRENT process so children inherit
$env:SSLKEYLOGFILE = $keylog

$targetPath = Resolve-Target -Name $Target -Custom $CustomTargetPath

# --- Record session metadata -------------------------------------------------
$sessionMeta = [ordered]@{
    gap_id       = 'G026'
    tool         = 'G026_capture_tls.ps1'
    session_id   = $sessionId
    started_utc  = (Get-Date).ToUniversalTime().ToString('o')
    target       = $Target
    target_path  = $targetPath
    sslkeylogfile= $keylog
    capture_etl  = $etl
    capture_pcap = $pcapng
    tshark_path  = $tshark
    host         = $env:COMPUTERNAME
    user         = $env:USERNAME
}
$sessionMeta | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $meta -Encoding UTF8

Start-Transcript -Path $log -Append | Out-Null
Write-Host "[G026] Session dir : $sessionDir"
Write-Host "[G026] Keylog file : $keylog"
Write-Host "[G026] Target      : $Target ($targetPath)"
Write-Host ""

# --- Configure pktmon --------------------------------------------------------
Write-Host "[G026] Resetting pktmon state..."
& pktmon reset 2>&1 | Out-Null
Write-Host "[G026] Adding filter: TCP port 443 (TLS)"
& pktmon filter add 'G026_https'  -t TCP -p 443 2>&1 | Out-Null
Write-Host "[G026] Adding filter: UDP port 443 (QUIC)"
& pktmon filter add 'G026_quic'   -t UDP -p 443 2>&1 | Out-Null

Write-Host "[G026] Starting pktmon capture -> $etl"
& pktmon start --capture --pkt-size 0 --file-name $etl --comp all 2>&1 | Out-Null

# --- Launch target (unless suppressed) ---------------------------------------
$spawned = $null
if (-not $NoLaunch -and $targetPath) {
    Write-Host "[G026] Launching target with SSLKEYLOGFILE inherited..."
    # Start-Process preserves current env on Windows PowerShell
    $spawned = Start-Process -FilePath $targetPath -PassThru
    Write-Host "[G026] PID $($spawned.Id) started: $targetPath"
    Write-Host ""
    Write-Host "[G026] >>> Drive the launcher / game to the state that triggers the detection-rules fetch."
    Write-Host "[G026] >>> Typical triggers: launcher boot, login, click PLAY, enter match queue."
} else {
    Write-Host "[G026] -NoLaunch set (or Target=none). Launch target manually from a shell where"
    Write-Host "       SSLKEYLOGFILE=$keylog is exported, otherwise its TLS keys will NOT be captured."
}

# --- Wait for stop -----------------------------------------------------------
if ($DurationSeconds -gt 0) {
    Write-Host "[G026] Capturing for $DurationSeconds seconds..."
    Start-Sleep -Seconds $DurationSeconds
} else {
    Write-Host ""
    Write-Host "[G026] Press ENTER to stop capture (or wait for target to exit)..."
    $null = Read-Host
}

Write-Host "[G026] Stopping pktmon..."
& pktmon stop 2>&1 | Out-Null

# --- Convert ETL -> pcapng ---------------------------------------------------
Write-Host "[G026] Converting ETL -> pcapng..."
Push-Location $sessionDir
try {
    & pktmon etl2pcap $etl -o $pcapng 2>&1 | Tee-Object -FilePath (Join-Path $sessionDir 'etl2pcap.log') | Out-Null
} finally {
    Pop-Location
}

if (-not (Test-Path -LiteralPath $pcapng)) {
    Write-Warning "[G026] pktmon etl2pcap did not produce $pcapng. ETL preserved at $etl - convert manually or use G026_decrypt_and_extract.py."
}

# --- Decrypt + export with tshark --------------------------------------------
if ($tshark -and (Test-Path -LiteralPath $pcapng)) {
    Write-Host "[G026] Running tshark decrypt pass (keylog = $keylog)..."

    # 1. Dump decrypted TLS as text (full HTTP transactions)
    $plaintext = Join-Path $artifactsDir 'tls_plaintext.txt'
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        -2 -R 'http or http2 or json or tls.handshake.type eq 1 or tls.handshake.extensions_server_name' `
        -V 2>$null | Set-Content -LiteralPath $plaintext -Encoding UTF8

    # 2. Export HTTP objects
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        --export-objects "http,$objectsDir" `
        -q 2>$null | Out-Null

    # 3. Pull SNI / host list for audit
    $sniList = Join-Path $artifactsDir 'sni_hosts.txt'
    & $tshark -r $pcapng `
        -Y 'tls.handshake.extensions_server_name' `
        -T fields -e tls.handshake.extensions_server_name 2>$null |
        Sort-Object -Unique | Set-Content -LiteralPath $sniList -Encoding UTF8

    # 4. Pull HTTP request lines (host + path + method)
    $reqList = Join-Path $artifactsDir 'http_requests.tsv'
    & $tshark -r $pcapng `
        -o "tls.keylog_file:$keylog" `
        -Y 'http.request' `
        -T fields -E separator=`t `
        -e frame.time -e http.host -e http.request.method -e http.request.full_uri -e http.user_agent 2>$null |
        Set-Content -LiteralPath $reqList -Encoding UTF8

    Write-Host "[G026] tshark pass complete."
}

# --- Final summary -----------------------------------------------------------
$sessionMeta['stopped_utc'] = (Get-Date).ToUniversalTime().ToString('o')
$sessionMeta['keylog_bytes']   = (Get-Item -LiteralPath $keylog -ErrorAction SilentlyContinue).Length
$sessionMeta['pcapng_bytes']   = (Get-Item -LiteralPath $pcapng -ErrorAction SilentlyContinue).Length
$sessionMeta['etl_bytes']      = (Get-Item -LiteralPath $etl    -ErrorAction SilentlyContinue).Length
$sessionMeta | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $meta -Encoding UTF8

Write-Host ''
Write-Host "[G026] DONE."
Write-Host "[G026] Session : $sessionDir"
Write-Host "[G026] Review  : $artifactsDir\tls_plaintext.txt   (TLS-decrypted dump)"
Write-Host "[G026]           $artifactsDir\sni_hosts.txt       (SNI inventory)"
Write-Host "[G026]           $artifactsDir\http_requests.tsv   (request index)"
Write-Host "[G026]           $artifactsDir\http_objects\       (exported bodies)"
Write-Host "[G026] Keylog  : $keylog   (keep private; it decrypts the capture)"
Write-Host ''
Write-Host "[G026] Next: python G026_decrypt_and_extract.py --session `"$sessionDir`""

Stop-Transcript | Out-Null
