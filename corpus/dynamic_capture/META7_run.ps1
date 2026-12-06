# META7_run.ps1
#
# Stub-replacement probe orchestrator. One-shot. Reversible. Local-only.
#
# Flow:
#   1. Require elevation.
#   2. Select the most recently modified C:\Windows\System32\eac_usermode_*.dll
#      (or whatever -StubPath specifies).
#   3. Back up original bytes + ACL + owner to dynamic_capture\backups\<ts>\.
#   4. Produce a one-byte-patched copy via META7_patch_stub.py (NOP in .text
#      INT3 pad, Authenticode digest invalidated, exec path unchanged).
#   5. Confirm Authenticode: original = Valid, patched = HashMismatch.
#   6. takeown + grant Admins:F, then copy patched OVER the live stub.
#   7. Record the current anticheatlauncher.log length.
#   8. Prompt user to launch the EAC-gated game. Wait up to -WaitSeconds
#      (default 180) for the log to grow AND decide.
#   9. Diff the new log lines. Classify as REJECTED / ACCEPTED / REPLACED
#      (EAC overwrote our patched file) / INCONCLUSIVE.
#  10. ALWAYS restore the original bytes + ACL + owner in a finally block.
#      Verify restore by sha256 round-trip against the backup.
#  11. Write META7_result_<ts>.json next to the backup.
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File META7_run.ps1
#   powershell -ExecutionPolicy Bypass -File META7_run.ps1 -StubPath C:\Windows\System32\eac_usermode_485212454814.dll -WaitSeconds 300
#   powershell -ExecutionPolicy Bypass -File META7_run.ps1 -DryRun        # patch+verify only, no System32 write

