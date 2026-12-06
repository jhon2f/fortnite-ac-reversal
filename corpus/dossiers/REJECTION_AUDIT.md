# EAC Rejection Audit — byte-level reclassification of all REJECTED findings

Generated: 2026-11-23 12:48:22

Audited 587 total (VA, binary) findings harvested from the detection map and per-category dossiers.  Every finding is reclassified by opening the host PE at the VA and decoding the surrounding window.

## Classification totals

| kind | count |
|---|---:|
| DATA_SECTION | 56 |
| DOSSIER_ERROR | 4 |
| NO_PRIMITIVE_CLAIM | 458 |
| OUTSIDE_ANY_PE | 2 |
| PADDING_OR_ZEROS | 1 |
| PRIMITIVE_ABSENT | 29 |
| PRIMITIVE_AT_VA_SHOULD_VERIFY | 7 |
| PRIMITIVE_DEEPER | 6 |
| UNDECODABLE | 24 |
| **total** | **587** |

## DATA_SECTION (56)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x180304954` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031de78` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1802f68d0` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031cb30` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1402e4c80` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1402e4c90` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304524` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304542` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304562` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x18030458e` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803045a6` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x18030460c` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304622` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304652` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304666` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x18030479c` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803047b6` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803047ce` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803048bc` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x18030463c` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803045f6` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1803045ba` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180304966` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1802f1f10` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031cfcc` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031cfee` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031d014` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031d034` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031de9c` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1403802c0` | driver† | `..rsrc` | VA in non-exec section `..rsrc` | `` |
| `0x1402fcdf0` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180309f85` | bdll | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x18030a013` | bdll | `..data` | VA in non-exec section `..data` | `` |
| `0x1402d95d7` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1402d9632` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x1402d9640` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181d2b308` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181d2b320` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a781d8` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78418` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78660` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14035ee92` | driver† | `..data` | VA in non-exec section `..data` | `` |
| `0x1402e4ca0` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181d2b470` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14031d40a` | driver† | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x14035d9ae` | driver† | `..data` | VA in non-exec section `..data` | `` |
| `0x181a78008` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78010` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78018` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78020` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181a78040` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181c92fc0` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181c94510` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181d2adc0` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x181d2b240` | eossdk | `..rdata` | VA in non-exec section `..rdata` | `` |
| `0x180292c00` | adll† | `..data` | VA in non-exec section `..data` | `` |

## DOSSIER_ERROR (4)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x1400ca0c5` | driver† | `..text` | primitive in present at VA+1 (0x1400ca0c6) | `0x1400ca0c6: in` |
| `0x140043c59` | driver† | `..text` | primitive in present at VA+8 (0x140043c66) | `0x140043c66: in` |
| `0x18001d460` | bdll | `..text` | primitive in present at VA+8 (0x18001d46f) | `0x18001d46f: in` |
| `0x140043660` | driver† | `..text` | primitive in present at VA-2 (0x14004365e) | `0x14004365e: in` |

