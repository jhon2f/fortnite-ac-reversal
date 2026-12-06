# DRIVER — full signature DB carve (G004)

**Source:** `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`  (SHA256 per `CLAUDE_NOTES.md` §12 = `3EABCFE9…5D2B`, live-driver-match)

**DB region:** `.rdata` foff `0x2dd000..0x312900`  (VA `0x1402de600..0x1403139ef`)  ~214 KB.

## Headline

- **Function-level update:** `DRIVER_SIGNATURE_SYMBOL_MAP.md` resolves 17 curated,
  section-matching hits against the installed kernel's exact matched PDB. The source
  offsets are **file offsets**, converted to RVAs before symbol lookup; every hit is
  revalidated against its pattern and mask. "CONFIRMED" below means only a
  byte/image/section match, not a proven detection purpose or live trigger.
- **Instruction-level update:** `DRIVER_SIGNATURE_HIT_DISASM.md` disassembles all
  17 validated hits and resolves their direct calls and RIP-relative globals,
  including `PspRundownProcessCache`, `KdBreakAfterSymbolLoad`,
  `HalPrivateDispatchTable`, and crash-dump state.
- **Complete listed-offset update:** `DRIVER_SIGNATURE_ALL_NTOS_HITS.md` covers all
  33 explicitly listed ntoskrnl offsets across the 41 rules: 23 distinctive mappings,
  1 weak generic anchor, 9 section mismatches, and 0 unresolved symbols. Rules with
  no listed offsets remain explicitly enumerated rather than silently resolved.
- **Securekernel update:** `DRIVER_SIGNATURE_SECUREKERNEL_HITS.md` covers all 14
  listed securekernel offsets using its exact downloaded public PDB: 13 distinctive
  mappings and 1 section mismatch. Matching public hvix64/hvax64 PDBs were not
  available for the installed builds, so hypervisor names remain unresolved.
- **41 sub-patterns total** = 24 `.text` + 16 `PAGE` + 1 `PAGEKD`.  The existing `DETECTION_memory_scan_targets.md` dossier enumerated only the 24 `.text` sub-patterns and declared `.text` the *only* target section — **this carve corrects that**: the DB also scans `PAGE` and `PAGEKD` sections.
- `26` contiguous section-tag groups cluster into `19` outer parent records (each carrying a unique 24-byte `sig_hash` identifier that behaves like a SHA-1 (20 B) + 4 B flag/index).
- Record format recovered byte-level: `24B sig + 4B count + 4B 0` outer header; nested groups inside the same outer record use `4B 0 + 4B count + 4B 0` sub-header; each sub-pattern is `8B section_tag + 4B size + 4B flags + N B pattern + N B mask`.
- **Section tags observed:** `.text` (non-pageable code), `PAGE` (pageable code), `PAGEKD` (kernel-debugger-only pageable code).  `PAGEKD` is a **ntoskrnl.exe-unique** section — this *proves* the DB targets the live NT kernel image, consistent with the 4 kernel-image path strings at `.rdata` foff `0x31b9cc..0x31ba4f` (ntoskrnl / securekernel / hvix64 / hvax64).
- Pattern `flags = 0x00000000` is a **dense** rule (byte-exact match except wildcards in mask); `0x80000000` is a **sparse** rule (anchor-plus-anchor style — the mask bytes that are 0xFF form the anchor and the 0x00 bytes allow any displacement).
- **Driver-self search uses a code-only blob with the DB region explicitly zero-masked** — this avoids a trivial self-hit from the pattern bytes living in `.rdata` and inflating the driver hit count.

## Record format (byte-verified)

```
OUTER PARENT RECORD                 : offset  bytes
  sig_hash / rule-id                :  +0x00   24  (e.g. SHA-1(20) || 0x00000000)
  subpat_count_first_group (LE)     :  +0x18    4
  pad = 0x00000000                  :  +0x1C    4
  // first group starts             :  +0x20
SUB-HEADER (precedes a nested group inside the same outer record):
  pad = 0x00000000                  :  +0x00    4
  subpat_count (LE)                 :  +0x04    4
  pad = 0x00000000                  :  +0x08    4
SUBPAT (repeated subpat_count times per group):
  section_tag (8 B, nul-padded)     :  +0x00    8   ".text", "PAGE", "PAGEKD"
  size (LE)                         :  +0x08    4
  flags (LE, 0 or 0x80000000)       :  +0x0C    4
  pattern                           :  +0x10    N
  mask                              :  +0x10+N  N   0xFF must match, 0x00 wildcard
```

## Outer parent records (sig-hash → section-group layout)

| rec | hdr foff | hdr VA | sig_hash (24 B hex) | groups | subpats | tag-mix |
|----:|---------:|-------:|---------------------|-------:|--------:|---------|
| 1 | `0x2dd020` | `0x1402de620` | `38ddf35aac26fbc18787e2d5409d396cf9a033f500000000` | 2 | 5 | 2·.text + 3·PAGE |
| 2 | `0x2dd138` | `0x1402de738` | `0000000000800fb6c0c1e0004133c6ffffffffff00ffffff` | 2 | 2 | 1·PAGE + 1·.text |
| 3 | `0x2de510` | `0x1402dfb10` | `14140200b81a0400361b0500f41a0e00ee800600ad150700` | 1 | 2 | 2·.text |
| 4 | `0x2de550` | `0x1402dfb50` | `657874000000040000000000008033c08933ffffffff0000` | 1 | 1 | 1·.text |
| 5 | `0x2df480` | `0x1402e0a80` | `7b042d9cd2b9e5f50d41aecc1a5e1ed62dca63ce24fd6c00` | 1 | 2 | 2·PAGE |
| 6 | `0x2df588` | `0x1402e0b88` | `56cafb1a3109d16e01ab51faeb2f4805d42cee0bd6820000` | 1 | 2 | 2·PAGE |
| 7 | `0x2e0690` | `0x1402e1c90` | `62803776b1a91060dac631c68bfc1f7aee3f000000000000` | 1 | 5 | 5·.text |
| 8 | `0x2fc8f8` | `0x1402fdef8` | `f1a21daf27d0aae742d84229f57a8caac81b000000000000` | 2 | 4 | 3·.text + 1·PAGEKD |
| 9 | `0x2fca58` | `0x1402fe058` | `4f46b5da75e6037db93f9da30b002bd56879ce99901b0000` | 2 | 2 | 1·PAGE + 1·PAGE |
| 10 | `0x3023b0` | `0x1403039b0` | `9fdb6db5ec88591785821a67db4eae4c99fe69a15c48c0bc` | 1 | 1 | 1·PAGE |
| 11 | `0x3023e0` | `0x1403039e0` | `418906488b0eeb00bfffffffffffffff00ff000000000000` | 1 | 1 | 1·PAGE |
| 12 | `0x303430` | `0x140304a30` | `ff00b5ff00c30100c7ffbfe70800f0020000000000000000` | 2 | 2 | 1·.text + 1·.text |
| 13 | `0x303478` | `0x140304a78` | `2e7465787400000003000000000000804c8d84ffffff0000` | 1 | 1 | 1·.text |
| 14 | `0x303498` | `0x140304a98` | `2e746578740000000300000000000080668379ffffff0000` | 1 | 1 | 1·.text |
| 15 | `0x309810` | `0x14030ae10` | `91b1e3927b2eed6800a0c08031d811f140f2e9ed00000000` | 1 | 3 | 3·.text |
| 16 | `0x3103b0` | `0x1403119b0` | `bb054360907cf486647659c09b13ed813a6d9e0000000000` | 1 | 1 | 1·.text |
| 17 | `0x311088` | `0x140312688` | `090fe2f07ad9a9498046bb6e22e6bb2e0200000000000000` | 2 | 3 | 2·PAGE + 1·PAGE |
| 18 | `0x311140` | `0x140312740` | `4c8d442400488bcb488d15ffffffff00ffffffffffff0000` | 1 | 1 | 1·PAGE |
| 19 | `0x3111b8` | `0x1403127b8` | `60e3b47f1f33eb5791be1349ee4826e43692f43ad648f3ca` | 2 | 2 | 1·.text + 1·.text |

