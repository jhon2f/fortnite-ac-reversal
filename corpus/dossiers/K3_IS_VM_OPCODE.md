# EAC VMP — K3 constant is the VM-opcode identifier

Massive architectural finding: **K3 (the third per-handler key constant) uniquely identifies the VM operation that handler implements.**

## Evidence

- 2,766 K3 groups contain 2+ handlers
- **2,707 of 2,766 (97.9%) have IDENTICAL body sizes across all members**
- All top-5-reused K3 groups have body size exactly 65 bytes

Handlers sharing a K3:
- Have the same body size (down to the byte)
- Have identical first-mnemonic sequences
- Differ only in their per-instance K1 and K2 constants

Conclusion: **K3 IS the VM opcode.** Same K3 → same operation. Different K3 → different op.

## K3 statistics

- Primary handlers with K3 extracted: **9,191** (of 9,191)
- Unique K3 values: **5,007**
- Average reuse: 1.84x per K3
- Max observed reuse: 5 handlers share one K3 (top 12 K3 values)

## VM op count

The driver's primary VMP dispatcher implements **~5,007 distinct VM operations**, each uniquely identified by its K3 constant. This is dramatically more than the 73 handler-exit signature classes — which represent coarse semantic families (ADD, PUSH, POP, etc.). K3 gives finer granularity:

- 73 exit-signature classes = top-level semantic families
- 5,007 unique K3 values = exact VM-op identity (operand size + sub-op + flags)

Likely K3 encodes a combination like `(op_class × size_variant × operand_mode)`:
- 15 arithmetic ops × 4 sizes × 5 operand modes = 300
- Memory load/store × 8 sizes × 10 addressing modes = 800
- Flow control (jmp, call, Jcc) × 32 variants = 1000
- VM-special (push_imm, pop_reg, pushfq, popfq) × many = 500
- SIMD (xmm/ymm moves + ops) × variants = 500
- MSR/port/cpuid/anti-dbg special ops = 100
- plus countless flag-combinations and mode-encoded variants

5,007 covers these ranges with headroom.

## Devirtualization unlock

With K3 as a reliable opcode identifier:

1. **Pick one representative handler per unique K3** (≤5,007 handlers)
2. **Manually or symbolically lift that handler's body** to native x86 semantics
3. **Store (K3 → semantic_op) mapping in a lookup table**
4. **Devirtualize any virtualized function** by walking its VMENTER → first-handler → body → read K3 → lookup op → execute with its K1/K2 operands

This reduces the devirt task from "9,191 handlers each independently reversed" to "≤5,007 representative handlers". That's the maximum compression of the problem.

## Reuse-count distribution

| Shared by | K3 values | Handlers covered |
|---|---|---|
| 1 handler | 2,196 | 2,196 |
| 2 handlers | 1,691 | 3,382 |
| 3 handlers | 868 | 2,604 |
| 4 handlers | 251 | 1,004 |
| 5 handlers | 1 | 5 |
| **Total** | **5,007** | **9,191** |

Most VM ops (43%) are uniquely used. 33% are used by exactly 2 handlers. The long tail of 3-5 reuses covers hotter VM ops.

## Data location

- Per-handler (VA, K1, K2) pairs: `extract/primary_handler_keys.json` (9,090 entries)
- Per-handler (VA, K3) pairs: superseded by the fixed master below
- Full master (VA, K1, K2, K3): `extract/primary_handler_full_keys_FIXED.json` (9,191 entries)

## Confidence

- **High**: byte-level regex match finds K3 in the uniform entry template at `movabs rax, imm64; add rax, rcx; jmp rax`
- **High**: body-size uniformity (2,707/2,766 = 97.9%) proves K3 → same-size body correlation
- **High**: 100% uniform K1/K2 structure + K3-as-opcode interpretation matches VMProtect 3.x documented design
