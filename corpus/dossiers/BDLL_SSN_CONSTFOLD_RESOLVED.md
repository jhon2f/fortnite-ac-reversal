# bdll (EasyAntiCheat_EOS.dll) — SSN Constant-Folding Symbolic Execution

Generated: 2026-11-24 22:53:23

Each `0F 05` syscall site is driven through a tiny abstract interpreter (capstone-based, 0x100-byte backward window) that tracks concrete integer values, `[rsp+off]` stack slots, `[rip+off]` / `[imm]` .rdata reads, and folds `imul / xor / and / or / add / sub / shl / shr / neg / not` whenever both operands are concrete.

## Summary

- Syscall sites enumerated: **237**
- SSN constant-folded to a concrete value: **1**
- Unresolved (depends on live stack / symbolic register): **236**
- Unique Nt* APIs identified: **1**
- Most-used API: **NtAccessCheck** (`1` sites)

## Capability distribution (resolved sites only)

| category | sites |
|---|---:|
| other | 1 |

- memory_manipulation: **0**
- process_introspection: **0**
- file_io: **0**
- synchronization: **0**
- handle_manipulation: **0**
- system_information: **0**

## API usage ranking (resolved)

| rank | api_name | sites |
|---:|---|---:|
| 1 | `NtAccessCheck` | 1 |

## Every syscall site (va | ssn | api_name | folded_expression)

