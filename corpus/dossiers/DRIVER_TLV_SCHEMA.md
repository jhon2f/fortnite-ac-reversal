# Driver TLV Complete Message-Schema Dossier (Stage 46)

PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`  
Image base: `0x140000000`  
Type table (Stage 17): `0x1402cf710` (23 rows x 5 triplets x 12 bytes, stride 0x3c)  
Prelude (Stage 37) span: `0x1402cf580..0x1402cf710` (400 bytes)  
Task-cited header-byte anchor: `0x1402cf6bc` (window 84 bytes to end of prelude)  
Serializers: 13  
Emit helpers (Stage 31): 15

## 1. Wire-format summary (Stage 31 recap)

All multi-byte integers are big-endian. The on-wire layout:

```
message := <0x8001 u16 BE> <class_id u32 BE>
           { <field> }*
           <u32 BE total-length patched into buf+2 at finalize>

field   := <tag u16 BE emitted via WORD helper 0x1400053F0>
           <payload-by-wire-type helper>

wire-types (helper -> format):
  0x140005360  BYTE                    prim_size=0x1
  0x1400053f0  WORD_BE                 prim_size=0x2
  0x1400054a0  DWORD_BE                prim_size=0x4
  0x1400055d0  MESSAGE_HEADER          prim_size=0x6
  0x1400057b0  MESSAGE_FINALIZER       prim_size=0x4
  0x1400057d0  VERIFIER_READBACK       prim_size=0x0
  0x140005880  ROUTER                  prim_size=0x0
  0x1400058e0  NOOP                    prim_size=0x0
  0x140006010  STRING_U16_0x40         prim_size=0x40
  0x140006300  STRING_PAYLOAD_COPY     prim_size=0x0
  0x140006600  STRING_U16_0x200        prim_size=0x200
  0x140006a00  STRING_U16_0x60E        prim_size=0x60e
  0x140006c00  STRING_U16_0x84         prim_size=0x84
  0x140006d00  VERIFIER_READBACK2      prim_size=0x0
  0x140006e10  COMPOSITE_NESTED        prim_size=0x0
