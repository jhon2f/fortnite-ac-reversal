<#
    G027_snapshot_security_state.ps1
    ---------------------------------
    Snapshot of the host's VBS / HVCI / Secure Boot / hypervisor posture at a
    single point in time. Writes a self-describing JSON document that
    G027_diff_runs.py consumes to compute the HVCI_ON vs HVCI_OFF delta.

    What it captures (all native, no third-party tools):

      * Win32_DeviceGuard (root\Microsoft\Windows\DeviceGuard WMI class):
          AvailableSecurityProperties
          CodeIntegrityPolicyEnforcementStatus
          InstanceIdentifier
          RequiredSecurityProperties
          SecurityServicesConfigured          (0=None, 1=CredGuard, 2=HVCI, 3=SMM, ...)
          SecurityServicesRunning             (same enum; RUNNING is what matters)
          UsermodeCodeIntegrityPolicyEnforcementStatus
          Version
          VirtualizationBasedSecurityStatus   (0=Off, 1=Configured but not running, 2=Running)

      * Confirm-SecureBootUEFI                (True / False / N/A on legacy BIOS)

      * HVCI persistent registry keys:
          HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard
          HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity
          HKLM\SOFTWARE\Policies\Microsoft\Windows\DeviceGuard       (GPO overlay, may be absent)

      * BCD: hypervisorlaunchtype + current loader + nointegritychecks + testsigning

      * Hypervisor runtime presence:
          CPUID.1:ECX bit 31 via Get-CimInstance Win32_Processor
          IsVirtualMachine on Win32_ComputerSystem
          hvdetect-equivalent via vmms.exe / vmcompute service state

      * Loaded DeviceGuard-adjacent drivers:
          hvci.sys, hvix64.exe, hvax64.exe, SecureKernel, skci.dll (via query)

      * System build info (OSBuild, UBR, EditionID) so diffs across patches are legible.

    Writes a single JSON file. Nothing else. No reboot. No state change.

    Usage
      .\G027_snapshot_security_state.ps1 -OutputPath C:\...\state.json
      .\G027_snapshot_security_state.ps1                       # prints to stdout

    Reversal
      None required. Read-only.
#>

[CmdletBinding()]
param(
    [string]$OutputPath = ''
)

$ErrorActionPreference = 'Stop'

