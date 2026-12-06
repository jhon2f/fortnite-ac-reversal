# Driver TLV Per-Class Header Byte Table (Stage 41)

Binary: `EasyAntiCheat_EOS.sys`
Class table VA: `0x1402CF710` (115 entries, row stride 0x3C, 5 slots/row of 0x0C bytes)
Hypothesised byte-table VA: `0x1402CF6BC` (task-stated second .rdata table, 119 * 3 = 357 bytes)
Dispatcher insns proving layout: `lea rax,[rax+rax*2]` ; `movzx eax,[rcx+rax*4+8]` ; `mov [rsi+0x42],al`

## Interpretation

The dispatcher at 0x1400055D0 computes `pos = row*5 + slot_index` as
the linear index of the matching class in the 119-slot flat list, then
loads **one byte** at `[0x1402CF710 + 12*pos + 8]`. Since each slot is
(class_id u32, flag_a u32, flag_b u32), offset +8 is the low byte of
`flag_b`. That byte is written at `[rsi + 0x42]` and serves as the
per-class **wire-type / framing hint** for the TLV packet header.

A separate 3-byte-stride view starting at `0x1402CF6BC` is shown below
for cross-reference. (It overlaps `0x1402CF710` after 0x54 bytes and
thus re-reads the same class-table bytes under a different stride.)

## 115-row header-byte table

