# File-only broker utilities. Dot-sourcing this file performs no I/O.

function Test-BrokerSharingViolation($Exception) {
    $cause = $Exception
    while ($cause.InnerException) { $cause = $cause.InnerException }
    return ($cause -is [IO.IOException] -and ($cause.HResult -band 0xffff) -in @(32, 33))
}

function Publish-BrokerJson {
    param(
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)]$Value,
        [switch]$NoReplace
    )
    $destination = [IO.Path]::GetFullPath($Path)
    $temporary = [IO.Path]::Combine([IO.Path]::GetDirectoryName($destination),
        ([IO.Path]::GetFileName($destination) + '.' + [Guid]::NewGuid().ToString('N') + '.tmp'))
    $owned = $false
    $stream = $null
    try {
        $json = ConvertTo-Json -InputObject $Value -Compress -Depth 10 -ErrorAction Stop
        $bytes = [Text.UTF8Encoding]::new($false).GetBytes($json)
        $stream = [IO.File]::Open($temporary, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        $owned = $true
        $stream.Write($bytes, 0, $bytes.Length)
        $stream.Flush($true)
        $stream.Dispose()
        $stream = $null
        for ($attempt = 1; $attempt -le 20; $attempt++) {
            try {
                if ($NoReplace -or -not [IO.File]::Exists($destination)) {
                    # Move never overwrites. This is also the fault marker's
                    # atomic first-writer-wins publication.
                    [IO.File]::Move($temporary, $destination)
                } else {
                    # PowerShell otherwise converts $null to an empty string
                    # for this .NET string parameter, which is an invalid path.
                    [IO.File]::Replace($temporary, $destination, [NullString]::Value)
                }
                $owned = $false
                return
            } catch {
                if ($NoReplace -and [IO.File]::Exists($destination)) { return }
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq 20) { throw }
                Start-Sleep -Milliseconds 25
            }
        }
    } finally {
        if ($stream) { $stream.Dispose() }
        if ($owned) {
            # Never clean up any file except the exact temporary file we created.
            try { [IO.File]::Delete($temporary) } catch {}
        }
    }
}

function Write-BrokerJson {
    param(
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)]$Value
    )
    Publish-BrokerJson -Path $Path -Value $Value
}

function Read-CommandFile([string]$Path, [int]$MaxAttempts = 20, [int]$DelayMilliseconds = 25,
                         [int]$MaxBytes = 1048576, [int]$MaxLines = 1024) {
    # Retry only acquisition, never dispatch: a partial command batch must not
    # be replayed after an uncertain pipe write.
    if ($MaxAttempts -lt 1 -or $DelayMilliseconds -lt 0 -or $MaxBytes -lt 1 -or $MaxLines -lt 1) {
        throw 'Invalid command file read bounds.'
    }
    $stream = $null
    $reader = $null
    try {
        for ($attempt = 1; $attempt -le $MaxAttempts; $attempt++) {
            try {
                # Deny writers while reading: the byte bound and parsed batch
                # refer to one complete published file, not a growing queue.
                $stream = [IO.File]::Open($Path, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
                break
            } catch {
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq $MaxAttempts) { throw }
                Start-Sleep -Milliseconds $DelayMilliseconds
            }
        }
        if ($stream.Length -gt $MaxBytes) { throw "Command file exceeds $MaxBytes bytes." }
        $reader = [IO.StreamReader]::new($stream, [Text.Encoding]::UTF8, $true, 4096)
        $lines = [Collections.Generic.List[string]]::new()
        while ($null -ne ($line = $reader.ReadLine())) {
            if ($lines.Count -ge $MaxLines) { throw "Command file exceeds $MaxLines lines." }
            $lines.Add($line)
        }
        return ,$lines.ToArray()
    } finally {
        if ($reader) { $reader.Dispose() }
        elseif ($stream) { $stream.Dispose() }
    }
}

function Write-BrokerFault {
    param(
        [Parameter(Mandatory = $true)][string]$SessionRoot,
        [Parameter(Mandatory = $true)][string]$Message
    )
    try {
        $path = Join-Path $SessionRoot 'memory-tools-desync.json'
        if ([IO.File]::Exists($path)) { return }
        $fault = [ordered]@{
            error = $Message
            utc = [DateTime]::UtcNow.ToString('o', [Globalization.CultureInfo]::InvariantCulture)
            source = 'broker'
        }
        Publish-BrokerJson -Path $path -Value $fault -NoReplace
    } catch {
        try { [Console]::Error.WriteLine('Broker fault: ' + $Message + ' (diagnostic could not be saved: ' + $_.Exception.Message + ')') }
        catch {}
    }
}
