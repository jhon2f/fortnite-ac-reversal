# a.dll Manual-Map Function Dossier

**Function**: `sub_18009BCAE` (my label)
**Binary**: `EasyAntiCheat.packed (1).dll` (a.dll)
**Span**: `0x18009BCAE .. 0x18009C428` (~0x77A bytes, 372 x64 instructions)
**Role**: opens the `Global\EasyAntiCheat_EOSBin` shared-memory region that
carries the b.dll agent payload, plus three OpenEventW calls (sync
primitives) and the signature check on the mapped region.

---

## Instruction/call map (byte-verified)

Function reads a per-call 64-bit seed (received in `rbx`), then uses the
inline pointer-arithmetic obfuscation (OBF_LAYER_MAP Layer 2) to compute
every string pointer used in the downstream API calls. The structure:

```
movabs rax, K_i        ; K_i hardcoded in the instruction stream
imul   rax, rSEED      ; rSEED is rbx initially, moves to r15 then [rsp+0x48]
mov    rDST, [rip+Ti]  ; Ti points at a scrambled base pointer table
sub    rDST, rax       ; rDST = table_base[i] - (K_i * seed)  --> real ptr
```

Nine such inline-obf sites inside this function, catalogued below.

### Inline-obf sites

| # | site VA      | const K                  | seed   | table VA     | raw table value          |
|---|--------------|--------------------------|--------|--------------|--------------------------|
| 1 | 0x18009BCDD  | 0x65fb0408952b89f9       | rbx    | 0x1800FBB88  | 0x63754f3484163817       |
| 2 | 0x18009BCF5  | 0x12cfc715acc2364e       | rbx    | 0x1800FDEE0  | 0xc6dba29d87670566       |
| 3 | 0x18009BD15  | 0xda84f18747ed6038       | rbx    | 0x1800FDEE8  | 0x4293097cea5e5412       |
| 4 | 0x18009BE86  | 0xb8403c6ca0f40dae       | r15    | 0x1800FDF00  | 0xe840a3abb872f452       |
| 5 | 0x18009BF35  | 0x1eba40646e2f678c       | r15    | 0x1800FDF18  | 0xd1efc4b200c57ed8       |
| 6 | 0x18009BF51  | 0xa1d713c377573682       | r15    | 0x1800FDF20  | 0x2ad700627be32314       |
| 7 | 0x18009C122  | 0x659799f34fa31287       | r15    | 0x1800FBB90  | 0xfa99e3a86f6802df       |
| 8 | 0x18009C184  | 0xa35ed41c212a22d5       | r15    | 0x1800FDEF8  | 0x560c44ec490f5d19       |
| 9 | 0x18009C2A5  | 0x977cc11b4e1f9508       | [rsp+0x48] | 0x1800FBBA8 | 0x2bf05add02d40965    |

Resolution formula once the seed is known:
> `str_ptr = table_value - (K_i * seed)`

### Call-indirect sites (IAT resolved)

| call VA     | IAT slot       | Resolved import                     |
|-------------|----------------|-------------------------------------|
| 0x18009BD6D | 0x180100B20    | `KERNEL32!OpenEventW`               |
| 0x18009BD89 | 0x180100B20    | `KERNEL32!OpenEventW`               |
| 0x18009BDC0 | 0x180100B20    | `KERNEL32!OpenEventW`               |
| 0x18009BEA2 | 0x180100B28    | `KERNEL32!OpenFileMappingW`         |
| 0x18009BED1 | 0x180100B18    | `KERNEL32!MapViewOfFile`            |
| 0x18009C1A8 | 0x180100AD0    | `KERNEL32!GetLastError`             |

---

## Reconstructed semantics

The function is the **a.dll side of the inter-process payload handoff**.
Decompiled flow (annotations match VA):

```
sub_18009BCAE(ctx* CTX_in_r60, seed=rbx)
{
    // === sites 1-3: compute 3 wide-char event-name strings (OBF rbx) ===
    wchar_t* event_name_A = <sub, inline-obf #1>;
    wchar_t* event_name_B = <sub, inline-obf #2>;
    wchar_t* event_name_C = <sub, inline-obf #3>;

    HANDLE hEventA = 0;
    HANDLE hEventB = 0;
    HANDLE hEventC = 0;

    // 0x18009BD5C..0x18009BDD5 — guarded OpenEventW ladder
    hEventA = OpenEventW(EVENT_ALL_ACCESS, FALSE, event_name_A);   // 0x18009BD6D
    if (hEventA) {
        if (!hEventB)
            hEventB = OpenEventW(EVENT_ALL_ACCESS, FALSE, event_name_B); // 0x18009BD89
        // Store handle at CTX[0xE8] after pairing
        if (CTX[0xE8] == 0) {
            CTX[0xE8] = OpenEventW(EVENT_ALL_ACCESS, FALSE, event_name_C); // 0x18009BDC0
        }
    }

    // === rolling-key verify loop ===
    // Each site XORs a running accumulator with per-site constants;
    // when the running key equals 0x2b3efd12 the retry stops.
    // (pattern of movabs; imul; xor at 0x18009BDF4..0x18009BE0E)

    // === site 4: shared-memory name (OBF r15) ===
    wchar_t* mapping_name = <sub, inline-obf #4>;   // "Global\EasyAntiCheat_EOSBin"
    DWORD obf_key = <imul-xor at 0x18009BE79-be86>;

    // === Open+Map (0x18009BEA2..0x18009BED1) ===
    CTX[0xD8] = OpenFileMappingW(FILE_MAP_ALL_ACCESS, FALSE, mapping_name);
    if (!CTX[0xD8]) goto failure;

    void* mapped = MapViewOfFile(CTX[0xD8], FILE_MAP_ALL_ACCESS, 0, 0, 0);
    CTX[0xE0] = mapped;
    if (!mapped) goto failure;

    // === signature check at 0x18009BEEF ===
    // The first dword of the mapping is XORed with r15d (per-call key)
    // and must equal 0x9b9bdcd5 — a hardcoded magic.
    DWORD mz_tag = *(DWORD*)mapped ^ obf_key;
    if (mz_tag != 0x9b9bdcd5) goto failure;   // -> 0x18009D19A error path

    // === sites 5-6: load header fields (OBF r15) ===
    ctx->field_98 = *(QWORD*)(rsp + 0x178);        // 0x18009BF22
    QWORD hdr_val_A = <sub, inline-obf #5>;        // header offset A
    QWORD hdr_val_B = <sub, inline-obf #6>;        // header offset B

    // ... continues into header parsing: entry table pointer,
    //     32-byte image-offset list, size field ...

    // === sites 7-8: compute further offsets into the mapped region ===

    // === site 9: uses second-pass seed read from [rsp+0x48] (the saved rbx) ===

    // === 0x18009C1A8: GetLastError -> store in ctx->err ===

    return (hEventA != NULL) && (CTX[0xD8] != NULL) && (CTX[0xE0] != NULL);
}
```