| # | row:slot | VA | class_id | flag_a | flag_b | header_byte | wire_type_inferred | serializer? |
|---:|---|---|---:|---:|---:|---:|---|:---:|
| 0 | 0:0 | `0x1402CF710` | `0x144` | 0 | 0 | `0x00` | none/varint-zero |  |
| 1 | 0:1 | `0x1402CF71C` | `0x145` | 0 | 0 | `0x00` | none/varint-zero |  |
| 2 | 0:2 | `0x1402CF728` | `0x143` | 0 | 0 | `0x00` | none/varint-zero |  |
| 3 | 0:3 | `0x1402CF734` | `0x142` | 0 | 0 | `0x00` | none/varint-zero |  |
| 4 | 0:4 | `0x1402CF740` | `0x17C` | 0 | 0 | `0x00` | none/varint-zero |  |
| 5 | 1:0 | `0x1402CF74C` | `0x176` | 2 | 1 | `0x01` | varint/uint | YES |
| 6 | 1:1 | `0x1402CF758` | `0x180` | 1 | 0 | `0x00` | none/varint-zero |  |
| 7 | 1:2 | `0x1402CF764` | `0x153` | 1 | 0 | `0x00` | none/varint-zero | YES |
| 8 | 1:3 | `0x1402CF770` | `0x157` | 1 | 1 | `0x01` | varint/uint | YES |
| 9 | 1:4 | `0x1402CF77C` | `0x167` | 0 | 1 | `0x01` | varint/uint |  |
| 10 | 2:0 | `0x1402CF788` | `0x173` | 1 | 0 | `0x00` | none/varint-zero | YES |
| 11 | 2:1 | `0x1402CF794` | `0x147` | 2 | 0 | `0x00` | none/varint-zero | YES |
| 12 | 2:2 | `0x1402CF7A0` | `0x168` | 1 | 0 | `0x00` | none/varint-zero |  |
| 13 | 2:3 | `0x1402CF7AC` | `0x15E` | 1 | 0 | `0x00` | none/varint-zero |  |
| 14 | 2:4 | `0x1402CF7B8` | `0x150` | 2 | 0 | `0x00` | none/varint-zero |  |
| 15 | 3:0 | `0x1402CF7C4` | `0x14B` | 2 | 0 | `0x00` | none/varint-zero |  |
| 16 | 3:1 | `0x1402CF7D0` | `0x152` | 2 | 0 | `0x00` | none/varint-zero |  |
| 17 | 3:2 | `0x1402CF7DC` | `0x156` | 1 | 0 | `0x00` | none/varint-zero |  |
| 18 | 3:3 | `0x1402CF7E8` | `0x174` | 1 | 0 | `0x00` | none/varint-zero |  |
| 19 | 3:4 | `0x1402CF7F4` | `0x159` | 1 | 0 | `0x00` | none/varint-zero |  |
| 20 | 4:0 | `0x1402CF800` | `0x163` | 1 | 0 | `0x00` | none/varint-zero |  |
| 21 | 4:1 | `0x1402CF80C` | `0x154` | 1 | 0 | `0x00` | none/varint-zero |  |
| 22 | 4:2 | `0x1402CF818` | `0x178` | 0 | 0 | `0x00` | none/varint-zero |  |
| 23 | 4:3 | `0x1402CF824` | `0x18D` | 1 | 0 | `0x00` | none/varint-zero |  |
| 24 | 4:4 | `0x1402CF830` | `0x164` | 1 | 0 | `0x00` | none/varint-zero |  |
| 25 | 5:0 | `0x1402CF83C` | `0x193` | 1 | 0 | `0x00` | none/varint-zero |  |
| 26 | 5:1 | `0x1402CF848` | `0x17D` | 0 | 0 | `0x00` | none/varint-zero |  |
| 27 | 5:2 | `0x1402CF854` | `0x155` | 1 | 0 | `0x00` | none/varint-zero |  |
| 28 | 5:3 | `0x1402CF860` | `0x17B` | 0 | 0 | `0x00` | none/varint-zero |  |
| 29 | 5:4 | `0x1402CF86C` | `0x146` | 0 | 0 | `0x00` | none/varint-zero |  |
| 30 | 6:0 | `0x1402CF878` | `0x15B` | 1 | 1 | `0x01` | varint/uint |  |
| 31 | 6:1 | `0x1402CF884` | `0x186` | 0 | 1 | `0x01` | varint/uint |  |
| 32 | 6:2 | `0x1402CF890` | `0x15C` | 1 | 0 | `0x00` | none/varint-zero |  |
| 33 | 6:3 | `0x1402CF89C` | `0x13E` | 1 | 0 | `0x00` | none/varint-zero |  |
| 34 | 6:4 | `0x1402CF8A8` | `0x185` | 2 | 0 | `0x00` | none/varint-zero |  |
| 35 | 7:0 | `0x1402CF8B4` | `0x148` | 2 | 0 | `0x00` | none/varint-zero |  |
| 36 | 7:1 | `0x1402CF8C0` | `0x14A` | 2 | 0 | `0x00` | none/varint-zero |  |
| 37 | 7:2 | `0x1402CF8CC` | `0x158` | 1 | 0 | `0x00` | none/varint-zero | YES |
| 38 | 7:3 | `0x1402CF8D8` | `0x14D` | 3 | 0 | `0x00` | none/varint-zero |  |
| 39 | 7:4 | `0x1402CF8E4` | `0x133` | 2 | 0 | `0x00` | none/varint-zero |  |
| 40 | 8:0 | `0x1402CF8F0` | `0x14C` | 2 | 0 | `0x00` | none/varint-zero |  |
| 41 | 8:1 | `0x1402CF8FC` | `0x18B` | 1 | 0 | `0x00` | none/varint-zero |  |
| 42 | 8:2 | `0x1402CF908` | `0x18E` | 0 | 0 | `0x00` | none/varint-zero |  |
| 43 | 8:3 | `0x1402CF914` | `0x177` | 1 | 0 | `0x00` | none/varint-zero |  |
| 44 | 8:4 | `0x1402CF920` | `0x15D` | 1 | 0 | `0x00` | none/varint-zero |  |
| 45 | 9:0 | `0x1402CF92C` | `0x140` | 1 | 0 | `0x00` | none/varint-zero |  |
| 46 | 9:1 | `0x1402CF938` | `0x182` | 1 | 0 | `0x00` | none/varint-zero |  |
| 47 | 9:2 | `0x1402CF944` | `0x13C` | 1 | 0 | `0x00` | none/varint-zero |  |
| 48 | 9:3 | `0x1402CF950` | `0x17E` | 0 | 0 | `0x00` | none/varint-zero |  |
| 49 | 9:4 | `0x1402CF95C` | `0x12B` | 1 | 0 | `0x00` | none/varint-zero |  |
| 50 | 10:0 | `0x1402CF968` | `0x12C` | 1 | 0 | `0x00` | none/varint-zero |  |
| 51 | 10:1 | `0x1402CF974` | `0x183` | 1 | 0 | `0x00` | none/varint-zero |  |
| 52 | 10:2 | `0x1402CF980` | `0x13D` | 1 | 0 | `0x00` | none/varint-zero |  |
| 53 | 10:3 | `0x1402CF98C` | `0x160` | 2 | 0 | `0x00` | none/varint-zero |  |
| 54 | 10:4 | `0x1402CF998` | `0x151` | 2 | 0 | `0x00` | none/varint-zero | YES |
| 55 | 11:0 | `0x1402CF9A4` | `0x172` | 1 | 0 | `0x00` | none/varint-zero |  |
| 56 | 11:1 | `0x1402CF9B0` | `0x171` | 1 | 0 | `0x00` | none/varint-zero |  |
| 57 | 11:2 | `0x1402CF9BC` | `0x17F` | 1 | 0 | `0x00` | none/varint-zero |  |
| 58 | 11:3 | `0x1402CF9C8` | `0x16F` | 1 | 0 | `0x00` | none/varint-zero |  |
| 59 | 11:4 | `0x1402CF9D4` | `0x149` | 3 | 0 | `0x00` | none/varint-zero |  |
| 60 | 12:0 | `0x1402CF9E0` | `0x18F` | 1 | 0 | `0x00` | none/varint-zero |  |
| 61 | 12:1 | `0x1402CF9EC` | `0x16D` | 1 | 0 | `0x00` | none/varint-zero |  |
| 62 | 12:2 | `0x1402CF9F8` | `0x16C` | 1 | 0 | `0x00` | none/varint-zero |  |
| 63 | 12:3 | `0x1402CFA04` | `0x187` | 1 | 0 | `0x00` | none/varint-zero |  |
| 64 | 12:4 | `0x1402CFA10` | `0x16E` | 1 | 0 | `0x00` | none/varint-zero |  |
| 65 | 13:0 | `0x1402CFA1C` | `0x170` | 1 | 0 | `0x00` | none/varint-zero |  |
| 66 | 13:1 | `0x1402CFA28` | `0x188` | 1 | 0 | `0x00` | none/varint-zero |  |
| 67 | 13:2 | `0x1402CFA34` | `0x16A` | 1 | 0 | `0x00` | none/varint-zero |  |
| 68 | 13:3 | `0x1402CFA40` | `0x16B` | 1 | 0 | `0x00` | none/varint-zero |  |
| 69 | 13:4 | `0x1402CFA4C` | `0x18C` | 1 | 0 | `0x00` | none/varint-zero |  |
| 70 | 14:0 | `0x1402CFA58` | `0x189` | 1 | 0 | `0x00` | none/varint-zero |  |
| 71 | 14:1 | `0x1402CFA64` | `0x190` | 1 | 0 | `0x00` | none/varint-zero |  |
| 72 | 14:2 | `0x1402CFA70` | `0x131` | 1 | 1 | `0x01` | varint/uint | YES |
| 73 | 14:3 | `0x1402CFA7C` | `0x121` | 1 | 0 | `0x00` | none/varint-zero |  |
| 74 | 14:4 | `0x1402CFA88` | `0x12E` | 1 | 0 | `0x00` | none/varint-zero |  |
| 75 | 15:0 | `0x1402CFA94` | `0x125` | 1 | 0 | `0x00` | none/varint-zero |  |
| 76 | 15:1 | `0x1402CFAA0` | `0x124` | 1 | 0 | `0x00` | none/varint-zero |  |
| 77 | 15:2 | `0x1402CFAAC` | `0x126` | 1 | 0 | `0x00` | none/varint-zero |  |
| 78 | 15:3 | `0x1402CFAB8` | `0x127` | 1 | 0 | `0x00` | none/varint-zero |  |
| 79 | 15:4 | `0x1402CFAC4` | `0x129` | 1 | 0 | `0x00` | none/varint-zero |  |
| 80 | 16:0 | `0x1402CFAD0` | `0x139` | 1 | 0 | `0x00` | none/varint-zero |  |
| 81 | 16:1 | `0x1402CFADC` | `0x13A` | 1 | 0 | `0x00` | none/varint-zero |  |
| 82 | 16:2 | `0x1402CFAE8` | `0x12D` | 1 | 0 | `0x00` | none/varint-zero |  |
| 83 | 16:3 | `0x1402CFAF4` | `0x13F` | 1 | 0 | `0x00` | none/varint-zero |  |
| 84 | 16:4 | `0x1402CFB00` | `0x12F` | 2 | 0 | `0x00` | none/varint-zero |  |
| 85 | 17:0 | `0x1402CFB0C` | `0x141` | 0 | 0 | `0x00` | none/varint-zero |  |
| 86 | 17:1 | `0x1402CFB18` | `0x179` | 0 | 0 | `0x00` | none/varint-zero |  |
| 87 | 17:2 | `0x1402CFB24` | `0x162` | 1 | 0 | `0x00` | none/varint-zero |  |
| 88 | 17:3 | `0x1402CFB30` | `0x161` | 0 | 1 | `0x01` | varint/uint |  |
| 89 | 17:4 | `0x1402CFB3C` | `0x165` | 1 | 0 | `0x00` | none/varint-zero | YES |
| 90 | 18:0 | `0x1402CFB48` | `0x120` | 2 | 0 | `0x00` | none/varint-zero | YES |
| 91 | 18:1 | `0x1402CFB54` | `0x181` | 0 | 0 | `0x00` | none/varint-zero |  |
| 92 | 18:2 | `0x1402CFB60` | `0x128` | 1 | 0 | `0x00` | none/varint-zero |  |
| 93 | 18:3 | `0x1402CFB6C` | `0x130` | 1 | 0 | `0x00` | none/varint-zero |  |
| 94 | 18:4 | `0x1402CFB78` | `0x17A` | 0 | 0 | `0x00` | none/varint-zero | YES |
| 95 | 19:0 | `0x1402CFB84` | `0x18A` | 0 | 0 | `0x00` | none/varint-zero |  |
| 96 | 19:1 | `0x1402CFB90` | `0x12A` | 1 | 0 | `0x00` | none/varint-zero |  |
| 97 | 19:2 | `0x1402CFB9C` | `0x122` | 2 | 0 | `0x00` | none/varint-zero |  |
| 98 | 19:3 | `0x1402CFBA8` | `0x11F` | 2 | 0 | `0x00` | none/varint-zero |  |
| 99 | 19:4 | `0x1402CFBB4` | `0x169` | 1 | 0 | `0x00` | none/varint-zero | YES |
| 100 | 20:0 | `0x1402CFBC0` | `0x137` | 2 | 0 | `0x00` | none/varint-zero |  |
| 101 | 20:1 | `0x1402CFBCC` | `0x134` | 2 | 0 | `0x00` | none/varint-zero |  |
| 102 | 20:2 | `0x1402CFBD8` | `0x136` | 2 | 0 | `0x00` | none/varint-zero |  |
| 103 | 20:3 | `0x1402CFBE4` | `0x135` | 2 | 0 | `0x00` | none/varint-zero |  |
| 104 | 20:4 | `0x1402CFBF0` | `0x138` | 2 | 0 | `0x00` | none/varint-zero |  |
| 105 | 21:0 | `0x1402CFBFC` | `0x132` | 1 | 0 | `0x00` | none/varint-zero |  |
| 106 | 21:1 | `0x1402CFC08` | `0x14E` | 2 | 0 | `0x00` | none/varint-zero | YES |
| 107 | 21:2 | `0x1402CFC14` | `0x14F` | 2 | 0 | `0x00` | none/varint-zero |  |
| 108 | 21:3 | `0x1402CFC20` | `0x13B` | 1 | 0 | `0x00` | none/varint-zero |  |
| 109 | 21:4 | `0x1402CFC2C` | `0x184` | 3 | 0 | `0x00` | none/varint-zero |  |
| 110 | 22:0 | `0x1402CFC38` | `0x191` | 1 | 1 | `0x01` | varint/uint |  |
| 111 | 22:1 | `0x1402CFC44` | `0x192` | 3 | 0 | `0x00` | none/varint-zero |  |
| 112 | 22:2 | `0x1402CFC50` | `0x194` | 1 | 0 | `0x00` | none/varint-zero |  |
| 113 | 22:3 | `0x1402CFC5C` | `0x195` | 3 | 0 | `0x00` | none/varint-zero |  |
| 114 | 22:4 | `0x1402CFC68` | `0x196` | 1 | 0 | `0x00` | none/varint-zero |  |