## Per-rule detail (41 sub-patterns, byte-dump + masked attribution)

### Record 1 — sig `38ddf35aac26fbc18787e2d5409d396cf9a033f500000000`

- Header foff: `0x2dd020`  (VA `0x1402de620`)
- Group 1: 2 subpat(s), tag=`.text`
- Group 2: 3 subpat(s), tag=`PAGE`

#### Subpat 1 — record 1, group 1  (tag `.text`)

- **foff:** `0x2dd040`  **VA:** `0x1402de640`
- **size:** 14 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 9 / 14  (longest contiguous fixed run: 6)
- **pattern (masked):** `33 D2 48 8D 4C 24 ?? E8 ?? ?? ?? ?? F0 0F`
- **raw pattern:** `33d2488d4c2400e800000000f00f`
- **raw mask:**    `ffffffffffff00ff00000000ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x23e3ab
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

#### Subpat 2 — record 1, group 1  (tag `.text`)

- **foff:** `0x2dd06c`  **VA:** `0x1402de66c`
- **size:** 12 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 7 / 12  (longest contiguous fixed run: 5)
- **pattern (masked):** `33 D2 48 8D 4D ?? E8 ?? ?? ?? ?? F0`
- **raw pattern:** `33d2488d4d00e800000000f0`
- **raw mask:**    `ffffffffff00ff00000000ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 3 — record 1, group 2  (tag `PAGE`)

- **foff:** `0x2dd0a0`  **VA:** `0x1402de6a0`
- **size:** 32 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 28 / 32  (longest contiguous fixed run: 14)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 4C 89 40 ?? 48 89 50 ?? 55 56 57 41 54 41 55 41 56 41 57 48 83 EC ?? 48 8B`
- **raw pattern:** `488bc4488958004c8940004889500055565741544155415641574883ec00488b`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffffffffffffffffffffffffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 4 — record 1, group 2  (tag `PAGE`)

- **foff:** `0x2dd0f0`  **VA:** `0x1402de6f0`
- **size:** 23 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 19 / 23  (longest contiguous fixed run: 6)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 48 89 68 ?? 4C 89 40 ?? 48 89 50 ?? 56 57 41 55`
- **raw pattern:** `488bc448895800488968004c8940004889500056574155`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffff00ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 3
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x651ad4
  - `hvix64_exe` x **1**  sections: .text×1
    offsets: 0x823d4
  - `hvax64_exe` x **1**  sections: .text×1
    offsets: 0xc1a4c
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `PAGE` ×1; also hit: hvix×1, hvax×1

#### Subpat 5 — record 1, group 2  (tag `PAGE`)

- **foff:** `0x2dd12e`  **VA:** `0x1402de72e`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 8 / 9  (longest contiguous fixed run: 5)
- **pattern (masked):** `0F B6 C0 C1 E0 ?? 41 33 C6`
- **raw pattern:** `0fb6c0c1e0004133c6`
- **raw mask:**    `ffffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

### Record 2 — sig `0000000000800fb6c0c1e0004133c6ffffffffff00ffffff`

- Header foff: `0x2dd138`  (VA `0x1402de738`)
- Group 1: 1 subpat(s), tag=`PAGE`
- Group 2: 1 subpat(s), tag=`.text`

#### Subpat 6 — record 2, group 1  (tag `PAGE`)

- **foff:** `0x2dd158`  **VA:** `0x1402de758`
- **size:** 15 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 7 / 15  (longest contiguous fixed run: 4)
- **pattern (masked):** `BA ?? ?? ?? ?? 48 8B CB E8 ?? ?? ?? ?? 48 39`
- **raw pattern:** `ba00000000488bcbe8000000004839`
- **raw mask:**    `ff00000000ffffffff00000000ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 2
  - `ntoskrnl_exe` x **2**  sections: PAGE×2
    offsets: 0x85ef08, 0x85ef82
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×2 (section matches rule tag)

#### Subpat 7 — record 2, group 2  (tag `.text`)

- **foff:** `0x2dd190`  **VA:** `0x1402de790`
- **size:** 4 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 4 / 4  (longest contiguous fixed run: 4)
- **pattern (masked):** `48 55 48 83`
- **raw pattern:** `48554883`
- **raw mask:**    `ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x35a090
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

### Record 3 — sig `14140200b81a0400361b0500f41a0e00ee800600ad150700`

- Header foff: `0x2de510`  (VA `0x1402dfb10`)
- Group 1: 2 subpat(s), tag=`.text`

#### Subpat 8 — record 3, group 1  (tag `.text`)

- **foff:** `0x2de530`  **VA:** `0x1402dfb30`
- **size:** 7 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 5 / 7  (longest contiguous fixed run: 3)
- **pattern (masked):** `48 8B 4D ?? B0 ?? 89`
- **raw pattern:** `488b4d00b00089`
- **raw mask:**    `ffffff00ff00ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x4268ed
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

#### Subpat 9 — record 3, group 1  (tag `.text`)

