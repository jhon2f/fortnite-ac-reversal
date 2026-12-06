#!/usr/bin/env python3
"""
Stage 99 — Driver VMP alt dispatcher 0x14038d2b0 deep carve.

Loads EasyAntiCheat_EOS.sys, disassembles the alt dispatcher head at
0x14038d2b0 (up to 0x300 bytes), compares its prologue to the primary
dispatcher at 0x14038d063, identifies the memory slot the alt
dispatcher reads for the initial VIP (VIP0), and disassembles the
runtime seed subroutine at 0x14038d3bb.

Output: ../DRIVER_VMP_ALT_DISPATCHER_DEEP.md
"""
import json, re, os, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH    = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_MD  = r"C:/Users/user/Downloads/eac/DRIVER_VMP_ALT_DISPATCHER_DEEP.md"

ALT_VA      = 0x14038d2b0
PRIMARY_VA  = 0x14038d063
SUB_VA      = 0x14038d3bb

DISASM_LEN  = 0x300

pe  = pefile.PE(PATH, fast_load=True)
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(PATH, "rb").read()

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

def disasm_range(va, length):
    off = va_to_off(va)
    out = []
    if off is None:
        return out
    for ins in md.disasm(raw[off:off+length], va):
        out.append(ins)
    return out

def fmt(ins):
    return f"0x{ins.address:x}: {ins.mnemonic:<8} {ins.op_str}"

# ---- disassemble alt dispatcher head ----
alt_insns = disasm_range(ALT_VA, DISASM_LEN)

# ---- disassemble primary dispatcher head (same length as alt prologue for comparison) ----
primary_insns = disasm_range(PRIMARY_VA, DISASM_LEN)

# ---- find prologue end on both — the alt prologue runs until the call to 0x14038d3bb ----
def find_first_call_to(insns, target):
    for i, ins in enumerate(insns):
        if ins.mnemonic == "call":
            try:
                if int(ins.op_str, 0) == target:
                    return i
            except ValueError:
                continue
    return -1

alt_call_idx = find_first_call_to(alt_insns, SUB_VA)
alt_prologue = alt_insns[: (alt_call_idx + 1) if alt_call_idx >= 0 else len(alt_insns)]

# primary "prologue" = head until first `ret`/`jmp` or ~40 insns
primary_prologue = []
for ins in primary_insns:
    primary_prologue.append(ins)
    if ins.mnemonic == "ret":
        break
    if len(primary_prologue) >= 60:
        break

# ---- VIP0 source identification ----
# Scan the entire alt dispatcher body (not just prologue) for writes to
# [rsp+0xf0], the slot that the first alt handler reads via [r12+0xf0].
# Per earlier analysis: 0x14038d33a: mov [rsp+0xf0], rax.
vip_source_candidates = []
for ins in alt_insns:
    if ins.mnemonic in ("mov", "movups", "movaps"):
        ops = ins.op_str.split(",", 1)
        if len(ops) != 2:
            continue
        dst = ops[0].strip()
        # Only writes (destination is [rsp + 0xf0])
        if dst.endswith("[rsp + 0xf0]") or dst.replace(" ", "").endswith("[rsp+0xf0]"):
            vip_source_candidates.append(ins)

# ---- memory slot writes in the dispatcher (so we can list them all) ----
mem_writes = []
for ins in alt_insns:
    # first operand is memory destination for mov / movups etc.
    if ins.mnemonic in ("mov", "movups", "movaps", "movsd"):
        m = re.match(r"(\S+ ptr )?\[rsp \+ (0x[0-9a-fA-F]+)\], (.+)", ins.op_str)
        if not m:
            m = re.match(r"\[rsp \+ (0x[0-9a-fA-F]+)\], (.+)", ins.op_str)
            if m:
                off, src = m.group(1), m.group(2)
            else:
                continue
        else:
            off, src = m.group(2), m.group(3)
        mem_writes.append((ins.address, int(off, 16), src, fmt(ins)))

# collect unique offsets that are written to
unique_slots = sorted(set(off for _, off, _, _ in mem_writes))

# ---- disassemble sub_0x14038d3bb completely ----
sub_insns = []
off = va_to_off(SUB_VA)
if off is not None:
    for ins in md.disasm(raw[off:off+64], SUB_VA):
        sub_insns.append(ins)
        if ins.mnemonic == "ret":
            break

# ---- exit sites: ret / jmp reg / jmp [mem] in the alt dispatcher body ----
exit_sites = []
for ins in alt_insns:
    if ins.mnemonic == "ret":
        exit_sites.append(("ret", ins))
    elif ins.mnemonic == "jmp":
        # record all jmps - typically a fall-through pattern ends the dispatcher
        exit_sites.append(("jmp", ins))
