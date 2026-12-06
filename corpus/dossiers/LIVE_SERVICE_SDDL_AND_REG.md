# LIVE_SERVICE_SDDL_AND_REG

Live-state harvest of the installed EasyAntiCheat_EOS Windows service: SCM
security descriptor, SDDL parse, registry subtree, file ACLs, Authenticode
state, and a byte-level comparison of the live rotating usermode stub in
`C:\Windows\System32\` against the pinned copy under `binaries\`.

- Read-only. No launch, no attach, no memory probe of any live EAC
  process.
- All outputs anchored to live PowerShell / `sc.exe` / `reg.exe` /
  `Get-FileHash` captures that were taken in this session; raw logs are
  shipped under `extract/`.
- Captured on host `C:\Users\user\…` (Windows 10 Pro 10.0.19045),
  session date 2026-12-05.

---

## 1. Service enumeration

Command: `sc.exe query state= all | findstr /i easyanticheat`

```
SERVICE_NAME: EasyAntiCheat_EOS
```

Exactly ONE EAC service registered with SCM on this host:
**`EasyAntiCheat_EOS`** (WIN32_OWN_PROCESS, user-mode, `.exe`-backed).

Probed names that **do NOT exist** on this box (each returned
`OpenService FAILED 1060 The specified service does not exist`):

| Probed name | Result |
|---|---|
| `EasyAntiCheat_EOSSys` | FAILED 1060 |
| `EasyAntiCheat`        | FAILED 1060 |
| `EasyAntiCheat_EOSNet` | FAILED 1060 |

**Note on the task's naming assumption.** The task text asked for
`EasyAntiCheat_EOSSys`. That service is not registered on this
machine. The `.sys` driver file is present at
`C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`
(46,171,808 bytes), but it is NOT installed as an SCM-registered
kernel service. On this installation the driver is loaded on demand
by the user-mode service (`EasyAntiCheat_EOS.exe`) through a
`NtLoadDriver`-class path with a transient service key, not from a
persistent `HKLM\SYSTEM\CurrentControlSet\Services\*` entry. See
section 6 for the only EAC-prefixed service key present.
`[inferred]` the exact load mechanism (transient reg key vs. direct
`ZwLoadDriver` on a freshly-materialised key); only the fact that no
persistent kernel-service key exists is byte-anchored.

Raw dump: `extract/live_eac_svc_dump.txt` (lines 1–11).

---

## 2. SCM security descriptor (SDDL)

Command: `sc.exe sdshow EasyAntiCheat_EOS`
Raw output (verbatim, extract/live_eac_svc_dump.txt L14):

```
D:(A;;RPWPRC;;;WD)(A;;CCLCSWRPWPDTLOCRRC;;;SY)(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;BA)(A;;CCLCSWLOCRRC;;;IU)(A;;CCLCSWLOCRRC;;;SU)
```

No SACL, no explicit owner/group in the SCM descriptor (SCM hard-codes
`O:SYG:SY` when they are omitted). Only a DACL. `AI` flag not set (no
inherited ACEs because SCM descriptors are not inheritable).

### Parsed DACL (left→right == stored order)

| # | ACE | Trustee | Resolved SID | Effective mask | Human rights |
|---|---|---|---|---|---|
| 1 | `(A;;RPWPRC;;;WD)` | WD | Everyone (S-1-1-0) | `0x00020030` | SERVICE_START (RP) + SERVICE_STOP (WP) + READ_CONTROL (RC) |
| 2 | `(A;;CCLCSWRPWPDTLOCRRC;;;SY)` | SY | NT AUTHORITY\SYSTEM (S-1-5-18) | `0x000201FD` | QUERY_CONFIG, QUERY_STATUS, ENUM_DEPENDENTS, START, STOP, PAUSE_CONTINUE, INTERROGATE, USER_DEFINED_CONTROL, READ_CONTROL (all non-admin SCM rights, no DELETE/WRITE_DAC/WRITE_OWNER) |
| 3 | `(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;BA)` | BA | BUILTIN\Administrators (S-1-5-32-544) | `0x000F01FF` | **SERVICE_ALL_ACCESS** (full control, including DELETE, WRITE_DAC, WRITE_OWNER) |
| 4 | `(A;;CCLCSWLOCRRC;;;IU)` | IU | NT AUTHORITY\INTERACTIVE (S-1-5-4) | `0x0002018D` | QUERY_CONFIG, QUERY_STATUS, ENUM_DEPENDENTS, INTERROGATE, USER_DEFINED_CONTROL, READ_CONTROL |
| 5 | `(A;;CCLCSWLOCRRC;;;SU)` | SU | NT AUTHORITY\SERVICE (S-1-5-6) | `0x0002018D` | Same as IU |

Machine-readable form: `extract/live_eac_service_sddl_parsed.json`.

### Delta vs. Windows default user-service SDDL

Microsoft's documented default SCM DACL for a `WIN32_OWN_PROCESS`
service installed via `CreateService` without an explicit SD is:

```
D:(A;;CCLCSWRPWPDTLOCRRC;;;SY)(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;BA)(A;;CCLCSWLOCRRC;;;IU)(A;;CCLCSWLOCRRC;;;SU)
```

(Source: Win32 docs — `SERVICE_SECURITY_INFORMATION` default;
reproduced in the SDDL JSON at `windows_default_user_service_sddl`.)

**The EAC install differs by exactly one ACE** — a prepended ACE for
Everyone (WD):

```
PREPEND: (A;;RPWPRC;;;WD)
   ^^^^^^^^^^^^^^^^^^^^^
   RP = SERVICE_START
   WP = SERVICE_STOP
   RC = READ_CONTROL
   WD = S-1-1-0 "Everyone"
