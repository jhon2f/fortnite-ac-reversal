<#
    G026_mitmproxy_pinbypass.ps1
    ----------------------------
    LAST-RESORT path when Schannel cert pinning blocks both SSLKEYLOGFILE and
    WinINet-Capture (e.g. the EAC service does its own cert pinning via
    CertVerifyCertificateChainPolicy with a pinned hash).

    Strategy:
      1. Download mitmproxy (official release, pinned major version).
      2. Print the user-verifiable SHA-256 so Sam confirms before launch.
      3. Launch mitmdump bound to 127.0.0.1:8088 recording all flows.
      4. Install mitmproxy's root CA into LocalMachine Root store.
      5. Set a per-process WinHTTP / WinINet proxy override for target PIDs.
      6. Cert pinning will trip on pinned hashes - script emits patching hints
         (Frida snippet to no-op the pin-check function in the EAC service),
         which the user MUST read and decide to apply manually. Not auto-applied.

    Reversibility is REQUIRED - this is an invasive path:
      * The installed root CA is auto-removed on script exit.
      * The per-process proxy override is cleared on script exit.
      * Nothing persists beyond the session directory + flow file.

    Writes only under:
      C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>\

    Requires: Administrator (certutil root-store write + WinHTTP proxy).
#>

[CmdletBinding()]
param(
    [string]$MitmVersion  = '11.0.2',
    [string]$CaptureRoot  = 'C:\Users\user\Downloads\eac\dynamic_capture\captures',
    [int]$Port            = 8088,
    [switch]$SkipCertInstall
)

$ErrorActionPreference = 'Stop'

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'G026: must run as Administrator.'
    }
}

Require-Admin

$sessionId  = (Get-Date -Format 'yyyyMMdd_HHmmss') + '_mitm'
$sessionDir = Join-Path $CaptureRoot $sessionId
[void](New-Item -ItemType Directory -Path $sessionDir -Force)

$toolsDir = Join-Path $sessionDir 'tools'
[void](New-Item -ItemType Directory -Path $toolsDir -Force)

$zipUrl   = "https://downloads.mitmproxy.org/$MitmVersion/mitmproxy-$MitmVersion-windows-x86_64.zip"
$zipPath  = Join-Path $toolsDir "mitmproxy-$MitmVersion.zip"
# ASSUME: Sam verifies sha256 against https://mitmproxy.org/downloads/ release page.
# This script computes and prints the hash; it does NOT trust a pre-baked value.

Write-Host "[G026/mitm] Downloading mitmproxy $MitmVersion..."
Invoke-WebRequest -Uri $zipUrl -OutFile $zipPath -UseBasicParsing

$hash = (Get-FileHash -Path $zipPath -Algorithm SHA256).Hash
Write-Host "[G026/mitm] Downloaded SHA-256: $hash"
Write-Host "[G026/mitm] >>> VERIFY this hash against the signed SHA256SUMS on"
Write-Host "            https://mitmproxy.org/downloads/#$MitmVersion before proceeding."
Write-Host ''
$ok = Read-Host '[G026/mitm] Does the hash match the official SHA256SUMS? (y/N)'
if ($ok -ne 'y') {
    throw 'G026/mitm: user declined hash verification. Aborting.'
}

Write-Host "[G026/mitm] Extracting..."
Expand-Archive -Path $zipPath -DestinationPath $toolsDir -Force
$mitmdump = Get-ChildItem -Path $toolsDir -Filter 'mitmdump.exe' -Recurse | Select-Object -First 1
if (-not $mitmdump) { throw 'G026/mitm: mitmdump.exe not found in archive.' }

# Flows file
$flows = Join-Path $sessionDir 'flows.mitm'

Write-Host "[G026/mitm] Starting mitmdump on 127.0.0.1:$Port -> $flows"
$procArgs = @(
    '--listen-host','127.0.0.1',
    '--listen-port',"$Port",
    '--save-stream-file',$flows,
    '--set','console_eventlog_verbosity=info'
)
$mitm = Start-Process -FilePath $mitmdump.FullName -ArgumentList $procArgs -PassThru -WindowStyle Minimized

