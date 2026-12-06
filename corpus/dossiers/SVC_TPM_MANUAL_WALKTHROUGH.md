# svc.exe TPM function — MANUAL walkthrough (byte-verified)

Function range: 0x433a8e..0x433d00 (I386 code)

## TBS API trampolines (verified via IAT lookup)

- `0x4afe3e` → `Tbsip_Submit_Command`
- `0x4afe44` → `Tbsip_Context_Close`
- `0x4afe4a` → `Tbsip_Cancel_Commands`
- `0x4afe50` → `Tbsi_Context_Create`
- `0x4afe56` → `Tbsi_GetDeviceInfo`

## Argument-tracking walkthrough


### Call @ `0x433af2` → **Tbsip_Submit_Command**

Arguments pushed (last 7 push instructions):

- `0x433ae0: push edi`
- `0x433ae1: push ebx`
- `0x433ae2: push dword ptr [esi + 0x50]`
- `0x433ae5: push dword ptr [esi + 0x4c]`
- `0x433ae8: push 0xc8`
- `0x433aed: push 0`
- `0x433aef: push dword ptr [esi + 0x48]`


### Call @ `0x433b66` → **Tbsip_Context_Close**

Arguments pushed (last 1 push instructions):

- `0x433b63: push dword ptr [esi + 0x48]`


### Call @ `0x433b87` → **Tbsip_Cancel_Commands**

Arguments pushed (last 1 push instructions):

- `0x433b84: push dword ptr [eax + 0x48]`


### Call @ `0x433c3f` → **Tbsi_Context_Create**

Arguments pushed (last 5 push instructions):

- `0x433bb0: push ebx`
- `0x433bb1: push edi`
- `0x433bb2: push esi`
- `0x433c3d: push ebx`
- `0x433c3e: push eax`


### Call @ `0x433c52` → **Tbsi_GetDeviceInfo**

Arguments pushed (last 2 push instructions):

- `0x433c4f: push eax`
- `0x433c50: push 0x10`


### Call @ `0x433c7a` → **Tbsip_Context_Close**

Arguments pushed (last 1 push instructions):

- `0x433c78: push dword ptr [ebx]`


## Complete line-by-line disasm

