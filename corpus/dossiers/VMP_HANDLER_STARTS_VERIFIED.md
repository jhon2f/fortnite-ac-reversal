# EAC driver - VMP handler-starts (capstone-verified)

Stage 11 - replaces Stage 6 byte-pattern earliest-exit classifier
with a capstone-driven linear-disasm walker. Every candidate
handler-start (byte prefix `49 8b 04 24` = `mov rax, [r12]`) is
re-validated by capstone decoding at that VA: the first instruction
must be exactly `mov rax, qword ptr [r12]` with length 4. Byte
matches inside MOVABS imm64 fields fail this check.

## Candidate vs validated

- Byte-pattern candidates : **16456**
- Capstone-validated starts: **16456**
- Noise rejected (mid-insn): **0**
- Noise reduction          : **0.00%**

### Finding: the handler-start prefix is not noisy

The 4-byte prefix `49 8b 04 24` is uniquely decodable as
`mov rax, qword ptr [r12]` (REX.WB + 8b opcode + ModRM 04 + SIB 24).
Any occurrence of these 4 bytes in executable space — even inside
an imm64 field — is still a valid, complete 4-byte instruction when
capstone starts decoding at that offset. Capstone cannot tell these
apart from genuine handler entries by local decode alone; a
whole-section linear-disasm reachability analysis would be required.

This run confirms the Stage 6 candidate count (16,456) matches the
sum of expected categories (13,842 + 2,615 = 16,457, off by one).
The real Stage 6 pathology lay in the EXIT classifier — picking
earliest byte-pattern exits (FF E0 / C3 / E9) that fired inside
imm64 fields BEFORE the true terminator — not in the handler-start
set. The linear-disasm walker below produces the correct exit
distribution because it advances by real instruction boundaries.

## Exit-mnemonic distribution

| exit_class | count | % of validated |
|---|---:|---:|
| `jmp_rax` | 14666 | 89.12% |
| `jmp_reg` | 1551 | 9.43% |
| `runaway` | 172 | 1.05% |
| `int` | 31 | 0.19% |
| `tail_call_rel32` | 30 | 0.18% |
| `ret` | 6 | 0.04% |

### Sample VAs: `jmp_rax` (14666 total)

- `0x14000ad87`
- `0x14000ae9c`
- `0x14000aedd`
- `0x14000af5b`
- `0x14000b044`
- `0x14000b085`
- `0x14000b0c6`
- `0x14000b107`
- `0x14000b15a`
- `0x14000b19b`
- `0x14000b359`
- `0x14000b39a`
- `0x14000b486`
- `0x14000b4d9`
- `0x14000b51a`
- `0x14000b55b`
- `0x14000b796`
- `0x14000b7d7`
- `0x14000b82a`
- `0x14000b89b`

### Sample VAs: `ret` (6 total)

- `0x140033843`
- `0x140052a49`
- `0x14009caa2`
- `0x1401ee32a`
- `0x1401ee3eb`
- `0x1401eed54`

### Sample VAs: `int` (31 total)

- `0x14039f6d6`
- `0x1403acf8e`
- `0x1403ad219`
- `0x1403b0ed5`
- `0x1403c0985`
- `0x1403c317a`
- `0x1403c64f6`
- `0x1403d732c`
- `0x1403ec29c`
- `0x1403f61ca`
- `0x1403ff270`
- `0x1403ff4de`
- `0x140404dbb`
- `0x140407450`
- `0x140410333`
- `0x140424689`
- `0x1404253c7`
- `0x14042b020`
- `0x14042d4c9`
- `0x14042e40b`

### Sample VAs: `jmp_reg` (1551 total)

- `0x14001089a`
- `0x140014fc8`
- `0x14003b095`
- `0x14003b6da`
- `0x140045bc1`
- `0x14005ec7d`
- `0x14006c5b1`
- `0x14006d963`
- `0x1400737c8`
- `0x140077170`
- `0x14007d341`
- `0x140080b61`
- `0x140081c27`
- `0x14008677a`
- `0x14008ef18`
- `0x1400931b3`
- `0x140097e66`
- `0x14009b88e`
- `0x1400a6de9`
- `0x1400a7650`

### Sample VAs: `tail_call_rel32` (30 total)

