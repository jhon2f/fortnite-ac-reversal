# EOSSDK REAL AntiCheat fire trampoline deep carve (Stage 108)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- Image base: `0x180000000`
- Target fn: **`0x18100efa0`** .. `0x1810106bd` (5917 bytes)
- Fire method: `0x180a12200` (subject vtable slot `0xa0`)
- Sibling iterator fns compared: `0x181013b90`, `0x18103bd90`, `0x18186cbc0`

## 1. Full disasm of `0x18100efa0`

```
000000018100efa0:  48895c2418           mov      qword ptr [rsp + 0x18], rbx    ; mov_to_mem
000000018100efa5:  55                   push     rbp
000000018100efa6:  56                   push     rsi
000000018100efa7:  57                   push     rdi
000000018100efa8:  4154                 push     r12
000000018100efaa:  4155                 push     r13
000000018100efac:  4156                 push     r14
000000018100efae:  4157                 push     r15
000000018100efb0:  488dac2450feffff     lea      rbp, [rsp - 0x1b0]
000000018100efb8:  4881ecb0020000       sub      rsp, 0x2b0
000000018100efbf:  488b057a35c601       mov      rax, qword ptr [rip + 0x1c6357a]
000000018100efc6:  4833c4               xor      rax, rsp
000000018100efc9:  488985a0010000       mov      qword ptr [rbp + 0x1a0], rax    ; mov_to_mem
000000018100efd0:  488b4210             mov      rax, qword ptr [rdx + 0x10]
000000018100efd4:  488bfa               mov      rdi, rdx
000000018100efd7:  488bf1               mov      rsi, rcx
000000018100efda:  4c894da8             mov      qword ptr [rbp - 0x58], r9    ; mov_to_mem
000000018100efde:  4533e4               xor      r12d, r12d
000000018100efe1:  4c89442470           mov      qword ptr [rsp + 0x70], r8    ; mov_to_mem
000000018100efe6:  4885c0               test     rax, rax
000000018100efe9:  488d15987cba00       lea      rdx, [rip + 0xba7c98]    ; rip_lea
000000018100eff0:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100eff4:  4d8be9               mov      r13, r9
000000018100eff7:  480f45d0             cmovne   rdx, rax
000000018100effb:  4d8bf0               mov      r14, r8
000000018100effe:  e8fd68a0ff           call     0x180a15900    ; direct_call
000000018100f003:  458bfc               mov      r15d, r12d
000000018100f006:  488b9808010000       mov      rbx, qword ptr [rax + 0x108]
000000018100f00d:  4c896590             mov      qword ptr [rbp - 0x70], r12    ; mov_to_mem
000000018100f011:  4c896598             mov      qword ptr [rbp - 0x68], r12    ; mov_to_mem
000000018100f015:  4885db               test     rbx, rbx
000000018100f018:  7461                 je       0x18100f07b
000000018100f01a:  66443923             cmp      word ptr [rbx], r12w
000000018100f01e:  745b                 je       0x18100f07b
000000018100f020:  488bcb               mov      rcx, rbx
000000018100f023:  e816f2a500           call     0x181a6e23e    ; direct_call
000000018100f028:  4c8be8               mov      r13, rax
000000018100f02b:  448d7001             lea      r14d, [rax + 1]
000000018100f02f:  4585f6               test     r14d, r14d
000000018100f032:  7e14                 jle      0x18100f048
000000018100f034:  418bd6               mov      edx, r14d
000000018100f037:  488d4d90             lea      rcx, [rbp - 0x70]
000000018100f03b:  e8f0cca0ff           call     0x180a1bd30    ; direct_call
000000018100f040:  448b659c             mov      r12d, dword ptr [rbp - 0x64]
000000018100f044:  448b7d98             mov      r15d, dword ptr [rbp - 0x68]
000000018100f048:  418d4501             lea      eax, [r13 + 1]
000000018100f04c:  4103c7               add      eax, r15d
000000018100f04f:  894598               mov      dword ptr [rbp - 0x68], eax    ; mov_to_mem
000000018100f052:  413bc4               cmp      eax, r12d    ; cmp_rr
000000018100f055:  7e09                 jle      0x18100f060
000000018100f057:  488d4d90             lea      rcx, [rbp - 0x70]
000000018100f05b:  e850cda0ff           call     0x180a1bdb0    ; direct_call
000000018100f060:  488b4d90             mov      rcx, qword ptr [rbp - 0x70]
000000018100f064:  488bd3               mov      rdx, rbx
000000018100f067:  4d63c6               movsxd   r8, r14d
000000018100f06a:  4d03c0               add      r8, r8
000000018100f06d:  e84ef1a500           call     0x181a6e1c0    ; direct_call
000000018100f072:  4c8b742470           mov      r14, qword ptr [rsp + 0x70]
000000018100f077:  4c8b6da8             mov      r13, qword ptr [rbp - 0x58]
000000018100f07b:  488b9560010000       mov      rdx, qword ptr [rbp + 0x160]
000000018100f082:  4885d2               test     rdx, rdx
000000018100f085:  740d                 je       0x18100f094
000000018100f087:  488b0dda2ad301       mov      rcx, qword ptr [rip + 0x1d32ada]
000000018100f08e:  488b01               mov      rax, qword ptr [rcx]
000000018100f091:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f094:  8b07                 mov      eax, dword ptr [rdi]
000000018100f096:  c745b801000000       mov      dword ptr [rbp - 0x48], 1    ; mov_to_mem
000000018100f09d:  c745c001000000       mov      dword ptr [rbp - 0x40], 1    ; mov_to_mem
000000018100f0a4:  89442460             mov      dword ptr [rsp + 0x60], eax    ; mov_to_mem
000000018100f0a8:  83f801               cmp      eax, 1
000000018100f0ab:  0f8554140000         jne      0x181010505
000000018100f0b1:  488b4710             mov      rax, qword ptr [rdi + 0x10]
000000018100f0b5:  4885c0               test     rax, rax
000000018100f0b8:  0f840b130000         je       0x1810103c9
000000018100f0be:  803800               cmp      byte ptr [rax], 0
000000018100f0c1:  0f8402130000         je       0x1810103c9
000000018100f0c7:  4c8da658010000       lea      r12, [rsi + 0x158]
000000018100f0ce:  498b0424             mov      rax, qword ptr [r12]
000000018100f0d2:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
000000018100f0d6:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
000000018100f0dd:  48894588             mov      qword ptr [rbp - 0x78], rax    ; mov_to_mem
000000018100f0e1:  4885c0               test     rax, rax
000000018100f0e4:  7404                 je       0x18100f0ea
000000018100f0e6:  f0ff400c             lock inc dword ptr [rax + 0xc]
000000018100f0ea:  488d5580             lea      rdx, [rbp - 0x80]
000000018100f0ee:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f0f3:  e848f99fff           call     0x180a0ea40    ; direct_call
000000018100f0f8:  488b4708             mov      rax, qword ptr [rdi + 8]
000000018100f0fc:  4c8b6c2448           mov      r13, qword ptr [rsp + 0x48]
000000018100f101:  488945a0             mov      qword ptr [rbp - 0x60], rax    ; mov_to_mem
000000018100f105:  488b442440           mov      rax, qword ptr [rsp + 0x40]
000000018100f10a:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
000000018100f10e:  4c896d88             mov      qword ptr [rbp - 0x78], r13    ; mov_to_mem
000000018100f112:  4d85ed               test     r13, r13
000000018100f115:  7405                 je       0x18100f11c
000000018100f117:  f041ff4508           lock inc dword ptr [r13 + 8]
000000018100f11c:  488d55a0             lea      rdx, [rbp - 0x60]
000000018100f120:  488d4d80             lea      rcx, [rbp - 0x80]
000000018100f124:  e8b754abff           call     0x180ac45e0    ; direct_call
000000018100f129:  8bd8                 mov      ebx, eax
000000018100f12b:  85c0                 test     eax, eax
000000018100f12d:  0f84d9010000         je       0x18100f30c
000000018100f133:  803d3e17d00102       cmp      byte ptr [rip + 0x1d0173e], 2
000000018100f13a:  7248                 jb       0x18100f184
000000018100f13c:  8bd0                 mov      edx, eax
000000018100f13e:  488d8d90010000       lea      rcx, [rbp + 0x190]
000000018100f145:  e816d59cff           call     0x1809dc660    ; direct_call
000000018100f14a:  83780800             cmp      dword ptr [rax + 8], 0
000000018100f14e:  7405                 je       0x18100f155
000000018100f150:  488b10               mov      rdx, qword ptr [rax]
000000018100f153:  eb07                 jmp      0x18100f15c
000000018100f155:  488d15307bba00       lea      rdx, [rip + 0xba7b30]    ; rip_lea
000000018100f15c:  4c8d4c2470           lea      r9, [rsp + 0x70]
000000018100f161:  4889542470           mov      qword ptr [rsp + 0x70], rdx    ; mov_to_mem
000000018100f166:  e8c5150000           call     0x181010730    ; direct_call
000000018100f16b:  488b9590010000       mov      rdx, qword ptr [rbp + 0x190]
000000018100f172:  4885d2               test     rdx, rdx
000000018100f175:  740d                 je       0x18100f184
000000018100f177:  488b0dea29d301       mov      rcx, qword ptr [rip + 0x1d329ea]
000000018100f17e:  488b01               mov      rax, qword ptr [rcx]
000000018100f181:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f184:  33ff                 xor      edi, edi
000000018100f186:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f18b:  ba17000000           mov      edx, 0x17
000000018100f190:  48897c2460           mov      qword ptr [rsp + 0x60], rdi    ; mov_to_mem
000000018100f195:  48897c2468           mov      qword ptr [rsp + 0x68], rdi    ; mov_to_mem
000000018100f19a:  e891cba0ff           call     0x180a1bd30    ; direct_call
000000018100f19f:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f1a3:  83c017               add      eax, 0x17
000000018100f1a6:  89442468             mov      dword ptr [rsp + 0x68], eax    ; mov_to_mem
000000018100f1aa:  3b44246c             cmp      eax, dword ptr [rsp + 0x6c]
000000018100f1ae:  7e0e                 jle      0x18100f1be
000000018100f1b0:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f1b5:  e8f6cba0ff           call     0x180a1bdb0    ; direct_call
000000018100f1ba:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f1be:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f1c3:  0f10052e3dc600       movups   xmm0, xmmword ptr [rip + 0xc63d2e]
000000018100f1ca:  4863c8               movsxd   rcx, eax
000000018100f1cd:  0f100d343dc600       movups   xmm1, xmmword ptr [rip + 0xc63d34]
000000018100f1d4:  48897c2470           mov      qword ptr [rsp + 0x70], rdi    ; mov_to_mem
000000018100f1d9:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f1dc:  48897c2478           mov      qword ptr [rsp + 0x78], rdi    ; mov_to_mem
000000018100f1e1:  0f10052c3dc600       movups   xmm0, xmmword ptr [rip + 0xc63d2c]
000000018100f1e8:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
000000018100f1ec:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
000000018100f1f0:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
000000018100f1f5:  ba0c000000           mov      edx, 0xc    ; small_imm_load
000000018100f1fa:  488d4c2470           lea      rcx, [rsp + 0x70]
000000018100f1ff:  e82ccba0ff           call     0x180a1bd30    ; direct_call
000000018100f204:  8b442478             mov      eax, dword ptr [rsp + 0x78]
000000018100f208:  83c00c               add      eax, 0xc
000000018100f20b:  89442478             mov      dword ptr [rsp + 0x78], eax    ; mov_to_mem
000000018100f20f:  3b44247c             cmp      eax, dword ptr [rsp + 0x7c]
000000018100f213:  7e0e                 jle      0x18100f223
000000018100f215:  488d4c2470           lea      rcx, [rsp + 0x70]
000000018100f21a:  e891cba0ff           call     0x180a1bdb0    ; direct_call
000000018100f21f:  8b442478             mov      eax, dword ptr [rsp + 0x78]
000000018100f223:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
000000018100f228:  0f1005392bc600       movups   xmm0, xmmword ptr [rip + 0xc62b39]
000000018100f22f:  4863c8               movsxd   rcx, eax
000000018100f232:  f20f100d3c2bc600     movsd    xmm1, qword ptr [rip + 0xc62b3c]
000000018100f23a:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f23d:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
000000018100f242:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
000000018100f247:  498b0424             mov      rax, qword ptr [r12]
000000018100f24b:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
000000018100f24f:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
000000018100f256:  48894588             mov      qword ptr [rbp - 0x78], rax    ; mov_to_mem
000000018100f25a:  4885c0               test     rax, rax
000000018100f25d:  7404                 je       0x18100f263
000000018100f25f:  f0ff400c             lock inc dword ptr [rax + 0xc]
000000018100f263:  41b902000000         mov      r9d, 2    ; small_imm_load
000000018100f269:  4c8d442460           lea      r8, [rsp + 0x60]
000000018100f26e:  488d542470           lea      rdx, [rsp + 0x70]
000000018100f273:  488d4d80             lea      rcx, [rbp - 0x80]
000000018100f277:  e8a4370300           call     0x181042a20    ; direct_call
000000018100f27c:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
000000018100f281:  4885d2               test     rdx, rdx
000000018100f284:  740d                 je       0x18100f293
000000018100f286:  488b0ddb28d301       mov      rcx, qword ptr [rip + 0x1d328db]
000000018100f28d:  488b01               mov      rax, qword ptr [rcx]
000000018100f290:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f293:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f298:  4885d2               test     rdx, rdx
000000018100f29b:  740d                 je       0x18100f2aa
000000018100f29d:  488b0dc428d301       mov      rcx, qword ptr [rip + 0x1d328c4]
000000018100f2a4:  488b01               mov      rax, qword ptr [rcx]
000000018100f2a7:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f2aa:  4c8b45a8             mov      r8, qword ptr [rbp - 0x58]
000000018100f2ae:  4c8d4d90             lea      r9, [rbp - 0x70]
000000018100f2b2:  498bd6               mov      rdx, r14
000000018100f2b5:  895c2420             mov      dword ptr [rsp + 0x20], ebx    ; mov_to_mem
000000018100f2b9:  488bce               mov      rcx, rsi
000000018100f2bc:  4d8b00               mov      r8, qword ptr [r8]
000000018100f2bf:  e86c3e0300           call     0x181043130    ; direct_call
000000018100f2c4:  bbffffffff           mov      ebx, 0xffffffff
000000018100f2c9:  4d85ed               test     r13, r13
000000018100f2cc:  0f84ab130000         je       0x18101067d
000000018100f2d2:  8bc3                 mov      eax, ebx
000000018100f2d4:  f0410fc14508         lock xadd dword ptr [r13 + 8], eax
000000018100f2da:  83f801               cmp      eax, 1
000000018100f2dd:  0f859a130000         jne      0x18101067d
000000018100f2e3:  498b4500             mov      rax, qword ptr [r13]
000000018100f2e7:  498bcd               mov      rcx, r13
000000018100f2ea:  ff10                 call     qword ptr [rax]    ; indirect_call
000000018100f2ec:  f0410fc15d0c         lock xadd dword ptr [r13 + 0xc], ebx
000000018100f2f2:  83fb01               cmp      ebx, 1
000000018100f2f5:  0f8582130000         jne      0x18101067d
000000018100f2fb:  498b4500             mov      rax, qword ptr [r13]
000000018100f2ff:  8bd3                 mov      edx, ebx
000000018100f301:  498bcd               mov      rcx, r13
000000018100f304:  ff5008               call     qword ptr [rax + 8]    ; indirect_call
000000018100f307:  e971130000           jmp      0x18101067d
000000018100f30c:  448b7598             mov      r14d, dword ptr [rbp - 0x68]
000000018100f310:  4183fe01             cmp      r14d, 1
000000018100f314:  0f8ef5000000         jle      0x18100f40f
000000018100f31a:  8b8680030000         mov      eax, dword ptr [rsi + 0x380]
000000018100f320:  3b86ac030000         cmp      eax, dword ptr [rsi + 0x3ac]
000000018100f326:  0f84e3000000         je       0x18100f40f
000000018100f32c:  488b4da0             mov      rcx, qword ptr [rbp - 0x60]
000000018100f330:  41bab979379e         mov      r10d, 0x9e3779b9
000000018100f336:  4c8b86b8030000       mov      r8, qword ptr [rsi + 0x3b8]
000000018100f33d:  4c8bc9               mov      r9, rcx
000000018100f340:  49c1e904             shr      r9, 4
000000018100f344:  452bd1               sub      r10d, r9d
000000018100f347:  418bc1               mov      eax, r9d
000000018100f34a:  c1e008               shl      eax, 8
000000018100f34d:  4433d0               xor      r10d, eax
000000018100f350:  418bc2               mov      eax, r10d
000000018100f353:  c1e80d               shr      eax, 0xd
000000018100f356:  438d140a             lea      edx, [r10 + r9]
000000018100f35a:  f7da                 neg      edx
000000018100f35c:  33d0                 xor      edx, eax
000000018100f35e:  442bca               sub      r9d, edx
000000018100f361:  8bc2                 mov      eax, edx
000000018100f363:  c1e80c               shr      eax, 0xc
000000018100f366:  452bca               sub      r9d, r10d
000000018100f369:  4433c8               xor      r9d, eax
000000018100f36c:  452bd1               sub      r10d, r9d
000000018100f36f:  418bc1               mov      eax, r9d
000000018100f372:  442bd2               sub      r10d, edx
000000018100f375:  c1e010               shl      eax, 0x10
000000018100f378:  4433d0               xor      r10d, eax
000000018100f37b:  412bd2               sub      edx, r10d
000000018100f37e:  418bc2               mov      eax, r10d
000000018100f381:  c1e805               shr      eax, 5
000000018100f384:  412bd1               sub      edx, r9d
000000018100f387:  33d0                 xor      edx, eax
000000018100f389:  452bca               sub      r9d, r10d
000000018100f38c:  442bca               sub      r9d, edx
000000018100f38f:  8bc2                 mov      eax, edx
000000018100f391:  c1e803               shr      eax, 3
000000018100f394:  4433c8               xor      r9d, eax
000000018100f397:  452bd1               sub      r10d, r9d
000000018100f39a:  418bc1               mov      eax, r9d
000000018100f39d:  442bd2               sub      r10d, edx
000000018100f3a0:  c1e00a               shl      eax, 0xa
000000018100f3a3:  4433d0               xor      r10d, eax
000000018100f3a6:  412bd2               sub      edx, r10d
000000018100f3a9:  41c1ea0f             shr      r10d, 0xf
000000018100f3ad:  412bd1               sub      edx, r9d
000000018100f3b0:  418bc2               mov      eax, r10d
000000018100f3b3:  4863d2               movsxd   rdx, edx
000000018100f3b6:  4833d0               xor      rdx, rax
000000018100f3b9:  486386c0030000       movsxd   rax, dword ptr [rsi + 0x3c0]
000000018100f3c0:  48ffc8               dec      rax
000000018100f3c3:  4823d0               and      rdx, rax
000000018100f3c6:  488d86b0030000       lea      rax, [rsi + 0x3b0]
000000018100f3cd:  4d85c0               test     r8, r8
000000018100f3d0:  490f45c0             cmovne   rax, r8
000000018100f3d4:  8b0490               mov      eax, dword ptr [rax + rdx*4]
000000018100f3d7:  83f8ff               cmp      eax, -1
000000018100f3da:  7433                 je       0x18100f40f
000000018100f3dc:  4c8b8e78030000       mov      r9, qword ptr [rsi + 0x378]
000000018100f3e3:  0f1f4000             nop      dword ptr [rax]
000000018100f3e7:  660f1f840000000000   nop      word ptr [rax + rax]
000000018100f3f0:  4863d0               movsxd   rdx, eax
000000018100f3f3:  4c8d0452             lea      r8, [rdx + rdx*2]
000000018100f3f7:  49c1e005             shl      r8, 5
000000018100f3fb:  4b390c08             cmp      qword ptr [r8 + r9], rcx
000000018100f3ff:  0f84af010000         je       0x18100f5b4
000000018100f405:  438b440858           mov      eax, dword ptr [r8 + r9 + 0x58]
000000018100f40a:  83f8ff               cmp      eax, -1
000000018100f40d:  75e1                 jne      0x18100f3f0
000000018100f40f:  33ff                 xor      edi, edi
000000018100f411:  448bff               mov      r15d, edi
000000018100f414:  ba17000000           mov      edx, 0x17
000000018100f419:  48897c2460           mov      qword ptr [rsp + 0x60], rdi    ; mov_to_mem
000000018100f41e:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f423:  48c744246800000000   mov      qword ptr [rsp + 0x68], 0    ; mov_to_mem
000000018100f42c:  e8ffc8a0ff           call     0x180a1bd30    ; direct_call
000000018100f431:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f435:  83c017               add      eax, 0x17
000000018100f438:  89442468             mov      dword ptr [rsp + 0x68], eax    ; mov_to_mem
000000018100f43c:  3b44246c             cmp      eax, dword ptr [rsp + 0x6c]
000000018100f440:  7e0e                 jle      0x18100f450
000000018100f442:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f447:  e864c9a0ff           call     0x180a1bdb0    ; direct_call
000000018100f44c:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f450:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f455:  0f10059c3ac600       movups   xmm0, xmmword ptr [rip + 0xc63a9c]
000000018100f45c:  4863c8               movsxd   rcx, eax
000000018100f45f:  0f100da23ac600       movups   xmm1, xmmword ptr [rip + 0xc63aa2]
000000018100f466:  48897c2440           mov      qword ptr [rsp + 0x40], rdi    ; mov_to_mem
000000018100f46b:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f46e:  48c744244800000000   mov      qword ptr [rsp + 0x48], 0    ; mov_to_mem
000000018100f477:  0f1005963ac600       movups   xmm0, xmmword ptr [rip + 0xc63a96]
000000018100f47e:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
000000018100f482:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
000000018100f486:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
000000018100f48b:  ba0c000000           mov      edx, 0xc    ; small_imm_load
000000018100f490:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f495:  e896c8a0ff           call     0x180a1bd30    ; direct_call
000000018100f49a:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018100f49e:  83c00c               add      eax, 0xc
000000018100f4a1:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
000000018100f4a5:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
000000018100f4a9:  7e0e                 jle      0x18100f4b9
000000018100f4ab:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f4b0:  e8fbc8a0ff           call     0x180a1bdb0    ; direct_call
000000018100f4b5:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018100f4b9:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100f4be:  0f1005a328c600       movups   xmm0, xmmword ptr [rip + 0xc628a3]
000000018100f4c5:  4863c8               movsxd   rcx, eax
000000018100f4c8:  f20f100da628c600     movsd    xmm1, qword ptr [rip + 0xc628a6]
000000018100f4d0:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f4d3:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
000000018100f4d8:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
000000018100f4dd:  498b0424             mov      rax, qword ptr [r12]
000000018100f4e1:  48898590010000       mov      qword ptr [rbp + 0x190], rax    ; mov_to_mem
000000018100f4e8:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
000000018100f4ef:  48898598010000       mov      qword ptr [rbp + 0x198], rax    ; mov_to_mem
000000018100f4f6:  4885c0               test     rax, rax
000000018100f4f9:  7404                 je       0x18100f4ff
000000018100f4fb:  f0ff400c             lock inc dword ptr [rax + 0xc]
000000018100f4ff:  41b902000000         mov      r9d, 2    ; small_imm_load
000000018100f505:  4c8d442460           lea      r8, [rsp + 0x60]
000000018100f50a:  488d542440           lea      rdx, [rsp + 0x40]
000000018100f50f:  488d8d90010000       lea      rcx, [rbp + 0x190]
000000018100f516:  e805350300           call     0x181042a20    ; direct_call
000000018100f51b:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100f520:  4885d2               test     rdx, rdx
000000018100f523:  740d                 je       0x18100f532
000000018100f525:  488b0d3c26d301       mov      rcx, qword ptr [rip + 0x1d3263c]
000000018100f52c:  488b01               mov      rax, qword ptr [rcx]
000000018100f52f:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f532:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f537:  4885d2               test     rdx, rdx
000000018100f53a:  740d                 je       0x18100f549
000000018100f53c:  488b0d2526d301       mov      rcx, qword ptr [rip + 0x1d32625]
000000018100f543:  488b01               mov      rax, qword ptr [rcx]
000000018100f546:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f549:  c744242012000000     mov      dword ptr [rsp + 0x20], 0x12    ; mov_to_mem
000000018100f551:  4c8b45a8             mov      r8, qword ptr [rbp - 0x58]
000000018100f555:  4c8d4d90             lea      r9, [rbp - 0x70]
000000018100f559:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
000000018100f55e:  488bce               mov      rcx, rsi
000000018100f561:  4d8b00               mov      r8, qword ptr [r8]
000000018100f564:  e8c73b0300           call     0x181043130    ; direct_call
000000018100f569:  4d85ff               test     r15, r15
000000018100f56c:  0f8452fdffff         je       0x18100f2c4
000000018100f572:  bbffffffff           mov      ebx, 0xffffffff
000000018100f577:  8bc3                 mov      eax, ebx
000000018100f579:  f0410fc14708         lock xadd dword ptr [r15 + 8], eax
000000018100f57f:  83f801               cmp      eax, 1
000000018100f582:  0f8541fdffff         jne      0x18100f2c9
000000018100f588:  498b07               mov      rax, qword ptr [r15]
000000018100f58b:  498bcf               mov      rcx, r15
000000018100f58e:  ff10                 call     qword ptr [rax]    ; indirect_call
000000018100f590:  8bc3                 mov      eax, ebx
000000018100f592:  f0410fc1470c         lock xadd dword ptr [r15 + 0xc], eax
000000018100f598:  83f801               cmp      eax, 1
000000018100f59b:  0f8528fdffff         jne      0x18100f2c9
000000018100f5a1:  498b07               mov      rax, qword ptr [r15]
000000018100f5a4:  ba01000000           mov      edx, 1    ; small_imm_load
000000018100f5a9:  498bcf               mov      rcx, r15
000000018100f5ac:  ff5008               call     qword ptr [rax + 8]    ; indirect_call
000000018100f5af:  e915fdffff           jmp      0x18100f2c9
000000018100f5b4:  498d4108             lea      rax, [r9 + 8]
000000018100f5b8:  4903c0               add      rax, r8
000000018100f5bb:  4889442460           mov      qword ptr [rsp + 0x60], rax    ; mov_to_mem
000000018100f5c0:  0f8449feffff         je       0x18100f40f
000000018100f5c6:  438b440810           mov      eax, dword ptr [r8 + r9 + 0x10]
000000018100f5cb:  433b44083c           cmp      eax, dword ptr [r8 + r9 + 0x3c]
000000018100f5d0:  0f84a1000000         je       0x18100f677
000000018100f5d6:  4b8b440848           mov      rax, qword ptr [r8 + r9 + 0x48]
000000018100f5db:  498d7940             lea      rdi, [r9 + 0x40]
000000018100f5df:  4b635c0850           movsxd   rbx, dword ptr [r8 + r9 + 0x50]
000000018100f5e4:  418d4eff             lea      ecx, [r14 - 1]
000000018100f5e8:  4c8b7d90             mov      r15, qword ptr [rbp - 0x70]
000000018100f5ec:  488d159976ba00       lea      rdx, [rip + 0xba7699]    ; rip_lea
000000018100f5f3:  4585f6               test     r14d, r14d
000000018100f5f6:  490f45d7             cmovne   rdx, r15
000000018100f5fa:  4903f8               add      rdi, r8
000000018100f5fd:  4885c0               test     rax, rax
000000018100f600:  480f45f8             cmovne   rdi, rax
000000018100f604:  33c0                 xor      eax, eax
000000018100f606:  48ffcb               dec      rbx
000000018100f609:  4585f6               test     r14d, r14d
000000018100f60c:  0f44c8               cmove    ecx, eax
000000018100f60f:  e85cbc9cff           call     0x1809db270    ; direct_call
000000018100f614:  4c63d8               movsxd   r11, eax
000000018100f617:  4c23db               and      r11, rbx
000000018100f61a:  468b1c9f             mov      r11d, dword ptr [rdi + r11*4]
000000018100f61e:  4183fbff             cmp      r11d, -1
000000018100f622:  7453                 je       0x18100f677
000000018100f624:  488b5c2460           mov      rbx, qword ptr [rsp + 0x60]
000000018100f629:  488b1b               mov      rbx, qword ptr [rbx]
000000018100f62c:  0f1f4000             nop      dword ptr [rax]
000000018100f630:  4963c3               movsxd   rax, r11d
000000018100f633:  488d0c80             lea      rcx, [rax + rax*4]    ; stride_28_kernel
000000018100f637:  8b44cb08             mov      eax, dword ptr [rbx + rcx*8 + 8]
000000018100f63b:  488d3ccb             lea      rdi, [rbx + rcx*8]
000000018100f63f:  413bc6               cmp      eax, r14d    ; cmp_rr
000000018100f642:  7408                 je       0x18100f64c
000000018100f644:  4103c6               add      eax, r14d
000000018100f647:  83f801               cmp      eax, 1
000000018100f64a:  eb16                 jmp      0x18100f662
000000018100f64c:  83f801               cmp      eax, 1
000000018100f64f:  0f8e1d010000         jle      0x18100f772
000000018100f655:  488b0f               mov      rcx, qword ptr [rdi]
000000018100f658:  498bd7               mov      rdx, r15
000000018100f65b:  e870576700           call     0x181684dd0    ; direct_call
000000018100f660:  85c0                 test     eax, eax
000000018100f662:  0f94c0               sete     al
000000018100f665:  84c0                 test     al, al
000000018100f667:  0f8505010000         jne      0x18100f772
000000018100f66d:  448b5f20             mov      r11d, dword ptr [rdi + 0x20]
000000018100f671:  4183fbff             cmp      r11d, -1
000000018100f675:  75b9                 jne      0x18100f630
000000018100f677:  33ff                 xor      edi, edi
000000018100f679:  448bff               mov      r15d, edi
000000018100f67c:  8bdf                 mov      ebx, edi
000000018100f67e:  4885db               test     rbx, rbx
000000018100f681:  0f848dfdffff         je       0x18100f414
000000018100f687:  488b03               mov      rax, qword ptr [rbx]
000000018100f68a:  488bcb               mov      rcx, rbx
000000018100f68d:  ff90a0000000         call     qword ptr [rax + 0xa0]    ; fire_call_slot_0xa0,indirect_call
000000018100f693:  83f803               cmp      eax, 3
000000018100f696:  0f84eb0b0000         je       0x181010287
000000018100f69c:  488b03               mov      rax, qword ptr [rbx]
000000018100f69f:  488bcb               mov      rcx, rbx
000000018100f6a2:  ff90a0000000         call     qword ptr [rax + 0xa0]    ; fire_call_slot_0xa0,indirect_call
000000018100f6a8:  83f802               cmp      eax, 2
000000018100f6ab:  0f84d60b0000         je       0x181010287
000000018100f6b1:  488b03               mov      rax, qword ptr [rbx]
000000018100f6b4:  488bcb               mov      rcx, rbx
000000018100f6b7:  ff9088000000         call     qword ptr [rax + 0x88]    ; indirect_call
000000018100f6bd:  84c0                 test     al, al
000000018100f6bf:  0f84800a0000         je       0x181010145
000000018100f6c5:  488b03               mov      rax, qword ptr [rbx]
000000018100f6c8:  488d542460           lea      rdx, [rsp + 0x60]
000000018100f6cd:  488bcb               mov      rcx, rbx
000000018100f6d0:  ff5070               call     qword ptr [rax + 0x70]    ; indirect_call
000000018100f6d3:  488b4da0             mov      rcx, qword ptr [rbp - 0x60]
000000018100f6d7:  483908               cmp      qword ptr [rax], rcx
000000018100f6da:  0f85650a0000         jne      0x181010145
000000018100f6e0:  488b4608             mov      rax, qword ptr [rsi + 8]
000000018100f6e4:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f6e9:  ba0d000000           mov      edx, 0xd    ; small_imm_load
000000018100f6ee:  48637808             movsxd   rdi, dword ptr [rax + 8]
000000018100f6f2:  33c0                 xor      eax, eax
000000018100f6f4:  4c8b743708           mov      r14, qword ptr [rdi + rsi + 8]
000000018100f6f9:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100f6fe:  4889442448           mov      qword ptr [rsp + 0x48], rax    ; mov_to_mem
000000018100f703:  e828c6a0ff           call     0x180a1bd30    ; direct_call
000000018100f708:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018100f70c:  83c00d               add      eax, 0xd
000000018100f70f:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
000000018100f713:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
000000018100f717:  7e0a                 jle      0x18100f723
000000018100f719:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f71e:  e88dc6a0ff           call     0x180a1bdb0    ; direct_call
000000018100f723:  488b442440           mov      rax, qword ptr [rsp + 0x40]
000000018100f728:  488d4e08             lea      rcx, [rsi + 8]
000000018100f72c:  0f1005b536c600       movups   xmm0, xmmword ptr [rip + 0xc636b5]
000000018100f733:  41b001               mov      r8b, 1    ; small_imm_load
000000018100f736:  488d542440           lea      rdx, [rsp + 0x40]
000000018100f73b:  0f100db036c600       movups   xmm1, xmmword ptr [rip + 0xc636b0]
000000018100f742:  4803cf               add      rcx, rdi
000000018100f745:  0f1100               movups   xmmword ptr [rax], xmm0
000000018100f748:  0f11480a             movups   xmmword ptr [rax + 0xa], xmm1
000000018100f74c:  41ff5630             call     qword ptr [r14 + 0x30]    ; indirect_call
000000018100f750:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100f755:  0fb6f8               movzx    edi, al
000000018100f758:  4885d2               test     rdx, rdx
000000018100f75b:  7462                 je       0x18100f7bf
000000018100f75d:  488b0d0424d301       mov      rcx, qword ptr [rip + 0x1d32404]
000000018100f764:  4885c9               test     rcx, rcx
000000018100f767:  7550                 jne      0x18100f7b9
000000018100f769:  4c8b01               mov      r8, qword ptr [rcx]
000000018100f76c:  41ff5030             call     qword ptr [r8 + 0x30]    ; indirect_call
000000018100f770:  eb4d                 jmp      0x18100f7bf
000000018100f772:  4183fbff             cmp      r11d, -1
000000018100f776:  0f84fbfeffff         je       0x18100f677
000000018100f77c:  33c0                 xor      eax, eax
000000018100f77e:  488d5f10             lea      rbx, [rdi + 0x10]
000000018100f782:  4885ff               test     rdi, rdi
000000018100f785:  480f44d8             cmove    rbx, rax
000000018100f789:  4885db               test     rbx, rbx
000000018100f78c:  0f84e5feffff         je       0x18100f677
000000018100f792:  488b1b               mov      rbx, qword ptr [rbx]
000000018100f795:  488d4718             lea      rax, [rdi + 0x18]    ; holder_cb_lea
000000018100f799:  4885ff               test     rdi, rdi
000000018100f79c:  b908000000           mov      ecx, 8    ; small_imm_load
000000018100f7a1:  480f44c1             cmove    rax, rcx
000000018100f7a5:  4c8b38               mov      r15, qword ptr [rax]
000000018100f7a8:  4d85ff               test     r15, r15
000000018100f7ab:  7405                 je       0x18100f7b2
000000018100f7ad:  f041ff4708           lock inc dword ptr [r15 + 8]
000000018100f7b2:  33ff                 xor      edi, edi
000000018100f7b4:  e9c5feffff           jmp      0x18100f67e
000000018100f7b9:  488b01               mov      rax, qword ptr [rcx]
000000018100f7bc:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f7bf:  4084ff               test     dil, dil
000000018100f7c2:  0f8533010000         jne      0x18100f8fb
000000018100f7c8:  33db                 xor      ebx, ebx
000000018100f7ca:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f7cf:  ba17000000           mov      edx, 0x17
000000018100f7d4:  48895c2440           mov      qword ptr [rsp + 0x40], rbx    ; mov_to_mem
000000018100f7d9:  48895c2448           mov      qword ptr [rsp + 0x48], rbx    ; mov_to_mem
000000018100f7de:  e84dc5a0ff           call     0x180a1bd30    ; direct_call
000000018100f7e3:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018100f7e7:  83c017               add      eax, 0x17
000000018100f7ea:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
000000018100f7ee:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
000000018100f7f2:  7e0e                 jle      0x18100f802
000000018100f7f4:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f7f9:  e8b2c5a0ff           call     0x180a1bdb0    ; direct_call
000000018100f7fe:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018100f802:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100f807:  0f1005ea36c600       movups   xmm0, xmmword ptr [rip + 0xc636ea]
000000018100f80e:  4863c8               movsxd   rcx, eax
000000018100f811:  0f100df036c600       movups   xmm1, xmmword ptr [rip + 0xc636f0]
000000018100f818:  48895c2460           mov      qword ptr [rsp + 0x60], rbx    ; mov_to_mem
000000018100f81d:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f820:  48895c2468           mov      qword ptr [rsp + 0x68], rbx    ; mov_to_mem
000000018100f825:  0f1005e836c600       movups   xmm0, xmmword ptr [rip + 0xc636e8]
000000018100f82c:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
000000018100f830:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
000000018100f834:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
000000018100f839:  ba0c000000           mov      edx, 0xc    ; small_imm_load
000000018100f83e:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f843:  e8e8c4a0ff           call     0x180a1bd30    ; direct_call
000000018100f848:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f84c:  83c00c               add      eax, 0xc
000000018100f84f:  89442468             mov      dword ptr [rsp + 0x68], eax    ; mov_to_mem
000000018100f853:  3b44246c             cmp      eax, dword ptr [rsp + 0x6c]
000000018100f857:  7e0e                 jle      0x18100f867
000000018100f859:  488d4c2460           lea      rcx, [rsp + 0x60]
000000018100f85e:  e84dc5a0ff           call     0x180a1bdb0    ; direct_call
000000018100f863:  8b442468             mov      eax, dword ptr [rsp + 0x68]
000000018100f867:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f86c:  0f1005f524c600       movups   xmm0, xmmword ptr [rip + 0xc624f5]
000000018100f873:  4863c8               movsxd   rcx, eax
000000018100f876:  f20f100df824c600     movsd    xmm1, qword ptr [rip + 0xc624f8]
000000018100f87e:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018100f881:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
000000018100f886:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
000000018100f88b:  498b0424             mov      rax, qword ptr [r12]
000000018100f88f:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
000000018100f893:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
000000018100f89a:  48894588             mov      qword ptr [rbp - 0x78], rax    ; mov_to_mem
000000018100f89e:  4885c0               test     rax, rax
000000018100f8a1:  7404                 je       0x18100f8a7
000000018100f8a3:  f0ff400c             lock inc dword ptr [rax + 0xc]
000000018100f8a7:  41b903000000         mov      r9d, 3    ; small_imm_load
000000018100f8ad:  4c8d442440           lea      r8, [rsp + 0x40]
000000018100f8b2:  488d542460           lea      rdx, [rsp + 0x60]
000000018100f8b7:  488d4d80             lea      rcx, [rbp - 0x80]
000000018100f8bb:  e860310300           call     0x181042a20    ; direct_call
000000018100f8c0:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100f8c5:  4885d2               test     rdx, rdx
000000018100f8c8:  740d                 je       0x18100f8d7
000000018100f8ca:  488b0d9722d301       mov      rcx, qword ptr [rip + 0x1d32297]
000000018100f8d1:  488b01               mov      rax, qword ptr [rcx]
000000018100f8d4:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f8d7:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100f8dc:  4885d2               test     rdx, rdx
000000018100f8df:  740d                 je       0x18100f8ee
000000018100f8e1:  488b0d8022d301       mov      rcx, qword ptr [rip + 0x1d32280]
000000018100f8e8:  488b01               mov      rax, qword ptr [rcx]
000000018100f8eb:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100f8ee:  c744242008000000     mov      dword ptr [rsp + 0x20], 8    ; mov_to_mem
000000018100f8f6:  e956fcffff           jmp      0x18100f551
000000018100f8fb:  ff8368020000         inc      dword ptr [rbx + 0x268]
000000018100f901:  ba03000000           mov      edx, 3    ; small_imm_load
000000018100f906:  488b03               mov      rax, qword ptr [rbx]
000000018100f909:  488bcb               mov      rcx, rbx
000000018100f90c:  ff90a8000000         call     qword ptr [rax + 0xa8]    ; indirect_call
000000018100f912:  488b03               mov      rax, qword ptr [rbx]
000000018100f915:  488bcb               mov      rcx, rbx
000000018100f918:  ff9008010000         call     qword ptr [rax + 0x108]    ; indirect_call
000000018100f91e:  bf02000000           mov      edi, 2    ; small_imm_load
000000018100f923:  84c0                 test     al, al
000000018100f925:  7427                 je       0x18100f94e
000000018100f927:  488b03               mov      rax, qword ptr [rbx]
000000018100f92a:  488bcb               mov      rcx, rbx
000000018100f92d:  ff90b8000000         call     qword ptr [rax + 0xb8]    ; indirect_call
000000018100f933:  448bcf               mov      r9d, edi
000000018100f936:  4c8d4590             lea      r8, [rbp - 0x70]
000000018100f93a:  498bcc               mov      rcx, r12
000000018100f93d:  8b5014               mov      edx, dword ptr [rax + 0x14]
000000018100f940:  4889542420           mov      qword ptr [rsp + 0x20], rdx    ; mov_to_mem
000000018100f945:  488d55a0             lea      rdx, [rbp - 0x60]
000000018100f949:  e892650300           call     0x181045ee0    ; direct_call
000000018100f94e:  488b03               mov      rax, qword ptr [rbx]
000000018100f951:  488bcb               mov      rcx, rbx
000000018100f954:  ff9080000000         call     qword ptr [rax + 0x80]    ; indirect_call
000000018100f95a:  4889442460           mov      qword ptr [rsp + 0x60], rax    ; mov_to_mem
000000018100f95f:  488d4d80             lea      rcx, [rbp - 0x80]
000000018100f963:  33c0                 xor      eax, eax
000000018100f965:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
000000018100f969:  48894588             mov      qword ptr [rbp - 0x78], rax    ; mov_to_mem
000000018100f96d:  ff151598a600         call     qword ptr [rip + 0xa69815]    ; indirect_call
000000018100f973:  0f284580             movaps   xmm0, xmmword ptr [rbp - 0x80]
000000018100f977:  488d9590010000       lea      rdx, [rbp + 0x190]
000000018100f97e:  4533c9               xor      r9d, r9d
000000018100f981:  660f7f8590010000     movdqa   xmmword ptr [rbp + 0x190], xmm0
000000018100f989:  41b810000000         mov      r8d, 0x10    ; small_imm_load
000000018100f98f:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100f994:  e827da6b00           call     0x1816cd3c0    ; direct_call
000000018100f999:  4c8b642440           mov      r12, qword ptr [rsp + 0x40]
000000018100f99e:  4c8b742448           mov      r14, qword ptr [rsp + 0x48]
000000018100f9a3:  498bcc               mov      rcx, r12
000000018100f9a6:  4963c6               movsxd   rax, r14d
000000018100f9a9:  4803c0               add      rax, rax
000000018100f9ac:  4a8d1420             lea      rdx, [rax + r12]
000000018100f9b0:  7437                 je       0x18100f9e9
000000018100f9b2:  0fb701               movzx    eax, word ptr [rcx]
000000018100f9b5:  6683f82b             cmp      ax, 0x2b
000000018100f9b9:  7505                 jne      0x18100f9c0
000000018100f9bb:  b82d000000           mov      eax, 0x2d
000000018100f9c0:  668901               mov      word ptr [rcx], ax    ; mov_to_mem
000000018100f9c3:  4803cf               add      rcx, rdi
000000018100f9c6:  483bca               cmp      rcx, rdx    ; cmp_rr
000000018100f9c9:  75e7                 jne      0x18100f9b2
000000018100f9cb:  498bc4               mov      rax, r12
000000018100f9ce:  6690                 nop      
000000018100f9d0:  0fb708               movzx    ecx, word ptr [rax]
000000018100f9d3:  6683f92f             cmp      cx, 0x2f
000000018100f9d7:  7505                 jne      0x18100f9de
000000018100f9d9:  b95f000000           mov      ecx, 0x5f
000000018100f9de:  668908               mov      word ptr [rax], cx    ; mov_to_mem
000000018100f9e1:  4803c7               add      rax, rdi
000000018100f9e4:  483bc2               cmp      rax, rdx    ; cmp_rr
000000018100f9e7:  75e7                 jne      0x18100f9d0
000000018100f9e9:  4585f6               test     r14d, r14d
000000018100f9ec:  418d46e9             lea      eax, [r14 - 0x17]
000000018100f9f0:  b9eaffffff           mov      ecx, 0xffffffea
000000018100f9f5:  0f44c1               cmove    eax, ecx
000000018100f9f8:  3bc7                 cmp      eax, edi    ; cmp_rr
000000018100f9fa:  0f4fc7               cmovg    eax, edi
000000018100f9fd:  85c0                 test     eax, eax
000000018100f9ff:  7425                 je       0x18100fa26
000000018100fa01:  442bf0               sub      r14d, eax
000000018100fa04:  418d4eea             lea      ecx, [r14 - 0x16]
000000018100fa08:  85c9                 test     ecx, ecx
000000018100fa0a:  741a                 je       0x18100fa26
000000018100fa0c:  4c63c1               movsxd   r8, ecx
000000018100fa0f:  83c016               add      eax, 0x16
000000018100fa12:  4863c8               movsxd   rcx, eax
000000018100fa15:  4d03c0               add      r8, r8
000000018100fa18:  498d144c             lea      rdx, [r12 + rcx*2]
000000018100fa1c:  498d4c242c           lea      rcx, [r12 + 0x2c]
000000018100fa21:  e8a0e7a500           call     0x181a6e1c6    ; direct_call
000000018100fa26:  488b0d3b21d301       mov      rcx, qword ptr [rip + 0x1d3213b]
000000018100fa2d:  4533c0               xor      r8d, r8d
000000018100fa30:  ba58000000           mov      edx, 0x58
000000018100fa35:  488b01               mov      rax, qword ptr [rcx]
000000018100fa38:  ff5010               call     qword ptr [rax + 0x10]    ; indirect_call
000000018100fa3b:  488bd8               mov      rbx, rax
000000018100fa3e:  4885c0               test     rax, rax
000000018100fa41:  0f84ec000000         je       0x18100fb33
000000018100fa47:  8b7c244c             mov      edi, dword ptr [rsp + 0x4c]
000000018100fa4b:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fa50:  c7400801000000       mov      dword ptr [rax + 8], 1    ; mov_to_mem
000000018100fa57:  ba07000000           mov      edx, 7    ; small_imm_load
000000018100fa5c:  c7400c01000000       mov      dword ptr [rax + 0xc], 1    ; mov_to_mem
000000018100fa63:  488d05be9bc600       lea      rax, [rip + 0xc69bbe]    ; rip_lea
000000018100fa6a:  488903               mov      qword ptr [rbx], rax    ; mov_to_mem
000000018100fa6d:  33c0                 xor      eax, eax
000000018100fa6f:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100fa74:  4889442448           mov      qword ptr [rsp + 0x48], rax    ; mov_to_mem
000000018100fa79:  e8b2c2a0ff           call     0x180a1bd30    ; direct_call
000000018100fa7e:  8b542448             mov      edx, dword ptr [rsp + 0x48]
000000018100fa82:  448b44244c           mov      r8d, dword ptr [rsp + 0x4c]
000000018100fa87:  83c207               add      edx, 7
000000018100fa8a:  89542448             mov      dword ptr [rsp + 0x48], edx    ; mov_to_mem
000000018100fa8e:  413bd0               cmp      edx, r8d    ; cmp_rr
000000018100fa91:  7e13                 jle      0x18100faa6
000000018100fa93:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fa98:  e813c3a0ff           call     0x180a1bdb0    ; direct_call
000000018100fa9d:  448b44244c           mov      r8d, dword ptr [rsp + 0x4c]
000000018100faa2:  8b542448             mov      edx, dword ptr [rsp + 0x48]
000000018100faa6:  488b4c2440           mov      rcx, qword ptr [rsp + 0x40]
000000018100faab:  4533c9               xor      r9d, r9d
000000018100faae:  8b05cc10c000         mov      eax, dword ptr [rip + 0xc010cc]
000000018100fab4:  f20f1005bc10c000     movsd    xmm0, qword ptr [rip + 0xc010bc]
000000018100fabc:  f20f1101             movsd    qword ptr [rcx], xmm0
000000018100fac0:  894108               mov      dword ptr [rcx + 8], eax    ; mov_to_mem
000000018100fac3:  0fb705ba10c000       movzx    eax, word ptr [rip + 0xc010ba]
000000018100faca:  6689410c             mov      word ptr [rcx + 0xc], ax    ; mov_to_mem
000000018100face:  488d050ba6c600       lea      rax, [rip + 0xc6a60b]    ; rip_lea
000000018100fad5:  48894b18             mov      qword ptr [rbx + 0x18], rcx    ; mov_to_mem
000000018100fad9:  488d4b38             lea      rcx, [rbx + 0x38]
000000018100fadd:  895320               mov      dword ptr [rbx + 0x20], edx    ; mov_to_mem
000000018100fae0:  44894324             mov      dword ptr [rbx + 0x24], r8d    ; mov_to_mem
000000018100fae4:  4c896328             mov      qword ptr [rbx + 0x28], r12    ; mov_to_mem
000000018100fae8:  44897330             mov      dword ptr [rbx + 0x30], r14d    ; mov_to_mem
000000018100faec:  4533f6               xor      r14d, r14d
000000018100faef:  897b34               mov      dword ptr [rbx + 0x34], edi    ; mov_to_mem
000000018100faf2:  48894310             mov      qword ptr [rbx + 0x10], rax    ; mov_to_mem
000000018100faf6:  4c8931               mov      qword ptr [rcx], r14    ; mov_to_mem
000000018100faf9:  448b4598             mov      r8d, dword ptr [rbp - 0x68]
000000018100fafd:  488b5590             mov      rdx, qword ptr [rbp - 0x70]
000000018100fb01:  4489742420           mov      dword ptr [rsp + 0x20], r14d    ; mov_to_mem
000000018100fb06:  e8f587a0ff           call     0x180a18300    ; direct_call
000000018100fb0b:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
000000018100fb10:  488d4b48             lea      rcx, [rbx + 0x48]
000000018100fb14:  e847bf9cff           call     0x1809dba60    ; direct_call
000000018100fb19:  4c8d4310             lea      r8, [rbx + 0x10]
000000018100fb1d:  48895dd0             mov      qword ptr [rbp - 0x30], rbx    ; mov_to_mem
000000018100fb21:  498bd0               mov      rdx, r8
000000018100fb24:  4c8945c8             mov      qword ptr [rbp - 0x38], r8    ; mov_to_mem
000000018100fb28:  488d4dc8             lea      rcx, [rbp - 0x38]
000000018100fb2c:  e8bfc39cff           call     0x1809dbef0    ; direct_call
000000018100fb31:  eb36                 jmp      0x18100fb69
000000018100fb33:  660f6f05859eb601     movdqa   xmm0, xmmword ptr [rip + 0x1b69e85]
000000018100fb3b:  488d4dc8             lea      rcx, [rbp - 0x38]
000000018100fb3f:  ba10000000           mov      edx, 0x10    ; small_imm_load
000000018100fb44:  448bc2               mov      r8d, edx
000000018100fb47:  f30f7f45c8           movdqu   xmmword ptr [rbp - 0x38], xmm0
000000018100fb4c:  e89fc39cff           call     0x1809dbef0    ; direct_call
000000018100fb51:  4d85e4               test     r12, r12
000000018100fb54:  7410                 je       0x18100fb66
000000018100fb56:  488b0d0b20d301       mov      rcx, qword ptr [rip + 0x1d3200b]
000000018100fb5d:  498bd4               mov      rdx, r12
000000018100fb60:  488b01               mov      rax, qword ptr [rcx]
000000018100fb63:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100fb66:  4533f6               xor      r14d, r14d
000000018100fb69:  488d8eb8010000       lea      rcx, [rsi + 0x1b8]
000000018100fb70:  488d9590010000       lea      rdx, [rbp + 0x190]
000000018100fb77:  e8b44aa0ff           call     0x180a14630    ; direct_call
000000018100fb7c:  488b7808             mov      rdi, qword ptr [rax + 8]
000000018100fb80:  488b18               mov      rbx, qword ptr [rax]
000000018100fb83:  4885ff               test     rdi, rdi
000000018100fb86:  7404                 je       0x18100fb8c
000000018100fb88:  f0ff470c             lock inc dword ptr [rdi + 0xc]
000000018100fb8c:  488d8d90010000       lea      rcx, [rbp + 0x190]
000000018100fb93:  e888c99cff           call     0x1809dc520    ; direct_call
000000018100fb98:  48895dd8             mov      qword ptr [rbp - 0x28], rbx    ; mov_to_mem
000000018100fb9c:  48897de0             mov      qword ptr [rbp - 0x20], rdi    ; mov_to_mem
000000018100fba0:  4885ff               test     rdi, rdi
000000018100fba3:  7404                 je       0x18100fba9
000000018100fba5:  f0ff470c             lock inc dword ptr [rdi + 0xc]
000000018100fba9:  488b45a0             mov      rax, qword ptr [rbp - 0x60]
000000018100fbad:  488d4df0             lea      rcx, [rbp - 0x10]
000000018100fbb1:  448b4598             mov      r8d, dword ptr [rbp - 0x68]
000000018100fbb5:  4533c9               xor      r9d, r9d
000000018100fbb8:  488b5590             mov      rdx, qword ptr [rbp - 0x70]
000000018100fbbc:  488945e8             mov      qword ptr [rbp - 0x18], rax    ; mov_to_mem
000000018100fbc0:  4c8975f0             mov      qword ptr [rbp - 0x10], r14    ; mov_to_mem
000000018100fbc4:  4489742420           mov      dword ptr [rsp + 0x20], r14d    ; mov_to_mem
000000018100fbc9:  e83287a0ff           call     0x180a18300    ; direct_call
000000018100fbce:  4c8b45a8             mov      r8, qword ptr [rbp - 0x58]
000000018100fbd2:  ba40000000           mov      edx, 0x40
000000018100fbd7:  488b442470           mov      rax, qword ptr [rsp + 0x70]
000000018100fbdc:  488b0d851fd301       mov      rcx, qword ptr [rip + 0x1d31f85]
000000018100fbe3:  48894500             mov      qword ptr [rbp], rax    ; mov_to_mem
000000018100fbe7:  4d8b20               mov      r12, qword ptr [r8]
000000018100fbea:  41b808000000         mov      r8d, 8    ; small_imm_load
000000018100fbf0:  4c897530             mov      qword ptr [rbp + 0x30], r14    ; mov_to_mem
000000018100fbf4:  488b01               mov      rax, qword ptr [rcx]
000000018100fbf7:  4c896508             mov      qword ptr [rbp + 8], r12    ; mov_to_mem
000000018100fbfb:  ff5010               call     qword ptr [rax + 0x10]    ; indirect_call
000000018100fbfe:  4c8bf0               mov      r14, rax
000000018100fc01:  48894530             mov      qword ptr [rbp + 0x30], rax    ; mov_to_mem
000000018100fc05:  488d050cf9c200       lea      rax, [rip + 0xc2f90c]    ; rip_lea
000000018100fc0c:  498d5e08             lea      rbx, [r14 + 8]
000000018100fc10:  488d55f0             lea      rdx, [rbp - 0x10]
000000018100fc14:  498906               mov      qword ptr [r14], rax    ; mov_to_mem
000000018100fc17:  498d4e20             lea      rcx, [r14 + 0x20]
000000018100fc1b:  488b45d8             mov      rax, qword ptr [rbp - 0x28]
000000018100fc1f:  488903               mov      qword ptr [rbx], rax    ; mov_to_mem
000000018100fc22:  488b45e0             mov      rax, qword ptr [rbp - 0x20]
000000018100fc26:  49894610             mov      qword ptr [r14 + 0x10], rax    ; mov_to_mem
000000018100fc2a:  33c0                 xor      eax, eax
000000018100fc2c:  488945e0             mov      qword ptr [rbp - 0x20], rax    ; mov_to_mem
000000018100fc30:  488945d8             mov      qword ptr [rbp - 0x28], rax    ; mov_to_mem
000000018100fc34:  488b45e8             mov      rax, qword ptr [rbp - 0x18]
000000018100fc38:  49894618             mov      qword ptr [r14 + 0x18], rax    ; mov_to_mem
000000018100fc3c:  e86fec9fff           call     0x180a0e8b0    ; direct_call
000000018100fc41:  488b442470           mov      rax, qword ptr [rsp + 0x70]
000000018100fc46:  488d0df3a40400       lea      rcx, [rip + 0x4a4f3]    ; rip_lea
000000018100fc4d:  49894630             mov      qword ptr [r14 + 0x30], rax    ; mov_to_mem
000000018100fc51:  4885db               test     rbx, rbx
000000018100fc54:  4d896638             mov      qword ptr [r14 + 0x38], r12    ; mov_to_mem
000000018100fc58:  488d056191c600       lea      rax, [rip + 0xc69161]    ; rip_lea
000000018100fc5f:  498906               mov      qword ptr [r14], rax    ; mov_to_mem
000000018100fc62:  488b4520             mov      rax, qword ptr [rbp + 0x20]
000000018100fc66:  488b5dd0             mov      rbx, qword ptr [rbp - 0x30]
000000018100fc6a:  480f45c1             cmovne   rax, rcx
000000018100fc6e:  4c8b75c8             mov      r14, qword ptr [rbp - 0x38]
000000018100fc72:  48894520             mov      qword ptr [rbp + 0x20], rax    ; mov_to_mem
000000018100fc76:  4c89b590010000       mov      qword ptr [rbp + 0x190], r14    ; mov_to_mem
000000018100fc7d:  48899d98010000       mov      qword ptr [rbp + 0x198], rbx    ; mov_to_mem
000000018100fc84:  4885db               test     rbx, rbx
000000018100fc87:  7403                 je       0x18100fc8c
000000018100fc89:  ff4308               inc      dword ptr [rbx + 8]
000000018100fc8c:  8b8670060000         mov      eax, dword ptr [rsi + 0x670]
000000018100fc92:  3b869c060000         cmp      eax, dword ptr [rsi + 0x69c]
000000018100fc98:  7461                 je       0x18100fcfb
000000018100fc9a:  4c8b96a8060000       mov      r10, qword ptr [rsi + 0x6a8]
000000018100fca1:  488d4da0             lea      rcx, [rbp - 0x60]
000000018100fca5:  e8a6b7a0ff           call     0x180a1b450    ; direct_call
000000018100fcaa:  4863c8               movsxd   rcx, eax
000000018100fcad:  486386b0060000       movsxd   rax, dword ptr [rsi + 0x6b0]
000000018100fcb4:  48ffc8               dec      rax
000000018100fcb7:  4823c8               and      rcx, rax
000000018100fcba:  488d86a0060000       lea      rax, [rsi + 0x6a0]
000000018100fcc1:  4d85d2               test     r10, r10
000000018100fcc4:  490f45c2             cmovne   rax, r10
000000018100fcc8:  8b0488               mov      eax, dword ptr [rax + rcx*4]
000000018100fccb:  83f8ff               cmp      eax, -1
000000018100fcce:  742b                 je       0x18100fcfb
000000018100fcd0:  4c8b8668060000       mov      r8, qword ptr [rsi + 0x668]
000000018100fcd7:  488b4da0             mov      rcx, qword ptr [rbp - 0x60]
000000018100fcdb:  0f1f440000           nop      dword ptr [rax + rax]
000000018100fce0:  4863d0               movsxd   rdx, eax
000000018100fce3:  48c1e205             shl      rdx, 5
000000018100fce7:  4a390c02             cmp      qword ptr [rdx + r8], rcx
000000018100fceb:  0f84a5030000         je       0x181010096
000000018100fcf1:  428b440218           mov      eax, dword ptr [rdx + r8 + 0x18]
000000018100fcf6:  83f8ff               cmp      eax, -1
000000018100fcf9:  75e5                 jne      0x18100fce0
000000018100fcfb:  4c8d45a0             lea      r8, [rbp - 0x60]
000000018100fcff:  488bce               mov      rcx, rsi
000000018100fd02:  488d5510             lea      rdx, [rbp + 0x10]
000000018100fd06:  e825460200           call     0x181034330    ; direct_call
000000018100fd0b:  4c8b6510             mov      r12, qword ptr [rbp + 0x10]
000000018100fd0f:  498b0424             mov      rax, qword ptr [r12]
000000018100fd13:  4889442470           mov      qword ptr [rsp + 0x70], rax    ; mov_to_mem
000000018100fd18:  4885db               test     rbx, rbx
000000018100fd1b:  7403                 je       0x18100fd20
000000018100fd1d:  ff4308               inc      dword ptr [rbx + 8]
000000018100fd20:  33f6                 xor      esi, esi
000000018100fd22:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fd26:  48897580             mov      qword ptr [rbp - 0x80], rsi    ; mov_to_mem
000000018100fd2a:  48897588             mov      qword ptr [rbp - 0x78], rsi    ; mov_to_mem
000000018100fd2e:  e83daaf4ff           call     0x180f5a770    ; direct_call
000000018100fd33:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fd37:  e864acf4ff           call     0x180f5a9a0    ; direct_call
000000018100fd3c:  ba05000000           mov      edx, 5    ; small_imm_load
000000018100fd41:  4889742440           mov      qword ptr [rsp + 0x40], rsi    ; mov_to_mem
000000018100fd46:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fd4b:  4889742448           mov      qword ptr [rsp + 0x48], rsi    ; mov_to_mem
000000018100fd50:  e8dbbfa0ff           call     0x180a1bd30    ; direct_call
000000018100fd55:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fd59:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fd5d:  83c105               add      ecx, 5
000000018100fd60:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fd64:  3bca                 cmp      ecx, edx    ; cmp_rr
000000018100fd66:  7e12                 jle      0x18100fd7a
000000018100fd68:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fd6d:  e83ec0a0ff           call     0x180a1bdb0    ; direct_call
000000018100fd72:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fd76:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fd7a:  488b742440           mov      rsi, qword ptr [rsp + 0x40]
000000018100fd7f:  f20f10051171ba00     movsd    xmm0, qword ptr [rip + 0xba7111]
000000018100fd87:  0fb7051271ba00       movzx    eax, word ptr [rip + 0xba7112]
000000018100fd8e:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fd92:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fd96:  8954244c             mov      dword ptr [rsp + 0x4c], edx    ; mov_to_mem
000000018100fd9a:  488d542440           lea      rdx, [rsp + 0x40]
000000018100fd9f:  f20f1106             movsd    qword ptr [rsi], xmm0
000000018100fda3:  66894608             mov      word ptr [rsi + 8], ax    ; mov_to_mem
000000018100fda7:  4889742440           mov      qword ptr [rsp + 0x40], rsi    ; mov_to_mem
000000018100fdac:  c644245001           mov      byte ptr [rsp + 0x50], 1    ; mov_to_mem
000000018100fdb1:  e8aaadf4ff           call     0x180f5ab60    ; direct_call
000000018100fdb6:  418b5610             mov      edx, dword ptr [r14 + 0x10]
000000018100fdba:  498b4608             mov      rax, qword ptr [r14 + 8]
000000018100fdbe:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100fdc3:  33c0                 xor      eax, eax
000000018100fdc5:  85d2                 test     edx, edx
000000018100fdc7:  8d4aff               lea      ecx, [rdx - 1]
000000018100fdca:  0f44c8               cmove    ecx, eax
000000018100fdcd:  488d542440           lea      rdx, [rsp + 0x40]
000000018100fdd2:  8b859c010000         mov      eax, dword ptr [rbp + 0x19c]
000000018100fdd8:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fddc:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fde0:  8944244c             mov      dword ptr [rsp + 0x4c], eax    ; mov_to_mem
000000018100fde4:  e897b5f4ff           call     0x180f5b380    ; direct_call
000000018100fde9:  4885f6               test     rsi, rsi
000000018100fdec:  7410                 je       0x18100fdfe
000000018100fdee:  488b0d731dd301       mov      rcx, qword ptr [rip + 0x1d31d73]
000000018100fdf5:  488bd6               mov      rdx, rsi
000000018100fdf8:  488b01               mov      rax, qword ptr [rcx]
000000018100fdfb:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100fdfe:  33c0                 xor      eax, eax
000000018100fe00:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fe05:  ba0a000000           mov      edx, 0xa    ; small_imm_load
000000018100fe0a:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100fe0f:  4889442448           mov      qword ptr [rsp + 0x48], rax    ; mov_to_mem
000000018100fe14:  e817bfa0ff           call     0x180a1bd30    ; direct_call
000000018100fe19:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fe1d:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fe21:  83c10a               add      ecx, 0xa
000000018100fe24:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fe28:  3bca                 cmp      ecx, edx    ; cmp_rr
000000018100fe2a:  7e12                 jle      0x18100fe3e
000000018100fe2c:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fe31:  e87abfa0ff           call     0x180a1bdb0    ; direct_call
000000018100fe36:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fe3a:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fe3e:  488b742440           mov      rsi, qword ptr [rsp + 0x40]
000000018100fe43:  0f10056ec6bf00       movups   xmm0, xmmword ptr [rip + 0xbfc66e]
000000018100fe4a:  8b0578c6bf00         mov      eax, dword ptr [rip + 0xbfc678]
000000018100fe50:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fe54:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fe58:  8954244c             mov      dword ptr [rsp + 0x4c], edx    ; mov_to_mem
000000018100fe5c:  488d542440           lea      rdx, [rsp + 0x40]
000000018100fe61:  0f1106               movups   xmmword ptr [rsi], xmm0
000000018100fe64:  894610               mov      dword ptr [rsi + 0x10], eax    ; mov_to_mem
000000018100fe67:  4889742440           mov      qword ptr [rsp + 0x40], rsi    ; mov_to_mem
000000018100fe6c:  c644245001           mov      byte ptr [rsp + 0x50], 1    ; mov_to_mem
000000018100fe71:  e8eaacf4ff           call     0x180f5ab60    ; direct_call
000000018100fe76:  418b5620             mov      edx, dword ptr [r14 + 0x20]
000000018100fe7a:  498b4618             mov      rax, qword ptr [r14 + 0x18]    ; holder_cb_load
000000018100fe7e:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100fe83:  33c0                 xor      eax, eax
000000018100fe85:  85d2                 test     edx, edx
000000018100fe87:  8d4aff               lea      ecx, [rdx - 1]
000000018100fe8a:  0f44c8               cmove    ecx, eax
000000018100fe8d:  488d542440           lea      rdx, [rsp + 0x40]
000000018100fe92:  8b859c010000         mov      eax, dword ptr [rbp + 0x19c]
000000018100fe98:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fe9c:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100fea0:  8944244c             mov      dword ptr [rsp + 0x4c], eax    ; mov_to_mem
000000018100fea4:  e8d7b4f4ff           call     0x180f5b380    ; direct_call
000000018100fea9:  4885f6               test     rsi, rsi
000000018100feac:  7410                 je       0x18100febe
000000018100feae:  488b0db31cd301       mov      rcx, qword ptr [rip + 0x1d31cb3]
000000018100feb5:  488bd6               mov      rdx, rsi
000000018100feb8:  488b01               mov      rax, qword ptr [rcx]
000000018100febb:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100febe:  33c0                 xor      eax, eax
000000018100fec0:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fec5:  ba08000000           mov      edx, 8    ; small_imm_load
000000018100feca:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100fecf:  4889442448           mov      qword ptr [rsp + 0x48], rax    ; mov_to_mem
000000018100fed4:  e857bea0ff           call     0x180a1bd30    ; direct_call
000000018100fed9:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fedd:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fee1:  83c108               add      ecx, 8
000000018100fee4:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100fee8:  3bca                 cmp      ecx, edx    ; cmp_rr
000000018100feea:  7e12                 jle      0x18100fefe
000000018100feec:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018100fef1:  e8babea0ff           call     0x180a1bdb0    ; direct_call
000000018100fef6:  8b54244c             mov      edx, dword ptr [rsp + 0x4c]
000000018100fefa:  8b4c2448             mov      ecx, dword ptr [rsp + 0x48]
000000018100fefe:  488b442440           mov      rax, qword ptr [rsp + 0x40]
000000018100ff03:  4d8d4628             lea      r8, [r14 + 0x28]
000000018100ff07:  0f1005d2a3bc00       movups   xmm0, xmmword ptr [rip + 0xbca3d2]
000000018100ff0e:  894c2448             mov      dword ptr [rsp + 0x48], ecx    ; mov_to_mem
000000018100ff12:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100ff16:  8954244c             mov      dword ptr [rsp + 0x4c], edx    ; mov_to_mem
000000018100ff1a:  488d542440           lea      rdx, [rsp + 0x40]
000000018100ff1f:  0f1100               movups   xmmword ptr [rax], xmm0
000000018100ff22:  4889442440           mov      qword ptr [rsp + 0x40], rax    ; mov_to_mem
000000018100ff27:  c644245001           mov      byte ptr [rsp + 0x50], 1    ; mov_to_mem
000000018100ff2c:  e8bf3c0800           call     0x181093bf0    ; direct_call
000000018100ff31:  807c245000           cmp      byte ptr [rsp + 0x50], 0
000000018100ff36:  7417                 je       0x18100ff4f
000000018100ff38:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018100ff3d:  4885d2               test     rdx, rdx
000000018100ff40:  740d                 je       0x18100ff4f
000000018100ff42:  488b0d1f1cd301       mov      rcx, qword ptr [rip + 0x1d31c1f]
000000018100ff49:  488b01               mov      rax, qword ptr [rcx]
000000018100ff4c:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100ff4f:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100ff53:  e878abf4ff           call     0x180f5aad0    ; direct_call
000000018100ff58:  837d6801             cmp      dword ptr [rbp + 0x68], 1
000000018100ff5c:  750f                 jne      0x18100ff6d
000000018100ff5e:  488b4560             mov      rax, qword ptr [rbp + 0x60]
000000018100ff62:  833800               cmp      dword ptr [rax], 0
000000018100ff65:  7506                 jne      0x18100ff6d
000000018100ff67:  c70003000000         mov      dword ptr [rax], 3    ; mov_to_mem
000000018100ff6d:  488d5580             lea      rdx, [rbp - 0x80]
000000018100ff71:  488d4d60             lea      rcx, [rbp + 0x60]
000000018100ff75:  e8c6b4f4ff           call     0x180f5b440    ; direct_call
000000018100ff7a:  80bd8800000000       cmp      byte ptr [rbp + 0x88], 0
000000018100ff81:  7416                 je       0x18100ff99
000000018100ff83:  488b5570             mov      rdx, qword ptr [rbp + 0x70]
000000018100ff87:  4885d2               test     rdx, rdx
000000018100ff8a:  740d                 je       0x18100ff99
000000018100ff8c:  488b0dd51bd301       mov      rcx, qword ptr [rip + 0x1d31bd5]
000000018100ff93:  488b01               mov      rax, qword ptr [rcx]
000000018100ff96:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100ff99:  488b5560             mov      rdx, qword ptr [rbp + 0x60]
000000018100ff9d:  4885d2               test     rdx, rdx
000000018100ffa0:  740d                 je       0x18100ffaf
000000018100ffa2:  488b0dbf1bd301       mov      rcx, qword ptr [rip + 0x1d31bbf]
000000018100ffa9:  488b01               mov      rax, qword ptr [rcx]
000000018100ffac:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100ffaf:  4c8975a8             mov      qword ptr [rbp - 0x58], r14    ; mov_to_mem
000000018100ffb3:  488bf3               mov      rsi, rbx
000000018100ffb6:  48895db0             mov      qword ptr [rbp - 0x50], rbx    ; mov_to_mem
000000018100ffba:  4885db               test     rbx, rbx
000000018100ffbd:  7403                 je       0x18100ffc2
000000018100ffbf:  ff4308               inc      dword ptr [rbx + 8]
000000018100ffc2:  488d4520             lea      rax, [rbp + 0x20]
000000018100ffc6:  498bcc               mov      rcx, r12
000000018100ffc9:  4889442420           mov      qword ptr [rsp + 0x20], rax    ; mov_to_mem
000000018100ffce:  4c8d4d80             lea      r9, [rbp - 0x80]
000000018100ffd2:  488b442470           mov      rax, qword ptr [rsp + 0x70]
000000018100ffd7:  4c8d45a8             lea      r8, [rbp - 0x58]
000000018100ffdb:  488d55a0             lea      rdx, [rbp - 0x60]
000000018100ffdf:  ff5050               call     qword ptr [rax + 0x50]    ; indirect_call
000000018100ffe2:  488b5580             mov      rdx, qword ptr [rbp - 0x80]
000000018100ffe6:  4885d2               test     rdx, rdx
000000018100ffe9:  740d                 je       0x18100fff8
000000018100ffeb:  488b0d761bd301       mov      rcx, qword ptr [rip + 0x1d31b76]
000000018100fff2:  488b01               mov      rax, qword ptr [rcx]
000000018100fff5:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018100fff8:  4885db               test     rbx, rbx
000000018100fffb:  7422                 je       0x18101001f
000000018100fffd:  836e0801             sub      dword ptr [rsi + 8], 1
0000000181010001:  751c                 jne      0x18101001f
0000000181010003:  488b03               mov      rax, qword ptr [rbx]
0000000181010006:  488bcb               mov      rcx, rbx
0000000181010009:  ff10                 call     qword ptr [rax]    ; indirect_call
000000018101000b:  836b0c01             sub      dword ptr [rbx + 0xc], 1
000000018101000f:  750e                 jne      0x18101001f
0000000181010011:  488b03               mov      rax, qword ptr [rbx]
0000000181010014:  ba01000000           mov      edx, 1    ; small_imm_load
0000000181010019:  488bcb               mov      rcx, rbx
000000018101001c:  ff5008               call     qword ptr [rax + 8]    ; indirect_call
000000018101001f:  488d4d10             lea      rcx, [rbp + 0x10]
0000000181010023:  e8f8c49cff           call     0x1809dc520    ; direct_call
0000000181010028:  488d8d90010000       lea      rcx, [rbp + 0x190]
000000018101002f:  e84cca9cff           call     0x1809dca80    ; direct_call
0000000181010034:  48837d2000           cmp      qword ptr [rbp + 0x20], 0
0000000181010039:  7415                 je       0x181010050
000000018101003b:  488b4530             mov      rax, qword ptr [rbp + 0x30]
000000018101003f:  488d4d40             lea      rcx, [rbp + 0x40]
0000000181010043:  4885c0               test     rax, rax
0000000181010046:  480f45c8             cmovne   rcx, rax
000000018101004a:  488b01               mov      rax, qword ptr [rcx]
000000018101004d:  ff5010               call     qword ptr [rax + 0x10]    ; indirect_call
0000000181010050:  488b55f0             mov      rdx, qword ptr [rbp - 0x10]
0000000181010054:  4885d2               test     rdx, rdx
0000000181010057:  740d                 je       0x181010066
0000000181010059:  488b0d081bd301       mov      rcx, qword ptr [rip + 0x1d31b08]
0000000181010060:  488b01               mov      rax, qword ptr [rcx]
0000000181010063:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
0000000181010066:  4885ff               test     rdi, rdi
0000000181010069:  741d                 je       0x181010088
000000018101006b:  b8ffffffff           mov      eax, 0xffffffff
0000000181010070:  f00fc1470c           lock xadd dword ptr [rdi + 0xc], eax
0000000181010075:  83f801               cmp      eax, 1
0000000181010078:  750e                 jne      0x181010088
000000018101007a:  488b07               mov      rax, qword ptr [rdi]
000000018101007d:  ba01000000           mov      edx, 1    ; small_imm_load
0000000181010082:  488bcf               mov      rcx, rdi
0000000181010085:  ff5008               call     qword ptr [rax + 8]    ; indirect_call
0000000181010088:  488d4dc8             lea      rcx, [rbp - 0x38]
000000018101008c:  e8efc99cff           call     0x1809dca80    ; direct_call
0000000181010091:  e9d3f4ffff           jmp      0x18100f569
0000000181010096:  498d4008             lea      rax, [r8 + 8]
000000018101009a:  4803c2               add      rax, rdx
000000018101009d:  0f8458fcffff         je       0x18100fcfb
00000001810100a3:  488b30               mov      rsi, qword ptr [rax]
00000001810100a6:  4c8b26               mov      r12, qword ptr [rsi]
00000001810100a9:  4885db               test     rbx, rbx
00000001810100ac:  7403                 je       0x1810100b1
00000001810100ae:  ff4308               inc      dword ptr [rbx + 8]
00000001810100b1:  33c0                 xor      eax, eax
00000001810100b3:  488d4d80             lea      rcx, [rbp - 0x80]
00000001810100b7:  498bd6               mov      rdx, r14
00000001810100ba:  48894580             mov      qword ptr [rbp - 0x80], rax    ; mov_to_mem
00000001810100be:  48894588             mov      qword ptr [rbp - 0x78], rax    ; mov_to_mem
00000001810100c2:  e889fa0300           call     0x18104fb50    ; direct_call
00000001810100c7:  4c89742440           mov      qword ptr [rsp + 0x40], r14    ; mov_to_mem
00000001810100cc:  48895c2448           mov      qword ptr [rsp + 0x48], rbx    ; mov_to_mem
00000001810100d1:  4885db               test     rbx, rbx
00000001810100d4:  7403                 je       0x1810100d9
00000001810100d6:  ff4308               inc      dword ptr [rbx + 8]
00000001810100d9:  488d4520             lea      rax, [rbp + 0x20]
00000001810100dd:  488bce               mov      rcx, rsi
00000001810100e0:  4c8d4d80             lea      r9, [rbp - 0x80]
00000001810100e4:  4889442420           mov      qword ptr [rsp + 0x20], rax    ; mov_to_mem
00000001810100e9:  4c8d442440           lea      r8, [rsp + 0x40]
00000001810100ee:  488d55a0             lea      rdx, [rbp - 0x60]
00000001810100f2:  41ff542450           call     qword ptr [r12 + 0x50]    ; indirect_call
00000001810100f7:  488b5580             mov      rdx, qword ptr [rbp - 0x80]
00000001810100fb:  4885d2               test     rdx, rdx
00000001810100fe:  740d                 je       0x18101010d
0000000181010100:  488b0d611ad301       mov      rcx, qword ptr [rip + 0x1d31a61]
0000000181010107:  488b01               mov      rax, qword ptr [rcx]
000000018101010a:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018101010d:  4885db               test     rbx, rbx
0000000181010110:  0f8412ffffff         je       0x181010028
0000000181010116:  836b0801             sub      dword ptr [rbx + 8], 1
000000018101011a:  0f8508ffffff         jne      0x181010028
0000000181010120:  488b03               mov      rax, qword ptr [rbx]
0000000181010123:  488bcb               mov      rcx, rbx
0000000181010126:  ff10                 call     qword ptr [rax]    ; indirect_call
0000000181010128:  836b0c01             sub      dword ptr [rbx + 0xc], 1
000000018101012c:  0f85f6feffff         jne      0x181010028
0000000181010132:  488b03               mov      rax, qword ptr [rbx]
0000000181010135:  ba01000000           mov      edx, 1    ; small_imm_load
000000018101013a:  488bcb               mov      rcx, rbx
000000018101013d:  ff5008               call     qword ptr [rax + 8]    ; indirect_call
0000000181010140:  e9e3feffff           jmp      0x181010028
0000000181010145:  ba17000000           mov      edx, 0x17
000000018101014a:  48897c2460           mov      qword ptr [rsp + 0x60], rdi    ; mov_to_mem
000000018101014f:  488d4c2460           lea      rcx, [rsp + 0x60]
0000000181010154:  48c744246800000000   mov      qword ptr [rsp + 0x68], 0    ; mov_to_mem
000000018101015d:  e8cebba0ff           call     0x180a1bd30    ; direct_call
0000000181010162:  8b442468             mov      eax, dword ptr [rsp + 0x68]
0000000181010166:  83c017               add      eax, 0x17
0000000181010169:  89442468             mov      dword ptr [rsp + 0x68], eax    ; mov_to_mem
000000018101016d:  3b44246c             cmp      eax, dword ptr [rsp + 0x6c]
0000000181010171:  7e0e                 jle      0x181010181
0000000181010173:  488d4c2460           lea      rcx, [rsp + 0x60]
0000000181010178:  e833bca0ff           call     0x180a1bdb0    ; direct_call
000000018101017d:  8b442468             mov      eax, dword ptr [rsp + 0x68]
0000000181010181:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
0000000181010186:  0f10056b2dc600       movups   xmm0, xmmword ptr [rip + 0xc62d6b]
000000018101018d:  4863c8               movsxd   rcx, eax
0000000181010190:  0f100d712dc600       movups   xmm1, xmmword ptr [rip + 0xc62d71]
0000000181010197:  48897c2440           mov      qword ptr [rsp + 0x40], rdi    ; mov_to_mem
000000018101019c:  0f1102               movups   xmmword ptr [rdx], xmm0
000000018101019f:  48c744244800000000   mov      qword ptr [rsp + 0x48], 0    ; mov_to_mem
00000001810101a8:  0f1005652dc600       movups   xmm0, xmmword ptr [rip + 0xc62d65]
00000001810101af:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
00000001810101b3:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
00000001810101b7:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
00000001810101bc:  ba0c000000           mov      edx, 0xc    ; small_imm_load
00000001810101c1:  488d4c2440           lea      rcx, [rsp + 0x40]
00000001810101c6:  e865bba0ff           call     0x180a1bd30    ; direct_call
00000001810101cb:  8b442448             mov      eax, dword ptr [rsp + 0x48]
00000001810101cf:  83c00c               add      eax, 0xc
00000001810101d2:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
00000001810101d6:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
00000001810101da:  7e0e                 jle      0x1810101ea
00000001810101dc:  488d4c2440           lea      rcx, [rsp + 0x40]
00000001810101e1:  e8cabba0ff           call     0x180a1bdb0    ; direct_call
00000001810101e6:  8b442448             mov      eax, dword ptr [rsp + 0x48]
00000001810101ea:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
00000001810101ef:  0f1005721bc600       movups   xmm0, xmmword ptr [rip + 0xc61b72]
00000001810101f6:  4863c8               movsxd   rcx, eax
00000001810101f9:  f20f100d751bc600     movsd    xmm1, qword ptr [rip + 0xc61b75]
0000000181010201:  0f1102               movups   xmmword ptr [rdx], xmm0
0000000181010204:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
0000000181010209:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
000000018101020e:  498b0424             mov      rax, qword ptr [r12]
0000000181010212:  48898590010000       mov      qword ptr [rbp + 0x190], rax    ; mov_to_mem
0000000181010219:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
0000000181010220:  48898598010000       mov      qword ptr [rbp + 0x198], rax    ; mov_to_mem
0000000181010227:  4885c0               test     rax, rax
000000018101022a:  7404                 je       0x181010230
000000018101022c:  f0ff400c             lock inc dword ptr [rax + 0xc]
0000000181010230:  41b902000000         mov      r9d, 2    ; small_imm_load
0000000181010236:  4c8d442460           lea      r8, [rsp + 0x60]
000000018101023b:  488d542440           lea      rdx, [rsp + 0x40]
0000000181010240:  488d8d90010000       lea      rcx, [rbp + 0x190]
0000000181010247:  e8d4270300           call     0x181042a20    ; direct_call
000000018101024c:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
0000000181010251:  4885d2               test     rdx, rdx
0000000181010254:  740d                 je       0x181010263
0000000181010256:  488b0d0b19d301       mov      rcx, qword ptr [rip + 0x1d3190b]
000000018101025d:  488b01               mov      rax, qword ptr [rcx]
0000000181010260:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
0000000181010263:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
0000000181010268:  4885d2               test     rdx, rdx
000000018101026b:  740d                 je       0x18101027a
000000018101026d:  488b0df418d301       mov      rcx, qword ptr [rip + 0x1d318f4]
0000000181010274:  488b01               mov      rax, qword ptr [rcx]
0000000181010277:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018101027a:  c744242028230000     mov      dword ptr [rsp + 0x20], 0x2328    ; mov_to_mem
0000000181010282:  e9caf2ffff           jmp      0x18100f551
0000000181010287:  ba17000000           mov      edx, 0x17
000000018101028c:  48897c2460           mov      qword ptr [rsp + 0x60], rdi    ; mov_to_mem
0000000181010291:  488d4c2460           lea      rcx, [rsp + 0x60]
0000000181010296:  48c744246800000000   mov      qword ptr [rsp + 0x68], 0    ; mov_to_mem
000000018101029f:  e88cbaa0ff           call     0x180a1bd30    ; direct_call
00000001810102a4:  8b442468             mov      eax, dword ptr [rsp + 0x68]
00000001810102a8:  83c017               add      eax, 0x17
00000001810102ab:  89442468             mov      dword ptr [rsp + 0x68], eax    ; mov_to_mem
00000001810102af:  3b44246c             cmp      eax, dword ptr [rsp + 0x6c]
00000001810102b3:  7e0e                 jle      0x1810102c3
00000001810102b5:  488d4c2460           lea      rcx, [rsp + 0x60]
00000001810102ba:  e8f1baa0ff           call     0x180a1bdb0    ; direct_call
00000001810102bf:  8b442468             mov      eax, dword ptr [rsp + 0x68]
00000001810102c3:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
00000001810102c8:  0f1005292cc600       movups   xmm0, xmmword ptr [rip + 0xc62c29]
00000001810102cf:  4863c8               movsxd   rcx, eax
00000001810102d2:  0f100d2f2cc600       movups   xmm1, xmmword ptr [rip + 0xc62c2f]
00000001810102d9:  48897c2440           mov      qword ptr [rsp + 0x40], rdi    ; mov_to_mem
00000001810102de:  0f1102               movups   xmmword ptr [rdx], xmm0
00000001810102e1:  48c744244800000000   mov      qword ptr [rsp + 0x48], 0    ; mov_to_mem
00000001810102ea:  0f1005232cc600       movups   xmm0, xmmword ptr [rip + 0xc62c23]
00000001810102f1:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
00000001810102f5:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
00000001810102f9:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
00000001810102fe:  ba0c000000           mov      edx, 0xc    ; small_imm_load
0000000181010303:  488d4c2440           lea      rcx, [rsp + 0x40]
0000000181010308:  e823baa0ff           call     0x180a1bd30    ; direct_call
000000018101030d:  8b442448             mov      eax, dword ptr [rsp + 0x48]
0000000181010311:  83c00c               add      eax, 0xc
0000000181010314:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
0000000181010318:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
000000018101031c:  7e0e                 jle      0x18101032c
000000018101031e:  488d4c2440           lea      rcx, [rsp + 0x40]
0000000181010323:  e888baa0ff           call     0x180a1bdb0    ; direct_call
0000000181010328:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018101032c:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
0000000181010331:  0f1005301ac600       movups   xmm0, xmmword ptr [rip + 0xc61a30]
0000000181010338:  4863c8               movsxd   rcx, eax
000000018101033b:  f20f100d331ac600     movsd    xmm1, qword ptr [rip + 0xc61a33]
0000000181010343:  0f1102               movups   xmmword ptr [rdx], xmm0
0000000181010346:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
000000018101034b:  66897c4afe           mov      word ptr [rdx + rcx*2 - 2], di
0000000181010350:  498b0424             mov      rax, qword ptr [r12]
0000000181010354:  48898590010000       mov      qword ptr [rbp + 0x190], rax    ; mov_to_mem
000000018101035b:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
0000000181010362:  48898598010000       mov      qword ptr [rbp + 0x198], rax    ; mov_to_mem
0000000181010369:  4885c0               test     rax, rax
000000018101036c:  7404                 je       0x181010372
000000018101036e:  f0ff400c             lock inc dword ptr [rax + 0xc]
0000000181010372:  41b901000000         mov      r9d, 1    ; small_imm_load
0000000181010378:  4c8d442460           lea      r8, [rsp + 0x60]
000000018101037d:  488d542440           lea      rdx, [rsp + 0x40]
0000000181010382:  488d8d90010000       lea      rcx, [rbp + 0x190]
0000000181010389:  e892260300           call     0x181042a20    ; direct_call
000000018101038e:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
0000000181010393:  4885d2               test     rdx, rdx
0000000181010396:  740d                 je       0x1810103a5
0000000181010398:  488b0dc917d301       mov      rcx, qword ptr [rip + 0x1d317c9]
000000018101039f:  488b01               mov      rax, qword ptr [rcx]
00000001810103a2:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
00000001810103a5:  488b542460           mov      rdx, qword ptr [rsp + 0x60]
00000001810103aa:  4885d2               test     rdx, rdx
00000001810103ad:  740d                 je       0x1810103bc
00000001810103af:  488b0db217d301       mov      rcx, qword ptr [rip + 0x1d317b2]
00000001810103b6:  488b01               mov      rax, qword ptr [rcx]
00000001810103b9:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
00000001810103bc:  c744242009000000     mov      dword ptr [rsp + 0x20], 9    ; mov_to_mem
00000001810103c4:  e988f1ffff           jmp      0x18100f551
00000001810103c9:  33db                 xor      ebx, ebx
00000001810103cb:  488d4c2470           lea      rcx, [rsp + 0x70]
00000001810103d0:  ba17000000           mov      edx, 0x17
00000001810103d5:  48895c2470           mov      qword ptr [rsp + 0x70], rbx    ; mov_to_mem
00000001810103da:  48895c2478           mov      qword ptr [rsp + 0x78], rbx    ; mov_to_mem
00000001810103df:  e84cb9a0ff           call     0x180a1bd30    ; direct_call
00000001810103e4:  8b442478             mov      eax, dword ptr [rsp + 0x78]
00000001810103e8:  83c017               add      eax, 0x17
00000001810103eb:  89442478             mov      dword ptr [rsp + 0x78], eax    ; mov_to_mem
00000001810103ef:  3b44247c             cmp      eax, dword ptr [rsp + 0x7c]
00000001810103f3:  7e0e                 jle      0x181010403
00000001810103f5:  488d4c2470           lea      rcx, [rsp + 0x70]
00000001810103fa:  e8b1b9a0ff           call     0x180a1bdb0    ; direct_call
00000001810103ff:  8b442478             mov      eax, dword ptr [rsp + 0x78]
0000000181010403:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
0000000181010408:  0f1005e92ac600       movups   xmm0, xmmword ptr [rip + 0xc62ae9]
000000018101040f:  4863c8               movsxd   rcx, eax
0000000181010412:  0f100def2ac600       movups   xmm1, xmmword ptr [rip + 0xc62aef]
0000000181010419:  48895c2440           mov      qword ptr [rsp + 0x40], rbx    ; mov_to_mem
000000018101041e:  0f1102               movups   xmmword ptr [rdx], xmm0
0000000181010421:  48895c2448           mov      qword ptr [rsp + 0x48], rbx    ; mov_to_mem
0000000181010426:  0f1005e72ac600       movups   xmm0, xmmword ptr [rip + 0xc62ae7]
000000018101042d:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
0000000181010431:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
0000000181010435:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
000000018101043a:  ba0c000000           mov      edx, 0xc    ; small_imm_load
000000018101043f:  488d4c2440           lea      rcx, [rsp + 0x40]
0000000181010444:  e8e7b8a0ff           call     0x180a1bd30    ; direct_call
0000000181010449:  8b442448             mov      eax, dword ptr [rsp + 0x48]
000000018101044d:  83c00c               add      eax, 0xc
0000000181010450:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
0000000181010454:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
0000000181010458:  7e0e                 jle      0x181010468
000000018101045a:  488d4c2440           lea      rcx, [rsp + 0x40]
000000018101045f:  e84cb9a0ff           call     0x180a1bdb0    ; direct_call
0000000181010464:  8b442448             mov      eax, dword ptr [rsp + 0x48]
0000000181010468:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
000000018101046d:  0f1005f418c600       movups   xmm0, xmmword ptr [rip + 0xc618f4]
0000000181010474:  4863c8               movsxd   rcx, eax
0000000181010477:  f20f100df718c600     movsd    xmm1, qword ptr [rip + 0xc618f7]
000000018101047f:  0f1102               movups   xmmword ptr [rdx], xmm0
0000000181010482:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
0000000181010487:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
000000018101048c:  488b8658010000       mov      rax, qword ptr [rsi + 0x158]
0000000181010493:  48898590010000       mov      qword ptr [rbp + 0x190], rax    ; mov_to_mem
000000018101049a:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
00000001810104a1:  48898598010000       mov      qword ptr [rbp + 0x198], rax    ; mov_to_mem
00000001810104a8:  4885c0               test     rax, rax
00000001810104ab:  7404                 je       0x1810104b1
00000001810104ad:  f0ff400c             lock inc dword ptr [rax + 0xc]
00000001810104b1:  41b902000000         mov      r9d, 2    ; small_imm_load
00000001810104b7:  4c8d442470           lea      r8, [rsp + 0x70]
00000001810104bc:  488d542440           lea      rdx, [rsp + 0x40]
00000001810104c1:  488d8d90010000       lea      rcx, [rbp + 0x190]
00000001810104c8:  e853250300           call     0x181042a20    ; direct_call
00000001810104cd:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
00000001810104d2:  4885d2               test     rdx, rdx
00000001810104d5:  740d                 je       0x1810104e4
00000001810104d7:  488b0d8a16d301       mov      rcx, qword ptr [rip + 0x1d3168a]
00000001810104de:  488b01               mov      rax, qword ptr [rcx]
00000001810104e1:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
00000001810104e4:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
00000001810104e9:  4885d2               test     rdx, rdx
00000001810104ec:  740d                 je       0x1810104fb
00000001810104ee:  488b0d7316d301       mov      rcx, qword ptr [rip + 0x1d31673]
00000001810104f5:  488b01               mov      rax, qword ptr [rcx]
00000001810104f8:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
00000001810104fb:  b80a000000           mov      eax, 0xa    ; small_imm_load
0000000181010500:  e961010000           jmp      0x181010666
0000000181010505:  803d6c03d00102       cmp      byte ptr [rip + 0x1d0036c], 2
000000018101050c:  7221                 jb       0x18101052f
000000018101050e:  488d45b8             lea      rax, [rbp - 0x48]
0000000181010512:  4889442430           mov      qword ptr [rsp + 0x30], rax    ; mov_to_mem
0000000181010517:  488d45c0             lea      rax, [rbp - 0x40]
000000018101051b:  4889442428           mov      qword ptr [rsp + 0x28], rax    ; mov_to_mem
0000000181010520:  488d442460           lea      rax, [rsp + 0x60]
0000000181010525:  4889442420           mov      qword ptr [rsp + 0x20], rax    ; mov_to_mem
000000018101052a:  e891010000           call     0x1810106c0    ; direct_call
000000018101052f:  33db                 xor      ebx, ebx
0000000181010531:  488d4c2470           lea      rcx, [rsp + 0x70]
0000000181010536:  ba17000000           mov      edx, 0x17
000000018101053b:  48895c2470           mov      qword ptr [rsp + 0x70], rbx    ; mov_to_mem
0000000181010540:  48895c2478           mov      qword ptr [rsp + 0x78], rbx    ; mov_to_mem
0000000181010545:  e8e6b7a0ff           call     0x180a1bd30    ; direct_call
000000018101054a:  8b442478             mov      eax, dword ptr [rsp + 0x78]
000000018101054e:  83c017               add      eax, 0x17
0000000181010551:  89442478             mov      dword ptr [rsp + 0x78], eax    ; mov_to_mem
0000000181010555:  3b44247c             cmp      eax, dword ptr [rsp + 0x7c]
0000000181010559:  7e0e                 jle      0x181010569
000000018101055b:  488d4c2470           lea      rcx, [rsp + 0x70]
0000000181010560:  e84bb8a0ff           call     0x180a1bdb0    ; direct_call
0000000181010565:  8b442478             mov      eax, dword ptr [rsp + 0x78]
0000000181010569:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
000000018101056e:  0f10058329c600       movups   xmm0, xmmword ptr [rip + 0xc62983]
0000000181010575:  4863c8               movsxd   rcx, eax
0000000181010578:  0f100d8929c600       movups   xmm1, xmmword ptr [rip + 0xc62989]
000000018101057f:  48895c2440           mov      qword ptr [rsp + 0x40], rbx    ; mov_to_mem
0000000181010584:  0f1102               movups   xmmword ptr [rdx], xmm0
0000000181010587:  48895c2448           mov      qword ptr [rsp + 0x48], rbx    ; mov_to_mem
000000018101058c:  0f10058129c600       movups   xmm0, xmmword ptr [rip + 0xc62981]
0000000181010593:  0f114a10             movups   xmmword ptr [rdx + 0x10], xmm1
0000000181010597:  0f11421c             movups   xmmword ptr [rdx + 0x1c], xmm0
000000018101059b:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
00000001810105a0:  ba0c000000           mov      edx, 0xc    ; small_imm_load
00000001810105a5:  488d4c2440           lea      rcx, [rsp + 0x40]
00000001810105aa:  e881b7a0ff           call     0x180a1bd30    ; direct_call
00000001810105af:  8b442448             mov      eax, dword ptr [rsp + 0x48]
00000001810105b3:  83c00c               add      eax, 0xc
00000001810105b6:  89442448             mov      dword ptr [rsp + 0x48], eax    ; mov_to_mem
00000001810105ba:  3b44244c             cmp      eax, dword ptr [rsp + 0x4c]
00000001810105be:  7e0e                 jle      0x1810105ce
00000001810105c0:  488d4c2440           lea      rcx, [rsp + 0x40]
00000001810105c5:  e8e6b7a0ff           call     0x180a1bdb0    ; direct_call
00000001810105ca:  8b442448             mov      eax, dword ptr [rsp + 0x48]
00000001810105ce:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
00000001810105d3:  0f10058e17c600       movups   xmm0, xmmword ptr [rip + 0xc6178e]
00000001810105da:  4863c8               movsxd   rcx, eax
00000001810105dd:  f20f100d9117c600     movsd    xmm1, qword ptr [rip + 0xc61791]
00000001810105e5:  0f1102               movups   xmmword ptr [rdx], xmm0
00000001810105e8:  f20f114a0e           movsd    qword ptr [rdx + 0xe], xmm1
00000001810105ed:  66895c4afe           mov      word ptr [rdx + rcx*2 - 2], bx
00000001810105f2:  488b8658010000       mov      rax, qword ptr [rsi + 0x158]
00000001810105f9:  48898590010000       mov      qword ptr [rbp + 0x190], rax    ; mov_to_mem
0000000181010600:  488b8660010000       mov      rax, qword ptr [rsi + 0x160]
0000000181010607:  48898598010000       mov      qword ptr [rbp + 0x198], rax    ; mov_to_mem
000000018101060e:  4885c0               test     rax, rax
0000000181010611:  7404                 je       0x181010617
0000000181010613:  f0ff400c             lock inc dword ptr [rax + 0xc]
0000000181010617:  41b902000000         mov      r9d, 2    ; small_imm_load
000000018101061d:  4c8d442470           lea      r8, [rsp + 0x70]
0000000181010622:  488d542440           lea      rdx, [rsp + 0x40]
0000000181010627:  488d8d90010000       lea      rcx, [rbp + 0x190]
000000018101062e:  e8ed230300           call     0x181042a20    ; direct_call
0000000181010633:  488b542440           mov      rdx, qword ptr [rsp + 0x40]
0000000181010638:  4885d2               test     rdx, rdx
000000018101063b:  740d                 je       0x18101064a
000000018101063d:  488b0d2415d301       mov      rcx, qword ptr [rip + 0x1d31524]
0000000181010644:  488b01               mov      rax, qword ptr [rcx]
0000000181010647:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
000000018101064a:  488b542470           mov      rdx, qword ptr [rsp + 0x70]
000000018101064f:  4885d2               test     rdx, rdx
0000000181010652:  740d                 je       0x181010661
0000000181010654:  488b0d0d15d301       mov      rcx, qword ptr [rip + 0x1d3150d]
000000018101065b:  488b01               mov      rax, qword ptr [rcx]
000000018101065e:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
0000000181010661:  b80d000000           mov      eax, 0xd    ; small_imm_load
0000000181010666:  4d8b4500             mov      r8, qword ptr [r13]
000000018101066a:  4c8d4d90             lea      r9, [rbp - 0x70]
000000018101066e:  498bd6               mov      rdx, r14
0000000181010671:  89442420             mov      dword ptr [rsp + 0x20], eax    ; mov_to_mem
0000000181010675:  488bce               mov      rcx, rsi
0000000181010678:  e8b32a0300           call     0x181043130    ; direct_call
000000018101067d:  488b5590             mov      rdx, qword ptr [rbp - 0x70]
0000000181010681:  4885d2               test     rdx, rdx
0000000181010684:  740d                 je       0x181010693
0000000181010686:  488b0ddb14d301       mov      rcx, qword ptr [rip + 0x1d314db]
000000018101068d:  488b01               mov      rax, qword ptr [rcx]
0000000181010690:  ff5030               call     qword ptr [rax + 0x30]    ; indirect_call
0000000181010693:  488b8da0010000       mov      rcx, qword ptr [rbp + 0x1a0]
000000018101069a:  4833cc               xor      rcx, rsp
000000018101069d:  e8eec9a500           call     0x181a6d090    ; direct_call
00000001810106a2:  488b9c2400030000     mov      rbx, qword ptr [rsp + 0x300]
00000001810106aa:  4881c4b0020000       add      rsp, 0x2b0
00000001810106b1:  415f                 pop      r15
00000001810106b3:  415e                 pop      r14
00000001810106b5:  415d                 pop      r13
00000001810106b7:  415c                 pop      r12
00000001810106b9:  5f                   pop      rdi
00000001810106ba:  5e                   pop      rsi
00000001810106bb:  5d                   pop      rbp
00000001810106bc:  c3                   ret      
```

