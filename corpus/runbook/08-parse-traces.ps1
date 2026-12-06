#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Convert captured ETL traces to text/XML for analysis.
#>

param(
    [string]$TraceDir = (Join-Path (Join-Path $PSScriptRoot '..') 'traces')
)

$EtwEtl   = Join-Path $TraceDir 'EAC_Runtime_Trace.etl'
$NetEtl   = Join-Path $TraceDir 'EAC_Network_Trace.etl'
$EtwTxt   = Join-Path $TraceDir 'EAC_Runtime_Trace.txt'
$NetCap   = Join-Path $TraceDir 'EAC_Network_Trace.cap'

if (Test-Path $EtwEtl) {
    Write-Host "[*] Converting ETW trace to text..."
    tracerpt $EtwEtl -o $EtwTxt -summary (Join-Path $TraceDir 'EAC_Runtime_Summary.txt') -y
    Write-Host "[+] $EtwTxt"
} else {
    Write-Warning "ETW trace not found: $EtwEtl"
}

if (Test-Path $NetEtl) {
    Write-Host "[*] Converting network trace to cap..."
    netsh trace convert input="$NetEtl" output="$NetCap" dump=csv
    Write-Host "[+] $NetCap"
} else {
    Write-Warning "Network trace not found: $NetEtl"
}
