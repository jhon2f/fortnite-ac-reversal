#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Dump loaded adll from running Fortnite and compare against dossier baseline.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$PeSieve = Join-Path $EacDir 'tools\pe-sieve64.exe'
$OutDir = Join-Path $TraceDir 'adll_fresh'

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$proc = Get-Process -Name 'FortniteClient-Win64-Shipping' -ErrorAction SilentlyContinue | Select-Object -First 1
if (!$proc) {
    Write-Error 'FortniteClient-Win64-Shipping.exe is not running.'
    exit 1
}

Write-Host "[*] Dumping Fortnite process (PID $($proc.Id)) with pe-sieve..."
& $PeSieve /pid $proc.Id /dir $OutDir

Write-Host "[+] Dump complete. Compare adll bytes against dossier baseline in $OutDir"
Write-Host "    Look for adll_loaded*.dmp or similar image dumps."