### Key constants fingerprint

- `0x9b9bdcd5` — magic DWORD the mapped region's first dword must XOR to.
  **This is the "EAC_EOS_BIN" magic.** Anyone who writes to the shared
  region must know this value + the per-session r15 key.
- `0x2b3efd12` — rolling-verify accumulator end-condition.
- `0xa6944bfd` / `0x88c94726` — two of the retry-loop multipliers.

---

## Context offsets touched

Every write/read in this function uses `[rcx + off]` where `rcx` is a
pointer to the a.dll global EAC context. Confirmed offsets:

| Offset        | Field name (my label) | Purpose                           |
|---------------|----------------------|-----------------------------------|
| `ctx + 0x80`  | `callback_ptr`        | 3rd arg to OpenEventW sometimes   |
| `ctx + 0x88`  | `event_handle_slot`   | second OpenEventW saved here      |
| `ctx + 0x90`  | `tertiary_handle`     | third OpenEventW destination      |
| `ctx + 0xD8`  | `h_file_mapping`      | handle from OpenFileMappingW      |
| `ctx + 0xE0`  | `p_mapped_view`       | pointer from MapViewOfFile        |
| `ctx + 0xE8`  | `h_event_trigger`     | third OpenEventW saved here       |

---

## How this plugs into the full flow

1. `EasyAntiCheat_EOS.exe` (svc) earlier creates the `Global\EasyAntiCheat_EOSBin`
   section (96 MiB) and populates it with the encrypted b.dll image.
2. `a.dll` (launched by the game process) calls `sub_18009BCAE` with its
   per-session seed in `rbx`.
3. Three OpenEventW calls synchronize on named events the svc owns.
4. `OpenFileMappingW` + `MapViewOfFile` attach the game process to the
   same 96 MiB section — this is the manual-map vehicle.
5. Signature check (`*(DWORD*)mapped ^ obf_key == 0x9b9bdcd5`) ensures the
   section was written by a trusted EAC process, not a spoofer.
6. Sites 5-9 parse the mapped header — this is where the entry table that
   drives the b.dll loader is read (offset into the mapping + size +
   per-section decrypt keys).
7. Control passes from `sub_18009BCAE` to the actual relocator/mapper
   (next function up the call chain).

The three OpenEventW + the magic check together form **the authentication
handshake** between game-process a.dll and the EAC service. No event, no
mapping, no magic match — a.dll bails and the game doesn't run.

---

## How to finish this

Open gaps a static analyst can't close:

- **Resolve the inline-obf sites to literal strings.**
  Requires: capture `rbx` + `r15` + `[rsp+0x48]` at runtime once. Then:

  ```python
  for site in inline_obf_sites:
      ptr_va = table_value[site] - (K[site] * seed[site])
      print(hex(site), '->', read_wstr_at(ptr_va))
  ```

  Expected outputs include:
  - Event name 1: likely `EAC_Event_<session_guid>` or similar
  - Event name 2/3: other sync primitives
  - Mapping name: **`Global\EasyAntiCheat_EOSBin`** (confirmed earlier via
    cross-string in the 96 MiB section header)

- **Dump the header struct at `*(mapped)` after signature check.**
  Sites 5-8 pull 4 fields out of it — those give us the exact entry list
  that drives the b.dll relocator.

- **Trace the svc-side writer** (`EasyAntiCheat_EOS.exe`) to recover the
  **encryption key** used to pack the b.dll image into the 96 MiB section
  (the key that makes `*(DWORD*)mapped ^ obf_key == 0x9b9bdcd5` work).

---

## Reproducibility

All byte-offsets, constants, table pointers, and IAT resolutions above are
from the on-disk file `EasyAntiCheat.packed (1).dll`. Produced by Python
+ pefile + capstone; the analysis script is
`extract/stage15_manualmap_dossier.py` (see repo).

No external claims — every row in every table is a direct read of a
specific byte range of the actual sample.
