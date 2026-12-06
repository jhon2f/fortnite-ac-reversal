# Correction V5 — BOTH dispatchers derive SAME base: 0x140003DC3

Byte-verified. Supersedes the "0x14004dcc3" claim in
`ALT_DISPATCHER_SEED_SUB.md`.

## The actual constants (byte-verified)

### Primary dispatcher sub @ 0x14038d171

```asm
0x14038d171: push rax
0x14038d172: push rbx
0x14038d173: mov rax, 0xffffffffffc76cec        ; = -0x389314 signed
0x14038d17a: mov rbx, [rsp+0x10]                ; return addr = 0x14038d0d7
0x14038d17f: lea rbx, [rbx+rax]                 ; derived = ret - 0x389314
0x14038d183: mov [rsp+0xe0], rbx                ; → context slot [r12+0xc0]
0x14038d18b: pop rbx
0x14038d18c: pop rax
0x14038d18d: ret
```

### Alt dispatcher sub @ 0x14038d3bb

```asm
0x14038d3bb: push rax
0x14038d3bc: push rbx
0x14038d3bd: mov rax, 0xffffffffffc76aa2        ; = -0x3895ee signed
0x14038d3c4: mov rbx, [rsp+0x10]                ; return addr = 0x14038d321
0x14038d3c9: lea rbx, [rbx+rax]                 ; derived = ret - 0x3895ee
0x14038d3cd: mov [rsp+0xd8], rbx                ; → context slot [r12+0xc0]
0x14038d3d5: pop rbx
0x14038d3d6: pop rax
0x14038d3d7: ret
```

## Derivation (verified by Python arithmetic)

```
Primary:   0x14038d0d7 - 0x389314 = 0x140003DC3
Alt:       0x14038d321 - 0x3895EE = 0x140003DC3
```

**Both dispatchers converge to the EXACT SAME base: `0x140003DC3`.**

## Why this matters

- Previous analysis in `ALT_DISPATCHER_SEED_SUB.md` had `0x14004dcc3`
  — that was WRONG (arithmetic error on my part)
- The CORRECT base is `0x140003DC3` for both primary and alt
- Because the base is identical, the TWO DISPATCHERS SHARE THE SAME
  VM CODE SPACE — different VMENTER entries lead to the same VM
  engine
- The two dispatchers differ only in:
  - Register save order
  - Initial VIP seeding mechanism (primary: inline literal; alt:
    caller's RAX via different path)

## Context slot mapping (correct)

Primary dispatcher writes:
- `[rsp+0xe0] = derived` during sub call (inner_rsp = outer-16,
  so [inner+0xe0] = [outer+0xd0] = [r12+0xc8]) — wait this maps to
  [r12+0xc8]. Let me verify again.

Actually let me re-verify the slot:
- Inner sub rsp = outer_rsp - 16 (2 pushes)
- `[inner_rsp + 0xe0]` = `[outer_rsp - 16 + 0xe0]` = `[outer_rsp + 0xd0]`
- `[r12 + X]` after dispatcher = `[outer_rsp + 8 + X]`
- To hit [outer_rsp + 0xd0], X = 0xc8

So the PRIMARY sub writes to `[r12+0xc8]`, not `[r12+0xc0]`.

But wait — the ALT sub writes to `[inner_rsp + 0xd8]` = `[outer_rsp + 0xc8]`
= `[r12 + 0xc0]`. Different offset into inner frame!

Primary sub stores at `inner_rsp + 0xe0`, alt sub stores at `inner_rsp + 0xd8`.
Difference = 8 bytes.

So the primary sub writes to [r12+0xc8] and alt sub writes to [r12+0xc0].
BUT both handler templates read `[r12+0xc0]` as the dispatcher base.

So:
- **Alt handlers read [r12+0xc0]** which was set by alt sub ✓
- **Primary handlers read [r12+0xc0]** which was NOT set by primary sub

Hmm. Then how does primary dispatcher's chain work?

Actually looking more carefully: primary dispatcher also writes xmm14
to [rsp+0xd0] right AFTER the sub call. `[rsp+0xd0]` = `[r12+0xc8]`.
That OVERWRITES the primary sub's derived value with xmm14.

So the primary dispatcher's derived-base value gets CLOBBERED by xmm14!
Then [r12+0xc0] = uninitialized stack garbage for primary chains.

But handlers read it and produce consistent chains... so somehow it
works. Maybe the dispatcher BASE for primary comes from somewhere else
(like the first handler initializes it, or the caller sets it before
VMENTER).

**This needs further investigation. The alt dispatcher has a cleaner
model (sub sets slot 0xc0 → handlers read it → same for all callers).
The primary dispatcher's mechanism is less clear.**

## For now: alt is byte-verified clean

Alt dispatcher has well-defined base = **0x140003DC3**, derived from
its own sub's return address. Every alt chain starts from this base.

Primary dispatcher's base derivation is unclear — the derived value
exists in stack but gets overwritten by xmm14. Need to trace how
primary chain handlers get their [r12+0xc0] value.

## Also note

The fact that both bases end at `0x140003DC3` suggests EAC VMProtect
uses a SHARED VM CODE REGION starting at `0x140003DC3`. Handlers in
this region expect to be called as "base + opcode-displacement +
operand-displacement". The two dispatchers converge here before
entering their respective first handlers.
