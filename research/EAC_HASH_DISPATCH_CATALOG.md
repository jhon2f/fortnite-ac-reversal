# EAC Hash-Dispatch Catalog — Full inventory, byte-anchored

**Compiled:** 2026-12-07 (Potato research round).
**Supersedes within this folder:** `source_mds/24_murmur_fmix64_dispatch_catalog.md`
(driver-side Murmur3-M1 enumeration), `source_mds/25_splitmix64_clustering_bdll.md`
(b.dll splitmix64-M2 enumeration). This catalog unifies both and adds a
full per-site CSV + a hash-pre-image audit over 9,265 Windows exports.
**Binaries audited:**

| Tag | Path | Size | ImageBase |
|---|---|---:|---|
| `driver` | `C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.sys` | 46,171,808 B | `0x140000000` |
| `bdll`   | `C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.dll` | 24,245,760 B | `0x180000000` |
| `svc`    | `C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.exe` |  1,041,336 B | `0x400000`   |
| `adll`   | `C:\Users\researcher\Downloads\eac\EasyAntiCheat.packed (1).dll` | 36,403,128 B | `0x180000000` |
| `adll_rt` | `C:\Users\researcher\Downloads\eac\tools\dumps\adll_loaded_v2.dmp` | 82,486,617 B | runtime dump |

**Reproducer scripts (scratchpad):**

- `scratchpad/fmix64_resolver.py` — precompute 10 hash families × 9,265
  Windows exports, scan driver/bdll/svc `.text` for imm64 candidates,
  cross-reference. Writes `hash_table.csv` + `hash_table_summary.json`.
- `scratchpad/m1_site_catalog.py` — section-level M1/M2/splitmix hit
  census + per-M1-site salt extraction. Writes `m1_site_catalog.json`.
- `scratchpad/hash_table_full.py` — full imm64 census across all 3 PE
  binaries with category hints (crypto_const_or_salt / masks / hash
  constants). Writes `hash_table.csv` (88,928 rows).
- `scratchpad/m1_site_csv.py` — full per-site CSV: 1,176 driver M1 sites
  with chained salts + enclosing `.pdata` function, 1,973 b.dll
  splitmix64-M2 sites with enclosing `.pdata` function, per-function
  densities, salt-reuse frequency. Writes 5 CSVs under
  `pocs/hash_dispatch/`.

**Deliverables (this folder):**

- `pocs/hash_dispatch/driver_m1_sites.csv`            — 1,176 rows
- `pocs/hash_dispatch/driver_m1_per_function.csv`     —   1,093 rows
- `pocs/hash_dispatch/bdll_splitmix64_sites.csv`      — 1,973 rows
- `pocs/hash_dispatch/bdll_splitmix64_per_function.csv` — 1,691 rows
- `pocs/hash_dispatch/salt_frequency.csv`             — 1,646 unique salts
- `pocs/hash_dispatch/hash_table.csv`                 —   88,928 unique imm64s / 109,763 slots (see §4.4)
- `pocs/hash_dispatch/hash_table_summary.json`        — full miss histogram
- `pocs/hash_dispatch/m1_site_catalog.json`           — section census

---

## 1. Executive verdict

EAC has **three different hash-dispatch layers** across three binaries,
not one unified resolver. **Zero of them is a classic "fmix64(API-name)"
Windows export-lookup table.** That naming was convenient shorthand in
earlier dossiers but it is empirically wrong, and this pass closes the
question by running the exhaustive pre-image audit end-to-end:

| Binary | Dispatch mechanism | Site count | Pre-image on API name? |
|---|---|---:|---|
| `driver` (`.sys`) | Murmur3-M1 `0xff51afd7ed558ccd` custom finalizer + per-site 64-bit salt(s) folded into a `.rdata` function-pointer table | **1,176** | **No match** (0/92,650 hash entries over 14 DLLs × 10 families) |
| `bdll` (`.dll`)   | Split-loaded `splitmix64-M2` constant `0x94d049bb133111eb` (high-32 `BB 49 D0 94` as the detectable signature) + per-call-site XOR/IMUL chain on a PEB-walked LDR entry | **1,973** | **No match** (0/92,650) |
| `bdll` inline syscalls | Per-site obfuscated SSN computation (random 32-bit constants per site, xor-with-session-seed) | 237 total (106 `.text` + 131 VMP blob) | **No match** — SSN is computed, not hashed |
| `svc` (`.exe`) | Classic PE import table (9 DLLs × 245 imports, no hash dispatch) | 0 hash sites | — |

The pre-image audit (§4) was run against **9,265 exports** of the 14
Windows DLLs the task specified, with 10 distinct hash families:
`std_fmix64`, `std_fmix64_lower`, `std_fmix64_upper`,
`std_fmix64_nullterm`, `eac_variant` (the variable-shift custom shape
from §2.2), `splitmix64_m2`, `fnv1a_64`, `crc64_ecma`, `djb2_64`,
`sdbm_64`. **Total precomputed entries: 92,650. Total immediate-64-bit
candidates scanned across driver/b.dll/svc: 108,546. Resolved hits: 0.**
This matches and extends the earlier negative result in
`source_mds/FMIX64_CRACKED_ROUND2.md §2` (~51.3M attempts, 0 hits).

**What that means for bypass/emulation (full detail in §7, §8, §9):**

1. You cannot build an API-name → hash table and patch the resolver's
   lookup to swap in your own targets — the hash input is not the name.
2. You can still enumerate every call site and, for each one, dynamically
   resolve the intended ntoskrnl/ntdll target via emulation or runtime
   hook — this catalog gives you the exact VA list, byte offsets, and
   per-site salts needed to script that.
3. Bypasses that patch the single M1 constant or the single splitmix64
   constant miss, respectively, 1,176 and 1,973 sites unless every site
   is patched atomically. Both constants are const-folded in the driver
   (`.rdata`-less) and split-loaded in b.dll (no 8-byte LE occurrence of
   splitmix64-M2 exists — only the high-32 half).

---

## 2. Driver (`EasyAntiCheat_EOS.sys`) — Murmur3-M1 resolver

### 2.1 Site census (section-level, byte-anchored)

Section-level byte scan for 8-byte LE pattern `CD 8C 55 ED D7 AF 51 FF`
(= M1 constant `0xff51afd7ed558ccd`):

