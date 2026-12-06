# driver TLV 2-deep reverse caller graph (Stage 47)

Image: `EasyAntiCheat_EOS.sys` (AMD64, base `0x140000000`)  
Serializers: 13 (Stage 17 / Stage 30)  
Function map: 4525 fns merged from RUNTIME_FUNCTIONS_driver.txt  
Detection corpus: 11 DETECTION_* files, 564 driver VAs, 52 unique enclosing fn-starts

## Method

1. One-shot bulk scan of the driver image to build three indexes: every `E8 rel32` call target, every qword in `.rdata`/`.data` pointing into the image, every 32-bit RVA in `.rdata`/`.pdata`/`.data` pointing into the image.

2. **Depth 1 (per serializer).** For each of the 13 serializer VAs: collect its direct E8 call sites, plus any qword / RVA data refs.  Each E8 site's enclosing fn (via RUNTIME_FUNCTIONS) is a depth-1 fn.  Data refs are recorded for context but NOT folded into the depth-1 fn set - they indicate indirect dispatch tables, not code callers.

3. **Depth 2 (per depth-1 fn).** For each depth-1 fn start, look up the E8 index with the fn start as the target, plus RIP-relative reads of any pointer slot in .rdata/.data whose value is the fn start.  Every caller's enclosing fn is a depth-2 fn.

4. **Detection overlap.** Two tests: (a) exact fn-start match between a depth-2 fn and the enclosing-fn-start of any detection VA, (b) a detection VA lies inside the depth-2 fn body.  Any depth-2 fn that passes either test is a detection-origin candidate for the serializer upstream.

## Architectural finding

Every one of the 13 serializers has **exactly one** direct E8 caller - its "producer wrapper" fn.  None of those 11 distinct wrapper fns is reached by a direct `E8 rel32` call anywhere in the image; nor by `E9/EB jmp`; nor by `FF 15 call [rip+disp]` or `lea reg, [rip+disp]` with disp == fn VA; nor by any resolvable `call qword ptr [slot]` where the slot contains the fn VA (only 1 wrapper, `0x140002190`, even has a `.rdata` slot holding its address, and no exec-section RIP-rel read of that slot exists).  Reaching the wrappers requires computed indirect dispatch anchored by the TLV type table at `0x1402CF710` (the one the master dispatcher `0x1400055D0` indexes).  This matches the independent Stage 22 finding in `DRIVER_TLV_CONSUMER_MAP.md`: *"direct triggers... that count is zero for every producer, because producers are reached only through function-pointer tables (vtables / dispatch arrays)."*

Consequence: the formal "depth-2 fn via E8" count is **0**.  The depth-2 trigger linkage therefore does NOT exist statically; the detection -> serializer wiring is resolved at run time by the indirect dispatch inside the obfuscated kernel-callback / IOCTL path.

For architectural completeness this report additionally records which **depth-1** wrapper fns themselves overlap with the detection VA corpus (see `## Depth-1 fns overlapping detection VA set` below).  These are the sites where the wrapper and the detection are co-located in the same fn.

## Summary counts

- depth-1 unique fns: **11**
- depth-2 unique fns: **0**
- depth-2 fns overlapping a detection VA: **0**
- serializer -> depth-2-fn detection bindings (rows): **0**
- unique detection categories linked via depth-2: **0**

## Per-serializer 2-deep caller graph

### Serializer `0x140004ed0` (class_id `0x176`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140005060` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004830` (class_id `0x153`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140004a60` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004b00` (class_id `0x157`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140004be0` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004610` (class_id `0x173`)
- direct E8 depth-1 call sites: 0
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 0
- *(no direct callers - purely indirect dispatch)*

### Serializer `0x140001f00` (class_id `0x147`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140001ff0` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140002080` (class_id `0x158`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140002190` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140005150` (class_id `0x151`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x1400052a0` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004300` (class_id `0x131`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140004550` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004280` (class_id `0x165`)
- direct E8 depth-1 call sites: 2
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140065831` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004720` (class_id `0x120`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x1400047d0` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x1400010a0` (class_id `0x17a`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140001150` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

### Serializer `0x140004c90` (class_id `0x169`)
- direct E8 depth-1 call sites: 0
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 0
- *(no direct callers - purely indirect dispatch)*

### Serializer `0x140004d70` (class_id `0x14e`)
- direct E8 depth-1 call sites: 1
- qword data refs: 0
- RVA data refs: 0
- depth-1 enclosing fns: 1
- depth-2 fns (total, with duplicates across d1): 0

- depth-1 fn `0x140004e40` (E8 callers: 0, depth-2 fns: 0)
  - *(no E8 depth-2 callers - fn start never E8'd; callable only indirectly)*

## Depth-2 fns overlapping detection VA set

*(none)*

## Depth-1 fns overlapping detection VA set (supplementary)

Depth-2 is formally empty (see architectural finding).  These rows are therefore the **closest statically resolvable** detection-site -> serializer bindings: cases where the depth-1 producer wrapper fn itself contains or is a detection VA.

| serializer_va | serializer_cid | depth1_fn | category | detection_va |
|---|---|---|---|---|
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_CATEGORY_TO_EVENT | `0x140065832` |
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_CATEGORY_TO_EVENT | `0x14006583e` |
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_CATEGORY_TO_EVENT | `0x140065844` |
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_window_mutex_blacklist | `0x140065832` |
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_window_mutex_blacklist | `0x14006583e` |
| `0x140004280` | `0x165` | `0x140065831` | DETECTION_window_mutex_blacklist | `0x140065844` |

*rows emitted: 6*

## Special chase: serializer `0x140004ed0` (class_id `0x176`, IntegrityReport) -> module_sig_verify category

No depth-2 fn reached from serializer `0x140004ed0` overlaps the `DETECTION_module_sig_verify` driver VA set.

### Diagnostic - all depth-1/depth-2 fns of serializer `0x140004ed0`

- depth-1 fn `0x140005060` (depth-2 fns: 0): -

### `DETECTION_module_sig_verify` driver fn-starts

`0x14001f28f`, `0x1400438f0`, `0x140416f1d`, `0x140417206`, `0x140417dc3`

## Caveats

- Depth-2 is strictly E8 (direct) call to the depth-1 fn start.  Indirect dispatch (vtable, jmp table) is not unrolled here; the per-serializer data-ref counts flag it.
- `enclosing_fn` resolution is based on merged RUNTIME_FUNCTIONS extents.  VAs between functions (padding) resolve to no fn and are dropped.
- A depth-2 fn body-hit against a detection category means a VA quoted anywhere in that category's dossier happens to fall within the function's byte extent.  That is strong evidence of the caller being a detection site but is not proof of semantic linkage; manual inspection of the depth-2 fn is still required.
- The detection VA corpus is harvested text-wise from every `DETECTION_*.md` file.  VAs that appear in the dossier as incidental mentions (e.g. inside a disassembly snippet whose primary subject is a different VA) are included.  This is deliberately inclusive.
