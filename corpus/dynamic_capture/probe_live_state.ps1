# probe_live_state.ps1 -- non-admin pre-flight probe of the currently live
# Fortnite session. Reads what Get-Process allows for the current user.
# Output: captures\live_state_<stamp>.txt
#
# Non-destructive. No attach. Nothing but Get-Process + tasklist.

$ErrorActionPreference = 'Continue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$capDir = Join-Path $here 'captures'
if (-not (Test-Path $capDir)) { New-Item -ItemType Directory -Path $capDir -Force | Out-Null }
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$out = Join-Path $capDir ("live_state_{0}.txt" -f $stamp)

$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine("=== Fortnite / EAC live state probe ===")
[void]$sb.AppendLine("Captured : $stamp UTC-local")
[void]$sb.AppendLine("User     : $env:USERDOMAIN\$env:USERNAME")
[void]$sb.AppendLine("")

[void]$sb.AppendLine("=== EAC + Fortnite processes ===")
$targets = Get-Process | Where-Object {
    $_.ProcessName -match '^(Fortnite|EasyAntiCheat|EOS)'
}
foreach ($p in $targets) {
    $st = try { $p.StartTime.ToString('s') } catch { 'n/a (protected)' }
    $ws = [int]($p.WorkingSet64 / 1MB)
    [void]$sb.AppendLine("PID=$($p.Id) `t$($p.ProcessName) `tStart=$st `tWS=${ws}MB")
}
[void]$sb.AppendLine("")

[void]$sb.AppendLine("=== Loaded eac_usermode_*.dll by PID (user-readable only) ===")
foreach ($p in $targets) {
    try {
        foreach ($m in $p.Modules) {
            if ($m.ModuleName -like 'eac_usermode_*.dll') {
                [void]$sb.AppendLine(("PID=$($p.Id) `tproc=$($p.ProcessName) `tstub=$($m.ModuleName) `tbase=0x{0:X} `tsize=0x{1:X}" -f $m.BaseAddress.ToInt64(), $m.ModuleMemorySize))
            }
        }
    } catch {
        [void]$sb.AppendLine("PID=$($p.Id) `tproc=$($p.ProcessName) `tmodules: ACCESS_DENIED (protected -- admin+tasklist needed)")
    }
}
[void]$sb.AppendLine("")

[void]$sb.AppendLine("=== EAC service status (sc.exe query) ===")
$sc = & sc.exe query EasyAntiCheat_EOS 2>&1
[void]$sb.AppendLine(($sc | Out-String).TrimEnd())
[void]$sb.AppendLine("")
$scSys = & sc.exe query EasyAntiCheat_EOSSys 2>&1
[void]$sb.AppendLine("sc query EasyAntiCheat_EOSSys:")
[void]$sb.AppendLine(($scSys | Out-String).TrimEnd())
[void]$sb.AppendLine("")

[void]$sb.AppendLine("=== Stub files currently on disk (System32) ===")
$stubs = Get-ChildItem 'C:\Windows\System32\eac_usermode_*.dll' -ErrorAction SilentlyContinue
foreach ($f in $stubs) {
    [void]$sb.AppendLine("$($f.Name) `tsize=$($f.Length) `tcreated=$($f.CreationTimeUtc.ToString('s'))Z `tmodified=$($f.LastWriteTimeUtc.ToString('s'))Z")
}
[void]$sb.AppendLine("")

