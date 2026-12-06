# UC Sibling Repo Cross-Check — `eac-eos-fortnite-analysis-main` vs Internal Corpus

**Gap ID:** META1
**Generated:** 2026-12-05
**Scope:** systematic diff of the UnknownCheats sibling analysis tree
(`C:\Users\user\Downloads\eac\more ac\eac-eos-fortnite-analysis-main_[unknowncheats.me]_\eac-eos-fortnite-analysis-main\`)
against the internal 700+-file corpus at `C:\Users\user\Downloads\eac\`.
Every verifiable byte-level claim was re-checked against the current internal
copy of `EasyAntiCheat_EOS.sys` (46,171,808 B, sha256
`3eabcfe9…5d2b`), `EasyAntiCheat_EOS.dll` (24,245,760 B), `EasyAntiCheat.packed (1).dll`
(36,403,128 B), and `EasyAntiCheat_EOS.exe` (1,041,336 B).

**This file does not edit shared state** (`AI_STATE.md`,
`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`). Consolidation is a separate pass.

---

## 0. Setup and build-version caveat

- **UC tree root:** `C:\Users\user\Downloads\eac\more ac\eac-eos-fortnite-analysis-main_[unknowncheats.me]_\eac-eos-fortnite-analysis-main\`
  - 2 top-level READMEs + 7 numbered chapters under `docs/` (00..06)
  - 39 Python scripts under `scripts/{unpacking,static,emulation,output}/` (2,753 LoC)
  - 1 output file: `scripts/output/unpacked_dll_strings.txt` (659 lines).
- **UC build pinned:** `EasyAntiCheat_EOS.sys` v3.2.0.0, **`39,930,520` B**, PE
  timestamp `2026-11-11 08:25:16 UTC` (`docs/00_Sample_Inventory.md:40`,
  README `76`).
- **Internal build pinned:** `EasyAntiCheat_EOS.sys` Nov-17-2026 cycle,
  **`46,171,808` B**, sha256 `3eabcfe9…5d2b`
  (`BYTE_VERIFIED_CLAIMS.md:12`,
  `EXTERNAL_TREES_RECONCILIATION.md:239-253`).

**Consequence:** every UC VA (e.g. `save_ctx 0x140379005`,
`DriverEntry 0x14026aeb8`, resolver `0x1401bf566`, self-hash loop
`0x14092c398..0x14092e6ba`, 45-tag manifest `0x1402fe990`, 12 RSA SPKI block
`0x14260f9b8..0x142613d17`, ECS1 keys `0x1402eaff0`/`0x1402fec70`, secp256r1 OID
`0x1402d059e`) targets the predecessor binary and will **not** match current
internal bytes. Structural / behavioural claims carry; absolute VAs don't.

### 0.1 Prior art inside this repo

An earlier gap-close (`G012`) already produced
`C:\Users\user\Downloads\eac\EXTERNAL_TREES_RECONCILIATION.md` on 2026-12-05
that diffs **both** external trees (T1 = this UC sibling, T2 =
`fortnite-ac-reversal-main`) against internal with 32 rows and a byte-verified
headline block. This new file **sharpens the T1-only view**, pulls in the
sibling's full doc 06 Detection Catalog which G012 did not deeply enumerate,
runs a fresh byte pass against every UC string / constant claim, and flags a
contradiction (`eac_usermode_<Random>.dll` = `b.dll`) that G012 did not catch.

---

## 1. Reconciliation table (49 rows)

Columns:
- **Topic** — what the two trees are talking about.
- **UC claim** — direct quote (path:line).
- **Internal claim** — direct quote or dossier citation.
- **Agree?** — `YES` / `NO` / `PARTIAL` / `UC-ONLY` / `INT-ONLY`.
- **Merge** — what to pull into internal (concrete).

### 1.1 Driver image / build

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 1 | Driver binary size | "`EasyAntiCheat_EOS.sys` … `39,930,520` bytes" (`docs/00_Sample_Inventory.md:40`) | 46,171,808 B (`BYTE_VERIFIED_CLAIMS.md:12`). | **NO** (predecessor vs current) | Document the two-build pivot; UC describes the Nov-11 build, internal describes the Nov-17 build. |
| 2 | Compiled with Clang/LLD | "compiled with Clang/LLD (`LLD PDB.`, `Core.pdb`)" (`docs/02_Driver_Obfuscation_and_Devirt.md:9`) | Driver = LLD-linked (4 independent byte-witnesses) (`BYTE_VERIFIED_CLAIMS.md:51`). Byte-verified: 1 `Core.pdb`, 1 `LLD PDB.` marker in current driver. | **YES** | — |
| 3 | Not VMP-packed | "`EasyAntiCheat_EOS.sys` is **plaintext on disk** with **zero** third-party packer sections" (`docs/02_Driver_Obfuscation_and_Devirt.md:9`) | Internal labels obfuscation "VMProtect 3.x handler soup" (`OBF_LAYER_MAP.md:19`) while confirming no `.vmp*` sections and Clang/LLD compile. | **PARTIAL** (terminology collision — same artefact, both correct on different axes). | Already acknowledged in `EXTERNAL_TREES_RECONCILIATION.md:97`. Add a terminology-reconciliation note: the byte truth is Clang/LLD PE with a custom cage/VM layered on; both "VMP-style" (behaviour) and "not VMP-packed" (section layout) are correct. |
| 4 | Single static import | "the **Import Address Table** contains only **one** dummy import: `FLTMGR.SYS!FltRegisterFilter`" (`docs/02_Driver_Obfuscation_and_Devirt.md:19`) | "Driver imports exactly ONE function statically (`FltRegisterFilter` from `FLTMGR.SYS`)" (`BYTE_VERIFIED_CLAIMS.md:103`). Byte-verified on current build: 1 import, matches. | **YES** | — |
| 5 | FLTMGR import is a loader anchor | "0 code xrefs; used solely to force Windows to load `FLTMGR.SYS` before `EasyAntiCheat_EOS.sys`" (`docs/02_Driver_Obfuscation_and_Devirt.md:19`) | "static import pins `fltmgr.sys` into kernel memory at driver-load; the function pointer is re-derived at runtime through a VMP-decrypted `movabs rax, imm64; call rax` chain" (`BYTE_VERIFIED_CLAIMS.md:57`, `DRIVER_FLTREGFILTER_CALLBACKS.md:8`). | **YES** | — |

### 1.2 Obfuscation engine — `r12` context cage / SplitMix64 / resolver

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 6 | r12 is context base | "every register (GPRs + RFLAGS + XMM0..XMM15) is serialized into a `0x1c0`-byte context buffer pointed to by **r12**" (`docs/02_Driver_Obfuscation_and_Devirt.md:25`) | "r12 IS the VMP context base (§5cn); the 'context struct' is literally the register-save stack frame anchored at `lea r12, [rsp+8]` after the enter helper" (`AI_STATE.md:82`). Primary context prologue `0x14038d063` (`VM_CONTEXT_LAYOUT.md:3`). | **YES** | — |
| 7 | Frame size | "`0x1c0`-byte frame via `save_ctx` @ `0x140379005` / `restore_ctx` @ `0x14037912d`" (`README.md:76`) | Internal observes frame access up to `[r12+0x1b8]` in current build (`VM_CONTEXT_FULL_CATALOG.md:66-80`); `lea rsp, [rsp - 0x1c0]` opening at `0x14046e812` (`DRIVER_ENTRY_RESOLVER.md:71-72`). | **YES (structurally)** | — |
| 8 | save_ctx / restore_ctx VAs | `save_ctx = 0x140379005`, `restore_ctx = 0x14037912d` (`docs/02_Driver_Obfuscation_and_Devirt.md:17`) | Current-build equivalents live inside the VMP primary dispatcher at `0x14038d063` (`VM_CONTEXT_LAYOUT.md:3`) / alternate `0x14038d2b0` (`CORRECTIONS.md:40-41`). UC's VAs target the predecessor. | **NO (VA)**, **YES (shape)** | Add note: UC pins the 40-MB build's save/restore pair; current build's analog is `0x14038d063` / `0x14038d2b0` with the same `lea rsp, [rsp±0x1c0]` prologue/epilogue. |
| 9 | 11,772 cage entry bridges | "11,772 cage entry bridges" (`docs/02_Driver_Obfuscation_and_Devirt.md:13`) | Internal counts differ per build; not persisted as a top-level number. | **UC-ONLY (predecessor count)** | Pull in the structural concept "cage entry bridges" and the counting methodology from `scripts/static/extract_tables.py`; re-run on current 46-MB build for an updated count. |
| 10 | 11,291 VM→native call gates | "11,291 VM→native gates" (`docs/02_Driver_Obfuscation_and_Devirt.md:17`) | Internal not pinned. | **UC-ONLY** | Same as #9 — re-derive on current build. |
| 11 | SplitMix64 constant + count | "SplitMix64 (`0xbf58476d1ce4e5b9`), appearing **1,174 times**" (`docs/02_Driver_Obfuscation_and_Devirt.md:66`) | `0xBF58476D1CE4E5B9` = **1** hit in current driver; MurmurHash3 fmix64 `0xFF51AFD7ED558CCD` = **1176** hits (verified by my byte scan, matches `FMIX64_PREIMAGES_RECOVERED.md:14` and `EXTERNAL_TREES_RECONCILIATION.md:93`). | **NO** | UC is **wrong**: hashing primitive is MurmurHash3 `fmix64` M1, not SplitMix64. The UC README should be corrected. Internal already tracks this correction (`CORRECTIONS.md`). |
| 12 | 201 CFF dispatchers ≥ 0x600 B | "201 heavily flattened functions >= 0x600 bytes (largest: 0x1400ac8b7 at 0x500a bytes)" (`docs/02_Driver_Obfuscation_and_Devirt.md:66`) | Internal does not persist this exact 201 figure. | **UC-ONLY (count)** | Pull in the "`>= 0x600 B` CFF function" filter from `scripts/static/extract_tables.py`; apply to current build. |
| 13 | Dynamic API resolver VA | "all 26 direct `.text` calls to `0x1401bf566`" (`docs/02_Driver_Obfuscation_and_Devirt.md:70`) | Predecessor VA; current build's resolver lives inside the alt-pool K1/K2/K3 handler soup (`VMP_ALT_K_SEMANTIC_CLASSIFY.md:1-180`, 9566 handlers with 71 K-triples yielding known-hash matches). | **NO (VA)**, **YES (shape)** | UC describes the single-entry resolver semantically; internal describes the same with the K1/K2/K3 structural taxonomy. Concepts complement each other. |
| 14 | Per-callsite mul/xor unmask | "`movabs rcx, <per-site-mul>; imul rcx, rax; movabs rax, <per-site-xor>; xor rax, rcx; call rax`" (`docs/02_Driver_Obfuscation_and_Devirt.md:81`) | Internal has the same shape across many `VMP_ALT_*` dossiers. | **YES** | — |

### 1.3 `.rdata` constants

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 15 | 45-tag module manifest | "`0x1402fe990..0x1402fea44`" with the 45-tag list (`docs/03_Kernel_Callbacks_and_Enforcement.md:34-47`) | Internal has the same 45 tags (`ARCHITECTURAL_FACTS.md`). Byte-verified on current build: **all 45 UC tags present as ASCII** (0 missing) in `EasyAntiCheat_EOS.sys`. | **YES** | — |
| 16 | 12 RSA SPKI blobs | "12 RSA SubjectPublicKeyInfo blobs (`06 09 2A 86 48 86 F7 0D 01 01 01`): `0x14260f9b8`, `0x1426100d7`, `0x14261082a`, `0x142610c1f`, `0x14261130f`, `0x1426119c3`, `0x142611fa4`, `0x1426123d2`, `0x142612a4d`, `0x1426131d5`, `0x142613636`, `0x142613d17`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:134`) | `CRYPTO_CONSTANTS_LOCATED.md` catalogs 12 matches. Byte-verified on current driver: **12 RSA SPKI OID hits** (matches UC's count). | **YES (count)**, **NO (VAs)** | VAs shift per build; pull in UC's per-key VA table for the predecessor and re-derive VAs for Nov-17 build. |
| 17 | 2 `ECS1` ECDSA-P256 keys | "2 `ECS1` ECDSA-P256 public keys: `0x1402eaff0` and `0x1402fec70`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:135`) | `MASTER_VERIFICATION_STATUS.md` records 2 ECS1 matches. Byte-verified: **2 `ECS1` markers** in current driver. | **YES (count)**, **NO (VAs)** | Re-derive VAs per build. |
| 18 | 1 secp256r1 OID | "plus 1 `secp256r1` OID (`0x1402d059e`)" (`docs/03_Kernel_Callbacks_and_Enforcement.md:135`) | Internal has the same. Byte-verified on current driver: **1 secp256r1 OID hit**. | **YES** | — |
| 19 | 0 Ed25519 OIDs | "0 Ed25519 OIDs: Driver `SELF_CHECK` and `pbrules.bin` verification use RSA / ECDSA-P256, not Ed25519" (`docs/03_Kernel_Callbacks_and_Enforcement.md:136`) | Internal agrees (`EXTERNAL_TREES_RECONCILIATION.md:101`, "Prior public claims of Ed25519 everywhere are rejected"). | **YES** | — |
| 20 | ETW-TI provider GUID | "`{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:126`) | Byte-verified: **1 hit** for the little-endian GUID packing in current driver (`EtwB` subsystem confirmed by `EAC_COMPLETE_DETECTION_MAP.md`). | **YES** | Pull in the exact GUID citation into internal (internal has not previously pinned the literal GUID at byte level). |

### 1.4 Kernel callbacks

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 21 | ObRegisterCallbacks altitude | "altitude **327530**" (`docs/03_Kernel_Callbacks_and_Enforcement.md:76`) | Internal: altitude `327530` (`FINAL_DOSSIER.md:319`, `DRIVER_DETECTION_CALLBACKS.md:36-37`). | **YES** | — |
| 22 | Ob strips VM_READ/VM_WRITE/etc. | "**Strips** `PROCESS_VM_READ \| PROCESS_VM_WRITE \| PROCESS_VM_OPERATION \| PROCESS_CREATE_THREAD \| PROCESS_DUP_HANDLE \| PROCESS_SET_INFORMATION \| PROCESS_SUSPEND_RESUME \| PROCESS_TERMINATE`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:78`) | Internal explicitly **rejects** this: "IDENTITY access-rights transforms, NO stripping" (`CORRECTIONS.md:86-99`, backed by direct disassembly of `0x1400ea9b9` and `0x1400ebd81`). | **NO (contradiction)** | **Resolution needed.** Internal disassembly is byte-backed; UC repeats the long-standing public folklore. Re-verify the pre/post callback bodies on the Nov-17 build. If internal is right, UC's §3 needs a correction PR. |
| 23 | Thread strip mask | "Strips `THREAD_SET_CONTEXT \| THREAD_GET_CONTEXT \| THREAD_SUSPEND_RESUME \| THREAD_TERMINATE \| THREAD_DIRECT_IMPERSONATION \| THREAD_SET_INFORMATION \| THREAD_SET_THREAD_TOKEN`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:79`) | Internal rejects stripping as above. | **NO** | Same resolution path as #22. |
| 24 | Process callback = `PsSetCreateProcessNotifyRoutineEx2` | "ABI: `(PEPROCESS Process, HANDLE ProcessId, PPS_CREATE_NOTIFY_INFO CreateInfo)`; Create: classifies image path hash; can veto … (`CreationStatus = STATUS_ACCESS_DENIED`); Exit: … records 8 structured crash values" (`docs/03_Kernel_Callbacks_and_Enforcement.md:53-56`) | Internal handler VA `0x14006787c` (`DRIVER_DETECTION_CALLBACKS.md:33`); 8 `ErrRpt_GameCrashInfo01/07..14` values confirmed in svc UTF-16 strings (byte-verified: 25/25 UC `ErrRpt_` names hit). | **YES** | UC adds the pre-create veto mechanism; internal pins the VA. Pull in the "`CreationStatus = STATUS_ACCESS_DENIED` veto path" into internal docs. |
| 25 | Thread callback — `[record+0x4e8]` cmpxchg | "`lock cmpxchg [record+0x4e8], replacement`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:60`) | Internal handler VA `0x140067f68` (`DRIVER_DETECTION_CALLBACKS.md:34`); specific offset `0x4e8` not pinned in internal. | **YES (shape)**, **UC-ONLY (byte offset)** | Pull in the `0x4e8` thread-record cmpxchg offset. |
| 26 | Image-load — `ImageInfo.Properties & 0x400` | "Checks `ImageInfo->Properties & 0x400` to read extended `FileObject` at `ImageInfo + 0x28`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:67) | Internal handler VA `0x1400684c6` (`DRIVER_DETECTION_CALLBACKS.md:35`); property-bit check not pinned. | **YES (shape)**, **UC-ONLY (bit)** | Pull in the `Properties & 0x400 → FileObject at +0x28` detail. |
| 27 | Image-load classifier string offsets | ".ocx/.sys/.dll @ `0x14030912d..0x140309137`; `ntoskrnl.exe` `0x140309151`, `securekernel.exe` `0x140309173`, `hvix64.exe` `0x140309199`, `hvax64.exe` `0x1403091b9`" (`docs/03_Kernel_Callbacks_and_Enforcement.md:70`) | Internal does not persist these anchor VAs at byte level. | **UC-ONLY** | Predecessor VAs; re-derive on current build (easy — these are UTF-16LE anchor strings). |
| 28 | CmRegisterCallbackEx — 25 blocked keys | Enumerates 25 `STATUS_ACCESS_DENIED` persistence subkeys (`CurrentVersion\Run`, `SafeBoot`, `Active Setup\Installed Components`, Task Scheduler, Services, Font Drivers, KnownDLLs, Credential Providers, ContextMenuHandlers, DragDropHandlers, ShellIconOverlayIdentifiers, BHO, `htmlfile\shell\open\command`, Winsock Protocol_Catalog9 / NameSpace_Catalog5 + WOW6432Node) (`docs/03_Kernel_Callbacks_and_Enforcement.md:89-95`) | Internal has "11 subkey helpers" (`FINAL_DOSSIER.md:320`) — fewer and less specific. | **YES (shape)**, **UC-ONLY (list)** | **PULL IN**. UC's full 25-subkey list with native + `WOW6432Node` variants and the firewall-rule `STATUS_CALLBACK_BYPASS` bypass is the most complete public enumeration. Instant pull-in candidate. |
| 29 | `RequireSignedAppInit_DLLs` synthesis table | Exact 3-row buffer-length-to-status table: `0..15→STATUS_SUCCESS`, `16..19→STATUS_BUFFER_TOO_SMALL (RL=20)`, `20..32→STATUS_CALLBACK_BYPASS (Value=1, RL=20)` (`docs/03_Kernel_Callbacks_and_Enforcement.md:101-107`) | Internal mentions the synthesis but not the byte-exact length-to-status table. | **UC-ONLY** | **PULL IN**. Instant pull-in — this is byte-exact tabular semantics internal lacks. |
| 30 | Minifilter IRP set | "`IRP_MJ_CREATE`, `IRP_MJ_SET_INFORMATION` (FileRenameInformation 10, FileLinkInformation 11, FileRenameInformationEx 65, FileLinkInformationEx 72), `IRP_MJ_ACQUIRE_FOR_SECTION_SYNCHRONIZATION` with 8 MiB cap" (`docs/03_Kernel_Callbacks_and_Enforcement.md:117-120`) | Internal: same IRP set and 8-MiB cap (`FINAL_DOSSIER.md:315`, `DRIVER_FLTREGFILTER_CALLBACKS.md`). | **YES** | — |
| 31 | 8 ETW-TI operations | Enumerates 8 Nt* ops: `NtAllocateVirtualMemory` (exec), `NtProtectVirtualMemory`, `NtMapViewOfSection` (exec), `NtReadVirtualMemory`, `NtWriteVirtualMemory`, `NtSetContextThread`, `NtQueueApcThread`, `NtCreateThreadEx` (`docs/03_Kernel_Callbacks_and_Enforcement.md:126`) | Internal `DETECTION_injection_prevention.md` records the same 8 ops. | **YES** | — |
| 32 | 2 Bugcheck Reason callbacks | "Reason 1 updates atomic state; Reason 2 computes paging self-map bases, checks present/large-page PTEs, reloads CR3, and walks candidate 4 KiB pages for secondary crash-dump telemetry" (`docs/03_Kernel_Callbacks_and_Enforcement.md:128`) | Internal VAs `0x140058b45` (Reason=1), `0x1400a1120` (Reason=2), both via VMP entry stubs (`EAC_COMPLETE_DETECTION_MAP.md:321`). | **YES** | Pull in UC's Reason-2 behavioural narrative (paging self-map / CR3 reload) — internal has the VAs but not the narrative. |

### 1.5 Hardware primitive counts

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 33 | CPUID count | `.text` 27 + Section 7 83 = 110 total (`docs/04_DMA_HWID_and_Hardware_Telemetry.md:13`) | Internal catalogues 320 `cpuid` across all EAC PEs (`BYTE_VERIFIED_CLAIMS.md:68`); driver-only subset not pinned to `.text`-vs-Sec7 split. | **UC-ONLY (split)** | **PULL IN**. UC's `.text`-vs-Sec7 instruction-count table is a specific breakdown internal lacks. Same pattern for RDTSC/RDMSR/INVD/MOV CRx/DRx/SIDT/SGDT/VMCALL. |
| 34 | 0 `OUT 0xCF8 / IN 0xCFC` instructions | "EAC does **not** use legacy x86 I/O port `0xCF8/0xCFC` brute-force" (`docs/04_DMA_HWID_and_Hardware_Telemetry.md:22`) | Internal doesn't catalogue port I/O (`DETECTION_hardware_fingerprint.md:372`). Byte-verified on current build: **0 `mov dx, 0xCF8` and 0 `mov dx, 0xCFC`** patterns. | **YES** (now byte-verified on current build) | — |
| 35 | 93 reachable Ring-0 CPU/HW probes | "93 reachable Ring-0 hardware/CPU probes" (`docs/06_Complete_Detection_Catalog_and_Flows.md:369`) | Internal not pinned to 93. | **UC-ONLY** | Pull in the probe-counting methodology. |
| 36 | DRx hits 12 + 1,259 | "`MOV reg, DRx` 12 `.text` + 1,259 Sec7" (`docs/04_DMA_HWID_and_Hardware_Telemetry.md:18`) | Internal doesn't persist. | **UC-ONLY** | Same bucket as #33. |

### 1.6 Usermode / launcher wrapper (`a.dll`)

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 37 | `.eac` decryption algorithm (prose) | "reverse-pass byte-chaining cipher … Iterates backwards from `len - 1` down to `1`: `buf[i] = (buf[i] - buf[i - 1]) & 0xFF`" (`docs/01_Boot_and_IPC_Architecture.md:123`) | Internal does not pin the EAC chain-cipher algorithm. | **UC-ONLY (prose)** | — |
| 38 | `.eac` decryption algorithm (actual code) | `scripts/unpacking/unpack_eac.py:12-21`: `b[n-1] = (b[n-1] + 3 - 3*n) & 0xFF; for i in range(n-2,0,-1): b[i] = (b[i] + (-3*i - b[i+1])) & 0xFF; b[0] = (b[0] - b[1]) & 0xFF` | Internal does not pin this. | **UC-ONLY** | **PULL IN**. The code is more detailed than UC's own prose (position-dependent linear offset `3 - 3n`, `-3i - b[i+1]`, not just byte-chain subtract). Add to internal under a new `EAC_PAYLOAD_CIPHER_RECOVERED.md` and re-derive against our on-disk packed .eac if we have it. |
| 39 | Unpacked `a.dll` size, ImageBase, exports | "`easyanticheat_x64.unpacked.dll` … `ImageBase = 0x180000000`, exports `a`, `b`, `c`, `d`, `e`" (`docs/01_Boot_and_IPC_Architecture.md:125`) | Internal lists a.dll 5 exports (`BYTE_VERIFIED_CLAIMS.md:40`, `ADLL_EXPORTS_FULL.md`). | **YES** (count + ImageBase) | — |
| 40 | Export VAs | `a=0x1800c56a7`, `b=0x1800c5702`, `c=0x1800c572e`, `d=0x1800208aa`, `e=0x1800c575a` (`docs/02_Driver_Obfuscation_and_Devirt.md:58`, `docs/05_Usermode_Agent_EOS_and_Protocol.md:9`) | Predecessor VAs; internal has current-build VAs in `ADLL_EXPORTS_FULL.md`. | **NO (VA)**, **YES (shape)** | — |
| 41 | 659 `.rdata` strings in unpacked `a.dll` | "659 strings" (`docs/06_Complete_Detection_Catalog_and_Flows.md:488`) + `scripts/output/unpacked_dll_strings.txt` (659 lines, byte-verified line count) | Internal has string corpora per binary (`STRING_CORPUS_adll.txt`). | **UC-ONLY (unpacked)** | **PULL IN** `scripts/output/unpacked_dll_strings.txt` as a comparison reference; our packed `a.dll` file surfaces 46 `launcher_error.*` + 3 `game_error.*` + 4 `setup_error.*` ASCII keys (byte-verified in this pass). |
| 42 | Pre-flight tool blacklist | Lists 30 blacklisted strings: `BattlEye`, `ACE-BASE`, `EchoAC`, `MyhProt2`, `Cheat Engine`, `Xenos Injector`, `HideToolz`, `Global Hack`, `Iuebesks`, `Moonlight Engine`, `Process Hacker`, `WinDbg`, `LiveKD`, `PCHunter64`, `PowerTool X64`, `WIN64AST`, `Windows Kernel Explorer`, `WinD64`, `TermDD`, `CPU-Z`, `WinIO`, `RWDrv`, `WinPmem`, `WinDivert`, `"SMEP Bypass (B)"`, `"SMEP Bypass (C)"`, `"VirtualBox Exploit"`, `"VirtualHardwares"`, `IOMMU`, `HVCI`, `Secure Boot` (`docs/05_Usermode_Agent_EOS_and_Protocol.md:33-38`) | Internal has partial catalog (`DETECTION_process_blacklist.md`, `DETECTION_window_mutex_blacklist.md`). Byte-verified on the current packed `a.dll`: **30/30 UC strings present as ASCII** (all 1 hit each). | **YES** | **PULL IN** the full 30-string literal list; internal catalog is partial. |
| 43 | TLS 1.2 cipher suite / curves in a.dll | "TLS-ECDHE-RSA-WITH-AES-{128,256}-GCM-SHA{256,384} and curves secp256r1, secp384r1, secp521r1, brainpoolP256r1..512r1" (`docs/05_Usermode_Agent_EOS_and_Protocol.md:57`) | Internal not pinned. Byte-verified: 2 ECDHE-RSA-WITH-AES cipher strings, 3 secp curves, 3 brainpoolP curves present in packed `a.dll`. | **YES** | **PULL IN**. Internal lacks TLS-stack fingerprint for a.dll. |
| 44 | Oodle codec names (Kraken/Mermaid/Selkie/Leviathan/Hydra) | Implicit via `docs/06…:488` (Oodle codecs) | Internal: `AI_STATE.md:135` "Oodle version 2.6-2.8 statically linked (§5dc)"; `CORRECTIONS.md` notes §5db "7 EAC subsystem codenames → byte-refuted, are Oodle codec names". Byte-verified: Kraken, Mermaid, Selkie, Leviathan, Hydra all present. | **YES** | — |

### 1.7 Usermode agent / pipe / stub conflation

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 45 | `eac_usermode_<Random>.dll` = b.dll | "**Manual-Mapped Runtime Agent (`C:\Windows\System32\eac_usermode_<Random>.dll`):** Dropped and **manual-mapped** into the protected game process by `EasyAntiCheat_EOS.exe` (no `PEB->Ldr` entry). Driven by **EOS SDK lifecycle exports** rather than `DllMain`: `EOS_AntiCheatClient_BeginSession` initializes integrity checks … spawns **7 worker threads**" (`docs/05_Usermode_Agent_EOS_and_Protocol.md:15-27`); also rolled into "b.dll (Manual-Mapped) … ~24 MiB" (`docs/06_Complete_Detection_Catalog_and_Flows.md:491`) | Internal splits these into **two distinct binaries**: `b.dll` = `EasyAntiCheat_EOS.dll` (24,245,760 B, manual-mapped payload, 5 ordinal exports, 0 imports) **and** `eac_usermode_<13-digit-random>.dll` = a **21,432-byte inline-hook stub** in `C:\Windows\System32\`, SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`, signed by EasyAntiCheat Oy, 29 pdata funcs, DllMain at `0x180001b28`, zero exports, that **inline-hooks 8 Nt* virtual-memory APIs** (`NtAllocateVirtualMemory`, `NtReadVirtualMemory`, `NtWriteVirtualMemory`, `NtProtectVirtualMemory`, `NtQueryVirtualMemory`, `NtFreeVirtualMemory`, `NtFlushVirtualMemory`, `NtSetInformationVirtualMemory`), reports events to the driver via `\\.\EasyAntiCheat_EOS` IOCTL with override-on-return semantics, and per the project handoff is **injected into `lsass.exe`** (`EAC_USERMODE_STUB_ANALYSIS.md:1-90`). | **NO (important contradiction)** | **Resolution needed.** UC conflates two distinct binaries into one. Internal's byte evidence is unambiguous (SHA-256, size, section layout, signer, 29 pdata funcs). UC's "~24 MiB … 7 worker threads" describes b.dll, not the System32 stub. UC should correct `docs/05_…:15-16` and `docs/06_…:491`. Internal `EAC_USERMODE_STUB_ANALYSIS.md` is the authoritative source. |
| 46 | 7 workers inside b.dll | Lists `scan_worker` / `pipe_worker` / `telemetry_worker` / `integrity_worker` / `input_worker` / `capture_worker` / `env_worker` with cadence per worker (`docs/05_Usermode_Agent_EOS_and_Protocol.md:19-27`) | Internal has `BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md` + `BDLL_*_CHAINS_*.md` but does not persist the 7-worker enumeration at this level. | **UC-ONLY (enumeration)** | **PULL IN** (pending verification). Treat as inference that needs a static-trace or runtime confirmation; internal has not yet walked the 7 worker threads out of b.dll. |
| 47 | Named-pipe protocol | "`\\.\pipe\EasyAntiCheat_<session-guid>`; Mode: `PIPE_TYPE_MESSAGE \| PIPE_READMODE_MESSAGE \| PIPE_REJECT_REMOTE_CLIENTS`, overlapped I/O; 16-byte header `{magic='EACP', opcode, flags, payloadLen, crc32}`; AES-128/256-GCM 12-byte nonce + 16-byte tag; 5-step handshake HELLO→WELCOME→AUTH→AUTH_OK/FAIL→CONFIG" (`docs/05_Usermode_Agent_EOS_and_Protocol.md:43-65`) | Internal: pipe + envelope documented in `EAC_IPC_ARCHITECTURE_CRACKED.md`; no field layout, no `'EACP'` magic. Byte-verified: `b'EACP'` ASCII search returns **0 hits** in `driver`, `bdll`, `adll`, `svc` — the magic, if real, must be stack-built or run-time derived. | **PARTIAL** — UC adds structure; internal cannot confirm the magic byte-level. | Mark the pipe-frame layout as **inferred** until a live capture is available. Internal's byte-grep rules out literal `'EACP'` in any shipped PE — consistent with the strings being stack-built. T2 (`fortnite-ac-reversal-main`) has a different frame-header order (`{len,seq,opcode,flags,crc32}`); the two external trees disagree. Live capture required. |
| 48 | Opcode set (Agent→Launcher, Launcher→Agent) | Lists `HEARTBEAT`, `REPORT_FLAG`, `REPORT_MODULE_LIST`, `REPORT_VAD`, `REPORT_DRIVERS`, `REPORT_CALLBACKS`, `REPORT_SCREENSHOT`, `REPORT_INPUT_STATS`, `REPORT_ENV_DRIFT`, `PIPE_LOG`, `BAIL`, `RULES_UPDATE`, `REQUEST_SCAN`, `REQUEST_SCREENSHOT`, `KICK`, `HARD_KILL`, `REMOTE_MODULE_LOAD` (`docs/05_Usermode_Agent_EOS_and_Protocol.md:67-68`) | Internal: not persisted at this enumeration level. | **UC-ONLY (inferred)** | Treat as inference. The opcode names are plausible labels but no byte-verified mapping exists. |

### 1.8 Service, SDK, settings, telemetry

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 49 | 57 `EOS_AntiCheat*` exports in EOSSDK | "Exports 57 `EOS_AntiCheat*` functions (ordinals 27..81, 634..635)" (`README.md:80`, `docs/05_Usermode_Agent_EOS_and_Protocol.md:89-93`) | Internal: AI_STATE `§5dq: 67 public EOS_AntiCheat_* API names`; `EOSSDK_ANTICHEAT_REAL_FIRE_HUNT.md` + related dossiers. Byte-verified a representative sample in `STRING_CORPUS_eossdk.txt`: `EOS_AntiCheatClient_BeginSession` (11 hits), `EOS_AntiCheatClient_EndSession` (5), `EOS_AntiCheatClient_PollStatus` (3), `EOS_AntiCheatClient_RegisterPeer` (10), `EOS_Platform_GetAntiCheatClientInterface` (2), `EOS_Platform_GetAntiCheatServerInterface` (2). | **PARTIAL** — 57 vs 67 count discrepancy. | Re-dump EOSSDK exports and reconcile 57 vs 67. UC's 57 may be only `EOS_AntiCheatClient_*` + `EOS_AntiCheatServer_*`; internal's 67 may include `EOS_AntiCheatCommon_*` and `EOS_Platform_*`. |
| 50 | 24 `AntiCheat.*` telemetry event names | Full list of 24 (`docs/01_Boot_and_IPC_Architecture.md:114-116`) | `SVC_ANTICHEAT_EVENT_NAMES.md`, `SVC_FULL_EVENT_SCHEMA.md`; AI_STATE §5dl + §5dn. Byte-verified: **24/24 UC event names present as ASCII in svc** (0 missing). | **YES** | — |
| 51 | 25 `ErrRpt_*` values | Full list of 25 (`docs/01_Boot_and_IPC_Architecture.md:100-101`) | `DETECTION_registry_watchlist.md`. Byte-verified: **25/25 UC ErrRpt_ names present as UTF-16 in svc** (distinct count = 25, matches UC). Resolves G012's "T1=25, T2=23" ambiguity in favour of T1. | **YES** | — |
| 52 | Telemetry endpoints | "`https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service`" + "`https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat`" (`docs/01_Boot_and_IPC_Architecture.md:109-111`) | Byte-verified on svc: all literal fragments present (`api.epicgames.dev`, `datarouter.ol.epicgames.com`, `AppVersion=1.0.0`, `AppEnvironment=Production`, `UploadType=sdkevents`, `UploadType=eteventstream`, `EOSSDK.AntiCheatExt.Service`, `easyanticheat`). | **YES** | — |
| 53 | Service CLI verbs | `install / uninstall / repair / qa-factory-reset / verify-installation / verify-and-install` (`docs/01_Boot_and_IPC_Architecture.md:91-96`) | Internal `AI_STATE.md:139` "svc = 6-verb installer" matches count 6 and the same verbs (§5dp). | **YES** | — |
| 54 | TPM handle `0x810eac00` | "`TPM2_GetCapability` (`TPM_CAP_HANDLES`, handle `0x810eac00`) and `TPM2_ReadPublic` (`0x810eac00`)" (`docs/01_Boot_and_IPC_Architecture.md:104`) | Byte-verified: literal `0x810EAC00` little-endian 32-bit **not** in svc .rdata — either stack-constructed, re-assembled per call, or encoded in a tbs.dll wrapper. UC's claim is plausible but not byte-provable from static svc inspection; needs dynamic trace. | **PARTIAL (inference)** | Mark as **inferred** until dynamic trace. |
| 55 | tbs.dll + TpmCoreProvisioning.dll | Service imports both (`docs/01_Boot_and_IPC_Architecture.md:104`) | Byte-verified svc strings: `tbs.dll` (1 ASCII + 1 UTF-16), `TpmCoreProvisioning.dll` (1 UTF-16). | **YES** | — |

### 1.9 Detection catalog + memory region matrix (doc 06)

| # | Topic | UC claim | Internal claim | Agree? | Merge |
|---|---|---|---|---|---|
| 56 | Severity + flag-ID taxonomy | 4 severities (0/1/2/3), 14 flag prefixes `0x10xx..0x1Dxx` with family names (`docs/06_Complete_Detection_Catalog_and_Flows.md:52-67`) | Internal partial (`DETECTION_CATEGORY_TO_EVENT.md`, `DETECTION_trigger_to_event_xref.md`). | **UC-ONLY (unified)** | **PULL IN**. UC's unified severity+flag-prefix table is a cleaner reference than internal's scattered per-category dossiers. |
| 57 | 14-row injection detection matrix | Reflective DLL / manual-map / hollowing / doppelgänging / herpaderping / phantom DLL / early-bird APC / atom bombing / COM hijack / shadow-mapping / thread hijack / ghost writing / mapped-file injection (`docs/06_Complete_Detection_Catalog_and_Flows.md:198-215`) | Internal: `DETECTION_injection_prevention.md` exists but less structured. | **UC-ONLY (matrix)** | **PULL IN** the 14-row matrix. Treat each row as inference unless internal has independent byte evidence (several do — VAD/Ldr diff, ETW-TI). |
| 58 | `pbrules.bin` section-ID catalog | 9 section IDs with target-and-match-key mapping (`docs/06_Complete_Detection_Catalog_and_Flows.md:402-410`) | Internal doesn't catalog pbrules at this granularity. | **UC-ONLY** | **PULL IN**. Record as inference (no byte evidence; the rules blob is server-pushed and encrypted). |
| 59 | 11.1 self-integrity memory map | VA/size/role table for `.text/.rdata/.data/Sec6/Sec7/.pdata` of the predecessor driver + a.dll + b.dll + svc + IPC region (`docs/06_Complete_Detection_Catalog_and_Flows.md:472-493`) | Internal has per-section coverage spread across dossiers. | **UC-ONLY (unified)** | **PULL IN** the unified matrix structure; re-derive VAs for Nov-17 build. Note: `eac_usermode_<Random>.dll` = `b.dll` conflation (#45) appears on `docs/06…:483,491` — correct on pull-in. |
| 60 | 11.4 physical-memory region matrix | SMBIOS/ACPI/ECAM/TPM/NVMe/GPU/Hypervisor-EPT access-path matrix (`docs/06_Complete_Detection_Catalog_and_Flows.md:549-557`) | Internal has partial (`DETECTION_hardware_fingerprint.md`). | **UC-ONLY (unified)** | **PULL IN** matrix shape; keep internal's per-vector detail. |
| 61 | 8-tier enforcement ladder | Kick / Soft Ban / Shadow Ban / Account HB / Platform HB / HWID Ban / IP Ban / Payment Ban (`docs/06_Complete_Detection_Catalog_and_Flows.md:414-423`) | Internal not pinned. | **UC-ONLY** | Treat as **inference** — no byte evidence in shipped binaries. Server-side policy. |

---

## 2. Instant pull-in candidates (where UC is MORE detailed than internal)

Ranked by value × actionability:

1. **Row 28 — CmRegisterCallbackEx 25-subkey block list** (`docs/03_…:89-95`): byte-exact persistence/hijack block set with native + `WOW6432Node` variants. Internal has 11 subkey helpers; UC lists 25.
2. **Row 29 — `RequireSignedAppInit_DLLs` synthesis table** (`docs/03_…:101-107`): byte-exact 3-row buffer-length-to-status table. Internal lacks the exact table.
3. **Row 38 — `.eac` decryption algorithm (actual Python code)** (`scripts/unpacking/unpack_eac.py:12-21`): position-dependent linear cipher `b[n-1] += 3-3n; b[i] += -3i - b[i+1]; b[0] -= b[1]`. Internal has not published the algorithm.
4. **Row 42 — Pre-flight tool blacklist (30 strings)** (`docs/05_…:33-38`): every string byte-verified present in packed `a.dll`. Internal has partial coverage.
5. **Row 43 — TLS 1.2 cipher-suite / curve fingerprint in a.dll** (`docs/05_…:57`): internal lacks TLS stack fingerprint.
6. **Row 32 — Bugcheck Reason-2 behavioural narrative** (paging self-map + CR3 reload) (`docs/03_…:128`): internal has VAs, not behaviour.
7. **Row 20 — ETW-TI provider GUID literal `{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}`** (`docs/03_…:126`): byte-verified in current driver; internal hadn't pinned the literal.
8. **Row 33-36 — Hardware-primitive counts split `.text` vs Section 7**: 27+83 CPUID, 23+566 RDTSC, 24+150 RDMSR, 23+702 INVD, 64+5 MOV CRx, 12+1259 MOV DRx, 22+127 SIDT/SGDT, 0+24 VMCALL (`docs/04_…:11-23`). Internal has aggregate counts; UC has the split by section.
9. **Row 56 — Unified severity + 14-flag-prefix taxonomy table** (`docs/06_…:52-67`): clean reference internal lacks.
10. **Row 57 — 14-row injection detection matrix** (`docs/06_…:198-215`): clean reference to merge with internal `DETECTION_injection_prevention.md`.
11. **Row 59-60 — UC doc 06 §11.1 / §11.4 memory-region matrices**: unified reference layout.
12. **Row 24-26 — Callback behavioural details**: pre-create veto (`STATUS_ACCESS_DENIED`), `[record+0x4e8]` thread cmpxchg, `ImageInfo.Properties & 0x400 → FileObject+0x28`.
13. **UC's unicorn-engine driver emulation pipeline** (`scripts/emulation/*.py`): 2,753-LoC Python tooling that complements internal's Triton/miasm/z3 pipeline. Not a direct port but a reusable alternative path for `DriverEntry` initializer replay.
14. **Row 51 — 25 `ErrRpt_*` names** (byte-verified 25/25 in svc): settles G012's "T1=25 vs T2=23" ambiguity in favour of T1.

---

## 3. Contradictions requiring resolution

1. **Row 11 — SplitMix64 `0xbf58476d1ce4e5b9` × 1,174 (UC)** vs **MurmurHash3 fmix64 `0xFF51AFD7ED558CCD` × 1,176 (internal + T2 + my byte-pass)**. UC is wrong. Byte-pass: `0xBF58476D1CE4E5B9` = 1 hit, `0xFF51AFD7ED558CCD` = 1,176 hits on current driver. UC should correct `README.md:76-77` and `docs/02_Driver_Obfuscation_and_Devirt.md:66`.
2. **Row 22-23 — Ob strips VM_READ etc. (UC)** vs **IDENTITY no strip (internal `CORRECTIONS.md:86-99`)**. Internal has direct disassembly of `0x1400ea9b9` (pre) and `0x1400ebd81` (post) that proves no `DesiredAccess &= ~mask`; UC repeats the pre-EOS folklore. Resolution: re-verify current-build callbacks; if internal holds, UC's `docs/03_…:78-79` + `docs/06_…:306-307` need a correction PR. (This is also flagged in `EXTERNAL_TREES_RECONCILIATION.md:150-151` and `§5.1`.)
3. **Row 45 — `eac_usermode_<Random>.dll` == `b.dll` (UC)** vs **two distinct binaries (internal `EAC_USERMODE_STUB_ANALYSIS.md`)**. UC conflates the 21,432-byte System32 hook stub (SHA-256 `052C169C…7112`, 29 pdata funcs, 0 exports, DllMain-driven) with the 24-MiB manual-map payload `b.dll`. Internal's byte evidence is unambiguous. UC should split `docs/05_…:15-16` and `docs/06_…:483,491` into two rows.
4. **Row 47 — Pipe frame magic `'EACP'`** vs **0 hits across all PE bytes**. UC's `'EACP'` 4-byte magic is not present as a literal in any shipped binary; must be stack-built or run-time derived. Also, T2 (`fortnite-ac-reversal-main`) proposes a different frame-header layout (`{len,seq,opcode,flags,crc32}`). Resolution: live pipe capture is the only way to adjudicate.
5. **Row 49 — 57 EOSSDK AntiCheat exports (UC)** vs **67 (internal §5dq)**. Reconcile export namespace coverage (`Client_*` + `Server_*` + `Common_*` + `Platform_*`). Likely a counting-scope difference.
6. **Row 1 + Row 8 + Row 13 — Predecessor-vs-current build VA mismatches**. These are not contradictions per se; UC describes v3.2.0.0 (39,930,520 B), internal describes Nov-17 (46,171,808 B). Every absolute VA in UC that targets `.text` or `.rdata` is shifted; structural claims carry over. Flag build-gap in any internal consolidation.

---

## 4. Where internal is stronger than UC

1. **Ob callbacks — byte-disassembly evidence** that disproves the strip folklore (`CORRECTIONS.md:86-99`, `DRIVER_DETECTION_CALLBACKS.md:36-37`, VAs `0x1400ea9b9` / `0x1400ebd81`).
2. **`eac_usermode_<random>.dll` stub** — SHA-256 + 8-hook inventory + trampoline disassembly + IOCTL communication model to driver (`EAC_USERMODE_STUB_ANALYSIS.md:1-150`). UC never names this binary correctly.
3. **FLT_REGISTRATION signature-shape scan** — proof that the static import table carries 1 FLT_REGISTRATION-shaped struct (at `0x1402ceaa8`) with every callback NULL; the actual FLT op registration is built at runtime (`DRIVER_FLTREGFILTER_CALLBACKS.md:38-77`). Internal shows that even "FLT op intercepts rename/link/section" is a runtime-only fact — not statically byte-provable.
4. **Dual-personality VMP dispatcher** (9,191 vs 2,865 handler pools at `0x14038d063` / `0x14038d2b0`, dispatchers at `0x14038d576` / `0x14038f00f`) (`CORRECTIONS.md:35-48`). UC describes one cage; internal shows two.
5. **K1/K2/K3 alt-pool structural taxonomy** across 9,566 handlers (`VMP_ALT_K_SEMANTIC_CLASSIFY.md:1-180`). UC has no equivalent.
6. **152+ byte-verified artefacts across §5a..§5dq** (`MASTER_VERIFICATION_STATUS.md`, `BYTE_VERIFIED_CLAIMS.md`): 625-chain devirt corpus + 17 VMP exception subtypes + 3 PUSH_MACHFRAME trap-resume trampolines (rootkit-class primitive in b.dll) + Oodle 2.6-2.8 statically linked + full dual-PKI architecture (DigiCert public + Epic private "Anti-Cheat Integrity CA1" 80-year root) + 113 launcher error sentences + 22 adll user-facing error messages. None of this appears in UC.

---

## 5. Byte-verification summary (this pass)

Run against current internal copies, `python -I verify_uc_claims.py` and
`verify_uc_claims_part2.py` in
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\`:

```
[driver sha256] 3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b
[driver size] 46,171,808 B
[driver import] FLTMGR.SYS ! FltRegisterFilter     (total imports = 1)
[driver ECS1]   2 hits
[driver RSA SPKI OID]   12 hits
[driver secp256r1 OID]  1 hit
[driver SplitMix64 0xBF58476D1CE4E5B9]  1 hit        <- UC claims 1,174; wrong
[driver fmix64 M1 0xFF51AFD7ED558CCD]   1,176 hits   <- internal + T2 correct
[driver fmix64 M2 0xC4CEB9FE1A85EC53]   0 hits
[driver Core.pdb]  1 hit
[driver LLD PDB.]  1 hit
[driver ETW-TI GUID {F4E1897C-...}]  1 hit (little-endian pack)
[driver 45 UC tags ASCII]  45/45 present
[driver 'EACP' ASCII]  0 hits  (also 0 in bdll/adll/svc)
[driver 'mov dx, 0xCF8']  0 hits  (confirms UC's "0 OUT 0xCF8")
[driver 'mov dx, 0xCFC']  0 hits

[svc 24 AntiCheat.* event names ASCII]  24/24 present
[svc 25 ErrRpt_ names UTF-16LE]  25/25 present (distinct)
[svc api.epicgames.dev ASCII]  1 hit
[svc datarouter.ol.epicgames.com ASCII]  1 hit
[svc UploadType=sdkevents ASCII]  1 hit
[svc UploadType=eteventstream ASCII]  1 hit
[svc EOSSDK.AntiCheatExt.Service ASCII]  1 hit
[svc 4 Global\\EasyAntiCheat_EOS* named objects UTF-16]  4/4 present
[svc TPM 0x810EAC00 LE32]  0 hits (UC claim unverifiable statically)

[adll packed] 46 launcher_error.* + 3 game_error.* + 4 setup_error.* ASCII keys
[adll packed] 30/30 UC pre-flight tool blacklist strings present
[adll packed] TLS-ECDHE-RSA-WITH-AES-128-GCM-SHA256  1 hit
[adll packed] TLS-ECDHE-RSA-WITH-AES-256-GCM-SHA384  1 hit
[adll packed] secp256r1 / secp384r1 / secp521r1 / brainpoolP{256,384,512}r1  all present
[adll packed] Kraken / Mermaid / Selkie / Leviathan / Hydra  all present (Oodle codecs)
[adll packed, structural]  MZ header at 0, 'This program' DOS stub present

[bdll] 'EACP' / 'BeginSession' / 'DeviceIoControl' / 'NtMapViewOfSection'
       all 0 hits — consistent with stack-built strings in manual-map payload

[UC scripts/output/unpacked_dll_strings.txt]  659 lines — matches UC's "659 strings" claim
```

---

## 6. Build-gap caveat for any merge

Every numeric claim in UC's docs that pins a `.text` / `.rdata` VA was measured
against `EasyAntiCheat_EOS.sys` v3.2.0.0 (`39,930,520 B`, PE ts `2026-11-11 08:25:16 UTC`).
The current internal binary is Nov-17-2026 cycle (`46,171,808 B`, sha256
`3eabcfe9…5d2b`). Image B grew from `0x22d9000` (~34.8 MiB) to `0x28b9000`
(~41.7 MiB) across that cycle — UC's Section-7 VA range
(`0x140379000..0x142652000`) is off by ~6.5 MiB vs the current unnamed
monster section at `0x14038d000..0x142c46000` (`EXTERNAL_TREES_RECONCILIATION.md:113`).

When pulling UC claims into internal, each VA-anchored claim should be
re-derived against the current driver before promotion from "inferred" to
"byte-verified".

---

## 7. Follow-ups

1. Re-run UC's `scripts/unpacking/unpack_eac.py` cipher against our on-disk
   packed `EasyAntiCheat.packed (1).dll` to see if the position-dependent
   linear cipher (`b[n-1] += 3-3n`) recovers a valid PE.
2. Verify UC's Row-22/23 Ob-strip claim by re-disassembling the current
   build's pre/post callbacks (whatever VAs they land at in the Nov-17 build).
3. Rebuild UC's `45-tag manifest` VA + the 12 RSA-pubkey VAs + the 2 ECS1
   VAs against the current driver; the 45 tag ASCII strings are already
   all present (byte-verified), so the manifest is still shipping.
4. Diff UC's `scripts/output/unpacked_dll_strings.txt` (659 lines, predecessor)
   against our best current a.dll unpack to see how many strings rotated.
5. Reconcile 57 vs 67 EOSSDK AntiCheat exports by dumping every export whose
   name begins with `EOS_AntiCheat`.
6. Live pipe capture to adjudicate UC-T1 vs T2 frame-header field order.

---

## 8. File manifest

- `C:\Users\user\Downloads\eac\UC_SIBLING_REPO_CROSSCHECK.md` — this file.
- Byte-verification scripts:
  - `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\verify_uc_claims.py`
  - `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\verify_uc_claims_part2.py`
- UC tree root: `C:\Users\user\Downloads\eac\more ac\eac-eos-fortnite-analysis-main_[unknowncheats.me]_\eac-eos-fortnite-analysis-main\`
- Prior partial reconciliation (T1 + T2 together): `C:\Users\user\Downloads\eac\EXTERNAL_TREES_RECONCILIATION.md`.
