# EAC driver - VMP handler tail-call chain-continuation graph

Stage 26 - takes the 30 `tail_call_rel32` handlers found in
Stage 11 and classifies each E9 rel32 target. Produces the full
handler-to-handler tail-call graph and a per-gateway terminator
breakdown so we can see whether the VM uses E9 jumps as
chain-continuation (one VM opcode tail-calls another handler)
or purely as VMEXIT gateways to native-code glue.

## Summary

- Capstone-validated handler-starts: **16456**
- Primary `jmp rax` handlers       : **14666**
- Tail-call `jmp rel32` handlers   : **30**

### Target classification

- chain-continuation (another validated start): **0**
- mid-handler landing  (inside another body ) : **7**
- VMEXIT gateway       (outside any handler ) : **23**

## All tail-call edges (30)

| # | src_handler | -> | target | category | offset_into | dst[:16] |
|---:|---|---|---|---|---:|---|
| 1 | `0x14003f2cc` | -> | `0x14003f224` | vmexit_gateway | - | `48 8b 84 24 98 00 00 00 48 8b 08 48 8b 84 24 90` |
| 2 | `0x14007728c` | -> | `0x1400772ce` | vmexit_gateway | - | `89 c3 c1 e3 0d 31 c3 41 89 d9 41 c1 e9 11 41 31` |
| 3 | `0x14009abea` | -> | `0x14009ac1b` | mid_handler | 49 | `48 39 fb 73 4f 49 8b 04 24 48 8b 0b 48 39 c8 72` |
| 4 | `0x14009ac20` | -> | `0x14009ac1b` | mid_handler | 49 | `48 39 fb 73 4f 49 8b 04 24 48 8b 0b 48 39 c8 72` |
| 5 | `0x140100e4b` | -> | `0x140100e7d` | mid_handler | 50 | `49 39 df 73 4c 49 8b 04 24 49 8b 0f 48 39 c8 72` |
| 6 | `0x140100e82` | -> | `0x140100e7d` | mid_handler | 50 | `49 39 df 73 4c 49 8b 04 24 49 8b 0f 48 39 c8 72` |
| 7 | `0x140156dd4` | -> | `0x140156e0d` | mid_handler | 57 | `48 39 f3 73 47 49 8b 04 24 48 8b 0b 48 39 c8 72` |
| 8 | `0x140156e12` | -> | `0x140156e0d` | mid_handler | 57 | `48 39 f3 73 47 49 8b 04 24 48 8b 0b 48 39 c8 72` |
| 9 | `0x1401e3bbd` | -> | `0x1401e3df6` | vmexit_gateway | - | `48 8b 4c 24 58 48 8b 54 24 60 48 b8 d2 a5 3c 7f` |
| 10 | `0x1401e80c9` | -> | `0x1401e8401` | vmexit_gateway | - | `48 b8 59 68 7b 66 5e 99 07 47 48 8b 54 24 38 48` |
| 11 | `0x1401e8ec1` | -> | `0x1401e90bb` | vmexit_gateway | - | `48 83 c4 68 5b 5d 5f 5e 41 5c 41 5d 41 5e 41 5f` |
| 12 | `0x1401e8f82` | -> | `0x1401e90ab` | vmexit_gateway | - | `49 8b 07 48 85 f0 74 19 48 8b 4c 24 40 48 89 01` |
| 13 | `0x1401ee4a8` | -> | `0x1401ee563` | vmexit_gateway | - | `4d 89 e1 41 ff d2 49 8b 04 24 48 85 f8 48 8b 9c` |
| 14 | `0x1401ee569` | -> | `0x1401ee3ff` | mid_handler | 20 | `48 83 c4 78 5b 5d 5f 5e 41 5c 41 5d 41 5e 41 5f` |
| 15 | `0x1401eec04` | -> | `0x1401eed43` | vmexit_gateway | - | `4c 8d 64 24 50 4c 89 f9 49 89 f8 4d 89 e1 41 ff` |
| 16 | `0x1401eeca2` | -> | `0x1401eed43` | vmexit_gateway | - | `4c 8d 64 24 50 4c 89 f9 49 89 f8 4d 89 e1 41 ff` |
| 17 | `0x1401f0bec` | -> | `0x1401f0c59` | vmexit_gateway | - | `4c 8b 3b 48 8b 93 a8 00 00 00 48 85 d2 74 05 4c` |
| 18 | `0x14026d098` | -> | `0x14026dbce` | vmexit_gateway | - | `48 8b 44 24 78 48 8b 74 24 30 48 83 c0 f1 4c 8b` |
| 19 | `0x14026d6bb` | -> | `0x14026d924` | vmexit_gateway | - | `48 8b 44 24 20 49 8d 48 40 48 2b c3 48 3b c8 0f` |
| 20 | `0x14026d877` | -> | `0x14026d924` | vmexit_gateway | - | `48 8b 44 24 20 49 8d 48 40 48 2b c3 48 3b c8 0f` |
| 21 | `0x14026dd34` | -> | `0x14026e15f` | vmexit_gateway | - | `48 8b 4c 24 40 4c 8b 44 24 48 4c 3b 74 24 78 0f` |
| 22 | `0x14052e9dc` | -> | `0x140530167` | vmexit_gateway | - | `49 0f a4 df 01 4c 0b 7d e8 48 01 db 4c 09 e3 49` |
| 23 | `0x140604b8e` | -> | `0x14060549c` | vmexit_gateway | - | `48 01 d2 4c 09 c2 4d 89 f1 4c 89 f8 48 f7 e2 4d` |
| 24 | `0x1408380d0` | -> | `0x140838bd5` | vmexit_gateway | - | `4d 01 ff 4d 09 cf 4c 89 df 4c 8b 5d a0 48 b8 cf` |
| 25 | `0x140fd5994` | -> | `0x140fd5a0a` | vmexit_gateway | - | `4d 3b 2a 41 ba b8 89 41 00 41 bd 52 fd 3e 00 4d` |
| 26 | `0x14153dfa1` | -> | `0x14153ea3a` | vmexit_gateway | - | `89 c0 48 8b 95 20 ff ff ff 48 29 c2 4c 8b 7d e8` |
| 27 | `0x14197a541` | -> | `0x14197a581` | vmexit_gateway | - | `48 89 45 f0 48 b8 05 30 6f 64 d8 33 33 97 49 31` |
| 28 | `0x141e0b5a6` | -> | `0x141e0b637` | vmexit_gateway | - | `4c 39 ca 49 0f 46 c2 44 8b 30 41 b8 88 1a 3a 00` |
| 29 | `0x141ee031d` | -> | `0x141ee0437` | vmexit_gateway | - | `4c 8b 4d d0 4c 21 c8 49 09 c3 48 c1 ee 30 45 84` |
| 30 | `0x14271e151` | -> | `0x14271e532` | vmexit_gateway | - | `4d 01 ff 4d 09 e7 4d 89 c3 bb 0e 00 00 00 4c 89` |