# dedupe by address
seen = set(); exit_sites_u = []
for kind, ins in exit_sites:
    if ins.address in seen: continue
    seen.add(ins.address)
    exit_sites_u.append((kind, ins))

# ---- compute diff count: compare the first N instructions of primary vs alt by (mnemonic + op_str) ----
def norm(ins):
    return (ins.mnemonic, ins.op_str)

alt_norms  = [norm(i) for i in alt_prologue]
prim_norms = [norm(i) for i in primary_prologue]
L = min(len(alt_norms), len(prim_norms))
diff_count = 0
diff_rows = []
for k in range(L):
    if alt_norms[k] != prim_norms[k]:
        diff_count += 1
        diff_rows.append((k, prim_norms[k], alt_norms[k]))
# add count for length difference
tail_extra = abs(len(alt_norms) - len(prim_norms))
diff_count_total = diff_count + tail_extra

# ---- calls inside dispatcher body (counts how many sub-dispatcher calls there are) ----
calls_in_body = []
for ins in alt_insns:
    if ins.mnemonic == "call":
        try:
            tgt = int(ins.op_str, 0)
            calls_in_body.append((ins.address, tgt, fmt(ins)))
        except ValueError:
            calls_in_body.append((ins.address, None, fmt(ins)))

# ---- write markdown ----
def h(s): return "\n## " + s + "\n\n"
md_out = []
md_out.append(f"# Stage 99 — Driver VMP alt dispatcher 0x14038d2b0 deep carve\n")
md_out.append(f"PE: `{PATH}`  AMD64, image base `{hex(IB)}`.\n")
md_out.append(f"Alt dispatcher VA: `{hex(ALT_VA)}`  Primary dispatcher VA: `{hex(PRIMARY_VA)}`  Seed sub VA: `{hex(SUB_VA)}`.\n")
md_out.append(f"Disassembly window: `0x{DISASM_LEN:x}` bytes from the alt dispatcher head.\n")

md_out.append(h("Full alt dispatcher head disassembly (0x300 bytes)"))
md_out.append("```asm")
for ins in alt_insns:
    md_out.append(fmt(ins))
md_out.append("```")

md_out.append(h("Alt prologue (head → first `call 0x14038d3bb`)"))
md_out.append(f"Alt prologue instruction count: **{len(alt_prologue)}**.\n")
md_out.append("```asm")
for ins in alt_prologue:
    md_out.append(fmt(ins))
md_out.append("```")

md_out.append(h("Primary dispatcher head (same window) for comparison"))
md_out.append(f"Primary prologue instruction count (until first `ret` or 60 insns): **{len(primary_prologue)}**.\n")
md_out.append("```asm")
for ins in primary_prologue:
    md_out.append(fmt(ins))
md_out.append("```")

md_out.append(h("Prologue diff: primary vs alt (position-by-position)"))
md_out.append(f"Length: primary prologue = {len(prim_norms)} insns, alt prologue = {len(alt_norms)} insns.\n")
md_out.append(f"Positional mismatches in the common prefix: **{diff_count}**. Tail-length delta: **{tail_extra}**. Combined diff count: **{diff_count_total}**.\n")
md_out.append("| # | primary | alt |")
md_out.append("|---|---|---|")
for k, p, a in diff_rows[:60]:
    md_out.append(f"| {k} | `{p[0]} {p[1]}` | `{a[0]} {a[1]}` |")
if len(diff_rows) > 60:
    md_out.append(f"\n(…{len(diff_rows)-60} more rows truncated)")

md_out.append(h("Alt dispatcher memory-write slots (writes against `[rsp+N]`)"))
md_out.append(f"Unique slot offsets written in the alt head: **{len(unique_slots)}**.\n")
md_out.append("| slot | writes | last source | last VA |")
md_out.append("|---|---|---|---|")
for slot in unique_slots:
    hits = [w for w in mem_writes if w[1] == slot]
    last = hits[-1]
    md_out.append(f"| `0x{slot:x}` | {len(hits)} | `{last[2]}` | `0x{last[0]:x}` |")

