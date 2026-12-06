# UC Analysis Repo Cross-Check — New Findings

**Source:** `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md`

**Status:** Independent analysis with significant detection detail not present in my current docs.

---

## 1. New: Flag-ID Taxonomy

| Prefix | Detection Family |
|---|---|
| `0x10xx` | Module / VAD / Shellcode / Injection |
| `0x11xx` | Thread anomalies |
| `0x12xx` | Handle / API access |
| `0x13xx` | Window / Overlay |
| `0x14xx` | Hook / Integrity |
| `0x15xx` | Driver / Signing |
| `0x16xx` | Process / Parent |
| `0x17xx` | Debugger |
| `0x18xx` | VM / Hypervisor |
| `0x19xx` | Registry / BCD |
| `0x1Axx` | Input anomaly |
| `0x1Bxx` | Frame-capture overlay |
| `0x1Cxx` | Environmental fingerprint drift |
| `0x1Dxx` | Server-pushed scanner |

**Severity levels:**
- `0` = Info/baseline
- `1` = Soft warning (trust score)
- `2` = Hard flag (deferred/kick)
- `3` = Fatal violation (immediate termination + HWID correlation)

---

## 2. New: Pre-Flight Checks (with exact error strings)

| Check | Error String | Mechanism |
|---|---|---|
| OS Version Floor | `launcher_error.error_win10_22h2_required` | `RtlGetVersion` / `KUSER_SHARED_DATA` |
| CPU Architecture | `launcher_error.error_unsupported_arm64` | Rejects ARM64 |
| Safe Mode | `launcher_error.error_safe_mode` | `InitSafeBootMode` |
| UNC Network Path | `launcher_error.error_uncpath_forbidden` | `PathIsUNCW` |
| Case-Sensitive Dir | `launcher_error.error_case_sensitive_game_path` | `FileCaseSensitiveInformation` |
| DotLocal Redirection | `launcher_error.error_dotlocal` | `<exe>.local` hijack check |
| EFS Encryption | `setup_error.error_encrypted` | `FILE_ATTRIBUTE_ENCRYPTED` |
| DSE | `launcher_error.error_kernel_dse` | `SystemCodeIntegrityInformation` |
| Kernel Debugging | `launcher_error.error_kernel_debug` | `SystemKernelDebuggerInformation` |
| DTrace | `launcher_error.error_dtrace_enabled` | DTrace ETW session check |
| Driver Verifier | `launcher_error.error_driver_verifier_enabled` | `SystemVerifierInformation` |
| Patched Boot Loader | `launcher_error.error_patched_boot_loader` | WBCL / bootmgr integrity |
| Kernel Modification | `launcher_error.error_kernel_modified` | ntoskrnl/securekernel/hvix64 integrity |
| Secure-Core | `game_error.error_missing_secure_core_feature` | HVCI/Secure Boot/IOMMU |
| VM Pre-Flight | `game_error.error_virtual` | Blacklisted VMs |

---

## 3. New: Blacklist Strings (from `.rdata`)

**Conflicting ACs:** `BattlEye`, `ACE-BASE`, `EchoAC`, `MyhProt2`

**Cheat/RE tools:** `Cheat Engine`, `Xenos Injector`, `HideToolz`, `Global Hack`, `Iuebesks`, `Moonlight Engine`, `Process Hacker`

**Kernel debuggers:** `WinDbg`, **`LiveKD`**, `PCHunter64`, `PowerTool X64`, `WIN64AST`, `Windows Kernel Explorer`, `WinD64`, `TermDD`, `BlEM`, `CAIs`

**Vulnerable drivers:** `CPU-Z`, `WinIO`, `RWDrv`, `WinPmem`, `WinDivert`

**Exploit signatures:** `SMEP Bypass (B)`, `SMEP Bypass (C)`

**Note:** `LiveKD` is blacklisted but worked in my capture. Likely only checked at pre-flight; if LiveKD starts after EAC loads, it may not be re-checked.

---

## 4. New: Anti-Debug Vectors (11)