## Header-byte histogram (115 entries)

| header_byte | count | wire_type_inferred | sample class_ids |
|---:|---:|---|---|
| `0x00` | 107 | none/varint-zero | 0x144, 0x145, 0x143, 0x142, 0x17C, 0x180, 0x153, 0x173, 0x147, 0x168 ... |
| `0x01` | 8 | varint/uint | 0x176, 0x157, 0x167, 0x15B, 0x186, 0x131, 0x161, 0x191 |

## Serializer vs field-tag class_id header-byte comparison

13 class_ids have an associated serializer (per Stage 17); the
other 102 are field-tag / pure-ID entries (no serializer).

### Serializer header bytes (13)

| class_id | flag_a | flag_b | header_byte | wire_type_inferred |
|---:|---:|---:|---:|---|
| `0x120` | 2 | 0 | `0x00` | none/varint-zero |
| `0x131` | 1 | 1 | `0x01` | varint/uint |
| `0x147` | 2 | 0 | `0x00` | none/varint-zero |
| `0x14E` | 2 | 0 | `0x00` | none/varint-zero |
| `0x151` | 2 | 0 | `0x00` | none/varint-zero |
| `0x153` | 1 | 0 | `0x00` | none/varint-zero |
| `0x157` | 1 | 1 | `0x01` | varint/uint |
| `0x158` | 1 | 0 | `0x00` | none/varint-zero |
| `0x165` | 1 | 0 | `0x00` | none/varint-zero |
| `0x169` | 1 | 0 | `0x00` | none/varint-zero |
| `0x173` | 1 | 0 | `0x00` | none/varint-zero |
| `0x176` | 2 | 1 | `0x01` | varint/uint |
| `0x17A` | 0 | 0 | `0x00` | none/varint-zero |

