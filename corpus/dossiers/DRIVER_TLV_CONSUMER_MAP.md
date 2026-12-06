# driver TLV serializer consumer map (Stage 22)

PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`  
Image base: `0x140000000`  
Dispatcher: `0x1400055d0`  
Known class_ids (13): `0x120`, `0x131`, `0x147`, `0x14e`, `0x151`, `0x153`, `0x157`, `0x158`, `0x165`, `0x169`, `0x173`, `0x176`, `0x17a`

## 0. Methodology

1. Byte-grep `.text` for `BA <cid:4> E8 <rel32>` where cid is one of the 13 known serializer class_ids and the call target equals the dispatcher VA `0x1400055D0`.  All 13 class_ids are >= 0x120 so the short `B2 imm8` encoding is structurally impossible.
2. Each enclosing function (via `pefile` `DIRECTORY_ENTRY_EXCEPTION` / RUNTIME_FUNCTION table) is classified as the class-`cid` serializer.
3. For every serializer we byte-scan `.text` for `E8 rel32` edges targeting it - those are the TLV MESSAGE PRODUCERS.
4. For every producer we repeat the E8 back-scan - the resulting sites are the DIRECT DETECTION TRIGGERS.
5. Each VA in {call-site, serializer, producer, producer-caller} is cross-referenced against the 442-VA detection universe aggregated from `EAC_COMPLETE_DETECTION_MAP.md` and 13 `DETECTION_*.md` dossiers.
6. Each serializer's first `0x200` bytes is disassembled with capstone and all stores of the form `mov [rcx|rdi|rbx+off], <src>` are projected into a byte-verified C-struct skeleton.

## 1. Dispatcher call sites (serializer -> dispatcher)

| # | call_site_va | class_id | serializer_fn | anchor_match | producer_direct_callers | detection_cats_at_site | detection_cats_at_serializer |
|---:|---|---|---|---|---:|---|---|
| 0 | `0x1400010bf` | `0x17a` | `0x1400010a0` | OK | 1 | CATEGORY_TO_EVENT, ioctl_semantics | CATEGORY_TO_EVENT, ioctl_semantics |
| 1 | `0x140001f25` | `0x147` | `0x140001f00` | OK | 1 | - | - |
| 2 | `0x1400020d2` | `0x158` | `0x140002080` | OK | 1 | - | - |
| 3 | `0x140004290` | `0x165` | `0x140004280` | OK | 2 | - | - |
| 4 | `0x140004340` | `0x131` | `0x140004300` | OK | 1 | - | - |
| 5 | `0x14000464c` | `0x173` | `0x140004610` | OK | 0 | - | - |
| 6 | `0x14000473f` | `0x120` | `0x140004720` | OK | 1 | - | - |
| 7 | `0x14000487b` | `0x153` | `0x140004830` | OK | 1 | - | - |
| 8 | `0x140004b1a` | `0x157` | `0x140004b00` | OK | 1 | - | - |
| 9 | `0x140004cc2` | `0x169` | `0x140004c90` | OK | 0 | - | - |
| 10 | `0x140004d99` | `0x14e` | `0x140004d70` | OK | 1 | - | - |
| 11 | `0x140004f3e` | `0x176` | `0x140004ed0` | OK | 1 | - | - |
| 12 | `0x140005188` | `0x151` | `0x140005150` | OK | 1 | - | - |

## 2. Producers and detection trigger sites

A *producer* is any function that directly `E8`-calls one of the 13 serializers.  A *direct trigger* would be any function that directly `E8`-calls a producer -- in this driver that count is **zero** for every producer, because producers are reached only through function-pointer tables (vtables / dispatch arrays).  The *indirect refs* column records every `qword` occurrence of the producer VA in a mapped section.

| # | producer_fn | serializers_called | edges_to_serializer | direct_e8_triggers | indirect_qword_refs | detection_categories |
|---:|---|---|---:|---:|---:|---|
| 0 | `0x140001150` | `0x1400010a0` | 1 | 0 | 1 | CATEGORY_TO_EVENT, file_path_blacklist, ioctl_semantics |
| 1 | `0x140001ff0` | `0x140001f00` | 1 | 0 | 39 | file_path_blacklist |
| 2 | `0x140002190` | `0x140002080` | 1 | 0 | 2 | file_path_blacklist |
| 3 | `0x140004550` | `0x140004300` | 1 | 0 | 2 | - |
| 4 | `0x1400047d0` | `0x140004720` | 1 | 0 | 2 | - |
| 5 | `0x140004a60` | `0x140004830` | 1 | 0 | 1 | - |
| 6 | `0x140004be0` | `0x140004b00` | 1 | 0 | 1 | - |
| 7 | `0x140004e40` | `0x140004d70` | 1 | 0 | 2 | - |
| 8 | `0x140005060` | `0x140004ed0` | 1 | 0 | 1 | - |
| 9 | `0x1400052a0` | `0x140005150` | 1 | 0 | 1 | - |
| 10 | `0x140065831` | `0x140004280` | 2 | 0 | 1 | CATEGORY_TO_EVENT, window_mutex_blacklist |

## 3. Indirect (function-pointer table) references

### serializer `0x1400010a0` (4 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402774e6` | `.text` | rva32 | - |
| `0x14179c504` | `` | rva32 | - |
| `0x14179c510` | `` | rva32 | - |
| `0x142c4600c` | `.pdata` | rva32 | - |

