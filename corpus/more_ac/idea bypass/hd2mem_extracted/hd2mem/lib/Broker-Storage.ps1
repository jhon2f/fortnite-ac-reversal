# Storage helpers shared by the installed and portable brokers.
. (Join-Path $PSScriptRoot 'Broker-Reliability.ps1')

function Write-CommandLog([string]$line) {
    Write-CommandBatchLog @($line)
}
function Write-CommandBatchLog([string[]]$lines) {
    $path = Join-Path $sessionRoot 'commands.log'
    $timestamp = [DateTime]::UtcNow.ToString('o')
    $text = [Text.StringBuilder]::new()
    foreach ($line in $lines) { [void]$text.Append($timestamp).Append(' > ').Append($line).Append("`r`n") }
    $bytes = $utf8.GetBytes($text.ToString())
    $stream = $null
    try {
        # Retry only obtaining the handle. Once rotation or append begins, an
        # I/O failure has an uncertain outcome and must never replay this batch.
        for ($attempt = 1; $attempt -le 20; $attempt++) {
            try {
                $stream = [IO.File]::Open($path, [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::Write, [IO.FileShare]::Read)
                break
            } catch {
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq 20) { throw }
                Start-Sleep -Milliseconds 25
            }
        }
        if ($stream.Length -ge 2MB) { $stream.SetLength(0) }
        [void]$stream.Seek(0, [IO.SeekOrigin]::End)
        $stream.Write($bytes, 0, $bytes.Length)
        $stream.Flush()
    } finally {
        if ($stream) { $stream.Dispose() }
    }
}
function Invoke-CaptureReset($captureOwner) {
    $request = Join-Path $sessionRoot 'capture-reset.request'
    if (!(Test-Path -LiteralPath $request)) { return }
    $reader = $null
    $writer = $null
    $owned = $false
    $ack = Join-Path $sessionRoot 'capture-reset.ack'
    $temporary = $ack + '.' + [Guid]::NewGuid().ToString('N') + '.tmp'
    try {
        # Acquire a stable, bounded token before touching the capture. A short
        # exclusive reader/editor lock is retryable; a partial reset is not.
        for ($attempt = 1; $attempt -le 20; $attempt++) {
            try {
                $reader = [IO.File]::Open($request, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
                break
            } catch {
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq 20) { throw }
                Start-Sleep -Milliseconds 25
            }
        }
        if ($reader.Length -ne 32) { throw 'Invalid capture reset token length.' }
        $bytes = [byte[]]::new(32)
        $count = 0
        while ($count -lt $bytes.Length) {
            $read = $reader.Read($bytes, $count, $bytes.Length - $count)
            if ($read -eq 0) { throw 'Incomplete capture reset token.' }
            $count += $read
        }
        $token = [Text.Encoding]::ASCII.GetString($bytes)
        if ($token -cnotmatch '\A[0-9a-f]{32}\z') { throw 'Invalid capture reset token.' }
        # Prepare all acknowledgement bytes before reset, and publish only the
        # complete token after the request is consumed. Readers never see a
        # truncated acknowledgement during replacement.
        $writer = [IO.File]::Open($temporary, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        $owned = $true
        $writer.Write($bytes, 0, $bytes.Length)
        $writer.Flush($true)
        $writer.Dispose()
        $writer = $null
        $captureOwner.ResetCapture() # Exactly once; never inside a retry loop.
        $reader.Dispose()
        $reader = $null
        for ($attempt = 1; $attempt -le 20; $attempt++) {
            try { [IO.File]::Delete($request); break }
            catch {
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq 20) { throw }
                Start-Sleep -Milliseconds 25
            }
        }
        for ($attempt = 1; $attempt -le 20; $attempt++) {
            try {
                if ([IO.File]::Exists($ack)) {
                    [IO.File]::Replace($temporary, $ack, [NullString]::Value)
                } else {
                    [IO.File]::Move($temporary, $ack)
                }
                $owned = $false
                return
            } catch {
                if (-not (Test-BrokerSharingViolation $_.Exception) -or $attempt -eq 20) { throw }
                Start-Sleep -Milliseconds 25
            }
        }
    } finally {
        if ($reader) { $reader.Dispose() }
        if ($writer) { $writer.Dispose() }
        if ($owned) { try { [IO.File]::Delete($temporary) } catch {} }
    }
}
