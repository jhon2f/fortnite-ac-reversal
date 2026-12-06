# Start once per Windows boot; preserve existing helper/game processes.
$ErrorActionPreference = 'Stop'
$root = if ($PSScriptRoot) { $PSScriptRoot } else { Split-Path -Parent $MyInvocation.MyCommand.Path }
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    try {
        Start-Process powershell.exe -Verb RunAs -WindowStyle Normal -ArgumentList ('-NoProfile -ExecutionPolicy Bypass -File "' + $PSCommandPath + '"') -ErrorAction Stop
    } catch {
        Write-Host 'Administrator rights were not granted. The memory console was not started.' -ForegroundColor Yellow
        [void](Read-Host 'Press Enter to close')
    }
    exit
}
try {
    . (Join-Path $root 'lib\Memory-Console.ps1')
    Write-Host '=== STEP 2: memory console ===' -ForegroundColor Cyan
    $candidates = @((Join-Path $root 'hd2mem.exe'), (Join-Path $root 'bin\hd2mem.exe'))
    $tool = $candidates | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1
    if (-not $tool) { throw 'hd2mem.exe not found. Copy the complete new-machine folder.' }
    Write-Host ('tool: ' + $tool)
    $stateRoot = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'Hd2Memory'
    $result = Invoke-Hd2MemoryConsole -ToolPath $tool -BrokerPath (Join-Path $root 'lib\Start-Session.ps1') `
        -SessionRoots @((Join-Path $root 'sessions'), (Join-Path (Split-Path -Parent $root) 'sessions')) `
        -StateDirectory $stateRoot -BrokerUsesToolPath
    Write-Host ('READY. ' + $result.Message) -ForegroundColor Green
    Write-Host ('Session: ' + $result.Session)
    $message = $result.Message
} catch {
    $message = $_.Exception.Message
    Write-Host $message -ForegroundColor Yellow
}
try { Add-Content -LiteralPath (Join-Path $root 'memory.log') -Value ((Get-Date -Format 'o') + ' ' + $message) -Encoding UTF8 } catch {}
Write-Host 'Closing this launcher does not stop the console.'
[void](Read-Host 'Press Enter to close')