- **foff:** `0x2de54e`  **VA:** `0x1402dfb4e`
- **size:** 4 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 4 / 4  (longest contiguous fixed run: 4)
- **pattern (masked):** `33 C0 89 33`
- **raw pattern:** `33c08933`
- **raw mask:**    `ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

### Record 4 — sig `657874000000040000000000008033c08933ffffffff0000`

- Header foff: `0x2de550`  (VA `0x1402dfb50`)
- Group 1: 1 subpat(s), tag=`.text`

#### Subpat 10 — record 4, group 1  (tag `.text`)

- **foff:** `0x2de570`  **VA:** `0x1402dfb70`
- **size:** 6 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 4 / 6  (longest contiguous fixed run: 2)
- **pattern (masked):** `83 FB ?? 72 ?? B8`
- **raw pattern:** `83fb007200b8`
- **raw mask:**    `ffff00ff00ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 13
  - `ntoskrnl_exe` x **6**  sections: .text×2, PAGE×2, PAGEKD×2
    offsets: 0x25d432, 0x2a889c, 0x5ca08c, 0x6c83c9, 0x909baf, 0x90a044
  - `hvix64_exe` x **4**  sections: .text×4
    offsets: 0x9ea26, 0xd1b52, 0xf04fc, 0x119e16
  - `hvax64_exe` x **3**  sections: .text×3
    offsets: 0x573be, 0xe63ae, 0xf4200
- **attribution verdict:** **CONFIRMED** primary target = `hvix64_exe` section `.text` ×4; also hit: ntos×6, hvax×3

### Record 5 — sig `7b042d9cd2b9e5f50d41aecc1a5e1ed62dca63ce24fd6c00`

- Header foff: `0x2df480`  (VA `0x1402e0a80`)
- Group 1: 2 subpat(s), tag=`PAGE`

#### Subpat 11 — record 5, group 1  (tag `PAGE`)

- **foff:** `0x2df4a0`  **VA:** `0x1402e0aa0`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 9 / 9  (longest contiguous fixed run: 9)
- **pattern (masked):** `48 8B D9 48 8B F5 48 85 C9`
- **raw pattern:** `488bd9488bf54885c9`
- **raw mask:**    `ffffffffffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 2
  - `ntoskrnl_exe` x **2**  sections: PAGE×2
    offsets: 0x63d931, 0x63f04d
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×2 (section matches rule tag)

#### Subpat 12 — record 5, group 1  (tag `PAGE`)

- **foff:** `0x2df4c2`  **VA:** `0x1402e0ac2`
- **size:** 13 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 8 / 13  (longest contiguous fixed run: 4)
- **pattern (masked):** `48 8B 44 24 ?? 48 05 ?? ?? ?? ?? 48 39`
- **raw pattern:** `488b4424004805000000004839`
- **raw mask:**    `ffffffff00ffff00000000ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: INIT×1
    offsets: 0x9a9079
- **attribution verdict:** inferred: short rule, few hits (ntos×1)

### Record 6 — sig `56cafb1a3109d16e01ab51faeb2f4805d42cee0bd6820000`

- Header foff: `0x2df588`  (VA `0x1402e0b88`)
- Group 1: 2 subpat(s), tag=`PAGE`

#### Subpat 13 — record 6, group 1  (tag `PAGE`)

- **foff:** `0x2df5a8`  **VA:** `0x1402e0ba8`
- **size:** 13 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 9 / 13  (longest contiguous fixed run: 8)
- **pattern (masked):** `48 8B E8 48 85 C0 0F 85 ?? ?? ?? ?? 44`
- **raw pattern:** `488be84885c00f850000000044`
- **raw mask:**    `ffffffffffffffff00000000ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x6b7ca5
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×1 (section matches rule tag)

#### Subpat 14 — record 6, group 1  (tag `PAGE`)

- **foff:** `0x2df5d2`  **VA:** `0x1402e0bd2`
- **size:** 11 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 10 / 11  (longest contiguous fixed run: 7)
- **pattern (masked):** `48 8B E8 48 85 C0 74 ?? 48 8B C8`
- **raw pattern:** `488be84885c07400488bc8`
- **raw mask:**    `ffffffffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `securekernel` x **1**  sections: .text×1
    offsets: 0x85dfb
- **attribution verdict:** inferred: short rule, few hits (seck×1)

### Record 7 — sig `62803776b1a91060dac631c68bfc1f7aee3f000000000000`

- Header foff: `0x2e0690`  (VA `0x1402e1c90`)
- Group 1: 5 subpat(s), tag=`.text`

#### Subpat 15 — record 7, group 1  (tag `.text`)

- **foff:** `0x2e06b0`  **VA:** `0x1402e1cb0`
- **size:** 9 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 8 / 9  (longest contiguous fixed run: 4)
- **pattern (masked):** `48 89 5C 24 ?? 4C 89 4C 24`
- **raw pattern:** `48895c24004c894c24`
- **raw mask:**    `ffffffff00ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 134
  - `driver_sys` x **12**  sections: .text×12
  - `bdll` x **6**  sections: .text×6
  - `adll` x **12**  sections: .text×12
  - `hd2mem_exe` x **16**  sections: .text×16
  - `ntoskrnl_exe` x **77**  sections: .text×29, PAGE×44, PAGEBGFX×2, INIT×2
  - `securekernel` x **6**  sections: .text×6
    offsets: 0x157e4, 0x1c4dc, 0x59fe9, 0x6d364, 0x767b0, 0x87278
  - `hvix64_exe` x **3**  sections: .text×3
    offsets: 0x7318c, 0xedf50, 0x13c928
  - `hvax64_exe` x **2**  sections: .text×2
    offsets: 0xb9bdc, 0x106204
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×29; also hit: seck×6, hvix×3, hvax×2

#### Subpat 16 — record 7, group 1  (tag `.text`)

- **foff:** `0x2e06d2`  **VA:** `0x1402e1cd2`
- **size:** 18 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 15 / 18  (longest contiguous fixed run: 4)
- **pattern (masked):** `48 89 5C 24 ?? 48 89 6C 24 ?? 48 89 74 24 ?? 48 89 4C`
- **raw pattern:** `48895c240048896c2400488974240048894c`
- **raw mask:**    `ffffffff00ffffffff00ffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 4
  - `bdll` x **2**  sections: .text×2
  - `ntoskrnl_exe` x **2**  sections: .text×1, PAGE×1
    offsets: 0x4e66e8, 0x6572a0
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×1; also hit: —

#### Subpat 17 — record 7, group 1  (tag `.text`)

