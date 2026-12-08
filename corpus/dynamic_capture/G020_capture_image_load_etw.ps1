<#
    G020_capture_image_load_etw.ps1 -- ETW image-load capture for eac_usermode_*.dll

    Purpose
      Record every image-load event (and matching process-start events) system-wide
      while a game session runs, then export the subset where the loaded image name
      matches 'eac_usermode_*.dll'. The result lets the maintainer see:
        * which processes receive the stub (game, launcher, lsass, svchost, ...)
        * when it loads relative to process start (early CRT-time load vs. late
          injection via NtMapViewOfSection)
        * the ImageBase / ImageSize the stub maps at per process

    Transport
      Microsoft-Windows-Kernel-Process provider  {22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}
      Keyword 0x40 (KERNEL_PROCESS_TASK_IMAGE_LOAD) + 0x10 (PROCESS)
      Captures Image Load (event id 5) and Image Load with KPID (event id 10 on some SKUs).
      The post-filter below accepts both IDs.

    Usage
      1. Open an elevated PowerShell (admin required for the NT Kernel Logger session).
      2. .\G020_capture_image_load_etw.ps1 -Action Start
      3. Launch Fortnite / let EAC start up. Play for as long as you want to cover.
      4. .\G020_capture_image_load_etw.ps1 -Action Stop
      5. CSV/XML lands in .\captures\ next to this script.

    Output
      captures\eac_image_loads_<timestamp>.etl   -- raw ETL
      captures\eac_image_loads_<timestamp>.xml   -- tracerpt-decoded
      captures\eac_image_loads_<timestamp>.csv   -- filtered rows (eac_usermode_*.dll)
      captures\eac_process_map_<timestamp>.csv   -- pid -> image path snapshot

    Reversal
      Stop removes the ETW session. No persistent system change.
#>