### producer `0x140001150` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46018` | `.pdata` | rva32 | - |

### serializer `0x140001f00` (54 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x14027dad7` | `.rdata` | rva32 | - |
| `0x14027dc57` | `.rdata` | rva32 | - |
| `0x1402971fd` | `.rdata` | rva32 | - |
| `0x14029720c` | `.rdata` | rva32 | - |
| `0x1402d02f3` | `.rdata` | rva32 | - |
| `0x1402d03a7` | `.rdata` | rva32 | - |
| `0x1402d1273` | `.rdata` | rva32 | - |
| `0x1402db32b` | `.rdata` | rva32 | - |
| `0x1402e189b` | `.rdata` | rva32 | - |
| `0x1402f68af` | `.rdata` | rva32 | - |
| `0x1404dd119` | `` | rva32 | - |
| `0x1405de8f7` | `` | rva32 | - |
| `0x1405e03b0` | `` | rva32 | - |
| `0x14076a776` | `` | rva32 | - |
| `0x14076b4f6` | `` | rva32 | - |
| `0x140770888` | `` | rva32 | - |
| `0x140d16a29` | `` | rva32 | - |
| `0x140eb767b` | `` | rva32 | - |
| `0x140ee4648` | `` | rva32 | - |
| `0x140f37c27` | `` | rva32 | - |
| `0x140fe858e` | `` | rva32 | - |
| `0x140ff012f` | `` | rva32 | - |
| `0x1411320e1` | `` | rva32 | - |
| `0x1411332c3` | `` | rva32 | - |
| `0x1413adc01` | `` | rva32 | - |
| `0x1413aedfb` | `` | rva32 | - |
| `0x1413e86bd` | `` | rva32 | - |
| `0x1413e883a` | `` | rva32 | - |
| `0x14152f586` | `` | rva32 | - |
| `0x141530d90` | `` | rva32 | - |
| `0x14167b185` | `` | rva32 | - |
| `0x14167cda4` | `` | rva32 | - |
| `0x1419c858f` | `` | rva32 | - |
| `0x1419d565d` | `` | rva32 | - |
| `0x141b5e516` | `` | rva32 | - |
| `0x141b5f83c` | `` | rva32 | - |
| `0x141bbfbba` | `` | rva32 | - |
| `0x141bfc144` | `` | rva32 | - |
| `0x141c193f1` | `` | rva32 | - |
| `0x141c987df` | `` | rva32 | - |
| `0x141c99814` | `` | rva32 | - |
| `0x1420dae25` | `` | rva32 | - |
| `0x14213d5a3` | `` | rva32 | - |
| `0x1423d16b3` | `` | rva32 | - |
| `0x1423d2bcc` | `` | rva32 | - |
| `0x14258f4f1` | `` | rva32 | - |
| `0x142590e23` | `` | rva32 | - |
| `0x14278492a` | `` | rva32 | - |
| `0x142785f47` | `` | rva32 | - |
| `0x14281c0e5` | `` | rva32 | - |
| `0x142a44e3c` | `` | rva32 | - |
| `0x142a46666` | `` | rva32 | - |
| `0x142c18395` | `` | rva32 | - |
| `0x142c460cc` | `.pdata` | rva32 | - |

