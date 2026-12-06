# User-mode pipe lifecycle. Dot-sourcing this file does not launch a process.
. (Join-Path $PSScriptRoot 'Broker-Reliability.ps1')
. (Join-Path $PSScriptRoot 'Broker-Storage.ps1')

function Assert-PipeCommand([string]$line) {
    if ($line -cmatch '^(pid|q)$') { return }
    if ($line -cmatch '^a 0x([0-9a-fA-F]+)$') {
        $size = [Convert]::ToUInt64($Matches[1], 16)
        if ($size -gt 0 -and $size -le 1048576) { return }
    }
    if ($line -cmatch '^r (?:0x)?([0-9a-fA-F]+) 0x([0-9a-fA-F]+)$') {
        $address = [Convert]::ToUInt64($Matches[1], 16)
        $size = [Convert]::ToUInt64($Matches[2], 16)
        if ($address -gt 0 -and $size -gt 0 -and $size -le 2048) { return }
    }
    if ($line -cmatch '^w (?:0x)?([0-9a-fA-F]+) ([0-9a-fA-F]+)$') {
        $address = [Convert]::ToUInt64($Matches[1], 16)
        if ($address -gt 0 -and $Matches[2].Length -le 1022 -and $Matches[2].Length % 2 -eq 0) { return }
    }
    throw "Rejected console command: $line"
}

function Assert-PipeCapture($Task, [string]$Name) {
    if ($Task.IsFaulted) { throw "$Name capture failed: $($Task.Exception.GetBaseException().Message)" }
    if ($Task.IsCanceled) { throw "$Name capture was canceled." }
}

function Assert-PipeInputHealth($Child, $StdoutCopy, $StderrCopy, [switch]$AllowExit) {
    Assert-PipeCapture $StdoutCopy 'stdout'
    Assert-PipeCapture $StderrCopy 'stderr'
    if (-not $AllowExit -and $Child.HasExited) {
        throw 'Console exited while input delivery was uncertain.'
    }
}

function Wait-PipeInput($Task, $Child, $StdoutCopy, $StderrCopy,
                        [int]$TimeoutMilliseconds = 5000, [switch]$AllowExit) {
    $timer = [Diagnostics.Stopwatch]::StartNew()
    while (-not $Task.IsCompleted) {
        Assert-PipeInputHealth $Child $StdoutCopy $StderrCopy -AllowExit:$AllowExit
        $remaining = $TimeoutMilliseconds - [int]$timer.ElapsedMilliseconds
        if ($remaining -le 0) { throw 'Console input timed out; delivery is uncertain and will not be retried.' }
        [void]$Task.Wait([Math]::Min(100, $remaining))
    }
    [void]$Task.GetAwaiter().GetResult()
    # Buffered writes often return an already completed task. They still need
    # the same checks before the next flush/line can be submitted.
    Assert-PipeInputHealth $Child $StdoutCopy $StderrCopy -AllowExit:$AllowExit
}

function Send-PipeLine($Child, [string]$Line, $StdoutCopy, $StderrCopy) {
    # An outstanding timed-out write may still complete later. The caller
    # poisons and holds the session; it never cancels/replays the operation.
    Assert-PipeInputHealth $Child $StdoutCopy $StderrCopy
    $isQuit = $Line -ceq 'q'
    Wait-PipeInput ($Child.StandardInput.WriteLineAsync($Line)) $Child $StdoutCopy $StderrCopy -AllowExit:$isQuit
    # q may complete the child's normal exit before the redundant flush.
    if ($isQuit -and $Child.HasExited) { return }
    Assert-PipeInputHealth $Child $StdoutCopy $StderrCopy -AllowExit:$isQuit
    Wait-PipeInput ($Child.StandardInput.FlushAsync()) $Child $StdoutCopy $StderrCopy -AllowExit:$isQuit
}

function Invoke-PipeBrokerLoop($Child, $StdoutCopy, $StderrCopy, $CaptureOwner, [switch]$CaptureRotation) {
    $sequence = 1
    $quitSent = $false
    while (-not $Child.HasExited) {
        Assert-PipeCapture $StdoutCopy 'stdout'
        Assert-PipeCapture $StderrCopy 'stderr'
        if (-not $quitSent) {
            $commandPath = Join-Path $sessionRoot ('{0:D6}.txt' -f $sequence)
            if (Test-Path -LiteralPath $commandPath) {
                $lines = Read-CommandFile $commandPath
                for ($index = 0; $index -lt $lines.Length; $index++) {
                    Assert-PipeCommand $lines[$index]
                    if ($lines[$index] -ceq 'q' -and $index -ne $lines.Length - 1) {
                        throw 'q must be the final command in a queue file.'
                    }
                }
                # Finish validation and logging before dispatching any command.
                # Never retry a batch after stdin may have accepted any bytes.
                Write-CommandBatchLog $lines
                foreach ($line in $lines) {
                    Send-PipeLine $Child $line $StdoutCopy $StderrCopy
                    if ($line -ceq 'q') { $quitSent = $true }
                }
                $sequence++
            }
            if (-not $quitSent -and $CaptureRotation) { Invoke-CaptureReset $CaptureOwner }
            if (-not $quitSent -and (Test-Path -LiteralPath (Join-Path $sessionRoot 'stop'))) {
                Send-PipeLine $Child 'q' $StdoutCopy $StderrCopy
                $quitSent = $true
            }
            if ($quitSent) { Write-Status 'stopping' 'q sent; waiting for hd2mem to exit.' }
        }
        Start-Sleep -Milliseconds 25
    }
}

