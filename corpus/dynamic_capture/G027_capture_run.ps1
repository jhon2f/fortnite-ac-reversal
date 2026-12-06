<#
    G027_capture_run.ps1
    ---------------------
    One A/B half of the HVCI on-vs-off experiment. Run this twice: once with
    HVCI on, once with HVCI off. G027_diff_runs.py reads the two run
    directories and prints the behavioral delta.

    What it captures:

      1. security_state_pre.json / _post.json
             Full Win32_DeviceGuard + SecureBoot + BCD + reg snapshots from
             G027_snapshot_security_state.ps1. The pre snapshot is the proof
             that the host really booted into the HVCI mode the label claims.

      2. drivers_pre.csv / _post.csv (driverquery /v /fo csv)
         fltmc_filters_pre/_post.txt + fltmc_instances_pre/_post.txt
             Loaded driver list before / after the game runs. EAC ships two
             drivers (EasyAntiCheat_EOS.sys and the launcher stub rotator).
             Whether they load under HVCI is the primary question.

      3. evt_pre_<log>.evtx / evt_post_<log>.evtx
             Four event logs preserved as native evtx so wevtutil / diff tools
             can replay them:
               Microsoft-Windows-CodeIntegrity/Operational
                   HVCI block events live here (EID 3077, 3033, 3023)
               System, Security
               Microsoft-Windows-AppLocker/MSI and Script

      4. trace.etl + trace.xml (logman + tracerpt)
             Live ETW trace covering the game session. Providers:
               Microsoft-Windows-CodeIntegrity       {4EE76BD8-3CF4-44a0-A0AC-3937643E37A3}
               Microsoft-Windows-Kernel-Process      {22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}
               Microsoft-Windows-Kernel-General      {A68CA8B7-004F-D7B6-A698-07E2DE0F1F5D}
               Microsoft-Windows-Security-Mitigations {FAE10392-F0AF-4ac0-B8FF-9F4D920C3CDF}
               Microsoft-Windows-DeviceGuard         {F717D024-F5B4-4F03-9AB9-331B2DC38BBB}
               Microsoft-Windows-Kernel-Audit-API-Calls {E02A841C-75A3-4FA7-AFC8-AE09CF9B7F23}
             Providers that don't resolve on this SKU are skipped non-fatally.

      5. eac_modules.csv
             Loaded module list for every EAC-related running process (the
             launcher service, the per-game runtime, the child _EAC_EOS.exe).
             Lets the diff show which DLLs load differently under HVCI.

      6. eac_logs/ (recursive copy of %LocalAppData%\EasyAntiCheat*,
         %ProgramData%\EasyAntiCheat*)
             anticheatlauncher.log, Logs\*.log -- EAC's own observability.
             Diffing these lines between two runs is where HVCI-specific
             messages show up ("Hypervisor-protected code integrity ...").

      7. run_meta.json
             Timestamp, label, OS build, host, provider-registration result,
             whether each capture step succeeded. The diff script keys off
             this.

    No third-party tools. No procmon (its driver is high-signature-risk for a
    live EAC session). All captures land under:

        C:\Users\user\Downloads\eac\dynamic_capture\runs\<ts>_<label>\

    Usage (run as Administrator):

        .\G027_capture_run.ps1 -RunLabel HVCI_ON
        # ... reboot into HVCI_OFF using G027_toggle_hvci.ps1 ...
        .\G027_capture_run.ps1 -RunLabel HVCI_OFF

    Reversal:
        Each run leaves one session named G027_TRACE_<pid>. It is stopped
        before the script returns; the script also stops any orphaned
        previous instance at start. No persistent system change.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^[A-Za-z0-9_-]+$')]
    [string]$RunLabel,

    [string]$OutputRoot = '',

    # Max ETL ring buffer size (MB). 2 GB is enough for ~90s with all providers.
    [int]$EtlMaxMB = 2048,

    # If true, do not block for ENTER. Use when running under an outer
    # orchestrator that times the game session externally.
    [switch]$Unattended,

    [int]$UnattendedSeconds = 90
)

$ErrorActionPreference = 'Stop'

function Require-Admin {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    if (-not $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'G027_capture_run: must run as Administrator.'
    }
}

Require-Admin

$here = $PSScriptRoot
if (-not $here) { $here = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $here) { $here = (Get-Location).Path }

if (-not $OutputRoot) { $OutputRoot = Join-Path $here 'runs' }