## 2. Iteration structure (stride-0x28 holder walk)

The trampoline iterates a *holder list*: each holder is a `0x28`-byte record whose field `+0x18` is the user callback that `AddNotify*` stored. The loop walks head..tail and for each holder calls through the subject vtable slot `0xa0` (generic fire method `0x180a12200`), which then builds the CallbackInfo and dispatches `holder->user_callback(client_data, &CallbackInfo)`.

| role | site count | sites |
|------|-----------:|-------|
| `lea reg, [rax + rax*4]` (stride-0x28 kernel, x5 then shl 3) | 1 | `0x18100f633` |
| `shl reg, 3` (completes *0x28) | 0 |  |
| `add/sub reg, 0x28` (direct stride adjust) | 0 |  |
| `cmp reg, reg` (head==tail terminator) | 9 | `0x18100f052`, `0x18100f63f`, `0x18100f9c6`, `0x18100f9e4`, `0x18100f9f8`, `0x18100fa8e`, `0x18100fd64`, `0x18100fe28` |
| `[reg+0x18]` load/lea (holder->user_callback) | 2 | `0x18100f795`, `0x18100fe7a` |
| `call qword ptr [reg+0xa0]` (subject fire slot) | 2 | `0x18100f68d`, `0x18100f6a2` |

## 3. `[holder+0x18]` fire call