## NO_PRIMITIVE_CLAIM (458)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x181726aa0` | eossdk | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x181726aa0: call qword ptr [rip + 0x351732]` |
| `0x140214c95` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140214c95: mov edx, 0x572cf669` |
| `0x180096383` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180096383: shr ecx, 0x20` |
| `0x180095c6c` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095c6c: mov eax, r9d` |
| `0x1400d0f50` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400d0f50: and al, 0` |
| `0x1400d0f6f` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400d0f6f: clc ` |
| `0x1400d0f7f` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400d0f7f: int 0x48` |
| `0x1400cfbd8` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cfbd8: jnp 0x1400cfc0b` |
| `0x18001d49a` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18001d49a: clc ` |
| `0x18001d4c3` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18001d4c3: mov edx, esi` |
| `0x180094dfe` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094dfe: mov qword ptr [rbp - 0xe8], rdx` |
| `0x180095e7a` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095e7a: imul rax, rcx` |
| `0x1800cd583` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800cd583: lea r15, [rip + 0x2373ca]` |
| `0x140060240` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140060240: add byte ptr [rax + 0xf], cl` |
| `0x1800fec98` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fec98: mov ah, 0x3f` |
| `0x1400ad4e1` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400ad4e1: movabs rax, 0xfffff78000000320` |
| `0x1400cc95c` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cc95c: movabs rcx, 0xfffff78000000320` |
| `0x140145ec8` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140145ec8: movabs r8, 0xfffff78000000320` |
| `0x1401c0ad5` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1401c0ad5: movabs rax, 0xfffff78000000320` |
| `0x1400542cc` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400542cc: movabs rcx, 0xfffff78000000260` |
| `0x1401d1a48` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1401d1a48: movabs rcx, 0xfffff78000000260` |
| `0x1418d420d` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1418d420d: movabs r13, 0xfffff78000000260` |
| `0x14234ddd5` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14234ddd5: movabs rdi, 0xfffff78000000260` |
| `0x180090be0` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180090be0: xor ecx, eax` |
| `0x180090cbd` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180090cbd: mov ebp, 0x2ac8a95a` |
| `0x180090f0a` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180090f0a: ret 0xfa81` |
| `0x14027c400` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14027c400: jmp qword ptr [rip + 0xa1a72]` |
| `0x14006787c` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14006787c: jmp 0x129d9c1bd` |
| `0x140067f68` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140067f68: and al, 0x30` |
| `0x1400684c6` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400684c6: xor r10, r9` |
| `0x1400ea9b9` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400ea9b9: mov r10, qword ptr [rip + 0x22ab48]` |
| `0x1400ebd81` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400ebd81: xchg esp, eax` |
| `0x140225088` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140225088: mov ecx, dword ptr [rax + rcx]` |
| `0x180027410` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180027410: syscall ` |
| `0x1400877c5` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400877c5: push rbp` |
| `0x1400576e6` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400576e6: xor eax, dword ptr [rax]` |
| `0x1400cc729` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cc729: imul ecx, r14d, 0xffff881e` |
| `0x140042be0` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140042be0: adc qword ptr [rsi + 0x3c23031c], rsi` |
| `0x140045577` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140045577: add byte ptr [rax - 0x48], cl` |
| `0x14046ae48` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046ae48: rol byte ptr [rcx], 0` |
| `0x14046acc0` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046acc0: movsb byte ptr [rdi], byte ptr [rsi]` |
| `0x14041722a` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14041722a: add byte ptr [rcx - 0x77], cl` |
| `0x1400455cc` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400455cc: sti ` |
| `0x140045760` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140045760: cmp eax, 0xf5094d00` |
| `0x140416343` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140416343: xor byte ptr [rcx], al` |
| `0x14046ac80` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046ac80: add byte ptr [rax], al` |
| `0x140043c0e` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140043c0e: fldenv [rsi + 0xf]` |
| `0x14046b070` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b070: jmp rbp` |
| `0x140043c02` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140043c02: pshufd xmm0, xmm1, 0x44` |
| `0x1800fe4a7` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe4a7: neg ecx` |
| `0x180095df8` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095df8: or al, 0x2f` |
| `0x1800fe580` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe580: call r8` |
| `0x1800fe5d8` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe5d8: pop r13` |
| `0x180095512` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095512: mov r9, rdi` |
| `0x1800fe61c` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe61c: mov r9, r14` |
| `0x180095db7` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095db7: mov eax, dword ptr [rip + 0x26293b]` |
| `0x1800fe729` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe729: add eax, 0x562db951` |
| `0x180095aaa` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095aaa: mov ecx, esp` |
| `0x1800fe732` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe732: xor r8, rax` |
| `0x1800fe772` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe772: mov esi, dword ptr [rsp + 0x78]` |
| `0x18009545a` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18009545a: ror byte ptr [rax - 0x41], 0xff` |
| `0x1800fe825` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe825: imul r9, r8` |
| `0x18009560b` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18009560b: add byte ptr [rax], al` |
| `0x1800fe83d` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe83d: mov ebx, dword ptr [rsi + 0x10]` |
| `0x180095b2c` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095b2c: and al, 0x58` |
| `0x1800fea25` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fea25: xor edx, eax` |
| `0x180095bae` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095bae: pop r15` |
| `0x1800fea92` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fea92: push rdi` |
| `0x180094ec8` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094ec8: lea eax, [rsi + r8]` |
| `0x1800febe3` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800febe3: xor dword ptr [rbx], edx` |
| `0x180095565` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095565: mov edx, dword ptr [rbp - 0x18]` |
| `0x1800febed` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800febed: imul eax, eax` |
| `0x180093597` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180093597: and al, 0xc` |
| `0x1800fec87` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fec87: lodsb al, byte ptr [rsi]` |
| `0x180095a69` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095a69: ret ` |
| `0x180095aeb` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095aeb: mov r8, r13` |
| `0x1800fef0b` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fef0b: pop r12` |
| `0x1800fef4c` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fef4c: rcl byte ptr [r12 + rcx*2 + 0x4dc2af0f]` |
| `0x180094b39` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094b39: ror dword ptr [rax - 0x3f], 0xe9` |
| `0x1800fef52` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fef52: ret 0x894d` |
| `0x180095a28` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095a28: ror dword ptr [rax - 0x48], 0xf9` |
| `0x1800fef6e` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fef6e: shl r15, 0x32` |
| `0x1800956b1` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800956b1: add rax, r13` |
| `0x1800fef7e` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fef7e: cmc ` |
| `0x180094f1b` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094f1b: outsb dx, byte ptr [rsi]` |
| `0x1800fefc3` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fefc3: mov eax, esi` |
| `0x1800953fe` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800953fe: test byte ptr [rbp - 0x77], -9` |
| `0x1800fefd2` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fefd2: je 0x1800ff01f` |
| `0x180094e63` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094e63: xlatb ` |
| `0x1800fefe8` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fefe8: in eax, dx` |
| `0x180095d76` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095d76: xor byte ptr [rbp + 0xf], cl` |
| `0x1800feff2` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800feff2: imul rcx, rdi` |
| `0x18009565e` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18009565e: or rcx, rsi` |
| `0x1800ff2e1` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff2e1: and al, 0x40` |
| `0x1800ff332` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff332: adc eax, 0x1fa851` |
| `0x1800ff346` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff346: dec dword ptr [rcx - 9]` |
| `0x180095bef` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095bef: mov r9, qword ptr [r9]` |
| `0x1800ff5a6` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff5a6: sahf ` |
| `0x1800954b6` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800954b6: xchg edx, eax` |
| `0x1800ff5b6` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff5b6: sub esi, dword ptr [rax + 0x5c]` |
| `0x180095e39` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095e39: mov r10, qword ptr [rip + 0x2628c0]` |
| `0x1800fe5fd` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe5fd: ret ` |
| `0x180093159` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180093159: mov edx, 0x278` |
| `0x1800fe781` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe781: or r8, qword ptr [rsp + 0x70]` |
| `0x180095c43` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180095c43: push rdi` |
| `0x1800fe7a7` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe7a7: out dx, eax` |
| `0x1800fe7dc` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe7dc: adc bh, cl` |
| `0x180094705` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094705: shr rcx, 0x3c` |
| `0x1800fe800` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe800: sub dword ptr [rsi - 0x78f4aad], ecx` |
| `0x1800fe99c` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fe99c: mov edx, dword ptr [rsi + 0x10]` |
| `0x18009370d` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x18009370d: mov dword ptr [rsp + 0x28], ebx` |
| `0x1800fecd7` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fecd7: shr dword ptr [rax + 0x49], 0xf` |
| `0x1800fedf1` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fedf1: cmp al, 0x6e` |
| `0x180093bc7` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180093bc7: pop r15` |
| `0x1800fee1e` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fee1e: enter -0x46b8, -0x1d` |
| `0x180094058` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180094058: js 0x1800940a6` |
| `0x1800feb16` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800feb16: test eax, eax` |
| `0x1800fec3a` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800fec3a: imul eax, ebp, 0xc960748` |
| `0x1800f7b80` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800f7b80: mov rax, qword ptr [rsp + 0x2b0]` |
| `0x14042e4c8` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14042e4c8: mov eax, 0x2e5d99c0` |
| `0x14046ace8` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046ace8: lodsb al, byte ptr [rsi]` |
| `0x14046b040` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b040: push rax` |
| `0x140216400` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140216400: je 0x140216458` |
| `0x140448b38` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140448b38: and al, 8` |
| `0x140448bb8` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140448bb8: mov ebp, dword ptr [rsp + 0x1a8]` |
| `0x1800ffdf6` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffdf6: add byte ptr [rax], al` |
| `0x1800ffda4` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffda4: and al, 8` |
| `0x1800ffe0e` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffe0e: imul rbp, r13` |
| `0x1800ff914` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ff914: leave ` |
| `0x1800ffdbe` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffdbe: imul ecx, ebp` |
| `0x1800ffe36` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffe36: xor esi, esi` |
| `0x1800ffb88` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffb88: test eax, eax` |
| `0x1800ffbbc` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffbbc: imul r15, rdx` |
| `0x1800ffbec` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffbec: xlatb ` |
| `0x1800ffc00` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffc00: test r15, r15` |
| `0x1800ffb72` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffb72: out dx, eax` |
| `0x1801003ac` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1801003ac: adc rbx, r14` |
| `0x1800ffba6` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffba6: mov esi, 0x48000000` |
| `0x1800ffbd4` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffbd4: mov eax, dword ptr [rax]` |
| `0x1800ffc16` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800ffc16: sub al, 0xdd` |
| `0x180100444` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x180100444: jmp 0x18010048f` |
| `0x1800160c4` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800160c4: lea rcx, [rip + 0x2ee59b]` |
| `0x1800c8981` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800c8981: mov ebp, esp` |
| `0x1800c8991` | bdll | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1800c8991: add byte ptr [rax - 0x77], cl` |
| `0x1400c5ff2` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c5ff2: mov edi, 0x418d037f` |
| `0x1400c6086` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c6086: scasd eax, dword ptr [rdi]` |
| `0x1400c6096` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c6096: mov ecx, r8d` |
| `0x1400c60d2` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c60d2: out 0x45, eax` |
| `0x1400c6112` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c6112: and al, 0x58` |
| `0x14011f5b0` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14011f5b0: mov edx, dword ptr [rbx]` |
| `0x14011f5d2` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14011f5d2: mov rcx, qword ptr [rsp + 0x578]` |
| `0x14011f654` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14011f654: and al, 0x20` |
| `0x14011f679` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14011f679: add byte ptr [rcx + 0x3612acf9], al` |
| `0x140387724` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140387724: sidt [rcx]` |
| `0x181726adf` | eossdk | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x181726adf: call qword ptr [rip + 0x3516f3]` |
| `0x181a58737` | eossdk | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x181a58737: call qword ptr [rip + 0x1fa9b]` |
| `0x14046b9c0` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b9c0: and rsp, 0xfffffffffffffff0` |
| `0x14046b9d0` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b9d0: call 0x14038d18e` |
| `0x14046b9b0` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b9b0: push rsp` |
| `0x14046ad18` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046ad18: mov ebx, 1` |
| `0x14046ae30` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046ae30: and esi, edx` |
| `0x14046af08` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046af08: call 0x14038d063` |
| `0x14046b248` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b248: add dword ptr [rax], eax` |
| `0x14046b250` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b250: add dword ptr [rax], eax` |
| `0x140215047` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140215047: inc dword ptr [rcx + 0xf]` |
| `0x140215427` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140215427: call rdi` |
| `0x1402150b2` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1402150b2: mov qword ptr [r12], rcx` |
| `0x1402150e5` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1402150e5: and al, 0x48` |
| `0x140215445` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140215445: mov rcx, qword ptr [rsp + 0x50]` |
| `0x140214ca3` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140214ca3: xchg esp, eax` |
| `0x1401a346b` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1401a346b: mov rsi, r11` |
| `0x14001abdf` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14001abdf: pop r12` |
| `0x140193cbd` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140193cbd: add byte ptr [rbp + 0x33], cl` |
| `0x14038d063` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14038d063: mov qword ptr [rsp + 0x10], rcx` |
| `0x14046e812` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046e812: lea rsp, [rsp - 0x1c0]` |
| `0x140001000` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140001000: cmp rcx, 0xb` |
| `0x1400c79c0` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c79c0: adc eax, 0x24d7cb` |
| `0x1400c74a3` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c74a3: add byte ptr [rax], al` |
| `0x1400cb391` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cb391: fimul dword ptr [rdi - 0x80]` |
| `0x1400cb637` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cb637: mov al, 0x48` |
| `0x1400cc32f` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cc32f: add byte ptr [rax], al` |
| `0x1400cd26c` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cd26c: sahf ` |
| `0x1400cd4fa` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cd4fa: mov cl, 0x49` |
| `0x1400cd89e` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cd89e: shl dword ptr [rcx + 0xe], 0xff` |
| `0x1400ce12d` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400ce12d: xor eax, dword ptr [rsp + 0x140]` |
| `0x1400ce405` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400ce405: xor dword ptr [rbp - 0x1e658721], ecx` |
| `0x1400c8d3a` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400c8d3a: mov rcx, rsi` |
| `0x1400cb0c6` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cb0c6: movabs rax, 0x7b28f5a7052a18bc` |
| `0x1402482a0` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1402482a0: sub rsp, 0x218` |
| `0x1400cc33a` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cc33a: mov rax, qword ptr [r12 + 0x168]` |
| `0x1400cca5b` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cca5b: movabs rax, 0xfffff78000000014` |
| `0x1400f794b` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400f794b: movabs rax, 0xfffff78000000014` |
| `0x14133126f` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14133126f: movabs rdx, 0xfffff78000000014` |
| `0x1415a9d1a` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1415a9d1a: movabs r13, 0xfffff78000000014` |
| `0x141ee86f8` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x141ee86f8: movabs rax, 0xfffff78000000014` |
| `0x141f85742` | driver | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x141f85742: movabs r15, 0xfffff78000000014` |
| `0x140416f43` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140416f43: mov qword ptr [r12 + 0x1a0], rax` |
| `0x140045557` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x140045557: mov qword ptr [r12], rcx` |
| `0x14046b048` | driver† | `.` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x14046b048: add byte ptr [rax], al` |
| `0x1400cfb50` | driver† | `..text` | dossier context carries no mnemonic hint; verifier just didn't find a primitive to check | `0x1400cfb50: mov rax, qword ptr [r12 + 0xb8]` |

