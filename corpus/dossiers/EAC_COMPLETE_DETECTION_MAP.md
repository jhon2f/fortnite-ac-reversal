# EAC Complete Detection Map — Master Dossier

Synthesis of 12 category analyses over the EasyAntiCheat_EOS binary set
(driver `EasyAntiCheat_EOS.sys`, kernel-side; `EasyAntiCheat_EOS.dll`
manual-mapped user DLL = `bdll`; `EasyAntiCheat.packed (1).dll` preflight
loader = `adll`; `svc.exe` / `svc_inst.exe`; Fortnite launcher
`EasyAntiCheat_EOS.exe`; `EOSSDK-Win64-Shipping.dll` = `eossdk`). Every
claim here has been byte-verified by an independent pass; findings that
could not survive that verification are explicitly listed in the
"Rejected Findings" subsection of each category.

Detail-level cross-references point to the per-category dossiers in the
same directory:

| Category | Dossier |
|---|---|
| Hardware fingerprinting | [DETECTION_hardware_fingerprint.md](./DETECTION_hardware_fingerprint.md) |
| Driver blacklist | [DETECTION_driver_blacklist.md](./DETECTION_driver_blacklist.md) |
| Process blacklist | [DETECTION_process_blacklist.md](./DETECTION_process_blacklist.md) |
| File-path blacklist | [DETECTION_file_path_blacklist.md](./DETECTION_file_path_blacklist.md) |
| Window/mutex blacklist | [DETECTION_window_mutex_blacklist.md](./DETECTION_window_mutex_blacklist.md) |
| Registry watchlist | [DETECTION_registry_watchlist.md](./DETECTION_registry_watchlist.md) |
| Memory-scan targets | [DETECTION_memory_scan_targets.md](./DETECTION_memory_scan_targets.md) |
| Injection prevention | [DETECTION_injection_prevention.md](./DETECTION_injection_prevention.md) |
| TPM / attestation | [DETECTION_tpm_attestation.md](./DETECTION_tpm_attestation.md) |
| Syscall resolution | [DETECTION_syscall_resolution.md](./DETECTION_syscall_resolution.md) |
| IOCTL semantics | [DETECTION_ioctl_semantics.md](./DETECTION_ioctl_semantics.md) |
| Module signature verify | [DETECTION_module_sig_verify.md](./DETECTION_module_sig_verify.md) |

---

## 1. Hardware Fingerprinting

**Purpose.** Build a stable per-machine identity for ban-persistence and
hypervisor/VM detection. Collects CPU identity bits (CPUID + MSR), OS
identity bits (MachineGuid, TPM, MAC, HID enumeration, OS version), and
timing-bracketed structure reads to catch virtualization.

### Confirmed findings

