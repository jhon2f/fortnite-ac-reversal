# Process/session lifecycle only. No helper commands, driver unloading or retries.
. (Join-Path $PSScriptRoot 'Session-Lifecycle.ps1')

function Read-Hd2ConsoleOutput([string]$Session) {
    $stream = $null
    try {
        $stream = [IO.File]::Open((Join-Path $Session 'stdout.bin'), 'Open', 'Read', 'ReadWrite')
        $bytes = New-Object byte[] 65536
        $count = $stream.Read($bytes, 0, $bytes.Length)
        return [Text.Encoding]::UTF8.GetString($bytes, 0, $count)
    } catch { return '' }
    finally { if ($stream) { $stream.Dispose() } }
}

function Get-Hd2StartupFailure([string]$Text) {
    foreach ($pattern in @('DriverEntry returned (0x[0-9a-f]+)', 'NtLoadDriver Status (0x[0-9a-f]+)')) {
        $match = [regex]::Match($Text, $pattern, 'IgnoreCase')
        if ($match.Success -and [Convert]::ToUInt64($match.Groups[1].Value.Substring(2), 16) -ne 0) {
            return ('Driver initialization failed: ' + $match.Groups[1].Value + '. The session is kept; no reload will be attempted.')
        }
    }
    if ($Text -match 'Failed to register') { return 'Driver registration failed. No reload will be attempted.' }
    return ''
}

function Get-Hd2ConsoleState([string[]]$SessionRoots, [string]$BootId) {
    $boot = [DateTimeOffset]::Parse($BootId)
    $names = @{}
    foreach ($process in @(Get-Process -Name hd2mem,powershell,pwsh -ErrorAction SilentlyContinue)) {
        $names[[int]$process.Id] = $process.ProcessName.ToLowerInvariant()
    }
    $result = [pscustomobject]@{
        ActiveSession = $null; AttemptSession = $null; BlockReason = ''
        HelperCount = @($names.Values | Where-Object { $_ -eq 'hd2mem' }).Count
    }
    $directories = @(foreach ($sessionRoot in $SessionRoots) {
        if (Test-Path -LiteralPath $sessionRoot -PathType Container) {
            Get-ChildItem -LiteralPath $sessionRoot -Directory -ErrorAction SilentlyContinue
        }
    }) | Sort-Object LastWriteTime -Descending
    foreach ($directory in $directories) {
        $statusPath = Join-Path $directory.FullName 'status.json'
        if (-not (Test-Path -LiteralPath $statusPath -PathType Leaf)) { continue }
        try {
            # A corrupt status from an earlier boot cannot describe a current
            # session. Check proven file age before parsing; uncertain/current
            # files still fail closed through the catch below.
            $statusFile = Get-Item -LiteralPath $statusPath -ErrorAction Stop
            if ($statusFile.LastWriteTimeUtc -isnot [DateTime]) { throw 'Session status age could not be verified.' }
            if ([DateTimeOffset]::new($statusFile.LastWriteTimeUtc) -lt $boot) { continue }
            $status = Get-Content -LiteralPath $statusPath -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
            # PowerShell 7 may deserialize ISO timestamps as DateTime, while
            # Windows PowerShell leaves strings. Avoid a culture-dependent
            # DateTime-to-string conversion before comparing boot timestamps.
            if ($status.utc -is [DateTimeOffset]) {
                $recorded = $status.utc
            } elseif ($status.utc -is [DateTime]) {
                $recorded = [DateTimeOffset]::new($status.utc)
            } elseif ($status.utc -is [string]) {
                $recorded = [DateTimeOffset]::Parse($status.utc, [Globalization.CultureInfo]::InvariantCulture)
            } else {
                throw 'Session status has no valid timestamp.'
            }
            # Legacy launches predate the persistent guard. Current-boot
            # evidence prevents a repeat after the helper has exited.
            if ($recorded -lt $boot -or $recorded -gt [DateTimeOffset]::UtcNow.AddMinutes(1)) { continue }
            $result.AttemptSession = $directory.FullName
            if ($status.state -ne 'running' -or $status.message -notmatch '^hd2mem pid (\d+)$') { continue }
            $helperPid = [int]$Matches[1]
            if ($status.brokerPid -isnot [int] -and $status.brokerPid -isnot [long]) { continue }
            $brokerPid = [int]$status.brokerPid
            if ($names[$helperPid] -ne 'hd2mem' -or $names[$brokerPid] -notin @('powershell', 'pwsh')) { continue }
            $failure = Get-Hd2StartupFailure (Read-Hd2ConsoleOutput $directory.FullName)
            if ($failure) { $result.BlockReason = $failure; continue }
            if (Test-Path -LiteralPath (Join-Path $directory.FullName 'memory-tools-desync.json')) {
                $result.BlockReason = 'The existing session has an uncertain response. Its files and processes are kept for review.'
                continue
            }
            # Never insert a probe into a stream owned by the panel.
            # Connect performs the actual protocol and game checks.
            $result.ActiveSession = $directory.FullName
            return $result
        } catch {
            $result.BlockReason = 'A session status could not be verified. No existing process will be stopped.'
        }
    }
    return $result
}