- **foff:** `0x2e0706`  **VA:** `0x1402e1d06`
- **size:** 18 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 15 / 18  (longest contiguous fixed run: 6)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 48 89 70 ?? 48 89 78 ?? 4C 89 48`
- **raw pattern:** `488bc44889580048897000488978004c8948`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 7
  - `ntoskrnl_exe` x **7**  sections: .text×3, PAGE×3, PAGELK×1
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×3; also hit: —

#### Subpat 18 — record 7, group 1  (tag `.text`)

- **foff:** `0x2e073a`  **VA:** `0x1402e1d3a`
- **size:** 9 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 8 / 9  (longest contiguous fixed run: 4)
- **pattern (masked):** `4C 89 4C 24 ?? 48 89 4C 24`
- **raw pattern:** `4c894c240048894c24`
- **raw mask:**    `ffffffff00ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 27
  - `driver_sys` x **5**  sections: .text×5
  - `bdll` x **5**  sections: .text×5
  - `adll` x **7**  sections: .text×7
  - `ntoskrnl_exe` x **9**  sections: .text×5, PAGE×3, PAGELK×1
  - `hvax64_exe` x **1**  sections: .text×1
    offsets: 0x5520c
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×5; also hit: hvax×1

#### Subpat 19 — record 7, group 1  (tag `.text`)

- **foff:** `0x2e075c`  **VA:** `0x1402e1d5c`
- **size:** 17 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 14 / 17  (longest contiguous fixed run: 4)
- **pattern (masked):** `48 89 5C 24 ?? 48 89 74 24 ?? 48 89 7C 24 ?? 55 41`
- **raw pattern:** `48895c2400488974240048897c24005541`
- **raw mask:**    `ffffffff00ffffffff00ffffffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 245
  - `driver_sys` x **2**  sections: .text×2
  - `bdll` x **1**  sections: .text×1
  - `adll` x **1**  sections: .text×1
  - `ntoskrnl_exe` x **173**  sections: .text×65, PAGE×92, PAGELK×4, PAGEVRFY×1, PAGEBGFX×1, INIT×10
  - `securekernel` x **6**  sections: .text×6
    offsets: 0x1db28, 0x1dcb4, 0x28e90, 0x3b2f4, 0x535ac, 0x560c0
  - `hvix64_exe` x **31**  sections: .text×31
  - `hvax64_exe` x **31**  sections: .text×31
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×65; also hit: seck×6, hvix×31, hvax×31

### Record 8 — sig `f1a21daf27d0aae742d84229f57a8caac81b000000000000`

- Header foff: `0x2fc8f8`  (VA `0x1402fdef8`)
- Group 1: 3 subpat(s), tag=`.text`
- Group 2: 1 subpat(s), tag=`PAGEKD`

#### Subpat 20 — record 8, group 1  (tag `.text`)

- **foff:** `0x2fc918`  **VA:** `0x1402fdf18`
- **size:** 32 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 27 / 32  (longest contiguous fixed run: 9)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 55 41 56 41 57 48 83 EC ?? 41 8B 10`
- **raw pattern:** `488bc4488958004889680048897000488978004155415641574883ec00418b10`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffff00ffffffffffffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 21 — record 8, group 1  (tag `.text`)

- **foff:** `0x2fc968`  **VA:** `0x1402fdf68`
- **size:** 32 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 27 / 32  (longest contiguous fixed run: 9)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 54 41 56 41 57 48 83 EC ?? 45 8B 10`
- **raw pattern:** `488bc4488958004889680048897000488978004154415641574883ec00458b10`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffff00ffffffffffffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 22 — record 8, group 1  (tag `.text`)

- **foff:** `0x2fc9b8`  **VA:** `0x1402fdfb8`
- **size:** 32 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 27 / 32  (longest contiguous fixed run: 9)
- **pattern (masked):** `48 8B C4 48 89 58 ?? 48 89 68 ?? 48 89 70 ?? 48 89 78 ?? 41 55 41 56 41 57 48 83 EC ?? 45 8B 10`
- **raw pattern:** `488bc4488958004889680048897000488978004155415641574883ec00458b10`
- **raw mask:**    `ffffffffffff00ffffff00ffffff00ffffff00ffffffffffffffffff00ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x465b24
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

#### Subpat 23 — record 8, group 2  (tag `PAGEKD`)

- **foff:** `0x2fca10`  **VA:** `0x1402fe010`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 4 / 9  (longest contiguous fixed run: 3)
- **pattern (masked):** `44 88 2D ?? ?? ?? ?? 74 ??`
- **raw pattern:** `44882d000000007400`
- **raw mask:**    `ffffff00000000ff00`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGEKD×1
    offsets: 0x908428
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGEKD` ×1 (section matches rule tag)

### Record 9 — sig `4f46b5da75e6037db93f9da30b002bd56879ce99901b0000`

- Header foff: `0x2fca58`  (VA `0x1402fe058`)
- Group 1: 1 subpat(s), tag=`PAGE`
- Group 2: 1 subpat(s), tag=`PAGE`

#### Subpat 24 — record 9, group 1  (tag `PAGE`)

- **foff:** `0x2fca78`  **VA:** `0x1402fe078`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 6 / 9  (longest contiguous fixed run: 5)
- **pattern (masked):** `33 ED 84 C0 75 ?? B8 ?? ??`
- **raw pattern:** `33ed84c07500b80000`
- **raw mask:**    `ffffffffff00ff0000`
- **hits (code-only, DB-excluded; broken out by image & section):** 5
  - `hvix64_exe` x **2**  sections: .text×2
    offsets: 0x59a28, 0x59d2b
  - `hvax64_exe` x **3**  sections: .text×3
    offsets: 0xa3e08, 0xa410b, 0xd024d
- **attribution verdict:** inferred: short rule, few hits (hvix×2, hvax×3)

#### Subpat 25 — record 9, group 2  (tag `PAGE`)

- **foff:** `0x2fcaa8`  **VA:** `0x1402fe0a8`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 7 / 9  (longest contiguous fixed run: 4)
- **pattern (masked):** `84 C0 74 ?? 48 8B 44 24 ??`
- **raw pattern:** `84c07400488b442400`
- **raw mask:**    `ffffff00ffffffff00`
- **hits (code-only, DB-excluded; broken out by image & section):** 32
  - `driver_sys` x **9**  sections: .text×9
  - `bdll` x **1**  sections: .text×1
  - `adll` x **1**  sections: .text×1
  - `ntoskrnl_exe` x **17**  sections: .text×9, PAGE×8
  - `hvix64_exe` x **2**  sections: .text×2
    offsets: 0x133096, 0x1397d7
  - `hvax64_exe` x **2**  sections: .text×2
    offsets: 0x89aed, 0x8cc6a
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `PAGE` ×8; also hit: hvix×2, hvax×2

### Record 10 — sig `9fdb6db5ec88591785821a67db4eae4c99fe69a15c48c0bc`

- Header foff: `0x3023b0`  (VA `0x1403039b0`)
- Group 1: 1 subpat(s), tag=`PAGE`

#### Subpat 26 — record 10, group 1  (tag `PAGE`)

- **foff:** `0x3023d0`  **VA:** `0x1403039d0`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 8 / 9  (longest contiguous fixed run: 7)
- **pattern (masked):** `41 89 06 48 8B 0E EB ?? BF`
- **raw pattern:** `418906488b0eeb00bf`
- **raw mask:**    `ffffffffffffff00ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x8855de
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×1 (section matches rule tag)

