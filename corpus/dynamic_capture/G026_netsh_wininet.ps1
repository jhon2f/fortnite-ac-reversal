<#
    G026_netsh_wininet.ps1
    ----------------------
    FALLBACK path when SSLKEYLOGFILE is useless (Schannel-direct consumers).

    Rationale:
      EAC's native service (EasyAntiCheat_EOS.exe) talks to its cloud via
      WinHTTP/WinINet backed by Schannel. Schannel never writes to
      SSLKEYLOGFILE and does not expose master secrets through ETW. However,
      the WinINet-Capture and WinINet providers emit the application-layer
      HTTP request and response BEFORE/AFTER encryption, so they can be
      captured without breaking TLS at all.

    Strategy:
      1. netsh trace start scenario=InternetClient capture=yes report=yes
         providers=
           {A70FF94F-570B-4979-BA5C-E59C9FEAB61B}  WinINet-Capture (plaintext)
           {43D1A55C-76D6-4F7E-995C-64C711E5CAFE}  WinINet
           {7D44233D-3055-4B9C-BA64-0D47CA40A232}  WinHttp
           {50B3E73C-9370-461D-BB9F-26F32D68887D}  WebIO
           {91CC1150-71AA-47E2-AE18-C96E61736B6F}  Schannel-Events
      2. User drives the launcher/game to trigger a detection-rules fetch.
      3. netsh trace stop  (writes ETL + CAB).
      4. tshark reads the ETL directly with etwdump (no pcap conversion needed).
      5. Extract WinINet-Capture body events as plaintext artifacts.

    No child process spawn here - EAC service is already running, we only
    attach provider taps.

    Writes only under:
      C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>\

    Requires: Administrator.
    Reversibility: netsh trace stop fully removes the ETW session; no persistent
                   state. If the script is killed mid-capture, run
                   `netsh trace stop` manually.
#>

[CmdletBinding()]
param(
    [int]$DurationSeconds = 0,
    [string]$CaptureRoot  = 'C:\Users\user\Downloads\eac\dynamic_capture\captures'
)

$ErrorActionPreference = 'Stop'

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'G026: must run as Administrator (netsh trace requirement).'
    }
}

Require-Admin

$sessionId    = (Get-Date -Format 'yyyyMMdd_HHmmss') + '_wininet'
$sessionDir   = Join-Path $CaptureRoot $sessionId
$artifactsDir = Join-Path $sessionDir 'artifacts'
[void](New-Item -ItemType Directory -Path $artifactsDir -Force)

$etl  = Join-Path $sessionDir 'wininet.etl'
$cab  = Join-Path $sessionDir 'wininet.cab'
$meta = Join-Path $sessionDir 'session.json'
$log  = Join-Path $sessionDir 'G026.log'

$tshark = 'C:\Program Files\Wireshark\tshark.exe'
if (-not (Test-Path -LiteralPath $tshark)) {
    Write-Warning "G026: tshark not found. ETL will be preserved; decode with G026_decrypt_and_extract.py --mode wininet."
    $tshark = $null
}

Start-Transcript -Path $log -Append | Out-Null

Write-Host "[G026/wininet] Session dir : $sessionDir"

# Build providers argument. GUIDs confirmed via `netsh trace show providers`
# on this host; levels/keywords default (netsh selects verbose for scenario).
$providers = @(
    '{A70FF94F-570B-4979-BA5C-E59C9FEAB61B}',   # WinINet-Capture (plaintext HTTP)
    '{43D1A55C-76D6-4F7E-995C-64C711E5CAFE}',   # WinINet
    '{7D44233D-3055-4B9C-BA64-0D47CA40A232}',   # WinHttp
    '{50B3E73C-9370-461D-BB9F-26F32D68887D}',   # WebIO
    '{91CC1150-71AA-47E2-AE18-C96E61736B6F}'    # Schannel-Events (handshake metadata)
) -join ','

Write-Host "[G026/wininet] Starting netsh trace..."
$args = @(
    'trace','start',
    'scenario=InternetClient',
    'capture=yes',
    'report=no',
    'tracefile=' + $etl,
    'maxSize=1024',
    'overwrite=yes',
    "provider=$providers"
)
& netsh @args 2>&1 | Tee-Object -FilePath (Join-Path $sessionDir 'netsh_start.log')

$sessionMeta = [ordered]@{
    gap_id      = 'G026'
    tool        = 'G026_netsh_wininet.ps1'
    session_id  = $sessionId
    started_utc = (Get-Date).ToUniversalTime().ToString('o')
    etl         = $etl
    providers   = $providers -split ','
}
$sessionMeta | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $meta -Encoding UTF8

Write-Host ''
Write-Host "[G026/wininet] >>> Now trigger the detection-rules fetch:"
Write-Host "[G026/wininet]     - Restart EasyAntiCheat_EOS service (sc stop then sc start)"
Write-Host "[G026/wininet]     - OR launch Fortnite / EAC-protected title"
Write-Host "[G026/wininet]     - Keep game running at least 60s for periodic rule pulls"
Write-Host ''

if ($DurationSeconds -gt 0) {
    Write-Host "[G026/wininet] Capturing for $DurationSeconds seconds..."
    Start-Sleep -Seconds $DurationSeconds
} else {
    Write-Host "[G026/wininet] Press ENTER to stop capture..."
    $null = Read-Host
}

Write-Host "[G026/wininet] Stopping netsh trace (this can take 10-30s to finalise)..."
& netsh trace stop 2>&1 | Tee-Object -FilePath (Join-Path $sessionDir 'netsh_stop.log')

# netsh writes <etl> and a sibling .cab report
if (Test-Path -LiteralPath $etl) {
    Write-Host "[G026/wininet] ETL : $etl ($((Get-Item $etl).Length) bytes)"
}

# --- Convert / extract -------------------------------------------------------
if ($tshark) {
    Write-Host "[G026/wininet] Reading ETL via tshark etwdump..."
    $plaintext = Join-Path $artifactsDir 'wininet_events.txt'
    & $tshark -r $etl -V 2>$null | Set-Content -LiteralPath $plaintext -Encoding UTF8

    $csv = Join-Path $artifactsDir 'wininet_events.csv'
    & $tshark -r $etl -T fields -E separator=',' -E quote=d `
        -e frame.time -e etw.provider -e etw.task -e etw.opcode -e etw.payload 2>$null |
        Set-Content -LiteralPath $csv -Encoding UTF8
}

$sessionMeta['stopped_utc'] = (Get-Date).ToUniversalTime().ToString('o')
$sessionMeta['etl_bytes']   = (Get-Item -LiteralPath $etl -ErrorAction SilentlyContinue).Length
$sessionMeta | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $meta -Encoding UTF8

Write-Host ''
Write-Host "[G026/wininet] DONE."
Write-Host "[G026/wininet] Session : $sessionDir"
Write-Host "[G026/wininet] Next    : python G026_decrypt_and_extract.py --session `"$sessionDir`" --mode wininet"

Stop-Transcript | Out-Null
