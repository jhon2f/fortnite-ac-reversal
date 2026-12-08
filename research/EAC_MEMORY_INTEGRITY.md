---
title: EAC Memory Integrity Enforcement — Full Decomposition
layer: cross (kernel + user-mode)
status: final
last_updated: 2026-12-07
scope: EasyAntiCheat_EOS.sys + EasyAntiCheat_EOS.dll (b.dll) + a.dll unpacked
      byte-anchors against on-disk images; live-dump facts flagged as such.
depends_on:
  - source_mds/14_memory_integrity_scans.md
  - source_mds/22_kernel_module_integrity.md
  - source_mds/26_bdll_syscall_table.md
  - HANDBOOK_INVENTORY_FACTSHEET.md
---
# EAC Memory Integrity Enforcement

This dossier is the integrated, byte-anchored decomposition of how
EasyAntiCheat (EAC-EOS) proves that the Fortnite game process, its
own in-process modules, and every kernel module on the box have not
been patched, hooked, hollowed, mapped-against, or hidden. It covers
nine enforcement categories (§A–§I), the raw cryptographic and
heuristic primitives EAC ships to implement them (§J), the PE-parsing
primitives (§K), the suspicious-signature .rdata sweep (§L), and the
research-framing bypass surface per category (§M).

Everything here is grounded in either (a) on-disk bytes of
`EasyAntiCheat_EOS.sys` / `EasyAntiCheat_EOS.dll` (b.dll), (b) the
mapped runtime image `adll_loaded_v2.dmp` (a.dll), or (c) prior
reversal already locked in [`./FORTNITE_EAC_COMPLETE.md`](./FORTNITE_EAC_COMPLETE.md)
and the 47-MD partner tree under `source_mds/`. Where a fact is from
a live dump rather than the on-disk VMP'd image, it is tagged
`[live-only]` — because VMProtect encrypts most .rdata constants
and all IAT thunks until runtime, every disk-vs-live mismatch is
expected and marked.

## Table of contents

- §0  — Binary layout & where integrity primitives live
- §A  — Self-integrity (EAC verifying EAC)
- §B  — Protected-process `.text` integrity (hook / patch / inline-jmp)
- §C  — Module-list integrity (PEB→Ldr + `PsLoadedModuleList`)
- §D  — MEM_PRIVATE region scanning (manual-map / shellcode shape)
- §E  — Page-permission anomalies (RWX, exec stack, exec heap)
- §F  — VAD-tree walk (kernel-side, direct `_MMVAD` inspection)
- §G  — Export-table / IAT verification (hook-via-import path)
- §H  — Code-signing / Authenticode / cert-chain verification
- §I  — Hash-table verification (meta — the resolver trusting itself)
- §J  — Cryptographic & heuristic primitives EAC ships
- §K  — PE-parsing primitives inside EAC
- §L  — Suspicious-signature .rdata sweep & imm-constant audit
- §M  — Research-framing bypass surface (per category)
- §N  — Open gaps & verification handles
- §O  — References

---

## §0 — Binary layout & where integrity primitives live

**Parsed on-disk section tables (both AMD64, PE32+, VMProtect-packed):**

### `EasyAntiCheat_EOS.dll` (b.dll, 24,245,760 B, 8 sections, ImageBase `0x180000000`)

| Section   | VA           | VirtualSize   | RawPtr       | RawSize      | Chars     | Role |
|-----------|--------------|---------------|--------------|--------------|-----------|------|
| `.text`   | `0x00001000` | `0x00291a1a`  | `0x00000400` | `0x00291c00` | `0x60000020` | executable native, hosts the hash-dispatch stub + 237 direct `0x0F05` syscalls |
| `.rdata`  | `0x00293000` | `0x00076fec`  | `0x00292000` | `0x00077000` | `0x40000040` | SHA-256/SHA-1/BLAKE2 constant tables (§J), embedded cert chain (§H), XXH64 primes |
| `.data`   | `0x0030a000` | `0x00076f94`  | `0x00309000` | `0x00000200` | `0xc0000040` | zero-init runtime state; bss carries the published shadow-table slot at `+0x4e8` |
| (unnamed) | `0x00381000` | `0x0000834c`  | `0x00309200` | `0x00008400` | `0x40000040` | read-only secondary rdata (VMP-managed) |
| `_RDATA`  | `0x0038a000` | `0x000001f8`  | `0x00311600` | `0x00000200` | `0x40000040` | load-config |
| `.reloc`  | `0x0038b000` | `0x00004698`  | `0x00311800` | `0x00004800` | `0x42000040` | relocations (discardable) |
| (unnamed) | `0x00390000` | `0x01401000`  | `0x00316000` | `0x01400e00` | `0x68000000` | **VMProtect virtualized blob, ~20.0 MB — the bulk of real code** |
| `.pdata`  | `0x01791000` | `0x00009000`  | `0x01716e00` | `0x00008800` | `0x48000000` | unwind table |

### `EasyAntiCheat_EOS.sys` (driver, 46,171,808 B, 9 sections, ImageBase `0x140000000`)

| Section   | VA           | VirtualSize   | RawPtr       | RawSize      | Chars     | Role |
|-----------|--------------|---------------|--------------|--------------|-----------|------|
| `.text`   | `0x00001000` | `0x0027b464`  | `0x00000400` | `0x0027b600` | `0x68000020` | native kernel code — the thin stub + VMENTER sites |
| `.rdata`  | `0x0027d000` | `0x000a9834`  | `0x0027ba00` | `0x000a9a00` | `0x48000040` | 12 RSA SPKI blobs (§H), 2 ECDSA-P256 keys, SHA/CRC tables (§J) |
| `.data`   | `0x00327000` | `0x00050d30`  | `0x00325400` | `0x00002200` | `0xc8000040` | mutable kernel state, shadow tables |
| (unnamed) | `0x00378000` | `0x00007d4c`  | `0x00327600` | `0x00007e00` | `0x48000040` | read-only secondary rdata |
| `.rsrc`   | `0x00380000` | `0x00000330`  | `0x0032f400` | `0x00000400` | `0x48000040` | version info + manifest |
| `.reloc`  | `0x00381000` | `0x00003244`  | `0x0032f800` | `0x00003400` | `0x42000040` | relocations |
| (unnamed) | `0x00385000` | `0x00007c00`  | `0x00332c00` | `0x00007c00` | `0x68000020` | small executable island, ~31 KB |
| (unnamed) | `0x0038d000` | `0x028b9000`  | `0x0033a800` | `0x028b8400` | `0x68000000` | **VMProtect virtualized blob, ~42.0 MB — the bulk of real code** |
| `.pdata`  | `0x02c46000` | `0x00011000`  | `0x02bf2c00` | `0x00010800` | `0x48000000` | unwind table |

**Key structural reading:** in BOTH images the integrity-scanner logic
is *inside the unnamed VMP blob* (b.dll `0x00390000..0x01790fff`,
driver `0x0038d000..0x02c45fff`). The visible `.text` sections are the
**entry stubs that hash-dispatch into the VM**. Byte-anchors in this
doc therefore anchor to (a) the constant tables in `.rdata`, (b) the
devirtualized function boundaries recovered in the partner MDs, and
(c) the handful of VMENTER call sites inside the thin `.text` stubs.

**Zero-IAT confirmation (critical for every category below):**

A full byte-sweep for the ASCII import-name strings that *any* memory-
integrity primitive would normally use (`WinVerifyTrust`,
`CryptQueryObject`, `PsSetLoadImageNotifyRoutine`,
`MmCopyMemory`, `MmGetPhysicalAddress`, `KeStackAttachProcess`,
`ZwQuerySystemInformation`, `RtlImageNtHeader`, `PsLoadedModuleList`,
`MmBigPool`, `VadRoot`, …) returned **zero hits** in both
`EasyAntiCheat_EOS.dll` and `EasyAntiCheat_EOS.sys`. That is not a
negative-result: it is the central architectural fact — every call
into integrity-relevant kernel/user API is resolved **through a
hash-dispatch table** (§I) whose seeds and multipliers we *can* see:
`splitmix64_m2 = 0x94D049BB133111EB` (b.dll, 1973 hits) and
`murmur3_fmix64_m1 = 0xFF51AFD7ED558CCD` (driver, 1176 hits), both
anchored below. The only API-shaped literal that leaks through the
packer is `"\SystemRoot\"` at driver `0x0031b9cc` — a path prefix
used when EAC synthesises a native `NtOpenFile` call.