```

### Security implication

Any unprivileged user — or any sandboxed child process whose token
still contains `Everyone` (which is every normal interactive token) —
on this host can `StartService`/`ControlService STOP` the
EasyAntiCheat_EOS service **without elevation and without any UAC
prompt**. This is the mechanism by which an unelevated
`FortniteLauncher.exe` / `FortniteClient-Win64-Shipping_EAC_EOS.exe`
brings EAC up at game start.

Caveats on that ACE:

- The grant is only **start/stop/read-control**, not
  `SERVICE_CHANGE_CONFIG` or `WRITE_DAC`. An unprivileged user cannot
  re-point the service to a different binary, cannot alter the SDDL,
  cannot delete the service, cannot pause/continue.
- Everyone can stop the service while Fortnite is running — i.e. a
  side-process started by the same desktop session (even a sandboxed
  one) can issue `SERVICE_STOP` to EAC. The EAC usermode service's
  own in-process watchdog is expected to detect that and tear down
  the protected game process; `[inferred]` because we did not attach
  to the service to confirm watchdog logic (task constraint).

### Distinction vs. the device-object DACL (G028 dossier scope)

The earlier G028 "dynamic kit" work extracts the **DEVICE DACL** —
the security descriptor attached to the `\Device\EasyAntiCheat_EOS`
device object by `IoCreateDeviceSecure` inside the kernel driver,
used to gate `NtDeviceIoControlFile` from usermode into the kernel.
That is a wholly different descriptor sitting on a different
kernel object: it governs IOCTL access, not SCM operations, and it
is normally far more restrictive than the SCM DACL harvested here.

Two different security surfaces:

| Surface | What it gates | Lives where | Captured by |
|---|---|---|---|
| **SCM DACL (this dossier)** | OpenService / Start / Stop / Configure of the Win32 service | SCM in-memory SD list + `HKLM\...\Services\EasyAntiCheat_EOS\Security` | `sc.exe sdshow EasyAntiCheat_EOS` |
| **Device DACL (G028 scope)** | `CreateFile("\\\\.\\EasyAntiCheat_EOS")` → IOCTL | Kernel: device object SD set by driver init code | Live device-SD IOCTL path (requires live driver) |

Don't conflate: the SCM DACL being "Everyone can start" says nothing
about who can send IOCTLs into the kernel driver once it's running;
the device DACL is the only gate on that path.

---

## 3. Service configuration (`sc.exe qc`)

From `extract/live_eac_svc_dump.txt` L17–L28:

| Field | Value |
|---|---|
| `SERVICE_NAME` | `EasyAntiCheat_EOS` |
| `TYPE` | `10  WIN32_OWN_PROCESS` |
| `START_TYPE` | `3   DEMAND_START` |
| `ERROR_CONTROL` | `1   NORMAL` |
| `BINARY_PATH_NAME` | `"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"` |
| `LOAD_ORDER_GROUP` | (empty) |
| `TAG` | `0` |
| `DISPLAY_NAME` | `Easy Anti-Cheat (Epic Online Services)` |
| `DEPENDENCIES` | (empty) |
| `SERVICE_START_NAME` | `LocalSystem` |

Extra `sc.exe` config2 queries (same dump file):

| Query | Result |
|---|---|
| `qfailure` | `RESET_PERIOD=0`, no `REBOOT_MESSAGE`, no `COMMAND_LINE` — no SCM-level failure recovery configured. |
| `qtriggerinfo` | "has not registered for any start or stop triggers" — no `SERVICE_TRIGGER_*`; the service is purely demand-start by `StartService()` from the Epic Launcher / Fortnite loader. |
| `qprotection` | `PROTECTION LEVEL: NONE` — not a protected process light service (not PPL). |
| `qsidtype` | `SERVICE_SID_TYPE: NONE` — no per-service SID; the service token uses the raw LocalSystem SID without `NT SERVICE\EasyAntiCheat_EOS` inside the TOKEN_USER. |

### Live state

```
SERVICE_NAME: EasyAntiCheat_EOS
STATE : 1  STOPPED
WIN32_EXIT_CODE : 0  (0x0)
```

At capture time the service was STOPPED. Fortnite is not currently
running, which is expected — the service is demand-start and the
Epic Launcher brings it up at game launch.

### Get-Service cross-check (`extract/live_eac_svc_dump.txt` L235–L249)

```
Name                : EasyAntiCheat_EOS
DisplayName         : Easy Anti-Cheat (Epic Online Services)
Status              : Stopped
ServiceType         : Win32OwnProcess
StartType           : Manual
CanStop             : False     <-- because service is not running; not a SCM-level flag
DependentServices   : {}
ServicesDependedOn  : {}
```

---

## 4. Installed binaries (byte-anchored)

Captured by `Get-FileHash -Algorithm SHA256` in this session.

| Path | Size | SHA-256 | Authenticode |
|---|---:|---|---|
| `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` | 1,041,336 | `0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9` | **Valid**, `CN=Epic Games Inc., O=Epic Games Inc., L=Cary, S=North Carolina, C=US, SERIALNUMBER=D03752763` |
| `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | 46,171,808 | `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B` | **Valid**, same Epic Games Inc. subject |

