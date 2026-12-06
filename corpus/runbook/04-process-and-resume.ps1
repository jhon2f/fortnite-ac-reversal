#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Process the live dumps and resume the scale-devirt pipeline.

.PARAMETER RuntimeImageDir
    Directory containing runtime-dumped images. If provided and contains
    EasyAntiCheat_EOS.sys, EasyAntiCheat_EOS.dll, or EasyAntiCheat.packed*.dll,
    those images are used in place of the on-disk files for the scale-devirt pass.
#>

param(
    [string]$RuntimeImageDir = (Join-Path (Join-Path $PSScriptRoot '..') 'tools\dumps'),
    [int]$Workers = 0   # 0 = auto (cpu_count - 2)
)

$EacDir = Resolve-Path (Join-Path $PSScriptRoot '..')
$ExtractDir = Join-Path $EacDir 'extract'
$ToolsDir = Join-Path $EacDir 'tools'
$BackupDir = Join-Path $EacDir 'original_images_backup'

$Binaries = @{
    'driver' = @{
        original = Join-Path $EacDir 'EasyAntiCheat_EOS.sys'
        runtime  = Get-ChildItem -Path $RuntimeImageDir -Recurse -Filter 'EasyAntiCheat_EOS.sys' -ErrorAction SilentlyContinue | Select-Object -First 1
    }
    'bdll' = @{
        original = Join-Path $EacDir 'EasyAntiCheat_EOS.dll'
        runtime  = Get-ChildItem -Path $RuntimeImageDir -Recurse -Filter 'EasyAntiCheat_EOS.dll' -ErrorAction SilentlyContinue | Select-Object -First 1
    }
    'adll' = @{
        original = Join-Path $EacDir 'EasyAntiCheat.packed (1).dll'
        runtime  = Get-ChildItem -Path $RuntimeImageDir -Recurse -Filter 'EasyAntiCheat.packed*.dll' -ErrorAction SilentlyContinue | Select-Object -First 1
    }
}

# ── adll carve ───────────────────────────────────────────────────────────────
Write-Host "[*] Running direct_dump_adll.py to capture a.dll runtime .data..."
Set-Location $ToolsDir
python direct_dump_adll.py

Write-Host "[*] Carving PE images from a.dll runtime dump..."
python carve_pe_images.py

# ── swap in runtime images if found ──────────────────────────────────────────
Write-Host "`n[*] Checking for runtime-dumped images in $RuntimeImageDir..."
New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null
$Swapped = @()
foreach ($k in $Binaries.Keys) {
    $b = $Binaries[$k]
    if ($b.runtime) {
        $src = $b.runtime.FullName
        $dst = $b.original
        $bak = Join-Path $BackupDir (Split-Path $dst -Leaf)
        if (!(Test-Path $bak)) {
            Copy-Item -Path $dst -Destination $bak -Force
            Write-Host "[+] Backed up original -> $bak"
        }
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "[+] Swapped $k to runtime image: $src"
        $Swapped += $k
    } else {
        Write-Host "[-] No runtime image found for $k; using original."
    }
}

# ── resume scale-devirt ──────────────────────────────────────────────────────
Write-Host "`n[*] Resuming scale-devirt for all binaries..."
Set-Location $ExtractDir

$workerArg = if ($Workers -gt 0) { "--workers $Workers" } else { '' }
foreach ($binary in @('driver','bdll','adll')) {
    Write-Host "`n[=== $binary ===]"
    $cmd = "python scale_devirt.py --binary $binary $workerArg"
    Write-Host "    $cmd"
    Invoke-Expression $cmd
}

# ── rebuild detection xref ───────────────────────────────────────────────────
Write-Host "`n[*] Rebuilding detection-to-chain cross-reference..."
python xref_detection_to_chains.py

# ── restore originals ────────────────────────────────────────────────────────
if ($Swapped.Count -gt 0) {
    Write-Host "`n[*] Restoring original on-disk images..."
    foreach ($k in $Swapped) {
        $dst = $Binaries[$k].original
        $bak = Join-Path $BackupDir (Split-Path $dst -Leaf)
        Copy-Item -Path $bak -Destination $dst -Force
        Write-Host "[+] Restored $k"
    }
}

Write-Host "`n[+] Done. Check:"
Write-Host "    - devirt_chains/* for new chain pseudocodes"
Write-Host "    - EAC_DETECTION_TO_CHAIN_XREF.md for updated cross-reference"
Write-Host "    - tools/carved/ for carved runtime PE images"