1. `PEB.BeingDebugged`
2. `NtGlobalFlag`
3. Heap Flags
4. `ProcessDebugPort`
5. `ProcessDebugFlags`
6. `ProcessDebugObjectHandle`
7. Hardware breakpoints (Dr0-Dr3)
8. `RDTSC` single-step delta
9. Kernel debugger info
10. `ThreadHideFromDebugger` consistency
11. `ProcessInstrumentationCallback`

---

## 5. New: Anti-VM Vectors (8)

1. `CPUID 0x1` hypervisor bit
2. `CPUID 0x40000000` brand string
3. Registry guest additions
4. Device/pipe probes (`VBoxMiniRdrDN`, `vmci`, etc.)
5. MAC OUI prefix
6. APIC ID topology
7. `CPUID 0x16` frequency
8. `CPUID` timing baseline

---

## 6. New: Memory/VAD Scanners

- Cross-check `EPROCESS.VadRoot` against `PEB->Ldr`
- Flags unlinked/manual-mapped images
- Detects doppelgänging/herpaderping/phantom DLLs
- 64KB Shannon entropy + header scan on private executable VADs
- Detects transient-executable shellcode loaders
- Packed/encrypted payload detection (entropy > 7.5)

---

## 7. New: Telemetry Pipeline

- Zstd compression with 8KB dictionary
- AES-256-GCM / TLS 1.2
- ECDSA-P256 / ECS1 attestation
- Session cookie XOR
- 8-tier enforcement: Kick → Soft → Shadow → Hard → HWID Ban

---

## 8. New: Kernel Callback Details

**45-tag kernel subsystem manifest** at `0x1402FE990`:
- WFP Network: `ClfC`, `ClfI`, `ClfO`, `Clfs`, `WfpC`, `WfpS`
- Registry: `CM11`..`CMSc` (OS-build-specific handlers)
- Notify: `Ntf0`, `NtFB`, `NtFf`, `NtFL`
- Handles: `Obtb`
- Device/DMA: `Devi`, `UsbC`
- Memory/VM: `ViMm`, `SmBf`, `SmMm`, `SmMs`
- ETW/Integrity: `EtwB`, `Wdog`, `PcSi`, `Plcl`, `ScCB`

**Handle stripping (ObRegisterCallbacks):**
- Process strip mask: `PROCESS_VM_READ | PROCESS_VM_WRITE | PROCESS_VM_OPERATION | PROCESS_CREATE_THREAD | PROCESS_DUP_HANDLE | PROCESS_SET_INFORMATION | PROCESS_SUSPEND_RESUME | PROCESS_TERMINATE`
- Thread strip mask: `THREAD_SET_CONTEXT | THREAD_GET_CONTEXT | THREAD_SUSPEND_RESUME | THREAD_TERMINATE | THREAD_DIRECT_IMPERSONATION | THREAD_SET_INFORMATION | THREAD_SET_THREAD_TOKEN`
- **This explains why my injector failed with `VirtualAllocEx` error 5** — EAC strips `PROCESS_VM_OPERATION` from external handles.

**Process callback (`NtFB`):** Classifies image path hash, tracks game PIDs, can veto bad loaders, records 8 crash values on game exit.

**Thread callback (`NtFf`):** Filters to protected processes, checks `ETHREAD.StartAddress` against whitelist, flags unbacked VAD regions.

**Image-load callback (`NtFL`):** Extracts final path component, classifies `.ocx`/`.sys`/`.dll`, anchors `ntoskrnl.exe`, `securekernel.exe`, `hvix64.exe`, `hvax64.exe`.

**Additional surfaces:**
- `EtwRegister` for Microsoft-Windows-Threat-Intelligence
- `KeRegisterBugCheckReasonCallback` (2 reason handlers: Reason=1 flush, Reason=2 anti-dump)
- Registry policy: 25 deny keys, exec mapping, IFEO/AeDebug/AppCompat/AppInit hiding
- Minifilter: CREATE / SET_INFO / ACQUIRE_SECTION

---

## 9. New: Hardware / DMA Detection Vectors