[void]$sb.AppendLine("=== Live hash of EOSSDK + bootstrapper + first stub (drift vs BINARIES_PIN_MANIFEST.md) ===")
$drift = @(
    @{ Path='C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll';                  ExpectedSha256='7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2' },
    @{ Path='C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe'; ExpectedSha256='ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b' }
)
foreach ($d in $drift) {
    if (Test-Path $d.Path) {
        $h = (Get-FileHash -Algorithm SHA256 -LiteralPath $d.Path).Hash.ToLower()
        $status = if ($h -eq $d.ExpectedSha256) { 'MATCH' } else { 'DRIFT' }
        [void]$sb.AppendLine("[$status] $($d.Path)")
        [void]$sb.AppendLine("  live    = $h")
        [void]$sb.AppendLine("  pinned  = $($d.ExpectedSha256)")
    } else {
        [void]$sb.AppendLine("[MISSING] $($d.Path)")
    }
}
# Stub: hash whichever one(s) exist; the pin is a single capture so DRIFT here
# is expected unless Sam is on the exact pinned session.
if ($stubs) {
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("Stub hashes (pin was 052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112 for the 12/3 stub):")
    foreach ($f in $stubs) {
        try {
            $h = (Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLower()
            [void]$sb.AppendLine("  $($f.Name) `t$h")
        } catch {
            [void]$sb.AppendLine("  $($f.Name) `thash-error: $($_.Exception.Message)")
        }
    }
}

[void]$sb.AppendLine("")
[void]$sb.AppendLine("=== Live hash of driver + service + b.dll + a.dll (drift vs on-disk reference) ===")

# Resolve the driver's actual on-disk path from the service config — EAC does NOT
# install into C:\Windows\System32\drivers\. Its service config points at
# C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys (verified via
# `sc.exe qc EasyAntiCheat_EOSSys`). The driver LOADS via a section (Global\EasyAntiCheat_EOSBin)
# rather than the standard driver path at runtime, so System32\drivers is empty.
$drvLive = 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys'
$drvRef  = 'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
if ((Test-Path $drvLive) -and (Test-Path $drvRef)) {
    try {
        $hLive = (Get-FileHash -Algorithm SHA256 -LiteralPath $drvLive).Hash.ToLower()
        $hRef  = (Get-FileHash -Algorithm SHA256 -LiteralPath $drvRef).Hash.ToLower()
        $v = if ($hLive -eq $hRef) { 'MATCH' } else { 'DRIFT' }
        [void]$sb.AppendLine("[$v] driver EasyAntiCheat_EOS.sys (live at Program Files (x86)\EasyAntiCheat_EOS\)")
        [void]$sb.AppendLine("  live = $hLive")
        [void]$sb.AppendLine("  ref  = $hRef")
    } catch {
        [void]$sb.AppendLine("[HASH-ERR] driver EasyAntiCheat_EOS.sys : $($_.Exception.Message)")
    }
} elseif (Test-Path $drvLive) {
    try {
        $hLive = (Get-FileHash -Algorithm SHA256 -LiteralPath $drvLive).Hash.ToLower()
        [void]$sb.AppendLine("[NO-REF] driver EasyAntiCheat_EOS.sys")
        [void]$sb.AppendLine("  live = $hLive")
        [void]$sb.AppendLine("  (no on-disk reference at $drvRef)")
    } catch {
        [void]$sb.AppendLine("[HASH-ERR] driver live : $($_.Exception.Message)")
    }
} else {
    [void]$sb.AppendLine("[MISSING] driver live at $drvLive")
    [void]$sb.AppendLine("  note: driver is section-delivered (Global\EasyAntiCheat_EOSBin 96 MiB); absence of .sys on disk at runtime is expected if EAC has transitioned to pure-section load")
}

# Service binary (EasyAntiCheat_EOS.exe) — sits in the same install dir, no formal pin
$svcLive = 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe'
if (Test-Path $svcLive) {
    try {
        $hSvc = (Get-FileHash -Algorithm SHA256 -LiteralPath $svcLive).Hash.ToLower()
        $svcInfo = Get-Item -LiteralPath $svcLive
        [void]$sb.AppendLine("[REF-ONLY] service EasyAntiCheat_EOS.exe (live, not in pin manifest)")
        [void]$sb.AppendLine("  live-hash = $hSvc")
        [void]$sb.AppendLine("  size=$($svcInfo.Length) mtime=$($svcInfo.LastWriteTimeUtc.ToString('s'))Z")
    } catch {
        [void]$sb.AppendLine("[HASH-ERR] service exe : $($_.Exception.Message)")
    }
}

# b.dll pinned reference
$bRef = 'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll'
if (Test-Path $bRef) {
    $hBref = (Get-FileHash -Algorithm SHA256 -LiteralPath $bRef).Hash.ToLower()
    [void]$sb.AppendLine("[REF-ONLY] pinned b.dll EasyAntiCheat_EOS.dll")
    [void]$sb.AppendLine("  pinned-reference = $hBref")
    [void]$sb.AppendLine("  note: live b.dll is mapped in-process into Fortnite; dump via G002-pattern required for live hash")
}

# Live a.dll discovery across install roots (a.dll is EasyAntiCheat.packed.dll —
# the pre-flight shepherd; it may be section-delivered rather than on-disk).
$searchRoots = @(
    'C:\Program Files (x86)\EasyAntiCheat_EOS',
    'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat',
    'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64',
    'C:\ProgramData\Epic\EasyAntiCheat',
    'C:\ProgramData\EasyAntiCheat_EOS'
)
$liveFiles = @()
foreach ($r in $searchRoots) {
    if (Test-Path $r) {
        $liveFiles += Get-ChildItem -Path $r -Recurse -Filter 'EasyAntiCheat*.dll' -ErrorAction SilentlyContinue -File
        $liveFiles += Get-ChildItem -Path $r -Recurse -Filter 'EasyAntiCheat.packed*' -ErrorAction SilentlyContinue -File
    }
}
$liveFiles = $liveFiles | Sort-Object FullName -Unique
if ($liveFiles.Count -gt 0) {
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("Live EasyAntiCheat*.dll files discovered under install roots:")
    foreach ($f in $liveFiles) {
        try {
            $h = (Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLower()
            [void]$sb.AppendLine("  $($f.FullName)")
            [void]$sb.AppendLine("    size=$($f.Length) mtime=$($f.LastWriteTimeUtc.ToString('s'))Z sha256=$h")
        } catch {
            [void]$sb.AppendLine("  $($f.FullName) : hash-error $($_.Exception.Message)")
        }
    }
    $adllNov20Ref = 'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll'
    $adllLive = $liveFiles | Where-Object { $_.Name -like 'EasyAntiCheat.packed*' } | Select-Object -First 1
    if ($adllLive -and (Test-Path $adllNov20Ref)) {
        try {
            $hLive = (Get-FileHash -Algorithm SHA256 -LiteralPath $adllLive.FullName).Hash.ToLower()
            $hRef  = (Get-FileHash -Algorithm SHA256 -LiteralPath $adllNov20Ref).Hash.ToLower()
            $v = if ($hLive -eq $hRef) { 'MATCH' } else { 'DRIFT' }
            [void]$sb.AppendLine("")
            [void]$sb.AppendLine("[$v] a.dll live vs Nov-20 reference (G002 -OnDiskReference)")
            [void]$sb.AppendLine("  live-path = $($adllLive.FullName)")
            [void]$sb.AppendLine("  live-hash = $hLive")
            [void]$sb.AppendLine("  ref-path  = $adllNov20Ref")
            [void]$sb.AppendLine("  ref-hash  = $hRef")
            $decision = if ($v -eq 'MATCH') {
                'use G002 as-is (diff reflects pure runtime delta)'
            } else {
                'Copy-Item $live binaries\EasyAntiCheat.packed_live_<stamp>.dll ; re-point G002 -OnDiskReference'
            }
            [void]$sb.AppendLine("  decision  = $decision")
        } catch {
            [void]$sb.AppendLine("[HASH-ERR] a.dll drift : $($_.Exception.Message)")
        }
    }
} else {
    [void]$sb.AppendLine("")
    [void]$sb.AppendLine("No live EasyAntiCheat*.dll found under $($searchRoots.Count) install roots.")
    [void]$sb.AppendLine("  implication: a.dll (EasyAntiCheat.packed.dll) is not deployed as a standalone file;")
    [void]$sb.AppendLine("    it's section-delivered via Global\EasyAntiCheat_EOSBin or launcher resources.")
    [void]$sb.AppendLine("    Live hash requires in-memory capture via G002 (procdump PssCaptureSnapshot) against Fortnite PID.")
}

Set-Content -Path $out -Value $sb.ToString() -Encoding UTF8
Write-Host "[probe] wrote $out"
Get-Content -Path $out
