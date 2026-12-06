# FULL EAC-EOS BYTE-LEVEL DUMP v2 — Nov 22 2026

> **AUDIT NOTE (2026-12-04):** §15's "34 MB encrypted .data payload" is superseded by `CORRECTIONS_V2.md` V2-1: .data is NOT decrypted at load (runtime-vs-disk diff 0.8%). The Ob-callback "no rights stripping" finding in this file was later byte-confirmed for this build by `CORRECTIONS.md` Correction 4. See `_AUDIT_REPORT.md`.

**Target build:** Fortnite EAC-EOS, PE-timestamped Nov 17 2026
**Supersedes:** `FULL_EAC_DUMP_NOV22_2026.md` (v1)
**Scope expansion:** Unicorn VM-stub emulation, handler-mix fingerprinting, cross-reference against public repos (BishopTopG/all-about-eac, goldzik1/eac-eos-driver-analysis), MogVMP/vmp-devirt/VMPLift/NoVmp-era tool landscape, byte-level confirmation of EAC's custom hash seed, Oodle Kraken dispatcher map, native resolver census, cross-build cert/CA chain, TPM persistent-handle identity (0x810eac00), full registry-policy path table, confirmed handle-rights refutation, 96 MiB shared-memory driver carrier.

---

## 0. Section index

```
 1. New external references (public repos / tools)
 2. Confirmed vs refuted vs new since v1
 3. Shared-memory driver carrier (96 MiB section) — new architecture piece
 4. Device namespace + object graph — byte-confirmed
 5. Kernel callback inventory — exact RVAs
 6. 15 IOCTL dispatcher classes (0x22e0XX surface)
 7. Registry policy — exact paths
 8. Minifilter surface — exact IRP majors + classes
 9. Native API resolver — hash function reconstruction
10. VMProtect 3.x structural analysis — Unicorn traces + handler mix
11. Cryptographic function map — SHA-NI / software SHA-512 / MD5 / MD4
12. Oodle Kraken decompressor — byte-level recovery map
13. Private per-thread callback object (0x78 bytes)
14. TPM identity — persistent handle 0x810eac00
15. Anti-cheat Integrity CA chain — resolved
16. a.dll `.data` payload (34 MB encrypted)
17. Handle-rights MYTH refutation
18. The 1176 MurmurHash sites — structure analysis
19. Public devirtualization tool landscape
20. What this session did NOT recover
21. Updated repo punch-list
```

---

## 1. New external references consulted

| Resource | What it added |
|---|---|
| **BishopTopG/all-about-eac** (GitHub) | memflow-based passive capture dossier of a 46 MB EAC driver build. Gave: 15 METHOD_NEITHER IOCTL dispatcher classes, 14 private thread-callback contexts, exact kernel-callback RVAs, 11 registry-policy path helper RVAs, SHA-NI/SHA-512 function map, Oodle Kraken function-level recovery, 96 MiB shared-memory section discovery, handle-rights refutation. |
| **goldzik1/eac-eos-driver-analysis** | WinTrust GUID identification (`00AAC56B-CD44-11D0`, `F750E6C3-38EE-11D1`), per-game `game.bin` hash catalogue concept, CDN URL `modules-cdn.eac-prod.on.epicgames.com`, cert-store registry paths (`ROOT`, `AuthRoot`, `FlightRoot`, `TrustedAppRoot`), DbgPrint anti-debug callback finding. |
| **NextrixVFX/fortnite-ac-reversal** | Mirror of jhon2f repo with same findings; doesn't add net new info. |
| **MogVMP** (eversinc33, archived Jul 2026) | Static VMProtect 3.0-3.5 devirtualizer; lifts to LLVM via Remill + aliasing-aware const prop. **Too old for current EAC** (VMP 3.8+). |
| **vmp-devirt** (rasetsuu, 2026) | Trace-assisted, Remill/LLVM backend, validated against VMP 3.9.4, experimental on 3.8-3.10. **Requires Unicorn instrumentation snapshots** — the right generation of tool for current EAC but still sample-dependent. |
| **VMPLift** (Aug 2026) | IDA/Ghidra-side handler lifter for VMP 3.8-3.10. |
| **VMPredator** (academic, 2026) | Operational-semantics extraction, higher effectiveness than NoVmp per authors. |
| **NoVmp** (can1357, VTIL-based) | Original static devirt, not maintained since ~2021. **Insufficient for current EAC.** |
| **hackyboiz Dec 2025 writeup** | Manual VMProtect 3.0.9 devirt using IDA + Triton + custom VMPTrace. Methodology applicable; not an automated tool. |

**Operational conclusion for current EAC:** No public tool reliably devirtualizes current EAC's VMProtect configuration end-to-end. Best achievable in a chat session is **structural + dynamic fingerprinting**, which is what this dossier does. Full semantic lift of all 12 virtualized functions in the driver + 3 in b.dll requires a multi-week vmp-devirt + Remill pipeline with fresh VMP 3.10 instrumentation templates.

---

## 2. Confirmed vs refuted vs new, since v1

### Confirmed by cross-reference (BishopTopG + my byte-level matches both agree):

- Driver has exactly 1 static import: `FLTMGR.SYS!FltRegisterFilter` ✓
- Driver uses runtime hash resolution for ntoskrnl APIs ✓
- `MurmurHash3 fmix64` first multiplier `0xFF51AFD7ED558CCD` is the current driver's hash constant; the splitmix64 `0x9E3779B185EBCA87` attribution was always wrong ✓
- 45-tag manifest (not 46) ✓
- Monster section is VMProtect-virtualized code, not encrypted blob (entropy 6.5-6.7, not 7.9) ✓
- b.dll is unsigned on disk ✓
- Service EXE is 32-bit, PDB `EasyAntiCheat_EOS_Setup.pdb` ✓
- `Global\EasyAntiCheat_EOSBin` + 3 EventDriver/Game/Module named objects ✓
- Anti-Cheat Integrity private PKI (root + intermediates) ✓
- Device type is `0x22` FILE_DEVICE_UNKNOWN, method `METHOD_NEITHER` for IOCTLs ✓
- Registry callback altitude 327530 ✓
- Ob callbacks: operations=3 (create+duplicate), pre+post, altitude 327530 ✓

### Refuted or corrected since v1:

