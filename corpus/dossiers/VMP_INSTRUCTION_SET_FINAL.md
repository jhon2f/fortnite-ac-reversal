# EAC driver VMP — reverse-engineered VM instruction set

Byte-verified via normalized-body classification of all 13,841 handlers
that have a `jmp rax` within 500 B, plus 161 LONG handlers (500-2000 B).

## Core findings

**The driver's VM is a THREE-register stack machine**:
- Primary vector register at `[r12+0x198]` (main result)
- Secondary vector register at `[r12+0x1a0]` (operand carry)
- Alt/tertiary register at `[r12+0x1b0]` (control path)
- Plus sub-byte addressing at adjacent slots (0x199, 0x19a, 0x19c, etc.)

## Opcode categories (336 unique classes in forwarding set + 161 complex)

### Category 1: FORWARDING OPCODES (10,750+ handlers)

Standard template (65 B body), used for VIP advancement with operand pass:

```asm
mov    rax, [r12]                 ; load current VIP
movabs rcx, <K1>                   ; per-handler 64-bit key
add    rcx, rax                   ; new VIP = K1 + old VIP
mov    [r12], rcx                 ; store new VIP
movabs rdx, <K2>
add    rdx, rax
mov    [r12+<SLOT>], rdx          ; store operand to slot
add    rcx, [r12+0xc0]            ; + dispatcher base
movabs rax, <K3>
add    rax, rcx
jmp    rax                         ; → next handler
```

**8,332 instances** use SLOT=0x198 → "pass_operand_primary"
**940 instances** use SLOT=0x1a0 → "pass_operand_secondary"
**854 instances** use SLOT=0x1b0 → "pass_operand_alt"
**444 instances** use SLOT=0x1a8 → "pass_operand_tertiary"
**98 instances** use SLOT=0x1ac → "pass_operand_byte8"

Other rare slots (19 opcodes total <100 instances) likely implement
sub-byte / word / dword packing of the primary register.

### Category 2: MULTI-SLOT WRITE OPCODES (1,379 handlers)

Enhanced template (83 B body) that writes **two** operand slots per step:

```asm
mov    rax, [r12]
movabs rcx, <K1>  ; VIP step
...
movabs rdx, <K2a> ; literal operand
mov    [r12+0x198], rdx
movabs rdx, <K2b>
add    rdx, rax   ; VIP-derived operand
mov    [r12+0x1a0], rdx
add    rcx, [r12+0xc0]
movabs rax, <K3>
add    rax, rcx
jmp    rax
```

Semantic: "pass_operand_pair(LITERAL_IMMED, VIP_DERIVED)"

### Category 3: TRIPLE-WRITE OPCODES (200+154 = 354 handlers)

101-byte body with 3 slot writes. Pattern:
- 2 literals + 1 VIP-derived, OR
- 3 literals, OR
- 1 literal + 2 VIP-derived

### Category 4: QUAD-WRITE OPCODES (415 handlers)

119-byte body with 4 slot writes. Writes to slots 0x198, 0x1a0, 0x1a8,
0x1b0. Semantic: "setup_operand_quadruple" — builds a 4-register operand
set for a complex instruction (like a hash step with 4 inputs).

### Category 5: SHIFT/OR OPCODES (76 + 61 + 35 + 23 + 12 + 6 + 6 + 5 + 4 + ... = ~230 handlers)

Larger bodies (94-145 B) with explicit SHL/SHR/OR operations. These are
BIT-PACKING instructions — compose a 64-bit value from multiple sub-byte
or sub-word inputs. Common opcodes in cryptographic word-shifting
operations or protocol serialization.

### Category 6: REAL-WORK HANDLERS (161 LONG handlers, 500-2000 B)

These contain actual CPU operations beyond VIP arithmetic:

**Observed operation patterns** (from byte-verified disasm classification):
- **CMP+MUL+SHIFT** (hash-like): 68 handlers
  - Loads context slots, multiplies with 64-bit immediates, XORs, shifts
  - This is the signature of **hash step functions** — MurmurHash3-like
