# META3 — one-shot orchestrator: collect then diff.
#
# Runs:
#   1. META3_collect_history.py     -> dynamic_capture/collected/
#   2. META3_build_diff_matrix.py   -> dynamic_capture/diff/
#
# Exit codes:
#   0  success
#   2  collection failed
#   3  diff-matrix build failed
#
# Env vars honored:
#   $env:VT_API_KEY  — optional, enables VirusTotal metadata enrichment
#   $env:MB_AUTH_KEY — optional, enables MalwareBazaar metadata enrichment
#   $env:META3_PY    — optional, path to a specific Python interpreter
#
# Runtime: local-only path runs in ~2-10 min depending on how deep the walk
# roots are and how many anticheatlauncher backup logs sit in %AppData%.

$ErrorActionPreference = 'Stop'
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

$Py = if ($env:META3_PY) { $env:META3_PY } else { 'python' }
try {
    & $Py --version | Out-Host
} catch {
    Write-Error "python not on PATH; set `$env:META3_PY or install python"
    exit 2
}

Write-Host "`n=== META3 phase 1: collection ===`n" -ForegroundColor Cyan
& $Py (Join-Path $ScriptDir 'META3_collect_history.py')
if ($LASTEXITCODE -ne 0) {
    Write-Error "collection phase failed (exit $LASTEXITCODE)"
    exit 2
}

Write-Host "`n=== META3 phase 2: diff matrix ===`n" -ForegroundColor Cyan
& $Py (Join-Path $ScriptDir 'META3_build_diff_matrix.py')
if ($LASTEXITCODE -ne 0) {
    Write-Error "diff-matrix build failed (exit $LASTEXITCODE)"
    exit 3
}

Write-Host "`n=== META3 complete ===" -ForegroundColor Green
Write-Host "Corpus:  $ScriptDir\collected\"
Write-Host "Diffs:   $ScriptDir\diff\"
Write-Host "Summary: $ScriptDir\diff\summary.md"
exit 0