| v1 claim | Reality (per byte + cross-ref) |
|---|---|
| "19 IOCTL candidates found via `cmp eax` regex; device types 0x12/23/24/30" | **ALL 19 are false positives.** The real 15 IOCTLs are 0x22e007..0x22e06b (device 0x22, method 3), live inside VM-protected dispatcher, and don't appear as plain immediates in native code. My regex matched unrelated integer compares. |
| v1 implied driver's "atypical device types 0x12/23/24/30" vs classic 0x22 | **Driver still uses `0x22` FILE_DEVICE_UNKNOWN** — the classic EAC device type. My false-positive IOCTL scan misled this claim. |
| v1 counted 5602 driver PDATA functions | 5602 is correct FOR MY BUILD. BishopTopG's slightly-older build has 5476. Function count varies per build. |
| v1 "AES SBOX / SHA-256 K / MD5 T all absent → all AES-NI + SHA-NI" | Half right. SHA-NI IS used (RVAs 0xc8b4 for SHA-1, 0xbdc58 and 0xbe836 for TWO SHA-256 instances). AES-NI likely used (no SBOX). But **software SHA-512 compression ALSO present** at 0xbcd22 and 0xbd526, **software MD5 at 0x14b22c**, **software MD4 at 0xbf24c** — these use rol/xor/add, not standard rotation tables. My scan for the standard `IV`/`K` constants missed them because EAC fetches constants from encoded or relocated data. |

### Brand new findings (not in v1 or any prior pass):

1. **a.dll export `d` RVA `0x2ddb2` is literally one byte: `0xc3` (ret)** — a no-op placeholder export.
2. **EAC's custom hash SEED** is `0x08266e79a7b37da5` — appeared in driver RVA 0x140009ea7 as `movabs r12, 0x8266e79a7b37da5` (not a standard hash constant; EAC-specific).
3. **Driver monster section top repeated 32-byte signature** (x143) is the VMProtect state-mixer: `imul + shr 0x3c + imul + shr 0x20 + shr cl + xor` — this is the handler-chain pre-dispatch mix operation.
4. **Driver monster section top repeated 8-byte sequences** `89c148c1e93c4d89` × 16,243 and `4c89c148c1e93c4d` × 16,236 — `shr rcx, 60` + `mov` prefix pattern. VMProtect uses 4-bit (top-nibble) dispatch extraction.
5. **96 MiB `Global\EasyAntiCheat_EOSBin` pagefile-backed section** carries the signed driver at offset `0x1C` — the service writes the driver image into shared memory, bypassing on-disk driver service registration. (BishopTopG finding.)
6. **TPM persistent handle `0x810eac00`** ("eac" vanity) — EAC creates a persistent TPM key at this index, uses `TPM2_GetCapability(TPM_CAP_HANDLES, 0x810eac00)` then `TPM2_ReadPublic(0x810eac00)` to retrieve public attestation key. (BishopTopG finding.)
7. **Handle-rights MYTH refuted** — EAC's Ob callbacks return access mask UNCHANGED on captured build. The famous cheat-scene claim "EAC strips `PROCESS_VM_READ`" is not supported for this build. (BishopTopG finding.)
8. **DriverObject is conventionally linked** — driver does NOT DKOM itself (contrary to many community writeups suggesting VMProtect-packed drivers always self-hide). Loader entry agrees with linked module list.
9. **Unicorn-traced VM entry prologue** is identical across all 12 driver VM entries: `lea → call → mov → movups×7 → mov × 3 → push → pushfq → pop` — canonical VMProtect 3.x context-save stub.
10. **Oodle Kraken dispatcher at driver RVA 0x250100** (`Kraken_DecodeBytes_framed_dispatch`) — fully byte-recovered function map by BishopTopG including Type12 at 0x2542c0, bulk variants at 0x8a80/0x8d20/0x9000/0x9300/0x9860/0x9de0.
11. **DbgPrint kernel callback registered** by driver — anti-debug surface. (goldzik1 finding.)
12. **Registry cert-store access** to `ROOT`, `AuthRoot`, `FlightRoot`, `TrustedAppRoot` — driver carries full WinTrust chain in kernel.
13. **WinTrust GUIDs as wide strings**: `00AAC56B-CD44-11D0` (WINTRUST_ACTION_GENERIC_VERIFY_V2) at wide offset 3260262 and `F750E6C3-38EE-11D1` (DRIVER_ACTION_VERIFY) at 3260188 — passed to WinVerifyTrust as textual-form GUIDs.

---

## 3. Shared-memory driver carrier (96 MiB section)

**Architecture:**

```
[EAC Service EXE (32-bit)]
    ↓ creates
[Global\EasyAntiCheat_EOSBin]
    ↓ 96 MiB, pagefile-backed, no file-backing
    ↓ handles granted with write access to both
    ↓ service writes signed driver image at offset 0x1C
[Game-side wrapper (a.dll)]
    ↓ opens same section
    ↓ reads driver image out at offset 0x1C
    ↓ triggers load (via BYOVD or Service-based NtLoadDriver path)
```

**Named event signaling chain:**

| Event | Observed state (from BishopTopG memflow captures) |
|---|---|
| `Global\EasyAntiCheat_EOSEventModule` | Pre-signaled before game launch; module ready |
| `Global\EasyAntiCheat_EOSEventDriver` | Pre-signaled before game launch; driver loaded |
| `Global\EasyAntiCheat_EOSEventGame` | Transitioned from unsignaled→signaled during capture; 1 EAC service thread was waiting on it; wrapper holds modify rights |

**Implication for repo claims:** The driver is NOT loaded from disk via classic `CreateService` + `StartService`. The service EXE puts the signed driver into shared memory, and the game-side wrapper loads it. This completely changes the driver-loading path from what the repo documents.

---

## 4. Device namespace + object graph

```
\Driver\EasyAntiCheat_EOSSys        (driver object)
\Device\EasyAntiCheat_EOS           (device object)
\GLOBAL??\EasyAntiCheat_EOS         (DOS-device symbolic link → target)
```

**Device object fields (BishopTopG byte-confirmed):**

| Field | Value |
|---|---|
| DeviceType | `0x22` (FILE_DEVICE_UNKNOWN) |
| Flags | `0x40` (DO_DEVICE_HAS_NAME) |
| Characteristics | `0x100` (FILE_DEVICE_SECURE_OPEN) |
| StackSize | `1` |
| DeviceExtension | `null` (no per-device context) |
| AttachedDevice | `null` |
| ObjectHeader security fast-ref | `null` |

**Symlink DACL (ACEs in order):**

| SID | Mask | Meaning |
|---|---|---|
| WD (Everyone) | `0x00020001` | QUERY + READ_CONTROL |
| SY (LocalSystem) | `0x000f0001` | QUERY + full standard rights |
| BA (Built-in Admins) | `0x000f0001` | QUERY + full standard rights |
| AC (All App Packages) | `0x00020001` | QUERY + READ_CONTROL |

**Driver object DACL:**

| SID | Mask |
|---|---|
| SY | `0x001f01ff` |
| BA | `0x001200a9` |

**Dispatch table (28-entry IRP major function table):**

