# EAC Detection Findings — Byte-Level Verification

Generated: 2026-12-04 20:37:12

For every VA cited in `EAC_COMPLETE_DETECTION_MAP.md` or any `DETECTION_<category>.md` dossier, this report loads the host PE, reads the raw bytes at the VA, and capstone-decodes the window.  Each finding is tagged:

- **VERIFIED**: the surrounding context's mnemonic hint (`cpuid`/`rdmsr`/`sidt`/`sgdt`/`xgetbv`/`rdtsc`/...) is present at the exact VA.
- **CONTEXT_OK**: no mnemonic hint possible (string / import / data ref), but capstone decoded valid x86 at the VA.
- **REJECTED**: capstone fails, the VA falls outside any section, or the expected mnemonic is absent.

## Totals

| verdict | count |
|---|---:|
| CONTEXT_OK | 900 |
| NOT_A_VA | 53 |
| REJECTED | 146 |
| VERIFIED | 76 |
| **total** | **1175** |

## Per-binary breakdown

| binary | VERIFIED | CONTEXT_OK | REJECTED | total |
|---|---:|---:|---:|---:|
| adll† | 1 | 0 | 0 | 1 |
| bdll | 46 | 410 | 52 | 509 |
| driver | 26 | 198 | 33 | 258 |
| eossdk | 3 | 47 | 3 | 53 |
| svc | 0 | 245 | 58 | 304 |
| unknown | 0 | 0 | 0 | 50 |

---