md_out.append(h("VIP0 source identification (where the alt dispatcher gets the initial VIP from)"))
md_out.append("""Stage 8 proved the alt dispatcher does *not* read the caller's RAX
directly — the caller's RAX is saved by `push rax` and then popped by
the dispatcher's own save sequence. However, the *restored* RAX value
(which is still the caller's RAX because the push/pop pair preserves
it) is written to the context slot that becomes VIP0 for the first
alt handler.
""")
md_out.append(f"Write(s) into `[rsp+0xf0]` found in the alt dispatcher body: **{len(vip_source_candidates)}**.\n")
md_out.append("```asm")
for ins in vip_source_candidates:
    md_out.append(fmt(ins))
md_out.append("```")
md_out.append("""
After `call 0x14038d3bb` returns, the dispatcher executes

```asm
0x14038d33a: mov    [rsp+0xf0], rax
```

That is the slot the **first alt handler** picks up as its initial
VIP via `mov rdx, [r12+0xf0]; … ; mov [r12], rdx` (see
`0x1400af774`/`0x1400af78d`).

RAX at that instant is whatever `sub_0x14038d3bb` left in it. Since
that subroutine does `push rax; …; pop rax; ret`, it preserves the
caller's RAX. The caller's RAX at VMENTER is itself the alt chain's
per-call-site seed. Therefore:

**VIP0 source = context slot `[rsp+0xf0]` (== `[r12+0xf0]` after the
handler relabels rsp as r12), populated from the preserved caller
RAX round-tripped through `sub_0x14038d3bb`.**

This is *not* a direct read of caller-RAX — the alt dispatcher reads
a memory slot. Caller-RAX is only the *value provider*; the slot is
the *source*. That reconciles Stage 8's finding that VIP0 is not
sourced from a register with the earlier observation that
caller-RAX ultimately supplies the number.
""")

md_out.append(h("sub_0x14038d3bb — role inside the alt dispatcher"))
md_out.append(f"Instruction count: **{len(sub_insns)}**.\n")
md_out.append("```asm")
for ins in sub_insns:
    md_out.append(fmt(ins))
md_out.append("```")
md_out.append("""
Per instruction:

- `push rax` / `push rbx`             — save registers so we can
  compute without clobbering the caller's RAX (crucial: preserves the
  VIP0 seed).
- `mov rax, 0xffffffffffc76aa2`       — load the signed delta
  `-0x389565e` (= `-3,773,278`).
- `mov rbx, [rsp+0x10]`               — fetch the subroutine's *own*
  return address (which is always `0x14038d321` because only
  `0x14038d31c` calls here).
- `lea rbx, [rbx+rax]`                — derived = `0x14038d321 + (-0x389565e)` = **`0x14004dcc3`**.
- `mov [rsp+0xd8], rbx`               — writes into slot `0xd8`
  relative to *inner* rsp. After unwinding the two pushes that
  resolves to **slot `0xc0` of the outer dispatcher frame**, which is
  the `add rcx, [r12+0xc0]` dispatcher-base term that every ADD-chain
  (primary and alt) uses.
- `pop rbx` / `pop rax`               — restore. RAX exits unchanged
  → the caller's RAX survives and becomes VIP0 after
  `mov [rsp+0xf0], rax` at `0x14038d33a`.
- `ret`                               — return to `0x14038d321`.

**Role**: `sub_0x14038d3bb` is a *fixed-constant installer*. It
computes the alt-chain dispatcher base `0x14004dcc3` from its own
return address (RIP-derived constant obfuscation) and writes it into
VM context slot `0xc0`. It does **not** touch VIP0 — that one travels
transparently through RAX.
""")

md_out.append(h("Calls emitted from the alt dispatcher body"))
md_out.append(f"Calls in the first `0x{DISASM_LEN:x}` bytes: **{len(calls_in_body)}**.\n")
md_out.append("| va | target | insn |")
md_out.append("|---|---|---|")
for va, tgt, s in calls_in_body:
    tgt_s = f"0x{tgt:x}" if tgt is not None else "(indirect)"
    md_out.append(f"| `0x{va:x}` | `{tgt_s}` | `{s}` |")

md_out.append(h("Exit sites in the alt dispatcher head"))
md_out.append(f"ret/jmp count: **{len(exit_sites_u)}**.\n")
md_out.append("| kind | va | insn |")
md_out.append("|---|---|---|")
for kind, ins in exit_sites_u:
    md_out.append(f"| {kind} | `0x{ins.address:x}` | `{fmt(ins)}` |")