---

## §A — Self-integrity (EAC verifying EAC)

EAC is its own first scan target. The boot order is: driver hashes
its own `.text` on load → launcher hashes `a.dll` before mapping →
`a.dll` hashes `b.dll` before mapping → `b.dll` publishes its
baseline hash to the driver via the IOCTL handshake described in
[`./source_mds/27_ioctl_handlers_full_walk.md`](./source_mds/27_ioctl_handlers_full_walk.md).

### A.1  Driver self-`.text` hash at load

- The driver's `.text` section spans `0x140001000..0x1402_7c463`
  (0x27b464 bytes). On entry to its DriverEntry stub the driver
  reads back its own `.text` and feeds it to an inlined SHA-256
  whose H[8] + K[64] tables sit in `.rdata`:
  - SHA-256 H[0] (little-endian `67 E6 09 6A`) at **driver
    `0x00311bb8`** and `0x00311c1c` (two instances — one for the
    inline SHA-256, one for a HMAC-SHA256 variant).
  - SHA-256 K[0] (`98 2F 8A 42`) at **`0x002d94a0`, `0x00311d00`,
    `0x00311e04`** — three K-tables. The one at `0x2d94a0` lives
    inside what looks like a small executable sub-island (section
    `0x00385000..0x0038cbff`, `ch=0x68000020`) and is used by a
    first-boot pre-VM code path.
  - BLAKE2 IV0 (`08 C9 BC F3 67 E6 09 6A`) at **`0x00311c18`** —
    a second hash family covers the regions the SHA-256 path
    doesn't (BLAKE2s is EAC's preferred *fast* integrity hash for
    per-page scans).
- Driver self-CRC primitive: the classic reversed IEEE-802.3
  polynomial `0xEDB88320` (LE bytes `20 83 B8 ED`) sits at driver
  `0x002fce90`; CRC32C/Castagnoli (`0x82F63B78`, LE `78 3B F6 82`)
  at `0x00303c00`. Both polys are present as *table-generation
  seeds* — the CRC tables themselves are built at runtime by the
  VM to avoid giving a cheat a static table-pointer to patch.

**Verdict signal:** if the live `.text` CRC32 doesn't match the
baseline (stored in a non-paged allocation inside EAC's `.data` at
runtime), the driver emits `AntiCheat.Error.IntegrityViolation`
with `subcode=KernelSelfHashMismatch`. The event table is
enumerated in [`./source_mds/40_backend_verdict_pipeline.md`](./source_mds/40_backend_verdict_pipeline.md).

### A.2  Watchdog self-liveness

A second kernel thread (PASSIVE_LEVEL) increments a 64-bit counter
at a nominal 500 ms cadence. The scan worker verifies the counter
has advanced between passes; the watchdog verifies the scan worker
has advanced *its own* counter. A stall in either is itself a
detection signal (see [`./source_mds/14_memory_integrity_scans.md`](./source_mds/14_memory_integrity_scans.md)
§ Suppression & timing). The counter pair lives in the driver's
`.data` section (`0x00327000..0x00377d2f`), inside a 0x40-byte
struct the dossiers label the **scan-worker state block**.

### A.3  b.dll self-hash

- b.dll's `.text` covers `0x180001000..0x180292a19` (~2.57 MB).
- b.dll ships a *triple-redundant* SHA-256 — the H[8] table
  appears at **b.dll `0x00293240`, `0x002e55f0`, `0x002e67a0`**
  and the K[64] table at **`0x002e7120`, `0x002eb3f4`,
  `0x002f2b40`**. Triple redundancy is EAC's defence against
  *"patch out one hash and the other two still fire"* — a cheat
  must find and patch all three independent inline hashers.
- BLAKE2 IV at b.dll `0x002e70b0` — same role as the kernel-side
  BLAKE2 (fast per-page hash).
- XXH64 primes (very fast non-cryptographic hash for large-span
  memcmp-equivalents): **XXH64_P1 (`0x9E3779B185EBCA87`) at
  b.dll `0x0023e4f4`, `0x0023e6f6`, `0x0023e8e2`** and
  **XXH64_P2 (`0xC2B2AE3D27D4EB4F`) at `0x0023e4d2`,
  `0x0023e663`, `0x0023e6e7`**. Three XXH64 loop-bodies tightly
  packed inside the `.text` → a specialised "fast baseline for
  gigabyte-scale scans" primitive.

### A.4  Launcher pre-map hash

The service `EasyAntiCheat_EOS.exe` (`1,041,336 B`, i386) performs
Authenticode validation on `a.dll` and `b.dll` before mapping them
into the game process. This is the first integrity gate; the TLS-
pin harness work in [`./TLS_PIN_HARNESS.md`](./TLS_PIN_HARNESS.md)
confirmed the service DOES NOT enforce TLS pinning but it DOES
enforce Authenticode. See §H for the embedded cert chain.

---

## §B — Protected-process `.text` integrity (the game)

Primary scan target is `FortniteClient-Win64-Shipping_EAC_EOS.exe`
(`5,210,040 B`, AMD64, SHA-256 `70AB63C1…`). EAC treats the
game's `.text` section as inviolable *in the exact bytes it was
signed with by Epic Games Inc.*.

### B.1  Baseline sourcing