[CmdletBinding()]
param(
    [string]$StubPath = "",
    [string]$LauncherLog = "",
    [int]$WaitSeconds = 180,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
$script:here = Split-Path -Parent $MyInvocation.MyCommand.Path
$script:ts = Get-Date -Format 'yyyyMMdd_HHmmss'
$script:backupRoot = Join-Path $here ("backups\" + $ts)
$script:resultPath = Join-Path $here ("META7_result_${ts}.json")
$script:transcript = Join-Path $here ("META7_transcript_${ts}.log")

function Say($msg) { Write-Host ("[META7 {0}] {1}" -f (Get-Date -Format 'HH:mm:ss'), $msg) }

function Require-Admin {
    $pr = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw "META7 must run elevated. Right-click PowerShell > Run as Administrator."
    }
}

function Get-LatestStub {
    $all = Get-ChildItem -Path 'C:\Windows\System32\eac_usermode_*.dll' -File -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending
    if (-not $all) { throw "No C:\Windows\System32\eac_usermode_*.dll found. EAC not installed?" }
    return $all[0].FullName
}

function Find-LauncherLog {
    $root = Join-Path $env:APPDATA 'EasyAntiCheat'
    if (-not (Test-Path $root)) { return $null }
    $cand = Get-ChildItem -Path $root -Recurse -Filter 'anticheatlauncher.log' -File -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending
    if ($cand) { return $cand[0].FullName } else { return $null }
}

function Sha256 { param([string]$p) (Get-FileHash -Algorithm SHA256 -Path $p).Hash.ToLower() }

function Snapshot-Acl { param([string]$p) icacls $p /save (Join-Path $backupRoot "stub.acl.txt") /c | Out-Null }

function Restore-Acl {
    param([string]$p)
    $aclSave = Join-Path $backupRoot "stub.acl.txt"
    if (Test-Path $aclSave) {
        $dir = Split-Path -Parent $p
        $leaf = Split-Path -Leaf $p
        # icacls /restore is directory-scoped, reads lines matching file names
        icacls $dir /restore $aclSave /c | Out-Null
    }
    # Restore owner to TrustedInstaller (EAC stubs ship with this owner)
    takeown /f $p /a 2>&1 | Out-Null
    icacls $p /setowner "NT SERVICE\TrustedInstaller" /c | Out-Null
}

function Take-Ownership { param([string]$p)
    takeown /f $p 2>&1 | Out-Null
    icacls $p /grant "Administrators:(F)" /c | Out-Null
}

function Get-SigStatus { param([string]$p)
    $s = Get-AuthenticodeSignature -FilePath $p
    [pscustomobject]@{
        status    = $s.Status.ToString()
        message   = $s.StatusMessage
        signer    = if ($s.SignerCertificate) { $s.SignerCertificate.Subject } else { '' }
    }
}

# -------------------------------------------------------------------------
Start-Transcript -Path $transcript -Force | Out-Null
try {
    if (-not $DryRun) { Require-Admin }

    if (-not $StubPath) { $StubPath = Get-LatestStub }
    if (-not (Test-Path $StubPath)) { throw "Stub not found: $StubPath" }

    if (-not $LauncherLog) { $LauncherLog = Find-LauncherLog }
    if (-not $LauncherLog) { Say "WARNING: no anticheatlauncher.log found yet. Will monitor APPDATA\EasyAntiCheat recursively."; $LauncherLog = $null }

    New-Item -ItemType Directory -Force -Path $backupRoot | Out-Null
    Say ("backup_root = {0}" -f $backupRoot)
    Say ("stub        = {0}" -f $StubPath)
    $showLog = if ($LauncherLog) { $LauncherLog } else { '<not yet created>' }
    Say ("launch_log  = {0}" -f $showLog)

    # Preserve original bytes + metadata
    $origBackup = Join-Path $backupRoot ("original_" + (Split-Path -Leaf $StubPath))
    Copy-Item -LiteralPath $StubPath -Destination $origBackup -Force
    $origHash = Sha256 $origBackup
    Say ("original sha256 = {0}" -f $origHash)

    Snapshot-Acl -p $StubPath

    # Produce patched copy via python
    $patched = Join-Path $backupRoot ("patched_" + (Split-Path -Leaf $StubPath))
    $pyScript = Join-Path $here 'META7_patch_stub.py'
    if (-not (Test-Path $pyScript)) { throw "META7_patch_stub.py missing next to this .ps1" }

    Say "calling python patcher..."
    $pyOut = & python $pyScript $origBackup $patched 2>&1
    $pyOut | ForEach-Object { Say ("  py: {0}" -f $_) }
    if ($LASTEXITCODE -ne 0) { throw "META7_patch_stub.py exit $LASTEXITCODE" }
    $patchedHash = Sha256 $patched
    if ($patchedHash -eq $origHash) { throw "patcher produced identical bytes" }

    # Authenticode state: original Valid, patched HashMismatch
    $sigOrig    = Get-SigStatus $origBackup
    $sigPatched = Get-SigStatus $patched
    Say ("sig(orig)    = {0}" -f $sigOrig.status)
    Say ("sig(patched) = {0}" -f $sigPatched.status)
    if ($sigOrig.status -ne 'Valid')          { Say "WARN: original is not Valid before we start. $($sigOrig.message)" }
    if ($sigPatched.status -eq 'Valid')       { throw "patched file still Valid - patcher did not land in signed region" }

    if ($DryRun) {
        Say "DryRun: not touching System32. Done."
        $verdict = @{ dry_run = $true; orig_sha256 = $origHash; patched_sha256 = $patchedHash; sig_orig = $sigOrig.status; sig_patched = $sigPatched.status } | ConvertTo-Json -Depth 4
        Set-Content -LiteralPath $resultPath -Value $verdict -Encoding UTF8
        return
    }

    # Install patched over live stub
    Say "taking ownership of $StubPath"
    Take-Ownership -p $StubPath
    Say "copying patched -> live stub"
    Copy-Item -LiteralPath $patched -Destination $StubPath -Force
    $liveAfterInstallHash = Sha256 $StubPath
    if ($liveAfterInstallHash -ne $patchedHash) {
        throw "install verify failed: live sha256 $liveAfterInstallHash != patched $patchedHash"
    }
    Say "patched stub installed. live sha256 = $liveAfterInstallHash"

    # Snapshot launcher-log length before user launches game
    $preLen = 0
    $preLogPath = $LauncherLog
    if ($preLogPath -and (Test-Path $preLogPath)) { $preLen = (Get-Item $preLogPath).Length }
    $watchDirs = @(
        (Join-Path $env:APPDATA 'EasyAntiCheat'),
        (Join-Path $env:LOCALAPPDATA 'EasyAntiCheat')
    ) | Where-Object { Test-Path $_ }
    $preLogSnapshot = @{}
    foreach ($d in $watchDirs) {
        Get-ChildItem -Path $d -Recurse -Filter 'anticheatlauncher.log' -File -ErrorAction SilentlyContinue |
            ForEach-Object { $preLogSnapshot[$_.FullName] = $_.Length }
    }

    # User action
    Say ""
    Say ("==== LAUNCH THE EAC-GATED GAME NOW (up to {0}s). ====" -f $WaitSeconds)
    Say ("If the launcher rejects the stub, expect: anticheatlauncher.log 'certificate'/'signing'/'module' error,")
    Say ("or launcher exit != 301, or no success message, or EAC silently rewrites $StubPath back to a Valid signature.")
    Say ""

    $deadline = (Get-Date).AddSeconds($WaitSeconds)
    $rejected = $false
    $accepted = $false
    $replaced = $false
    $reasons = New-Object System.Collections.Generic.List[string]
    $newLogLines = New-Object System.Collections.Generic.List[string]
    $patternReject = '(?i)(signing certificate|module invalid|not trusted|integrity|hash mismatch|signature|verif|reject|failed to load|certificate)'
    $patternAccept = '(?i)successfully loaded in-game|301, ''Easy Anti-Cheat successfully loaded'
    while ((Get-Date) -lt $deadline -and -not ($rejected -or $accepted -or $replaced)) {
        Start-Sleep -Seconds 2

        # (a) EAC silently rewrote the live stub?
        if (Test-Path $StubPath) {
            $nowHash = Sha256 $StubPath
            if ($nowHash -ne $patchedHash) {
                $replaced = $true
                $reasons.Add("live stub sha256 changed by external process: $nowHash")
                break
            }
        } else {
            $replaced = $true
            $reasons.Add("live stub was deleted by external process")
            break
        }

        # (b) New lines in the known launcher log?
        $allLaunchers = @()
        foreach ($d in $watchDirs) {
            $allLaunchers += Get-ChildItem -Path $d -Recurse -Filter 'anticheatlauncher.log' -File -ErrorAction SilentlyContinue
        }
        foreach ($f in $allLaunchers) {
            $oldLen = if ($preLogSnapshot.ContainsKey($f.FullName)) { $preLogSnapshot[$f.FullName] } else { 0 }
            $curLen = $f.Length
            if ($curLen -gt $oldLen) {
                $fs = [System.IO.File]::Open($f.FullName,'Open','Read','ReadWrite')
                try {
                    $null = $fs.Seek($oldLen,'Begin')
                    $sr = New-Object System.IO.StreamReader($fs)
                    while (-not $sr.EndOfStream) {
                        $line = $sr.ReadLine()
                        if ($line) {
                            $newLogLines.Add("[{0}] {1}" -f $f.Name, $line)
                            if ($line -match $patternAccept) { $accepted = $true }
                            if ($line -match $patternReject) { $rejected = $true; $reasons.Add("log hit: $line") }
                        }
                    }
                    $sr.Dispose()
                } finally { $fs.Dispose() }
                $preLogSnapshot[$f.FullName] = $curLen
            }
        }
    }

    $verdictLabel = 'INCONCLUSIVE'
    if ($rejected -and -not $accepted) { $verdictLabel = 'REJECTED' }
    elseif ($replaced -and -not $accepted) { $verdictLabel = 'REPLACED_BY_EAC' }
    elseif ($accepted -and -not $rejected) { $verdictLabel = 'ACCEPTED_NO_CHECK' }
    elseif ($accepted -and $rejected)      { $verdictLabel = 'MIXED' }

    Say ""
    Say ("VERDICT: {0}" -f $verdictLabel)
    foreach ($r in $reasons) { Say ("  - {0}" -f $r) }

    $result = [ordered]@{
        timestamp          = $ts
        stub_path          = $StubPath
        backup_dir         = $backupRoot
        orig_sha256        = $origHash
        patched_sha256     = $patchedHash
        live_sha256_after_install = $liveAfterInstallHash
        sig_original       = $sigOrig
        sig_patched        = $sigPatched
        patch_byte_offset  = '0x1FFE  (tail INT3 pad in .text, see META7_patch_stub.py output)'
        rejected           = $rejected
        accepted           = $accepted
        replaced_by_eac    = $replaced
        verdict            = $verdictLabel
        reasons            = $reasons
        new_log_lines      = $newLogLines
    }
    $result | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $resultPath -Encoding UTF8
    Say ("result JSON: {0}" -f $resultPath)
}
catch {
    Say ("FATAL: {0}" -f $_.Exception.Message)
    $failResult = [ordered]@{
        timestamp = $ts
        error     = $_.Exception.Message
        trace     = $_.ScriptStackTrace
    }
    $failResult | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $resultPath -Encoding UTF8
}
finally {
    # Reversal: restore original bytes + ACL + owner, verify, report
    if (-not $DryRun -and $StubPath -and (Test-Path (Join-Path $backupRoot ('original_' + (Split-Path -Leaf $StubPath))))) {
        try {
            Say "restoring original stub..."
            $origBackup = Join-Path $backupRoot ("original_" + (Split-Path -Leaf $StubPath))
            Take-Ownership -p $StubPath
            Copy-Item -LiteralPath $origBackup -Destination $StubPath -Force
            $postHash = Sha256 $StubPath
            $wantHash = Sha256 $origBackup
            if ($postHash -ne $wantHash) {
                Say ("RESTORE MISMATCH: live={0} backup={1}  (run META7_restore_from_backup.ps1 manually)" -f $postHash, $wantHash)
            } else {
                Say ("restore OK (sha256 {0})" -f $postHash)
            }
            Restore-Acl -p $StubPath
            Say "ACL + owner restored"
        } catch {
            Say ("RESTORE ERROR: {0}" -f $_.Exception.Message)
            Say "RUN THIS NOW: powershell -NoProfile -ExecutionPolicy Bypass -File META7_restore_from_backup.ps1 -BackupDir `"$backupRoot`""
        }
    }
    Stop-Transcript | Out-Null
}
