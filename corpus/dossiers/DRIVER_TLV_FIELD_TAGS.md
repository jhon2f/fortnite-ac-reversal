# driver TLV Field-Tag Catalog (Stage 25)

Image: `EasyAntiCheat_EOS.sys` (AMD64, base `0x140000000`)  
Dispatch table: `0x1402cf710` (23 rows x 0x3C = 115 class_ids)  
Dispatch helper: `0x1400055d0`  
Range of class_ids: `0x11f` .. `0x196` (dec 287 .. 406)  
Serializer entry points (Stage 17): 13  
Non-serializer class_ids (candidate field tags): 102  

## Finding (negative result)

After bounding each of the 13 serializer functions to its exact `RUNTIME_FUNCTION` size (prolog through final `ret`) and scanning for FOUR inline-immediate instruction shapes (`cmp r/m, imm32`, `mov reg, imm32`, `mov [mem], imm32`, `push imm32`) with immediates filtered to the class_id range `[0x11F, 0x196]` AND the known class_id set, we find **ZERO hits across all 13 serializers**. The task's hypothesis that the 102 non-serializer class_ids are inline field tags consumed inside the 13 serializers is **refuted** by the disassembly.

What the 13 serializers actually do (see `0x140004ED0` as canonical example):

1. Accept parameters in rcx (object*), edx, r8d, r9 (raw payload ptrs / sub-ids) plus stack slots.
2. Call the dispatch helper `0x1400055D0` with `edx = own_cid` (header check / class acknowledgement).
3. Repeatedly call per-type TLV emit helpers (`0x1400054A0` for u32-like fields, `0x1400053F0` for optional null-id fields, `0x140006010` / `0x140006600` for blob/string fields) passing `ecx = field_tag_or_subid` taken FROM A CALLER REGISTER, not from an inline immediate inside the serializer.

Implication: the 102 non-serializer class_ids are **not** literal-in-serializer field tags. They are more likely one of:

- Sub-ids that the serializer's CALLER passes in (the caller site has them inline; the serializer is generic).
- Entries of a different enum space (sub-type codes consumed by the TLV emit helpers `0x1400054A0` / `0x1400053F0` themselves via their own small tables).
- Marshalling-only metadata: the `flag_a` / `flag_b` bytes in each row of the dispatch table (variable 0..3) likely select a payload shape, not a serializer entry point.

Previous Stage 17 artifact `DRIVER_TLV_CLASSES_119.md` showed only 13 of the 115 class_ids are dispatched by any `mov edx, cid ; call 0x1400055D0` site. The present pass confirms the other 102 are also not consumed inline as cmp / mov / push immediates inside those 13 bodies. Resolving the 102 therefore requires tracing CALLERS of the 13 serializers (Stage 26 territory) or disassembling the TLV emit helpers to find whether those helpers themselves check `ecx` against a sub-id table.

## Method

For each of the 13 known serializer functions, capstone-disasm up to `0x400` bytes starting at the serializer's prolog and look for two instruction forms whose 32-bit immediate falls inside the class_id range and matches one of the 115 known class_ids:

- `cmp reg/mem, imm32` - sub-type dispatch inside the serializer (the serializer walks an input structure and compares a type field against the expected tag before writing the field body).
- `mov reg, imm32` - tag write (the serializer loads the tag constant into a register before calling the TLV emit helper to write the field header into the output buffer).

The first `mov edx, <own_class_id>` in each serializer is elided because it is the dispatch-helper preamble already attributed to the serializer's own class_id by Stage 17.

## Summary counts

- serializers analyzed: 13
- cmp tag-sites found (matching a known class_id in range): 0
- mov tag-writes found (matching a known class_id in range): 0
- memory-store tag-writes `mov [mem], imm32` found: 0
- push imm32 tag-passes found: 0
- unique field tags referenced in use: 0
- class_ids classified serializer: 13
- class_ids classified field-tag-single: 0
- class_ids classified field-tag-common: 0
- class_ids with no observed use (unused): 102

## Full classification (115 class_ids)

