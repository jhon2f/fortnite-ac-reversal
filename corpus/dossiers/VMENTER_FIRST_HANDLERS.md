# EAC Driver — first-handler target analysis across 9,191 VMENTER sites

After a VMENTER site calls the context prologue, loads VIP seed, aligns stack, it **jumps** to a first handler body. Every single site has a UNIQUE first-handler target.

- Resolved VMENTER sites: **9,191** (primary prologue 0x14038d063)
- Unique first-handler targets: **9,191**
- Reuse rate: **0%** — every VMENTER has its own distinct entry point

## Architectural consequence

The driver contains **exactly 9,191 distinct virtualized functions**, each with:
1. A unique 64-bit VIP seed loaded via `movabs rax, imm64` (all 9,191 seeds are also unique per prior analysis)
2. A unique first-handler VA jumped to after stack alignment
3. Per-function key material driving the dispatcher formula `next_handler = ctx[0xc0] + new_VIP + KEY3`

This matches VMProtect 3.x's per-function key schedule model perfectly. Each VMENTER starts a distinct VM bytecode program.

The alternate dispatcher 0x14038d2b0 has 2,865 additional VMENTER sites (different post-call pattern — no `movabs rax`). Total: 9,191 + 2,865 = **12,056 virtualized function entry points** in the driver.

## Combining with handler-exit taxonomy

- 73 distinct handler-exit signature classes (per `HANDLER_EXIT_TAXONOMY.md`)
- 9,191+ virtualized functions each built from a sequence of these 73 "opcodes"
- The 73 classes are the VM's semantic alphabet; the 9,191 functions are different "programs" written in that alphabet
- Confirmed cluster `0x14038f750` (3,374 members = 60% of driver) is ONE handler template reused as a VM opcode

## Scalability insight

If we lift ONE representative handler of each of the 73 exit-signature classes, we have the semantic alphabet. Then any one virtualized function can be devirtualized by:
1. Starting at its first-handler VA (known from this analysis)
2. Following the dispatch chain via `ctx[0xc0] + new_VIP + KEY3`
3. Mapping each handler to its lifted semantic equivalent
4. Reconstructing the original native code

That's the full VMP devirt plan. The ~73-handler semantic alphabet + 9,191 VIP seeds + 9,191 first-handler VAs = complete VM program inventory.

## Files

- Full 9,191 VMENTER site list: `VMP_VMENTER_SITES.md`
- Resolved VIP seeds + first handlers: `VMENTER_FULL_RESOLVED.md`
- Pre-call pattern taxonomy: `VMENTER_PRE_PATTERNS.md`
- VIP seed analysis (all unique, cryptographically random): `VIP_SEED_ANALYSIS.md`
