<#
    G021_capture_stub_rotation.ps1 -- ETW file-create/delete trace for
                                      eac_usermode_<rand>.dll rotation cadence

    Purpose
      Measure how often the eac_usermode_* stub filename rotates, which
      process creates each new copy, and which process deletes the old
      ones. Results give the maintainer:
        * inter-birth interval stats (mean / median / stdev / min / max)
        * per-filename timeline with creator PID + deleter PID resolved
          to process image name
        * pre vs post snapshot diff of C:\Windows\System32\eac_usermode_*.dll
        * create-disposition breakdown (CREATE vs OPEN) per filename

    Transport
      Microsoft-Windows-Kernel-File provider  {EDD08927-9CC4-4E65-B970-C2560FB5C289}
      Keyword mask 0x1490:
        0x0010 KERNEL_FILE_KEYWORD_FILENAME          (events 10, 11)
        0x0080 KERNEL_FILE_KEYWORD_CREATE            (event 12)
        0x0400 KERNEL_FILE_KEYWORD_DELETE_PATH       (event 30)
        0x1000 KERNEL_FILE_KEYWORD_CREATE_NEW_FILE   (event 30 variant)
      Post-filter in the python parser isolates FileName/FilePath values
      matching 'eac_usermode_*.dll'.

    Usage
      1. Open an elevated PowerShell (ETW providers require admin).
      2. .\G021_capture_stub_rotation.ps1 -Action Start
      3. Launch Fortnite + play / idle for however long you want to cover.
         Minimum useful window: 15 minutes. Recommended: 60 minutes.
      4. .\G021_capture_stub_rotation.ps1 -Action Stop
      5. Reports land in .\captures\ next to this script.

    Output
      captures\stub_rotation_<stamp>.etl    -- raw circular ETL buffer
      captures\stub_rotation_<stamp>.xml    -- tracerpt-decoded
      captures\stub_rotation_<stamp>.json   -- structured parser output
      captures\stub_rotation_<stamp>.txt    -- human-readable summary
      captures\stub_pre_snap_<stamp>.json   -- directory snapshot before
      captures\stub_post_snap_<stamp>.json  -- directory snapshot after
      captures\eac_process_map_<stamp>.csv  -- pid->image path at Start time

    Reversal
      Stop removes the ETW session. No persistent system change.
      ETL/XML can be deleted after review; nothing writes outside .\captures\.
#>

[CmdletBinding()]
param(
    [ValidateSet('Start','Stop','Status')]
    [string]$Action = 'Start',

    [string]$SessionName = 'EAC_G021_StubRotation',

    [string]$OutDir = (Join-Path $PSScriptRoot 'captures'),

    # Only used by Stop. If the parser is in the same directory as this
    # script, auto-detect; otherwise override.
    [string]$ParserScript = (Join-Path $PSScriptRoot 'G021_parse_stub_rotation.py')
)

$ErrorActionPreference = 'Stop'

function Assert-Admin {
    $wi = [Security.Principal.WindowsIdentity]::GetCurrent()
    $wp = New-Object Security.Principal.WindowsPrincipal($wi)
    if (-not $wp.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw 'This script must run elevated (ETW kernel providers require admin).'
    }
}

function New-OutDir {
    if (-not (Test-Path $OutDir)) {
        [void](New-Item -ItemType Directory -Path $OutDir -Force)
    }
}

function Get-StubSnapshot {
    # Hash is useful to confirm content-identical rotation (we've seen all
    # historical copies share SHA256 052C169C1F7384E119A75CA02E12E808...).
    Get-ChildItem 'C:\Windows\System32\eac_usermode_*.dll' -ErrorAction SilentlyContinue |
        ForEach-Object {
            [pscustomobject]@{
                Name         = $_.Name
                FullName     = $_.FullName
                Length       = $_.Length
                CreationUtc  = $_.CreationTimeUtc.ToString('o')
                LastWriteUtc = $_.LastWriteTimeUtc.ToString('o')
                Sha256       = (Get-FileHash $_.FullName -Algorithm SHA256).Hash
            }
        }
}

function Get-TraceEtlPath([string]$stamp) {
    Join-Path $OutDir ("stub_rotation_{0}.etl" -f $stamp)
}

# Microsoft-Windows-Kernel-File -- verified via `logman query providers`
$ProviderGuid = '{EDD08927-9CC4-4E65-B970-C2560FB5C289}'
$Keywords     = '0x1490'   # FILENAME | CREATE | DELETE_PATH | CREATE_NEW_FILE
$Level        = '0x05'     # Verbose