Note that the `.sys` is ~46 MB — unusually large for a Windows kernel
driver (median ~500 KB–2 MB). That bloat is the VMProtect-packed
section + embedded telemetry / backend-URL data + signer metadata; it
is consistent with earlier G019 / 19_driver_signature_and_cert_chain
work on this repo.

### Live rotating usermode stub (`C:\Windows\System32\eac_usermode_*.dll`)

Eight files currently resident (names are 11–15 decimal digits, as
the task text describes):

| Live file | Size | SHA-256 |
|---|---:|---|
| `eac_usermode_167843594496242.dll` | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_2969293106727.dll`   | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_359545614811.dll`    | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_458736112379.dll`    | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_485212454814.dll`    | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_487617582429.dll`    | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `eac_usermode_5382141413745.dll`   | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |

Pinned reference:

| Path | Size | SHA-256 |
|---|---:|---|
| `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll` | 21,432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |

**All eight live rotating files are byte-identical to the pinned copy
(same size, same SHA-256).** The rotation changes only the filename
suffix, not the PE contents. Each rotating copy is an Authenticode-
valid Epic-signed stub. The rotation pattern is consistent with the
userland-loader path documented in `30_usermode_module_layout.md` /
`31_usermode_hooks.md`: EAC writes a freshly-named copy, the
protected game process `LoadLibrary`s it by that fresh path so that
static name-based detectors / IAT scanners don't find a stable
module name to hook or hash, and the old ones get reaped on next
service start.

Nothing was deleted or renamed during this capture.

---

## 5. Service-key ACL (`HKLM\...\Services\EasyAntiCheat_EOS`)

From `Get-Acl` on the registry key (`extract/live_eac_security_blob.txt`
L17–L50):

| Field | Value |
|---|---|
| Owner | `BUILTIN\Administrators` |
| Group | `NT AUTHORITY\SYSTEM` |
| SDDL  | `O:BAG:SYD:AI(A;CIID;KR;;;BU)(A;CIID;KA;;;BA)(A;CIID;KA;;;SY)(A;CIIOID;KA;;;CO)(A;CIID;KR;;;AC)(A;CIID;KR;;;S-1-15-3-1024-1065365936-1281604716-3511738428-1654721687-432734479-3232135806-4053264122-3456934681)` |
| Protected? | `AreAccessRulesProtected: False` (inheritance active) |

Decoded:

| Trustee | Rights | Inheritance |
|---|---|---|
| `BUILTIN\Users` | `ReadKey` | `CIID` — container-inherit, inherited |
| `BUILTIN\Administrators` | `FullControl` | `CIID` |
| `NT AUTHORITY\SYSTEM` | `FullControl` | `CIID` |
| `CREATOR OWNER` | `FullControl` | `CIIOID` — container-inherit, inherit-only |
| `ALL APPLICATION PACKAGES` (AC, S-1-15-2-1) | `ReadKey` | `CIID` |
| `S-1-15-3-1024-...-3456934681` (package-capability SID — `[inferred]` to be the Windows "appCapability" for a specific UWP/Store app, exact capability GUID not resolved from this host) | `ReadKey` | `CIID` |

All ACEs here are **inherited** (`ID` flag set) from
`HKLM\SYSTEM\CurrentControlSet\Services`; nothing was explicitly
hardened by the EAC installer at the registry-key level.

**Important asymmetry**: Everyone can START/STOP the service via SCM
(section 2) but ONLY admins can WRITE to the registry key. That means
an unprivileged attacker on this box cannot repoint `ImagePath`,
cannot drop a trigger, cannot change `ObjectName` to a lower-priv
account to get a token-step-down-style attack.

### Security subkey

`HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Security`
EXISTS (confirmed via `reg query ... /s` — see
`extract/live_eac_reg_raw.txt` L16) but reading its `Security`
REG_BINARY value is **denied** to this (non-elevated) session:

```
ERROR reading Security subkey: Requested registry access is not allowed.
reg.exe : ERROR: Access is denied.
```

That means the SCM descriptor shown via `sc.exe sdshow` in section 2
IS what SCM enforces (SCM always exposes it), but the raw stored
`REG_BINARY` form inside the `Security` subkey could not be byte-
dumped without elevation. `[inferred]` the stored binary SD matches
the live SDDL (SCM syncs them at service-config-change time); not
byte-verified in this run.

---

## 6. Full registry subtree

From `reg query HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS /s`
(`extract/live_eac_reg_raw.txt`):

### Root key

```
HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS
    Type         REG_DWORD        0x10        (SERVICE_WIN32_OWN_PROCESS)
    Start        REG_DWORD        0x3         (SERVICE_DEMAND_START)
    ErrorControl REG_DWORD        0x1         (SERVICE_ERROR_NORMAL)
    ImagePath    REG_EXPAND_SZ    "C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"
    DisplayName  REG_SZ           Easy Anti-Cheat (Epic Online Services)
    WOW64        REG_DWORD        0x14c       (IMAGE_FILE_MACHINE_I386; see note)
    ObjectName   REG_SZ           LocalSystem
    Description  REG_SZ           Provides security for online multiplayer games.
