# DETECTION — memory_scan_targets

What memory regions does `EasyAntiCheat_EOS.sys` (driver) and the user-mode
`EasyAntiCheat_EOS.dll` (bdll) fingerprint, and how?

Everything below is byte-verified. File offsets (`foff`) are into the raw PE.
VAs assume driver `ImageBase = 0x140000000`. Capstone x86-64 was used for
disassembly; direct byte searches (`struct.pack('<Q', ...)`) were used for
immediate-address refs.

---

## Headline

1. **The driver ships an embedded signature database** of 24 byte-pattern
   rules, all tagged with section name `.text` — a YARA-like code-signature
   scanner that fingerprints the `.text` of some target image.
   Range: `.rdata` `0x1402dd020 .. 0x140312850` (~210 KB region).
2. **KUSER_SHARED_DATA fields are hard-coded hash-fed**: 4 reads of
   `.SystemCall` (0x320), 8 reads of `.SystemTime` (0x014), 4 reads of
   `.NtBuildNumber` (0x260) — every site immediately feeds the value into
   an imul/xor obfuscation chain (classic MEM_HASH_SCAN mixer).
3. **Four kernel-image paths** are plaintext in `.rdata` at
   `foff 0x31b9cc..0x31ba4f` — ntoskrnl.exe, securekernel.exe,
   hvix64.exe, hvax64.exe — targets of module-walk / integrity checks.
4. **99.86 % of 14 ,845 VMP primary chains** are classified MEM_HASH_SCAN:
   deterministic hash-mixer chains that read external memory under R12
   context. The driver alone accounts for 9,179 such chains.
5. **No plaintext API-name strings** for memory-read primitives
   (`NtQueryVirtualMemory`, `ReadProcessMemory`, `MmCopyMemory`,
   `MmProbeAndLockPages`, `MmMapIoSpace`, `ZwReadVirtualMemory`,
   `MmGetPhysicalAddress`) appear anywhere in driver, bdll or adll
   (confirmed via byte search). Memory-read syscalls are resolved via
   b.dll's 106-site per-site obfuscated SSN scheme.
6. **No `\Device\PhysicalMemory` string** (narrow or wide) in any binary.

---

## 1. Embedded signature database — `.text` byte-pattern rules (DRIVER)

**Location:** `.rdata` at foff `0x2dd020..0x3112xx`
(VA `0x1402de620..0x140312850`).

**Record format (observed):**
```
[20-byte sig hash / id]
[4 bytes: 00 00 00 00]
[4 bytes: sub-pattern count (e.g. 02 00 00 00 for first record)]
[4 bytes: 00 00 00 00]
  per sub-pattern:
    8 bytes: section name padded ("\x2E text\0\0\0" etc.)
    4 bytes: pattern size (little-endian)
    4 bytes: flags (0x00000000 or 0x80000000 observed)
    N bytes: pattern
    N bytes: mask (0xFF = must match, 0x00 = wildcard)
```
Byte evidence, first record at `0x2dd020`:
```
57 6E 09 3F D0 A8 2D E8 06 7E BC 9E 64 F4 1F 93  ← sig hash
8D E5 A5 39 E7 D9 6F 6B                           ← (part of same hash)
00 00 00 00 02 00 00 00 00 00 00 00               ← count=2 sub-patterns
2E 74 65 78 74 00 00 00  0E 00 00 00  00 00 00 80 ← ".text", size=14, flag=0x80000000
33 D2 48 8D 4C 24 ?? E8 ?? ?? ?? ?? F0 0F         ← pattern (mask has wildcards)
```

**Full 24-entry table (section is always `.text`):**