| # | Where | Primitive |
|---|---|---|
| F1 | driver `0x140272010` | CPUID host-fingerprint w/ Intel/AMD vendor-byte compare, XGETBV, leaf 7 |
| F2 | bdll `0x18022b994` | XOR-based vendor fingerprint + 5-leaf feature sweep (CPUID 0/1/7/0x24/0x80000001..5) |
| F3 | driver `0x140385232`, `0x140389e16` | `rdmsr` MSR 0x834 (X2APIC LVT PMI) — twice |
| F4 | driver `0x14038773a` | `sgdt` bracketed by `rdtsc` — hypervisor-timing detect |
| F5 | bdll `0x18009fe53` | `sidt [rax]` followed by VMP spine return + `rdtscp` |
| F6 | svc | Full TBS API surface: `Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`, `Tbsip_Submit_Command`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close` (5 imports) |
| F7 | svc `0x432004` | Dynamic resolution of `NtQuerySystemInformation` (with secondary dyn-import wrapper at `0x432019`) |
| F8 | eossdk `0x1809eff5a` | HKLM `Software\Microsoft\Cryptography` → `MachineGuid` read |
| F9 | eossdk `0x181726aa0` | `IPHLPAPI!GetAdaptersAddresses` (MAC enumeration) |
| F10 | launcher `0x140214c95` | `IOCTL_HID_GET_FEATURE` (`0xB0192`) + full SetupDi* enumeration |
| F11 | launcher `0x1401a3461` | `GetRawInputDeviceInfoA(RIDI_DEVICEINFO = 0x2000000b)` |
| F12 | eossdk `0x1809d17a6` | 48-byte Processor Name String (CPUID leaves `0x80000002/3/4`) |
| F13 | bdll | No import table — 265 total `0F 05` bytes (106 in main `.text`, 131 in a second unnamed exec section, 28 false-positives in `.rdata`) |
| F14 | launcher `0x14001abcc` | `HKLM Software\Microsoft\Windows NT\CurrentVersion` → UBR read (UTF-16 literal built in-register) |
| F15 | all | `rdtsc/rdtscp` population counts: driver 608/13, bdll 322/8, eossdk 67/0, launcher 28/0, adll 15/0, svc 9/0 |
| F16 | all | Negative — zero plaintext hits for `SMBIOS`, `RSMB`, `SystemFirmwareTable`, `EnumSystemFirmwareTables`, `GetSystemFirmwareTable`, `IOCTL_STORAGE_QUERY_PROPERTY` in any binary |

### Rejected findings
None.

### Verification deltas
- bdll's secondary executable section mirrors the driver's 42 MB
  anonymous exec blob at `0x14038d000` — EAC uses the same two-exec-
  section layout in both.
- eossdk file-offsets in the original per-category dossier are
  systematically off by `0x10000`; VAs are correct.

Dossier: [DETECTION_hardware_fingerprint.md](./DETECTION_hardware_fingerprint.md)

---

## 2. Driver Blacklist

**Purpose.** Preflight-time refusal to launch when a known cheat
driver / debugger / competing anti-cheat is present. Plaintext names
live in the loader (adll); the kernel driver enforces via hashed
tables.

### Confirmed findings

28-entry plaintext blacklist cluster in **adll** (VA
`0x180094000`–`0x180096400`, widened by verification to
`0x180092c72`–`0x180096383`). Every entry is referenced from a single
detection cluster by a RIP-relative `lea` xref.

| Category | Entries |
|---|---|
| Cheat drivers (service names) | `RWDrv`, `WinDivert`, `WinPmem`, `WinIO`, `TermDD`, `MyhProt2` |
| Tools / debuggers | `HideToolz`, `Xenos Injector`, `Process Hacker`, `WinDbg`, `LiveKD`, `Windows Kernel Explorer`, `PCHunter64`, `PowerTool X64`, `WIN64AST`, `WinD64`, `CPU-Z`, `Cheat Engine`, `Global Hack`, `Moonlight Engine`, `VirtualBox Exploit`, `Iuebesks`, `VirtualHardwares` |
| Competing anti-cheats | `BattlEye`, `EchoAC`, `ACE-BASE` |
| Exploit categories | `SMEP Bypass (B)`, `SMEP Bypass (C)`, `IOMMU/HVCI/Secure Boot` feature flags |

**Error-template cluster** (same block, mix of destination registers
`lea rdx/rcx/rax/r8/r9`):
`error_forbidden_driver`, `error_unrecognized_blacklisted_driver`,
`error_deleted_driver`, `error_unsigned_driver`,
`error_incompatible_driver_version`, `error_driver_handle`,
`error_driver_verifier_enabled`, `error_dtrace_enabled`,
`error_kernel_debug`, `error_kernel_dse`.

**Negative:** kernel driver (46 MB), bdll, launcher, svc, svc_inst,
eossdk carry zero plaintext references to any known cheat driver —
kernel-side enforcement is hashed. Only `.sys` literals in the driver
are self-ref `EasyAntiCheat_EOS.sys` and `FLTMGR.SYS`.

### Rejected findings
None.

### Verification deltas
- Four "foff" values for TPM/Secure-Boot/SMEP bonus strings are
  actually RVA (missing the `rdata` raw-vs-virtual delta).
- Error-template xrefs use `lea r8/rax/rcx/r9` (not uniformly `lea rdx`).
- Cluster span widens to `0x180092c72–0x180096383`.

Dossier: [DETECTION_driver_blacklist.md](./DETECTION_driver_blacklist.md)

---

## 3. Process Blacklist

**Purpose.** Preflight refuse-to-launch and runtime input-remapper
blocking (anti-aim-assist).

### Confirmed findings

- **adll preflight** — 17 cheat-tool process-name strings referenced
  from the same `0x180094000–0x180096400` cluster used by the driver
  blacklist, emitted via template
  *"Please unload {0} before starting the game"* (xref
  `0x180095c6c`).
- **launcher runtime scan** — `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS=2)` +
  `Process32First`/`Process32Next` at `0x1400d0f50` case-insensitively
  matches running process names against `DS4Windows.exe` (xref
  `0x1400d0f6f`) and `InputMapper.exe` (xref `0x1400d0f7f`). Gated by
  caller at `0x1400cfbd8`, only invoked when a prior dispatcher
  returns code 4 or 7. All three IAT thunks byte-resolved to
  `KERNEL32.CreateToolhelp32Snapshot` / `Process32First` /
  `Process32Next`.
- **adll AV/EDR probes** — `MsMpeng.exe`, `McSvHost.exe`,
  `CSFalconService.exe` at `0x18001d471`/`0x18001d49a`/`0x18001d4c3`.
  Each `lea r9, [rip+disp32]` resolves to its UTF-16 string. These
  are NOT cheat detections — they feed vendor-aware telemetry.
- **Negative** — driver, bdll, svc, svc_inst, eossdk contain zero
  code-xrefed cheat-tool process names.

### Rejected findings
None.

### Verification deltas
- Launcher scan's actual inner xref band spans `0x180094dfe`
  (PCHunter64) → `0x180095e7a` (CPU-Z), wider than originally cited.
- Loop prologue is `mov [rsp+0x20], rbx`, not `mov [rsp+8], rbx`.

Dossier: [DETECTION_process_blacklist.md](./DETECTION_process_blacklist.md)

---

## 4. File-Path Blacklist

**Purpose.** Preflight-time check for a very small set of file-named
tools/paths. Most "classic" file-path blacklist tokens (vulnerable
drivers, physical-memory handles) are ABSENT.

### Confirmed findings

| # | Site | What it checks |
|---|---|---|
| 1 | launcher `0x1400d0f50` | ANSI process-name blacklist via Toolhelp32 (`DS4Windows.exe`, `InputMapper.exe`) — same site as §3 |
| 2 | adll | AV/EDR process-name probe cluster (MsMpeng/McSvHost/CSFalconService) |
| 3 | bdll `0x1800cd583` | UTF-16 `SysWOW64` XOR-encoded substring-match (module-path probe) |
| 4 | svc / svc_inst | Install-path self-refs: `EasyAntiCheat_EOS.sys`, `EasyAntiCheat_Setup.exe.tmp`, `EasyAntiCheat_EOS.exe` |
| 5 | driver `.rdata` | Residue: `ntoskrnl.exe`, `securekernel.exe`, `hvix64.exe`, `hvax64.exe`, `FLTMGR.SYS` — no direct xref outside the 42 MB VMP exec blob |
| 6 | all | Negative: zero occurrences of `pagefile.sys`, `swapfile.sys`, `hiberfil.sys`, `\Device\PhysicalMemory`, `RTCore64`, `VBoxDrv`, `capcom`, `gdrv`, `iqvw64e`, `dbutil_2_3`, `MsIo64` |

### Rejected findings
None.

### Verification deltas
- bdll's `SysWOW64` string is at foff `0x303954`, not `0x303966` (the
  adjacent string there is `System32`). VA `0x180304954` is correct.

Dossier: [DETECTION_file_path_blacklist.md](./DETECTION_file_path_blacklist.md)

---

## 5. Window / Mutex Blacklist

**Purpose.** Detect injected debuggers/tools via well-known window
class/title or named kernel objects.

### Confirmed findings

- **No classical window-title / class blacklist exists in plaintext**
  anywhere. Canonical strings (`OLLYDBG`, `WinDbgFrameClass`,
  `ZeekDeviceClass`, `GBDYLLO`, `FilemonClass`, `RegmonClass`,
  `RegVerifyClass`, `Qt5QWindowOwnDCIcon`, `Immunity Debugger`,
  `Scylla`, `x64dbg`, `x32dbg`, `WinHex`, `ReClass`,
  `PROCMON_WINDOW_CLASS`, `OllyICE`, `PETools`) have zero ASCII+UTF-16
  hits.
- **Launcher `EnumWindows` path** (callback `0x140060240`) filters
  top-level windows by PID + visibility — find-our-own-window, not a
  blacklist.
- **adll probe shape** — 3× `OpenEventW` + 1× `OpenFileMappingW` at
  `0x18009bd6d..0x18009bea2` with names reconstructed at runtime by
  `imm64 - imul(rbx, imm64)` from encrypted globals; matches the
  shape of a named-object blacklist whose strings are not statically
  recoverable.
- **"Cheat Engine" as display token** — `0x1800fec98` (ASCII) is a
  user-facing error label, confirming the category exists but the
  matching logic is non-plaintext.
- **`Global\EasyAntiCheat_EOSEventDriver`** is EAC's own svc↔driver
  IPC event (both adll and svc have it), NOT a blacklist target.
- **driver imports only `FLTMGR.SYS!FltRegisterFilter`**; bdll has
  no imports at all.

### Rejected findings
None.

### Verification deltas — new surface
The adll `.rdata` label table (~`0xfc000`–`0xfd800`) contains ASCII
display labels for essentially every entry in §2 and §3 plus
`NtCreateUserProcess`. These are category-routing display tokens,
not window-class comparison needles — the matching logic is still
inside the adll VMP layer.

Dossier: [DETECTION_window_mutex_blacklist.md](./DETECTION_window_mutex_blacklist.md)

---

## 6. Registry Watchlist

**Purpose.** OS fingerprint, TPM-attestation persistence, EOS install
state, telemetry, and vendor-ID reads via registry.

### Confirmed findings

| Key | Component | Purpose |
|---|---|---|
| `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` → `EacQuoteKey` | svc | TPM AIK material (persisted opaque blob + delete-and-reprovision path) |
| `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | svc | Attestation state (QuoteKeyStatus / QuoteKeyStatusCode DWORDs) + magic `0x1eac92f3` |
| `HKLM\Software\EasyAntiCheat_EOS` | svc | Install state |
| `HKLM\Software\Wow6432Node\EasyAntiCheat_EOS` | adll | Crash/ErrRpt telemetry (ServiceState, GameState, GameCrashExitTime, LastInitTime, LastInitProductId, …) |
| `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion` | svc, launcher, eossdk | OS fingerprint — launcher explicitly reads the UBR DWORD |
| `HKLM\Software\Microsoft\Cryptography\MachineGuid` | eossdk | HWID |
| `HKLM\SOFTWARE\Epic Games\EOS[\MainService]` | eossdk | EOS install path |
| `HKCU\...\http\UserChoice` | eossdk | Default-HTTP handler |
| `HKLM\...\SystemCertificates\{...}\Certificates\` (format string) | driver | Cert-store (xref is plaintext LEA `r8` at `0x1401fa000` → callee VMP-resolved) |

**Negative:** zero plaintext references to `Session Manager\BootExecute`,
`Control\CI`, `Control\Lsa`, `Control\SecureBoot`,
`HARDWARE\DEVICEMAP\Scsi`, or `Policies` in any binary.

### Rejected findings
None. (Driver cert-store string previously tagged "residue only"
actually has a plaintext LEA reaching it — the callee is VMP-
resolved. This strengthens, not weakens, the finding.)

Dossier: [DETECTION_registry_watchlist.md](./DETECTION_registry_watchlist.md)

---

## 7. Memory-Scan Targets

**Purpose.** Hash target-module `.text`, hash `KUSER_SHARED_DATA`
fields for sanity, enumerate process-creation primitives.

### Confirmed findings

- **24-rule `.text` signature DB** embedded in driver `.rdata`
  (foff `0x2dd020`–`0x312850`). Every rule is tagged `.text`; this is
  a YARA-shaped internal scanner for target modules.
- **`KUSER_SHARED_DATA.SystemCall` (`0xFFFFF78000000320`)** —
  `movabs` + load + imul/xor mixer at 4 driver sites:
  `0x1400ad4e1`, `0x1400cc95c`, `0x140145ec8`, `0x1401c0ad5`.
- **`KUSER_SHARED_DATA.NtBuildNumber` (`0xFFFFF78000000260`)** —
  4 driver sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`,
  `0x14234ddd5`.