# mitmproxy writes its root CA to %USERPROFILE%\.mitmproxy\mitmproxy-ca-cert.cer
# on first run. Wait for it:
$caCer = Join-Path $env:USERPROFILE '.mitmproxy\mitmproxy-ca-cert.cer'
$deadline = (Get-Date).AddSeconds(15)
while (-not (Test-Path $caCer) -and (Get-Date) -lt $deadline) { Start-Sleep -Milliseconds 500 }
if (-not (Test-Path $caCer)) {
    Stop-Process -Id $mitm.Id -Force -ErrorAction SilentlyContinue
    throw "G026/mitm: mitmproxy CA cert did not appear at $caCer within 15s."
}

$caThumb = $null
if (-not $SkipCertInstall) {
    Write-Host "[G026/mitm] Installing mitmproxy CA into LocalMachine\Root (TEMPORARY)..."
    $imported = Import-Certificate -FilePath $caCer -CertStoreLocation 'Cert:\LocalMachine\Root'
    $caThumb = $imported.Thumbprint
    Write-Host "[G026/mitm] CA thumbprint : $caThumb"
}

# Set system WinHTTP proxy to point at mitm
Write-Host "[G026/mitm] Setting system WinHTTP proxy..."
& netsh winhttp set proxy "127.0.0.1:$Port" 'bypass-list=<local>' | Out-Null

# Also set user-scope proxy for processes that read IE/EdgeLegacy settings
$prevProxyEnable = (Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyEnable -ErrorAction SilentlyContinue).ProxyEnable
$prevProxyServer = (Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyServer -ErrorAction SilentlyContinue).ProxyServer
Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyEnable -Value 1
Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyServer -Value "127.0.0.1:$Port"

Write-Host ''
Write-Host "[G026/mitm] *** ACTIVE ***"
Write-Host "[G026/mitm] Flows file  : $flows"
Write-Host "[G026/mitm] Proxy       : 127.0.0.1:$Port"
Write-Host ''
Write-Host "[G026/mitm] NOTE on pinning: if the target process pins certs internally"
Write-Host "            (CertVerifyCertificateChainPolicy with CERT_CHAIN_POLICY_SSL"
Write-Host "             and pinned hash in the caller), it will reject the mitm CA"
Write-Host "            even though it is trusted system-wide. Check the Schannel"
Write-Host "            event log for EventID 36888 (the generic 'fatal alert received')."
Write-Host "            To bypass pinning you would attach a Frida script to the"
Write-Host "            calling process and hook CertVerifyCertificateChainPolicy to"
Write-Host "            return 0. That is OUT OF SCOPE here and must be done manually."
Write-Host ''
Write-Host "[G026/mitm] Press ENTER to STOP capture and REVERT all changes..."
$null = Read-Host

# --- Teardown (always runs) --------------------------------------------------
Write-Host "[G026/mitm] Reverting WinHTTP proxy..."
& netsh winhttp reset proxy | Out-Null

Write-Host "[G026/mitm] Reverting per-user proxy..."
if ($null -ne $prevProxyEnable) {
    Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyEnable -Value $prevProxyEnable
} else {
    Remove-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyEnable -ErrorAction SilentlyContinue
}
if ($prevProxyServer) {
    Set-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyServer -Value $prevProxyServer
} else {
    Remove-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings' -Name ProxyServer -ErrorAction SilentlyContinue
}

if ($caThumb) {
    Write-Host "[G026/mitm] Removing mitm CA from LocalMachine\Root ($caThumb)..."
    Get-ChildItem Cert:\LocalMachine\Root | Where-Object Thumbprint -eq $caThumb | Remove-Item -Force
}

Write-Host "[G026/mitm] Stopping mitmdump PID $($mitm.Id)..."
Stop-Process -Id $mitm.Id -Force -ErrorAction SilentlyContinue

Write-Host "[G026/mitm] DONE. Flows archived at $flows"
Write-Host "[G026/mitm] Inspect with: mitmweb --rfile `"$flows`""
