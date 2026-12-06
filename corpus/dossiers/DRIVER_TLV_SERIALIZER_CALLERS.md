# driver TLV Serializer Caller Map (Stage 30)

Image: `EasyAntiCheat_EOS.sys` (AMD64, base `0x140000000`)  
Serializers enumerated: 13 (Stage 17 recovery)  
Known class_id universe: 115 (range `0x11f` .. `0x196`)  
Back-walk window: `0x80` bytes per caller  

## Method

For every serializer VA, three scans:

1. `E8 rel32` direct-call scan across executable sections.

2. 64-bit pointer scan across `.rdata` and `.data` (serializer VA stored as a qword in a dispatch vtable).

3. 32-bit RVA scan across `.rdata`/`.pdata`/`.data` (serializer VA minus ImageBase - catches `.pdata` RUNTIME_FUNCTION entries and any x64 RVA table).

For each direct call, capstone-disasm the preceding `0x80` bytes and record the LAST write to `rcx`, `rdx`, `r8` among `mov reg, imm32`, `xor reg, reg` (-> 0), `mov reg, reg` / `mov reg, [mem]` / `lea` / `movzx` (non-imm writes still poison the slot but produce no concrete tag).

## Summary counts

- serializers: 13
- total direct E8 callers across all serializers: 12
- concrete arg-imm writes seen (any reg, any value): 0
- distinct class_ids now bound via caller arg-imm: 0
- class_ids matched overall (serializer + caller-arg): 13
- class_ids still unmatched: 102

## Per-serializer caller enumeration

### Serializer `0x140004ed0` - own class `0x176`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c46324` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x1400050d3` | reg<rsi> @`0x1400050d0` | - | - | - |

### Serializer `0x140004830` - own class `0x153`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c462c4` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x140004a96` | - | - | - | - |

### Serializer `0x140004b00` - own class `0x157`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c462e8` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x140004c11` | reg<rsi> @`0x140004bca` | mem @`0x140004bb4` | reg<rax> @`0x140004c0e` | - |

### Serializer `0x140004610` - own class `0x173`

- direct E8 callers: 0
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 2

RVA refs (32-bit == serializer RVA):
- `0x1402d3060` (.rdata)
- `0x142c462a0` (.pdata)

(no direct E8 callers)

### Serializer `0x140001f00` - own class `0x147`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 2

RVA refs (32-bit == serializer RVA):
- `0x14029720c` (.rdata)
- `0x142c460cc` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x14000201e` | reg<rsi> @`0x140001fd6` | mem @`0x140001fae` | mem @`0x140001faa` | - |

### Serializer `0x140002080` - own class `0x158`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 2

RVA refs (32-bit == serializer RVA):
- `0x1402d53a0` (.rdata)
- `0x142c460e4` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x1400021e6` | reg<rsi> @`0x1400021dd` | - | reg<r9> @`0x1400021e0` | - |

### Serializer `0x140005150` - own class `0x151`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c4633c` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x1400052e9` | reg<rsi> @`0x14000527f` | - | - | - |

### Serializer `0x140004300` - own class `0x131`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c4627c` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x140004598` | reg<rsi> @`0x14000458f` | - | reg<r9> @`0x140004592` | - |

### Serializer `0x140004280` - own class `0x165`

- direct E8 callers: 2
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 2

RVA refs (32-bit == serializer RVA):
- `0x1402d32a0` (.rdata)
- `0x142c46270` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x1400658ae` | mem @`0x1400658aa` | mem @`0x140065891` | - | - |
| `0x1400658f7` | mem @`0x1400658f3` | mem @`0x1400658da` | - | - |

### Serializer `0x140004720` - own class `0x120`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c462ac` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x1400047e7` | reg<rsi> @`0x1400047a1` | mem @`0x140004782` | mem @`0x14000477e` | - |

### Serializer `0x1400010a0` - own class `0x17a`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c4600c` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x140001184` | reg<rsi> @`0x140001121` | reg<r8d> @`0x14000117e` | reg<eax> @`0x140001181` | - |

### Serializer `0x140004c90` - own class `0x169`

- direct E8 callers: 0
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c46300` (.pdata)

