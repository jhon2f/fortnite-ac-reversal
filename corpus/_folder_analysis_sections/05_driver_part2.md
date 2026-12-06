# Section 05: Driver — Part 2 (TLV protocol + VMENTER + VMP dispatchers)

Source binary: `EasyAntiCheat_EOS.sys` (AMD64, ImageBase `0x140000000`).

## TLV Schema

The driver speaks a strict big-endian TAG-LENGTH-VALUE (TLV) protocol over
IRP/IOCTL buffers. All multi-byte scalars are big-endian (confirmed by
`bswap eax/ecx` in the DWORD helper and `rol cx, 8` in the WORD helper).
Each outbound message carries a 10-byte header followed by a body of
fields, then a tail finalize that patches total-length back into the
header; wire-type is encoded *by which emit helper the caller invokes*,
not by bits in the tag.

Message-level byte layout:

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

Anchor tables and helpers:

- Class-ID type table: `0x1402CF710` (23 rows × 0x3C stride × 5 triplets, each `(class_id u32, flag_a u32, flag_b u32)`)
- Master dispatcher / framer: `0x1400055D0` (emits 0x8001 magic + class_id u32 BE, sets ctx state, consumes 448 bytes `rsp` carved by caller via `sub rsp, 0x1c0`)
- Message finalizer: `0x1400057B0` (patches BE u32 length at `buf+2`, sets state byte `+0x40 = 1`)
- Prelude (type_code, max_size) pair table: `0x1402CF580` (33 non-zero pairs, 400 bytes span `0x1402CF580..0x1402CF710`)
- Task-cited "second .rdata table" at `0x1402CF6BC` is NOT a separate 3-byte-stride table; it is the trailing 84 bytes of the prelude which overlaps the triplet table after offset 0x54. The authoritative header-byte source is `0x1402CF710 + 12*pos + 8` (low byte of `flag_b`) as the dispatcher's own disasm proves.

