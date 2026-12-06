#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Start a built-in netsh packet capture (ETW-backed, no Wireshark needed).
#>

param(
    [string]$OutDir = (Join-Path (Join-Path $PSScriptRoot '..') 'traces')
)

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$Cap = Join-Path $OutDir 'EAC_Network_Trace.etl'

# Stop any existing trace
netsh trace stop 2>$null | Out-Null

Write-Host "[*] Starting netsh packet capture..."
Write-Host "    Output: $Cap"

netsh trace start capture=yes tracefile="$Cap" maxsize=1024 overwrite=yes

if ($LASTEXITCODE -eq 0) {
    Write-Host "[+] Network trace started."
    Write-Host "    Run 07-stop-traces.ps1 when done."
} else {
    Write-Error "netsh trace start failed with exit code $LASTEXITCODE"
}
