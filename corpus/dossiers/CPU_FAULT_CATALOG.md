# EAC VMP Chain cpu_fault Catalog — native escape primitives

Generated: 2026-12-04 20:37:12

Every devirtualized chain whose halt_reason is `cpu_fault` — Triton hit a native instruction it cannot symbolically emulate.  This happens when the VMP chain transfers control to a real hardware-dependent instruction that requires actual CPU state.  These are **EAC's escape primitives** — instructions the VMP body pivots to for real detection work.

## Summary

| binary | total chains | cpu_fault chains | % fault |
|---|---:|---:|---:|
| driver | 8406 | 453 | 5.4% |
| bdll | 4741 | 619 | 13.1% |
| adll | 627 | 100 | 15.9% |

## driver — 453 cpu_fault chains

### Top-20 distinct fault instructions

| disasm | occurrences | fault VA(s) |
|---|---:|---|
| `div r8` | 198 | `0x140097e22` |
| `xgetbv` | 177 | `0x140272053` |
| `int 0x29` | 35 | `0x14003ce60`, `0x14004eb97`, `0x1400931a4`, `0x1400f8723`, `0x1401a900f`<br>_(…+5)_ |
| `rdmsr` | 15 | `0x14000ef37`, `0x1400809a1`, `0x1403a386e`, `0x1403ae263`, `0x1403af7da`<br>_(…+6)_ |
| `wrmsr` | 8 | `0x1403ae173`, `0x1403b28b4`, `0x1403b5b6a`, `0x1403ba756`, `0x1403bcbf8`<br>_(…+3)_ |
| `shufps xmm9, xmm5, 0xcc` | 7 | `0x14001aeb1`, `0x140043df9` |
| `int3` | 5 | `0x14012264a`, `0x1404035fb` |
| `vmread qword ptr [rdx], rcx` | 2 | `0x14025bff6` |
| `sidt [rax]` | 2 | `0x14040600f`, `0x140480ef5` |
| `xbegin 0x1402481c9` | 2 | `0x1402481c0` |
| `out dx, eax` | 1 | `0x14040fd43` |
| `rdpmc` | 1 | `0x14045efd9` |

### Top-10 fault VAs (instruction sites EAC pivots to most)

| fault VA | chains hitting it | representative disasm |
|---|---:|---|
| `0x140097e22` | 198 | `div r8` |
| `0x140272053` | 177 | `xgetbv` |
| `0x1400f8723` | 8 | `int 0x29` |
| `0x1400931a4` | 6 | `int 0x29` |
| `0x1401a900f` | 6 | `int 0x29` |
| `0x14004eb97` | 5 | `int 0x29` |
| `0x1404035fb` | 4 | `int3` |
| `0x14001aeb1` | 4 | `shufps xmm9, xmm5, 0xcc` |
| `0x140043df9` | 3 | `shufps xmm9, xmm5, 0xcc` |
| `0x140222fa1` | 3 | `int 0x29` |

## bdll — 619 cpu_fault chains

### Top-20 distinct fault instructions

| disasm | occurrences | fault VA(s) |
|---|---:|---|
| `div r11` | 295 | `0x18000fc0a` |
| `div r8` | 238 | `0x18014a1f0` |
| `int 0x29` | 28 | `0x1800a259f`, `0x180393fc6`, `0x18039b8d0`, `0x1803a8951`, `0x1803b7770`<br>_(…+11)_ |
| `cvtsi2ss xmm0, rax` | 27 | `0x180390015`, `0x18039e6f2`, `0x18039f81b`, `0x1803b2c46`, `0x1803b4b0a`<br>_(…+14)_ |
| `cvttss2si rax, xmm0` | 13 | `0x1803a835e`, `0x1803a8a2f`, `0x1803ad205`, `0x1803bf62b`, `0x1803c62f8`<br>_(…+8)_ |
| `ucomiss xmm0, xmm1` | 5 | `0x1803b51f1`, `0x1803c2a19`, `0x1803f3f3b`, `0x180408da2`, `0x18040971c` |
| `iretd` | 4 | `0x18` |
| `cvtsi2ss xmm0, eax` | 2 | `0x180402e77` |
| `loopne 0x52` | 2 | `0x50` |
| `ucomisd xmm0, xmm1` | 2 | `0x18006a6de`, `0x1803d28a7` |
| `cvtss2sd xmm0, xmm0` | 1 | `0x1803da932` |
| `vmcall` | 1 | `0x116` |
| `cvtsi2sd xmm0, eax` | 1 | `0x1803dc253` |

### Top-10 fault VAs (instruction sites EAC pivots to most)

| fault VA | chains hitting it | representative disasm |
|---|---:|---|
| `0x18000fc0a` | 295 | `div r11` |
| `0x18014a1f0` | 238 | `div r8` |
| `0x1803cf515` | 5 | `cvtsi2ss xmm0, rax` |
| `0x18` | 4 | `iretd` |
| `0x1803fa1a8` | 3 | `cvtsi2ss xmm0, rax` |
| `0x1803d5243` | 2 | `int 0x29` |
| `0x1803d6f02` | 2 | `int 0x29` |
| `0x180402e77` | 2 | `cvtsi2ss xmm0, eax` |
| `0x180400314` | 2 | `int 0x29` |
| `0x1803b7770` | 2 | `int 0x29` |

## adll — 100 cpu_fault chains

### Top-20 distinct fault instructions

| disasm | occurrences | fault VA(s) |
|---|---:|---|
| `div r8` | 85 | `0x18005c69d` |
| `div r11` | 14 | `0x180006220` |
| `xgetbv` | 1 | `0x1800c89ed` |

### Top-10 fault VAs (instruction sites EAC pivots to most)

| fault VA | chains hitting it | representative disasm |
|---|---:|---|
| `0x18005c69d` | 85 | `div r8` |
| `0x180006220` | 14 | `div r11` |
| `0x1800c89ed` | 1 | `xgetbv` |