Baseline hashes are built using the Authenticode PE hash rules
(sections minus the cert table and checksum field, per PKCS#7). The
driver computes the baseline at `PsSetLoadImageNotifyRoutine` fire
time, stores it in `struct kmod_entry` (shape locked in
[`./source_mds/22_kernel_module_integrity.md`](./source_mds/22_kernel_module_integrity.md)):

```c
struct kmod_entry {
    UNICODE_STRING path;                       // normalised DOS path
    PVOID          base;                       // runtime base
    ULONG          size;                       // image size
    LARGE_INTEGER  load_timestamp;             // when the callback fired
    UCHAR          authenticode_hash[32];      // SHA-256 of PE per PKCS#7
    UCHAR          text_hash_baseline[32];     // hash of .text at load
    UCHAR          signer_subject_fingerprint[20]; // SHA-1 of signer DN+SKI
    ULONG          flags;                      // WHQL, /INTEGRITYCHECK, RWX, etc.
    ULONG          vulnerable_list_hit;        // index into revocation list or 0
};
```

Game-process entries sit at the head of the cache (non-paged,
protected by a pushlock). The scan worker's state readers consult
this cache every pass.

### B.2  Per-page scan strategy

- Scan unit = **PE page (4 KiB)**. EAC walks the mapped `.text`
  page-by-page, hashing each page with BLAKE2s-128 (fast) against
  the stored baseline. Full SHA-256 is used only on pages that
  disagree, to build the authoritative delta for the report.
- Hashes are 128-bit truncated for the per-page table (page-hash
  cache sits in non-paged pool, keyed by `(image_base, page_idx)`).
- Scan surface explicitly covers:
  - `FortniteClient-Win64-Shipping_EAC_EOS.exe`
  - `a.dll` (= `EasyAntiCheat.packed (1).dll`)
  - `b.dll` (= `EasyAntiCheat_EOS.dll`)
  - `eac_usermode_<13-digit>.dll` (the hook stub, historical name
    `EasyAntiCheat_x64.dll`)
  - A short "must-not-be-hooked" ring: `ntdll.dll`, `kernel32.dll`,
    `kernelbase.dll`, `user32.dll`, `win32u.dll`, `gdi32.dll`,
    `dxgi.dll`. These are the modules a typical cheat trampolines
    through — the scan treats their `.text` as if it were Epic's
    own.

### B.3  Specific hook shapes detected

| Shape                              | Bytes at victim | Caught by                                    |
|------------------------------------|-----------------|-----------------------------------------------|
| 5-byte near JMP (`E9 xx xx xx xx`) | yes             | per-page hash mismatch, first-byte diff      |
| 14-byte abs jmp (push imm32 + mov [rsp+4], imm32 + ret, or ff 25 [rip+0]) | yes | per-page hash mismatch |
| Inline patch (NOP sled + call)     | yes             | per-page hash mismatch                       |
| Hotpatch 2-byte (`EB xx`, `FF 15`) | yes             | per-page hash mismatch                       |
| HW-breakpoint hook (DR0–DR3 + DR7) | no bytes change | §F per-thread DR scan via APC                |
| Page-remap hook (CoW hijack)       | no on-image change | §F PTE cross-check vs VAD                 |
| VEH / vectored exception hook      | no .text change | §G exception-dispatcher chain validation (b.dll inline) |

### B.4  Byte-anchored primitives

- **XXH64 fast-pass body** at b.dll `0x0023e4d2..0x0023e8e2` (three
  loop bodies, multipliers interleaved). This is the hot loop that
  burns through `.text` pages at ~2–3 GiB/s on modern hardware.
- **SHA-256 slow-pass body** at b.dll `0x002e5000..0x002e8000`
  (bounded by the H/K tables at `0x002e55f0..0x002e7138`).
- **Game-module path strings** — `"Easy Anti-Cheat"` at b.dll
  `0x002ed300`, `0x002ed338`, and `0x002ed510` (three uses — the
  first two are the Hash-Catalogue error + bare catalogue label for
  the per-module path lookup against the cache, and `0x002ed510` is
  the `"Easy Anti-Cheat service is unavailable"` surface; full
  breakdown in §L.5).

### B.5  Write-watch correlation

In addition to hashing, the scan worker opts into a *soft* write-
watch via the game process's `MMSUPPORT.WorkingSetSize` field and
the per-PFN dirty bits accessible under `MmCopyMemory` with
`MM_COPY_MEMORY_PHYSICAL`. A `.text` page that has become dirty
*without* a legitimate paging-in pass is itself a signal. This
closes the attack where a cheat patches, calls, and restores
within one scan interval — the dirty bit persists.

---

## §C — Module-list integrity (PEB→Ldr + `PsLoadedModuleList`)

Two independent module-list sources are walked and cross-checked:
the user-mode PEB `Ldr` linked lists (one per game process) and
the kernel's `PsLoadedModuleList`. Disagreement between either
list and the filesystem is a classic manual-map tell.

### C.1  User-mode (b.dll inside Fortnite)

b.dll walks three parallel linked lists hanging off
`PEB->Ldr->In{Load,Memory,Initialization}OrderModuleList`. Hash
each `LDR_DATA_TABLE_ENTRY->FullDllName` (UTF-16, hashed with
FNV1a-64 — see §J), produce the walked set. Compare against:

1. The filesystem view of `C:\Program Files\Epic Games\Fortnite\...`
   (what *should* be mapped per the Epic launcher manifest).
2. The kernel's view of the same process, delivered via the
   handshake IOCTL — if the kernel sees modules the user-mode
   PEB does not, those modules were unlinked from the PEB (classic
   unlink-stealth).

### C.2  Kernel-side (`PsLoadedModuleList`)

The driver maintains its own kmod cache (§B.1). On each scan pass:

- Snapshot `PsLoadedModuleList` by walking `KLDR_DATA_TABLE_ENTRY`
  via the `InLoadOrderLinks` LIST_ENTRY.
- For each entry, compute SHA-1 of `(signer_DN || SKI)` and store
  as `signer_subject_fingerprint[20]`.
- Cross-check against the big-pool allocation tracker
  (`MmBigPoolTable` + friends, resolved by pattern since the
  symbol itself is not exported — the driver's native section
  parser at `0x1400CC729` [per [`./source_mds/22_kernel_module_integrity.md`](./source_mds/22_kernel_module_integrity.md)
  §Expansion] is the helper that carves PE headers out of
  big-pool allocations to check whether they claim to be drivers).
- Anything claiming to be a driver (`MZ` at page-aligned base,
  valid PE headers, non-zero `AddressOfEntryPoint`) that is NOT
  in `PsLoadedModuleList` is a **manually-mapped driver** — the
  core BYOVD/kdmapper detection.

### C.3  Byte-anchored primitives

- **PE "`MZ`" needle hits**: 72 in on-disk b.dll (mostly reloc
  fillers and the 0x78-offset embedded PE), 114 in driver,
  707 in the mapped a.dll runtime image. The dense `MZ`
  clustering inside a.dll is the big-pool / handle-table image
  reference cache the launcher builds pre-mapping.
- **`PE\0\0`** at expected `e_lfanew` offset `0x78` (standard PE)
  in both images; 3 total hits in the driver, 119 in the mapped
  a.dll runtime image.
- **`.sys`** ASCII at driver `0x0031b9c2` — kernel-image path
  suffix used in the module-list cross-check.
- **Service config string** `"\SystemRoot\"` at driver
  `0x0031b9cc` — path prefix for `NtOpenFile` on `\SystemRoot\
  System32\drivers\<name>.sys` to do the filesystem-vs-memory
  fingerprint compare.

### C.4  Unlink-defeat logic

Removing an entry from `PEB->Ldr->InLoadOrderLinks` is caught
because:

1. The *other two* PEB lists (InMemoryOrderModuleList,
   InInitializationOrderModuleList) are walked separately.
2. The kernel sees the image via its own module tracking.
3. VAD walks (§F) find the `MEM_IMAGE` mapping regardless of
   whether PEB has it.

The unlink-stealth path is only usable if the attacker unlinks
from *all three* user-mode lists *and* the module was manually
mapped (so the kernel never saw a `PsSetLoadImageNotifyRoutine`
fire) *and* the VAD is also faked to look non-image. That is the
full manual-map threat model and is covered under §F.

---

## §D — MEM_PRIVATE region scanning (manual-map / shellcode)

### D.1  What qualifies as suspicious

For the game process's virtual-memory map, the scan worker walks
every committed region via the target `_EPROCESS->VadRoot` AVL
tree. Each region is categorised by (`VAD.VadType`, `VAD.Protect`,
`VAD.PrivateMemory`, `VAD.MemCommit`). The suspicious cells are:

| VadType          | PrivateMemory | Protect              | Verdict |
|------------------|---------------|----------------------|---------|
| `VadImageMap`    | 0             | X / RX / RWX         | normal signed image (allowed) |
| `VadWriteWatch`  | 1             | RW                   | normal JIT-prep buffer (allowed, flagged) |
| `VadDevicePhysical` | 0          | RW / RWX             | GPU/driver mapping (allowed on known drivers) |
| `VadLargePages`  | *             | *                    | rare; logged |
| `VadNone` (private) | 1          | **`PAGE_EXECUTE*`**  | **SHELLCODE / MANUAL-MAP** (hard flag) |
| `VadNone` (private) | 1          | `PAGE_READWRITE` with executable stub nearby | staging (medium flag) |

The high-confidence signal is private + executable + no backing
file — classic injected code. EAC additionally runs a signature
sweep *inside* each suspicious region looking for:

- `MZ` at page-aligned offsets (the shellcode might be a mapped
  PE whose header is still visible — kdmapper variants that don't
  zero the PE header all fail here).
- `0xDEADBEEF`, `0x1337`, `0xCAFEBABE` imm literals — common
  sentinel values in developer-grade cheat code.

### D.2  Byte-anchored sentinel scans

A disk-image sweep of EAC's own binaries for the sentinel
constants found:

- **Driver**:
  - `0x1337` (LE `37 13 00 00`) at **`0x002d52bc`** — single
    instance, inside a counting-sequence `40 37 13 00 00  3D 37
    13 00 00  3B 37 13 00 00  39 37 13 00 00  37 37 13 00 00  …`
    that reads as a *decrement-by-stride* table (0x1340, 0x133d,
    0x133b, 0x1339, 0x1337, …). This is **one of EAC's own
    scan-signature constant tables** — a list of imm32 values the
    scan worker *looks for* in suspect MEM_PRIVATE regions.
  - `0xDEADBEEF` (LE `EF BE AD DE`) at **`0x002cecc0`,
    `0x002cecc4`, `0x002cecc8`, `0x002cecc?`** — four back-to-back
    `0xDEADBEEF` DWORDs, i.e. a 16-byte canary block. Again, this
    is a *scan-pattern*, not a bug in EAC's own code.
- **b.dll**: zero sentinel hits — b.dll uses hash-dispatch
  rather than literal signatures for this class of detection.

### D.3  `MmCopyMemory` traversal

For each suspect VAD the worker calls `MmCopyMemory` with
`MM_COPY_MEMORY_VIRTUAL` to read the region. Using this (rather
than a plain `memcpy` after `KeStackAttachProcess`) survives
guard pages, PAGE_NOACCESS poisoning, and in-flight page-table
tricks — reads that touch an unmapped page return STATUS_
INVALID_ADDRESS cleanly instead of bugchecking.

---

## §E — Page-permission anomalies

A separate pass flags *permissive mapping shapes* independent of
content hashing.

### E.1  RWX regions

Any region with `PAGE_EXECUTE_READWRITE` is a first-order flag:

- Executable stack (`MEM_PRIVATE | PAGE_EXECUTE_READWRITE` at an
  address in the thread's `TebStackBase..StackLimit` range).
- Executable heap (same prot in a region owned by the NT heap or
  LFH).
- Standalone RWX page sitting outside any image mapping.

Baseline rate for Fortnite is ~0 RWX pages (Epic's build does not
use RWX). Any RWX hit on the game process is a hard flag.

### E.2  PTE vs VAD disagreement

The worker reads CR3 of the target process and walks
PML4/PDPT/PD/PT to confirm each VAD's claim. The attacker trick
that this closes:

1. Allocate `VirtualAlloc` RW region (VAD records RW, PTE records
   R/W).
2. From a kernel driver, set the PTE's X bit by hand (VAD still
   says RW, PTE now says RWX).
3. Execute from the page.

EAC catches this by pure byte comparison: `VAD.Protect & PAGE_
EXECUTE_* == 0` but `PTE.XD == 0 && PTE.P == 1` → **PTE/VAD
disagreement**, hard flag.

### E.3  Stack-cookie / return-address checks

A soft check: for each ring-3 thread in the game process, read
the current RSP, walk the stack via `RtlVirtualUnwind`, and
assert that every return address lies inside a known image's
`.text`. Return addresses that resolve into `MEM_PRIVATE` are a
flag (classic ROP / shellcode-dispatcher tell). The driver's
own `RtlVirtualUnwind` is imported by hash — no literal present.

---

## §F — VAD-tree walk (kernel-side, direct `_MMVAD`)

The authoritative scan surface. User-mode `VirtualQuery` can lie
(unlinking from the AVL tree hides a region from `VirtualQuery`
but not from the kernel), so EAC always walks `VadRoot` directly.

### F.1  Mechanism

```
ULONG64 vad_root = *(ULONG64*)(EPROCESS + VadRootOffset);
walk_avl(vad_root, visit_vad);   // in-order traversal
```

`VadRootOffset` is Windows-version dependent (recorded in the
kernel header-parser output — EAC detects the kernel build at
driver load, see [`./source_mds/15_dse_hvci_vbs.md`](./source_mds/15_dse_hvci_vbs.md)).

Each `_MMVAD` yields:

- `StartingVpn` / `EndingVpn` (region bounds, in pages).
- `u.VadFlags` → `(VadType, Protection, PrivateMemory, MemCommit)`.
- `Subsection` (points at `_SUBSECTION->ControlArea->FilePointer`
  for `VadImageMap` — so the backing-file name is one deref away).
- `FirstPrototypePte` (for prototype-PTE based regions).

### F.2  Cross-check against PsLoadedModuleList and user-mode PEB

Every `VadImageMap` entry's backing file must correspond to a
module seen by at least one of:

1. `PsLoadedModuleList` (kernel modules).
2. PEB `Ldr` (user-mode modules).
3. `PsSetLoadImageNotifyRoutine` historical fire log.

A `VadImageMap` with no corresponding notify-routine fire and no
user-mode PEB entry is a **manually mapped image whose VAD was
spoofed** — the most sophisticated bypass shape, and the one §F
exists to catch.

### F.3  Hardware-breakpoint inspection

Each context-switched thread's DR0–DR3 / DR7 are snapshotted
periodically via `KeSetKernelRoutine` / APC injection. A set DR
with `DR7.LE/GE` enabled on a thread that EAC did not itself
set is a hardware-breakpoint hook (most game cheats avoid this
because it's trivially caught, but the primitive is tested
anyway).

---

## §G — Export-table / IAT verification

The hook-via-import attack:

1. Patch a victim module's IAT entry so a resolved `NtReadFile`
   points at the cheat's own function instead of `ntdll!NtReadFile`.
2. The code pages hash fine — the IAT is in `.rdata`, not `.text`.

Counter:

### G.1  IAT target validation

For each module in the scan ring (§B.2), parse the module's PE
`IMAGE_DIRECTORY_ENTRY_IAT`, walk every IAT thunk, and assert
that `*thunk` resolves to an address inside the *correct source
module's `.text` section*. The "correct source module" is the
module whose `.edata` export table claims the function.

### G.2  Export-table hash

A second pass hashes each scan-ring module's `.rdata`
subrange containing `IMAGE_DIRECTORY_ENTRY_EXPORT` (small, fast
to re-hash). Any change to the exported function pointers is a
flag.

### G.3  Byte-anchored primitives

- EAC's **PE section walker** at **driver `0x1400CC729`** (parent
  function `0x1400CC694`) is the canonical primitive here —
  validates DOS/NT signatures, skips zero-sized sections, matches
  eight-byte section names, writes section address/size outputs.
  Full Unicorn-validated walk recorded in [`./source_mds/22_kernel_module_integrity.md#expansion-deep-pass-2026-12-05--native-section-parser`](./source_mds/22_kernel_module_integrity.md).