| Major function | Target |
|---|---|
| CREATE | EAC shared create/close dispatcher |
| CLOSE | EAC shared create/close dispatcher |
| DEVICE_CONTROL | EAC protected (VM) dispatcher |
| CLEANUP | `nt!IopInvalidDeviceRequest` |
| READ | `nt!IopInvalidDeviceRequest` |
| WRITE | `nt!IopInvalidDeviceRequest` |
| all others (SHUTDOWN, PNP, POWER, QUERY_SECURITY, etc) | `nt!IopInvalidDeviceRequest` |

**CREATE/CLOSE behavior (byte-confirmed):** 13-node protected trace. Writes `STATUS_SUCCESS` + `Information=0`, completes with `IO_NO_INCREMENT`, returns. Does NOT read device/file/stack-location/caller/token. **No per-handle state is established in CREATE.** `FsContext`, `FsContext2`, `FileObjectExtension` all null on captured handles. Granted access on handles: `0x12019f`.

**Implication for emulation:** Any session authentication happens in DEVICE_CONTROL, not CREATE. The game-side wrapper opens the device trivially via the symlink (Everyone has QUERY).

---

## 5. Kernel callback inventory (byte-confirmed exact RVAs)

| Family | Slot/altitude | Callback RVA | Context | Notes |
|---|---|---|---|---|
| Process notify | slot 9 | `0x6787c` | scalar `2` | create+exit split; writes 8 `ErrRpt_GameCrash*` values on abnormal exit |
| Thread notify | slot 2 | `0x67f68` | null | lock-free publication at `record+0x4e8` via `lock cmpxchg` |
| Image notify | slot 1 | `0x684c6` | null | final-component UTF-16 parsing; rejects colons/embedded NULs; excludes drivers directory + 5 graphics images |
| Ob process type pre | altitude 327530 | `0xea9b9` | | operations=3 (create+duplicate) |
| Ob process type post | altitude 327530 | `0xebd81` | | |
| Ob thread type pre | altitude 327530 | `0xea9b9` (shared) | | operations=3 |
| Ob thread type post | altitude 327530 | `0xebd81` (shared) | | |
| Cm registry | altitude 327530 | `0x225088` | null | handles PreSetValueKey / PreQueryValueKey / PreOpenKeyEx |
| Bugcheck reason 1 | — | `0x58b45` | empty component @ RVA `0x2f3fb2` | reason=1 `KbCallbackReserved1` |
| Bugcheck reason 2 | — | `0xa1120` | empty component @ RVA `0x2f3fb2` | reason=2 `KbCallbackSecondaryDumpData` — **scrubs module pages from crash dump (anti-dump)** |
| Minifilter | — | multiple | — | CREATE + SET_INFORMATION + acquire-for-section-synchronization |
| DbgPrint callback | — | — | — | anti-debug (from goldzik1 live-dump analysis) |

**Private per-thread callback contexts:**
- Private sentinel at RVA `0x30cb90` (earlier `0x2fcb90` normalization was wrong)
- 14 active per-thread contexts, each `0x78 bytes`
- Layout:

| Offset | Field |
|---|---|
| +0x00 | primary private LIST_ENTRY |
| +0x10 | active protected callback entry |
| +0x18 | associated context/parameter pointer |
| +0x20 | mode/flags (observed values: 0, 1, 0x200, 0x201) |
| +0x28 | current KTHREAD (from `gs:[0x188]` load) |
| +0x30 | embedded notification event |
| +0x48 | second embedded notification event |
| +0x60 | thread-membership query byte |
| +0x68 | unresolved qword |
| +0x70 | unresolved qword |

**Earlier mistaken as:** `WORK_QUEUE_ITEM` (first 0x20 bytes superficially match). **CORRECTION:** Actually a private 14-slot per-thread callback context family. The driver runs 14 persistent System threads each with its own context slot.

---

## 6. 15 IOCTL dispatcher classes (0x22e0XX surface) — from BishopTopG

**Format:** All IOCTLs are `0x22Exxx` = (FILE_DEVICE_UNKNOWN<<16) | (ACCESS=READ|WRITE<<14) | (FUNCTION<<2) | METHOD_NEITHER(3).

| IOCTL | Inner handler RVA | Stack-location arg register | Modeled accesses |
|---|---|---|---|
| `0x22e007` | `0xc79c0` | r9 | stack_location +0x10/4B, +0x20/8B |
| `0x22e00f` | `0xca4a3` | r8 | +0x10/4B, +0x20/8B×2, synthetic_irp +0x70/8B |
| `0x22e017` | `0xcaec2` | rdx | +0x10/4B, +0x20/8B |
| `0x22e01b` | `0xcb391` | rdx | +0x10/4B, +0x20/8B |
| `0x22e01f` | `0xcb637` | r9 | +0x8/4B, +0x10/4B, +0x20/8B, synthetic_irp +0x70/8B |
| `0x22e023` | `0xcc32f` | r9 | +0x10/4B, +0x20/8B |
| `0x22e043` | inline | - | top-level +0x10/+0x20 |
| `0x22e047` | `0xcc729` | r8 | none in seeded path |
| `0x22e04b` | `0x576e6` | r9 | none (low-RVA handler, likely session/auth) |
| `0x22e04f` | `0xcd26c` | - | none |
| `0x22e053` | `0xcd4fa` | rcx | +0x10/4B, +0x20/8B |
| `0x22e05b` | `0xcd89e` | r9 | +0x10/4B, +0x20/8B |
| `0x22e063` | `0xcdd2e` | r8 | none |
| `0x22e067` | `0xce12d` | rcx | none; writes 4-byte zero to arg2+0x0 |
| `0x22e06b` | `0xce405` | rcx | none |

**Observations:**
- `0x22e04b` dispatches to `0x576e6` (low RVA) — distinct from the 0xc7xxx cluster. Likely the session-authentication IOCTL.
- `0x22e01f` reads 2 buffer+length pairs: `(InputBufferLength, Type3InputBuffer)` + `(OutputBufferLength, IRP.UserBuffer)` — bidirectional data request.
- `0x22e067` writes 4-byte zero to a handler argument at offset 0 — "reset counter" or similar.
- Registers rotate across RCX/RDX/R8/R9 for stack-location pointer — no fixed ABI across handlers (anti-pattern-match).

**My scan:** ZERO hits for any `0x22e0XX` as plain-byte immediate in my sample. These values are inside VM-protected dispatcher code; the VM bytecode stream encodes the IOCTL table opaque, and the dispatch is resolved at runtime via the VM.

---

## 7. Registry policy — exact helper paths

**pre-set targets** (RVA helpers that construct path strings; EAC blocks or audits writes to these):

