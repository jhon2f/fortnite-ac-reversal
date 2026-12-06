# Section 01: Core Architecture

Comprehensive extraction from the 31 EAC-EOS reverse-engineering files listed in the prompt. Every claim below is lifted verbatim from a dossier under `C:\Users\user\Downloads\eac\`; no inferences are added beyond what the dossiers themselves assert. Where dossiers disagree, both numbers are shown and the AUDIT-note reconciliation (2026-12-03 / 2026-12-04) is used as the authoritative value.

---

## Headlines

Numeric totals reconciled across `__README_START_HERE.md`, `_THE_MASTER_FILE.md`, `_FINAL_STATUS.md`, `_SESSION_TOTALS.md`, `MASTER_INDEX.md`, `FINAL_SYNTHESIS.md`, `SESSION_FINAL_ARCHITECTURE_SUMMARY.md`.

- **Root corpus**: `595 root .md dossiers (~2.6 GB)`, full tree **172,529 files / ~23 GB** (reconciled 2026-12-03; earlier figures of "596/618 files, 122 MB" are stale snapshots).
- **Functions enumerated across 4 binaries**: **14,421**
  - driver (x86-64): 5,602 (462 clusters)
  - b.dll (x86-64): 2,894 (622 clusters)
  - a.dll (x86-64): 689 (300 clusters)
  - svc (I386 32-bit): 5,236 (2,420 clusters)
- **Adversarially-confirmed cluster semantic labels**: **104** (was 83; reconciled 2026-12-03 — see `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md`).
- **Functions inheriting confirmed labels (signature match)**: **6,076 (42.1%)** (was 5,481 / 38.0%).
- **VMENTER sites in driver**: **12,056** total — **9,191 primary + 2,865 alternate**.
- **Per-handler key constants extracted**: **27,192** (K1 + K2 + K3).
- **Unique K3 constants (≈ VM operation count)**: **4,877**.
- **VM-state field slots (r12+offset)**: **77**.
- **Total VM-state accesses in VMP section**: **39,332**.
- **Handler-exit signature classes**: **73**.
- **VMENTER pre-call patterns**: **368** (top one covers 90.6%).
- **Inline-obf pointer-arith sites (3 virtualized PEs)**: **23,315**.
- **Direct syscall sites in b.dll**: **106** (55 unique XOR constants); 265 total `0F 05` bytes (106 in main `.text`, 131 in a second unnamed exec section, 28 false-positives in `.rdata`).
- **Byte-identical function pairs across binaries**: **103**.
- **64-bit obf constants shared between b.dll + a.dll**: **4,769**.
- **xxHash64 primes present in b.dll**: 5.
- **MurmurHash3 fmix sites (driver)**: 802 (`FINAL_SYNTHESIS.md` layer table) — alternative count 1,176 is also cited in `ARCHITECTURAL_FACTS.md` / `THE_NARRATIVE.md` for hash-dispatch sites using fmix64 constant `0xFF51AFD7ED558CCD`.
- **SHA-NI instruction sites**: 7 / 33 / 64 (a / b / driver).
- **IAT symbols used across all 4 binaries**: 219 unique; 23 shared between ≥2 binaries.
- **Plaintext strings in svc .text**: 835 unique.
- **Mystery 64-bit obf constants (all-binary shared)**: 20.
- **Unique 64-bit obf constants in extended tree**: **997,132** (734k high-entropy obf multipliers, 989k total uses).
- **Total `movabs imm64` occurrences across 3 virtualized binaries**: **1,490,613**.
- **Instructions byte-verified (MASTER_INDEX)**: **83,781,172+**.
- **VM handlers classified (100%)**: **23,055** (structural/statistical, not per-handler manual semantics).
- **VMENTER chains executed end-to-end (100%)**: **14,845** (9,191 driver + 5,025 bdll + 629 adll).
- **Chains empirically verified as hash**: **14,726 (99.2%)**.
- **Workflow runs**: **3** (54+ agents, ~3.5M+ tokens combined).
- **18,324 byte-verified VMP handlers** across all binaries (handler-template variant totals in `SESSION_FINAL_ARCHITECTURE_SUMMARY.md`: A=10,752 + B=6,018 + D=772 + a.dll=782).
- **18,844 VMENTER call sites** grand total (driver 9,191+2,865; bdll 5,025+1,093; adll 629+41).
- **svc.exe deep subset**: 1,341 functions fully disassembled + semantically classified (strict-boundary subset of the 5,236 full prologue-scan census).

---

## Binary overview

### Canonical 4-binary table (byte-verified: `_THE_MASTER_FILE.md`, `SESSION_FINAL_ARCHITECTURE_SUMMARY.md`)

| Binary | On-disk file | Machine | Size | Fns | IAT | Scheme |
|---|---|---|---|---|---|---|
| **driver** | `EasyAntiCheat_EOS.sys` | x86-64 (0x8664) | 46 MB | 5,602 | **1** (`FLTMGR!FltRegisterFilter`) | Hash-dispatched + VMP |
| **b.dll** | `EasyAntiCheat_EOS.dll` | x86-64 (0x8664) | 24 MB | 2,894 | **0** | Direct syscalls + hash-dispatched |
| **a.dll** | `EasyAntiCheat.packed (1).dll` | x86-64 (0x8664) | 36 MB | 689 | **31** | Standard IAT + VMP |
| **svc** | `EasyAntiCheat_EOS.exe` | **I386 32-bit** (0x14c) | 1 MB | 5,236 | **245** (215 used) | Standard IAT + runtime linking |

### Full 6-PE inventory (`EAC_FULL_ANALYSIS_FINAL.md` Table §1)

| Role | File | Internal name | Signed | Imports | Exports | Linker |
|---|---|---|---|---|---|---|
| driver | `EasyAntiCheat_EOS.sys` | `Core.pdb` | Epic + DigiCert + MS WHQL | 1 | 0 | LLVM lld-link |
| a.dll | `EasyAntiCheat.packed (1).dll` | `a.dll` | Epic | 31 (KERNEL32 24 + ADVAPI32 7) | 5 (`a,b,c,d,e`) | LLVM lld-link |
| b.dll | `EasyAntiCheat_EOS.dll` | `b.dll` | **UNSIGNED** | 0 | 5 ordinal-only | LLVM lld-link |
| svc | `EasyAntiCheat_EOS.exe` | `EasyAntiCheat_EOS_Setup.pdb` | Epic | 245 across 9 DLLs | 0 | LLVM lld-link (32-bit) |
| launcher | `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `start_protected_game.pdb` | Epic | 419 | 0 | LLVM lld-link |
| eossdk | `EOSSDK-Win64-Shipping.dll` | `EOSSDK-Win64-Shipping.pdb` | Epic | 536 | 1,086 | **MSVC** VC2022 build 36260 (POGO + LTCG + VC_FEATURE) |

### SHA-256 identities (`EAC_FULL_ANALYSIS_FINAL.md`, `EAC_VERSION_TIMELINE_AND_INSTALLATION.md`)

| File | Size (bytes) | SHA-256 |
|---|---|---|
| EasyAntiCheat_EOS.sys | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| EasyAntiCheat.packed (1).dll | 36,403,128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` |
| EasyAntiCheat_EOS.dll | 24,245,760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` |
| EasyAntiCheat_EOS.exe (installed svc 1.5.9) | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |
| Fortnite-bundled Setup.exe (1.5.3) | 985,896 | `b8f03456...4c901f6` |

### IAT scheme

| Binary | Import Dir | Delay Import | IAT | Resolved imports | Notes |
|---|---|---|---|---|---|
| b.dll | `0x0 / 0x0` | `0x0 / 0x0` | `0x0 / 0x0` | **0** | No IAT at all; 106 direct syscalls + 1,390 splitmix64-m2 obf sites |
| driver | `0x31de40 / 0x28` | `0x0 / 0x0` | `0x31de78 / 0x10` | **1** | `FltRegisterFilter` at IAT `0x14031de78` hint `0xB2`; MinaMeow reports it is itself unused (hash-resolved) |
| a.dll | `0x100964 / 0x3c` | `0x0 / 0x0` | `0x100aa8 / 0x108` | **31** | Minimal manual-map scaffolding + launcher pre-flight |
| svc | `0xcba6c / 0xc8` | `0x0 / 0x0` | `0xcbf2c / 0x3f8` | **245** | Normal usermode service (no runtime import obf) |

### PE / section posture (`EAC_FULL_ANALYSIS_FINAL.md` §1, `_THE_MASTER_FILE.md`, `EAC_DEVIRT_DOSSIER.md`)

- **Driver `Core.pdb`**: PE timestamp `2026-11-17 05:36:29 UTC`; RSDS GUID bytes literally spell `LLD PDB.`; Age=1.
- **Driver 45-tag manifest** at file offset `0x303530` (dense 180-byte array): `ClfC ClfI ClfO Clfs CM11-32 CMAl CMCa CMSb CMSc Cont Dcdd Devi EtwB UdMI Uref UsbC WDIs Wdog WfpC WfpS ViMm Nhfs Ntf0 NtFB NtFf NtFL Obtb PcSi Uswd Plcl ScCB SmBf SmMm SmMs`. 38th tag is `Obtb`.
- **FORCE_INTEGRITY**: driver only. **CFG**: launcher (5,759 targets) + svc (758 targets) populated; driver + eossdk declared-but-empty. **SafeSEH**: svc only. **W+X sections**: zero anywhere in EAC. **TLS directories**: all four Epic PEs have `TLS DataDirectory[9] == 0 / 0` → no scanner init via TLS.
- **Monster (VMP payload) sections** — `.text`-flag dropped from `0x60000020` → `0x68000000`; scanners filtering by CODE miss 64.6 MB of real executable.
  - Driver monster: `0x14038d000..0x142c46000` (~42 MB, backed by 4,589 qwords in `.rdata` @ `0x302640..0x30B5A8`).
  - b.dll monster: `0x180390000..0x181791000` (~20 MB).
  - a.dll monster: `0x18221a000..0x1822fd000` (~909 KB).
- **Section counts / ImageBase** (`SESSION_FINAL_ARCHITECTURE_SUMMARY.md`): driver 5 sec @ `0x140000000`; b.dll 4 sec @ `0x180000000`; a.dll 5 sec @ `0x180000000`; svc 7 sec @ `0x400000`.

---

## Architecture map

### Component chain (`EAC_IPC_ARCHITECTURE_CRACKED.md`, `EAC_MASTER_DOSSIER.md`, `THE_NARRATIVE.md`, `EAC_FULL_ANALYSIS_FINAL.md`)