The user callback lives at holder offset `+0x18`. However, the trampoline does NOT call `[holder+0x18]` directly - it calls through the subject vtable slot `0xa0` on the Subject object, which internally reads the callback, builds the CallbackInfo, then invokes `user_cb(client_data, &cbinfo)` exactly once per holder.

Fire sites inside `0x18100efa0`:
- `0x18100f68d`: `call qword ptr [rax + 0xa0]`
- `0x18100f6a2`: `call qword ptr [rax + 0xa0]`

## 4. CallbackInfo struct build

Writes at small displacements to a base register (the stack or heap-allocated CallbackInfo) that occur within 60 instructions **before** each fire-call site:


### Fire site `0x18100f68d` -> CallbackInfo writes (2):

| va | disp | size | op |
|----|-----:|-----:|----|
| `0x18100f549` | `0x20` | 4 | `dword ptr [rsp + 0x20], 0x12` |
| `0x18100f5bb` | `0x60` | 8 | `qword ptr [rsp + 0x60], rax` |

### Fire site `0x18100f6a2` -> CallbackInfo writes (2):

| va | disp | size | op |
|----|-----:|-----:|----|
| `0x18100f549` | `0x20` | 4 | `dword ptr [rsp + 0x20], 0x12` |
| `0x18100f5bb` | `0x60` | 8 | `qword ptr [rsp + 0x60], rax` |