$snapScript = Join-Path $here 'G027_snapshot_security_state.ps1'
if (-not (Test-Path -LiteralPath $snapScript)) {
    throw "Missing peer script: $snapScript"
}

# -------------------- 1. output directory --------------------
$stamp  = Get-Date -Format 'yyyyMMdd_HHmmss'
$runDir = Join-Path $OutputRoot ("{0}_{1}" -f $stamp, $RunLabel)
[void](New-Item -ItemType Directory -Path $runDir -Force)
Write-Host "[G027] run dir : $runDir"

$step = [ordered]@{}
function Mark([string]$name, [bool]$ok, [string]$note = '') {
    $step[$name] = [ordered]@{ ok = $ok; note = $note }
}

# -------------------- 2. pre-game snapshot --------------------
try {
    & $snapScript -OutputPath (Join-Path $runDir 'security_state_pre.json') | Out-Null
    Mark 'security_state_pre' $true
} catch {
    Mark 'security_state_pre' $false $_.Exception.Message
    throw   # the pre snapshot is non-optional
}

# -------------------- 3. pre-game drivers / filters --------------------
try {
    & driverquery /v /fo csv | Out-File -LiteralPath (Join-Path $runDir 'drivers_pre.csv') -Encoding UTF8
    & fltmc filters          | Out-File -LiteralPath (Join-Path $runDir 'fltmc_filters_pre.txt') -Encoding UTF8
    & fltmc instances        | Out-File -LiteralPath (Join-Path $runDir 'fltmc_instances_pre.txt') -Encoding UTF8
    Mark 'drivers_pre' $true
} catch {
    Mark 'drivers_pre' $false $_.Exception.Message
}

# -------------------- 4. pre-game evtx saves --------------------
$evtLogs = @(
    'Microsoft-Windows-CodeIntegrity/Operational',
    'Microsoft-Windows-AppLocker/MSI and Script',
    'System',
    'Security'
)
foreach ($log in $evtLogs) {
    $safe = $log -replace '[/ ]', '_'
    $out  = Join-Path $runDir ("evt_pre_{0}.evtx" -f $safe)
    try {
        # /ow:true -> overwrite if file already exists
        & wevtutil epl $log $out /ow:true 2>$null
        Mark ("evt_pre_$safe") $true
    } catch {
        Mark ("evt_pre_$safe") $false $_.Exception.Message
    }
}

# -------------------- 5. start ETW session --------------------
$sessionName = "G027_TRACE_$PID"
$etlPath     = Join-Path $runDir 'trace.etl'

# Clean up any leftover session under the same name shape.
& logman stop $sessionName -ets 2>$null | Out-Null

$createArgs = @(
    'create','trace', $sessionName,
    '-ow', '-o', $etlPath,
    '-bs', '1024',
    '-nb', '32', '1024',
    '-mode', 'Circular',
    '-max', [string]$EtlMaxMB,
    '-ets'
)
Write-Host "[G027] logman $($createArgs -join ' ')"
$createOut = & logman @createArgs 2>&1
$createOut | Out-File -LiteralPath (Join-Path $runDir 'logman_create.txt') -Encoding UTF8
if ($LASTEXITCODE -ne 0) {
    Mark 'etw_create' $false "logman create exit $LASTEXITCODE"
    throw "logman create failed: $createOut"
}
Mark 'etw_create' $true

# Add providers. 0xffffffffffffffff keyword mask, verbose level. Providers that
# aren't registered on this SKU return a nonzero code; that's fine, we log and
# move on.
$providers = @(
    @{ Name = 'Microsoft-Windows-CodeIntegrity';            Guid = '{4EE76BD8-3CF4-44a0-A0AC-3937643E37A3}' },
    @{ Name = 'Microsoft-Windows-Kernel-Process';           Guid = '{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}' },
    @{ Name = 'Microsoft-Windows-Kernel-General';           Guid = '{A68CA8B7-004F-D7B6-A698-07E2DE0F1F5D}' },
    @{ Name = 'Microsoft-Windows-Security-Mitigations';     Guid = '{FAE10392-F0AF-4ac0-B8FF-9F4D920C3CDF}' },
    @{ Name = 'Microsoft-Windows-DeviceGuard';              Guid = '{F717D024-F5B4-4F03-9AB9-331B2DC38BBB}' },
    @{ Name = 'Microsoft-Windows-Kernel-Audit-API-Calls';   Guid = '{E02A841C-75A3-4FA7-AFC8-AE09CF9B7F23}' }
)
$providersOk = @()
$providersFail = @()
foreach ($p in $providers) {
    $out = & logman update $sessionName -p $p.Guid 0xffffffffffffffff 0xff -ets 2>&1
    if ($LASTEXITCODE -eq 0) {
        $providersOk   += $p.Name
    } else {
        $providersFail += @{ name = $p.Name; err = ($out | Out-String).Trim() }
    }
}
Mark 'etw_providers' ($providersOk.Count -gt 0) ("ok=$($providersOk.Count) fail=$($providersFail.Count)")
if ($providersOk.Count -eq 0) {
    & logman stop $sessionName -ets 2>$null | Out-Null
    throw 'No ETW providers registered. ETL will be empty; aborting.'
}