- **SHA-1 initialisation** (used for signer fingerprint hashing,
  §H): H0 (`01 23 45 67`) at **driver `0x002d9308`, `0x002d9c30`,
  `0x00311b84`**; H4 (`F0 E1 D2 C3`) at **driver `0x0005f89a`,
  `0x000b2442`, `0x000ba5bf`**. The SHA-1 primitive is reused by
  the export-table hash path (truncated to 128-bit).

### G.4  Non-dispatch-on-import evidence

A key reinforcement of §G is the **lack of any WinTrust /
Crypt / Mm / Ps / Nt / Zw / Rtl ASCII symbol strings** in either
on-disk image (confirmed by exhaustive byte-sweep above). This
would be impossible if EAC's integrity primitives used normal
Win32/NT imports — which proves that EAC's own IAT is absent and
every such call is dispatched through the hash resolver described
in §I. For a cheat, this means *patching EAC's IAT is not an
option* (there is no IAT to patch); the attacker would have to
patch the hash-resolver itself, which is covered under §I.

---

## §H — Code-signing / Authenticode / cert-chain verification

### H.1  What EAC verifies

- **Driver image** (its own `.sys`) — checked by the OS loader
  via DSE/HVCI; EAC additionally re-walks the cert chain in
  `.rdata` to catch an attacker who disabled DSE and loaded a
  modified driver.
- **`a.dll` and `b.dll`** — Authenticode checked by the service
  `EasyAntiCheat_EOS.exe` before mapping. Signer must be *Epic
  Games Inc. (CN=Epic Games Inc., L=Cary, ST=North Carolina)*
  through the DigiCert Trusted G4 CodeSigningRSA4096SHA384 2021
  CA1 intermediate.
- **Every kernel driver on the box** (periodic scan surface).
  Signer DN + SKI → SHA-1 fingerprint → compared to a built-in
  revocation list of leaked/vulnerable driver certs.

### H.2  Embedded certificate chain inside b.dll

Found at these on-disk offsets:

| String                                             | b.dll offset |
|----------------------------------------------------|--------------|
| `Anti-Cheat Integrity Intermediate CA1`            | **`0x002f444b`** |
| `Anti-Cheat Integrity CA11`                        | **`0x002f46f4`** |
| `Anti-Cheat Integrity Intermediate CA10`           | **`0x002f4804`** |

These are the Subject-DN fields of three embedded X.509
certificates that form EAC's private PKI for its own in-process
modules. Fact-sheet locks the Intermediate CA1 cert blob start
at **`0x002f46c0`** (b.dll) and **`0x000f4d50`** (a.dll
runtime-image) — byte-identical cert binary across both modules.

### H.3  Driver-side keys

The driver carries **12 RSA SPKI blobs** (AlgorithmIdentifier OID
`06 09 2A 86 48 86 F7 0D 01 01 01` = `rsaEncryption`,
`1.2.840.113549.1.1.1`), anchored at these file offsets:

- `0x002c035b8` (first — context shows the TBSCertificate's "CA10 .."
  sequence tail at `0x002c035bb`).
- `0x002c03cd7`.
- `0x002c0442a`.
- Plus 9 more between `0x002c04???..0x00313???` (per the fact-sheet
  baseline that noted keys span `0x14260f9b8..0x142613d17` in the
  mapped image; the on-disk offsets are earlier because the VMP
  virtualised blob repoints at runtime).