**Instruction-level hardware checks:**
- `CPUID` (27 .text + 83 Sec7 hits): hypervisor brand, topology, features
- `RDTSC`/`RDTSCP` (23 + 566): timing-delta checks
- `RDMSR`/`WRMSR` (24 + 150): MSR reads (`IA32_FEATURE_CONTROL`, `IA32_LSTAR`, `VM_CR`)
- `INVD`/`WBINVD` (23 + 702): cache invalidation timing
- `MOV reg, CR0/CR3/CR4` (64 + 5): `CR0.WP`, `CR4.VMXE`, `CR4.SMEP/SMAP`, process CR3
- `MOV reg, DRx` (12 + 1,259): hardware breakpoint detection
- `SIDT`/`SGDT` (22 + 127): IDT/GDT base/limit checks
- `VMCALL` (0 + 24): Hyper-V/custom hypervisor probing
- `SwapGS` (0 + 16): kernel GS base verification

**DMA detection:**
- PCIe config space scan via `HalGetBusDataByOffset` / `Pci.sys` IRP / ACPI MCFG MMIO
- Bus Master Enable checks on non-storage/GPU devices
- Vendor/Device/Subsystem ID and class code validation
- DSN / FPGA detection (Xilinx-Artix7 patterns)
- **No legacy `OUT 0xCF8 / IN 0xCFC` brute-force** — uses documented PCIe interfaces

**IOMMU:** DMAR/IVRS ACPI table verification, DMA remapping status

**USB/HID:** kmbox B+/Net, Arduino/Teensy spoofed HID, dual-mouse detection, RawInput interval analysis

---

## 10. New: Usermode Agent Architecture

**Two-stage design:**
1. **Launcher wrapper (`a.dll`)** — pre-flight checks, clean ntdll remap, starts game
2. **Runtime agent (`eac_usermode_<random>.dll`)** — manual-mapped into game, driven by EOS SDK lifecycle exports

**7 worker threads:**
| Thread | Cadence | Function |
|---|---|---|
| `scan_worker` | ~2s (tick & 7) | VAD vs LDR diff, threads, handles, modules, drivers, callbacks, hooks |
| `pipe_worker` | Blocking overlapped I/O | Receives `EACP` frames, dispatches opcodes |
| `telemetry_worker` | Batched | Compresses + encrypts reports |
| `integrity_worker` | ~2s jittered | Hashes self, game `.text`, system DLLs |
| `input_worker` | Continuous | Mouse/keyboard hook, input distribution telemetry |
| `capture_worker` | Server-gated | DXGI OutputDuplication + Win32 Graphics.Capture screenshots |
| `env_worker` | ~30s | SMBIOS, MAC, disk serial, MachineGuid drift |

**Named pipe protocol:** `\\.\pipe\EasyAntiCheat_<session-guid>`
- Frame magic: `EACP`
- `SESSION_AUTH` derives `g_sessionCookie` to XOR `DeviceIoControl` codes

---

## 11. New: Boot & Shared Objects

**Service creates:**
- `Global\EasyAntiCheat_EOSBin` — 96 MiB pagefile-backed shared memory section
- 3 named events: `EOSEventModule`, `EOSEventDriver`, `EOSEventGame`

**Wrapper:**
- Maps second view of `EasyAntiCheat_EOSBin`
- Opens `\Device\EasyAntiCheat_EOS` handle

**Service handles:**
- TPM (`tbs.dll`), CNG (`KsecDD`), `CRYPT32`, `NSI`/`AFD` (TCP/443), EventLog

**Boot sequence:**
1. `FortniteBootstrapper.exe` spawns `FortniteLauncher.exe`
2. Wrapper loads `easyanticheat_x64.eac` → decrypts payload
3. Wrapper calls export `d()` for pre-flight checks
4. Wrapper starts `EasyAntiCheat_EOS` service
5. Service verifies `base.cer`/`base.bin`, creates shared memory + events
6. Service starts driver, signals readiness events
7. Wrapper spawns game, signals `EOSEventGame`
8. Game opens device, begins EOS SDK session + heartbeats

---

## 12. Integration Status

- [ ] Merge flag-ID taxonomy into `docs/EAC_COMPLETE_DOSSIER.md`
- [ ] Merge pre-flight checks into dossier
- [ ] Merge blacklist strings into dossier
- [ ] Merge anti-debug/anti-VM vectors into dossier
- [ ] Merge memory/VAD scanner details into dossier
- [ ] Merge telemetry pipeline details into dossier

**Action:** These findings significantly expand detection coverage beyond my current docs. Recommend full integration.
