# Recovery: Windows does not boot after protection changes

## Symptom

Startup stops with an error code instead of the Windows logo. The codes seen so
far:

| Code | Meaning |
|---|---|
| `0xC0000189` | `STATUS_TOO_LATE` - the hypervisor / VSM was started in the wrong order at boot |
| `0xC0000428` | driver signature enforcement rejected something |
| `0xC0000225` | a boot device or BCD entry is not found |
| `0xC000000E` | the boot device is not accessible |

`0xC0000189` after our scripts means a boot switch was enabled that this machine
never had. The typical culprits are `vsmlaunchtype auto` and
`LsaCfgFlags = 2` (Credential Guard with UEFI lock).

## Option 1 - boot into recovery and delete the switch

1. Power the machine off and on three times, or interrupt boot, until Windows
   Recovery Environment (WinRE) starts.
2. Choose: Troubleshoot -> Advanced options -> Command Prompt.
3. Run:

```
bcdedit /enum {current}
```

Look for `hypervisorlaunchtype`, `vsmlaunchtype`, `vsmlaunchtype` and note the
values. Then remove the ones that were not there originally:

```
bcdedit /deletevalue {current} vsmlaunchtype
bcdedit /set {current} hypervisorlaunchtype auto
```

4. Optionally clear Credential Guard / VBS from the registry:

```
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard" /v EnableVirtualizationBasedSecurity /t REG_DWORD /d 0 /f
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity" /v Enabled /t REG_DWORD /d 0 /f
reg add "HKLM\SYSTEM\CurrentControlSet\Control\LSA" /v LsaCfgFlags /t REG_DWORD /d 0 /f
```

5. `exit`, then Continue to Windows.

## Option 2 - System Restore

Troubleshoot -> Advanced options -> System Restore, pick the point created before
the scripts ran.

## Option 3 - restore from our snapshot

If the machine still boots into WinRE but you have the disk readable from another
OS, read:

```
%LOCALAPPDATA%\Hd2Kit\protection-backup.json
```

It holds the exact values recorded before `1-PREPARE`. Write those values back
with `bcdedit` / `reg` as above.

## Why the kit no longer causes this

- `1-PREPARE` now **saves every value it is about to change** to
  `%LOCALAPPDATA%\Hd2Kit\protection-backup.json`.
- `3-RESTORE` replays that file: it sets back the recorded values and **deletes**
  values that were absent, instead of guessing what "stock" looks like.
- `vsmlaunchtype` is never set by either script. It is created only if the
  machine already had it.
- `LsaCfgFlags` is only cleared when it was `1`, and `2` (UEFI lock) is left
  untouched - that value writes a firmware variable and is not safely reversible.
- If the snapshot is missing, `3-RESTORE` refuses to change anything.

## Prevention

Before running step 1 on a new machine, create a restore point:

```
powershell -Command "Checkpoint-Computer -Description 'before hd2kit' -RestorePointType MODIFY_SETTINGS"
```