- **~99.86 %** of 14,845 VMP primary chains across driver + bdll +
  adll are `HASH_FUNCTION` (hash-of-memory) primitives — 99.89 % by
  verification recount (9,180 + 5,020 + 629).
- **adll process-creation hook survey** — `ntdll.dll` +
  `NtCreateUserProcess` `GetProcAddress` pair (xrefs
  `0x180090be0`/`0x180090cbd`/`0x180090f0a`); `NtWriteVirtualMemory`
  and `NtAllocateVirtualMemory` strings are orphans (0 LEA refs).
- **Negative** — driver and bdll contain zero occurrences of any
  memory-API string (`NtQueryVirtualMemory`, `ReadProcessMemory`,
  `MmCopyMemory`, `\Device\PhysicalMemory`, `KdDebuggerEnabled`,
  `PsLoadedModuleList`, `KiServiceTable`, …).

### Rejected findings

| Claim | Status | Reason |
|---|---|---|
| "`SystemTime` 8 sites split between code and `.rdata`/`.data` residue" | PARTIALLY REJECTED | All 8 hits are `movabs` in exec sections. No residue. Dossier missed 2 `.text` sites (`0x140157415`, `0x140171b6a`); 4 of its 6 listed sites actually live in the VMP exec blob, not `.rdata`/`.data`. |
| "TCB kernel-image paths (`ntoskrnl/securekernel/hvix64/hvax64`) are targets of TCB integrity hashing" | PARTIALLY REJECTED | Strings present at listed foffs but no 8-byte VA or `lea`-rip-rel reference exists anywhere in the file (incl. VMP blob). Reclassified as residue. |
| 20-byte signature-id quote `57 6E 09 3F …` for rule 0 at `0x2dd020` | REJECTED (quote only) | Actual bytes are `38 dd f3 5a ac 26 fb c1 …`. Record exists; the hash ID was mis-transcribed. |