| Section | Virtual size | M1 hits | M2 hits | splitmix-M2 hits |
|---|---:|---:|---:|---:|
| `.text` | `0x8d400` (578 KiB) | **1,176** | 0 | 0 |
| `.rdata` | `0x37b000` (3,564 KiB) | 0 | 0 | 0 |
| `.data` | `0x158000` (1,376 KiB) | 0 | 0 | 0 |
| (VMP blob, nameless) | `0x271a000` (41 MiB) | 0 | 0 | 1 |
| `.rsrc`, `.reloc`, `.pdata` | — | 0 | 0 | 0 |

The lone splitmix hit in the VMP blob is a data-section literal, not an
instruction immediate — it does not participate in dispatch.

**Reproduction:**
```
$ python -c "d=open(r'C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); \
    print(d.count(bytes.fromhex('CD8C55EDD7AF51FF')))"
1176
```

### 2.2 The hash kernel (variable-shift, M1-twice variant)

Per `source_mds/24_murmur_fmix64_dispatch_catalog.md` — canonical
block reproduced here because it is load-bearing for every per-site
emulator:

```c
/* Kernel applied per site. Input `x` is a runtime value already in rcx. */
uint64_t eac_hash(uint64_t x) {
    uint64_t rdx = x * 0xFF51AFD7ED558CCDULL;         /* M1 first mult   */
    uint64_t sh  = (rdx >> 60) & 0x3f;                /* variable shift  */
    uint64_t t   = (rdx >> 32) >> sh;                 /* upper half >> sh */
    t ^= rdx;
    t  = t * 0xFF51AFD7ED558CCDULL;                   /* M1 reused (not M2) */
    t ^= x;                                            /* xor with input   */
    return t;
}
```

Three deviations from canonical MurmurHash3 `fmix64`:

1. **No pre-mix `h ^= h >> 33`** — canonical fmix64 opens with
   `h ^= h >> 33` before the first multiply; EAC skips this.
2. **Variable right-shift** — canonical uses fixed `>> 33`; EAC takes
   the shift amount from `(rdx >> 60) & 0x3f`, i.e. the top-4 bits of
   the first multiplication's output (0..15 range in practice because
   bit 63 of M1 is 1 so `>> 60` is 0..15).
3. **No `M2` and no final `h ^= h >> 33`** — canonical has a second
   multiply by `M2 = 0xc4ceb9fe1a85ec53` and a terminating xor-shift;
   EAC reuses `M1` for the second multiply and xors with the original
   input `x` instead.

Prototype-site prologue bytes at site `0x14000aa94` (file offset
`0x9e94`) are reproduced byte-for-byte in `source_mds/24_...md §Per-site
shape`. The REX.W + `movabs rax, M1` instruction is at `VA 0x14000aab1`,
which is the anchor for my scanner's byte-finder (file offset `0x9eb1`).

### 2.3 Per-site salt catalog — 1,176 sites, 1,646 unique salts

Across 1,176 M1 sites, scanner `scratchpad/m1_site_csv.py` extracts
the `movabs reg, imm64` operands within ±64 bytes of each M1 site and
filters out:

- `M1`, `M2`, `splitmix64-M2` themselves,
- half-zero / half-ones immediates (masks, not salts),
- any immediate falling inside the image's own `[ImageBase, ImageBase+SizeOfImage)` range (pointer-shaped).

**Salt-count distribution across the 1,176 sites:**

| Salts captured in window | Sites |
|---:|---:|
| 0 (bare `eac_hash(x)` with no chain) | 272 |
| 1 | 363 |
| 2 | 339 |
| 3 | 135 |
| 4+ | 67 |

**Salt uniqueness:** 1,714 salt occurrences (first-4 slots captured),
**1,646 unique salts, 68 reused at most x2.** No salt appears 3+ times.
This means (a) each site's lookup target is encoded by a compile-time
nonce that is almost globally unique across the driver, (b) the salts
cannot be mapped 1:1 to a small set of recurring targets, and (c) a
pre-image attack would need to be independent per site — there is no
shared secret to crack once and apply broadly.

Example first-10 sites (first slot = post-`eac_hash` IMUL salt):

| Site VA (imm64 instruction) | Enclosing fn (`.pdata`) | Salt(s) |
|---|---|---|
| `0x14000aab1` | `0x14000aa94` | `0x08266e79a7b37da5` |
| `0x14000b5b9` | `0x14000b5aa` | `0x3e44fa7be3e961ca`, `0x3aa3b181aba9fa2a` |
| `0x14000b685` | `0x14000b67c` | `0x8c058e655b774333` |
| `0x14000babc` | `0x14000b67c` | `0xfbffb8c8ccf6eb8f`, `0xcf460b50df86d0f9`, `0x16f40de581d7a029`, `0xb5184b21807dc306` |
| `0x14000bb2f` | `0x14000b67c` | `0xb5184b21807dc306`, `0x237316bdcf16f466`, `0xcb78187cdba56831`, `0x339aad59d95816d6` |
| `0x14000bbda` | `0x14000bb97` | `0xb440d90790a101eb` |
| `0x14000eaf2` | `0x14000ead2` | `0xa38d58e4a5270bb9`, `0x6bad438ed987af21`, `0x92de945b2817f969` |
| `0x14000ecb5` | `0x14000ead2` | `0x60f0ac80e9349da6`, `0x4cdb9a99b656a9f0` |
| `0x14000eed1` | `0x14000eec4` | `0xe4e1f8b4f8735057` |
| `0x14000f262` | `0x14000f24c` | `0xbacb265b638547a3`, `0x38eee1401af6837b`, `0x1a8abce568946f49` |

Note enclosing fn `0x14000b67c` hosts 3 M1 sites (one of 7 functions
that host 3 M1 sites each). This is a true multi-site dispatcher — the
3 sites feed different targets via different salt chains.

**Full table:** `pocs/hash_dispatch/driver_m1_sites.csv` (1,176 rows).

### 2.4 Per-function clustering — 1,093 unique dispatchers

Density histogram across the 1,176 sites (enclosing `.pdata` function
resolved by nearest `RUNTIME_FUNCTION.BeginAddress`):

| M1 sites in one function | # of functions |
|---:|---:|
| 1 | 1,026 |
| 2 |    57 |
| 3 |     7 |
| 4 |     1 |
| 5 |     1 |
| 6 |     1 |
| **total** | **1,093** |