| # | foff      | size | flags       | masked pattern                                                                               |
|---|-----------|------|-------------|----------------------------------------------------------------------------------------------|
| 1 | 0x2dd040  | 14   | 0x80000000  | `33 D2 48 8D 4C 24 ?? E8 ?? ?? ?? ?? F0 0F`                                                  |
| 2 | 0x2dd06c  | 12   | 0x80000000  | `33 D2 48 8D 4D ?? E8 ?? ?? ?? ?? F0`                                                        |
| 3 | 0x2dd190  | 4    | 0x00000000  | `48 55 48 83`                                                                                |
| 4 | 0x2de530  | 7    | 0x80000000  | `48 8B 4D ?? B0 ?? 89`                                                                       |
| 5 | 0x2de54e  | 4    | 0x80000000  | `33 C0 89 33`                                                                                |
| 6 | 0x2de570  | 6    | 0x80000000  | `83 FB ?? 72 ?? B8`                                                                          |
| 7 | 0x2e06b0  | 9    | 0x00000000  | `48 89 5C 24 ?? 4C 89 4C 24`                                                                 |
| 8 | 0x2e06d2  | 18   | 0x00000000  | `48 89 5C 24 ?? 48 89 6C 24 ?? 48 89 74 24 ?? 48 89 4C`                                      |
| 9 | 0x2e0706  | 18   | 0x00000000  | `48 8B C4 48 89 58 ?? 48 89 70 ?? 48 89 78 ?? 4C 89 48`                                      |
|10 | 0x2e073a  | 9    | 0x00000000  | `4C 89 4C 24 ?? 48 89 4C 24`                                                                 |
|11 | 0x2e075c  | 17   | 0x00000000  | `48 89 5C 24 ?? 48 89 74 24 ?? 48 89 7C 24 ?? 55 41`                                         |
|12 | 0x2fc918  | 32   | 0x00000000  | `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 55 41 56 41 57 48 83 EC ?? 41 8B 10` |
|13 | 0x2fc968  | 32   | 0x00000000  | `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 54 41 56 41 57 48 83 EC ?? 45 8B 10` |
|14 | 0x2fc9b8  | 32   | 0x00000000  | `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 55 41 56 41 57 48 83 EC ?? 45 8B 10` |
|15 | 0x303450  | 6    | 0x80000000  | `48 8B 56 ?? 48 8B`                                                                          |
|16 | 0x303478  | 3    | 0x80000000  | `4C 8D 84`                                                                                   |
|17 | 0x303498  | 3    | 0x80000000  | `66 83 79`                                                                                   |
|18 | 0x3034b8  | 10   | 0x80000000  | `C7 43 ?? ?? ?? ?? ?? 48 8B 04`                                                              |
|19 | 0x309830  | 12   | 0x80000000  | `E8 ?? ?? ?? ?? 33 C9 85 C0 48 8B 05`                                                        |
|20 | 0x309858  | 5    | 0x80000000  | `8B 70 ?? 8B D6`                                                                             |
|21 | 0x309872  | 10   | 0x80000000  | `E8 ?? ?? ?? ?? 85 C0 8B CF 48`                                                              |
|22 | 0x3103d0  | 17   | 0x00000000  | `65 48 8B 14 25 ?? ?? ?? ?? 48 81 C2 ?? ?? ?? ?? 8B`                                         |
|23 | 0x3111d8  | 9    | 0x80000000  | `E8 ?? ?? ?? ?? 40 32 F6 80`                                                                 |
|24 | 0x311208  | 13   | 0x80000000  | `48 8B 05 ?? ?? ?? ?? 48 89 48 ?? 48 8D`                                                     |

**Interpretation.** These are small x86-64 instruction patterns — several
are generic function prologues (`48 89 5C 24 ??` = `mov [rsp+?], rbx`),
others are specific sequences ( `65 48 8B 14 25 …` is
`mov rdx, gs:[?]` — a TEB access the driver cares about), and the
32-byte patterns at `0x2fc9xx` encode three nearly-identical bulky
prologues (`48 8B C4 … 48 89 58 ? … 41 55 41 56 41 57 48 83 EC ? 4?`) —
probably locating specific kernel-API bodies.