Dossier: [DETECTION_memory_scan_targets.md](./DETECTION_memory_scan_targets.md)

---

## 8. Injection Prevention (Kernel Callbacks)

**Purpose.** Observe/filter process and thread creation, image loads,
handle acquisitions, and registry operations from kernel mode. All
registrations go through VMP-dispatched routines; only
`FltRegisterFilter` survives as a static import.

### Confirmed findings

| Primitive | Callback VA | Notes |
|---|---|---|
| `FltRegisterFilter` (sole kernel import, `FLTMGR.SYS`) | IAT `0x14031de78`; thunk `0x14027c400` reached only via VMP | Filters `IRP_MJ_CREATE` + `IRP_MJ_SET_INFORMATION` on `FileInformationClass ∈ {10, 11, 65, 72}` + `AcquireForSectionSynchronization` with an 8 MiB cap |
| `PsSetCreateProcessNotifyRoutineEx` (slot 9, Ex ctx=2) | `0x14006787c` | — |
| `PsSetCreateThreadNotifyRoutine` (slot 2) | `0x140067f68` | — |
| `PsSetLoadImageNotifyRoutine` (slot 1) | `0x1400684c6` | — |
| `ObRegisterCallbacks` × 2 (altitude 327530, ops=3 CREATE\|DUPLICATE) | pre `0x1400ea9b9`, post `0x1400ebd81` | On `PsProcessType` + `PsThreadType`; audit-only (IDENTITY access-rights transforms, no rights stripping) |
| `CmRegisterCallbackEx` (altitude 327530) | `0x140225088` | 11 subkey helpers covering `AppInit_DLLs`, IFEO, `AeDebug`, AppCompat, SRP, `SafeDllSearchMode`, … |
| `KeBugCheckReasonCallback` × 2 (Reason=1 and Reason=2) | `0x140058b45`, `0x1400a1120` | Anti-dump / early-scrub. Both targets have an invalid first byte (`0x61`, `0x06`) consistent with a VMP entry stub reached by indirect call |

**Negative** — `FltCreateCommunicationPort`, `FltStartFiltering`,
`FltBuildDefaultSecurityDescriptor`, `KeSetSystemAffinityThread` all
absent (0 imports, 0 string hits). IPC is via `DeviceIoControl` IOCTLs
(see §11).

### Rejected findings
None (one provenance nit: the per-category dossier §2 quoted
exec-section SHA-256s that do not match the current on-disk file;
the callback RVAs themselves still land in `.text` and decode
correctly here).

Dossier: [DETECTION_injection_prevention.md](./DETECTION_injection_prevention.md)

