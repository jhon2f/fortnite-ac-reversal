# User-mode launch coordination only. This file never starts, stops, or commands hd2mem.

function Enter-Hd2LauncherLock {
    $mutex = [Threading.Mutex]::new($false, 'Global\Hd2MemoryLauncher')
    try {
        $acquired = $false
        try { $acquired = $mutex.WaitOne(0) }
        catch [Threading.AbandonedMutexException] { $acquired = $true }
        if (-not $acquired) {
            throw 'Another memory launcher is already running. Use its existing window.'
        }
        return $mutex
    } catch {
        $mutex.Dispose()
        throw
    }
}

function Exit-Hd2LauncherLock {
    param([Threading.Mutex]$Mutex)
    if ($null -ne $Mutex) {
        try { $Mutex.ReleaseMutex() }
        finally { $Mutex.Dispose() }
    }
}

function Get-Hd2BootId {
    try {
        $systems = @(Get-CimInstance -ClassName Win32_OperatingSystem -ErrorAction Stop)
        if ($systems.Count -ne 1) { throw 'Expected one operating-system boot timestamp.' }
        $boot = $systems[0].LastBootUpTime
        if ($boot -isnot [DateTime] -or $boot.Kind -eq [DateTimeKind]::Unspecified) {
            throw 'Operating-system boot timestamp has no known timezone.'
        }
        $bootUtc = $boot.ToUniversalTime()
        if ($bootUtc.Year -lt 2000 -or $bootUtc -gt [DateTime]::UtcNow) {
            throw 'Operating-system boot timestamp is invalid.'
        }
        return $bootUtc.ToString('o', [Globalization.CultureInfo]::InvariantCulture)
    } catch {
        throw "Cannot safely identify this Windows boot; no new memory console will be started. $($_.Exception.Message)"
    }
}

function Get-Hd2LaunchRecordPath {
    param(
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$StateDirectory,
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$BootId
    )
    $sha = [Security.Cryptography.SHA256]::Create()
    try { $digest = $sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($BootId)) }
    finally { $sha.Dispose() }
    $name = 'launch-' + [BitConverter]::ToString($digest).Replace('-', '').ToLowerInvariant() + '.json'
    return [IO.Path]::Combine([IO.Path]::GetFullPath($StateDirectory), $name)
}

function Get-Hd2LaunchRecord {
    param(
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$StateDirectory,
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$BootId
    )
    $path = Get-Hd2LaunchRecordPath $StateDirectory $BootId
    try {
        # Do not use File.Exists: it hides access errors and would permit a retry.
        $json = [IO.File]::ReadAllText($path)
    } catch [IO.FileNotFoundException] {
        return $null
    } catch [IO.DirectoryNotFoundException] {
        return $null
    } catch {
        throw "Cannot read memory launch record '$path'; refusing a new launch. $($_.Exception.Message)"
    }
    try {
        # PS 7.5+ otherwise converts ISO JSON strings to DateTime automatically,
        # including bootId. Keep exact persisted strings for strict validation.
        $jsonOptions = @{ InputObject = $json; ErrorAction = 'Stop' }
        if ((Get-Command ConvertFrom-Json).Parameters.ContainsKey('DateKind')) {
            $jsonOptions.DateKind = 'String'
        }
        $record = ConvertFrom-Json @jsonOptions
        if ($null -eq $record -or $record -is [Array] -or
            $record.schemaVersion -ne 1 -or
            $record.bootId -isnot [string] -or $record.bootId -cne $BootId -or
            $record.sessionPath -isnot [string] -or [string]::IsNullOrWhiteSpace($record.sessionPath) -or
            $record.attemptedUtc -isnot [string]) {
            throw 'Unexpected launch record fields.'
        }
        $attemptedUtc = [DateTime]::ParseExact($record.attemptedUtc, 'o',
            [Globalization.CultureInfo]::InvariantCulture, [Globalization.DateTimeStyles]::RoundtripKind)
        if ($attemptedUtc.Kind -ne [DateTimeKind]::Utc) { throw 'Launch timestamp is not UTC.' }
        return $record
    } catch {
        throw "Invalid memory launch record '$path'; refusing a new launch. $($_.Exception.Message)"
    }
}

function Set-Hd2LaunchRecord {
    param(
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$StateDirectory,
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$BootId,
        [Parameter(Mandatory = $true)][ValidateNotNullOrEmpty()][string]$SessionPath
    )
    $path = Get-Hd2LaunchRecordPath $StateDirectory $BootId
    $record = [pscustomobject]@{
        schemaVersion = 1
        bootId = $BootId
        sessionPath = [IO.Path]::GetFullPath($SessionPath)
        attemptedUtc = [DateTime]::UtcNow.ToString('o', [Globalization.CultureInfo]::InvariantCulture)
    }
    $bytes = [Text.Encoding]::UTF8.GetBytes(($record | ConvertTo-Json -Compress))
    $stream = $null
    try {
        [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($path))
        # CreateNew is the atomic reservation. Never overwrite it, even after a
        # failed start/write: an incomplete reservation must also prevent retries.
        $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        $stream.Write($bytes, 0, $bytes.Length)
        $stream.Flush($true)
    } catch {
        throw "Cannot reserve a new memory launch for this Windows boot; refusing to start. Record: '$path'. $($_.Exception.Message)"
    } finally {
        if ($null -ne $stream) { $stream.Dispose() }
    }
    return $record
}