[CmdletBinding()]
param(
    [ValidateSet('Start','Stop','Status')]
    [string]$Action = 'Start',

    # Session name. Fixed so Start / Stop can find the same session across invocations.
    [string]$SessionName = 'EAC_G020_ImageLoad',

    # Where captures land.
    [string]$OutDir = (Join-Path $PSScriptRoot 'captures')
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

function Get-TraceEtlPath([string]$stamp) {
    Join-Path $OutDir ("eac_image_loads_{0}.etl" -f $stamp)
}

# Microsoft-Windows-Kernel-Process -- verified GUID
$ProviderGuid = '{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}'
# KERNEL_PROCESS_TASK_IMAGE_LOAD (0x40) + KERNEL_PROCESS_TASK_PROCESS (0x10)
$Keywords = '0x50'
$Level    = '0x05'   # Verbose

switch ($Action) {

    'Start' {
        Assert-Admin
        New-OutDir

        # Clean up any orphaned prior session first (idempotent start).
        & logman stop $SessionName -ets 2>$null | Out-Null

        $stamp   = Get-Date -Format 'yyyyMMdd_HHmmss'
        $etlPath = Get-TraceEtlPath $stamp

        # Persist the stamp for the Stop action.
        $stampFile = Join-Path $OutDir ('.active_stamp_{0}' -f $SessionName)
        Set-Content -Path $stampFile -Value $stamp -Encoding ascii

        $args = @(
            'create','trace',$SessionName,
            '-ow','-o',$etlPath,
            '-p',$ProviderGuid,$Keywords,$Level,
            '-nb','16','256',
            '-bs','1024',
            '-mode','Circular',
            '-max','512',   # MB
            '-ets'
        )
        Write-Host "[G020] logman $($args -join ' ')"
        & logman @args | Out-Null

        # Also take a one-shot pid->image-path snapshot so matching unknown pids
        # later is possible even if the process has exited by export time.
        $pmapCsv = Join-Path $OutDir ("eac_process_map_{0}.csv" -f $stamp)
        Get-CimInstance Win32_Process |
            Select-Object ProcessId, ParentProcessId, Name, ExecutablePath, CommandLine, CreationDate |
            Export-Csv -NoTypeInformation -Path $pmapCsv -Encoding UTF8

        Write-Host "[G020] Session '$SessionName' started."
        Write-Host "[G020] ETL -> $etlPath"
        Write-Host "[G020] Process map -> $pmapCsv"
        Write-Host "[G020] Launch Fortnite now. When done: .\$($MyInvocation.MyCommand.Name) -Action Stop"
    }

    'Stop' {
        Assert-Admin

        $stampFile = Join-Path $OutDir ('.active_stamp_{0}' -f $SessionName)
        if (-not (Test-Path $stampFile)) {
            throw "No active session marker at $stampFile. Was Start ever run?"
        }
        $stamp   = (Get-Content $stampFile -Raw).Trim()
        $etlPath = Get-TraceEtlPath $stamp
        $xmlPath = [IO.Path]::ChangeExtension($etlPath, '.xml')
        $csvPath = [IO.Path]::ChangeExtension($etlPath, '.csv')

        Write-Host "[G020] logman stop $SessionName -ets"
        & logman stop $SessionName -ets | Out-Null

        if (-not (Test-Path $etlPath)) {
            throw "Expected ETL not found: $etlPath"
        }

        Write-Host "[G020] tracerpt decode -> $xmlPath"
        # -of XML  : decoded XML payload, one <Event> per record
        # -lr      : less-restrictive schema (unknown fields still render)
        # -y       : overwrite
        & tracerpt $etlPath -of XML -o $xmlPath -lr -y | Out-Null

        # Parse out eac_usermode_*.dll rows into CSV.
        Write-Host "[G020] Filtering for eac_usermode_*.dll -> $csvPath"

        [xml]$doc = Get-Content -Path $xmlPath -Raw
        $ns = New-Object System.Xml.XmlNamespaceManager($doc.NameTable)
        $ns.AddNamespace('e','http://schemas.microsoft.com/win/2004/08/events/event')

        $rows = New-Object System.Collections.Generic.List[object]
        foreach ($evt in $doc.SelectNodes('//e:Event', $ns)) {
            # EventID 5 = ImageLoad; EventID 10 is used on recent Win11 builds for
            # the kernel-process LoadImage notification. Capture both.
            $idNode = $evt.SelectSingleNode('e:System/e:EventID', $ns)
            if ($null -eq $idNode) { continue }
            $eid = [int]$idNode.InnerText
            if ($eid -ne 5 -and $eid -ne 10) { continue }

            # Pull every Data element under EventData; we match on name contents.
            $imgNode = $evt.SelectNodes("e:EventData/e:Data[@Name='ImageName']", $ns) |
                       Select-Object -First 1
            if ($null -eq $imgNode) {
                $imgNode = $evt.SelectNodes("e:EventData/e:Data[@Name='FileName']", $ns) |
                           Select-Object -First 1
            }
            if ($null -eq $imgNode) { continue }
            $imgText = [string]$imgNode.InnerText
            if ($imgText -notmatch 'eac_usermode_[0-9]+\.dll') { continue }

            $timeNode   = $evt.SelectSingleNode('e:System/e:TimeCreated', $ns)
            $execNode   = $evt.SelectSingleNode('e:System/e:Execution', $ns)
            $pidAttr    = if ($execNode) { $execNode.GetAttribute('ProcessID') } else { '' }
            $tidAttr    = if ($execNode) { $execNode.GetAttribute('ThreadID')  } else { '' }
            $time       = if ($timeNode) { $timeNode.GetAttribute('SystemTime') } else { '' }

            $base = ($evt.SelectNodes("e:EventData/e:Data[@Name='ImageBase']", $ns)        | Select-Object -First 1).InnerText
            $size = ($evt.SelectNodes("e:EventData/e:Data[@Name='ImageSize']", $ns)        | Select-Object -First 1).InnerText
            $chk  = ($evt.SelectNodes("e:EventData/e:Data[@Name='ImageCheckSum']", $ns)    | Select-Object -First 1).InnerText
            $tsp  = ($evt.SelectNodes("e:EventData/e:Data[@Name='TimeDateStamp']", $ns)    | Select-Object -First 1).InnerText
            $sign = ($evt.SelectNodes("e:EventData/e:Data[@Name='SignatureLevel']", $ns)   | Select-Object -First 1).InnerText
            $sig2 = ($evt.SelectNodes("e:EventData/e:Data[@Name='SignatureType']", $ns)    | Select-Object -First 1).InnerText

            $rows.Add([pscustomobject]@{
                SystemTime     = $time
                EventID        = $eid
                PID            = $pidAttr
                TID            = $tidAttr
                ImageName      = $imgText
                ImageBase      = $base
                ImageSize      = $size
                ImageCheckSum  = $chk
                TimeDateStamp  = $tsp
                SignatureLevel = $sign
                SignatureType  = $sig2
            })
        }

        $rows | Export-Csv -NoTypeInformation -Path $csvPath -Encoding UTF8

        Write-Host "[G020] Done. $($rows.Count) stub-load rows written to $csvPath"
        Remove-Item $stampFile -Force -ErrorAction SilentlyContinue
    }

    'Status' {
        & logman query $SessionName -ets 2>&1 | Write-Output
    }
}