### producer `0x140001ff0` (39 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x140673003` | `` | rva32 | - |
| `0x14084518e` | `` | rva32 | - |
| `0x1409b5778` | `` | rva32 | - |
| `0x140a4d492` | `` | rva32 | - |
| `0x140b31b94` | `` | rva32 | - |
| `0x140caded1` | `` | rva32 | - |
| `0x140cf8566` | `` | rva32 | - |
| `0x140dcefb9` | `` | rva32 | - |
| `0x140dcf89b` | `` | rva32 | - |
| `0x140f4d219` | `` | rva32 | - |
| `0x141090637` | `` | rva32 | - |
| `0x141169df7` | `` | rva32 | - |
| `0x14124b77f` | `` | rva32 | - |
| `0x141280e54` | `` | rva32 | - |
| `0x141701c01` | `` | rva32 | - |
| `0x1417cb738` | `` | rva32 | - |
| `0x141939ec2` | `` | rva32 | - |
| `0x1419cd8e6` | `` | rva32 | - |
| `0x1419ce1ff` | `` | rva32 | - |
| `0x1419e7c49` | `` | rva32 | - |
| `0x141b7aed4` | `` | rva32 | - |
| `0x141d9a64d` | `` | rva32 | - |
| `0x141db187b` | `` | rva32 | - |
| `0x141dca5f0` | `` | rva32 | - |
| `0x141e18696` | `` | rva32 | - |
| `0x141ec3bd9` | `` | rva32 | - |
| `0x142136e91` | `` | rva32 | - |
| `0x14224469c` | `` | rva32 | - |
| `0x1422452fd` | `` | rva32 | - |
| `0x142328ea6` | `` | rva32 | - |
| `0x1423c4ee3` | `` | rva32 | - |
| `0x14274de42` | `` | rva32 | - |
| `0x14274e878` | `` | rva32 | - |
| `0x142752e89` | `` | rva32 | - |
| `0x1427fec5b` | `` | rva32 | - |
| `0x14281e8a8` | `` | rva32 | - |
| `0x142884bb2` | `` | rva32 | - |
| `0x1428e414e` | `` | rva32 | - |
| `0x142c460d8` | `.pdata` | rva32 | - |

### serializer `0x140002080` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402d53a0` | `.rdata` | rva32 | - |
| `0x142c460e4` | `.pdata` | rva32 | - |

### producer `0x140002190` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1403011ac` | `.rdata` | rva32 | - |
| `0x142c460f0` | `.pdata` | rva32 | - |

### serializer `0x140004280` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402d32a0` | `.rdata` | rva32 | - |
| `0x142c46270` | `.pdata` | rva32 | - |

### serializer `0x140004300` (20 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402d9397` | `.rdata` | rva32 | - |
| `0x1402db33f` | `.rdata` | rva32 | - |
| `0x1402f58ff` | `.rdata` | rva32 | - |
| `0x14031d665` | `.rdata` | rva32 | - |
| `0x14031d66b` | `.rdata` | rva32 | - |
| `0x14031d671` | `.rdata` | rva32 | - |
| `0x14031d677` | `.rdata` | rva32 | - |
| `0x14031d67d` | `.rdata` | rva32 | - |
| `0x14031d683` | `.rdata` | rva32 | - |
| `0x14031d689` | `.rdata` | rva32 | - |
| `0x14031d68f` | `.rdata` | rva32 | - |
| `0x14031d695` | `.rdata` | rva32 | - |
| `0x14031d69b` | `.rdata` | rva32 | - |
| `0x14031d6a1` | `.rdata` | rva32 | - |
| `0x14031d6a7` | `.rdata` | rva32 | - |
| `0x14031d6ad` | `.rdata` | rva32 | - |
| `0x14031d6b3` | `.rdata` | rva32 | - |
| `0x14031d6b9` | `.rdata` | rva32 | - |
| `0x14031d6bf` | `.rdata` | rva32 | - |
| `0x142c4627c` | `.pdata` | rva32 | - |

### producer `0x140004550` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46294` | `.pdata` | rva32 | - |
| `0x142c53031` | `.pdata` | rva32 | - |

### serializer `0x140004610` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402d3060` | `.rdata` | rva32 | - |
| `0x142c462a0` | `.pdata` | rva32 | - |

### serializer `0x140004720` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c462ac` | `.pdata` | rva32 | - |

### producer `0x1400047d0` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x14000146c` | `.text` | rva32 | - |
| `0x142c462b8` | `.pdata` | rva32 | - |

### serializer `0x140004830` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c462c4` | `.pdata` | rva32 | - |

### producer `0x140004a60` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c462dc` | `.pdata` | rva32 | - |

### serializer `0x140004b00` (5 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x1402d937f` | `.rdata` | rva32 | - |
| `0x1402f650f` | `.rdata` | rva32 | - |
| `0x142043925` | `` | rva32 | - |
| `0x14204393d` | `` | rva32 | - |
| `0x142c462e8` | `.pdata` | rva32 | - |

