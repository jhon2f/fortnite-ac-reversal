# META7_restore_from_backup.ps1
#
# Emergency / standalone restore. Does not run the probe. Point it at a
# dynamic_capture\backups\<ts>\ directory produced by META7_run.ps1 and it
# will:
#   1. Locate original_eac_usermode_*.dll inside that dir.
#   2. Derive the live stub path (same leaf in C:\Windows\System32).
#   3. takeown + grant Admins:F on the live stub.
#   4. Overwrite the live stub with backup bytes.
#   5. Verify sha256 round-trip.
#   6. Restore the ACL snapshot (stub.acl.txt) via icacls /restore.
#   7. Set owner back to NT SERVICE\TrustedInstaller.
#
# Use when META7_run.ps1 crashed between install and restore.
#
# Usage:
#   powershell -ExecutionPolicy Bypass -File META7_restore_from_backup.ps1 -BackupDir "C:\Users\user\Downloads\eac\dynamic_capture\backups\20261205_142200"

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$BackupDir
)

$ErrorActionPreference = 'Stop'

function Say($msg) { Write-Host ("[META7-restore {0}] {1}" -f (Get-Date -Format 'HH:mm:ss'), $msg) }
function Sha256 { param([string]$p) (Get-FileHash -Algorithm SHA256 -Path $p).Hash.ToLower() }

$pr = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw "Must run elevated."
}

if (-not (Test-Path $BackupDir)) { throw "BackupDir not found: $BackupDir" }

$origFile = Get-ChildItem -Path $BackupDir -Filter 'original_eac_usermode_*.dll' -File |
    Select-Object -First 1
if (-not $origFile) { throw "no original_eac_usermode_*.dll in $BackupDir" }

$leaf = ($origFile.Name -replace '^original_','')
$live = Join-Path 'C:\Windows\System32' $leaf
Say ("backup  = {0}" -f $origFile.FullName)
Say ("target  = {0}" -f $live)

takeown /f $live 2>&1 | Out-Null
icacls $live /grant "Administrators:(F)" /c | Out-Null

Copy-Item -LiteralPath $origFile.FullName -Destination $live -Force

$liveHash = Sha256 $live
$wantHash = Sha256 $origFile.FullName
if ($liveHash -ne $wantHash) {
    throw "VERIFY FAILED: live=$liveHash backup=$wantHash"
}
Say ("restore OK (sha256 {0})" -f $liveHash)

$aclSave = Join-Path $BackupDir 'stub.acl.txt'
if (Test-Path $aclSave) {
    icacls 'C:\Windows\System32' /restore $aclSave /c | Out-Null
    Say "ACL snapshot applied"
} else {
    Say "no ACL snapshot found - skipping ACL restore"
}

icacls $live /setowner "NT SERVICE\TrustedInstaller" /c | Out-Null
Say "owner reset to NT SERVICE\TrustedInstaller"

$sig = Get-AuthenticodeSignature -FilePath $live
Say ("Authenticode now: {0}" -f $sig.Status)
if ($sig.Status -ne 'Valid') {
    Say "WARNING: Authenticode is not Valid after restore. Compare sha256 vs backup manually."
}