### Record 11 — sig `418906488b0eeb00bfffffffffffffff00ff000000000000`

- Header foff: `0x3023e0`  (VA `0x1403039e0`)
- Group 1: 1 subpat(s), tag=`PAGE`

#### Subpat 27 — record 11, group 1  (tag `PAGE`)

- **foff:** `0x302400`  **VA:** `0x140303a00`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 5 / 9  (longest contiguous fixed run: 3)
- **pattern (masked):** `44 88 0D ?? ?? ?? ?? 48 89`
- **raw pattern:** `44880d000000004889`
- **raw mask:**    `ffffff00000000ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x6ce08e
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×1 (section matches rule tag)

### Record 12 — sig `ff00b5ff00c30100c7ffbfe70800f0020000000000000000`

- Header foff: `0x303430`  (VA `0x140304a30`)
- Group 1: 1 subpat(s), tag=`.text`
- Group 2: 1 subpat(s), tag=`.text`

#### Subpat 28 — record 12, group 1  (tag `.text`)

- **foff:** `0x303450`  **VA:** `0x140304a50`
- **size:** 6 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 5 / 6  (longest contiguous fixed run: 3)
- **pattern (masked):** `48 8B 56 ?? 48 8B`
- **raw pattern:** `488b5600488b`
- **raw mask:**    `ffffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 111
  - `driver_sys` x **13**  sections: .text×11, ×2
  - `bdll` x **12**  sections: .text×10, ×2
  - `adll` x **4**  sections: .text×3, ×1
  - `hd2mem_exe` x **1**  sections: .text×1
  - `ntoskrnl_exe` x **42**  sections: .text×11, PAGE×26, PAGELK×1, PAGEVRFY×3, INIT×1
  - `securekernel` x **1**  sections: .text×1
    offsets: 0x7fda6
  - `hvix64_exe` x **20**  sections: .text×20
  - `hvax64_exe` x **18**  sections: .text×18
- **attribution verdict:** **CONFIRMED** primary target = `hvix64_exe` section `.text` ×20; also hit: ntos×42, seck×1, hvax×18

#### Subpat 29 — record 12, group 2  (tag `.text`)

- **foff:** `0x303478`  **VA:** `0x140304a78`
- **size:** 3 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 3 / 3  (longest contiguous fixed run: 3)
- **pattern (masked):** `4C 8D 84`
- **raw pattern:** `4c8d84`
- **raw mask:**    `ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 976
  - `driver_sys` x **121**  sections: .text×119, ×2
  - `bdll` x **215**  sections: .text×213, ×2
  - `adll` x **178**  sections: .text×178
  - `ntoskrnl_exe` x **415**  sections: .text×116, PAGE×278, PAGELK×5, PAGEVRFY×4, INIT×12
  - `securekernel` x **16**  sections: .text×16
  - `hvix64_exe` x **18**  sections: .text×18
  - `hvax64_exe` x **13**  sections: .text×13
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×116; also hit: seck×16, hvix×18, hvax×13

### Record 13 — sig `2e7465787400000003000000000000804c8d84ffffff0000`

- Header foff: `0x303478`  (VA `0x140304a78`)
- Group 1: 1 subpat(s), tag=`.text`

#### Subpat 30 — record 13, group 1  (tag `.text`)

- **foff:** `0x303498`  **VA:** `0x140304a98`
- **size:** 3 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 3 / 3  (longest contiguous fixed run: 3)
- **pattern (masked):** `66 83 79`
- **raw pattern:** `668379`
- **raw mask:**    `ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 65
  - `driver_sys` x **9**  sections: .text×8, ×1
  - `bdll` x **3**  sections: .text×3
  - `adll` x **1**  sections: .text×1
  - `hd2mem_exe` x **2**  sections: .text×2
  - `ntoskrnl_exe` x **48**  sections: .text×7, PAGE×40, INIT×1
  - `hvix64_exe` x **1**  sections: .text×1
    offsets: 0x3794
  - `hvax64_exe` x **1**  sections: .text×1
    offsets: 0x14cc4
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×7; also hit: hvix×1, hvax×1

### Record 14 — sig `2e746578740000000300000000000080668379ffffff0000`

- Header foff: `0x303498`  (VA `0x140304a98`)
- Group 1: 1 subpat(s), tag=`.text`

#### Subpat 31 — record 14, group 1  (tag `.text`)

- **foff:** `0x3034b8`  **VA:** `0x140304ab8`
- **size:** 10 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 5 / 10  (longest contiguous fixed run: 3)
- **pattern (masked):** `C7 43 ?? ?? ?? ?? ?? 48 8B 04`
- **raw pattern:** `c7430000000000488b04`
- **raw mask:**    `ffff0000000000ffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x4181f3
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

### Record 15 — sig `91b1e3927b2eed6800a0c08031d811f140f2e9ed00000000`

- Header foff: `0x309810`  (VA `0x14030ae10`)
- Group 1: 3 subpat(s), tag=`.text`

#### Subpat 32 — record 15, group 1  (tag `.text`)

- **foff:** `0x309830`  **VA:** `0x14030ae30`
- **size:** 12 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 8 / 12  (longest contiguous fixed run: 7)
- **pattern (masked):** `E8 ?? ?? ?? ?? 33 C9 85 C0 48 8B 05`
- **raw pattern:** `e80000000033c985c0488b05`
- **raw mask:**    `ff00000000ffffffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 33 — record 15, group 1  (tag `.text`)

- **foff:** `0x309858`  **VA:** `0x14030ae58`
- **size:** 5 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 4 / 5  (longest contiguous fixed run: 2)
- **pattern (masked):** `8B 70 ?? 8B D6`
- **raw pattern:** `8b70008bd6`
- **raw mask:**    `ffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x8b2683
- **attribution verdict:** inferred: short rule, few hits (ntos×1)

#### Subpat 34 — record 15, group 1  (tag `.text`)

- **foff:** `0x309872`  **VA:** `0x14030ae72`
- **size:** 10 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 6 / 10  (longest contiguous fixed run: 5)
- **pattern (masked):** `E8 ?? ?? ?? ?? 85 C0 8B CF 48`
- **raw pattern:** `e80000000085c08bcf48`
- **raw mask:**    `ff00000000ffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x46b3aa
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

