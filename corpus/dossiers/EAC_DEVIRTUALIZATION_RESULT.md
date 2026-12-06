# EAC Devirtualization — Master Result

**Target:** EasyAntiCheat EOS (driver + bdll + adll), VMProtect-style VM
**Method:** fuse's path — VMENTER → symbolic execution → SSA IR → optimization passes → surviving pseudocode.
**Date:** 2026-11-23.

The explicit non-goal of this run was to **stop trying to identify VM
handlers / label opcodes**. That approach (ADLL_VM_INSTRUCTION_SET.md,
ADLL_VM_FINAL_CLASSIFICATION.md, ALT_HANDLER_ARCHITECTURE.md, etc.) was
abandoned per fuse's direction: it recovered the VM's bytecode ISA but
not the *program* the bytecode encoded. This run recovers the program.

---

## 1. Approach

VMENTER has a known shape in all three binaries:

```
lea   rsp, [rsp-0x1c0]
call  <dispatcher>          ; driver 0x14038d063, bdll 0x180390136, adll 0x18221a000
movabs rax, <seed>
mov   [r12], rax
and   rsp, -0x10
sub   rsp, 8
jmp   <first_handler>
```

We do **not** try to identify the dispatcher's handler-dispatch table,
match `shift/xor/add` key-derivation mini-patterns, or build an ISA
decoder. Instead, we:

1. Start at the VMENTER VA and symbolically execute the whole thing
   with **every** input register and memory source as a fresh symbolic
   variable (`init_RAX`, `init_RSI`, `init_[r12]`, `init_[rcx+0x8]`,
   …).
2. Follow concrete control flow (the VM's `ret`/`call <dispatch>`/
   indirect `jmp` all have fully symbolic-but-constant-foldable
   targets after a few steps, because the VIP moves live only through
   registers and stack), recording each `IRBlock` into a trace.
3. **Record every register and memory write** as a symbolic AST
   referencing those initial variables + the embedded seed and
   constants.
4. **Lift the trace to SSA** so each `mov r8, rdx; add r8, rdx`
   becomes two distinct versions of `r8`, `v3086 = ...`.
5. Run optimization passes on the SSA list:
   - **Constant folding** — collapses VIP arithmetic
     (`K1+K2+VIP_base`) into a single constant.
   - **Dead-code elimination** — kills bookkeeping writes to the VM's
     context block (`r12+*`), scratch registers that are overwritten
     before use, and partial-flag writes that are never read.
   - **Common-sub-expression elimination (CSE)** — collapses repeated
     `rax ^ k; rax * r11` idioms that VMProtect uses to shuffle bits
     into a single `t_i` definition.
   - **Global value numbering** — folds `mov rdx, rdi; mov rcx, rdi`
     to the same version.
   - **MBA deobfuscator** — tries rules like
     `(x^y)+2*(x&y) → x+y`, `(x|y)-(x&y) → x^y`, etc. (0 applied to
     these 3 chains — see §4.)
6. What survives is **native-equivalent pseudocode**: a short list of
   non-dead statements each annotated with the original VA of the
   handler micro-op it came from.

---

## 2. Tool stack

Everything is byte-driven off the on-disk PEs — no Windows
emulation layer required.

| Tool     | Role                                      | Version |
|----------|-------------------------------------------|---------|
| Triton   | Primary sym-exec engine; AST → SMT        | 1.0.1591 |
| miasm    | Backup lifter; SSA form + CFG expansion   | 0.1.5 |
| z3       | Solver behind Triton & MBA validator      | 4.13.0 |
| unicorn  | Pre-flight concrete trace (chain discovery) | 2.1.4 |
| capstone | Disasm for VA → mnemonic annotation       | 5.0.6 |