| va | resolved_ssn | api_name | folded_or_symbolic |
|---|---|---|---|
| `0x18001916b` | — | `runtime_computed` | `SYM(imul(rax,SYM(xor(r13,SYM(rsi)))))` |
| `0x1800272f7` | — | `runtime_computed` | `SYM(xor(ebp,SYM(xor(eax,0xcc0c3bcd))))` |
| `0x180027410` | — | `runtime_computed` | `SYM(xor(eax,0xc13e8e7d))` |
| `0x180027578` | — | `runtime_computed` | `SYM(xor(eax,0xc13e8e7d))` |
| `0x180029638` | — | `runtime_computed` | `SYM(movabs(rax, 0x3ffffffffffff))` |
| `0x18003bb0d` | — | `runtime_computed` | `SYM(xor(eax,SYM(imul(ecx,SYM(call(rax))))))` |
| `0x18003bb15` | — | `runtime_computed` | `SYM(xor(eax,0xe1050f5c))` |
| `0x1800438c9` | — | `runtime_computed` | `SYM(xor(eax,0x3687cb5f))` |
| `0x180043979` | — | `runtime_computed` | `SYM(xor(eax,0x3687cb5f))` |
| `0x180043ede` | — | `runtime_computed` | `SYM(xor(eax,0x42ea42c0))` |
| `0x1800441fa` | — | `runtime_computed` | `SYM(xor(eax,0x7dfae2c4))` |
| `0x1800443da` | — | `runtime_computed` | `SYM(xor(eax,0x1aa03be2))` |
| `0x180074cba` | — | `runtime_computed` | `SYM(xor(eax,0x3b3b8163))` |
| `0x18008db82` | — | `runtime_computed` | `SYM(xor(r14d,STACK[rsp+0xec]))` |
| `0x18008dc36` | — | `runtime_computed` | `SYM(xor(r14d,STACK[rsp+0xec]))` |
| `0x18008dd0b` | `0x0` | `NtAccessCheck` | `CONCRETE=0x0` |
| `0x18008dde6` | — | `runtime_computed` | `SYM(xor(eax,0x150c62b5))` |
| `0x18008de9d` | — | `runtime_computed` | `SYM(xor(eax,0x150c62b5))` |
| `0x18008e649` | — | `runtime_computed` | `SYM(xor(ebx,SYM(xor(eax,0xb6c8fba9))))` |
| `0x18008e768` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f219` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f334` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f44f` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f56c` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f6d9` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f7f6` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008f913` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x18008fa31` | — | `runtime_computed` | `SYM(xor(eax,0x2bc54cb8))` |
| `0x1800a9986` | — | `runtime_computed` | `SYM(setb(al))` |
| `0x1800c6bc4` | — | `runtime_computed` | `SYM(imul(rax))` |
| `0x1800cca6f` | — | `runtime_computed` | `SYM(xor(esi,SYM(xor(r15d,0x1543e399))))` |
| `0x1800cd4b4` | — | `runtime_computed` | `SYM(xor(eax,0x7e929cae))` |
| `0x1800f47b2` | — | `runtime_computed` | `SYM(xor(eax,0x56a453e9))` |
| `0x1801099d5` | — | `runtime_computed` | `SYM(imul(rax))` |
| `0x180126bad` | — | `runtime_computed` | `SYM(imul(rax))` |
| `0x180177d15` | — | `runtime_computed` | `SYM(xor(eax,0xc75c9d37))` |
| `0x18019770a` | — | `runtime_computed` | `SYM(xor(eax,0x588159a))` |
| `0x1801979b3` | — | `runtime_computed` | `SYM(xor(eax,0x3daa1c21))` |
| `0x180198c07` | — | `runtime_computed` | `SYM(xor(eax,0x3748a51f))` |
| `0x180198d75` | — | `runtime_computed` | `SYM(xor(eax,0x327f758b))` |
| `0x180199367` | — | `runtime_computed` | `SYM(xor(eax,0xde8229f1))` |
| `0x18019941f` | — | `runtime_computed` | `SYM(and(al,0xe0))` |
| `0x1801999a1` | — | `runtime_computed` | `SYM(xor(eax,0x7774cc47))` |
| `0x180199c61` | — | `runtime_computed` | `SYM(xor(eax,0x6e8e8109))` |
| `0x180199f86` | — | `runtime_computed` | `SYM(xor(eax,0xe134a059))` |
| `0x18019a4e0` | — | `runtime_computed` | `SYM(xor(ebp,0xcffb8f13))` |
| `0x18019a5ab` | — | `runtime_computed` | `SYM(ebp)` |
| `0x18019a653` | — | `runtime_computed` | `SYM(xor(ebx,0xcffb8f13))` |
| `0x18019a9f7` | — | `runtime_computed` | `SYM(xor(eax,0x682fd360))` |
| `0x18019ab61` | — | `runtime_computed` | `SYM(xor(r12d,0x682fd360))` |
| `0x18019ac0e` | — | `runtime_computed` | `SYM(xor(r12d,0x682fd360))` |
| `0x18019adde` | — | `runtime_computed` | `SYM(xor(eax,0x5b20b0f2))` |
| `0x18019b031` | — | `runtime_computed` | `SYM(xor(eax,0xb3d413dd))` |
| `0x18019b620` | — | `runtime_computed` | `SYM(xor(eax,0x58495e0d))` |
| `0x18019b959` | — | `runtime_computed` | `SYM(xor(eax,0x6a6d7b3a))` |
| `0x18019bca8` | — | `runtime_computed` | `SYM(xor(eax,0x84c25c65))` |
| `0x18019bedb` | — | `runtime_computed` | `SYM(xor(eax,0x9f800761))` |
| `0x18019c106` | — | `runtime_computed` | `SYM(xor(eax,0xbe075d23))` |
| `0x18019c1af` | — | `runtime_computed` | `SYM(xor(eax,0xbe075d23))` |
| `0x18019c4fd` | — | `runtime_computed` | `SYM(xor(eax,0xc9a57dd3))` |
| `0x18019c6cc` | — | `runtime_computed` | `SYM(xor(eax,0xa132c109))` |
| `0x18019ccaa` | — | `runtime_computed` | `SYM(xor(eax,0x61268ff))` |
| `0x18019d01d` | — | `runtime_computed` | `SYM(xor(eax,0x2b330549))` |
| `0x18019d2bd` | — | `runtime_computed` | `SYM(xor(eax,0xc043be60))` |
| `0x18019d441` | — | `runtime_computed` | `SYM(xor(r12d,0x9a3b4985))` |
| `0x18019d5e3` | — | `runtime_computed` | `SYM(xor(eax,0x9a3b4985))` |
| `0x18019d81d` | — | `runtime_computed` | `SYM(xor(eax,0x9bc715ac))` |
| `0x18019d98d` | — | `runtime_computed` | `SYM(xor(eax,0x8aed6b61))` |
| `0x18019db10` | — | `runtime_computed` | `SYM(xor(eax,0xc5e04))` |
| `0x18019e488` | — | `runtime_computed` | `SYM(xor(esi,0x6755654b))` |
| `0x18019e568` | — | `runtime_computed` | `SYM(and(al,0xe0))` |
| `0x18019ed4f` | — | `runtime_computed` | `SYM(xor(eax,0x64e0b39e))` |
| `0x18019f321` | — | `runtime_computed` | `SYM(xor(eax,0xa2d9af34))` |
| `0x1801a1fad` | — | `runtime_computed` | `SYM(xor(eax,0xb680305a))` |
| `0x1801a216c` | — | `runtime_computed` | `SYM(xor(eax,0xafe5aa26))` |
| `0x1801a24c1` | — | `runtime_computed` | `SYM(xor(eax,0xc737d5c4))` |
| `0x1801a27f5` | — | `runtime_computed` | `SYM(xor(eax,0xc4b0e45))` |
| `0x1801a2c3f` | — | `runtime_computed` | `SYM(xor(r13d,0x7e84dedc))` |
| `0x1801a2e36` | — | `runtime_computed` | `SYM(xor(eax,0x7e84dedc))` |
| `0x1801a31b3` | — | `runtime_computed` | `SYM(xor(eax,0x11eec6fd))` |
| `0x1801a34db` | — | `runtime_computed` | `SYM(xor(eax,0x42378fcc))` |
| `0x1801a362f` | — | `runtime_computed` | `SYM(xor(eax,0x1cc32ddd))` |
| `0x1801ab3fe` | — | `runtime_computed` | `SYM(xor(eax,0xa10c3c0e))` |
| `0x1801ab8e3` | — | `runtime_computed` | `SYM(xor(eax,0x7a055fc8))` |
| `0x1801ab98c` | — | `runtime_computed` | `SYM(xor(eax,0x7a055fc8))` |
| `0x1801aba20` | — | `runtime_computed` | `SYM(xor(eax,0x807ac53a))` |
| `0x1801abb5a` | — | `runtime_computed` | `SYM(xor(eax,0x6044608a))` |
| `0x1801ac06d` | — | `runtime_computed` | `SYM(xor(eax,0x182466b3))` |
| `0x1801bb42b` | — | `runtime_computed` | `SYM(xor(ebp,SYM(xor(esi,0x970e46ee))))` |
| `0x1801bce06` | — | `runtime_computed` | `SYM(xor(eax,0x7c759977))` |
| `0x1801cf3df` | — | `runtime_computed` | `SYM(xor(eax,0x15118ead))` |
| `0x1801dbf3d` | — | `runtime_computed` | `SYM(xor(eax,0x4f5584b9))` |
| `0x1801f63bd` | — | `runtime_computed` | `SYM(xor(ebp,STACK[rsp+0x84]))` |
| `0x1801f7187` | — | `runtime_computed` | `SYM(xor(eax,0xb53a2679))` |
| `0x1801fe15d` | — | `runtime_computed` | `SYM(imul(rax,SYM(movabs(rdx, 0x16fad10839590f9f))))` |
| `0x180212b90` | — | `runtime_computed` | `SYM(xor(eax,0x16a35115))` |
| `0x180212d2a` | — | `runtime_computed` | `SYM(xor(eax,0x16a35115))` |
| `0x180212ec4` | — | `runtime_computed` | `SYM(xor(eax,0x16a35115))` |
| `0x180213036` | — | `runtime_computed` | `SYM(xor(eax,0x16a35115))` |
| `0x1802131a8` | — | `runtime_computed` | `SYM(xor(eax,0x16a35115))` |
| `0x18021338d` | — | `runtime_computed` | `SYM(xor(eax,0x28a28dc4))` |
| `0x180217932` | — | `runtime_computed` | `SYM(xor(eax,0x4f9b4e38))` |
| `0x180217aca` | — | `runtime_computed` | `SYM(xor(eax,0x4f9b4e38))` |
| `0x18022091c` | — | `runtime_computed` | `SYM(xor(edi,STACK[rsp+0x58]))` |
| `0x180223651` | — | `runtime_computed` | `SYM(xor(eax,0x7e271d65))` |
| `0x180240ff0` | — | `runtime_computed` | `SYM(rax, [rdx + r13])` |
| `0x180390dcd` | — | `runtime_computed` | `SYM(movabs(rax, 0x485575e4866ebebf))` |
| `0x180391758` | — | `runtime_computed` | `SYM(movabs(rax, 0xf585f9b014e49fb6))` |
| `0x180391d87` | — | `runtime_computed` | `SYM(movabs(rax, 0xaa6bb55899dd332b))` |
| `0x180394794` | — | `runtime_computed` | `SYM(movabs(rax, 0x4bd2e776cf101e4b))` |
| `0x180394e67` | — | `runtime_computed` | `SYM(movabs(rax, 0x343f8e0c30aa4234))` |
| `0x180395583` | — | `runtime_computed` | `SYM(movabs(rax, 0xb2a54ad228bb60cc))` |
| `0x180396368` | — | `runtime_computed` | `SYM(movabs(rax, 0xaa1dab9ee5833df2))` |
| `0x18039703c` | — | `runtime_computed` | `SYM(movabs(rax, 0x3de39308c6050134))` |
| `0x180398377` | — | `runtime_computed` | `SYM(movabs(rax, 0x50f86eaf28c8e24))` |
| `0x18039c0e1` | — | `runtime_computed` | `SYM(movabs(rax, 0x535986de7feb27ce))` |
| `0x18039c5c8` | — | `runtime_computed` | `SYM(rax, qword ptr gs:[rax])` |
| `0x18039cd07` | — | `runtime_computed` | `SYM(movabs(rax, 0x9005643dc313270))` |
| `0x18039d278` | — | `runtime_computed` | `SYM(movabs(rax, 0x366131bfcb4ebcd2))` |
| `0x18039db45` | — | `runtime_computed` | `SYM(movabs(rax, 0x3286976a309b562d))` |
| `0x18039ffbd` | — | `runtime_computed` | `SYM(movabs(rax, 0x35eb19ed3780f51e))` |
| `0x1803a1578` | — | `runtime_computed` | `SYM(movabs(rax, 0xb7b4fb7d7dd46f65))` |
| `0x1803a2f54` | — | `runtime_computed` | `SYM(movabs(rax, 0x35d939e7c2f3c41c))` |
| `0x1803a4a11` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x198])` |
| `0x1803a5bed` | — | `runtime_computed` | `SYM(movabs(rax, 0xabd36dbf09d58a02))` |
| `0x1803a7584` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x198])` |
| `0x1803a9589` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x170])` |
| `0x1803aa089` | — | `runtime_computed` | `SYM(call(rax))` |
| `0x1803ab17a` | — | `runtime_computed` | `SYM(movabs(rax, 0x78aff8269648d07c))` |
| `0x1803ac720` | — | `runtime_computed` | `SYM(movabs(rax, 0xe69d1013b106461b))` |
| `0x1803ae5c9` | — | `runtime_computed` | `SYM(movabs(rax, 0x453dca22b38a04b8))` |
| `0x1803aeca6` | — | `runtime_computed` | `SYM(movabs(rax, 0x310b719eb99dfdbf))` |
| `0x1803b0542` | — | `runtime_computed` | `SYM(movabs(rax, 0xf9f9db965ac56734))` |
| `0x1803b07a0` | — | `runtime_computed` | `SYM(movabs(rax, 0xcc08e18970fe1382))` |
| `0x1803b5f68` | — | `runtime_computed` | `SYM(movabs(rax, 0xeb8a98fc7554caed))` |
| `0x1803b6ff9` | — | `runtime_computed` | `SYM(movabs(rax, 0x5ccd1a80b477df9c))` |
| `0x1803b7bb1` | — | `runtime_computed` | `SYM(rax, qword ptr gs:[rax])` |
| `0x1803b8a87` | — | `runtime_computed` | `SYM(movabs(rax, 0x6914eb5761859f62))` |
| `0x1803b96bd` | — | `runtime_computed` | `SYM(movabs(rax, 0x495119afc2245fcd))` |
| `0x1803b9a15` | — | `runtime_computed` | `SYM(movabs(rax, 0xe87d176ba95b687e))` |
| `0x1803b9d77` | — | `runtime_computed` | `SYM(movabs(rax, 0xe6aadeaa8ec06463))` |
| `0x1803ba07f` | — | `runtime_computed` | `SYM(movabs(rax, 0x9d0fbb1aca8af229))` |
| `0x1803bbd9e` | — | `runtime_computed` | `SYM(movabs(rax, 0xafe9da38836e0062))` |
| `0x1803bdcbe` | — | `runtime_computed` | `SYM(movabs(rax, 0xf17b91af484f87c9))` |
| `0x1803be9cd` | — | `runtime_computed` | `SYM(movabs(rax, 0xab5965999e28f418))` |
| `0x1803bea88` | — | `runtime_computed` | `SYM(and(al,0xb8))` |
| `0x1803bed54` | — | `runtime_computed` | `SYM(al, byte ptr [rax])` |
| `0x1803c0b55` | — | `runtime_computed` | `SYM(movabs(rax, 0xb1828b742496fa6))` |
| `0x1803c0d87` | — | `runtime_computed` | `SYM(movabs(rax, 0x57b00950f01b8009))` |
| `0x1803c11ef` | — | `runtime_computed` | `SYM(movabs(rax, 0xfb318ad02eb0046f))` |
| `0x1803c2d55` | — | `runtime_computed` | `SYM(movabs(rax, 0xd8704c09acdf8e3f))` |
| `0x1803c7d15` | — | `runtime_computed` | `SYM(movabs(rax, 0xa91a7a246b19f8c3))` |
| `0x1803c7ff6` | — | `runtime_computed` | `SYM(movabs(rax, 0xa2ae240681b286d3))` |
| `0x1803cdd20` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x170])` |
| `0x1803cdf72` | — | `runtime_computed` | `SYM(rax, qword ptr [rax])` |
| `0x1803cfbd1` | — | `runtime_computed` | `SYM(movabs(rax, 0x193e48284a641044))` |
| `0x1803d0b0a` | — | `runtime_computed` | `SYM(movabs(rax, 0xbe338255d741d025))` |
| `0x1803d1c03` | — | `runtime_computed` | `SYM(movabs(rax, 0x41df667fbfc29230))` |
| `0x1803d2c64` | — | `runtime_computed` | `SYM(movabs(rax, 0xe0da7ba336421681))` |
| `0x1803d547a` | — | `runtime_computed` | `SYM(movabs(rax, 0x468b9e19d8a1ccfa))` |
| `0x1803d6092` | — | `runtime_computed` | `SYM(movabs(rax, 0xbd164685e35796ef))` |
| `0x1803d952c` | — | `runtime_computed` | `SYM(movabs(rax, 0xebe35aba213bf8ea))` |
| `0x1803dacbb` | — | `runtime_computed` | `SYM(call(rax))` |
| `0x1803e3742` | — | `runtime_computed` | `SYM(movabs(rax, 0xe764f93cf7d400b6))` |
| `0x1803e46ea` | — | `runtime_computed` | `SYM(movabs(rax, 0x9317b7a892361166))` |
| `0x1803e7a2e` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x80])` |
| `0x1803e8083` | — | `runtime_computed` | `SYM(movabs(rax, 0xa85dc07aec281e4e))` |
| `0x1803e849b` | — | `runtime_computed` | `SYM(movabs(rax, 0x95a7c7672017ae6d))` |
| `0x1803ec06b` | — | `runtime_computed` | `SYM(rax, qword ptr [rax])` |
| `0x1803ecead` | — | `runtime_computed` | `SYM(movabs(rax, 0x5c0c210b634604ad))` |
| `0x1803ef726` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x170])` |
| `0x1803f097d` | — | `runtime_computed` | `SYM(movabs(rax, 0x6e6cb5d693a34074))` |
| `0x1803f179a` | — | `runtime_computed` | `SYM(movabs(rax, 0xd8fc44efebf2c612))` |
| `0x1803f48a2` | — | `runtime_computed` | `SYM(movabs(rax, 0x2c4543dc50e3177c))` |
| `0x1803f4f26` | — | `runtime_computed` | `SYM(movabs(rax, 0x1fc7dcd65cef3fbd))` |
| `0x1803f4f52` | — | `runtime_computed` | `SYM(movabs(rax, 0x1fc7dcd65cef3fbd))` |
| `0x1803f64f4` | — | `runtime_computed` | `SYM(movabs(rax, 0xb82a6db53109c907))` |
| `0x1803f7a57` | — | `runtime_computed` | `SYM(movabs(rax, 0x9afd6b67642ad5f3))` |
| `0x1803f979d` | — | `runtime_computed` | `SYM(movabs(rax, 0xb64d901c8c0bfe80))` |
| `0x1803fb340` | — | `runtime_computed` | `SYM(movabs(rax, 0x91bfbc9265c1aa62))` |
| `0x18040006a` | — | `runtime_computed` | `SYM(movabs(rax, 0x8e5063fb26e19439))` |
| `0x180400466` | — | `runtime_computed` | `SYM(movabs(rax, 0x3255794708d9d205))` |
| `0x180400535` | — | `runtime_computed` | `SYM(and(al,0xc0))` |
| `0x180404021` | — | `runtime_computed` | `SYM(movabs(rax, 0x577694103c723328))` |
| `0x180404e1a` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x78])` |
| `0x180405035` | — | `runtime_computed` | `SYM(movabs(rax, 0x8ad564f3eb6866ee))` |
| `0x180408260` | — | `runtime_computed` | `SYM(movabs(rax, 0xf81d798a8d15a023))` |
| `0x180409462` | — | `runtime_computed` | `SYM(movabs(rax, 0xb8250b8ca3a8792c))` |
| `0x18040a61c` | — | `runtime_computed` | `SYM(movabs(rax, 0x41e20312be7ec8c7))` |
| `0x18040b5ca` | — | `runtime_computed` | `SYM(movabs(rax, 0x921fc127063ddc94))` |
| `0x18040b91d` | — | `runtime_computed` | `SYM(movabs(rax, 0x1b60cefe3f585bc3))` |
| `0x18043eb9a` | — | `runtime_computed` | `SYM(r11)` |
| `0x18045b8cd` | — | `runtime_computed` | `SYM(xor(rax))` |
| `0x1804ae5b2` | — | `runtime_computed` | `SYM(movabs(rax, 0x8d75c6d898eaab4b))` |
| `0x1804c56aa` | — | `runtime_computed` | `SYM(uninitialised)` |
| `0x1804d9e6b` | — | `runtime_computed` | `SYM(add(rax,SYM(imul(rdi,SYM(rbx, qword ptr [rbp - 0x98])))))` |
| `0x1804de11c` | — | `runtime_computed` | `SYM(imul(rax,SYM(movabs(r12, 0xe64e4eecb1aac549))))` |
| `0x18057d665` | — | `runtime_computed` | `SYM(add(rax,SYM(add(r9))))` |
| `0x1805b0658` | — | `runtime_computed` | `SYM(r10)` |
| `0x1805f55cc` | — | `runtime_computed` | `SYM(and(eax,0xc590823))` |
| `0x180667bf3` | — | `runtime_computed` | `SYM(movabs(rax, 0x9d3b22b54ca548af))` |
| `0x180677856` | — | `runtime_computed` | `SYM(imul(rax,SYM(movabs(rsi, 0xa6688ed88ed2b24f))))` |
| `0x1806a2418` | — | `runtime_computed` | `SYM(eax, [r15 + rcx])` |
| `0x18070c2f2` | — | `runtime_computed` | `SYM(xor(eax,0xf))` |
| `0x180829566` | — | `runtime_computed` | `SYM(xor(rax,SYM(imul(rsi,SYM(and(eax,0x6d8ed699))))))` |
| `0x180897159` | — | `runtime_computed` | `SYM(eax, [r15 + rcx])` |
| `0x1808e2b30` | — | `runtime_computed` | `SYM(imul(rax))` |
| `0x180a3de09` | — | `runtime_computed` | `SYM(rbx)` |
| `0x180ae1c9f` | — | `runtime_computed` | `SYM(uninitialised)` |
| `0x180b120ea` | — | `runtime_computed` | `SYM(xor(eax,0x8b56d37))` |
| `0x180ce3ba1` | — | `runtime_computed` | `SYM(or(rax))` |
| `0x180cf53bd` | — | `runtime_computed` | `SYM(imul(rax,SYM(rax, qword ptr [rbp - 0x28])))` |
| `0x180dd073e` | — | `runtime_computed` | `SYM(al, byte ptr [r13 + rax])` |
| `0x180e3356d` | — | `runtime_computed` | `SYM(sub(rax,SYM(r14, qword ptr [rbp - 0x70])))` |
| `0x18110eeb6` | — | `runtime_computed` | `SYM(add(rax,SYM(imul(rsi,SYM(and(dil,SYM(r12)))))))` |
| `0x181143ae7` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x78])` |
| `0x18115c080` | — | `runtime_computed` | `SYM(r12)` |
| `0x1811cb4c3` | — | `runtime_computed` | `SYM(xor(eax,0xf19456f))` |
| `0x1811fe654` | — | `runtime_computed` | `SYM(movabs(rax, 0x93b11b671bb3a6cb))` |
| `0x1812697e9` | — | `runtime_computed` | `SYM(uninitialised)` |
| `0x1812e2835` | — | `runtime_computed` | `SYM(movabs(rax, 0x50f99bbc5284e96))` |
| `0x1812e5af4` | — | `runtime_computed` | `SYM(imul(rax,SYM(rcx, qword ptr [rbp - 0xf0])))` |
| `0x1813064c1` | — | `runtime_computed` | `SYM(eax, [rdi + rcx])` |
| `0x1813261af` | — | `runtime_computed` | `SYM(movabs(rax, 0xd5dd34dfaf0aa5c))` |
| `0x1813a4369` | — | `runtime_computed` | `SYM(rax, qword ptr [r12 + 0x138])` |
| `0x1813b6c6e` | — | `runtime_computed` | `SYM(add(rax,SYM(imul(rcx,SYM(and(bl,SYM(rax, qword ptr [rbp - 0x20])))))))` |
| `0x1813d8f49` | — | `runtime_computed` | `SYM(movabs(rax, 0xdc5d5919253033d0))` |
| `0x181433079` | — | `runtime_computed` | `SYM(add(rax,SYM(rax, qword ptr [rbp - 0x60])))` |
| `0x181466063` | — | `runtime_computed` | `SYM(imul(rax,SYM(movabs(r9, 0x148c59ccd2da576b))))` |
| `0x1814b9974` | — | `runtime_computed` | `SYM(imul(rax))` |
| `0x181511d01` | — | `runtime_computed` | `SYM(add(rax,SYM(imul(rdi))))` |
| `0x18160d68a` | — | `runtime_computed` | `SYM(eax, [rdi + rcx])` |
| `0x1816757c7` | — | `runtime_computed` | `SYM(xor(al,0x1))` |
| `0x18169b6b8` | — | `runtime_computed` | `SYM(rax, qword ptr [rbp - 0x30])` |
| `0x1816acc2e` | — | `runtime_computed` | `SYM(eax, [rdi + rcx])` |
| `0x18177843f` | — | `runtime_computed` | `SYM(xor(rax,SYM(r9, qword ptr [rbp - 0x98])))` |
| `0x18177f05f` | — | `runtime_computed` | `SYM(imul(rax,SYM(movabs(rcx, 0xd3bdc8d3580bd2db))))` |