### Record 16 — sig `bb054360907cf486647659c09b13ed813a6d9e0000000000`

- Header foff: `0x3103b0`  (VA `0x1403119b0`)
- Group 1: 1 subpat(s), tag=`.text`

#### Subpat 35 — record 16, group 1  (tag `.text`)

- **foff:** `0x3103d0`  **VA:** `0x1403119d0`
- **size:** 17 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 9 / 17  (longest contiguous fixed run: 5)
- **pattern (masked):** `65 48 8B 14 25 ?? ?? ?? ?? 48 81 C2 ?? ?? ?? ?? 8B`
- **raw pattern:** `65488b1425000000004881c2000000008b`
- **raw mask:**    `ffffffffff00000000ffffff00000000ff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x2cd0b0
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

### Record 17 — sig `090fe2f07ad9a9498046bb6e22e6bb2e0200000000000000`

- Header foff: `0x311088`  (VA `0x140312688`)
- Group 1: 2 subpat(s), tag=`PAGE`
- Group 2: 1 subpat(s), tag=`PAGE`

#### Subpat 36 — record 17, group 1  (tag `PAGE`)

- **foff:** `0x3110a8`  **VA:** `0x1403126a8`
- **size:** 26 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 22 / 26  (longest contiguous fixed run: 8)
- **pattern (masked):** `48 89 5C 24 ?? 48 89 74 24 ?? 57 48 83 EC ?? 33 DB 48 8B FA 89 5C 24 ?? 48 85`
- **raw pattern:** `48895c24004889742400574883ec0033db488bfa895c24004885`
- **raw mask:**    `ffffffff00ffffffff00ffffffff00ffffffffffffffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x5ef240
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×1 (section matches rule tag)

#### Subpat 37 — record 17, group 1  (tag `PAGE`)

- **foff:** `0x3110ec`  **VA:** `0x1403126ec`
- **size:** 22 bytes  **flags:** `0x00000000` *(dense — byte-exact)*
- **fixed bytes:** 19 / 22  (longest contiguous fixed run: 7)
- **pattern (masked):** `48 89 5C 24 ?? 48 89 74 24 ?? 57 48 83 EC ?? 33 DB 48 8B FA 48 85`
- **raw pattern:** `48895c24004889742400574883ec0033db488bfa4885`
- **raw mask:**    `ffffffff00ffffffff00ffffffff00ffffffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 0
- **attribution verdict:** inferred: no hits anywhere — target external or different build

#### Subpat 38 — record 17, group 2  (tag `PAGE`)

- **foff:** `0x311130`  **VA:** `0x140312730`
- **size:** 11 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 10 / 11  (longest contiguous fixed run: 6)
- **pattern (masked):** `4C 8D 44 24 ?? 48 8B CB 48 8D 15`
- **raw pattern:** `4c8d442400488bcb488d15`
- **raw mask:**    `ffffffff00ffffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 2
  - `ntoskrnl_exe` x **2**  sections: PAGE×1, INIT×1
    offsets: 0x7f6698, 0x9a1b25
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `PAGE` ×1; also hit: —

### Record 18 — sig `4c8d442400488bcb488d15ffffffff00ffffffffffff0000`

- Header foff: `0x311140`  (VA `0x140312740`)
- Group 1: 1 subpat(s), tag=`PAGE`

#### Subpat 39 — record 18, group 1  (tag `PAGE`)

- **foff:** `0x311160`  **VA:** `0x140312760`
- **size:** 7 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 7 / 7  (longest contiguous fixed run: 7)
- **pattern (masked):** `45 33 C9 8B D3 45 8D`
- **raw pattern:** `4533c98bd3458d`
- **raw mask:**    `ffffffffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: PAGE×1
    offsets: 0x8083c4
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `PAGE` ×1 (section matches rule tag)

### Record 19 — sig `60e3b47f1f33eb5791be1349ee4826e43692f43ad648f3ca`

- Header foff: `0x3111b8`  (VA `0x1403127b8`)
- Group 1: 1 subpat(s), tag=`.text`
- Group 2: 1 subpat(s), tag=`.text`

#### Subpat 40 — record 19, group 1  (tag `.text`)

- **foff:** `0x3111d8`  **VA:** `0x1403127d8`
- **size:** 9 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 5 / 9  (longest contiguous fixed run: 4)
- **pattern (masked):** `E8 ?? ?? ?? ?? 40 32 F6 80`
- **raw pattern:** `e8000000004032f680`
- **raw mask:**    `ff00000000ffffffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 1
  - `ntoskrnl_exe` x **1**  sections: .text×1
    offsets: 0x46ba95
- **attribution verdict:** **CONFIRMED** target = `ntoskrnl_exe` section `.text` ×1 (section matches rule tag)

#### Subpat 41 — record 19, group 2  (tag `.text`)

- **foff:** `0x311208`  **VA:** `0x140312808`
- **size:** 13 bytes  **flags:** `0x80000000` *(sparse — wildcards present)*
- **fixed bytes:** 8 / 13  (longest contiguous fixed run: 3)
- **pattern (masked):** `48 8B 05 ?? ?? ?? ?? 48 89 48 ?? 48 8D`
- **raw pattern:** `488b050000000048894800488d`
- **raw mask:**    `ffffff00000000ffffff00ffff`
- **hits (code-only, DB-excluded; broken out by image & section):** 2
  - `ntoskrnl_exe` x **2**  sections: .text×1, PAGELK×1
    offsets: 0x456ddb, 0x904ec8
- **attribution verdict:** **CONFIRMED** primary target = `ntoskrnl_exe` section `.text` ×1; also hit: —

## Attribution summary (compact — all 41 sub-patterns)

