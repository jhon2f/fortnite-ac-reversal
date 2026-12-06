$files = Get-ChildItem -Path $PSScriptRoot -Filter '*.ps1' | Where-Object { $_.Name -ne '_syntax_check.ps1' }
foreach ($f in $files) {
    $err = $null
    [void][System.Management.Automation.PSParser]::Tokenize((Get-Content -Raw $f.FullName), [ref]$err)
    if ($err.Count -gt 0) {
        Write-Host "FAIL: $($f.Name)" -ForegroundColor Red
        $err | ForEach-Object { Write-Host "  $($_.Message)" }
    } else {
        Write-Host "OK: $($f.Name)" -ForegroundColor Green
    }
}
