# driver TLV Message-Class Type Table

Table base VA: `0x1402cf710`  
Row stride: `0x3c`  
Rows scanned by helper: 23 (loop ceiling rax=0x77)  
Slots per row: 5 triplets of `(class_id u32, flag_a u32, flag_b u32)`  
Total triplets: 115 (115 non-zero)  
Unique class_ids: 115  
Anchor serializer (class 0x176): `0x140004ef0`  
Helper (table lookup): `0x1400055d0`  

## Layout correction vs. ANCHORS_DEEP_PROSE.md §4

ANCHORS describes the table as "0x77-entry ... stride 0x3C". The disassembly of the helper shows that **0x3C is a row stride**, not a per-class stride. Each 0x3C-byte row contains **5 triplets** (each `class_id u32 | flag_a u32 | flag_b u32`, 0x0C bytes). The loop ceiling of 0x77 (119) is the number of class-slot positions the helper will visit (rax starts at 4 and increments by 5 per row until it reaches 0x77). Actual search covers 23 rows = 115 triplets; the final 4 slots of a nominal 24th row are never reached. The table does **not** carry serializer function pointers - dispatch is callsite-side (`mov edx, cid ; call 0x1400055D0`).

## Entry table

| # | row:slot | VA | class_id | flag_a | flag_b | serializer | pdata_size | fields | first disasm |
|---:|---|---|---|---:|---:|---|---:|---:|---|
| 0  | 0:0 | `0x1402cf710` | `0x144` | 0 | 0 | - | - | 0 | `` |
| 1  | 0:1 | `0x1402cf71c` | `0x145` | 0 | 0 | - | - | 0 | `` |
| 2  | 0:2 | `0x1402cf728` | `0x143` | 0 | 0 | - | - | 0 | `` |
| 3  | 0:3 | `0x1402cf734` | `0x142` | 0 | 0 | - | - | 0 | `` |
| 4  | 0:4 | `0x1402cf740` | `0x17c` | 0 | 0 | - | - | 0 | `` |
| 5  | 1:0 | `0x1402cf74c` | `0x176` | 2 | 1 | `0x140004ed0` | 0x189 | 6 | `140004ed0: push r15` |
| 6  | 1:1 | `0x1402cf758` | `0x180` | 1 | 0 | - | - | 0 | `` |
| 7  | 1:2 | `0x1402cf764` | `0x153` | 1 | 0 | `0x140004830` | 0x14f | 5 | `140004830: push r15` |
| 8  | 1:3 | `0x1402cf770` | `0x157` | 1 | 1 | `0x140004b00` | 0xdc | 3 | `140004b00: push r14` |
| 9  | 1:4 | `0x1402cf77c` | `0x167` | 0 | 1 | - | - | 0 | `` |
| 10  | 2:0 | `0x1402cf788` | `0x173` | 1 | 0 | `0x140004610` | 0x107 | 7 | `140004610: push r15` |
| 11  | 2:1 | `0x1402cf794` | `0x147` | 2 | 0 | `0x140001f00` | 0xea | 4 | `140001f00: push r15` |
| 12  | 2:2 | `0x1402cf7a0` | `0x168` | 1 | 0 | - | - | 0 | `` |
| 13  | 2:3 | `0x1402cf7ac` | `0x15e` | 1 | 0 | - | - | 0 | `` |
| 14  | 2:4 | `0x1402cf7b8` | `0x150` | 2 | 0 | - | - | 0 | `` |
| 15  | 3:0 | `0x1402cf7c4` | `0x14b` | 2 | 0 | - | - | 0 | `` |
| 16  | 3:1 | `0x1402cf7d0` | `0x152` | 2 | 0 | - | - | 0 | `` |
| 17  | 3:2 | `0x1402cf7dc` | `0x156` | 1 | 0 | - | - | 0 | `` |
| 18  | 3:3 | `0x1402cf7e8` | `0x174` | 1 | 0 | - | - | 0 | `` |
| 19  | 3:4 | `0x1402cf7f4` | `0x159` | 1 | 0 | - | - | 0 | `` |
| 20  | 4:0 | `0x1402cf800` | `0x163` | 1 | 0 | - | - | 0 | `` |
| 21  | 4:1 | `0x1402cf80c` | `0x154` | 1 | 0 | - | - | 0 | `` |
| 22  | 4:2 | `0x1402cf818` | `0x178` | 0 | 0 | - | - | 0 | `` |
| 23  | 4:3 | `0x1402cf824` | `0x18d` | 1 | 0 | - | - | 0 | `` |
| 24  | 4:4 | `0x1402cf830` | `0x164` | 1 | 0 | - | - | 0 | `` |
| 25  | 5:0 | `0x1402cf83c` | `0x193` | 1 | 0 | - | - | 0 | `` |
| 26  | 5:1 | `0x1402cf848` | `0x17d` | 0 | 0 | - | - | 0 | `` |
| 27  | 5:2 | `0x1402cf854` | `0x155` | 1 | 0 | - | - | 0 | `` |
| 28  | 5:3 | `0x1402cf860` | `0x17b` | 0 | 0 | - | - | 0 | `` |
| 29  | 5:4 | `0x1402cf86c` | `0x146` | 0 | 0 | - | - | 0 | `` |
| 30  | 6:0 | `0x1402cf878` | `0x15b` | 1 | 1 | - | - | 0 | `` |
| 31  | 6:1 | `0x1402cf884` | `0x186` | 0 | 1 | - | - | 0 | `` |
| 32  | 6:2 | `0x1402cf890` | `0x15c` | 1 | 0 | - | - | 0 | `` |
| 33  | 6:3 | `0x1402cf89c` | `0x13e` | 1 | 0 | - | - | 0 | `` |
| 34  | 6:4 | `0x1402cf8a8` | `0x185` | 2 | 0 | - | - | 0 | `` |
| 35  | 7:0 | `0x1402cf8b4` | `0x148` | 2 | 0 | - | - | 0 | `` |
| 36  | 7:1 | `0x1402cf8c0` | `0x14a` | 2 | 0 | - | - | 0 | `` |
| 37  | 7:2 | `0x1402cf8cc` | `0x158` | 1 | 0 | `0x140002080` | 0x101 | 7 | `140002080: push r15` |
| 38  | 7:3 | `0x1402cf8d8` | `0x14d` | 3 | 0 | - | - | 0 | `` |
| 39  | 7:4 | `0x1402cf8e4` | `0x133` | 2 | 0 | - | - | 0 | `` |
| 40  | 8:0 | `0x1402cf8f0` | `0x14c` | 2 | 0 | - | - | 0 | `` |
| 41  | 8:1 | `0x1402cf8fc` | `0x18b` | 1 | 0 | - | - | 0 | `` |
| 42  | 8:2 | `0x1402cf908` | `0x18e` | 0 | 0 | - | - | 0 | `` |
| 43  | 8:3 | `0x1402cf914` | `0x177` | 1 | 0 | - | - | 0 | `` |
| 44  | 8:4 | `0x1402cf920` | `0x15d` | 1 | 0 | - | - | 0 | `` |
| 45  | 9:0 | `0x1402cf92c` | `0x140` | 1 | 0 | - | - | 0 | `` |
| 46  | 9:1 | `0x1402cf938` | `0x182` | 1 | 0 | - | - | 0 | `` |
| 47  | 9:2 | `0x1402cf944` | `0x13c` | 1 | 0 | - | - | 0 | `` |
| 48  | 9:3 | `0x1402cf950` | `0x17e` | 0 | 0 | - | - | 0 | `` |
| 49  | 9:4 | `0x1402cf95c` | `0x12b` | 1 | 0 | - | - | 0 | `` |
| 50  | 10:0 | `0x1402cf968` | `0x12c` | 1 | 0 | - | - | 0 | `` |
| 51  | 10:1 | `0x1402cf974` | `0x183` | 1 | 0 | - | - | 0 | `` |
| 52  | 10:2 | `0x1402cf980` | `0x13d` | 1 | 0 | - | - | 0 | `` |
| 53  | 10:3 | `0x1402cf98c` | `0x160` | 2 | 0 | - | - | 0 | `` |
| 54  | 10:4 | `0x1402cf998` | `0x151` | 2 | 0 | `0x140005150` | 0x147 | 4 | `140005150: push r15` |
| 55  | 11:0 | `0x1402cf9a4` | `0x172` | 1 | 0 | - | - | 0 | `` |
| 56  | 11:1 | `0x1402cf9b0` | `0x171` | 1 | 0 | - | - | 0 | `` |
| 57  | 11:2 | `0x1402cf9bc` | `0x17f` | 1 | 0 | - | - | 0 | `` |
| 58  | 11:3 | `0x1402cf9c8` | `0x16f` | 1 | 0 | - | - | 0 | `` |
| 59  | 11:4 | `0x1402cf9d4` | `0x149` | 3 | 0 | - | - | 0 | `` |
| 60  | 12:0 | `0x1402cf9e0` | `0x18f` | 1 | 0 | - | - | 0 | `` |
| 61  | 12:1 | `0x1402cf9ec` | `0x16d` | 1 | 0 | - | - | 0 | `` |
| 62  | 12:2 | `0x1402cf9f8` | `0x16c` | 1 | 0 | - | - | 0 | `` |
| 63  | 12:3 | `0x1402cfa04` | `0x187` | 1 | 0 | - | - | 0 | `` |
| 64  | 12:4 | `0x1402cfa10` | `0x16e` | 1 | 0 | - | - | 0 | `` |
| 65  | 13:0 | `0x1402cfa1c` | `0x170` | 1 | 0 | - | - | 0 | `` |
| 66  | 13:1 | `0x1402cfa28` | `0x188` | 1 | 0 | - | - | 0 | `` |
| 67  | 13:2 | `0x1402cfa34` | `0x16a` | 1 | 0 | - | - | 0 | `` |
| 68  | 13:3 | `0x1402cfa40` | `0x16b` | 1 | 0 | - | - | 0 | `` |
| 69  | 13:4 | `0x1402cfa4c` | `0x18c` | 1 | 0 | - | - | 0 | `` |
| 70  | 14:0 | `0x1402cfa58` | `0x189` | 1 | 0 | - | - | 0 | `` |
| 71  | 14:1 | `0x1402cfa64` | `0x190` | 1 | 0 | - | - | 0 | `` |
| 72  | 14:2 | `0x1402cfa70` | `0x131` | 1 | 1 | `0x140004300` | 0x150 | 8 | `140004300: push r15` |
| 73  | 14:3 | `0x1402cfa7c` | `0x121` | 1 | 0 | - | - | 0 | `` |
| 74  | 14:4 | `0x1402cfa88` | `0x12e` | 1 | 0 | - | - | 0 | `` |
| 75  | 15:0 | `0x1402cfa94` | `0x125` | 1 | 0 | - | - | 0 | `` |
| 76  | 15:1 | `0x1402cfaa0` | `0x124` | 1 | 0 | - | - | 0 | `` |
| 77  | 15:2 | `0x1402cfaac` | `0x126` | 1 | 0 | - | - | 0 | `` |
| 78  | 15:3 | `0x1402cfab8` | `0x127` | 1 | 0 | - | - | 0 | `` |
| 79  | 15:4 | `0x1402cfac4` | `0x129` | 1 | 0 | - | - | 0 | `` |
| 80  | 16:0 | `0x1402cfad0` | `0x139` | 1 | 0 | - | - | 0 | `` |
| 81  | 16:1 | `0x1402cfadc` | `0x13a` | 1 | 0 | - | - | 0 | `` |
| 82  | 16:2 | `0x1402cfae8` | `0x12d` | 1 | 0 | - | - | 0 | `` |
| 83  | 16:3 | `0x1402cfaf4` | `0x13f` | 1 | 0 | - | - | 0 | `` |
| 84  | 16:4 | `0x1402cfb00` | `0x12f` | 2 | 0 | - | - | 0 | `` |
| 85  | 17:0 | `0x1402cfb0c` | `0x141` | 0 | 0 | - | - | 0 | `` |
| 86  | 17:1 | `0x1402cfb18` | `0x179` | 0 | 0 | - | - | 0 | `` |
| 87  | 17:2 | `0x1402cfb24` | `0x162` | 1 | 0 | - | - | 0 | `` |
| 88  | 17:3 | `0x1402cfb30` | `0x161` | 0 | 1 | - | - | 0 | `` |
| 89  | 17:4 | `0x1402cfb3c` | `0x165` | 1 | 0 | `0x140004280` | 0x70 | 4 | `140004280: push rsi` |
| 90  | 18:0 | `0x1402cfb48` | `0x120` | 2 | 0 | `0x140004720` | 0xa3 | 4 | `140004720: push r14` |
| 91  | 18:1 | `0x1402cfb54` | `0x181` | 0 | 0 | - | - | 0 | `` |
| 92  | 18:2 | `0x1402cfb60` | `0x128` | 1 | 0 | - | - | 0 | `` |
| 93  | 18:3 | `0x1402cfb6c` | `0x130` | 1 | 0 | - | - | 0 | `` |
| 94  | 18:4 | `0x1402cfb78` | `0x17a` | 0 | 0 | `0x1400010a0` | 0xa3 | 4 | `1400010a0: push r14` |
| 95  | 19:0 | `0x1402cfb84` | `0x18a` | 0 | 0 | - | - | 0 | `` |
| 96  | 19:1 | `0x1402cfb90` | `0x12a` | 1 | 0 | - | - | 0 | `` |
| 97  | 19:2 | `0x1402cfb9c` | `0x122` | 2 | 0 | - | - | 0 | `` |
| 98  | 19:3 | `0x1402cfba8` | `0x11f` | 2 | 0 | - | - | 0 | `` |
| 99  | 19:4 | `0x1402cfbb4` | `0x169` | 1 | 0 | `0x140004c90` | 0xdf | 6 | `140004c90: push r15` |
| 100  | 20:0 | `0x1402cfbc0` | `0x137` | 2 | 0 | - | - | 0 | `` |
| 101  | 20:1 | `0x1402cfbcc` | `0x134` | 2 | 0 | - | - | 0 | `` |
| 102  | 20:2 | `0x1402cfbd8` | `0x136` | 2 | 0 | - | - | 0 | `` |
| 103  | 20:3 | `0x1402cfbe4` | `0x135` | 2 | 0 | - | - | 0 | `` |
| 104  | 20:4 | `0x1402cfbf0` | `0x138` | 2 | 0 | - | - | 0 | `` |
| 105  | 21:0 | `0x1402cfbfc` | `0x132` | 1 | 0 | - | - | 0 | `` |
| 106  | 21:1 | `0x1402cfc08` | `0x14e` | 2 | 0 | `0x140004d70` | 0xcb | 5 | `140004d70: push r15` |
| 107  | 21:2 | `0x1402cfc14` | `0x14f` | 2 | 0 | - | - | 0 | `` |
| 108  | 21:3 | `0x1402cfc20` | `0x13b` | 1 | 0 | - | - | 0 | `` |
| 109  | 21:4 | `0x1402cfc2c` | `0x184` | 3 | 0 | - | - | 0 | `` |
| 110  | 22:0 | `0x1402cfc38` | `0x191` | 1 | 1 | - | - | 0 | `` |
| 111  | 22:1 | `0x1402cfc44` | `0x192` | 3 | 0 | - | - | 0 | `` |
| 112  | 22:2 | `0x1402cfc50` | `0x194` | 1 | 0 | - | - | 0 | `` |
| 113  | 22:3 | `0x1402cfc5c` | `0x195` | 3 | 0 | - | - | 0 | `` |
| 114  | 22:4 | `0x1402cfc68` | `0x196` | 1 | 0 | - | - | 0 | `` |