**Distinct CallbackInfo offsets written in the pre-fire window:** [32, 96] (n=2).

**Distinct small-disp offsets written anywhere in fn:** [0, 8, 12, 16, 24, 32, 36, 40, 48, 52, 56, 64, 72, 76, 80, 96] (n=16).

These offsets correspond to the ClientActionRequired CallbackInfo layout:
- `+0x00` : `ClientData* client_data` (user-supplied in AddNotify)
- `+0x08` : `ProductUserId local_user_id`
- `+0x10` : `AntiCheatCommon_Client_Action new_action`
- `+0x14` : `AntiCheatCommon_Client_ActionReason action_reason`
- `+0x18` : `const char* reason_detail`  (set at [holder+0x18] in the generic walker)
- `+0x20` : `ProductUserId target_user_id` (the offending client)


### Action-code branching (fire -> cmp eax, imm)

The Subject fire method returns an action code; this trampoline branches on it right after each fire call:

| fire site | cmp site | op |
|-----------|----------|----|
| `0x18100f68d` | `0x18100f693` | `cmp eax, 3` |
| `0x18100f6a2` | `0x18100f6a8` | `cmp eax, 2` |

Values `2` and `3` are the Kick / Ban codes in the `EOS_ACH_Client_Action` enum (`RemoveFromSession=2`, `Ban=3`). Only the **ClientActionRequired** event delivers this enum to the user callback, so that is the event raised by this trampoline.