| class_id | flag_a | flag_b | class |  used by |
|---:|---:|---:|---|---|
| `0x11f` | 2 | 0 | unused | - |
| `0x120` | 2 | 0 | serializer | self @ `0x140004720` |
| `0x121` | 1 | 0 | unused | - |
| `0x122` | 2 | 0 | unused | - |
| `0x124` | 1 | 0 | unused | - |
| `0x125` | 1 | 0 | unused | - |
| `0x126` | 1 | 0 | unused | - |
| `0x127` | 1 | 0 | unused | - |
| `0x128` | 1 | 0 | unused | - |
| `0x129` | 1 | 0 | unused | - |
| `0x12a` | 1 | 0 | unused | - |
| `0x12b` | 1 | 0 | unused | - |
| `0x12c` | 1 | 0 | unused | - |
| `0x12d` | 1 | 0 | unused | - |
| `0x12e` | 1 | 0 | unused | - |
| `0x12f` | 2 | 0 | unused | - |
| `0x130` | 1 | 0 | unused | - |
| `0x131` | 1 | 1 | serializer | self @ `0x140004300` |
| `0x132` | 1 | 0 | unused | - |
| `0x133` | 2 | 0 | unused | - |
| `0x134` | 2 | 0 | unused | - |
| `0x135` | 2 | 0 | unused | - |
| `0x136` | 2 | 0 | unused | - |
| `0x137` | 2 | 0 | unused | - |
| `0x138` | 2 | 0 | unused | - |
| `0x139` | 1 | 0 | unused | - |
| `0x13a` | 1 | 0 | unused | - |
| `0x13b` | 1 | 0 | unused | - |
| `0x13c` | 1 | 0 | unused | - |
| `0x13d` | 1 | 0 | unused | - |
| `0x13e` | 1 | 0 | unused | - |
| `0x13f` | 1 | 0 | unused | - |
| `0x140` | 1 | 0 | unused | - |
| `0x141` | 0 | 0 | unused | - |
| `0x142` | 0 | 0 | unused | - |
| `0x143` | 0 | 0 | unused | - |
| `0x144` | 0 | 0 | unused | - |
| `0x145` | 0 | 0 | unused | - |
| `0x146` | 0 | 0 | unused | - |
| `0x147` | 2 | 0 | serializer | self @ `0x140001f00` |
| `0x148` | 2 | 0 | unused | - |
| `0x149` | 3 | 0 | unused | - |
| `0x14a` | 2 | 0 | unused | - |
| `0x14b` | 2 | 0 | unused | - |
| `0x14c` | 2 | 0 | unused | - |
| `0x14d` | 3 | 0 | unused | - |
| `0x14e` | 2 | 0 | serializer | self @ `0x140004d70` |
| `0x14f` | 2 | 0 | unused | - |
| `0x150` | 2 | 0 | unused | - |
| `0x151` | 2 | 0 | serializer | self @ `0x140005150` |
| `0x152` | 2 | 0 | unused | - |
| `0x153` | 1 | 0 | serializer | self @ `0x140004830` |
| `0x154` | 1 | 0 | unused | - |
| `0x155` | 1 | 0 | unused | - |
| `0x156` | 1 | 0 | unused | - |
| `0x157` | 1 | 1 | serializer | self @ `0x140004b00` |
| `0x158` | 1 | 0 | serializer | self @ `0x140002080` |
| `0x159` | 1 | 0 | unused | - |
| `0x15b` | 1 | 1 | unused | - |
| `0x15c` | 1 | 0 | unused | - |
| `0x15d` | 1 | 0 | unused | - |
| `0x15e` | 1 | 0 | unused | - |
| `0x160` | 2 | 0 | unused | - |
| `0x161` | 0 | 1 | unused | - |
| `0x162` | 1 | 0 | unused | - |
| `0x163` | 1 | 0 | unused | - |
| `0x164` | 1 | 0 | unused | - |
| `0x165` | 1 | 0 | serializer | self @ `0x140004280` |
| `0x167` | 0 | 1 | unused | - |
| `0x168` | 1 | 0 | unused | - |
| `0x169` | 1 | 0 | serializer | self @ `0x140004c90` |
| `0x16a` | 1 | 0 | unused | - |
| `0x16b` | 1 | 0 | unused | - |
| `0x16c` | 1 | 0 | unused | - |
| `0x16d` | 1 | 0 | unused | - |
| `0x16e` | 1 | 0 | unused | - |
| `0x16f` | 1 | 0 | unused | - |
| `0x170` | 1 | 0 | unused | - |
| `0x171` | 1 | 0 | unused | - |
| `0x172` | 1 | 0 | unused | - |
| `0x173` | 1 | 0 | serializer | self @ `0x140004610` |
| `0x174` | 1 | 0 | unused | - |
| `0x176` | 2 | 1 | serializer | self @ `0x140004ed0` |
| `0x177` | 1 | 0 | unused | - |
| `0x178` | 0 | 0 | unused | - |
| `0x179` | 0 | 0 | unused | - |
| `0x17a` | 0 | 0 | serializer | self @ `0x1400010a0` |
| `0x17b` | 0 | 0 | unused | - |
| `0x17c` | 0 | 0 | unused | - |
| `0x17d` | 0 | 0 | unused | - |
| `0x17e` | 0 | 0 | unused | - |
| `0x17f` | 1 | 0 | unused | - |
| `0x180` | 1 | 0 | unused | - |
| `0x181` | 0 | 0 | unused | - |
| `0x182` | 1 | 0 | unused | - |
| `0x183` | 1 | 0 | unused | - |
| `0x184` | 3 | 0 | unused | - |
| `0x185` | 2 | 0 | unused | - |
| `0x186` | 0 | 1 | unused | - |
| `0x187` | 1 | 0 | unused | - |
| `0x188` | 1 | 0 | unused | - |
| `0x189` | 1 | 0 | unused | - |
| `0x18a` | 0 | 0 | unused | - |
| `0x18b` | 1 | 0 | unused | - |
| `0x18c` | 1 | 0 | unused | - |
| `0x18d` | 1 | 0 | unused | - |
| `0x18e` | 0 | 0 | unused | - |
| `0x18f` | 1 | 0 | unused | - |
| `0x190` | 1 | 0 | unused | - |
| `0x191` | 1 | 1 | unused | - |
| `0x192` | 3 | 0 | unused | - |
| `0x193` | 1 | 0 | unused | - |
| `0x194` | 1 | 0 | unused | - |
| `0x195` | 3 | 0 | unused | - |
| `0x196` | 1 | 0 | unused | - |

