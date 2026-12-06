#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Targeted ETL parsing using xperf actions. Avoids the 30+ GB full-text dump.
    Produces small summaries: process/thread/image, registry, disk I/O, filenames.
#>

param(
    [string]$TraceDir = (Join-Path (Join-Path $PSScriptRoot '..') 'traces'),
    [string]$EtlName = ''
)

# Auto-detect focused vs general trace if name not supplied
if ([string]::IsNullOrWhiteSpace($EtlName)) {
    $Focused = Join-Path $TraceDir 'EAC_Runtime_Trace_Focused.etl'
    $General = Join-Path $TraceDir 'EAC_Runtime_Trace.etl'
    if (Test-Path $Focused) {
        $EtwEtl = $Focused
    } elseif (Test-Path $General) {
        $EtwEtl = $General
    } else {
        Write-Error "No ETW trace found in $TraceDir"
        exit 1
    }
} else {
    $EtwEtl = Join-Path $TraceDir $EtlName
    if (!(Test-Path $EtwEtl)) {
        Write-Error "ETW trace not found: $EtwEtl"
        exit 1
    }
}

Write-Host "[*] Parsing ETW: $EtwEtl"

$xperf = "C:\Program Files (x86)\Windows Kits\10\Windows Performance Toolkit\xperf.exe"

$Actions = @(
    @('process',      'EAC_PROCESS_SUMMARY.txt'),
    @('registry',     'EAC_REGISTRY_SUMMARY.txt'),
    @('diskio',       'EAC_DISKIO_SUMMARY.txt'),
    @('filename',     'EAC_FILENAMES.txt'),
    @('services',     'EAC_SERVICES.txt'),
    @('minifilterdelay','EAC_MINIFILTER_DELAY.txt')
)

foreach ($a in $Actions) {
    $action = $a[0]
    $out = Join-Path $TraceDir $a[1]
    Write-Host "[*] xperf -a $action -> $out"
    & $xperf -i $EtwEtl -tle -tti -a $action -ao $out
}

Write-Host "`n[+] Targeted summaries written to $TraceDir"
Write-Host "    These are small text files focused on EAC-relevant activity."