## DETECTION_CATEGORY_TO_EVENT.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x413440` | svc | **CONTEXT_OK** | 0x413440: push ebp<br>0x413441: mov ebp, esp<br>0x413443: push esi | no primitive cue; first insn: 0x413440: push ebp |
| `0x425570` | svc | **CONTEXT_OK** | 0x425570: push ebp<br>0x425571: mov ebp, esp<br>0x425573: push ebx | no primitive cue; first insn: 0x425570: push ebp |
| `0x4267a8` | svc | **CONTEXT_OK** | 0x4267a8: call 0x413440<br>0x4267ad: mov dword ptr [esi + 0xd0], 0<br>0x4267b7: mov dword ptr [esi + 0xd4], 0 | no primitive cue; first insn: 0x4267a8: call 0x413440 |
| `0x42b650` | svc | **CONTEXT_OK** | 0x42b650: push ebp<br>0x42b651: mov ebp, esp<br>0x42b653: push ebx | no primitive cue; first insn: 0x42b650: push ebp |
| `0x42b770` | svc | **CONTEXT_OK** | 0x42b770: call 0x425570<br>0x42b775: mov ecx, 0x4d45e0<br>0x42b77a: call 0x424520 | no primitive cue; first insn: 0x42b770: call 0x425570 |
| `0x4136c8` | svc | **CONTEXT_OK** | 0x4136c8: movups xmm0, xmmword ptr [0x4b0cbc]<br>0x4136cf: movups xmmword ptr [ebp - 0x34], xmm0<br>0x4136d3: mov dword ptr [ebp - 0x14], 0x656c69 | no primitive cue; first insn: 0x4136c8: movups xmm0, xmmword ptr [0x4b0cbc] |
| `0x4136ea` | svc | **CONTEXT_OK** | 0x4136ea: movups xmm0, xmmword ptr [0x4b0a31]<br>0x4136f1: jmp 0x4137d2<br>0x4136f6: movups xmm0, xmmword ptr [0x4b0b99] | no primitive cue; first insn: 0x4136ea: movups xmm0, xmmword ptr [0x4b0a31] |
| `0x413664` | svc | **CONTEXT_OK** | 0x413664: movups xmm0, xmmword ptr [0x4b0a66]<br>0x41366b: movups xmmword ptr [ebp - 0x34], xmm0<br>0x41366f: mov byte ptr [ebp - 0x14], 0 | no primitive cue; first insn: 0x413664: movups xmm0, xmmword ptr [0x4b0a66] |
| `0x413718` | svc | **CONTEXT_OK** | 0x413718: movups xmm0, xmmword ptr [0x4b0c4d]<br>0x41371f: jmp 0x4137d2<br>0x413724: movups xmm0, xmmword ptr [0x4b0bf7] | no primitive cue; first insn: 0x413718: movups xmm0, xmmword ptr [0x4b0c4d] |
| `0x41369a` | svc | **CONTEXT_OK** | 0x41369a: movups xmm0, xmmword ptr [0x4b0c6b]<br>0x4136a1: jmp 0x4137d2<br>0x4136a6: movups xmm0, xmmword ptr [0x4b0c19] | no primitive cue; first insn: 0x41369a: movups xmm0, xmmword ptr [0x4b0c6b] |
| `0x413701` | svc | **CONTEXT_OK** | 0x413701: movups xmm0, xmmword ptr [0x4b0b8a]<br>0x413708: jmp 0x4137d2<br>0x41370d: movups xmm0, xmmword ptr [0x4b0c5b] | no primitive cue; first insn: 0x413701: movups xmm0, xmmword ptr [0x4b0b8a] |
| `0x413683` | svc | **CONTEXT_OK** | 0x413683: movups xmm0, xmmword ptr [0x4b0ba9]<br>0x41368a: jmp 0x4137d2<br>0x41368f: movups xmm0, xmmword ptr [0x4b0c7b] | no primitive cue; first insn: 0x413683: movups xmm0, xmmword ptr [0x4b0ba9] |
| `0x41364d` | svc | **CONTEXT_OK** | 0x41364d: movups xmm0, xmmword ptr [0x4b0a87]<br>0x413654: jmp 0x4137d2<br>0x413659: movups xmm0, xmmword ptr [0x4b0a76] | no primitive cue; first insn: 0x41364d: movups xmm0, xmmword ptr [0x4b0a87] |
| `0x41372f` | svc | **CONTEXT_OK** | 0x41372f: movups xmm0, xmmword ptr [0x4b0be7]<br>0x413736: movups xmmword ptr [ebp - 0x34], xmm0<br>0x41373a: mov dword ptr [ebp - 0x14], 0x64656c | no primitive cue; first insn: 0x41372f: movups xmm0, xmmword ptr [0x4b0be7] |
| `0x4136b1` | svc | **CONTEXT_OK** | 0x4136b1: movups xmm0, xmmword ptr [0x4b0c0b]<br>0x4136b8: jmp 0x4137d2<br>0x4136bd: movups xmm0, xmmword ptr [0x4b0ccc] | no primitive cue; first insn: 0x4136b1: movups xmm0, xmmword ptr [0x4b0c0b] |
| `0x413636` | svc | **CONTEXT_OK** | 0x413636: movups xmm0, xmmword ptr [0x4b0a4d]<br>0x41363d: jmp 0x4137d2<br>0x413642: movups xmm0, xmmword ptr [0x4b0a91] | no primitive cue; first insn: 0x413636: movups xmm0, xmmword ptr [0x4b0a4d] |
| `0x413779` | svc | **CONTEXT_OK** | 0x413779: movups xmm0, xmmword ptr [0x4b0b50]<br>0x413780: movups xmmword ptr [ebp - 0x34], xmm0<br>0x413784: mov dword ptr [ebp - 0x15], 0x6e776f | no primitive cue; first insn: 0x413779: movups xmm0, xmmword ptr [0x4b0b50] |
| `0x413751` | svc | **CONTEXT_OK** | 0x413751: movups xmm0, xmmword ptr [0x4b0ca1]<br>0x413758: jmp 0x4137d2<br>0x41375a: movups xmm0, xmmword ptr [0x4b0af8] | no primitive cue; first insn: 0x413751: movups xmm0, xmmword ptr [0x4b0ca1] |
| `0x413765` | svc | **CONTEXT_OK** | 0x413765: movups xmm0, xmmword ptr [0x4b0ae9]<br>0x41376c: jmp 0x4137d2<br>0x41376e: movups xmm0, xmmword ptr [0x4b0b60] | no primitive cue; first insn: 0x413765: movups xmm0, xmmword ptr [0x4b0ae9] |
| `0x413798` | svc | **CONTEXT_OK** | 0x413798: movups xmm0, xmmword ptr [0x4b0ac6]<br>0x41379f: movups xmmword ptr [ebp - 0x34], xmm0<br>0x4137a3: mov dword ptr [ebp - 0x15], 0x6e6f69 | no primitive cue; first insn: 0x413798: movups xmm0, xmmword ptr [0x4b0ac6] |
| `0x4137b7` | svc | **CONTEXT_OK** | 0x4137b7: movups xmm0, xmmword ptr [0x4b0b32]<br>0x4137be: jmp 0x4137d2<br>0x4137c0: movups xmm0, xmmword ptr [0x4b0d08] | no primitive cue; first insn: 0x4137b7: movups xmm0, xmmword ptr [0x4b0b32] |
| `0x4137cb` | svc | **CONTEXT_OK** | 0x4137cb: movups xmm0, xmmword ptr [0x4b0cfe]<br>0x4137d2: movups xmmword ptr [ebp - 0x34], xmm0<br>0x4137d6: lea eax, [ebp - 0x34] | no primitive cue; first insn: 0x4137cb: movups xmm0, xmmword ptr [0x4b0cfe] |
| `0x400000` | svc | **NOT_A_VA** | _(no decode)_ | 0x400000 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x180000000` | bdll | **NOT_A_VA** | _(no decode)_ | 0x180000000 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x405bac` | svc | **CONTEXT_OK** | 0x405bac: cld  | no primitive cue; first insn: 0x405bac: cld  |
| `0x407911` | svc | **CONTEXT_OK** | 0x407911: mov eax, 1<br>0x407916: xor ecx, ecx<br>0x407918: cpuid  | no primitive cue; first insn: 0x407911: mov eax, 1 |
| `0x407916` | svc | **CONTEXT_OK** | 0x407916: xor ecx, ecx<br>0x407918: cpuid <br>0x40791a: mov dword ptr [ebp - 0x20], eax | no primitive cue; first insn: 0x407916: xor ecx, ecx |
| `0x407918` | svc | **CONTEXT_OK** | 0x407918: cpuid <br>0x40791a: mov dword ptr [ebp - 0x20], eax<br>0x40791d: mov dword ptr [ebp - 0x1c], ebx | no primitive cue; first insn: 0x407918: cpuid  |
| `0x40791a` | svc | **REJECTED** | 0x40791a: mov dword ptr [ebp - 0x20], eax<br>0x40791d: mov dword ptr [ebp - 0x1c], ebx<br>0x407920: mov dword ptr [ebp - 0x18], ecx | primitive ['cpuid'] NOT in first 16 insns |
| `0x407aea` | svc | **CONTEXT_OK** | 0x407aea: push 0x4be13a<br>0x407aef: push 0x80000002<br>0x407af4: call 0x4170c0 | no primitive cue; first insn: 0x407aea: push 0x4be13a |
| `0x40af0c` | svc | **CONTEXT_OK** | 0x40af0c: mov eax, 1<br>0x40af11: xor ecx, ecx<br>0x40af13: cpuid  | no primitive cue; first insn: 0x40af0c: mov eax, 1 |
| `0x40af17` | svc | **CONTEXT_OK** | 0x40af17: xor eax, eax<br>0x40af19: xor ecx, ecx<br>0x40af1b: cpuid  | no primitive cue; first insn: 0x40af17: xor eax, eax |
| `0x40b295` | svc | **CONTEXT_OK** | 0x40b295: fbstp tbyte ptr [ecx + ebx + 0xf]<br>0x40b299: pop ds<br>0x40b29a: test byte ptr [eax], al | no primitive cue; first insn: 0x40b295: fbstp tbyte ptr [ecx + ebx + 0xf] |
| `0x40b2a3` | svc | **CONTEXT_OK** | 0x40b2a3: call 0x40d4b0<br>0x40b2a8: add edi, 0x1c<br>0x40b2ab: cmp edi, ebx | no primitive cue; first insn: 0x40b2a3: call 0x40d4b0 |
| `0x416343` | svc | **CONTEXT_OK** | 0x416343: retf <br>0x416344: je 0x416399<br>0x416346: test bl, 0xc | no primitive cue; first insn: 0x416343: retf  |
| `0x140416f43` | driver | **CONTEXT_OK** | 0x140416f43: mov qword ptr [r12 + 0x1a0], rax<br>0x140416f4b: jmp rbp<br>0x140416f4d: mov rbx, 1 | no primitive cue; first insn: 0x140416f43: mov qword ptr [r12 + 0x1a0], rax |
| `0x41662a` | svc | **CONTEXT_OK** | 0x41662a: rol dword ptr [ebx - 0x1e7cdc3f], 0xe0<br>0x416631: mov dword ptr [ebp - 0x10], ecx<br>0x416634: mov dword ptr [ecx - 4], eax | no primitive cue; first insn: 0x41662a: rol dword ptr [ebx - 0x1e7cdc3f], 0xe0 |
| `0x417474` | svc | **CONTEXT_OK** | 0x417474: xchg ebp, eax<br>0x417475: rol byte ptr [ebp - 0x3e6af025], 0x83<br>0x41747c: inc byte ptr [ebx] | no primitive cue; first insn: 0x417474: xchg ebp, eax |
| `0x417484` | svc | **CONTEXT_OK** | 0x417484: jge 0x417462<br>0x417486: test edi, edi<br>0x417488: setne al | no primitive cue; first insn: 0x417484: jge 0x417462 |
| `0x417494` | svc | **CONTEXT_OK** | 0x417494: or eax, 0x4d44e0<br>0x417499: call dword ptr [0x4cb9d8]<br>0x41749f: push edi | no primitive cue; first insn: 0x417494: or eax, 0x4d44e0 |
| `0x4174a4` | svc | **CONTEXT_OK** | 0x4174a4: add byte ptr [eax], al<br>0x4174a6: add byte ptr [ebp - 0x76ad8b40], al | no primitive cue; first insn: 0x4174a4: add byte ptr [eax], al |
| `0x4174b4` | svc | **CONTEXT_OK** | 0x4174b4: adc eax, 0x4cb9d8<br>0x4174b9: push 0<br>0x4174bb: push 0 | no primitive cue; first insn: 0x4174b4: adc eax, 0x4cb9d8 |
| `0x4174ba` | svc | **CONTEXT_OK** | 0x4174ba: add byte ptr [edx], ch<br>0x4174bd: push 0<br>0x4174bf: push edi | no primitive cue; first insn: 0x4174ba: add byte ptr [edx], ch |
| `0x4174c4` | svc | **CONTEXT_OK** | 0x4174c4: je 0x4174fd<br>0x4174c6: mov edi, eax<br>0x4174c8: mov ecx, dword ptr [0x4d44e8] | no primitive cue; first insn: 0x4174c4: je 0x4174fd |
| `0x4174d4` | svc | **CONTEXT_OK** | 0x4174d4: push 0<br>0x4174d6: push edi<br>0x4174d7: call ecx | no primitive cue; first insn: 0x4174d4: push 0 |
| `0x4175e6` | svc | **CONTEXT_OK** | 0x4175e6: add dword ptr [eax], eax<br>0x4175e8: add byte ptr [eax - 0x1e], ch<br>0x4175eb: mov ebx, 0xff56004b | no primitive cue; first insn: 0x4175e6: add dword ptr [eax], eax |
| `0x4175fe` | svc | **CONTEXT_OK** | 0x4175fe: xor al, 1<br>0x417600: add byte ptr [eax], al<br>0x417602: push 0x4bbc59 | no primitive cue; first insn: 0x4175fe: xor al, 1 |
| `0x417612` | svc | **CONTEXT_OK** | 0x417612: add byte ptr [ebp + 0x1b840fc0], al<br>0x417618: add dword ptr [eax], eax<br>0x41761a: add byte ptr [eax + 0x3a], ch | no primitive cue; first insn: 0x417612: add byte ptr [ebp + 0x1b840fc0], al |
| `0x41a478` | svc | **CONTEXT_OK** | 0x41a478: push ecx<br>0x41a479: clc <br>0x41a47a: mov dword ptr [esi + ecx - 4], edx | no primitive cue; first insn: 0x41a478: push ecx |
| `0x41a489` | svc | **CONTEXT_OK** | 0x41a489: add byte ptr [eax], al<br>0x41a48b: add byte ptr [edx], ch<br>0x41a48e: push eax | no primitive cue; first insn: 0x41a489: add byte ptr [eax], al |
| `0x41a4c7` | svc | **REJECTED** | 0x41a4c7: sub byte ptr [edx + 8], ch<br>0x41a4ca: call 0x44c6f4<br>0x41a4cf: add esp, 4 | primitive ['in'] NOT in first 16 insns |
| `0x41bffc` | svc | **CONTEXT_OK** | 0x41bffc: add al, ch<br>0x41bffe: scasb al, byte ptr es:[edi]<br>0x41bfff: cmp bh, 0xff | no primitive cue; first insn: 0x41bffc: add al, ch |
| `0x41c158` | svc | **CONTEXT_OK** | 0x41c158: or byte ptr [ecx - 0x74fc8d10], 0x45<br>0x41c15f: sub byte ptr [eax - 0x80], 0<br>0x41c163: add byte ptr [eax], al | no primitive cue; first insn: 0x41c158: or byte ptr [ecx - 0x74fc8d10], 0x45 |
| `0x41d320` | svc | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x41d33a` | svc | **CONTEXT_OK** | 0x41d33a: mov eax, dword ptr [ebp - 0x9c]<br>0x41d340: cmp eax, 8<br>0x41d343: jb 0x41d380 | no primitive cue; first insn: 0x41d33a: mov eax, dword ptr [ebp - 0x9c] |
| `0x41d388` | svc | **CONTEXT_OK** | 0x41d388: add byte ptr [eax], al<br>0x41d38a: mov dword ptr [ebp - 0x9c], 7<br>0x41d394: mov word ptr [ebp - 0xb0], 0 | no primitive cue; first insn: 0x41d388: add byte ptr [eax], al |
| `0x41e538` | svc | **CONTEXT_OK** | 0x41e538: int3 <br>0x41e539: int3 <br>0x41e53a: int3  | no primitive cue; first insn: 0x41e538: int3  |
| `0x41f400` | svc | **CONTEXT_OK** | 0x41f400: cmp byte ptr [esi], dl<br>0x41f402: dec ebx<br>0x41f403: add byte ptr [edi], cl | no primitive cue; first insn: 0x41f400: cmp byte ptr [esi], dl |
| `0x41f421` | svc | **CONTEXT_OK** | 0x41f421: movups xmm0, xmmword ptr [0x4b1608]<br>0x41f428: movups xmmword ptr [ebp - 0xa0], xmm0<br>0x41f42f: movsd xmm0, qword ptr [0x4b1688] | no primitive cue; first insn: 0x41f421: movups xmm0, xmmword ptr [0x4b1608] |
| `0x41f458` | svc | **CONTEXT_OK** | 0x41f458: push 0xf003f<br>0x41f45d: push 0<br>0x41f45f: push ecx | no primitive cue; first insn: 0x41f458: push 0xf003f |
| `0x41f465` | svc | **CONTEXT_OK** | 0x41f465: call dword ptr [0x4cc20c]<br>0x41f46b: test eax, eax<br>0x41f46d: jne 0x41f485 | no primitive cue; first insn: 0x41f465: call dword ptr [0x4cc20c] |
| `0x41f47f` | svc | **CONTEXT_OK** | 0x41f47f: call dword ptr [0x4cc1f8]<br>0x41f485: mov byte ptr [ebp - 0xd], 0<br>0x41f489: lea eax, [ebp - 0xd] | no primitive cue; first insn: 0x41f47f: call dword ptr [0x4cc1f8] |
| `0x41f48d` | svc | **CONTEXT_OK** | 0x41f48d: call 0x432b60<br>0x41f492: add esp, 4<br>0x41f495: test eax, eax | no primitive cue; first insn: 0x41f48d: call 0x432b60 |
| `0x41f4b6` | svc | **CONTEXT_OK** | 0x41f4b6: call 0x4331d0<br>0x41f4bb: add esp, 8<br>0x41f4be: test eax, eax | no primitive cue; first insn: 0x41f4b6: call 0x4331d0 |
| `0x41f4c8` | svc | **CONTEXT_OK** | 0x41f4c8: call 0x4332d0<br>0x41f4cd: add esp, 4<br>0x41f4d0: mov edi, eax | no primitive cue; first insn: 0x41f4c8: call 0x4332d0 |
| `0x41f4e8` | svc | **CONTEXT_OK** | 0x41f4e8: call 0x4332f0<br>0x41f4ed: add esp, 0x10<br>0x41f4f0: test eax, eax | no primitive cue; first insn: 0x41f4e8: call 0x4332f0 |
| `0x41f513` | svc | **CONTEXT_OK** | 0x41f513: mov dword ptr [ebp - 0x244], 0x40000009<br>0x41f51d: push 0<br>0x41f51f: push ebx | no primitive cue; first insn: 0x41f513: mov dword ptr [ebp - 0x244], 0x40000009 |
| `0x41f522` | svc | **CONTEXT_OK** | 0x41f522: push 0x40000001<br>0x41f527: push esi<br>0x41f528: call 0x433410 | no primitive cue; first insn: 0x41f522: push 0x40000001 |
| `0x41f527` | svc | **CONTEXT_OK** | 0x41f527: push esi<br>0x41f528: call 0x433410<br>0x41f52d: add esp, 0x18 | no primitive cue; first insn: 0x41f527: push esi |
| `0x41f528` | svc | **CONTEXT_OK** | 0x41f528: call 0x433410<br>0x41f52d: add esp, 0x18<br>0x41f530: push esi | no primitive cue; first insn: 0x41f528: call 0x433410 |
| `0x41f531` | svc | **CONTEXT_OK** | 0x41f531: call 0x433460<br>0x41f536: add esp, 4<br>0x41f539: lea eax, [ebp - 0x14] | no primitive cue; first insn: 0x41f531: call 0x433460 |
| `0x41f602` | svc | **CONTEXT_OK** | 0x41f602: mov dword ptr [esp + 8], 0x4bd3f0<br>0x41f60a: mov dword ptr [esp], 0x1b<br>0x41f611: lea ecx, [ebp - 0x38] | no primitive cue; first insn: 0x41f602: mov dword ptr [esp + 8], 0x4bd3f0 |
| `0x428b8f` | svc | **CONTEXT_OK** | 0x428b8f: movups xmm0, xmmword ptr [0x4b1800]<br>0x428b96: movups xmmword ptr [ebp - 0x94], xmm0<br>0x428b9d: mov dword ptr [ebp - 0xc], 0 | no primitive cue; first insn: 0x428b8f: movups xmm0, xmmword ptr [0x4b1800] |
| `0x428bf1` | svc | **CONTEXT_OK** | 0x428bf1: push 4<br>0x428bf3: push eax<br>0x428bf4: push 4 | no primitive cue; first insn: 0x428bf1: push 4 |
| `0x428bf8` | svc | **CONTEXT_OK** | 0x428bf8: push 0x4bd276<br>0x428bfd: push dword ptr [ebp - 0xc]<br>0x428c00: call edi | no primitive cue; first insn: 0x428bf8: push 0x4bd276 |
| `0x4bd276` | svc | **CONTEXT_OK** | 0x4bd276: push ecx<br>0x4bd277: add byte ptr [ebp], dh<br>0x4bd27a: outsd dx, dword ptr [esi] | no primitive cue; first insn: 0x4bd276: push ecx |
| `0x428c00` | svc | **CONTEXT_OK** | 0x428c00: call edi<br>0x428c02: mov dword ptr [ebp - 0x10], esi<br>0x428c05: lea eax, [ebp - 0x10] | no primitive cue; first insn: 0x428c00: call edi |
| `0x428c0f` | svc | **CONTEXT_OK** | 0x428c0f: push 0x4bdec2<br>0x428c14: push dword ptr [ebp - 0xc]<br>0x428c17: call edi | no primitive cue; first insn: 0x428c0f: push 0x4bdec2 |
| `0x4bdec2` | svc | **CONTEXT_OK** | 0x4bdec2: push ecx<br>0x4bdec3: add byte ptr [ebp], dh<br>0x4bdec6: outsd dx, dword ptr [esi] | no primitive cue; first insn: 0x4bdec2: push ecx |
| `0x428c17` | svc | **CONTEXT_OK** | 0x428c17: call edi<br>0x428c19: push dword ptr [ebp - 0xc]<br>0x428c1c: call dword ptr [0x4cc1f8] | no primitive cue; first insn: 0x428c17: call edi |
| `0x42d8c8` | svc | **CONTEXT_OK** | 0x42d8c8: dec ebp<br>0x42d8c9: fmul qword ptr [ebp + 0x24534]<br>0x42d8cf: add byte ptr [eax], al | no primitive cue; first insn: 0x42d8c8: dec ebp |
| `0x42d8d8` | svc | **CONTEXT_OK** | 0x42d8d8: push ss<br>0x42d8d9: mov edx, dword ptr [ecx - 4]<br>0x42d8dc: add ecx, -4 | no primitive cue; first insn: 0x42d8d8: push ss |
| `0x431c81` | svc | **CONTEXT_OK** | 0x431c81: mov dword ptr [esp + 8], 0x4bdcce<br>0x431c89: jmp 0x431cd8<br>0x431c8b: movzx eax, byte ptr [ebp - 0x1c] | no primitive cue; first insn: 0x431c81: mov dword ptr [esp + 8], 0x4bdcce |
| `0x431cd0` | svc | **CONTEXT_OK** | 0x431cd0: mov dword ptr [esp + 8], 0x4bd220<br>0x431cd8: mov dword ptr [esp], 0x15<br>0x431cdf: mov ecx, esi | no primitive cue; first insn: 0x431cd0: mov dword ptr [esp + 8], 0x4bd220 |
| `0x431d17` | svc | **CONTEXT_OK** | 0x431d17: add eax, 0x4bdcce<br>0x431d1c: jmp 0x431d4c<br>0x431d1e: lea ecx, [eax + 0x15] | no primitive cue; first insn: 0x431d17: add eax, 0x4bdcce |
| `0x431d47` | svc | **CONTEXT_OK** | 0x431d47: add eax, 0x4bd220<br>0x431d4c: movups xmmword ptr [ecx + eax*2], xmm0<br>0x431d50: mov word ptr [ecx + eax*2 + 0x2a], 0 | no primitive cue; first insn: 0x431d47: add eax, 0x4bd220 |
| `0x432031` | svc | **CONTEXT_OK** | 0x432031: call ebx<br>0x432033: mov edi, eax<br>0x432035: push 0x4bbc4b | no primitive cue; first insn: 0x432031: call ebx |
| `0x432009` | svc | **CONTEXT_OK** | 0x432009: call dword ptr [0x4cc020]<br>0x43200f: test eax, eax<br>0x432011: je 0x4322ac | no primitive cue; first insn: 0x432009: call dword ptr [0x4cc020] |
| `0x43200f` | svc | **CONTEXT_OK** | 0x43200f: test eax, eax<br>0x432011: je 0x4322ac<br>0x432017: mov esi, eax | no primitive cue; first insn: 0x43200f: test eax, eax |
| `0x432017` | svc | **CONTEXT_OK** | 0x432017: mov esi, eax<br>0x432019: call dword ptr [0x4cbfd0]<br>0x43201f: mov dword ptr [ebp - 0x9c], eax | no primitive cue; first insn: 0x432017: mov esi, eax |
| `0x432025` | svc | **CONTEXT_OK** | 0x432025: mov ebx, dword ptr [0x4cc028]<br>0x43202b: push 0x4bbd65<br>0x432030: push esi | no primitive cue; first insn: 0x432025: mov ebx, dword ptr [0x4cc028] |
| `0x43202b` | svc | **CONTEXT_OK** | 0x43202b: push 0x4bbd65<br>0x432030: push esi<br>0x432031: call ebx | no primitive cue; first insn: 0x43202b: push 0x4bbd65 |
| `0x432030` | svc | **CONTEXT_OK** | 0x432030: push esi<br>0x432031: call ebx<br>0x432033: mov edi, eax | no primitive cue; first insn: 0x432030: push esi |
| `0x432b60` | svc | **CONTEXT_OK** | 0x432b60: push ebp<br>0x432b61: mov ebp, esp<br>0x432b63: push ebx | no primitive cue; first insn: 0x432b60: push ebp |
| `0x432bc5` | svc | **CONTEXT_OK** | 0x432bc5: movups xmm0, xmmword ptr [0x4b1af2]<br>0x432bcc: movups xmmword ptr [ebp - 0xc4], xmm0<br>0x432bd3: movups xmm0, xmmword ptr [0x4b1b80] | no primitive cue; first insn: 0x432bc5: movups xmm0, xmmword ptr [0x4b1af2] |
| `0x432c07` | svc | **CONTEXT_OK** | 0x432c07: call dword ptr [0x4cc20c]<br>0x432c0d: xor esi, esi<br>0x432c0f: test eax, eax | no primitive cue; first insn: 0x432c07: call dword ptr [0x4cc20c] |
| `0x432c69` | svc | **CONTEXT_OK** | 0x432c69: cmp dword ptr [ebp - 0x24], 0x1eac92f3<br>0x432c70: jne 0x432c8e<br>0x432c72: mov eax, dword ptr [ebp + 8] | no primitive cue; first insn: 0x432c69: cmp dword ptr [ebp - 0x24], 0x1eac92f3 |
| `0x432c70` | svc | **CONTEXT_OK** | 0x432c70: jne 0x432c8e<br>0x432c72: mov eax, dword ptr [ebp + 8]<br>0x432c75: test eax, eax | no primitive cue; first insn: 0x432c70: jne 0x432c8e |
| `0x4331d0` | svc | **CONTEXT_OK** | 0x4331d0: push ebp<br>0x4331d1: push ebx<br>0x4331d2: push edi | no primitive cue; first insn: 0x4331d0: push ebp |
| `0x4332d0` | svc | **CONTEXT_OK** | 0x4332d0: mov eax, dword ptr [esp + 4]<br>0x4332d4: cmp eax, 0xb<br>0x4332d7: mov ecx, 0xa | no primitive cue; first insn: 0x4332d0: mov eax, dword ptr [esp + 4] |
| `0x4332f0` | svc | **CONTEXT_OK** | 0x4332f0: push edi<br>0x4332f1: push esi<br>0x4332f2: mov ecx, dword ptr [esp + 0x14] | no primitive cue; first insn: 0x4332f0: push edi |
| `0x433370` | svc | **CONTEXT_OK** | 0x433370: push ebp<br>0x433371: push ebx<br>0x433372: push edi | no primitive cue; first insn: 0x433370: push ebp |
| `0x433389` | svc | **REJECTED** | 0x433389: push 0x120<br>0x43338e: push esi<br>0x43338f: call 0x433580 | primitive ['in'] NOT in first 16 insns |
| `0x43338e` | svc | **CONTEXT_OK** | 0x43338e: push esi<br>0x43338f: call 0x433580<br>0x433394: add esp, 8 | no primitive cue; first insn: 0x43338e: push esi |
| `0x43338f` | svc | **CONTEXT_OK** | 0x43338f: call 0x433580<br>0x433394: add esp, 8<br>0x433397: test eax, eax | no primitive cue; first insn: 0x43338f: call 0x433580 |
| `0x4333a0` | svc | **REJECTED** | 0x4333a0: cmp byte ptr [ebp - 1], dl<br>0x4333a3: jbe 0x4333ad<br>0x4333a5: push dword ptr [esi + 4] | primitive ['in'] NOT in first 16 insns |
| `0x4333a8` | svc | **REJECTED** | 0x4333a8: push edi<br>0x4333a9: call 0x433950<br>0x4333ae: add esp, 0x10 | primitive ['in'] NOT in first 16 insns |
| `0x4333a9` | svc | **CONTEXT_OK** | 0x4333a9: call 0x433950<br>0x4333ae: add esp, 0x10<br>0x4333b1: test eax, eax | no primitive cue; first insn: 0x4333a9: call 0x433950 |
| `0x4333bc` | svc | **CONTEXT_OK** | 0x4333bc: push ebx<br>0x4333bd: call 0x433950<br>0x4333c2: add esp, 0x10 | no primitive cue; first insn: 0x4333bc: push ebx |
| `0x4333bd` | svc | **CONTEXT_OK** | 0x4333bd: call 0x433950<br>0x4333c2: add esp, 0x10<br>0x4333c5: test eax, eax | no primitive cue; first insn: 0x4333bd: call 0x433950 |
| `0x4333d0` | svc | **CONTEXT_OK** | 0x4333d0: push dword ptr [esp + 0xc]<br>0x4333d4: call 0x433950<br>0x4333d9: add esp, 0x10 | no primitive cue; first insn: 0x4333d0: push dword ptr [esp + 0xc] |
| `0x4333d4` | svc | **CONTEXT_OK** | 0x4333d4: call 0x433950<br>0x4333d9: add esp, 0x10<br>0x4333dc: test eax, eax | no primitive cue; first insn: 0x4333d4: call 0x433950 |
| `0x4333e3` | svc | **CONTEXT_OK** | 0x4333e3: and eax, 0xfffffff4<br>0x4333e6: or eax, 8<br>0x4333e9: mov word ptr [esi + 0x34], ax | no primitive cue; first insn: 0x4333e3: and eax, 0xfffffff4 |
| `0x4333e6` | svc | **CONTEXT_OK** | 0x4333e6: or eax, 8<br>0x4333e9: mov word ptr [esi + 0x34], ax<br>0x4333ed: add esp, 4 | no primitive cue; first insn: 0x4333e6: or eax, 8 |
| `0x4333ef` | svc | **CONTEXT_OK** | 0x4333ef: add al, 0x5e<br>0x4333f1: pop edi<br>0x4333f2: pop ebx | no primitive cue; first insn: 0x4333ef: add al, 0x5e |
| `0x4333f4` | svc | **CONTEXT_OK** | 0x4333f4: jmp 0x433740<br>0x4333f9: mov eax, 0x80005<br>0x4333fe: add esp, 4 | no primitive cue; first insn: 0x4333f4: jmp 0x433740 |
| `0x433410` | svc | **CONTEXT_OK** | 0x433410: push ebx<br>0x433411: push edi<br>0x433412: push esi | no primitive cue; first insn: 0x433410: push ebx |
| `0x43342c` | svc | **CONTEXT_OK** | 0x43342c: call 0x433370<br>0x433431: add esp, 0x10<br>0x433434: test eax, eax | no primitive cue; first insn: 0x43342c: call 0x433370 |
| `0x433460` | svc | **CONTEXT_OK** | 0x433460: ret <br>0x433461: int3 <br>0x433462: int3  | no primitive cue; first insn: 0x433460: ret  |
| `0x433580` | svc | **CONTEXT_OK** | 0x433580: push esi<br>0x433581: mov esi, dword ptr [esp + 8]<br>0x433585: test esi, esi | no primitive cue; first insn: 0x433580: push esi |
| `0x4335b1` | svc | **REJECTED** | 0x4335b1: push 0x8001<br>0x4335b6: call 0x433870<br>0x4335bb: add esp, 0x10 | primitive ['in'] NOT in first 16 insns |
| `0x433740` | svc | **CONTEXT_OK** | 0x433740: push esi<br>0x433741: mov eax, dword ptr [esp + 8]<br>0x433745: mov ecx, dword ptr [eax + 4] | no primitive cue; first insn: 0x433740: push esi |
| `0x433870` | svc | **CONTEXT_OK** | 0x433870: push ebx<br>0x433871: push esi<br>0x433872: mov ecx, dword ptr [esp + 0x18] | no primitive cue; first insn: 0x433870: push ebx |
| `0x4338d0` | svc | **CONTEXT_OK** | 0x4338d0: push ebx<br>0x4338d1: push edi<br>0x4338d2: push esi | no primitive cue; first insn: 0x4338d0: push ebx |
| `0x433950` | svc | **CONTEXT_OK** | 0x433950: push ebx<br>0x433951: push esi<br>0x433952: mov ecx, dword ptr [esp + 0x18] | no primitive cue; first insn: 0x433950: push ebx |
| `0x4339b0` | svc | **CONTEXT_OK** | 0x4339b0: push ebx<br>0x4339b1: push edi<br>0x4339b2: push esi | no primitive cue; first insn: 0x4339b0: push ebx |
| `0x433a30` | svc | **CONTEXT_OK** | 0x433a30: push ebx<br>0x433a31: push edi<br>0x433a32: push esi | no primitive cue; first insn: 0x433a30: push ebx |
| `0x433a90` | svc | **CONTEXT_OK** | 0x433a90: push ebp<br>0x433a91: push ebx<br>0x433a92: push edi | no primitive cue; first insn: 0x433a90: push ebp |
| `0x433ae8` | svc | **CONTEXT_OK** | 0x433ae8: push 0xc8<br>0x433aed: push 0<br>0x433aef: push dword ptr [esi + 0x48] | no primitive cue; first insn: 0x433ae8: push 0xc8 |
| `0x433aed` | svc | **CONTEXT_OK** | 0x433aed: push 0<br>0x433aef: push dword ptr [esi + 0x48]<br>0x433af2: call 0x4afe3e | no primitive cue; first insn: 0x433aed: push 0 |
| `0x433aef` | svc | **CONTEXT_OK** | 0x433aef: push dword ptr [esi + 0x48]<br>0x433af2: call 0x4afe3e<br>0x433af7: mov ecx, eax | no primitive cue; first insn: 0x433aef: push dword ptr [esi + 0x48] |
| `0x433af2` | svc | **CONTEXT_OK** | 0x433af2: call 0x4afe3e<br>0x433af7: mov ecx, eax<br>0x433af9: mov eax, 0xa000a | no primitive cue; first insn: 0x433af2: call 0x4afe3e |
| `0x433b30` | svc | **CONTEXT_OK** | 0x433b30: push esi<br>0x433b31: mov esi, dword ptr [esp + 8]<br>0x433b35: test esi, esi | no primitive cue; first insn: 0x433b30: push esi |
| `0x433b80` | svc | **CONTEXT_OK** | 0x433b80: mov eax, dword ptr [esp + 4]<br>0x433b84: push dword ptr [eax + 0x48]<br>0x433b87: call 0x4afe4a | no primitive cue; first insn: 0x433b80: mov eax, dword ptr [esp + 4] |
| `0x433ba0` | svc | **CONTEXT_OK** | 0x433ba0: mov eax, 0xa0002<br>0x433ba5: ret <br>0x433ba6: int3  | no primitive cue; first insn: 0x433ba0: mov eax, 0xa0002 |
| `0x433bb0` | svc | **CONTEXT_OK** | 0x433bb0: push ebx<br>0x433bb1: push edi<br>0x433bb2: push esi | no primitive cue; first insn: 0x433bb0: push ebx |
| `0x433bcd` | svc | **CONTEXT_OK** | 0x433bcd: mov dword ptr [edi + 4], 0xfbf2afa3<br>0x433bd4: mov dword ptr [edi], 0x761e188a<br>0x433bda: mov dword ptr [edi + 8], 2 | no primitive cue; first insn: 0x433bcd: mov dword ptr [edi + 4], 0xfbf2afa3 |
| `0x433bd4` | svc | **CONTEXT_OK** | 0x433bd4: mov dword ptr [edi], 0x761e188a<br>0x433bda: mov dword ptr [edi + 8], 2<br>0x433be1: mov dword ptr [edi + 0xc], 0x433a30 | no primitive cue; first insn: 0x433bd4: mov dword ptr [edi], 0x761e188a |
| `0x433bda` | svc | **CONTEXT_OK** | 0x433bda: mov dword ptr [edi + 8], 2<br>0x433be1: mov dword ptr [edi + 0xc], 0x433a30<br>0x433be8: mov dword ptr [edi + 0x10], 0x433a90 | no primitive cue; first insn: 0x433bda: mov dword ptr [edi + 8], 2 |
| `0x433be1` | svc | **CONTEXT_OK** | 0x433be1: mov dword ptr [edi + 0xc], 0x433a30<br>0x433be8: mov dword ptr [edi + 0x10], 0x433a90<br>0x433bef: mov dword ptr [edi + 0x14], 0x433b30 | no primitive cue; first insn: 0x433be1: mov dword ptr [edi + 0xc], 0x433a30 |
| `0x433be8` | svc | **CONTEXT_OK** | 0x433be8: mov dword ptr [edi + 0x10], 0x433a90<br>0x433bef: mov dword ptr [edi + 0x14], 0x433b30<br>0x433bf6: mov dword ptr [edi + 0x18], 0x433b80 | no primitive cue; first insn: 0x433be8: mov dword ptr [edi + 0x10], 0x433a90 |
| `0x433bef` | svc | **CONTEXT_OK** | 0x433bef: mov dword ptr [edi + 0x14], 0x433b30<br>0x433bf6: mov dword ptr [edi + 0x18], 0x433b80<br>0x433bfd: mov dword ptr [edi + 0x1c], 0x433ba0 | no primitive cue; first insn: 0x433bef: mov dword ptr [edi + 0x14], 0x433b30 |
| `0x433bf6` | svc | **CONTEXT_OK** | 0x433bf6: mov dword ptr [edi + 0x18], 0x433b80<br>0x433bfd: mov dword ptr [edi + 0x1c], 0x433ba0<br>0x433c04: mov dword ptr [edi + 0x20], 0x433ba0 | no primitive cue; first insn: 0x433bf6: mov dword ptr [edi + 0x18], 0x433b80 |
| `0x433bfd` | svc | **CONTEXT_OK** | 0x433bfd: mov dword ptr [edi + 0x1c], 0x433ba0<br>0x433c04: mov dword ptr [edi + 0x20], 0x433ba0<br>0x433c0b: mov dword ptr [edi + 0x28], 0x433ba0 | no primitive cue; first insn: 0x433bfd: mov dword ptr [edi + 0x1c], 0x433ba0 |
| `0x433c04` | svc | **CONTEXT_OK** | 0x433c04: mov dword ptr [edi + 0x20], 0x433ba0<br>0x433c0b: mov dword ptr [edi + 0x28], 0x433ba0<br>0x433c12: mov dword ptr [edi + 0x30], 1 | no primitive cue; first insn: 0x433c04: mov dword ptr [edi + 0x20], 0x433ba0 |
| `0x433c0b` | svc | **CONTEXT_OK** | 0x433c0b: mov dword ptr [edi + 0x28], 0x433ba0<br>0x433c12: mov dword ptr [edi + 0x30], 1<br>0x433c19: xorps xmm0, xmm0 | no primitive cue; first insn: 0x433c0b: mov dword ptr [edi + 0x28], 0x433ba0 |
| `0x433c2e` | svc | **CONTEXT_OK** | 0x433c2e: mov dword ptr [esp + 0x10], 2<br>0x433c36: lea ebx, [edi + 0x48]<br>0x433c39: lea eax, [esp + 0x10] | no primitive cue; first insn: 0x433c2e: mov dword ptr [esp + 0x10], 2 |
| `0x433c3f` | svc | **CONTEXT_OK** | 0x433c3f: call 0x4afe50<br>0x433c44: mov esi, 0xa000a<br>0x433c49: test eax, eax | no primitive cue; first insn: 0x433c3f: call 0x4afe50 |
| `0x433c52` | svc | **CONTEXT_OK** | 0x433c52: call 0x4afe56<br>0x433c57: test eax, eax<br>0x433c59: jne 0x433c78 | no primitive cue; first insn: 0x433c52: call 0x4afe56 |
| `0x433c5b` | svc | **CONTEXT_OK** | 0x433c5b: cmp dword ptr [esp + 4], 2<br>0x433c60: jne 0x433c78<br>0x433c62: push 0x1000 | no primitive cue; first insn: 0x433c5b: cmp dword ptr [esp + 4], 2 |
| `0x433c62` | svc | **CONTEXT_OK** | 0x433c62: push 0x1000<br>0x433c67: call 0x49b3e0<br>0x433c6c: add esp, 4 | no primitive cue; first insn: 0x433c62: push 0x1000 |
| `0x433c67` | svc | **CONTEXT_OK** | 0x433c67: call 0x49b3e0<br>0x433c6c: add esp, 4<br>0x433c6f: mov dword ptr [edi + 0x4c], eax | no primitive cue; first insn: 0x433c67: call 0x49b3e0 |
| `0x433cc0` | svc | **CONTEXT_OK** | 0x433cc0: push ebp<br>0x433cc1: push ebx<br>0x433cc2: push edi | no primitive cue; first insn: 0x433cc0: push ebp |
| `0x433d27` | svc | **CONTEXT_OK** | 0x433d27: mov word ptr [eax], 0x280<br>0x433d2c: movzx eax, word ptr [ebx]<br>0x433d2f: xor ebp, ebp | no primitive cue; first insn: 0x433d27: mov word ptr [eax], 0x280 |
| `0x4341a0` | svc | **CONTEXT_OK** | 0x4341a0: push ebp<br>0x4341a1: push ebx<br>0x4341a2: push edi | no primitive cue; first insn: 0x4341a0: push ebp |
| `0x434310` | svc | **CONTEXT_OK** | 0x434310: push ebp<br>0x434311: push ebx<br>0x434312: push edi | no primitive cue; first insn: 0x434310: push ebp |
| `0x434380` | svc | **CONTEXT_OK** | 0x434380: push ebp<br>0x434381: push ebx<br>0x434382: push edi | no primitive cue; first insn: 0x434380: push ebp |
| `0x43eab3` | svc | **CONTEXT_OK** | 0x43eab3: or byte ptr [ebp + 0x6a0f75c0], al<br>0x43eab9: add al, 0x56<br>0x43eabb: call 0x4923fa | no primitive cue; first insn: 0x43eab3: or byte ptr [ebp + 0x6a0f75c0], al |
| `0x441be9` | svc | **CONTEXT_OK** | 0x441be9: fdivr dword ptr [ecx - 0x2900ffb4]<br>0x441bef: add esp, 0xc<br>0x441bf2: pop esi | no primitive cue; first insn: 0x441be9: fdivr dword ptr [ecx - 0x2900ffb4] |
| `0x441bf8` | svc | **CONTEXT_OK** | 0x441bf8: int3 <br>0x441bf9: int3 <br>0x441bfa: int3  | no primitive cue; first insn: 0x441bf8: int3  |
| `0x444e3b` | svc | **CONTEXT_OK** | 0x444e3b: mov dword ptr [edi + 0xfb8], eax<br>0x444e41: pop esi<br>0x444e42: setne al | no primitive cue; first insn: 0x444e3b: mov dword ptr [edi + 0xfb8], eax |
| `0x447f18` | svc | **CONTEXT_OK** | 0x447f18: adc byte ptr [eax + 0x51], dl<br>0x447f1b: mov dword ptr [ebp - 0x108], ecx<br>0x447f21: call 0x448170 | no primitive cue; first insn: 0x447f18: adc byte ptr [eax + 0x51], dl |
| `0x140216400` | driver | **CONTEXT_OK** | 0x140216400: je 0x140216458<br>0x140216402: shl ebp, 1<br>0x140216404: add byte ptr [rax + 0x148be9a], ch | no primitive cue; first insn: 0x140216400: je 0x140216458 |
| `0x447f38` | svc | **CONTEXT_OK** | 0x447f38: mov dword ptr [ebx], 0<br>0x447f3e: cmp esi, -1<br>0x447f41: jne 0x447faa | no primitive cue; first insn: 0x447f38: mov dword ptr [ebx], 0 |
| `0x447fb8` | svc | **CONTEXT_OK** | 0x447fb8: in eax, 0x5d<br>0x447fba: ret <br>0x447fbb: int3  | no primitive cue; first insn: 0x447fb8: in eax, 0x5d |
| `0x4498b0` | svc | **CONTEXT_OK** | 0x4498b0: cmp eax, 0x2734<br>0x4498b5: jle 0x44990d<br>0x4498b7: push 0x100 | no primitive cue; first insn: 0x4498b0: cmp eax, 0x2734 |
| `0x450663` | svc | **CONTEXT_OK** | 0x450663: jne 0x45066c<br>0x450665: mov ecx, esi<br>0x450667: call 0x44ea59 | no primitive cue; first insn: 0x450663: jne 0x45066c |
| `0x4695bb` | svc | **CONTEXT_OK** | 0x4695bb: pop esi<br>0x4695bc: mov eax, 0x5e<br>0x4695c1: pop ebx | no primitive cue; first insn: 0x4695bb: pop esi |
| `0x469db8` | svc | **CONTEXT_OK** | 0x469db8: add dword ptr [eax], eax<br>0x469dba: add byte ptr [ebp + 0x510b74d2], al<br>0x469dc0: push ebx | no primitive cue; first insn: 0x469db8: add dword ptr [eax], eax |
| `0x46a159` | svc | **CONTEXT_OK** | 0x46a159: cpuid <br>0x46a15b: mov esi, ebx<br>0x46a15d: pop ebx | no primitive cue; first insn: 0x46a159: cpuid  |
| `0x46a194` | svc | **CONTEXT_OK** | 0x46a194: cpuid <br>0x46a196: mov esi, ebx<br>0x46a198: pop ebx | no primitive cue; first insn: 0x46a194: cpuid  |
| `0x46a200` | svc | **CONTEXT_OK** | 0x46a200: cpuid <br>0x46a202: mov esi, ebx<br>0x46a204: pop ebx | no primitive cue; first insn: 0x46a200: cpuid  |
| `0x46a23c` | svc | **CONTEXT_OK** | 0x46a23c: cpuid <br>0x46a23e: mov esi, ebx<br>0x46a240: pop ebx | no primitive cue; first insn: 0x46a23c: cpuid  |
| `0x46a267` | svc | **CONTEXT_OK** | 0x46a267: cpuid <br>0x46a269: mov esi, ebx<br>0x46a26b: pop ebx | no primitive cue; first insn: 0x46a267: cpuid  |
| `0x46bcd6` | svc | **CONTEXT_OK** | 0x46bcd6: inc ebp | no primitive cue; first insn: 0x46bcd6: inc ebp |
| `0x49b3e0` | svc | **REJECTED** | 0x49b3e0: mov edi, edi<br>0x49b3e2: push ebp<br>0x49b3e3: mov ebp, esp | primitive ['in'] NOT in first 16 insns |
| `0x49c400` | svc | **CONTEXT_OK** | 0x49c400: call 0x49499c<br>0x49c405: mov dword ptr [eax], 0x22<br>0x49c40b: cmp byte ptr [ebp - 0x14], 0 | no primitive cue; first insn: 0x49c400: call 0x49499c |
| `0x49d000` | svc | **CONTEXT_OK** | 0x49d000: clc  | no primitive cue; first insn: 0x49d000: clc  |
| `0x4a6000` | svc | **CONTEXT_OK** | 0x4a6000: or edx, 0x100<br>0x4a6006: jmp 0x4a601d<br>0x4a6008: or edx, 0x200 | no primitive cue; first insn: 0x4a6000: or edx, 0x100 |
| `0x4af000` | svc | **CONTEXT_OK** | 0x4af000: cld <br>0x4af001: dec esp<br>0x4af002: add cl, ch | no primitive cue; first insn: 0x4af000: cld  |
| `0x4afdf0` | svc | **CONTEXT_OK** | 0x4afdf0: jmp dword ptr [0x4cc244]<br>0x4afdf6: jmp dword ptr [0x4cc240]<br>0x4afdfc: jmp dword ptr [0x4cc23c] | no primitive cue; first insn: 0x4afdf0: jmp dword ptr [0x4cc244] |
| `0x4afdf6` | svc | **CONTEXT_OK** | 0x4afdf6: jmp dword ptr [0x4cc240]<br>0x4afdfc: jmp dword ptr [0x4cc23c]<br>0x4afe02: jmp dword ptr [0x4cc238] | no primitive cue; first insn: 0x4afdf6: jmp dword ptr [0x4cc240] |
| `0x4afdfc` | svc | **CONTEXT_OK** | 0x4afdfc: jmp dword ptr [0x4cc23c]<br>0x4afe02: jmp dword ptr [0x4cc238]<br>0x4afe08: jmp dword ptr [0x4cc0a0] | no primitive cue; first insn: 0x4afdfc: jmp dword ptr [0x4cc23c] |
| `0x4afe02` | svc | **CONTEXT_OK** | 0x4afe02: jmp dword ptr [0x4cc238]<br>0x4afe08: jmp dword ptr [0x4cc0a0]<br>0x4afe0e: jmp dword ptr [0x4cc098] | no primitive cue; first insn: 0x4afe02: jmp dword ptr [0x4cc238] |
| `0x4afe3e` | svc | **CONTEXT_OK** | 0x4afe3e: jmp dword ptr [0x4cc31c]<br>0x4afe44: jmp dword ptr [0x4cc318]<br>0x4afe4a: jmp dword ptr [0x4cc314] | no primitive cue; first insn: 0x4afe3e: jmp dword ptr [0x4cc31c] |
| `0x4afe44` | svc | **CONTEXT_OK** | 0x4afe44: jmp dword ptr [0x4cc318]<br>0x4afe4a: jmp dword ptr [0x4cc314]<br>0x4afe50: jmp dword ptr [0x4cc30c] | no primitive cue; first insn: 0x4afe44: jmp dword ptr [0x4cc318] |
| `0x4afe4a` | svc | **CONTEXT_OK** | 0x4afe4a: jmp dword ptr [0x4cc314]<br>0x4afe50: jmp dword ptr [0x4cc30c]<br>0x4afe56: jmp dword ptr [0x4cc310] | no primitive cue; first insn: 0x4afe4a: jmp dword ptr [0x4cc314] |
| `0x4afe50` | svc | **CONTEXT_OK** | 0x4afe50: jmp dword ptr [0x4cc30c]<br>0x4afe56: jmp dword ptr [0x4cc310]<br>0x4afe5c: int3  | no primitive cue; first insn: 0x4afe50: jmp dword ptr [0x4cc30c] |
| `0x4afe56` | svc | **CONTEXT_OK** | 0x4afe56: jmp dword ptr [0x4cc310]<br>0x4afe5c: int3 <br>0x4afe5d: int3  | no primitive cue; first insn: 0x4afe56: jmp dword ptr [0x4cc310] |
| `0x4afe5c` | svc | **CONTEXT_OK** | 0x4afe5c: int3 <br>0x4afe5d: int3 <br>0x4afe5e: int3  | no primitive cue; first insn: 0x4afe5c: int3  |
| `0x4b0694` | svc | **REJECTED** | 0x4b0694: pop esp<br>0x4b0695: add byte ptr [eax + eax + 0x65], al<br>0x4b0699: add byte ptr [esi], dh | primitive ['in'] NOT in first 16 insns |
| `0x4b0994` | svc | **REJECTED** | 0x4b0994: push ebx<br>0x4b0995: add byte ptr [edi], cl<br>0x4b0998: inc esi | primitive ['in'] NOT in first 16 insns |
| `0x4b1678` | svc | **CONTEXT_OK** | 0x4b1678: inc ebp<br>0x4b1679: add byte ptr [ecx], ah<br>0x4b167c: arpl word ptr [eax], ax | no primitive cue; first insn: 0x4b1678: inc ebp |
| `0x4b17a2` | svc | **CONTEXT_OK** | 0x4b17a2: push esp<br>0x4b17a3: bound esi, qword ptr [ebx + 0x69]<br>0x4b17a6: pop edi | no primitive cue; first insn: 0x4b17a2: push esp |
| `0x4b17b6` | svc | **CONTEXT_OK** | 0x4b17b6: push esp<br>0x4b17b7: add byte ptr [eax], dh<br>0x4b17ba: insd dword ptr es:[edi], dx | no primitive cue; first insn: 0x4b17b6: push esp |
| `0x4b17e6` | svc | **CONTEXT_OK** | 0x4b17e6: push esp<br>0x4b17e7: jo 0x4b1856<br>0x4b17e9: push edx | no primitive cue; first insn: 0x4b17e6: push esp |
| `0x4b1800` | svc | **CONTEXT_OK** | 0x4b1800: push ebx<br>0x4b1801: add byte ptr [ecx], bl<br>0x4b1804: push ebx | no primitive cue; first insn: 0x4b1800: push ebx |
| `0x4b1844` | svc | **CONTEXT_OK** | 0x4b1844: inc ebp<br>0x4b1845: add byte ptr [ecx], ah<br>0x4b1848: jae 0x4b184a | no primitive cue; first insn: 0x4b1844: inc ebp |
| `0x4b1908` | svc | **CONTEXT_OK** | 0x4b1908: dec esp<br>0x4b1909: popal <br>0x4b190a: jae 0x4b1980 | no primitive cue; first insn: 0x4b1908: dec esp |
| `0x4b1af2` | svc | **CONTEXT_OK** | 0x4b1af2: push ebx<br>0x4b1af3: add byte ptr [ecx], bl<br>0x4b1af6: push ebx | no primitive cue; first insn: 0x4b1af2: push ebx |
| `0x4b1b72` | svc | **CONTEXT_OK** | 0x4b1b72: inc ecx<br>0x4b1b73: add byte ptr [eax + eax + 0x74], dh<br>0x4b1b77: add byte ptr [ebp], ah | no primitive cue; first insn: 0x4b1b72: inc ecx |
| `0x4b52c4` | svc | **CONTEXT_OK** | 0x4b52c4: add byte ptr [eax], al<br>0x4b52c6: add byte ptr [eax], al | no primitive cue; first insn: 0x4b52c4: add byte ptr [eax], al |
| `0x4bbd65` | svc | **CONTEXT_OK** | 0x4bbd65: dec esi<br>0x4bbd66: je 0x4bbdb9<br>0x4bbd68: jne 0x4bbdcf | no primitive cue; first insn: 0x4bbd65: dec esi |
| `0x4bc83d` | svc | **CONTEXT_OK** | 0x4bc83d: and byte ptr [eax], ah<br>0x4bc83f: and byte ptr [eax], ah<br>0x4bc841: dec ecx | no primitive cue; first insn: 0x4bc83d: and byte ptr [eax], ah |
| `0x4bd220` | svc | **CONTEXT_OK** | 0x4bd220: inc ebp<br>0x4bd221: add byte ptr [ecx], ah<br>0x4bd224: jae 0x4bd226 | no primitive cue; first insn: 0x4bd220: inc ebp |
| `0x4bd3aa` | svc | **CONTEXT_OK** | 0x4bd3aa: dec ebp<br>0x4bd3ab: add byte ptr [ecx], ch<br>0x4bd3ae: arpl word ptr [eax], ax | no primitive cue; first insn: 0x4bd3aa: dec ebp |
| `0x4bd3f0` | svc | **CONTEXT_OK** | 0x4bd3f0: inc ebp<br>0x4bd3f1: add byte ptr [ecx], ah<br>0x4bd3f4: jae 0x4bd3f6 | no primitive cue; first insn: 0x4bd3f0: inc ebp |
| `0x4bd528` | svc | **CONTEXT_OK** | 0x4bd528: outsb dx, byte ptr [esi]<br>0x4bd529: add byte ptr [eax + eax + 0x64], dh<br>0x4bd52d: add byte ptr [eax + eax + 0x6c], ch | no primitive cue; first insn: 0x4bd528: outsb dx, byte ptr [esi] |
| `0x4bdbfc` | svc | **CONTEXT_OK** | 0x4bdbfc: jae 0x4bdbfe<br>0x4bdbfe: add byte ptr gs:[edx], dh<br>0x4bdc02: jbe 0x4bdc04 | no primitive cue; first insn: 0x4bdbfc: jae 0x4bdbfe |
| `0x4bdcce` | svc | **REJECTED** | 0x4bdcce: inc ebp<br>0x4bdccf: add byte ptr [ecx], ah<br>0x4bdcd2: jae 0x4bdcd4 | primitive ['in'] NOT in first 16 insns |
| `0x4be094` | svc | **CONTEXT_OK** | 0x4be094: push eax<br>0x4be095: add byte ptr [ebx], ah<br>0x4be098: jo 0x4be09a | no primitive cue; first insn: 0x4be094: push eax |
| `0x4be0c4` | svc | **CONTEXT_OK** | 0x4be0c4: dec edi<br>0x4be0c5: add byte ptr [eax], dh<br>0x4be0c8: popal  | no primitive cue; first insn: 0x4be0c4: dec edi |
| `0x4be13a` | svc | **CONTEXT_OK** | 0x4be13a: push ebx<br>0x4be13b: add byte ptr [edi], ch<br>0x4be13e: add byte ptr [eax + eax + 0x77], dh | no primitive cue; first insn: 0x4be13a: push ebx |
| `0x4cb9d8` | svc | **CONTEXT_OK** | 0x4cb9d8: push eax<br>0x4cb9d9: wait <br>0x4cb9da: inc ebx | no primitive cue; first insn: 0x4cb9d8: push eax |
| `0x4cc020` | svc | **CONTEXT_OK** | 0x4cc020: mov byte ptr [0xb6000cc7], al | no primitive cue; first insn: 0x4cc020: mov byte ptr [0xb6000cc7], al |
| `0x4cc028` | svc | **CONTEXT_OK** | 0x4cc028: ret 0xcc7<br>0x4cc02b: add ah, dl | no primitive cue; first insn: 0x4cc028: ret 0xcc7 |
| `0x4cc0b8` | svc | **CONTEXT_OK** | 0x4cc0b8: nop <br>0x4cc0b9: retf 0xc<br>0x4cc0bc: mov al, byte ptr [0xae000cca] | no primitive cue; first insn: 0x4cc0b8: nop  |
| `0x4cc1f8` | svc | **CONTEXT_OK** | 0x4cc1f8: lodsb al, byte ptr [esi]<br>0x4cc1f9: ror byte ptr [eax + eax], 1<br>0x4cc1fc: mov edx, 0xcc000cd0 | no primitive cue; first insn: 0x4cc1f8: lodsb al, byte ptr [esi] |
| `0x4cc1fc` | svc | **CONTEXT_OK** | 0x4cc1fc: mov edx, 0xcc000cd0<br>0x4cc201: ror byte ptr [eax + eax], 1 | no primitive cue; first insn: 0x4cc1fc: mov edx, 0xcc000cd0 |
| `0x4cc200` | svc | **REJECTED** | 0x4cc200: int3 <br>0x4cc201: ror byte ptr [eax + eax], 1 | primitive ['in'] NOT in first 16 insns |
| `0x4cc204` | svc | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x4cc208` | svc | **CONTEXT_OK** | 0x4cc208: out dx, al<br>0x4cc209: ror byte ptr [eax + eax], 1 | no primitive cue; first insn: 0x4cc208: out dx, al |
| `0x4cc20c` | svc | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x4cc210` | svc | **CONTEXT_OK** | 0x4cc210: push cs<br>0x4cc211: ror dword ptr [eax + eax], 1<br>0x4cc214: and dl, cl | no primitive cue; first insn: 0x4cc210: push cs |
| `0x4cc214` | svc | **CONTEXT_OK** | 0x4cc214: and dl, cl<br>0x4cc216: or al, 0<br>0x4cc218: xor al, 0xd1 | no primitive cue; first insn: 0x4cc214: and dl, cl |
| `0x4cc238` | svc | **CONTEXT_OK** | 0x4cc238: loop 0x4cc20b<br>0x4cc23a: or al, 0<br>0x4cc23c: hlt  | no primitive cue; first insn: 0x4cc238: loop 0x4cc20b |
| `0x4cc23c` | svc | **CONTEXT_OK** | 0x4cc23c: hlt <br>0x4cc23d: ror dword ptr [eax + eax], 1<br>0x4cc240: or dl, dl | no primitive cue; first insn: 0x4cc23c: hlt  |
| `0x4cc240` | svc | **CONTEXT_OK** | 0x4cc240: or dl, dl<br>0x4cc242: or al, 0<br>0x4cc244: sbb dl, dl | no primitive cue; first insn: 0x4cc240: or dl, dl |
| `0x4cc244` | svc | **CONTEXT_OK** | 0x4cc244: sbb dl, dl<br>0x4cc246: or al, 0<br>0x4cc248: add byte ptr [eax], al | no primitive cue; first insn: 0x4cc244: sbb dl, dl |
| `0x4cc30c` | svc | **CONTEXT_OK** | 0x4cc30c: cmp dl, ah<br>0x4cc30e: or al, 0<br>0x4cc310: push eax | no primitive cue; first insn: 0x4cc30c: cmp dl, ah |
| `0x4cc310` | svc | **CONTEXT_OK** | 0x4cc310: push eax<br>0x4cc311: aam 0xc<br>0x4cc313: add byte ptr [esi - 0x2c], ah | no primitive cue; first insn: 0x4cc310: push eax |
| `0x4cc314` | svc | **CONTEXT_OK** | 0x4cc314: aam 0xc<br>0x4cc317: add byte ptr [esi - 0x2c], bh<br>0x4cc31a: or al, 0 | no primitive cue; first insn: 0x4cc314: aam 0xc |
| `0x4cc318` | svc | **CONTEXT_OK** | 0x4cc318: jle 0x4cc2ee<br>0x4cc31a: or al, 0<br>0x4cc31c: xchg esp, eax | no primitive cue; first insn: 0x4cc318: jle 0x4cc2ee |
| `0x4cc31c` | svc | **CONTEXT_OK** | 0x4cc31c: xchg esp, eax<br>0x4cc31d: aam 0xc<br>0x4cc31f: add byte ptr [eax], al | no primitive cue; first insn: 0x4cc31c: xchg esp, eax |
| `0x4cd1e4` | svc | **CONTEXT_OK** | 0x4cd1e4: dec esi<br>0x4cd1e5: inc ebx<br>0x4cd1e6: jb 0x4cd261 | no primitive cue; first insn: 0x4cd1e4: dec esi |
| `0x4cd43c` | svc | **CONTEXT_OK** | 0x4cd43c: push esp<br>0x4cd43d: bound esi, qword ptr [ebx + 0x69]<br>0x4cd440: pop edi | no primitive cue; first insn: 0x4cd43c: push esp |
| `0x4cd452` | svc | **CONTEXT_OK** | 0x4cd452: push esp<br>0x4cd453: bound esi, qword ptr [ebx + 0x69]<br>0x4cd456: pop edi | no primitive cue; first insn: 0x4cd452: push esp |
| `0x4cd496` | svc | **CONTEXT_OK** | 0x4cd496: push esp<br>0x4cd497: bound esi, qword ptr [ebx + 0x69]<br>0x4cd49a: jo 0x4cd4fb | no primitive cue; first insn: 0x4cd496: push esp |
| `0x4cd50a` | svc | **CONTEXT_OK** | 0x4cd50a: je 0x4cd56e<br>0x4cd50c: jae 0x4cd53c<br>0x4cd50e: insb byte ptr es:[edi], dx | no primitive cue; first insn: 0x4cd50a: je 0x4cd56e |
| `0x4d21b8` | svc | **CONTEXT_OK** | 0x4d21b8: cld <br>0x4d21b9: fisttp dword ptr [ebx]<br>0x4d21bc: add byte ptr [eax], al | no primitive cue; first insn: 0x4d21b8: cld  |
| `0x4f5e7f` | svc | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x4127d7` | svc | **CONTEXT_OK** | 0x4127d7: movups xmm0, xmmword ptr [0x4b0994]<br>0x4127de: movups xmmword ptr [ebp - 0x6c], xmm0<br>0x4127e2: lea eax, [ebp - 0xb4] | no primitive cue; first insn: 0x4127d7: movups xmm0, xmmword ptr [0x4b0994] |
| `0x413497` | svc | **CONTEXT_OK** | 0x413497: movups xmm0, xmmword ptr [0x4b0bc7]<br>0x41349e: jmp 0x4137d2<br>0x4134a3: cmp eax, 4 | no primitive cue; first insn: 0x413497: movups xmm0, xmmword ptr [0x4b0bc7] |
| `0x4134e6` | svc | **CONTEXT_OK** | 0x4134e6: movups xmm0, xmmword ptr [0x4b0b08]<br>0x4134ed: jmp 0x4137d2<br>0x4134f2: cmp eax, 0x13 | no primitive cue; first insn: 0x4134e6: movups xmm0, xmmword ptr [0x4b0b08] |
| `0x413523` | svc | **CONTEXT_OK** | 0x413523: movups xmm0, xmmword ptr [0x4b0c8b]<br>0x41352a: jmp 0x4137d2<br>0x41352f: cmp eax, 1 | no primitive cue; first insn: 0x413523: movups xmm0, xmmword ptr [0x4b0c8b] |
| `0x41356b` | svc | **CONTEXT_OK** | 0x41356b: movups xmm0, xmmword ptr [0x4b0aa1]<br>0x413572: jmp 0x4137d2<br>0x413577: cmp eax, 0xe | no primitive cue; first insn: 0x41356b: movups xmm0, xmmword ptr [0x4b0aa1] |
| `0x41359d` | svc | **CONTEXT_OK** | 0x41359d: movups xmm0, xmmword ptr [0x4b0c29]<br>0x4135a4: movups xmmword ptr [ebp - 0x34], xmm0<br>0x4135a8: mov dword ptr [ebp - 0x14], 0x6e6f69 | no primitive cue; first insn: 0x41359d: movups xmm0, xmmword ptr [0x4b0c29] |
| `0x4135da` | svc | **CONTEXT_OK** | 0x4135da: movups xmm0, xmmword ptr [0x4b0ce0]<br>0x4135e1: jmp 0x4137d2<br>0x4135e6: cmp eax, 8 | no primitive cue; first insn: 0x4135da: movups xmm0, xmmword ptr [0x4b0ce0] |
| `0x41360e` | svc | **CONTEXT_OK** | 0x41360e: movups xmm0, xmmword ptr [0x4b0b73]<br>0x413615: jmp 0x4137d2<br>0x41361a: test eax, eax | no primitive cue; first insn: 0x41360e: movups xmm0, xmmword ptr [0x4b0b73] |
| `0x413fbc` | svc | **CONTEXT_OK** | 0x413fbc: mov edx, eax<br>0x413fbe: mov ecx, edi<br>0x413fc0: mov dword ptr [esp + 4], edx | no primitive cue; first insn: 0x413fbc: mov edx, eax |
| `0x41401f` | svc | **REJECTED** | 0x41401f: enter 0x348d, 0x45<br>0x414023: add al, byte ptr [eax]<br>0x414025: add byte ptr [eax], al | primitive ['in'] NOT in first 16 insns |
| `0x414144` | svc | **REJECTED** | 0x414144: add dword ptr [eax], eax<br>0x414146: add byte ptr [eax], al<br>0x414148: mov ecx, esi | primitive ['in'] NOT in first 16 insns |
| `0x414170` | svc | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x41460d` | svc | **REJECTED** | 0x41460d: les ecx, ptr [eax]<br>0x41460f: pop esi<br>0x414610: pop edi | primitive ['in'] NOT in first 16 insns |
| `0x4149eb` | svc | **CONTEXT_OK** | 0x4149eb: test dword ptr [eax], esi | no primitive cue; first insn: 0x4149eb: test dword ptr [eax], esi |
| `0x424040` | svc | **REJECTED** | 0x424040: mov dword ptr [ebp - 0x20], esi<br>0x424043: call dword ptr [0x4cb9d8]<br>0x424049: mov dword ptr [ebp - 0x10], 0 | primitive ['in'] NOT in first 16 insns |
| `0x424043` | svc | **REJECTED** | 0x424043: call dword ptr [0x4cb9d8]<br>0x424049: mov dword ptr [ebp - 0x10], 0<br>0x424050: lea eax, [ebp - 0x64] | primitive ['in'] NOT in first 16 insns |
| `0x424054` | svc | **REJECTED** | 0x424054: push 0x10<br>0x424056: call ecx<br>0x424058: test eax, eax | primitive ['in'] NOT in first 16 insns |
| `0x424056` | svc | **REJECTED** | 0x424056: call ecx<br>0x424058: test eax, eax<br>0x42405a: mov esi, dword ptr [ebp - 0x20] | primitive ['in'] NOT in first 16 insns |
| `0x424062` | svc | **REJECTED** | 0x424062: cmp dword ptr [ebp - 0x60], 2<br>0x424066: jne 0x4240e0<br>0x424068: movups xmm0, xmmword ptr [0x4b17d6] | primitive ['in'] NOT in first 16 insns |
| `0x42406f` | svc | **REJECTED** | 0x42406f: movups xmmword ptr [ebp - 0x34], xmm0<br>0x424073: movups xmm0, xmmword ptr [0x4b17c6]<br>0x42407a: movups xmmword ptr [ebp - 0x44], xmm0 | primitive ['in'] NOT in first 16 insns |
| `0x42408a` | svc | **REJECTED** | 0x42408a: call dword ptr [0x4cc0b8]<br>0x424090: test eax, eax<br>0x424092: je 0x4240e0 | primitive ['in'] NOT in first 16 insns |
| `0x424096` | svc | **REJECTED** | 0x424096: movups xmm0, xmmword ptr [0x4b17ef]<br>0x42409d: movups xmmword ptr [ebp - 0x4b], xmm0<br>0x4240a1: movups xmm0, xmmword ptr [0x4b17e6] | primitive ['in'] NOT in first 16 insns |
| `0x4240ad` | svc | **REJECTED** | 0x4240ad: push eax<br>0x4240ae: call dword ptr [0x4cc028]<br>0x4240b4: test eax, eax | primitive ['in'] NOT in first 16 insns |
| `0x4240d1` | svc | **REJECTED** | 0x4240d1: call ecx<br>0x4240d3: mov ebx, dword ptr [ebp - 0x24]<br>0x4240d6: push ebx | primitive ['in'] NOT in first 16 insns |
| `0x4250a0` | svc | **REJECTED** | 0x4250a0: push ebp<br>0x4250a1: mov ebp, esp<br>0x4250a3: push ebx | primitive ['in'] NOT in first 16 insns |
| `0x4250de` | svc | **REJECTED** | 0x4250de: call 0x432b60<br>0x4250e3: add esp, 4<br>0x4250e6: test eax, eax | primitive ['in'] NOT in first 16 insns |
| `0x4250e8` | svc | **REJECTED** | 0x4250e8: je 0x425126<br>0x4250ea: mov esi, eax<br>0x4250ec: mov dword ptr [ebp - 0x30], 0 | primitive ['in'] NOT in first 16 insns |
| `0x425108` | svc | **REJECTED** | 0x425108: lea ebx, [ebp - 0x4c]<br>0x42510b: push 0<br>0x42510d: push 0x4bd3aa | primitive ['in'] NOT in first 16 insns |
| `0x42510d` | svc | **REJECTED** | 0x42510d: push 0x4bd3aa<br>0x425112: push ebx<br>0x425113: call 0x4afdf0 | primitive ['in'] NOT in first 16 insns |
| `0x425113` | svc | **REJECTED** | 0x425113: call 0x4afdf0<br>0x425118: test eax, eax<br>0x42511a: je 0x42513c | primitive ['in'] NOT in first 16 insns |
| `0x42513c` | svc | **REJECTED** | 0x42513c: mov dword ptr [ebp - 0xbc], 0x4d54504b<br>0x425146: mov dword ptr [ebp - 0xb4], esi<br>0x42514c: mov dword ptr [ebp - 0xb8], 0xc | primitive ['in'] NOT in first 16 insns |
| `0x425146` | svc | **REJECTED** | 0x425146: mov dword ptr [ebp - 0xb4], esi<br>0x42514c: mov dword ptr [ebp - 0xb8], 0xc<br>0x425156: mov dword ptr [ebp - 0x20], 0 | primitive ['in'] NOT in first 16 insns |
| `0x42514c` | svc | **REJECTED** | 0x42514c: mov dword ptr [ebp - 0xb8], 0xc<br>0x425156: mov dword ptr [ebp - 0x20], 0<br>0x42515d: lea eax, [ebp - 0xbc] | primitive ['in'] NOT in first 16 insns |
| `0x425166` | svc | **REJECTED** | 0x425166: push 0<br>0x425168: push 0xc<br>0x42516a: push eax | primitive ['in'] NOT in first 16 insns |
| `0x425168` | svc | **REJECTED** | 0x425168: push 0xc<br>0x42516a: push eax<br>0x42516b: push ecx | primitive ['in'] NOT in first 16 insns |
| `0x42516a` | svc | **REJECTED** | 0x42516a: push eax<br>0x42516b: push ecx<br>0x42516c: push 0 | primitive ['in'] NOT in first 16 insns |
| `0x42516b` | svc | **REJECTED** | 0x42516b: push ecx<br>0x42516c: push 0<br>0x42516e: push 0x4be094 | primitive ['in'] NOT in first 16 insns |
| `0x42516e` | svc | **REJECTED** | 0x42516e: push 0x4be094<br>0x425173: push 0<br>0x425175: push dword ptr [ebp - 0x4c] | primitive ['in'] NOT in first 16 insns |
| `0x425173` | svc | **REJECTED** | 0x425173: push 0<br>0x425175: push dword ptr [ebp - 0x4c]<br>0x425178: call 0x4afdf6 | primitive ['in'] NOT in first 16 insns |
| `0x425175` | svc | **REJECTED** | 0x425175: push dword ptr [ebp - 0x4c]<br>0x425178: call 0x4afdf6<br>0x42517d: test eax, eax | primitive ['in'] NOT in first 16 insns |
| `0x425178` | svc | **REJECTED** | 0x425178: call 0x4afdf6<br>0x42517d: test eax, eax<br>0x42517f: je 0x425197 | primitive ['in'] NOT in first 16 insns |
| `0x4251aa` | svc | **REJECTED** | 0x4251aa: push 0x4be0c4<br>0x4251af: push 0<br>0x4251b1: push dword ptr [ebp - 0x20] | primitive ['in'] NOT in first 16 insns |
| `0x4251b4` | svc | **REJECTED** | 0x4251b4: call 0x4afe02<br>0x4251b9: test eax, eax<br>0x4251bb: je 0x4251c6 | primitive ['in'] NOT in first 16 insns |
| `0x42520d` | svc | **REJECTED** | 0x42520d: call 0x4afe02<br>0x425212: xor ecx, ecx<br>0x425214: mov edi, eax | primitive ['in'] NOT in first 16 insns |
| `0x425225` | svc | **REJECTED** | 0x425225: call 0x4afdfc<br>0x42522a: push dword ptr [ebp - 0x4c]<br>0x42522d: call 0x4afdfc | primitive ['in'] NOT in first 16 insns |
| `0x42522d` | svc | **REJECTED** | 0x42522d: call 0x4afdfc<br>0x425232: cmp esi, 1<br>0x425235: jne 0x425320 | primitive ['in'] NOT in first 16 insns |
| `0x425292` | svc | **REJECTED** | 0x425292: movups xmm0, xmmword ptr [0x4b1880]<br>0x425299: movups xmmword ptr [ebp - 0xbc], xmm0<br>0x4252a0: movsd xmm0, qword ptr [0x4b1900] | primitive ['in'] NOT in first 16 insns |
| `0x429958` | svc | **REJECTED** | 0x429958: inc dword ptr [edi]<br>0x42995a: add byte ptr [eax], al<br>0x42995c: ja 0x429a50 | primitive ['in'] NOT in first 16 insns |
| `0x429970` | svc | **REJECTED** | 0x429970: mov dword ptr [ebp - 0x10], 0<br>0x429977: cmp ebx, 0x7f<br>0x42997a: mov dword ptr [ebp - 0x18], esi | primitive ['in'] NOT in first 16 insns |
| `0x429990` | svc | **REJECTED** | 0x429990: sub edi, dword ptr [ebp - 0x18]<br>0x429993: cmp edi, esi<br>0x429995: jl 0x4298cd | primitive ['in'] NOT in first 16 insns |
| `0x4299b0` | svc | **REJECTED** | 0x4299b0: dec eax<br>0x4299b1: add dword ptr [ecx + 0x4e10880f], ecx<br>0x4299b7: je 0x429a13 | primitive ['in'] NOT in first 16 insns |
| `0x42c766` | svc | **REJECTED** | 0x42c766: mov dword ptr [esp + 4], 0x4be13a<br>0x42c76e: mov dword ptr [esp], 0x80000002<br>0x42c775: call dword ptr [0x4cc1fc] | primitive ['in'] NOT in first 16 insns |
| `0x42d565` | svc | **CONTEXT_OK** | 0x42d565: push 0x4be13a<br>0x42d56a: push 0x80000002<br>0x42d56f: call dword ptr [0x4cc20c] | no primitive cue; first insn: 0x42d565: push 0x4be13a |
| `0x42d61d` | svc | **CONTEXT_OK** | 0x42d61d: push 0x4be13a<br>0x42d622: push 0x80000002<br>0x42d627: call dword ptr [0x4cc200] | no primitive cue; first insn: 0x42d61d: push 0x4be13a |
| `0x180092fd2` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180093159` | bdll | **CONTEXT_OK** | 0x180093159: mov edx, 0x278<br>0x18009315e: movabs rcx, 0x5f80d093cf5c1307<br>0x180093168: call 0x180185a90 | no primitive cue; first insn: 0x180093159: mov edx, 0x278 |
| `0x180093597` | bdll | **CONTEXT_OK** | 0x180093597: and al, 0xc<br>0x18009359a: jne 0x18009336c<br>0x1800935a0: mov rax, qword ptr [r12] | no primitive cue; first insn: 0x180093597: and al, 0xc |
| `0x18009370d` | bdll | **CONTEXT_OK** | 0x18009370d: mov dword ptr [rsp + 0x28], ebx<br>0x180093711: mov r15, qword ptr [rsi + 8]<br>0x180093715: mov rdx, qword ptr [rsi] | no primitive cue; first insn: 0x18009370d: mov dword ptr [rsp + 0x28], ebx |
| `0x180093bc7` | bdll | **CONTEXT_OK** | 0x180093bc7: pop r15<br>0x180093bc9: ret <br>0x180093bca: push rsi | no primitive cue; first insn: 0x180093bc7: pop r15 |
| `0x180093d78` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180094058` | bdll | **CONTEXT_OK** | 0x180094058: js 0x1800940a6<br>0x18009405a: sub edx, esp<br>0x18009405c: mov rcx, rax | no primitive cue; first insn: 0x180094058: js 0x1800940a6 |
| `0x180094705` | bdll | **CONTEXT_OK** | 0x180094705: shr rcx, 0x3c<br>0x180094709: shr r12, cl<br>0x18009470c: mov r14, rdx | no primitive cue; first insn: 0x180094705: shr rcx, 0x3c |
| `0x18009494a` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180094b39` | bdll | **CONTEXT_OK** | 0x180094b39: ror dword ptr [rax - 0x3f], 0xe9<br>0x180094b3d: cmp al, 0x4c<br>0x180094b3f: mov esi, eax | no primitive cue; first insn: 0x180094b39: ror dword ptr [rax - 0x3f], 0xe9 |
| `0x180094e63` | bdll | **CONTEXT_OK** | 0x180094e63: xlatb <br>0x180094e64: add byte ptr [rax - 0x7d], cl<br>0x180094e67: clc  | no primitive cue; first insn: 0x180094e63: xlatb  |
| `0x180094ec8` | bdll | **CONTEXT_OK** | 0x180094ec8: lea eax, [rsi + r8]<br>0x180094ecc: mov qword ptr [rbp - 0xd0], rax<br>0x180094ed3: mov r8d, eax | no primitive cue; first insn: 0x180094ec8: lea eax, [rsi + r8] |
| `0x180094f12` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180094f1b` | bdll | **CONTEXT_OK** | 0x180094f1b: outsb dx, byte ptr [rsi]<br>0x180094f1c: jno 0x180094f67<br>0x180094f1e: mov esi, edi | no primitive cue; first insn: 0x180094f1b: outsb dx, byte ptr [rsi] |
| `0x1800953fe` | bdll | **CONTEXT_OK** | 0x1800953fe: test byte ptr [rbp - 0x77], -9<br>0x180095402: mov qword ptr [rbp - 0x78], r14<br>0x180095406: mov r13, r10 | no primitive cue; first insn: 0x1800953fe: test byte ptr [rbp - 0x77], -9 |
| `0x18009545a` | bdll | **CONTEXT_OK** | 0x18009545a: ror byte ptr [rax - 0x41], 0xff | no primitive cue; first insn: 0x18009545a: ror byte ptr [rax - 0x41], 0xff |
| `0x1800954b6` | bdll | **CONTEXT_OK** | 0x1800954b6: xchg edx, eax | no primitive cue; first insn: 0x1800954b6: xchg edx, eax |
| `0x180095565` | bdll | **CONTEXT_OK** | 0x180095565: mov edx, dword ptr [rbp - 0x18]<br>0x180095568: mov qword ptr [r15], r10<br>0x18009556b: mov qword ptr [r15 + 8], rdx | no primitive cue; first insn: 0x180095565: mov edx, dword ptr [rbp - 0x18] |
| `0x1800955b8` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x18009560b` | bdll | **CONTEXT_OK** | 0x18009560b: add byte ptr [rax], al<br>0x18009560d: mov rcx, r8<br>0x180095610: mov r12, qword ptr [rbp - 0x68] | no primitive cue; first insn: 0x18009560b: add byte ptr [rax], al |
| `0x18009565e` | bdll | **CONTEXT_OK** | 0x18009565e: or rcx, rsi<br>0x180095661: mov rsi, qword ptr [rbp - 8]<br>0x180095665: or rcx, rsi | no primitive cue; first insn: 0x18009565e: or rcx, rsi |
| `0x180095a28` | bdll | **CONTEXT_OK** | 0x180095a28: ror dword ptr [rax - 0x48], 0xf9<br>0x180095a2c: frstor dword ptr [rcx] | no primitive cue; first insn: 0x180095a28: ror dword ptr [rax - 0x48], 0xf9 |
| `0x180095a69` | bdll | **CONTEXT_OK** | 0x180095a69: ret  | no primitive cue; first insn: 0x180095a69: ret  |
| `0x180095aaa` | bdll | **CONTEXT_OK** | 0x180095aaa: mov ecx, esp<br>0x180095aac: mov rdx, rsi<br>0x180095aaf: mov r8, r14 | no primitive cue; first insn: 0x180095aaa: mov ecx, esp |
| `0x180095aeb` | bdll | **CONTEXT_OK** | 0x180095aeb: mov r8, r13<br>0x180095aee: call 0x180291f30<br>0x180095af3: mov rdx, qword ptr [rsp + 0x30] | no primitive cue; first insn: 0x180095aeb: mov r8, r13 |
| `0x180095b2c` | bdll | **CONTEXT_OK** | 0x180095b2c: and al, 0x58<br>0x180095b2e: mov eax, r9d<br>0x180095b31: and eax, 0x7fff | no primitive cue; first insn: 0x180095b2c: and al, 0x58 |
| `0x180095b6d` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180095bef` | bdll | **CONTEXT_OK** | 0x180095bef: mov r9, qword ptr [r9]<br>0x180095bf2: test r9, r9<br>0x180095bf5: je 0x180095c99 | no primitive cue; first insn: 0x180095bef: mov r9, qword ptr [r9] |
| `0x180095c43` | bdll | **CONTEXT_OK** | 0x180095c43: push rdi<br>0x180095c44: xor rcx, rax<br>0x180095c47: add rdx, rcx | no primitive cue; first insn: 0x180095c43: push rdi |
| `0x180095db7` | bdll | **CONTEXT_OK** | 0x180095db7: mov eax, dword ptr [rip + 0x26293b]<br>0x180095dbd: sub r8, rax<br>0x180095dc0: call r8 | no primitive cue; first insn: 0x180095db7: mov eax, dword ptr [rip + 0x26293b] |
| `0x180095df8` | bdll | **CONTEXT_OK** | 0x180095df8: or al, 0x2f<br>0x180095dfa: add rcx, 8<br>0x180095dfe: mov r8, qword ptr [rdi + 0x18] | no primitive cue; first insn: 0x180095df8: or al, 0x2f |
| `0x180095e39` | bdll | **CONTEXT_OK** | 0x180095e39: mov r10, qword ptr [rip + 0x2628c0]<br>0x180095e40: sub r10, rax<br>0x180095e43: mov qword ptr [rsp + 0x20], r13 | no primitive cue; first insn: 0x180095e39: mov r10, qword ptr [rip + 0x2628c0] |
| `0x1800f7b80` | bdll | **CONTEXT_OK** | 0x1800f7b80: mov rax, qword ptr [rsp + 0x2b0]<br>0x1800f7b88: mov qword ptr [rsp + 0x20], rax<br>0x1800f7b8d: mov r8, qword ptr [rsp + 0x158] | no primitive cue; first insn: 0x1800f7b80: mov rax, qword ptr [rsp + 0x2b0] |
| `0x1800fd867` | bdll | **CONTEXT_OK** | 0x1800fd867: in eax, dx<br>0x1800fd868: and byte ptr [rax - 0x77], cl<br>0x1800fd86b: ror dword ptr [rax - 0x3f], 1 | no primitive cue; first insn: 0x1800fd867: in eax, dx |
| `0x180009260` | bdll | **REJECTED** | 0x180009260: push r13<br>0x180009262: push r12<br>0x180009264: push rsi | primitive ['in'] NOT in first 16 insns |
| `0x18001d460` | bdll | **CONTEXT_OK** | 0x18001d460: neg r12d<br>0x18001d463: mov r13, rbx<br>0x18001d466: mov rbx, qword ptr [rbx] | no primitive cue; first insn: 0x18001d460: neg r12d |
| `0x18001d478` | bdll | **CONTEXT_OK** | 0x18001d478: or byte ptr [r9], r14b<br>0x18001d47b: clc <br>0x18001d47c: cmp eax, 0x38df3c4f | no primitive cue; first insn: 0x18001d478: or byte ptr [r9], r14b |
| `0x18001d47f` | bdll | **CONTEXT_OK** | 0x18001d47f: fistp qword ptr [rax]<br>0x18001d481: jne 0x18001d4b1<br>0x18001d483: mov rax, qword ptr [rbp] | no primitive cue; first insn: 0x18001d47f: fistp qword ptr [rax] |
| `0x18001d481` | bdll | **CONTEXT_OK** | 0x18001d481: jne 0x18001d4b1<br>0x18001d483: mov rax, qword ptr [rbp]<br>0x18001d487: mov rcx, rbp | no primitive cue; first insn: 0x18001d481: jne 0x18001d4b1 |
| `0x18001d4a1` | bdll | **CONTEXT_OK** | 0x18001d4a1: cmovs ecx, dword ptr [rbx - 0x76b7ffbb]<br>0x18001d4a8: jmp 0x1a4565ff5<br>0x18001d4ad: cmp bh, bh | no primitive cue; first insn: 0x18001d4a1: cmovs ecx, dword ptr [rbx - 0x76b7ffbb] |
| `0x18001d4ca` | bdll | **CONTEXT_OK** | 0x18001d4ca: xlatb <br>0x18001d4cb: test rbx, rbx<br>0x18001d4ce: jne 0x18001d463 | no primitive cue; first insn: 0x18001d4ca: xlatb  |
| `0x18008f622` | bdll | **CONTEXT_OK** | 0x18008f622: movabs al, byte ptr [0xf49d5b01da8e356]<br>0x18008f62b: scasd eax, dword ptr [rdi] | no primitive cue; first insn: 0x18008f622: movabs al, byte ptr [0xf49d5b01da8e356] |
| `0x180090ba6` | bdll | **CONTEXT_OK** | 0x180090ba6: mov ebp, 0xcc6941e3<br>0x180090bab: xchg rcx, rax<br>0x180090bad: sbb byte ptr [rax], bh | no primitive cue; first insn: 0x180090ba6: mov ebp, 0xcc6941e3 |
| `0x180090c9a` | bdll | **CONTEXT_OK** | 0x180090c9a: in al, 0x41<br>0x180090c9c: and al, 0xc0<br>0x180090c9e: xor r11, r14 | no primitive cue; first insn: 0x180090c9a: in al, 0x41 |
| `0x1800964aa` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x18009a41b` | bdll | **CONTEXT_OK** | 0x18009a41b: jge 0x18009a3bd<br>0x18009a41d: setne dil<br>0x18009a421: movabs r8, 0x350bbbe9f45a8ed3 | no primitive cue; first insn: 0x18009a41b: jge 0x18009a3bd |
| `0x18009b852` | bdll | **CONTEXT_OK** | 0x18009b852: add edx, eax<br>0x18009b854: add rsi, r13<br>0x18009b857: add rsi, r9 | no primitive cue; first insn: 0x18009b852: add edx, eax |
| `0x1800b9425` | bdll | **CONTEXT_OK** | 0x1800b9425: test eax, eax<br>0x1800b9427: je 0x1800b95b6<br>0x1800b942d: mov ecx, dword ptr [rsp + 0x46c] | no primitive cue; first insn: 0x1800b9425: test eax, eax |
| `0x1800b9459` | bdll | **CONTEXT_OK** | 0x1800b9459: push rsp<br>0x1800b945a: and al, 0x38<br>0x1800b945c: mov r8, qword ptr [rsp + 0x68] | no primitive cue; first insn: 0x1800b9459: push rsp |
| `0x1800ff914` | bdll | **CONTEXT_OK** | 0x1800ff914: leave <br>0x1800ff915: mov rdx, qword ptr [rdi + 0x10]<br>0x1800ff919: movabs rax, 0x2e6729673c86ec5 | no primitive cue; first insn: 0x1800ff914: leave  |
| `0x1800ffb5e` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1800ffb72` | bdll | **CONTEXT_OK** | 0x1800ffb72: out dx, eax<br>0x1800ffb73: mov rax, qword ptr [rip + 0x1fa076]<br>0x1800ffb7a: sub rax, r13 | no primitive cue; first insn: 0x1800ffb72: out dx, eax |
| `0x1800ffb88` | bdll | **CONTEXT_OK** | 0x1800ffb88: test eax, eax<br>0x1800ffb8a: je 0x1800ffba1<br>0x1800ffb8c: mov ebp, eax | no primitive cue; first insn: 0x1800ffb88: test eax, eax |
| `0x1800ffba6` | bdll | **CONTEXT_OK** | 0x1800ffba6: mov esi, 0x48000000<br>0x1800ffbab: mov eax, dword ptr [rdi + 0x10]<br>0x1800ffbae: mov rcx, qword ptr [r14 + 0x10] | no primitive cue; first insn: 0x1800ffba6: mov esi, 0x48000000 |
| `0x1800ffbbc` | bdll | **CONTEXT_OK** | 0x1800ffbbc: imul r15, rdx<br>0x1800ffbc0: movabs r12, 0x46744102f5ccfa81<br>0x1800ffbca: xor r12, r15 | no primitive cue; first insn: 0x1800ffbbc: imul r15, rdx |
| `0x1800ffbd4` | bdll | **CONTEXT_OK** | 0x1800ffbd4: mov eax, dword ptr [rax]<br>0x1800ffbd6: lea r9, [r15 + r8]<br>0x1800ffbda: xor r10d, r10d | no primitive cue; first insn: 0x1800ffbd4: mov eax, dword ptr [rax] |
| `0x1800ffbec` | bdll | **CONTEXT_OK** | 0x1800ffbec: xlatb <br>0x1800ffbed: add byte ptr [rcx + rcx*4 + 8], cl<br>0x1800ffbf1: add rcx, 8 | no primitive cue; first insn: 0x1800ffbec: xlatb  |
| `0x1800ffc00` | bdll | **CONTEXT_OK** | 0x1800ffc00: test r15, r15<br>0x1800ffc03: je 0x1800ffb8e<br>0x1800ffc05: mov rcx, qword ptr [rip + 0x1f9fe4] | no primitive cue; first insn: 0x1800ffc00: test r15, r15 |
| `0x1800ffc16` | bdll | **CONTEXT_OK** | 0x1800ffc16: sub al, 0xdd<br>0x1800ffc18: add byte ptr [rax], al<br>0x1800ffc1a: add byte ptr [rax], al | no primitive cue; first insn: 0x1800ffc16: sub al, 0xdd |
| `0x1800ffda4` | bdll | **CONTEXT_OK** | 0x1800ffda4: and al, 8<br>0x1800ffda7: jbe 0x1801003f6<br>0x1800ffdad: mov rsi, rdx | no primitive cue; first insn: 0x1800ffda4: and al, 8 |
| `0x1800ffdbe` | bdll | **CONTEXT_OK** | 0x1800ffdbe: imul ecx, ebp<br>0x1800ffdc1: xor rcx, r14<br>0x1800ffdc4: mov r12, rax | no primitive cue; first insn: 0x1800ffdbe: imul ecx, ebp |
| `0x1800ffdf6` | bdll | **CONTEXT_OK** | 0x1800ffdf6: add byte ptr [rax], al<br>0x1800ffdf8: mov r11, qword ptr [r8]<br>0x1800ffdfb: mov rbp, r11 | no primitive cue; first insn: 0x1800ffdf6: add byte ptr [rax], al |
| `0x1800ffe0e` | bdll | **CONTEXT_OK** | 0x1800ffe0e: imul rbp, r13<br>0x1800ffe12: mov rdi, r11<br>0x1800ffe15: imul rdi, r13 | no primitive cue; first insn: 0x1800ffe0e: imul rbp, r13 |
| `0x1800ffe36` | bdll | **CONTEXT_OK** | 0x1800ffe36: xor esi, esi<br>0x1800ffe38: add rsi, rbp<br>0x1800ffe3b: setb r14b | no primitive cue; first insn: 0x1800ffe36: xor esi, esi |
| `0x1801003ac` | bdll | **CONTEXT_OK** | 0x1801003ac: adc rbx, r14<br>0x1801003af: add r9, r15<br>0x1801003b2: add rsi, qword ptr [rsp + 0x10] | no primitive cue; first insn: 0x1801003ac: adc rbx, r14 |
| `0x180100444` | bdll | **CONTEXT_OK** | 0x180100444: jmp 0x18010048f<br>0x180100446: shr ebp, cl<br>0x180100448: and rdi, r14 | no primitive cue; first insn: 0x180100444: jmp 0x18010048f |
| `0x1800160c4` | bdll | **REJECTED** | 0x1800160c4: lea rcx, [rip + 0x2ee59b]<br>0x1800160cb: mov rdx, rsi<br>0x1800160ce: call rax | primitive ['in'] NOT in first 16 insns |
| `0x1800160ea` | bdll | **VERIFIED** | 0x1800160ea: lea rcx, [rip + 0x2ee51b]<br>0x1800160f1: mov rdx, rsi<br>0x1800160f4: call rax | LEA rip-relative present as first insn: 0x1800160ea: lea rcx, [rip + 0x2ee51b] |
| `0x180057014` | bdll | **REJECTED** | 0x180057014: mov qword ptr [rbp - 0x20], rcx<br>0x180057018: mov rcx, qword ptr [r12 + 0x50]<br>0x18005701d: mov qword ptr [rbp - 0x50], rcx | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800c88b8` | bdll | **REJECTED** | 0x1800c88b8: cmp eax, 0xf9d82df5<br>0x1800c88bd: jae 0x1800c890c<br>0x1800c88bf: imul eax, ecx | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800c88da` | bdll | **REJECTED** | 0x1800c88da: add byte ptr [rax], al<br>0x1800c88dc: shr r9, 9<br>0x1800c88e0: movabs r10, 0xbe332905809d21f6 | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800c8981` | bdll | **REJECTED** | 0x1800c8981: mov ebp, esp<br>0x1800c8983: sub rsp, 0x158<br>0x1800c898a: mov rcx, qword ptr [r12 + 0xc0] | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800deb09` | bdll | **REJECTED** | 0x1800deb09: xor r11, rdi<br>0x1800deb0c: movabs rcx, 0xc25bb3cea8c12fd0<br>0x1800deb16: xor edi, edi | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800deb60` | bdll | **REJECTED** | 0x1800deb60: popfq <br>0x1800deb61: jo 0x1800deb62 | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800dec55` | bdll | **REJECTED** | 0x1800dec55: mov cs, esi<br>0x1800dec57: mov r11, r10<br>0x1800dec5a: xor r11, rdi | primitive ['cpuid'] NOT in first 16 insns |
| `0x1800c8991` | bdll | **REJECTED** | 0x1800c8991: add byte ptr [rax - 0x77], cl<br>0x1800c8994: loopne 0x1800c89e4<br>0x1800c8997: mov ecx, dword ptr [rsp + 0xf0] | primitive ['cpuid'] NOT in first 16 insns |
| `0x18022b980` | bdll | **VERIFIED** | 0x18022b980: mov qword ptr [rsp + 0x10], rbx<br>0x18022b985: mov qword ptr [rsp + 0x18], rbp<br>0x18022b98a: mov qword ptr [rsp + 0x20], rsi | primitive ['cpuid'] present: 0x18022b998: cpuid  |
| `0x18022b996` | bdll | **VERIFIED** | 0x18022b996: xor ecx, ecx<br>0x18022b998: cpuid <br>0x18022b99a: xor ecx, 0x6c65746e | primitive ['cpuid'] present: 0x18022b998: cpuid  |
| `0x18022b998` | bdll | **VERIFIED** | 0x18022b998: cpuid <br>0x18022b99a: xor ecx, 0x6c65746e<br>0x18022b9a0: xor edx, 0x49656e69 | primitive ['cpuid'] present: 0x18022b998: cpuid  |
| `0x18022b99a` | bdll | **VERIFIED** | 0x18022b99a: xor ecx, 0x6c65746e<br>0x18022b9a0: xor edx, 0x49656e69<br>0x18022b9a6: or edx, ecx | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9a0` | bdll | **VERIFIED** | 0x18022b9a0: xor edx, 0x49656e69<br>0x18022b9a6: or edx, ecx<br>0x18022b9a8: mov ebp, eax | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9a6` | bdll | **VERIFIED** | 0x18022b9a6: or edx, ecx<br>0x18022b9a8: mov ebp, eax<br>0x18022b9aa: mov eax, 1 | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9a8` | bdll | **VERIFIED** | 0x18022b9a8: mov ebp, eax<br>0x18022b9aa: mov eax, 1<br>0x18022b9af: xor ebx, 0x756e6547 | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9aa` | bdll | **VERIFIED** | 0x18022b9aa: mov eax, 1<br>0x18022b9af: xor ebx, 0x756e6547<br>0x18022b9b5: or edx, ebx | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9af` | bdll | **VERIFIED** | 0x18022b9af: xor ebx, 0x756e6547<br>0x18022b9b5: or edx, ebx<br>0x18022b9b7: lea ecx, [rax - 1] | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9b5` | bdll | **VERIFIED** | 0x18022b9b5: or edx, ebx<br>0x18022b9b7: lea ecx, [rax - 1]<br>0x18022b9ba: cpuid  | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9b7` | bdll | **VERIFIED** | 0x18022b9b7: lea ecx, [rax - 1]<br>0x18022b9ba: cpuid <br>0x18022b9bc: mov edi, ecx | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9ba` | bdll | **VERIFIED** | 0x18022b9ba: cpuid <br>0x18022b9bc: mov edi, ecx<br>0x18022b9be: jne 0x18022ba1e | primitive ['cpuid'] present: 0x18022b9ba: cpuid  |
| `0x18022b9bc` | bdll | **REJECTED** | 0x18022b9bc: mov edi, ecx<br>0x18022b9be: jne 0x18022ba1e<br>0x18022b9c0: and eax, 0xfff3ff0 | primitive ['cpuid'] NOT in first 16 insns |
| `0x18022b9c0` | bdll | **REJECTED** | 0x18022b9c0: and eax, 0xfff3ff0<br>0x18022b9c5: mov qword ptr [rip + 0xde650], 0x8000<br>0x18022b9d0: mov qword ptr [rip + 0xde64d], 0xffffffffffffffff | primitive ['cpuid'] NOT in first 16 insns |
| `0x18022b9c5` | bdll | **REJECTED** | 0x18022b9c5: mov qword ptr [rip + 0xde650], 0x8000<br>0x18022b9d0: mov qword ptr [rip + 0xde64d], 0xffffffffffffffff<br>0x18022b9db: cmp eax, 0x106c0 | primitive ['cpuid'] NOT in first 16 insns |
| `0x18022ba3a` | bdll | **VERIFIED** | 0x18022ba3a: xor ecx, ecx<br>0x18022ba3c: cpuid <br>0x18022ba3e: mov esi, edx | primitive ['cpuid'] present: 0x18022ba3c: cpuid  |
| `0x18022ba3c` | bdll | **VERIFIED** | 0x18022ba3c: cpuid <br>0x18022ba3e: mov esi, edx<br>0x18022ba40: mov r9d, ebx | primitive ['cpuid'] present: 0x18022ba3c: cpuid  |
| `0x18022ba3e` | bdll | **VERIFIED** | 0x18022ba3e: mov esi, edx<br>0x18022ba40: mov r9d, ebx<br>0x18022ba43: bt ebx, 9 | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba40` | bdll | **VERIFIED** | 0x18022ba40: mov r9d, ebx<br>0x18022ba43: bt ebx, 9<br>0x18022ba47: jae 0x18022ba54 | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba43` | bdll | **VERIFIED** | 0x18022ba43: bt ebx, 9<br>0x18022ba47: jae 0x18022ba54<br>0x18022ba49: or r8d, 2 | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba47` | bdll | **VERIFIED** | 0x18022ba47: jae 0x18022ba54<br>0x18022ba49: or r8d, 2<br>0x18022ba4d: mov dword ptr [rip + 0xde780], r8d | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba59` | bdll | **VERIFIED** | 0x18022ba59: mov eax, 7<br>0x18022ba5e: lea ecx, [rax - 6]<br>0x18022ba61: cpuid  | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba5e` | bdll | **VERIFIED** | 0x18022ba5e: lea ecx, [rax - 6]<br>0x18022ba61: cpuid <br>0x18022ba63: mov r10d, edx | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba61` | bdll | **VERIFIED** | 0x18022ba61: cpuid <br>0x18022ba63: mov r10d, edx<br>0x18022ba66: mov eax, 0x24 | primitive ['cpuid'] present: 0x18022ba61: cpuid  |
| `0x18022ba66` | bdll | **VERIFIED** | 0x18022ba66: mov eax, 0x24<br>0x18022ba6b: cmp ebp, eax<br>0x18022ba6d: jl 0x18022ba76 | primitive ['cpuid'] present: 0x18022ba71: cpuid  |
| `0x18022ba71` | bdll | **VERIFIED** | 0x18022ba71: cpuid <br>0x18022ba73: mov r11d, ebx<br>0x18022ba76: mov rax, qword ptr [rip + 0xde593] | primitive ['cpuid'] present: 0x18022ba71: cpuid  |
| `0x1802339d5` | bdll | **VERIFIED** | 0x1802339d5: cpuid <br>0x1802339d7: xor r12d, r12d<br>0x1802339da: movaps xmmword ptr [rbp + 0x320], xmm0 | primitive ['cpuid'] present: 0x1802339d5: cpuid  |
| `0x180233a0f` | bdll | **VERIFIED** | 0x180233a0f: cpuid <br>0x180233a11: mov dword ptr [rsp + 0x40], eax<br>0x180233a15: mov dword ptr [rsp + 0x44], ebx | primitive ['cpuid'] present: 0x180233a0f: cpuid  |
| `0x180233a2e` | bdll | **VERIFIED** | 0x180233a2e: cpuid <br>0x180233a30: mov r8d, ebx<br>0x180233a33: mov dword ptr [rsp + 0x40], eax | primitive ['cpuid'] present: 0x180233a2e: cpuid  |

_(…+224 more; truncated for readability)_

## DETECTION_driver_blacklist.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x1800fe580` | bdll | **CONTEXT_OK** | 0x1800fe580: call r8<br>0x1800fe583: mov qword ptr [rsi + 8], rdi<br>0x1800fe587: mov qword ptr [rsi + 0x10], r14 | no primitive cue; first insn: 0x1800fe580: call r8 |
| `0x180095efc` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1800fe5d8` | bdll | **CONTEXT_OK** | 0x1800fe5d8: pop r13<br>0x1800fe5da: pop r14<br>0x1800fe5dc: pop r15 | no primitive cue; first insn: 0x1800fe5d8: pop r13 |
| `0x180095512` | bdll | **CONTEXT_OK** | 0x180095512: mov r9, rdi<br>0x180095515: and rcx, rdi<br>0x180095518: mov rdi, rbx | no primitive cue; first insn: 0x180095512: mov r9, rdi |
| `0x1800fe825` | bdll | **CONTEXT_OK** | 0x1800fe825: imul r9, r8<br>0x1800fe829: xor r9, rdx<br>0x1800fe82c: xor ecx, ecx | no primitive cue; first insn: 0x1800fe825: imul r9, r8 |
| `0x1800fe83d` | bdll | **CONTEXT_OK** | 0x1800fe83d: mov ebx, dword ptr [rsi + 0x10]<br>0x1800fe840: lea r11, [r11 + rcx*8]<br>0x1800fe844: cmove r10, r11 | no primitive cue; first insn: 0x1800fe83d: mov ebx, dword ptr [rsi + 0x10] |
| `0x1800fea25` | bdll | **CONTEXT_OK** | 0x1800fea25: xor edx, eax<br>0x1800fea27: movabs rax, 0xea9d0881a785429a<br>0x1800fea31: imul rax, r14 | no primitive cue; first insn: 0x1800fea25: xor edx, eax |
| `0x180095bae` | bdll | **CONTEXT_OK** | 0x180095bae: pop r15<br>0x180095bb0: jmp 0x180291f30<br>0x180095bb5: int3  | no primitive cue; first insn: 0x180095bae: pop r15 |
| `0x1800fea92` | bdll | **CONTEXT_OK** | 0x1800fea92: push rdi<br>0x1800fea93: push rbx<br>0x1800fea94: mov r8, rcx | no primitive cue; first insn: 0x1800fea92: push rdi |
| `0x1800febe3` | bdll | **CONTEXT_OK** | 0x1800febe3: xor dword ptr [rbx], edx<br>0x1800febe5: mov ebx, 0x4994d049<br>0x1800febea: mov eax, ecx | no primitive cue; first insn: 0x1800febe3: xor dword ptr [rbx], edx |
| `0x1800febed` | bdll | **CONTEXT_OK** | 0x1800febed: imul eax, eax<br>0x1800febf0: mov r13, r8<br>0x1800febf3: shr r13, 0x20 | no primitive cue; first insn: 0x1800febed: imul eax, eax |
| `0x1800fec87` | bdll | **CONTEXT_OK** | 0x1800fec87: lodsb al, byte ptr [rsi]<br>0x1800fec88: add dword ptr [rsi], ecx<br>0x1800fec8a: xor r14, rax | no primitive cue; first insn: 0x1800fec87: lodsb al, byte ptr [rsi] |
| `0x1800fef0b` | bdll | **CONTEXT_OK** | 0x1800fef0b: pop r12<br>0x1800fef0d: pop r13<br>0x1800fef0f: pop r14 | no primitive cue; first insn: 0x1800fef0b: pop r12 |
| `0x1800fef4c` | bdll | **CONTEXT_OK** | 0x1800fef4c: rcl byte ptr [r12 + rcx*2 + 0x4dc2af0f]<br>0x1800fef54: mov esp, eax<br>0x1800fef56: shr r12, 0x20 | no primitive cue; first insn: 0x1800fef4c: rcl byte ptr [r12 + rcx*2 + 0x4dc2af0f] |
| `0x1800fef52` | bdll | **CONTEXT_OK** | 0x1800fef52: ret 0x894d | no primitive cue; first insn: 0x1800fef52: ret 0x894d |
| `0x1800fef6e` | bdll | **CONTEXT_OK** | 0x1800fef6e: shl r15, 0x32<br>0x1800fef72: or r15, rax<br>0x1800fef75: imul r13d, r12d, 0xc98208b2 | no primitive cue; first insn: 0x1800fef6e: shl r15, 0x32 |
| `0x1800956b1` | bdll | **CONTEXT_OK** | 0x1800956b1: add rax, r13<br>0x1800956b4: neg r13<br>0x1800956b7: mov rsi, qword ptr [rbp - 0x20] | no primitive cue; first insn: 0x1800956b1: add rax, r13 |
| `0x1800fef7e` | bdll | **CONTEXT_OK** | 0x1800fef7e: cmc <br>0x1800fef7f: mov dword ptr [rsi], edi<br>0x1800fef81: mov ebp, dword ptr [rbx + 0x248c8d48] | no primitive cue; first insn: 0x1800fef7e: cmc  |
| `0x1800fefc3` | bdll | **CONTEXT_OK** | 0x1800fefc3: mov eax, esi<br>0x1800fefc5: call 0x1802925d0<br>0x1800fefca: cmp rbx, r15 | no primitive cue; first insn: 0x1800fefc3: mov eax, esi |
| `0x1800fefd2` | bdll | **CONTEXT_OK** | 0x1800fefd2: je 0x1800ff01f<br>0x1800fefd4: cmp rsi, r15<br>0x1800fefd7: je 0x1800ff070 | no primitive cue; first insn: 0x1800fefd2: je 0x1800ff01f |
| `0x1800fefe8` | bdll | **CONTEXT_OK** | 0x1800fefe8: in eax, dx<br>0x1800fefe9: je 0x1800ff014<br>0x1800fefeb: mov rax, qword ptr [rbx + 0x10] | no primitive cue; first insn: 0x1800fefe8: in eax, dx |
| `0x180095d76` | bdll | **CONTEXT_OK** | 0x180095d76: xor byte ptr [rbp + 0xf], cl<br>0x180095d79: int1 <br>0x180095d7b: cmp rdx, rcx | no primitive cue; first insn: 0x180095d76: xor byte ptr [rbp + 0xf], cl |
| `0x1800feff2` | bdll | **CONTEXT_OK** | 0x1800feff2: imul rcx, rdi<br>0x1800feff6: movabs rdx, 0xeeebfd50a3e8c76b<br>0x1800ff000: xor rcx, rdx | no primitive cue; first insn: 0x1800feff2: imul rcx, rdi |
| `0x1800ff2e1` | bdll | **CONTEXT_OK** | 0x1800ff2e1: and al, 0x40<br>0x1800ff2e3: je 0x1800ff38c<br>0x1800ff2e9: movabs rax, 0xeef68b6fcff0f306 | no primitive cue; first insn: 0x1800ff2e1: and al, 0x40 |
| `0x1800ff332` | bdll | **CONTEXT_OK** | 0x1800ff332: adc eax, 0x1fa851<br>0x1800ff337: sub r10, rax<br>0x1800ff33a: mov qword ptr [rsp + 0x58], r10 | no primitive cue; first insn: 0x1800ff332: adc eax, 0x1fa851 |
| `0x1800ff346` | bdll | **CONTEXT_OK** | 0x1800ff346: dec dword ptr [rcx - 9]<br>0x1800ff349: fisttp word ptr [rcx + rcx*4 + 0x4c]<br>0x1800ff34d: and al, 0x60 | no primitive cue; first insn: 0x1800ff346: dec dword ptr [rcx - 9] |
| `0x1800ff393` | bdll | **REJECTED** | 0x1800ff393: add byte ptr [r8 - 0x75], r9b<br>0x1800ff397: insb byte ptr [rdi], dx<br>0x1800ff398: and al, 0x38 | primitive ['in'] NOT in first 16 insns |
| `0x180095ebb` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1800fef7a` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1800ff5a6` | bdll | **CONTEXT_OK** | 0x1800ff5a6: sahf <br>0x1800ff5a7: in al, 0x9a<br>0x1800ff5a9: stc  | no primitive cue; first insn: 0x1800ff5a6: sahf  |
| `0x1800ff5b6` | bdll | **CONTEXT_OK** | 0x1800ff5b6: sub esi, dword ptr [rax + 0x5c]<br>0x1800ff5b9: int1 <br>0x1800ff5ba: imul rax, r15 | no primitive cue; first insn: 0x1800ff5b6: sub esi, dword ptr [rax + 0x5c] |
| `0x1800fe5fd` | bdll | **CONTEXT_OK** | 0x1800fe5fd: ret <br>0x1800fe5fe: push r14<br>0x1800fe600: push rsi | no primitive cue; first insn: 0x1800fe5fd: ret  |
| `0x1800fe781` | bdll | **CONTEXT_OK** | 0x1800fe781: or r8, qword ptr [rsp + 0x70]<br>0x1800fe786: movabs rax, 0x94d049bb133111eb<br>0x1800fe790: mov rdx, r8 | no primitive cue; first insn: 0x1800fe781: or r8, qword ptr [rsp + 0x70] |
| `0x1800fe7a7` | bdll | **CONTEXT_OK** | 0x1800fe7a7: out dx, eax<br>0x1800fe7a8: xor rdi, rdx<br>0x1800fe7ab: imul rdi, rax | no primitive cue; first insn: 0x1800fe7a7: out dx, eax |
| `0x1800fe7dc` | bdll | **CONTEXT_OK** | 0x1800fe7dc: adc bh, cl<br>0x1800fe7de: imul rax, rdi<br>0x1800fe7e2: mov r9, qword ptr [rip + 0x1fb36f] | no primitive cue; first insn: 0x1800fe7dc: adc bh, cl |
| `0x1800fe800` | bdll | **CONTEXT_OK** | 0x1800fe800: sub dword ptr [rsi - 0x78f4aad], ecx<br>0x1800fe806: movabs rdx, 0x7ddd704d229d26ee<br>0x1800fe810: mov rcx, r14 | no primitive cue; first insn: 0x1800fe800: sub dword ptr [rsi - 0x78f4aad], ecx |
| `0x1800fe99c` | bdll | **CONTEXT_OK** | 0x1800fe99c: mov edx, dword ptr [rsi + 0x10]<br>0x1800fe99f: cmove r8, qword ptr [rdx + rcx*8]<br>0x1800fe9a4: mov qword ptr [rdx + rcx*8], r8 | no primitive cue; first insn: 0x1800fe99c: mov edx, dword ptr [rsi + 0x10] |
| `0x1800fecd7` | bdll | **CONTEXT_OK** | 0x1800fecd7: shr dword ptr [rax + 0x49], 0xf<br>0x1800fecdb: scasd eax, dword ptr [rdi] | no primitive cue; first insn: 0x1800fecd7: shr dword ptr [rax + 0x49], 0xf |
| `0x1800fedf1` | bdll | **CONTEXT_OK** | 0x1800fedf1: cmp al, 0x6e<br>0x1800fedf3: imul rcx, r13<br>0x1800fedf7: movabs rax, 0x22c650885e62772 | no primitive cue; first insn: 0x1800fedf1: cmp al, 0x6e |
| `0x1800fee1e` | bdll | **CONTEXT_OK** | 0x1800fee1e: enter -0x46b8, -0x1d<br>0x1800fee22: setae byte ptr [rsi]<br>0x1800fee25: adc al, 0x6e | no primitive cue; first insn: 0x1800fee1e: enter -0x46b8, -0x1d |
| `0x1800feb16` | bdll | **CONTEXT_OK** | 0x1800feb16: test eax, eax<br>0x1800feb18: je 0x1800feb09<br>0x1800feb1a: imul ecx, r10d, 0x69 | no primitive cue; first insn: 0x1800feb16: test eax, eax |
| `0x1800fec3a` | bdll | **CONTEXT_OK** | 0x1800fec3a: imul eax, ebp, 0xc960748<br>0x1800fec40: xor eax, 0xbee3cc0c<br>0x1800fec45: jmp 0x1800fef03 | no primitive cue; first insn: 0x1800fec3a: imul eax, ebp, 0xc960748 |

## DETECTION_file_path_blacklist.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14042e4c8` | driver | **CONTEXT_OK** | 0x14042e4c8: mov eax, 0x2e5d99c0<br>0x14042e4cd: pushfq <br>0x14042e4ce: test eax, 0x4894955 | no primitive cue; first insn: 0x14042e4c8: mov eax, 0x2e5d99c0 |
| `0x14042e4d8` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x14046ace8` | driver | **CONTEXT_OK** | 0x14046ace8: lodsb al, byte ptr [rsi]<br>0x14046ace9: and al, 0xa0<br>0x14046aceb: add dword ptr [rax], eax | no primitive cue; first insn: 0x14046ace8: lodsb al, byte ptr [rsi] |
| `0x14046b040` | driver | **CONTEXT_OK** | 0x14046b040: push rax<br>0x14046b041: add cl, byte ptr [rcx - 0x75]<br>0x14046b044: lodsb al, byte ptr [rsi] | no primitive cue; first insn: 0x14046b040: push rax |
| `0x140448b18` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x140448b38` | driver | **CONTEXT_OK** | 0x140448b38: and al, 8<br>0x140448b3a: lea rsp, [rsp - 0x1c0]<br>0x140448b42: call 0x14038d063 | no primitive cue; first insn: 0x140448b38: and al, 8 |
| `0x140448bb8` | driver | **CONTEXT_OK** | 0x140448bb8: mov ebp, dword ptr [rsp + 0x1a8]<br>0x140448bbf: mov rax, qword ptr [r12 + 0x198]<br>0x140448bc7: mov rbx, qword ptr [r12 + 0x1a0] | no primitive cue; first insn: 0x140448bb8: mov ebp, dword ptr [rsp + 0x1a8] |
| `0x180304524` | bdll | **VERIFIED** | 0x180304524: add byte ptr [ecx], ah<br>0x180304528: insd dword ptr [rdi], dx<br>0x180304529: add byte ptr [rbp], ah | UTF-16LE wide string L'game.bin' present at VA window |
| `0x180304542` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180304562` | bdll | **VERIFIED** | 0x180304562: jo 0x180304564<br>0x180304564: push 0x73007900<br>0x180304569: add byte ptr [rax], bh | UTF-16LE wide string L'physxupdateloader.dll' present at VA window |
| `0x18030458e` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1803045a6` | bdll | **VERIFIED** | 0x1803045a6: outsb dx, byte ptr [rsi]<br>0x1803045a7: add byte ptr [rax + rax + 0x64], dh<br>0x1803045ab: add byte ptr [rax + rax + 0x6c], ch | UTF-16LE wide string L'ntdll.dll' present at VA window |
| `0x18030460c` | bdll | **VERIFIED** | 0x18030460c: add byte ptr fs:[rsi], ch<br>0x180304610: jae 0x180304612 | UTF-16LE wide string L'dnsapi.dll' present at VA window |
| `0x180304622` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180304652` | bdll | **VERIFIED** | 0x180304652: imul eax, dword ptr [rax], 0x6d006d<br>0x180304658: xor eax, dword ptr [rax]<br>0x18030465a: xor al, byte ptr [rax] | UTF-16LE wide string L'imm32.dll' present at VA window |
| `0x180304666` | bdll | **VERIFIED** | 0x180304666: ja 0x180304668<br>0x180304668: jae 0x18030466a<br>0x18030466a: xor al, byte ptr [rax] | UTF-16LE wide string L'ws2_32.dll' present at VA window |
| `0x18030479c` | bdll | **VERIFIED** | 0x18030479c: add byte ptr [r11], r12b<br>0x1803047a0: push rbx<br>0x1803047a1: add byte ptr [rsi], dh | UTF-16LE wide string L'McSvHost.exe' present at VA window |
| `0x1803047b6` | bdll | **VERIFIED** | 0x1803047b6: add byte ptr [r11], r14b<br>0x1803047ba: add byte ptr [r8], r14b<br>0x1803047be: add byte ptr gs:[rsi], ch | UTF-16LE wide string L'MsMpeng.exe' present at VA window |
| `0x1803047ce` | bdll | **VERIFIED** | 0x1803047ce: add byte ptr [r11], dl<br>0x1803047d2: add byte ptr [rcx], r12b<br>0x1803047d6: insb byte ptr [rdi], dx | UTF-16LE wide string L'CSFalconService.exe' present at VA window |
| `0x1803048bc` | bdll | **CONTEXT_OK** | 0x1803048bc: pop rsp<br>0x1803048bd: add byte ptr [rax + rax + 0x3f], bl<br>0x1803048c1: add byte ptr [rax + rax + 0x47], bl | no primitive cue; first insn: 0x1803048bc: pop rsp |
| `0x18030463c` | bdll | **VERIFIED** | 0x18030463c: jne 0x18030463e<br>0x18030463e: jae 0x180304640<br>0x180304640: add byte ptr gs:[rdx], dh | UTF-16LE wide string L'user32.dll' present at VA window |
| `0x1803045f6` | bdll | **VERIFIED** | 0x1803045f6: jae 0x1803045f8 | UTF-16LE wide string L'scrobj.dll' present at VA window |
| `0x1803045ba` | bdll | **VERIFIED** | 0x1803045ba: pop rsp<br>0x1803045bb: add byte ptr [rbp], ch<br>0x1803045be: jae 0x1803045c0 | UTF-16LE wide string L'\\mswsock.dll' present at VA window |
| `0x180304966` | bdll | **VERIFIED** | 0x180304966: push rbx<br>0x180304967: add byte ptr [rcx], bh<br>0x18030496a: jae 0x18030496c | UTF-16LE wide string L'System32' present at VA window |
| `0x1802f1f10` | bdll | **VERIFIED** | 0x1802f1f10: pop rdi<br>0x1802f1f11: add byte ptr [rax], dl<br>0x1802f1f14: push rdx | UTF-16LE wide string L'_PRE.exe' present at VA window |
| `0x14031de9c` | driver | **VERIFIED** | 0x14031de9c: push rsp<br>0x14031de9f: push r10<br>0x14031dea2: push rbx | ASCII string 'FLTMGR.SYS' present at VA window (narrow match) |
| `0x1403802c0` | driver | **VERIFIED** | 0x1403802c0: add byte ptr [r9], r12b<br>0x1403802c4: jae 0x1403802c6<br>0x1403802c6: jns 0x1403802c8 | UTF-16LE wide string L'EasyAntiCheat_EOS.sys' present at VA window |
| `0x1402fcdf0` | driver | **REJECTED** | 0x1402fcdf0: pop rsp<br>0x1402fcdf1: add byte ptr [rdi], bh<br>0x1402fcdf3: add byte ptr [rdi], bh | primitive ['in'] NOT in first 16 insns |

## DETECTION_hardware_fingerprint.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x1402720e0` | driver | **VERIFIED** | 0x1402720e0: sub rsp, 0x18<br>0x1402720e4: mov r8d, dword ptr [rip + 0xb7185]<br>0x1402720eb: xor r11b, r11b | primitive ['cpuid', 'in'] present: 0x140272109: cpuid  |
| `0x14038771e` | driver | **VERIFIED** | 0x14038771e: cpuid <br>0x140387720: xchg rbx, r8<br>0x140387723: sidt [r9] | primitive ['cpuid', 'in'] present: 0x14038771e: cpuid  |
| `0x180309f85` | bdll | **CONTEXT_OK** | 0x180309f85: jo 0x180309f90 | no primitive cue; first insn: 0x180309f85: jo 0x180309f90 |
| `0x18030a013` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1400c5bdf` | driver | **REJECTED** | 0x1400c5bdf: mov qword ptr [r12], r9<br>0x1400c5be3: or r11b, byte ptr [rbp - 2]<br>0x1400c5be7: or bl, r14b | primitive ['cpuid'] NOT in first 16 insns |
| `0x80000005` | unknown | **NOT_A_VA** | _(no decode)_ | 0x80000005 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1400c5fd4` | driver | **REJECTED** | 0x1400c5fd4: scasd eax, dword ptr [rdi]<br>0x1400c5fd5: cld <br>0x1400c5fd6: mov rax, qword ptr [rip + 0x254063] | primitive ['cpuid'] NOT in first 16 insns |
| `0x1400c5ff2` | driver | **CONTEXT_OK** | 0x1400c5ff2: mov edi, 0x418d037f<br>0x1400c5ff7: xor edi, 0x6ffd7d4a<br>0x1400c5ffd: imul edx, r12d, 0x70a95cc8 | no primitive cue; first insn: 0x1400c5ff2: mov edi, 0x418d037f |
| `0x1400c6086` | driver | **CONTEXT_OK** | 0x1400c6086: scasd eax, dword ptr [rdi]<br>0x1400c6087: hlt <br>0x1400c6088: mov r12d, r15d | no primitive cue; first insn: 0x1400c6086: scasd eax, dword ptr [rdi] |
| `0x80000000` | unknown | **NOT_A_VA** | _(no decode)_ | 0x80000000 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1400c6096` | driver | **CONTEXT_OK** | 0x1400c6096: mov ecx, r8d<br>0x1400c6099: shl r13d, cl<br>0x1400c609c: xor r13d, r12d | no primitive cue; first insn: 0x1400c6096: mov ecx, r8d |
| `0x80000001` | unknown | **NOT_A_VA** | _(no decode)_ | 0x80000001 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1400c60d2` | driver | **CONTEXT_OK** | 0x1400c60d2: out 0x45, eax<br>0x1400c60d4: or edi, ebp<br>0x1400c60d6: mov rcx, qword ptr [rsp + 0x68] | no primitive cue; first insn: 0x1400c60d2: out 0x45, eax |
| `0x1400c6112` | driver | **CONTEXT_OK** | 0x1400c6112: and al, 0x58<br>0x1400c6114: lea rsi, [rsp + 0x76]<br>0x1400c6119: mov qword ptr [rsp + 0x50], rsi | no primitive cue; first insn: 0x1400c6112: and al, 0x58 |
| `0x14011f5b0` | driver | **CONTEXT_OK** | 0x14011f5b0: mov edx, dword ptr [rbx]<br>0x14011f5b2: mov rcx, qword ptr [rsp + 0x588]<br>0x14011f5ba: mov r8, qword ptr [rsp + 0x3a0] | no primitive cue; first insn: 0x14011f5b0: mov edx, dword ptr [rbx] |
| `0x14011f5d2` | driver | **CONTEXT_OK** | 0x14011f5d2: mov rcx, qword ptr [rsp + 0x578]<br>0x14011f5da: mov r8, r12<br>0x14011f5dd: call 0x14027be40 | no primitive cue; first insn: 0x14011f5d2: mov rcx, qword ptr [rsp + 0x578] |
| `0x14011f654` | driver | **CONTEXT_OK** | 0x14011f654: and al, 0x20<br>0x14011f656: add dword ptr [rax], eax<br>0x14011f658: add al, ch | no primitive cue; first insn: 0x14011f654: and al, 0x20 |
| `0x14011f679` | driver | **CONTEXT_OK** | 0x14011f679: add byte ptr [rcx + 0x3612acf9], al<br>0x14011f67f: and ecx, dword ptr [rdi]<br>0x14011f681: test dword ptr [rbx], esp | no primitive cue; first insn: 0x14011f679: add byte ptr [rcx + 0x3612acf9], al |
| `0x1402d95d7` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1402d9632` | driver | **CONTEXT_OK** | 0x1402d9632: out 0x9e, eax<br>0x1402d9634: scasd eax, dword ptr [rdi]<br>0x1402d9635: add edx, edx | no primitive cue; first insn: 0x1402d9632: out 0x9e, eax |
| `0x1402d9640` | driver | **CONTEXT_OK** | 0x1402d9640: xchg edi, eax | no primitive cue; first insn: 0x1402d9640: xchg edi, eax |
| `0x1809d1896` | bdll | **REJECTED** | 0x1809d1896: cmp edi, ecx<br>0x1809d1898: mov ecx, 0<br>0x1809d189d: sete cl | primitive ['cpuid'] NOT in first 16 insns |
| `0x1809d17c6` | bdll | **REJECTED** | 0x1809d17c6: fisttp word ptr [rax - 0x48]<br>0x1809d17c9: pop rbx<br>0x1809d17cc: xlatb  | primitive ['cpuid'] NOT in first 16 insns |
| `0x1809d1801` | bdll | **REJECTED** | 0x1809d1801: push sp<br>0x1809d1803: mov rdx, r8<br>0x1809d1806: mov qword ptr [rbp - 0x150], r8 | primitive ['cpuid'] NOT in first 16 insns |
| `0x1809d181b` | bdll | **REJECTED** | 0x1809d181b: mov r15, rdx<br>0x1809d181e: shr r15, 0x20<br>0x1809d1822: shr r15, cl | primitive ['cpuid'] NOT in first 16 insns |
| `0x1809d1835` | bdll | **REJECTED** | 0x1809d1835: imul r15, rsi<br>0x1809d1839: xor r15, rax<br>0x1809d183c: mov rsi, rax | primitive ['cpuid'] NOT in first 16 insns |
| `0x1809d1881` | bdll | **REJECTED** | 0x1809d1881: imul r15, rdx<br>0x1809d1885: and al, r9b<br>0x1809d1888: xor r15, rsi | primitive ['cpuid'] NOT in first 16 insns |
| `0x180664149` | bdll | **REJECTED** | 0x180664149: xor r15, r13<br>0x18066414c: imul r15, r13<br>0x180664150: mov rcx, r15 | primitive ['cpuid'] NOT in first 16 insns |
| `0x180664eb6` | bdll | **REJECTED** | 0x180664eb6: and cl, sil<br>0x180664eb9: xor r9b, cl<br>0x180664ebc: and r9b, bl | primitive ['cpuid'] NOT in first 16 insns |
| `0x80000008` | unknown | **NOT_A_VA** | _(no decode)_ | 0x80000008 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x14038773e` | driver | **VERIFIED** | 0x14038773e: sgdt [rax]<br>0x140387741: rdtsc <br>0x140387743: mov rcx, qword ptr [rsi + 0x30] | primitive ['rdtsc', 'rdtscp', 'sgdt'] present: 0x14038773e: sgdt [rax] |
| `0x18009fe56` | bdll | **VERIFIED** | 0x18009fe56: sidt [rax]<br>0x18009fe59: jmp 0x1800a207b<br>0x18009fe5e: rdtscp  | primitive ['rdtsc', 'rdtscp', 'sidt'] present: 0x18009fe56: sidt [rax] |
| `0x1400af105` | driver | **VERIFIED** | 0x1400af105: sidt [rax + 1]<br>0x1400af109: ret 0x8949<br>0x1400af10c: xchg esp, eax | primitive ['in', 'sidt'] present: 0x1400af105: sidt [rax + 1] |
| `0x1400c8f16` | driver | **VERIFIED** | 0x1400c8f16: sidt [rax]<br>0x1400c8f19: jmp 0x1400cb108<br>0x1400c8f1e: movabs rax, 0xd4b122e6c487818a | primitive ['in', 'sidt'] present: 0x1400c8f16: sidt [rax] |
| `0x140387724` | driver | **CONTEXT_OK** | 0x140387724: sidt [rcx]<br>0x140387727: mov r9, qword ptr [rsi + 0x30]<br>0x14038772b: mov dword ptr [r9], eax | no primitive cue; first insn: 0x140387724: sidt [rcx] |
| `0x1d29308` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1d29308 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181d2b308` | eossdk | **CONTEXT_OK** | 0x181d2b308: add byte ptr [r9], r12b | no primitive cue; first insn: 0x181d2b308: add byte ptr [r9], r12b |
| `0x1d29320` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1d29320 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181d2b320` | eossdk | **CONTEXT_OK** | 0x181d2b320: push rbx<br>0x181d2b321: add byte ptr [rdi], ch<br>0x181d2b324: add byte ptr [rax + rax + 0x77], dh | no primitive cue; first insn: 0x181d2b320: push rbx |
| `0x181a781d8` | eossdk | **CONTEXT_OK** | 0x181a781d8: cld <br>0x181a781d9: add al, dh<br>0x181a781db: add al, byte ptr [rax] | no primitive cue; first insn: 0x181a781d8: cld  |
| `0x181a78418` | eossdk | **CONTEXT_OK** | 0x181a78418: outsb dx, byte ptr [rsi]<br>0x181a78419: clc  | no primitive cue; first insn: 0x181a78418: outsb dx, byte ptr [rsi] |
| `0x181a78660` | eossdk | **REJECTED** | 0x181a78660: push rdx | primitive ['in'] NOT in first 16 insns |
| `0x181726adf` | eossdk | **CONTEXT_OK** | 0x181726adf: call qword ptr [rip + 0x3516f3]<br>0x181726ae5: test eax, eax<br>0x181726ae7: je 0x181726b12 | no primitive cue; first insn: 0x181726adf: call qword ptr [rip + 0x3516f3] |
| `0x181a58737` | eossdk | **CONTEXT_OK** | 0x181a58737: call qword ptr [rip + 0x1fa9b]<br>0x181a5873d: mov ebx, eax<br>0x181a5873f: test eax, eax | no primitive cue; first insn: 0x181a58737: call qword ptr [rip + 0x1fa9b] |
| `0x14046b9b8` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x14046b9c0` | driver | **CONTEXT_OK** | 0x14046b9c0: and rsp, 0xfffffffffffffff0<br>0x14046b9c4: sub rsp, 8<br>0x14046b9c8: jmp 0x142783001 | no primitive cue; first insn: 0x14046b9c0: and rsp, 0xfffffffffffffff0 |
| `0x14046b9d0` | driver | **CONTEXT_OK** | 0x14046b9d0: call 0x14038d18e<br>0x14046b9d5: lea rsp, [rsp + 0x1c0]<br>0x14046b9dd: call qword ptr [rsp + 8] | no primitive cue; first insn: 0x14046b9d0: call 0x14038d18e |
| `0x14046b9b0` | driver | **CONTEXT_OK** | 0x14046b9b0: push rsp<br>0x14046b9b1: and al, 8<br>0x14046b9b3: lea rsp, [rsp - 0x1c0] | no primitive cue; first insn: 0x14046b9b0: push rsp |
| `0x14046b4b8` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x14046ad18` | driver | **CONTEXT_OK** | 0x14046ad18: mov ebx, 1<br>0x14046ad1e: jmp 0x14046ad05<br>0x14046ad23: mov rbp, qword ptr [r12 + 0x1a8] | no primitive cue; first insn: 0x14046ad18: mov ebx, 1 |
| `0x14046ae30` | driver | **CONTEXT_OK** | 0x14046ae30: and esi, edx<br>0x14046ae32: dec dword ptr [rax - 0x73]<br>0x14046ae35: movsb byte ptr [rdi], byte ptr [rsi] | no primitive cue; first insn: 0x14046ae30: and esi, edx |
| `0x14046af08` | driver | **CONTEXT_OK** | 0x14046af08: call 0x14038d063<br>0x14046af0d: movabs rax, 0xadac45bc442e344b<br>0x14046af17: mov qword ptr [r12], rax | no primitive cue; first insn: 0x14046af08: call 0x14038d063 |
| `0x14046b248` | driver | **CONTEXT_OK** | 0x14046b248: add dword ptr [rax], eax<br>0x14046b24a: add byte ptr [rcx - 0x75], al<br>0x14046b24d: pushfq  | no primitive cue; first insn: 0x14046b248: add dword ptr [rax], eax |
| `0x14046b250` | driver | **CONTEXT_OK** | 0x14046b250: add dword ptr [rax], eax<br>0x14046b252: add byte ptr [rcx - 0x24ceb7e8], cl<br>0x14046b258: mov qword ptr [r12 + 0x198], rbx | no primitive cue; first insn: 0x14046b250: add dword ptr [rax], eax |
| `0x140215047` | driver | **CONTEXT_OK** | 0x140215047: inc dword ptr [rcx + 0xf]<br>0x14021504a: adc dword ptr [rsp + 0x198], eax<br>0x140215051: movabs rdx, 0xd9c7840bdec63ee2 | no primitive cue; first insn: 0x140215047: inc dword ptr [rcx + 0xf] |
| `0x140215427` | driver | **CONTEXT_OK** | 0x140215427: call rdi<br>0x140215429: test al, al<br>0x14021542b: je 0x140215457 | no primitive cue; first insn: 0x140215427: call rdi |
| `0x14021507c` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1402150b2` | driver | **CONTEXT_OK** | 0x1402150b2: mov qword ptr [r12], rcx<br>0x1402150b6: movabs rdx, 0xc4b5120490699ab1<br>0x1402150c0: add rdx, rax | no primitive cue; first insn: 0x1402150b2: mov qword ptr [r12], rcx |
| `0x1402150e5` | driver | **CONTEXT_OK** | 0x1402150e5: and al, 0x48<br>0x1402150e7: mov ecx, 0x6e765183 | no primitive cue; first insn: 0x1402150e5: and al, 0x48 |
| `0x140215445` | driver | **CONTEXT_OK** | 0x140215445: mov rcx, qword ptr [rsp + 0x50]<br>0x14021544a: mov qword ptr [rax], rcx<br>0x14021544d: imul r14d, r13d, -0x5f | no primitive cue; first insn: 0x140215445: mov rcx, qword ptr [rsp + 0x50] |
| `0x140214ca3` | driver | **CONTEXT_OK** | 0x140214ca3: xchg esp, eax<br>0x140214ca4: and al, 0xa0<br>0x140214ca6: add dword ptr [rax], eax | no primitive cue; first insn: 0x140214ca3: xchg esp, eax |
| `0x1401a346b` | driver | **CONTEXT_OK** | 0x1401a346b: mov rsi, r11<br>0x1401a346e: shr rsi, cl<br>0x1401a3471: and r11d, r8d | no primitive cue; first insn: 0x1401a346b: mov rsi, r11 |
| `0x2000000b` | unknown | **NOT_A_VA** | _(no decode)_ | 0x2000000b resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x14001abdf` | driver | **CONTEXT_OK** | 0x14001abdf: pop r12<br>0x14001abe1: pop r13<br>0x14001abe3: pop r14 | no primitive cue; first insn: 0x14001abdf: pop r12 |
| `0x140193cbd` | driver | **CONTEXT_OK** | 0x140193cbd: add byte ptr [rbp + 0x33], cl<br>0x140193cc0: and al, 0x48<br>0x140193cc3: mov r8, qword ptr [r8] | no primitive cue; first insn: 0x140193cbd: add byte ptr [rbp + 0x33], cl |