---

## 9. TPM / Attestation

**Purpose.** Hardware-rooted identity via Windows Platform Crypto
Provider. Persist an EAC AIK ("EacQuoteKey") and use TPM2 only to
`EvictControl` during enrollment. Everything else (Quote, PCR
operations) is delegated to the NCrypt / PCP layer.

### Confirmed findings

Implementation lives **entirely in svc.exe**:

- Static imports: 5× TBS (`Tbsi_Context_Create`,
  `Tbsi_GetDeviceInfo`, `Tbsip_Submit_Command`,
  `Tbsip_Cancel_Commands`, `Tbsip_Context_Close`) + 4× NCrypt
  (`NCryptOpenStorageProvider`, `NCryptImportKey`,
  `NCryptFreeObject`, `NCryptExportKey`).
- Only TPM2 command actually assembled: **`TPM2_EvictControl`**
  (CC = `0x120`), authenticated with `TPM_RH_OWNER` + `TPM_RS_PW`
  password session, submitted at `TBS_COMMAND_PRIORITY_HIGH` (`0xc8`)
  and `Locality 0`.
- `NCryptOpenStorageProvider("Microsoft Platform Crypto Provider")`;
  `NCryptImportKey` blob `"PcpTpmPersistentKeyBlob"` with 12-byte
  EAC header beginning `0x4d54504b` ('KPTM');
  `NCryptExportKey "OpaqueKeyBlob"` saved to registry.
- Dynamic resolution of `TpmCoreProvisioning.dll!TpmRetrieveEkCertificate`
  via `LoadLibraryW` + `GetProcAddress`.
- Registry: AIK lives at
  `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys\EacQuoteKey`
  (two wide copies: `0x4b1608` for the delete-value flow,
  `0x4b1880` for the write-blob flow). Attestation state (DWORDs
  only) at `HKLM\SYSTEM\...\EasyAntiCheat_EOS\Attestation` with
  magic `0x1eac92f3`.
- 115-entry TPM_CC→handle-count table at `0x4b4d60` is present but
  only `EvictControl` is reachable from code.
- TPM 2.0 required (`Tbsi_GetDeviceInfo` gate at `0x433c26` — version
  byte compared `== 2`).
- Driver, bdll, adll, launcher, and eossdk contain zero TPM strings
  or imports.

### Rejected findings

| Claim | Status | Reason |
|---|---|---|
| "RegSetValueExW at `0x425300` writes `AttestationKey` to `EasyAntiCheat_EOS\Attestation`" | REJECTED | Resolved IAT: the key opened at `0x4252d6` is `Tpm\PlatformQuoteKeys`, and the value name loaded at `0x4252b4` is `EacQuoteKey`. So `0x425300` writes `OpaqueKeyBlob` to `HKLM\...\Tpm\PlatformQuoteKeys\EacQuoteKey` as REG_BINARY — not to `EasyAntiCheat_EOS\Attestation\AttestationKey`. `AttestationKey` is only read (at `0x432c2f`), never written via a `RegSetValueExW` site discoverable statically. |
| "Call at `0x41f476` is `RegQueryValueExW`" | REJECTED | IAT slot `[0x4cc204]` = `RegDeleteValueW`. So the sequence is `RegOpenKeyExW(Tpm\PlatformQuoteKeys) → RegDeleteValueW(EacQuoteKey) → RegCloseKey`. EAC **deletes** the EacQuoteKey value before provisioning a fresh one. |
| TPM_CC table entry 0 labeled `GetTime` | REJECTED (label only) | Entry 0 CC = `0x0144` = `TPM_CC_Startup`. `GetTime` is `0x14C`. Table structure (115 entries, 12 bytes each, sentinel {0,-1,-1}) is correct. |

Dossier: [DETECTION_tpm_attestation.md](./DETECTION_tpm_attestation.md)

---

## 10. Syscall Resolution

**Purpose.** Hide direct-syscall SSNs in bdll from static analysis.

### Confirmed findings

- **265 total `0F 05` bytes** in bdll: **237 real syscalls** (106 in
  main `.text`, 131 in an unnamed VMP exec section) + 28 false-
  positives in `.rdata`/`.pdata`/`.data`.
- Every syscall site computes its SSN inline from two runtime inputs
  V and K via a **per-site 4-coefficient arithmetic block**:
  `((V·C1 ⊕ C2) · K) ⊕ (V·C3) ⊕ C4`.
- All C1..C4 coefficients live only as inline `imm32` operands in
  `.text`; **no static SSN/coefficient table in `.rdata`**
  (byte-verified: 0 occurrences for all 12 coefficients cited).
- V produced by a Wyhash-style scrambler at each enclosing function's
  entry — multiplier `0x94D049BB133111EB` appears exactly 1973 times.
- K comes from an encrypted indirect call where the target is
  computed as `[rip+disp] - [rsp+N]` (stack-cookie subtraction).
  Byte-verified at site `0x180027410` → target qword at
  `0x1802F68D0` = `0x496225683027be6a`.
- Mathematically proven infeasible to recover SSNs statically:
  modinv of C1 exists → any target SSN admits ≥ 2³¹ valid (V,K)
  pre-images. Dynamic (kernel-side syscall trap) observation is
  required.