_(…+258 more; truncated)_

## OUTSIDE_ANY_PE (2)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x180000000` | bdll | `.?` | VA 0x180000000 outside any section even after fallback | `` |
| `0x140000000` | launcher-or-driver | `.?` | VA not in any loaded PE | `` |

## PADDING_OR_ZEROS (1)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x14027c464` | driver† | `..text` | 8+ bytes of 0xCC at VA | `` |

## PRIMITIVE_ABSENT (29)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x1401a3461` | driver† | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1401a3461: imul r11, r10` |
| `0x1809d17a6` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d17a6: xor edx, eax` |
| `0x14001abcc` | driver† | `..text` | expected ['in', 'rdtsc', 'rdtscp'] not in 48-insn window from VA | `0x14001abcc: jne 0x14001ab53` |
| `0x14038d000` | driver† | `.` | expected ['in'] not in 48-insn window from VA | `0x14038d000: jmp 0x14000ad87` |
| `0x180094000` | bdll | `..text` | expected ['in'] not in 48-insn window from VA | `0x180094000: xchg dl, al` |
| `0x180096400` | bdll | `..text` | expected ['in'] not in 48-insn window from VA | `0x180096400: mov ecx, 0xee53b703` |
| `0x140157415` | driver† | `..text` | expected ['in'] not in 48-insn window from VA | `0x140157415: movabs r8, 0xfffff78000000014` |
| `0x140171b6a` | driver† | `..text` | expected ['in'] not in 48-insn window from VA | `0x140171b6a: movabs rax, 0xfffff78000000014` |
| `0x1800ff393` | bdll | `..text` | expected ['in'] not in 48-insn window from VA | `0x1800ff393: add byte ptr [r8 - 0x75], r9b` |
| `0x180057014` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x180057014: mov qword ptr [rbp - 0x20], rcx` |
| `0x1800c88b8` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1800c88b8: cmp eax, 0xf9d82df5` |
| `0x1800c88da` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1800c88da: add byte ptr [rax], al` |
| `0x1800deb09` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1800deb09: xor r11, rdi` |
| `0x1800deb60` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1800deb60: popfq ` |
| `0x1800dec55` | bdll | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1800dec55: mov cs, esi` |
| `0x1400c5bdf` | driver† | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1400c5bdf: mov qword ptr [r12], r9` |
| `0x1400c5fd4` | driver† | `..text` | expected ['cpuid'] not in 48-insn window from VA | `0x1400c5fd4: scasd eax, dword ptr [rdi]` |
| `0x1809d1896` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d1896: cmp edi, ecx` |
| `0x1809d17c6` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d17c6: fisttp word ptr [rax - 0x48]` |
| `0x1809d1801` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d1801: push sp` |
| `0x1809d181b` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d181b: mov r15, rdx` |
| `0x1809d1835` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d1835: imul r15, rsi` |
| `0x1809d1881` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x1809d1881: imul r15, rdx` |
| `0x180664149` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x180664149: xor r15, r13` |
| `0x180664eb6` | bdll | `.` | expected ['cpuid'] not in 48-insn window from VA | `0x180664eb6: and cl, sil` |
| `0x140045572` | driver† | `..text` | expected ['in'] not in 48-insn window from VA | `0x140045572: mov word ptr [rax + rax*8], fs` |
| `0x180001000` | bdll | `..text` | expected ['in'] not in 48-insn window from VA | `0x180001000: push r14` |
| `0x180390000` | bdll | `.` | expected ['in'] not in 48-insn window from VA | `0x180390000: jmp 0x18001ff59` |
| `0x18178e000` | eossdk | `..text` | expected ['in'] not in 48-insn window from VA | `0x18178e000: sbb cl, byte ptr [rax - 0x75]` |

## PRIMITIVE_AT_VA_SHOULD_VERIFY (7)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x140385232` | driver† | `.` | rdmsr present at exact VA; verifier missed it | `0x140385232: rdmsr ` |
| `0x140389e16` | driver† | `.` | rdmsr present at exact VA; verifier missed it | `0x140389e16: rdmsr ` |
| `0x14038771e` | driver† | `.` | cpuid present at exact VA; verifier missed it | `0x14038771e: cpuid ` |
| `0x14038773e` | driver† | `.` | sgdt present at exact VA; verifier missed it | `0x14038773e: sgdt [rax]` |
| `0x18009fe56` | bdll | `..text` | sidt present at exact VA; verifier missed it | `0x18009fe56: sidt [rax]` |
| `0x1400af105` | driver† | `..text` | sidt present at exact VA; verifier missed it | `0x1400af105: sidt [rax + 1]` |
| `0x1400c8f16` | driver† | `..text` | sidt present at exact VA; verifier missed it | `0x1400c8f16: sidt [rax]` |