## Mid-handler landing analysis (7 edges)

Each mid-handler tail-call lands SOME bytes into another handler.
If the offset is small (<16 bytes) the target was likely a
handler-start that Stage 11's `mov rax,[r12]` prefix scan missed
(e.g. the chain-continuation starts a few bytes past the prefix).
If the offset is large (hundreds of bytes) the target is a
SHARED TAIL used by multiple handler entries as a sub-handler.

| src_handler | -> | target_va | containing_handler | offset_into_body |
|---|---|---|---|---:|
| `0x14009abea` | -> | `0x14009ac1b` | `0x14009abea` | 49 |
| `0x14009ac20` | -> | `0x14009ac1b` | `0x14009abea` | 49 |
| `0x140100e4b` | -> | `0x140100e7d` | `0x140100e4b` | 50 |
| `0x140100e82` | -> | `0x140100e7d` | `0x140100e4b` | 50 |
| `0x140156dd4` | -> | `0x140156e0d` | `0x140156dd4` | 57 |
| `0x140156e12` | -> | `0x140156e0d` | `0x140156dd4` | 57 |
| `0x1401ee569` | -> | `0x1401ee3ff` | `0x1401ee3eb` | 20 |

### Convergence

- unique mid-handler landing VAs   : **4**
- landings with >=2 sources (shared): **3**
- most-shared landing             : `0x14009ac1b` used by **2** handlers

| landing_va | sources |
|---|---:|
| `0x14009ac1b` | 2 |
| `0x140100e7d` | 2 |
| `0x140156e0d` | 2 |
| `0x1401ee3ff` | 1 |

## VMEXIT gateway terminator classification (23 edges)

For each VMEXIT gateway (E9 target outside any handler body),
linearly disassemble up to 400 instructions until a terminator
is reached and bucket by the terminator's semantics.

| class | count |
|---|---:|
| `tail_call_rel32` | 8 |
| `jmp_reg` | 6 |
| `ret` | 5 |
| `runaway` | 3 |
| `call_extern` | 1 |