- Shared-constant grouping yields ≥ 49 distinct Nt* APIs; largest
  group is 7 sites at `0x18008e768..0x18008fa31` sharing
  `C2=0xfa2598`, `C3-mul=0xa1b6ff0b`, `C4=0x2bc54cb8`, K-register
  `ebx`.
- Taxonomy: 56 Pattern-A + 7 Pattern-B + 174 VMP-unresolvable = 237.

### Rejected findings
None.

Dossier: [DETECTION_syscall_resolution.md](./DETECTION_syscall_resolution.md)

---

## 11. IOCTL Semantics (Driver IPC)

**Purpose.** svc↔driver / bdll↔driver communication. 15 IOCTLs, all
uniform in DeviceType/Method/Access; dispatch hidden inside VMP.

### Confirmed findings

- **All 15 IOCTLs** decode uniformly: `DeviceType = 0x22`
  (FILE_DEVICE_UNKNOWN), `Method = 3` (METHOD_NEITHER),
  `Access = 3` (read+write). Function codes: `0x801, 0x803, 0x805,
  0x806, 0x807, 0x808, 0x810, 0x811, 0x812, 0x813, 0x814, 0x816,
  0x818, 0x819, 0x81A`.
- **Dispatch is VMProtect-encoded** — zero plaintext hits for any
  IOCTL DWORD or any of the 14 handler VAs in `VA64/VA32/RVA32`
  form across the 46 MB image. The sole singleton hit for `0x22E00F`
  as `RVA32` is a coincidental 4-byte match.
- Top-level `IRP_MJ_DEVICE_CONTROL` stub at `0x1400877C5` uses a
  bespoke mixer around multiplier `0xFF51AFD7ED558CCD` on
  `(shl rdx, 0x1C) | rcx` before entering the VM program.
- Three handlers (`0x22E007`, `0x22E00F`, `0x22E017`) share one
  **monolithic VMP function** `[0xC7788..0xCB129]` (14,753 bytes,
  `.pdata` entry 552, unwind `0x320F84`).
- Handler **`0x22E04B` at `0x1400576E6`** is a verbatim VMProtect
  `next-handler` micro-op:
  `K1=0x864A24965B9EFB16`, `K2=0x58217A2608B1D9B4`,
  `KEY3=0x7D138C06E585A82F` (added to `ctx[0xC0]` before `jmp rax`).
- Handler **`0x22E047` at `0x1400CC729`** is the only statically-
  recoverable handler: PE section-header walker with XOR-keyed
  `MZ`/`PE\0\0` checks (`0x823`, `0xE03AA258` post-key), stride
  `0x28`, matches first 8 bytes of `SECTION.Name` against `rdi`,
  writes base and `VirtualSize` to `*r15` and `*rsi`.
- Sparse signed-i32 **jump table at `0x14031CB30`** (115 entries) is
  **VM-opcode dispatch**, NOT IOCTL dispatch — 68 default to VM
  epilog `0x1400CA0C5` and 42 unique targets land in
  `0x1400C7840..0x1400CA0C5`; **zero** entries hit any of the known
  IOCTL handler VAs.

### Rejected findings

| Claim | Status | Reason |
|---|---|---|
| Top-level dispatcher "is MurmurHash3 `fmix64`" | REJECTED (characterization only) | The second canonical `fmix64` multiplier `0xC4CEB9FE1A85EC53` has **zero** occurrences anywhere in the 46 MB driver; shift amounts are data-dependent (not the constant 33 required by `fmix64`); the first multiplier is used twice, not followed by the second canonical multiplier. The constant `0xFF51AFD7ED558CCD` appears 1176 times across the image — a reused VMP decorative multiplier. The mixer is **real and byte-verified**, just not `fmix64`. |

### Verification deltas
- Jump-table default count is 68 (not 71), unique targets is 42 (not
  44).
- `KEY3` appears 3× (0x22E04B handler + 2 sites in the VMP exec blob)
  — it is a shared VM-dispatch template constant.

Dossier: [DETECTION_ioctl_semantics.md](./DETECTION_ioctl_semantics.md)

---

## 12. Module Signature Verification (Launcher)

**Purpose.** Verify CDN-downloaded modules against a code-signing
trust anchor. Preserve a Wine/Linux override path for the SDK's own
testing.

### Confirmed findings

- **Gatekeeper function at `0x140042be0`**. Its `BOOL` return at
  `0x140045577` drives the sig-verify branch (`test al, al`, `jne
  0x1400457c5`).
- **Override is a Wine/Linux marker file, not an env var.** `$HOME`
  is resolved by trying `WINEHOMEDIR` → `WINE_HOST_HOME` → `HOME`
  (`GetEnvironmentVariableW` IAT `0x14046ae48`); then
  `CreateFileW` (IAT `0x14046acc0`) opens
  `$HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module`
  (`GENERIC_READ`, share `0x7`). The file must exist, be a non-
  directory (`dwFileAttributes & 0x10 == 0`), and have `nFileSizeLow
  ≥ 1`. The `%s` printed is the resolved NT path.
- **Log template** *"Module signature verification failed but is
  being overridden by '%s'"* at VA `0x14041722a`, single LEA at
  `0x1400455cc`.
- **Hard-fail arm** at `0x140045760` → *"Anti-cheat module signature
  validation failed."* (VA `0x140416343`).