```
[Epic cloud] api.epicgames.dev + datarouter.ol.epicgames.com + modules-cdn.eac-prod.on.epicgames.com
     |
     v
EasyAntiCheat_EOS.exe  (svc, 32-bit, LocalSystem, 245 imports)
  - TPM 2.0 (Tbsi_*, NCrypt), telemetry, libcurl + Schannel/pinned CA
  - creates Global\EasyAntiCheat_EOSBin (96 MiB section, driver at +0x1C)
  - signals Global\EasyAntiCheat_EOSEventDriver / EOSEventGame / EOSEventModule
     |
     v
EasyAntiCheat_EOS.sys  (driver, 46 MB, VMP, 1 static import)
  - Registers full kernel callback suite (Ps/Ob/Cm/Flt/BugCheck/DbgPrint)
  - 15 IOCTLs @ DeviceType=0x22, METHOD_NEITHER, FILE_ANY_ACCESS R/W on \Device\EasyAntiCheat_EOS
  - 2,837 unique (K,S) multiplier-dispatch pairs = 2,837 distinct ntoskrnl APIs
     |
FortniteClient-Win64-Shipping_EAC_EOS.exe  (launcher 5.2 MB)
  - DigiCert G4 trust anchor PEM embedded @ file 0x35e42c
  - Direct DeviceIoControl to driver + opens Global\ events
     |
Fortnite game  loads EOSSDK-Win64-Shipping.dll
     |
a.dll (36 MB, packed)
  - PE EntryPoint 0x1800545aa = VM dispatcher at DLL_PROCESS_ATTACH
  - Manual-maps b.dll from shared section via sub_18009BCAE (OpenEventW×3, OpenFileMappingW, MapViewOfFile)
  - Magic check *(DWORD*)mapped XOR r15d == 0x9B9BDCD5
     |
b.dll (24 MB, unsigned, manual-map only)
  - DllMain sub_18000A9EE is stub (xor eax,eax; ret) — fails LoadLibrary deliberately
  - 106 direct syscalls, 1,390 splitmix64-m2 sites, PEB walk for API resolution
  - 3 PUSH_MACHFRAME trap-resume trampolines in ord 3 vtable @ 0x18022dda0/b0/c0
```

### Dual VMProtect dispatcher architecture (`SESSION_FINAL_ARCHITECTURE_SUMMARY.md`, `EAC_DEVIRT_DOSSIER.md`, `_THE_MASTER_FILE.md`)

| Binary | Primary enter helper | Primary sites | Alt enter helper | Alt sites | Primary dispatcher | Alt dispatcher |
|---|---|---|---|---|---|---|
| driver | `0x14038d063` (270 B) | 9,191 | `0x14038d2b0` (267 B) | 2,865 | `0x14038d576` (`jmp rbx`) | `0x14038f00f` (`jmp rbx`) |
| b.dll | `0x180390136` | 5,025 | `0x1803902dd` | 1,093 | — | — |
| a.dll | `0x18221a000` | 629 | `0x18221a60e` | 41 | — | — |

- **VMP context base register**: `r12`, set by `lea r12, [rsp+8]` at the end of the enter helper. The context is the register-save stack frame.
- **Dispatch formula** (byte-verified for all 12 VM entries): `next_handler_va = ctx[0xc0] + new_VIP + per_handler_KEY3`.
- **Base slot per binary**: driver `[r12+0xc0]`, b.dll `[r12+0x50]`, a.dll `[r12+0x190]`.
- **Vector output slots**: driver primary `0x198` (77.5%), secondary `0x1a0` (8.7%), alt `0x1b0` (7.9%) + 11 minor; a.dll primary `0x198` (97.7%), `0x1a0` (1.8%), `0x1b0` (0.5%).
- **Alt dispatcher seed derivation** (`sub_14038d3bb`): `mov rax, 0xffffffffffc76aa2` (= −0x38955e) + `lea rbx, [retaddr+rax]`. AUDIT 2026-12-04: both seed subs derive base **`0x140003DC3`** (not the previously-reported `0x14004dcc3`; see `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`).
- **DriverEntry trace** (`SESSION_FINAL_ARCHITECTURE_SUMMARY.md`):
  - `0x14027c438` __main driver entry stub
  - `0x14027c408` `__security_init_cookie`
  - `0x14017d881` `jmp 0x14046e812`
  - `0x14046e812` `lea rsp, [rsp-0x1c0]`
  - `0x14046e81a` `call 0x14038d063`
  - `0x14046e81f` `movabs rax, 0x43dfaad29144ae98` (initial VIP seed)
  - `0x14046e835` `jmp 0x142517718` (first handler).
- **VM entry prologue skeleton (per `EAC_DEVIRT_DOSSIER.md`)**:
  ```
  lea rsp, [rsp - 0x1c0]         ; allocate 0x1c0-byte frame
  call <enter_helper>             ; 0x14038d063 / 0x180390136 / 0x18221a000
  movabs rax, <seed>              ; cryptographically-unique 64-bit VIP seed
  mov [r12], rax                  ; ctx[0] = VIP seed (overwrites return address)
  and rsp, -16; sub rsp, 8        ; align
  jmp <first_handler>
  ```
- **17 distinct VMP exception subtype values** at `[r12+0x190]`: positive `0x18, 0x30, 0x1027`; negative `-0x30, -0x48, -0x68, -0x78, -0x88, -0x98, -0xa8, -0xc8, -0xd8, -0x118, -0x168, -0x188, -0x208, -0x5c8`.
- **12 trampoline sites in `.text` → monster**:

  | Source (.text) | Target (monster) |
  |---|---|
  | `0x14000ad82` | `0x140421634` |
  | `0x14000b70a` | `0x14043d1b8` |
  | `0x14000e5ab` | `0x1403feec1` |
  | `0x14000ed4c` | `0x1403f96c4` |
  | `0x14000ef58` | `0x14040320f` |
  | `0x14000f3a2` | `0x1403c58b7` |
  | `0x14000f726` | `0x14048d793` |
  | `0x14000f7f5` | `0x140420445` |
  | `0x14000ffe0` | `0x14049504d` |
  | `0x14001001c` | `0x140499df5` |
  | `0x1400100ec` | `0x14044c66e` |
  | `0x1400102e8` | `0x14041aa62` |

- **Per-entry 4-tuples** (entry1 fully byte-recovered): VIP seed `0xf4648006a57cef8a`, KEY1 `0xc6d34d8891842cde`, KEY2 `0xb47f11b7af343e0d`, KEY3 `0x44c83270c9478d4f`.
- **VM handler statistics**: 12,056 prolog sites, 2,865 full exit trampolines, 195,427 `movabs rax, imm64` in monster, ~21,467 `jmp rax` + ~33,000 total indirect jumps across all registers, 103 unique last-6-mnemonic signatures.
- **Top-3 handler exit signatures** cover 73% (driver) / 82.33% (2,173 primary dispatcher handlers):
  1. `jmp→jmp→mov→call→lea→call` — ADD-family / stack-neutral — 1,258 (44%) / 900 (41.4%)
  2. `sub→jmp→mov→call→lea→call` — PUSH_IMM / PUSH_REG — 597 (21%) / 622 (28.6%)
  3. `mov→jmp→mov→call→lea→call` — POP_REG / MOV-to-vcontext — 232 (8%) / 267 (12.3%)
- **73 handler-exit signature classes** (long tail: port-I/O `in`, `wrmsr`, int-3 traps, `pause` spin-waits, width-specialized LOAD/STORE).
- **Top cluster label**: `0x14038f750` is the VMP handler body "pop operand, write result, jmp next-handler (rbp)" → **3,374 instances = 60.23% of entire driver**. Body:
  ```
  mov rbp, [r12+0x1a0]    ; next virtual-IP → rbp
  mov rax, [r12+0x190]    ; current operand slot ptr
  mov rbx, [r12+0x198]    ; vector result slot
  mov [rax], rbx          ; store result
  xor rbx, rbx
  mov [r12+0x198], rbx    ; zero vector slot
  mov [r12+0x190], rax    ; update operand slot
  jmp rbp                 ; transfer
  ```
- **VM context slots (`EAC_FULL_ANALYSIS_FINAL.md`, `EAC_DEVIRT_DOSSIER.md` §5)**:

  | Offset | Content |
  |---|---|
  | `[r12+0x00]` | VIP / seed install slot |
  | `[r12+0x08]` | saved RCX / rdi |
  | `[r12+0x10]` | RFLAGS |
  | `[r12+0x30]` | saved R8 |
  | `[r12+0x38]` | r8 |
  | `[r12+0x48]` | code_base / saved OLD R12 |
  | `[r12+0x50]` | saved R14 |
  | `[r12+0x78]` | rcx |
  | `[r12+0x80]` | rdx |
  | `[r12+0x88]` | saved RSI / r11 |
  | `[r12+0x98]` | RFLAGS packed |
  | `[r12+0xa0]` | r15 |
  | `[r12+0xb0]` | pre-entry RSP |
  | `[r12+0xb8]` | saved r14 (OS CONTEXT*) |
  | `[r12+0xc0]` | **HANDLER TABLE BASE** |
  | `[r12+0xe8]` | state slot |
  | `[r12+0xf0]` | rbx / saved R9 |
  | `[r12+0xf8]` | r12 input / saved RAX |
  | `[r12+0x100]` | saved R13 |
  | `[r12+0x108]` | saved R15 |
  | `[r12+0x110]` | saved R11 |
  | `[r12+0x118]` | xmm5 high |
  | `[r12+0x120]` | rsi |
  | `[r12+0x128]` | saved RBP |
  | `[r12+0x130]` | saved R10 |
  | `[r12+0x150]` | saved RBX |
  | `[r12+0x158]` | saved RDI |
  | `[r12+0x170]` | rax |
  | `[r12+0x178]` | rbp |
  | `[r12+0x190]` | **r10 / exception subtype tag** |
  | `[r12+0x198]` | next-handler return address |
  | `[r12+0x1A0]` | secondary metadata |
  | `[r12+0x1A8]` | tertiary metadata |

### IPC primitives & named kernel objects (`EAC_IPC_ARCHITECTURE_CRACKED.md`)

Byte-verified UTF-16LE plaintext in svc:
- `Global\EasyAntiCheat_EOSBin` — binary coordination event (96 MiB shared memory for driver image delivery; driver image at offset `+0x1C`)
- `Global\EasyAntiCheat_EOSEventDriver` — driver data available signal
- `Global\EasyAntiCheat_EOSEventGame` — game data available signal
- `Global\EasyAntiCheat_EOSEventModule` — module operations signal
- `EasyAntiCheatLauncherSemaphore` (ASCII, launcher-only) — single-instance guard