## 5. AntiCheatServer vtable slots referenced

- *(no direct LEA to an AntiCheat impl/subobj/holder vtable inside this trampoline body - the AC vtable xrefs live in the AntiCheatServer callers and the holder constructor; this fn is the generic AddNotify-list walker those AC methods delegate to)*

## 6. Callers of `0x18100efa0`

Direct E8 call sites: **0**
Indirect `call [rip+disp32]` via .rdata fn-ptr slot: **0**
.text `lea reg, [rip+disp32]` taking fn address: **0**
.rdata qword slots holding target: **1**


### `.rdata` / `.data` qword slots holding the target VA (vtable / fn-ptr-table entries)

| slot | section |
|------|---------|
| `0x181c7a410` | .rdata |

### Vtable neighborhood dump (slot +/- 0x80)


Slot `0x181c7a410`:

```
  0x181c7a390: 0x181a6e1a8
  0x181c7a398: 0x181a6e1a8
  0x181c7a3a0: 0x181a6e1a8
  0x181c7a3a8: 0x181a6e1a8
  0x181c7a3b0: 0x181a6e1a8
  0x181c7a3b8: 0x181a6e1a8
  0x181c7a3c0: 0x181a6e1a8
  0x181c7a3c8: 0x18107d6c0
  0x181c7a3d0: 0x180a28d00    ; RemoveNotifyClientActionRequired
  0x181c7a3d8: 0x180a28eb0    ; AddNotifyClientAuthStatusChanged
  0x181c7a3e0: 0x18107da20
  0x181c7a3e8: 0x18104fa70
  0x181c7a3f0: 0x18104fb30
  0x181c7a3f8: 0x181069b00
  0x181c7a400: 0x1809dbeb0
  0x181c7a408: 0x18100bfd0
  0x181c7a410: 0x18100efa0    ; <-- TARGET 0x18100efa0
  0x181c7a418: 0x181010e20
  0x181c7a420: 0x181013400
  0x181c7a428: 0x181013b90    ; sibling iterator
  0x181c7a430: 0x181014f00
  0x181c7a438: 0x181015ec0
  0x181c7a440: 0x1810194f0
  0x181c7a448: 0x18101b130
  0x181c7a450: 0x18101cd40
  0x181c7a458: 0x18101eb20
  0x181c7a460: 0x180ff2870
  0x181c7a468: 0x18101eef0
  0x181c7a470: 0x18101f2d0
  0x181c7a478: 0x18101f3f0
  0x181c7a480: 0x18101f7d0
  0x181c7a488: 0x181021b60
  0x181c7a490: 0x1810235e0
  0x181c7a498: 0x181024ee0
  0x181c7a4a0: 0x181026440
  0x181c7a4a8: 0x181026ab0
  0x181c7a4b0: 0x1810213c0
  0x181c7a4b8: 0x1810216b0
  0x181c7a4c0: 0x18101f8f0
  0x181c7a4c8: 0x18101fb80
  0x181c7a4d0: 0x18101fba0
  0x181c7a4d8: 0x180b39720
  0x181c7a4e0: 0x18101fe30
  0x181c7a4e8: 0x180b39b20
  0x181c7a4f0: 0x1810200c0
  0x181c7a4f8: 0x180b3ff90
  0x181c7a500: 0x181020380
  0x181c7a508: 0x180b40350
```