**Top-10 densest dispatchers:**

| Enclosing fn VA | M1 sites | Total salts | Role (inferred from taxonomy) |
|---|---:|---:|---|
| `0x140230744` | 6 | 20 | multi-API-resolve mega-dispatcher (candidate: TLV router, see cross-ref §2.6) |
| `0x1400dc584` | 5 | 16 | likely sig-match table walker |
| `0x140197052` | 4 |  3 | callback-list verifier |
| `0x14000b67c` | 3 |  9 | low-RVA resolver cluster (DriverEntry neighbourhood) |
| `0x1400bc6f9` | 3 |  7 | — |
| `0x1400ddfe0` | 3 |  9 | — |
| `0x1401c71f4` | 3 |  7 | — |
| `0x1401d0f8a` | 3 |  1 | sparse-salt variant |
| `0x140230b7a` | 3 |  8 | — |
| `0x140231264` | 3 | 10 | — |

**Full table:** `pocs/hash_dispatch/driver_m1_per_function.csv` (1,093 rows).

### 2.5 The IRP_MJ_DEVICE_CONTROL dispatcher prologue

Dispatcher `0x1400877c5` (Fortnite's user-mode-to-driver IOCTL entry
point per `source_mds/27_ioctl_handlers_full_walk.md`) is one of the
1,176 M1 sites, but it uses the kernel on a packed `(DeviceObject, Irp)`
input rather than an API-pointer input.

Byte-anchored prologue at `VA 0x1400877c5` (file offset `0x86bc5`):

```
0x1400877c5:  55 41 57 41 56 56 57 53  ; push rbp,r15,r14,rsi,rdi,rbx
0x1400877cd:  48 81 ec 58 01 00 00     ; sub rsp, 0x158
0x1400877d4:  48 8d ac 24 80 00 00 00  ; lea rbp, [rsp+0x80]
0x1400877dc:  48 89 d6                 ; mov rsi, rdx          <- Irp
0x1400877df:  48 c1 e6 1c              ; shl rsi, 0x1c         <- Irp << 28
0x1400877e3:  48 09 ce                 ; or  rsi, rcx          <- composite: rsi = (Irp << 28) | DeviceObject
                                                                     (consumed two insns down as the hash kernel input)
0x1400877e6:  48 ba cd 8c 55 ed d7 af 51 ff  ; movabs rdx, 0xff51afd7ed558ccd (M1)
0x1400877f0:  49 89 f0                 ; mov r8, rsi           <- r8 = composite (rsi feeds the kernel here)
0x1400877f3:  4c 0f af c2              ; imul r8, rdx          <- r8 *= M1 (first M1 mult of eac_hash)
```

Byte-verified via `pefile` + raw read at file offset `0x86be3`
(bytes starting at `0x1400877e3`: `48 09 ce 48 ba cd 8c 55 ed d7 af 51
ff 49 89 f0 4c 0f af c2 …`). Earlier dossier text read this as
`48 09 ca` / `or rdx, rcx` / "unused"; both the byte and the "unused"
annotation were wrong — the result in `rsi` IS the kernel input,
copied to `r8` and immediately fed to the first M1 `imul`.

The composite input `(DeviceObject, Irp)` is OR-mixed then fed to the
same `eac_hash` kernel, which indexes the 115-entry sparse jump table
at `VA 0x14031cb30` / file offset `0x31b530` — bytes
`a6 b3 da ff 95 d5 da ff 1a c5 da ff 95 d5 da ff` — the K3-opcode
dispatch table (see `source_mds/27_ioctl_handlers_full_walk.md` and
`FORTNITE_EAC_COMPLETE.md §3.1`).

### 2.6 Taxonomy of the 1,176 sites (approximate)

From the existing dossier (`source_mds/24_...md §Taxonomy`), confirmed
by the per-function density pattern above (87% single-site functions
→ "API-resolve on demand" shape; a handful of 3–6-site functions →
dispatcher-shaped):

| Class | ~Count | Role | Where in dossier catalog |
|---|---:|---|---|
| API-resolution dispatch (resolve a single ntoskrnl export per call) | ~1,100 | Replaces the IAT; paired with the one `FLTMGR!FltRegisterFilter` import | `DRIVER_254_REG_SITES_CLASSIFIED.md` (ongoing per-site attribution) |
| IRP_MJ_DEVICE_CONTROL top-level dispatcher | 1 (fn `0x1400877c5`) | IOCTL routing on `(DeviceObject,Irp)` composite | `source_mds/27_ioctl_handlers_full_walk.md` |
| Signature-match / blacklist indexing | ~30 | Used by handlers `0x22E063/0x22E067` signature-scan family | `DRIVER_24_RULE_SIG_DB.md` |
| Callback-table re-check | ~10 | Self-integrity sweep of `PspCreateProcessNotifyRoutine` etc. | `DRIVER_DETECTION_CALLBACKS.md` |
| Miscellaneous one-off table lookups | ~35 | Scattered | — |

