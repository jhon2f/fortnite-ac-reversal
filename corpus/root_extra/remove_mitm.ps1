# remove_mitm.ps1 - undo setup_mitm.ps1. Run as Administrator.
$ErrorActionPreference = 'SilentlyContinue'

$hostsPath = "$env:WINDIR\System32\drivers\etc\hosts"
$lines = Get-Content $hostsPath | Where-Object { $_ -notmatch '153-92-1-5\.nip\.io' }
Set-Content -Path $hostsPath -Value $lines
Write-Host "[+] hosts entry removed"

Get-ChildItem Cert:\LocalMachine\Root | Where-Object { $_.Subject -match '153-92-1-5' -or $_.Issuer -match '153-92-1-5' } | ForEach-Object {
    Remove-Item $_.PSPath
    Write-Host "[+] removed cert $($_.Thumbprint)"
}

ipconfig /flushdns | Out-Null
Write-Host "[*] clean."
pause