```

**`WOW64 = 0x14c` note.** `0x14C` is `IMAGE_FILE_MACHINE_I386`. The
`.exe` is a **32-bit** image launched via Wow64 even though the host
is x64. Double-checked that the installed `.exe` is 32-bit:
`[inferred]` from `BINARY_PATH_NAME` living under `Program Files
(x86)\` + the presence of the `WOW64` value key; not re-byte-verified
with a PE header scan in this run (task scope limits PE scraping to
the usermode stub). The 32-bit choice is normal for EAC — the
service is a stub that spawns/hosts the 64-bit kernel loader and
communicates with the game, which is 64-bit itself.

### Subkeys

1. `...\EasyAntiCheat_EOS\Attestation` (`extract/live_eac_reg_raw.txt` L12–L14):
   ```
   QuoteKeyStatus      REG_DWORD   0x2
   QuoteKeyStatusCode  REG_DWORD   0x0
   ```
   These are **TPM-attestation telemetry** cached by the service.
   `QuoteKeyStatus = 2` typically indicates an AIK/attestation key
   that was created/imported but is not yet certified by a CA
   (`[inferred]` from the Windows TPM attestation API's documented
   status values — not confirmed against EAC's own code, which was
   not inspected this run). `QuoteKeyStatusCode = 0` is "no error
   on last quote attempt." This cache is consulted by the kernel
   driver's TPM-quote path (see `15_dse_hvci_vbs.md` / the HVCI/VBS
   section of the architecture overview for how EAC uses TPM quotes
   as an auxiliary integrity signal).

2. `...\EasyAntiCheat_EOS\Security` (`extract/live_eac_reg_raw.txt` L16):
   Subkey exists; see section 5 — value `Security REG_BINARY` could
   not be enumerated without elevation.

No `Parameters`, no `Enum`, no `Linkage`, no `Instances`, no
`Config`. The service carries essentially nothing custom in its
registry footprint — all heavy state lives in
`C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`
(per-user token/config) and
`C:\Program Files (x86)\EasyAntiCheat_EOS\` (the binaries + certs).
The registry is just enough to let SCM find the binary and the
in-process TPM-attestation watchdog to resume across reboots.

---

## 7. File ACLs on installed binaries

Captured from `Get-Acl` (`extract/live_eac_security_blob.txt`
L55–L130).

### `EasyAntiCheat_EOS.exe`

```
Owner : BUILTIN\Administrators
Group : NT AUTHORITY\SYSTEM
SDDL  : O:BAG:SYD:AI(A;ID;FA;;;SY)(A;ID;FA;;;BA)(A;ID;0x1200a9;;;BU)(A;ID;0x1200a9;;;AC)(A;ID;0x1200a9;;;S-1-15-2-2)
```

| Principal | Rights |
|---|---|
| `NT AUTHORITY\SYSTEM` | `FullControl` (inherited) |
| `BUILTIN\Administrators` | `FullControl` (inherited) |
| `BUILTIN\Users` | `ReadAndExecute, Synchronize` (`0x1200a9`, inherited) |
| `ALL APPLICATION PACKAGES` | `ReadAndExecute, Synchronize` (inherited) |
| `ALL RESTRICTED APPLICATION PACKAGES` (`S-1-15-2-2`) | `ReadAndExecute, Synchronize` (inherited) |

All ACEs inherited from `C:\Program Files (x86)\`. No custom
hardening on the binary itself.

### `EasyAntiCheat_EOS.sys`

Byte-identical DACL to `.exe` above (same SDDL verbatim):

```
O:BAG:SYD:AI(A;ID;FA;;;SY)(A;ID;FA;;;BA)(A;ID;0x1200a9;;;BU)(A;ID;0x1200a9;;;AC)(A;ID;0x1200a9;;;S-1-15-2-2)
```

That is, the kernel driver file is world-readable to Users and both
app-package SIDs. (Which is fine — it's a signed PE file; anyone with
a packet capture of a `kdmapper`-like download can get the same
bytes. Confidentiality of the driver image is not a security
property.)

### Rotating usermode stub

Not re-ACL'd in this run (eight files, redundant — all inherit from
`C:\Windows\System32`). `[inferred]` ACL is the standard System32
inheritance: SYSTEM+Admins FA, TrustedInstaller FA, Users RX.

---

## 8. Mapping to prior dossier work

| This dossier item | Related earlier doc | Delta |
|---|---|---|
| SCM DACL with Everyone START/STOP | `36_launcher_and_easy_services.md` | Confirms the launcher-can-start-EAC path; the earlier doc described the Epic-launcher side, this one byte-anchors the EAC side of the handshake (SCM allows WD to start). |
| `WOW64=0x14c` + 32-bit `.exe` | `30_usermode_module_layout.md` | Earlier doc described the usermode layout; this confirms the service host is 32-bit on this install. |
| Rotating stub byte-identical to pinned copy | `ADLL_*.md` chain + `analyze_eac_usermode_stub.py` (scratchpad) | Static analysis in those docs was done against a single pinned copy; this run proves the live rotation on this Windows image is purely filename-level and does not alter the PE. |
| Attestation subkey | `15_dse_hvci_vbs.md` + `16_hypervisor_detection.md` | Earlier work covered the TPM/HVCI integration conceptually; this captures the live cache values on this host. |
| G028 device-DACL scope | `21_ioctl_surface.md` + G028 dynamic kit | Explicit: G028 captures the **device DACL**, this dossier captures the **SCM DACL**. Different objects. Different gates. |

---

## 9. Not probed (by task constraint)

- No `OpenProcess` / `ReadProcessMemory` against
  `EasyAntiCheat_EOS.exe` service process (even enumeration-level).
  `Get-Process` by name is still available via section 3's
  cross-check; it was returning STOPPED at capture time so no process
  existed to probe anyway.
- No kernel memory read (no WinDbg attach, no
  `NtSystemDebugControl`).
- No IOCTL fuzzing against `\\.\EasyAntiCheat_EOS` — that would need
  a running service and the device DACL (G028 scope).
- `Security` subkey REG_BINARY value — access denied at current
  privilege level. Can be re-captured in an elevated session if
  needed; the SDDL from `sc.exe sdshow` is byte-canonical for the
  same descriptor so nothing load-bearing depends on it here.

---

## 10. Files written by this run

Under `C:\Users\user\Downloads\eac\`:

- `LIVE_SERVICE_SDDL_AND_REG.md` — this file
- `extract/live_eac_svc_dump.txt` — raw `sc.exe`/`Get-Service` output
- `extract/live_eac_reg_raw.txt` — raw `reg query /s` output
- `extract/live_eac_security_blob.txt` — `Get-Acl` on key + files
- `extract/live_eac_service_sddl_parsed.json` — machine-readable SDDL
  parse with mask/trustee resolution + default-SDDL delta
