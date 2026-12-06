#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Stop WPR and netsh traces.
#>

param(
    [string]$EtlPath = (Join-Path (Join-Path $PSScriptRoot '..') 'traces\EAC_Runtime_Trace.etl')
)

Write-Host "[*] Stopping WPR trace -> $EtlPath"
wpr -stop $EtlPath

Write-Host "[*] Stopping netsh packet capture"
netsh trace stop

Write-Host "`n[+] Traces stopped. Check:"
Write-Host "    $EtlPath"
Write-Host "    $(Join-Path (Split-Path $EtlPath) 'EAC_Network_Trace.etl')"