## Per-serializer field-tag usage

Each sub-section lists the field tags observed inside the serializer, separated into `cmp` (dispatch) and `mov` (write) uses, with instruction addresses.

### Serializer `0x140004ed0` - class `0x176` (integrity report / scan result (anchor serializer @0x140004EF0))

- fn_size walked: 0x189 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004830` - class `0x153`

- fn_size walked: 0x14f bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004b00` - class `0x157`

- fn_size walked: 0xdc bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004610` - class `0x173`

- fn_size walked: 0x107 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140001f00` - class `0x147` (small event (4 call sites, low complexity))

- fn_size walked: 0xea bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140002080` - class `0x158`

- fn_size walked: 0x101 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140005150` - class `0x151`

- fn_size walked: 0x147 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004300` - class `0x131` (larger event (8 call sites in first 0x100 bytes))

- fn_size walked: 0x150 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004280` - class `0x165` (smallest serializer (0x70 pdata))

- fn_size walked: 0x70 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004720` - class `0x120` (minimal event (first class_id in range))

- fn_size walked: 0xa3 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x1400010a0` - class `0x17a` (paired with 0x120 - same 0xA3 pdata size)

- fn_size walked: 0xa3 bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004c90` - class `0x169`

- fn_size walked: 0xdf bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

### Serializer `0x140004d70` - class `0x14e`

- fn_size walked: 0xcb bytes (from RUNTIME_FUNCTION)
- cmp field-tags (0): (none)
- mov field-tags (0): (none)
- memstore field-tags (0): (none)
- push field-tags (0): (none)

## Field-tag reverse index

For each field tag actually observed in a serializer body, list the serializers that consume it.

| tag | n_serializers | serializers | op mix |
|---:|---:|---|---|

## Suspected field semantics by propagation

The 0x176 serializer at `0x140004ED0` is the anchor 'integrity report' message (see ANCHORS_DEEP_PROSE.md). Any field tag used exclusively by that serializer is a candidate 'integrity-report-field'; any tag shared with other serializers is a common field type (timestamp / pid / tid / etc.).

- tags consumed by 0x176 serializer (0): (none)

| tag | role |
|---:|---|

## Caveats

- We disassemble a fixed `0x400`-byte window from each serializer's prolog. Serializers larger than this window (e.g. class 0x176 pdata size 0x189) are fully covered because the window is larger than the biggest serializer in Stage 17 (0x189 bytes).
- Fall-through from a serializer into the next function is guarded by the class_id range check [0x11F, 0x196] + the 'must be a known class_id' filter, so noise immediates like ASCII `.rsrc` tag '0x132' only count if they really are class_ids and really appear in a cmp/mov with an immediate.
- A `mov edx, <own_cid>` at the dispatch helper preamble is elided; subsequent `mov edx, own_cid` (if any) would still count. In the table body we show the serializer's own tag under `class = serializer` without expecting it to re-appear in the per-serializer usage list.
- Only two instruction shapes are matched. Tag-write paths that stream the tag via memory (`mov [rcx+off], imm32`) are captured by the `mov ... imm32` branch only when the destination is a register. Memory-store tag emit would require a separate pass - call that out as a known undercount if the mov-tag-writes count looks low.