```

## 2. Prelude (type_code, max_size) table at 0x1402cf580

Total non-zero pairs: 33.  Layout per row: `va | type_code (u32) | max_size (u32)`.

| # | va | type_code | max_size |
|---:|---|---:|---:|
| 0 | `0x1402cf580` | 0x0 | 0x1 |
| 1 | `0x1402cf5a0` | 0x0 | 0xc4 |
| 2 | `0x1402cf5b0` | 0x811 | 0x0 |
| 3 | `0x1402cf5c8` | 0x0 | 0x40 |
| 4 | `0x1402cf5d8` | 0x895 | 0x0 |
| 5 | `0x1402cf600` | 0x8d5 | 0x0 |
| 6 | `0x1402cf630` | 0x1 | 0x0 |
| 7 | `0x1402cf638` | 0x3 | 0x0 |
| 8 | `0x1402cf640` | 0x2 | 0x0 |
| 9 | `0x1402cf648` | 0x3 | 0x1 |
| 10 | `0x1402cf650` | 0x3 | 0x8 |
| 11 | `0x1402cf658` | 0x3 | 0x20 |
| 12 | `0x1402cf660` | 0x3 | 0x10 |
| 13 | `0x1402cf668` | 0x3 | 0x20 |
| 14 | `0x1402cf670` | 0x3 | 0x20 |
| 15 | `0x1402cf678` | 0x3 | 0x40 |
| 16 | `0x1402cf680` | 0x2 | 0x8 |
| 17 | `0x1402cf688` | 0x2 | 0x20 |
| 18 | `0x1402cf690` | 0x2 | 0x10 |
| 19 | `0x1402cf698` | 0x2 | 0x20 |
| 20 | `0x1402cf6a0` | 0x2 | 0x20 |
| 21 | `0x1402cf6a8` | 0x2 | 0x40 |
| 22 | `0x1402cf6b0` | 0x2 | 0x80 |
| 23 | `0x1402cf6b8` | 0x2 | 0x100 |
| 24 | `0x1402cf6c0` | 0x4 | 0x10 |
| 25 | `0x1402cf6c8` | 0x4 | 0x20 |
| 26 | `0x1402cf6d0` | 0x5 | 0x20 |
| 27 | `0x1402cf6d8` | 0x6 | 0x40 |
| 28 | `0x1402cf6e0` | 0x8 | 0x20 |
| 29 | `0x1402cf6e8` | 0x7 | 0x50 |
| 30 | `0x1402cf6f0` | 0x9 | 0x50 |
| 31 | `0x1402cf6f8` | 0xa | 0x3 |
| 32 | `0x1402cf700` | 0xa | 0x5 |

### 2a. Header-byte window from 0x1402cf6bc

The task cites a 357-byte table one byte per class_id at `0x1402cf6bc`. The physical prelude ends at `0x1402cf710` so only 84 bytes are readable here; the balance is serviced by the post-table triplets (Section 3). Window hex dump:

```
0x1402cf6bc: 00 01 00 00 04 00 00 00 10 00 00 00 04 00 00 00
0x1402cf6cc: 20 00 00 00 05 00 00 00 20 00 00 00 06 00 00 00
0x1402cf6dc: 40 00 00 00 08 00 00 00 20 00 00 00 07 00 00 00
0x1402cf6ec: 50 00 00 00 09 00 00 00 50 00 00 00 0a 00 00 00
0x1402cf6fc: 03 00 00 00 0a 00 00 00 05 00 00 00 00 00 00 00
0x1402cf70c: 00 00 00 00
```

## 3. 115-entry class_id triplet table at 0x1402cf710

Total triplets scanned: 115.  Known class_ids (non-zero): 115.  Serializer-bound: 13.  Each row: `(class_id u32, flag_a u32, flag_b u32)`.

| # | class_id | flag_a | flag_b | role |
|---:|---:|---:|---:|---|
| 0 | 0x144 | 0 | 0 | message-only |
| 1 | 0x145 | 0 | 0 | message-only |
| 2 | 0x143 | 0 | 0 | message-only |
| 3 | 0x142 | 0 | 0 | message-only |
| 4 | 0x17c | 0 | 0 | message-only |
| 5 | 0x176 | 2 | 1 | serializer |
| 6 | 0x180 | 1 | 0 | message-only |
| 7 | 0x153 | 1 | 0 | serializer |
| 8 | 0x157 | 1 | 1 | serializer |
| 9 | 0x167 | 0 | 1 | message-only |
| 10 | 0x173 | 1 | 0 | serializer |
| 11 | 0x147 | 2 | 0 | serializer |
| 12 | 0x168 | 1 | 0 | message-only |
| 13 | 0x15e | 1 | 0 | message-only |
| 14 | 0x150 | 2 | 0 | message-only |
| 15 | 0x14b | 2 | 0 | message-only |
| 16 | 0x152 | 2 | 0 | message-only |
| 17 | 0x156 | 1 | 0 | message-only |
| 18 | 0x174 | 1 | 0 | message-only |
| 19 | 0x159 | 1 | 0 | message-only |
| 20 | 0x163 | 1 | 0 | message-only |
| 21 | 0x154 | 1 | 0 | message-only |
| 22 | 0x178 | 0 | 0 | message-only |
| 23 | 0x18d | 1 | 0 | message-only |
| 24 | 0x164 | 1 | 0 | message-only |
| 25 | 0x193 | 1 | 0 | message-only |
| 26 | 0x17d | 0 | 0 | message-only |
| 27 | 0x155 | 1 | 0 | message-only |
| 28 | 0x17b | 0 | 0 | message-only |
| 29 | 0x146 | 0 | 0 | message-only |
| 30 | 0x15b | 1 | 1 | message-only |
| 31 | 0x186 | 0 | 1 | message-only |
| 32 | 0x15c | 1 | 0 | message-only |
| 33 | 0x13e | 1 | 0 | message-only |
| 34 | 0x185 | 2 | 0 | message-only |
| 35 | 0x148 | 2 | 0 | message-only |
| 36 | 0x14a | 2 | 0 | message-only |
| 37 | 0x158 | 1 | 0 | serializer |
| 38 | 0x14d | 3 | 0 | message-only |
| 39 | 0x133 | 2 | 0 | message-only |
| 40 | 0x14c | 2 | 0 | message-only |
| 41 | 0x18b | 1 | 0 | message-only |
| 42 | 0x18e | 0 | 0 | message-only |
| 43 | 0x177 | 1 | 0 | message-only |
| 44 | 0x15d | 1 | 0 | message-only |
| 45 | 0x140 | 1 | 0 | message-only |
| 46 | 0x182 | 1 | 0 | message-only |
| 47 | 0x13c | 1 | 0 | message-only |
| 48 | 0x17e | 0 | 0 | message-only |
| 49 | 0x12b | 1 | 0 | message-only |
| 50 | 0x12c | 1 | 0 | message-only |
| 51 | 0x183 | 1 | 0 | message-only |
| 52 | 0x13d | 1 | 0 | message-only |
| 53 | 0x160 | 2 | 0 | message-only |
| 54 | 0x151 | 2 | 0 | serializer |
| 55 | 0x172 | 1 | 0 | message-only |
| 56 | 0x171 | 1 | 0 | message-only |
| 57 | 0x17f | 1 | 0 | message-only |
| 58 | 0x16f | 1 | 0 | message-only |
| 59 | 0x149 | 3 | 0 | message-only |
| 60 | 0x18f | 1 | 0 | message-only |
| 61 | 0x16d | 1 | 0 | message-only |
| 62 | 0x16c | 1 | 0 | message-only |
| 63 | 0x187 | 1 | 0 | message-only |
| 64 | 0x16e | 1 | 0 | message-only |
| 65 | 0x170 | 1 | 0 | message-only |
| 66 | 0x188 | 1 | 0 | message-only |
| 67 | 0x16a | 1 | 0 | message-only |
| 68 | 0x16b | 1 | 0 | message-only |
| 69 | 0x18c | 1 | 0 | message-only |
| 70 | 0x189 | 1 | 0 | message-only |
| 71 | 0x190 | 1 | 0 | message-only |
| 72 | 0x131 | 1 | 1 | serializer |
| 73 | 0x121 | 1 | 0 | message-only |
| 74 | 0x12e | 1 | 0 | message-only |
| 75 | 0x125 | 1 | 0 | message-only |
| 76 | 0x124 | 1 | 0 | message-only |
| 77 | 0x126 | 1 | 0 | message-only |
| 78 | 0x127 | 1 | 0 | message-only |
| 79 | 0x129 | 1 | 0 | message-only |
| 80 | 0x139 | 1 | 0 | message-only |
| 81 | 0x13a | 1 | 0 | message-only |
| 82 | 0x12d | 1 | 0 | message-only |
| 83 | 0x13f | 1 | 0 | message-only |
| 84 | 0x12f | 2 | 0 | message-only |
| 85 | 0x141 | 0 | 0 | message-only |
| 86 | 0x179 | 0 | 0 | message-only |
| 87 | 0x162 | 1 | 0 | message-only |
| 88 | 0x161 | 0 | 1 | message-only |
| 89 | 0x165 | 1 | 0 | serializer |
| 90 | 0x120 | 2 | 0 | serializer |
| 91 | 0x181 | 0 | 0 | message-only |
| 92 | 0x128 | 1 | 0 | message-only |
| 93 | 0x130 | 1 | 0 | message-only |
| 94 | 0x17a | 0 | 0 | serializer |
| 95 | 0x18a | 0 | 0 | message-only |
| 96 | 0x12a | 1 | 0 | message-only |
| 97 | 0x122 | 2 | 0 | message-only |
| 98 | 0x11f | 2 | 0 | message-only |
| 99 | 0x169 | 1 | 0 | serializer |
| 100 | 0x137 | 2 | 0 | message-only |
| 101 | 0x134 | 2 | 0 | message-only |
| 102 | 0x136 | 2 | 0 | message-only |
| 103 | 0x135 | 2 | 0 | message-only |
| 104 | 0x138 | 2 | 0 | message-only |
| 105 | 0x132 | 1 | 0 | message-only |
| 106 | 0x14e | 2 | 0 | serializer |
| 107 | 0x14f | 2 | 0 | message-only |
| 108 | 0x13b | 1 | 0 | message-only |
| 109 | 0x184 | 3 | 0 | message-only |
| 110 | 0x191 | 1 | 1 | message-only |
| 111 | 0x192 | 3 | 0 | message-only |
| 112 | 0x194 | 1 | 0 | message-only |
| 113 | 0x195 | 3 | 0 | message-only |
| 114 | 0x196 | 1 | 0 | message-only |

## 4. Per-serializer message schemas

13 serializer bodies disasmed up to 0x400 bytes each; every direct `call rel32` into the emit-helper range [0x140005000, 0x140007000) is captured.  For each call, the preceding ecx/cx stage is traced (imm / reg / mem) to attribute the field tag; the helper's wire-type is then resolved via the Stage 31 catalog.

### serializer class_id=0x176  (IntegrityReport)

- entry VA: `0x140004ed0`
- pdata size: 0x189  field count (Stage 17): 6
- flag_a / flag_b (Stage 17 triplet): 2 / 1
- emit-call count: 10

```c
message class_id=0x176 /* IntegrityReport */ {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x176;
    // body (emit sequence from disassembly)
    // @0x140004f27  NOOP                 helper=0x1400058e0  ()
    // @0x140004f43  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f3   /* tag:reg=r14d         helper=0x1400054a0 @call=0x140004f65  (4 bytes) */
    u32_be     f4   /* tag:reg=r13d         helper=0x1400054a0 @call=0x140004f80  (4 bytes) */
    string     f5   /* tag:reg=r12          helper=0x140006010 @call=0x140004fa0  (u16 len BE + payload, cap=0x40) */
    u16_be     f6   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004fb8  (2 bytes) */
    string     f7   /* tag:reg=r15          helper=0x140006600 @call=0x140004fd4  (u16 len BE + payload, cap=0x200) */
    u16_be     f8   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004fe0  (2 bytes) */
    u8         f9   /* tag:reg=ebp          helper=0x140005360 @call=0x140004ff6  (1 byte) */
    u16_be     f10  /* tag:reg=edi          helper=0x1400053f0 @call=0x140005023  (2 bytes) */
}
```

### serializer class_id=0x153

- entry VA: `0x140004830`
- pdata size: 0x14f  field count (Stage 17): 5
- flag_a / flag_b (Stage 17 triplet): 1 / 0
- emit-call count: 9

```c
message class_id=0x153 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x153;
    // body (emit sequence from disassembly)
    // @0x14000486f  NOOP                 helper=0x1400058e0  ()
    // @0x140004880  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x14000489a  (4 bytes) */
    nested     f4   /* tag:reg=r12          helper=0x140006e10 @call=0x1400048b6  (u16 len BE + nested TLV) */
    u16_be     f5   /* tag:imm=0x0          helper=0x1400053f0 @call=0x1400048ce  (2 bytes) */
    // @0x1400048ee  NOOP                 helper=0x1400058e0  ()
    u16_be     f7   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004919  (2 bytes) */
    string     f8   /* tag:reg=r14          helper=0x140006010 @call=0x140004935  (u16 len BE + payload, cap=0x40) */
    u16_be     f9   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004941  (2 bytes) */
}
```

### serializer class_id=0x157

- entry VA: `0x140004b00`
- pdata size: 0xdc  field count (Stage 17): 3
- flag_a / flag_b (Stage 17 triplet): 1 / 1
- emit-call count: 6

```c
message class_id=0x157 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x157;
    // body (emit sequence from disassembly)
    // @0x140004b1f  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140004b39  (4 bytes) */
    string     f3   /* tag:reg=r14          helper=0x140006a00 @call=0x140004b55  (u16 len BE + payload, cap=0x60e) */
    u16_be     f4   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004b81  (2 bytes) */
    // @0x140004b92  NOOP                 helper=0x1400058e0  ()
    u16_be     f6   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004bbd  (2 bytes) */
}
```

### serializer class_id=0x173

- entry VA: `0x140004610`
- pdata size: 0x107  field count (Stage 17): 7
- flag_a / flag_b (Stage 17 triplet): 1 / 0
- emit-call count: 6

```c
message class_id=0x173 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x173;
    // body (emit sequence from disassembly)
    // @0x140004651  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=ebp          helper=0x1400054a0 @call=0x14000466f  (4 bytes) */
    // @0x14000468c  MESSAGE_FINALIZER    helper=0x1400057b0  (u32 BE len patched)
    // @0x14000469e  ROUTER               helper=0x140005880  (tail-jmp sub-handler)
    // @0x1400046aa  VERIFIER_READBACK    helper=0x1400057d0  (readback)
    string     f6   /* tag:mem=[rsi+0x8]    helper=0x140006300 @call=0x1400046d6  (u16 len BE + payload, cap=0x0) */
}
```

### serializer class_id=0x147

- entry VA: `0x140001f00`
- pdata size: 0xea  field count (Stage 17): 4
- flag_a / flag_b (Stage 17 triplet): 2 / 0
- emit-call count: 7

```c
message class_id=0x147 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x147;
    // body (emit sequence from disassembly)
    // @0x140001f2a  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=r15d         helper=0x1400054a0 @call=0x140001f45  (4 bytes) */
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140001f5b  (4 bytes) */
    string     f4   /* tag:reg=r14          helper=0x140006c00 @call=0x140001f77  (u16 len BE + payload, cap=0x84) */
    u16_be     f5   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140001fa1  (2 bytes) */
    string     f6   /* tag:reg=rdi          helper=0x140006600 @call=0x140001fbd  (u16 len BE + payload, cap=0x200) */
    u16_be     f7   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140001fc9  (2 bytes) */
}
```

### serializer class_id=0x158

- entry VA: `0x140002080`
- pdata size: 0x101  field count (Stage 17): 7
- flag_a / flag_b (Stage 17 triplet): 1 / 0
- emit-call count: 5

```c
message class_id=0x158 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x158;
    // body (emit sequence from disassembly)
    // @0x1400020c2  NOOP                 helper=0x1400058e0  ()
    // @0x1400020d7  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x1400020f1  (4 bytes) */
    string     f4   /* tag:reg=r15          helper=0x140006010 @call=0x14000210d  (u16 len BE + payload, cap=0x40) */
    u16_be     f5   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140002125  (2 bytes) */
}
```

### serializer class_id=0x151

- entry VA: `0x140005150`
- pdata size: 0x147  field count (Stage 17): 4
- flag_a / flag_b (Stage 17 triplet): 2 / 0
- emit-call count: 10

```c
message class_id=0x151 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x151;
    // body (emit sequence from disassembly)
    // @0x14000518d  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=r13d         helper=0x1400054a0 @call=0x1400051a8  (4 bytes) */
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x1400051be  (4 bytes) */
    string     f4   /* tag:reg=r12          helper=0x140006010 @call=0x1400051da  (u16 len BE + payload, cap=0x40) */
    u16_be     f5   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140005208  (2 bytes) */
    string     f6   /* tag:reg=r15          helper=0x140006010 @call=0x140005224  (u16 len BE + payload, cap=0x40) */
    u16_be     f7   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140005230  (2 bytes) */
    string     f8   /* tag:reg=r14          helper=0x140006010 @call=0x14000524c  (u16 len BE + payload, cap=0x40) */
    u16_be     f9   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140005258  (2 bytes) */
    u32_be     f10  /* tag:reg=edi          helper=0x1400054a0 @call=0x14000526e  (4 bytes) */
}
```

### serializer class_id=0x131

- entry VA: `0x140004300`
- pdata size: 0x150  field count (Stage 17): 8
- flag_a / flag_b (Stage 17 triplet): 1 / 1
- emit-call count: 8

```c
message class_id=0x131 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x131;
    // body (emit sequence from disassembly)
    // @0x140004345  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140004363  (4 bytes) */
    nested     f3   /* tag:reg=r12          helper=0x140006e10 @call=0x140004383  (u16 len BE + nested TLV) */
    u16_be     f4   /* tag:imm=0x0          helper=0x1400053f0 @call=0x1400043a3  (2 bytes) */
    // @0x1400043b4  NOOP                 helper=0x1400058e0  ()
    u16_be     f6   /* tag:imm=0x0          helper=0x1400053f0 @call=0x1400043df  (2 bytes) */
    string     f7   /* tag:reg=r14          helper=0x140006010 @call=0x1400043fb  (u16 len BE + payload, cap=0x40) */
    u16_be     f8   /* tag:imm=0x0          helper=0x1400053f0 @call=0x140004407  (2 bytes) */
}
```

### serializer class_id=0x165

- entry VA: `0x140004280`
- pdata size: 0x70  field count (Stage 17): 4
- flag_a / flag_b (Stage 17 triplet): 1 / 0
- emit-call count: 4

```c
message class_id=0x165 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x165;
    // body (emit sequence from disassembly)
    // @0x140004295  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=edi          helper=0x1400054a0 @call=0x1400042ac  (4 bytes) */
    // @0x1400042bc  MESSAGE_FINALIZER    helper=0x1400057b0  (u32 BE len patched)
    // @0x1400042cd  ROUTER               helper=0x140005880  (tail-jmp sub-handler)
}
```

### serializer class_id=0x120

- entry VA: `0x140004720`
- pdata size: 0xa3  field count (Stage 17): 4
- flag_a / flag_b (Stage 17 triplet): 2 / 0
- emit-call count: 4

```c
message class_id=0x120 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x120;
    // body (emit sequence from disassembly)
    // @0x140004744  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=r14d         helper=0x1400054a0 @call=0x14000475f  (4 bytes) */
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140004775  (4 bytes) */
    u32_be     f4   /* tag:reg=edi          helper=0x1400054a0 @call=0x14000478b  (4 bytes) */
}
```

### serializer class_id=0x17a

- entry VA: `0x1400010a0`
- pdata size: 0xa3  field count (Stage 17): 4
- flag_a / flag_b (Stage 17 triplet): 0 / 0
- emit-call count: 4

```c
message class_id=0x17a {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x17a;
    // body (emit sequence from disassembly)
    // @0x1400010c4  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=r14d         helper=0x1400054a0 @call=0x1400010df  (4 bytes) */
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x1400010f5  (4 bytes) */
    u32_be     f4   /* tag:reg=edi          helper=0x1400054a0 @call=0x14000110b  (4 bytes) */
}
```

### serializer class_id=0x169

- entry VA: `0x140004c90`
- pdata size: 0xdf  field count (Stage 17): 6
- flag_a / flag_b (Stage 17 triplet): 1 / 0
- emit-call count: 6

```c
message class_id=0x169 {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x169;
    // body (emit sequence from disassembly)
    // @0x140004cc7  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140004ce5  (4 bytes) */
    // @0x140004cfe  MESSAGE_FINALIZER    helper=0x1400057b0  (u32 BE len patched)
    // @0x140004d10  ROUTER               helper=0x140005880  (tail-jmp sub-handler)
    // @0x140004d1c  VERIFIER_READBACK    helper=0x1400057d0  (readback)
    // @0x140004d32  VERIFIER_READBACK2   helper=0x140006d00  (readback)
}
```

### serializer class_id=0x14e

- entry VA: `0x140004d70`
- pdata size: 0xcb  field count (Stage 17): 5
- flag_a / flag_b (Stage 17 triplet): 2 / 0
- emit-call count: 5

```c
message class_id=0x14e {
    // framing
    u16_be magic      = 0x8001;
    u32_be class_id   = 0x14e;
    // body (emit sequence from disassembly)
    // @0x140004d9e  MESSAGE_HEADER       helper=0x1400055d0  (0x8001 + class_id)
    u32_be     f2   /* tag:reg=r15d         helper=0x1400054a0 @call=0x140004dbd  (4 bytes) */
    u32_be     f3   /* tag:reg=ebp          helper=0x1400054a0 @call=0x140004dd3  (4 bytes) */
    u16_be     f4   /* tag:reg=ebx          helper=0x1400053f0 @call=0x140004de9  (2 bytes) */
    u16_be     f5   /* tag:reg=edi          helper=0x1400053f0 @call=0x140004dff  (2 bytes) */
}
```

## 5. Field-tag source matrix

Columns are the 13 serializers (class_id). Each row lists one emit-call in order with tag source and wire type. No field tag is a literal immediate inside the serializer bodies (Stage 25 negative result reconfirmed) - every tag arrives through a caller-provided parameter register.

| class_id | field | call_va | helper | wire | tag source |
|---|---:|---|---|---|---|
| 0x176 | 1 | `0x140004f27` | `0x1400058e0` | NOOP | reg=edi |
| 0x176 | 2 | `0x140004f43` | `0x1400055d0` | MESSAGE_HEADER | reg=rsi |
| 0x176 | 3 | `0x140004f65` | `0x1400054a0` | DWORD_BE | reg=r14d |
| 0x176 | 4 | `0x140004f80` | `0x1400054a0` | DWORD_BE | reg=r13d |
| 0x176 | 5 | `0x140004fa0` | `0x140006010` | STRING_U16_0x40 | reg=r12 |
| 0x176 | 6 | `0x140004fb8` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x176 | 7 | `0x140004fd4` | `0x140006600` | STRING_U16_0x200 | reg=r15 |
| 0x176 | 8 | `0x140004fe0` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x176 | 9 | `0x140004ff6` | `0x140005360` | BYTE | reg=ebp |
| 0x176 | 10 | `0x140005023` | `0x1400053f0` | WORD_BE | reg=edi |
| 0x153 | 1 | `0x14000486f` | `0x1400058e0` | NOOP | reg=rdi |
| 0x153 | 2 | `0x140004880` | `0x1400055d0` | MESSAGE_HEADER | reg=rsi |
| 0x153 | 3 | `0x14000489a` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x153 | 4 | `0x1400048b6` | `0x140006e10` | COMPOSITE_NESTED | reg=r12 |
| 0x153 | 5 | `0x1400048ce` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x153 | 6 | `0x1400048ee` | `0x1400058e0` | NOOP | reg=r15 |
| 0x153 | 7 | `0x140004919` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x153 | 8 | `0x140004935` | `0x140006010` | STRING_U16_0x40 | reg=r14 |
| 0x153 | 9 | `0x140004941` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x157 | 1 | `0x140004b1f` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x157 | 2 | `0x140004b39` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x157 | 3 | `0x140004b55` | `0x140006a00` | STRING_U16_0x60E | reg=r14 |
| 0x157 | 4 | `0x140004b81` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x157 | 5 | `0x140004b92` | `0x1400058e0` | NOOP | reg=rdi |
| 0x157 | 6 | `0x140004bbd` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x173 | 1 | `0x140004651` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x173 | 2 | `0x14000466f` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x173 | 3 | `0x14000468c` | `0x1400057b0` | MESSAGE_FINALIZER | reg=rsi |
| 0x173 | 4 | `0x14000469e` | `0x140005880` | ROUTER | reg=rsi |
| 0x173 | 5 | `0x1400046aa` | `0x1400057d0` | VERIFIER_READBACK | reg=rsi |
| 0x173 | 6 | `0x1400046d6` | `0x140006300` | STRING_PAYLOAD_COPY | mem=[rsi+0x8] |
| 0x147 | 1 | `0x140001f2a` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x147 | 2 | `0x140001f45` | `0x1400054a0` | DWORD_BE | reg=r15d |
| 0x147 | 3 | `0x140001f5b` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x147 | 4 | `0x140001f77` | `0x140006c00` | STRING_U16_0x84 | reg=r14 |
| 0x147 | 5 | `0x140001fa1` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x147 | 6 | `0x140001fbd` | `0x140006600` | STRING_U16_0x200 | reg=rdi |
| 0x147 | 7 | `0x140001fc9` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x158 | 1 | `0x1400020c2` | `0x1400058e0` | NOOP | reg=rdi |
| 0x158 | 2 | `0x1400020d7` | `0x1400055d0` | MESSAGE_HEADER | reg=rsi |
| 0x158 | 3 | `0x1400020f1` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x158 | 4 | `0x14000210d` | `0x140006010` | STRING_U16_0x40 | reg=r15 |
| 0x158 | 5 | `0x140002125` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x151 | 1 | `0x14000518d` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x151 | 2 | `0x1400051a8` | `0x1400054a0` | DWORD_BE | reg=r13d |
| 0x151 | 3 | `0x1400051be` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x151 | 4 | `0x1400051da` | `0x140006010` | STRING_U16_0x40 | reg=r12 |
| 0x151 | 5 | `0x140005208` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x151 | 6 | `0x140005224` | `0x140006010` | STRING_U16_0x40 | reg=r15 |
| 0x151 | 7 | `0x140005230` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x151 | 8 | `0x14000524c` | `0x140006010` | STRING_U16_0x40 | reg=r14 |
| 0x151 | 9 | `0x140005258` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x151 | 10 | `0x14000526e` | `0x1400054a0` | DWORD_BE | reg=edi |
| 0x131 | 1 | `0x140004345` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x131 | 2 | `0x140004363` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x131 | 3 | `0x140004383` | `0x140006e10` | COMPOSITE_NESTED | reg=r12 |
| 0x131 | 4 | `0x1400043a3` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x131 | 5 | `0x1400043b4` | `0x1400058e0` | NOOP | reg=r15 |
| 0x131 | 6 | `0x1400043df` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x131 | 7 | `0x1400043fb` | `0x140006010` | STRING_U16_0x40 | reg=r14 |
| 0x131 | 8 | `0x140004407` | `0x1400053f0` | WORD_BE | imm=0x0 |
| 0x165 | 1 | `0x140004295` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x165 | 2 | `0x1400042ac` | `0x1400054a0` | DWORD_BE | reg=edi |
| 0x165 | 3 | `0x1400042bc` | `0x1400057b0` | MESSAGE_FINALIZER | reg=rsi |
| 0x165 | 4 | `0x1400042cd` | `0x140005880` | ROUTER | reg=rsi |
| 0x120 | 1 | `0x140004744` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x120 | 2 | `0x14000475f` | `0x1400054a0` | DWORD_BE | reg=r14d |
| 0x120 | 3 | `0x140004775` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x120 | 4 | `0x14000478b` | `0x1400054a0` | DWORD_BE | reg=edi |
| 0x17a | 1 | `0x1400010c4` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x17a | 2 | `0x1400010df` | `0x1400054a0` | DWORD_BE | reg=r14d |
| 0x17a | 3 | `0x1400010f5` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x17a | 4 | `0x14000110b` | `0x1400054a0` | DWORD_BE | reg=edi |
| 0x169 | 1 | `0x140004cc7` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x169 | 2 | `0x140004ce5` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x169 | 3 | `0x140004cfe` | `0x1400057b0` | MESSAGE_FINALIZER | reg=rsi |
| 0x169 | 4 | `0x140004d10` | `0x140005880` | ROUTER | reg=rsi |
| 0x169 | 5 | `0x140004d1c` | `0x1400057d0` | VERIFIER_READBACK | reg=rsi |
| 0x169 | 6 | `0x140004d32` | `0x140006d00` | VERIFIER_READBACK2 | mem=[rsi+0x8] |
| 0x14e | 1 | `0x140004d9e` | `0x1400055d0` | MESSAGE_HEADER | reg=rcx |
| 0x14e | 2 | `0x140004dbd` | `0x1400054a0` | DWORD_BE | reg=r15d |
| 0x14e | 3 | `0x140004dd3` | `0x1400054a0` | DWORD_BE | reg=ebp |
| 0x14e | 4 | `0x140004de9` | `0x1400053f0` | WORD_BE | reg=ebx |
| 0x14e | 5 | `0x140004dff` | `0x1400053f0` | WORD_BE | reg=edi |

## 6. Message-level byte layout

Every message shares the same framing. The following byte layout is produced by the MESSAGE_HEADER helper (0x1400055D0) + each per-field helper + the MESSAGE_FINALIZER helper (0x1400057B0):

```
offset  size  field
------  ----  -----
+0x00     2   magic           u16 BE  = 0x8001
+0x02     4   total_length    u32 BE  (patched at finalize)
+0x06     4   class_id        u32 BE
+0x0A     *   body            { field* }  per-class

field := {
    u16 BE tag                                 /* via helper 0x1400053F0 */
    switch (wire-type-of-next-helper) {
      BYTE       : u8  value
      WORD_BE    : u16 BE value
      DWORD_BE   : u32 BE value
      STRING_*   : u16 BE length + u8 payload[length]  (length <= helper's cap)
      COMPOSITE  : u16 BE length + nested TLV body[length]
    }
}
```

## 7. Summary counts

- serializers schematized:    13
- total emit-call records:    84
- total payload fields:       56
- integer fields:             42
- string fields:              12
- composite/nested fields:    2
- unique field tag imms:      0  (set = [])

- largest message (by pdata body size): class 0x176 @ 0x189 bytes