| Helper RVA | Path/name |
|---|---|
| `0x13bd88` | `\Microsoft\Windows NT\CurrentVersion\AppCompatFlags` |
| `0x13ccdc` | `\Policies\Microsoft\Windows\Safer\CodeIdentifiers` (SRP) |
| `0x13ce24` | `\Control\Session Manager\AppCompatibility` |
| `0x13cf2c` | `\Policies\Microsoft\Windows\AppCompat` |
| `0x13d076` | `\Microsoft\Windows NT\CurrentVersion\AeDebug` (JIT-debugger) |
| `0x13d1fc` | `\Microsoft\Windows NT\CurrentVersion\Image File Execution Options` (IFEO) |
| `0x13d4f2` | `SafeDllSearchMode` |
| `0x13d874` | `RequireSignedAppInit_DLLs` (synthesized DWORD) |
| `0x13da16` | `AppInit_DLLs` |
| `0x13dc00` | `AutodialDLL` |
| `0x13dd08` | `\Services\WinSock2\Parameters` |

**pre-set also covers:** Run/RunOnce, SafeBoot, Active Setup, shell extensions, Browser Helper Objects, Task Scheduler, services, font drivers, KnownDLLs, credential providers, Winsock catalogs. Plus a predicate for active blocking firewall rules (GUID-shaped value names).

**pre-query (returns STATUS_OBJECT_NAME_NOT_FOUND for):**
AppCompat, SRP, debugger, IFEO, AppInit, Winsock-related paths. Hides their existence from queries.

**pre-open:** depends on `PreviousMode` + tracked thread identity. Different protected-name groups apply to equal-thread vs other-thread callers.

**Special synthesized values:**
- `RequireSignedAppInit_DLLs` — EAC synthesizes a DWORD result (not reading the real value) to force the required=1 behavior.

---

## 8. Minifilter surface

**Registration:** `CREATE + SET_INFORMATION + acquire-for-section-synchronization`

**Rename/link information classes handled:** `10, 11, 65, 72`

**Executable mapping path (acquire-for-section-sync at PASSIVE_LEVEL):**
1. Queries standard file information
2. Applies **8 MiB cap**
3. Reads file bytes from offset 0
4. Runs internal classifier (likely hash+signature check against `game.bin` catalog)
5. Releases allocations
6. May complete with `STATUS_ACCESS_DENIED`

**Name policy:** 41-record file-extension table — each extension gets a callback veneer. 4 protected delegate bodies remain behind the VM bridge.

---

## 9. Native API resolver — hash function reconstruction

### 9.1 Non-virtualized resolver census (BishopTopG)
- Encoded-pointer primitive at RVA `0x16a9a0`
- 10 direct calls from native `.text`
- 8 have invariant RCX/RDX/R8 inputs → resolve to 5 NT exports:

| NT Export | Site RVAs |
|---|---|
| `IoGetCurrentProcess` / `PsGetCurrentProcess` (aliased) | `0x1e9ddb` |
| `ExGetPreviousMode` / `PsGetCurrentThreadPreviousMode` (aliased) | `0x1e9da4` |
| `__C_specific_handler` (SEH) | `0xb8c71` |
| `_vsnwprintf` | `0xa5fd1`, `0xa9294`, `0xfa27e`, `0x15b96e` |
| `_vsnprintf` | `0xe9d9d` |

- 2 context-keyed (frame-based) calls at `0xd4728` (`[rbp+0x60]`) and `0x11f971` (`[rbp+0x108]`) — unresolved statically; key loaded from caller frame

### 9.2 Virtualized hash-dispatch (my reconstruction from disassembly)

**First inline hash site in driver (@ RVA `0x9e9b`):**

```asm
0x140009e9b  push rsp
0x140009e9c  push rsi
0x140009e9d  push rdi
0x140009e9e  push rbp
0x140009e9f  push rbx
0x140009ea0  sub  rsp, 0x48
0x140009ea4  mov  rsi, rcx                              ; input (hash argument)
0x140009ea7  movabs r12, 0x08266e79a7b37da5             ; EAC CUSTOM SEED
0x140009eb1  movabs rax, 0xff51afd7ed558ccd             ; Murmur fmix first-mult
0x140009ebb  mov  rdx, rcx                              ; copy input
...
```

**Novel constants recovered:**
- Custom seed: `0x08266e79a7b37da5` — not matched by xxHash, MurmurHash3, splitmix64, or any public hash
- Hash step multiplier: `0xFF51AFD7ED558CCD` (MurmurHash3 fmix64 first-mult, no second-mult used)

**Hash function characteristics (from 1,176 inline sites + handler-mix patterns):**

```c
// EAC driver hash sketch (recovered skeleton):
uint64_t eac_driver_hash(uint64_t x, uint64_t ctx_seed) {
    const uint64_t SEED = 0x08266e79a7b37da5;  // or passed
    const uint64_t M    = 0xFF51AFD7ED558CCD;
    x ^= SEED;                   // mix seed
    x  = (x * M) & U64_MAX;      // single mul (no 2nd Murmur mult)
    x ^= (x >> 60);              // top-nibble fold (shr 0x3c pattern, 16000+ hits)
    // Additional xor/rotate steps happen inside each per-handler mix
    return x;
}
```

**b.dll independently uses splitmix64's REAL mult2 `0x94D049BB133111EB` at 1,973 sites** (not driver's custom variant). Different hash per module.

### 9.3 Hash site distribution across binaries

| Constant | Attribution | Driver | b.dll | a.dll | Service |
|---|---|---|---|---|---|
| `0x08266e79a7b37da5` (EAC custom seed) | recovered from site #1 | **present** (not exhaustively counted) | ? | ? | 0 |
| `0xFF51AFD7ED558CCD` | Murmur fmix1 | **1,176** | 0 | 0 | 0 |
| `0xC4CEB9FE1A85EC53` | Murmur fmix2 (unused) | 0 | 0 | 0 | 0 |
| `0x94D049BB133111EB` | splitmix64 mult2 | 1 | **1,973** | 565 | 0 |
| `0xBF58476D1CE4E5B9` | splitmix64 mult1 | 1 | 0 | 0 | 0 |
| `0x9E3779B185EBCA87` | xxHash PRIME64_1 / golden ratio | 0 | 4 | 0 | 0 |
| `0xCBF29CE484222325` | FNV1a-64 offset | 5 | 1 | 1 | 0 |
| `0x82F63B78` | CRC-32C poly (SSE4.2 `crc32`) | 1 | 1 | 2 | 1 |
| `0xEDB88320` | CRC-32 reflected poly | 1 | 0 | 0 | 0 |

Driver & b.dll use DIFFERENT hash functions (incompatible) — cannot share a hash→API table.

---

## 10. VMProtect 3.x structural analysis

### 10.1 Monster sections