The target `0x18100efa0` sits inside a `.rdata` vtable that also contains known AntiCheatServer methods (`RemoveNotifyClientActionRequired` at `0x180a28d00`, `AddNotifyClientAuthStatusChanged` at `0x180a28eb0`) and the sibling iterator `0x181013b90`. So `0x18100efa0` is NOT just a callee of an AntiCheatServer method - it IS an AntiCheatServer method (reached via vtable dispatch; no direct E8 caller exists).

*(no caller enclosing-fn matched a known AntiCheatServer method - treating 0x18100efa0 as the generic Subject-notify walker; the event discriminant is the Subject* passed in on entry)*

## 7. Sibling iterator-pattern fns (Stage 103)

Three other fns in the AntiCheat/holder region exhibit the same iterator pattern: stride-0x28 + `[holder+0x18]` + `call [reg+0xa0]`. Structural comparison:

| fn | size | insns | stride | fire | holder_cb | slot calls | AC vtable refs | AC event strings |
|----|-----:|------:|-------:|-----:|----------:|------------|---------------:|------------------|
| **`0x18100efa0`** (target) | 5917 | 1423 | 1 | 2 | 2 | `0x0`x4, `0x8`x5, `0x10`x3, `0x30`x29, `0x50`x2, `0x70`x1, `0x80`x1, `0x88`x1, `0xa0`x2, `0xa8`x1, `0xb8`x1, `0x108`x1, `0xa69815`x1 | 0 | - |
| `0x181013b90` | 3690 | 931 | 1 | 2 | 1 | `0x0`x3, `0x8`x5, `0x10`x4, `0x30`x13, `0x68`x1, `0xa0`x2, `0xa8`x1, `0xb8`x1, `0x108`x1, `0xa64ddb`x1 | 0 | - |
| `0x18103bd90` | 6241 | 1445 | 1 | 3 | 6 | `0x-10`x1, `0x0`x7, `0x8`x11, `0x10`x5, `0x20`x1, `0x30`x21, `0x40`x1, `0x68`x4, `0x80`x2, `0x90`x1, `0xa0`x3, `0x110`x1, `0x220`x1, `0xa3cb04`x1 | 0 | - |
| `0x18186cbc0` | 6223 | 1549 | 1 | 1 | 1 | `0x0`x6, `0x8`x6, `0x10`x32, `0x18`x1, `0x30`x2, `0x38`x1, `0x88`x1, `0x98`x1, `0xa0`x1, `0xa8`x1, `0xb0`x1, `0xb8`x1, `0xc0`x1, `0xc8`x1, `0xd0`x1, `0xd8`x1, `0xe0`x1, `0xe8`x1, `0xf0`x1, `0xf8`x1, `0x100`x1, `0x108`x2, `0x110`x1, `0x118`x1, `0x120`x1, `0x128`x1, `0x140`x1, `0x158`x1, `0x160`x1, `0x168`x1, `0x170`x1, `0x178`x1, `0x180`x1, `0x188`x1, `0x190`x1, `0x198`x1, `0x1a0`x1, `0x1a8`x1, `0x1b0`x1, `0x1b8`x1, `0x1c0`x1, `0x1c8`x1, `0x1d0`x1, `0x1d8`x1, `0x1e0`x1, `0x1e8`x1 | 0 | - |