## Unresolved sites grouped by XOR-constant signature

Sites sharing the same tuple of XOR constants in their chain share the same runtime SSN; recovering the real SSN for one would resolve all peers.

| signature (xor consts) | site_count | sample_vas |
|---|---:|---|
| _(no xor-imm in chain)_ | 129 | `0x18001916b`, `0x180029638`, `0x18008db82`, +126 more |
| 0x794f783, 0x16a35115 | 5 | `0x180212b90`, `0x180212d2a`, `0x180212ec4`, +2 more |
| 0xfa2598, 0x2bc54cb8, 0x74ee48ae | 4 | `0x18008e768`, `0x18008f56c`, `0x18008f7f6`, +1 more |
| 0x1 | 3 | `0x180240ff0`, `0x18040b5ca`, `0x1816757c7` |
| 0x3687cb5f, 0x49c08da6 | 2 | `0x1800438c9`, `0x180043979` |
| 0x150c62b5, 0x432d5944 | 2 | `0x18008dde6`, `0x18008de9d` |
| 0xfa2598, 0x2bc54cb8 | 2 | `0x18008f219`, `0x18008f6d9` |
| 0x682fd360, 0x8cccdce6, 0xb06fff28 | 2 | `0x18019ab61`, `0x18019ac0e` |
| 0x48be8221, 0x4f9b4e38 | 2 | `0x180217932`, `0x180217aca` |
| 0x66e9d20b, 0xcc0c3bcd | 1 | `0x1800272f7` |
| 0x9a54a8bd, 0xc13e8e7d, 0xc183ecff | 1 | `0x180027410` |
| 0xbc59c081, 0xc13e8e7d, 0xc183ecff | 1 | `0x180027578` |
| 0x53224cc1 | 1 | `0x18003bb0d` |
| 0x53224cc1, 0xe1050f5c | 1 | `0x18003bb15` |
| 0x42ea42c0, 0x891753f7, 0xa504b313 | 1 | `0x180043ede` |
| 0x4e48459f, 0x73c3b79f, 0x7dfae2c4 | 1 | `0x1800441fa` |
| 0x1aa03be2, 0xfb87fe21 | 1 | `0x1800443da` |
| 0x3b3b8163 | 1 | `0x180074cba` |
| 0x730c11e5, 0xb6c8fba9 | 1 | `0x18008e649` |
| 0xfa2598, 0x2bc54cb8, 0x9acd2ddd | 1 | `0x18008f334` |
| 0xfa2598, 0xd11a168, 0x2bc54cb8 | 1 | `0x18008f44f` |
| 0xfa2598, 0x2bc54cb8, 0x5db8f000 | 1 | `0x18008fa31` |
| 0x62c759d, 0x1543e399, 0x8d425107, 0xbbb0319f | 1 | `0x1800cca6f` |
| 0x3aa408cb, 0x7e929cae, 0xc4208ddf | 1 | `0x1800cd4b4` |
| 0x56a453e9, 0x723eb66c | 1 | `0x1800f47b2` |
| 0x49bfb6d5 | 1 | `0x180126bad` |
| 0x50961737, 0xc75c9d37 | 1 | `0x180177d15` |
| 0x588159a, 0xd2714141 | 1 | `0x18019770a` |
| 0x3daa1c21, 0x691e17ab | 1 | `0x1801979b3` |
| 0x3748a51f, 0xce378d63, 0xfc2163c5 | 1 | `0x180198c07` |
| 0x327f758b, 0x4d9d60e8 | 1 | `0x180198d75` |
| 0xa7786651, 0xde8229f1 | 1 | `0x180199367` |
| 0x73f33535 | 1 | `0x18019941f` |
| 0x7774cc47, 0xa693de84, 0xb32a8a81 | 1 | `0x1801999a1` |
| 0x2a1d07ec, 0x53a63343, 0x6e8e8109 | 1 | `0x180199c61` |
| 0x1e318572, 0xc3a6c1a5, 0xe134a059, 0xe9e378b9 | 1 | `0x180199f86` |
| 0x1eadc4ea, 0x817dbb53, 0xcffb8f13 | 1 | `0x18019a4e0` |
| 0x1eadc4ea | 1 | `0x18019a5ab` |
| 0x1e318572, 0x7c16db68, 0xcffb8f13 | 1 | `0x18019a653` |
| 0x682fd360, 0x8cccdce6, 0xd23d49d5 | 1 | `0x18019a9f7` |
| 0x5b20b0f2, 0xf8fd2a11 | 1 | `0x18019adde` |
| 0xe67562d, 0x5f2dd2d8, 0xb3d413dd | 1 | `0x18019b031` |
| 0x58495e0d, 0x76ab2ee8, 0x859bc6df | 1 | `0x18019b620` |
| 0x432baf39, 0x5fc1114e, 0x6a6d7b3a | 1 | `0x18019b959` |
| 0x65054b5c, 0x84c25c65, 0xe99bf72f | 1 | `0x18019bca8` |
| 0x2ad47027, 0x65054b5c, 0x9f800761 | 1 | `0x18019bedb` |
| 0x449b7a93, 0xbe075d23 | 1 | `0x18019c106` |
| 0xbe075d23 | 1 | `0x18019c1af` |
| 0xee05535, 0x6db5c3a4, 0xc9a57dd3 | 1 | `0x18019c4fd` |
| 0x3b7851ef, 0xa132c109, 0xd17cf974 | 1 | `0x18019c6cc` |
| 0x31f8f8e, 0x61268ff | 1 | `0x18019ccaa` |
| 0x2b330549, 0x2b73a48f | 1 | `0x18019d01d` |
| 0x9a50ddeb, 0xc043be60 | 1 | `0x18019d2bd` |
| 0x9a3b4985, 0xdba80b36 | 1 | `0x18019d441` |
| 0x9a3b4985 | 1 | `0x18019d5e3` |
| 0x3fc2d501, 0x9bc715ac | 1 | `0x18019d81d` |
| 0x1f8a5931, 0x5438289f, 0x8aed6b61, 0xbdba7b73 | 1 | `0x18019d98d` |
| 0xc5e04, 0x187e130d, 0x5b58b1d7 | 1 | `0x18019db10` |
| 0x10cbfa79, 0x6755654b, 0xf9f87a41 | 1 | `0x18019e488` |
| 0x64e0b39e, 0xc819b75d | 1 | `0x18019ed4f` |
| 0x4e64ccd5, 0xa2d9af34 | 1 | `0x18019f321` |
| 0xb5d64339, 0xb680305a | 1 | `0x1801a1fad` |
| 0x3b973e65, 0x6811f592, 0xafe5aa26 | 1 | `0x1801a216c` |
| 0x75be2da9, 0x8353cd6f, 0xc737d5c4 | 1 | `0x1801a24c1` |
| 0xc4b0e45, 0xd1248b53, 0xdffe9460 | 1 | `0x1801a27f5` |
| 0x7e84dedc, 0xd6513ac3 | 1 | `0x1801a2c3f` |
| 0x7e84dedc | 1 | `0x1801a2e36` |
| 0x11eec6fd, 0x17c61c9d | 1 | `0x1801a31b3` |
| 0x42378fcc, 0x780609b7 | 1 | `0x1801a34db` |
| 0x1cc32ddd, 0x9189da1a | 1 | `0x1801a362f` |
| 0xd6, 0x9d92c41c, 0xa10c3c0e, 0xb6c17b04, 0xca314802 | 1 | `0x1801ab3fe` |
| 0x7a055fc8, 0x9fab3136 | 1 | `0x1801ab8e3` |
| 0x7a055fc8, 0x807ac53a, 0x9fab3136 | 1 | `0x1801ab98c` |
| 0x9088e8b, 0x377238f9, 0x41cbea46, 0x807ac53a, 0xc4af0f49 | 1 | `0x1801aba20` |
| 0x6044608a, 0xb47865fd | 1 | `0x1801abb5a` |
| 0x182466b3, 0xb13496c1 | 1 | `0x1801ac06d` |
| 0x3, 0x970e46ee, 0xe0dbb8cf | 1 | `0x1801bb42b` |
| 0x7c759977, 0x80f77c71 | 1 | `0x1801bce06` |
| 0x15118ead, 0x273cfb19 | 1 | `0x1801cf3df` |
| 0x4f5584b9, 0x568682b7 | 1 | `0x1801dbf3d` |
| 0x2b7e075, 0xb53a2679, 0xed9b7c03 | 1 | `0x1801f7187` |
| 0x28a28dc4, 0x345ef96f, 0x8fb43db0 | 1 | `0x18021338d` |
| 0x6504cb0f, 0x7e271d65 | 1 | `0x180223651` |
| 0x68 | 1 | `0x1803b8a87` |
| 0x4736e901, 0x479ae901, 0x47e5e901, 0x4830e901, 0xe4894c01 | 1 | `0x18040b91d` |
| 0x56, 0x88 | 1 | `0x18043eb9a` |
| 0x1860d9d5 | 1 | `0x1805b0658` |
| 0x863a20ac | 1 | `0x1806a2418` |
| 0xf | 1 | `0x18070c2f2` |
| 0xe62af28b | 1 | `0x180897159` |
| 0x8b56d37 | 1 | `0x180b120ea` |
| 0xf19456f | 1 | `0x1811cb4c3` |
| 0x3b | 1 | `0x1813261af` |
| 0x30e0beeb, 0x460f3c27, 0x58be7aa7, 0xfffff601 | 1 | `0x18160d68a` |

## Notes

- Fold rules are safe-conservative: whenever a destination register becomes concrete we overwrite its slot; whenever either operand of a binary op is non-concrete we mark the destination symbolic.
- `[rsp+off]` slot values are only trusted when the same block earlier stored a concrete value into them.  VMP typically spills the SSN parts across stack slots whose values originate from prior `mov [rsp+off], imm32` instructions that fall OUTSIDE the 0x100-byte window — those sites remain symbolic here and are grouped by XOR-constant signature.
- SSN → Nt* name table is the canonical j00ru/winsyscall Win10 22H2 / Win11 23H2 numbering, covering `0x00 .. 0x1F0`.
