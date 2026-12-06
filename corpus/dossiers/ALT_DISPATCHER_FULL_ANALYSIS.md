# EAC driver — alt dispatcher (0x14038d2b0) full architecture

Byte-verified disassembly from `EasyAntiCheat_EOS.sys`.

## Confirmed facts

- **2,865 call sites** to this dispatcher (from the 12,056-total pool)
- All call sites have **identical VMENTER**: `lea rsp, [rsp-0x1c0]; call 0x14038d2b0`
- **No seed is passed inline** at the call site (unlike the primary
  dispatcher which uses `movabs rax, <seed>; mov [r12], rax`)
- All call sites continue: `and rsp, -0x10; sub rsp, 8; jmp <first_handler>`
- The dispatcher INTERNALLY sets up r12 and the initial VIP

## Alt-dispatcher body — register save sequence

```asm
0x14038d2b0: mov    [rsp+0x008], rcx          ; GPR save slot 1
0x14038d2b5: movups [rsp+0x010], xmm2
0x14038d2ba: movups [rsp+0x020], xmm12
0x14038d2c0: mov    [rsp+0x030], r8
0x14038d2c5: movups [rsp+0x038], xmm9
0x14038d2cb: mov    [rsp+0x048], r12
0x14038d2d0: mov    [rsp+0x050], r14
0x14038d2d5: movups [rsp+0x058], xmm3
0x14038d2da: movups [rsp+0x068], xmm8
0x14038d2e0: movups [rsp+0x078], xmm5
0x14038d2e5: mov    [rsp+0x088], rsi
0x14038d2ed: push   rax
0x14038d2ee: pushfq                             ; save RFLAGS
0x14038d2ef: pop    rax
0x14038d2f0: mov    [rsp+0x098], rax            ; RFLAGS -> context[0x98]
0x14038d2f8: pop    rax
0x14038d2f9: movups [rsp+0x098], xmm15          ; BUT then overwrites with xmm15!
```

**Critical observation**: `[rsp+0x098]` is written twice — first with
RFLAGS, then overwritten with xmm15. This is likely intentional obfuscation
or compiler coincidence. In either case, the RFLAGS saved value gets
clobbered. (Possibly the xmm15 save is the real slot; the RFLAGS probe
was a side-effect probe that computed a value for another use.)

Continuing:

```asm
0x14038d302: push   rax
0x14038d303: lea    rax, [rsp+0x1d0]            ; original RSP before VMENTER
0x14038d30b: mov    [rsp+0x0b0], rax            ; context[0xb0] = saved RSP
0x14038d313: pop    rax
0x14038d314: movups [rsp+0x0b0], xmm7           ; overwrites again with xmm7!
0x14038d31c: call   0x14038d3bb                 ; SUBROUTINE (see below)
```

Same pattern: `[rsp+0xb0]` is written twice (saved-RSP then xmm7). Either
intentional misdirection or only xmm7 is the "real" slot.

```asm
0x14038d321: movups [rsp+0x0c8], xmm14
0x14038d32a: movups [rsp+0x0d8], xmm6
0x14038d332: mov    [rsp+0x0e8], r9
0x14038d33a: mov    [rsp+0x0f0], rax            ; rax from sub_0x14038d3bb return
0x14038d342: mov    [rsp+0x0f8], r13
0x14038d34a: mov    [rsp+0x100], r15
0x14038d352: mov    [rsp+0x108], r11
0x14038d35a: movups [rsp+0x110], xmm11
0x14038d363: mov    [rsp+0x120], rbp
0x14038d36b: mov    [rsp+0x128], r10
0x14038d373: movups [rsp+0x130], xmm4
0x14038d37b: movups [rsp+0x140], xmm10
0x14038d384: mov    [rsp+0x150], rbx
```

**Context layout established**:
- 0x008: rcx
- 0x030: r8
- 0x048: r12 (recursive save)
- 0x050: r14
- 0x088: rsi
- 0x098: xmm15 (originally RFLAGS)
- 0x0b0: xmm7 (originally saved RSP)
- 0x0c8: xmm14
- 0x0d8: xmm6
- 0x0e8: r9
- 0x0f0: rax-after-sub
- 0x0f8: r13
- 0x100: r15
- 0x108: r11
- 0x110: xmm11
- 0x120: rbp
- 0x128: r10
- 0x130: xmm4
- 0x140: xmm10
- 0x150: rbx

## First alt-handler pattern @ 0x1400af751

**Does NOT match the primary K1/K2/K3 template.** Instead performs a
multi-slot context mix:

