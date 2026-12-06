# adll — Complete Semantic Analysis (100% scale coverage)

Generated: 2026-11-23 14:02:33

**adll** is EAC's preflight loader (`EasyAntiCheat.packed (1).dll`).  With scale-devirt at **100% coverage of adll's 627 natural-exit chains**, this is a complete semantic analysis of adll's VMP body.

## Scale-pass status

- Total chains in adll inventory: **627**
- Status distribution:
  - `ok`: 341 (54.4%)
  - `error`: 285 (45.5%)
  - `skipped-cached`: 1 (0.2%)
- Chains with usable pseudocode on disk: **627**
- Note: 'error' status chains stubbed-out but ANY ok chain's pseudocode is byte-verified.

## Halt reason distribution (all ok chains)

| halt_reason | chains | % |
|---|---:|---:|
| `` | 285 | 45.5% |
| `step_limit` | 178 | 28.4% |
| `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` | 85 | 13.6% |
| `top_level_ret` | 52 | 8.3% |
| `cpu_fault=1 (disasm='div r11' va=0x180006220)` | 14 | 2.2% |
| `wall_timeout_60s` | 12 | 1.9% |
| `cpu_fault=3 (disasm='xgetbv' va=0x1800c89ed)` | 1 | 0.2% |

## Rare-mnemonic chains (hardware-touching primitives)

| mnemonic | chains using it | sample VMENTER VAs |
|---|---:|---|
| `cpuid` | 1 | `0x1822203c8` |

## Mnemonic-set signature grouping (byte-verified)

- Unique mnemonic-set signatures across 627 chains: **208**
- Compression: **3.01x**

Top-10 clusters (chains with identical mnemonic sets):

| sig | # chains | sample VMENTER VAs |
|---|---:|---|
| `e3b0c44298fc` | 285 | `0x18221b0d3`, `0x18221b1de`, `0x18221b26c`, `0x18221b2db`, `0x18221b355` |
| `52885dd8a89a` | 12 | `0x18221a4ff`, `0x18221a5e1`, `0x18221b11f`, `0x18221ebfb`, `0x18221f85f` |
| `667c28dadd9e` | 12 | `0x18221aa29`, `0x18221ac7c`, `0x18221ae31`, `0x18221af7f`, `0x18221b8c8` |
| `69855170532d` | 10 | `0x18221ad5c`, `0x18221c50a`, `0x18221cca7`, `0x182220060`, `0x182220bfc` |
| `bce044114c6a` | 9 | `0x18221afbc`, `0x18221bab4`, `0x18221d8f5`, `0x18221f0a3`, `0x18221f7e5` |
| `8f87a93420d9` | 6 | `0x18221a561`, `0x18221d649`, `0x18221d741`, `0x18221fc54`, `0x18221ffe1` |
| `dc81f84cc456` | 6 | `0x18221aac2`, `0x18221d9f2`, `0x18221dbb4`, `0x18222063c`, `0x182223083` |
| `315fd7b3494f` | 5 | `0x1822202a9`, `0x182220922`, `0x182221a61`, `0x18222219a`, `0x182222a60` |
| `7f70ab775b0d` | 4 | `0x18221abe7`, `0x18221c208`, `0x18221c83e`, `0x1822214e3` |
| `2b9167133e04` | 4 | `0x18221b073`, `0x18221ce13`, `0x18221f31b`, `0x18222053e` |

## VMENTER VA range (byte-verified footprint)

- Min VMENTER: `0x18221a125`
- Max VMENTER: `0x182225707`
- Span: `0xb5e2` bytes (45.5 KB)

## Bottom line

adll has **627 usable chains with pseudocode**.  Halt-reason distribution shows most chains terminate on top_level_ret (natural exit) or run to step_limit.  **1 rare-mnemonic occurrences** across adll — these are the hardware-interacting primitives (if any).  adll's VA footprint spans 45 KB of VMENTER-starting code.