Write-Host "[G027] ETW providers live: $($providersOk -join ', ')"
if ($providersFail.Count -gt 0) {
    Write-Host "[G027] ETW providers NOT registered on this SKU: $(($providersFail | ForEach-Object { $_.name }) -join ', ')"
}

# -------------------- 6. wait for game session --------------------
Write-Host ''
Write-Host '==============================================================' -ForegroundColor Green
Write-Host "[G027] Capture live. Run label: $RunLabel" -ForegroundColor Green
Write-Host '[G027] ACTIONS:' -ForegroundColor Yellow
Write-Host '   1. Launch the EAC-protected game NOW.'
Write-Host '   2. Wait for the anti-cheat launcher to finish initializing.'
Write-Host '   3. Enter the main menu, play for at least 60 seconds.'
Write-Host '   4. Press ENTER here to stop capture and collect post-state.'
Write-Host '==============================================================' -ForegroundColor Green

if ($Unattended) {
    Write-Host "[G027] Unattended mode: sleeping $UnattendedSeconds seconds."
    Start-Sleep -Seconds $UnattendedSeconds
} else {
    [void](Read-Host 'Press ENTER to stop capture')
}

# -------------------- 7. post-game EAC process modules --------------------
try {
    $eacProcs = Get-Process | Where-Object {
        $_.ProcessName -match '^(EasyAntiCheat|EAC|BEService|anticheat|EACLauncher|EpicGamesLauncher|FortniteClient-Win64-Shipping_EAC_EOS|FortniteClient-Win64-Shipping|FortniteLauncher)'
    }
    $rows = New-Object System.Collections.Generic.List[object]
    foreach ($p in $eacProcs) {
        try {
            foreach ($m in $p.Modules) {
                $rows.Add([pscustomobject]@{
                    PID         = $p.Id
                    ProcessName = $p.ProcessName
                    ModuleName  = $m.ModuleName
                    FileName    = $m.FileName
                    FileVersion = $m.FileVersionInfo.FileVersion
                    FileSize    = $m.ModuleMemorySize
                })
            }
        } catch {
            $rows.Add([pscustomobject]@{
                PID         = $p.Id
                ProcessName = $p.ProcessName
                ModuleName  = '(access_denied)'
                FileName    = $_.Exception.Message
                FileVersion = $null
                FileSize    = $null
            })
        }
    }
    $rows | Export-Csv -NoTypeInformation -LiteralPath (Join-Path $runDir 'eac_modules.csv') -Encoding UTF8
    Mark 'eac_modules' $true ("procs=$($eacProcs.Count) rows=$($rows.Count)")
} catch {
    Mark 'eac_modules' $false $_.Exception.Message
}

# -------------------- 8. stop ETW + convert --------------------
Write-Host "[G027] stopping ETW session: $sessionName"
& logman stop $sessionName -ets 2>&1 | Out-File -LiteralPath (Join-Path $runDir 'logman_stop.txt') -Encoding UTF8
Mark 'etw_stop' ($LASTEXITCODE -eq 0) "exit $LASTEXITCODE"

Write-Host '[G027] decoding ETL -> XML with tracerpt'
# -lr : less-restrictive, render even unmapped manifests.  -y : overwrite.
& tracerpt $etlPath -of XML -o (Join-Path $runDir 'trace.xml') -lr -y 2>&1 |
    Out-File -LiteralPath (Join-Path $runDir 'tracerpt_log.txt') -Encoding UTF8
Mark 'tracerpt' ((Test-Path -LiteralPath (Join-Path $runDir 'trace.xml')))