### Field-tag / no-serializer header-byte histogram (102)

| header_byte | count | wire_type_inferred |
|---:|---:|---|
| `0x00` | 97 | none/varint-zero |
| `0x01` | 5 | varint/uint |

### Serializer histogram

| header_byte | count |
|---:|---:|
| `0x00` | 10 |
| `0x01` | 3 |

## Alternative decode: raw 3-byte-stride table at `0x1402CF6BC` (task hypothesis)

Length read: 357 bytes. Decoded as 119 triples `(header_byte, flag_a_byte, flag_b_byte)` indexed by `pos = row*5 + slot_index`.

First 20 triples:

| pos | row:slot | triple (hex) | header | flag_a | flag_b |
|---:|---|---|---:|---:|---:|
| 0 | 0:0 | `000100` | `0x00` | `0x01` | `0x00` |
| 1 | 0:1 | `000400` | `0x00` | `0x04` | `0x00` |
| 2 | 0:2 | `000010` | `0x00` | `0x00` | `0x10` |
| 3 | 0:3 | `000000` | `0x00` | `0x00` | `0x00` |
| 4 | 0:4 | `040000` | `0x04` | `0x00` | `0x00` |
| 5 | 1:0 | `002000` | `0x00` | `0x20` | `0x00` |
| 6 | 1:1 | `000005` | `0x00` | `0x00` | `0x05` |
| 7 | 1:2 | `000000` | `0x00` | `0x00` | `0x00` |
| 8 | 1:3 | `200000` | `0x20` | `0x00` | `0x00` |
| 9 | 1:4 | `000600` | `0x00` | `0x06` | `0x00` |
| 10 | 2:0 | `000040` | `0x00` | `0x00` | `0x40` |
| 11 | 2:1 | `000000` | `0x00` | `0x00` | `0x00` |
| 12 | 2:2 | `080000` | `0x08` | `0x00` | `0x00` |
| 13 | 2:3 | `002000` | `0x00` | `0x20` | `0x00` |
| 14 | 2:4 | `000007` | `0x00` | `0x00` | `0x07` |
| 15 | 3:0 | `000000` | `0x00` | `0x00` | `0x00` |
| 16 | 3:1 | `500000` | `0x50` | `0x00` | `0x00` |
| 17 | 3:2 | `000900` | `0x00` | `0x09` | `0x00` |
| 18 | 3:3 | `000050` | `0x00` | `0x00` | `0x50` |
| 19 | 3:4 | `000000` | `0x00` | `0x00` | `0x00` |

(This alternative decode is included because the task description
hypothesises it. The authoritative header-byte value for each class
is the one in the main 115-row table above, since the dispatcher's
disassembly shows a 12-byte stride into 0x1402CF710 at offset +8.)