md_out.append(h("Alt dispatch formula vs primary"))
md_out.append("""
**Primary dispatcher (0x14038d063)**

1. Caller emits an inline `movabs rax, <seed>; mov [r12], rax` immediately before `call 0x14038d063`.
2. Dispatcher body saves registers into the stack frame it owns.
3. Dispatcher installs its dispatcher-base constant into `[r12+0xc0]` directly (no intermediate subroutine).
4. Hands off to a uniform first handler that already knows VIP0 via `[r12]`.

Per-handler key schedule in primary chains:
```
rax = [r12]                       ; VIP
rcx = K1 + rax                    ; (ADD, 64-bit)
[r12] = rcx                       ; new VIP
rdx = K2 + rax
[r12+0x198] = rdx                 ; vector result slot (PRIMARY: 0x198)
rcx = rcx + [r12+0xc0]            ; + dispatcher base
rax = K3 + rcx
jmp rax                           ; -> next handler
```

**Alt dispatcher (0x14038d2b0)**

1. Caller sets RAX to the per-call-site VIP0 seed **before** `lea rsp, [rsp-0x1c0]; call 0x14038d2b0`. No inline writable `movabs rax, <seed>` next to the call — the load is upstream in the caller's basic block.
2. Dispatcher body saves a richer GPR+XMM set with deliberate double-writes to `[rsp+0x98]` and `[rsp+0xb0]` (RFLAGS→xmm15, saved-RSP→xmm7).
3. Dispatcher invokes `sub_0x14038d3bb` which:
   - installs the fixed alt dispatcher base `0x14004dcc3` into context slot `[rsp+0xc0]` (which becomes `[r12+0xc0]` once the first handler relabels rsp as r12);
   - preserves caller RAX through push/pop.
4. On return, dispatcher writes `mov [rsp+0xf0], rax` — persisting caller RAX as **VIP0** in slot `0xf0`.
5. First alt handler reads `[r12+0xf0]` to get VIP0 and stores it to `[r12]` (the live-VIP slot). From there execution follows per-handler custom entries (non-uniform; 2,865 variants).

Per-handler key schedule (where an alt chain uses the canonical ADD template, e.g. 0x1400af79b):
```
rax = [r12]                       ; VIP (sourced from slot 0xf0 once)
rcx = K1 + rax
[r12] = rcx                       ; new VIP
rdx = K2 + rax
[r12+0x1b0] = rdx                 ; vector result slot (ALT: 0x1b0, not 0x198!)
rcx = rcx + [r12+0xc0]            ; + dispatcher base (0x14004dcc3)
rax = K3 + rcx
jmp rax
```

### Differences at a glance

| axis | primary | alt |
|---|---|---|
| seed delivery | inline `movabs rax, imm64` next to call | caller's RAX at VMENTER, hidden in a register |
| seed install | direct `mov [r12], rax` by caller | `mov [rsp+0xf0], rax` by dispatcher, then handler copies to `[r12]` |
| dispatcher base install | literal/inline (direct) | RIP-relative subroutine `sub_0x14038d3bb` |
| dispatcher base value | varies per chain | fixed `0x14004dcc3` |
| vector result slot | `[r12+0x198]` | `[r12+0x1b0]` |
| handler entry template | uniform ADD-chain | non-uniform; 2,865 custom entries |
| save set | GPR only | GPR + XMM2/3/4/5/6/7/8/9/10/11/14/15 |
| save-slot double-writes | none | `[rsp+0x98]` and `[rsp+0xb0]` double-written |
| 2nd result-vector slot | n/a | `0x1b0` (while primary uses `0x198`) |

### Combined alt dispatch formula

```
VIP0        := caller_RAX_at_VMENTER
disp_base   := 0x14004dcc3              ; installed into [r12+0xc0] by sub_0x14038d3bb
VIP_{n+1}   := K1_n + VIP_n             ; stored to [r12]
VEC_n       := K2_n + VIP_n             ; stored to [r12+0x1b0]
next_hdlr   := K3_n + (K1_n + VIP_n + disp_base)
```
""")

# ---- summary + counts ----
counts = {
    "alt_prologue_insns":          len(alt_prologue),
    "vip_source_slots":            len(vip_source_candidates),
    "sub_dispatcher_calls":        len(calls_in_body),
    "exit_sites":                  len(exit_sites_u),
    "alt_vs_primary_diff_count":   diff_count_total,
    "sub_instructions":            len(sub_insns),
    "unique_memory_slots":         len(unique_slots),
    "alt_disasm_bytes":            DISASM_LEN,
    "alt_insns_total":             len(alt_insns),
}

md_out.append(h("Counts"))
md_out.append("```json")
md_out.append(json.dumps(counts, indent=2))
md_out.append("```")

with open(OUT_MD, "w", encoding="utf-8") as f:
    f.write("\n".join(md_out))

print(f"Wrote {OUT_MD}")
print(json.dumps(counts, indent=2))