**Three distinct IOCTL channels** per `EAC_IPC_ARCHITECTURE_CRACKED.md`:
- Launcher ↔ driver: direct `DeviceIoControl` (fast path; launcher imports `CreateFileW` + `DeviceIoControl`)
- Launcher ↔ service: via `Global\` events + `EasyAntiCheatLauncherSemaphore`
- Service ↔ driver: direct `DeviceIoControl` (full control; service imports `CreateFileMappingW` + `MapViewOfFile`)

### Driver `\Device\EasyAntiCheat_EOS` IOCTL surface — 15 handlers in `0x22E0xx`

All 15 share `DeviceType=0x22` (FILE_DEVICE_UNKNOWN), `Method=3` (METHOD_NEITHER), `Access=3` (R+W). Top-level dispatcher stub at **`0x1400877C5`**, bespoke mixer around multiplier `0xFF51AFD7ED558CCD` (NOT `fmix64` — second canonical multiplier `0xC4CEB9FE1A85EC53` has zero occurrences).

| IOCTL | Handler RVA | Role | Confidence |
|---|---|---|---|
| `0x22E04B` | `0x576E6` | **SESSION_AUTH** (K1=`0x864A24965B9EFB16`, K2=`0x58217A2608B1D9B4`, K3=`0x7D138C06E585A82F`) | high |
| `0x22E00F` | `0xCA4A3` | **READ_MEM** (triad src ptr + length + dst via irp+0x70) | high |
| `0x22E01F` | `0xCB637` | GET_VAD (PID + flags + target VA) | medium |
| `0x22E067` | `0xCE12D` | SELF_CHECK (zeroes 4B status slot) | medium |
| `0x22E04F` | `0xCD26C` | CRL_UPDATE | low |
| `0x22E043` | inline | HWID_READ | low |
| `0x22E007` | `0xC79C0` | GET_MODULE_INFO | low |
| `0x22E017` | `0xCAEC2` | HASH_QUERY | low |
| `0x22E01B` | `0xCB391` | ENUM_HANDLES | low |
| `0x22E023` | `0xCC32F` | DRIVER_LIST | low |
| `0x22E053` | `0xCD4FA` | CALLBACK_DUMP | low |
| `0x22E05B` | `0xCD89E` | GET_VAD variant | low |
| `0x22E047` | `0xCC729` | PE section-header walker (statically-recoverable: XOR-keyed `MZ`/`PE\0\0` checks `0x823`, `0xE03AA258`, stride `0x28`) | — |
| `0x22E063` | `0xCDD2E` | state query (SELF_CHECK partner getter) | low |
| `0x22E06B` | `0xCE405` | session/handle release | low |

Three IOCTLs (`0x22E007`, `0x22E00F`, `0x22E017`) share one monolithic VMP function at `[0xC7788..0xCB129]` (14,753 bytes; `.pdata` entry 552; unwind `0x320F84`).

Gap-set IOCTLs with no handler edges: `{0x22E003, 0x22E00B, 0x22E013, 0x22E027, 0x22E02B, 0x22E02F, 0x22E033, 0x22E037, 0x22E03B, 0x22E03F, 0x22E057, 0x22E05F}`.

### Kernel callback inventory (`EAC_COMPLETE_DETECTION_MAP.md` §8, `EAC_MASTER_DOSSIER.md` §14)

| Primitive | Callback VA | Notes |
|---|---|---|
| `FltRegisterFilter` (sole IAT import) | IAT `0x14031de78`; thunk `0x14027c400` reached only via VMP | `IRP_MJ_CREATE` + `IRP_MJ_SET_INFORMATION` on FileInformationClass `{10, 11, 65, 72}` + `AcquireForSectionSynchronization` 8 MiB cap, 41-entry extension table |
| `PsSetCreateProcessNotifyRoutineEx` (slot 9, Ex ctx=2) | `0x14006787c` | — |
| `PsSetCreateThreadNotifyRoutine` (slot 2) | `0x140067f68` | per-thread `0x78`-byte record; publication at `[record+0x4e8]` via `lock cmpxchg` |
| `PsSetLoadImageNotifyRoutine` (slot 1) | `0x1400684c6` | parses final UTF-16 path component; rejects `:` or NUL; excludes `\drivers\` + 5 graphics-stack image names |
| `ObRegisterCallbacks` × 2 (altitude **327530**, ops=3 CREATE+DUPLICATE) | pre `0x1400ea9b9`, post `0x1400ebd81` | On `PsProcessType` + `PsThreadType`; **IDENTITY access-right transforms** (confirmed — NOT the rights-stripping of folklore) |
| `CmRegisterCallbackEx` (altitude 327530) | `0x140225088` | 11 subkey helpers: `AppCompatFlags`, SRP, `AppCompat`, `AeDebug`, IFEO, `SafeDllSearchMode`, `RequireSignedAppInit_DLLs`, `AppInit_DLLs`, `AutodialDLL`, `WinSock2\Parameters`, `Session Manager\AppCompatibility` (downgraded to "inferred" by gap-closing §24) |
| `KeBugCheckReasonCallback` × 2 (Reason=1, Reason=2) | `0x140058b45`, `0x1400a1120` | Reason=1 flush; Reason=2 anti-dump — scrubs driver pages from `KbCallbackSecondaryDumpData` |
| DbgPrint callback | — | anti-debug / anti-instrumentation |

Private 14-slot per-thread callback-context table: 14 records × `0x78` B each; centralizes correlated per-thread state across Ps/Ob/Cm/Flt callbacks.

### Hash-dispatch primitives

- **Driver**: 1,176 MurmurHash3 fmix64 constant `0xFF51AFD7ED558CCD` dispatch sites. Custom seed `0x08266e79a7b37da5` at driver RVA `0x9ea7`. **2,837 unique (K,S) multiplier pairs = 2,837 distinct ntoskrnl APIs**; 3,343 total resolver call sites (3,315 in `.text`, 28 in VMP payload). Backing pool at RVA `0x302640..0x30B5A8` = **4,589 qwords** (MinaMeow's community 4,590 within 1). Byte-signature:
  ```
  imul reg32, reg_id_d, K32    ; per-site multiplier
  xor  reg32, S32               ; per-site xor
  ...
  mov  rax, [pool_head + idx*8]
  call rax
  ```
- **b.dll**: zero IAT. 1,390–1,973 splitmix64-m2 pointer-obf sites. xxHash64 block at `0x18023f0b3..0x18023f668` (6 adjacent fns ~1.4 KB). FNV-1a-64 single site (prime + offset each appear once in `.rdata`). b.dll's **API hash scheme is CUSTOM** — fails FNV1a/djb2/smix/xxh/EAC-seed and 100+ community algorithms (0/29 blacklist, 0/259 API names on 9-scheme match).
- **a.dll**: pool at `0x1821d0500` (RVA `0x20cd500` in `.data`) is **not** a kernel-API resolver — 1,626 user-space-hi pointers at manual-map; 1,625 are INTRA-a.dll targets decoding as ASCII Oodle codec/level names (`Leviathan`, `Kraken`, `Mermaid`, `Selkie`, `Hydra`, `BitKnit`, `HyperFast1-4`, `Optimal1-5`). a.dll's `(K, S)` dispatcher is EAC's obf wrapper around Oodle entry points.

### b.dll syscall catalog

- 237 real syscalls (106 `.text` + 131 second exec section); 265 total `0F 05` bytes with 28 false-positives in `.rdata`/`.pdata`/`.data`.
- Per-site 4-coefficient arithmetic: `SSN = ((V·C1 ⊕ C2) · K) ⊕ (V·C3) ⊕ C4`, inline `imm32`-only (no `.rdata` table).
- V produced by Wyhash-style scrambler at enclosing fn entry — multiplier `0x94D049BB133111EB` appears exactly **1973 times**.
- K from encrypted indirect call: `target = [rip+disp] − [rsp+N]`. Byte-verified at site `0x180027410` → target qword `0x1802F68D0 = 0x496225683027be6a`.
- Taxonomy: **56 Pattern-A + 7 Pattern-B + 174 VMP-unresolvable = 237**. Mathematically proven: modinv of C1 exists → ≥ 2³¹ valid (V,K) pre-images per target SSN → static SSN recovery infeasible.
- Shared-constant groups: ≥ 49 distinct Nt* APIs; largest group 7 sites at `0x18008e768..0x18008fa31` sharing `C2=0xfa2598`, `C3-mul=0xa1b6ff0b`, `C4=0x2bc54cb8`, K-register `ebx`.

### bdll trap-resume trampolines (rootkit-class primitive, `EAC_FULL_ANALYSIS_FINAL.md` §3 + `EAC_MASTER_DOSSIER.md`)

bdll ord 3 vtable at `0x18022dda0 / 0x18022ddb0 / 0x18022ddc0`:
- `0x18022dda0` → VMP dispatcher `0x180228f6e` → VMP chain `0x1803d5cb4` — DR0 extract
- `0x18022ddb0` → VMP dispatcher `0x180228f9a` → VMP chain `0x18039e0d2` — `CONTEXT.Dr0` + subtype `0x1027`
- `0x18022ddc0` (cld prefix) → VMP dispatcher `0x180228ff5` → VMP chain `0x1803a0690` — `CONTEXT.Rdx` extract

Each reads saved `r14` as pointer to OS `_CONTEXT`, extracts `CONTEXT.Dr0` (offset `0x48`) / `CONTEXT.Rdx` (offset `0x88`), mutates `CONTEXT.ContextFlags` (offset `0x30`) — suppresses OS register restoration on trap resume (ARES 2024 cross-verified: EAC's **InstrumentationCallback + DR7-triggered detour** via `KPROCESS.InstrumentationCallback`).

### Crypto routine map (byte-precise RVAs via SHA-NI scan)

| Binary | Role | RVA extent | Size | SHA-NI insns |
|---|---|---|---|---|
| driver | SHA-1 impl | `0x14001c5fc..0x14001c8bb` | 703 B | 52 (sha1msg1×17, sha1msg2×15, sha1nexte×20) |
| driver | SHA-256 impl A | `0x1401737ce..0x1401741d6` | 2,568 B | 56 (sha256msg1×12, sha256msg2×12, sha256rnds2×32) |
| driver | SHA-256 impl B | `0x140243410..0x140243e05` | 2,549 B | 56 — differs from A by 0x13 bytes |
| b.dll | SHA-1 impl | `0x18000d322..0x18000d5e1` | 703 B | 52 |
| b.dll | SHA-256 impl | `0x1800d4ba4..0x1800d55aa` | 2,566 B | 56 |
| a.dll | SHA-1 impl | `0x1800a22aa..0x1800a3ac9` | 6,175 B | 52 (likely wrapped with X.509 chain-walk) |
| a.dll | SHA-256 | — | — | inside encrypted `.data` (materializes at runtime) |

**AES-NI scan**: ZERO `aesenc/aesdec/aeskeygenassist` across all static binaries → AES either inside VMP, software-SBOX-masked, or decrypted at runtime (mbedTLS cipher-suite strings present in a.dll + b.dll).

### Cold-boot sequence (`THE_NARRATIVE.md` §3)

1. **Service install** — `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS`; installer CLI verbs: `install`, `uninstall`, `verify-and-install`, `verify-installation`, `repair`, `qa-factory-reset`.
2. **Service starts** — svc.exe as LocalSystem; top hot helper `0x44C724` (490× inbound).
3. **Driver delivery** — service creates `Global\EasyAntiCheat_EOSBin` (96 MiB), writes signed+compressed driver at `+0x1C`, signals event. a.dll consumer `sub_18009BCAE` opens via `OpenFileMappingW` + `MapViewOfFile` + magic check.
4. **Driver registers kernel callbacks** — full suite (Ps/Ob/Cm/Flt/BugCheck/DbgPrint).
5. **TPM attestation** — svc imports `tbs.dll` + `ncrypt.dll`. TPM2 cmds `Create=0x153` (×1 @ `0x688fa`), `Load=0x157` (×3 @ `0x45c8e`), `Certify=0x148` (×1 @ `0x63a3e`). Persistent handle `0x810eac00` (low word "eac"). AIK at `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys\EacQuoteKey`. Only CC actually assembled is `TPM2_EvictControl=0x120` with `TPM_RH_OWNER` + `TPM_RS_PW` + priority `0xc8` + Locality 0. Attestation state at `HKLM\SYSTEM\...\EasyAntiCheat_EOS\Attestation` magic `0x1eac92f3`. 115-entry TPM_CC→handle-count table at `0x4b4d60` (entry 0 CC=`0x0144`=`TPM_CC_Startup`). TPM 2.0 required — version byte compared `== 2` at `0x433c26`.
6. **Game launches, a.dll loaded** — PE EntryPoint `0x1800545aa` runs at `DLL_PROCESS_ATTACH`.
7. **a.dll manual-maps b.dll** — orchestrator `0x18008F1B6` (30,718 B, 425 direct calls, 7 IAT imports) is top candidate for pre-flight pipeline. Correction V2: a.dll's 34 MB `.data` is **NOT** an encrypted payload — only 265,654 bytes diff vs on-disk (mostly BSS zeroing).
8. **b.dll scanner init** — NOT via TLS (no TLS directory, `DllMain` is stub). Runs via thread from a.dll `CreateThread` near `0x1800473A0` or explicit init ordinal.
9. **IPC: b.dll ↔ svc ↔ driver** — 15 IOCTLs in `0x22E0xx`.
10. **Telemetry pump** → Epic cloud (byte-verified plaintext URLs below).
11. **On exit/crash** — driver's `PsSetCreateProcessNotifyRoutineEx` exit path writes 8 `ErrRpt_GameCrash*` registry values: `GameState`, `GameCrashProductId`, `GameCrashPID`, `GameCrashCreateTime`, `GameCrashExitTime`, `GameCrashExitStatus`, `GameCrashInfo01`, `GameCrashInfo12`.

### Telemetry endpoints (byte-verified plaintext in svc)

- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service&SessionId=…`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId=…`
- `https://curl.haxx.se/docs/http-cookies.html` (libcurl cookie doc)
- `modules-cdn.eac-prod.on.epicgames.com` — CDN for driver + per-game module downloads.