## DETECTION_injection_prevention.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14038d063` | driver | **CONTEXT_OK** | 0x14038d063: mov qword ptr [rsp + 0x10], rcx<br>0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2<br>0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12 | no primitive cue; first insn: 0x14038d063: mov qword ptr [rsp + 0x10], rcx |
| `0x14046e812` | driver | **CONTEXT_OK** | 0x14046e812: lea rsp, [rsp - 0x1c0]<br>0x14046e81a: call 0x14038d063<br>0x14046e81f: movabs rax, 0x43dfaad29144ae98 | no primitive cue; first insn: 0x14046e812: lea rsp, [rsp - 0x1c0] |
| `0x800000` | unknown | **NOT_A_VA** | _(no decode)_ | 0x800000 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |

## DETECTION_ioctl_semantics.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14027c464` | driver | **CONTEXT_OK** | 0x14027c464: int3 <br>0x14027c465: int3 <br>0x14027c466: int3  | no primitive cue; first insn: 0x14027c464: int3  |
| `0x1400c79c0` | driver | **VERIFIED** | 0x1400c79c0: adc eax, 0x24d7cb<br>0x1400c79c5: sub r10, rax<br>0x1400c79c8: mov rcx, r11 | opcode-byte prefix 15cbd7 present at VA |
| `0x1400c74a3` | driver | **VERIFIED** | 0x1400c74a3: add byte ptr [rax], al<br>0x1400c74a5: add rsp, 0x10<br>0x1400c74a9: pop rbp | opcode-byte prefix 000048 present at VA |
| `0x1400caec2` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1400cb391` | driver | **VERIFIED** | 0x1400cb391: fimul dword ptr [rdi - 0x80]<br>0x1400cb394: sub eax, 0x8990ca6b<br>0x1400cb39a: and al, 0x2c | opcode-byte prefix da4f80 present at VA |
| `0x1400cb637` | driver | **VERIFIED** | 0x1400cb637: mov al, 0x48<br>0x1400cb639: mov ecx, edi<br>0x1400cb63b: call rax | opcode-byte prefix b04889 present at VA |
| `0x1400cc32f` | driver | **VERIFIED** | 0x1400cc32f: add byte ptr [rax], al<br>0x1400cc331: add byte ptr [rcx - 0x75], al<br>0x1400cc334: mov ah, 0x24 | opcode-byte prefix 000000 present at VA |
| `0x1400cd26c` | driver | **VERIFIED** | 0x1400cd26c: sahf <br>0x1400cd26d: pop rsp | opcode-byte prefix 9e5cc6 present at VA |
| `0x1400cd4fa` | driver | **VERIFIED** | 0x1400cd4fa: mov cl, 0x49<br>0x1400cd4fc: imul eax, ebp<br>0x1400cd4ff: movabs r14, 0xb096201b4eab5fab | opcode-byte prefix b1490f present at VA |
| `0x1400cd89e` | driver | **VERIFIED** | 0x1400cd89e: shl dword ptr [rcx + 0xe], 0xff<br>0x1400cd8a2: xchg byte ptr [rdi - 0x6c], ch<br>0x1400cd8a5: imul rax, r15 | opcode-byte prefix c1610e present at VA |
| `0x1400cdd2e` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1400ce12d` | driver | **VERIFIED** | 0x1400ce12d: xor eax, dword ptr [rsp + 0x140]<br>0x1400ce134: mov rcx, r13<br>0x1400ce137: mov r13, qword ptr [rsp + 0xe8] | opcode-byte prefix 338424 present at VA |
| `0x1400ce405` | driver | **VERIFIED** | 0x1400ce405: xor dword ptr [rbp - 0x1e658721], ecx<br>0x1400ce40b: or al, 0x49<br>0x1400ce40d: imul eax, ebp | opcode-byte prefix 318ddf present at VA |
| `0x1400c8d3a` | driver | **CONTEXT_OK** | 0x1400c8d3a: mov rcx, rsi<br>0x1400c8d3d: jmp 0x1400ca167<br>0x1400c8d42: movabs rax, 0x5104e5f5cb9258cf | no primitive cue; first insn: 0x1400c8d3a: mov rcx, rsi |
| `0x1400cb0c6` | driver | **CONTEXT_OK** | 0x1400cb0c6: movabs rax, 0x7b28f5a7052a18bc<br>0x1400cb0d0: imul rax, rdi<br>0x1400cb0d4: movabs rcx, 0xe911e9a023311006 | no primitive cue; first insn: 0x1400cb0c6: movabs rax, 0x7b28f5a7052a18bc |
| `0x1402482a0` | driver | **CONTEXT_OK** | 0x1402482a0: sub rsp, 0x218<br>0x1402482a7: mov qword ptr [rsp + 0x100], rcx<br>0x1402482af: mov qword ptr [rsp + 0x108], rdx | no primitive cue; first insn: 0x1402482a0: sub rsp, 0x218 |
| `0x1400cc33a` | driver | **CONTEXT_OK** | 0x1400cc33a: mov rax, qword ptr [r12 + 0x168]<br>0x1400cc342: lea r11, [rdx + 0x333d05]<br>0x1400cc349: mov edi, dword ptr [r12 + 0xe8] | no primitive cue; first insn: 0x1400cc33a: mov rax, qword ptr [r12 + 0x168] |
| `0xffff881e` | unknown | **NOT_A_VA** | _(no decode)_ | 0xffff881e resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x6d5b7e48` | unknown | **NOT_A_VA** | _(no decode)_ | 0x6d5b7e48 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1400cdde` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1400cdde resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |

## DETECTION_memory_scan_targets.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x7ffe0000` | unknown | **NOT_A_VA** | _(no decode)_ | 0x7ffe0000 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x7ffe02d4` | unknown | **NOT_A_VA** | _(no decode)_ | 0x7ffe02d4 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |

## DETECTION_module_sig_verify.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14035ee92` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |

## DETECTION_process_blacklist.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14046b048` | driver | **CONTEXT_OK** | 0x14046b048: add byte ptr [rax], al<br>0x14046b04a: mov rax, qword ptr [r12 + 0x190]<br>0x14046b052: mov rax, qword ptr [rax] | no primitive cue; first insn: 0x14046b048: add byte ptr [rax], al |
| `0x1400cfb50` | driver | **CONTEXT_OK** | 0x1400cfb50: mov rax, qword ptr [r12 + 0xb8]<br>0x1400cfb58: mov qword ptr [r12 + 0x190], 0xfffffffffffffdd8<br>0x1400cfb64: lea rcx, [rax + 0x45178f] | no primitive cue; first insn: 0x1400cfb50: mov rax, qword ptr [r12 + 0xb8] |
| `0x1400cf6c0` | driver | **CONTEXT_OK** | 0x1400cf6c0: xor esi, edx<br>0x1400cf6c2: imul rsi, rdx<br>0x1400cf6c6: mov rcx, rsi | no primitive cue; first insn: 0x1400cf6c0: xor esi, edx |
| `0x1400c9e70` | driver | **CONTEXT_OK** | 0x1400c9e70: jne 0x1400c9e75<br>0x1400c9e72: and al, 0x38<br>0x1400c9e74: clc  | no primitive cue; first insn: 0x1400c9e70: jne 0x1400c9e75 |
| `0x1400c9ea0` | driver | **CONTEXT_OK** | 0x1400c9ea0: sub r10, rax<br>0x1400c9ea3: mov rcx, rsi<br>0x1400c9ea6: mov rdx, rbx | no primitive cue; first insn: 0x1400c9ea0: sub r10, rax |
| `0x1d29470` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1d29470 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181d2b470` | eossdk | **CONTEXT_OK** | 0x181d2b470: push rdx<br>0x181d2b471: add byte ptr [rbp], dl<br>0x181d2b474: add byte ptr [rax + r8 + 0x4c], r8b | no primitive cue; first insn: 0x181d2b470: push rdx |
| `0x18175cc33` | eossdk | **CONTEXT_OK** | 0x18175cc33: lea r8, [rip + 0x5ce836]<br>0x18175cc3a: mov rbx, qword ptr [rbp + 0x17]<br>0x18175cc3e: lea rdx, [rip + 0x4af5c3] | no primitive cue; first insn: 0x18175cc33: lea r8, [rip + 0x5ce836] |
| `0x181151c85` | eossdk | **CONTEXT_OK** | 0x181151c85: call qword ptr [rip + 0x926765]<br>0x181151c8b: mov rsi, rax<br>0x181151c8e: cmp rax, -1 | no primitive cue; first insn: 0x181151c85: call qword ptr [rip + 0x926765] |
| `0x181152075` | eossdk | **CONTEXT_OK** | 0x181152075: call qword ptr [rip + 0x926375]<br>0x18115207b: mov rsi, rax<br>0x18115207e: cmp rax, -1 | no primitive cue; first insn: 0x181152075: call qword ptr [rip + 0x926375] |
| `0x181151ca6` | eossdk | **CONTEXT_OK** | 0x181151ca6: call qword ptr [rip + 0x92674c]<br>0x181151cac: test eax, eax<br>0x181151cae: je 0x181151d60 | no primitive cue; first insn: 0x181151ca6: call qword ptr [rip + 0x92674c] |
| `0x181152096` | eossdk | **CONTEXT_OK** | 0x181152096: call qword ptr [rip + 0x92635c]<br>0x18115209c: test eax, eax<br>0x18115209e: je 0x181152150 | no primitive cue; first insn: 0x181152096: call qword ptr [rip + 0x92635c] |
| `0x181151d52` | eossdk | **CONTEXT_OK** | 0x181151d52: call qword ptr [rip + 0x9266a8]<br>0x181151d58: test eax, eax<br>0x181151d5a: jne 0x181151cc0 | no primitive cue; first insn: 0x181151d52: call qword ptr [rip + 0x9266a8] |
| `0x181152142` | eossdk | **CONTEXT_OK** | 0x181152142: call qword ptr [rip + 0x9262b8]<br>0x181152148: test eax, eax<br>0x18115214a: jne 0x1811520b0 | no primitive cue; first insn: 0x181152142: call qword ptr [rip + 0x9262b8] |

## DETECTION_registry_watchlist.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x14031d40a` | driver | **CONTEXT_OK** | 0x14031d40a: and eax, 0x5c007300<br>0x14031d40f: add byte ptr [rbx], dl<br>0x14031d412: add byte ptr [r14], r8b | no primitive cue; first insn: 0x14031d40a: and eax, 0x5c007300 |
| `0x14046b240` | driver | **CONTEXT_OK** | 0x14046b240: add dword ptr [rax], eax<br>0x14046b242: add byte ptr [rcx - 0x75], cl<br>0x14046b245: test byte ptr [rax + rbx*4], ah | no primitive cue; first insn: 0x14046b240: add dword ptr [rax], eax |
| `0x14046b9d8` | driver | **CONTEXT_OK** | 0x14046b9d8: and al, 0xc0<br>0x14046b9da: add dword ptr [rax], eax<br>0x14046b9dc: add bh, bh | no primitive cue; first insn: 0x14046b9d8: and al, 0xc0 |
| `0x14035d9ae` | driver | **CONTEXT_OK** | 0x14035d9ae: jmp 0x140833140<br>0x14035d9b3: jmp 0x1400be04c<br>0x14035d9b8: mov rbp, qword ptr [r12 + 0x1a4] | no primitive cue; first insn: 0x14035d9ae: jmp 0x140833140 |
| `0x14044a4b0` | driver | **CONTEXT_OK** | 0x14044a4b0: and al, 8<br>0x14044a4b2: lea rsp, [rsp - 0x1c0]<br>0x14044a4ba: call 0x14038d063 | no primitive cue; first insn: 0x14044a4b0: and al, 8 |
| `0x181a78008` | eossdk | **CONTEXT_OK** | 0x181a78008: jo 0x181a7800a<br>0x181a7800a: mov byte ptr [rdx], 0<br>0x181a7800d: add byte ptr [rax], al | no primitive cue; first insn: 0x181a78008: jo 0x181a7800a |
| `0x181a78010` | eossdk | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x181a78018` | eossdk | **CONTEXT_OK** | 0x181a78018: push rax<br>0x181a78019: add dh, al<br>0x181a7801b: add al, byte ptr [rax] | no primitive cue; first insn: 0x181a78018: push rax |
| `0x181a78020` | eossdk | **CONTEXT_OK** | 0x181a78020: add dh, al<br>0x181a78023: add al, byte ptr [rax]<br>0x181a78025: add byte ptr [rax], al | no primitive cue; first insn: 0x181a78020: add dh, al |
| `0x181a78040` | eossdk | **CONTEXT_OK** | 0x181a78040: add byte ptr [rax], 0xc6<br>0x181a78043: add al, byte ptr [rax]<br>0x181a78045: add byte ptr [rax], al | no primitive cue; first insn: 0x181a78040: add byte ptr [rax], 0xc6 |
| `0x1c90fc0` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1c90fc0 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181c92fc0` | eossdk | **VERIFIED** | 0x181c92fc0: push rbx<br>0x181c92fc1: add byte ptr [rdi], cl<br>0x181c92fc4: add byte ptr [rax + r8 + 0x57], r10b | UTF-16LE wide string L'SOFTWARE\\Epic Games\\EOS\\MainService' present at VA window |
| `0x18113711d` | eossdk | **CONTEXT_OK** | 0x18113711d: lahf <br>0x18113711e: mov esi, 0xdb8500b5<br>0x181137123: movaps xmm1, xmmword ptr [rip + 0xb5bea6] | no primitive cue; first insn: 0x18113711d: lahf  |
| `0x1c92510` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1c92510 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181c94510` | eossdk | **VERIFIED** | 0x181c94510: push rbx<br>0x181c94511: add byte ptr [rdi], cl<br>0x181c94514: add byte ptr [rax + r8 + 0x57], r10b | UTF-16LE wide string L'SOFTWARE\\Epic Games\\EOS' present at VA window |
| `0x181141aad` | eossdk | **CONTEXT_OK** | 0x181141aad: pop rdi<br>0x181141aae: sub dh, byte ptr [rbp + 0x23cae800]<br>0x181141ab4: pop rbp | no primitive cue; first insn: 0x181141aad: pop rdi |
| `0x1d28dc0` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1d28dc0 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181d2adc0` | eossdk | **VERIFIED** | 0x181d2adc0: push rbx<br>0x181d2adc1: add byte ptr [rdi], cl<br>0x181d2adc4: add byte ptr [rax + r8 + 0x57], r10b | UTF-16LE wide string L'SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion' present at VA window |
| `0x18171026c` | eossdk | **CONTEXT_OK** | 0x18171026c: push rax<br>0x18171026d: stosd dword ptr [rdi], eax | no primitive cue; first insn: 0x18171026c: push rax |
| `0x1d29240` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1d29240 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x181d2b240` | eossdk | **CONTEXT_OK** | 0x181d2b240: push rbx<br>0x181d2b241: add byte ptr [rdi], ch<br>0x181d2b244: add byte ptr [rax + rax + 0x77], dh | no primitive cue; first insn: 0x181d2b240: push rbx |
| `0x181714c58` | eossdk | **CONTEXT_OK** | 0x181714c58: in al, 0x65 | no primitive cue; first insn: 0x181714c58: in al, 0x65 |
| `0x1809eff64` | bdll | **CONTEXT_OK** | 0x1809eff64: mov qword ptr [rbp - 0x138], rax<br>0x1809eff6b: mov rax, qword ptr [rcx + 0x180]<br>0x1809eff72: mov qword ptr [rbp - 0x130], rax | no primitive cue; first insn: 0x1809eff64: mov qword ptr [rbp - 0x138], rax |

## DETECTION_syscall_resolution.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x180390000` | bdll | **REJECTED** | 0x180390000: jmp 0x18001ff59<br>0x180390005: mov rbp, qword ptr [r12 + 0x198]<br>0x18039000d: mov rax, qword ptr [r12 + 0x170] | primitive ['in'] NOT in first 16 insns |
| `0x18178e000` | eossdk | **REJECTED** | 0x18178e000: sbb cl, byte ptr [rax - 0x75]<br>0x18178e003: and dword ptr [rax], 0xc<br>0x18178e006: add byte ptr [rax], al | primitive ['in'] NOT in first 16 insns |
| `0xc13e8e7d` | unknown | **NOT_A_VA** | _(no decode)_ | 0xc13e8e7d resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x46d24dab` | unknown | **NOT_A_VA** | _(no decode)_ | 0x46d24dab resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1800438c9` | bdll | **CONTEXT_OK** | 0x1800438c9: syscall <br>0x1800438cb: imul ecx, edi, 0xe9c1cadb<br>0x1800438d1: xor ecx, 0x6c29957e | no primitive cue; first insn: 0x1800438c9: syscall  |
| `0x3687cb5f` | unknown | **NOT_A_VA** | _(no decode)_ | 0x3687cb5f resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x67ba92cb` | unknown | **NOT_A_VA** | _(no decode)_ | 0x67ba92cb resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x180043ede` | bdll | **CONTEXT_OK** | 0x180043ede: syscall <br>0x180043ee0: add rsp, 0x60<br>0x180043ee4: imul ecx, r12d, 0x3bc859f3 | no primitive cue; first insn: 0x180043ede: syscall  |
| `0x12345678` | unknown | **NOT_A_VA** | _(no decode)_ | 0x12345678 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1800441fa` | bdll | **CONTEXT_OK** | 0x1800441fa: syscall <br>0x1800441fc: add rsp, 0x60<br>0x180044200: imul ecx, r15d, 0x96d9be36 | no primitive cue; first insn: 0x1800441fa: syscall  |
| `0x18008dde6` | bdll | **CONTEXT_OK** | 0x18008dde6: syscall <br>0x18008dde8: jmp 0x18008cd95<br>0x18008dded: mov rbx, qword ptr [rsp + 0xc0] | no primitive cue; first insn: 0x18008dde6: syscall  |
| `0x150c62b5` | unknown | **NOT_A_VA** | _(no decode)_ | 0x150c62b5 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xb1824ceb` | unknown | **NOT_A_VA** | _(no decode)_ | 0xb1824ceb resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x18008de9d` | bdll | **CONTEXT_OK** | 0x18008de9d: syscall <br>0x18008de9f: mov rax, qword ptr gs:[0x30]<br>0x18008dea8: xchg qword ptr [r15 + 0x10], rax | no primitive cue; first insn: 0x18008de9d: syscall  |
| `0xd8394391` | unknown | **NOT_A_VA** | _(no decode)_ | 0xd8394391 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x18008e768` | bdll | **CONTEXT_OK** | 0x18008e768: syscall <br>0x18008e76a: imul ecx, r14d, 0xccbfeb17<br>0x18008e771: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008e768: syscall  |
| `0x2bc54cb8` | unknown | **NOT_A_VA** | _(no decode)_ | 0x2bc54cb8 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xd7c7b275` | unknown | **NOT_A_VA** | _(no decode)_ | 0xd7c7b275 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x18008f219` | bdll | **CONTEXT_OK** | 0x18008f219: syscall <br>0x18008f21b: imul ecx, r14d, 0xccbfeb17<br>0x18008f222: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f219: syscall  |
| `0x18008f334` | bdll | **CONTEXT_OK** | 0x18008f334: syscall <br>0x18008f336: imul ecx, r14d, 0xccbfeb17<br>0x18008f33d: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f334: syscall  |
| `0x18008f44f` | bdll | **CONTEXT_OK** | 0x18008f44f: syscall <br>0x18008f451: imul ecx, r14d, 0xccbfeb17<br>0x18008f458: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f44f: syscall  |
| `0x18008f56c` | bdll | **CONTEXT_OK** | 0x18008f56c: syscall <br>0x18008f56e: imul ecx, r14d, 0xccbfeb17<br>0x18008f575: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f56c: syscall  |
| `0x18008f6d9` | bdll | **CONTEXT_OK** | 0x18008f6d9: syscall <br>0x18008f6db: imul ecx, r14d, 0xccbfeb17<br>0x18008f6e2: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f6d9: syscall  |
| `0x18008f7f6` | bdll | **CONTEXT_OK** | 0x18008f7f6: syscall <br>0x18008f7f8: imul ecx, r14d, 0xccbfeb17<br>0x18008f7ff: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f7f6: syscall  |
| `0x18008f913` | bdll | **CONTEXT_OK** | 0x18008f913: syscall <br>0x18008f915: imul ecx, r14d, 0xccbfeb17<br>0x18008f91c: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008f913: syscall  |
| `0x18008fa31` | bdll | **CONTEXT_OK** | 0x18008fa31: syscall <br>0x18008fa33: imul ecx, r14d, 0xccbfeb17<br>0x18008fa3a: xor ecx, 0x848fa7d | no primitive cue; first insn: 0x18008fa31: syscall  |
| `0x1800cd4b4` | bdll | **CONTEXT_OK** | 0x1800cd4b4: syscall <br>0x1800cd4b6: add rsp, 0x38<br>0x1800cd4ba: imul ecx, r15d, 0xc4e6b0d0 | no primitive cue; first insn: 0x1800cd4b4: syscall  |
| `0x180177d15` | bdll | **CONTEXT_OK** | 0x180177d15: syscall <br>0x180177d17: movabs rax, 0x20222d5ca8c0f69b<br>0x180177d21: imul r13, rax | no primitive cue; first insn: 0x180177d15: syscall  |
| `0xc75c9d37` | unknown | **NOT_A_VA** | _(no decode)_ | 0xc75c9d37 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x14fc6de8` | unknown | **NOT_A_VA** | _(no decode)_ | 0x14fc6de8 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x180198c07` | bdll | **CONTEXT_OK** | 0x180198c07: syscall <br>0x180198c09: add rsp, 0x30<br>0x180198c0d: imul ecx, r15d, 0x55750ba7 | no primitive cue; first insn: 0x180198c07: syscall  |
| `0x3748a51f` | unknown | **NOT_A_VA** | _(no decode)_ | 0x3748a51f resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x49d3daae` | unknown | **NOT_A_VA** | _(no decode)_ | 0x49d3daae resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1801999a1` | bdll | **CONTEXT_OK** | 0x1801999a1: syscall <br>0x1801999a3: add rsp, 0x30<br>0x1801999a7: mov ebp, eax | no primitive cue; first insn: 0x1801999a1: syscall  |
| `0x7774cc47` | unknown | **NOT_A_VA** | _(no decode)_ | 0x7774cc47 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x2063b00c` | unknown | **NOT_A_VA** | _(no decode)_ | 0x2063b00c resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xc2957e66` | unknown | **NOT_A_VA** | _(no decode)_ | 0xc2957e66 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xc183ecff` | unknown | **NOT_A_VA** | _(no decode)_ | 0xc183ecff resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x978a3752` | unknown | **NOT_A_VA** | _(no decode)_ | 0x978a3752 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xcc74c649` | unknown | **NOT_A_VA** | _(no decode)_ | 0xcc74c649 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xa1b6ff0b` | unknown | **NOT_A_VA** | _(no decode)_ | 0xa1b6ff0b resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xfa2598` | unknown | **NOT_A_VA** | _(no decode)_ | 0xfa2598 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0xbe8c0797` | unknown | **NOT_A_VA** | _(no decode)_ | 0xbe8c0797 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x9bd3372c` | unknown | **NOT_A_VA** | _(no decode)_ | 0x9bd3372c resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x794f783` | unknown | **NOT_A_VA** | _(no decode)_ | 0x794f783 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x16a35115` | unknown | **NOT_A_VA** | _(no decode)_ | 0x16a35115 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x180217932` | bdll | **CONTEXT_OK** | 0x180217932: syscall <br>0x180217934: imul ecx, r14d, 0x619349bd<br>0x18021793b: xor ecx, 0x10344b21 | no primitive cue; first insn: 0x180217932: syscall  |
| `0x180217aca` | bdll | **CONTEXT_OK** | 0x180217aca: syscall <br>0x180217acc: imul ecx, r14d, 0x619349bd<br>0x180217ad3: xor ecx, 0x10344b21 | no primitive cue; first insn: 0x180217aca: syscall  |
| `0x180029638` | bdll | **CONTEXT_OK** | 0x180029638: syscall <br>0x18002963a: movabs byte ptr [0xfec885af0f4c9aee], al | no primitive cue; first insn: 0x180029638: syscall  |
| `0x18003bb0d` | bdll | **CONTEXT_OK** | 0x18003bb0d: syscall <br>0x18003bb0f: loope 0x18003bb5d<br>0x18003bb11: mov edx, dword ptr [rsp + 0x30] | no primitive cue; first insn: 0x18003bb0d: syscall  |
| `0x18003bb15` | bdll | **CONTEXT_OK** | 0x18003bb15: syscall <br>0x18003bb17: mov ebp, eax<br>0x18003bb19: imul eax, r12d, 0x14a6430f | no primitive cue; first insn: 0x18003bb15: syscall  |
| `0x180043979` | bdll | **CONTEXT_OK** | 0x180043979: syscall <br>0x18004397b: jmp 0x18004397f<br>0x18004397d: xor ebp, ebp | no primitive cue; first insn: 0x180043979: syscall  |
| `0x1800443da` | bdll | **CONTEXT_OK** | 0x1800443da: syscall <br>0x1800443dc: xor eax, eax<br>0x1800443de: add rsp, 0x28 | no primitive cue; first insn: 0x1800443da: syscall  |
| `0x180074cba` | bdll | **CONTEXT_OK** | 0x180074cba: syscall <br>0x180074cbc: cmp dl, byte ptr [rdi]<br>0x180074cbe: mov ss, word ptr [rcx - 0x50f0b6b7] | no primitive cue; first insn: 0x180074cba: syscall  |
| `0x18008db82` | bdll | **CONTEXT_OK** | 0x18008db82: syscall <br>0x18008db84: mov r10, rsi<br>0x18008db87: lea r8, [rsp + 0x190] | no primitive cue; first insn: 0x18008db82: syscall  |
| `0x18008dc36` | bdll | **CONTEXT_OK** | 0x18008dc36: syscall <br>0x18008dc38: add rsp, 0x30<br>0x18008dc3c: mov r10, rbp | no primitive cue; first insn: 0x18008dc36: syscall  |
| `0x18008dd0b` | bdll | **CONTEXT_OK** | 0x18008dd0b: syscall <br>0x18008dd0d: lea r8, [rsp + 0x190]<br>0x18008dd15: mov rdx, qword ptr [rsp + 0xd0] | no primitive cue; first insn: 0x18008dd0b: syscall  |
| `0x18008e649` | bdll | **CONTEXT_OK** | 0x18008e649: syscall <br>0x18008e64b: mov rdi, r13<br>0x18008e64e: cmp eax, dword ptr [rsp + 0x88] | no primitive cue; first insn: 0x18008e649: syscall  |
| `0x1800a9986` | bdll | **CONTEXT_OK** | 0x1800a9986: syscall <br>0x1800a9988: add byte ptr [rax], al<br>0x1800a998a: lea rax, [rbp + 0x578] | no primitive cue; first insn: 0x1800a9986: syscall  |
| `0x1800c6bc4` | bdll | **CONTEXT_OK** | 0x1800c6bc4: syscall <br>0x1800c6bc6: sbb al, 0x49<br>0x1800c6bc9: imul eax, ebp | no primitive cue; first insn: 0x1800c6bc4: syscall  |
| `0x1800cca6f` | bdll | **CONTEXT_OK** | 0x1800cca6f: syscall <br>0x1800cca71: add rsp, 0x38<br>0x1800cca75: cmp eax, dword ptr [rsp + 0x54] | no primitive cue; first insn: 0x1800cca6f: syscall  |
| `0x1800f47b2` | bdll | **CONTEXT_OK** | 0x1800f47b2: syscall <br>0x1800f47b4: add rsp, 0x40<br>0x1800f47b8: mov r15d, eax | no primitive cue; first insn: 0x1800f47b2: syscall  |
| `0x1801099d5` | bdll | **CONTEXT_OK** | 0x1801099d5: syscall  | no primitive cue; first insn: 0x1801099d5: syscall  |
| `0x180126bad` | bdll | **CONTEXT_OK** | 0x180126bad: syscall <br>0x180126baf: push rsp<br>0x180126bb0: sar edi, cl | no primitive cue; first insn: 0x180126bad: syscall  |
| `0x18019770a` | bdll | **CONTEXT_OK** | 0x18019770a: syscall <br>0x18019770c: mov ebp, eax<br>0x18019770e: imul eax, r13d, 0x20491696 | no primitive cue; first insn: 0x18019770a: syscall  |
| `0x1801979b3` | bdll | **CONTEXT_OK** | 0x1801979b3: syscall <br>0x1801979b5: mov ebp, eax<br>0x1801979b7: imul eax, ebx, 0xb6ebd613 | no primitive cue; first insn: 0x1801979b3: syscall  |
| `0x180198d75` | bdll | **CONTEXT_OK** | 0x180198d75: syscall <br>0x180198d77: mov ebp, eax<br>0x180198d79: imul eax, r12d, 0xfe7c9e42 | no primitive cue; first insn: 0x180198d75: syscall  |
| `0x180199367` | bdll | **CONTEXT_OK** | 0x180199367: syscall <br>0x180199369: add rsp, 0x58<br>0x18019936d: mov ebp, eax | no primitive cue; first insn: 0x180199367: syscall  |
| `0x18019941f` | bdll | **CONTEXT_OK** | 0x18019941f: syscall <br>0x180199421: mov ebp, eax<br>0x180199423: test eax, eax | no primitive cue; first insn: 0x18019941f: syscall  |
| `0x180199c61` | bdll | **CONTEXT_OK** | 0x180199c61: syscall <br>0x180199c63: add rsp, 0x60<br>0x180199c67: mov ebx, eax | no primitive cue; first insn: 0x180199c61: syscall  |
| `0x180199f86` | bdll | **CONTEXT_OK** | 0x180199f86: syscall <br>0x180199f88: movabs r11, 0xab2d8c806e815e78<br>0x180199f92: movabs r10, 0xd1a6315b72acea8f | no primitive cue; first insn: 0x180199f86: syscall  |
| `0x18019a4e0` | bdll | **CONTEXT_OK** | 0x18019a4e0: syscall <br>0x18019a4e2: add rsp, 0x30<br>0x18019a4e6: imul ebx, esi, 0xfb117073 | no primitive cue; first insn: 0x18019a4e0: syscall  |
| `0x18019a5ab` | bdll | **CONTEXT_OK** | 0x18019a5ab: syscall <br>0x18019a5ad: add rsp, 0x30<br>0x18019a5b1: cmp eax, dword ptr [rsp + 0x44] | no primitive cue; first insn: 0x18019a5ab: syscall  |
| `0x18019a653` | bdll | **CONTEXT_OK** | 0x18019a653: syscall <br>0x18019a655: add rsp, 0x30<br>0x18019a659: cmp eax, edi | no primitive cue; first insn: 0x18019a653: syscall  |
| `0x18019a9f7` | bdll | **CONTEXT_OK** | 0x18019a9f7: syscall <br>0x18019a9f9: test bl, bl<br>0x18019a9fb: jne 0x18019aa11 | no primitive cue; first insn: 0x18019a9f7: syscall  |
| `0x18019ab61` | bdll | **CONTEXT_OK** | 0x18019ab61: syscall <br>0x18019ab63: imul r12d, edi, 0xdda95b6f<br>0x18019ab6a: xor r12d, 0xab12cbf8 | no primitive cue; first insn: 0x18019ab61: syscall  |
| `0x18019ac0e` | bdll | **CONTEXT_OK** | 0x18019ac0e: syscall <br>0x18019ac10: cmp byte ptr [rsp + 0x2f], 0<br>0x18019ac15: jne 0x18019ac1c | no primitive cue; first insn: 0x18019ac0e: syscall  |
| `0x18019adde` | bdll | **CONTEXT_OK** | 0x18019adde: syscall <br>0x18019ade0: mov esi, eax<br>0x18019ade2: imul eax, r14d, 0x4bc00578 | no primitive cue; first insn: 0x18019adde: syscall  |
| `0x18019b031` | bdll | **CONTEXT_OK** | 0x18019b031: syscall <br>0x18019b033: mov ebx, eax<br>0x18019b035: imul eax, r12d, 0x638a08d2 | no primitive cue; first insn: 0x18019b031: syscall  |
| `0x18019b620` | bdll | **CONTEXT_OK** | 0x18019b620: syscall <br>0x18019b622: add rsp, 0x38<br>0x18019b626: imul r12d, r13d, 0x628efd47 | no primitive cue; first insn: 0x18019b620: syscall  |
| `0x18019b959` | bdll | **CONTEXT_OK** | 0x18019b959: syscall <br>0x18019b95b: add rsp, 0x30<br>0x18019b95f: mov r12d, eax | no primitive cue; first insn: 0x18019b959: syscall  |
| `0x18019bca8` | bdll | **CONTEXT_OK** | 0x18019bca8: syscall <br>0x18019bcaa: add rsp, 0x30<br>0x18019bcae: mov ebp, eax | no primitive cue; first insn: 0x18019bca8: syscall  |
| `0x18019bedb` | bdll | **CONTEXT_OK** | 0x18019bedb: syscall <br>0x18019bedd: add rsp, 0x30<br>0x18019bee1: mov ecx, eax | no primitive cue; first insn: 0x18019bedb: syscall  |
| `0x18019c106` | bdll | **CONTEXT_OK** | 0x18019c106: syscall <br>0x18019c108: add rsp, 0x50<br>0x18019c10c: mov ebp, eax | no primitive cue; first insn: 0x18019c106: syscall  |
| `0x18019c1af` | bdll | **CONTEXT_OK** | 0x18019c1af: syscall <br>0x18019c1b1: mov ebp, eax<br>0x18019c1b3: test eax, eax | no primitive cue; first insn: 0x18019c1af: syscall  |
| `0x18019c4fd` | bdll | **CONTEXT_OK** | 0x18019c4fd: syscall <br>0x18019c4ff: add rsp, 0x30<br>0x18019c503: imul r12d, r13d, 0x467afead | no primitive cue; first insn: 0x18019c4fd: syscall  |
| `0x18019c6cc` | bdll | **CONTEXT_OK** | 0x18019c6cc: syscall <br>0x18019c6ce: add rsp, 0x30<br>0x18019c6d2: cmp eax, r12d | no primitive cue; first insn: 0x18019c6cc: syscall  |
| `0x18019ccaa` | bdll | **CONTEXT_OK** | 0x18019ccaa: syscall <br>0x18019ccac: add rsp, 0x60<br>0x18019ccb0: mov r12d, eax | no primitive cue; first insn: 0x18019ccaa: syscall  |
| `0x18019d01d` | bdll | **CONTEXT_OK** | 0x18019d01d: syscall <br>0x18019d01f: add rsp, 0x40<br>0x18019d023: imul ecx, r13d, 0xbbdda265 | no primitive cue; first insn: 0x18019d01d: syscall  |
| `0x18019d2bd` | bdll | **CONTEXT_OK** | 0x18019d2bd: syscall <br>0x18019d2bf: add rsp, 0x58<br>0x18019d2c3: imul ecx, r15d, 0xbfa5d79a | no primitive cue; first insn: 0x18019d2bd: syscall  |
| `0x18019d441` | bdll | **CONTEXT_OK** | 0x18019d441: syscall <br>0x18019d443: imul r12d, r13d, 0xffc1ce50<br>0x18019d44a: xor r12d, 0xb5048b8f | no primitive cue; first insn: 0x18019d441: syscall  |
| `0x18019d5e3` | bdll | **CONTEXT_OK** | 0x18019d5e3: syscall <br>0x18019d5e5: mov r15d, eax<br>0x18019d5e8: cmp eax, r12d | no primitive cue; first insn: 0x18019d5e3: syscall  |
| `0x18019d81d` | bdll | **CONTEXT_OK** | 0x18019d81d: syscall <br>0x18019d81f: add rsp, 0x30<br>0x18019d823: pop rbx | no primitive cue; first insn: 0x18019d81d: syscall  |
| `0x18019d98d` | bdll | **CONTEXT_OK** | 0x18019d98d: syscall <br>0x18019d98f: add rsp, 0x30<br>0x18019d993: imul ecx, r15d, 0xb0423896 | no primitive cue; first insn: 0x18019d98d: syscall  |
| `0x18019db10` | bdll | **CONTEXT_OK** | 0x18019db10: syscall <br>0x18019db12: mov ebp, eax<br>0x18019db14: imul eax, r12d, 0xdfa59195 | no primitive cue; first insn: 0x18019db10: syscall  |
| `0x18019e488` | bdll | **CONTEXT_OK** | 0x18019e488: syscall <br>0x18019e48a: add rsp, 0x38<br>0x18019e48e: imul ecx, r13d, 0xe7b751e | no primitive cue; first insn: 0x18019e488: syscall  |
| `0x18019e568` | bdll | **CONTEXT_OK** | 0x18019e568: syscall <br>0x18019e56a: add rsp, 0x38<br>0x18019e56e: imul eax, r13d, 0xfffff698 | no primitive cue; first insn: 0x18019e568: syscall  |
| `0x18019ed4f` | bdll | **CONTEXT_OK** | 0x18019ed4f: syscall <br>0x18019ed51: add rsp, 0x60<br>0x18019ed55: mov r15, qword ptr [rsp + 0x30] | no primitive cue; first insn: 0x18019ed4f: syscall  |
| `0x18019f321` | bdll | **CONTEXT_OK** | 0x18019f321: syscall <br>0x18019f323: imul edx, r14d, 0xcfd19ad6<br>0x18019f32a: xor edx, 0x8c283265 | no primitive cue; first insn: 0x18019f321: syscall  |
| `0x1801a1fad` | bdll | **CONTEXT_OK** | 0x1801a1fad: syscall <br>0x1801a1faf: add rsp, 0x30<br>0x1801a1fb3: pop rbx | no primitive cue; first insn: 0x1801a1fad: syscall  |
| `0x1801a216c` | bdll | **CONTEXT_OK** | 0x1801a216c: syscall <br>0x1801a216e: add rsp, 0x30<br>0x1801a2172: mov ebp, eax | no primitive cue; first insn: 0x1801a216c: syscall  |
| `0x1801a24c1` | bdll | **CONTEXT_OK** | 0x1801a24c1: syscall <br>0x1801a24c3: add rsp, 0x38<br>0x1801a24c7: mov ebx, eax | no primitive cue; first insn: 0x1801a24c1: syscall  |
| `0x1801a27f5` | bdll | **CONTEXT_OK** | 0x1801a27f5: syscall <br>0x1801a27f7: mov ebp, eax<br>0x1801a27f9: imul eax, r13d, 0x12a3787f | no primitive cue; first insn: 0x1801a27f5: syscall  |
| `0x1801a2c3f` | bdll | **CONTEXT_OK** | 0x1801a2c3f: syscall <br>0x1801a2c41: add rsp, 0x30<br>0x1801a2c45: imul edi, ebp, 0x1a9027f | no primitive cue; first insn: 0x1801a2c3f: syscall  |
| `0x1801a2e36` | bdll | **CONTEXT_OK** | 0x1801a2e36: syscall <br>0x1801a2e38: add rsp, 0x30<br>0x1801a2e3c: mov r13d, eax | no primitive cue; first insn: 0x1801a2e36: syscall  |
| `0x1801a31b3` | bdll | **CONTEXT_OK** | 0x1801a31b3: syscall <br>0x1801a31b5: add rsp, 0x38<br>0x1801a31b9: mov ebx, eax | no primitive cue; first insn: 0x1801a31b3: syscall  |
| `0x1801a34db` | bdll | **CONTEXT_OK** | 0x1801a34db: syscall <br>0x1801a34dd: add rsp, 0x28<br>0x1801a34e1: pop rbx | no primitive cue; first insn: 0x1801a34db: syscall  |
| `0x1801a362f` | bdll | **CONTEXT_OK** | 0x1801a362f: syscall <br>0x1801a3631: mov ebx, eax<br>0x1801a3633: imul eax, r12d, 0xbc3810bb | no primitive cue; first insn: 0x1801a362f: syscall  |
| `0x1801ab3fe` | bdll | **CONTEXT_OK** | 0x1801ab3fe: syscall <br>0x1801ab400: cmp ebx, r14d<br>0x1801ab403: setg al | no primitive cue; first insn: 0x1801ab3fe: syscall  |
| `0x1801ab8e3` | bdll | **CONTEXT_OK** | 0x1801ab8e3: syscall <br>0x1801ab8e5: imul r15d, r12d, 0x588cea18<br>0x1801ab8ec: xor r15d, 0xb59eccd7 | no primitive cue; first insn: 0x1801ab8e3: syscall  |
| `0x1801ab98c` | bdll | **CONTEXT_OK** | 0x1801ab98c: syscall <br>0x1801ab98e: cmp eax, r15d<br>0x1801ab991: setg r14b | no primitive cue; first insn: 0x1801ab98c: syscall  |
| `0x1801aba20` | bdll | **CONTEXT_OK** | 0x1801aba20: syscall <br>0x1801aba22: mov eax, r14d<br>0x1801aba25: add rsp, 0x48 | no primitive cue; first insn: 0x1801aba20: syscall  |
| `0x1801abb5a` | bdll | **CONTEXT_OK** | 0x1801abb5a: syscall <br>0x1801abb5c: mov al, 1<br>0x1801abb5e: add rsp, 0x28 | no primitive cue; first insn: 0x1801abb5a: syscall  |
| `0x1801ac06d` | bdll | **CONTEXT_OK** | 0x1801ac06d: syscall <br>0x1801ac06f: mov eax, ebx<br>0x1801ac071: add rsp, 0x268 | no primitive cue; first insn: 0x1801ac06d: syscall  |
| `0x1801bb42b` | bdll | **CONTEXT_OK** | 0x1801bb42b: syscall <br>0x1801bb42d: jmp 0x1801bb3f6<br>0x1801bb42f: int3  | no primitive cue; first insn: 0x1801bb42b: syscall  |
| `0x1801bce06` | bdll | **CONTEXT_OK** | 0x1801bce06: syscall <br>0x1801bce08: add rsp, 0x30<br>0x1801bce0c: pop rbx | no primitive cue; first insn: 0x1801bce06: syscall  |
| `0x1801cf3df` | bdll | **CONTEXT_OK** | 0x1801cf3df: syscall <br>0x1801cf3e1: jmp 0x1801cf1ea<br>0x1801cf3e6: jmp 0x1803f1a26 | no primitive cue; first insn: 0x1801cf3df: syscall  |
| `0x1801dbf3d` | bdll | **CONTEXT_OK** | 0x1801dbf3d: syscall <br>0x1801dbf3f: xor ebp, ebp<br>0x1801dbf41: jmp 0x1801dbf46 | no primitive cue; first insn: 0x1801dbf3d: syscall  |
| `0x1801f63bd` | bdll | **CONTEXT_OK** | 0x1801f63bd: syscall <br>0x1801f63bf: add rsp, 0x60<br>0x1801f63c3: mov ebp, eax | no primitive cue; first insn: 0x1801f63bd: syscall  |
| `0x1801f7187` | bdll | **CONTEXT_OK** | 0x1801f7187: syscall <br>0x1801f7189: add rsp, 0x30<br>0x1801f718d: mov edi, eax | no primitive cue; first insn: 0x1801f7187: syscall  |
| `0x1801fe15d` | bdll | **CONTEXT_OK** | 0x1801fe15d: syscall <br>0x1801fe15f: adc byte ptr [rax], al<br>0x1801fe161: sub rsi, rax | no primitive cue; first insn: 0x1801fe15d: syscall  |
| `0x180212b90` | bdll | **CONTEXT_OK** | 0x180212b90: syscall <br>0x180212b92: imul ecx, r13d, 0x648a1eee<br>0x180212b99: xor ecx, 0x53dba004 | no primitive cue; first insn: 0x180212b90: syscall  |
| `0x180212d2a` | bdll | **CONTEXT_OK** | 0x180212d2a: syscall <br>0x180212d2c: imul ecx, r13d, 0x648a1eee<br>0x180212d33: xor ecx, 0x53dba004 | no primitive cue; first insn: 0x180212d2a: syscall  |
| `0x180212ec4` | bdll | **CONTEXT_OK** | 0x180212ec4: syscall <br>0x180212ec6: imul ecx, r13d, 0x648a1eee<br>0x180212ecd: xor ecx, 0x53dba004 | no primitive cue; first insn: 0x180212ec4: syscall  |
| `0x180213036` | bdll | **CONTEXT_OK** | 0x180213036: syscall <br>0x180213038: imul ecx, r13d, 0x648a1eee<br>0x18021303f: xor ecx, 0x53dba004 | no primitive cue; first insn: 0x180213036: syscall  |
| `0x1802131a8` | bdll | **CONTEXT_OK** | 0x1802131a8: syscall <br>0x1802131aa: imul ecx, r13d, 0x648a1eee<br>0x1802131b1: xor ecx, 0x53dba004 | no primitive cue; first insn: 0x1802131a8: syscall  |
| `0x18021338d` | bdll | **CONTEXT_OK** | 0x18021338d: syscall <br>0x18021338f: add rsp, 0x30<br>0x180213393: mov r14d, eax | no primitive cue; first insn: 0x18021338d: syscall  |
| `0x18022091c` | bdll | **CONTEXT_OK** | 0x18022091c: syscall <br>0x18022091e: add rsp, 0x50<br>0x180220922: mov ecx, eax | no primitive cue; first insn: 0x18022091c: syscall  |
| `0x180223651` | bdll | **CONTEXT_OK** | 0x180223651: syscall <br>0x180223653: add rsp, 0x20<br>0x180223657: pop rbx | no primitive cue; first insn: 0x180223651: syscall  |
| `0x180240ff0` | bdll | **CONTEXT_OK** | 0x180240ff0: syscall <br>0x180240ff2: add byte ptr [rbx + rcx*4 - 0x35], cl<br>0x180240ff6: mov r8, rsi | no primitive cue; first insn: 0x180240ff0: syscall  |
| `0x180390dcd` | bdll | **CONTEXT_OK** | 0x180390dcd: syscall <br>0x180390dcf: lea rsp, [rsp - 0x1c0]<br>0x180390dd7: call 0x180390136 | no primitive cue; first insn: 0x180390dcd: syscall  |
| `0x180391758` | bdll | **CONTEXT_OK** | 0x180391758: syscall <br>0x18039175a: lea rsp, [rsp - 0x1c0]<br>0x180391762: call 0x180390136 | no primitive cue; first insn: 0x180391758: syscall  |
| `0x180391d87` | bdll | **CONTEXT_OK** | 0x180391d87: syscall <br>0x180391d89: lea rsp, [rsp - 0x1c0]<br>0x180391d91: call 0x180390136 | no primitive cue; first insn: 0x180391d87: syscall  |
| `0x180394794` | bdll | **CONTEXT_OK** | 0x180394794: syscall <br>0x180394796: lea rsp, [rsp - 0x1c0]<br>0x18039479e: call 0x1803902dd | no primitive cue; first insn: 0x180394794: syscall  |
| `0x180394e67` | bdll | **CONTEXT_OK** | 0x180394e67: syscall <br>0x180394e69: lea rsp, [rsp - 0x1c0]<br>0x180394e71: call 0x1803902dd | no primitive cue; first insn: 0x180394e67: syscall  |
| `0x180395583` | bdll | **CONTEXT_OK** | 0x180395583: syscall <br>0x180395585: lea rsp, [rsp - 0x1c0]<br>0x18039558d: call 0x180390136 | no primitive cue; first insn: 0x180395583: syscall  |
| `0x180396368` | bdll | **CONTEXT_OK** | 0x180396368: syscall <br>0x18039636a: lea rsp, [rsp - 0x1c0]<br>0x180396372: call 0x180390136 | no primitive cue; first insn: 0x180396368: syscall  |
| `0x18039703c` | bdll | **CONTEXT_OK** | 0x18039703c: syscall <br>0x18039703e: lea rsp, [rsp - 0x1c0]<br>0x180397046: call 0x1803902dd | no primitive cue; first insn: 0x18039703c: syscall  |
| `0x180398377` | bdll | **CONTEXT_OK** | 0x180398377: syscall <br>0x180398379: mov qword ptr [r12], rax<br>0x18039837d: and rsp, 0xfffffffffffffff0 | no primitive cue; first insn: 0x180398377: syscall  |
| `0x18039c0e1` | bdll | **CONTEXT_OK** | 0x18039c0e1: syscall <br>0x18039c0e3: lea rsp, [rsp - 0x1c0]<br>0x18039c0eb: call 0x180390136 | no primitive cue; first insn: 0x18039c0e1: syscall  |
| `0x18039c5c8` | bdll | **CONTEXT_OK** | 0x18039c5c8: syscall <br>0x18039c5ca: lea rsp, [rsp - 0x1c0]<br>0x18039c5d2: call 0x180390136 | no primitive cue; first insn: 0x18039c5c8: syscall  |
| `0x18039cd07` | bdll | **CONTEXT_OK** | 0x18039cd07: syscall <br>0x18039cd09: lea rsp, [rsp - 0x1c0]<br>0x18039cd11: call 0x1803902dd | no primitive cue; first insn: 0x18039cd07: syscall  |
| `0x18039d278` | bdll | **CONTEXT_OK** | 0x18039d278: syscall <br>0x18039d27a: lea rsp, [rsp - 0x1c0]<br>0x18039d282: call 0x180390136 | no primitive cue; first insn: 0x18039d278: syscall  |
| `0x18039db45` | bdll | **CONTEXT_OK** | 0x18039db45: syscall <br>0x18039db47: lea rsp, [rsp - 0x1c0]<br>0x18039db4f: call 0x180390136 | no primitive cue; first insn: 0x18039db45: syscall  |
| `0x18039ffbd` | bdll | **CONTEXT_OK** | 0x18039ffbd: syscall <br>0x18039ffbf: lea rsp, [rsp - 0x1c0]<br>0x18039ffc7: call 0x180390136 | no primitive cue; first insn: 0x18039ffbd: syscall  |
| `0x1803a1578` | bdll | **CONTEXT_OK** | 0x1803a1578: syscall <br>0x1803a157a: lea rsp, [rsp - 0x1c0]<br>0x1803a1582: call 0x1803902dd | no primitive cue; first insn: 0x1803a1578: syscall  |
| `0x1803a2f54` | bdll | **CONTEXT_OK** | 0x1803a2f54: syscall <br>0x1803a2f56: lea rsp, [rsp - 0x1c0]<br>0x1803a2f5e: call 0x180390136 | no primitive cue; first insn: 0x1803a2f54: syscall  |
| `0x1803a4a11` | bdll | **CONTEXT_OK** | 0x1803a4a11: syscall <br>0x1803a4a13: lea rsp, [rsp - 0x1c0]<br>0x1803a4a1b: call 0x1803902dd | no primitive cue; first insn: 0x1803a4a11: syscall  |
| `0x1803a5bed` | bdll | **CONTEXT_OK** | 0x1803a5bed: syscall <br>0x1803a5bef: lea rsp, [rsp - 0x1c0]<br>0x1803a5bf7: call 0x1803902dd | no primitive cue; first insn: 0x1803a5bed: syscall  |
| `0x1803a7584` | bdll | **CONTEXT_OK** | 0x1803a7584: syscall <br>0x1803a7586: lea rsp, [rsp - 0x1c0]<br>0x1803a758e: call 0x1803902dd | no primitive cue; first insn: 0x1803a7584: syscall  |
| `0x1803a9589` | bdll | **CONTEXT_OK** | 0x1803a9589: syscall <br>0x1803a958b: lea rsp, [rsp - 0x1c0]<br>0x1803a9593: call 0x1803902dd | no primitive cue; first insn: 0x1803a9589: syscall  |
| `0x1803aa089` | bdll | **CONTEXT_OK** | 0x1803aa089: syscall <br>0x1803aa08b: lea rsp, [rsp - 0x1c0]<br>0x1803aa093: call 0x180390136 | no primitive cue; first insn: 0x1803aa089: syscall  |
| `0x1803ab17a` | bdll | **CONTEXT_OK** | 0x1803ab17a: syscall <br>0x1803ab17c: lea rsp, [rsp - 0x1c0]<br>0x1803ab184: call 0x1803902dd | no primitive cue; first insn: 0x1803ab17a: syscall  |
| `0x1803ac720` | bdll | **CONTEXT_OK** | 0x1803ac720: syscall <br>0x1803ac722: lea rsp, [rsp - 0x1c0]<br>0x1803ac72a: call 0x180390136 | no primitive cue; first insn: 0x1803ac720: syscall  |
| `0x1803ae5c9` | bdll | **CONTEXT_OK** | 0x1803ae5c9: syscall <br>0x1803ae5cb: lea rsp, [rsp - 0x1c0]<br>0x1803ae5d3: call 0x180390136 | no primitive cue; first insn: 0x1803ae5c9: syscall  |
| `0x1803aeca6` | bdll | **CONTEXT_OK** | 0x1803aeca6: syscall <br>0x1803aeca8: lea rsp, [rsp - 0x1c0]<br>0x1803aecb0: call 0x180390136 | no primitive cue; first insn: 0x1803aeca6: syscall  |
| `0x1803b0542` | bdll | **CONTEXT_OK** | 0x1803b0542: syscall <br>0x1803b0544: lea rsp, [rsp - 0x1c0]<br>0x1803b054c: call 0x1803902dd | no primitive cue; first insn: 0x1803b0542: syscall  |
| `0x1803b07a0` | bdll | **CONTEXT_OK** | 0x1803b07a0: syscall <br>0x1803b07a2: lea rsp, [rsp - 0x1c0]<br>0x1803b07aa: call 0x180390136 | no primitive cue; first insn: 0x1803b07a0: syscall  |
| `0x1803b5f68` | bdll | **CONTEXT_OK** | 0x1803b5f68: syscall <br>0x1803b5f6a: lea rsp, [rsp - 0x1c0]<br>0x1803b5f72: call 0x180390136 | no primitive cue; first insn: 0x1803b5f68: syscall  |
| `0x1803b6ff9` | bdll | **CONTEXT_OK** | 0x1803b6ff9: syscall <br>0x1803b6ffb: lea rsp, [rsp - 0x1c0]<br>0x1803b7003: call 0x180390136 | no primitive cue; first insn: 0x1803b6ff9: syscall  |
| `0x1803b7bb1` | bdll | **CONTEXT_OK** | 0x1803b7bb1: syscall <br>0x1803b7bb3: lea rsp, [rsp - 0x1c0]<br>0x1803b7bbb: call 0x180390136 | no primitive cue; first insn: 0x1803b7bb1: syscall  |
| `0x1803b8a87` | bdll | **CONTEXT_OK** | 0x1803b8a87: syscall <br>0x1803b8a89: lea rsp, [rsp - 0x1c0]<br>0x1803b8a91: call 0x180390136 | no primitive cue; first insn: 0x1803b8a87: syscall  |
| `0x1803b96bd` | bdll | **CONTEXT_OK** | 0x1803b96bd: syscall <br>0x1803b96bf: lea rsp, [rsp - 0x1c0]<br>0x1803b96c7: call 0x180390136 | no primitive cue; first insn: 0x1803b96bd: syscall  |
| `0x1803b9a15` | bdll | **CONTEXT_OK** | 0x1803b9a15: syscall <br>0x1803b9a17: lea rsp, [rsp - 0x1c0]<br>0x1803b9a1f: call 0x180390136 | no primitive cue; first insn: 0x1803b9a15: syscall  |
| `0x1803b9d77` | bdll | **CONTEXT_OK** | 0x1803b9d77: syscall <br>0x1803b9d79: lea rsp, [rsp - 0x1c0]<br>0x1803b9d81: call 0x180390136 | no primitive cue; first insn: 0x1803b9d77: syscall  |
| `0x1803ba07f` | bdll | **CONTEXT_OK** | 0x1803ba07f: syscall <br>0x1803ba081: lea rsp, [rsp - 0x1c0]<br>0x1803ba089: call 0x1803902dd | no primitive cue; first insn: 0x1803ba07f: syscall  |
| `0x1803bbd9e` | bdll | **CONTEXT_OK** | 0x1803bbd9e: syscall <br>0x1803bbda0: lea rsp, [rsp - 0x1c0]<br>0x1803bbda8: call 0x1803902dd | no primitive cue; first insn: 0x1803bbd9e: syscall  |
| `0x1803bdcbe` | bdll | **CONTEXT_OK** | 0x1803bdcbe: syscall <br>0x1803bdcc0: lea rsp, [rsp - 0x1c0]<br>0x1803bdcc8: call 0x180390136 | no primitive cue; first insn: 0x1803bdcbe: syscall  |
| `0x1803be9cd` | bdll | **CONTEXT_OK** | 0x1803be9cd: syscall <br>0x1803be9cf: lea rsp, [rsp - 0x1c0]<br>0x1803be9d7: call 0x1803902dd | no primitive cue; first insn: 0x1803be9cd: syscall  |
| `0x1803bea88` | bdll | **CONTEXT_OK** | 0x1803bea88: syscall <br>0x1803bea8a: lea rsp, [rsp - 0x1c0]<br>0x1803bea92: call 0x180390136 | no primitive cue; first insn: 0x1803bea88: syscall  |
| `0x1803bed54` | bdll | **CONTEXT_OK** | 0x1803bed54: syscall <br>0x1803bed56: lea rsp, [rsp - 0x1c0]<br>0x1803bed5e: call 0x1803902dd | no primitive cue; first insn: 0x1803bed54: syscall  |
| `0x1803c0b55` | bdll | **CONTEXT_OK** | 0x1803c0b55: syscall <br>0x1803c0b57: lea rsp, [rsp - 0x1c0]<br>0x1803c0b5f: call 0x180390136 | no primitive cue; first insn: 0x1803c0b55: syscall  |
| `0x1803c0d87` | bdll | **CONTEXT_OK** | 0x1803c0d87: syscall <br>0x1803c0d89: lea rsp, [rsp - 0x1c0]<br>0x1803c0d91: call 0x180390136 | no primitive cue; first insn: 0x1803c0d87: syscall  |
| `0x1803c11ef` | bdll | **CONTEXT_OK** | 0x1803c11ef: syscall <br>0x1803c11f1: lea rsp, [rsp - 0x1c0]<br>0x1803c11f9: call 0x180390136 | no primitive cue; first insn: 0x1803c11ef: syscall  |
| `0x1803c2d55` | bdll | **CONTEXT_OK** | 0x1803c2d55: syscall <br>0x1803c2d57: lea rsp, [rsp - 0x1c0]<br>0x1803c2d5f: call 0x180390136 | no primitive cue; first insn: 0x1803c2d55: syscall  |
| `0x1803c7d15` | bdll | **CONTEXT_OK** | 0x1803c7d15: syscall <br>0x1803c7d17: lea rsp, [rsp - 0x1c0]<br>0x1803c7d1f: call 0x180390136 | no primitive cue; first insn: 0x1803c7d15: syscall  |
| `0x1803c7ff6` | bdll | **CONTEXT_OK** | 0x1803c7ff6: syscall <br>0x1803c7ff8: lea rsp, [rsp - 0x1c0]<br>0x1803c8000: call 0x1803902dd | no primitive cue; first insn: 0x1803c7ff6: syscall  |
| `0x1803cdd20` | bdll | **CONTEXT_OK** | 0x1803cdd20: syscall <br>0x1803cdd22: lea rsp, [rsp - 0x1c0]<br>0x1803cdd2a: call 0x180390136 | no primitive cue; first insn: 0x1803cdd20: syscall  |
| `0x1803cdf72` | bdll | **CONTEXT_OK** | 0x1803cdf72: syscall <br>0x1803cdf74: lea rsp, [rsp - 0x1c0]<br>0x1803cdf7c: call 0x180390136 | no primitive cue; first insn: 0x1803cdf72: syscall  |
| `0x1803cfbd1` | bdll | **CONTEXT_OK** | 0x1803cfbd1: syscall <br>0x1803cfbd3: lea rsp, [rsp - 0x1c0]<br>0x1803cfbdb: call 0x180390136 | no primitive cue; first insn: 0x1803cfbd1: syscall  |
| `0x1803d0b0a` | bdll | **CONTEXT_OK** | 0x1803d0b0a: syscall <br>0x1803d0b0c: lea rsp, [rsp - 0x1c0]<br>0x1803d0b14: call 0x180390136 | no primitive cue; first insn: 0x1803d0b0a: syscall  |
| `0x1803d1c03` | bdll | **CONTEXT_OK** | 0x1803d1c03: syscall <br>0x1803d1c05: lea rsp, [rsp - 0x1c0]<br>0x1803d1c0d: call 0x1803902dd | no primitive cue; first insn: 0x1803d1c03: syscall  |
| `0x1803d2c64` | bdll | **CONTEXT_OK** | 0x1803d2c64: syscall <br>0x1803d2c66: lea rsp, [rsp - 0x1c0]<br>0x1803d2c6e: call 0x180390136 | no primitive cue; first insn: 0x1803d2c64: syscall  |
| `0x1803d547a` | bdll | **CONTEXT_OK** | 0x1803d547a: syscall <br>0x1803d547c: lea rsp, [rsp - 0x1c0]<br>0x1803d5484: call 0x180390136 | no primitive cue; first insn: 0x1803d547a: syscall  |
| `0x1803d6092` | bdll | **CONTEXT_OK** | 0x1803d6092: syscall <br>0x1803d6094: lea rsp, [rsp - 0x1c0]<br>0x1803d609c: call 0x1803902dd | no primitive cue; first insn: 0x1803d6092: syscall  |
| `0x1803d952c` | bdll | **CONTEXT_OK** | 0x1803d952c: syscall <br>0x1803d952e: lea rsp, [rsp - 0x1c0]<br>0x1803d9536: call 0x180390136 | no primitive cue; first insn: 0x1803d952c: syscall  |
| `0x1803dacbb` | bdll | **CONTEXT_OK** | 0x1803dacbb: syscall <br>0x1803dacbd: lea rsp, [rsp - 0x1c0]<br>0x1803dacc5: call 0x180390136 | no primitive cue; first insn: 0x1803dacbb: syscall  |
| `0x1803e3742` | bdll | **CONTEXT_OK** | 0x1803e3742: syscall <br>0x1803e3744: lea rsp, [rsp - 0x1c0]<br>0x1803e374c: call 0x180390136 | no primitive cue; first insn: 0x1803e3742: syscall  |
| `0x1803e46ea` | bdll | **CONTEXT_OK** | 0x1803e46ea: syscall <br>0x1803e46ec: lea rsp, [rsp - 0x1c0]<br>0x1803e46f4: call 0x1803902dd | no primitive cue; first insn: 0x1803e46ea: syscall  |
| `0x1803e7a2e` | bdll | **CONTEXT_OK** | 0x1803e7a2e: syscall <br>0x1803e7a30: lea rsp, [rsp - 0x1c0]<br>0x1803e7a38: call 0x180390136 | no primitive cue; first insn: 0x1803e7a2e: syscall  |
| `0x1803e8083` | bdll | **CONTEXT_OK** | 0x1803e8083: syscall <br>0x1803e8085: lea rsp, [rsp - 0x1c0]<br>0x1803e808d: call 0x1803902dd | no primitive cue; first insn: 0x1803e8083: syscall  |
| `0x1803e849b` | bdll | **CONTEXT_OK** | 0x1803e849b: syscall <br>0x1803e849d: lea rsp, [rsp - 0x1c0]<br>0x1803e84a5: call 0x180390136 | no primitive cue; first insn: 0x1803e849b: syscall  |
| `0x1803ec06b` | bdll | **CONTEXT_OK** | 0x1803ec06b: syscall <br>0x1803ec06d: lea rsp, [rsp - 0x1c0]<br>0x1803ec075: call 0x1803902dd | no primitive cue; first insn: 0x1803ec06b: syscall  |
| `0x1803ecead` | bdll | **CONTEXT_OK** | 0x1803ecead: syscall <br>0x1803eceaf: lea rsp, [rsp - 0x1c0]<br>0x1803eceb7: call 0x1803902dd | no primitive cue; first insn: 0x1803ecead: syscall  |
| `0x1803ef726` | bdll | **CONTEXT_OK** | 0x1803ef726: syscall <br>0x1803ef728: lea rsp, [rsp - 0x1c0]<br>0x1803ef730: call 0x1803902dd | no primitive cue; first insn: 0x1803ef726: syscall  |
| `0x1803f097d` | bdll | **CONTEXT_OK** | 0x1803f097d: syscall <br>0x1803f097f: lea rsp, [rsp - 0x1c0]<br>0x1803f0987: call 0x180390136 | no primitive cue; first insn: 0x1803f097d: syscall  |
| `0x1803f179a` | bdll | **CONTEXT_OK** | 0x1803f179a: syscall <br>0x1803f179c: lea rsp, [rsp - 0x1c0]<br>0x1803f17a4: call 0x180390136 | no primitive cue; first insn: 0x1803f179a: syscall  |
| `0x1803f48a2` | bdll | **CONTEXT_OK** | 0x1803f48a2: syscall <br>0x1803f48a4: lea rsp, [rsp - 0x1c0]<br>0x1803f48ac: call 0x1803902dd | no primitive cue; first insn: 0x1803f48a2: syscall  |
| `0x1803f4f26` | bdll | **CONTEXT_OK** | 0x1803f4f26: syscall <br>0x1803f4f28: lea rsp, [rsp - 0x1c0]<br>0x1803f4f30: call 0x1803902dd | no primitive cue; first insn: 0x1803f4f26: syscall  |
| `0x1803f4f52` | bdll | **CONTEXT_OK** | 0x1803f4f52: syscall <br>0x1803f4f54: lea rsp, [rsp - 0x1c0]<br>0x1803f4f5c: call 0x180390136 | no primitive cue; first insn: 0x1803f4f52: syscall  |
| `0x1803f64f4` | bdll | **CONTEXT_OK** | 0x1803f64f4: syscall <br>0x1803f64f6: lea rsp, [rsp - 0x1c0]<br>0x1803f64fe: call 0x1803902dd | no primitive cue; first insn: 0x1803f64f4: syscall  |
| `0x1803f7a57` | bdll | **CONTEXT_OK** | 0x1803f7a57: syscall <br>0x1803f7a59: lea rsp, [rsp - 0x1c0]<br>0x1803f7a61: call 0x180390136 | no primitive cue; first insn: 0x1803f7a57: syscall  |
| `0x1803f979d` | bdll | **CONTEXT_OK** | 0x1803f979d: syscall <br>0x1803f979f: lea rsp, [rsp - 0x1c0]<br>0x1803f97a7: call 0x180390136 | no primitive cue; first insn: 0x1803f979d: syscall  |
| `0x1803fb340` | bdll | **CONTEXT_OK** | 0x1803fb340: syscall <br>0x1803fb342: lea rsp, [rsp - 0x1c0]<br>0x1803fb34a: call 0x1803902dd | no primitive cue; first insn: 0x1803fb340: syscall  |
| `0x18040006a` | bdll | **CONTEXT_OK** | 0x18040006a: syscall <br>0x18040006c: lea rsp, [rsp - 0x1c0]<br>0x180400074: call 0x1803902dd | no primitive cue; first insn: 0x18040006a: syscall  |
| `0x180400466` | bdll | **CONTEXT_OK** | 0x180400466: syscall <br>0x180400468: lea rsp, [rsp - 0x1c0]<br>0x180400470: call 0x180390136 | no primitive cue; first insn: 0x180400466: syscall  |
| `0x180400535` | bdll | **CONTEXT_OK** | 0x180400535: syscall <br>0x180400537: lea rsp, [rsp - 0x1c0]<br>0x18040053f: call 0x180390136 | no primitive cue; first insn: 0x180400535: syscall  |
| `0x180404021` | bdll | **CONTEXT_OK** | 0x180404021: syscall <br>0x180404023: lea rsp, [rsp - 0x1c0]<br>0x18040402b: call 0x180390136 | no primitive cue; first insn: 0x180404021: syscall  |
| `0x180404e1a` | bdll | **CONTEXT_OK** | 0x180404e1a: syscall <br>0x180404e1c: lea rsp, [rsp - 0x1c0]<br>0x180404e24: call 0x180390136 | no primitive cue; first insn: 0x180404e1a: syscall  |
| `0x180405035` | bdll | **CONTEXT_OK** | 0x180405035: syscall <br>0x180405037: lea rsp, [rsp - 0x1c0]<br>0x18040503f: call 0x180390136 | no primitive cue; first insn: 0x180405035: syscall  |
| `0x180408260` | bdll | **CONTEXT_OK** | 0x180408260: syscall <br>0x180408262: lea rsp, [rsp - 0x1c0]<br>0x18040826a: call 0x180390136 | no primitive cue; first insn: 0x180408260: syscall  |
| `0x180409462` | bdll | **CONTEXT_OK** | 0x180409462: syscall <br>0x180409464: lea rsp, [rsp - 0x1c0]<br>0x18040946c: call 0x1803902dd | no primitive cue; first insn: 0x180409462: syscall  |
| `0x18040a61c` | bdll | **CONTEXT_OK** | 0x18040a61c: syscall <br>0x18040a61e: lea rsp, [rsp - 0x1c0]<br>0x18040a626: call 0x1803902dd | no primitive cue; first insn: 0x18040a61c: syscall  |
| `0x18040b5ca` | bdll | **CONTEXT_OK** | 0x18040b5ca: syscall <br>0x18040b5cc: lea rsp, [rsp - 0x1c0]<br>0x18040b5d4: call 0x1803902dd | no primitive cue; first insn: 0x18040b5ca: syscall  |
| `0x18040b91d` | bdll | **CONTEXT_OK** | 0x18040b91d: syscall <br>0x18040b91f: lea rsp, [rsp - 0x1c0]<br>0x18040b927: call 0x180390136 | no primitive cue; first insn: 0x18040b91d: syscall  |
| `0x18043eb9a` | bdll | **CONTEXT_OK** | 0x18043eb9a: syscall <br>0x18043eb9c: sahf <br>0x18043eb9d: retf 0x3fad | no primitive cue; first insn: 0x18043eb9a: syscall  |
| `0x18045b8cd` | bdll | **CONTEXT_OK** | 0x18045b8cd: syscall <br>0x18045b8cf: mov word ptr [rcx + rsi - 0x3f], cs<br>0x18045b8d3: sub rcx, rax | no primitive cue; first insn: 0x18045b8cd: syscall  |
| `0x1804ae5b2` | bdll | **CONTEXT_OK** | 0x1804ae5b2: syscall <br>0x1804ae5b4: pop rbx<br>0x1804ae5b5: ret 0x3148 | no primitive cue; first insn: 0x1804ae5b2: syscall  |
| `0x1804c56aa` | bdll | **CONTEXT_OK** | 0x1804c56aa: syscall <br>0x1804c56ac: test byte ptr [r9 - 0x50f0b240], al<br>0x1804c56b3: ror dword ptr [rbx + rcx*4 - 0x43], 0x20 | no primitive cue; first insn: 0x1804c56aa: syscall  |
| `0x1804d9e6b` | bdll | **CONTEXT_OK** | 0x1804d9e6b: syscall <br>0x1804d9e6d: rcr dword ptr gs:[rax + 0x4a], 0xec<br>0x1804d9e73: add rcx, rax | no primitive cue; first insn: 0x1804d9e6b: syscall  |
| `0x1804de11c` | bdll | **CONTEXT_OK** | 0x1804de11c: syscall  | no primitive cue; first insn: 0x1804de11c: syscall  |
| `0x18057d665` | bdll | **CONTEXT_OK** | 0x18057d665: syscall <br>0x18057d667: xor rcx, r9<br>0x18057d66a: xor r11, r10 | no primitive cue; first insn: 0x18057d665: syscall  |
| `0x1805b0658` | bdll | **CONTEXT_OK** | 0x1805b0658: syscall  | no primitive cue; first insn: 0x1805b0658: syscall  |
| `0x1805f55cc` | bdll | **CONTEXT_OK** | 0x1805f55cc: syscall <br>0x1805f55ce: mov dl, 0x2c<br>0x1805f55d0: movabs byte ptr [0x950348d6af0f48f2], al | no primitive cue; first insn: 0x1805f55cc: syscall  |
| `0x180667bf3` | bdll | **CONTEXT_OK** | 0x180667bf3: syscall  | no primitive cue; first insn: 0x180667bf3: syscall  |
| `0x180677856` | bdll | **CONTEXT_OK** | 0x180677856: syscall <br>0x180677858: add rdx, r9<br>0x18067785b: xor r8, rdi | no primitive cue; first insn: 0x180677856: syscall  |
| `0x1806a2418` | bdll | **CONTEXT_OK** | 0x1806a2418: syscall <br>0x1806a241a: xor eax, 0x41c4a84b<br>0x1806a241f: mov eax, ecx | no primitive cue; first insn: 0x1806a2418: syscall  |
| `0x18070c2f2` | bdll | **CONTEXT_OK** | 0x18070c2f2: syscall <br>0x18070c2f4: push rdi<br>0x18070c2f5: enter -0x47a, -0x77 | no primitive cue; first insn: 0x18070c2f2: syscall  |
| `0x180829566` | bdll | **CONTEXT_OK** | 0x180829566: syscall <br>0x180829568: outsb dx, byte ptr [rsi]<br>0x180829569: add rcx, qword ptr [rbp - 0x60] | no primitive cue; first insn: 0x180829566: syscall  |
| `0x180897159` | bdll | **CONTEXT_OK** | 0x180897159: syscall  | no primitive cue; first insn: 0x180897159: syscall  |
| `0x1808e2b30` | bdll | **CONTEXT_OK** | 0x1808e2b30: syscall <br>0x1808e2b32: add rsi, rdx<br>0x1808e2b35: imul rsi, qword ptr [rbp - 0x40] | no primitive cue; first insn: 0x1808e2b30: syscall  |
| `0x180a3de09` | bdll | **CONTEXT_OK** | 0x180a3de09: syscall <br>0x180a3de0b: jbe 0x180a3de11<br>0x180a3de0d: in al, dx | no primitive cue; first insn: 0x180a3de09: syscall  |
| `0x180ae1c9f` | bdll | **CONTEXT_OK** | 0x180ae1c9f: syscall <br>0x180ae1ca1: sal edi, 1<br>0x180ae1ca3: mov bh, 0xe0 | no primitive cue; first insn: 0x180ae1c9f: syscall  |
| `0x180b120ea` | bdll | **CONTEXT_OK** | 0x180b120ea: syscall <br>0x180b120ec: movabs byte ptr [0x3fffba410f1eb9], al<br>0x180b120f5: add byte ptr [rcx + riz - 0x2e], al | no primitive cue; first insn: 0x180b120ea: syscall  |
| `0x180ce3ba1` | bdll | **CONTEXT_OK** | 0x180ce3ba1: syscall <br>0x180ce3ba3: out dx, al<br>0x180ce3ba4: je 0x180ce3bf8 | no primitive cue; first insn: 0x180ce3ba1: syscall  |
| `0x180cf53bd` | bdll | **CONTEXT_OK** | 0x180cf53bd: syscall <br>0x180cf53bf: dec dword ptr [rax + 1] | no primitive cue; first insn: 0x180cf53bd: syscall  |
| `0x180dd073e` | bdll | **CONTEXT_OK** | 0x180dd073e: syscall <br>0x180dd0740: popfq <br>0x180dd0741: jb 0x180dd078f | no primitive cue; first insn: 0x180dd073e: syscall  |
| `0x180e3356d` | bdll | **CONTEXT_OK** | 0x180e3356d: syscall <br>0x180e3356f: pop rbp<br>0x180e33570: insb byte ptr [rdi], dx | no primitive cue; first insn: 0x180e3356d: syscall  |
| `0x18110eeb6` | eossdk | **CONTEXT_OK** | 0x18110eeb6: pop rbx<br>0x18110eeb7: ret <br>0x18110eeb8: or ch, dl | no primitive cue; first insn: 0x18110eeb6: pop rbx |
| `0x181143ae7` | eossdk | **CONTEXT_OK** | 0x181143ae7: je 0x181143b17<br>0x181143ae9: mov eax, esi<br>0x181143aeb: lock xadd dword ptr [rbx + 8], eax | no primitive cue; first insn: 0x181143ae7: je 0x181143b17 |
| `0x18115c080` | eossdk | **CONTEXT_OK** | 0x18115c080: xadd dword ptr [rdi + 8], eax<br>0x18115c084: cmp eax, 1<br>0x18115c087: jne 0x18115c0ab | no primitive cue; first insn: 0x18115c080: xadd dword ptr [rdi + 8], eax |
| `0x1811cb4c3` | eossdk | **CONTEXT_OK** | 0x1811cb4c3: sal byte ptr [rbp + rcx + 0x48], cl<br>0x1811cb4c7: mov ecx, dword ptr [rip + 0x1b7669b]<br>0x1811cb4cd: mov rax, qword ptr [rcx] | no primitive cue; first insn: 0x1811cb4c3: sal byte ptr [rbp + rcx + 0x48], cl |
| `0x1811fe654` | eossdk | **CONTEXT_OK** | 0x1811fe654: add byte ptr [rax - 0x77], cl<br>0x1811fe657: mov ebp, 0x88<br>0x1811fe65c: lea rdx, [rsp + 0x50] | no primitive cue; first insn: 0x1811fe654: add byte ptr [rax - 0x77], cl |
| `0x1812697e9` | eossdk | **CONTEXT_OK** | 0x1812697e9: mov eax, dword ptr [rbx]<br>0x1812697eb: mov rcx, rbx<br>0x1812697ee: call qword ptr [rax] | no primitive cue; first insn: 0x1812697e9: mov eax, dword ptr [rbx] |
| `0x1812e2835` | eossdk | **CONTEXT_OK** | 0x1812e2835: mov byte ptr [rsp + 0x20], bl<br>0x1812e2839: jmp 0x1812e28e0<br>0x1812e283e: movss xmm2, dword ptr [rbp - 0x80] | no primitive cue; first insn: 0x1812e2835: mov byte ptr [rsp + 0x20], bl |
| `0x1812e5af4` | eossdk | **CONTEXT_OK** | 0x1812e5af4: lea rcx, [rbp - 0x70]<br>0x1812e5af8: test rax, rax<br>0x1812e5afb: cmovne rcx, rax | no primitive cue; first insn: 0x1812e5af4: lea rcx, [rbp - 0x70] |
| `0x1813064c1` | eossdk | **CONTEXT_OK** | 0x1813064c1: ror byte ptr [rax - 0x75], cl<br>0x1813064c4: or byte ptr [rax - 0x75], cl<br>0x1813064c7: and al, 0x70 | no primitive cue; first insn: 0x1813064c1: ror byte ptr [rax - 0x75], cl |
| `0x1813261af` | eossdk | **CONTEXT_OK** | 0x1813261af: add al, ch<br>0x1813261b1: imul ebp, edi, -0x71<br>0x1813261b4: dec dword ptr [rax - 0x73] | no primitive cue; first insn: 0x1813261af: add al, ch |
| `0x1813a4369` | eossdk | **CONTEXT_OK** | 0x1813a4369: add byte ptr [rax], al<br>0x1813a436b: mov rax, qword ptr [rcx]<br>0x1813a436e: call qword ptr [rax + 0x10] | no primitive cue; first insn: 0x1813a4369: add byte ptr [rax], al |
| `0x1813b6c6e` | eossdk | **CONTEXT_OK** | 0x1813b6c6e: and byte ptr [rax - 0x7b], cl<br>0x1813b6c71: sal byte ptr [rbp + rcx + 0x48], cl<br>0x1813b6c75: mov ecx, dword ptr [rip + 0x198aeed] | no primitive cue; first insn: 0x1813b6c6e: and byte ptr [rax - 0x7b], cl |
| `0x1813d8f49` | eossdk | **CONTEXT_OK** | 0x1813d8f49: call 0x180bf2b10<br>0x1813d8f4e: mov r15, qword ptr [rsp + 0x60]<br>0x1813d8f53: mov rdi, qword ptr [rsp + 0x80] | no primitive cue; first insn: 0x1813d8f49: call 0x180bf2b10 |
| `0x181433079` | eossdk | **CONTEXT_OK** | 0x181433079: mov eax, dword ptr [rbx]<br>0x18143307b: mov rcx, rbx<br>0x18143307e: call qword ptr [rax] | no primitive cue; first insn: 0x181433079: mov eax, dword ptr [rbx] |
| `0x181466063` | eossdk | **CONTEXT_OK** | 0x181466063: and al, 0x78<br>0x181466066: test rcx, rcx<br>0x181466069: je 0x181466082 | no primitive cue; first insn: 0x181466063: and al, 0x78 |
| `0x1814b9974` | eossdk | **CONTEXT_OK** | 0x1814b9974: xor r14d, r14d<br>0x1814b9977: movzx edx, bpl<br>0x1814b997b: mov qword ptr [rsi + rdi], r14 | no primitive cue; first insn: 0x1814b9974: xor r14d, r14d |
| `0x181511d01` | eossdk | **CONTEXT_OK** | 0x181511d01: mov eax, esp<br>0x181511d03: xor r14b, r14b<br>0x181511d06: mov rax, qword ptr [rcx] | no primitive cue; first insn: 0x181511d01: mov eax, esp |
| `0x18160d68a` | eossdk | **CONTEXT_OK** | 0x18160d68a: mov rax, qword ptr [rcx]<br>0x18160d68d: call qword ptr [rax + 0x10]<br>0x18160d690: mov rdx, qword ptr [rsp + 0x58] | no primitive cue; first insn: 0x18160d68a: mov rax, qword ptr [rcx] |
| `0x1816757c7` | eossdk | **CONTEXT_OK** | 0x1816757c7: loopne 0x1816757cf<br>0x1816757c9: add byte ptr [rax], al<br>0x1816757cb: test rax, rax | no primitive cue; first insn: 0x1816757c7: loopne 0x1816757cf |
| `0x18169b6b8` | eossdk | **CONTEXT_OK** | 0x18169b6b8: jne 0x18169b6c8<br>0x18169b6ba: mov rax, qword ptr [rbx]<br>0x18169b6bd: mov edx, 1 | no primitive cue; first insn: 0x18169b6b8: jne 0x18169b6c8 |
| `0x1816acc2e` | eossdk | **CONTEXT_OK** | 0x1816acc2e: mov eax, dword ptr [rcx]<br>0x1816acc30: call qword ptr [rax + 0x28]<br>0x1816acc33: mov r8, r12 | no primitive cue; first insn: 0x1816acc2e: mov eax, dword ptr [rcx] |
| `0x18177843f` | eossdk | **CONTEXT_OK** | 0x18177843f: rol byte ptr [rcx - 0x75], 0xc8<br>0x181778443: cmp edx, 0x800<br>0x181778449: mov r8d, ebp | no primitive cue; first insn: 0x18177843f: rol byte ptr [rcx - 0x75], 0xc8 |
| `0x18177f05f` | eossdk | **CONTEXT_OK** | 0x18177f05f: and al, 0x80<br>0x18177f061: add byte ptr [rax], al<br>0x18177f063: add byte ptr [rbp + rcx*4 + 0x4c], cl | no primitive cue; first insn: 0x18177f05f: and al, 0x80 |