### producer `0x140004be0` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c462f4` | `.pdata` | rva32 | - |

### serializer `0x140004c90` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46300` | `.pdata` | rva32 | - |

### serializer `0x140004d70` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c4630c` | `.pdata` | rva32 | - |

### producer `0x140004e40` (2 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x140205873` | `.text` | rva32 | - |
| `0x142c46318` | `.pdata` | rva32 | - |

### serializer `0x140004ed0` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46324` | `.pdata` | rva32 | - |

### producer `0x140005060` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46330` | `.pdata` | rva32 | - |

### serializer `0x140005150` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c4633c` | `.pdata` | rva32 | - |

### producer `0x1400052a0` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c46348` | `.pdata` | rva32 | - |

### producer `0x140065831` (1 qword refs)

| ref_va | section | encoding | detection_cats_at_ref |
|---|---|---|---|
| `0x142c470bc` | `.pdata` | rva32 | - |

## 3b. Direct `E8` triggers per producer

_No producer has a direct `E8 rel32` caller in `.text`.  Every producer is reached only through indirect calls - see section 3 for qword references._

## 4. Per-serializer byte-verified field schema

### class 0x120 -> serializer `0x140004720`

```c
// class_id=0x120 serializer=0x140004720
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_120_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R8] first @ 0x140004755
    uint32_t field_+010; // [R8] first @ 0x140004751
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W1,R2] first @ 0x140004794
    uint64_t field_+048; // [R2] first @ 0x14000474d
};

// TLV field-emit trace (edx = field tag):
//   0x140004744: edx=0x120 -> call 0x1400055d0
//   0x140004880: edx=0x153 -> call 0x1400055d0

// tail jmp (finalize) -> 0x14000491e
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 14
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x14000491e`

### class 0x131 -> serializer `0x140004300`

```c
// class_id=0x131 serializer=0x140004300
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_131_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R11] first @ 0x14000435a
    uint32_t field_+010; // [R11] first @ 0x140004356
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x140004392
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R1] first @ 0x140004352
};
struct tlv_131_via_rcx (ctx@entry) {
    uint64_t field_+008; // [R1] first @ 0x140004493
    uint32_t field_+010; // [R1] first @ 0x140004490
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x14000448c
};

// TLV field-emit trace (edx = field tag):
//   0x140004345: edx=0x131 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 7
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 15
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x147 -> serializer `0x140001f00`

```c
// class_id=0x147 serializer=0x140001f00
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_147_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R6] first @ 0x140001f3b
    uint32_t field_+010; // [R6] first @ 0x140001f37
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x140001f90
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R2] first @ 0x140001f33
};
struct tlv_147_via_rdi {
    uint64_t field_+008; // [R1] first @ 0x14000205b
    uint32_t field_+010; // [R1] first @ 0x140002058
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x140002054
};

// TLV field-emit trace (edx = field tag):
//   0x140001f2a: edx=0x147 -> call 0x1400055d0
//   0x1400020d7: edx=0x158 -> call 0x1400055d0

// tail jmp (finalize) -> 0x140002039
```

- distinct (base-reg, offset) context slots accessed: 7
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 13
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x140002039`

### class 0x14e -> serializer `0x140004d70`

```c
// class_id=0x14e serializer=0x140004d70
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_14e_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R5] first @ 0x140004db3
    uint32_t field_+010; // [R5] first @ 0x140004daf
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W1,R1] first @ 0x140004e08
    uint64_t field_+048; // [R2] first @ 0x140004dab
};
struct tlv_14e_via_rdi {
    uint64_t field_+008; // [R1] first @ 0x140004eac
    uint32_t field_+010; // [R1] first @ 0x140004ea9
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x140004ea5
};

// TLV field-emit trace (edx = field tag):
//   0x140004d9e: edx=0x14e -> call 0x1400055d0
//   0x140004f43: edx=0x176 -> call 0x1400055d0

// tail jmp (finalize) -> 0x140004e8a
```

- distinct (base-reg, offset) context slots accessed: 7
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 11
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x140004e8a`

### class 0x151 -> serializer `0x140005150`

```c
// class_id=0x151 serializer=0x140005150
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_151_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R7] first @ 0x14000519e
    uint32_t field_+010; // [R7] first @ 0x14000519a
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x1400051f7
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R1] first @ 0x140005196
};
struct tlv_151_via_rdi {
    uint64_t field_+008; // [R2] first @ 0x140005328
    uint32_t field_+010; // [R2] first @ 0x140005325
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x140005321
};