**svc GUIDs** (Product/Sandbox/Deployment/Client Id tuple):
- `1f676c76-80e1-4239-95bb-83d0f6d0da78`
- `35138b9a-5d96-4fbd-8e2d-a2440225f93a`
- `4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38`
- `e2011457-1546-43c5-a5fe-008deee3d3f0`

Example Product ID byte-visible in svc: `95e760e6a6a447c28dc50db3e78d060f`.

**JSON POST body template** (byte-extracted in svc):
```json
{"Events":[{"EventName":"...","Source":"...","BuildTime":"...","ProductId":"...",
 "SandboxId":"...","DeploymentId":"...","OSName":"...","OSVer":"...","BuildId":...}]}
```
New field `DeploymentId` not in community traffic captures. User-Agents byte-extracted: `Easy Anti-Cheat EOS/1.0.0` (svc), `EasyAntiCheat-Client/1.0` (launcher), `Bootstrapper/2.0.0`. Internal version `Service/1.5.9`. GUID format: `%08x-%04x-%04x-%04x-%08x%04x`.

### Telemetry event catalog — 28 byte-verified names (`SESSION_SUMMARY_2026_11_24.md`)

- **AntiCheat.Error.*** (13 in svc): `Bugcheck`, `BugcheckDetailed`, `GameApplicationError`, `GameException`, `GameHardError`, `GameTrust`, `IntegrityViolation`, `Launch`, `NetworkProtocol`, `ServiceUpdateFailed`, `Theia`, `Undefined`, `ValidateError`.
- **AntiCheat.Warning.*** (4): `AbnormalShutdown`, `BadOSVersion`, `ChunkFailure`, `GameTerminationAbnormal`.
- **AntiCheat.Info.*** (6 svc): `DriverInitResult`, `DriverInitTime`, `DriverUnloadDuration`, `SandboxEventInfoFile`, `SandboxInfo`, `SandboxProcess`.
- **AntiCheat.Info.Bootstrapper*** (4 launcher): `BootstrapperDownloadPerf`, `BootstrapperGameWindowVisibilityCheckDuration`, `BootstrapperInitPerf`, `BootstrapperResult`.
- **AntiCheat.Generic.*** (1): `TestValue`.

Correction: `Theia` is an ERROR event, not a subsystem codename (§5dl).

### Oodle integration (`EAC_FULL_ANALYSIS_FINAL.md`, `SESSION_SUMMARY_2026_11_24.md` §4)

- **Oodle 2.6.x – 2.8.x** (circa 2018-2020, pre-Epic acquisition of RAD). Statically linked — zero `oo2core_X_` DLL export strings.
- Co-presence of Leviathan (≥ 2.6.0) + legacy LZA/LZNA/BitKnit/LZH/LZHLW/LZBLW/LZNIB (removed in 2.9.0, March 2021).
- Hits: driver 27, a.dll 28, b.dll 1.
- Purpose: a.dll Unreal `.pak` decompression; driver decompresses server-pushed anti-cheat rulesets + telemetry batches.

### Private PKI (`EAC_MASTER_DOSSIER.md` §13, `SESSION_SUMMARY_2026_11_24.md` §EPIC)

- **Root**: `Epic Games / Online Services / North Carolina / Anti-Cheat Integrity CA1` — **80-year validity 2020-07-02 → 2100-07-02**. Hash-pinned (SPKI SHA-256), NOT embedded as full cert.
- **Intermediate**: `Anti-Cheat Integrity Intermediate CA1` — 30-year 2020-07-15 → 2050-07-14. Embedded at **a.dll `0x000f4d50`**, **b.dll `0x002f46c0`** (1511-byte DER, serial prefix `f57160a5190e5908`).
- Signs: `game.bin` catalogues, server-pushed scanner modules, per-session attestation tokens.
- Scanner-owned CRL check (bypasses Windows CryptoAPI) — string `"EAC index certificate revoked"`.
- **Dual-PKI** — Epic's private AC-Integrity hierarchy runs in parallel with DigiCert public chain for OS Authenticode.
- **OS code-signing chain**: Root DigiCert Trusted Root G4 embedded in launcher at file `0x35e42c`; intermediate `DigiCertTrustedG4CodeSigningRSA4096SHA3842021CA1`; EV end-entity **Epic Games Inc.** (RSA-4096 + SHA-384; jurisdiction North Carolina, Cary; business reg D037527631; 2026-02-02 → 2029-02-01; serial `098C9339B51A60B6D52F36B70B5FAAA7`). Timestamp signer: 2026-11-17 05:44:02 UTC. Microsoft Windows Hardware Compatibility Publisher also embedded (WHQL).
- **Linux fallback trust anchor** — dev comment byte-shipped in launcher binary, ASCII SHA-256 pin:
  `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88` at launcher file `0x35e371`.
- **Module-sig override marker** (Wine/Linux): `$HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module` resolved via `WINEHOMEDIR` → `WINE_HOST_HOME` → `HOME`.
- Hard-fail string: `"Anti-cheat module signature validation failed."` @ VA `0x140416343`; override log at VA `0x14041722a`. Gatekeeper fn `0x140042be0`.
- Launcher runtime scan: `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS=2)` + `Process32First/Next` at `0x1400d0f50` matches `DS4Windows.exe` (xref `0x1400d0f6f`) and `InputMapper.exe` (xref `0x1400d0f7f`).
- **Backend kill-switch** string: `"Anti-cheat service disabled on backend."`.

### WinTrust GUIDs (wide, in driver)

- `00AAC56B-CD44-11D0` (WINTRUST_ACTION_GENERIC_VERIFY_V2) at wide offset `0x31c8e6`
- `F750E6C3-38EE-11D1` (DRIVER_ACTION_VERIFY) at wide offset `0x31c89c`
- WinVerifyTrust SHA-256 thumbprint for cert validation: `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`.

### Cross-binary code sharing

- **103 byte-identical function pairs** (`CROSS_BINARY_CODE_SHARING.md`). a.dll embeds 14+ driver functions starting a.dll `0x180001000` ↔ driver `0x140008360`.
- Triple-match constant `a5fc5b7549a6c016` (199 B) at driver `0x14027BE40`, b.dll `0x180291E30`, a.dll `0x1800E9380` — likely MSVC CRT intrinsic.

### Inline-obf layer summary (`THE_NARRATIVE.md` §2.3)

| Layer | a.dll | b.dll | driver | svc |
|---|---|---|---|---|
| VMP exit trampolines | 41 | 1,093 | 2,865 | — |
| Inline obf pointer-arith sites | 4,278 | 12,128 | 6,909 | — |
| SHA-NI sites | 7 | 33 | 64 | — |
| Murmur fmix64 hash-dispatch | 439 | — | 802 | — |
| splitmix64 m2 multiplier sites | — | 1,973 | — | — |
| Direct syscall insns in `.text` | 0 | 106 | 0 | 0 |

**Grand total across 3 virtualized binaries**: 23,315 inline-obf pointer sites + 3,999 VMP exit trampolines + 1,780 hash-dispatch sites.

### Driver 24-rule `.text` signature DB

Embedded in driver `.rdata` at file offset `0x2dd020..0x312850`. Every rule tagged `.text`; YARA-shaped internal scanner for target modules. Rule 0 at `0x2dd020` first 8 bytes `38 dd f3 5a ac 26 fb c1 …`.

### KUSER_SHARED_DATA readers