(no direct E8 callers)

### Serializer `0x140004d70` - own class `0x14e`

- direct E8 callers: 1
- qword pointer refs in .rdata/.data: 0
- 32-bit RVA refs: 1

RVA refs (32-bit == serializer RVA):
- `0x142c4630c` (.pdata)

| call_va | ecx/rcx (imm/kind) | edx/rdx (imm/kind) | r8d/r8 (imm/kind) | tag(s) matched |
|---|---|---|---|---|
| `0x140004e6f` | reg<rsi> @`0x140004e15` | mem @`0x140004df6` | - | - |

## Extra scan: Stage 17 'expected' anchor `0x140004EF0`

Stage 17's cross-check noted `0x140004EF0` as the ANCHORS value for class 0x176 but the RUNTIME_FUNCTION-recovered serializer is `0x140004ED0`. Below is the same three-way scan run against `0x140004EF0` for completeness.

### `0x140004ef0`
- direct E8 callers: 0
- qword pointer refs: 0
- 32-bit RVA refs: 0

## Reverse map: tag -> serializers using it as caller arg

Only concrete `mov reg, imm32` / `xor reg, reg` writes matching a known class_id are listed.

| tag | n_serializers | serializers | arg-slot(s) | call-sites |
|---:|---:|---|---|---|

## class_id match ledger

- known class_ids: 115
- bound as serializer entry: 13
- bound via caller arg-imm (new in Stage 30): 0
- still unmatched: 102

### Bound via caller arg-imm
(none)

### Still unmatched after Stage 30
`0x11f`, `0x121`, `0x122`, `0x124`, `0x125`, `0x126`, `0x127`, `0x128`, `0x129`, `0x12a`, `0x12b`, `0x12c`, `0x12d`, `0x12e`, `0x12f`, `0x130`, `0x132`, `0x133`, `0x134`, `0x135`, `0x136`, `0x137`, `0x138`, `0x139`, `0x13a`, `0x13b`, `0x13c`, `0x13d`, `0x13e`, `0x13f`, `0x140`, `0x141`, `0x142`, `0x143`, `0x144`, `0x145`, `0x146`, `0x148`, `0x149`, `0x14a`, `0x14b`, `0x14c`, `0x14d`, `0x14f`, `0x150`, `0x152`, `0x154`, `0x155`, `0x156`, `0x159`, `0x15b`, `0x15c`, `0x15d`, `0x15e`, `0x160`, `0x161`, `0x162`, `0x163`, `0x164`, `0x167`, `0x168`, `0x16a`, `0x16b`, `0x16c`, `0x16d`, `0x16e`, `0x16f`, `0x170`, `0x171`, `0x172`, `0x174`, `0x177`, `0x178`, `0x179`, `0x17b`, `0x17c`, `0x17d`, `0x17e`, `0x17f`, `0x180`, `0x181`, `0x182`, `0x183`, `0x184`, `0x185`, `0x186`, `0x187`, `0x188`, `0x189`, `0x18a`, `0x18b`, `0x18c`, `0x18d`, `0x18e`, `0x18f`, `0x190`, `0x191`, `0x192`, `0x193`, `0x194`, `0x195`, `0x196`

## Caveats

- Back-walk uses a flat `0x80`-byte linear disasm ending at the call. A basic-block boundary inside that window can produce a false 'last write' if a branch target rejoins between the write and the call; manual confirmation is recommended for high-stakes tags.
- `xor reg, reg` zeroes but is only treated as a concrete tag=0 if 0 is in the class_id universe (it isn't - the universe starts at 0x11F), so xor hits are surfaced but never bind a class_id.
- A caller that loads the tag from memory (`mov edx, [rcx+off]` / `movzx edx, byte [rcx+off]`) writes the slot non-concretely; such calls are shown with a `mem`/`movzx` kind in the table and contribute no concrete tag.
- E8 is the only direct-call scan performed; indirect calls via `call qword ptr [rip+off]` or `call r/m` are discoverable only through the qword-pointer / RVA scans listed per serializer. Where a serializer has qword pointer refs but zero E8 callers, dispatch is indirect through a function table.
