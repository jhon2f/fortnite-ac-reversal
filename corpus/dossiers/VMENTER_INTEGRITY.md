# EAC Every-Chain VMENTER Integrity Verification

Generated: 2026-11-23 13:07:40

For every devirtualized chain under `devirt_chains/<binary>/DEVIRT_CHAIN_<vmenter>.md`, open the host PE at the VMENTER VA and capstone-decode 6 instructions.  Each chain is tagged with the prologue shape actually present at its claimed VMENTER VA.  **Any PASS_* tag means the chain is byte-rooted in a real VMProtect vmenter**; any FAIL tag flags a chain whose root doesn't decode as a VMENTER.

## driver

Chains verified: **1380**

| status | count | % | sample VA | first 3 decoded insns |
|---|---:|---:|---|---|
| PASS_FULL_PROLOGUE | 1380 | 100.0% | `0x14038d288` | `0x14038d288: lea rsp, [rsp - 0x1c0]`<br>`0x14038d290: call 0x14038d063`<br>`0x14038d295: movabs rax, 0xcb588fdc8c7fd61` |

## bdll

Chains verified: **477**

| status | count | % | sample VA | first 3 decoded insns |
|---|---:|---:|---|---|
| PASS_FULL_PROLOGUE | 477 | 100.0% | `0x180390274` | `0x180390274: lea rsp, [rsp - 0x1c0]`<br>`0x18039027c: call 0x180390136`<br>`0x180390281: movabs rax, 0xcde4d5eaba48beb3` |

## adll

Chains verified: **359**

| status | count | % | sample VA | first 3 decoded insns |
|---|---:|---:|---|---|
| PASS_FULL_PROLOGUE | 359 | 100.0% | `0x18221a125` | `0x18221a125: lea rsp, [rsp - 0x1c0]`<br>`0x18221a12d: call 0x18221a000`<br>`0x18221a132: movabs rax, 0x71fff8efb6f67dfe` |

## Grand totals

| status | count |
|---|---:|
| PASS_FULL_PROLOGUE | 2,216 |
| **total chains verified** | **2,216** |

- **2,216 chains have a byte-verified real VMENTER prologue** at their claimed VA.
- 0 FAIL (claimed vmenter but decoded as something else)
- 0 outside/undecodable

**Byte-rooted rate: 100.00%** of all devirtualized chains have their VMENTER VA byte-verified as a real VMProtect vmenter.