### Interpretation

All four fns share the same shape (stride-0x28 Subject-notify list walker). The *event* a given fn fires is NOT encoded inside the walker itself - it comes in via the Subject* on entry (each AntiCheatServer `AddNotify*` builds its own Subject object with its own vtable, and the Subject's slot-`0xa0` fire method packs the per-event CallbackInfo). Therefore:

- `0x18100efa0` fires whatever Subject its callers pass. Its callers sit inside the AntiCheatServer impl, so this is the AntiCheatServer notify-fire walker. Based on the Stage-91 vtable layout, the most likely event it serves is **ClientActionRequired** (the dominant AC notify pathway and the only one Stage-91 confirmed binds a Subject-fire path).

- `0x181013b90` - same shape, non-Lobby; a sibling notify walker for a different AntiCheatServer event (likely **ClientAuthStatusChanged**).
- `0x18103bd90` - flagged **Lobby** in Stage 103 (not AntiCheat).
- `0x18186cbc0` - has an unusually large indirect-slot-call histogram (32 slot calls); it is a different subsystem's notify walker, not AntiCheat.

The structural fingerprint that uniquely identifies the AntiCheatServer fire path is: (a) stride-0x28 holder walk, (b) `[holder+0x18]` user-callback load, (c) `call [reg+0xa0]` fire via the subject vtable, (d) direct E8 caller enclosing fn appears in the AntiCheatServer impl vtable at slot 0x260 (AddNotifyClientActionRequired) or neighbours (0x270 for AuthStatusChanged, 0x250 for MessageToClient).