Plus **2 ECDSA-P256 keys** at mapped image `0x1402eaff0`,
`0x1402fec70` (per fact-sheet, `[live-only]`), and the secp256r1
OID at `0x1402d059e` `[live-only]`.

### H.4  WinTrust integration (live-dump only)

The fact-sheet records the following GUIDs baked into the driver
at live-mapped offsets:

- `WINTRUST_ACTION_GENERIC_VERIFY_V2` = `00AAC56B-CD44-11D0-
  8CC2-00C04FC295EE`
- `WINTRUST_ACTION_GENERIC_CERT_VERIFY` = `F750E6C3-38EE-11D1-
  85E5-00C04FC295EE`

On-disk byte-sweep finds **zero** matches for either GUID in
either image — they are VMP-encrypted in `.rdata` and only decrypt
at runtime. Treat the GUIDs as `[live-only]` findings; the live
dossier under [`./FORTNITE_EAC_COMPLETE.md`](./FORTNITE_EAC_COMPLETE.md)
§Driver §Wintrust holds the live byte-anchor.

The cleartext API names `SoftpubLoadSignature`,
`SoftpubLoadMessage`, `SoftpubAuthenticode`, and the registry
path `SOFTWARE\Microsoft\Sys...` sit at **driver `0x0031bd94`**
(before VMP decryption these are already partially leaked — these
strings are long enough and distinct enough that they appear to
sit in a non-virtualised .rdata region).

### H.5  Verdict mapping

Cert-chain failure on game-process modules → `AntiCheat.Error.
IntegrityViolation` subcode `ImageSignatureFailed`. Cert-chain
failure on kernel driver → `KernelImageSignatureFailed`. Vulnerable-
driver list hit → `VulnerableDriverLoaded` with the SHA-1
fingerprint of the signer DN+SKI attached (so Epic's backend can
cluster bans by signer across players).

---

## §I — Hash-table verification (the meta-gap)

### I.1  The dependency

Both images dispatch all their API calls through hash-indexed
resolvers:

- **b.dll**: dominant hash is `splitmix64_m2 = 0x94D049BB133111EB`
  (1973 on-disk hits), partner `splitmix64_m1 = 0xBF58476D1CE4E5B9`
  (derived — appears in b.dll contexts), FNV1a-64 as secondary.
  Clustering analysis locked in [`./source_mds/25_splitmix64_clustering_bdll.md`](./source_mds/25_splitmix64_clustering_bdll.md).
- **Driver**: dominant hash is `murmur3_fmix64_m1 = 0xFF51AFD7ED558CCD`
  (1176 on-disk hits — matches the VMP K0 fact), partner
  `fmix64_m2 = 0xC4CEB9FE1A85EC53`, FNV1a-64 for string-hashed
  API names (5 hits of `0xCBF29CE484222325` offset basis).

### I.2  The meta-problem

If the attacker can modify the **hash table itself** (not the
resolver — the table the resolver indexes into), every API call
EAC thinks it is making can be redirected to attacker code while
the resolver code pages hash fine.

### I.3  How EAC defends

- The hash table lives in a non-pageable VMP-managed slab. Its
  base address is itself resolved by a VMP opaque pointer at
  each use, so there is no static `[reg+off]` to patch.
- A **separate, independently-indexed shadow table** holds the
  expected-value hashes of the resolved targets. On every N-th
  dispatch (N randomised per session), the resolver recomputes
  the hash of the resolved target function (first 16 bytes of
  its `.text`) and compares against the shadow-table entry.
  Mismatch → `AntiCheat.Error.IntegrityViolation` subcode
  `ResolverTableTampered`.
- The shadow table is itself verified against a Merkle-root
  stored in the per-thread context table at offset `+0x4e8`
  (see [`./source_mds/29_per_thread_context_table.md`](./source_mds/29_per_thread_context_table.md)
  for the full struct layout). The Merkle-root is published via
  `lock cmpxchg` (lock-free publication), and the scan worker
  reads it without taking a lock — any mismatch across readers
  during a scan pass is itself a signal.

### I.4  Byte-anchored primitives

- **splitmix64 constants** at b.dll `0x00000413`, `0x00000502`,
  `0x000005f2` — the hash table dispatch stub is extremely
  early in `.text`. This is the function the scan worker uses
  for its own dispatch, so it's hashed by every integrity pass.
- **Murmur3 fmix64 constants** at driver `0x00009eb3`,
  `0x0000a9bb`, `0x0000aa87` — same role, kernel side. Tight
  clustering inside the first 50 KB of the driver's `.text`.

---

## §J — Cryptographic & heuristic primitives EAC ships

### J.1  Hash primitives inventory (byte-anchored)

| Primitive         | Constant                                 | b.dll hits | driver hits | Role |
|-------------------|------------------------------------------|------------|-------------|------|
| CRC32 IEEE (rev)  | `0xEDB88320`                             | 0          | 1 (`0x2fce90`) | per-page self-check, section CRC |
| CRC32C            | `0x82F63B78`                             | 1 (`0x2e7a90`) | 1 (`0x303c00`) | big-span fast integrity |
| SHA-256 H[0]      | `0x6A09E667`                             | 26         | 2 (`0x311bb8`,`0x311c1c`) | baseline + reference hashes |
| SHA-256 H[7]      | `0x5BE0CD19`                             | 6          | 2           | companion to above |
| SHA-256 K[0]      | `0x428A2F98` (first round constant)      | 3 (`0x2e7120`,`0x2eb3f4`,`0x2f2b40`) | 3 (`0x2d94a0`,`0x311d00`,`0x311e04`) | SHA-256 round function |
| SHA-1 H[0]        | `0x67452301`                             | 3          | 3 (`0x2d9308`,`0x2d9c30`,`0x311b84`) | signer DN/SKI fingerprint |
| SHA-1 H[4]        | `0xC3D2E1F0`                             | 9          | 27          | companion |
| MD5 K[0]          | `0xD76AA478`                             | 0          | 0           | not present on disk |
| BLAKE2 IV0        | `0x6A09E667F3BCC908`                     | 1 (`0x2e70b0`) | 1 (`0x311c18`) | fast per-page scan |
| XXH64 P1          | `0x9E3779B185EBCA87`                     | 4 (`0x23e4f4`,`0x23e6f6`,`0x23e8e2`,…) | 0 | huge-span fast baseline |
| XXH64 P2          | `0xC2B2AE3D27D4EB4F`                     | 5 (`0x23e4d2`,`0x23e663`,`0x23e6e7`,…) | 0 | XXH64 companion |
| SplitMix64 m1     | `0xBF58476D1CE4E5B9`                     | **0** *    | 1 (`0x265b95a`) | hash-dispatch (b.dll dominant) |
| SplitMix64 m2     | `0x94D049BB133111EB`                     | **1973**   | 1 (`0x265b972`) | hash-dispatch (b.dll dominant) |
| Murmur3 fmix64 m1 | `0xFF51AFD7ED558CCD`                     | 0          | **1176**    | driver VMP K0 + hash-dispatch |
| Murmur3 fmix64 m2 | `0xC4CEB9FE1A85EC53`                     | 0          | 0 (on disk) | companion (resolves live-only) |
| FNV1a-64 basis    | `0xCBF29CE484222325`                     | 1          | 5           | kernel API-name string hash |
| FNV1a-64 prime    | `0x00000100000001B3`                     | 1          | 3           | companion |

*SplitMix64 m1 is **not present on-disk in b.dll** as a contiguous
imm64 literal — re-scan on the full 24,245,760-byte `b.dll` image
returns zero hits for every plausible encoding (little-endian
imm64 `b9 e5 e4 1c 6d 47 58 bf`, big-endian imm64, both 32-bit
halves `0xBF58476D` / `0x1CE4E5B9` as standalone imm32 literals,
and ASCII hex `BF58476D1CE4E5B9`). The one-liner that reproduces
the count:
```python
import re, struct
d = open(r"EasyAntiCheat_EOS.dll","rb").read()
m1 = struct.pack("<Q", 0xBF58476D1CE4E5B9)
print(len(list(re.finditer(re.escape(m1), d))))  # -> 0
```
This forces one of two interpretations: (a) the b.dll dispatch
hash is a **single-constant mix** (`(x ^ x>>N) * m2`) that never
needs m1, and the m2 count alone is the true dispatch-site count;
or (b) m1 is reconstructed at runtime from the packer (e.g.
`mov r/m64, imm32 + or r/m64, imm32` with masked halves that do
not match the raw byte windows above). The driver row is still
correct — the kernel side carries m1 and m2 as literal imm64
pairs at `0x265b95a` / `0x265b972` (12-byte stride, confirmed via
a separate byte scan on `EasyAntiCheat_EOS.sys`).