## class_id distribution

- unique class_ids: 115
- range: `0x11f` .. `0x196` (dec 287 .. 406)
- <0x10000 (small / likely sequential IDs): 115
- >=0x10000 (hash-sized): 0
- monotonic +1 prefix length when sorted: 4
- density (unique / span): 115/120 = 0.958
- interpretation: class_ids are **small, densely packed integers** within a narrow range - they are assigned enum values, not hashes.

**All unique class_ids** (hex): 0x11f, 0x120, 0x121, 0x122, 0x124, 0x125, 0x126, 0x127, 0x128, 0x129, 0x12a, 0x12b, 0x12c, 0x12d, 0x12e, 0x12f, 0x130, 0x131, 0x132, 0x133, 0x134, 0x135, 0x136, 0x137, 0x138, 0x139, 0x13a, 0x13b, 0x13c, 0x13d, 0x13e, 0x13f, 0x140, 0x141, 0x142, 0x143, 0x144, 0x145, 0x146, 0x147, 0x148, 0x149, 0x14a, 0x14b, 0x14c, 0x14d, 0x14e, 0x14f, 0x150, 0x151, 0x152, 0x153, 0x154, 0x155, 0x156, 0x157, 0x158, 0x159, 0x15b, 0x15c, 0x15d, 0x15e, 0x160, 0x161, 0x162, 0x163, 0x164, 0x165, 0x167, 0x168, 0x169, 0x16a, 0x16b, 0x16c, 0x16d, 0x16e, 0x16f, 0x170, 0x171, 0x172, 0x173, 0x174, 0x176, 0x177, 0x178, 0x179, 0x17a, 0x17b, 0x17c, 0x17d, 0x17e, 0x17f, 0x180, 0x181, 0x182, 0x183, 0x184, 0x185, 0x186, 0x187, 0x188, 0x189, 0x18a, 0x18b, 0x18c, 0x18d, 0x18e, 0x18f, 0x190, 0x191, 0x192, 0x193, 0x194, 0x195, 0x196

## Event-name hash cross-reference (24 Stage-1 names)

**No matches** against fmix64 / fnv1a32 / fnv1a64 / murmur64a / crc32 of the 24 Stage-1 AntiCheat.* event names (full strings, and short forms with the `AntiCheat.*.` prefix stripped).

This corroborates the distribution above: class_ids are statically assigned small integers, not derived from the usermode event-name strings. The `AntiCheat.*.<Event>` naming is done at the service layer; the driver's TLV protocol uses its own numeric type-code space.

## Dispatch-site index

`mov edx, <cid> ; call 0x1400055D0` sites located in .text:

- total sites found: 13
- distinct class_ids observed at sites: 13
- class_ids in table that have at least one site: 13
- serializers resolved via RUNTIME_FUNCTION: 13
- serializers with non-empty pdata size: 13

## Anchor cross-check (class 0x176)

- recovered serializer: `0x140004ed0` (expected `0x140004ef0`) -> MISMATCH
- pdata size: 0x189
- call count in first 0x100 bytes: 6