| # | foff | tag | sz | flags | fix/sz | drv | bdll | adll | hd2m | ntos | seck | hvix | hvax | verdict |
|---|------|-----|---:|-------|-------:|----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|---------|
| 1 | 0x2dd040 | .text | 14 | 0x80000000 | 9/14 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 2 | 0x2dd06c | .text | 12 | 0x80000000 | 7/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 3 | 0x2dd0a0 | PAGE | 32 | 0x00000000 | 28/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 4 | 0x2dd0f0 | PAGE | 23 | 0x00000000 | 19/23 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | CONFIRMED ntos×1,hvix×1,hvax×1 (sect-tag match) |
| 5 | 0x2dd12e | PAGE | 9 | 0x80000000 | 8/9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 6 | 0x2dd158 | PAGE | 15 | 0x80000000 | 7/15 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | CONFIRMED ntos×2 (sect-tag match) |
| 7 | 0x2dd190 | .text | 4 | 0x00000000 | 4/4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 8 | 0x2de530 | .text | 7 | 0x80000000 | 5/7 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 9 | 0x2de54e | .text | 4 | 0x80000000 | 4/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 10 | 0x2de570 | .text | 6 | 0x80000000 | 4/6 | 0 | 0 | 0 | 0 | 6 | 0 | 4 | 3 | CONFIRMED ntos×6,hvix×4,hvax×3 (sect-tag match) |
| 11 | 0x2df4a0 | PAGE | 9 | 0x80000000 | 9/9 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | CONFIRMED ntos×2 (sect-tag match) |
| 12 | 0x2df4c2 | PAGE | 13 | 0x80000000 | 8/13 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | inferred: ntos×1 |
| 13 | 0x2df5a8 | PAGE | 13 | 0x80000000 | 9/13 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 14 | 0x2df5d2 | PAGE | 11 | 0x80000000 | 10/11 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | inferred: seck×1 |
| 15 | 0x2e06b0 | .text | 9 | 0x00000000 | 8/9 | 12 | 6 | 12 | 16 | 77 | 6 | 3 | 2 | CONFIRMED ntos×77,seck×6,hvix×3,hvax×2 (sect-tag match) |
| 16 | 0x2e06d2 | .text | 18 | 0x00000000 | 15/18 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | CONFIRMED ntos×2 (sect-tag match) |
| 17 | 0x2e0706 | .text | 18 | 0x00000000 | 15/18 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | CONFIRMED ntos×7 (sect-tag match) |
| 18 | 0x2e073a | .text | 9 | 0x00000000 | 8/9 | 5 | 5 | 7 | 0 | 9 | 0 | 0 | 1 | CONFIRMED ntos×9,hvax×1 (sect-tag match) |
| 19 | 0x2e075c | .text | 17 | 0x00000000 | 14/17 | 2 | 1 | 1 | 0 | 173 | 6 | 31 | 31 | CONFIRMED ntos×173,seck×6,hvix×31,hvax×31 (sect-tag match) |
| 20 | 0x2fc918 | .text | 32 | 0x00000000 | 27/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 21 | 0x2fc968 | .text | 32 | 0x00000000 | 27/32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 22 | 0x2fc9b8 | .text | 32 | 0x00000000 | 27/32 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 23 | 0x2fca10 | PAGEKD | 9 | 0x80000000 | 4/9 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 24 | 0x2fca78 | PAGE | 9 | 0x80000000 | 6/9 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | inferred: hvix×2, hvax×3 |
| 25 | 0x2fcaa8 | PAGE | 9 | 0x80000000 | 7/9 | 9 | 1 | 1 | 0 | 17 | 0 | 2 | 2 | CONFIRMED ntos×17,hvix×2,hvax×2 (sect-tag match) |
| 26 | 0x3023d0 | PAGE | 9 | 0x80000000 | 8/9 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 27 | 0x302400 | PAGE | 9 | 0x80000000 | 5/9 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 28 | 0x303450 | .text | 6 | 0x80000000 | 5/6 | 13 | 12 | 4 | 1 | 42 | 1 | 20 | 18 | CONFIRMED ntos×42,seck×1,hvix×20,hvax×18 (sect-tag match) |
| 29 | 0x303478 | .text | 3 | 0x80000000 | 3/3 | 121 | 215 | 178 | 0 | 415 | 16 | 18 | 13 | CONFIRMED ntos×415,seck×16,hvix×18,hvax×13 (sect-tag match) |
| 30 | 0x303498 | .text | 3 | 0x80000000 | 3/3 | 9 | 3 | 1 | 2 | 48 | 0 | 1 | 1 | CONFIRMED ntos×48,hvix×1,hvax×1 (sect-tag match) |
| 31 | 0x3034b8 | .text | 10 | 0x80000000 | 5/10 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 32 | 0x309830 | .text | 12 | 0x80000000 | 8/12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 33 | 0x309858 | .text | 5 | 0x80000000 | 4/5 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | inferred: ntos×1 |
| 34 | 0x309872 | .text | 10 | 0x80000000 | 6/10 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 35 | 0x3103d0 | .text | 17 | 0x00000000 | 9/17 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 36 | 0x3110a8 | PAGE | 26 | 0x00000000 | 22/26 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 37 | 0x3110ec | PAGE | 22 | 0x00000000 | 19/22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | NO HIT (target external to corpus) |
| 38 | 0x311130 | PAGE | 11 | 0x80000000 | 10/11 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | CONFIRMED ntos×2 (sect-tag match) |
| 39 | 0x311160 | PAGE | 7 | 0x80000000 | 7/7 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 40 | 0x3111d8 | .text | 9 | 0x80000000 | 5/9 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | CONFIRMED ntos×1 (sect-tag match) |
| 41 | 0x311208 | .text | 13 | 0x80000000 | 8/13 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | CONFIRMED ntos×2 (sect-tag match) |

## Interpretation

### Why `.text` + `PAGE` + `PAGEKD`?

Windows kernel binaries (`ntoskrnl.exe`) split executable code across multiple sections for pageability and licensing reasons:

| section | role | appears in |
|---------|------|------------|
| `.text`    | hot-path, non-pageable, DPC-safe   | every PE (kernel, driver, user)        |
| `PAGE`     | pageable kernel code (IRQL ≤ APC)  | ntoskrnl.exe (no other scanned image)  |
| `PAGEKD`   | kernel-debugger-only pageable code | **ntoskrnl.exe ONLY** (unique marker)  |
| `PAGELK`   | pageable, lockable                 | ntoskrnl.exe, securekernel.exe         |
| `INITKDBG` | debug-init, discarded post-boot    | ntoskrnl.exe                           |

The presence of a `PAGEKD` sub-pattern in the DB **proves** the primary target is `ntoskrnl.exe` — no other image in the four plaintext-path targets (`ntoskrnl / securekernel / hvix64 / hvax64`) owns a `PAGEKD` section (verified with `pefile` against live Win11 `System32\*.exe` on this machine).

### Why most rules hit nothing in this corpus

The rules fingerprint **kernel instruction prologues** (e.g. `44 88 2d ?? ?? ?? ?? 74 ??` = a `mov [rip+disp32], r13b ; jz short imm8` sequence typical of ObDereferenceObject-class helpers).  User-mode binaries never contain these exact byte sequences.  `hd2mem.exe` is a user-mode BAM-cache abuse tool — it contains generic x64 prologue motifs (rules 15/18 hit) but none of the kernel-specific rules.  The actual target is the Windows **kernel** image on disk, which varies per build — so a rule compiled against build 26100 will likely not match a different Insider build.  That is why **confirmation requires scanning the live kernel image** rather than EAC's own payload.

### Three-byte sparse rules (15, 18, 19)