switch ($Action) {

    'Start' {
        Assert-Admin
        New-OutDir

        # Idempotent start: kill any orphan session with our name first.
        & logman stop $SessionName -ets 2>$null | Out-Null

        $stamp   = Get-Date -Format 'yyyyMMdd_HHmmss'
        $etlPath = Get-TraceEtlPath $stamp

        # Marker file lets Stop know which stamp to resume.
        $stampFile = Join-Path $OutDir ('.active_stamp_{0}' -f $SessionName)
        Set-Content -Path $stampFile -Value $stamp -Encoding ascii

        # Pre-snapshot of stub files on disk.
        $preSnap = Join-Path $OutDir ("stub_pre_snap_{0}.json" -f $stamp)
        $pre     = Get-StubSnapshot
        if ($null -eq $pre) { $pre = @() }
        ,@($pre) | ConvertTo-Json -Depth 4 | Out-File $preSnap -Encoding utf8
        Write-Host ("[G021] pre-snapshot wrote {0} stub file(s) -> {1}" -f $pre.Count, $preSnap)

        # Pid -> image path snapshot (so we can resolve PIDs that die before Stop).
        $pmapCsv = Join-Path $OutDir ("eac_process_map_{0}.csv" -f $stamp)
        Get-CimInstance Win32_Process |
            Select-Object ProcessId, ParentProcessId, Name, ExecutablePath, CommandLine, CreationDate |
            Export-Csv -NoTypeInformation -Path $pmapCsv -Encoding UTF8

        # Circular 512 MB cap keeps disk bounded even if provider is noisy.
        # Narrow keyword mask already drops reads/writes/queries at the kernel.
        $args = @(
            'create','trace',$SessionName,
            '-ow','-o',$etlPath,
            '-p',$ProviderGuid,$Keywords,$Level,
            '-nb','16','256',
            '-bs','1024',
            '-mode','Circular',
            '-max','512',
            '-ets'
        )
        Write-Host "[G021] logman $($args -join ' ')"
        & logman @args | Out-Null

        Write-Host "[G021] Session '$SessionName' started."
        Write-Host "[G021] ETL -> $etlPath"
        Write-Host "[G021] Process map -> $pmapCsv"
        Write-Host "[G021] Launch Fortnite now. When done: .\$($MyInvocation.MyCommand.Name) -Action Stop"
    }

    'Stop' {
        Assert-Admin

        $stampFile = Join-Path $OutDir ('.active_stamp_{0}' -f $SessionName)
        if (-not (Test-Path $stampFile)) {
            throw "No active session marker at $stampFile. Was Start ever run?"
        }
        $stamp    = (Get-Content $stampFile -Raw).Trim()
        $etlPath  = Get-TraceEtlPath $stamp
        $xmlPath  = [IO.Path]::ChangeExtension($etlPath, '.xml')
        $jsonPath = [IO.Path]::ChangeExtension($etlPath, '.json')
        $txtPath  = [IO.Path]::ChangeExtension($etlPath, '.txt')
        $preSnap  = Join-Path $OutDir ("stub_pre_snap_{0}.json" -f $stamp)
        $postSnap = Join-Path $OutDir ("stub_post_snap_{0}.json" -f $stamp)
        $pmapCsv  = Join-Path $OutDir ("eac_process_map_{0}.csv" -f $stamp)

        Write-Host "[G021] logman stop $SessionName -ets"
        & logman stop $SessionName -ets | Out-Null

        if (-not (Test-Path $etlPath)) {
            throw "Expected ETL not found: $etlPath"
        }

        # Post-snapshot BEFORE the parser runs (so it's closest to real post-session state).
        $post = Get-StubSnapshot
        if ($null -eq $post) { $post = @() }
        ,@($post) | ConvertTo-Json -Depth 4 | Out-File $postSnap -Encoding utf8
        Write-Host ("[G021] post-snapshot wrote {0} stub file(s) -> {1}" -f $post.Count, $postSnap)

        Write-Host "[G021] tracerpt decode -> $xmlPath"
        & tracerpt $etlPath -of XML -o $xmlPath -lr -y | Out-Null

        if (-not (Test-Path $ParserScript)) {
            throw "Parser script not found: $ParserScript"
        }

        Write-Host "[G021] python $ParserScript ..."
        & python $ParserScript `
            --xml $xmlPath `
            --pre $preSnap `
            --post $postSnap `
            --pmap $pmapCsv `
            --json $jsonPath `
            --txt $txtPath
        if ($LASTEXITCODE -ne 0) {
            throw "Parser failed with exit code $LASTEXITCODE"
        }

        Write-Host ""
        Write-Host "[G021] DONE"
        Write-Host "    ETL  : $etlPath"
        Write-Host "    XML  : $xmlPath"
        Write-Host "    JSON : $jsonPath"
        Write-Host "    TXT  : $txtPath"
        Remove-Item $stampFile -Force -ErrorAction SilentlyContinue
    }

    'Status' {
        & logman query $SessionName -ets 2>&1 | Write-Output
    }
}