## DETECTION_tpm_attestation.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0xfe1ff8` | unknown | **NOT_A_VA** | _(no decode)_ | 0xfe1ff8 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |

## DETECTION_window_mutex_blacklist.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x2b3efd12` | unknown | **NOT_A_VA** | _(no decode)_ | 0x2b3efd12 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |

## EAC_COMPLETE_DETECTION_MAP.md

| VA | binary | verdict | first insns (capstone-live) | note |
|---|---|---|---|---|
| `0x140272010` | driver | **VERIFIED** | 0x140272010: push rbx<br>0x140272012: sub rsp, 0x10<br>0x140272016: xor eax, eax | primitive ['cpuid', 'xgetbv'] present: 0x14027201a: cpuid  |
| `0x18022b994` | bdll | **VERIFIED** | 0x18022b994: xor eax, eax<br>0x18022b996: xor ecx, ecx<br>0x18022b998: cpuid  | primitive ['cpuid', 'xgetbv'] present: 0x18022b998: cpuid  |
| `0x140385232` | driver | **VERIFIED** | 0x140385232: rdmsr <br>0x140385234: mov r13b, 1<br>0x140385237: push r8 | primitive ['cpuid', 'rdmsr', 'sgdt'] present: 0x140385232: rdmsr  |
| `0x140389e16` | driver | **VERIFIED** | 0x140389e16: rdmsr <br>0x140389e18: push r8<br>0x140389e1a: movabs r8, 0xfffffffff2175618 | primitive ['cpuid', 'rdmsr', 'rdtsc', 'rdtscp', 'sgdt'] present: 0x140389e16: rdmsr  |
| `0x14038773a` | driver | **VERIFIED** | 0x14038773a: mov rax, qword ptr [rsi + 0x10]<br>0x14038773e: sgdt [rax]<br>0x140387741: rdtsc  | primitive ['rdmsr', 'rdtsc', 'rdtscp', 'sgdt', 'sidt'] present: 0x14038773e: sgdt [rax] |
| `0x18009fe53` | bdll | **VERIFIED** | 0x18009fe53: call r9<br>0x18009fe56: sidt [rax]<br>0x18009fe59: jmp 0x1800a207b | primitive ['rdtsc', 'rdtscp', 'sgdt', 'sidt'] present: 0x18009fe56: sidt [rax] |
| `0x432004` | svc | **CONTEXT_OK** | 0x432004: push 0x4bd528<br>0x432009: call dword ptr [0x4cc020]<br>0x43200f: test eax, eax | no primitive cue; first insn: 0x432004: push 0x4bd528 |
| `0x432019` | svc | **CONTEXT_OK** | 0x432019: call dword ptr [0x4cbfd0]<br>0x43201f: mov dword ptr [ebp - 0x9c], eax<br>0x432025: mov ebx, dword ptr [0x4cc028] | no primitive cue; first insn: 0x432019: call dword ptr [0x4cbfd0] |
| `0x1809eff5a` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x181726aa0` | eossdk | **CONTEXT_OK** | 0x181726aa0: call qword ptr [rip + 0x351732]<br>0x181726aa6: cmp eax, 0x6f<br>0x181726aa9: jne 0x181726afe | no primitive cue; first insn: 0x181726aa0: call qword ptr [rip + 0x351732] |
| `0x140214c95` | driver | **CONTEXT_OK** | 0x140214c95: mov edx, 0x572cf669 | no primitive cue; first insn: 0x140214c95: mov edx, 0x572cf669 |
| `0x1401a3461` | driver | **CONTEXT_OK** | 0x1401a3461: imul r11, r10<br>0x1401a3465: add r11, r15<br>0x1401a3468: add r11, rsi | no primitive cue; first insn: 0x1401a3461: imul r11, r10 |
| `0x1809d17a6` | bdll | **REJECTED** | 0x1809d17a6: xor edx, eax<br>0x1809d17a8: imul rdx, rax<br>0x1809d17ac: mov rcx, rdx | primitive ['cpuid'] NOT in first 16 insns |
| `0x14001abcc` | driver | **REJECTED** | 0x14001abcc: jne 0x14001ab53<br>0x14001abcf: mov rax, qword ptr [rsp + 0x20]<br>0x14001abd4: add rsp, 0xa8 | primitive ['in'] NOT in first 16 insns |
| `0x14038d000` | driver | **REJECTED** | 0x14038d000: jmp 0x14000ad87<br>0x14038d005: jmp 0x14000adc8<br>0x14038d00a: mov rbp, qword ptr [r12 + 0x1a0] | primitive ['in'] NOT in first 16 insns |
| `0x180094000` | bdll | **REJECTED** | 0x180094000: xchg dl, al<br>0x180094002: ficom word ptr [rdi]<br>0x180094004: jb 0x180094003 | primitive ['in'] NOT in first 16 insns |
| `0x180096400` | bdll | **REJECTED** | 0x180096400: mov ecx, 0xee53b703 | primitive ['in'] NOT in first 16 insns |
| `0x180092c72` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x180096383` | bdll | **CONTEXT_OK** | 0x180096383: shr ecx, 0x20<br>0x180096386: mov rcx, rdx<br>0x180096389: shr rcx, 0x3c | no primitive cue; first insn: 0x180096383: shr ecx, 0x20 |
| `0x180095c6c` | bdll | **CONTEXT_OK** | 0x180095c6c: mov eax, r9d<br>0x180095c6f: and eax, 0x1ff<br>0x180095c74: shr r9, 9 | no primitive cue; first insn: 0x180095c6c: mov eax, r9d |
| `0x1400d0f50` | driver | **REJECTED** | 0x1400d0f50: and al, 0<br>0x1400d0f52: neg rax<br>0x1400d0f55: mov rdx, qword ptr [rdx + rax] | primitive ['in'] NOT in first 16 insns |
| `0x1400d0f6f` | driver | **CONTEXT_OK** | 0x1400d0f6f: clc <br>0x1400d0f70: call rax<br>0x1400d0f72: movabs rcx, 0x8176212d75ecadaf | no primitive cue; first insn: 0x1400d0f6f: clc  |
| `0x1400d0f7f` | driver | **CONTEXT_OK** | 0x1400d0f7f: int 0x48<br>0x1400d0f81: mov edx, 0x705de572<br>0x1400d0f86: or esi, dword ptr [rdi - 4] | no primitive cue; first insn: 0x1400d0f7f: int 0x48 |
| `0x1400cfbd8` | driver | **CONTEXT_OK** | 0x1400cfbd8: jnp 0x1400cfc0b<br>0x1400cfbda: leave <br>0x1400cfbdb: cmp rsi, rax | no primitive cue; first insn: 0x1400cfbd8: jnp 0x1400cfc0b |
| `0x18001d471` | bdll | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x18001d49a` | bdll | **CONTEXT_OK** | 0x18001d49a: clc <br>0x18001d49b: cmp eax, 0x38df3c4f<br>0x18001d4a0: jne 0x18001d4b1 | no primitive cue; first insn: 0x18001d49a: clc  |
| `0x18001d4c3` | bdll | **CONTEXT_OK** | 0x18001d4c3: mov edx, esi<br>0x18001d4c5: mov r9, r13<br>0x18001d4c8: call r15 | no primitive cue; first insn: 0x18001d4c3: mov edx, esi |
| `0x180094dfe` | bdll | **CONTEXT_OK** | 0x180094dfe: mov qword ptr [rbp - 0xe8], rdx<br>0x180094e05: mov rdx, qword ptr [rdi + 0xc8]<br>0x180094e0c: mov qword ptr [rbp - 0x58], rdx | no primitive cue; first insn: 0x180094dfe: mov qword ptr [rbp - 0xe8], rdx |
| `0x180095e7a` | bdll | **CONTEXT_OK** | 0x180095e7a: imul rax, rcx<br>0x180095e7e: mov r9, rax<br>0x180095e81: shr r9, 0x20 | no primitive cue; first insn: 0x180095e7a: imul rax, rcx |
| `0x1800cd583` | bdll | **CONTEXT_OK** | 0x1800cd583: lea r15, [rip + 0x2373ca]<br>0x1800cd58a: mov al, 1<br>0x1800cd58c: cmp word ptr [rsi], 0 | no primitive cue; first insn: 0x1800cd583: lea r15, [rip + 0x2373ca] |
| `0x180304954` | bdll | **VERIFIED** | 0x180304954: push rbx<br>0x180304955: add byte ptr [rcx], bh<br>0x180304958: jae 0x18030495a | UTF-16LE wide string L'System32' present at VA window |
| `0x140060240` | driver | **CONTEXT_OK** | 0x140060240: add byte ptr [rax + 0xf], cl<br>0x140060243: enter -0x76b3, -0x7c<br>0x140060248: and al, 0x18 | no primitive cue; first insn: 0x140060240: add byte ptr [rax + 0xf], cl |
| `0x1800fec98` | bdll | **CONTEXT_OK** | 0x1800fec98: mov ah, 0x3f<br>0x1800fec9a: in al, 0x5a<br>0x1800fec9c: ror byte ptr [rcx + 0xf], 0xaf | no primitive cue; first insn: 0x1800fec98: mov ah, 0x3f |
| `0x1eac92f3` | unknown | **NOT_A_VA** | _(no decode)_ | 0x1eac92f3 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x1401fa000` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1400ad4e1` | driver | **CONTEXT_OK** | 0x1400ad4e1: movabs rax, 0xfffff78000000320<br>0x1400ad4eb: mov rax, qword ptr [rax]<br>0x1400ad4ee: mov qword ptr [rsp + 0x28], rax | no primitive cue; first insn: 0x1400ad4e1: movabs rax, 0xfffff78000000320 |
| `0x1400cc95c` | driver | **CONTEXT_OK** | 0x1400cc95c: movabs rcx, 0xfffff78000000320<br>0x1400cc966: mov rbx, qword ptr [rcx]<br>0x1400cc969: movabs rcx, 0xee750bf2cfea4b2f | no primitive cue; first insn: 0x1400cc95c: movabs rcx, 0xfffff78000000320 |
| `0x140145ec8` | driver | **CONTEXT_OK** | 0x140145ec8: movabs r8, 0xfffff78000000320<br>0x140145ed2: mov r9, qword ptr [r8]<br>0x140145ed5: mov r10, qword ptr [rax + 0x333e6d] | no primitive cue; first insn: 0x140145ec8: movabs r8, 0xfffff78000000320 |
| `0x1401c0ad5` | driver | **CONTEXT_OK** | 0x1401c0ad5: movabs rax, 0xfffff78000000320<br>0x1401c0adf: mov rdi, qword ptr [rax]<br>0x1401c0ae2: add rdi, qword ptr [rsp + 0x50] | no primitive cue; first insn: 0x1401c0ad5: movabs rax, 0xfffff78000000320 |
| `0x1400542cc` | driver | **VERIFIED** | 0x1400542cc: movabs rcx, 0xfffff78000000260<br>0x1400542d6: mov ecx, dword ptr [rcx]<br>0x1400542d8: cmp ecx, dword ptr [rbp + 0x24] | imm32 match: operand of `movabs rcx, 0xfffff78000000260` carries VA 0xfffff78000000260 |
| `0x1401d1a48` | driver | **VERIFIED** | 0x1401d1a48: movabs rcx, 0xfffff78000000260<br>0x1401d1a52: imul r8d, ebx, 0x2e82c4ad<br>0x1401d1a59: xor r8d, 0x71a2331b | imm32 match: operand of `movabs rcx, 0xfffff78000000260` carries VA 0xfffff78000000260 |
| `0x1418d420d` | driver | **VERIFIED** | 0x1418d420d: movabs r13, 0xfffff78000000260<br>0x1418d4217: cmovne r13, rax<br>0x1418d421b: lea rsi, [r8 + 0x80] | imm32 match: operand of `movabs r13, 0xfffff78000000260` carries VA 0xfffff78000000260 |
| `0x14234ddd5` | driver | **CONTEXT_OK** | 0x14234ddd5: movabs rdi, 0xfffff78000000260<br>0x14234dddf: mov edi, dword ptr [rdi]<br>0x14234dde1: lea r13, [rsi + 0x50] | no primitive cue; first insn: 0x14234ddd5: movabs rdi, 0xfffff78000000260 |
| `0x180090be0` | bdll | **CONTEXT_OK** | 0x180090be0: xor ecx, eax<br>0x180090be2: cmp r9d, 0xa600697<br>0x180090be9: jne 0x180090bef | no primitive cue; first insn: 0x180090be0: xor ecx, eax |
| `0x180090cbd` | bdll | **CONTEXT_OK** | 0x180090cbd: mov ebp, 0x2ac8a95a<br>0x180090cc2: xor eax, 0x4906c115<br>0x180090cc7: xor ebp, ebp | no primitive cue; first insn: 0x180090cbd: mov ebp, 0x2ac8a95a |
| `0x180090f0a` | bdll | **CONTEXT_OK** | 0x180090f0a: ret 0xfa81<br>0x180090f0d: xchg edi, eax | no primitive cue; first insn: 0x180090f0a: ret 0xfa81 |
| `0x140157415` | driver | **REJECTED** | 0x140157415: movabs r8, 0xfffff78000000014<br>0x14015741f: movabs r9, 0xfffffffe9a5f4400<br>0x140157429: add r9, qword ptr [r8] | primitive ['in'] NOT in first 16 insns |
| `0x140171b6a` | driver | **REJECTED** | 0x140171b6a: movabs rax, 0xfffff78000000014<br>0x140171b74: mov rax, qword ptr [rax]<br>0x140171b77: movabs rcx, 0x5b6841e015c1630d | primitive ['in'] NOT in first 16 insns |
| `0x14031de78` | driver | **VERIFIED** | 0x14031de78: mov dh, bl<br>0x14031de7a: xor dword ptr [rax], eax<br>0x14031de7c: add byte ptr [rax], al | ASCII string 'FltRegisterFilter' present at VA window (narrow match) |
| `0x14027c400` | driver | **CONTEXT_OK** | 0x14027c400: jmp qword ptr [rip + 0xa1a72]<br>0x14027c406: int3 <br>0x14027c407: int3  | no primitive cue; first insn: 0x14027c400: jmp qword ptr [rip + 0xa1a72] |
| `0x14006787c` | driver | **CONTEXT_OK** | 0x14006787c: jmp 0x129d9c1bd<br>0x140067881: test rdx, rdx<br>0x140067884: je 0x140067900 | no primitive cue; first insn: 0x14006787c: jmp 0x129d9c1bd |
| `0x140067f68` | driver | **CONTEXT_OK** | 0x140067f68: and al, 0x30<br>0x140067f6a: call r9<br>0x140067f6d: test al, al | no primitive cue; first insn: 0x140067f68: and al, 0x30 |
| `0x1400684c6` | driver | **CONTEXT_OK** | 0x1400684c6: xor r10, r9<br>0x1400684c9: imul r10, r11<br>0x1400684cd: xor r10, rax | no primitive cue; first insn: 0x1400684c6: xor r10, r9 |
| `0x1400ea9b9` | driver | **CONTEXT_OK** | 0x1400ea9b9: mov r10, qword ptr [rip + 0x22ab48]<br>0x1400ea9c0: sub r10, r12<br>0x1400ea9c3: mov rdx, rax | no primitive cue; first insn: 0x1400ea9b9: mov r10, qword ptr [rip + 0x22ab48] |
| `0x1400ebd81` | driver | **CONTEXT_OK** | 0x1400ebd81: xchg esp, eax<br>0x1400ebd82: ret <br>0x1400ebd83: movabs r8, 0x16a34a66e91623b9 | no primitive cue; first insn: 0x1400ebd81: xchg esp, eax |
| `0x140225088` | driver | **CONTEXT_OK** | 0x140225088: mov ecx, dword ptr [rax + rcx]<br>0x14022508b: movabs rdx, 0xeb76f3d9c8e63e05<br>0x140225095: imul rdx, rbp | no primitive cue; first insn: 0x140225088: mov ecx, dword ptr [rax + rcx] |
| `0x140058b45` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x1400a1120` | driver | **REJECTED** | _(no decode)_ | capstone produced zero instructions |
| `0x4d54504b` | unknown | **NOT_A_VA** | _(no decode)_ | 0x4d54504b resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x4b1608` | svc | **CONTEXT_OK** | 0x4b1608: push ebx<br>0x4b1609: add byte ptr [ecx], bl<br>0x4b160c: push ebx | no primitive cue; first insn: 0x4b1608: push ebx |
| `0x4b1880` | svc | **CONTEXT_OK** | 0x4b1880: push ebx<br>0x4b1881: add byte ptr [ecx], bl<br>0x4b1884: push ebx | no primitive cue; first insn: 0x4b1880: push ebx |
| `0x4b4d60` | svc | **CONTEXT_OK** | 0x4b4d60: inc esp<br>0x4b4d61: add dword ptr [eax], eax<br>0x4b4d63: add byte ptr [eax], al | no primitive cue; first insn: 0x4b4d60: inc esp |
| `0x433c26` | svc | **CONTEXT_OK** | 0x433c26: mov dword ptr [esp + 0x14], 4<br>0x433c2e: mov dword ptr [esp + 0x10], 2<br>0x433c36: lea ebx, [edi + 0x48] | no primitive cue; first insn: 0x433c26: mov dword ptr [esp + 0x14], 4 |
| `0x425300` | svc | **CONTEXT_OK** | 0x425300: call dword ptr [0x4cc214]<br>0x425306: mov edi, eax<br>0x425308: test eax, eax | no primitive cue; first insn: 0x425300: call dword ptr [0x4cc214] |
| `0x4252d6` | svc | **CONTEXT_OK** | 0x4252d6: call dword ptr [0x4cc20c]<br>0x4252dc: test eax, eax<br>0x4252de: je 0x4252ee | no primitive cue; first insn: 0x4252d6: call dword ptr [0x4cc20c] |
| `0x4252b4` | svc | **CONTEXT_OK** | 0x4252b4: movups xmmword ptr [ebp - 0x4c], xmm0<br>0x4252b8: mov dword ptr [ebp - 0x20], 0<br>0x4252bf: lea eax, [ebp - 0x20] | no primitive cue; first insn: 0x4252b4: movups xmmword ptr [ebp - 0x4c], xmm0 |
| `0x432c2f` | svc | **CONTEXT_OK** | 0x432c2f: call dword ptr [0x4cc210]<br>0x432c35: xor esi, esi<br>0x432c37: test eax, eax | no primitive cue; first insn: 0x432c2f: call dword ptr [0x4cc210] |
| `0x41f476` | svc | **CONTEXT_OK** | 0x41f476: call dword ptr [0x4cc204]<br>0x41f47c: push dword ptr [ebp - 0x18]<br>0x41f47f: call dword ptr [0x4cc1f8] | no primitive cue; first insn: 0x41f476: call dword ptr [0x4cc204] |
| `0x180027410` | bdll | **CONTEXT_OK** | 0x180027410: syscall <br>0x180027412: imul ecx, esi, 0xd62f40c4<br>0x180027418: xor ecx, 0x49335edc | no primitive cue; first insn: 0x180027410: syscall  |
| `0x1802f68d0` | bdll | **CONTEXT_OK** | 0x1802f68d0: push -0x42 | no primitive cue; first insn: 0x1802f68d0: push -0x42 |
| `0x1400877c5` | driver | **CONTEXT_OK** | 0x1400877c5: push rbp<br>0x1400877c6: push r15<br>0x1400877c8: push r14 | no primitive cue; first insn: 0x1400877c5: push rbp |
| `0x1400576e6` | driver | **CONTEXT_OK** | 0x1400576e6: xor eax, dword ptr [rax]<br>0x1400576e8: mov rax, qword ptr [r12]<br>0x1400576ec: movabs rcx, 0x864a24965b9efb16 | no primitive cue; first insn: 0x1400576e6: xor eax, dword ptr [rax] |
| `0x1400cc729` | driver | **CONTEXT_OK** | 0x1400cc729: imul ecx, r14d, 0xffff881e<br>0x1400cc730: xor cx, word ptr [rax]<br>0x1400cc733: movzx ecx, cx | no primitive cue; first insn: 0x1400cc729: imul ecx, r14d, 0xffff881e |
| `0xe03aa258` | unknown | **NOT_A_VA** | _(no decode)_ | 0xe03aa258 resolves in no PE (likely magic constant / CPUID leaf / file offset — not an instruction VA) |
| `0x14031cb30` | driver | **CONTEXT_OK** | 0x14031cb30: cmpsb byte ptr [rsi], byte ptr [rdi]<br>0x14031cb31: mov bl, 0xda<br>0x14031cb33: call qword ptr [rbp + 0x1affdad5] | no primitive cue; first insn: 0x14031cb30: cmpsb byte ptr [rsi], byte ptr [rdi] |
| `0x1400ca0c5` | driver | **REJECTED** | 0x1400ca0c5: xor ebp, ebp<br>0x1400ca0c7: jmp 0x1400cb10b<br>0x1400ca0cc: test cl, cl | primitive ['in'] NOT in first 16 insns |
| `0x140042be0` | driver | **CONTEXT_OK** | 0x140042be0: adc qword ptr [rsi + 0x3c23031c], rsi<br>0x140042be7: xor rsi, rdx<br>0x140042beb: mov qword ptr [rax + 0x168], rsi | no primitive cue; first insn: 0x140042be0: adc qword ptr [rsi + 0x3c23031c], rsi |
| `0x140045577` | driver | **CONTEXT_OK** | 0x140045577: add byte ptr [rax - 0x48], cl<br>0x14004557a: mov dword ptr [rbx], edx<br>0x14004557c: popfq  | no primitive cue; first insn: 0x140045577: add byte ptr [rax - 0x48], cl |
| `0x14046ae48` | driver | **CONTEXT_OK** | 0x14046ae48: rol byte ptr [rcx], 0<br>0x14046ae4b: add bh, bh<br>0x14046ae4d: push rsp | no primitive cue; first insn: 0x14046ae48: rol byte ptr [rcx], 0 |
| `0x14046acc0` | driver | **CONTEXT_OK** | 0x14046acc0: movsb byte ptr [rdi], byte ptr [rsi]<br>0x14046acc1: and al, 0x40 | no primitive cue; first insn: 0x14046acc0: movsb byte ptr [rdi], byte ptr [rsi] |
| `0x14041722a` | driver | **CONTEXT_OK** | 0x14041722a: add byte ptr [rcx - 0x77], cl<br>0x14041722d: test byte ptr [rsp + rdx*4], ah<br>0x140417230: add dword ptr [rax], eax | no primitive cue; first insn: 0x14041722a: add byte ptr [rcx - 0x77], cl |
| `0x1400455cc` | driver | **CONTEXT_OK** | 0x1400455cc: sti <br>0x1400455cd: cwde <br>0x1400455ce: xor esp, esi | no primitive cue; first insn: 0x1400455cc: sti  |
| `0x140045760` | driver | **CONTEXT_OK** | 0x140045760: cmp eax, 0xf5094d00<br>0x140045765: mov r14, rbx<br>0x140045768: cmove r14, r15 | no primitive cue; first insn: 0x140045760: cmp eax, 0xf5094d00 |
| `0x140416343` | driver | **CONTEXT_OK** | 0x140416343: xor byte ptr [rcx], al<br>0x140416345: mov rsp, r12<br>0x140416348: call 0x14038d3d8 | no primitive cue; first insn: 0x140416343: xor byte ptr [rcx], al |
| `0x14046ac80` | driver | **CONTEXT_OK** | 0x14046ac80: add byte ptr [rax], al<br>0x14046ac82: mov rbx, qword ptr [r12 + 0x19c]<br>0x14046ac8a: xchg dword ptr [rbx], eax | no primitive cue; first insn: 0x14046ac80: add byte ptr [rax], al |
| `0x140043c0e` | driver | **CONTEXT_OK** | 0x140043c0e: fldenv [rsi + 0xf]<br>0x140043c11: outsd dx, dword ptr [rsi]<br>0x140043c12: shl dword ptr [rsi + 0xf], 1 | no primitive cue; first insn: 0x140043c0e: fldenv [rsi + 0xf] |
| `0x140043c59` | driver | **CONTEXT_OK** | 0x140043c59: mov dh, 0x31<br>0x140043c5b: sbb dword ptr [rcx + 0x31], ecx<br>0x140043c5e: enter 0x2149, -0x40 | no primitive cue; first insn: 0x140043c59: mov dh, 0x31 |
| `0x14046b070` | driver | **CONTEXT_OK** | 0x14046b070: jmp rbp<br>0x14046b072: mov rbx, 1<br>0x14046b079: jmp 0x14046b060 | no primitive cue; first insn: 0x14046b070: jmp rbp |
| `0x140043c02` | driver | **CONTEXT_OK** | 0x140043c02: pshufd xmm0, xmm1, 0x44<br>0x140043c07: movdqa xmm5, xmm1<br>0x140043c0b: movdqa xmm3, xmm1 | no primitive cue; first insn: 0x140043c02: pshufd xmm0, xmm1, 0x44 |
| `0x42cb65` | svc | **REJECTED** | 0x42cb65: call dword ptr [0x4cc214]<br>0x42cb6b: mov edi, eax<br>0x42cb6d: test eax, eax | primitive ['in'] NOT in first 16 insns |