function Wait-PipeCapture($Task, [string]$Name) {
    if ($null -eq $Task) { return }
    if (-not $Task.Wait(5000)) { throw "$Name capture did not finish after process exit." }
    Assert-PipeCapture $Task $Name
}

function Preserve-PipeBrokerChild($Child, $StdoutCopy, $StderrCopy) {
    # Keep stdin open and retain the existing process. A broken capture must
    # not fill the OS pipe and block the helper indefinitely: discard further
    # bytes only after the session has been marked unusable for clients.
    $draining = @{}
    while (-not $Child.HasExited) {
        foreach ($entry in @(@('stdout', $StdoutCopy), @('stderr', $StderrCopy))) {
            $name = $entry[0]
            $task = $entry[1]
            if (($null -eq $task -or $task.IsFaulted -or $task.IsCanceled) -and -not $draining.ContainsKey($name)) {
                $draining[$name] = $true
                try {
                    $source = if ($name -eq 'stdout') { $Child.StandardOutput.BaseStream } else { $Child.StandardError.BaseStream }
                    $draining[$name] = $source.CopyToAsync([IO.Stream]::Null)
                } catch { } # A closed pipe cannot be recovered; never send q.
            }
        }
        Start-Sleep -Milliseconds 250
    }
}

function Invoke-Hd2PipeBroker {
    param(
        [Parameter(Mandatory=$true)][string]$SessionDirectory,
        [Parameter(Mandatory=$true)][string]$ToolPath,
        [scriptblock]$CaptureFactory = {
            param($path, $isError)
            [IO.FileStream]::new($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::ReadWrite, 1)
        },
        [switch]$CaptureRotation
    )
    $ErrorActionPreference = 'Stop'
    $sessionRoot = [IO.Path]::GetFullPath($SessionDirectory)
    if (-not (Test-Path -LiteralPath $sessionRoot -PathType Container)) { throw 'Session directory must already exist.' }
    $utf8 = [Text.UTF8Encoding]::new($false)
    $child = $null
    $stdoutFile = $null
    $stderrFile = $null
    $stdoutCopy = $null
    $stderrCopy = $null
    $started = $false
    function Write-Status([string]$state, [string]$message) {
        $status = @{ state=$state; message=$message; utc=[DateTime]::UtcNow.ToString('o'); brokerPid=$PID }
        if ($CaptureRotation) { $status.capture_rotation = 1 }
        if ($started) { $status.childPid = $child.Id }
        Write-BrokerJson -Path (Join-Path $sessionRoot 'status.json') -Value $status
    }
    try {
        $isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
        if (-not $isAdmin) { throw 'Administrator rights are required.' }
        if ((Get-FileHash -LiteralPath $ToolPath -Algorithm SHA256).Hash -ne '75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1') {
            throw 'Tool SHA-256 changed.'
        }
        Write-Status 'starting' $ToolPath
        $startInfo = [Diagnostics.ProcessStartInfo]::new()
        $startInfo.FileName = $ToolPath
        $startInfo.WorkingDirectory = [IO.Path]::GetDirectoryName($ToolPath)
        $startInfo.UseShellExecute = $false
        $startInfo.RedirectStandardInput = $true
        $startInfo.RedirectStandardOutput = $true
        $startInfo.RedirectStandardError = $true
        $startInfo.CreateNoWindow = $true
        $stdoutFile = & $CaptureFactory (Join-Path $sessionRoot 'stdout.bin') $false
        $stderrFile = & $CaptureFactory (Join-Path $sessionRoot 'stderr.bin') $true
        $child = [Diagnostics.Process]::new()
        $child.StartInfo = $startInfo
        $started = $child.Start()
        if (-not $started) { throw 'The console process was not started.' }
        $stdoutCopy = $child.StandardOutput.BaseStream.CopyToAsync($stdoutFile)
        $stderrCopy = $child.StandardError.BaseStream.CopyToAsync($stderrFile)
        Write-Status 'running' "hd2mem pid $($child.Id)"
        Invoke-PipeBrokerLoop $child $stdoutCopy $stderrCopy $stdoutFile -CaptureRotation:$CaptureRotation
        Wait-PipeCapture $stdoutCopy 'stdout'
        Wait-PipeCapture $stderrCopy 'stderr'
        Write-Status 'exited' "hd2mem exit code $($child.ExitCode)"
    } catch {
        $failure = $_.Exception.ToString()
        Write-BrokerFault -SessionRoot $sessionRoot -Message $failure
        try { Write-Status 'error' $failure } catch { }
        if ($started -and -not $child.HasExited) {
            Preserve-PipeBrokerChild $child $stdoutCopy $stderrCopy
        }
    } finally {
        # A running helper is held above, never implicitly terminated here.
        if ($started -and $child.HasExited) {
            foreach ($pipe in @($child.StandardInput, $child.StandardOutput, $child.StandardError)) {
                try { $pipe.Dispose() } catch { }
            }
        }
        if ($stdoutFile) { try { $stdoutFile.Dispose() } catch { } }
        if ($stderrFile) { try { $stderrFile.Dispose() } catch { } }
        if ($child) { $child.Dispose() }
    }
}