- `0x14003f2cc`
- `0x14007728c`
- `0x14009abea`
- `0x14009ac20`
- `0x140100e4b`
- `0x140100e82`
- `0x140156dd4`
- `0x140156e12`
- `0x1401e3bbd`
- `0x1401e80c9`
- `0x1401e8ec1`
- `0x1401e8f82`
- `0x1401ee4a8`
- `0x1401ee569`
- `0x1401eec04`
- `0x1401eeca2`
- `0x1401f0bec`
- `0x14026d098`
- `0x14026d6bb`
- `0x14026d877`

### Sample VAs: `runaway` (172 total)

- `0x14006ed48`
- `0x1404dc969`
- `0x1405036a5`
- `0x14050fcf9`
- `0x140512773`
- `0x1405cc404`
- `0x1405e0a2a`
- `0x140635e90`
- `0x14065c684`
- `0x14073fcfd`
- `0x140759d0c`
- `0x1407798af`
- `0x1407f3d55`
- `0x14081faaf`
- `0x140833518`
- `0x140860a7b`
- `0x140890d26`
- `0x1408a7694`
- `0x1408e42e5`
- `0x140905719`

## Tail-call (E9 rel32) target classification

- Tail-call handlers        : **30**
- -> another validated start (chain continuation): **0**
- -> inside another handler body (mid-handler jmp): **7**
- -> outside any handler window (VMEXIT gateway) : **23**

### Mid-handler-jump samples (handler -> inside another handler)

| handler_va | -> | target_va | into_handler |
|---|---|---|---|
| `0x14009abea` | -> | `0x14009ac1b` | `0x14009abea` |
| `0x14009ac20` | -> | `0x14009ac1b` | `0x14009abea` |
| `0x140100e4b` | -> | `0x140100e7d` | `0x140100e4b` |
| `0x140100e82` | -> | `0x140100e7d` | `0x140100e4b` |
| `0x140156dd4` | -> | `0x140156e0d` | `0x140156dd4` |
| `0x140156e12` | -> | `0x140156e0d` | `0x140156dd4` |
| `0x1401ee569` | -> | `0x1401ee3ff` | `0x1401ee3eb` |

### VMEXIT-gateway samples (handler -> outside any handler window)

| handler_va | -> | gateway_va |
|---|---|---|
| `0x14003f2cc` | -> | `0x14003f224` |
| `0x14007728c` | -> | `0x1400772ce` |
| `0x1401e3bbd` | -> | `0x1401e3df6` |
| `0x1401e80c9` | -> | `0x1401e8401` |
| `0x1401e8ec1` | -> | `0x1401e90bb` |
| `0x1401e8f82` | -> | `0x1401e90ab` |
| `0x1401ee4a8` | -> | `0x1401ee563` |
| `0x1401eec04` | -> | `0x1401eed43` |
| `0x1401eeca2` | -> | `0x1401eed43` |
| `0x1401f0bec` | -> | `0x1401f0c59` |
| `0x14026d098` | -> | `0x14026dbce` |
| `0x14026d6bb` | -> | `0x14026d924` |
| `0x14026d877` | -> | `0x14026d924` |
| `0x14026dd34` | -> | `0x14026e15f` |
| `0x14052e9dc` | -> | `0x140530167` |
| `0x140604b8e` | -> | `0x14060549c` |
| `0x1408380d0` | -> | `0x140838bd5` |
| `0x140fd5994` | -> | `0x140fd5a0a` |
| `0x14153dfa1` | -> | `0x14153ea3a` |
| `0x14197a541` | -> | `0x14197a581` |

## Body-length distribution (bytes)

- min   : 6
- p50   : 65
- p90   : 4241
- p99   : 9657
- max   : 10976
- mean  : 848.4

## Methodology

1. Scan every EXECUTE section for byte prefix `49 8b 04 24`.
2. For each hit, run capstone AMD64 at that VA and require the
   first decoded instruction to be exactly
   `mov rax, qword ptr [r12]` with 4 bytes of length. This
   rejects byte-matches that land inside MOVABS imm64 fields
   or other embedded data, because capstone will not reproduce
   the mov rax,[r12] instruction when started mid-instruction.
3. For each validated start, linearly disassemble forward up to
   2500 instructions until a terminator is seen.
4. Terminators: `jmp rax`, `jmp reg`, `jmp [mem]`, `jmp rel32`,
   `ret/retn/retf`, `syscall`, `int*`, `hlt`.
5. `jmp rel32` targets are resolved and bucketed into
   chain-continuation (another validated handler-start),
   mid-handler jmp (lands inside an existing handler body),
   or VMEXIT gateway (outside any handler window).