| src_handler | gateway_va | class | insns_to_term | terminator | ext_target |
|---|---|---|---:|---|---|
| `0x14003f2cc` | `0x14003f224` | tail_call_rel32 | 67 | `jmp 0x14003f224` | `0x14003f224` |
| `0x14007728c` | `0x1400772ce` | jmp_reg | 21 | `jmp rdi` | - |
| `0x1401e3bbd` | `0x1401e3df6` | tail_call_rel32 | 14 | `jmp 0x1401e3c08` | `0x1401e3c08` |
| `0x1401e80c9` | `0x1401e8401` | ret | 32 | `ret` | - |
| `0x1401e8ec1` | `0x1401e90bb` | ret | 10 | `ret` | - |
| `0x1401e8f82` | `0x1401e90ab` | ret | 15 | `ret` | - |
| `0x1401ee4a8` | `0x1401ee563` | tail_call_rel32 | 8 | `jmp 0x1401ee3ff` | `0x1401ee3ff` |
| `0x1401eec04` | `0x1401eed43` | ret | 20 | `ret` | - |
| `0x1401eeca2` | `0x1401eed43` | ret | 20 | `ret` | - |
| `0x1401f0bec` | `0x1401f0c59` | call_extern | 282 | `call ...; ret` | `0x14027c200` |
| `0x14026d098` | `0x14026dbce` | tail_call_rel32 | 26 | `jmp 0x14026dc4c` | `0x14026dc4c` |
| `0x14026d6bb` | `0x14026d924` | tail_call_rel32 | 22 | `jmp 0x14026dbce` | `0x14026dbce` |
| `0x14026d877` | `0x14026d924` | tail_call_rel32 | 22 | `jmp 0x14026dbce` | `0x14026dbce` |
| `0x14026dd34` | `0x14026e15f` | tail_call_rel32 | 16 | `jmp 0x14026e19a` | `0x14026e19a` |
| `0x14052e9dc` | `0x140530167` | runaway | 400 | `no terminator in window` | - |
| `0x140604b8e` | `0x14060549c` | runaway | 400 | `no terminator in window` | - |
| `0x1408380d0` | `0x140838bd5` | jmp_reg | 372 | `jmp rcx` | - |
| `0x140fd5994` | `0x140fd5a0a` | jmp_reg | 42 | `jmp r9` | - |
| `0x14153dfa1` | `0x14153ea3a` | tail_call_rel32 | 104 | `jmp 0x14153ec28` | `0x14153ec28` |
| `0x14197a541` | `0x14197a581` | jmp_reg | 62 | `jmp rdx` | - |
| `0x141e0b5a6` | `0x141e0b637` | jmp_reg | 95 | `jmp r9` | - |
| `0x141ee031d` | `0x141ee0437` | jmp_reg | 24 | `jmp rdi` | - |
| `0x14271e151` | `0x14271e532` | runaway | 400 | `no terminator in window` | - |

## VMENTER-after-VMEXIT pattern

For each VMEXIT gateway we walked, we look at the terminator:

- `ret` gateways return to the HOST caller of the VM. The
  host code may or may not re-enter the VM later; that is a
  cross-function question not resolvable from the gateway
  alone.
- `jmp_mem` gateways indirect through a (rip-relative) slot.
  If the slot points at another VM handler-start this would
  be an obfuscated VMENTER. No such case seen in this set.
- `call_extern` gateways execute a native function and
  return: classic native-callback pattern (syscalls, crypto,
  hashers invoked as VM opcodes).
- `syscall` gateways issue a direct SYSCALL from inside the
  VM - rare but very informative.

Count of gateways whose terminator points at a validated
handler-start (would be a VMENTER-after-VMEXIT):
- **0**

## Does one VM instruction nest another via tail-call?

- chain-continuation count: **0** (zero means no E9 goes
  to another handler-start exactly - so no VM-instruction
  tail-call via the standard entry prefix)
- mid-handler landings    : **7** - all converge onto
  **4** unique sub-handler VAs. 3 of those
  are shared by >=2 source handlers. The small offsets in
  that table (tens of bytes) mean these are near-start
  landings - the source handler bypasses the first few bytes
  of a sibling entry to share a tail. In VM terms this is a
  'fused sub-handler' - a compact way to avoid an extra
  dispatch round-trip when the next VM opcode is statically
  determined.

Conclusion: the EAC VM does NOT use E9 rel32 as a general
opcode-to-opcode chaining mechanism. Of 30 E9 handlers,
23 (77%) are VMEXIT gateways that leave the
dispatcher entirely; the remaining 7 are fused siblings
sharing a mid-body tail. There is NO opcode that
tail-calls into another opcode's full handler-start.

## Methodology

1. Re-derive the 16,456 validated handler-starts using the
   Stage 11 recipe (capstone decode at every `49 8b 04 24`).
2. Walk each handler linearly to recover body length and the
   terminating instruction.
3. For each handler whose exit is `tail_call_rel32` (30 of
   them), resolve the target and classify:
     - target in validated_starts        -> chain_continuation
     - target inside some body [s,s+n)   -> mid_handler
     - target outside every body         -> vmexit_gateway
4. For each gateway, walk forward up to 400 instructions and
   record the first terminator (ret / jmp_mem / syscall /
   call-then-ret / jmp_rax / int / hlt). 'call-then-ret' means
   we saw a CALL imm32/mem before the terminating RET, so the
   gateway is an external-call glue stub.
5. For each mid-handler landing, compute the byte offset into
   the containing handler body and check how many source
   handlers converge on each landing-VA.
