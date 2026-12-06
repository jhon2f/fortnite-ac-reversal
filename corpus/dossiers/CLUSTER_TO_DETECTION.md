# EAC Semantic Clusters → Detection Category Mapping

Generated: 2026-11-23 13:16:11

Each of the semantic clusters gets a detection-category tag based on which hardware primitives its representative chain's disasm contains.  Tags are composable (one chain can touch multiple categories).

## Cluster-category index

| cluster sig | size | binary | halt | insns | mnemonics in body | detection category tag(s) |
|---|---:|---|---|---:|---|---|
| `aa8ed82f81dd606a` | 427 | driver | `step_limit` | 4000 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `984622c1a03e9f4b` | 340 | driver | `wall_timeout_60s` | 4186 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `9007ca770726b929` | 244 | driver | `top_level_ret` | 1745 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `b5527f55bedd3f82` | 197 | driver | `step_limit` | 10000 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `080dd472ce147d54` | 190 | bdll | `step_limit` | 10000 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `6e916f09595a7360` | 178 | adll | `` | 0 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `1d38c3b2544f248e` | 125 | adll | `step_limit` | 10000 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `68b68d788cee783b` | 87 | driver | `wall_timeout_60s` | 7422 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `ff1675f52f97eeb8` | 85 | driver | `top_level_ret` | 6005 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `605fac52bdb8f5ae` | 78 | bdll | `wall_timeout_60s` | 3322 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `0c011ee2a111750f` | 70 | bdll | `top_level_ret` | 2559 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `fcacd973392b111c` | 65 | bdll | `wall_timeout_60s` | 8281 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `41ee3b28d8f3cbac` | 52 | adll | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` | 1046 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `d4732a74a586eecc` | 51 | bdll | `top_level_ret` | 5504 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `57a917687693f75f` | 25 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 2718 | cpuid | CPU_FINGERPRINT (CPUID) |
| `0d29548dda8b0a7d` | 25 | bdll | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` | 913 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `2b42f78a2e80b8d4` | 25 | adll | `top_level_ret` | 1597 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `481b5198692912d8` | 23 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 1623 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `054e83d84d212275` | 23 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 1769 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `23db8f44198225ce` | 10 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 1090 | cpuid | CPU_FINGERPRINT (CPUID) |
| `cf2048ae4a617146` | 10 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 6890 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `7c896e0c6b37d67b` | 10 | adll | `cpu_fault=1 (disasm='div r11' va=0x180006220)` | 1653 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `dd572fd6453180e3` | 9 | driver | `top_level_ret` | 1447 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `dbf8df4cd10f5dd1` | 8 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 1275 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `1e8fbe4e9ac65197` | 8 | driver | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` | 6432 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `cae23879ea988d72` | 8 | adll | `top_level_ret` | 8981 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `d49763969b62aa13` | 6 | driver | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` | 7539 | cpuid | CPU_FINGERPRINT (CPUID) |
| `015c640c0b3c6e83` | 5 | adll | `top_level_ret` | 1255 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `df354d3964fadc23` | 3 | bdll | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` | 1423 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `8b7b95aaa57f78fa` | 3 | adll | `wall_timeout_60s` | 9713 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `e915ddd7cc6de6c1` | 2 | driver | `cpu_fault=3 (disasm='shufps xmm9, xmm5, 0xcc' va=0x140043df9)` | 4005 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `15479e05ecb3ba9c` | 2 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x1402272f6)` | 9406 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `34b661d6ccd4f589` | 2 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x1400931a4)` | 6123 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `8e62ad3698639502` | 2 | bdll | `top_level_ret` | 1234 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `2aadfc6e3ea9b33f` | 2 | adll | `wall_timeout_60s` | 4018 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `50504bbc27340aea` | 1 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` | 1767 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `ce1cb5297a2a1b74` | 1 | driver | `cpu_fault=3 (disasm='vmread qword ptr [rdx], rcx' va=0x14025bff6)` | 726 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `cd5d40a88c9bc04f` | 1 | driver | `cpu_fault=3 (disasm='sidt [rax]' va=0x14040600f)` | 1177 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `2a83bfdc77314379` | 1 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x14004eb97)` | 3051 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `652c5014633b717c` | 1 | driver | `step_limit` | 10000 | cpuid, rdtsc | CPU_FINGERPRINT (CPUID), TIMING_PROBE (RDTSC) |
| `06de10b38e8d0d6a` | 1 | driver | `cpu_fault=3 (disasm='rdmsr' va=0x1400809a1)` | 1395 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `5fb8b455effdac88` | 1 | driver | `cpu_fault=3 (disasm='int 0x29' va=0x140447aa1)` | 9775 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `5e012fc822890715` | 1 | driver | `cpu_fault=3 (disasm='wrmsr' va=0x1403ae173)` | 3025 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `5f88be3c45bbfe65` | 1 | driver | `cpu_fault=3 (disasm='rdmsr' va=0x1403af7da)` | 3061 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `cd8702d1e6ee0496` | 1 | driver | `cpu_fault=2 (disasm='int3' va=0x1404035fb)` | 4005 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `1c0610d6338261b4` | 1 | driver | `cpu_fault=3 (disasm='rdmsr' va=0x14041e362)` | 1013 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `da006b34f5ed190c` | 1 | driver | `cpu_fault=3 (disasm='wrmsr' va=0x1403b28b4)` | 1100 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `70cc4ca89204a1aa` | 1 | driver | `cpu_fault=3 (disasm='sidt [rax]' va=0x140480ef5)` | 2702 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `a83413a440a4403b` | 1 | driver | `cpu_fault=3 (disasm='shufps xmm9, xmm5, 0xcc' va=0x14001aeb1)` | 2887 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `1d6ea8b11be221b9` | 1 | driver | `cpu_fault=3 (disasm='wrmsr' va=0x1403ba756)` | 3237 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `c7bb7fe44a919197` | 1 | bdll | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803fa1a8)` | 2270 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `a5eecb7de0166297` | 1 | bdll | `cpu_fault=3 (disasm='int 0x29' va=0x1803d5243)` | 2304 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `d9001dc5dbaaf7dc` | 1 | bdll | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803dc7c1)` | 738 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `ba549cb6f05dd2ed` | 1 | bdll | `processing_exception=TypeError: x8664Cpu::disassembly(): Failed to disassemble the given code.` | 6477 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `95b3023d8830ec86` | 1 | bdll | `cpu_fault=3 (disasm='iretd' va=0x18)` | 5841 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `607f536b5d52797b` | 1 | bdll | `cpu_fault=3 (disasm='int 0x29' va=0x1803d6f02)` | 2197 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `2e5e28126f3f6ecb` | 1 | bdll | `` | 0 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `4a8b9d39ddff8277` | 1 | bdll | `cpu_fault=3 (disasm='cvtsi2ss xmm0, eax' va=0x180402e77)` | 3228 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `a3ab180de5717e01` | 1 | bdll | `cpu_fault=3 (disasm='int 0x29' va=0x180400314)` | 1966 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `3a9d14b2b184f55c` | 1 | bdll | `cpu_fault=3 (disasm='int 0x29' va=0x1803b7770)` | 3644 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `736ff458e8589f8c` | 1 | bdll | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x18039e6f2)` | 1021 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `01def31295ae06e4` | 1 | bdll | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803de8db)` | 709 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `097585ef5e63a4fc` | 1 | bdll | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803f081d)` | 1141 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `b65bb1e699911fa6` | 1 | bdll | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x1803b51f1)` | 1176 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `b360e3b2b35af85b` | 1 | bdll | `processing_exception=TypeError: x8664Cpu::disassembly(): Failed to disassemble the given code.` | 2610 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `7fa9e3a31661bba3` | 1 | bdll | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x1803c2a19)` | 1737 | (none) | ARITHMETIC_ONLY (VMP hash primitive, no HW access) |
| `ad2a1bda73268330` | 1 | adll | `cpu_fault=3 (disasm='xgetbv' va=0x1800c89ed)` | 5673 | cpuid | CPU_FINGERPRINT (CPUID) |

## Totals by detection category

| category | # clusters | # member chains |
|---|---:|---:|
| ARITHMETIC_ONLY (VMP hash primitive, no HW access) | 62 | 2,389 |
| CPU_FINGERPRINT (CPUID) | 5 | 43 |
| TIMING_PROBE (RDTSC) | 1 | 1 |

(Some chains are counted in multiple categories; sum of member chains = 2,433.)