// TLV field-emit trace (edx = field tag):
//   0x14000518d: edx=0x151 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 7
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 14
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x153 -> serializer `0x140004830`

```c
// class_id=0x153 serializer=0x140004830
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_153_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R12] first @ 0x140004891
    uint32_t field_+010; // [R12] first @ 0x14000488d
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x1400048bd
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R2] first @ 0x140004889
};

// TLV field-emit trace (edx = field tag):
//   0x140004880: edx=0x153 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 16
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x157 -> serializer `0x140004b00`

```c
// class_id=0x157 serializer=0x140004b00
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_157_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R6] first @ 0x140004b30
    uint32_t field_+010; // [R6] first @ 0x140004b2c
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W1,R3] first @ 0x140004b70
    uint64_t field_+048; // [R2] first @ 0x140004b28
};
struct tlv_157_via_rdi {
    uint64_t field_+008; // [R2] first @ 0x140004c44
    uint32_t field_+010; // [R2] first @ 0x140004c41
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x140004c3d
};

// TLV field-emit trace (edx = field tag):
//   0x140004b1f: edx=0x157 -> call 0x1400055d0
//   0x140004cc7: edx=0x169 -> call 0x1400055d0

// tail jmp (finalize) -> 0x140004c2c
```

- distinct (base-reg, offset) context slots accessed: 7
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 13
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x140004c2c`

### class 0x158 -> serializer `0x140002080`

```c
// class_id=0x158 serializer=0x140002080
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_158_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R7] first @ 0x1400020e8
    uint32_t field_+010; // [R7] first @ 0x1400020e4
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x140002114
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R2] first @ 0x1400020e0
};

// TLV field-emit trace (edx = field tag):
//   0x1400020d7: edx=0x158 -> call 0x1400055d0

// tail jmp (finalize) -> 0x140001a70
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 11
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x140001a70`

### class 0x165 -> serializer `0x140004280`

```c
// class_id=0x165 serializer=0x140004280
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_165_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R8] first @ 0x1400042a6
    uint32_t field_+010; // [R8] first @ 0x1400042a2
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R3] first @ 0x1400042b5
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R2] first @ 0x14000429e
};

// TLV field-emit trace (edx = field tag):
//   0x140004295: edx=0x165 -> call 0x1400055d0
//   0x140004345: edx=0x131 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 14
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x169 -> serializer `0x140004c90`

```c
// class_id=0x169 serializer=0x140004c90
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_169_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R7] first @ 0x140004cdc
    uint32_t field_+010; // [R7] first @ 0x140004cd8
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W2,R2] first @ 0x140004cee
    uint64_t field_+048; // [R2] first @ 0x140004cd4
};

// TLV field-emit trace (edx = field tag):
//   0x140004cc7: edx=0x169 -> call 0x1400055d0
//   0x140004d9e: edx=0x14e -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 13
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x173 -> serializer `0x140004610`

```c
// class_id=0x173 serializer=0x140004610
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_173_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R7] first @ 0x140004666
    uint32_t field_+010; // [R7] first @ 0x140004662
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W2,R2] first @ 0x14000467c
    uint64_t field_+048; // [R2] first @ 0x14000465e
};

// TLV field-emit trace (edx = field tag):
//   0x140004651: edx=0x173 -> call 0x1400055d0
//   0x140004744: edx=0x120 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 2
- total direct `call` edges in first 0x200 bytes: 13
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x176 -> serializer `0x140004ed0`

```c
// class_id=0x176 serializer=0x140004ed0
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_176_via_rsi (ctx@entry) {
    uint64_t field_+008; // [R8] first @ 0x140004f58
    uint32_t field_+010; // [R8] first @ 0x140004f54
    uint8_t  _pad_014[0x30];
    uint8_t  field_+044; // [R2] first @ 0x140004fa7
    uint8_t  _pad_045[0x3];
    uint64_t field_+048; // [R1] first @ 0x140004f50
};

// TLV field-emit trace (edx = field tag):
//   0x140004f43: edx=0x176 -> call 0x1400055d0

// tail jmp (finalize) -> 0x1400057b0
```

- distinct (base-reg, offset) context slots accessed: 4
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 11
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x1400057b0`

### class 0x17a -> serializer `0x1400010a0`

