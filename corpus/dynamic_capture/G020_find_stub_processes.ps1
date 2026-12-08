<#
    G020_find_stub_processes.ps1 -- enumerate processes currently hosting eac_usermode_*.dll

    Walks the live process table, reads each process's loaded-module list via
    Get-Process.Modules (or tasklist /m fallback for access-denied processes),
    and emits a CSV of (pid, process_name, stub_filename, stub_base, stub_size,
    is_protected, integrity_level) -- the exact input that G020_hook_resolver_frida.py
    needs to target.

    No elevation required for user-owned processes; admin extends coverage to
    services (incl. lsass.exe where EAC injects the stub). Protected / PPL
    processes (lsass with Code Integrity, or Fortnite once EAC has kicked in)
    will show up in tasklist /m but the module base cannot be read without
    SeDebugPrivilege + non-PPL caller, so those rows will have empty bases
    and a protection flag.

    Output
      .\captures\eac_stub_hosts_<timestamp>.csv
#>

[CmdletBinding()]
param(
    [string]$OutDir = (Join-Path $PSScriptRoot 'captures'),
    [string]$Pattern = 'eac_usermode_'    # case-insensitive substring match
)

$ErrorActionPreference = 'Continue'

if (-not (Test-Path $OutDir)) {
    [void](New-Item -ItemType Directory -Path $OutDir -Force)
}
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$csv   = Join-Path $OutDir ("eac_stub_hosts_{0}.csv" -f $stamp)

Write-Host "[G020] Scanning live processes for '$Pattern'"

$rows = New-Object System.Collections.Generic.List[object]

# Fast path -- Get-Process returns Modules without a PInvoke call. Fails on
# processes we cannot open; we fall through to tasklist for those.
foreach ($proc in Get-Process) {
    try {
        foreach ($m in $proc.Modules) {
            if ($m.ModuleName -like "*$Pattern*") {
                $rows.Add([pscustomobject]@{
                    PID            = $proc.Id
                    ProcessName    = $proc.ProcessName
                    ExePath        = $proc.MainModule.FileName
                    StubName       = $m.ModuleName
                    StubPath       = $m.FileName
                    StubBase       = ('0x{0:X}' -f $m.BaseAddress.ToInt64())
                    StubSize       = ('0x{0:X}' -f $m.ModuleMemorySize)
                    StubEntryPoint = ('0x{0:X}' -f $m.EntryPointAddress.ToInt64())
                    Source         = 'Get-Process'
                })
            }
        }
    } catch {
        # Access denied / protected process; try tasklist fallback below.
    }
}

# tasklist /m covers processes Get-Process could not open. It reports module
# NAMES only (no base), but that is enough to flag PPL targets so the maintainer can
# decide whether early-attach is required.
$seenPids = $rows | Select-Object -ExpandProperty PID -Unique
$tasklistOut = & tasklist /fo csv /m "*$Pattern*" 2>$null
if ($LASTEXITCODE -eq 0 -and $tasklistOut) {
    $parsed = $tasklistOut | ConvertFrom-Csv
    foreach ($row in $parsed) {
        $thisPid = [int]$row.PID
        if ($seenPids -contains $thisPid) { continue }

        # Modules column looks like: eac_usermode_12345.dll,ntdll.dll
        $mods = $row.Modules -split '\s*,\s*' |
                Where-Object { $_ -like "*$Pattern*" }
        foreach ($m in $mods) {
            $rows.Add([pscustomobject]@{
                PID            = $thisPid
                ProcessName    = $row.'Image Name'
                ExePath        = ''
                StubName       = $m
                StubPath       = ''
                StubBase       = ''
                StubSize       = ''
                StubEntryPoint = ''
                Source         = 'tasklist (protected)'
            })
        }
    }
}

$rows | Export-Csv -NoTypeInformation -Path $csv -Encoding UTF8
Write-Host "[G020] $($rows.Count) stub host rows -> $csv"

# Also print to console for interactive triage.
$rows | Format-Table -AutoSize PID, ProcessName, StubName, StubBase, StubSize, Source