- `KUSER_SHARED_DATA.SystemCall` (`0xFFFFF78000000320`) — `movabs` + load + imul/xor mixer at 4 driver sites: `0x1400ad4e1`, `0x1400cc95c`, `0x140145ec8`, `0x1401c0ad5`.
- `KUSER_SHARED_DATA.NtBuildNumber` (`0xFFFFF78000000260`) — 4 driver sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`, `0x14234ddd5`.

### MinaMeow callback-tag codes byte-verified (§5dk)

- `Obt` (ObRegisterCallbacks)
- `CM11`, `CM13`, `CM32` (CmRegisterCallback variants)
- `ClfC`, `ClfI`, `ClfO`, `Clfs` (WFP filter callbacks)

### Nov-2026 launcher error enum (62+ byte-verified keys)

NEW in Nov 2026: `error_case_sensitive_game_path`, `error_dotlocal`, `error_driver_verifier_enabled`, `error_dtrace_enabled`, `error_kernel_modified`, `error_patched_boot_loader`, `error_missing_secure_core_feature` (a.dll), `error_unsupported_arm64`, `error_win10_22h2_required`, `error_unrecognized_blacklisted_driver`.

Returning: `error_forbidden_driver`, `error_forbidden_tool`, `error_debugger` / `error_kernel_debug`, `error_kernel_dse`, `error_safe_mode`, `error_uncpath_forbidden`, `error_disk_space`, `error_certificate_validation`.

**BYOVD blacklist** (rules.bin sections `0x30/0x31/0x32`): `RTCore64`, `GDRV`, `DBUTIL_2_3`, `ATSZIO64`, `AsIO*`, `EneIo`, `NalDrv`, `AMDRyzenMasterDriver`, `cpuz141/149`, `GLCKIO2`, `WinRing0`, `rzpnk`, `iqvw64e`, `mhyprot2`.

**Tool blacklist**: Cheat Engine, Xenos Injector, HideToolz, WinDbg, LiveKD, PCHunter64, PowerTool X64, WIN64AST, Windows Kernel Explorer, BlEM, CAIs, WinD64, TermDD, CPU-Z, WinIO, RWDrv, WinPmem, WinDivert, Moonlight Engine.

**Competing anti-cheats**: `BattlEye`, `ACE-BASE`, `EchoAC`, `mhyprot2` (typo "MyhProt2" in a.dll plaintext).

**Internal vendor IDs** (opaque, low conf): `B957, S10, S11, S12, S13, N11, N14, XT15, UZF1, 2RT5, 99fT, 2r@W, Iuebesks, Global Hack, BlEM, CAIs, WinD64, W2U8_ERROR, SMEP Bypass (B), SMEP Bypass (C)`.

**28-entry adll plaintext blacklist cluster** at VA `0x180094000..0x180096400` (widened to `0x180092c72..0x180096383`).

### 173-identifier universe (`EAC_FULL_ANALYSIS_FINAL.md` §12 table)

| Source | Catalog | Count |
|---|---|---|
| adll | launcher_error.* integrity checks | 46 |
| svc | AntiCheat.{Error/Warning/Info/Generic}.* telemetry events | 24 |
| bdll | game_error.* detection categories | 16 |
| adll | bugreport.* UI strings | 11 |
| launcher | AntiCheat.Info.Bootstrapper* events | 4 |
| adll + svc | setup_error.* | 5 |
| eossdk | EOS_AntiCheat_* public API + errors | 67 |
| **TOTAL** | | **173** |

---

## Session timeline

### 2026-11-22 — initial full-byte RE session
- Shipped `EAC_FULL_ANALYSIS_FINAL.md` (5.3 GB extraction artifacts, 820+ VMPLift outputs, 1,500+ lines Ghidra decompile, 6 comprehensive dossiers).
- VMPLift devirt of 31 VM entries across 3 binaries (11 driver / 9 b.dll / 11 a.dll).
- Gold standard: driver entry `0x140004ef0` produced 24 handler blocks, 403 instructions, 999 lines LLVM IR. **9 rolling-key XOR values** recovered.
- Dna LLVM-lift build attempts (6 attempts, each 60-120 min) — blocked by LLVM 17 Windows clang-tidy/llvm-link export issues.
- Tools built from source: capstone-src, VMPLift (MinGW GCC 16.2).

### 2026-11-23 — follow-up multi-workflow session
- `EAC_DEVIRT_DOSSIER.md` structural extraction COMPLETE; semantic lift blocked on Dna native dep build (LLVM 17 @ 23%).
- `EAC_DEVIRTUALIZATION_RESULT.md`: fuse's approach — sym-exec + SSA + DCE + CSE + GVN on 3 Scout chains (chain0 `0x14038d288` seed `0xcb588fdc8c7fd61`, chain1 `0x14038d5d0` seed `0x56024adbd274fa1d`, chain2 `0x14038d616` seed `0xebc299430c0dd9b3`).
- VIP packing discovery: `(6-bit opcode | 21-bit displacement | 37-bit base)` visible in chain2 tail (`shl ecx,0x15`, `shr r13,0x15`, `and dl,0x3f`).
- Chain inventory JSON: 14,845 total natural-exit chains (9,191 driver + 5,025 bdll + 629 adll); 13,774 have `natural_exit=True`.
- 3 workflows run: 54+ agents, ~3.5M+ tokens combined. Workflow #1 (17-agent) = `EAC_MASTER_DOSSIER.md` 18 sections. Workflow #2 (gap-closing) = `EAC_MASTER_DOSSIER_FINAL.md` §19–§35 + `..._SUPPLEMENT.md` 120 raw findings.
- `AI_STATE.md` session log entry: shipped §5bu through §5ct (152 byte-verified artifacts).

### 2026-11-24 — autonomous 7h window (`SESSION_SUMMARY_2026_11_24.md`)
- Shipped §5cu through §5dq (additional ~25 sections; cumulative 176+ artifacts).
- 4 research agents returned findings on Oodle, EAC defensive architecture (ARES 2024), Fortnite+UE5 integration, detection categories; 2 agents declined bypass-adjacent framing.
- ARES 2024 (arXiv 2408.00500) full PDF extracted locally — 7 byte-findings cross-verified.
- MinaMeow UC Nov 2026 thread hash-matched to driver — multiplier-table resolver mechanism byte-confirmed.
- CAPA (Mandiant) 45 resolver sites byte-independently confirmed.
- adll_loaded.dmp / adll_loaded_v2.dmp runtime pool at `0x1821d0500` decoded as Oodle label dispatch.
- **Corrections**: §71 "imm64 near fmix64 = API name hashes" → byte-refuted (§5cu). §5cx "7 EAC codenames" → byte-refuted, are Oodle codec names (§5db). §5cz "11% resolved via nearest-neighbor" → false positives (§5da).
- Shipped §5du (22 adll user-facing errors) + §5dv (cross-PE error catalog + kill-switch) + §5dw (launcher architecture) + §5dx (DigiCert G4 pinned root) + §5dy (5-tier Authenticode chain) + §5dz (Epic EV cert) + §5ea (launcher dev comments) + §5eb (Anti-Cheat Integrity PKI). **Cumulative session artifact count: 189+**.

### 2026-12-03 — documentation audit (reconciliation)
- Corpus reconciled: 662 root files / 595 root .md dossiers (~2.6 GB); full tree 172,529 files (~23 GB). Supersedes stale "596/618 files, 122 MB".
- Labels: **104 confirmed** (not 83). Inheritance: **6,076 (42.1%)** (not 5,481 / 38.0%). Workflows: **3** (not 2). Dispatcher base: both pools derive `0x140003DC3` (not `0x14004dcc3`).

### 2026-12-04 — final documentation audit (reconciliation note added)
- Tier 0 authority: `EAC_FINAL_DOSSIER.md` + `_MASTER_INDEX_FINAL.md` + `_AUDIT_REPORT.md`.
- Two claims superseded: (1) "34 MB encrypted .data payload" — `CORRECTIONS_V2.md` V2-1 says a.dll `.data` is NOT transformed at load (runtime-vs-disk diff 0.8%, mostly BSS/init). (2) "31 VM entries" devirt set — `CORRECTIONS.md` Correction 1: flagged entries are native functions / VMP-mutated call stubs, not VM entries.

---

## Numbered tier reading list (from `__README_START_HERE.md`)

**Tier 0 — current authority** (added 2026-12-04 audit)
- `EAC_FINAL_DOSSIER.md` — authoritative synthesis, honest confidence tiers
- `_AUDIT_REPORT.md` — verified counts, resolved contradictions, open gaps
- `_MASTER_INDEX_FINAL.md` — complete current index (supersedes all older indexes)

**Tier 1 — 60-second overview** (historical snapshots)
1. `_THE_MASTER_FILE.md` — headline findings (synthesis superseded by `EAC_FINAL_DOSSIER.md`)
2. `_SESSION_TOTALS.md` — counts snapshot
3. `_FINAL_STATUS.md` — coverage + remaining gaps

**Tier 2 — narrative walkthroughs**
4. `THE_NARRATIVE.md` — cold-boot-to-runtime architecture
5. `EAC_MASTER_DOSSIER.md` — 18-section main reference (72 KB)
6. `ARCHITECTURAL_FACTS.md` — rock-solid byte-verified facts only
7. `CORRECTIONS.md` + `CORRECTIONS_V2.md` + `CORRECTIONS_V3.md` — mid-session corrections

**Tier 3 — verified semantic labels**
8. `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md` — 104 adversarially-verified cluster labels
9. `CONFIRMED_WITH_DISASM.md` — each with full disasm
10. `CONFIRMED_FULL_BODY_DISASM.md` — complete bodies (1.4 MB)
11. `TOP_CLUSTERS_PATTERN_VERIFIED.md` — pattern propagation proof

**Tier 4 — deep dives**
12. `VMP_PRIMARY_HANDLER_SPINE.md` — complete VMP template
13. `K3_IS_VM_OPCODE.md` — K3 = VM opcode identifier (4,877 ops)
14. `ALT_HANDLER_ARCHITECTURE.md` — alt pool is custom-entry not uniform
15. `VM_CONTEXT_FULL_CATALOG.md` — 77 VM state slots
16. `VM_CONTEXT_READ_WRITE.md` — R/W pattern per slot
17. `BDLL_SYSCALLS.md` — 106 direct syscall sites
18. `ADLL_EXPORT_TRAMPOLINES.md` — all 5 exports are VMP trampolines
19. `MANUAL_MAP_FN_DOSSIER.md` — a.dll manual-map fn deep dive
20. `OBF_LAYER_MAP.md` — 5-layer obf accounting (23,315 sites)
21. `HANDLER_EXIT_TAXONOMY.md` + `FULL_73_HANDLER_EXIT_CLASSES.md`
22. `CAPA_FINDINGS.md` — capa capability detection results
23. `CROSS_BINARY_CODE_SHARING.md` — 103 byte-identical function matches
24. `SHARED_CONSTANTS_CLASSIFIED.md` + `MYSTERY_CONSTANTS_DEEP.md` — cross-TU evidence

**Tier 5 — per-binary everything**
25. `MASTER_ALL_FUNCTIONS.csv` — 14,421 rows (every fn in every binary)
26. `{DRIVER,BDLL,ADLL,SVC}_EVERY_FN_LABELED.csv` — per-binary one-liners
27. `extract/fn_dossier/per_fn_dossier/*` — per-function metadata entries
28. `extract/fn_dossier/per_cluster_disasm/*` — representative disasm per cluster
29. `extract/fn_dossier/all_substantial_fns_full_disasm/*` — 4,957 full disasms in 18 chunks
30. `extract/fn_dossier/orchestrators_full_disasm/*` — 195 orchestrator bodies
31. `extract/fn_dossier/hotspots/*` — hot callees per binary
32. `extract/fn_dossier/call_graphs/*` — 2-level call graphs
33. `extract/fn_dossier/auto_labels/*` — rule-based labels for every fn
34. `extract/fn_dossier/strings_xref/*` — strings → calling functions
35. `extract/fn_dossier/cross_ref/*` — confirmed-inheritance map

**Tier 6 — special topics**
36. `VMENTER_FULL_RESOLVED.md` — 9,191 primary VMENTER sites + VIP seeds + first handlers
37. `ALT_VMENTER_RESOLVED.md` — 2,865 alt VMENTER sites
38. `VMP_HANDLER_KEYS.md` — per-handler K1/K2 pairs
39. `VMP_TO_NATIVE_CALLS.md` — 266 native escape points from VMP
40. `IAT_ANALYSIS.md` — b.dll has ZERO IAT
41. `MASTER_IAT_USAGE.md` — all 219 IAT symbols cross-binary
42. `SVC_IAT_BY_CATEGORY.md`
43. `SVC_IAT_TO_FN_MAP.md`
44. `SVC_WINSOCK_FNS_DISASM.md` — 35 Winsock fns in svc
45. `SVC_FNS_BY_CAPABILITY.md`

**Tier 7 — static ceiling + next steps**
46. `DYNAMIC_TOOLCHAIN_PLAN.md` — install + run commands for Frida/HyperDbg/Dumpulator/etc.
47. All tools installed: pe-sieve, hollows_hunter, mal_unpack, MemProcFS, HyperDbg, WinDbg CLI, Volatility 3, pyghidra, flare-capa, hashdb-cli, pyvex, miasm, qiling, unicorn, capstone 5, iced-x86, LIEF, Dumpulator, Frida.

---

## Cross-references to other dossiers

### What the master indices point at

- **`MASTER_INDEX.md`** (superseded 2026-12-03 by `_MASTER_INDEX_FINAL.md`): 300 root dossiers / 204 MB (stale). Topic sections include Architecture Overview (`_BREAKTHROUGH_SUMMARY_NOV23.md`, `VMP_ARCHITECTURE_COMPLETE.md`, `VMP_ACROSS_ALL_BINARIES.md`), VMP Chain Analysis (`_ABSOLUTE_100PCT_FINAL.md`, `_ALL_14845_HASH_EMPIRICALLY_VERIFIED.md`, `_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md` — 99.86% MEM_HASH_SCAN, `VMP_K3_OPCODE_FREQUENCY.md`, `VMP_STATISTICAL_PROFILE.md`), per-instruction dumps (`DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` 67 MB / 8,406 chains; `BDLL_ALL_CHAINS_PER_INSN_SEMANTIC.md` 28 MB / 4,741 chains; `ADLL_ALL_CHAINS_PER_INSN_SEMANTIC.md` 3.7 MB / 627 chains), register-delta traces, hash verification files, svc.exe dossiers, driver DriverEntry dossiers, corrections (incl. `CORRECTION_V4_K3_EXTRACTION_ERROR.md`, `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`), imports/structural files, stop-hook closure iterations (`_ALL_6_GAPS_CLOSED_NOV23.md`, `_ALL_7_GAPS_CLOSED_FINAL.md`, etc.).

- **`MEGA_INDEX_V2.md`** (100 artifacts, 59.9 MB) — 23 root-level dossier files (ARCHITECTURAL_FACTS, BDLL_SYSCALLS, CAPA_FINDINGS, CORRECTIONS × 2, DYNAMIC_TOOLCHAIN_PLAN, EAC_DEVIRT_DOSSIER, EAC_FULL_ANALYSIS_FINAL, EAC_MASTER_DOSSIER / _FINAL / _FINAL_SUPPLEMENT, FULL_EAC_DUMP_NOV22_2026 v1 + v2, HANDLER_EXIT_TAXONOMY, IAT_ANALYSIS, MANUAL_MAP_FN_DOSSIER, MASTER_INDEX, OBF_LAYER_MAP, ORCHESTRATORS_DEEP, REPO_READY_FACTS_ONLY, VMPROTECT_DEVIRT_COMPLETE/FINAL, VMPROTECT_STRUCTURE).

- **`MEGA_INDEX_V3.md`** (115 artifacts, 65.0 MB) — adds ANCHORS_DEEP_PROSE, CORRECTIONS_V3, call_graphs, auto_labels, strings_xref, cross-ref dossiers.

- **`FINAL_INDEX.md`** (147 files, 93.4 MB) — adds per_cluster_disasm, per_fn_dossier chunks, 18 substantial_fns_full_disasm chunks (25.2 MB), 4 targeted_full_disasm files (18.4 MB), orchestrators_full_disasm (1.9 MB), 10 confirmed_cluster_members files, 4 cross_ref inheritance files, 24 Bishop public_refs + 2 Goldzik refs.

- **`FINAL_FINAL_INDEX.md`** (519 files, 114.1 MB) — adds 51 root dossiers (adds ADLL_NATIVE_FNS_DEEP, BDLL_NATIVE_FNS_DEEP, DRIVER_NATIVE_FNS_DEEP, CONFIRMED_SEMANTIC_NAMES, CONFIRMED_WITH_DISASM, DRIVER_ENTRY_CHAIN, EVERY_FUNCTION_DOSSIER, HOT_HELPERS_DEEP, LABEL_PROPAGATION, SEMANTIC_COVERAGE, SHARED_CONSTANTS, SHARED_CONSTANTS_CLASSIFIED, STRING_DRIVEN_FNS, TOP_CLUSTERS_PATTERN_VERIFIED, UNIFIED_SEMANTIC_VIEW, VMENTER_PRE_PATTERNS, VMP_INTERNALS_DEEP, VMP_VMENTER_SITES), 108 vmplift_* subdirs (devirt.json / summary.json / vip_trace.json per VM entry), extract/fn_dossier/all_substantial_fns_full_disasm/ 18 chunks, 24 Bishop + 2 Goldzik public refs, extract/vmplift_adll/bdll/driver/ directories per VM entry.

- **`_MASTER_INDEX.md`** = `MASTER_INDEX.md` content snapshot.

- **`NEW_FINDINGS_INDEX.md`** (Nov 22-23 window delta) — adds `VMP_ARCHITECTURE_COMPLETE.md`, `DRIVER_ENTRY_TRACE_FULL.md`, `ALT_DISPATCHER_FULL_ANALYSIS.md`, `ALT_DISPATCHER_SEED_SUB.md` (derived value `0x14004dcc3` — now byte-refuted to `0x140003DC3`), `DRIVER_VMENTER_FINAL_CATALOG.md` (all 12,056 VMENTER sites), `VMP_K3_OPCODE_FREQUENCY.md`, `VMP_ACROSS_ALL_BINARIES.md`, `BDLL_VMENTER_CATALOG.md` (6,118 sites), `ADLL_VMENTER_CATALOG.md` (670 sites), `VM_CONTEXT_LAYOUT_ACROSS_BINARIES.md`, `IMPORT_ANALYSIS_KEY_FINDINGS.md`, `SVC_FULL_IMPORT_TABLE.md`, `CROSS_BINARY_IMPORT_OVERLAP.md`, `SVC_IMPORTS_BY_CATEGORY.md`, `SVC_RESOURCES_FULL.md`, `SVC_TPM_ATTESTATION_FN_DISASM.md`, per-binary plaintext string inventories, `BDLL_NATIVE_INSN_DIST.md`, `SVC_CRT_STARTUP_DISASM.md`. Status at write time: 684+ files, 9,064 primary handlers byte-verified, 2,865 alt-dispatcher sites catalogued, alt dispatcher base derived value `0x14004dcc3` (now corrected), DriverEntry VMP seed `0x43dfaad29144ae98`.

- **`EAC_COMPLETE_DETECTION_MAP.md`** indexes 12 per-category dossiers: `DETECTION_hardware_fingerprint.md`, `DETECTION_driver_blacklist.md`, `DETECTION_process_blacklist.md`, `DETECTION_file_path_blacklist.md`, `DETECTION_window_mutex_blacklist.md`, `DETECTION_registry_watchlist.md`, `DETECTION_memory_scan_targets.md`, `DETECTION_injection_prevention.md`, `DETECTION_tpm_attestation.md`, `DETECTION_syscall_resolution.md`, `DETECTION_ioctl_semantics.md`, `DETECTION_module_sig_verify.md`.

- **`EAC_DETECTION_TO_CHAIN_XREF.md`** (228 KB): 684 confirmed findings; 620 matched to devirt chains; 64 no-match. **EXACT** matches: 3,600. **RANGE** matches: 872,807. Devirt chains: driver 3,367; b.dll 1,422; a.dll 627; total 5,416.

### Key cross-references by topic

- **Four binaries**: `ARCHITECTURAL_FACTS.md`, `CORRECTIONS_V3.md`
- **Obf layers**: `OBF_LAYER_MAP.md`
- **Handler taxonomy**: `HANDLER_EXIT_TAXONOMY.md`
- **Manual-map fn**: `MANUAL_MAP_FN_DOSSIER.md`
- **Capa capabilities**: `CAPA_FINDINGS.md`
- **Syscalls**: `BDLL_SYSCALLS.md`
- **IAT analysis**: `IAT_ANALYSIS.md`
- **Orchestrators**: `ORCHESTRATORS_DEEP.md`
- **Anchor fns**: `ANCHORS_DEEP_PROSE.md`
- **Per-function**: `extract/fn_dossier/{driver,bdll,adll,svc}_every_function.md`
- **Per-cluster**: `extract/fn_dossier/per_cluster_disasm/*_all_clusters_disasm.md`
- **Workflow #1 (17 agents)**: `workflow_dossier/*.json` + `__final_doc.md`
- **Workflow #2 corrections**: `EAC_MASTER_DOSSIER_FINAL.md` + `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md`
- **Research toolchain**: `DYNAMIC_TOOLCHAIN_PLAN.md`

---

## Correction history

Collected from AUDIT NOTE blocks and explicit `CORRECTIONS[_V2, _V3, _V4, _V5]` references in the inputs.

### `CORRECTIONS.md` (Correction 1)
- **"31 VM entries" devirt set** → flagged entries are native functions / VMP-mutated call stubs, not VM entries. (Referenced by `EAC_FULL_ANALYSIS_FINAL.md` audit note.)
- 11 Cm callback helper VAs downgraded.
- 41 minifilter extension list downgraded.
- 13 of 15 IOCTL semantic names (shape-inferred).

### `CORRECTIONS_V2.md`
- **V2-1: a.dll 34 MB `.data` is NOT an encrypted payload.** Only 265,654 bytes diff vs on-disk after LoadLibraryW, all concentrated in the last 1 MB window — normal init + BSS zeroing, not a cipher stream. Prior dossier claim of a cryptographic payload is refuted.
- Candidate b.dll API-resolver `sub_18012ECFA` turned out to be bounded memcpy w/ obf preamble, not api resolver.

### `CORRECTIONS_V3.md`
- **svc.exe is 32-bit I386** (Machine `0x14c`), not x86-64. Corrected mid-session. Count for svc: 5,236 functions via 32-bit prologue-scan (vs. pdata on the 64-bit binaries).
- "100% coverage" on svc applies to the 1,341-fn deep subset only; the full prologue-scan census is 5,236 (`SVC_EVERY_FN_LABELED.csv`).

### `CORRECTION_V4_K3_EXTRACTION_ERROR.md`
- K3 extraction bug fixed. K3 is VM opcode identifier; `K3_IS_VM_OPCODE.md` is the authoritative dossier.

### `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`
- Alt-dispatcher derivation `retaddr − 0x389565e = 0x14004dcc3` byte-refuted. Actual sample bytes: `mov rax, 0xFFC76AA2` (−0x38955E) → base **`0x140003DC3`**. Both dispatcher pools derive the same base (`SESSION_FINAL_ARCHITECTURE_SUMMARY.md` AUDIT NOTE 2026-12-04; `NEW_FINDINGS_INDEX.md` AUDIT NOTE).

### Session-3 corrections (`SESSION_SUMMARY_2026_11_24.md`)
- **§71 wrong hypothesis** "imm64 near fmix64 = API name hashes" → byte-refuted by §5cu (13-scheme wordlist attack returns ZERO hits on 23,234 Windows kernel symbols).
- **§5cx wrong interpretation** "7 EAC subsystem codenames: Selkie/Kraken/Hydra/Mermaid/Leviathan/BitKnit/Nyx" → byte-corrected by §5db — these are **RAD Game Tools Oodle codec names**.
- **§5cz** "11% resolved via nearest-neighbor" → false positives (§5da).
- **`Theia`** is an ERROR event (`AntiCheat.Error.Theia`), not an EAC subsystem codename.

### 2026-12-03 audit (reconciliation)
- Corpus counts: 595 root `.md` / ~2.6 GB (not 300 / 204 MB; not 596/618 / 122 MB).
- Confirmed labels: **104** (not 83).
- Label inheritance: **6,076 (42.1%)** (not 5,481 / 38.0%).
- Workflow runs: **3** (not 2).

### 2026-12-04 documentation audit
- Authoritative entry points: `EAC_FINAL_DOSSIER.md` + `_MASTER_INDEX_FINAL.md`.
- `EAC_FULL_ANALYSIS_FINAL.md` carries dual AUDIT NOTE citing both V2-1 and Correction 1.
- Dispatcher base byte-refutation added (see V5 above).

### Downgrades from workflow #2 (`EAC_MASTER_DOSSIER_FINAL.md` §24, §25, §34)
- **11 CmRegisterCallbackEx helpers**: high → inferred. No plaintext subkey strings; `CmRegisterCallbackEx` not in IAT; registration code inside 42 MB VMP section; Dna lifter not operational.
- **41 minifilter file extensions**: high → inferred. No plaintext extension strings; comparator Murmur-fmix1 (seed `0x08266e79a7b37da5`) non-invertible; 4 delegate bodies VMP-virtualised; no 41-element table found at 8/16/24/32/40-stride scan.

### §19 b.dll Scanner callees — remains PARTIAL (not promoted)
- Decoder tags `0x05` / `0x63` at `0x18000df30` match no public EAC schema.
- Stubs `0x180002e6a` (parent 0x2616 B), `0x18001283e` (parent 0x173 B), `0x18000de4b`, `0x180005440` ([rsp+0x98] spill), `0x18000df30` (bitstream decoder) — invariant resolution requires sym-exec across VMP-mutated parent bodies up to ~9.6 KB.

### §21 15 IOCTL Handlers — pass retained only 2 high-conf
- `0x22E04B → 0x576E6` = SESSION_AUTH. `0x22E00F → 0xCA4A3` = READ_MEM.
- Blockers: `0x22E043` inline (no handler body); `0x22E04F` + `0x22E053` directional-only (need decrypted IAT `[rip+0x247d6c]` / `[rip+0x24ce2b]` / `[rip+0x24ce17]`); `0xCE405` +0x128 stride.

### Memory-scan-targets rejected quotes (`EAC_COMPLETE_DETECTION_MAP.md` §7)
- `SystemTime` 8-site split (code vs rdata residue) PARTIALLY REJECTED.
- TCB kernel-image paths as hashing targets PARTIALLY REJECTED (strings present; no xref anywhere).
- 20-byte signature-id quote `57 6E 09 3F …` for rule 0 → actual `38 dd f3 5a ac 26 fb c1 …`.

### TPM rejected quotes (§9)
- `RegSetValueExW at 0x425300 writes AttestationKey` REJECTED — writes `OpaqueKeyBlob` to `EacQuoteKey`.
- `RegQueryValueExW at 0x41f476` REJECTED — IAT slot `[0x4cc204]` = `RegDeleteValueW`.
- TPM_CC entry 0 label `GetTime` REJECTED — CC=`0x0144`=`TPM_CC_Startup`.

### IOCTL rejected quotes (§11)
- Top-level dispatcher "is MurmurHash3 `fmix64`" REJECTED — second canonical `fmix64` multiplier `0xC4CEB9FE1A85EC53` has zero occurrences; shift amounts data-dependent (not constant 33); `0xFF51AFD7ED558CCD` used only once at the mixer (reused as a decorative VMP constant 1,176 times total image-wide).

---

## File inventory by name & role

The 31 input files handed to this task (`C:\Users\user\Downloads\eac\<name>`):

| File | Size | Role |
|---|---|---|
| `CLAUDE.md` | 2.5 KB | Long-project operating rules: verify-before-assert, update AI_STATE.md, no secrets, 1-3 precise questions when ambiguous. Protocol: session start, retrieval, task, memory hierarchy, quality gates, end-of-session. |
| `__README_START_HERE.md` | 6.5 KB | Project landing page. 595 root dossiers / 2.6 GB / 172,529 files. Numbered tier reading list (Tier 0 authority → Tier 7 tools). Headline numbers block. |
| `AI_STATE.md` | 13.9 KB | Mutable project state: architecture map (6 PEs on disk w/ full paths), invariants/never-do list, current objective (1,059 fmix64 unresolved + 20,000 VMP chains to classify), task queue, decisions log, known gotchas, verify commands, session log (2026-11-23 + 2026-11-24). |
| `_THE_MASTER_FILE.md` | 5.4 KB | Headline findings + architecture map (4-binary) + top-10 confirmed clusters + Nov-22 workflow #2 b.dll discoveries + static ceiling table + deliverable count. |
| `_FINAL_STATUS.md` | 3.7 KB | Coverage snapshot per binary + VMP architecture full table (1 primary dispatcher 0x14038d063; 9,191 primary VMENTER + 2,865 alt; 9,090 unique K1/K2; 4,877 K3; 77 r12 slots; 73 handler-exit classes). |
| `_SESSION_TOTALS.md` | 2.2 KB | Totals table: 576+ files / 122+ MB / ~90 root dossiers / 3 workflows / 24 stage scripts. Byte-verified counts + architecture snapshot + static ceiling items. |
| `THE_NARRATIVE.md` | 15.8 KB | Complete cold-boot-to-runtime walkthrough (§1 four binaries → §8 next-session). Nov-2026 error enum summary with NEW keys. |
| `EAC_MASTER_DOSSIER.md` | 72 KB | 18-section main workflow-#1 synthesis. Executive §1, VMPLift reclassification §2, VMP structural map §7-8, service protocol §9, Nov-20-2026 error-enum §11, blacklist analysis §12, PKI §13, kernel-callback inventory §14, 15 IOCTL dispatchers §15, threat model §16, IPC lifecycle §17, confidence table §18. |
| `EAC_MASTER_DOSSIER_FINAL.md` | 24 KB | Workflow #2 gap-closing §19–§35 appended to main dossier. 1 new high finding (b.dll no TLS §32.1), 2 explicit downgrades (11 Cm helpers, 41 extensions), 15 still-blocked list, 0 refutations. |
| `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` | 172 KB | 120 raw agent findings from workflow #2 gap-closing bundle, confidence-tagged. |
| `EAC_FULL_ANALYSIS_FINAL.md` | 19 KB | Pre-workflow comprehensive dump (now with AUDIT NOTE citing V2-1 + Correction 1). Section 1 identification, Section 2 VMProtect devirt summary of 31 VM entries (11 driver + 9 b.dll + 11 a.dll), Section 3 structural map, Section 4 rolling-key table (9 keys), Section 5 crypto map, Section 6 driver findings, Section 7 a.dll 34 MB payload, Section 10 honest ceilings, Section 11 repo-safe facts, Section 12 comparison to public SOTA. |
| `ARCHITECTURAL_FACTS.md` | 10 KB | Rock-solid byte-verified facts only. 11 sections (driver one-import, per-binary import surface, TLS directory presence, svc endpoint URLs, svc GUIDs, a.dll blacklist plaintext, attestation strings, anti-debugger strings, DigiCert chain, architectural map, confidence floor + reproducibility Python). |
| `FINAL_DOSSIER.md` | 28 KB | 11-section consolidated final dossier for the 2026-11-24 session. Component architecture (6 PEs), toolchain, VMP layer, API-resolution, kernel ops, user-mode ops, communication channels, security posture, published cross-verification, static ceiling, byte-verification principles. Includes §12 supplementary byte-findings (TPM §5di, hypervisor detection §5dj, telemetry events §5dl+§5dn, transport §5dm, svc API surface, MinaMeow callback tags §5dk, cross-module string isolation, 173-identifier universe, dual-PKI §5dx–§5eb). |
| `FINAL_INDEX.md` | 9.5 KB | Deliverable listing — 147 files, 93.4 MB. Groups: auto labels, call graphs, fn_dossier root, hotspots, orchestrators, orchestrators full disasm, other, per-cluster disasm, per-function metadata, root dossiers, string xref, 18 substantial full disasm chunks, 4 targeted full disasm files. |
| `FINAL_FINAL_INDEX.md` | 24 KB | Complete 519-file / 114.1 MB deliverable listing. 51 root dossiers + 24 extract subdirectories + 24 Bishop public_refs + 2 Goldzik refs + 108 vmplift_* subdirs per VM entry. |
| `FINAL_SYNTHESIS.md` | 13 KB | Single integrated reference. §1 architecture / §2 top-20 cluster labels / §3 cross-binary code sharing / §4 obf-layer byte counts / §5 b.dll syscall catalog / §6 IAT facts / §7 telemetry / §8 anti-VM & anti-debug / §9 handler-exit taxonomy / §10 Nov-2026 error enum / §11 155-file inventory / §12 next-session gaps / §13 reproducibility. |
| `MASTER_INDEX.md` | 13 KB | Topic-organized index (with AUDIT NOTE: superseded by `_MASTER_INDEX_FINAL.md`). Pointers into Architecture / VMP chain analysis / per-insn dumps / register-delta traces / hash verification / svc.exe / DriverEntry / Corrections / Imports/structural / Stop-hook iterations. Final numeric summary table. |
| `MEGA_INDEX_V2.md` | 4.5 KB | Flat directory listing — 100 artifacts / 59.9 MB. Pre-v3 snapshot. |
| `MEGA_INDEX_V3.md` | 5.9 KB | Updated flat listing — 115 artifacts / 65.0 MB. |
| `_MASTER_INDEX.md` | 5.0 KB | Alias of `MASTER_INDEX.md` contents snapshot. |
| `EAC_IDENTIFIERS.md` | 1.8 KB | Byte-grep of every EAC-specific identifier across 6 PEs. driver=2 / bdll=2 / adll=8 / eossdk=7 / launcher=9 / svc=13. Lists every UTF-16 and ASCII name (`EasyAntiCheat`, `EasyAntiCheat_EOS`, `EasyAntiCheat_EOSBin`, `EasyAntiCheat_EOSEventDriver/Game/Module`, `EasyAntiCheat_EOS_Setup`, `EasyAntiCheat_EOSSys`, `AntiCheatClient/P2P/PersistentSettings/Ptr`, `AntiCheatServer/Ptr`, `AntiCheatExt`, `AntiCheatLauncher`, `EAC_LAUNCH_START_QPC`, `EAC_LAUNCHERDIR`, `EAC_CLICKABLESTATIC`, `EasyAntiCheatLauncherSemaphore`). |
| `EAC_COMPLETE_DETECTION_MAP.md` | 36 KB | 12-category synthesis with confirmed + rejected findings per category. HWID (F1-F16), Driver blacklist, Process blacklist, File-path blacklist, Window/Mutex blacklist, Registry watchlist, Memory-scan targets, Injection prevention (kernel callbacks + altitude 327530), TPM/attestation (Platform Crypto Provider / EacQuoteKey / TPM2_EvictControl=0x120), Syscall resolution (bdll 237 syscalls), IOCTL semantics (15 IOCTLs, dispatcher at `0x1400877C5`), Module-sig verify (launcher gatekeeper `0x140042be0` + DigiCert G4 pinned). Architecture diagram + GAPS REMAINING list. |
| `EAC_DEVIRTUALIZATION_RESULT.md` | 14 KB | 2026-11-23 sym-exec + SSA approach (fuse's path). 3 chains fully devirted (`shortest_natural` 0x14038d288 seed 0xcb588fdc8c7fd61; `medium_natural` 0x14038d5d0 seed 0x56024adbd274fa1d; `driver_entry` 0x14038d616 seed 0xebc299430c0dd9b3). VIP packed as `(6-bit opcode | 21-bit displacement | 37-bit base)`. Tool stack: Triton 1.0.1591 + miasm 0.1.5 + z3 4.13.0 + Unicorn 2.1.4 + Capstone 5.0.6. |
| `EAC_DEVIRT_DOSSIER.md` | 18 KB | 2026-11-22 structural extraction dossier. 12 VM entry points byte-confirmed (jmp rel32 sites in `.text` 0x10400 range → monster). Per-function 4-tuples (VIP seed + KEY1 + KEY2 + KEY3) extracted for entries 1-7 + 11-12 (entries 8-10 use alt pattern reading `ctx[0xb8]`). Context slot layout, helper enumeration, handler statistics, 103 handler-exit sig classes, Ghidra decompile sample, Dna build status (LLVM 17 @ 23%). |
| `EAC_IPC_ARCHITECTURE_CRACKED.md` | 9.0 KB | Launcher↔service↔driver IPC. 4 Global\ named objects byte-verified. Per-binary IPC primitives (launcher imports CreateFileW + DeviceIoControl; service imports CreateFileMappingW + MapViewOfFile + CreateFileW + CreateEventW; driver 1 IAT). Direct driver IOCTL from launcher. `EasyAntiCheatLauncherSemaphore` single-instance. Three IOCTL channels. Registry keys. 11-step startup sequence. |
| `EAC_VERSION_TIMELINE_AND_INSTALLATION.md` | 3.8 KB | 3 EAC binaries on Sam's system: Fortnite-bundled Setup (1.5.3, 2026-03-17), installed svc (1.5.9, 2026-09-09), installed driver. Stack-constructed version strings (anti-static-analysis). Install/update flow. Service version 1.5.3 → 1.5.9 (6 patches in 6 months). CDN path `https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/windows_x64`. b.dll never persisted to disk. |
| `EAC_STRING_REFS_MASTER.md` | 6.2 KB | Every function that references EAC-specific strings. driver=1 (`W:\EasyAntiCheat_EOS\` at 0x14016a2c3), bdll=12 (centered on error dispatcher 0x1800fb2d2 with 9 game_error.* references), adll=37 (orchestrator 0x18008f1b6 integrity checks, 0x180077d06 launcher_error dispatcher, 0x18009bb6e 7× error_generic_ex sites), svc=28 (telemetry URLs, Global\ event names at 0x4243c6/0x424423, service registration). |
| `EAC_DETECTION_TO_CHAIN_XREF.md` | 229 KB | Cross-references 684 confirmed findings against 5,416 devirt chains (driver 3,367 + b.dll 1,422 + a.dll 627). 620 matched; 64 no-match. EXACT: 3,600. RANGE: 872,807. Per-category §1 HWID → §12 (etc.) tables mapping finding VA to vmenter chain + halt reason + insn count. |
| `SESSION_FINAL_ARCHITECTURE_SUMMARY.md` | 5.4 KB | Dense byte-verified summary. Binary inventory table. Imports. VMP handler template variants A/B/D (10,752 + 6,018 + 772 + a.dll 782 = 18,324). Dispatcher pairs per binary with site counts. VM context layout. Base slots per binary. Vector output slots. K1/K2/K3 statistical profile. DriverEntry trace. Alt dispatcher seed derivation (AUDIT-corrected to 0x140003DC3). TPM / service control / unknowns. |
| `SESSION_SUMMARY_2026_11_24.md` | 10.5 KB | 2026-11-24 autonomous 7h window summary. 10 major new discoveries: 28-event telemetry catalog, TPM 2.0 attestation stack, complete telemetry pipeline (DeploymentId field), Oodle 2.6-2.8, massive §71+§5cx corrections, MinaMeow community RE cross-verified, ARES 2024 absorbed, 67 EOS_AntiCheat APIs, svc installer mapped, launcher bootstrapper mapped. Dual-PKI byte-finding (§5eb). Launcher dev-commented Linux cert (§5ea). Epic EV cert decoded (§5dz). Backend kill-switch (§5dv). 173-identifier universe (§5ds). |
| `NEW_FINDINGS_INDEX.md` | 2.7 KB | Index of new byte-verified documents since last batch (Nov 22-23 window). 25+ VMP-architecture / import-analysis / TPM / string-inventory / instruction-distribution dossiers. Status: 684+ files total, 9,064 primary handlers byte-verified, 2,865 alt-dispatcher sites catalogued. |

### Static ceiling / what remains for dynamic (summary across inputs)

Items needing dynamic observation (can't be byte-recovered statically):
1. b.dll's custom API hash scheme (7,468 candidate qwords fail 100+ community schemes)
2. 13/15 IOCTL semantic names (shape-inferred)
3. VM bytecode op semantics (4,877 K3-indexed ops need lifting)
4. b.dll scanner init entry point (TLS ruled out; DllMain stubbed)
5. 55 unique syscall XOR constants (per-site runtime-computed)
6. Full VMP devirtualization at scale (13,774 natural-exit chains × ~500-2000 bytes)
7. Server-pushed runtime detection rules (needs live network capture)
8. Pool population values (2,837 resolver slots need live DriverEntry execution OR per-Windows-build symbol table)
9. Live CRL bytes + URL constant
10. Exact enforcement predicates of IRP_MJ_DEVICE_CONTROL pre-auth gate (§28)
11. 103-class handler-exit taxonomy per-class exit paths (§29)
12. `game.bin` byte-level layout (parser hub `0x1800fb2d2`; needs sample file or Dna devirt of b.dll ord 2 begin_session RVA `0x22DE30`)
13. libcurl endpoint → SPKI SHA-256 pin edges
14. a.dll decrypt trigger (even though the 34 MB payload claim was refuted; §27 still blocked)
15. Hashed driver-blacklist seeds (42 MB VMP exec blob)
16. TCB kernel-image hashing confirmation (strings present; xref absent even inside VMP blob)

Full tool chain already installed + ready for dynamic unlock: `pe-sieve`, `hollows_hunter`, `mal_unpack`, `MemProcFS`, HyperDbg, WinDbg CLI (`cdb`/`kd`), Volatility 3, pyghidra, flare-capa, hashdb-cli, pyvex, miasm, qiling, unicorn 2.1.4, capstone 5.0.7, iced-x86, LIEF, Dumpulator, Frida, z3-solver 5.4.1, Rust cargo 1.100.0, .NET SDK 8.0.421, cmake 4.4.4, Ninja, LLVM 23.1.6, MinGW GCC 16.2.0 UCRT, MSVC 19.51.36260, Ghidra 12.1.4 PUBLIC / 12.2 PUBLIC, Rizin 0.9.1. Built this session: VMPLift (with libcapstone.a + libunicorn.a via dlltool + nlohmann/json). In progress / blocked: Dna (Colton1skees VMProtect devirtualizer).