```c
// class_id=0x17a serializer=0x1400010a0
// ctx pointer alias set (= input rcx): rcx, rsi
struct tlv_17a_via_rsi (ctx@entry) {
    uint64_t field_+000; // [R1] first @ 0x14000123b
    uint64_t field_+008; // [R3] first @ 0x1400010d5
    uint32_t field_+010; // [R3] first @ 0x1400010d1
    uint8_t  _pad_014[0x30];
    uint32_t field_+044; // [W1,R1] first @ 0x140001114
    uint64_t field_+048; // [R1] first @ 0x1400010cd
};
struct tlv_17a_via_rdi {
    uint64_t field_+008; // [R2] first @ 0x1400011c3
    uint32_t field_+010; // [R2] first @ 0x1400011c0
    uint8_t  _pad_014[0x34];
    uint64_t field_+048; // [R1] first @ 0x1400011bc
};
struct tlv_17a_via_r14 {
    uint64_t field_+002; // [R1] first @ 0x14000128d
};
struct tlv_17a_via_r15 {
    uint16_t field_+000; // [R1] first @ 0x140001298
};

// TLV field-emit trace (edx = field tag):
//   0x1400010c4: edx=0x17a -> call 0x1400055d0

// tail jmp (finalize) -> 0x14000124a
```

- distinct (base-reg, offset) context slots accessed: 10
- field-emit helper calls (immediate tag staged in edx): 1
- total direct `call` edges in first 0x200 bytes: 9
- variable-length regions (rep movs): 0
- final tail-jmp target: `0x14000124a`

## 5. Stage 2 detection-category -> event candidates

Each producer's accumulated detection categories pin it to one or more rows of `DETECTION_CATEGORY_TO_EVENT.md`.  The bridge cannot bind a concrete `AntiCheat.*` event to a driver VA (the hashed-id decoder inside svc.exe is not yet carved - see §DETECTION_CATEGORY_TO_EVENT.md 'Scope and limits'); but the per-category tag narrows the candidate space.

| producer_fn | serializers | detection_categories | stage2_candidate_rows |
|---|---|---|---|
| `0x140001150` | `0x1400010a0` | CATEGORY_TO_EVENT, file_path_blacklist, ioctl_semantics | cross-binary IPC (CATEGORY_TO_EVENT, file_path_blacklist, ioctl_semantics) |
| `0x140001ff0` | `0x140001f00` | file_path_blacklist | cross-binary IPC (file_path_blacklist) |
| `0x140002190` | `0x140002080` | file_path_blacklist | cross-binary IPC (file_path_blacklist) |
| `0x140004550` | `0x140004300` | - | unbridged (no DETECTION_* hit) |
| `0x1400047d0` | `0x140004720` | - | unbridged (no DETECTION_* hit) |
| `0x140004a60` | `0x140004830` | - | unbridged (no DETECTION_* hit) |
| `0x140004be0` | `0x140004b00` | - | unbridged (no DETECTION_* hit) |
| `0x140004e40` | `0x140004d70` | - | unbridged (no DETECTION_* hit) |
| `0x140005060` | `0x140004ed0` | - | unbridged (no DETECTION_* hit) |
| `0x1400052a0` | `0x140005150` | - | unbridged (no DETECTION_* hit) |
| `0x140065831` | `0x140004280` | CATEGORY_TO_EVENT, window_mutex_blacklist | cross-binary IPC (CATEGORY_TO_EVENT, window_mutex_blacklist) |

## 6. Totals

- call_sites_found (BA cid E8 -> dispatcher): **13**
- unique_serializer_functions: **13**
- unique_producer_functions: **11**
- producer_total_e8_callers (sum of direct triggers across all producers): **0**
- serializer_schemas_extracted: **13**
- detection_category_links: **6**
- most-fired class_id (most E8 edges into its serializer): `0x147` with 94 edges

## 7. Per-class-id producer edge counts

| class_id | serializer | producer_edges |
|---|---|---:|
| `0x120` | `0x140004720` | 1 |
| `0x131` | `0x140004300` | 1 |
| `0x147` | `0x140001f00` | 1 |
| `0x14e` | `0x140004d70` | 1 |
| `0x151` | `0x140005150` | 1 |
| `0x153` | `0x140004830` | 1 |
| `0x157` | `0x140004b00` | 1 |
| `0x158` | `0x140002080` | 1 |
| `0x165` | `0x140004280` | 2 |
| `0x169` | `0x140004c90` | 0 |
| `0x173` | `0x140004610` | 0 |
| `0x176` | `0x140004ed0` | 1 |
| `0x17a` | `0x1400010a0` | 1 |