function Invoke-Hd2MemoryConsole {
    param(
        [Parameter(Mandatory=$true)][string]$ToolPath,
        [Parameter(Mandatory=$true)][string]$BrokerPath,
        [Parameter(Mandatory=$true)][string[]]$SessionRoots,
        [Parameter(Mandatory=$true)][string]$StateDirectory,
        [switch]$BrokerUsesToolPath
    )
    $mutex = $null
    try {
        $mutex = Enter-Hd2LauncherLock
        $bootId = Get-Hd2BootId
        $state = Get-Hd2ConsoleState $SessionRoots $bootId
        $record = Get-Hd2LaunchRecord $StateDirectory $bootId
        if ($state.ActiveSession) {
            if (-not $record) { [void](Set-Hd2LaunchRecord $StateDirectory $bootId $state.ActiveSession) }
            return [pscustomobject]@{ Ready=$true; Session=$state.ActiveSession
                Message='Existing console session kept. Press Connect in the panel to verify game access.' }
        }
        if ($state.AttemptSession -and -not $record) {
            $record = Set-Hd2LaunchRecord $StateDirectory $bootId $state.AttemptSession
        }
        if ($state.BlockReason) { throw $state.BlockReason }
        if ($state.HelperCount) {
            throw 'hd2mem is already running, but its broker session could not be verified. It has been left running; a second copy was not started.'
        }
        if ($record) {
            throw ('A console launch was already attempted during this Windows boot. No second driver load was attempted. Restart Windows if the previous console is no longer usable. Previous session: ' + $record.sessionPath)
        }
        if (@(Get-Process -Name helldivers2,start_protected_game -ErrorAction SilentlyContinue).Count) {
            throw 'Close the game yourself before the first console launch. No game or helper process was stopped.'
        }
        if (-not (Test-Path -LiteralPath $BrokerPath -PathType Leaf)) { throw "Missing broker: $BrokerPath" }
        if ((Get-FileHash -LiteralPath $ToolPath -Algorithm SHA256 -ErrorAction Stop).Hash -ne '75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1') {
            throw 'The memory helper differs from the expected build. It was not started.'
        }
        $session = Join-Path $SessionRoots[0] ('mem-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [Guid]::NewGuid().ToString('N').Substring(0,8))
        [void][IO.Directory]::CreateDirectory($session)
        # Reserve before dispatch. An uncertain start must not trigger a retry.
        [void](Set-Hd2LaunchRecord $StateDirectory $bootId $session)
        $arguments = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', ('"' + $BrokerPath + '"'), '-SessionDirectory', ('"' + $session + '"'))
        if ($BrokerUsesToolPath) { $arguments += @('-ToolPath', ('"' + $ToolPath + '"')) }
        Write-Host 'Starting one console session...'
        Start-Process powershell.exe -ArgumentList $arguments -WindowStyle Hidden -ErrorAction Stop
        $timer = [Diagnostics.Stopwatch]::StartNew()
        while ($timer.Elapsed.TotalSeconds -lt 30) {
            Start-Sleep -Milliseconds 250
            $banner = Read-Hd2ConsoleOutput $session
            $failure = Get-Hd2StartupFailure $banner
            if ($failure) { throw $failure }
            $path = Join-Path $session 'status.json'
            if (-not (Test-Path -LiteralPath $path)) { continue }
            try { $status = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json } catch { continue }
            if ($status.state -in @('error', 'exited')) { throw ('Console stopped: ' + $status.message) }
            if ($status.state -eq 'running' -and $banner -match 'DriverEntry returned 0x0(?:\s|$)') {
                $fresh = Get-Hd2ConsoleState $SessionRoots $bootId
                if ($fresh.ActiveSession -eq $session) {
                    return [pscustomobject]@{ Ready=$true; Session=$session
                        Message='Console initialized. Start the game, then use Connect in the panel to verify game access.' }
                }
            }
        }
        throw ('Console startup was not confirmed. The session is kept and will not be restarted automatically: ' + $session)
    } finally {
        if ($mutex) { Exit-Hd2LauncherLock $mutex }
    }
}
