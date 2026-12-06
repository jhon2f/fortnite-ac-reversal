param(
    [Parameter(Mandatory=$true)][string]$SessionDirectory,
    [Parameter(Mandatory=$true)][string]$ToolPath
)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Pipe-Broker.ps1')
Invoke-Hd2PipeBroker -SessionDirectory $SessionDirectory -ToolPath $ToolPath