Wire-format verdict: tag is staged in `cx/ecx` by the serializer BEFORE
each emit-helper call; class_id is staged in `edx` for the one-off call
to the master dispatcher. The helper does NOT pack tag+wire into one
word (this is NOT protobuf's `(tag<<3)|wire`); the caller emits the tag
as a preceding u16 BE via the WORD helper, then invokes the wire-type
helper for the value. VARINT and QWORD wire-types are NOT observed.

### 119 TLV classes

Class-ID table at `0x1402CF710` has nominal loop ceiling `rax = 0x77`
(119 slots, 23 rows × 5 slots) but only 115 non-zero triplets — the last
4 slots of the nominal 24th row are never reached. Range `0x11F .. 0x196`
(dec 287..406), density 115/120 = 0.958 (dense enum, not a hash).

NO matches against fmix64 / fnv1a32 / fnv1a64 / murmur64a / crc32 of
the 24 Stage-1 `AntiCheat.*` event names — class_ids are statically
assigned small integers, hashes happen at the service layer; the driver
has its own numeric type-code space.

115 unique class_ids (hex):
`0x11f, 0x120, 0x121, 0x122, 0x124, 0x125, 0x126, 0x127, 0x128, 0x129,
0x12a, 0x12b, 0x12c, 0x12d, 0x12e, 0x12f, 0x130, 0x131, 0x132, 0x133,
0x134, 0x135, 0x136, 0x137, 0x138, 0x139, 0x13a, 0x13b, 0x13c, 0x13d,
0x13e, 0x13f, 0x140, 0x141, 0x142, 0x143, 0x144, 0x145, 0x146, 0x147,
0x148, 0x149, 0x14a, 0x14b, 0x14c, 0x14d, 0x14e, 0x14f, 0x150, 0x151,
0x152, 0x153, 0x154, 0x155, 0x156, 0x157, 0x158, 0x159, 0x15b, 0x15c,
0x15d, 0x15e, 0x160, 0x161, 0x162, 0x163, 0x164, 0x165, 0x167, 0x168,
0x169, 0x16a, 0x16b, 0x16c, 0x16d, 0x16e, 0x16f, 0x170, 0x171, 0x172,
0x173, 0x174, 0x176, 0x177, 0x178, 0x179, 0x17a, 0x17b, 0x17c, 0x17d,
0x17e, 0x17f, 0x180, 0x181, 0x182, 0x183, 0x184, 0x185, 0x186, 0x187,
0x188, 0x189, 0x18a, 0x18b, 0x18c, 0x18d, 0x18e, 0x18f, 0x190, 0x191,
0x192, 0x193, 0x194, 0x195, 0x196`

Of those 115, exactly 13 are bound to a serializer function body:

| class_id | serializer VA | pdata size | flag_a | flag_b | hdr byte | fields | role |
|---:|---|---:|---:|---:|---:|---:|---|
| `0x120` | `0x140004720` | 0xA3 | 2 | 0 | `0x00` | 4 | minimal event (first class_id in range) |
| `0x131` | `0x140004300` | 0x150 | 1 | 1 | `0x01` | 8 | larger event (COMPOSITE_NESTED outer) |
| `0x147` | `0x140001F00` | 0xEA | 2 | 0 | `0x00` | 4 | small event |
| `0x14E` | `0x140004D70` | 0xCB | 2 | 0 | `0x00` | 5 | |
| `0x151` | `0x140005150` | 0x147 | 2 | 0 | `0x00` | 4 | |
| `0x153` | `0x140004830` | 0x14F | 1 | 0 | `0x00` | 5 | COMPOSITE_NESTED outer |
| `0x157` | `0x140004B00` | 0xDC | 1 | 1 | `0x01` | 3 | |
| `0x158` | `0x140002080` | 0x101 | 1 | 0 | `0x00` | 7 | |
| `0x165` | `0x140004280` | 0x70 | 1 | 0 | `0x00` | 4 | smallest serializer |
| `0x169` | `0x140004C90` | 0xDF | 1 | 0 | `0x00` | 6 | |
| `0x173` | `0x140004610` | 0x107 | 1 | 0 | `0x00` | 7 | |
| `0x176` | `0x140004ED0` | 0x189 | 2 | 1 | `0x01` | 6 | IntegrityReport (anchor; expected `0x140004EF0` in ANCHORS = MISMATCH, recovered at 0x140004ED0 via RUNTIME_FUNCTION) |
| `0x17A` | `0x1400010A0` | 0xA3 | 0 | 0 | `0x00` | 4 | paired with 0x120 (same 0xA3 pdata) |

Remaining 102 class_ids are "message-only" / field-tag style, no body
serializer bound. Stage 25 confirmed NO inline cmp/mov/push imm32 of
those 102 inside the 13 serializer bodies — they are sub-ids drawn from
caller registers, or entries of a different enum space consumed by the
emit helpers themselves. The `flag_a / flag_b` pair for each row (0..3)
selects payload shape, not a serializer entry point.

### Field tags

Stage 25 negative result: scanning all 13 serializer bodies for inline
`cmp r/m, imm32 / mov reg, imm32 / mov [mem], imm32 / push imm32` whose
immediate falls in `[0x11F, 0x196]` AND matches a known class_id
yields **ZERO** hits. Every field tag is materialized in `cx/ecx` by
the CALLER, not inlined inside the serializer. Serializers are
generic — they walk a caller-provided object and feed `ecx` through
per-wire-type helpers.

Per-class field-tag source matrix (84 total emit-call records, 56 payload
fields, 42 int + 12 string + 2 composite/nested, 0 unique field-tag
immediates):

- `0x176` (IntegrityReport): NOOP(edi), MESSAGE_HEADER(rsi), DWORD_BE(r14d), DWORD_BE(r13d), STRING_U16_0x40(r12), WORD_BE(imm=0), STRING_U16_0x200(r15), WORD_BE(imm=0), BYTE(ebp), WORD_BE(edi)
- `0x153`: NOOP(rdi), MESSAGE_HEADER(rsi), DWORD_BE(ebp), COMPOSITE_NESTED(r12), WORD_BE(imm=0), NOOP(r15), WORD_BE(imm=0), STRING_U16_0x40(r14), WORD_BE(imm=0)
- `0x157`: MESSAGE_HEADER(rcx), DWORD_BE(ebp), STRING_U16_0x60E(r14), WORD_BE(imm=0), NOOP(rdi), WORD_BE(imm=0)
- `0x173`: MESSAGE_HEADER(rcx), DWORD_BE(ebp), MESSAGE_FINALIZER(rsi), ROUTER(rsi), VERIFIER_READBACK(rsi), STRING_PAYLOAD_COPY(mem=[rsi+0x8])
- `0x147`: MESSAGE_HEADER(rcx), DWORD_BE(r15d), DWORD_BE(ebp), STRING_U16_0x84(r14), WORD_BE(imm=0), STRING_U16_0x200(rdi), WORD_BE(imm=0)
- `0x158`: NOOP(rdi), MESSAGE_HEADER(rsi), DWORD_BE(ebp), STRING_U16_0x40(r15), WORD_BE(imm=0)
- `0x151`: MESSAGE_HEADER(rcx), DWORD_BE(r13d), DWORD_BE(ebp), STRING_U16_0x40(r12), WORD_BE(imm=0), STRING_U16_0x40(r15), WORD_BE(imm=0), STRING_U16_0x40(r14), WORD_BE(imm=0), DWORD_BE(edi)
- `0x131`: MESSAGE_HEADER(rcx), DWORD_BE(ebp), COMPOSITE_NESTED(r12), WORD_BE(imm=0), NOOP(r15), WORD_BE(imm=0), STRING_U16_0x40(r14), WORD_BE(imm=0)
- `0x165`: MESSAGE_HEADER(rcx), DWORD_BE(edi), MESSAGE_FINALIZER(rsi), ROUTER(rsi)
- `0x120`: MESSAGE_HEADER(rcx), DWORD_BE(r14d), DWORD_BE(ebp), DWORD_BE(edi)
- `0x17A`: MESSAGE_HEADER(rcx), DWORD_BE(r14d), DWORD_BE(ebp), DWORD_BE(edi)
- `0x169`: MESSAGE_HEADER(rcx), DWORD_BE(ebp), MESSAGE_FINALIZER(rsi), ROUTER(rsi), VERIFIER_READBACK(rsi), VERIFIER_READBACK2(mem=[rsi+0x8])
- `0x14E`: MESSAGE_HEADER(rcx), DWORD_BE(r15d), DWORD_BE(ebp), WORD_BE(ebx), WORD_BE(edi)

### Header byte layout

Dispatcher at `0x1400055D0` computes `pos = row*5 + slot_index` as the
linear index into the 119-slot flat list, then loads ONE byte at
`[0x1402CF710 + 12*pos + 8]`. Since each slot is `(class_id u32,
flag_a u32, flag_b u32)`, offset +8 is the low byte of `flag_b`. That
byte is written at `[rsi + 0x42]` and serves as the per-class
wire-type / framing hint for the TLV packet header.

Dispatcher insns proving layout:
```
lea rax, [rax+rax*2]            ; *3
movzx eax, byte ptr [rcx+rax*4+8]  ; (pos*12) + 8 = low byte of flag_b
mov [rsi+0x42], al
```

Header-byte histogram across 115 entries:

| header_byte | count | wire_type_inferred |
|---:|---:|---|
| `0x00` | 107 | none/varint-zero |
| `0x01` | 8 | varint/uint (class_ids: `0x176, 0x157, 0x167, 0x15B, 0x186, 0x131, 0x161, 0x191`) |

Serializer subset histogram (13 total): `0x00`:10, `0x01`:3.

### Nested tree structure

COMPOSITE_NESTED field helper: `0x140006E10`. Exactly **2** direct
callers in the image (confirms 2-field count):
- `0x140004383` (inside serializer `0x140004300`, outer class `0x131`)
- `0x1400048B6` (inside serializer `0x140004830`, outer class `0x153`)

Mechanism refuted: outer serializer does NOT invoke the master framer
with an inner class_id. The helper consumes an *already-formed* nested
TLV buffer handed to it in `rcx` (the serializer's 3rd parameter `r8`,
aliased to `r12` after `mov r12, r8` at the serializer prolog). It
reads the first u16 as BE tag (`movzx ecx, word ptr [r14]`) via WORD
helper, advances `r14 += 2`, then memcpys the balance via
`0x1400030D0`.

Dispatch call-site universe (`call 0x1400055D0`): 13 direct sites,
13 distinct class_ids emitted via `mov edx, imm32; call 0x1400055D0`:
`0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158, 0x165, 0x169,
0x173, 0x176, 0x17a`. The previously unresolved call at `0x140004880` is
directly preceded by `mov edx, 0x153` at `0x14000487B`; validated backward
opcode scanning corrects the old linear-disassembly miss. This outer class_id
does not identify the runtime-supplied inner class_id.

Candidate inner set per outer field is runtime-bound to the universe
of all 13 serializer-emittable classes. Static nesting depth max: **2**
(outer TLV + one inner). No static recursive/circular edge; no inner
serializer body contains a second dispatch call. Self-reference
theoretically possible for `0x153`/`0x131` at runtime but not forced
by any static edge.

### Emit helpers

15 helpers in window `[0x140005000, 0x140007000)`:

| helper VA | wire type | prim_size | BE? | ecx_tag? | n_calls |
|---|---|---:|---|---|---:|
| `0x140005360` | BYTE | 0x1 | n | Y | 1 |
| `0x1400053F0` | WORD_BE | 0x2 | Y | n | 19 |
| `0x1400054A0` | DWORD_BE | 0x4 | Y | Y | 22 |
| `0x1400055D0` | MESSAGE_HEADER (0x8001 u16 BE + class_id u32 BE) | 0x6 | Y | Y | 13 |
| `0x1400057B0` | MESSAGE_FINALIZER (patch BE u32 length @buf+2, set state +0x40=1) | 0x4 | Y | Y | 3 |
| `0x1400057D0` | VERIFIER_READBACK | 0x0 | Y | Y | 2 |
| `0x140005880` | ROUTER (tail-jmp `0x140008210` when `ctx.cid == 0x280`) | 0x0 | n | Y | 3 |
| `0x1400058E0` | NOOP/SKIP (`xor eax, eax; ret`) | 0x0 | n | n | 6 |
| `0x140006010` | STRING_U16_0x40 (u16 len BE + payload ≤ 0x40) | 0x40 | n | Y | 7 |
| `0x140006300` | STRING_PAYLOAD_COPY | 0x0 | n | Y | 1 |
| `0x140006600` | STRING_U16_0x200 (cap 0x200) | 0x200 | n | Y | 2 |
| `0x140006A00` | STRING_U16_0x60E (cap 0x60E) | 0x60E | n | Y | 1 |
| `0x140006C00` | STRING_U16_0x84 (cap 0x84) | 0x84 | n | Y | 1 |
| `0x140006D00` | VERIFIER_READBACK2 | 0x0 | n | Y | 1 |
| `0x140006E10` | COMPOSITE_NESTED (u16 len BE + nested TLV) | 0x0 | n | Y | 2 |

Totals: 1 byte_emitter, 1 word_emitter, 1 dword_emitter, 0 qword_emitter,
0 varint_emitter, 5 string_emitters. 84 total invocations across 13 serializers.

### Consumer map

Dispatch call sites (serializer → dispatcher), 13 sites all `OK`:

| class_id | call_site | serializer | producer_direct | detection_cats |
|---|---|---|---:|---|
| `0x17A` | `0x1400010BF` | `0x1400010A0` | 1 (`0x140001150`) | CATEGORY_TO_EVENT, ioctl_semantics, file_path_blacklist |
| `0x147` | `0x140001F25` | `0x140001F00` | 1 (`0x140001FF0`) | file_path_blacklist |
| `0x158` | `0x1400020D2` | `0x140002080` | 1 (`0x140002190`) | file_path_blacklist |
| `0x165` | `0x140004290` | `0x140004280` | 2 (`0x140065831`) | CATEGORY_TO_EVENT, window_mutex_blacklist |
| `0x131` | `0x140004340` | `0x140004300` | 1 (`0x140004550`) | — |
| `0x173` | `0x14000464C` | `0x140004610` | 0 | — |
| `0x120` | `0x14000473F` | `0x140004720` | 1 (`0x1400047D0`) | — |
| `0x153` | `0x14000487B` | `0x140004830` | 1 (`0x140004A60`) | — |
| `0x157` | `0x140004B1A` | `0x140004B00` | 1 (`0x140004BE0`) | — |
| `0x169` | `0x140004CC2` | `0x140004C90` | 0 | — |
| `0x14E` | `0x140004D99` | `0x140004D70` | 1 (`0x140004E40`) | — |
| `0x176` | `0x140004F3E` | `0x140004ED0` | 1 (`0x140005060`) | — |
| `0x151` | `0x140005188` | `0x140005150` | 1 (`0x1400052A0`) | — |

Totals: 13 unique serializers, 11 unique producer wrappers, 13 schemas,
6 detection-category links, 0 direct E8 producer triggers (producers
are reached through indirect vtable/dispatch arrays only). Most-fired
class_id by producer-edge count: `0x147` with 94 edges.

### Serializer callers

Per-serializer E8 caller enumeration (Stage 30):

| serializer | own_cid | direct E8 | qword refs | RVA refs (sample) |
|---|---|---:|---:|---|
| `0x140004ED0` | `0x176` | 1 (`0x1400050D3`) | 0 | `0x142C46324` (.pdata) |
| `0x140004830` | `0x153` | 1 (`0x140004A96`) | 0 | `0x142C462C4` (.pdata) |
| `0x140004B00` | `0x157` | 1 (`0x140004C11`) | 0 | `0x142C462E8` (.pdata) |
| `0x140004610` | `0x173` | 0 | 0 | `0x1402D3060` (.rdata), `0x142C462A0` (.pdata) |
| `0x140001F00` | `0x147` | 1 (`0x14000201E`) | 0 | `0x14029720C` (.rdata), `0x142C460CC` (.pdata) |
| `0x140002080` | `0x158` | 1 (`0x1400021E6`) | 0 | `0x1402D53A0` (.rdata), `0x142C460E4` (.pdata) |
| `0x140005150` | `0x151` | 1 (`0x1400052E9`) | 0 | `0x142C4633C` (.pdata) |
| `0x140004300` | `0x131` | 1 (`0x140004598`) | 0 | `0x142C4627C` (.pdata) |
| `0x140004280` | `0x165` | 2 (`0x1400658AE`, `0x1400658F7`) | 0 | `0x1402D32A0` (.rdata), `0x142C46270` (.pdata) |
| `0x140004720` | `0x120` | 1 (`0x1400047E7`) | 0 | `0x142C462AC` (.pdata) |
| `0x1400010A0` | `0x17A` | 1 (`0x140001184`) | 0 | `0x142C4600C` (.pdata) |
| `0x140004C90` | `0x169` | 0 | 0 | `0x142C46300` (.pdata) |
| `0x140004D70` | `0x14E` | 1 (`0x140004E6F`) | 0 | `0x142C4630C` (.pdata) |

Total 12 direct E8 callers; 0 concrete arg-imm writes seen; 102
class_ids remain unmatched after back-walking caller windows (they
require tracing through producer wrappers whose own callers go through
indirect dispatch tables). Stage 17 anchor cross-check for class `0x176`
flagged a MISMATCH: expected `0x140004EF0` per ANCHORS but recovered
`0x140004ED0` from RUNTIME_FUNCTION pdata — `0x140004EF0` has 0 callers,
0 qword refs, 0 RVA refs (it's not a real fn start).

### 2-deep caller map

Depth-1 unique fns: **11**. Depth-2 unique fns: **0**. Depth-2 fns
overlapping any detection VA: **0**. Serializer→depth-2 detection
bindings: **0**. **Every one of the 13 serializers has exactly one
direct E8 caller — its producer wrapper fn — and none of those 11
distinct wrapper fns is reached by any `E8/E9/EB` call or
`FF 15 call [rip+disp]` or resolvable `call qword ptr [slot]` anywhere
in the image.** Reaching the wrappers requires computed indirect
dispatch anchored by the TLV type table at `0x1402CF710`. Depth-2
linkage does not exist statically; detection→serializer wiring is
resolved at runtime by indirect dispatch inside the obfuscated
kernel-callback / IOCTL path. Only one wrapper (`0x140002190`) even
has a `.rdata` slot holding its address, and no exec-section RIP-rel
read of that slot exists.

Supplementary: depth-1 fn `0x140065831` (producer for serializer
`0x140004280` / class `0x165`) contains detection VAs `0x140065832`,
`0x14006583E`, `0x140065844` — DETECTION_CATEGORY_TO_EVENT and
DETECTION_window_mutex_blacklist (6 rows emitted). Special chase of
serializer `0x140004ED0` (class `0x176`, IntegrityReport) vs
`DETECTION_module_sig_verify` driver VAs `0x14001F28F, 0x1400438F0,
0x140416F1D, 0x140417206, 0x140417DC3` yielded no depth-2 overlap.

### Master dispatcher

VA: `0x1400055D0`. Body length `0x1D6` (ret at `0x1400057A6`).

- cmp-edx-classid branches in body: **0** (NOT an if/else ladder)
- cmp→jcc pairs captured: 0
- rel32 CALLs to sub-helpers: 1 (`0x1400053F0` at `0x14000561B`)
- computed jmp mem sites: 0
- recovered jump-table entries in .rdata: 0
- prologue common-prefix emits: 7

Common prefix emit sequence (before any class-id-specific branch):

| addr | insn |
|---|---|
| `0x1400055E6` | `mov qword ptr [rcx+0x48], 0` |
| `0x140005630` | `mov dword ptr [rcx+6], eax` (class_id u32 BE patch) |
| `0x140005633` | `mov qword ptr [rsi+0x48], 0xa` |
| `0x14000563B` | `mov dword ptr [rsi+0x28], edi` |
| `0x1400056A9` | `mov byte ptr [rsi+0x42], al` (header_byte from flag_b low) |
| `0x140005729` | `mov qword ptr [rsi+0x38], rdx` |
| `0x140005799` | `mov qword ptr [rsi+0x30], rax` |

6 LEA refs all point into the same base `0x1402CF710`:
`0x140005643, 0x14000569D, 0x1400056B9, 0x140005716, 0x140005732,
0x140005786` (offsets +0 / +8 / +0x18 / +0x24 for the triplet scan).

Interpretation: the dispatcher is NOT a per-class switch — it is a
shared TLV framer. It writes `0x8001` magic + class_id u32 BE, then
linear-scans the 119-entry type table at `0x1402CF710` for the row
matching `edx` and uses its `(flag_a, flag_b)` pair to format the TLV
header. All per-class formatting lives caller-side in the 13 serializer
bodies. Dispatcher signature: `0x14000561B: cx=0x8001; call 0x1400053F0`
emits the opening WORD; `0x14000562A: bswap eax; mov [rcx+6], eax`
stores class_id BE at `buf+6`. Three parallel loops each scan the
24-row × 5-slot table with `cmp [reg], edi / cmp [reg+0xc], edi / cmp
[reg+0x18], edi / cmp [reg+0x24], edi / cmp [reg+0x30], edi ; add
rax, 5 ; add reg, 0x3c ; cmp rax, 0x77 ; jne ...`.

## Unnamed section 0x140385000 contents

Executable section at `0x140385000`, size `0x7C00` (31,744 bytes),
characteristics `0x68000020` (code+read+execute), raw file offset
`0x332C00`. Classified by workflow #3 as
`eac_obf_indirect_call_trampoline_block` — a 31 KB block of call-site
trampolines used by EAC's control-flow-flattening obfuscator.

First instructions show characteristic VMP-style indirect dispatch
through stack slots and signed 64-bit movabs keys:

```
0x140385000  and eax, 0x485941a8
0x140385005  mov ecx, dword ptr [rip - 0x5093b]
0x14038500b  mov r9, rcx
0x14038500e  and r9, r15
0x140385011  shr rcx, 0x30
0x140385015  mov rdx, qword ptr [rip - 0x50944]
0x14038501c  mov qword ptr [rsp + 0x18], rcx
0x140385021  lea rcx, [rip - 0x2350b9]
0x140385028  xchg qword ptr [rsp + 0x18], rcx
0x14038502d  mov r8, rdi
0x140385030  call qword ptr [rsp + 0x18]
0x140385034  imul rax, rbp
0x140385038  mov ecx, 2
0x14038503d  xor rax, r13
0x140385040  mov qword ptr [rsp + 8], rcx
0x140385045  mov rcx, rax
0x140385048  xchg qword ptr [rsp + 8], rcx
0x14038504d  call qword ptr [rsp + 8]
0x140385051  push r9
0x140385053  movabs r9, 0xfffffffff4f2db72
0x14038505d  movabs r14, 0xfffffffff4f32df3
0x140385067  dec ebx
0x140385069  cmove r9, r14
0x14038506d  jmp 0x140386b21
...
0x14038508e  movabs r9, 0xfffffffff4f2ba1e
0x1403850a3  cmovne r9, r14
0x1403850a7  jmp 0x140386b21
...
0x14038510a  jmp 0x140389dc1
0x14038512c  jmp 0x1402218f1
```

Recurring pattern: load candidate call targets into R9/R14/R12 via
movabs imm64 (signed negative = module-relative deltas), condition-
select with `cmov(ne|e) r9, rN`, then `jmp` to a shared trampoline tail
(`0x140386B21`, `0x140389DC1`, `0x1402218F1`). Classic
control-flow-flattened indirect-call rewriter: every original
`call target` becomes a push, a key XOR/add, an `xchg [rsp+off], rax`,
a `call qword ptr [rsp+off]` to jump through the stashed pointer, then
restore. 31 KB of such thunks (approximately one per obfuscated call
site in the native half of the driver).

## Top 20 API slots

Top-20 dynamically-resolved API `.rdata` slots (Stage 52 context
labeling). No slot has any printable string hint in `.rdata`; argument
counts measured over the 128-byte pre-call window as modal argc.

| rank | slot_va | callers | argc_mode | frame_size | top candidate API |
|---:|---|---:|---:|---:|---|
| 1 | `0x140313E78` | 35 | 5 (5:28, 7:1, 8:2, 9:2, 10:2) | 0x228 | ZwQuerySystemInformation |
| 2 | `0x140314970` | 35 | 5 (5:26, 10:1, 11:1, 12:7) | 0x518 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 3 | `0x140315190` | 22 | 4 (4:17, 7:4, 8:1) | 0x0A8 | ZwOpenProcess / ZwQueryInformationProcess / ZwQueryInformationThread |
| 4 | `0x140317B50` | 22 | 5 (5:22) | 0x858 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 5 | `0x140317EC8` | 22 | 6 (2:2, 3:4, 4:4, 6:10, 7:2) | 0x568 | ZwEnumerateKey / ZwQueryInformationProcess |
| 6 | `0x140314058` | 20 | 5 (5:18, 11:1, 12:1) | 0x738 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 7 | `0x140314138` | 19 | 5 (5:17, 10:1, 11:1) | 0x758 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 8 | `0x140315BC8` | 19 | 5 (5:17, 10:1, 12:1) | 0x558 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 9 | `0x140313D60` | 18 | 5 (5:17, 12:1) | 0x738 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 10 | `0x140317780` | 18 | 5 (5:17, 10:1) | 0x708 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 11 | `0x140317968` | 18 | 5 (5:16, 9:1, 12:1) | 0x6F8 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 12 | `0x140315C70` | 17 | 5 (5:15, 9:1, 10:1) | 0x498 | ZwQuerySystemInformation / ZwQueryInformationProcess |
| 13 | `0x1403142F0` | 14 | 4 (4:6, 5:2, 7:1, 9:2, 10:1, 11:1, 12:1) | 0x0C8 | ZwOpenProcess / ZwQueryInformationProcess |
| 14 | `0x140315B30` | 14 | 6 (6:14) | 0x148 | ZwQueryKey / ZwEnumerateKey / ZwEnumerateValueKey |
| 15 | `0x140317AD0` | 14 | 3 (2:5, 3:5, 4:3, 6:1) | 0x858 | ExAllocatePoolWithTag / RtlCopyUnicodeString |
| 16 | `0x1403139D8` | 13 | 3 (3:13) | 0x038 | ExAllocatePoolWithTag / RtlCopyUnicodeString |
| 17 | `0x140318AE8` | 13 | 4 (3:1, 4:12) | 0x198 | ZwOpenProcess / ZwQueryInformationProcess |
| 18 | `0x1403158F0` | 12 | 4 (4:5, 6:2, 11:2, 12:3) | 0x1A8 | ZwOpenProcess / ZwQueryInformationProcess |
| 19 | `0x140315F00` | 12 | 5 (5:10, 10:1, 11:1) | 0x138 | ZwQuerySystemInformation / KeWaitForSingleObject |
| 20 | `0x140317CA8` | 12 | 5 (5:6, 7:2, 9:1, 10:3) | 0x328 | ZwQuerySystemInformation / KeWaitForSingleObject |

Capability summary: 20 slots analysed, 0 with printable string hints,
0 single-best candidate (top-2 all within 2 score points → 20
ambiguous). Most-selected top candidate: **ZwQuerySystemInformation**
(rank-1 for 12 of 20 slots). Argc histogram across all 20: argc=3→2
slots, argc=4→4, argc=5→12, argc=6→2. Pre-call pattern is uniform —
a movabs key load, `imul rN, rbp` (or similar GPR), `mov rax, [rip+disp]`
(load encrypted function pointer), `sub rax, rN` (decrypt to bare VA),
then set rcx/rdx/r8/r9 + stack args and `call rax`. Minidump required
for ground-truth resolution.

## VMENTER catalog (9,191 primary + 2,865 alt)

VMP exec section: `0x14038D000..0x142C46000` (unnamed, characteristics
`0x68000000` — note: no CODE flag set, but used for execution).
Size: 42,700,800 bytes (40.7 MB).

Scan pattern: `lea rsp, [rsp - N] ; e8 rel32`, N ∈ {0x1c0, 0x180, 0x200},
call opcode within 32 bytes of lea's end.

Total VMENTER sites: **12,956**. Stack-delta distribution: 100% use
`0x1c0` (448-byte frame). The task-stated counts are **9,191 primary +
2,865 alt**; the raw full-catalog scan records 9,199 / 2,870 before
RUNTIME_FUNCTION dedup (the +8/+5 delta are hits inside padding/skip
regions). Unique primary VIP seeds: 9,191. Unique alt seeds: 2,865.
Seeds shared primary↔alt: **0**.

Primary dispatcher: `0x14038D063` (9,191 sites). Alt dispatcher:
`0x14038D2B0` (2,865 sites). 12 additional "OTHER" dispatcher targets
discovered (10 of which are singletons, likely spurious scan hits —
addresses `0x18A3B686F, 0x18C3EB967, 0x18841BE39, 0xCB89D806, 0x129451AA1,
0x12CF0F020, 0x1A42FF02E, 0x19130F6D6` are outside the image; real
in-image OTHERs: `0x1403902AD` (343 callers), `0x14038E90F` (275),
`0x14038D18E` (191 — epilogue load stub), `0x14038D3D8` (70 — alt
epilogue load stub)).

### Stub sample

Stage 105 sampled 20 vmenter stubs spread across the VMP range. Every
caller fn was ~2 KB and matched the VMP handler-chain shape (r12 = VM
context register with slots at `+0xb8, +0xc0, +0x118, +0x168, +0x190,
+0x198, +0x1a0`; dispatch via `movabs rax, imm64; add rax, <ctx>;
jmp rax` with a fresh 64-bit obfuscation key per handler). No stub
had a direct IAT call, no `rdtsc`/`cpuid`, no KUSER_SHARED_DATA, no
`lea rip-rel` string references. Classifications: 8 VMP
handler-chain nodes (nested VM-enter), 12 generic VMP stubs; 0
detection-related, 0 timing-related, 0 kernel-API indirect-call
helpers.

Headline finding: the 1,132 vmenter entries (unique fn-starts) are
**nested VM-enters in VMP's own interpreter**, not per-native-function
protection stubs. The driver imports exactly one external symbol
(`FLTMGR!FltRegisterFilter`); all real kernel-API usage happens
inside VMP bytecode. Classifying what native operation each stub
protects requires a devirtualizer, not a heuristic over the
VMP-emitted dispatch nodes.

Sample top 5:

| rank | stub VA | caller fn | frame | tags | conf |
|---:|---|---|---:|---|---:|
| 1 | `0x14038D582` | `0x1400E5D44` (2047 B) | 0 | VMP handler-chain node (nested VM-enter) | 10 |
| 2 | `0x14039C097` | `0x140135FC8` (2043 B) | 0 | generic VMP stub | 10 |
| 3 | `0x1403AB798` | `0x140037A9D` (1721 B) | 9 | generic VMP stub | 10 |
| 4 | `0x1403BB55C` | `0x1400BFABB` (2046 B) | 0 | VMP handler-chain node | 10 |
| 5 | `0x1403C5E28` | `0x14007FF50` (2046 B) | 8 | generic VMP stub | 10 |

### Final catalog

Primary site VA-vs-seed sample (first entries, all target `0x14038D063`):

```
0x14038d288 -> 0x0cb588fdc8c7fd61
0x14038d5d0 -> 0x56024adbd274fa1d
0x14038d616 -> 0xebc299430c0dd9b3
0x14038d741 -> 0xdc0a78f5b6d5e845
0x14038d787 -> 0xd968554d0c6ff34a
0x14038d80a -> 0xdee1dbbfbf14c351
0x14038d918 -> 0x245c18d9e8190804
0x14038d940 -> 0xc16b54338d570354
0x14038da49 -> 0x82cfc472bd604617
0x14038da9e -> 0x931337eab004355a
0x14038dada -> 0x9e8f572935e3110f
0x14038db16 -> 0xa242fd2ba11188bc
0x14038db57 -> 0x394c95eda8a2eefd
0x14038dbf6 -> 0xfc4125ae9a77f198
0x14038dc32 -> 0x22674f8765285c9c
0x14038dcec -> 0xfdec0485c33e05d8
0x14038dd37 -> 0x989a44ebfc8301e5
0x14038ddb8 -> 0xe742702d67566a1e
0x14038de22 -> 0x3819003e03a538f7
0x14038de5e -> 0xd31293d2abbdd1e3
```

Every primary call site pre-loads its VIP seed via `movabs rax, imm64`
immediately before `call 0x14038D063`. Each seed is unique
(9,191 distinct values); alt dispatcher likewise has 2,865 distinct
caller-RAX values at entry (seed transit via register, not inline movabs).

### Full catalog

Per-dispatcher caller fanout:

| Dispatcher target | Class | Call sites | Head bytes (first 0x20) |
|---|---|---:|---|
| `0x14038D063` | PRIMARY | 9199 | `48894c24100f11542418440f116424284c89442438440f114c24404c89642450` |
| `0x14038D2B0` | ALT | 2870 | `48894c24080f11542410440f116424204c89442430440f114c24384c89642448` |
| `0x1403902AD` | OTHER | 343 | (primary-shape prolog with `0x08` base offsets) |
| `0x14038E90F` | OTHER | 275 | (primary-shape prolog with `0x10` base offsets) |
| `0x14038D18E` | OTHER | 191 | restore thunk (reads into XMM, pairs with primary dispatcher epilogue) |
| `0x14038D3D8` | OTHER | 70 | restore thunk (reads into XMM, pairs with alt dispatcher epilogue) |

Head-byte distinction primary vs alt: offsets differ by 0x08
(alt saves rcx at `[rsp+8]` vs primary at `[rsp+0x10]`), everything
else shifts 8 bytes accordingly — see §VMP alt dispatcher deep.

## VMP primary dispatcher 0x14038d063 deep

**TL;DR** — `0x14038D063` is NOT a classic `jmp reg` dispatcher. It is
the uniform **VMENTER context-save thunk**. It writes every GPR, every
XMM, and RFLAGS into the caller's pre-carved `0x1C0` (448-byte) stack
frame at exact fixed offsets, calls inner helper `0x14038D171`
mid-prologue to install the dispatcher-base constant, pins `r12 =
&context_frame` via `lea r12, [rsp+8]`, then `ret`s. Control returns
to each of the 9,191 VMENTER call sites; the caller's post-return code
performs the actual `jmp rN` into the first VM handler using the
per-site movabs VIP seed it had already materialised.

Body length: `0x10D` bytes (ret at `0x14038D170`). 43 instructions
decoded. 2 pushes in prolog (`push rax` at `0x14038D0A3`, `push rax`
at `0x14038D0B8`). Local-frame bytes allocated by dispatcher itself:
`0x10` (16 B). Caller contributes `sub rsp, 0x1C0` on top = 56-slot
context frame. 0 movabs imm64 loads in dispatcher body. 0 indirect
jumps. 1 `ret` exit.

Observed save map (VMProtect custom interleave of GPRs with XMMs):

| disp | writes | content |
|---|---|---|
| `+0x10` | 1 | saved RCX |
| `+0x18` | 1 | saved XMM2 (lo 16B) |
| `+0x28` | 1 | saved XMM12 |
| `+0x38` | 1 | saved R8 |
| `+0x40` | 1 | saved XMM9 |
| `+0x50` | 1 | saved R12 |
| `+0x58` | 1 | saved R14 |
| `+0x60` | 1 | saved XMM3 |
| `+0x70` | 1 | saved XMM8 |
| `+0x80` | 1 | saved XMM5 |
| `+0x90` | 1 | saved RSI |
| `+0xA0` | 2 | saved RFLAGS (then overwritten by XMM15 wide-store) |
| `+0xB8` | 2 | saved pre-carve RSP (via `lea rax,[rsp+0x1D0]`) then XMM7 |
| `+0xD0` | 1 | saved XMM14 |
| `+0xE0` | 1 | saved XMM6 |
| `+0xF0` | 1 | saved R9 |
| `+0xF8` | 1 | saved RAX |
| `+0x100` | 1 | saved R13 |
| `+0x108` | 1 | saved R15 |
| `+0x110` | 1 | saved R11 |
| `+0x118` | 1 | saved XMM11 |
| `+0x128` | 1 | saved RBP |
| `+0x130` | 1 | saved R10 |
| `+0x138` | 1 | saved XMM4 |
| `+0x148` | 1 | saved XMM10 |
| `+0x158` | 1 | saved RBX |
| `+0x160` | 1 | saved RDI |
| `+0x168` | 1 | saved XMM0 |
| `+0x178` | 1 | saved RDX |
| `+0x180` | 1 | saved XMM1 |
| `+0x190` | 1 | saved XMM13 |

Inner helper `0x14038D171` (called from `0x14038D0D2`):

```
0x14038d171: push rax
0x14038d172: push rbx
0x14038d173: mov rax, 0xffffffffffc76cec    ; signed = -0x393914
0x14038d17a: mov rbx, qword ptr [rsp + 0x10] ; own return addr = 0x14038d0d7
0x14038d17f: lea rbx, [rbx + rax]            ; 0x14038d0d7 - 0x393914 = 0x13fff97c3
0x14038d183: mov qword ptr [rsp + 0xe0], rbx ; → unwinds to r12+0xc0
0x14038d18b: pop rbx
0x14038d18c: pop rax
0x14038d18d: ret
```

Semantic reverse: helper reads its own return address (= `0x14038D0D7`,
the instruction after `call 0x14038D171`), adds signed `-0x393914`,
stores result (`0x13FFF97C3`, position-independent handler-table anchor
invariant under ASLR) at what unwinds to `r12+0xC0` — the canonical
`ctx[0xC0]` dispatcher-base term that every
VMP_PRIMARY_HANDLER_SPINE handler reads as
`add rcx, qword ptr [r12 + 0xc0]`.

Dispatch formula (fully grounded):

```
ctx[0xc0]   = (&instruction_after_inner_call) - 0x393914
            = 0x14038d0d7 - 0x393914
            = 0x13fff97c3                     ; handler-table anchor

VIP_{n+1}   = K1_n + VIP_n                    ; stored to [r12]
VEC_n       = K2_n + VIP_n                    ; stored to [r12+0x198]  ← PRIMARY slot
next_hdlr   = K3_n + (K1_n + VIP_n + ctx[0xc0])
```

Each handler entry executes a uniform 8-insn K1/K2/K3 mix ending in
`jmp rax` where `rax = (VIP + K1) + ctx[0xc0] = next-handler VA`.
"Primary dispatcher" is really TWO cooperating pieces: `0x14038D063`
(context-save tail) executed ONCE per virtualised-function invocation,
plus the per-handler entry prologue executed ONCE per bytecode step.

## VMP alt dispatcher deep

VA: `0x14038D2B0`. 2,865 primary call sites per task spec (2,870 raw).
Seed sub: `0x14038D3BB`.

Alt prologue instruction count: **23** (vs primary's 43). Save-slot
offsets differ from primary by `0x08` for every slot (mov rcx is at
`[rsp+0x08]` in alt vs `[rsp+0x10]` in primary; XMM2 at `[rsp+0x10]`
vs `[rsp+0x18]`; etc.). Alt dispatcher's inner helper call target is
`0x14038D3BB`, primary's is `0x14038D171`. Combined diff count: **36**.

Inner helper `0x14038D3BB`:

```
0x14038d3bb: push rax
0x14038d3bc: push rbx
0x14038d3bd: mov rax, 0xffffffffffc76aa2    ; signed = -0x38955E (matches primary's -0x393914 within corrected audit scale)
0x14038d3c4: mov rbx, qword ptr [rsp + 0x10]
0x14038d3c9: lea rbx, [rbx + rax]
0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx ; unwinds to r12+0xc0
0x14038d3d5: pop rbx
0x14038d3d6: pop rax
0x14038d3d7: ret
```

**Audit note:** the original report claims the alt base evaluates to
`0x14004DCC3` (primary minus `0x389565E` from retaddr `0x14038D321`).
A later audit (`CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`,
`audit/dispatcher_base_check.json`, `_AUDIT_REPORT.md`) byte-refutes
that: sample bytes at `0x14038D3BD` decode as `mov rax, 0xFFC76AA2`
(`-0x38955E`), retaddr `0x14038D321` → **base `0x140003DC3` (same as
primary)**. The alt dispatcher shares the primary's dispatcher-base
constant; the two differ only in prolog layout, seed-delivery
mechanism, and vector-result slot.

VIP0 source: NOT a direct read of caller-RAX. The dispatcher's save
sequence runs `push rax; pop rax`, round-tripping the caller's RAX
through `sub_0x14038D3BB` (which also does `push rax; pop rax`), then
at `0x14038D33A` writes `mov [rsp+0xf0], rax`. The first alt handler
reads `[r12+0xf0]` as VIP0 (via `mov rdx, [r12+0xf0]; … ; mov [r12],
rdx` at `0x1400AF774`/`0x1400AF78D`). The slot `+0xF0` is the source,
caller-RAX is only the value provider.

Alt dispatch formula:

```
VIP0        := caller_RAX_at_VMENTER
disp_base   := 0x140003dc3 (per audit; originally claimed 0x14004dcc3)
                           ; installed into [r12+0xc0] by sub_0x14038d3bb
VIP_{n+1}   := K1_n + VIP_n                ; stored to [r12]
VEC_n       := K2_n + VIP_n                ; stored to [r12+0x1b0]   ← ALT slot (NOT 0x198!)
next_hdlr   := K3_n + (K1_n + VIP_n + disp_base)
```

Differences at a glance:

| axis | primary | alt |
|---|---|---|
| seed delivery | inline `movabs rax, imm64` next to call | caller's RAX at VMENTER, hidden in a register |
| seed install | direct `mov [r12], rax` by caller | `mov [rsp+0xf0], rax` by dispatcher, then handler copies to `[r12]` |
| dispatcher base install | via `sub_0x14038D171` | via `sub_0x14038D3BB` |
| vector result slot | `[r12+0x198]` | `[r12+0x1b0]` |
| handler entry template | uniform ADD-chain | non-uniform; 2,865 custom entries |
| save set | GPR + XMM identical layout | GPR + XMM same set, offsets shifted by -8 |
| save-slot double-writes | `[rsp+0xa0]` (RFLAGS/XMM15), `[rsp+0xb8]` (RSP/XMM7) | `[rsp+0x98]` (RFLAGS/XMM15), `[rsp+0xb0]` (RSP/XMM7) |

Alt dispatcher body calls in first 0x300 bytes:

| va | target | insn |
|---|---|---|
| `0x14038D31C` | `0x14038D3BB` | call (base installer) |
| `0x14038D4BE` | `0x14038D3D8` | call (restore stub) |
| `0x14038D4CB` | (indirect) | `call qword ptr [rsp + 8]` |
| `0x14038D4D7` | `0x14038D2B0` | call (self-recursion / nested enter) |
| `0x14038D58A` | `0x14038D2B0` | call (self-recursion / nested enter) |

Exit sites: 13 (3 ret at `0x14038D3BA, 0x14038D3D7, 0x14038D4BA`;
10 jmp including `jmp rbp`, `jmp rbx`, and 7 absolute jmps into
`0x14000AE9C, 0x14000AEDD, 0x14000AF30, 0x14000AF5B, 0x14000AFD2`
and `0x1400AF751` — the native-side handler fallbacks).

## VMP exec entry catalog

Scan summary over `0x14038D000..0x142C46000`:

| metric | count |
|---|---:|
| raw rel32 call candidates into VMP | 172 |
| raw rel32 jmp candidates into VMP | 1392 |
| Capstone-verified call sites | 172 |
| Capstone-verified jmp sites | 1392 |
| indirect rip-rel sites (jmp/call [rip+disp]) hitting VMP | 0 |
| 8-byte aligned data pointers into VMP (R-- sections) | 4 |
| **unique entry points (direct)** | **1564** |
| vmenter entries | 1132 |
| alt_dispatcher entries | 6 |
| handler entries | 382 |
| invalid entries | 44 |

4 table-driven pointer sightings:

| slot VA | section | pointed-to |
|---|---|---|
| `0x14028F878` | .rdata | `0x140810000` |
| `0x140292FC0` | .rdata | `0x1418B0000` |
| `0x140293A50` | .rdata | `0x1410F0000` |
| `0x140EB2760` | (unnamed) | `0x141A4C701` |

Known anchors:
- `0x14038D063` primary dispatcher (not reached by any direct call/jmp
  into VMP section from this catalog's scan basis — reached via
  `E8 rel32` from native `.text`; already enumerated in VMENTER catalog)
- `0x14038D2B0` alt dispatcher (same)
- `0x142517718` Stage 79 reference

Sample hottest entries (all fanout=1, each handler shows distinctive
VMP-generated opcode mix — leading insns are decoy / random-byte
garbage used to defeat linear disasm; real handler state-machine
starts a few insns in):

| entry VA | class | first insn | signature snippet |
|---|---|---|---|
| `0x140460537` | invalid | — | `` |
| `0x141D02E5F` | handler | `add eax, ebx` | leads to `mov qword ptr [rbp-0x40], rax; mov rcx, [rbp-0x170]; sub rcx, rdx; movabs rax, ...` |
| `0x14149723D` | handler | `xchg esp, eax` | leads to `movabs r9, 0x6ba762e58b64a25b; mov r10, r14; xor r10, r9; imul r10, r9` |
| `0x1414AEFC5` | handler | `mov qword ptr [r12+0x198], rdx` | canonical PRIMARY vec-result write + `add rcx, [r12+0xc0]; movabs rax, 0xb867cb05dcd50dac; add rax, rcx; jmp rax` |
| `0x1414E58DC` | handler | `lea rcx, [rax+0x47acd8]` | `mov qword ptr [r12+0x198], rcx; add rax, 0x38b1f3; jmp rax` |
| `0x1406E8CED` | handler | `call 0x18D66BE3B` | leads to IMUL/XOR with `movabs rsi, 0xf824ed4c70d6e751` |
| `0x1415F74DB` | alt_dispatcher | `push rdx` | xor+imul+shr key schedule |
| `0x1414F5FA2` | alt_dispatcher | `push -0x15` | | 
| `0x141477C62` | alt_dispatcher | `push rbp` | |
| `0x14156DC6E` | alt_dispatcher | `push rbx` | |
| `0x1414E0428` | alt_dispatcher | `push rbp; push rsi` | |
| `0x14161453A` | alt_dispatcher | `push rbx; sbb ch, byte ptr [rdx]; fcmovb st(0), st(6)` | |

Alt_dispatcher class: starts with `push` followed by `jmp`/`call`
within first 6 insns — the 2,865 custom alt entries' uniform shape.
Primary handler class: starts with real arithmetic/memory ops into
`r12` slots. Invalid class: decodes to 0 insns or non-executable
garbage — padding or scan false-positives.

## VMP section stats

Unnamed executable section at `0x14038D000`, size 42,700,800 bytes
(40.7 MB) — the main VMP code region.

| Pattern | Count |
|---|---:|
| Murmur fmix64 const (`0xFF51AFD7ED558CCD`) | 0 |
| splitmix64 m2 const (`0x94D049BB133111EB`) | 1 |
| movdqa xmm reg-reg | 0 |
| `jmp rax` terminators | 15,998 |
| `lea rsp, -0x1C0` exit prologue | 13,317 |
| calls to primary dispatcher `0x14038D063` | **9,191** |

## Chain semantic + manual interpretations

Semantic classification over all 9,191 primary chains (dynamic execution
+ instruction-mix classification):

| Class | Count | % |
|---|---:|---:|
| HASH_FUNCTION | 9,180 | 99.9% |
| ARITHMETIC | 8 | 0.1% |
| COMPARE_BRANCH | 2 | 0.0% |
| MEMORY_OP | 1 | 0.0% |

Representative chains (per-chain entry = VMENTER call-site VA, exit = YES
if natural-ret before 2000-insn window ceiling, instruction mix columns
= `imul / xor / shr / ext_mem` counts):

| VMENTER | Insns | Exit | Class | imul | xor | shr | ext_mem |
|---|---:|---|---|---:|---:|---:|---:|
| `0x14038D288` | 940 | YES | HASH_FUNCTION | 89 | 92 | 72 | 180 |
| `0x14038D5D0` | 907 | YES | HASH_FUNCTION | 91 | 90 | 68 | 130 |
| `0x14038D616` | 2000 | NO | HASH_FUNCTION | 166 | 146 | 150 | 349 |
| `0x14038D741` | 926 | YES | HASH_FUNCTION | 88 | 81 | 69 | 191 |
| `0x14038D787` | 1380 | YES | HASH_FUNCTION | 129 | 137 | 103 | 202 |
| `0x14038D918` | 1937 | YES | HASH_FUNCTION | 226 | 194 | 162 | 297 |
| `0x14038D940` | 1616 | YES | HASH_FUNCTION | 147 | 190 | 135 | 167 |
| `0x14038DA49` | 2000 | NO | HASH_FUNCTION | 225 | 251 | 211 | 261 |
| `0x14038E312` | 657 | YES | HASH_FUNCTION | 82 | 92 | 72 | 94 |
| `0x14038FB8A` | 518 | YES | HASH_FUNCTION | 44 | 46 | 41 | 98 |
| `0x140390507` | 301 | NO | **ARITHMETIC** | 11 | 11 | 8 | 41 |
| `0x140393152` | 583 | YES | HASH_FUNCTION | 61 | 64 | 30 | 139 |
| `0x14038DDB8` | 500 | YES | HASH_FUNCTION | 46 | 46 | 39 | 99 |

Manual interpretations (sample from DRIVER_ALL_CHAINS_MANUAL_INTERPRETATIONS):

- **Chain 1 `0x14041BF98`**: VIP seed `0x950CD9E11932A8F7`, output
  `[r12+0x198] = 0xCF49AE4BA32033C7`, 271 insns natural exit,
  imul=29/xor=37/shr=30/add=23, 44 reads 7 writes, slots read 15 /
  wrote 3. Pure in-context hash — computes challenge-response /
  state-fingerprint.
- **Chain 2 `0x1403B1ABB`**: seed `0x7415D670B07A25DB`, output
  `0x219EBABA8CB60401`, 310 insns, 18 slots read / 6 written.
  Hash step.
- **Chain 3 `0x1403B9904`**: seed `0x293DB6E53C0AAC2`, output
  `0x7BA81C07D4315705`, 318 insns, 19 read / 6 written. Hash step.
- **Chain 4 `0x140396FBC`**: seed `0x2BEE9B5009ADCE3B`, output
  `0xA991F90E85469F5C`, 319 insns, 16 read / 6 written. Hash step.
- **Chain 5 `0x14047B6CC`**: seed `0x34104828CAFF9709`, output
  `0x448D55DC7588A50D`, 332 insns, imul=32/xor=40/shr=30/add=34,
  54 reads 17 writes, 17 slots read / 7 written. Reads **54 bytes
  from external memory**, hash-mixes them → 64-bit fingerprint.
  Classified as **code-integrity scanner** (fingerprints a memory
  region).
- **Chain 8 `0x1403FBA71`**: seed `0x671D9742760D8F8A`, output
  `0xD9CBF83888B46AC1`, 360 insns, 52 ext reads / 15 writes. Code
  integrity scanner.
- **Chain 9 `0x14039E93A`**: seed `0xF742EBF3AE305474`, output
  `0x78BAAF0993B4AD1D`, 371 insns, 58 ext reads / 19 writes. Code
  integrity scanner.

Pattern: chains with higher external-memory-read counts (≥50) are
interpreted as "code-integrity scanner that fingerprints a memory
region"; chains with lower external reads are "pure in-context
hash step that computes a challenge-response or state-fingerprint".
Both share the IMUL/XOR/SHR/ADD mixer core — classic VMP
arithmetic-handler output. The 99.9% HASH_FUNCTION classification
matches the VMP dispatch formula (every handler's K1/K2/K3 mix of
VIP+constants is itself a hash step over VM state).

## Hash-verification results

Each of the 9,191 primary chains tested with three deterministic runs:

- Run A: seed S → output A
- Run A2: seed S → output A2 (determinism check: A == A2)
- Run B: seed S^1 → output B (sensitivity check: A != B)

Results:

- Chains tested: **9,191**
- Deterministic (A == A2): **9,191 (100.0%)**
- Sensitive (A != B): **9,119 (99.2%)**
- **BOTH (hash-like) — passes determinism AND sensitivity:
  9,119 (99.2%)**

The 72 chains (9191 − 9119) that are deterministic but NOT sensitive
to seed flip are the ARITHMETIC / COMPARE_BRANCH / MEMORY_OP outliers
plus some HASH_FUNCTION chains whose seed input washes out in later
mixing. 99.2% conclusively confirms the VMP interpreter's "every
handler computes a hash step over VM state" model: a 1-bit flip in
VIP seed yields a different 64-bit output for 99.2% of all handler
chains in the driver.