function Get-DeviceGuardWmi {
    try {
        $dg = Get-CimInstance -ClassName Win32_DeviceGuard `
            -Namespace 'root\Microsoft\Windows\DeviceGuard' -ErrorAction Stop
        if ($null -eq $dg) { return $null }
        return [ordered]@{
            AvailableSecurityProperties                 = @($dg.AvailableSecurityProperties)
            CodeIntegrityPolicyEnforcementStatus        = [int]$dg.CodeIntegrityPolicyEnforcementStatus
            UsermodeCodeIntegrityPolicyEnforcementStatus= [int]$dg.UsermodeCodeIntegrityPolicyEnforcementStatus
            SecurityServicesConfigured                  = @($dg.SecurityServicesConfigured)
            SecurityServicesRunning                     = @($dg.SecurityServicesRunning)
            RequiredSecurityProperties                  = @($dg.RequiredSecurityProperties)
            VirtualizationBasedSecurityStatus           = [int]$dg.VirtualizationBasedSecurityStatus
            InstanceIdentifier                          = [string]$dg.InstanceIdentifier
            Version                                     = [string]$dg.Version
            VirtualMachineIsolation                     = $(if ($null -ne $dg.VirtualMachineIsolation) { [bool]$dg.VirtualMachineIsolation } else { $null })
            VirtualMachineIsolationProperties           = $(if ($null -ne $dg.VirtualMachineIsolationProperties) { @($dg.VirtualMachineIsolationProperties) } else { @() })
        }
    } catch {
        return [ordered]@{ error = $_.Exception.Message }
    }
}

function Get-SecureBootState {
    try {
        $sb = Confirm-SecureBootUEFI
        return [ordered]@{
            Supported = $true
            Enabled   = [bool]$sb
            Mode      = 'UEFI'
            Error     = $null
        }
    } catch [System.PlatformNotSupportedException] {
        return [ordered]@{ Supported = $false; Enabled = $false; Mode = 'Legacy_BIOS_or_CSM'; Error = $_.Exception.Message }
    } catch {
        return [ordered]@{ Supported = $null; Enabled = $null; Mode = 'unknown'; Error = $_.Exception.Message }
    }
}

function Get-HvciRegistry {
    $keys = @(
        'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard',
        'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity',
        'HKLM:\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\CredentialGuard',
        'HKLM:\SYSTEM\CurrentControlSet\Control\CI',
        'HKLM:\SOFTWARE\Policies\Microsoft\Windows\DeviceGuard'
    )
    $out = [ordered]@{}
    foreach ($k in $keys) {
        if (Test-Path -LiteralPath $k) {
            try {
                $vals = Get-ItemProperty -LiteralPath $k -ErrorAction Stop
                $entry = [ordered]@{}
                foreach ($prop in $vals.PSObject.Properties) {
                    if ($prop.Name -like 'PS*') { continue }
                    $entry[$prop.Name] = $prop.Value
                }
                $out[$k] = $entry
            } catch {
                $out[$k] = @{ error = $_.Exception.Message }
            }
        } else {
            $out[$k] = $null
        }
    }
    return $out
}

function Get-BcdState {
    try {
        $raw = (& bcdedit /enum '{current}') 2>&1 | Out-String
        $fields = [ordered]@{}
        foreach ($line in ($raw -split "`r?`n")) {
            $line = $line.Trim()
            if ($line -match '^(hypervisorlaunchtype|hypervisorloadoptions|nointegritychecks|testsigning|loadoptions|isolatedcontext|disabledynamictick|hypervisordebug|hypervisorrootproc)\s+(.+)$') {
                $fields[$matches[1]] = $matches[2].Trim()
            }
        }
        return [ordered]@{ raw = $raw.TrimEnd(); fields = $fields }
    } catch {
        return @{ error = $_.Exception.Message }
    }
}

function Get-HypervisorPresence {
    $out = [ordered]@{}

    # CPUID hypervisor-present bit surfaces via Win32_ComputerSystem.HypervisorPresent on Server/2016+.
    try {
        $cs = Get-CimInstance Win32_ComputerSystem -ErrorAction Stop
        $out['HypervisorPresent'] = [bool]$cs.HypervisorPresent
        $out['Manufacturer']      = [string]$cs.Manufacturer
        $out['Model']             = [string]$cs.Model
    } catch {
        $out['HypervisorPresent_error'] = $_.Exception.Message
    }

    foreach ($svc in @('vmcompute','vmms','WinDefend','mpssvc','SgrmBroker','SecurityHealthService')) {
        try {
            $s = Get-Service -Name $svc -ErrorAction Stop
            $out["svc_$svc"] = [ordered]@{ Status = $s.Status.ToString(); StartType = $s.StartType.ToString() }
        } catch {
            $out["svc_$svc"] = $null
        }
    }

    # Secure kernel / hvci module presence in loaded-driver list (indirect but reliable).
    $sig_bins = @('hvci.sys','ci.dll','skci.dll','securekernel.exe','hvix64.exe','hvax64.exe','hvloader.efi')
    $hits = @{}
    try {
        $drv = (& driverquery /v /fo csv) 2>&1 | ConvertFrom-Csv -ErrorAction SilentlyContinue
        foreach ($b in $sig_bins) {
            $rows = $drv | Where-Object { $_.'Image Path' -and ($_.'Image Path' -like "*$b*") }
            if ($rows) {
                $hits[$b] = @($rows | ForEach-Object {
                    [ordered]@{ ModuleName = $_.'Module Name'; DisplayName = $_.'Display Name'; ImagePath = $_.'Image Path' }
                })
            }
        }
    } catch {
        $hits['_error'] = $_.Exception.Message
    }
    $out['HvciDriverHits'] = $hits

    return $out
}

function Get-OsInfo {
    try {
        $os = Get-CimInstance Win32_OperatingSystem
        $cv = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
        return [ordered]@{
            Caption       = [string]$os.Caption
            Version       = [string]$os.Version
            BuildNumber   = [string]$os.BuildNumber
            UBR           = [string]$cv.UBR
            EditionID     = [string]$cv.EditionID
            ReleaseId     = [string]$cv.ReleaseId
            DisplayVersion= [string]$cv.DisplayVersion
            InstallationType = [string]$cv.InstallationType
            CurrentBuild  = [string]$cv.CurrentBuild
        }
    } catch {
        return @{ error = $_.Exception.Message }
    }
}

# Build the snapshot object.
$snapshot = [ordered]@{
    schema_version       = '1'
    timestamp_utc        = (Get-Date).ToUniversalTime().ToString('o')
    hostname             = $env:COMPUTERNAME
    os                   = Get-OsInfo
    device_guard_wmi     = Get-DeviceGuardWmi
    secure_boot          = Get-SecureBootState
    hvci_registry        = Get-HvciRegistry
    bcd                  = Get-BcdState
    hypervisor_runtime   = Get-HypervisorPresence
}

# Attach a plain-English summary so the diff report can show a one-line verdict
# without having to interpret enums again.
$svcRunning = @()
if ($snapshot.device_guard_wmi -and $snapshot.device_guard_wmi.SecurityServicesRunning) {
    $svcRunning = $snapshot.device_guard_wmi.SecurityServicesRunning
}
$vbsStatus = if ($snapshot.device_guard_wmi) { [int]$snapshot.device_guard_wmi.VirtualizationBasedSecurityStatus } else { -1 }

$snapshot['verdict'] = [ordered]@{
    VBS_Running   = ($vbsStatus -eq 2)
    HVCI_Running  = ($svcRunning -contains 2)   # service id 2 = HVCI per DG docs
    CG_Running    = ($svcRunning -contains 1)   # 1 = Credential Guard
    SMM_Running   = ($svcRunning -contains 3)   # 3 = SMM
    SecureBoot    = [bool]$snapshot.secure_boot.Enabled
    HypervisorLaunchType = ($snapshot.bcd.fields['hypervisorlaunchtype'])
}

$json = $snapshot | ConvertTo-Json -Depth 12

if ($OutputPath) {
    $parent = Split-Path -Parent $OutputPath
    if ($parent -and -not (Test-Path -LiteralPath $parent)) {
        [void](New-Item -ItemType Directory -Path $parent -Force)
    }
    Set-Content -LiteralPath $OutputPath -Value $json -Encoding UTF8
    Write-Host "[G027] snapshot -> $OutputPath"
    Write-Host ("[G027] VBS_Running={0}  HVCI_Running={1}  SecureBoot={2}  HypLaunch={3}" -f `
        $snapshot.verdict.VBS_Running, $snapshot.verdict.HVCI_Running, `
        $snapshot.verdict.SecureBoot,  $snapshot.verdict.HypervisorLaunchType)
} else {
    $json
}
