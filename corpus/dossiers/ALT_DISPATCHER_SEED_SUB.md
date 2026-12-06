# Alt dispatcher's seed subroutine — cracked

> **SUPERSEDED (audit 2026-12-03):** The derived base `0x14004dcc3` below is WRONG. Byte-verified against the sample: alt seed sub @0x14038d3bb uses `mov rax, 0xFFC76AA2` (−0x38955E); retaddr 0x14038d321 − 0x38955E = **0x140003DC3**. See `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md` and `audit/dispatcher_base_check.json`.

Byte-verified. This closes the "alt dispatcher K-schedule" gap.

## The subroutine @ 0x14038d3bb (9 instructions, 29 bytes total)

```asm
0x14038d3bb: push   rax                          ; save rax
0x14038d3bc: push   rbx                          ; save rbx
0x14038d3bd: mov    rax, 0xffffffffffc76aa2     ; = -0x389565e
0x14038d3c4: mov    rbx, [rsp+0x10]              ; load the CALLER'S return address
0x14038d3c9: lea    rbx, [rbx+rax]               ; derived = retaddr - 0x389565e
0x14038d3cd: mov    [rsp+0xd8], rbx              ; write derived into context slot
0x14038d3d5: pop    rbx
0x14038d3d6: pop    rax
0x14038d3d7: ret
```

## Stack math — where does the value actually land?

The subroutine is called from inside the alt dispatcher at `0x14038d31c`,
so the return address (RA) = `0x14038d321`.

Compute:
```
derived = 0x14038d321 + 0xffffffffffc76aa2   (unsigned add, 64-bit)
        = 0x14038d321 - 0x389565e            (signed arithmetic)
        = 0x14004dcc3
```

The write `mov [rsp+0xd8], rbx` happens AFTER two pushes
(rax, rbx — 16 bytes consumed). The rsp at the `mov` write =
rsp-at-call minus 16. Stack layout from the dispatcher's outer frame:

- Outer `call 0x14038d3bb` pushed return address → inner_rsp = outer_rsp - 8
- `push rax` → inner_rsp -= 8  (now outer - 16)
- `push rbx` → inner_rsp -= 8  (now outer - 24)
- `mov [inner_rsp + 0xd8], rbx` → absolute address = outer_rsp - 24 + 0xd8 = outer_rsp + 0xc0

**The write lands at context slot 0xc0.**

That is the EXACT slot every alt-dispatcher handler reads from:

```asm
add rcx, [r12+0xc0]     ; (always; primary and alt both)
```

**Conclusion**: this subroutine populates the dispatcher-base slot 0xc0
with the value `0x14004dcc3`, computed from its own return address with
a fixed `-0x389565e` offset.

## Why this is fixed, not per-caller

The subroutine's `[rsp+0x10]` is NOT the outer VMENTER caller's return
address — it's the return address from the inner `call 0x14038d3bb`
site. That site is ALWAYS `0x14038d321`, so the computed base is ALWAYS
`0x14004dcc3`, regardless of which of the 2,865 alt VMENTER call sites
invoked the dispatcher.

**Alt dispatcher's base is a FIXED constant: 0x14004dcc3.**

## Per-call-site customization comes from the TAIL

Each of the 2,865 alt VMENTER sites customizes its handler-chain entry
by providing its own `jmp <first_handler>` after the dispatcher returns.
The dispatcher body itself only prepares shared state (register saves +
fixed context slot 0xc0 value + runtime seed).

## The runtime seed (initial VIP)

Still inside the alt dispatcher body:

```asm
0x14038d33a: mov    [rsp+0xf0], rax
```

That stores the RAX returned by `sub_0x14038d3bb` to context slot 0xf0.
The subroutine puts the computed base `0x14004dcc3` in rbx (then pops
rbx), so what's in rax here? **Nothing deliberate** — rax was saved +
restored. So the `[rsp+0xf0] = rax` write is persisting whatever rax
was BEFORE the dispatcher was called. For the 2,865 call sites, that's
**the caller's rax at VMENTER time**.

**Alt dispatcher's VIP seed = the caller's RAX at the moment of
VMENTER.** This means the caller must set RAX to its desired VIP seed
before executing `lea rsp, [rsp-0x1c0]; call 0x14038d2b0`.

### Verification pattern

Alt VMENTER callers should have an explicit RAX load immediately
before the `lea`:

```asm
movabs rax, <seed>           ; or: mov eax, <small>
lea    rsp, [rsp-0x1c0]
call   0x14038d2b0
and    rsp, -0x10
sub    rsp, 8
jmp    <first_handler>
```

We should scan the 2,865 alt VMENTER sites for this preceding
`movabs rax, imm64` or `mov eax, imm32` to extract the full
per-caller seed catalog.

## Why this architecture?

The primary dispatcher gets its seed inline at the call site (easier
to decompile, easier to pattern-match). The alt dispatcher hides the
seed in a register, meaning:

1. Static scanners that match `lea rsp, -0x1c0 ; call ... ; movabs rax`
   miss alt VMENTER sites
2. Alt seeds vary per-caller but the setup looks identical at the
   call site itself — must reach back into the caller's basic block
   to find the RAX load
3. 24% of the driver's virtualized code (2,865 / 12,056) uses this
   harder-to-find convention

This is defense in depth: EAC assumed we'd find the primary
dispatcher first (biggest slice, obvious seed) and designed the
smaller 24% with a different scheme to catch tools that only
support the primary convention.

## Reproducibility

```python
import pefile, capstone
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); raw = open(P,'rb').read()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
# Disasm from 0x14038d3bb to see the 9-insn body; the 'mov rax, 0xffffffffffc76aa2'
# literal at offset 0x14038d3bd is the key constant.
```

Constant `0xffffffffffc76aa2` is a 64-bit encoded negative delta that
evaluates to `-0x389565e = -3,773,278`.