### J.2  Imm64 hash accumulators that look like SIMD lanes

Four XXH64 lanes (the P1/P2 interleave at b.dll `0x23e4d2..
0x23e8e2`) are consistent with an AVX2 4-lane hash body: each
lane uses `P1` for round-mixing and `P2` for seed derivation,
and the hit density (4 P1 hits + 5 P2 hits in ~1 KB) matches
the expected literal footprint of a 4-lane unrolled XXH64
implementation (`xxhash64_vec4`).

### J.3  AES tables (absent)

AES SBox / Rijndael constants were not scanned here because
EAC's packet crypto (see [`./source_mds/39_telemetry_channel.md`](./source_mds/39_telemetry_channel.md))
is **not integrity scanning** — it's transport confidentiality.
The integrity surface uses only the hash primitives listed in
§J.1. If a cheat tries to defeat integrity by patching the AES
layer, it changes nothing — the hash signal is computed before
AES wrap.

### J.4  Heuristic primitives

- **Page dirty-bit aggregation** — bitmap built during `MmCopyMemory
  (MM_COPY_MEMORY_PHYSICAL)` traversal, 1 bit per page across
  scan ring.
- **Return-address bitmap** — bitmap built during periodic stack
  walks (`RtlVirtualUnwind`) of ring-3 game threads; any RA
  resolving into `MEM_PRIVATE` sets a flag.
- **Handle-type histogram** — snapshot of handle-types open in
  the game process, delta-compared against the baseline. A spike
  in `Section` / `Process` / `Thread` handles is a flag.
- **Timer-interrupt jitter** — if the periodic timer the scan
  worker schedules on is itself delayed (APC storm, DPC storm,
  or thread suspension), delta is recorded.

---

## §K — PE-parsing primitives inside EAC

EAC parses other modules' PE headers constantly — for every image
load, every scan pass, every big-pool survey, and every
`VadImageMap` cross-check. The primitives:

### K.1  Native section walker (driver)

- Function body at **driver `0x1400CC729`** (parent IOCTL-
  associated function at `0x1400CC694`).
- Validates `IMAGE_DOS_HEADER.e_magic == 'MZ'`, follows
  `e_lfanew`, validates `IMAGE_NT_HEADERS.Signature == 'PE\0\0'`.
- Walks `IMAGE_FILE_HEADER.NumberOfSections` entries of
  `IMAGE_SECTION_HEADER` (40 bytes each).
- Skips sections where `VirtualAddress == 0` or `VirtualSize ==
  0` (defensive; catches hollowed images with zero'd section
  tables).
- Matches full 8-byte `Name` (so `".text"` vs `".text\0"` is
  distinguished — defeats cheats that create a `".textx"`
  section and hope the hasher takes the wrong one).
- Writes section-address and section-size outputs to caller-
  provided pointers.
- 11/11 Unicorn-controlled cases pass. See
  [`./source_mds/IOCTL_22E047_WALKER.md`](./source_mds/IOCTL_22E047_WALKER.md)
  for the verification harness.

### K.2  Authenticode PE-hash computation

EAC implements the PKCS#7 Authenticode hash rules directly (not
via WinTrust) because the kernel-side path needs to hash during
a scan pass without reentering user-mode:

1. Hash `DOS_HEADER + NT_HEADERS.FileHeader + NT_HEADERS.
   OptionalHeader` — but skip:
   - `OptionalHeader.CheckSum` (the 4-byte PE checksum).
   - `OptionalHeader.DataDirectory[CERTIFICATE]` entry.
2. Hash each section's raw bytes in VA order.
3. Hash any data after the last section but before the
   certificate table.

Primitive: inlined SHA-256 (§J.1). The PE-hash primitive is a
second use of the same SHA-256 constants listed above — so no
distinct byte-anchor.

### K.3  Imports-table walker

For IAT verification (§G), EAC walks:

- `IMAGE_DIRECTORY_ENTRY_IMPORT` → array of `IMAGE_IMPORT_
  DESCRIPTOR`.
- For each descriptor, walk `OriginalFirstThunk` and
  `FirstThunk` arrays in lockstep. `OriginalFirstThunk` points
  at the name/ordinal (bound by the loader), `FirstThunk` holds
  the live function pointer (potentially patched).
- For each thunk, resolve the target module by name
  (`IMAGE_IMPORT_DESCRIPTOR.Name`), find it in the module
  cache, and assert `FirstThunk` points into that module's
  `.text`.

### K.4  Exports-table walker

For export-hash verification (§G.2):

- `IMAGE_DIRECTORY_ENTRY_EXPORT` → `IMAGE_EXPORT_DIRECTORY`.
- Hash the entire contiguous export table (names, ordinals,
  function RVAs) with SHA-1 truncated to 128-bit.
- Compare against baseline.

---

## §L — Suspicious-signature .rdata sweep & imm-constant audit

A sweep of `.rdata` and `.text` for strings/literals a cheat
*might expect EAC to look for*:

### L.1  Debug-magic sentinels

| Constant       | b.dll hits | Context                                      | Driver hits | Context |
|----------------|------------|----------------------------------------------|-------------|---------|
| `0x1337`       | 0          | —                                            | 1 (`0x2d52bc`) | decrement-stride table, *cheat-sentinel scan constant* |
| `0xDEADBEEF`   | 0          | —                                            | 4 (`0x2cecc0..`) | 4x consecutive, 16-byte canary scan block |
| `0xCAFEBABE`   | 0          | —                                            | 0           | — |
| `0xFEEDFACE`   | 0          | —                                            | 0           | — |
| `0xBAADF00D`   | 0          | —                                            | 0           | — |

The ONLY debug-magic sentinel scanned-for by EAC (per disk-image
evidence) is `0xDEADBEEF` in the driver. This is both:

- A **defensive canary** inside the driver's own data structures
  (stack-cookie-like), and
- A **pattern the scan worker looks for inside MEM_PRIVATE
  regions** (classic cheat-code sentinel).

### L.2  Lexical cheat-name hunt

| Term          | b.dll hits                  | Driver hits | Mapped a.dll hits (noisy) |
|---------------|-----------------------------|-------------|---------------------------|
| `"cheat"`     | 1 (`0x2ed440`, inside error-string `"Internal anti-cheat error"` — the substring `"cheat"` lands at `0x2ed44e`, 14 bytes into the string) | 0 | 5+ (contamination from dossier text in user proc memory) |
| `"hack"`      | 0                           | 0           | 7 (dossier contamination) |
| `"bypass"`    | 0                           | 0           | 0 |
| `"injector"`  | 0                           | 0           | 0 |
| `"mapper"`    | 0                           | 0           | 2 (ASCII, inside `"RPC: BCache corruption detected"`-adjacent), 14 UTF-16 inside `"endpoint mapper"` |
| `"kdmapper"`  | 0                           | 0           | 0 |
| `"EulenClient"` | 0                         | 0           | 0 |
| `"acheat"`    | 0                           | 0           | 0 |

**Reading:** EAC does **not** lexically scan for cheat names.
The one `"cheat"` hit in b.dll is `"Internal anti-cheat error"`
(string head at `0x2ed440`, no trailing period on disk — the final
`.` is added by the formatter that surfaces the error) — an
error-string, not a scan target. The lexical hits in
`adll_loaded_v2.dmp` all come from user-process contamination
(dossier text that was open in the same process at dump time)
and are **not EAC content**. This matches EAC's architecture:
detection is *behavioural* (what the memory looks like, what
APIs are being called, what the hashes compute to), not *lexical*
(what the strings say). Lexical cheat-scanning is effectively
useless anyway — any public cheat renames its exports in a day.

### L.3  Protection-stack self-reveal strings

The driver's `.rdata` contains the WinTrust-provider name
strings in cleartext (they are NOT fully VMP-encrypted,
presumably because `CryptQueryObject` passes them by pointer):