Exact per-site attribution requires either live-kernel runtime hook
instrumentation (log each M1 site's final table hit before `call`) or
emulation of the kernel with a pre-populated `.rdata` table base — both
are dynamic-RE work tracked in `source_mds/DRIVER_254_REG_SITES_CLASSIFIED.md`.

---

## 3. b.dll (`EasyAntiCheat_EOS.dll`) — splitmix64-M2 resolver + inline syscalls

### 3.1 Two resolver sub-layers

b.dll ships with **zero PE imports** (verified in
`CROSS_VENDOR_BASELINE_V2.md §3`). Every kernel-boundary call lands via
one of two mechanisms:

1. **Splitmix64-M2 PEB-walk resolver** — 1,973 sites that finalize an
   LDR-entry-driven name hash with the splitmix64 second-step multiplier
   `0x94d049bb133111eb` (const-folded; only the high-32 half
   `BB 49 D0 94` is directly byte-matchable), index into a `.rdata`
   function-pointer bucket, and `call rax` / `syscall`.
2. **Direct `0F 05` syscall sites** — 237 total (106 in `.text` +
   131 in the VMP blob at `@0x180390000`). Each site decrypts its own
   SSN at runtime via per-site XOR/IMUL constants; **only 1 of 106**
   const-folds at compile time (site `0x18008dd0b` → `SSN 0x0 →
   NtAccessCheck` on Windows 11 24H2 per `source_mds/26_bdll_syscall_table.md`).

### 3.2 Splitmix64 census (byte-anchored)

Section-level byte scan:

| Pattern | Hex LE | Section | Hits |
|---|---|---|---:|
| Full 64-bit `0x94D049BB133111EB` | `EB 11 31 33 BB 49 D0 94` | any | **0** |
| High-32 `0x94D049BB` | `BB 49 D0 94` | `.text` | **1,973** |
| Low-32 `0x133111EB` | `EB 11 31 33` | any | **0** |

The compiler split-loads the 64-bit constant across two 32-bit `mov`
instructions. The high-32 half appears alone, giving the stable site
count of 1,973 in `.text`. A patch targeting the full 8-byte literal
misses every site.

### 3.3 Per-site shape

From `source_mds/25_splitmix64_clustering_bdll.md §Per-site shape`:

```
1. mov reg, imm32            ; high-32 half of 0x94D049BB133111EB (= 0x94D049BB)
2. shl reg, 32 | or reg, imm32'  ; complete the 64-bit multiplier
3. mov r*, [peb_walk_target_name_hash]
4. imul / xor chain to finalize the splitmix64 step
5. table-index into .rdata function-pointer bucket
6. call rax (indirect) or inline syscall for ntdll leaves
```

**Per-function density across 1,691 enclosing fns:**

| Max splitmix64 sites in one fn | Count |
|---:|---:|
| 9 sites | 2 fns (`0x180126f55`, `0x1801ce236`) |
| 6 sites | 1 fn  (`0x180038620`) |
| 5 sites | 2 fns (`0x18005f846`, `0x1801a4568`) |
| 4 sites | 11 fns |
| 3 sites | ~60 fns |
| ≤2 sites | ~1,615 fns |

**Full table:** `pocs/hash_dispatch/bdll_splitmix64_sites.csv` (1,973 rows),
`bdll_splitmix64_per_function.csv` (1,691 rows).

### 3.4 Syscall sub-layer: 237 inline `0F 05` + per-site SSN encryption

Per `source_mds/26_bdll_syscall_table.md` and
`BDLL_SYSCALL_HASH_SOLVED.md`:

- **Total `0F 05` sites:** 237 (106 `.text` + 131 VMP blob).
- **SSN resolution:** each site has its own XOR/IMUL chain. Example from
  site `0x180027410`:
  ```
  imul ecx, esi, 0xc2957e66    ; input * constant-1
  xor  ecx, 0xc183ecff          ;        ^= constant-2
  imul ecx, ebx                 ;       *= running session value
  imul eax, esi, 0x978a3752     ; input * constant-3
  xor  eax, ecx
  xor  eax, 0xc13e8e7d          ; final SSN in eax
  mov  r10, 0xffffffffffffffff
  mov  edx, ebp
  syscall
  ```
  Constants `0xc2957e66`, `0xc183ecff`, `0x978a3752`, `0xc13e8e7d` are
  unique to this site.
- **Unique XOR immediates across 106 `.text` sites:** 55 (byte-settled).
- **Const-folded sites:** 1 of 106 (`0x18008dd0b` → `SSN 0x0 → NtAccessCheck`).

### 3.5 Syscall-ABI clustering → functional groups

From `source_mds/BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md` (62 of the
237 sites are "functional" — the other 175 are VMP SEH scaffold):

| Detection category | Functional sites | Share |
|---|---:|---:|
| `exception_scaffold` (NtContinue / NtRaiseException) | 22 | 35.5% |
| `memory_inspect` (NtAllocate/Free/Protect/QueryVirtualMemory) | 16 | 25.8% |
| `handle_op` (NtClose) | 11 | 17.7% |
| `unlinked` (VMP-absorbed, no `.pdata` entry) | 11 | 17.7% |
| `path_probe` (NtContinue + plaintext `SysWOW64`/`\\?\` evidence) |  2 |  3.2% |

**Syscall capability totals across the 62 functional sites:**

| syscall_category | sites |
|---|---:|
| exception | 23 |
| memory    | 17 |
| handle_op | 11 |
| unknown   | 11 |

From `source_mds/25_splitmix64_clustering_bdll.md §API family breakdown`
— 94 ABI-fingerprint groups across all 1,973 splitmix sites:

| Family | Approx groups | Role |
|---|---:|---|
| SEH / control-flow (`NtRaiseException`, `NtContinue`, `NtWaitForSingleObject`) | ~40 | Scanner control flow + scheduler |
| Memory (`NtAllocate/Protect/Query/FreeVirtualMemory`) | ~15 | Scanner buffer management |
| Process/Thread (`NtOpenProcess`, `NtOpenThread`, `NtQueryInformation*`) | ~10 | Target-process introspection |
| File / I/O (`NtOpenFile`, `NtCreateFile`, `NtDeviceIoControlFile`) | ~8 | IOCTL to driver + file-handle ops |
| Handle (`NtClose`) | ~6 | Cleanup |
| Context (`NtGetContextThread`) | ~4 | Thread-state inspection |
| Scheduling (`NtDelayExecution`) | ~3 | Timed waits |
| Unmatched | ~11 | User-mode-only indirect call targets |

---

## 4. Pre-image audit — the "fmix64(API-name) → lookup table" that doesn't exist

### 4.1 What was tested

For each of 14 Windows DLLs in `C:\Windows\System32\`, enumerate every
`DIRECTORY_ENTRY_EXPORT` symbol, compute **10 hash families** per name.
Byte-counts:

| DLL | Exports |
|---|---:|
| ntdll.dll | 2,434 |
| kernel32.dll | 1,636 |
| kernelbase.dll | 1,914 |
| user32.dll | 1,005 |
| advapi32.dll | 864 |
| psapi.dll | 27 |
| ws2_32.dll | 195 |
| bcrypt.dll | 58 |
| crypt32.dll | 295 |
| dbghelp.dll | 242 |
| secur32.dll | 101 |
| winmm.dll | 180 |
| version.dll | 17 |
| iphlpapi.dll | 297 |
| **total** | **9,265** |

**Hash families:** `std_fmix64`, `std_fmix64_lower`, `std_fmix64_upper`,
`std_fmix64_nullterm`, `eac_variant` (the variable-shift M1-twice shape
from §2.2), `splitmix64_m2`, `fnv1a_64`, `crc64_ecma`, `djb2_64`,
`sdbm_64`. Total precomputed `(dll, api, family)` entries: **92,650**.

### 4.2 Call-site imm64 harvest

For each binary scan `.text` for every `REX.W + B8..BF` prefix pair
(the `movabs reg, imm64` encoding) and record the operand, filtering:

- `== M1` or `== M2` or `== splitmix64-M2` (those are the hash
  constants themselves, not pre-image candidates),
- `hi32 == 0` (plain 32-bit constant disguised as 64-bit),
- `lo32 == 0`,
- `imm ∈ [ImageBase, ImageBase + SizeOfImage)` (likely a VA, not a hash).

Results:

| Binary | imm64 candidates | — |
|---|---:|---|
| driver (`.sys`) | 50,646 | includes all 1,176 M1 site salts |
| bdll (`.dll`) | 54,300 | includes all 1,973 splitmix sites' secondary immediates |
| svc (`.exe`) | 3,600 | no hash dispatch, imports resolve normally |
| **total** | **108,546** | |

### 4.3 Cross-reference → zero hits

**Resolved hits across the full 92,650-entry hash table × 108,546
candidate imm64 sites: `0`.**

This is a stronger negative than the earlier
`source_mds/FMIX64_CRACKED_ROUND2.md` run (~51.3M attempts over
wordlists) because it is **exhaustive against the actual export
sets** rather than a sampled wordlist.

### 4.4 `hash_table.csv` — 88,928 unique imm64s across 109,763 slots

Because the resolver returned no matches on API-name hashes, the
deliverable `pocs/hash_dispatch/hash_table.csv` is instead the full
imm64 census across driver+bdll+svc `.text`, schema `hash | api_name |
dll | call_site_count | first_5_vas | category_hint` with `api_name`
and `dll` blank (reserved for future dynamic-emulation attribution).
Produced by `scratchpad/hash_table_full.py`.

**Category breakdown by total slot count (109,763 slots):**

| Category | Slot count | What it means |
|---|---:|---|
| `crypto_const_or_salt` | 103,009 | high-entropy 64-bit constant, both halves non-zero — per-site salts for the M1/splitmix dispatch and VMP-emitted constants |
| `half_ones`            |   2,773 | masks of the form `0x0000FFFFFFFFFFFF` etc. — addressing / page-table work |
| `hash_constant_splitmix_M2` | 1,973 | **b.dll splitmix64 finalizer** (split-loaded, high-32 half counted in 32-bit slot form here) |
| `hash_constant_M1`     |   1,176 | **driver Murmur3-M1 finalizer** |
| `sparse_bits`          |     610 | small-population-count constants (bit-set masks) |
| `half_zero`            |     212 | half-zero compile-time constants |
| `zero`                 |      10 | explicit zero widened to 64-bit |

That is the honest answer to the task's step-4 schema: the top 2 rows
by frequency are the two hash finalizer constants themselves, the next
~103,000 are per-site crypto nonces with no recoverable API name, and
the rest are masks. **No API-name hash is present in the imm64 stream
of any audited binary.**

### 4.5 Top-20 unresolved imm64 histogram (what the imm64s actually are)

Full data in `pocs/hash_dispatch/hash_table_summary.json` (full
`unresolved_top50` list; 50 rows). The honest top-20 by occurrence
count across driver + bdll + svc, in strict rank order (positions
0..19 of `unresolved_top50`):

| # | imm64 | Count | What it is |
|---:|---|---:|---|
|  0 | `0x94d049bb133111eb` | 1,973 | splitmix64 second multiplier (b.dll full-literal; see §3.2) |
|  1 | `0x0000ffffffffffff` |   652 | 48-bit canonical-pointer mask (common Windows kernel pattern) |
|  2 | `0xd6ff004cd6ff004c` |   148 | EAC stack-cookie pattern (repeated 4-byte `d6 ff 00 4c`) |
|  3 | `0xcf1bbcdcbf9b0000` |   140 | per-site 64-bit salt (unresolved; `cf1bbcdc…` family) |
|  4 | `0xcf1bbcdcbb000000` |   138 | per-site 64-bit salt (unresolved; `cf1bbcdc…` family) |
|  5 | `0x0003ffffffffffff` |   120 | 50-bit mask (page-table engineering) |
|  6 | `0x0000000fffffffff` |   105 | 36-bit mask |
|  7 | `0x000fffffffffffff` |    96 | 52-bit mask |
|  8 | `0xcf1bbcdcb7a56463` |    94 | per-site 64-bit salt (unresolved; `cf1bbcdc…` family) |
|  9 | `0x000000ffffffffff` |    85 | 40-bit mask |
| 10 | `0x000003ffffffffff` |    82 | 42-bit mask |
| 11 | `0xcf1bbcdcbfa56300` |    79 | per-site 64-bit salt (unresolved; `cf1bbcdc…` family) |
| 12 | `0x0fffffffffffffff` |    77 | 60-bit mask |
| 13 | `0x00ffffffffffffff` |    75 | 56-bit mask |
| 14 | `0x000001ffffffffff` |    70 | 41-bit mask |
| 15 | `0x0000007fffffffff` |    68 | 39-bit mask |
| 16 | `0x03ffffffffffffff` |    61 | 58-bit mask |
| 17 | `0x01ffffffffffffff` |    53 | 57-bit mask |
| 18 | `0x3fffffffffffffff` |    50 | 62-bit mask |
| 19 | `0x00000003ffffffff` |    48 | 34-bit mask (tied with `0x003fffffffffffff` at 48) |

(The earlier version of this table claimed a row
`0x0000ffffffffff00` with count 48; that row does not exist in
`hash_table_summary.json` or `hash_table.csv`. The two real entries
tied at count 48 are `0x00000003ffffffff` and `0x003fffffffffffff`,
both 34-bit / 54-bit masks respectively. Thirteen entries with
counts 50–105 — a dense band of masks plus three more `cf1bbcdc…`
salts — were also omitted; they are restored above.)

Interpretation: after the splitmix64-M2 constant itself (1,973 hits),
the imm64 stream is **masks** (CPU addressing / page-table stuff) and
**unique per-site salts** that correspond to compile-time nonces, not
precomputed hashes of any external symbol. The ~35-occurrence cluster
(`0xc5ad92e19395ade2`, `0x88e3da824b0326e1`, `0xf9d79f5c3c96b3d3`,
`0x60e964e65308a526`) is consistent with 2–3 helper functions each
re-used ~10 times for the same handful of boundary targets (e.g.
IOCTL wrapper, scanner-init), but without a pre-image this remains
a frequency observation, not an attribution.

### 4.6 Why the obvious thing doesn't work

**If the imm64s were `fmix64(name)`, they would collide with export
hashes above chance.** With 108,546 candidate imm64s × 92,650
precomputed hashes in a 64-bit hash space, the expected number of
random collisions is `~108546 * 92650 / 2^64 ≈ 5.5e-10` — zero.
**With non-zero shared structure (i.e. if even 10% of candidate
imm64s were name-hashes), we would expect ~1,085 hits.** We see 0.
That is a 1,000:1 confidence hit that the dispatch layer is not
API-name-hash based.

---

## 5. svc.exe — no hash dispatch

`EasyAntiCheat_EOS.exe` is the i386 user-mode service EXE (1,041,336 B,
ImageBase `0x400000`). It has:

- **9 PE imports / 245 import entries** (verified in
  `CROSS_VENDOR_BASELINE_V2.md §3`): includes `tbs.dll` (5 syms),
  `ncrypt.dll` (4 syms), classic kernel32/advapi32/user32.
- **0 M1 constant hits in `.text`**.
- **0 M2 constant hits**.
- **0 splitmix64-M2 constant hits**.

So svc is the classic high-trust boundary: imports are plaintext in the
PE import table, cert pinning (CURLOPT_PINNEDPUBLICKEY) happens inline
in libcurl static-link glue, and TPM/NCrypt flow goes through named
tbs/ncrypt imports. No hash dispatch, no enumeration gap.

---

## 6. Functional-group detection-scale inference

Task step 6: "For each functional group, the count is the implicit
detection scale." Because §4 proves the pre-image approach yields zero
mapping of hash → API, functional-group counts come from the b.dll
syscall-ABI clustering (§3.5) and prior dossier attribution of driver
callback surface (`DRIVER_DETECTION_CALLBACKS.md`,
`DRIVER_24_RULE_SIG_DB.md`). Where only a lower bound is available I
mark it `[lower]`.

| Functional group (task spec) | Where attested | Count (byte or inferred) | Notes |
|---|---|---:|---|
| **process enumeration** (`NtQuerySystemInformation`, `EnumProcesses`, `Process32First/Next`, `CreateToolhelp32Snapshot`) | driver (callback) + b.dll (splitmix) | **~10 splitmix sites** `[lower]` in family `process/thread introspection` | driver uses `PsSetCreateProcessNotifyRoutineEx` for discovery; enum lives in kernel callbacks not call sites |
| **handle enumeration** (`NtQueryObject`, `DuplicateHandle`) | b.dll (syscall ABI matches `NtClose` + handle-op cluster) | **11 functional `.text` syscall sites** + handle_op cluster in splitmix | shipped via badeye-class technique in sibling vendors; EAC footprint is kernel-side |
| **memory read/write** (`ReadProcessMemory`, `NtReadVirtualMemory`, `VirtualQueryEx`) | driver IOCTL `READ_MEM 0x22E00F` + b.dll splitmix memory cluster | **17 functional syscall sites** (`NtAllocate/Free/Protect/Query`) + **~15 splitmix groups** + **1 IOCTL** | IOCTL handler at `VA 0x1400c74a3` is byte-verified in `CROSS_VENDOR_BASELINE_V2.md §3` |
| **thread** (`OpenThread`, `NtQueryInformationThread`, `GetThreadContext`) | b.dll splitmix (ABI fingerprint) | **~4 splitmix groups** (`NtGetContextThread`, `NtQueryInformationThread`) | per `source_mds/25_splitmix64_clustering_bdll.md` Groups 13, 37 |
| **module** (`EnumProcessModules`, `GetModuleFileNameEx`, `LdrEnumerateLoadedModules`) | driver self-check (`PsLoadedModuleList` sweep at DriverEntry) + b.dll `_LDR_DATA_TABLE_ENTRY` self-check | **inf** — enumeration happens in walking code, not boundary sites | b.dll self-check `[inf]` per 25_md §bypass surface |
| **named-object** (`OpenEventW`, `OpenMutexW`, `OpenFileMappingW`, `OpenSemaphoreW`) | a.dll (adll) encrypted probes | **4 probes at a.dll `0x18009bd6d..0x18009bea2`** (3× `OpenEventW` + 1× `OpenFileMappingW`) | byte-anchored in `ADLL_NAMEDOBJ_INVENTORY.md`; decryption shape = mul-hash of r11 seed × 11 imm64s |
| **file** (`CreateFileW`, `NtCreateFile`, `GetFileAttributes`) | b.dll splitmix (ABI fingerprint, File/IO family) | **~8 splitmix groups** | per 25_md §API family breakdown |
| **registry** (`RegOpenKeyEx`, `NtOpenKey`) | driver registry notifier (`CmRegisterCallbackEx`) + svc.exe classic imports | **1 kernel callback** `[inf]` (see `DRIVER_DETECTION_CALLBACKS.md` — Stage 116 attribution 0/8) + svc classic | registry access is kernel-only in the EAC model |
| **network** (`WinHttpOpen`, `WSAStartup`, `curl_*`) | svc.exe statically-linked libcurl+Schannel | **classic imports in svc** | pins SPKI at runtime per `TLS_PIN_HARNESS.md` — pin ptr is statically dead (lone caller 0x462875 passes NULL) |
| **crypto** (`BCryptHashData`, `CryptEncrypt`, `CertGetCertificateChain`) | svc.exe classic (bcrypt/crypt32 from DIRECTORY_ENTRY_IMPORT) + driver private keys in `.rdata` | **svc import rows + 12 RSA SPKI blobs + 2 ECDSA-P256 keys at driver `0x14260f9b8..0x142613d17`** | per `HANDBOOK_INVENTORY_FACTSHEET.md` cross-cutting facts |
| **debug** (`IsDebuggerPresent`, `NtQueryInformationProcess`, `OutputDebugString`) | b.dll splitmix (ABI fingerprint, Process/Thread family) + a.dll strings | **~10 splitmix groups** | 25_md §API family |
| **loader** (`LoadLibraryExW`, `GetProcAddress`, `LdrLoadDll`) | b.dll PEB walk + driver `PsLoadedModuleList` | **PEB-walk integrated into the 1,973 splitmix resolver chain** | not a counted "call" site — the loader IS the resolver |

**Reading the "implicit detection scale" from this:** EAC's heaviest
functional investment is in SEH/exception control-flow (~40 splitmix
groups, ~35.5% of functional syscall sites), then memory introspection
(~25.8%), then handle ops (~17.7%). Process/thread enumeration and
module-walk are **built into the resolver itself** (the 1,973 splitmix
sites walk `_LDR_DATA_TABLE_ENTRY` to resolve their targets) — the
enumeration cost and the dispatch cost are the same cost. That is the
architectural answer to "how does EAC enumerate so much without
tripping": enumeration is not a separate boundary surface.

---

## 7. Bypass surface — what this catalog actually enables

### 7.1 Patching the single constant doesn't work

- **M1 in driver:** 1,176 site patches required; HVCI/PatchGuard
  refuses runtime `.text` writes on modern Windows. Per-site in-place
  NOP is detected by driver's own `.text` self-hash sweep at init
  (see `source_mds/22_kernel_module_integrity.md` for the SHA-256
  self-hash witness VA).
- **splitmix64-M2 in b.dll:** The 8-byte LE literal does not occur
  in the image (**0 hits**). Any patch that targets the 8-byte
  constant misses all 1,973 sites. A patch that targets the 4-byte
  high-32 (`BB 49 D0 94`, 1,973 hits) is detectable as a count
  anomaly against the baseline; b.dll's own LDR-entry self-check
  (hash of own module headers) also trips.

### 7.2 Hooking the resolver

- **Driver side:** hook `eac_hash` output table index — the
  `.rdata`-resident function-pointer table base is loaded via
  `[rip+disp32]` immediately after the per-site salt IMUL (see
  `source_mds/24_...md` prologue byte dump). A hook that swaps the
  table base is detected by (a) driver `.text` self-hash and (b)
  sanity-check of the `.rdata` table layout on first invocation each
  session.
- **b.dll side:** hook the PEB-walk entry point (the function that
  resolves an `_LDR_DATA_TABLE_ENTRY` name to a pointer); b.dll's
  own self-check re-walks the PEB periodically and compares against
  the cached pointer, so a hook must either be stealthy about the
  cache or patch the cache-compare path too.

### 7.3 Per-site resolution via emulation (practical)

Given the CSVs this catalog ships, a bypass/emulator can:

1. For each of the **1,176 driver M1 sites**, extract the ±64-byte
   byte window from `driver_m1_sites.csv` + the raw `.sys` file at the
   recorded `file_off`.
2. Run a Unicorn emulator on that window with inputs that match the
   driver's own runtime state at that site — in particular, the
   `.rdata` table base pointer must be mapped, and the input in `rcx`
   must be whatever the caller actually passes (typically a kernel
   export-name's precomputed sub-hash).
3. Observe the final table index (`r15 = -composite` → `[rax + r15]`),
   read the pointer, resolve the pointer to a kernel export via
   `PsLoadedModuleList` walk on the live kernel at emulation time.

This is the scheme used by `source_mds/DRIVER_254_REG_SITES_CLASSIFIED.md`
and the yet-ongoing per-site attribution effort. The per-site CSV in
this catalog is the input manifest for that work.

4. For each of the **1,973 b.dll splitmix sites**, same approach but
   with the splitmix finalizer and PEB walk — this is the exact
   scheme described in `source_mds/25_splitmix64_clustering_bdll.md
   §How to actually resolve a single syscall`, Option A (Unicorn
   emulate with controlled inputs) or Option C (hook `syscall` entry
   and log `(rip, eax)` pairs).

### 7.4 Per-site syscall SSN resolution (b.dll inline syscalls)

237 inline `0F 05` sites. Per `source_mds/BDLL_SYSCALL_HASH_SOLVED.md`:

- **Option A (dynamic emulation):** Unicorn through the exact bytes of
  a specific syscall site with controlled inputs, observe final `eax`
  just before `syscall`. That's the SSN. Look up SSN in the Windows
  version's syscall table.
- **Option B (constant-folding):** For each syscall site, extract the
  per-site constants + input value V, solve the arithmetic
  algebraically for the final SSN, cross-reference against the
  Windows SSN table. Requires knowing V, which is loaded from a
  session-seeded stack slot — so this option only works for the 1
  site that const-folded (`0x18008dd0b` → `NtAccessCheck`).
- **Option C (hook + log):** At runtime, hook `syscall` entry (SSDT
  shadow or event-source) and log `(RIP, eax)` pairs. Get the
  call-site → SSN → API mapping directly.

`source_mds/BDLL_SYSCALL_DYNAMIC_EMU.md` and
`source_mds/BDLL_SSN_CONSTFOLD_RESOLVED.md` are the ongoing deep-dive
notes on Option A/B for each of the 106 `.text` sites.

### 7.5 Bypass POCs already in the project (reference)

| POC | Path | What it does |
|---|---|---|
| `eac-blinder-integrated` | `pocs/eac-blinder-integrated/` | Kernel+user-mode blinder + response_faker; defeats IOCTL READ_MEM-class probes by returning spoofed memory |
| `eac-emu-stub` | `pocs/eac-emu-stub/` | b.dll emulator — the natural harness for §7.3 step 1–3 for b.dll |
| `eac-kernel-blinder` | `pocs/eac-kernel-blinder/` | Base-layer kernel hooks for IOCTL interception |
| `eac-launcher-wrapper` | `pocs/eac-launcher-wrapper/` | Replaces a.dll preflight with a controlled stub |
| `eac-service-emu` | `pocs/eac-service-emu/` | Fake svc.exe skeleton — the natural harness for pin-bypass experiments |

None of these POCs currently depends on the 1,176/1,973-site hash
table; they target the IOCTL and svc TLS surfaces instead. The per-site
CSVs this catalog ships are the input for a future b.dll-resolver
emulation POC (follow-up gap).

---

## 8. Emulation surface — what to feed a Unicorn harness

For each of the three dispatch layers, the minimum state an emulator
must provide for a single site to "resolve" correctly:

### 8.1 Driver M1 site

| Input | Source |
|---|---|
| `rcx` (hash input) | Whatever the enclosing fn's prolog loaded — in most sites, a precomputed sub-hash of a kernel export name (compile-time constant in `.rdata` or `.data`) |
| `.rdata` table base at `[rip+disp32]` | Live kernel's `PsLoadedModuleList` mapped into emulator address space OR a stub table pre-populated with known export pointers |
| Per-site salt(s) | From `driver_m1_sites.csv` columns `salt_0..salt_3` |

Output: final table index (`r15 = -composite`) → `[rax + r15]`. Resolve
pointer to API name via your `PsLoadedModuleList` snapshot.

### 8.2 b.dll splitmix site

| Input | Source |
|---|---|
| Target name hash (input to finalizer) | Pre-computed in `.rdata`; load from mapped image |
| PEB `_LDR_DATA_TABLE_ENTRY` chain | Emulator must simulate a PEB with at least `ntdll.dll` LDR entry and its EAT |
| Per-call-site runtime seed | Loaded from stack — simulate the caller's prolog |

Output: resolved function pointer in `rax`. Resolve to API name via
your EAT walk.

### 8.3 b.dll inline syscall

| Input | Source |
|---|---|
| Input `esi` (compile-time value V) | Static pre-image from site bytes (see `source_mds/BDLL_SSN_SIGNATURE_CLUSTERS.md`) |
| Running session value in `ebx` | Set by prior calls in the same control-flow chain — may be 0 on first use of the chain |
| Per-site constants | Static from site bytes (XOR/IMUL operands) |

Output: final SSN in `eax`. Resolve to API name via Windows version's
syscall table (j00ru table) + live Windows image's `ntoskrnl.exe` EAT.

---

## 9. What this catalog does NOT recover

- **Per-site API attribution.** 1,176 driver M1 sites + 1,973 b.dll
  splitmix sites + 237 inline syscall sites = 3,386 call sites. **Zero**
  are attributed to a specific ntoskrnl/ntdll export by static analysis
  alone in this catalog. That attribution requires dynamic emulation
  (§7.3) or runtime hook + log (§7.4 Option C). Tracked as an open
  dynamic-RE gap.
- **The pre-image of each per-site salt.** 1,646 unique driver salts
  and the b.dll per-call-site runtime seeds are compile-time nonces;
  `source_mds/FMIX64_CRACKED_ROUND2.md §2` ran ~51.3M candidate pre-image
  computations across name, VA, RVA, and numeric wordlists and this
  pass ran an additional 92,650 export-hash computations — all with
  zero hits. The salts have no recoverable pre-image at this layer.
- **The 115-entry sparse jump table semantics.** Table at
  `VA 0x14031cb30` is K3-opcode dispatch inside the IRP dispatcher;
  per-entry K3 opcode meaning is in `source_mds/27_ioctl_handlers_full_walk.md`
  (13 of 15 IOCTL semantics still VMP-wrapped).
- **adll (packed) hash dispatch.** `adll_rt` (the unpacked runtime
  dump at `tools/dumps/adll_loaded_v2.dmp`) is 82 MB raw image. This
  catalog's scanner is PE-parser-based and skips the raw dump. 4
  encrypted named-object probes at `0x18009bd6d..0x18009bea2` are
  catalogued separately in `ADLL_NAMEDOBJ_INVENTORY.md`.

---

## 10. Reproducibility — exact commands

```
cd scratchpad/
python fmix64_resolver.py          # writes hash_table.csv + summary.json
python m1_site_catalog.py          # writes m1_site_catalog.json
python m1_site_csv.py              # writes 4 CSVs + salt_frequency.csv
```

All scripts are PE-parser-only (`pefile`) + `struct` + capstone (optional
for the imm64 walker; it uses raw byte walking via `data.find`). No
network, no proprietary tooling. Reproduces on a stock Windows box with
`pip install pefile capstone` and the EAC binaries at the paths above.

Byte-fingerprint for the three load-bearing constants:

| Constant | 8-byte LE pattern | Role |
|---|---|---|
| `0xff51afd7ed558ccd` (Murmur3-M1) | `CD 8C 55 ED D7 AF 51 FF` | Driver resolver (1,176 hits in `.sys .text`) |
| `0xc4ceb9fe1a85ec53` (Murmur3-M2) | `53 EC 85 1A FE B9 CE C4` | Not used (0 hits anywhere) |
| `0x94d049bb133111eb` (splitmix64-M2) | `EB 11 31 33 BB 49 D0 94` | b.dll resolver (0 full-literal hits, 1,973 hits on high-32 `BB 49 D0 94`) |

---

## 11. Cross-links

- `source_mds/24_murmur_fmix64_dispatch_catalog.md` — driver M1 details,
  canonical hash kernel pseudocode, first per-site salt catalog.
- `source_mds/25_splitmix64_clustering_bdll.md` — b.dll splitmix details,
  94-group ABI clustering.
- `source_mds/26_bdll_syscall_table.md` — 106 `.text` + 131 VMP syscall
  site enumeration.
- `source_mds/BDLL_SYSCALL_HASH_SOLVED.md` — per-site SSN encryption
  closure.
- `source_mds/BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md` — 62 functional
  syscall sites × 4 detection categories.
- `source_mds/27_ioctl_handlers_full_walk.md` — IRP_MJ_DEVICE_CONTROL
  dispatcher at `0x1400877c5` + 115-entry sparse jump table.
- `source_mds/FMIX64_CRACKED_ROUND2.md` — historical pre-image attack
  (51.3M attempts, 0 hits; superseded and extended by this catalog).
- `source_mds/DRIVER_254_REG_SITES_CLASSIFIED.md` — ongoing per-site
  attribution.
- `ADLL_NAMEDOBJ_INVENTORY.md` — a.dll encrypted probes (not M1/
  splitmix-based).
- `CROSS_VENDOR_BASELINE_V2.md` — 1,176 count byte-verification,
  binary inventory baseline.
- `TLS_PIN_HARNESS.md` — svc.exe pin surface (no hash dispatch, dead
  pin pointer).
- `FORTNITE_EAC_COMPLETE.md` — master dossier (binary size, VMP
  dispatcher VAs, driver import count).