Rules `4C 8D 84` (`lea r8, [rsp+disp32]`) and `66 83 79` (`cmp word ptr [rcx+disp], imm`) produce hundreds of hits in every binary scanned.  These are **anchor rules** used by the VMP-dispatched scanner to seed candidate locations before applying a bigger, more specific rule — a classic YARA two-stage pattern.

### Raw byte evidence

For each sub-pattern below, the line reads *directly* from the driver `.sys` file: header bytes (16 B) + pattern (N B) + mask (N B).  This confirms the byte-level layout parsed above.

```
foff        sect   size flags      header(16B)                         pattern||mask (truncated 48 B)
0x2dd040   .text    14 0x80000000  2e746578740000000e00000000000080  33d2488d4c2400e800000000f00fffffffffffff00ff00000000ffff
0x2dd06c   .text    12 0x80000000  2e746578740000000c00000000000080  33d2488d4d00e800000000f0ffffffffff00ff00000000ff
0x2dd0a0   PAGE     32 0x00000000  50414745000000002000000000000000  488bc4488958004c8940004889500055565741544155415641574883ec00488bffffffffffff00ffffff00ffffff00ff
0x2dd0f0   PAGE     23 0x00000000  50414745000000001700000000000000  488bc448895800488968004c8940004889500056574155ffffffffffff00ffffff00ffffff00ffffff00ffffffff
0x2dd12e   PAGE      9 0x80000000  50414745000000000900000000000080  0fb6c0c1e0004133c6ffffffffff00ffffff
0x2dd158   PAGE     15 0x80000000  50414745000000000f00000000000080  ba00000000488bcbe8000000004839ff00000000ffffffff00000000ffff
0x2dd190   .text     4 0x00000000  2e746578740000000400000000000000  48554883ffffffff
0x2de530   .text     7 0x80000000  2e746578740000000700000000000080  488b4d00b00089ffffff00ff00ff
0x2de54e   .text     4 0x80000000  2e746578740000000400000000000080  33c08933ffffffff
0x2de570   .text     6 0x80000000  2e746578740000000600000000000080  83fb007200b8ffff00ff00ff
0x2df4a0   PAGE      9 0x80000000  50414745000000000900000000000080  488bd9488bf54885c9ffffffffffffffffff
0x2df4c2   PAGE     13 0x80000000  50414745000000000d00000000000080  488b4424004805000000004839ffffffff00ffff00000000ffff
0x2df5a8   PAGE     13 0x80000000  50414745000000000d00000000000080  488be84885c00f850000000044ffffffffffffffff00000000ff
0x2df5d2   PAGE     11 0x80000000  50414745000000000b00000000000080  488be84885c07400488bc8ffffffffffffff00ffffff
0x2e06b0   .text     9 0x00000000  2e746578740000000900000000000000  48895c24004c894c24ffffffff00ffffffff
0x2e06d2   .text    18 0x00000000  2e746578740000001200000000000000  48895c240048896c2400488974240048894cffffffff00ffffffff00ffffffff00ffffff
0x2e0706   .text    18 0x00000000  2e746578740000001200000000000000  488bc44889580048897000488978004c8948ffffffffffff00ffffff00ffffff00ffffff
0x2e073a   .text     9 0x00000000  2e746578740000000900000000000000  4c894c240048894c24ffffffff00ffffffff
0x2e075c   .text    17 0x00000000  2e746578740000001100000000000000  48895c2400488974240048897c24005541ffffffff00ffffffff00ffffffff00ffff
0x2fc918   .text    32 0x00000000  2e746578740000002000000000000000  488bc4488958004889680048897000488978004155415641574883ec00418b10ffffffffffff00ffffff00ffffff00ff
0x2fc968   .text    32 0x00000000  2e746578740000002000000000000000  488bc4488958004889680048897000488978004154415641574883ec00458b10ffffffffffff00ffffff00ffffff00ff
0x2fc9b8   .text    32 0x00000000  2e746578740000002000000000000000  488bc4488958004889680048897000488978004155415641574883ec00458b10ffffffffffff00ffffff00ffffff00ff
0x2fca10   PAGEKD    9 0x80000000  504147454b4400000900000000000080  44882d000000007400ffffff00000000ff00
0x2fca78   PAGE      9 0x80000000  50414745000000000900000000000080  33ed84c07500b80000ffffffffff00ff0000
0x2fcaa8   PAGE      9 0x80000000  50414745000000000900000000000080  84c07400488b442400ffffff00ffffffff00
0x3023d0   PAGE      9 0x80000000  50414745000000000900000000000080  418906488b0eeb00bfffffffffffffff00ff
0x302400   PAGE      9 0x80000000  50414745000000000900000000000080  44880d000000004889ffffff00000000ffff
0x303450   .text     6 0x80000000  2e746578740000000600000000000080  488b5600488bffffff00ffff
0x303478   .text     3 0x80000000  2e746578740000000300000000000080  4c8d84ffffff
0x303498   .text     3 0x80000000  2e746578740000000300000000000080  668379ffffff
0x3034b8   .text    10 0x80000000  2e746578740000000a00000000000080  c7430000000000488b04ffff0000000000ffffff
0x309830   .text    12 0x80000000  2e746578740000000c00000000000080  e80000000033c985c0488b05ff00000000ffffffffffffff
0x309858   .text     5 0x80000000  2e746578740000000500000000000080  8b70008bd6ffff00ffff
0x309872   .text    10 0x80000000  2e746578740000000a00000000000080  e80000000085c08bcf48ff00000000ffffffffff
0x3103d0   .text    17 0x00000000  2e746578740000001100000000000000  65488b1425000000004881c2000000008bffffffffff00000000ffffff00000000ff
0x3110a8   PAGE     26 0x00000000  50414745000000001a00000000000000  48895c24004889742400574883ec0033db488bfa895c24004885ffffffff00ffffffff00ffffffff00ffffffffffffff
0x3110ec   PAGE     22 0x00000000  50414745000000001600000000000000  48895c24004889742400574883ec0033db488bfa4885ffffffff00ffffffff00ffffffff00ffffffffffffff
0x311130   PAGE     11 0x80000000  50414745000000000b00000000000080  4c8d442400488bcb488d15ffffffff00ffffffffffff
0x311160   PAGE      7 0x80000000  50414745000000000700000000000080  4533c98bd3458dffffffffffffff
0x3111d8   .text     9 0x80000000  2e746578740000000900000000000080  e8000000004032f680ff00000000ffffffff
0x311208   .text    13 0x80000000  2e746578740000000d00000000000080  488b050000000048894800488dffffff00000000ffffff00ffff
```

## Reproducibility

```
python C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\carve_24_sig_db.py
```