- **`base.cer` is NOT pinned as a byte constant.** Zero hits for its
  SHA-256, SHA-1, serial `0x59FDA3F4FA49DC82`, PubKey SHA-256, or
  the strings `base.cer` / `runtime.conf` / `Certificates/base.cer`
  — base.cer is loaded from the on-disk `Certificates` folder at
  runtime.
- **Pinned trust anchor** — DigiCert Trusted Root G4 (full PEM at
  file `0x35e42c`, ASCII SHA-256 pin
  `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`
  at `0x35e371`). Used as the Linux Authenticode fallback for
  `"EasyAntiCheat Oy"` / `"Epic Games, Inc"`. The raw 32-byte
  binary form of the digest is NOT embedded; only the ASCII-colon
  form is.
- **No CDN HTTPS leaf-key pinning.** The three `sha256//`
  occurrences are libcurl's own format/parser literals.

### Rejected findings

| Claim | Status | Reason |
|---|---|---|
| "IAT `0x14046ac80` = `KERNEL32!ReadFile`, called at `0x140043c0e`/`0x140043c59`" | REJECTED | IAT `0x14046ac80` is `CloseHandle` only. The real `ReadFile` IAT slot is `0x14046b070` and no call to it lies inside the override function. The override's size/directory predicate is actually `GetFileInformationByHandle` (test byte `0x10` = `FILE_ATTRIBUTE_DIRECTORY` at `0x140043c02`; `nFileSizeLow ≥ 1` check from the same struct). |

Dossier: [DETECTION_module_sig_verify.md](./DETECTION_module_sig_verify.md)

---

## Architecture Diagram

How the twelve detection vectors interact at runtime:

```
 +------------------------------------------------------------------+
 |                     EpicGamesLauncher / Fortnite                 |
 +------------------------------------------------------------------+
                                  |
                                  v
 +------------------------------------------------------------------+
 |   EasyAntiCheat_EOS.exe (launcher)                               |
 |   - §12 Module-sig verify (gatekeeper 0x140042be0 -> DigiCert G4)|
 |   - §1  HWID / HID scan:   SetupDi* + IOCTL_HID_GET_FEATURE,     |
 |                            GetRawInputDeviceInfoA(RIDI_DEVICEINFO|
 |   - §1/§6 OS fingerprint:  HKLM\...\Windows NT\CurrentVersion UBR|
 |   - §3  CreateToolhelp32   DS4Windows.exe, InputMapper.exe       |
 |   - §5  EnumWindows        (find-our-own, not blacklist)         |
 +----------------------------------+-------------------------------+
                                    |
                 +------------------+------------------+
                 |                                     |
                 v                                     v
 +------------------------------+    +------------------------------+
 | adll (EasyAntiCheat.packed)  |    | svc.exe / svc_inst.exe       |
 | PRE-FLIGHT LOADER (VMP)      |    | PERSISTENT SERVICE (x86)     |
 |                              |    |                              |
 | - §2  28-entry driver BL     |    | - §9  TPM: TBS + NCrypt      |
 | - §3  17-entry process BL    |    |         TPM2_EvictControl    |
 | - §4  AV/EDR probes          |    |         PcpTpmPersistentKeyBlob
 | - §5  3x OpenEventW +        |    |         OpaqueKeyBlob        |
 |        OpenFileMappingW      |    |         TpmRetrieveEkCertificate
 |        (names from VMP)      |    | - §1  NtQuerySystemInformation
 | - §6  HKLM\Wow6432\...        |    |         (dyn-resolve)       |
 |        ErrRpt telemetry      |    | - §6  Attestation registry   |
 | - §7  NtCreateUserProcess    |    |         PlatformQuoteKeys\   |
 |        GetProcAddress survey |    |         EacQuoteKey (write), |
 |                              |    |         EasyAntiCheat_EOS\   |
 |                              |    |         Attestation (status) |
 +----------------+-------------+    +--------------+---------------+
                  |                                 |
                  |         bdll (manual-mapped)    |
                  |      NO IMPORT TABLE            |
                  |  237 direct syscalls w/ SSN     |
                  |  hidden behind per-site 4-coef  |
                  |  arithmetic (§10) + Wyhash(V,K) |
                  |  - §1 CPUID/XGETBV/SIDT+RDTSCP  |
                  |  - §4 SysWOW64 XOR substring    |
                  |  - §7 .text hash primitives     |
                  |  - §10 237x 0F05 unresolvable   |
                  +---------+-----------+-----------+
                            |           |
                            v           v
 +------------------------------------------------------------------+
 | EasyAntiCheat_EOS.sys  (kernel driver, 46 MB, VMProtect)         |
 | STATIC IMPORT: FltRegisterFilter ONLY                            |
 |                                                                  |
 |  Kernel callbacks (§8) - all reached through VMP dispatch:       |
 |    PsSetCreateProcessNotifyRoutineEx   -> 0x14006787c            |
 |    PsSetCreateThreadNotifyRoutine      -> 0x140067f68            |
 |    PsSetLoadImageNotifyRoutine         -> 0x1400684c6            |
 |    ObRegisterCallbacks (Proc + Thread)  altitude 327530          |
 |    CmRegisterCallbackEx                 altitude 327530          |
 |    KeBugCheckReasonCallback x2         (anti-dump)               |
 |    FltRegisterFilter (IRP_MJ_CREATE + SET_INFORMATION)           |
 |                                                                  |
 |  Memory hashing (§7):                                            |
 |    24-rule .text signature DB @ 0x2dd020..0x312850               |
 |    KUSER_SHARED_DATA.SystemCall/SystemTime/NtBuildNumber mixers  |
 |    ~99.86% of 14,845 VMP primary chains = HASH_FUNCTION          |
 |                                                                  |
 |  HW fingerprint (§1):                                            |
 |    CPUID vendor compare @ 0x140272010                            |
 |    rdmsr MSR 0x834 (X2APIC LVT PMI) x2                            |
 |    sgdt + rdtsc hypervisor-timing probe                          |
 |                                                                  |
 |  IPC (§11): DeviceIoControl, 15 IOCTLs,                          |
 |    DeviceType=0x22, METHOD_NEITHER, ACCESS=RW                     |
 |    Dispatch implemented in VMProtect bytecode                    |
 |    Top-level stub @ 0x1400877C5 (bespoke mixer, NOT fmix64)      |
 |    Handler 0x22E047 = PE section walker (only non-VMP)           |
 |    Handler 0x22E04B = VM next-handler micro-op                   |
 +---------+--------------------------------------------+-----------+
           ^                                            ^
           |                                            |
           +-- EOSSDK-Win64-Shipping.dll (§1, §6) ------+
           |   HKLM\...\Cryptography\MachineGuid
           |   GetAdaptersAddresses
           |   CPUID 0x80000002/3/4 (brand string)
           |   HKLM\SOFTWARE\Epic Games\EOS[\MainService]
           |   HKCU\...\http\UserChoice

 TRUST ROOT PINS (§12):
   DigiCert Trusted Root G4 PEM + ASCII SHA-256 pin
   -> covers "EasyAntiCheat Oy" + "Epic Games, Inc"
   Override: $HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module
             (Wine/Linux marker file; NOT an env var)
```