## PRIMITIVE_DEEPER (6)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x140272010` | driver† | `..text` | cpuid present at index 4 (VA 0x14027201a), 4 insns past the VA | `0x14027201a: cpuid ` |
| `0x18022b994` | bdll | `..text` | cpuid present at index 2 (VA 0x18022b998), 2 insns past the VA | `0x18022b998: cpuid ` |
| `0x14038773a` | driver† | `.` | sgdt present at index 1 (VA 0x14038773e), 1 insns past the VA | `0x14038773e: sgdt [rax]` |
| `0x18009fe53` | bdll | `..text` | sidt present at index 1 (VA 0x18009fe56), 1 insns past the VA | `0x18009fe56: sidt [rax]` |
| `0x1402720e0` | driver† | `..text` | cpuid present at index 10 (VA 0x140272109), 10 insns past the VA | `0x140272109: cpuid ` |
| `0x18022b980` | bdll | `..text` | cpuid present at index 7 (VA 0x18022b998), 7 insns past the VA | `0x18022b998: cpuid ` |

## UNDECODABLE (24)

| VA | binary | section | note | evidence |
|---|---|---|---|---|
| `0x1809eff5a` | bdll | `.` | capstone decoded 0 insns at VA | `` |
| `0x180092c72` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x18001d471` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1401fa000` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x140058b45` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1400a1120` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180095efc` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1800955b8` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180095b6d` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180095ebb` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1800fef7a` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180094f12` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x18009494a` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180093d78` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x180092fd2` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x14042e4d8` | driver† | `.` | capstone decoded 0 insns at VA | `` |
| `0x140448b18` | driver† | `.` | capstone decoded 0 insns at VA | `` |
| `0x1800ffb5e` | bdll | `..text` | capstone decoded 0 insns at VA | `` |
| `0x14046b9b8` | driver† | `.` | capstone decoded 0 insns at VA | `` |
| `0x14046b4b8` | driver† | `.` | capstone decoded 0 insns at VA | `` |
| `0x14021507c` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1400caec2` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1400cdd2e` | driver† | `..text` | capstone decoded 0 insns at VA | `` |
| `0x1800964aa` | bdll | `..text` | capstone decoded 0 insns at VA | `` |

