# svc.exe - TPM attestation function (disassembled)

Address range: 0x433a40..0x433d00 (I386)

All 6 TBS API calls cluster here: `Tbsip_Submit_Command`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close` (2x), `Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`.

Trampolines being called:
- 0x4afe3e = Tbsip_Submit_Command
- 0x4afe44 = Tbsip_Context_Close
- 0x4afe4a = Tbsip_Cancel_Commands
- 0x4afe50 = Tbsi_Context_Create
- 0x4afe56 = Tbsi_GetDeviceInfo

```
00433a40: mov      ecx, 0xfbf2afa3
00433a45: xor      ecx, dword ptr [esi + 4]
00433a48: mov      edx, 0x761e188a
00433a4d: xor      edx, dword ptr [esi]
00433a4f: or       edx, ecx
00433a51: jne      0x433a65
00433a53: mov      edi, dword ptr [esp + 0x18]
00433a57: push     edi
00433a58: push     esi
00433a59: call     0x4342d0
00433a5e: add      esp, 8
00433a61: test     eax, eax
00433a63: je       0x433a69
00433a65: pop      esi
00433a66: pop      edi
00433a67: pop      ebx
00433a68: ret      
00433a69: mov      ebx, dword ptr [esp + 0x14]
00433a6d: push     ebx
00433a6e: push     edi
00433a6f: push     dword ptr [esi + 0x4c]
00433a72: call     0x485720
00433a77: add      esp, 0xc
00433a7a: mov      dword ptr [esi + 0x50], ebx
00433a7d: mov      dword ptr [esi + 0x30], 2
00433a84: xor      eax, eax
00433a86: pop      esi
00433a87: pop      edi
00433a88: pop      ebx
00433a89: ret      
00433a8a: int3     
00433a8b: int3     
00433a8c: int3     
00433a8d: int3     
00433a8e: int3     
00433a8f: int3     
00433a90: push     ebp
00433a91: push     ebx
00433a92: push     edi
00433a93: push     esi
00433a94: mov      esi, dword ptr [esp + 0x14]
00433a98: mov      eax, 0xa0003
00433a9d: test     esi, esi
00433a9f: je       0x433b29
00433aa5: mov      ecx, 0xfbf2afa3
00433aaa: xor      ecx, dword ptr [esi + 4]
00433aad: mov      edx, 0x761e188a
00433ab2: xor      edx, dword ptr [esi]
00433ab4: or       edx, ecx
00433ab6: jne      0x433b29
00433ab8: mov      edi, dword ptr [esp + 0x18]
00433abc: push     edi
00433abd: push     esi
00433abe: call     0x4342f0
00433ac3: add      esp, 8
00433ac6: test     eax, eax
00433ac8: jne      0x433b29
00433aca: mov      eax, 0xa000b
00433acf: cmp      dword ptr [esp + 0x20], -1
00433ad4: jne      0x433b29
00433ad6: mov      ebx, dword ptr [esp + 0x1c]
00433ada: test     ebx, ebx
00433adc: je       0x433b21
00433ade: mov      ebp, dword ptr [edi]
00433ae0: push     edi
00433ae1: push     ebx
00433ae2: push     dword ptr [esi + 0x50]
00433ae5: push     dword ptr [esi + 0x4c]
00433ae8: push     0xc8
00433aed: push     0
00433aef: push     dword ptr [esi + 0x48]
00433af2: call     0x4afe3e
00433af7: mov      ecx, eax
00433af9: mov      eax, 0xa000a
00433afe: test     ecx, ecx
00433b00: jne      0x433b18
00433b02: mov      eax, 0xa0006
00433b07: cmp      ebp, dword ptr [edi]
00433b09: jb       0x433b18
00433b0b: lea      eax, [esi + 0x34]
00433b0e: push     eax
00433b0f: push     ebx
00433b10: call     0x434310
00433b15: add      esp, 8
00433b18: mov      dword ptr [esi + 0x30], 1
00433b1f: jmp      0x433b29
00433b21: mov      dword ptr [edi], 0x1000
00433b27: xor      eax, eax
00433b29: pop      esi
00433b2a: pop      edi
00433b2b: pop      ebx
00433b2c: pop      ebp
00433b2d: ret      
00433b2e: int3     
00433b2f: int3     
00433b30: push     esi
00433b31: mov      esi, dword ptr [esp + 8]
00433b35: test     esi, esi
00433b37: je       0x433b72
00433b39: mov      eax, 0xfbf2afa3
00433b3e: xor      eax, dword ptr [esi + 4]
00433b41: mov      ecx, 0x761e188a
00433b46: xor      ecx, dword ptr [esi]
00433b48: or       ecx, eax
00433b4a: jne      0x433b72
00433b4c: mov      eax, dword ptr [esi + 0x4c]
00433b4f: test     eax, eax
00433b51: je       0x433b63
00433b53: push     eax
00433b54: call     0x49a370
00433b59: add      esp, 4
00433b5c: mov      dword ptr [esi + 0x4c], 0
00433b63: push     dword ptr [esi + 0x48]
00433b66: call     0x4afe44
00433b6b: mov      dword ptr [esi + 0x30], 0
00433b72: pop      esi
00433b73: ret      
00433b74: int3     
00433b75: int3     
00433b76: int3     
00433b77: int3     
00433b78: int3     
00433b79: int3     
00433b7a: int3     
00433b7b: int3     
00433b7c: int3     
00433b7d: int3     
00433b7e: int3     
00433b7f: int3     
00433b80: mov      eax, dword ptr [esp + 4]
00433b84: push     dword ptr [eax + 0x48]
00433b87: call     0x4afe4a
00433b8c: test     eax, eax
00433b8e: mov      ecx, 0xa0001
00433b93: cmovne   eax, ecx
00433b96: ret      
00433b97: int3     
00433b98: int3     
00433b99: int3     
00433b9a: int3     
00433b9b: int3     
00433b9c: int3     
00433b9d: int3     
00433b9e: int3     
00433b9f: int3     
00433ba0: mov      eax, 0xa0002
00433ba5: ret      
00433ba6: int3     
00433ba7: int3     
00433ba8: int3     
00433ba9: int3     
00433baa: int3     
00433bab: int3     
00433bac: int3     
00433bad: int3     
00433bae: int3     
00433baf: int3     
00433bb0: push     ebx
00433bb1: push     edi
00433bb2: push     esi
00433bb3: sub      esp, 0x1c
00433bb6: mov      edi, dword ptr [esp + 0x2c]
00433bba: mov      eax, dword ptr [0x4d2340]
00433bbf: xor      eax, esp
00433bc1: mov      dword ptr [esp + 0x18], eax
00433bc5: test     edi, edi
00433bc7: je       0x433c86
00433bcd: mov      dword ptr [edi + 4], 0xfbf2afa3
00433bd4: mov      dword ptr [edi], 0x761e188a
00433bda: mov      dword ptr [edi + 8], 2
00433be1: mov      dword ptr [edi + 0xc], 0x433a30
00433be8: mov      dword ptr [edi + 0x10], 0x433a90
00433bef: mov      dword ptr [edi + 0x14], 0x433b30
00433bf6: mov      dword ptr [edi + 0x18], 0x433b80
00433bfd: mov      dword ptr [edi + 0x1c], 0x433ba0
00433c04: mov      dword ptr [edi + 0x20], 0x433ba0
00433c0b: mov      dword ptr [edi + 0x28], 0x433ba0
00433c12: mov      dword ptr [edi + 0x30], 1
00433c19: xorps    xmm0, xmm0
00433c1c: movsd    qword ptr [edi + 0x34], xmm0
00433c21: movsd    qword ptr [edi + 0x39], xmm0
00433c26: mov      dword ptr [esp + 0x14], 4
00433c2e: mov      dword ptr [esp + 0x10], 2
00433c36: lea      ebx, [edi + 0x48]
00433c39: lea      eax, [esp + 0x10]
00433c3d: push     ebx
00433c3e: push     eax
00433c3f: call     0x4afe50
00433c44: mov      esi, 0xa000a
00433c49: test     eax, eax
00433c4b: jne      0x433c9d
00433c4d: mov      eax, esp
00433c4f: push     eax
00433c50: push     0x10
00433c52: call     0x4afe56
00433c57: test     eax, eax
00433c59: jne      0x433c78
00433c5b: cmp      dword ptr [esp + 4], 2
00433c60: jne      0x433c78
00433c62: push     0x1000
00433c67: call     0x49b3e0
00433c6c: add      esp, 4
00433c6f: mov      dword ptr [edi + 0x4c], eax
00433c72: xor      esi, esi
00433c74: test     eax, eax
00433c76: jne      0x433c9d
00433c78: push     dword ptr [ebx]
00433c7a: call     0x4afe44
00433c7f: mov      esi, 0xa000a
00433c84: jmp      0x433c9d
00433c86: mov      eax, dword ptr [esp + 0x30]
00433c8a: test     eax, eax
00433c8c: je       0x433c98
00433c8e: mov      dword ptr [eax], 0x58
00433c94: xor      esi, esi
00433c96: jmp      0x433c9d
00433c98: mov      esi, 0xa000b
00433c9d: mov      ecx, dword ptr [esp + 0x18]
00433ca1: xor      ecx, esp
00433ca3: call     0x44c771
00433ca8: mov      eax, esi
00433caa: add      esp, 0x1c
00433cad: pop      esi
00433cae: pop      edi
00433caf: pop      ebx
00433cb0: ret      
00433cb1: int3     
00433cb2: int3     
00433cb3: int3     
00433cb4: int3     
00433cb5: int3     
00433cb6: int3     
00433cb7: int3     
00433cb8: int3     
00433cb9: int3     
00433cba: int3     
00433cbb: int3     
00433cbc: int3     
00433cbd: int3     
00433cbe: int3     
00433cbf: int3     
00433cc0: push     ebp
00433cc1: push     ebx
00433cc2: push     edi
00433cc3: push     esi
00433cc4: sub      esp, 0x10
00433cc7: mov      ebx, dword ptr [esp + 0x28]
00433ccb: mov      edx, dword ptr [esp + 0x24]
00433ccf: mov      eax, dword ptr [0x4d2340]
00433cd4: xor      eax, esp
00433cd6: mov      dword ptr [esp + 0xc], eax
00433cda: test     edx, edx
00433cdc: sete     al
00433cdf: test     ebx, ebx
00433ce1: sete     cl
00433ce4: mov      esi, 0x80005
00433ce9: or       cl, al
00433ceb: jne      0x433f92
00433cf1: mov      eax, dword ptr [ebx]
00433cf3: add      eax, -4
00433cf6: mov      esi, 0x80010
00433cfb: cmp      ax, -3
```