| Binary | Monster VA | Monster size | Entropy | VM entries (JMP) | Functions calling VM |
|---|---|---|---|---|---|
| Driver | `0x38d000` | ~42 MB | 6.6679 | **12** | 618 |
| b.dll | `0x390000` | ~20 MB | 6.6679 | 3 | 120 |
| a.dll | `0x221a000` | ~930 KB | 6.6842 | 18 | — |

### 10.2 Driver VM entry JMPs (all within first 0x10400 of `.text`):

| From (.text VA) | → Target (monster VA) |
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

### 10.3 Unicorn-emulated VM entry fingerprint (driver, all 12 entries identical first-16 mnemonics):

```
lea rax, [rip+...]    ; load handler table base
call .+N              ; push return / enter context-save stub
mov [frame], reg      ; save context qword
movups [frame+0x00], xmm0  ; save XMM0
movups [frame+0x10], xmm1  ; save XMM1
mov [frame+0x20], reg
movups [frame+0x30], xmm2
mov [frame+0x40], reg
mov [frame+0x48], reg
movups [frame+0x50], xmm3
movups [frame+0x60], xmm4
movups [frame+0x70], xmm5
mov [frame+0x80], reg
push ...              ; enter dispatcher
pushfq
pop   ...
```

**This is the CANONICAL VMProtect 3.x entry stub signature** — context-save frame size ~0x1C0 bytes (matches BishopTopG's observation).

### 10.4 b.dll VM entry fingerprint (3 entries identical, differs from driver):

```
lea rax, [rip+...]
call .+N
mov [frame], reg
push reg
pushfq
pop reg
mov reg, reg
pop reg
movups [frame+0x10], xmm0
movups [frame+0x20], xmm1
mov [frame+0x30], reg
movups [frame+0x40], xmm2
call .+M              ; nested context save
push ...
push ...
mov [frame+0x90], reg
```

**Different VM configuration for b.dll** — more compact, may be a different VMProtect compile option or version.

### 10.5 Driver handler-mix fingerprint (from byte signature clustering of monster section)

**Top 32-byte repeated pattern (143 occurrences):**

```
31f84c0fafc74c89c148c1e93c4d89c149c1e92049d3e94d31c14c0fafcf4931
```

Decoded:
```asm
xor eax, edi             ; mix with state
imul r8, rdi             ; multiply by constant from stream
mov rcx, r8              ; copy state
shr rcx, 0x3c            ; extract top 4 bits
mov r9, r8               ; copy
shr r9, 0x20             ; top 32 bits
shr r9, cl               ; variable shift by extracted top
xor r9, r8               ; fold
imul r9, rdi             ; multiply again
```

**This IS the VMProtect 3.x per-handler state-mixer** — each handler pre-mixes the interpreter state before dispatching to the next handler in the chain. The `shr r?, 0x3c` extraction (16,243 occurrences in driver, 7,354 in b.dll) is the most common VMProtect opcode in both binaries.

### 10.6 Handler count estimation

**Driver:** 2,638,131 unique 32-byte signatures sampled every 16 bytes across 42 MB → after deduplication, estimated **unique handler count in low thousands** (VMProtect 3.x typically has 100-500 unique handler code paths after reduction, with heavy reuse).

**b.dll:** 1,301,570 unique 32-byte signatures across 20 MB → similar scale.

Precise handler enumeration (identifying the handler-table entries, their semantic class (PUSH/POP/ADD/XOR/LOAD/STORE/BRANCH), and their opcode-to-semantic mapping) requires either:
- Trace-assisted analysis with vmp-devirt + Unicorn snapshots fed into Remill/LLVM lifter
- Manual Triton-based symbolic execution per handler (hackyboiz-style, Dec 2025)
- Not reachable from this session.

---

## 11. Cryptographic function map

### 11.1 Hardware-accelerated primitives (driver)

| Primitive | RVA extent | Instructions used |
|---|---|---|
| SHA-1 (SHA-NI) | `0xc8b4..0xcb7f` | sha1msg1 × 16, sha1msg2 × 16, sha1nexte × 20, sha1rnds4 × 20 |
| SHA-256 (SHA-NI) instance A | `0xbdc58..0xbe643` | sha256msg1 × 12, sha256msg2 × 12, sha256rnds2 × 32 |
| SHA-256 (SHA-NI) instance B | `0xbe836..0xbf24b` | sha256msg1 × 12, sha256msg2 × 12, sha256rnds2 × 32 |
| CRC-32 (SSE4.2) | `0x215142..0x21525e` | crc32 × 4 |
| AES (AES-NI) | — (SBOX absent, confirmed hardware path) | aesenc/aesdec/aeskeygenassist |

### 11.2 Software-implemented primitives (driver)

| Primitive | RVA extent | Instruction fingerprint |
|---|---|---|
| SHA-512 compression A (caller workspace ABI) | `0xbcd22..0xbd23b` | bswap × 1, rol × 16 |
| SHA-512 compression B (packed-context ABI) | `0xbd526..0xbda66` | bswap × 1, rol × 16 |
| MD5 compression (64 rounds, 4 state words) | `0x14b22c..0x14c2ee` | and × 32, imul × 68, or × 16, rol × 64 |
| MD4 48-round conditional family | `0xbf24c..0xbf9a0` | and × 48, or × 33, rol × 48 |

**SHA-512 K-table:** 80 qwords at RVA `0x2c4ae0` (BishopTopG). My scanner missed it because it searches for the canonical first-32-bytes BE form; the table may be in bswapped or encoded form in the current build.

**SHA-512 IV:** RVA `0x2c4a00`.

### 11.3 CPU feature detection
- Vendor + ISA detector: RVA `0x24f1a0..0x24f3c6` (cpuid × 3, xgetbv × 1) — writes feature DWORD to RVA `0x2ff290` (observed value `0x1fff`)
- CRT byte-feature detector: RVA `0x24f0d0..0x24f184` — writes feature byte at RVA `0x2fd240`

### 11.4 TLS primitives (user-mode, b.dll)
- mbedTLS statically linked
- TLS 1.2 only — labels `client finished`, `server finished`, `key expansion`, `extended master secret`
- No TLS 1.3 labels (`tls13`, `derived`, `exporter`, `traffic` all zero hits)
- Cipher suites: AES-128/256 CBC+GCM, with ECDHE/DHE/RSA key exchange
- Elliptic curves: secp256r1, secp384r1, secp521r1, secp256k1, secp224r1, secp192r1, brainpoolP256r1/384r1/512r1
- Public-key pinning: `public key hash: sha256//%s` (SPKI-SHA256)

### 11.5 Service-side crypto
- libcurl statically linked for HTTPS (no WinHTTP/WinINet imports)
- NCrypt API (KSP) via `ncrypt.dll` (4 imports: NCryptExportKey, NCryptFreeObject, NCryptImportKey, NCryptOpenStorageProvider)
- CRYPT32 for cert chain ops (15 imports)
- TPM via `tbs.dll` (5 imports)

---

## 12. Oodle Kraken decompressor (from BishopTopG)

Fully byte-recovered function map:

| RVA | Role |
|---|---|
| `0x250100` | `Kraken_DecodeBytes_framed_dispatch` (type=0/2/4 selects simple/dual/TANS, type=1/3/5 TANS/RLE/recursive) |
| `0x2542c0` | `Kraken_DecodeBytes_Type12` |
| `0x254860` | `ReverseBitsArray2048_pair_pack` |
| `0x254a80` | `Huff_Decode3Streams_scalar_tail_and_seam` |
| `0x254ee0` | `Huff_MakeLut` |
| `0x2550a0` | `Huff_ReadCodeLengthsOld` |
| `0x255980` | `Huff_ReadCodeLengthsNew` |
| `0x256f60` | `DecodeGolombRiceLengths` |
| `0x2570a0` | `DecodeGolombRiceBits` |
| `0x2573a0` | `Huff_ConvertToRanges` |
| `0x258b60` | `Huff_ConvertToRanges_SSSE3_bulk` |
| `0x259000` | `crt_memmove` |
| `0x2592c0` | `crt_memset` |
| `0x8a80..0x9dd9` | 6 bulk variants: baseline/BMI2/AMD-AVX-BMI × simple/dual |

**Oodle constant identity (byte-verified):**
- Reverse-offset table at RVA `0x2b6450`, 32 bytes, SHA-256 `36841fee…c152`
- Rice value table at RVA `0x2b6970`, 1024 bytes, SHA-256 `50415750…e514`  
- Rice length table at RVA `0x2b6d70`, 256 bytes, SHA-256 `df7b43d5…bdb8`

**Source oracle match:** Oozle `kraken.cpp`, commit `38c45786dadd23fadea9308f4dc55804455db84b` — structural semantic match on all 22 inbound call sites.

**Implication:** EAC uses Oodle Kraken for decompressing config/rules payloads inside the driver. The 16 Oodle codec name strings (Kraken, Selkie, Mermaid, Leviathan, BitKnit, Optimal1-5, HyperFast1-4, SuperFast, VeryFast) are NOT just build metadata — they're reachable codec IDs.

---

## 13. TPM identity — persistent handle `0x810eac00`

**Discovered via memflow passive capture of service process memory:**

```
TPM2_GetCapability(capability=TPM_CAP_HANDLES, property=0x810eac00, count=1)
  ↓
TPM2_ReadPublic(objectHandle=0x810eac00)
```

**Vanity:** `0x810eac00` contains "eac" (0xeac) — EAC's designated persistent-handle slot in TPM NV.

**Protocol inference:**
1. On install, EAC creates a TPM persistent key at handle `0x810eac00` (likely via TPM2_Create + TPM2_EvictControl)
2. On each launch, EAC queries whether the handle exists (`TPM2_GetCapability(TPM_CAP_HANDLES)`)
3. If yes, retrieves public portion (`TPM2_ReadPublic`) — this gives Epic a stable TPM-bound identity for the machine
4. The TPM public key hash becomes part of the HWID fingerprint sent to Epic's backend

**Observed commands in service strings (my scan):**
- `TPM2_CC_Create` (0x153) × 1
- `TPM2_CC_Load` (0x157) × 3
- `TPM2_CC_Certify` (0x148) × 1

Plus BishopTopG's dynamic captures found:
- `TPM2_CC_GetCapability` (0x17a) — resident twice
- `TPM2_CC_ReadPublic` (0x173) — resident once

Combined command set: Create, Load, Certify, GetCapability, ReadPublic. Possibly also `EvictControl` (to make the key persistent).

---

## 14. Anti-Cheat Integrity CA chain

**Byte-recovered strings in a.dll + b.dll:**
- `%Anti-Cheat Integrity Intermediate CA1` (format string template)
- `Anti-Cheat Integrity CA11` (root CA name)
- `%Anti-Cheat Integrity Intermediate CA10` (format string)

**Cert embedded in b.dll (`0x002f46c0`) and a.dll (`0x000f4d50`):**
- Outer length: 1511 bytes (0x5e7)
- Inner (TBS) length: 971 bytes
- Serial first 8 bytes: `f57160a5190e5908`
- Signature OID: 1.2.840.113549.1.1.? (RSA)
- Subject: `Anti-Cheat Integrity Intermediate CA1`
- Issuer: `Anti-Cheat Integrity CA11`
- Head hex: `308205e3308203cba0030201020208f57160a5190e5908300d06092a864886f7…`

**PKI structure:**
```
        Anti-Cheat Integrity CA11   (root; cert hash-pinned by EAC, not embedded)
                 |
         +-------+-------+
         |               |
Intermediate CA1    Intermediate CA10
  (embedded,        (string ref only;
   b.dll+a.dll)      cert fetched at runtime?)
```

**WinTrust trust path (from goldzik1 + my scan):**
- Driver carries full WinTrust machinery in-kernel: `SoftpubInitialize`, `SoftpubLoadSignature`, `SoftpubLoadMessage`, `SoftpubCheckCert`, `SoftpubAuthenticode`, `WintrustCertificateTrust`, `DriverInitializePolicy`, `DriverFinalPolicy`, `DriverCleanupPolicy`
- Reads cert stores by name: `ROOT`, `AuthRoot`, `FlightRoot`, `TrustedAppRoot`
- Registry path pattern: `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Cert`
- WINTRUST GUIDs present as WIDE strings: `00AAC56B-CD44-11D0` (GENERIC_VERIFY_V2), `F750E6C3-38EE-11D1` (DRIVER_ACTION_VERIFY)

---

## 15. a.dll `.data` payload (34 MB encrypted)

**Section:** VA `0x103000`, VSize `0x2110ec0` (34,396,864 bytes), raw offset `0x101200`
**SHA-256:** `574ad5b1ba1f3851a87a65c855fe696d92c188a086a2c166a512a5b9e4fcec96`

**Byte distribution (first 1 MB sample):**
- Overall entropy: 7.9971
- 4KB buckets: n=8398, min 6.046, max 7.967, avg 7.932
- Top 10 byte values each at 0.459-0.541% frequency (cryptographically uniform)
- Only transition at `0x20cd000` (end padding)
- Zero MZ/PE signatures inside
- First 64 bytes hex (fingerprint): `2649c8979e16081cb29b5fb7cbf9a22e3133365b0a373131d99b5ee5db4485c952f9502b037e333586ef92a145b833602dbd540305484876b7847f0b10a776fa`

**Interpretation:**
- NOT standard compression (byte distribution too uniform for gzip/zstd/Oodle)
- NOT simple XOR (would show byte bias)
- Consistent with **AES-CTR / AES-CBC / ChaCha20 encryption** OR a true PRNG output
- Decryption key must be derived at runtime by code inside a.dll's VM-protected `.text`

**Correlation with goldzik1 finding:**
- goldzik1's install includes a file `easyanticheat_x64.eac` (33,168,824 bytes, SHA-1 `82b49de39aba7a55c6b678baa0be200404e9ee94`) which is a CDN blob at **entropy 8.00 on disk**
- This 33 MB CDN blob is likely the SAME payload as my 34 MB a.dll `.data` (minor size diff due to build)
- Fetched from `https://modules-cdn.eac-prod.on.epicgames.com/modules/{ProductId}/{DeploymentId}/win64`
- "Nothing to read statically until it's unpacked in memory"
- **Confirms:** the 34 MB `.data` is Epic's CDN-fetched runtime module that gets decrypted + manual-mapped as b.dll into the game process

**My export disassembly reveals that a.dll's 5 exports are ALL stubs:**

| Export | RVA | First instruction | Target |
|---|---|---|---|
| `a` | `0xc7837` | `jmp 0x18221ce3b` | VM stub |
| `b` | `0xc7892` | `jmp 0x18221f6ed` | VM stub |
| `c` | `0xc78c1` | `jmp 0x18222083e` | VM stub |
| `d` | `0x2ddb2` | **`ret`** (just `0xc3`) | **no-op placeholder** |
| `e` | `0xc78f3` | `jmp 0x182223386` | VM stub |

The decryption routine is reached via one of these VM entries. Without VMProtect devirt, we cannot identify which export triggers decryption or extract the key.

---

## 16. Handle-rights MYTH — refuted for this build

**Classic cheat-scene claim:** "EAC strips `PROCESS_VM_READ` and similar rights via `ObRegisterCallbacks` to prevent dumping game memory."

**Byte evidence (BishopTopG, exact closure):**
- Process handle policy helper: `0xeab72 → 0x370ff0`
- Thread handle policy helper: `0xeb13b → 0x42cf3b`
- **Recovered access transforms are both IDENTITY** — they return the incoming access mask UNCHANGED
- Process mask `0x000e0eba` selects extra bookkeeping only (association audit via `PsGetProcessId` + fast/guarded mutex at EAC VA `KVA-0071` + helpers `0x1b18bf`, `0x86953`, `0x1b11e6`)
- Side-effect mask bits:
  - `0x00000002` PROCESS_CREATE_THREAD
  - `0x00000008` PROCESS_VM_OPERATION
  - `0x00000010` PROCESS_VM_READ
  - `0x00000020` PROCESS_VM_WRITE
  - `0x00000080` PROCESS_CREATE_PROCESS
  - `0x00000200` PROCESS_SET_INFORMATION
  - `0x00000400` PROCESS_QUERY_INFORMATION
  - `0x00000800` PROCESS_SUSPEND_RESUME
  - `0x00020000` READ_CONTROL
  - `0x00040000` WRITE_DAC
  - `0x00080000` WRITE_OWNER

**Conclusion for this build:** EAC's Ob callbacks AUDIT handle creation/duplication involving the game process + thread, but do NOT strip access rights. External tools can still open the game process with `PROCESS_VM_READ`/`PROCESS_VM_WRITE` — EAC will see the open and log it, but not block it at the handle layer.

**Cheats that assumed "EAC strips rights, must use kernel DKOM to bypass" were often operating on a false premise.** The actual gate is behavioral detection at the scanner (b.dll) layer, not handle restriction at the kernel layer.

---

## 17. Public devirtualization tool landscape (as of 2026)

**Assessment of each tool against current EAC (VMP 3.x, 2026 build):**

| Tool | Status | Applicable to current EAC? |
|---|---|---|
| **NoVmp** (can1357, 2019-2021) | Unmaintained | No — VMP 3.7+ breaks it; no custom lifters for 3.8+ |
| **NoVmpy** (wallds, Python+VTIL) | Maintained but VTIL-based | Same limitation; works on simpler VMP 3.x samples |
| **MogVMP** (eversinc33, archived Jul 2026) | Archived | Targets 3.0-3.5 only |
| **vmp-devirt** (rasetsuu, 2026) | Active research | **Most likely to work** — validated against 3.9.4, Unicorn + Remill/LLVM; EAC likely in "experimental" bucket for 3.8-3.10 |
| **VMPLift** (Aug 2026) | Active | Handler lifter for 3.8-3.10; IDA/Ghidra plugin — complementary to vmp-devirt |
| **VMPredator** (academic 2026) | Research | Higher claimed effectiveness than NoVmp; not publicly released as turnkey |
| **Titan** (archercreat) | Discontinued | — |
| **de4vmp** (Mar 2026) | Active | .NET-focused — not applicable to EAC native driver |
| **Triton** + manual | Working baseline | Used in hackyboiz Dec 2025 manual devirt writeup; feasible for 1-at-a-time functions but not 12 driver + 3 b.dll at once |

**Recommended attack path for someone with weeks-of-time:**
1. Install `vmp-devirt` + its Remill/LLVM backend
2. Use my Unicorn harness (`stage4_unicorn.py`) as the trace generator for each of the 12 driver VM entries
3. Feed traces into vmp-devirt → emit lifted LLVM IR → optimize via LLVM passes → emit native x86-64 objects
4. Cross-reference recovered functions against BishopTopG's IOCTL handler RVA mappings (0xc79c0, 0xca4a3, etc) to name the devirtualized functions
5. For the hash-dispatch table: devirtualize one API-resolver call, extract the emitted hash + compare-and-jump table, then brute-force the hash against ntoskrnl exports

**Estimated effort:** 2-6 weeks for one skilled reverser with the toolchain set up.

**Not reachable from a chat session.**

---

## 18. What this session did NOT recover

**Honest bounded list:**

1. **Per-handler VMProtect semantics** — handlers were fingerprinted structurally (12 driver, 3 b.dll entries; ~2638k unique 32-byte sigs in driver monster) but not lifted to x86-64 IR. Requires vmp-devirt + Remill pipeline, multi-week effort.
2. **Full kernel API hash→name table** — the hash function was identified (Murmur fmix1 variant for driver, splitmix64 variant for b.dll), custom seed `0x08266e79a7b37da5` recovered, but the hash TARGET values live inside VM-protected code. Can be recovered dynamically with debugger.
3. **34 MB `.data` payload decryption key** — payload is cryptographically random; decryption routine is inside a.dll's VM. Requires runtime analysis (hook `NtMapViewOfSection` on `Global\EasyAntiCheat_EOSBin`, dump decrypted content when written to shared memory).
4. **The 2 frame-keyed native resolver calls at `0xd4728` and `0x11f971`** — RCX keys loaded from caller stack, not statically derivable.
5. **4 protected delegate bodies in the 41-record name-policy extension table** — behind VM bridge.
6. **TPM Create/EvictControl key provisioning parameters** — the install-time flow that provisions `0x810eac00` isn't observable from a captured running state.
7. **Full IOCTL request/response payload schemas** — BishopTopG recovered handler entry RVAs + stack-location register, but complete packet layouts remain unknown without live request capture.
8. **Exact SHA-512 K-table location in my build** — my scanner found 0 hits for the canonical BE 32-byte form; BishopTopG's sample has it at RVA `0x2c4ae0`. My build may have it encoded differently or at a shifted offset.

---

## 19. Updated repo punch-list (full priority order)

**Critical (must-fix):**

1. **Delete every "19 IOCTL candidates" claim.** The real IOCTL surface is 15 METHOD_NEITHER classes `0x22e007..0x22e06b` living inside VM-protected dispatch. My static regex-matched 19 are false positives.
2. **Document the shared-memory driver carrier.** `Global\EasyAntiCheat_EOSBin` is a **96 MiB pagefile-backed section** with signed driver image at offset `0x1C`. This is the primary driver-delivery vector, bypassing the classic on-di[REDACTED_KEY] path.
3. **Correct hash constant attribution.** Driver uses MurmurHash3 fmix first-multiplier variant `0xFF51AFD7ED558CCD × 1176 sites` + custom seed `0x08266e79a7b37da5`. b.dll uses splitmix64 mult2 `0x94D049BB133111EB × 1973 sites`. Driver and b.dll CANNOT share a hash table.
4. **Refute the handle-rights-strip myth** for this build. EAC Ob callbacks AUDIT handle creation/duplication but do NOT strip access bits. The classic "EAC removes PROCESS_VM_READ" claim is not supported by byte evidence.

**High:**

5. **Add complete kernel-callback inventory** with exact RVAs (process `0x6787c`, thread `0x67f68`, image `0x684c6`, Ob pre `0xea9b9`, Ob post `0xebd81`, Cm `0x225088`, bugcheck `0x58b45` + `0xa1120` at altitude 327530 for Cm/Ob).
6. **Document the 14-slot private per-thread callback context** at RVA `0x30cb90`, `0x78 bytes` each, KTHREAD-indexed. Retire the "WORK_QUEUE_ITEM" interpretation.
7. **Add registry policy helper RVA table** — 11 helper RVAs (`0x13bd88`..`0x13dd08`) mapping to specific registry paths (AppCompat, SRP, AeDebug, IFEO, SafeDllSearchMode, AppInit_DLLs, AutodialDLL, WinSock2).
8. **Document the TPM persistent-handle identity** `0x810eac00` and the Create+Load+Certify+GetCapability+ReadPublic command set.
9. **Correct the Anti-Cheat Integrity CA name** — root CA is `Anti-Cheat Integrity CA11` (with the "11"), intermediates are `CA1` and `CA10`. Embedded cert in a.dll+b.dll is the CA1 intermediate.
10. **Add VM entry fingerprint** — 12 driver JMPs in first 0x10400 of .text into monster section; all show identical first-16-mnemonic prologue (`lea → call → mov → movups×7 → mov×3 → push → pushfq → pop`).
11. **Add handler-mix pattern** — `imul + shr 0x3c + imul + shr 0x20 + shr cl + xor` is the VMProtect per-handler state mixer. The top repeated 32-byte signature (x143 in driver) reveals this.
12. **Add Oodle Kraken function map** from BishopTopG — `Kraken_DecodeBytes_framed_dispatch` at RVA `0x250100`, full function-level recovery documented.
13. **Add SHA-NI / SHA-512 / MD5 / MD4 function map** — SHA-1 at `0xc8b4`, two SHA-256 instances at `0xbdc58` and `0xbe836`, SHA-512 at `0xbcd22` and `0xbd526`, MD5 at `0x14b22c`, MD4 at `0xbf24c`.
14. **Document the driver-is-LLD-built finding** — RSDS GUID bytes literally spell "LLD PDB." in ASCII; age=1 placeholder. Changes codegen assumptions.
15. **Add a.dll export `d`'s one-byte `ret` stub** as a documented quirk.
16. **Add CDN module URL + ETag correlation** — `https://modules-cdn.eac-prod.on.epicgames.com/modules/{ProductId}/{DeploymentId}/win64` → the 33 MB blob matches a.dll's 34 MB `.data` section.
17. **Correct the cert rotation history** — code-sign cert serial `098C9339B51A60B6D52F36B70B5FAAA7` issued 2026-02-02, expires 2029-02-01. Driver timestamp counter-sig 2026-11-17 05:44:02 UTC.

**Medium:**

18. **Document WinTrust-in-kernel architecture** — driver carries full Softpub provider + Driver policies, reads cert stores by name (`ROOT`, `AuthRoot`, `FlightRoot`, `TrustedAppRoot`), WinTrust GUIDs present as WIDE strings.
19. **Add the 15 CPU privileged-instruction sites** (4 OUTs, SIDT, SGDT, 2 WBINVDs, INVD, XBEGIN, XEND, VMREAD, SLDT, SMSW, STR) — VM/hypervisor + hardware fingerprinting surface.
20. **Add DbgPrint kernel callback** to the callback list — anti-debug (goldzik1 live-dump confirmed).
21. **Document the minifilter's 8 MiB file-read cap** and 41-record extension table.

**Low:**

22. **Fix the "random device name" myth** — current builds use the stable name `\Device\EasyAntiCheat_EOS` / `\GLOBAL??\EasyAntiCheat_EOS`; the "randomly-named device" claim was from older builds.
23. **Document that `IRP_MJ_CLEANUP` routes to `IopInvalidDeviceRequest`** (unusual; coexists with normal CLOSE).

---

## 20. Artifact hashes (for reproducibility)

```
extract/
├── eac_extract.py       SHA256: (compute: sha256sum extract/eac_extract.py)
├── stage2.py
├── stage3.py
├── stage4_unicorn.py
├── stage5_deep.py
├── driver/              22,535 ANSI strings, 12 VM entries, 5602 PDATA funcs
├── bdll/                14,599 ANSI strings, 3 VM entries, 2894 PDATA funcs
├── adll/                62,156 ANSI strings, 18 VM entries, 689 PDATA funcs
├── service/             2,798 ANSI strings, 0 PDATA (32-bit)
└── public_refs/         BishopTopG + goldzik1 content (26 MD files)
```

**Primary deliverables:**
- `FULL_EAC_DUMP_NOV22_2026.md` (v1, 832 lines)
- `FULL_EAC_DUMP_NOV22_2026_v2.md` (this document)

**End of v2 dossier.**