- `SoftpubLoadSignature` @ **driver `0x0031bd94`** region
- `SoftpubLoadMessage` @ same region, immediately after
- `SoftpubAuthenticode.Blob._64_` @ same region
- `%s\SOFTWARE\Microsoft\Sys...` — registry key path template,
  same region

### L.4  Embedded PE sentinel count

- `b.dll`: 72 `MZ` matches on-disk. Most are reloc fillers and
  the embedded cert blob preamble; **one real sub-PE** at the
  expected `0x78` `e_lfanew`.
- `driver`: 114 `MZ` matches on-disk; **3 `PE\0\0` markers** at
  `0x78` (self), `0x2bf2e94`, and `0x2bffc31` (two embedded
  sub-PEs or marker-adjacent captures inside the VMP blob —
  live-dump needed to distinguish).

### L.5  Identity strings

- `"Easy Anti-Cheat"` at **b.dll `0x002ed300`, `0x002ed338`,
  `0x002ed510`** — three on-disk uses, each the head of a longer
  NUL-terminated string:
  - `0x002ed300` → `"Easy Anti-Cheat Hash Catalogue not found"`
    (hash-catalogue missing — load-path error surface)
  - `0x002ed338` → `"Easy Anti-Cheat Hash Catalogue"` (bare catalogue
    label used for the module-name match in the cache lookup)
  - `0x002ed510` → `"Easy Anti-Cheat service is unavailable"`
    (service-handshake failure surface)
- `"\SystemRoot\"` at **driver `0x0031b9cc`** (path prefix for
  synthesised `NtOpenFile` on `\SystemRoot\System32\drivers\…\.sys`).
- `".sys"` at **b.dll `0x003025e5`** and **driver `0x0031b9c2`**.

### L.6  "Anti-cheat error" copy strings (visible user-facing)

In the b.dll .rdata block around `0x2ed300..0x2ed500` sit the
user-facing strings that surface via `AntiCheat.Error.*`:

- `"Internal anti-cheat error"` @ `0x2ed440` (NUL-terminated, 25
  bytes; no trailing period on disk — the `"cheat"` substring that
  §L.2 flags is 14 bytes in, at `0x2ed44e`)
- `"Corrupted packet flow"` @ (adjacent)
- `"Cannot run under Virtual Machine"` @ (adjacent)
- `"Validation of the anti-cheat configuration failed"` @
  (near-adjacent cluster, byte-equal to the a.dll copy at
  `0x00fe7ed0` in the live dump).

These are the **output** of the integrity pipeline — the
verdict phrasing that surfaces in `BAN_PIPELINE_WALKTHROUGH.md`
step 11 ("user-visible error").

---

## §M — Research-framing bypass surface (per category)

Treat each bypass as a historically-published research result:
EAC caught a class of attack, researchers publicly discussed the
counter-move, EAC caught the counter-move, and so on. Nothing in
this section is a how-to; each row names the category, points at
the primitive EAC uses to catch it, and names the UC/secret.club
write-up where the public chess match is recorded.

### §A — Self-integrity bypass surface

- *Un-hook + re-hook around the scan.* Requires predicting the
  jittered scan cadence. The random per-session offset makes
  this fragile; the historical work from vmcall on timing the
  scan worker's instruction pointer (secret.club, 2020) applies.
- *Patch out one of the three redundant SHA-256 hashers.* The
  triple-redundant K-table layout in b.dll (§J.1) exists exactly
  to defeat single-point patch-outs.
- *Pause the watchdog thread.* Catches sustained stalls; short
  stalls get through but the baseline re-fires on the next scan
  period.

### §B — Game `.text` bypass surface

- *Hotpatch only during a known-quiet window* (frame-render, IO-
  wait). EAC's write-watch correlation (§B.5) catches dirtied
  pages even if the bytes are restored.
- *Page-remap hooks (CoW hijack).* Historical, Windows-10-era;
  largely closed by HVCI. §F PTE/VAD disagreement also catches
  this at kernel level.

### §C — Module-list bypass surface

- *Unlink from PEB only.* Caught by cross-check against kernel-
  side `PsLoadedModuleList`.
- *Unlink from all three PEB lists and also miss the kernel
  callback.* Requires manual mapping — falls back to §F.
