#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Pre-flight check before running the live EAC capture.
    Verifies tool presence, execution policy, WER config, and EAC version match.
#>

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$Errors = 0

Write-Host "`n=== EAC Live Capture Pre-flight ===`n"

# 1. Execution policy
$pol = Get-ExecutionPolicy -Scope CurrentUser
if ($pol -in @('Restricted','AllSigned')) {
    Write-Host "[!] Execution policy is $pol. Run: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned" -ForegroundColor Red
    $Errors++
} else {
    Write-Host "[OK] Execution policy (CurrentUser): $pol" -ForegroundColor Green
}

# 2. Tool presence
$Tools = @(
    (Join-Path $EacDir 'tools\pe-sieve64.exe'),
    (Join-Path $EacDir 'tools\hollows_hunter64.exe'),
    (Join-Path $EacDir 'tools\memprocfs\MemProcFS.exe'),
    (Join-Path $EacDir 'tools\memprocfs\winpmem_x64.sys'),
    (Join-Path $EacDir 'extract\scale_devirt.py'),
    (Join-Path $EacDir 'extract\xref_detection_to_chains.py'),
    (Join-Path $EacDir 'tools\direct_dump_adll.py'),
    (Join-Path $EacDir 'tools\carve_pe_images.py')
)
foreach ($t in $Tools) {
    if (Test-Path $t) {
        Write-Host "[OK] $t" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $t" -ForegroundColor Red
        $Errors++
    }
}

# 3. On-disk vs installed driver/svc hash match
$InstalledSys = 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys'
$InstalledSvc = 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe'
$LocalSys = Join-Path $EacDir 'EasyAntiCheat_EOS.sys'
$LocalSvc = Join-Path $EacDir 'EasyAntiCheat_EOS.exe'

function Compare-Hash($a, $b, $name) {
    if (!(Test-Path $a) -or !(Test-Path $b)) {
        Write-Host "[WARN] Cannot compare $name (one file missing)" -ForegroundColor Yellow
        return
    }
    $ha = (Get-FileHash $a -Algorithm SHA256).Hash
    $hb = (Get-FileHash $b -Algorithm SHA256).Hash
    if ($ha -eq $hb) {
        Write-Host "[OK] $name hashes match (driver/svc version identical)" -ForegroundColor Green
    } else {
        Write-Host "[!] $name HASH MISMATCH" -ForegroundColor Red
        Write-Host "     installed: $ha" -ForegroundColor Red
        Write-Host "     local:     $hb" -ForegroundColor Red
        Write-Host "     -> runtime dump will NOT match your static analysis VAs." -ForegroundColor Red
        $script:Errors++
    }
}

Compare-Hash $InstalledSys $LocalSys 'EasyAntiCheat_EOS.sys'
Compare-Hash $InstalledSvc $LocalSvc 'EasyAntiCheat_EOS.exe'

# 4. WER LocalDumps configured
$Base = 'HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps'
if (Test-Path $Base) {
    Write-Host "[OK] WER LocalDumps key exists" -ForegroundColor Green
} else {
    Write-Host "[!] WER LocalDumps not configured. Run 01-setup-wer.ps1 first." -ForegroundColor Yellow
}

# 5. Fortnite path
$Fn = 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe'
if (Test-Path $Fn) {
    Write-Host "[OK] Fortnite EAC launcher found" -ForegroundColor Green
} else {
    Write-Host "[!] Fortnite EAC launcher not found at expected path. Update 02-launch-and-dump.ps1." -ForegroundColor Red
    $Errors++
}

# 6. Python packages
$pyOk = $false
try {
    python -c "import pefile, capstone" 2>$null
    $pyOk = $true
} catch {}
if ($pyOk) {
    Write-Host "[OK] Python packages pefile/capstone importable" -ForegroundColor Green
} else {
    Write-Host "[!] Python pefile/capstone not importable. Install: pip install pefile capstone" -ForegroundColor Red
    $Errors++
}

# 7. Triton available (scale_devirt dependency)
$tritonOk = $false
try {
    python -c "import triton" 2>$null
    $tritonOk = $true
} catch {}
if ($tritonOk) {
    Write-Host "[OK] Triton importable" -ForegroundColor Green
} else {
    Write-Host "[!] Triton not importable. scale_devirt.py will fail until installed." -ForegroundColor Red
    $Errors++
}

Write-Host "`n=== Summary ==="
if ($Errors -eq 0) {
    Write-Host "All checks passed. You can run 02-launch-and-dump.ps1." -ForegroundColor Green
} else {
    Write-Host "$Errors blocker(s) found. Fix before proceeding." -ForegroundColor Red
}