---

## GAPS REMAINING

Items that **cannot** be byte-verified without a live runtime trace
(either dynamic syscall capture or memflow-style kernel snapshot):

1. **SSN → Nt* name mapping** (§10). The 237 bdll syscall sites are
   provably underconstrained: ≥ 2³¹ valid `(V,K)` pre-images map to
   any target SSN. Only kernel-side syscall trapping (or emulating
   each enclosing function including its encrypted indirect calls)
   can finalize the mapping.

2. **adll named-object probes** (§5). The 3× `OpenEventW` +
   `OpenFileMappingW` at `0x18009bd6d..0x18009bea2` reconstruct their
   names at runtime via `imm64 - imul(rbx, imm64)` from encrypted
   globals. The shape is a blacklist probe; the names themselves
   cannot be recovered without emulating the decrypt.

3. **Driver IOCTL semantics** (§11). 13 of 15 handlers live inside
   VMProtect-encoded bytecode. Only `0x22E047` (PE-section walker)
   and `0x22E04B` (VM next-handler) are statically-recoverable; the
   remaining 13 need dynamic tracing or VMP devirtualization.

4. **Driver kernel-callback registration arguments** (§8). The
   callback bodies are present and byte-verified in `.text`; the
   claims about slot numbers (slot 9 / slot 2 / slot 1), altitude
   `327530`, and `ObRegisterCallbacks` operation mask were derived
   from live memflow enumeration and cannot be re-verified from
   static bytes alone.

5. **Hashed driver blacklist** (§2). The kernel driver carries zero
   plaintext references to any known cheat driver. Enforcement
   obviously exists (adll already shows the user-facing name table
   and error classes), but the hash seeds and salts live inside the
   42 MB VMP exec blob at `0x14038d000` and are not statically
   recoverable.

6. **TCB kernel-image hashing** (§7). Strings
   (`ntoskrnl.exe`, `securekernel.exe`, `hvix64.exe`, `hvax64.exe`)
   are present but no discoverable xref — neither an 8-byte VA
   immediate nor a RIP-relative `lea` — targets them anywhere in the
   file, including inside the VMP exec blob. "They are hashed"
   remains an inference, not a verified fact.

7. **bdll syscall K-derivation callees**. The pre-syscall indirect
   call targets are computed as `[rip+disp] - [rsp+N]`. The
   right-hand side (`[rsp+N]`) is the stack cookie placed at the
   enclosing function's entry; its actual value depends on the
   caller's security cookie — not statically determinable.

8. **TPM AIK write site for `AttestationKey` value**. Only 2 direct
   `RegSetValueExW` sites exist in svc (`0x425300` writes
   `OpaqueKeyBlob` to `EacQuoteKey`; `0x42cb65` writes an unrelated
   value). The `AttestationKey` value under
   `EasyAntiCheat_EOS\Attestation` is read (at `0x432c2f`) but its
   write path is not reachable through a statically-visible
   `RegSetValueExW`.

9. **24-rule signature-DB target modules** (§7). The byte patterns
   and the `.text` tag are concrete, but which module each rule is
   meant to match requires either dynamic correlation or offline
   pattern-matching the DB against every candidate cheat/debugger
   binary.

10. **IOCTL dispatcher input-mix inversion** (§11). The top-level
    stub mixer at `0x1400877C5` is byte-verified but is a bespoke
    VMP mixer — not `fmix64`. Inverting it to recover the
    IoControlCode→handler mapping without observing dispatch at
    runtime is open work.