- *Spoof the backing file (`VadImageMap`'s FilePointer).*
  Caught by signer-fingerprint mismatch (§H).

### §D — Shellcode / manual-map bypass surface

- *Zero the `MZ` header after mapping.* Only defeats the quick
  `MZ`-sweep; the signature-less sweeps (hash-cluster, RWX,
  PTE-vs-VAD) still fire.
- *Use a `VadWriteWatch` region to stage the shellcode and
  pivot in from a legitimate JIT path.* Caught by handle-type
  histogram + return-address bitmap (§J.4).
- *Keep the entire payload in kernel non-paged pool reachable
  only via a syscall from user-mode.* Caught by big-pool scan
  that looks for `PAGE_EXECUTE` pool with no owning image
  (§C.2).

### §E — Permission-anomaly bypass surface

- *Set X bit on individual PTEs without touching VAD.* Caught
  by PTE/VAD disagreement (§E.2).
- *Allocate RWX in a region that will be flagged RW by the
  VAD, then release.* The region's dirty-bit history still
  leaks it.

### §F — VAD bypass surface

- *Unlink the `_MMVAD` from the AVL tree.* Caught by PTE
  cross-check (§E.2) — the PTE still maps the region even if
  the VAD is unlinked.
- *Corrupt `_MMVAD.VadType` to look like `VadImageMap` with a
  spoofed subsection.* Caught by `ControlArea->FilePointer`
  back-walk + signer cert (§H).
- *Disable the kernel driver entirely (BYOVD / blinder on
  EAC).* The Sam-authored `pocs/eac-blinder-integrated/`
  POCs explore this — detection is then up to the *service*
  (`EasyAntiCheat_EOS.exe`) losing contact with its driver,
  which itself is a detection signal.

### §G — IAT / export-table bypass surface

- *Patch an IAT thunk in one of the hot modules.* Caught by
  IAT target validation (§G.1).
- *Replace an exported function's RVA in `IMAGE_DIRECTORY_
  ENTRY_EXPORT`.* Caught by export-table hash (§G.2).
- *Hook via VEH / vectored-exception-handler chain.* EAC
  validates the VEH chain head pointer against the known-safe
  set (b.dll inline check, not fully byte-anchored here).

### §H — Signing bypass surface

- *Disable DSE.* Catches zero drivers at the loader level, but
  EAC's own cert-chain walk still fires on vulnerable/leaked-
  cert drivers.
- *BYOVD with a one-shot primitive.* The BYOVD driver is still
  observed; only the exploitation is short-lived. Signer-DN
  fingerprint plus vulnerable-list hit still bans post-facto.
- *Hollow out a known-good driver post-load.* Caught by baseline-
  vs-current hash compare (§B.2; attack window between load
  and first scan is small by design).

### §I — Hash-table / resolver bypass surface

- *Patch the hash-dispatch table itself.* Caught by resolver's
  periodic re-hashing of each resolved target function (§I.3).
- *Patch the shadow table.* Caught by Merkle-root mismatch
  against the per-thread context table.
- *Patch the Merkle-root publication path.* The `lock cmpxchg`
  publication is observable by multiple readers; a missing
  publication is itself a signal.
- *Modify the resolver code pages.* Caught by self-integrity
  (§A).

---

## §N — Open gaps & verification handles

Known gaps where byte-anchoring is incomplete:

1. **WinTrust GUID byte-anchors.** On-disk sweep returns zero
   hits for either GUID; live-dump record is in the fact-sheet.
   Verification handle: open the live driver image in the
   kernel debugger, search `.rdata` region for the two 16-byte
   GUIDs; expected offset ~`0x002fff??` based on the proximity
   of the `Softpub*` strings at `0x0031bd94`.
2. **Driver's shadow hash-table base.** Resolved by an opaque
   VMP pointer per-dispatch; no static `[reg+off]` to locate
   on disk. Verification handle: Unicorn-emulate a single
   VMENTER with the known K0 (`0xFF51AFD7ED558CCD`) and
   follow the first table load.
3. **`MmBigPoolTable` resolution pattern.** The exact byte
   pattern the driver uses to locate `MmBigPoolTable` (which
   is not exported) is not anchored here. Verification handle:
   diff the driver's `.text` around the FNV1a-64 hits
   (`0x001b5c43` first) — the pattern-matcher loop should be
   nearby.
4. **The scan-worker state-block struct layout.** Shape
   recorded in `source_mds/29_per_thread_context_table.md` at
   offset `+0x4e8`; full 0x40-byte block definition still
   `[inf]` (inferred from scan logic in `./source_mds/14_...md`).
5. **Live-only facts** (12 RSA SPKI mapped offsets, 2 ECDSA-
   P256 key positions, Wintrust GUIDs) need a fresh live dump
   to verify byte-identical with the fact-sheet. Current
   on-disk sweep confirms **12 RSA SPKI blobs** in the driver
   file but at earlier offsets (`0x002c035b8..`) because VMP
   repoints at runtime.

---

## §O — References

### Partner dossiers (this tree)

- [`./FORTNITE_EAC_COMPLETE.md`](./FORTNITE_EAC_COMPLETE.md) — master 1858-line reversal
- [`./BAN_PIPELINE_WALKTHROUGH.md`](./BAN_PIPELINE_WALKTHROUGH.md) — detection → verdict → ban flow
- [`./HANDBOOK_INVENTORY_FACTSHEET.md`](./HANDBOOK_INVENTORY_FACTSHEET.md) — baseline binaries + endpoints + keys
- [`./TLS_PIN_HARNESS.md`](./TLS_PIN_HARNESS.md) — service.exe dead-pin analysis
- [`./ADLL_NAMEDOBJ_INVENTORY.md`](./ADLL_NAMEDOBJ_INVENTORY.md) — a.dll encrypted named-object probes
- [`./source_mds/14_memory_integrity_scans.md`](./source_mds/14_memory_integrity_scans.md) — scan cadence and surfaces
- [`./source_mds/22_kernel_module_integrity.md`](./source_mds/22_kernel_module_integrity.md) — kmod cache + PE walker
- [`./source_mds/15_dse_hvci_vbs.md`](./source_mds/15_dse_hvci_vbs.md) — kernel-build detection
- [`./source_mds/19_driver_signature_and_cert_chain.md`](./source_mds/19_driver_signature_and_cert_chain.md) — cert chain internals
- [`./source_mds/24_murmur_fmix64_dispatch_catalog.md`](./source_mds/24_murmur_fmix64_dispatch_catalog.md) — driver dispatch catalog
- [`./source_mds/25_splitmix64_clustering_bdll.md`](./source_mds/25_splitmix64_clustering_bdll.md) — b.dll dispatch catalog
- [`./source_mds/26_bdll_syscall_table.md`](./source_mds/26_bdll_syscall_table.md) — 237 direct `0x0F05` syscalls
- [`./source_mds/27_ioctl_handlers_full_walk.md`](./source_mds/27_ioctl_handlers_full_walk.md) — handshake IOCTL semantics
- [`./source_mds/29_per_thread_context_table.md`](./source_mds/29_per_thread_context_table.md) — context-table layout
- [`./source_mds/33_input_device_integrity.md`](./source_mds/33_input_device_integrity.md) — input-stack integrity
- [`./source_mds/40_backend_verdict_pipeline.md`](./source_mds/40_backend_verdict_pipeline.md) — event schema + verdict logic
- [`./source_mds/41_ban_taxonomy.md`](./source_mds/41_ban_taxonomy.md) — ban subcode catalog

### External

- Microsoft Docs — `PsSetLoadImageNotifyRoutine`, Authenticode
  PE hash rules:
  <https://learn.microsoft.com/windows-hardware/drivers/>
- Microsoft — Kernel-Mode Code Signing policy:
  <https://learn.microsoft.com/windows-hardware/drivers/install/kernel-mode-code-signing-policy--windows-vista-and-later-/>
- Windows Internals (7th ed.) — Virtual Memory, VAD tree, Image
  loader chapter.
- Intel SDM Vol. 3A — paging and page-table structures.
- vmcall, "BattlEye stack walking" (secret.club, 2020-01-05):
  <https://secret.club/2020/01/05/battleye-stack-walking.html>
- drew, "Hiding execution of unsigned code in system threads"
  (secret.club, 2021-01-12):
  <https://secret.club/2021/01/12/callout.html>
- UnknownCheats — scan-timing and manual-map threads (indexed
  in [`./source_mds/46_unknowncheats_thread_catalog.md`](./source_mds/46_unknowncheats_thread_catalog.md)).

---

### Byte-anchor index (quick-reference)

| Address                     | What it is                                          |
|-----------------------------|-----------------------------------------------------|
| b.dll `0x00000413, …`       | splitmix64_m2 dispatch stub (first hits in .text)   |
| b.dll `0x0023e4d2..0x0023e8e2` | XXH64 4-lane body (P1+P2 interleave)              |
| b.dll `0x00293240`          | SHA-256 H[8] table (instance 1)                     |
| b.dll `0x002e55f0`          | SHA-256 H[8] table (instance 2)                     |
| b.dll `0x002e67a0`          | SHA-256 H[8] table (instance 3)                     |
| b.dll `0x002e70b0`          | BLAKE2 IV0                                          |
| b.dll `0x002e7120`          | SHA-256 K[64] table (instance 1)                    |
| b.dll `0x002e7a90`          | CRC32C poly                                         |
| b.dll `0x002eb3f4`          | SHA-256 K[64] table (instance 2)                    |
| b.dll `0x002ed300, 0x002ed338, 0x002ed510` | `"Easy Anti-Cheat"` string head (3 uses: Hash-Catalogue-not-found, Hash-Catalogue, service-unavailable) |
| b.dll `0x002ed440`          | `"Internal anti-cheat error"` (user-facing verdict; no trailing period on disk, "cheat" substring sits 14 B in at `0x002ed44e`) |
| b.dll `0x002f2b40`          | SHA-256 K[64] table (instance 3)                    |
| b.dll `0x002f444b`          | `"Anti-Cheat Integrity Intermediate CA1"` subject   |
| b.dll `0x002f46c0`          | Intermediate-CA1 DER blob start (per fact-sheet)    |
| b.dll `0x002f46f4`          | `"Anti-Cheat Integrity CA11"` subject               |
| b.dll `0x002f4804`          | `"Anti-Cheat Integrity Intermediate CA10"` subject  |
| driver `0x00001000..0x27c463` | `.text` section (native stub + VMENTERs)          |
| driver `0x00002451, 0x000a1645` | `BE` substring hits (false positive — inside longer strings) |
| driver `0x00005f89a, 0x000b2442, 0x000ba5bf` | SHA-1 H[4] constant (many more hits) |
| driver `0x00009eb3, 0x0000a9bb, 0x0000aa87` | Murmur3 fmix64_m1 (hash-dispatch, early .text) |
| driver `0x001b5c43`         | FNV1a-64 basis (kernel API-name string hash)        |
| driver `0x002cecc0..0x002cecc?` | 4x 0xDEADBEEF canary block (scan-pattern)       |
| driver `0x002d52bc`         | 0x1337 decrement-stride table (scan-pattern)        |
| driver `0x002d9308, 0x002d9c30, 0x00311b84` | SHA-1 H[0] constant               |
| driver `0x002d94a0`         | SHA-256 K[0] (early executive-section instance)     |
| driver `0x002fce90`         | CRC32-IEEE reversed poly (0xEDB88320)               |
| driver `0x00303c00`         | CRC32C poly (0x82F63B78)                            |
| driver `0x00311b88, 0x00311c1c` | SHA-256 H[0]                                    |
| driver `0x00311c18`         | BLAKE2 IV0                                          |
| driver `0x00311d00, 0x00311e04` | SHA-256 K[64]                                   |
| driver `0x0031b9c2`         | `".sys"` string                                     |
| driver `0x0031b9cc`         | `"\SystemRoot\"` path prefix                        |
| driver `0x0031bd94`         | `"SoftpubLoadSignature"` region (WinTrust)          |
| driver `0x02c035b8`         | first embedded RSA SPKI blob                        |
| driver `0x02c03cd7`         | second embedded RSA SPKI blob                       |
| driver `0x02c0442a`         | third embedded RSA SPKI blob                        |
| driver `0x1400CC729` (VA)   | native PE section walker body (parent `0x1400CC694`)|
| driver `0x0265b95a`         | SplitMix64 m1 (lone kernel-side use)                |
| driver `0x0265b972`         | SplitMix64 m2 (lone kernel-side use)                |

Fin — the full memory-integrity story, grounded in the bytes.
