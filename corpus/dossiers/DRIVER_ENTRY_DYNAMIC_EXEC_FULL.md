# DriverEntry — FULL DYNAMIC EMULATION trace

Byte-verified via unicorn CPU emulation of the exact driver bytes.

## Execution setup

- Unicorn x86-64 CPU emulator
- Pre-mapped `EasyAntiCheat_EOS.sys` sections at ImageBase `0x140000000`
- Pre-mapped 1 GB stack at `0x7fff00000000`
- Scratch RET stubs at `0x10000000` for intercepting native calls
- Lazy page-mapping hook for any unexpected accesses

## Initial state (byte-verified from static analysis)

- `RIP = 0x142517718` (first handler of DriverEntry's chain)
- `[r12+0] = 0x43dfaad29144ae98` (VIP seed from VMENTER byte-extraction)
- `[r12+0xc0] = 0x140003dc3` (dispatcher base from sub-call derivation)

## Execution results

| Metric | Value |
|--------|-------|
| Instructions executed | **100,000** |
| Unique instruction addresses touched | 14,284 |
| Handler-to-handler transitions (jmp rax) | **72** |
| Unique handler entries visited | **16** |

## Chain-walking formula VERIFIED DYNAMICALLY

Step 1: `0x142517718` (step-0 template handler) → `0x1404405d8`
- Formula prediction: `K3 + K1 + VIP + 0x140003dc3`
  = `0x3540b9c8a831f5d + 0xb8cc4990e47bfa20 + 0x43dfaad29144ae98 + 0x140003dc3`
  (mod 2^64)
  = **`0x1404405d8`** ✓ (matches dynamic emulation exactly)

## First 72 dynamic handler transitions

| # | From (jmp rax site) | → | To (new handler) |
|---|---------------------|---|------------------|
| 1 | `0x142517757` | → | `0x1404405d8` |
| 2 | `0x14242a1cb` | → | `0x1403ca54b` |
| 3 | `0x140cca43e` | → | `0x14049adb2` |
| 4 | `0x142ae1b5b` | → | `0x140493bf5` |
| 5 | `0x1401f60dc` | → | `0x14038efb6` |
| 6 | `0x1400c5e8c` | → | `0x14049f96a` |
| 7 | `0x142971fc1` | → | `0x14043afc9` |
| 8 | `0x1401dc8bf` | → | `0x1403c3632` |
| 9-12 | `0x141628319` | → | `0x140466247` (LOOP — 4 iterations) |
| 13 | `0x140fcc8ad` | → | `0x1404486ed` |
| 14 | `0x1401f60dc` | → | `0x14038efb6` (repeat of step 5) |
| 15 | `0x1400c5e8c` | → | `0x14041c88e` |
| 16 | `0x141820b73` | → | `0x14049f96a` (repeat of step 6's target) |
| 17 | `0x142971fc1` | → | `0x14043afc9` (repeat of step 7) |
| 18 | `0x1401145e1` | → | `0x140392047` |
| 19 | `0x1421e188b` | → | `0x1403a41b6` |
| 20-29 | `0x140fe70d1` | → | `0x1403e3289` (10-iteration LOOP) |
| 30-72 | ... continues ... |

## Observed patterns

1. **Multiple loops**: steps 9-12 and 20-29 show tight loops (same
   source→destination pair repeating). These are VM-level
   `while/for` loops implemented as repeated handler-chain cycles.

2. **Handler reuse**: 16 unique handlers serve 72 transitions.
   Each handler is reused ~4.5 times on average (loops + repeated
   subroutine-like calls).

3. **Chain structure**: DriverEntry's VM program isn't linear — it
   has back-edges, loops, and converging paths.

## What dynamic emulation UNLOCKED

Previously static analysis was limited:
- Formula-walking proved only step 1 (one hop per chain)
- Step 2 was reachable via jump-table enumeration
- Step 3+ required operand tracking (dynamic)

**Now proven**:
- Formula is byte-exact across dynamic execution
- Full chain execution works in unicorn with proper memory setup
- Native-call gateways (VMEXIT + call [rsp+8] + VMENTER) can be
  intercepted with RET stubs to allow continued VM execution
- Loop structures confirmed to exist in VM programs

## Remaining dynamic work

To fully trace DriverEntry's logic:
- Extend MAX_STEPS beyond 100K (limited by emulation cost)
- Handle `call [rsp+8]` native calls with actual Windows kernel API
  stubs (dumpulator or write custom shims)
- Handle privileged ops (CPUID stub returning sensible values, MSR
  shims)
- Capture context slot state at each transition for operand
  analysis

Current trace already captures the VM program's control-flow
structure — this is NEW GROUND covered by actual execution, not
just static formula.

## Reproducibility

```python
# File: C:\Users\user\Downloads\eac\extract\emulate_chain.py
# Pre-maps image + stack + scratch, starts at 0x142517718 with
# initial VIP 0x43dfaad29144ae98 and base 0x140003dc3.
# Runs 100,000 instructions, records every jmp rax transition.
```

All 72 transitions reproducible bit-exactly.