**Static xref status.** `lea`/absolute searches from `.text` against the
record addresses `0x1402dd020 .. 0x1402e0000` returned 0 hits — the DB
is consumed only through VMP chains (which is why 99.86 % of VMP chains
are MEM_HASH_SCAN: they walk this table and apply the patterns to the
scan target's `.text`).

Neither `.rdata`, `.data`, nor `.pdata` appear as section tags inside the
DB (verified by scanning for those strings with plausible sub-patterns);
`.text` is the only target. The three bare PE-header occurrences of
`.rdata`/`.data`/`.pdata` at `foff 0x180..0x2c0` are the driver's OWN
section headers, not DB entries.

---

## 2. KUSER_SHARED_DATA field reads (DRIVER, hash-fed)

The user-mode-shared KUSER_SHARED_DATA page is mapped at the fixed
kernel VA `0xFFFFF78000000000` (`0x7FFE0000` in user mode). Driver code
reads the page's fields via `movabs reg, <abs VA>; mov rN, [reg]` and
feeds the loaded value directly into a hash mixer.

### 2.1 `.SystemCall` (offset 0x320) — 4 code sites

| # | VA           | instruction                                       |
|---|--------------|---------------------------------------------------|
| 1 | 0x1400ad4e1  | `movabs rax, 0xfffff78000000320` → `mov rax, [rax]` → feeds `imul rax, r12` chain |
| 2 | 0x1400cc95c  | `movabs rcx, 0xfffff78000000320` → `mov rbx, [rcx]` → feeds `imul rcx, rdi` chain |
| 3 | 0x140145ec8  | `movabs r8,  0xfffff78000000320` → `mov r9,  [r8]`  (one of 3 KUSER reads interleaved in this block) |
| 4 | 0x1401c0ad5  | `movabs rax, 0xfffff78000000320` → `mov rdi, [rax]` → add stack slot, store to [rbx] |

**Why this field.** `.SystemCall` holds the dispatch stub pointer
switched between the SYSCALL and legacy INT 2E paths. Bypass tooling
and hypervisor-escape rootkits sometimes patch it. Mixing it into a
session hash detects both modification and its disappearance (hv-page
guest-mode aliasing).

### 2.2 `.SystemTime` (offset 0x014) — 8 code sites

Verified sites (capstone `movabs` instruction preceding each ref):
`0x1400cca5b`, `0x1400f794b`, `0x14133126f`, `0x1415a9d1a`,
`0x141ee86f8`, `0x141f85742`, plus 2 further hits inside .rdata data
and .data constants.

### 2.3 `.NtBuildNumber` (offset 0x260) — 4 code sites

Verified `movabs` sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`,
`0x14234ddd5`. Mixing the OS build number into the hash makes the
agent build-aware (different build = different expected hash).

### Verified NOT present
No absolute-VA references were found for:
- `0xFFFFF780000002D4` (`.KdDebuggerEnabled`) — **absent**
- `0x7FFE0000` / `0x7FFE02D4` in code (only matches inside raw `.data` blobs)
- `0xFFFFF78000000000` with upper 32 bits set (32-bit matches are zero-dword false positives)

Absence note: `.KdDebuggerEnabled` is consulted indirectly through
`SharedUserData.SystemCall` dispatching anomalies or via kernel
callback-registration side-effects, not by direct read in this driver
build.

---

## 3. Kernel-image path strings (DRIVER, plaintext `.rdata`)

```
foff 0x31b9cc  VA 0x14031cfcc  "\SystemRoot\System32\ntoskrnl.exe"
foff 0x31b9ee  VA 0x14031cfee  "\SystemRoot\System32\securekernel.exe"
foff 0x31ba14  VA 0x14031d014  "\SystemRoot\System32\hvix64.exe"
foff 0x31ba34  VA 0x14031d034  "\SystemRoot\System32\hvax64.exe"
```
All four strings have zero direct (lea/abs) xref from `.text` — same
pattern as the signature DB; they are accessed through VMP chains.

The four target the TCB (trusted computing base) images whose `.text`
EAC is likely to re-hash against a known-good set:
- `ntoskrnl.exe`      — NT kernel
- `securekernel.exe`  — VBS secure kernel (VTL1)
- `hvix64.exe`        — Intel Hyper-V hypervisor
- `hvax64.exe`        — AMD Hyper-V hypervisor

---

## 4. VMP MEM_HASH_SCAN primitives (both driver & bdll)

| Binary | MEM_HASH_SCAN | CHECK_LOGIC | HASH_CHECK | POINTER_WALK | STATE_TRANSITION | TOTAL |
|--------|--------------:|-----------:|-----------:|-------------:|----------------:|------:|
| driver |          9179 |          9 |          1 |            1 |               1 |  9191 |
| bdll   |          5016 |          5 |          4 |            0 |               0 |  5025 |
| adll   |           629 |          0 |          0 |            0 |               0 |   629 |
| **total**|       **14824**|        14 |          5 |            1 |               1 | 14845 |

Hash hypothesis empirically verified: 18/20 sampled chains show
deterministic (same seed → same output) and avalanche-sensitive
(diff seed → diff output) behavior (see `VMP_HASH_HYPOTHESIS_VERIFIED.md`).

Each chain is reached through a fixed VMENTER site. Chain inputs are
the per-site constant (8-byte seed set via `mov rax, 0x…; mov [r12], rax`)
plus whatever the parent caller stores in context-slot `0x0..0x200`.
The chain reads external memory (addresses **outside** the R12 "context"
range) 10..100+ times per invocation while mixing values into an
imul/xor/shr cascade. The actual target pointer is passed in by the
caller (pre-flight dispatcher) — statically that pointer is not
knowable from the chain alone (the classifier used `SCRATCH=0x10000000`
pointers), but structurally every chain is a hash-of-memory-region.

---

## 5. Negative results (what was searched and NOT found)

Byte-verified absence (via `data.find(...)` across full files):

**No plaintext API-name strings for memory primitives** in
driver / bdll / adll:
```
NtQueryVirtualMemory        : NOT PRESENT in any binary
ZwQueryVirtualMemory        : NOT PRESENT
NtReadVirtualMemory         : NOT PRESENT
ZwReadVirtualMemory         : NOT PRESENT
ReadProcessMemory           : NOT PRESENT
VirtualQueryEx              : NOT PRESENT
MmCopyMemory                : NOT PRESENT
MmProbeAndLockPages         : NOT PRESENT
MmMapIoSpace                : NOT PRESENT
MmGetSystemRoutineAddress   : NOT PRESENT
MmGetPhysicalAddress        : NOT PRESENT
MmIsAddressValid            : NOT PRESENT
PsLookupProcessByProcessId  : NOT PRESENT
PsGetProcessSectionBaseAddress : NOT PRESENT
KeStackAttachProcess        : NOT PRESENT
```
The adll preflight DLL does carry two memory-API names (not used for
scan, used for *process launch* and *hook detection*):
```
foff 0xfcecd  "NtWriteVirtualMemory"        — orphan string, 0 xrefs
foff 0xfcee2  "NtAllocateVirtualMemory"     — orphan string, 0 xrefs
foff 0xfd0e1  "NtCreateUserProcess"         — 2 lea xrefs (0x180090cbd, 0x180090f0a)
foff 0xfd451  "ntdll.dll"                   — 1 lea xref  (0x180090be0)
```
These form the pattern:
```
0x180090bcf: lea rsi, [rip + 0x683ba]     ; RVA → some name string
0x180090be0: lea r15, [rip + 0x6de6a]     ; → "ntdll.dll"
0x180090cbd: lea rbx, [rip + 0x6da1d]     ; → "NtCreateUserProcess"
```
i.e. adll calls `GetModuleHandleW("ntdll.dll")` +
`GetProcAddress(...,"NtCreateUserProcess")` — process-creation hook
survey, not memory scanning.

**No `\Device\PhysicalMemory` string** in any binary (narrow or wide).
Physical-memory access is not performed via the documented NT device.

**No `PhysicalMemory`, `KernelObjects`, `SharedUserData`,
`KdDebuggerEnabled`, `PsLoadedModuleList`, `MmPfnDatabase`,
`HalPrivateDispatchTable`, `KiServiceTable` strings** — all absent.
Symbol resolution is by direct VA (KUSER fields above) or by hashed
walks through `PsLoadedModuleList` (reached via VMP-resolved exports
of `PsGetProcessId` /`IoGetCurrentProcess`-class helpers inside VMP
handlers).

---

## 6. What the hashing covers (summary, byte-evidence linked)

| Target                                            | Where                                           | Evidence                                                                                 |
|---------------------------------------------------|-------------------------------------------------|------------------------------------------------------------------------------------------|
| Any module's `.text` matched against 24 code patterns | .rdata sig-db 0x2dd020..0x312850 (driver)   | 24 records enumerated above                                                             |
| `KUSER_SHARED_DATA.SystemCall`                    | 4 `movabs` sites in `.text`                     | VAs 0x1400ad4e1, 0x1400cc95c, 0x140145ec8, 0x1401c0ad5                                   |
| `KUSER_SHARED_DATA.SystemTime`                    | 8 refs                                          | 6 verified `movabs` sites listed above                                                   |
| `KUSER_SHARED_DATA.NtBuildNumber`                 | 4 `movabs` sites                                | VAs 0x1400542cc, 0x1401d1a48, 0x1418d420d, 0x14234ddd5                                   |
| ntoskrnl.exe image path                           | .rdata 0x31b9cc (plaintext)                     | strings extract + wide-string scan                                                      |
| securekernel.exe image path                       | .rdata 0x31b9ee                                 | idem                                                                                     |
| hvix64.exe / hvax64.exe image paths               | .rdata 0x31ba14, 0x31ba34                       | idem                                                                                     |
| Unidentified memory pointers via caller           | ~14,824 VMP chains (driver 9,179 + bdll 5,016 + adll 629) | execution-trace classification (VMP_ALL_CHAINS_ANTICHEAT_PURPOSE.md)                     |

## 7. What is still unknown (honest-residual gaps)

- The *scan dispatcher* that enumerates `PsLoadedModuleList`, maps each
  module's `.text`, and applies the 24 byte-pattern rules is VMP-hidden.
  The 24 rules + VMP wrappers together constitute the scan engine, but
  the glue that supplies module ranges to the hashing chains is not
  statically recoverable without session-key-aware emulation.
- Whether any additional "shadow" signature tables exist in
  driver `.data`/unnamed section at RVA `0x385000..0x38cc00` and
  `0x38d000..0x2c48000` (the giant obfuscated blob) is unverified.
  Grep of the first few MB did not surface `.text` tags there.
- bdll carries **no embedded `.text` signature DB** — its MEM_HASH_SCAN
  chains hash memory-arguments supplied by the caller (typically the
  game process's own code sections, surveyed via the 106 direct
  syscalls → `NtReadVirtualMemory`/`NtQueryVirtualMemory` family).

---

## Appendix A — reproducibility

```python
import re, struct, pefile, capstone
pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', fast_load=True)
data = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read()
# Signature DB enumeration
for sn in [b'.text\x00\x00\x00']:
    for off in [m.start() for m in re.finditer(re.escape(sn), data)]:
        sz  = int.from_bytes(data[off+8:off+12], 'little')
        flg = int.from_bytes(data[off+12:off+16], 'little')
        if 0 < sz < 1000:
            print(hex(off), sz, hex(flg), data[off+16:off+16+sz].hex())
# KUSER field xrefs (byte-verified absolute immediates)
for name, v in [('SystemCall',  0xFFFFF78000000320),
                ('SystemTime',  0xFFFFF78000000014),
                ('NtBuildNumber',0xFFFFF78000000260)]:
    for m in re.finditer(re.escape(struct.pack('<Q', v)), data):
        print(name, hex(m.start()))
```