```asm
0x1400af751: mov    rax, [r12+0xa0]             ; load context ptr slot
0x1400af759: movabs rcx, 0x8b6e5b0d2ebee003     ; magic constant A
0x1400af763: imul   rcx, [r12+0xe8]             ; MULTIPLY by r9-save slot
0x1400af76c: xor    rcx, [r12+0x118]            ; XOR with mystery slot
0x1400af774: mov    rdx, [r12+0xf0]             ; load rax-save slot
0x1400af77c: mov    esi, 0x47dded                ; small 32-bit opcode marker
0x1400af781: add    rsi, [r12+0xb8]             ; + VM-base (slot 0xb8 vs 0xc0!)
0x1400af789: mov    [rax+8], rcx                 ; store mix result externally
0x1400af78d: mov    [r12], rdx                   ; new VIP = rdx
0x1400af791: mov    [r12+0xe8], rcx              ; update r9-save slot
0x1400af799: jmp    rsi                           ; → next handler
```

### Semantic reading

This handler initializes the VIP by extracting it from context slot 0xf0
(which was set by the `call 0x14038d3bb` inside the alt dispatcher).
That's how the alt dispatcher achieves "seedless at call site" — the
initial VIP comes from a subroutine, not an inline literal.

The multiplication `0x8b6e5b0d2ebee003 * [r12+0xe8]` XOR'd against
`[r12+0x118]` produces a derived value that is both:
- Stored externally at `[rax+8]` where `rax` was loaded from `[r12+0xa0]`
  (some out-of-frame pointer — likely a thread-local state pointer)
- Stored internally at `[r12+0xe8]` (updates the r9-save slot in place)

**This is an entry-point gatekeeper that computes a runtime key from
multiple scratch registers before entering the standard handler chain.**

Interpretation: the alt dispatcher is used for FUNCTIONS THAT RECEIVE
RUNTIME-COMPUTED ARGUMENTS. The multiplication + XOR pattern looks like
a checked-call or indirect-call veneer — it authenticates the input
before entering the virtualized body.

## Second alt-handler @ 0x1400af79b — standard VMP template

Immediately following the setup handler:

```asm
0x1400af79b: mov    rax, [r12]                   ; VIP
0x1400af79f: movabs rcx, 0x4f50db3171b68c2c     ; K1
0x1400af7a9: add    rcx, rax
0x1400af7ac: mov    [r12], rcx
0x1400af7b0: movabs rdx, 0x2790825d6a2f610e     ; K2
0x1400af7ba: add    rdx, rax
0x1400af7bd: mov    [r12+0x1b0], rdx            ; !! slot 0x1b0, NOT 0x198 !!
0x1400af7c5: add    rcx, [r12+0xc0]             ; dispatcher base at 0xc0 (same)
0x1400af7cd: movabs rax, 0xc74155c0de336f5a    ; K3
0x1400af7d7: add    rax, rcx
0x1400af7da: jmp    rax
```

**Differences from primary-dispatcher handlers**:
- Primary: vector result stored at `[r12+0x198]`
- Alt: vector result stored at `[r12+0x1b0]`

This establishes that the alt dispatcher's VM context has a SECOND
result-vector slot at 0x1b0. The primary uses 0x198. Both share
dispatcher-base offset 0xc0.

This is the fingerprint that distinguishes alt-dispatcher handler
chains from primary-dispatcher handler chains during static analysis.

## Context layout summary

| Offset   | Primary dispatcher   | Alt dispatcher       |
|----------|----------------------|----------------------|
| 0x000    | VIP (current)        | VIP (current)        |
| 0x008    | rcx-save             | rcx-save             |
| 0x030    | r8-save              | r8-save              |
| 0x048    | r12-save (recursive) | r12-save (recursive) |
| 0x088    | rsi-save             | rsi-save             |
| 0x098    | xmm15 (overlapped)   | xmm15 (overlapped)   |
| 0x0a0    | —                    | **context ptr A**    |
| 0x0b0    | xmm7 (overlapped)    | xmm7 (overlapped)    |
| 0x0b8    | —                    | **VM base alt**      |
| 0x0c0    | dispatcher base      | dispatcher base      |
| 0x0e8    | r9-save              | r9-save + mix slot   |
| 0x0f0    | —                    | **sub return slot**  |
| 0x118    | —                    | **mix slot**         |
| 0x198    | **vector result**    | —                    |
| 0x1b0    | —                    | **vector result**    |

The alt dispatcher uses slots 0xa0, 0xb8, 0xf0, 0x118, 0x1b0 that are
not used by the primary dispatcher. That's EAC embedding a richer VM
state model for the alt chain.

## What is sub_0x14038d3bb?

Called from inside the alt dispatcher at 0x14038d31c. Its return value
in rax is stored at `[rsp+0xf0]` which becomes the alt-chain's initial
VIP seed. So **this subroutine computes the alt-chain's seed at runtime**.

Needs separate disasm — see `ALT_DISPATCHER_SEED_SUB.md` (next).

## Reproducibility

```python
import pefile, capstone
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P)
raw = open(P,'rb').read()
IB = pe.OPTIONAL_HEADER.ImageBase
# va_to_off(0x14038d2b0) -> offset in raw; disasm from there.
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
for i in md.disasm(raw[<off>:<off>+500], 0x14038d2b0): print(hex(i.address), i.mnemonic, i.op_str)
```