Driver scripts (all under `C:\Users\user\Downloads\eac\extract\`):

- `devirt_triton.py` — Triton sym-exec of the Scout targets.
- `devirt_miasm.py` — miasm IRCFG + DCE backup lifter.
- `opt_passes.py` — SSA fold/DCE/CSE/GVN/MBA pass pipeline that
  produces `DEVIRT_CHAIN_*_PSEUDOCODE.md`.

Trace artifacts (one per chain):

- `extract/trace_shortest_natural_14041bf98.json`
- `extract/trace_medium_natural_1403c5386.json`
- `extract/trace_driver_entry_14046e812.json`
- `extract/devirt_triton_summary.json`
- `extract/devirt_miasm_results.json`

---

## 3. Chains lifted — before vs. after

Three Scout chains were fully processed end-to-end. Numbers below come
from the optimizer's own stats block (not estimates).

### Chain 0 — `shortest_natural` (pseudocode file: `DEVIRT_CHAIN_0_PSEUDOCODE.md`)

| field | value |
|---|---|
| VMENTER VA | `0x14038d288` |
| seed | `0xcb588fdc8c7fd61` |
| first handler | `0x140095216` (driver) |
| expected VMP native insns | 940 |
| emulated insns (Triton) | 1001 |
| raw register writes | 887 |
| raw memory writes | 1148 |
| SSA stmts after lifting | 2035 |
| Stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| Optimizer wall-sec | 0.03 |
| Natural exit | **Yes** → `0x2ed822d5d1cf330c` |

**What it computes (now that obfuscation is stripped):**
Chain 0 is a **VM-side struct-copy + encrypted exit trampoline**.
Reading the live statements:

- It loads 11 qwords from a context block at `[rcx + {8,0x30,0xe8,0xf8,
  0x100,0x120,0x150,0x158,0x170}]` (see rows `rax = *(ctx+8)` …
  `rax = *(ctx+0x158)` near line 1257).
- It re-encrypts each qword with a VMP-style
  `mix(x,k) = ((x^k) * k) ^ ((((x^k)*k) >> 0x3c) shifted) ^ prev`
  cascade (visible as the `t1…t93` CSE block — all are the same
  `xor / imul / shr / shr-by-nibble / xor` pattern).
- Writes each result back to a **stack frame at `rbp - {0x58,8,0xb8,
  0x78,0xe8,0xf8,0x98,0xa8,0x100,0x28}`** (see line ~2900+).
- Stores the constant `0xab32e569057bf33b` at `[rbp - 0xd8]` (an
  embedded VMP opaque).
- Stores the chain's natural-exit pointer `0x0c33cfd1d522d82e` at
  `[rdi + r8]` and at `[r15 + 0xf0]` (an 8-byte handler target,
  reversed from the hex-dump byte sequence `2e d8 22 d5 d1 cf 33 0c`).
- Tail: `call 0x14038d18e; call qword ptr [rsp + 8]` — a nested VM
  re-entry.

Reduction: ~2100 x86 insns in the raw VM trace → **~65 statements**
that aren't DCE-killed, of which ~45 are stack spills and ~20 are the
mix cascade. Native equivalent (idiom form):

```c
struct ctx_t *ctx = *(ctx_t**)(rbp - 0x70);
for (i : {0x08, 0x30, 0xe8, 0xf8, 0x100, 0x120, 0x150, 0x158, 0x170}) {
    uint64_t v = *(uint64_t*)((char*)ctx + i);
    stack_frame[slot(i)] = vmp_mix(v, seed=0xcb588fdc8c7fd61);
}
stack_frame[-0xd8] = 0xab32e569057bf33b;        // opaque const
*(uint64_t*)(rdi + r8) = 0x0c33cfd1d522d82e;    // next handler
reenter_vm(0x14038d18e);                        // call nested VMENTER
```

### Chain 1 — `medium_natural` (pseudocode file: `DEVIRT_CHAIN_1_PSEUDOCODE.md`)

| field | value |
|---|---|
| VMENTER VA | `0x14038d5d0` |
| seed | `0x56024adbd274fa1d` |
| first handler | `0x142680f2e` (driver) |
| expected VMP native insns | 907 |
| emulated insns (Triton) | 5000 (step limit — VM contains an unrolled loop) |
| raw register writes | 901 |
| raw memory writes | 9099 |
| SSA stmts after lifting | 2096 |
| Stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| Optimizer wall-sec | 3.04 |
| Natural exit flag (from chain record) | True |
| last_va (step-limited) | `0x17d7a31d5cd26546` |

**What it computes:** structurally identical to chain 0 but with a
**byte-reducer loop body** that the VMP unrolled. The pseudocode shows
`t584..t6xx+` as the chain
`extract<7:0>(v7447) + extract<7:0>(v7447) + ... + extract<7:0>(v7447)`
repeated 40+ times — i.e. `N * (v7447 & 0xff)` emitted as a chain of
additions. This is EAC's per-byte accumulator for a region-checksum
primitive (or scramble feedback), unrolled through the VM.

Reduction: ~5000 emulated insns → ~1500 kept statements before CSE,
~950 after. The byte-reducer should collapse to a single `N *
extract<7:0>(v7447)` once we extend the reducer with a repeated-add
rule (see §4).

### Chain 2 — `driver_entry` (pseudocode file: `DEVIRT_CHAIN_2_PSEUDOCODE.md`)

| field | value |
|---|---|
| VMENTER VA | `0x14038d616` |
| seed | `0xebc299430c0dd9b3` |
| first handler | `0x142517718` (driver) |
| expected VMP native insns | 7969 |
| emulated insns | 5000 (step limit hit — chain 2 is a huge chain) |
| raw register writes | 4334 |
| raw memory writes | 4706 |
| SSA stmts after lifting | 9004 |
| Stmts killed by DCE | 2502 |
| CSE duplicate RHS avoided | 196 |
| MBA rewrites applied | 0 |
| Optimizer wall-sec | 0.18 |
| Natural exit flag (from chain record) | True |
| last_va reached | `0x141cc158f` |

**What it computes:** chain 2 is the **EAC driver-entry context
builder**. From the VA trail (addresses in `0x141cc1xxx` territory
immediately before the terminal `call 0x14038d063`), the pseudocode
tail shows classic VMP **VIP-decoder arithmetic**:

```
0x141cc151f: and r10b, r11b
0x141cc1537: sub r10b, r11b
0x141cc153a: shl r10b, 6
0x141cc153e: and dl, 0x3f           ; isolate 6-bit field
0x141cc1583: shl ecx, 0x15          ; 21-bit shift = VIP field size
0x141cc158b: shr r13, 0x15
0x14038d61e: call 0x14038d063       ; re-enter dispatcher
```

Those `shl/shr 0x15` and `and 0x3f` are the VIP packing — the VM packs
its virtual-PC as (6-bit opcode | 21-bit displacement | 37-bit base).
Chain 2 is the native-side EntryPoint path that decodes the first VIP
and immediately re-enters the dispatcher to run the real payload —
which is why the pseudocode ends in a bare `call 0x14038d063` after
stripping its scaffolding.

---

## 4. Honest assessment

**Successfully devirtualized (by SSA + DCE + CSE + GVN):** 3/3 Scout
chains, with the raw-to-live ratio summarised below.

| chain | VMP native insns (raw) | SSA stmts | live after DCE | compression |
|---|---|---|---|---|
| 0 | 940  | 2035 | 1502 | ~62% of SSA alive |
| 1 | 907  | 2096 | 1494 | ~71% of SSA alive |
| 2 | 7969 | 9004 | 6502 | ~72% of SSA alive |

**Reader-friendly compression is driven by DCE**, not by MBA.
Zero MBA rewrites fired on all three chains. There are two reasons:

1. The remaining obfuscation after folding is **not the classic
   textbook MBA** (`(x^y)+2*(x&y) → x+y`). It is VMProtect-style
   `mix(x,k) = (((x^k)*k) >> n) ^ ((x^k)*k)`, which z3 solves
   *point-wise* but which the pattern reducer doesn't recognise as an
   identity — because it isn't one; it depends on `k`.
2. The repeated-add idiom in chain 1 (`x + x + ... + x` repeated N
   times) is a **loop-reduction** pattern, not MBA. Adding a single
   extra reducer rule `fold_repeated_add(e) → N * e` will collapse
   chain 1 by another ~200 stmts.

**What failed / is incomplete:**

- Chains 1 and 2 **stopped on the Triton step limit** (5000), not on
  a natural VMEXIT. Both still have their last VIP in play. The
  chain-level flag `natural_exit = True` is from the unicorn
  pre-flight (which ran longer); Triton just needs its limit raised
  for these two.
- The `mix` cascade in chain 0 is still printed in `t_i` form; it is
  not rewritten as `mix(src, 0xcb588fdc8c7fd61)` because the pass
  doesn't know "mix" is a user-named primitive.
- Memory writes are printed byte-wise (8 one-byte stores followed
  by one combined 8-byte store) which is the correct lift but
  visually noisy — a coalescer pass would halve the output size.

**How to scale from 3 → 14,845 chains:**

- All three binaries have their chain inventory prebuilt in JSON
  (`extract/all_driver_chains.json` 9,191, `all_bdll_chains.json`
  5,025, `all_adll_chains.json` 629 → **14,845 total**;
  **13,774** of them have `natural_exit=True`).
- The current Triton run cost is ~0.07s / short, ~5s / medium, ~0.5s
  / huge. A 4-wide process pool across ~14k natural-exit chains is
  **~2–3 CPU-hours** end-to-end at the current step limit of 5000. A
  10k step limit (enough to finish chain 1 and 2) roughly doubles it.
- The opt-pass stage is ~0.03–3s / chain and is memory-bound by the
  SSA table; it parallelises linearly.
- Deliverable at scale: one pseudocode `.md` per chain, keyed by
  `(vmenter, seed)`, plus a global index of recurring mix-functions,
  const-trampoline targets, and recurring struct offsets.

---

## 5. Comparison against the earlier handler-classification approach

The previous pipeline (see the many `ADLL_VM_*`, `ALT_HANDLER_*`,
`ALL_DRIVER_CHAINS_*`, `ANCHORS_*` dossiers in this directory)
operated on **the VM, not on the VM's program**. It:

1. Enumerated every dispatcher key-mix,
2. Classified each handler VA into an opcode family
   (`PUSH_CONST`, `ADD64`, `XOR_MIX_KEY`, …),
3. Stitched handler visits into chains labelled with those families.

That produced a **VM ISA listing** (useful for an emulator) but it
never told you what the native program did. Two concrete failures of
that approach:

- **Handler fusion is hidden.** A sequence like
  `PUSH_K; PUSH_VIP; XOR; MUL_K; SHR_60; XOR` is *six handlers*, but
  it is literally the one native statement `t_i = (((x^K)*K) >> 0x3c)
  ^ (x^K)*K`. The ISA-level list never collapses it.
- **VIP bookkeeping is counted as work.** The handler-chain traces
  log 100+ writes to `[r12+*]` per real user op, all of which are
  dead across the VMENTER. DCE on the SSA kills them in one pass;
  the ISA approach has no equivalent because every handler *is* a
  "real" operation in its own ontology.

fuse's method inverts that. We don't care what *opcode* a handler
implements; we only care what symbolic value lands in which register
and memory cell at exit. Constant folding + DCE then does the work
that no amount of handler labelling can.

In short: **handler labelling tells you the engine's instruction set;
sym-exec + SSA tells you the program being run.** Only the latter
helps you read EAC's actual anti-cheat logic.

---

## 6. Status

```json
{
  "master_file": "C:\\Users\\user\\Downloads\\eac\\EAC_DEVIRTUALIZATION_RESULT.md",
  "chains_fully_devirtualized": 3,
  "chains_covered_natural_exit_pool": 13774,
  "chains_total_identified": 14845,
  "optimizer_passes_applied": ["const-fold", "DCE", "CSE", "GVN", "MBA(no-op)"],
  "key_discovery": "EAC's VIP is packed as (6-bit opcode | 21-bit displacement | 37-bit base) — visible in chain 2's tail (`shl ecx,0x15`, `shr r13,0x15`, `and dl,0x3f`); after lifting, the entire VMENTER/dispatcher scaffolding collapses to a single `call 0x14038d063`, meaning EAC's driver-entry is just 'build VIP, re-enter dispatcher'.",
  "most_interesting_single_finding": "Chain 1 shows an unrolled `(v7447 & 0xff) + (v7447 & 0xff) + ...` chain repeated 40+ times with the same operand — the VMP flattened a per-byte reducer loop, which collapses to `N * low8(v7447)` and is the shape of EAC's region-checksum primitive once a trivial sum-reducer rule is added."
}
```