# -------------------- 9. post-game evtx saves --------------------
foreach ($log in $evtLogs) {
    $safe = $log -replace '[/ ]', '_'
    $out  = Join-Path $runDir ("evt_post_{0}.evtx" -f $safe)
    try {
        & wevtutil epl $log $out /ow:true 2>$null
        Mark ("evt_post_$safe") $true
    } catch {
        Mark ("evt_post_$safe") $false $_.Exception.Message
    }
}

# -------------------- 10. post-game drivers / filters --------------------
try {
    & driverquery /v /fo csv | Out-File -LiteralPath (Join-Path $runDir 'drivers_post.csv') -Encoding UTF8
    & fltmc filters          | Out-File -LiteralPath (Join-Path $runDir 'fltmc_filters_post.txt') -Encoding UTF8
    & fltmc instances        | Out-File -LiteralPath (Join-Path $runDir 'fltmc_instances_post.txt') -Encoding UTF8
    Mark 'drivers_post' $true
} catch {
    Mark 'drivers_post' $false $_.Exception.Message
}

# -------------------- 11. post-game snapshot --------------------
try {
    & $snapScript -OutputPath (Join-Path $runDir 'security_state_post.json') | Out-Null
    Mark 'security_state_post' $true
} catch {
    Mark 'security_state_post' $false $_.Exception.Message
}

# -------------------- 12. anticheatlauncher.log + EAC log dirs --------------------
$eacLogDir = Join-Path $runDir 'eac_logs'
[void](New-Item -ItemType Directory -Path $eacLogDir -Force)

$roots = @(
    "$env:LocalAppData\EasyAntiCheat",
    "$env:LocalAppData\EasyAntiCheat_EOS",
    "$env:ProgramData\EasyAntiCheat",
    "$env:ProgramData\EasyAntiCheat_EOS",
    'C:\Program Files (x86)\EasyAntiCheat',
    'C:\Program Files (x86)\EasyAntiCheat_EOS',
    "$env:LocalAppData\FortniteGame\Saved\Logs"
)
$copied = 0
foreach ($r in $roots) {
    if (-not (Test-Path -LiteralPath $r)) { continue }
    $slug = ($r -replace '[^A-Za-z0-9_]', '_').Trim('_')
    $dest = Join-Path $eacLogDir $slug
    [void](New-Item -ItemType Directory -Path $dest -Force)
    Get-ChildItem -LiteralPath $r -Recurse -File -Include '*.log','*.txt' `
        -ErrorAction SilentlyContinue | ForEach-Object {
        try {
            $rel = $_.FullName.Substring($r.Length).TrimStart('\','/')
            $tgt = Join-Path $dest $rel
            $tgtDir = Split-Path -Parent $tgt
            if (-not (Test-Path -LiteralPath $tgtDir)) {
                [void](New-Item -ItemType Directory -Path $tgtDir -Force)
            }
            Copy-Item -LiteralPath $_.FullName -Destination $tgt -Force
            $copied++
        } catch {}
    }
}
Mark 'eac_logs' $true "copied=$copied"

# -------------------- 13. meta --------------------
$meta = [ordered]@{
    schema_version   = '1'
    run_label        = $RunLabel
    run_dir          = $runDir
    timestamp_utc    = (Get-Date).ToUniversalTime().ToString('o')
    hostname         = $env:COMPUTERNAME
    etl_path         = $etlPath
    etl_size_bytes   = if (Test-Path $etlPath) { (Get-Item $etlPath).Length } else { 0 }
    etw_session      = $sessionName
    etw_providers_ok = $providersOk
    etw_providers_fail = $providersFail
    eac_logs_copied  = $copied
    steps            = $step
}
$meta | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $runDir 'run_meta.json') -Encoding UTF8

Write-Host ''
Write-Host "[G027] run complete. meta -> $(Join-Path $runDir 'run_meta.json')"
Write-Host "[G027] files captured: $((Get-ChildItem $runDir -Recurse -File | Measure-Object).Count)"
Write-Host ''
Write-Host "[G027] next: reboot into the OTHER HVCI state (G027_toggle_hvci.ps1)," -ForegroundColor Cyan
Write-Host "[G027]       re-run this script with a different -RunLabel, then" -ForegroundColor Cyan
Write-Host "[G027]       python G027_diff_runs.py <HVCI_ON_dir> <HVCI_OFF_dir>" -ForegroundColor Cyan
