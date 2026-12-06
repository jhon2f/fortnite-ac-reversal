#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Automated ProcMon capture for EAC/Fortnite analysis.
    Captures file, registry, process, and network activity to a backing file.
#>

param(
    [int]$DurationSeconds = 0,
    [int]$MaxFileSizeMB = 512
)

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$TraceDir = Join-Path $EacDir 'traces'
$ProcMon = Join-Path $EacDir 'tools\procmon\Procmon64.exe'
$Backing = Join-Path $TraceDir 'EAC_ProcMon.pml'

if (!(Test-Path $ProcMon)) {
    Write-Error "ProcMon not found: $ProcMon"
    exit 1
}

New-Item -ItemType Directory -Force -Path $TraceDir | Out-Null

# Stop any existing ProcMon
& $ProcMon /AcceptEula /Terminate 2>$null | Out-Null
Start-Sleep -Seconds 2

Write-Host "[*] Starting ProcMon capture..." -ForegroundColor Cyan
Write-Host "    Backing file: $Backing"

$proc = Start-Process -FilePath $ProcMon -ArgumentList @(
    '/AcceptEula',
    "/BackingFile `"$Backing`""
) -PassThru

Write-Host "[+] ProcMon is capturing." -ForegroundColor Green
Write-Host "    Launch Fortnite now and wait for the kick."

if ($DurationSeconds -gt 0) {
    Write-Host "    Auto-stopping in $DurationSeconds seconds..."
    Start-Sleep -Seconds $DurationSeconds
} else {
    Write-Host "    Press ENTER here after you get kicked..." -ForegroundColor Yellow
    Read-Host
}

Write-Host "[*] Stopping ProcMon..." -ForegroundColor Cyan
& $ProcMon /AcceptEula /Terminate
Start-Sleep -Seconds 3

Write-Host "[*] Converting to CSV (this may take a minute)..." -ForegroundColor Cyan
$Csv = Join-Path $TraceDir 'EAC_ProcMon.csv'
& $ProcMon /AcceptEula /OpenLog "$Backing" /SaveAs "$Csv"

Write-Host "[+] Done. Files:" -ForegroundColor Green
Write-Host "    $Backing"
Write-Host "    $Csv"
Write-Host ""
Write-Host "Filter CSV for EAC processes with:" -ForegroundColor Yellow
Write-Host "  Import-Csv '$Csv' | Where-Object { `$_.'Process Name' -match 'Fortnite|EasyAntiCheat' } | Export-Csv '$TraceDir\EAC_ProcMon_Filtered.csv' -NoTypeInformation"