```asm
433a8e: int3       
433a8f: int3       
433a90: push       ebp
433a91: push       ebx
433a92: push       edi
433a93: push       esi
433a94: mov        esi, dword ptr [esp + 0x14]
433a98: mov        eax, 0xa0003
433a9d: test       esi, esi
433a9f: je         0x433b29
433aa5: mov        ecx, 0xfbf2afa3
433aaa: xor        ecx, dword ptr [esi + 4]
433aad: mov        edx, 0x761e188a
433ab2: xor        edx, dword ptr [esi]
433ab4: or         edx, ecx
433ab6: jne        0x433b29
433ab8: mov        edi, dword ptr [esp + 0x18]
433abc: push       edi
433abd: push       esi
433abe: call       0x4342f0
433ac3: add        esp, 8
433ac6: test       eax, eax
433ac8: jne        0x433b29
433aca: mov        eax, 0xa000b
433acf: cmp        dword ptr [esp + 0x20], -1
433ad4: jne        0x433b29
433ad6: mov        ebx, dword ptr [esp + 0x1c]
433ada: test       ebx, ebx
433adc: je         0x433b21
433ade: mov        ebp, dword ptr [edi]
433ae0: push       edi
433ae1: push       ebx
433ae2: push       dword ptr [esi + 0x50]
433ae5: push       dword ptr [esi + 0x4c]
433ae8: push       0xc8
433aed: push       0
433aef: push       dword ptr [esi + 0x48]
433af2: call       0x4afe3e  ; Tbsip_Submit_Command
433af7: mov        ecx, eax
433af9: mov        eax, 0xa000a
433afe: test       ecx, ecx
433b00: jne        0x433b18
433b02: mov        eax, 0xa0006
433b07: cmp        ebp, dword ptr [edi]
433b09: jb         0x433b18
433b0b: lea        eax, [esi + 0x34]
433b0e: push       eax
433b0f: push       ebx
433b10: call       0x434310
433b15: add        esp, 8
433b18: mov        dword ptr [esi + 0x30], 1
433b1f: jmp        0x433b29
433b21: mov        dword ptr [edi], 0x1000
433b27: xor        eax, eax
433b29: pop        esi
433b2a: pop        edi
433b2b: pop        ebx
433b2c: pop        ebp
433b2d: ret        
433b2e: int3       
433b2f: int3       
433b30: push       esi
433b31: mov        esi, dword ptr [esp + 8]
433b35: test       esi, esi
433b37: je         0x433b72
433b39: mov        eax, 0xfbf2afa3
433b3e: xor        eax, dword ptr [esi + 4]
433b41: mov        ecx, 0x761e188a
433b46: xor        ecx, dword ptr [esi]
433b48: or         ecx, eax
433b4a: jne        0x433b72
433b4c: mov        eax, dword ptr [esi + 0x4c]
433b4f: test       eax, eax
433b51: je         0x433b63
433b53: push       eax
433b54: call       0x49a370
433b59: add        esp, 4
433b5c: mov        dword ptr [esi + 0x4c], 0
433b63: push       dword ptr [esi + 0x48]
433b66: call       0x4afe44  ; Tbsip_Context_Close
433b6b: mov        dword ptr [esi + 0x30], 0
433b72: pop        esi
433b73: ret        
433b74: int3       
433b75: int3       
433b76: int3       
433b77: int3       
433b78: int3       
433b79: int3       
433b7a: int3       
433b7b: int3       
433b7c: int3       
433b7d: int3       
433b7e: int3       
433b7f: int3       
433b80: mov        eax, dword ptr [esp + 4]
433b84: push       dword ptr [eax + 0x48]
433b87: call       0x4afe4a  ; Tbsip_Cancel_Commands
433b8c: test       eax, eax
433b8e: mov        ecx, 0xa0001
433b93: cmovne     eax, ecx
433b96: ret        
433b97: int3       
433b98: int3       
433b99: int3       
433b9a: int3       
433b9b: int3       
433b9c: int3       
433b9d: int3       
433b9e: int3       
433b9f: int3       
433ba0: mov        eax, 0xa0002
433ba5: ret        
433ba6: int3       
433ba7: int3       
433ba8: int3       
433ba9: int3       
433baa: int3       
433bab: int3       
433bac: int3       
433bad: int3       
433bae: int3       
433baf: int3       
433bb0: push       ebx
433bb1: push       edi
433bb2: push       esi
433bb3: sub        esp, 0x1c
433bb6: mov        edi, dword ptr [esp + 0x2c]
433bba: mov        eax, dword ptr [0x4d2340]
433bbf: xor        eax, esp
433bc1: mov        dword ptr [esp + 0x18], eax
433bc5: test       edi, edi
433bc7: je         0x433c86
433bcd: mov        dword ptr [edi + 4], 0xfbf2afa3
433bd4: mov        dword ptr [edi], 0x761e188a
433bda: mov        dword ptr [edi + 8], 2
433be1: mov        dword ptr [edi + 0xc], 0x433a30
433be8: mov        dword ptr [edi + 0x10], 0x433a90
433bef: mov        dword ptr [edi + 0x14], 0x433b30
433bf6: mov        dword ptr [edi + 0x18], 0x433b80
433bfd: mov        dword ptr [edi + 0x1c], 0x433ba0
433c04: mov        dword ptr [edi + 0x20], 0x433ba0
433c0b: mov        dword ptr [edi + 0x28], 0x433ba0
433c12: mov        dword ptr [edi + 0x30], 1
433c19: xorps      xmm0, xmm0
433c1c: movsd      qword ptr [edi + 0x34], xmm0
433c21: movsd      qword ptr [edi + 0x39], xmm0
433c26: mov        dword ptr [esp + 0x14], 4
433c2e: mov        dword ptr [esp + 0x10], 2
433c36: lea        ebx, [edi + 0x48]
433c39: lea        eax, [esp + 0x10]
433c3d: push       ebx
433c3e: push       eax
433c3f: call       0x4afe50  ; Tbsi_Context_Create
433c44: mov        esi, 0xa000a
433c49: test       eax, eax
433c4b: jne        0x433c9d
433c4d: mov        eax, esp
433c4f: push       eax
433c50: push       0x10
433c52: call       0x4afe56  ; Tbsi_GetDeviceInfo
433c57: test       eax, eax
433c59: jne        0x433c78
433c5b: cmp        dword ptr [esp + 4], 2
433c60: jne        0x433c78
433c62: push       0x1000
433c67: call       0x49b3e0
433c6c: add        esp, 4
433c6f: mov        dword ptr [edi + 0x4c], eax
433c72: xor        esi, esi
433c74: test       eax, eax
433c76: jne        0x433c9d
433c78: push       dword ptr [ebx]
433c7a: call       0x4afe44  ; Tbsip_Context_Close
433c7f: mov        esi, 0xa000a
433c84: jmp        0x433c9d
433c86: mov        eax, dword ptr [esp + 0x30]
433c8a: test       eax, eax
433c8c: je         0x433c98
433c8e: mov        dword ptr [eax], 0x58
433c94: xor        esi, esi
433c96: jmp        0x433c9d
433c98: mov        esi, 0xa000b
433c9d: mov        ecx, dword ptr [esp + 0x18]
433ca1: xor        ecx, esp
433ca3: call       0x44c771
433ca8: mov        eax, esi
433caa: add        esp, 0x1c
433cad: pop        esi
433cae: pop        edi
433caf: pop        ebx
433cb0: ret        
433cb1: int3       
433cb2: int3       
433cb3: int3       
433cb4: int3       
433cb5: int3       
433cb6: int3       
433cb7: int3       
433cb8: int3       
433cb9: int3       
433cba: int3       
433cbb: int3       
433cbc: int3       
433cbd: int3       
433cbe: int3       
433cbf: int3       
433cc0: push       ebp
433cc1: push       ebx
433cc2: push       edi
433cc3: push       esi
433cc4: sub        esp, 0x10
433cc7: mov        ebx, dword ptr [esp + 0x28]
433ccb: mov        edx, dword ptr [esp + 0x24]
433ccf: mov        eax, dword ptr [0x4d2340]
433cd4: xor        eax, esp
433cd6: mov        dword ptr [esp + 0xc], eax
433cda: test       edx, edx
433cdc: sete       al
433cdf: test       ebx, ebx
433ce1: sete       cl
433ce4: mov        esi, 0x80005
433ce9: or         cl, al
433ceb: jne        0x433f92
433cf1: mov        eax, dword ptr [ebx]
433cf3: add        eax, -4
433cf6: mov        esi, 0x80010
433cfb: cmp        ax, -3
433cff: jb         0x433f92
433d05: mov        esi, 0x80007
433d0a: cmp        byte ptr [edx + 0x30], 1
433d0e: jne        0x433f92
433d14: xor        esi, esi
433d16: test       byte ptr [edx + 0x34], 8
433d1a: je         0x433f92
```