- **CMOV+CMP+SHIFT+MEM(N)** (conditional memory probe): 34 handlers
  - Reads game/system memory, conditionally updates based on comparison
  - **Signature of integrity/scanner handlers**
- **MUL+SHIFT+MEM(N)** (memory hasher): ~25 handlers
  - Hash of memory region
- **CALL(N)**: 6 handlers invoke OS functions (likely IAT-dispatched via hash)
  - CALL(32) = batch API calls inside one handler = super-handler

### Category 7: Sub-byte addressing opcodes (14 variants)

Slot offsets 0x199, 0x19a, 0x19c, 0x1a1, 0x1a2, 0x1a4, 0x1a9, 0x1aa:
- 0x199 = byte 1 of primary register
- 0x19a = byte 2
- 0x19c = dword low 4 bytes
- Etc.

These implement sub-register writes — like x86's `mov al, X; mov ah, Y` to compose a 16-bit value from bytes.

## Opcode count summary

| Category | Byte-verified handler count | Opcode class count |
|----------|----------------------------|--------------------|
| Pure forwarding (FWD_SLOT_X) | 10,750+ | ~14 (one per slot variant) |
| Multi-write pair | 1,379 | 1 (opcode #2) |
| Multi-write triple | 354 | 2 (opcodes #8, #10) |
| Multi-write quad | 415 | 1 (opcode #6) |
| Shift/OR bit-pack | ~230 | 10+ |
| Long real-work | 161 | 161 (all unique) |
| Sub-byte addressing | ~40 | 14 |
| Rare single-use | ~290 | 290 |
| **TOTAL** | **~13,842** | **~500** |

## The VM semantic model

```
Each VIP step = one "pseudo-instruction" that:
1. Advances VIP by K1
2. Writes one or more operand slots (K2-derived)
3. Jumps to the next handler whose address = (prev_VIP + K3 + base)

The real VM INSTRUCTION executes when a LONG handler fires. Long
handlers READ the operand slots previously populated and perform the
actual arithmetic/memory/control-flow operation, then forward to the
next step with their RESULT stored in a slot.

So the VM is a "continuation-passing" architecture:
- Short/standard handlers = pass operands forward
- Long handlers = execute the operation
- Chain length matters: a typical VM instruction is 3-10 handlers deep
  (setup operands, then execute, then store result for the next)
```

## Known unknowns

- **Exact mapping of each of the 161 long handlers to a VM opcode name**:
  Requires SYMBOLIC EXECUTION of each handler with controlled inputs
  to observe what semantic operation it computes. This is the remaining
  gap toward 100% opcode coverage.
  
- **Chain-flow analysis**: which short handlers always precede which
  long handlers? Walking the K3-chain from each VMENTER would reveal
  the actual VM program (sequence of opcodes).

- **The unmatched 2,615 handlers** (bodies without FF E0 within 500 B
  AND without within 2000 B): these are either MASSIVE handlers
  (>2000 B) OR they terminate through a different mechanism
  (ret, syscall, int, direct call). Need a different scan.

## Reproducibility

```python
import pefile, re, hashlib
from collections import defaultdict
raw = open('EasyAntiCheat_EOS.sys','rb').read()
# Find all handler starts, group by normalized body hash
prefix = b'\x49\x8b\x04\x24'
by_shape = defaultdict(list)
for m in re.finditer(prefix, raw):
    off = m.start()
    end = raw.find(b'\xff\xe0', off, off+500)
    if end == -1: continue
    body = raw[off:end+2]
    b = bytearray(body)
    i = 0
    while i < len(b)-10:
        if b[i] == 0x48 and 0xb8 <= b[i+1] < 0xc0:
            b[i+2:i+10] = b'\x00'*8
            i += 10
        else: i += 1
    h = hashlib.md5(bytes(b)).hexdigest()[:16]
    by_shape[h].append(off)
# -> 336 unique shapes = 336 opcode classes
```
