# svc.exe — top 50 largest functions FULL disasm

Byte-verified line-by-line with IAT call annotations.


## Function #1 @ `0x434e00` — 1975 insns, 5000 B

```asm
434e00: push       ebp
434e01: mov        ebp, esp
434e03: push       esi
434e04: mov        esi, dword ptr [0x4d2298]
434e0a: mov        ecx, esi
434e0c: push       edi
434e0d: mov        edi, dword ptr [ebp + 8]
434e10: push       dword ptr [edi]
434e12: call       dword ptr [0x4cb9d8]
434e18: call       esi
434e1a: mov        eax, dword ptr [ebp + 0xc]
434e1d: add        esp, 4
434e20: mov        dword ptr [edi], 0
434e26: test       eax, eax
434e28: je         0x434e80
434e2a: mov        esi, dword ptr [0x4d22a0]
434e30: mov        ecx, esi
434e32: push       eax
434e33: call       dword ptr [0x4cb9d8]
434e39: call       esi
434e3b: mov        edx, eax
434e3d: add        esp, 4
434e40: test       edx, edx
434e42: je         0x434e86
434e44: mov        ecx, edx
434e46: lea        esi, [ecx + 1]
434e49: nop        dword ptr [eax]
434e50: mov        al, byte ptr [ecx]
434e52: inc        ecx
434e53: test       al, al
434e55: jne        0x434e50
434e57: sub        ecx, esi
434e59: cmp        ecx, 0x7a1200
434e5f: jbe        0x434e7e
434e61: mov        esi, dword ptr [0x4d2298]
434e67: mov        ecx, esi
434e69: push       edx
434e6a: call       dword ptr [0x4cb9d8]
434e70: call       esi
434e72: add        esp, 4
434e75: mov        eax, 0x2b
434e7a: pop        edi
434e7b: pop        esi
434e7c: pop        ebp
434e7d: ret        
434e7e: mov        dword ptr [edi], edx
434e80: pop        edi
434e81: xor        eax, eax
434e83: pop        esi
434e84: pop        ebp
434e85: ret        
434e86: pop        edi
434e87: mov        eax, 0x1b
434e8c: pop        esi
434e8d: pop        ebp
434e8e: ret        
434e8f: int3       
434e90: push       ebp
434e91: mov        ebp, esp
434e93: mov        edx, dword ptr [ebp + 0xc]
434e96: sub        esp, 0xc
434e99: push       ebx
434e9a: push       esi
434e9b: xor        ebx, ebx
434e9d: push       edi
434e9e: cmp        edx, 0xd2
434ea4: jg         0x435966
434eaa: je         0x435947
434eb0: lea        eax, [edx - 3]
434eb3: cmp        eax, 0xcc
434eb8: ja         0x437083
434ebe: movzx      eax, byte ptr [eax + 0x4371ac]
434ec5: jmp        dword ptr [eax*4 + 0x437094]
434ecc: mov        eax, dword ptr [ebp + 0x10]
434ecf: mov        ecx, dword ptr [eax]
434ed1: cmp        ecx, -1
434ed4: jl         0x43705f
434eda: mov        eax, dword ptr [ebp + 8]
434edd: pop        edi
434ede: pop        esi
434edf: mov        dword ptr [eax + 0x908], ecx
434ee5: mov        eax, ebx
434ee7: pop        ebx
434ee8: mov        esp, ebp
434eea: pop        ebp
434eeb: ret        
434eec: mov        eax, dword ptr [ebp + 0x10]
434eef: mov        ecx, dword ptr [eax]
434ef1: test       ecx, ecx
434ef3: js         0x43705f
434ef9: mov        eax, dword ptr [ebp + 8]
434efc: pop        edi
434efd: pop        esi
434efe: mov        dword ptr [eax + 0xab4], ecx
434f04: mov        eax, ebx
434f06: pop        ebx
434f07: mov        esp, ebp
434f09: pop        ebp
434f0a: ret        
434f0b: mov        eax, dword ptr [ebp + 0x10]
434f0e: pop        edi
434f0f: pop        esi
434f10: cmp        dword ptr [eax], ebx
434f12: mov        eax, dword ptr [ebp + 8]
434f15: setne      cl
434f18: mov        byte ptr [eax + 0xb03], cl
434f1e: mov        eax, ebx
434f20: pop        ebx
434f21: mov        esp, ebp
434f23: pop        ebp
434f24: ret        
434f25: mov        eax, dword ptr [ebp + 0x10]
434f28: pop        edi
434f29: pop        esi
434f2a: cmp        dword ptr [eax], ebx
434f2c: mov        eax, dword ptr [ebp + 8]
434f2f: setne      cl
434f32: mov        byte ptr [eax + 0xb04], cl
434f38: mov        eax, ebx
434f3a: pop        ebx
434f3b: mov        esp, ebp
434f3d: pop        ebp
434f3e: ret        
434f3f: mov        eax, dword ptr [ebp + 0x10]
434f42: pop        edi
434f43: pop        esi
434f44: cmp        dword ptr [eax], ebx
434f46: mov        eax, dword ptr [ebp + 8]
434f49: setne      cl
434f4c: mov        byte ptr [eax + 0xb01], cl
434f52: mov        eax, ebx
434f54: pop        ebx
434f55: mov        esp, ebp
434f57: pop        ebp
434f58: ret        
434f59: mov        eax, dword ptr [ebp + 0x10]
434f5c: pop        edi
434f5d: pop        esi
434f5e: cmp        dword ptr [eax], ebx
434f60: mov        eax, dword ptr [ebp + 8]
434f63: setne      cl
434f66: mov        byte ptr [eax + 0xafc], cl
434f6c: mov        eax, ebx
434f6e: pop        ebx
434f6f: mov        esp, ebp
434f71: pop        ebp
434f72: ret        
434f73: mov        eax, dword ptr [ebp + 0x10]
434f76: mov        edx, dword ptr [ebp + 8]
434f79: pop        edi
434f7a: mov        esi, dword ptr [eax]
434f7c: test       esi, esi
434f7e: mov        ecx, dword ptr [edx + 0xb6c]
434f84: setne      al
434f87: mov        byte ptr [edx + 0xaf6], al
434f8d: mov        eax, ecx
434f8f: and        eax, 0xffffffef
434f92: or         ecx, 0x10
434f95: test       esi, esi
434f97: pop        esi
434f98: cmove      ecx, eax
434f9b: mov        eax, ebx
434f9d: mov        dword ptr [edx + 0xb6c], ecx
434fa3: pop        ebx
434fa4: mov        esp, ebp
434fa6: pop        ebp
434fa7: ret        
434fa8: mov        eax, dword ptr [ebp + 0x10]
434fab: pop        edi
434fac: pop        esi
434fad: cmp        dword ptr [eax], ebx
434faf: mov        eax, dword ptr [ebp + 8]
434fb2: setne      cl
434fb5: mov        byte ptr [eax + 0xaff], cl
434fbb: mov        eax, ebx
434fbd: pop        ebx
434fbe: mov        esp, ebp
434fc0: pop        ebp
434fc1: ret        
434fc2: mov        eax, dword ptr [ebp + 0x10]
434fc5: pop        edi
434fc6: pop        esi
434fc7: cmp        dword ptr [eax], ebx
434fc9: mov        eax, dword ptr [ebp + 8]
434fcc: setne      cl
434fcf: mov        byte ptr [eax + 0xaf7], cl
434fd5: mov        eax, ebx
434fd7: pop        ebx
434fd8: mov        esp, ebp
434fda: pop        ebp
434fdb: ret        
434fdc: mov        eax, dword ptr [ebp + 0x10]
434fdf: mov        edx, dword ptr [ebp + 8]
434fe2: mov        ecx, dword ptr [eax]
434fe4: test       ecx, ecx
434fe6: setne      al
434fe9: mov        byte ptr [edx + 0xb00], al
434fef: test       ecx, ecx
434ff1: je         0x43500d
434ff3: mov        eax, 5
434ff8: mov        byte ptr [edx + 0xaff], bl
434ffe: pop        edi
434fff: mov        dword ptr [edx + 0x840], eax
435005: mov        eax, ebx
435007: pop        esi
435008: pop        ebx
435009: mov        esp, ebp
43500b: pop        ebp
43500c: ret        
43500d: mov        eax, 1
435012: pop        edi
435013: mov        dword ptr [edx + 0x840], eax
435019: mov        eax, ebx
43501b: pop        esi
43501c: pop        ebx
43501d: mov        esp, ebp
43501f: pop        ebp
435020: ret        
435021: mov        eax, dword ptr [ebp + 0x10]
435024: pop        edi
435025: pop        esi
435026: cmp        dword ptr [eax], ebx
435028: mov        eax, dword ptr [ebp + 8]
43502b: setne      cl
43502e: mov        byte ptr [eax + 0xaf1], cl
435034: mov        eax, ebx
435036: pop        ebx
435037: mov        esp, ebp
435039: pop        ebp
43503a: ret        
43503b: mov        eax, dword ptr [ebp + 0x10]
43503e: mov        eax, dword ptr [eax]
435040: test       eax, eax
435042: js         0x43705f
435048: cmp        eax, 0x20c49b
43504d: jg         0x43705f
435053: imul       ecx, eax, 0x3e8
435059: mov        eax, dword ptr [ebp + 8]
43505c: pop        edi
43505d: pop        esi
43505e: mov        dword ptr [eax + 0x650], ecx
435064: mov        eax, ebx
435066: pop        ebx
435067: mov        esp, ebp
435069: pop        ebp
43506a: ret        
43506b: mov        eax, dword ptr [ebp + 0x10]
43506e: mov        ecx, dword ptr [eax]
435070: test       ecx, ecx
435072: js         0x43705f
435078: cmp        ecx, 3
43507b: jge        0x43705f
435081: mov        eax, dword ptr [ebp + 8]
435084: pop        edi
435085: pop        esi
435086: mov        dword ptr [eax + 0x934], ecx
43508c: mov        eax, ebx
43508e: pop        ebx
43508f: mov        esp, ebp
435091: pop        ebp
435092: ret        
435093: mov        eax, dword ptr [ebp + 0x10]
435096: pop        edi
435097: pop        esi
435098: cmp        dword ptr [eax], ebx
43509a: mov        eax, dword ptr [ebp + 8]
43509d: setne      cl
4350a0: mov        byte ptr [eax + 0xaf3], cl
4350a6: mov        eax, ebx
4350a8: pop        ebx
4350a9: mov        esp, ebp
4350ab: pop        ebp
4350ac: ret        
4350ad: mov        eax, dword ptr [ebp + 0x10]
4350b0: mov        ecx, dword ptr [eax]
4350b2: test       ecx, ecx
4350b4: js         0x43705f
4350ba: cmp        ecx, 4
4350bd: jge        0x43705f
4350c3: mov        eax, dword ptr [ebp + 8]
4350c6: pop        edi
4350c7: pop        esi
4350c8: mov        dword ptr [eax + 0x834], ecx
4350ce: mov        eax, ebx
4350d0: pop        ebx
4350d1: mov        esp, ebp
4350d3: pop        ebp
4350d4: ret        
4350d5: mov        eax, dword ptr [ebp + 0x10]
4350d8: mov        ecx, dword ptr [ebp + 8]
4350db: pop        edi
4350dc: pop        esi
4350dd: mov        eax, dword ptr [eax]
4350df: cdq        
4350e0: mov        dword ptr [ecx + 0x838], eax
4350e6: mov        eax, ebx
4350e8: mov        dword ptr [ecx + 0x83c], edx
4350ee: pop        ebx
4350ef: mov        esp, ebp
4350f1: pop        ebp
4350f2: ret        
4350f3: mov        eax, dword ptr [ebp + 0x10]
4350f6: pop        edi
4350f7: pop        esi
4350f8: cmp        dword ptr [eax], ebx
4350fa: mov        eax, dword ptr [ebp + 8]
4350fd: setne      cl
435100: mov        byte ptr [eax + 0xafe], cl
435106: mov        eax, ebx
435108: pop        ebx
435109: mov        esp, ebp
43510b: pop        ebp
43510c: ret        
43510d: mov        eax, dword ptr [ebp + 0x10]
435110: pop        edi
435111: pop        esi
435112: cmp        dword ptr [eax], ebx
435114: mov        eax, dword ptr [ebp + 8]
435117: setne      cl
43511a: mov        byte ptr [eax + 0xafa], cl
435120: mov        eax, ebx
435122: pop        ebx
435123: mov        esp, ebp
435125: pop        ebp
435126: ret        
435127: mov        eax, dword ptr [ebp + 0x10]
43512a: pop        edi
43512b: pop        esi
43512c: cmp        dword ptr [eax], ebx
43512e: mov        eax, dword ptr [ebp + 8]
435131: setne      cl
435134: mov        byte ptr [eax + 0xaf9], cl
43513a: mov        eax, ebx
43513c: pop        ebx
43513d: mov        esp, ebp
43513f: pop        ebp
435140: ret        
435141: mov        eax, dword ptr [ebp + 0x10]
435144: pop        edi
435145: pop        esi
435146: cmp        dword ptr [eax], ebx
435148: mov        eax, dword ptr [ebp + 8]
43514b: setne      cl
43514e: mov        byte ptr [eax + 0xafb], cl
435154: mov        eax, ebx
435156: pop        ebx
435157: mov        esp, ebp
435159: pop        ebp
43515a: ret        
43515b: mov        eax, dword ptr [ebp + 0x10]
43515e: mov        ecx, dword ptr [eax]
435160: cmp        ecx, -1
435163: jl         0x43705f
435169: mov        eax, dword ptr [ebp + 8]
43516c: pop        edi
43516d: pop        esi
43516e: mov        dword ptr [eax + 0x5cc], ecx
435174: mov        eax, ebx
435176: pop        ebx
435177: mov        esp, ebp
435179: pop        ebp
43517a: ret        
43517b: mov        eax, dword ptr [ebp + 0x10]
43517e: mov        ecx, dword ptr [eax]
435180: test       ecx, ecx
435182: js         0x43705f
435188: mov        eax, dword ptr [ebp + 8]
43518b: and        ecx, 7
43518e: pop        edi
43518f: pop        esi
435190: mov        dword ptr [eax + 0x5d0], ecx
435196: mov        eax, ebx
435198: pop        ebx
435199: mov        esp, ebp
43519b: pop        ebp
43519c: ret        
43519d: mov        eax, dword ptr [ebp + 0x10]
4351a0: mov        ecx, dword ptr [ebp + 8]
4351a3: cmp        dword ptr [eax], ebx
4351a5: je         0x4351c1
4351a7: mov        eax, 2
4351ac: mov        byte ptr [ecx + 0xaff], bl
4351b2: pop        edi
4351b3: mov        dword ptr [ecx + 0x840], eax
4351b9: mov        eax, ebx
4351bb: pop        esi
4351bc: pop        ebx
4351bd: mov        esp, ebp
4351bf: pop        ebp
4351c0: ret        
4351c1: mov        eax, 1
4351c6: pop        edi
4351c7: mov        dword ptr [ecx + 0x840], eax
4351cd: mov        eax, ebx
4351cf: pop        esi
4351d0: pop        ebx
4351d1: mov        esp, ebp
4351d3: pop        ebp
4351d4: ret        
4351d5: mov        eax, dword ptr [ebp + 0x10]
4351d8: mov        eax, dword ptr [eax]
4351da: cdq        
4351db: mov        edi, eax
4351dd: mov        ecx, edx
4351df: mov        dword ptr [ebp - 4], ecx
4351e2: cmp        ecx, -1
4351e5: jl         0x43705f
4351eb: jg         0x4351f6
4351ed: cmp        edi, -1
4351f0: jb         0x43705f
4351f6: mov        esi, dword ptr [ebp + 8]
4351f9: cmp        dword ptr [esi + 0x5e4], ecx
4351ff: jg         0x43522f
435201: jl         0x43520b
435203: cmp        dword ptr [esi + 0x5e0], edi
435209: jae        0x43522f
43520b: mov        eax, dword ptr [esi + 0x5d4]
435211: lea        edx, [esi + 0xa7c]
435217: cmp        eax, dword ptr [edx]
435219: jne        0x43522f
43521b: push       0
43521d: push       edx
43521e: call       0x434e00
435223: mov        ecx, dword ptr [ebp - 4]
435226: add        esp, 8
435229: mov        dword ptr [esi + 0x5d4], ebx
43522f: mov        dword ptr [esi + 0x5e0], edi
435235: mov        eax, ebx
435237: pop        edi
435238: mov        dword ptr [esi + 0x5e4], ecx
43523e: pop        esi
43523f: pop        ebx
435240: mov        esp, ebp
435242: pop        ebp
435243: ret        
435244: mov        eax, dword ptr [ebp + 0x10]
435247: pop        edi
435248: pop        esi
435249: cmp        dword ptr [eax], ebx
43524b: mov        eax, dword ptr [ebp + 8]
43524e: setne      cl
435251: mov        byte ptr [eax + 0xaed], cl
435257: mov        eax, ebx
435259: pop        ebx
43525a: mov        esp, ebp
43525c: pop        ebp
43525d: ret        
43525e: mov        eax, dword ptr [ebp + 0x10]
435261: cmp        dword ptr [eax], ebx
435263: je         0x437088
435269: mov        eax, dword ptr [ebp + 8]
43526c: pop        edi
43526d: pop        esi
43526e: mov        word ptr [eax + 0xaff], bx
435275: mov        dword ptr [eax + 0x840], 1
43527f: mov        eax, ebx
435281: pop        ebx
435282: mov        esp, ebp
435284: pop        ebp
435285: ret        
435286: mov        eax, dword ptr [ebp + 0x10]
435289: mov        ecx, dword ptr [eax]
43528b: test       ecx, ecx
43528d: js         0x43705f
435293: cmp        ecx, 3
435296: jl         0x4352a4
435298: pop        edi
435299: pop        esi
43529a: mov        eax, 1
43529f: pop        ebx
4352a0: mov        esp, ebp
4352a2: pop        ebp
4352a3: ret        
4352a4: mov        eax, dword ptr [ebp + 8]
4352a7: pop        edi
4352a8: pop        esi
4352a9: mov        dword ptr [eax + 0x844], ecx
4352af: mov        eax, ebx
4352b1: pop        ebx
4352b2: mov        esp, ebp
4352b4: pop        ebp
4352b5: ret        
4352b6: mov        eax, dword ptr [ebp + 0x10]
4352b9: mov        edx, dword ptr [eax]
4352bb: test       edx, edx
4352bd: jne        0x4352d1
4352bf: mov        eax, dword ptr [ebp + 8]
4352c2: pop        edi
4352c3: pop        esi
4352c4: mov        dword ptr [eax + 0x5bc], ebx
4352ca: mov        eax, ebx
4352cc: pop        ebx
4352cd: mov        esp, ebp
4352cf: pop        ebp
4352d0: ret        
4352d1: mov        esi, dword ptr [ebp + 8]
4352d4: mov        eax, edx
4352d6: shr        eax, 4
4352d9: and        al, 1
4352db: mov        byte ptr [esi + 0xd6e], al
... (1475 more instructions in this function)
```

## Function #2 @ `0x4a6bd0` — 1915 insns, 5000 B

```asm
4a6bd0: mov        edi, edi
4a6bd2: push       ebp
4a6bd3: mov        ebp, esp
4a6bd5: mov        ecx, dword ptr [ebp + 8]
4a6bd8: or         eax, 0xffffffff
4a6bdb: mov        edx, ecx
4a6bdd: shr        ecx, 0x16
4a6be0: shr        edx, 0xe
4a6be3: and        ecx, 0x300
4a6be9: and        edx, 0x300
4a6bef: cmp        edx, ecx
4a6bf1: cmove      eax, edx
4a6bf4: pop        ebp
4a6bf5: ret        
4a6bf6: mov        edi, edi
4a6bf8: push       ebp
4a6bf9: mov        ebp, esp
4a6bfb: sub        esp, 0x28
4a6bfe: lea        ecx, [ebp - 0x28]
4a6c01: push       esi
4a6c02: push       edi
4a6c03: push       0
4a6c05: call       0x4890e0
4a6c0a: lea        eax, [ebp - 0x28]
4a6c0d: push       eax
4a6c0e: push       dword ptr [ebp + 0x14]
4a6c11: push       dword ptr [ebp + 0x10]
4a6c14: push       dword ptr [ebp + 0xc]
4a6c17: push       dword ptr [ebp + 8]
4a6c1a: call       0x4a6cb2
4a6c1f: add        esp, 0x14
4a6c22: lea        ecx, [ebp - 0x28]
4a6c25: mov        esi, eax
4a6c27: mov        edi, edx
4a6c29: call       0x489140
4a6c2e: mov        edx, edi
4a6c30: mov        eax, esi
4a6c32: pop        edi
4a6c33: pop        esi
4a6c34: leave      
4a6c35: ret        
4a6c36: mov        edi, edi
4a6c38: push       ebp
4a6c39: mov        ebp, esp
4a6c3b: sub        esp, 0x28
4a6c3e: lea        ecx, [ebp - 0x28]
4a6c41: push       esi
4a6c42: push       edi
4a6c43: push       0
4a6c45: call       0x4890e0
4a6c4a: lea        eax, [ebp - 0x28]
4a6c4d: push       eax
4a6c4e: push       dword ptr [ebp + 0x14]
4a6c51: push       dword ptr [ebp + 0x10]
4a6c54: push       dword ptr [ebp + 0xc]
4a6c57: push       dword ptr [ebp + 8]
4a6c5a: call       0x4a6dd7
4a6c5f: add        esp, 0x14
4a6c62: lea        ecx, [ebp - 0x28]
4a6c65: mov        esi, eax
4a6c67: mov        edi, edx
4a6c69: call       0x489140
4a6c6e: mov        edx, edi
4a6c70: mov        eax, esi
4a6c72: pop        edi
4a6c73: pop        esi
4a6c74: leave      
4a6c75: ret        
4a6c76: mov        edi, edi
4a6c78: push       ebp
4a6c79: mov        ebp, esp
4a6c7b: push       dword ptr [ebp + 0x18]
4a6c7e: push       dword ptr [ebp + 0x14]
4a6c81: push       dword ptr [ebp + 0x10]
4a6c84: push       dword ptr [ebp + 0xc]
4a6c87: push       dword ptr [ebp + 8]
4a6c8a: call       0x4a6dd7
4a6c8f: add        esp, 0x14
4a6c92: pop        ebp
4a6c93: ret        
4a6c94: mov        edi, edi
4a6c96: push       ebp
4a6c97: mov        ebp, esp
4a6c99: push       dword ptr [ebp + 0x18]
4a6c9c: push       dword ptr [ebp + 0x14]
4a6c9f: push       dword ptr [ebp + 0x10]
4a6ca2: push       dword ptr [ebp + 0xc]
4a6ca5: push       dword ptr [ebp + 8]
4a6ca8: call       0x4a6cb2
4a6cad: add        esp, 0x14
4a6cb0: pop        ebp
4a6cb1: ret        
4a6cb2: push       0x18
4a6cb4: push       0x4d0fd8
4a6cb9: call       0x46a620
4a6cbe: mov        ebx, dword ptr [ebp + 8]
4a6cc1: cmp        ebx, -2
4a6cc4: jne        0x4a6ce6
4a6cc6: mov        eax, dword ptr [ebp + 0x18]
4a6cc9: mov        byte ptr [eax + 0x24], 1
4a6ccd: and        dword ptr [eax + 0x20], 0
4a6cd1: mov        byte ptr [eax + 0x1c], 1
4a6cd5: mov        dword ptr [eax + 0x18], 9
4a6cdc: or         edi, 0xffffffff
4a6cdf: mov        edx, edi
4a6ce1: jmp        0x4a6db4
4a6ce6: test       ebx, ebx
4a6ce8: js         0x4a6cf9
4a6cea: cmp        ebx, dword ptr [0x4d5860]
4a6cf0: jae        0x4a6cf9
4a6cf2: xor        eax, eax
4a6cf4: inc        eax
4a6cf5: xor        esi, esi
4a6cf7: jmp        0x4a6cfd
4a6cf9: xor        esi, esi
4a6cfb: mov        eax, esi
4a6cfd: test       eax, eax
4a6cff: jne        0x4a6d26
4a6d01: mov        eax, dword ptr [ebp + 0x18]
4a6d04: mov        byte ptr [eax + 0x24], 1
4a6d08: mov        dword ptr [eax + 0x20], esi
4a6d0b: mov        byte ptr [eax + 0x1c], 1
4a6d0f: mov        dword ptr [eax + 0x18], 9
4a6d16: push       eax
4a6d17: push       esi
4a6d18: push       esi
4a6d19: push       esi
4a6d1a: push       esi
4a6d1b: push       esi
4a6d1c: call       0x496076
4a6d21: add        esp, 0x18
4a6d24: jmp        0x4a6cdc
4a6d26: mov        ecx, ebx
4a6d28: sar        ecx, 6
4a6d2b: mov        dword ptr [ebp - 0x1c], ecx
4a6d2e: mov        eax, ebx
4a6d30: and        eax, 0x3f
4a6d33: imul       edx, eax, 0x38
4a6d36: mov        dword ptr [ebp - 0x20], edx
4a6d39: mov        eax, dword ptr [ecx*4 + 0x4d5660]
4a6d40: test       byte ptr [eax + edx + 0x28], 1
4a6d45: je         0x4a6d01
4a6d47: push       ebx
4a6d48: call       0x4a7f51
4a6d4d: pop        ecx
4a6d4e: or         edi, 0xffffffff
4a6d51: mov        dword ptr [ebp - 0x28], edi
4a6d54: mov        dword ptr [ebp - 0x24], edi
4a6d57: mov        dword ptr [ebp - 4], esi
4a6d5a: mov        eax, dword ptr [ebp - 0x1c]
4a6d5d: mov        eax, dword ptr [eax*4 + 0x4d5660]
4a6d64: mov        ecx, dword ptr [ebp - 0x20]
4a6d67: test       byte ptr [ecx + eax + 0x28], 1
4a6d6c: jne        0x4a6d87
4a6d6e: mov        eax, dword ptr [ebp + 0x18]
4a6d71: mov        byte ptr [eax + 0x1c], 1
4a6d75: mov        dword ptr [eax + 0x18], 9
4a6d7c: mov        byte ptr [eax + 0x24], 1
4a6d80: mov        dword ptr [eax + 0x20], esi
4a6d83: mov        esi, edi
4a6d85: jmp        0x4a6da6
4a6d87: push       dword ptr [ebp + 0x18]
4a6d8a: push       dword ptr [ebp + 0x14]
4a6d8d: push       dword ptr [ebp + 0x10]
4a6d90: push       dword ptr [ebp + 0xc]
4a6d93: push       ebx
4a6d94: call       0x4a6dd7
4a6d99: add        esp, 0x14
4a6d9c: mov        edi, eax
4a6d9e: mov        dword ptr [ebp - 0x28], edi
4a6da1: mov        esi, edx
4a6da3: mov        dword ptr [ebp - 0x24], esi
4a6da6: mov        dword ptr [ebp - 4], 0xfffffffe
4a6dad: call       0x4a6dcf
4a6db2: mov        edx, esi
4a6db4: mov        eax, edi
4a6db6: mov        ecx, dword ptr [ebp - 0x10]
4a6db9: mov        dword ptr fs:[0], ecx
4a6dc0: pop        ecx
4a6dc1: pop        edi
4a6dc2: pop        esi
4a6dc3: pop        ebx
4a6dc4: leave      
4a6dc5: ret        
4a6dc6: mov        ebx, dword ptr [ebp + 8]
4a6dc9: mov        edi, dword ptr [ebp - 0x28]
4a6dcc: mov        esi, dword ptr [ebp - 0x24]
4a6dcf: push       ebx
4a6dd0: call       0x4a7f74
4a6dd5: pop        ecx
4a6dd6: ret        
4a6dd7: mov        edi, edi
4a6dd9: push       ebp
4a6dda: mov        ebp, esp
4a6ddc: push       ecx
4a6ddd: push       ecx
4a6dde: push       esi
4a6ddf: mov        esi, dword ptr [ebp + 8]
4a6de2: push       edi
4a6de3: push       esi
4a6de4: call       0x4a7b63
4a6de9: or         edi, 0xffffffff
4a6dec: pop        ecx
4a6ded: cmp        eax, edi
4a6def: jne        0x4a6e05
4a6df1: mov        eax, dword ptr [ebp + 0x18]
4a6df4: mov        byte ptr [eax + 0x1c], 1
4a6df8: mov        dword ptr [eax + 0x18], 9
4a6dff: mov        eax, edi
4a6e01: mov        edx, edi
4a6e03: jmp        0x4a6e56
4a6e05: push       dword ptr [ebp + 0x14]
4a6e08: lea        ecx, [ebp - 8]
4a6e0b: push       ecx
4a6e0c: push       dword ptr [ebp + 0x10]
4a6e0f: push       dword ptr [ebp + 0xc]
4a6e12: push       eax
4a6e13: call       dword ptr [0x4cc118]  ; KERNEL32.dll!SetFilePointerEx
4a6e19: test       eax, eax
4a6e1b: jne        0x4a6e30
4a6e1d: push       dword ptr [ebp + 0x18]
4a6e20: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4a6e26: push       eax
4a6e27: call       0x494a48
4a6e2c: pop        ecx
4a6e2d: pop        ecx
4a6e2e: jmp        0x4a6dff
4a6e30: mov        eax, dword ptr [ebp - 8]
4a6e33: mov        edx, dword ptr [ebp - 4]
4a6e36: and        eax, edx
4a6e38: cmp        eax, edi
4a6e3a: je         0x4a6dff
4a6e3c: mov        eax, dword ptr [ebp - 8]
4a6e3f: mov        ecx, esi
4a6e41: and        esi, 0x3f
4a6e44: sar        ecx, 6
4a6e47: imul       esi, esi, 0x38
4a6e4a: mov        ecx, dword ptr [ecx*4 + 0x4d5660]
4a6e51: and        byte ptr [ecx + esi + 0x28], 0xfd
4a6e56: pop        edi
4a6e57: pop        esi
4a6e58: leave      
4a6e59: ret        
4a6e5a: push       0xc
4a6e5c: push       0x4d0ff8
4a6e61: call       0x46a620
4a6e66: xor        edi, edi
4a6e68: mov        esi, dword ptr [ebp + 8]
4a6e6b: mov        dword ptr [esi], edi
4a6e6d: push       8
4a6e6f: call       0x4961e1
4a6e74: pop        ecx
4a6e75: mov        dword ptr [ebp - 4], edi
4a6e78: lea        eax, [ebp - 0x1c]
4a6e7b: push       eax
4a6e7c: call       0x4a6efe
4a6e81: pop        ecx
4a6e82: mov        eax, dword ptr [eax]
4a6e84: mov        dword ptr [esi], eax
4a6e86: test       eax, eax
4a6e88: je         0x4a6e99
4a6e8a: mov        dword ptr [eax + 8], edi
4a6e8d: mov        dword ptr [eax + 0x1c], edi
4a6e90: mov        dword ptr [eax], edi
4a6e92: mov        dword ptr [eax + 4], edi
4a6e95: or         dword ptr [eax + 0x10], 0xffffffff
4a6e99: mov        dword ptr [ebp - 4], 0xfffffffe
4a6ea0: call       0x4a6eba
4a6ea5: mov        eax, esi
4a6ea7: mov        ecx, dword ptr [ebp - 0x10]
4a6eaa: mov        dword ptr fs:[0], ecx
4a6eb1: pop        ecx
4a6eb2: pop        edi
4a6eb3: pop        esi
4a6eb4: pop        ebx
4a6eb5: leave      
4a6eb6: ret        
4a6eb7: mov        esi, dword ptr [ebp + 8]
4a6eba: push       8
4a6ebc: call       0x4961f8
4a6ec1: pop        ecx
4a6ec2: ret        
4a6ec3: mov        edi, edi
4a6ec5: push       ebp
4a6ec6: mov        ebp, esp
4a6ec8: mov        eax, dword ptr [ebp + 8]
4a6ecb: xor        ecx, ecx
4a6ecd: mov        dword ptr [eax], ecx
4a6ecf: mov        eax, dword ptr [ebp + 8]
4a6ed2: mov        dword ptr [eax + 4], ecx
4a6ed5: mov        eax, dword ptr [ebp + 8]
4a6ed8: mov        dword ptr [eax + 8], ecx
4a6edb: mov        eax, dword ptr [ebp + 8]
4a6ede: or         dword ptr [eax + 0x10], 0xffffffff
4a6ee2: mov        eax, dword ptr [ebp + 8]
4a6ee5: mov        dword ptr [eax + 0x14], ecx
4a6ee8: mov        eax, dword ptr [ebp + 8]
4a6eeb: mov        dword ptr [eax + 0x18], ecx
4a6eee: mov        eax, dword ptr [ebp + 8]
4a6ef1: mov        dword ptr [eax + 0x1c], ecx
4a6ef4: mov        eax, dword ptr [ebp + 8]
4a6ef7: add        eax, 0xc
4a6efa: xchg       dword ptr [eax], ecx
4a6efc: pop        ebp
4a6efd: ret        
4a6efe: mov        edi, edi
4a6f00: push       ebp
4a6f01: mov        ebp, esp
4a6f03: push       ecx
4a6f04: push       ebx
4a6f05: mov        ebx, dword ptr [0x4d50dc]
4a6f0b: push       esi
4a6f0c: push       edi
4a6f0d: mov        edi, dword ptr [0x4d50e0]
4a6f13: add        edi, 0xc
4a6f16: add        ebx, -3
4a6f19: lea        ebx, [edi + ebx*4]
4a6f1c: mov        dword ptr [ebp - 4], ebx
4a6f1f: jmp        0x4a6f63
4a6f21: mov        esi, dword ptr [edi]
4a6f23: test       esi, esi
4a6f25: je         0x4a6f79
4a6f27: mov        eax, dword ptr [esi + 0xc]
4a6f2a: nop        
4a6f2b: shr        eax, 0xd
4a6f2e: test       al, 1
4a6f30: jne        0x4a6f60
4a6f32: push       esi
4a6f33: call       0x488ca6
4a6f38: pop        ecx
4a6f39: lea        edx, [esi + 0xc]
4a6f3c: mov        ebx, 0x2000
4a6f41: mov        eax, dword ptr [edx]
4a6f43: mov        ecx, eax
4a6f45: or         ecx, ebx
4a6f47: lock cmpxchg dword ptr [edx], ecx
4a6f4b: jne        0x4a6f43
4a6f4d: mov        ebx, dword ptr [ebp - 4]
4a6f50: shr        eax, 0xd
4a6f53: not        al
4a6f55: test       al, 1
4a6f57: jne        0x4a6f72
4a6f59: push       esi
4a6f5a: call       0x488cba
4a6f5f: pop        ecx
4a6f60: add        edi, 4
4a6f63: cmp        edi, ebx
4a6f65: jne        0x4a6f21
4a6f67: mov        eax, dword ptr [ebp + 8]
4a6f6a: and        dword ptr [eax], 0
4a6f6d: pop        edi
4a6f6e: pop        esi
4a6f6f: pop        ebx
4a6f70: leave      
4a6f71: ret        
4a6f72: mov        eax, dword ptr [ebp + 8]
4a6f75: mov        dword ptr [eax], esi
4a6f77: jmp        0x4a6f6d
4a6f79: push       0x38
4a6f7b: push       1
4a6f7d: call       0x4a08f0
4a6f82: push       0
4a6f84: mov        dword ptr [edi], eax
4a6f86: call       0x49ec90
4a6f8b: mov        eax, dword ptr [edi]
4a6f8d: add        esp, 0xc
4a6f90: test       eax, eax
4a6f92: je         0x4a6f67
4a6f94: or         dword ptr [eax + 0x10], 0xffffffff
4a6f98: mov        eax, dword ptr [edi]
4a6f9a: push       0
4a6f9c: push       0xfa0
4a6fa1: add        eax, 0x20
4a6fa4: push       eax
4a6fa5: call       0x49f84a
4a6faa: mov        esi, dword ptr [edi]
4a6fac: mov        ecx, 0x2000
4a6fb1: lea        eax, [esi + 0xc]
4a6fb4: lock or    dword ptr [eax], ecx
4a6fb7: push       esi
4a6fb8: call       0x488ca6
4a6fbd: pop        ecx
4a6fbe: jmp        0x4a6f72
4a6fc0: mov        edi, edi
4a6fc2: push       ebp
4a6fc3: mov        ebp, esp
4a6fc5: pop        ebp
4a6fc6: jmp        0x4a70ea
4a6fcb: mov        edi, edi
4a6fcd: push       ebp
4a6fce: mov        ebp, esp
4a6fd0: pop        ebp
4a6fd1: jmp        0x4a716d
4a6fd6: mov        edi, edi
4a6fd8: push       ebp
4a6fd9: mov        ebp, esp
4a6fdb: mov        eax, dword ptr [ebp + 0xc]
4a6fde: cmp        byte ptr [eax], 0
4a6fe1: jne        0x4a7008
4a6fe3: mov        edx, dword ptr [ebp + 8]
4a6fe6: mov        byte ptr [eax], 1
4a6fe9: mov        ecx, dword ptr [edx]
4a6feb: test       cl, 2
4a6fee: jne        0x4a7008
4a6ff0: and        ecx, 0xfffffffe
4a6ff3: mov        al, 1
4a6ff5: or         ecx, 2
4a6ff8: mov        dword ptr [edx], ecx
4a6ffa: mov        ecx, dword ptr [edx + 4]
4a6ffd: and        ecx, 0xfffffffc
4a7000: or         ecx, 4
4a7003: mov        dword ptr [edx + 4], ecx
4a7006: pop        ebp
4a7007: ret        
4a7008: xor        al, al
4a700a: pop        ebp
4a700b: ret        
4a700c: mov        edi, edi
4a700e: push       ebp
4a700f: mov        ebp, esp
4a7011: mov        ecx, dword ptr [ebp + 8]
4a7014: mov        eax, dword ptr [ecx]
4a7016: test       eax, 0xc000
4a701b: je         0x4a7021
4a701d: xor        al, al
4a701f: pop        ebp
4a7020: ret        
4a7021: or         eax, 0x8000
4a7026: mov        dword ptr [ecx], eax
4a7028: mov        al, 1
4a702a: pop        ebp
4a702b: ret        
4a702c: mov        edi, edi
4a702e: push       ebp
4a702f: mov        ebp, esp
4a7031: mov        ecx, dword ptr [ebp + 8]
4a7034: mov        eax, dword ptr [ecx]
4a7036: test       eax, 0xc000
4a703b: je         0x4a7041
4a703d: xor        al, al
4a703f: pop        ebp
4a7040: ret        
4a7041: or         eax, 0x4000
4a7046: mov        dword ptr [ecx], eax
4a7048: mov        al, 1
4a704a: pop        ebp
4a704b: ret        
4a704c: mov        edi, edi
4a704e: push       ebp
4a704f: mov        ebp, esp
4a7051: mov        eax, dword ptr [ebp + 0xc]
4a7054: cmp        byte ptr [eax], 0
4a7057: je         0x4a705d
4a7059: xor        al, al
4a705b: pop        ebp
4a705c: ret        
4a705d: mov        ecx, dword ptr [ebp + 8]
4a7060: mov        byte ptr [eax], 1
4a7063: mov        al, 1
4a7065: or         dword ptr [ecx + 4], 0x800
4a706c: pop        ebp
4a706d: ret        
4a706e: mov        edi, edi
4a7070: push       ebp
4a7071: mov        ebp, esp
4a7073: mov        eax, dword ptr [ebp + 0xc]
4a7076: cmp        byte ptr [eax], 0
4a7079: je         0x4a707f
4a707b: xor        al, al
4a707d: pop        ebp
4a707e: ret        
4a707f: mov        ecx, dword ptr [ebp + 8]
4a7082: mov        byte ptr [eax], 1
4a7085: mov        al, 1
4a7087: and        dword ptr [ecx + 4], 0xfffff7ff
4a708e: pop        ebp
4a708f: ret        
4a7090: mov        edi, edi
4a7092: push       ebp
4a7093: mov        ebp, esp
4a7095: mov        ecx, dword ptr [ebp + 8]
4a7098: mov        edx, 0x1000
4a709d: mov        eax, dword ptr [ecx]
4a709f: test       edx, eax
4a70a1: je         0x4a70a7
4a70a3: xor        al, al
4a70a5: pop        ebp
4a70a6: ret        
4a70a7: or         eax, edx
4a70a9: mov        dword ptr [ecx], eax
4a70ab: mov        al, 1
4a70ad: pop        ebp
4a70ae: ret        
4a70af: mov        edi, edi
4a70b1: push       ebp
4a70b2: mov        ebp, esp
4a70b4: mov        ecx, dword ptr [ebp + 8]
4a70b7: mov        eax, dword ptr [ecx]
4a70b9: test       al, 0x40
4a70bb: je         0x4a70c1
... (1415 more instructions in this function)
```

## Function #3 @ `0x48b3b2` — 1865 insns, 5000 B

```asm
48b3b2: mov        edi, edi
48b3b4: push       ebp
48b3b5: mov        ebp, esp
48b3b7: sub        esp, 0x1c
48b3ba: push       ebx
48b3bb: push       esi
48b3bc: push       edi
48b3bd: mov        ebx, ecx
48b3bf: xor        edx, edx
48b3c1: push       0x67
48b3c3: pop        esi
48b3c4: push       0x47
48b3c6: or         dword ptr [ebx + 0x1c], 0x10
48b3ca: inc        edx
48b3cb: mov        eax, dword ptr [ebx + 0x24]
48b3ce: mov        dword ptr [ebp - 0xc], ebx
48b3d1: pop        edi
48b3d2: test       eax, eax
48b3d4: jns        0x48b3f0
48b3d6: movzx      eax, word ptr [ebx + 0x2e]
48b3da: cmp        eax, 0x61
48b3dd: je         0x48b3e8
48b3df: cmp        eax, 0x41
48b3e2: je         0x48b3e8
48b3e4: push       6
48b3e6: jmp        0x48b3ea
48b3e8: push       0xd
48b3ea: pop        eax
48b3eb: mov        dword ptr [ebx + 0x24], eax
48b3ee: jmp        0x48b405
48b3f0: jne        0x48b405
48b3f2: movzx      ecx, word ptr [ebx + 0x2e]
48b3f6: cmp        cx, si
48b3f9: je         0x48b400
48b3fb: cmp        cx, di
48b3fe: jne        0x48b405
48b400: mov        dword ptr [ebx + 0x24], edx
48b403: mov        eax, edx
48b405: push       dword ptr [ebx + 8]
48b408: lea        esi, [ebx + 0x3c]
48b40b: add        eax, 0x15d
48b410: push       eax
48b411: mov        ecx, esi
48b413: mov        dword ptr [ebp - 4], esi
48b416: call       0x48b8e3
48b41b: test       al, al
48b41d: jne        0x48b430
48b41f: mov        ecx, esi
48b421: call       0x48b963
48b426: add        eax, 0xfffffea3
48b42b: mov        dword ptr [ebx + 0x24], eax
48b42e: jmp        0x48b433
48b430: mov        eax, dword ptr [ebx + 0x24]
48b433: mov        dword ptr [ebp - 8], eax
48b436: lea        ecx, [ebx + 0x30]
48b439: mov        eax, dword ptr [esi + 0x404]
48b43f: test       eax, eax
48b441: mov        dword ptr [ebp - 0x14], ecx
48b444: cmove      eax, esi
48b447: and        dword ptr [ebp - 0x1c], 0
48b44b: and        dword ptr [ebp - 0x18], 0
48b44f: mov        dword ptr [ecx], eax
48b451: mov        ecx, dword ptr [ebx + 0x10]
48b454: lea        eax, [ecx + 8]
48b457: mov        dword ptr [ebx + 0x10], eax
48b45a: mov        eax, dword ptr [ecx]
48b45c: mov        ecx, dword ptr [ecx + 4]
48b45f: mov        dword ptr [ebp - 0x1c], eax
48b462: lea        eax, [ebx + 0x2e]
48b465: movsx      ebx, byte ptr [eax]
48b468: mov        dword ptr [ebp - 0x18], ecx
48b46b: mov        ecx, esi
48b46d: mov        dword ptr [ebp - 0x10], eax
48b470: call       0x48b963
48b475: mov        ecx, esi
48b477: mov        edi, eax
48b479: call       0x48b97b
48b47e: mov        ecx, dword ptr [ebp - 4]
48b481: mov        esi, eax
48b483: call       0x48b963
48b488: mov        edx, dword ptr [ebp - 4]
48b48b: mov        ecx, eax
48b48d: mov        eax, dword ptr [edx + 0x404]
48b493: test       eax, eax
48b495: cmove      eax, edx
48b498: mov        edx, dword ptr [ebp - 0xc]
48b49b: push       dword ptr [edx + 8]
48b49e: push       1
48b4a0: push       dword ptr [edx + 4]
48b4a3: push       dword ptr [edx]
48b4a5: push       dword ptr [ebp - 8]
48b4a8: push       ebx
48b4a9: push       edi
48b4aa: push       esi
48b4ab: push       ecx
48b4ac: push       eax
48b4ad: lea        eax, [ebp - 0x1c]
48b4b0: push       eax
48b4b1: call       0x4a1f4f
48b4b6: mov        ebx, dword ptr [ebp - 0xc]
48b4b9: add        esp, 0x2c
48b4bc: mov        edx, dword ptr [ebp - 0x10]
48b4bf: mov        esi, edx
48b4c1: mov        edi, dword ptr [ebp - 0x14]
48b4c4: mov        ecx, edi
48b4c6: mov        eax, dword ptr [ebx + 0x1c]
48b4c9: shr        eax, 5
48b4cc: test       al, 1
48b4ce: je         0x48b4fa
48b4d0: cmp        dword ptr [ebx + 0x24], 0
48b4d4: jne        0x48b4fa
48b4d6: mov        edi, dword ptr [ebx + 8]
48b4d9: cmp        byte ptr [edi + 0x14], 0
48b4dd: jne        0x48b4e9
48b4df: mov        ecx, edi
48b4e1: call       0x4891e0
48b4e6: lea        esi, [ebx + 0x2e]
48b4e9: lea        eax, [edi + 0xc]
48b4ec: push       eax
48b4ed: push       dword ptr [ebx + 0x30]
48b4f0: call       0x4892cb
48b4f5: pop        ecx
48b4f6: pop        ecx
48b4f7: lea        ecx, [ebx + 0x30]
48b4fa: movzx      eax, word ptr [esi]
48b4fd: push       0x67
48b4ff: pop        edx
48b500: cmp        ax, dx
48b503: je         0x48b50f
48b505: push       0x47
48b507: pop        edx
48b508: mov        esi, ecx
48b50a: cmp        ax, dx
48b50d: jne        0x48b53c
48b50f: mov        eax, dword ptr [ebx + 0x1c]
48b512: mov        esi, ecx
48b514: shr        eax, 5
48b517: test       al, 1
48b519: jne        0x48b53c
48b51b: mov        edi, dword ptr [ebx + 8]
48b51e: cmp        byte ptr [edi + 0x14], 0
48b522: jne        0x48b52e
48b524: mov        ecx, edi
48b526: call       0x4891e0
48b52b: lea        esi, [ebx + 0x30]
48b52e: lea        eax, [edi + 0xc]
48b531: push       eax
48b532: push       dword ptr [ebx + 0x30]
48b535: call       0x48932d
48b53a: pop        ecx
48b53b: pop        ecx
48b53c: mov        edx, dword ptr [ebx + 0x30]
48b53f: mov        al, byte ptr [edx]
48b541: cmp        al, 0x2d
48b543: jne        0x48b54e
48b545: or         dword ptr [ebx + 0x1c], 0x40
48b549: inc        edx
48b54a: mov        dword ptr [esi], edx
48b54c: mov        al, byte ptr [edx]
48b54e: cmp        al, 0x69
48b550: je         0x48b55e
48b552: cmp        al, 0x49
48b554: je         0x48b55e
48b556: cmp        al, 0x6e
48b558: je         0x48b55e
48b55a: cmp        al, 0x4e
48b55c: jne        0x48b569
48b55e: and        dword ptr [ebx + 0x1c], 0xfffffff7
48b562: push       0x73
48b564: pop        eax
48b565: mov        word ptr [ebx + 0x2e], ax
48b569: lea        esi, [edx + 1]
48b56c: mov        cl, byte ptr [edx]
48b56e: inc        edx
48b56f: test       cl, cl
48b571: jne        0x48b56c
48b573: pop        edi
48b574: sub        edx, esi
48b576: mov        al, 1
48b578: pop        esi
48b579: mov        dword ptr [ebx + 0x34], edx
48b57c: pop        ebx
48b57d: leave      
48b57e: ret        
48b57f: mov        edx, dword ptr [ecx + 0x1c]
48b582: mov        eax, edx
48b584: shr        eax, 5
48b587: test       al, 1
48b589: je         0x48b594
48b58b: or         edx, 0x80
48b591: mov        dword ptr [ecx + 0x1c], edx
48b594: push       0
48b596: call       0x48bbaa
48b59b: ret        
48b59c: push       1
48b59e: mov        dword ptr [ecx + 0x24], 8
48b5a5: mov        dword ptr [ecx + 0x28], 0xa
48b5ac: call       0x48ba18
48b5b1: ret        
48b5b2: mov        edi, edi
48b5b4: push       ebp
48b5b5: mov        ebp, esp
48b5b7: mov        ecx, dword ptr [ebp + 8]
48b5ba: lea        eax, [ecx - 0x20]
48b5bd: cmp        ax, 0x5a
48b5c1: ja         0x48b5d2
48b5c3: lea        eax, [ecx - 0x20]
48b5c6: and        eax, 0x7f
48b5c9: mov        al, byte ptr [eax*2 + 0x4b6d11]
48b5d0: jmp        0x48b5d4
48b5d2: xor        al, al
48b5d4: movzx      ecx, al
48b5d7: movzx      eax, byte ptr [ebp + 0xc]
48b5db: lea        eax, [eax + ecx*8]
48b5de: and        eax, 0x7f
48b5e1: mov        al, byte ptr [eax*2 + 0x4b6d10]
48b5e8: pop        ebp
48b5e9: ret        8
48b5ec: mov        edi, edi
48b5ee: push       ebp
48b5ef: mov        ebp, esp
48b5f1: sub        esp, 0x474
48b5f7: mov        eax, dword ptr [0x4d2340]
48b5fc: xor        eax, ebp
48b5fe: mov        dword ptr [ebp - 4], eax
48b601: cmp        dword ptr [ebp + 0x18], 0
48b605: mov        eax, dword ptr [ebp + 0x10]
48b608: mov        ecx, dword ptr [ebp + 0x1c]
48b60b: push       ebx
48b60c: push       esi
48b60d: mov        esi, dword ptr [ebp + 0x14]
48b610: mov        dword ptr [ebp - 0x460], eax
48b616: jne        0x48b63b
48b618: push       ecx
48b619: xor        ebx, ebx
48b61b: mov        byte ptr [ecx + 0x1c], 1
48b61f: push       ebx
48b620: push       ebx
48b621: push       ebx
48b622: push       ebx
48b623: push       ebx
48b624: mov        dword ptr [ecx + 0x18], 0x16
48b62b: call       0x496076
48b630: add        esp, 0x18
48b633: or         eax, 0xffffffff
48b636: jmp        0x48b752
48b63b: test       esi, esi
48b63d: je         0x48b643
48b63f: test       eax, eax
48b641: je         0x48b618
48b643: mov        edx, dword ptr [ebp + 8]
48b646: xor        eax, eax
48b648: push       edi
48b649: lea        edi, [ebp - 0x470]
48b64f: xor        ebx, ebx
48b651: stosd      dword ptr es:[edi], eax
48b652: stosd      dword ptr es:[edi], eax
48b653: stosd      dword ptr es:[edi], eax
48b654: stosd      dword ptr es:[edi], eax
48b655: mov        eax, edx
48b657: mov        edi, dword ptr [ebp - 0x460]
48b65d: and        eax, 2
48b660: mov        dword ptr [ebp - 0x474], eax
48b666: or         eax, ebx
48b668: mov        dword ptr [ebp - 0x470], edi
48b66e: mov        dword ptr [ebp - 0x46c], esi
48b674: mov        dword ptr [ebp - 0x468], ebx
48b67a: jne        0x48b686
48b67c: mov        byte ptr [ebp - 0x464], bl
48b682: test       edi, edi
48b684: jne        0x48b68d
48b686: mov        byte ptr [ebp - 0x464], 1
48b68d: push       dword ptr [ebp + 0x20]
48b690: lea        eax, [ebp - 0x470]
48b696: push       ecx
48b697: push       dword ptr [ebp + 0x18]
48b69a: mov        dword ptr [ebp - 0x460], eax
48b6a0: lea        ecx, [ebp - 0x45c]
48b6a6: push       dword ptr [ebp + 0xc]
48b6a9: lea        eax, [ebp - 0x460]
48b6af: push       edx
48b6b0: push       eax
48b6b1: call       0x4899bc
48b6b6: lea        ecx, [ebp - 0x45c]
48b6bc: mov        dword ptr [ebp - 0xc], ebx
48b6bf: call       0x48c375
48b6c4: mov        dword ptr [ebp - 0x460], eax
48b6ca: test       edi, edi
48b6cc: je         0x48b73e
48b6ce: mov        ecx, dword ptr [ebp + 8]
48b6d1: and        ecx, 1
48b6d4: or         ecx, ebx
48b6d6: je         0x48b6f9
48b6d8: test       esi, esi
48b6da: jne        0x48b6e0
48b6dc: test       eax, eax
48b6de: jne        0x48b723
48b6e0: mov        ecx, dword ptr [ebp - 0x468]
48b6e6: cmp        ecx, esi
48b6e8: je         0x48b6ef
48b6ea: mov        byte ptr [edi + ecx], bl
48b6ed: jmp        0x48b73e
48b6ef: test       eax, eax
48b6f1: js         0x48b73e
48b6f3: cmp        eax, esi
48b6f5: ja         0x48b723
48b6f7: jmp        0x48b73e
48b6f9: mov        ecx, dword ptr [ebp - 0x474]
48b6ff: or         ecx, ebx
48b701: je         0x48b71f
48b703: test       esi, esi
48b705: je         0x48b73e
48b707: test       eax, eax
48b709: jns        0x48b70f
48b70b: mov        byte ptr [edi], bl
48b70d: jmp        0x48b73e
48b70f: mov        eax, dword ptr [ebp - 0x468]
48b715: cmp        eax, esi
48b717: jne        0x48b73b
48b719: mov        byte ptr [esi + edi - 1], bl
48b71d: jmp        0x48b73e
48b71f: test       esi, esi
48b721: jne        0x48b728
48b723: or         esi, 0xffffffff
48b726: jmp        0x48b744
48b728: mov        eax, dword ptr [ebp - 0x468]
48b72e: cmp        eax, esi
48b730: jne        0x48b73b
48b732: push       -2
48b734: mov        byte ptr [esi + edi - 1], bl
48b738: pop        esi
48b739: jmp        0x48b744
48b73b: mov        byte ptr [edi + eax], bl
48b73e: mov        esi, dword ptr [ebp - 0x460]
48b744: lea        ecx, [ebp - 0x420]
48b74a: call       0x4892b1
48b74f: mov        eax, esi
48b751: pop        edi
48b752: mov        ecx, dword ptr [ebp - 4]
48b755: pop        esi
48b756: xor        ecx, ebp
48b758: pop        ebx
48b759: call       0x44c771
48b75e: leave      
48b75f: ret        
48b760: mov        edi, edi
48b762: push       ebp
48b763: mov        ebp, esp
48b765: sub        esp, 0x474
48b76b: mov        eax, dword ptr [0x4d2340]
48b770: xor        eax, ebp
48b772: mov        dword ptr [ebp - 4], eax
48b775: cmp        dword ptr [ebp + 0x18], 0
48b779: mov        eax, dword ptr [ebp + 0x10]
48b77c: mov        ecx, dword ptr [ebp + 0x1c]
48b77f: push       ebx
48b780: push       esi
48b781: mov        esi, dword ptr [ebp + 0x14]
48b784: mov        dword ptr [ebp - 0x460], eax
48b78a: jne        0x48b7af
48b78c: push       ecx
48b78d: xor        ebx, ebx
48b78f: mov        byte ptr [ecx + 0x1c], 1
48b793: push       ebx
48b794: push       ebx
48b795: push       ebx
48b796: push       ebx
48b797: push       ebx
48b798: mov        dword ptr [ecx + 0x18], 0x16
48b79f: call       0x496076
48b7a4: add        esp, 0x18
48b7a7: or         eax, 0xffffffff
48b7aa: jmp        0x48b8d5
48b7af: test       esi, esi
48b7b1: je         0x48b7b7
48b7b3: test       eax, eax
48b7b5: je         0x48b78c
48b7b7: mov        edx, dword ptr [ebp + 8]
48b7ba: xor        eax, eax
48b7bc: push       edi
48b7bd: lea        edi, [ebp - 0x470]
48b7c3: xor        ebx, ebx
48b7c5: stosd      dword ptr es:[edi], eax
48b7c6: stosd      dword ptr es:[edi], eax
48b7c7: stosd      dword ptr es:[edi], eax
48b7c8: stosd      dword ptr es:[edi], eax
48b7c9: mov        eax, edx
48b7cb: mov        edi, dword ptr [ebp - 0x460]
48b7d1: and        eax, 2
48b7d4: mov        dword ptr [ebp - 0x474], eax
48b7da: or         eax, ebx
48b7dc: mov        dword ptr [ebp - 0x470], edi
48b7e2: mov        dword ptr [ebp - 0x46c], esi
48b7e8: mov        dword ptr [ebp - 0x468], ebx
48b7ee: jne        0x48b7fa
48b7f0: mov        byte ptr [ebp - 0x464], bl
48b7f6: test       edi, edi
48b7f8: jne        0x48b801
48b7fa: mov        byte ptr [ebp - 0x464], 1
48b801: push       dword ptr [ebp + 0x20]
48b804: lea        eax, [ebp - 0x470]
48b80a: push       ecx
48b80b: push       dword ptr [ebp + 0x18]
48b80e: mov        dword ptr [ebp - 0x460], eax
48b814: lea        ecx, [ebp - 0x45c]
48b81a: push       dword ptr [ebp + 0xc]
48b81d: lea        eax, [ebp - 0x460]
48b823: push       edx
48b824: push       eax
48b825: call       0x48a79c
48b82a: lea        ecx, [ebp - 0x45c]
48b830: mov        dword ptr [ebp - 0xc], ebx
48b833: call       0x48c69a
48b838: mov        dword ptr [ebp - 0x460], eax
48b83e: test       edi, edi
48b840: je         0x48b8c1
48b842: mov        ecx, dword ptr [ebp + 8]
48b845: and        ecx, 1
48b848: or         ecx, ebx
48b84a: je         0x48b870
48b84c: test       esi, esi
48b84e: jne        0x48b854
48b850: test       eax, eax
48b852: jne        0x48b8a0
48b854: mov        ecx, dword ptr [ebp - 0x468]
48b85a: cmp        ecx, esi
48b85c: je         0x48b866
48b85e: xor        eax, eax
48b860: mov        word ptr [edi + ecx*2], ax
48b864: jmp        0x48b8c1
48b866: test       eax, eax
48b868: js         0x48b8c1
48b86a: cmp        eax, esi
48b86c: ja         0x48b8a0
48b86e: jmp        0x48b8c1
48b870: mov        ecx, dword ptr [ebp - 0x474]
48b876: or         ecx, ebx
48b878: je         0x48b89c
48b87a: test       esi, esi
48b87c: je         0x48b8c1
48b87e: test       eax, eax
48b880: jns        0x48b889
48b882: xor        eax, eax
48b884: mov        word ptr [edi], ax
48b887: jmp        0x48b8c1
48b889: mov        eax, dword ptr [ebp - 0x468]
48b88f: cmp        eax, esi
48b891: jne        0x48b8bb
48b893: xor        eax, eax
48b895: mov        word ptr [edi + esi*2 - 2], ax
48b89a: jmp        0x48b8c1
48b89c: test       esi, esi
48b89e: jne        0x48b8a5
48b8a0: or         esi, 0xffffffff
48b8a3: jmp        0x48b8c7
48b8a5: mov        eax, dword ptr [ebp - 0x468]
48b8ab: cmp        eax, esi
48b8ad: jne        0x48b8bb
48b8af: xor        eax, eax
48b8b1: push       -2
48b8b3: mov        word ptr [edi + esi*2 - 2], ax
48b8b8: pop        esi
48b8b9: jmp        0x48b8c7
48b8bb: xor        ecx, ecx
48b8bd: mov        word ptr [edi + eax*2], cx
48b8c1: mov        esi, dword ptr [ebp - 0x460]
48b8c7: lea        ecx, [ebp - 0x420]
48b8cd: call       0x4892b1
48b8d2: mov        eax, esi
48b8d4: pop        edi
48b8d5: mov        ecx, dword ptr [ebp - 4]
48b8d8: pop        esi
48b8d9: xor        ecx, ebp
48b8db: pop        ebx
48b8dc: call       0x44c771
48b8e1: leave      
48b8e2: ret        
48b8e3: mov        edi, edi
48b8e5: push       ebp
48b8e6: mov        ebp, esp
48b8e8: push       ecx
48b8e9: push       esi
48b8ea: mov        esi, dword ptr [ebp + 8]
48b8ed: push       edi
48b8ee: mov        edi, ecx
48b8f0: cmp        esi, 0x7fffffff
48b8f6: jbe        0x48b90a
48b8f8: mov        eax, dword ptr [ebp + 0xc]
48b8fb: mov        byte ptr [eax + 0x1c], 1
48b8ff: mov        dword ptr [eax + 0x18], 0xc
48b906: xor        al, al
48b908: jmp        0x48b95d
48b90a: push       ebx
48b90b: xor        ebx, ebx
48b90d: add        esi, esi
48b90f: cmp        dword ptr [edi + 0x404], ebx
48b915: jne        0x48b91f
48b917: cmp        esi, 0x400
48b91d: jbe        0x48b927
48b91f: cmp        esi, dword ptr [edi + 0x400]
... (1365 more instructions in this function)
```

## Function #4 @ `0x49c250` — 1749 insns, 4409 B

```asm
49c250: push       ebp
49c251: mov        ebp, esp
49c253: push       esi
49c254: xor        eax, eax
49c256: push       eax
49c257: push       eax
49c258: push       eax
49c259: push       eax
49c25a: push       eax
49c25b: push       eax
49c25c: push       eax
49c25d: push       eax
49c25e: mov        edx, dword ptr [ebp + 0xc]
49c261: lea        ecx, [ecx]
49c264: mov        al, byte ptr [edx]
49c266: or         al, al
49c268: je         0x49c273
49c26a: add        edx, 1
49c26d: bts        dword ptr [esp], eax
49c271: jmp        0x49c264
49c273: mov        esi, dword ptr [ebp + 8]
49c276: mov        edi, edi
49c278: mov        al, byte ptr [esi]
49c27a: or         al, al
49c27c: je         0x49c28a
49c27e: add        esi, 1
49c281: bt         dword ptr [esp], eax
49c285: jae        0x49c278
49c287: lea        eax, [esi - 1]
49c28a: add        esp, 0x20
49c28d: pop        esi
49c28e: leave      
49c28f: ret        
49c290: push       ebp
49c291: mov        ebp, esp
49c293: push       esi
49c294: xor        eax, eax
49c296: push       eax
49c297: push       eax
49c298: push       eax
49c299: push       eax
49c29a: push       eax
49c29b: push       eax
49c29c: push       eax
49c29d: push       eax
49c29e: mov        edx, dword ptr [ebp + 0xc]
49c2a1: lea        ecx, [ecx]
49c2a4: mov        al, byte ptr [edx]
49c2a6: or         al, al
49c2a8: je         0x49c2b3
49c2aa: add        edx, 1
49c2ad: bts        dword ptr [esp], eax
49c2b1: jmp        0x49c2a4
49c2b3: mov        esi, dword ptr [ebp + 8]
49c2b6: or         ecx, 0xffffffff
49c2b9: lea        ecx, [ecx]
49c2bc: add        ecx, 1
49c2bf: mov        al, byte ptr [esi]
49c2c1: or         al, al
49c2c3: je         0x49c2ce
49c2c5: add        esi, 1
49c2c8: bt         dword ptr [esp], eax
49c2cc: jb         0x49c2bc
49c2ce: mov        eax, ecx
49c2d0: add        esp, 0x20
49c2d3: pop        esi
49c2d4: leave      
49c2d5: ret        
49c2d6: mov        edi, edi
49c2d8: push       ebp
49c2d9: mov        ebp, esp
49c2db: push       0
49c2dd: push       dword ptr [ebp + 0xc]
49c2e0: push       dword ptr [ebp + 8]
49c2e3: call       0x49c304
49c2e8: add        esp, 0xc
49c2eb: pop        ebp
49c2ec: ret        
49c2ed: mov        edi, edi
49c2ef: push       ebp
49c2f0: mov        ebp, esp
49c2f2: push       0
49c2f4: push       dword ptr [ebp + 0xc]
49c2f7: push       dword ptr [ebp + 8]
49c2fa: call       0x49c396
49c2ff: add        esp, 0xc
49c302: pop        ebp
49c303: ret        
49c304: mov        edi, edi
49c306: push       ebp
49c307: mov        ebp, esp
49c309: sub        esp, 0x18
49c30c: push       esi
49c30d: mov        esi, dword ptr [ebp + 8]
49c310: push       edi
49c311: mov        edi, dword ptr [ebp + 0xc]
49c314: test       edi, edi
49c316: je         0x49c31a
49c318: mov        dword ptr [edi], esi
49c31a: test       esi, esi
49c31c: jne        0x49c332
49c31e: call       0x49499c
49c323: mov        dword ptr [eax], 0x16
49c329: call       0x495eea
49c32e: fldz       
49c330: jmp        0x49c392
49c332: push       dword ptr [ebp + 0x10]
49c335: lea        ecx, [ebp - 0x18]
49c338: call       0x486375
49c33d: and        dword ptr [ebp - 4], 0
49c341: lea        eax, [ebp - 4]
49c344: push       eax
49c345: push       ecx
49c346: push       ecx
49c347: mov        eax, esp
49c349: push       edi
49c34a: push       esi
49c34b: push       eax
49c34c: call       0x48c92e
49c351: add        esp, 0xc
49c354: lea        eax, [ebp - 0x14]
49c357: push       eax
49c358: call       0x49c42c
49c35d: add        esp, 0x10
49c360: cmp        eax, 3
49c363: je         0x49c36a
49c365: cmp        eax, 2
49c368: jne        0x49c375
49c36a: call       0x49499c
49c36f: mov        dword ptr [eax], 0x22
49c375: cmp        byte ptr [ebp - 0xc], 0
49c379: movss      xmm0, dword ptr [ebp - 4]
49c37e: movss      dword ptr [ebp - 8], xmm0
49c383: je         0x49c38f
49c385: mov        eax, dword ptr [ebp - 0x18]
49c388: and        dword ptr [eax + 0x350], 0xfffffffd
49c38f: fld        dword ptr [ebp - 8]
49c392: pop        edi
49c393: pop        esi
49c394: leave      
49c395: ret        
49c396: mov        edi, edi
49c398: push       ebp
49c399: mov        ebp, esp
49c39b: sub        esp, 0x20
49c39e: push       esi
49c39f: mov        esi, dword ptr [ebp + 8]
49c3a2: push       edi
49c3a3: mov        edi, dword ptr [ebp + 0xc]
49c3a6: test       edi, edi
49c3a8: je         0x49c3ac
49c3aa: mov        dword ptr [edi], esi
49c3ac: test       esi, esi
49c3ae: jne        0x49c3c4
49c3b0: call       0x49499c
49c3b5: mov        dword ptr [eax], 0x16
49c3bb: call       0x495eea
49c3c0: fldz       
49c3c2: jmp        0x49c428
49c3c4: push       dword ptr [ebp + 0x10]
49c3c7: lea        ecx, [ebp - 0x20]
49c3ca: call       0x486375
49c3cf: lea        eax, [ebp - 0x10]
49c3d2: xorps      xmm0, xmm0
49c3d5: push       eax
49c3d6: push       ecx
49c3d7: push       ecx
49c3d8: mov        eax, esp
49c3da: movsd      qword ptr [ebp - 0x10], xmm0
49c3df: push       edi
49c3e0: push       esi
49c3e1: push       eax
49c3e2: call       0x48c92e
49c3e7: add        esp, 0xc
49c3ea: lea        eax, [ebp - 0x1c]
49c3ed: push       eax
49c3ee: call       0x49c4ac
49c3f3: add        esp, 0x10
49c3f6: cmp        eax, 3
49c3f9: je         0x49c400
49c3fb: cmp        eax, 2
49c3fe: jne        0x49c40b
49c400: call       0x49499c
49c405: mov        dword ptr [eax], 0x22
49c40b: cmp        byte ptr [ebp - 0x14], 0
49c40f: movsd      xmm0, qword ptr [ebp - 0x10]
49c414: movsd      qword ptr [ebp - 8], xmm0
49c419: je         0x49c425
49c41b: mov        eax, dword ptr [ebp - 0x20]
49c41e: and        dword ptr [eax + 0x350], 0xfffffffd
49c425: fld        qword ptr [ebp - 8]
49c428: pop        edi
49c429: pop        esi
49c42a: leave      
49c42b: ret        
49c42c: mov        edi, edi
49c42e: push       ebp
49c42f: mov        ebp, esp
49c431: sub        esp, 0x310
49c437: mov        eax, dword ptr [0x4d2340]
49c43c: xor        eax, ebp
49c43e: mov        dword ptr [ebp - 4], eax
49c441: mov        eax, dword ptr [ebp + 8]
49c444: push       esi
49c445: mov        esi, dword ptr [ebp + 0x14]
49c448: test       esi, esi
49c44a: je         0x49c450
49c44c: test       eax, eax
49c44e: jne        0x49c471
49c450: call       0x49499c
49c455: mov        dword ptr [eax], 0x16
49c45b: call       0x495eea
49c460: mov        ecx, dword ptr [ebp + 0x10]
49c463: test       ecx, ecx
49c465: je         0x49c46c
49c467: mov        eax, dword ptr [ebp + 0xc]
49c46a: mov        dword ptr [ecx], eax
49c46c: xor        eax, eax
49c46e: inc        eax
49c46f: jmp        0x49c49f
49c471: lea        ecx, [ebp - 0x310]
49c477: push       ecx
49c478: lea        ecx, [ebp + 0xc]
49c47b: push       ecx
49c47c: push       eax
49c47d: call       0x49c52c
49c482: push       esi
49c483: lea        ecx, [ebp - 0x310]
49c489: push       ecx
49c48a: push       eax
49c48b: call       0x4919d0
49c490: mov        edx, dword ptr [ebp + 0x10]
49c493: add        esp, 0x18
49c496: test       edx, edx
49c498: je         0x49c49f
49c49a: mov        ecx, dword ptr [ebp + 0xc]
49c49d: mov        dword ptr [edx], ecx
49c49f: mov        ecx, dword ptr [ebp - 4]
49c4a2: xor        ecx, ebp
49c4a4: pop        esi
49c4a5: call       0x44c771
49c4aa: leave      
49c4ab: ret        
49c4ac: mov        edi, edi
49c4ae: push       ebp
49c4af: mov        ebp, esp
49c4b1: sub        esp, 0x310
49c4b7: mov        eax, dword ptr [0x4d2340]
49c4bc: xor        eax, ebp
49c4be: mov        dword ptr [ebp - 4], eax
49c4c1: mov        eax, dword ptr [ebp + 8]
49c4c4: push       esi
49c4c5: mov        esi, dword ptr [ebp + 0x14]
49c4c8: test       esi, esi
49c4ca: je         0x49c4d0
49c4cc: test       eax, eax
49c4ce: jne        0x49c4f1
49c4d0: call       0x49499c
49c4d5: mov        dword ptr [eax], 0x16
49c4db: call       0x495eea
49c4e0: mov        ecx, dword ptr [ebp + 0x10]
49c4e3: test       ecx, ecx
49c4e5: je         0x49c4ec
49c4e7: mov        eax, dword ptr [ebp + 0xc]
49c4ea: mov        dword ptr [ecx], eax
49c4ec: xor        eax, eax
49c4ee: inc        eax
49c4ef: jmp        0x49c51f
49c4f1: lea        ecx, [ebp - 0x310]
49c4f7: push       ecx
49c4f8: lea        ecx, [ebp + 0xc]
49c4fb: push       ecx
49c4fc: push       eax
49c4fd: call       0x49c52c
49c502: push       esi
49c503: lea        ecx, [ebp - 0x310]
49c509: push       ecx
49c50a: push       eax
49c50b: call       0x491b18
49c510: mov        edx, dword ptr [ebp + 0x10]
49c513: add        esp, 0x18
49c516: test       edx, edx
49c518: je         0x49c51f
49c51a: mov        ecx, dword ptr [ebp + 0xc]
49c51d: mov        dword ptr [edx], ecx
49c51f: mov        ecx, dword ptr [ebp - 4]
49c522: xor        ecx, ebp
49c524: pop        esi
49c525: call       0x44c771
49c52a: leave      
49c52b: ret        
49c52c: mov        edi, edi
49c52e: push       ebp
49c52f: mov        ebp, esp
49c531: sub        esp, 0x28
49c534: push       ebx
49c535: push       esi
49c536: mov        esi, dword ptr [ebp + 0xc]
49c539: mov        ecx, esi
49c53b: push       edi
49c53c: call       0x48c949
49c541: test       al, al
49c543: je         0x49c773
49c549: mov        eax, dword ptr [esi]
49c54b: mov        edi, dword ptr [ebp + 8]
49c54e: mov        dword ptr [ebp - 0x14], eax
49c551: mov        dword ptr [ebp - 0x28], esi
49c554: mov        cl, byte ptr [eax]
49c556: inc        eax
49c557: mov        dword ptr [esi], eax
49c559: lea        eax, [ebp - 6]
49c55c: mov        dword ptr [ebp - 0x24], eax
49c55f: lea        eax, [ebp - 0x14]
49c562: mov        dword ptr [ebp - 0x20], eax
49c565: jmp        0x49c56e
49c567: mov        eax, dword ptr [esi]
49c569: mov        cl, byte ptr [eax]
49c56b: inc        eax
49c56c: mov        dword ptr [esi], eax
49c56e: push       edi
49c56f: movzx      eax, cl
49c572: push       8
49c574: push       eax
49c575: mov        byte ptr [ebp - 6], cl
49c578: call       0x48d8b1
49c57d: add        esp, 0xc
49c580: test       eax, eax
49c582: jne        0x49c567
49c584: mov        cl, byte ptr [ebp - 6]
49c587: mov        edx, dword ptr [ebp + 0x10]
49c58a: cmp        cl, 0x2d
49c58d: sete       al
49c590: mov        byte ptr [edx + 0x308], al
49c596: je         0x49c59d
49c598: cmp        cl, 0x2b
49c59b: jne        0x49c5a7
49c59d: mov        eax, dword ptr [esi]
49c59f: mov        cl, byte ptr [eax]
49c5a1: inc        eax
49c5a2: mov        dword ptr [esi], eax
49c5a4: mov        byte ptr [ebp - 6], cl
49c5a7: cmp        cl, 0x49
49c5aa: je         0x49c945
49c5b0: cmp        cl, 0x69
49c5b3: je         0x49c945
49c5b9: cmp        cl, 0x4e
49c5bc: je         0x49c930
49c5c2: cmp        cl, 0x6e
49c5c5: je         0x49c930
49c5cb: xor        eax, eax
49c5cd: xor        ebx, ebx
49c5cf: inc        eax
49c5d0: mov        byte ptr [ebp - 1], bl
49c5d3: cmp        cl, 0x30
49c5d6: jne        0x49c612
49c5d8: mov        edx, dword ptr [esi]
49c5da: mov        al, byte ptr [edx]
49c5dc: lea        edi, [edx + 1]
49c5df: mov        byte ptr [ebp - 0x1c], al
49c5e2: mov        dword ptr [esi], edi
49c5e4: cmp        al, 0x78
49c5e6: je         0x49c5fb
49c5e8: cmp        al, 0x58
49c5ea: je         0x49c5fb
49c5ec: push       dword ptr [ebp - 0x1c]
49c5ef: mov        ecx, esi
49c5f1: call       0x48cf76
49c5f6: mov        cl, byte ptr [ebp - 6]
49c5f9: jmp        0x49c60c
49c5fb: mov        cl, byte ptr [edi]
49c5fd: lea        eax, [edi + 1]
49c600: mov        byte ptr [ebp - 1], 1
49c604: mov        dword ptr [esi], eax
49c606: mov        byte ptr [ebp - 6], cl
49c609: mov        dword ptr [ebp - 0x14], edx
49c60c: mov        edx, dword ptr [ebp + 0x10]
49c60f: xor        eax, eax
49c611: inc        eax
49c612: lea        edi, [edx + 8]
49c615: mov        dword ptr [ebp - 0x10], ebx
49c618: add        edx, 0x308
49c61e: mov        dword ptr [ebp - 0x18], edi
49c621: mov        dword ptr [ebp - 0x1c], edx
49c624: mov        edx, edi
49c626: mov        dword ptr [ebp - 0xc], edx
49c629: mov        ch, bl
49c62b: cmp        cl, 0x30
49c62e: jne        0x49c641
49c630: mov        ch, al
49c632: mov        eax, dword ptr [esi]
49c634: mov        cl, byte ptr [eax]
49c636: inc        eax
49c637: mov        dword ptr [esi], eax
49c639: mov        byte ptr [ebp - 6], cl
49c63c: cmp        cl, 0x30
49c63f: je         0x49c632
49c641: cmp        byte ptr [ebp - 1], bl
49c644: mov        edi, dword ptr [ebp - 0xc]
49c647: mov        ebx, dword ptr [ebp - 0x1c]
49c64a: push       9
49c64c: pop        edx
49c64d: push       0xf
49c64f: pop        eax
49c650: cmovne     edx, eax
49c653: mov        al, cl
49c655: sub        al, 0x30
49c657: cmp        al, 9
49c659: ja         0x49c663
49c65b: movsx      eax, cl
49c65e: sub        eax, 0x30
49c661: jmp        0x49c686
49c663: mov        al, cl
49c665: sub        al, 0x61
49c667: cmp        al, 0x19
49c669: ja         0x49c673
49c66b: movsx      eax, cl
49c66e: sub        eax, 0x57
49c671: jmp        0x49c686
49c673: mov        al, cl
49c675: sub        al, 0x41
49c677: cmp        al, 0x19
49c679: ja         0x49c683
49c67b: movsx      eax, cl
49c67e: sub        eax, 0x37
49c681: jmp        0x49c686
49c683: or         eax, 0xffffffff
49c686: cmp        eax, edx
49c688: ja         0x49c6a2
49c68a: mov        ch, 1
49c68c: cmp        edi, ebx
49c68e: je         0x49c693
49c690: mov        byte ptr [edi], al
49c692: inc        edi
49c693: mov        eax, dword ptr [esi]
49c695: inc        dword ptr [ebp - 0x10]
49c698: mov        cl, byte ptr [eax]
49c69a: inc        eax
49c69b: mov        dword ptr [esi], eax
49c69d: mov        byte ptr [ebp - 6], cl
49c6a0: jmp        0x49c653
49c6a2: mov        dword ptr [ebp - 0xc], edi
49c6a5: mov        edi, dword ptr [ebp + 8]
49c6a8: push       0
49c6aa: pop        ebx
49c6ab: mov        eax, dword ptr [edi]
49c6ad: mov        eax, dword ptr [eax + 0x88]
49c6b3: mov        eax, dword ptr [eax]
49c6b5: cmp        cl, byte ptr [eax]
49c6b7: jne        0x49c759
49c6bd: mov        eax, dword ptr [esi]
49c6bf: mov        edi, dword ptr [ebp - 0x18]
49c6c2: lea        edx, [eax + 1]
49c6c5: mov        cl, byte ptr [eax]
49c6c7: mov        al, cl
49c6c9: mov        dword ptr [esi], edx
49c6cb: mov        byte ptr [ebp - 6], cl
49c6ce: cmp        dword ptr [ebp - 0xc], edi
49c6d1: jne        0x49c6f0
49c6d3: cmp        cl, 0x30
49c6d6: jne        0x49c6f0
49c6d8: mov        eax, dword ptr [ebp - 0x10]
49c6db: mov        ch, 1
49c6dd: mov        cl, byte ptr [edx]
49c6df: dec        eax
49c6e0: inc        edx
49c6e1: mov        byte ptr [ebp - 6], cl
49c6e4: mov        dword ptr [esi], edx
49c6e6: cmp        cl, 0x30
49c6e9: je         0x49c6dd
49c6eb: mov        dword ptr [ebp - 0x10], eax
49c6ee: mov        al, cl
49c6f0: cmp        byte ptr [ebp - 1], 0
49c6f4: mov        dl, al
49c6f6: push       9
49c6f8: pop        edi
49c6f9: push       0xf
49c6fb: pop        ebx
49c6fc: cmovne     edi, ebx
49c6ff: mov        ebx, dword ptr [ebp - 0xc]
49c702: cmp        al, 0x30
49c704: jl         0x49c713
49c706: cmp        dl, 0x39
49c709: jg         0x49c713
49c70b: movsx      eax, cl
49c70e: sub        eax, 0x30
49c711: jmp        0x49c736
49c713: mov        al, cl
49c715: sub        al, 0x61
49c717: cmp        al, 0x19
49c719: ja         0x49c723
49c71b: movsx      eax, cl
49c71e: sub        eax, 0x57
49c721: jmp        0x49c736
49c723: mov        al, cl
49c725: sub        al, 0x41
49c727: cmp        al, 0x19
49c729: ja         0x49c733
49c72b: movsx      eax, cl
49c72e: sub        eax, 0x37
49c731: jmp        0x49c736
... (1249 more instructions in this function)
```

## Function #5 @ `0x4a7fa0` — 1713 insns, 4444 B

```asm
4a7fa0: cmp        dword ptr [0x4d58b0], 0
4a7fa7: jne        0x4a7fb3
4a7fa9: mov        dword ptr [0x4d58b0], 0x4000
4a7fb3: xor        eax, eax
4a7fb5: ret        
4a7fb6: mov        edi, edi
4a7fb8: push       ebp
4a7fb9: mov        ebp, esp
4a7fbb: sub        esp, 0x210
4a7fc1: mov        eax, dword ptr [0x4d2340]
4a7fc6: xor        eax, ebp
4a7fc8: mov        dword ptr [ebp - 4], eax
4a7fcb: push       edi
4a7fcc: push       0x20a
4a7fd1: xor        edi, edi
4a7fd3: lea        eax, [ebp - 0x210]
4a7fd9: push       edi
4a7fda: push       eax
4a7fdb: call       0x485ca0
4a7fe0: add        esp, 0xc
4a7fe3: lea        eax, [ebp - 0x210]
4a7fe9: push       eax
4a7fea: push       0x105
4a7fef: call       dword ptr [0x4cbfc8]  ; KERNEL32.dll!GetCurrentDirectoryW
4a7ff5: cmp        eax, 0x104
4a7ffa: ja         0x4a800b
4a7ffc: lea        eax, [ebp - 0x210]
4a8002: push       eax
4a8003: call       0x4a805a
4a8008: pop        ecx
4a8009: jmp        0x4a804d
4a800b: push       ebx
4a800c: push       esi
4a800d: lea        ebx, [eax + 1]
4a8010: push       2
4a8012: push       ebx
4a8013: call       0x4a08f0
4a8018: mov        esi, eax
4a801a: pop        ecx
4a801b: pop        ecx
4a801c: test       esi, esi
4a801e: je         0x4a802c
4a8020: push       esi
4a8021: push       ebx
4a8022: call       dword ptr [0x4cbfc8]  ; KERNEL32.dll!GetCurrentDirectoryW
4a8028: test       eax, eax
4a802a: jne        0x4a8039
4a802c: call       0x49499c
4a8031: mov        dword ptr [eax], 0xc
4a8037: jmp        0x4a8042
4a8039: push       esi
4a803a: call       0x4a805a
4a803f: pop        ecx
4a8040: mov        edi, eax
4a8042: push       esi
4a8043: call       0x49ec90
4a8048: pop        ecx
4a8049: pop        esi
4a804a: mov        eax, edi
4a804c: pop        ebx
4a804d: mov        ecx, dword ptr [ebp - 4]
4a8050: xor        ecx, ebp
4a8052: pop        edi
4a8053: call       0x44c771
4a8058: leave      
4a8059: ret        
4a805a: mov        edi, edi
4a805c: push       ebp
4a805d: mov        ebp, esp
4a805f: mov        eax, dword ptr [ebp + 8]
4a8062: movzx      ecx, word ptr [eax]
4a8065: test       cx, cx
4a8068: je         0x4a8084
4a806a: cmp        word ptr [eax + 2], 0x3a
4a806f: jne        0x4a8084
4a8071: mov        edx, ecx
4a8073: lea        ecx, [edx - 0x61]
4a8076: cmp        ecx, 0x19
4a8079: lea        eax, [edx - 0x20]
4a807c: cmova      eax, edx
4a807f: sub        eax, 0x40
4a8082: pop        ebp
4a8083: ret        
4a8084: xor        eax, eax
4a8086: pop        ebp
4a8087: ret        
4a8088: mov        edi, edi
4a808a: push       ebp
4a808b: mov        ebp, esp
4a808d: push       0
4a808f: push       0
4a8091: push       1
4a8093: push       dword ptr [ebp + 0x10]
4a8096: push       dword ptr [ebp + 0xc]
4a8099: push       dword ptr [ebp + 8]
4a809c: call       0x4a80c7
4a80a1: add        esp, 0x18
4a80a4: pop        ebp
4a80a5: ret        
4a80a6: mov        edi, edi
4a80a8: push       ebp
4a80a9: mov        ebp, esp
4a80ab: push       dword ptr [ebp + 0xc]
4a80ae: call       0x49b3e0
4a80b3: pop        ecx
4a80b4: mov        ecx, dword ptr [ebp + 8]
4a80b7: mov        edx, eax
4a80b9: xor        eax, eax
4a80bb: test       edx, edx
4a80bd: push       0xc
4a80bf: mov        dword ptr [ecx], edx
4a80c1: pop        ecx
4a80c2: cmove      eax, ecx
4a80c5: pop        ebp
4a80c6: ret        
4a80c7: mov        edi, edi
4a80c9: push       ebp
4a80ca: mov        ebp, esp
4a80cc: mov        ecx, dword ptr [ebp + 0xc]
4a80cf: sub        esp, 0x18
4a80d2: push       esi
4a80d3: test       ecx, ecx
4a80d5: je         0x4a8146
4a80d7: xor        edx, edx
4a80d9: cmp        word ptr [ecx], dx
4a80dc: je         0x4a8146
4a80de: mov        esi, dword ptr [ebp + 8]
4a80e1: mov        dword ptr [ebp - 8], edx
4a80e4: mov        byte ptr [ebp - 4], dl
4a80e7: test       esi, esi
4a80e9: je         0x4a8111
4a80eb: mov        eax, dword ptr [ebp + 0x10]
4a80ee: mov        dword ptr [ebp - 0x14], eax
4a80f1: mov        dword ptr [ebp - 0xc], eax
4a80f4: lea        eax, [ebp - 0x18]
4a80f7: push       eax
4a80f8: push       ecx
4a80f9: mov        dword ptr [ebp - 0x18], esi
4a80fc: mov        dword ptr [ebp - 0x10], esi
4a80ff: call       0x4a8160
4a8104: pop        ecx
4a8105: pop        ecx
4a8106: xor        ecx, ecx
4a8108: test       eax, eax
4a810a: cmove      ecx, esi
4a810d: mov        eax, ecx
4a810f: jmp        0x4a815d
4a8111: lea        eax, [ebp - 0x18]
4a8114: mov        dword ptr [ebp - 0x18], edx
4a8117: push       eax
4a8118: push       ecx
4a8119: mov        dword ptr [ebp - 0x14], edx
4a811c: mov        dword ptr [ebp - 0x10], edx
4a811f: mov        dword ptr [ebp - 0xc], edx
4a8122: call       0x4a8230
4a8127: pop        ecx
4a8128: pop        ecx
4a8129: lea        ecx, [ebp - 0x18]
4a812c: call       0x4a817a
4a8131: cmp        byte ptr [ebp - 4], 0
4a8135: mov        esi, eax
4a8137: je         0x4a8142
4a8139: push       dword ptr [ebp - 0x10]
4a813c: call       0x49a370
4a8141: pop        ecx
4a8142: mov        eax, esi
4a8144: jmp        0x4a815d
4a8146: mov        eax, 0x7fffffff
4a814b: cmp        dword ptr [ebp + 0x10], eax
4a814e: cmovb      eax, dword ptr [ebp + 0x10]
4a8152: push       eax
4a8153: push       dword ptr [ebp + 8]
4a8156: call       0x4ac9ad
4a815b: pop        ecx
4a815c: pop        ecx
4a815d: pop        esi
4a815e: leave      
4a815f: ret        
4a8160: mov        edi, edi
4a8162: push       ebp
4a8163: mov        ebp, esp
4a8165: push       ecx
4a8166: mov        eax, dword ptr [ebp + 8]
4a8169: mov        ecx, dword ptr [ebp + 0xc]
4a816c: mov        dword ptr [ebp - 4], eax
4a816f: lea        eax, [ebp - 4]
4a8172: push       eax
4a8173: call       0x4a824a
4a8178: leave      
4a8179: ret        
4a817a: mov        edi, edi
4a817c: push       ebp
4a817d: mov        ebp, esp
4a817f: push       ecx
4a8180: push       esi
4a8181: mov        esi, ecx
4a8183: push       edi
4a8184: mov        edi, dword ptr [esi + 8]
4a8187: test       edi, edi
4a8189: je         0x4a81d1
4a818b: mov        eax, dword ptr [esi + 0x10]
4a818e: test       eax, eax
4a8190: je         0x4a81d1
4a8192: and        dword ptr [ebp - 4], 0
4a8196: cmp        byte ptr [esi + 0x14], 0
4a819a: jne        0x4a81be
4a819c: add        eax, eax
4a819e: push       esi
4a819f: push       eax
4a81a0: lea        eax, [ebp - 4]
4a81a3: push       eax
4a81a4: call       0x4a80a6
4a81a9: push       dword ptr [esi + 0xc]
4a81ac: mov        edi, dword ptr [ebp - 4]
4a81af: push       dword ptr [esi + 8]
4a81b2: push       dword ptr [esi + 0x10]
4a81b5: push       edi
4a81b6: call       0x48d908
4a81bb: add        esp, 0x1c
4a81be: mov        ecx, dword ptr [esi]
4a81c0: mov        eax, edi
4a81c2: and        dword ptr [esi + 0x10], 0
4a81c6: mov        dword ptr [esi + 8], ecx
4a81c9: mov        ecx, dword ptr [esi + 4]
4a81cc: mov        dword ptr [esi + 0xc], ecx
4a81cf: jmp        0x4a81d3
4a81d1: xor        eax, eax
4a81d3: pop        edi
4a81d4: pop        esi
4a81d5: leave      
4a81d6: ret        
4a81d7: mov        edi, edi
4a81d9: push       ebp
4a81da: mov        ebp, esp
4a81dc: push       esi
4a81dd: push       edi
4a81de: mov        esi, ecx
4a81e0: call       0x4a8216
4a81e5: mov        edi, dword ptr [ebp + 8]
4a81e8: push       esi
4a81e9: lea        eax, [edi + edi]
4a81ec: push       eax
4a81ed: lea        eax, [esi + 8]
4a81f0: push       eax
4a81f1: call       0x4a80a6
4a81f6: add        esp, 0xc
4a81f9: test       eax, eax
4a81fb: je         0x4a8207
4a81fd: and        dword ptr [esi + 0xc], 0
4a8201: mov        byte ptr [esi + 0x14], 0
4a8205: jmp        0x4a8210
4a8207: mov        byte ptr [esi + 0x14], 1
4a820b: xor        eax, eax
4a820d: mov        dword ptr [esi + 0xc], edi
4a8210: pop        edi
4a8211: pop        esi
4a8212: pop        ebp
4a8213: ret        4
4a8216: mov        edi, edi
4a8218: push       esi
4a8219: mov        esi, ecx
4a821b: cmp        byte ptr [esi + 0x14], 0
4a821f: je         0x4a822e
4a8221: push       dword ptr [esi + 8]
4a8224: call       0x49a370
4a8229: pop        ecx
4a822a: mov        byte ptr [esi + 0x14], 0
4a822e: pop        esi
4a822f: ret        
4a8230: mov        edi, edi
4a8232: push       ebp
4a8233: mov        ebp, esp
4a8235: push       ecx
4a8236: mov        eax, dword ptr [ebp + 8]
4a8239: mov        ecx, dword ptr [ebp + 0xc]
4a823c: mov        dword ptr [ebp - 4], eax
4a823f: lea        eax, [ebp - 4]
4a8242: push       eax
4a8243: call       0x4a82b0
4a8248: leave      
4a8249: ret        
4a824a: mov        edi, edi
4a824c: push       ebp
4a824d: mov        ebp, esp
4a824f: push       esi
4a8250: push       edi
4a8251: mov        edi, dword ptr [ebp + 8]
4a8254: mov        esi, ecx
4a8256: push       0
4a8258: push       dword ptr [esi + 8]
4a825b: push       dword ptr [esi + 0xc]
4a825e: push       dword ptr [edi]
4a8260: call       dword ptr [0x4cc004]  ; KERNEL32.dll!GetFullPathNameW
4a8266: test       eax, eax
4a8268: jne        0x4a8280
4a826a: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4a8270: push       eax
4a8271: call       0x4949c6
4a8276: pop        ecx
4a8277: call       0x49499c
4a827c: mov        eax, dword ptr [eax]
4a827e: jmp        0x4a82aa
4a8280: cmp        eax, dword ptr [esi + 0xc]
4a8283: jbe        0x4a82a5
4a8285: inc        eax
4a8286: mov        ecx, esi
4a8288: push       eax
4a8289: call       0x4867db
4a828e: test       eax, eax
4a8290: jne        0x4a82aa
4a8292: push       eax
4a8293: push       dword ptr [esi + 8]
4a8296: push       dword ptr [esi + 0xc]
4a8299: push       dword ptr [edi]
4a829b: call       dword ptr [0x4cc004]  ; KERNEL32.dll!GetFullPathNameW
4a82a1: test       eax, eax
4a82a3: je         0x4a826a
4a82a5: mov        dword ptr [esi + 0x10], eax
4a82a8: xor        eax, eax
4a82aa: pop        edi
4a82ab: pop        esi
4a82ac: pop        ebp
4a82ad: ret        4
4a82b0: mov        edi, edi
4a82b2: push       ebp
4a82b3: mov        ebp, esp
4a82b5: push       esi
4a82b6: push       edi
4a82b7: mov        edi, dword ptr [ebp + 8]
4a82ba: mov        esi, ecx
4a82bc: push       0
4a82be: push       dword ptr [esi + 8]
4a82c1: push       dword ptr [esi + 0xc]
4a82c4: push       dword ptr [edi]
4a82c6: call       dword ptr [0x4cc004]  ; KERNEL32.dll!GetFullPathNameW
4a82cc: test       eax, eax
4a82ce: jne        0x4a82e6
4a82d0: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4a82d6: push       eax
4a82d7: call       0x4949c6
4a82dc: pop        ecx
4a82dd: call       0x49499c
4a82e2: mov        eax, dword ptr [eax]
4a82e4: jmp        0x4a8310
4a82e6: cmp        eax, dword ptr [esi + 0xc]
4a82e9: jbe        0x4a830b
4a82eb: inc        eax
4a82ec: mov        ecx, esi
4a82ee: push       eax
4a82ef: call       0x4a81d7
4a82f4: test       eax, eax
4a82f6: jne        0x4a8310
4a82f8: push       eax
4a82f9: push       dword ptr [esi + 8]
4a82fc: push       dword ptr [esi + 0xc]
4a82ff: push       dword ptr [edi]
4a8301: call       dword ptr [0x4cc004]  ; KERNEL32.dll!GetFullPathNameW
4a8307: test       eax, eax
4a8309: je         0x4a82d0
4a830b: mov        dword ptr [esi + 0x10], eax
4a830e: xor        eax, eax
4a8310: pop        edi
4a8311: pop        esi
4a8312: pop        ebp
4a8313: ret        4
4a8316: push       ebp
4a8317: mov        ebp, esp
4a8319: push       esi
4a831a: push       edi
4a831b: mov        di, word ptr [ebp + 0xc]
4a831f: xor        esi, esi
4a8321: cmp        dword ptr [0x4d4f64], 2
4a8328: movzx      edx, di
4a832b: jge        0x4a8357
4a832d: mov        ecx, dword ptr [ebp + 8]
4a8330: mov        esi, ecx
4a8332: mov        ax, word ptr [ecx]
4a8335: add        ecx, 2
4a8338: test       ax, ax
4a833b: jne        0x4a8332
4a833d: sub        ecx, 2
4a8340: cmp        ecx, esi
4a8342: je         0x4a834d
4a8344: cmp        word ptr [ecx], di
4a8347: jne        0x4a833d
4a8349: mov        eax, ecx
4a834b: jmp        0x4a83b4
4a834d: xor        eax, eax
4a834f: cmp        word ptr [ecx], dx
4a8352: cmove      eax, ecx
4a8355: jmp        0x4a83b4
4a8357: mov        edx, dword ptr [ebp + 8]
4a835a: jmp        0x4a836d
4a835c: movzx      eax, word ptr [edx]
4a835f: cmp        ax, di
4a8362: cmove      esi, edx
4a8365: test       ax, ax
4a8368: je         0x4a83b2
4a836a: add        edx, 2
4a836d: lea        eax, [edx + 1]
4a8370: test       al, 0xe
4a8372: jne        0x4a835c
4a8374: xor        eax, eax
4a8376: cmp        ax, di
4a8379: jne        0x4a8399
4a837b: mov        eax, 0xffff0001
4a8380: movd       xmm1, eax
4a8384: jmp        0x4a8389
4a8386: add        edx, 0x10
4a8389: movups     xmm0, xmmword ptr [edx]
4a838c: pcmpistri  xmm1, xmm0, 0x15
4a8392: jne        0x4a8386
4a8394: lea        eax, [edx + ecx*2]
4a8397: jmp        0x4a83b4
4a8399: movzx      eax, di
4a839c: movd       xmm0, eax
4a83a0: pcmpistri  xmm0, xmmword ptr [edx], 0x41
4a83a6: jae        0x4a83ab
4a83a8: lea        esi, [edx + ecx*2]
4a83ab: je         0x4a83b2
4a83ad: add        edx, 0x10
4a83b0: jmp        0x4a83a0
4a83b2: mov        eax, esi
4a83b4: pop        edi
4a83b5: pop        esi
4a83b6: pop        ebp
4a83b7: ret        
4a83b8: mov        edi, edi
4a83ba: push       ebp
4a83bb: mov        ebp, esp
4a83bd: pop        ebp
4a83be: jmp        0x4a8409
4a83c3: mov        edi, edi
4a83c5: push       ebp
4a83c6: mov        ebp, esp
4a83c8: cmp        dword ptr [ebp + 0x10], 0
4a83cc: push       edi
4a83cd: jle        0x4a8404
4a83cf: mov        edi, dword ptr [ebp + 0xc]
4a83d2: mov        eax, dword ptr [edi*4 + 0x4b89cc]
4a83d9: sub        eax, dword ptr [edi*4 + 0x4b89c8]
4a83e0: cmp        dword ptr [ebp + 0x10], eax
4a83e3: jle        0x4a8400
4a83e5: push       dword ptr [ebp + 8]
4a83e8: call       0x4869cb
4a83ed: pop        ecx
4a83ee: test       al, al
4a83f0: je         0x4a8404
4a83f2: cmp        edi, 1
4a83f5: jne        0x4a8404
4a83f7: cmp        dword ptr [ebp + 0x10], 0x1d
4a83fb: setle      al
4a83fe: jmp        0x4a8406
4a8400: mov        al, 1
4a8402: jmp        0x4a8406
4a8404: xor        al, al
4a8406: pop        edi
4a8407: pop        ebp
4a8408: ret        
4a8409: mov        edi, edi
4a840b: push       ebp
4a840c: mov        ebp, esp
4a840e: sub        esp, 0x44
4a8411: mov        eax, dword ptr [0x4d2340]
4a8416: xor        eax, ebp
4a8418: mov        dword ptr [ebp - 4], eax
4a841b: push       ebx
4a841c: mov        ebx, dword ptr [ebp + 0xc]
4a841f: push       esi
4a8420: push       edi
4a8421: mov        edi, dword ptr [ebp + 8]
4a8424: add        edi, 0xfffff894
4a842a: cmp        edi, 0x46
4a842d: jl         0x4a85ac
4a8433: cmp        edi, 0x44d
4a8439: ja         0x4a85ac
4a843f: lea        eax, [ebx - 1]
4a8442: cmp        eax, 0xb
4a8445: ja         0x4a85ac
4a844b: push       dword ptr [ebp + 0x10]
4a844e: push       eax
4a844f: push       edi
4a8450: call       0x4a83c3
4a8455: add        esp, 0xc
4a8458: test       al, al
4a845a: je         0x4a85ac
4a8460: cmp        dword ptr [ebp + 0x14], 0x17
4a8464: ja         0x4a85ac
4a846a: cmp        dword ptr [ebp + 0x18], 0x3b
4a846e: ja         0x4a85ac
4a8474: cmp        dword ptr [ebp + 0x1c], 0x3b
4a8478: ja         0x4a85ac
4a847e: mov        esi, dword ptr [ebx*4 + 0x4b89c4]
4a8485: add        esi, dword ptr [ebp + 0x10]
4a8488: push       edi
4a8489: call       0x4869cb
4a848e: pop        ecx
4a848f: test       al, al
4a8491: je         0x4a8499
4a8493: cmp        ebx, 2
... (1213 more instructions in this function)
```

## Function #6 @ `0x48d9b0` — 1667 insns, 5000 B

```asm
48d9b0: mov        edi, edi
48d9b2: push       ebp
48d9b3: mov        ebp, esp
48d9b5: sub        esp, 0x228
48d9bb: push       ebx
48d9bc: mov        ebx, dword ptr [ebp + 8]
48d9bf: push       esi
48d9c0: push       edi
48d9c1: mov        esi, dword ptr [ebx]
48d9c3: test       esi, esi
48d9c5: je         0x48de7c
48d9cb: mov        eax, dword ptr [ebp + 0xc]
48d9ce: mov        edi, dword ptr [eax]
48d9d0: mov        dword ptr [ebp - 0x28], edi
48d9d3: test       edi, edi
48d9d5: je         0x48de7c
48d9db: lea        ecx, [esi - 1]
48d9de: mov        dword ptr [ebp - 8], ecx
48d9e1: add        edi, -1
48d9e4: jne        0x48db1e
48d9ea: mov        edx, dword ptr [eax + 4]
48d9ed: mov        dword ptr [ebp - 0x2c], edx
48d9f0: cmp        edx, 1
48d9f3: jne        0x48da24
48d9f5: mov        esi, dword ptr [ebx + 4]
48d9f8: lea        eax, [ebp - 0x224]
48d9fe: push       edi
48d9ff: push       eax
48da00: lea        ecx, [ebx + 4]
48da03: mov        dword ptr [ebp - 0x228], edi
48da09: push       0x1cc
48da0e: push       ecx
48da0f: mov        dword ptr [ebx], edi
48da11: call       0x48d908
48da16: add        esp, 0x10
48da19: mov        eax, esi
48da1b: xor        edx, edx
48da1d: pop        edi
48da1e: pop        esi
48da1f: pop        ebx
48da20: mov        esp, ebp
48da22: pop        ebp
48da23: ret        
48da24: test       ecx, ecx
48da26: jne        0x48da68
48da28: mov        esi, dword ptr [ebx + 4]
48da2b: lea        eax, [ebp - 0x224]
48da31: push       ecx
48da32: push       eax
48da33: lea        edi, [ebx + 4]
48da36: mov        dword ptr [ebp - 0x228], ecx
48da3c: push       0x1cc
48da41: push       edi
48da42: mov        dword ptr [ebx], ecx
48da44: call       0x48d908
48da49: xor        edx, edx
48da4b: mov        eax, esi
48da4d: div        dword ptr [ebp - 0x2c]
48da50: add        esp, 0x10
48da53: xor        ecx, ecx
48da55: cmp        ecx, edx
48da57: mov        dword ptr [edi], edx
48da59: sbb        ecx, ecx
48da5b: pop        edi
48da5c: neg        ecx
48da5e: xor        edx, edx
48da60: pop        esi
48da61: mov        dword ptr [ebx], ecx
48da63: pop        ebx
48da64: mov        esp, ebp
48da66: pop        ebp
48da67: ret        
48da68: xorps      xmm0, xmm0
48da6b: movlpd     qword ptr [ebp - 0x10], xmm0
48da70: mov        eax, dword ptr [ebp - 0x10]
48da73: movlpd     qword ptr [ebp - 0x54], xmm0
48da78: mov        edi, dword ptr [ebp - 0x54]
48da7b: mov        dword ptr [ebp - 4], eax
48da7e: cmp        ecx, -1
48da81: je         0x48dac6
48da83: inc        ecx
48da84: lea        ecx, [ebx + ecx*4]
48da87: mov        dword ptr [ebp - 8], ecx
48da8a: nop        word ptr [eax + eax]
48da90: push       ebx
48da91: push       0
48da93: push       edx
48da94: xor        eax, eax
48da96: or         eax, dword ptr [ecx]
48da98: push       edi
48da99: push       eax
48da9a: call       0x46a070
48da9f: mov        dword ptr [ebp - 0x28], ebx
48daa2: pop        ebx
48daa3: nop        
48daa4: mov        ebx, dword ptr [ebp - 4]
48daa7: xor        edx, edx
48daa9: add        edx, eax
48daab: mov        edi, ecx
48daad: mov        ecx, dword ptr [ebp - 8]
48dab0: adc        ebx, 0
48dab3: mov        dword ptr [ebp - 4], edx
48dab6: mov        edx, dword ptr [ebp - 0x2c]
48dab9: sub        ecx, 4
48dabc: mov        dword ptr [ebp - 8], ecx
48dabf: sub        esi, 1
48dac2: jne        0x48da90
48dac4: jmp        0x48dacf
48dac6: mov        eax, dword ptr [ebp - 0x50]
48dac9: mov        ebx, dword ptr [ebp - 0xc]
48dacc: mov        dword ptr [ebp - 0x28], eax
48dacf: mov        eax, dword ptr [ebp + 8]
48dad2: push       0
48dad4: mov        dword ptr [ebp - 0x228], 0
48dade: lea        esi, [eax + 4]
48dae1: mov        dword ptr [eax], 0
48dae7: lea        eax, [ebp - 0x224]
48daed: push       eax
48daee: push       0x1cc
48daf3: push       esi
48daf4: call       0x48d908
48daf9: mov        eax, dword ptr [ebp - 0x28]
48dafc: add        esp, 0x10
48daff: mov        edx, dword ptr [ebp + 8]
48db02: xor        ecx, ecx
48db04: cmp        ecx, eax
48db06: mov        dword ptr [esi], edi
48db08: sbb        ecx, ecx
48db0a: neg        ecx
48db0c: mov        dword ptr [edx + 8], eax
48db0f: mov        eax, dword ptr [ebp - 4]
48db12: inc        ecx
48db13: pop        edi
48db14: mov        dword ptr [edx], ecx
48db16: mov        edx, ebx
48db18: pop        esi
48db19: pop        ebx
48db1a: mov        esp, ebp
48db1c: pop        ebp
48db1d: ret        
48db1e: cmp        edi, ecx
48db20: ja         0x48de7c
48db26: mov        edx, ecx
48db28: mov        eax, ecx
48db2a: sub        edx, edi
48db2c: cmp        ecx, edx
48db2e: jl         0x48db55
48db30: mov        esi, dword ptr [ebp + 0xc]
48db33: inc        ecx
48db34: lea        esi, [esi + edi*4]
48db37: lea        ecx, [ebx + ecx*4]
48db3a: add        esi, 4
48db3d: nop        dword ptr [eax]
48db40: mov        edi, dword ptr [esi]
48db42: cmp        edi, dword ptr [ecx]
48db44: jne        0x48db53
48db46: dec        eax
48db47: sub        esi, 4
48db4a: sub        ecx, 4
48db4d: cmp        eax, edx
48db4f: jge        0x48db40
48db51: jmp        0x48db55
48db53: jae        0x48db56
48db55: inc        edx
48db56: test       edx, edx
48db58: je         0x48de7c
48db5e: mov        esi, dword ptr [ebp - 0x28]
48db61: mov        edi, dword ptr [ebp + 0xc]
48db64: mov        eax, dword ptr [edi + esi*4 - 4]
48db68: mov        ebx, dword ptr [edi + esi*4]
48db6b: mov        dword ptr [ebp - 4], eax
48db6e: bsr        eax, ebx
48db71: mov        dword ptr [ebp - 0x38], ebx
48db74: je         0x48db7f
48db76: mov        ecx, 0x1f
48db7b: sub        ecx, eax
48db7d: jmp        0x48db84
48db7f: mov        ecx, 0x20
48db84: mov        eax, 0x20
48db89: mov        dword ptr [ebp - 0x30], ecx
48db8c: sub        eax, ecx
48db8e: mov        dword ptr [ebp - 0x34], eax
48db91: test       ecx, ecx
48db93: je         0x48dbc2
48db95: mov        eax, dword ptr [ebp - 4]
48db98: mov        ecx, dword ptr [ebp - 0x34]
48db9b: shr        eax, cl
48db9d: mov        ecx, dword ptr [ebp - 0x30]
48dba0: shl        ebx, cl
48dba2: or         ebx, eax
48dba4: mov        dword ptr [ebp - 0x38], ebx
48dba7: mov        ebx, dword ptr [ebp - 4]
48dbaa: shl        ebx, cl
48dbac: mov        dword ptr [ebp - 4], ebx
48dbaf: cmp        esi, 2
48dbb2: jbe        0x48dbc2
48dbb4: mov        eax, dword ptr [edi + esi*4 - 8]
48dbb8: mov        ecx, dword ptr [ebp - 0x34]
48dbbb: shr        eax, cl
48dbbd: or         ebx, eax
48dbbf: mov        dword ptr [ebp - 4], ebx
48dbc2: lea        ebx, [edx - 1]
48dbc5: xorps      xmm0, xmm0
48dbc8: movlpd     qword ptr [ebp - 0x10], xmm0
48dbcd: mov        dword ptr [ebp - 0x50], ebx
48dbd0: test       ebx, ebx
48dbd2: js         0x48de36
48dbd8: mov        eax, dword ptr [ebp + 8]
48dbdb: lea        edx, [ebx + esi]
48dbde: mov        dword ptr [ebp - 0x40], edx
48dbe1: lea        ecx, [eax + 4]
48dbe4: lea        ecx, [ecx + ebx*4]
48dbe7: mov        dword ptr [ebp - 0x44], ecx
48dbea: lea        ecx, [eax - 4]
48dbed: mov        eax, dword ptr [ebp - 0x10]
48dbf0: lea        ecx, [ecx + edx*4]
48dbf3: mov        dword ptr [ebp - 0x2c], ecx
48dbf6: mov        dword ptr [ebp - 0x58], eax
48dbf9: nop        dword ptr [eax]
48dc00: cmp        edx, dword ptr [ebp - 8]
48dc03: ja         0x48dc0a
48dc05: mov        edx, dword ptr [ecx + 8]
48dc08: jmp        0x48dc0c
48dc0a: xor        edx, edx
48dc0c: cmp        dword ptr [ebp - 0x30], 0
48dc10: mov        eax, dword ptr [ecx + 4]
48dc13: mov        ebx, dword ptr [ecx]
48dc15: mov        dword ptr [ebp - 0x1c], 0
48dc1c: mov        dword ptr [ebp - 0x48], edx
48dc1f: mov        dword ptr [ebp - 0x18], eax
48dc22: mov        dword ptr [ebp - 0x1c], edx
48dc25: mov        dword ptr [ebp - 0x24], ebx
48dc28: jbe        0x48dc66
48dc2a: mov        ecx, dword ptr [ebp - 0x34]
48dc2d: mov        edi, ebx
48dc2f: shr        edi, cl
48dc31: xor        esi, esi
48dc33: mov        ecx, dword ptr [ebp - 0x30]
48dc36: call       0x4a3300
48dc3b: mov        ecx, dword ptr [ebp - 0x30]
48dc3e: or         eax, edi
48dc40: or         edx, esi
48dc42: shl        ebx, cl
48dc44: cmp        dword ptr [ebp - 0x40], 3
48dc48: mov        dword ptr [ebp - 0x18], eax
48dc4b: mov        dword ptr [ebp - 0x1c], edx
48dc4e: mov        dword ptr [ebp - 0x24], ebx
48dc51: jb         0x48dc66
48dc53: mov        eax, dword ptr [ebp - 0x2c]
48dc56: mov        ecx, dword ptr [ebp - 0x34]
48dc59: mov        eax, dword ptr [eax - 4]
48dc5c: shr        eax, cl
48dc5e: or         ebx, eax
48dc60: mov        eax, dword ptr [ebp - 0x18]
48dc63: mov        dword ptr [ebp - 0x24], ebx
48dc66: mov        esi, dword ptr [ebp - 0x38]
48dc69: push       0
48dc6b: push       esi
48dc6c: push       edx
48dc6d: push       eax
48dc6e: call       0x44c8f0
48dc73: push       0
48dc75: push       esi
48dc76: push       dword ptr [ebp - 0x1c]
48dc79: mov        ebx, eax
48dc7b: mov        dword ptr [ebp - 0x14], edx
48dc7e: push       dword ptr [ebp - 0x18]
48dc81: mov        dword ptr [ebp - 0x3c], ebx
48dc84: mov        dword ptr [ebp - 0x10], ebx
48dc87: mov        dword ptr [ebp - 0xc], edx
48dc8a: call       0x47d100
48dc8f: mov        edi, eax
48dc91: xor        esi, esi
48dc93: mov        eax, dword ptr [ebp - 0x14]
48dc96: mov        dword ptr [ebp - 0x18], esi
48dc99: test       eax, eax
48dc9b: jne        0x48dca2
48dc9d: cmp        ebx, -1
48dca0: jbe        0x48dccc
48dca2: push       0
48dca4: push       dword ptr [ebp - 0x38]
48dca7: add        ebx, 1
48dcaa: adc        eax, -1
48dcad: push       eax
48dcae: push       ebx
48dcaf: call       0x47d2a0
48dcb4: add        edi, eax
48dcb6: adc        esi, edx
48dcb8: or         ebx, 0xffffffff
48dcbb: xor        eax, eax
48dcbd: mov        dword ptr [ebp - 0x18], esi
48dcc0: mov        dword ptr [ebp - 0x3c], ebx
48dcc3: mov        dword ptr [ebp - 0x10], ebx
48dcc6: mov        dword ptr [ebp - 0x14], eax
48dcc9: mov        dword ptr [ebp - 0xc], eax
48dccc: test       esi, esi
48dcce: ja         0x48dd20
48dcd0: jb         0x48dcd7
48dcd2: cmp        edi, -1
48dcd5: ja         0x48dd20
48dcd7: push       eax
48dcd8: push       ebx
48dcd9: xor        ecx, ecx
48dcdb: mov        esi, edi
48dcdd: or         ecx, dword ptr [ebp - 0x24]
48dce0: push       0
48dce2: push       dword ptr [ebp - 4]
48dce5: mov        dword ptr [ebp - 0x1c], ecx
48dce8: call       0x47d2a0
48dced: cmp        edx, esi
48dcef: jb         0x48dd1a
48dcf1: ja         0x48dcf8
48dcf3: cmp        eax, dword ptr [ebp - 0x1c]
48dcf6: jbe        0x48dd1a
48dcf8: mov        eax, dword ptr [ebp - 0x14]
48dcfb: add        ebx, -1
48dcfe: mov        dword ptr [ebp - 0x10], ebx
48dd01: adc        eax, -1
48dd04: add        edi, dword ptr [ebp - 0x38]
48dd07: mov        dword ptr [ebp - 0x14], eax
48dd0a: adc        dword ptr [ebp - 0x18], 0
48dd0e: mov        dword ptr [ebp - 0xc], eax
48dd11: jne        0x48dd1d
48dd13: cmp        edi, -1
48dd16: jbe        0x48dcd7
48dd18: jmp        0x48dd1d
48dd1a: mov        eax, dword ptr [ebp - 0x14]
48dd1d: mov        dword ptr [ebp - 0x3c], ebx
48dd20: test       eax, eax
48dd22: jne        0x48dd2c
48dd24: test       ebx, ebx
48dd26: je         0x48de02
48dd2c: mov        ecx, dword ptr [ebp - 0x28]
48dd2f: xorps      xmm0, xmm0
48dd32: mov        eax, dword ptr [ebp + 0xc]
48dd35: movlpd     qword ptr [ebp - 0x20], xmm0
48dd3a: mov        esi, dword ptr [ebp - 0x1c]
48dd3d: mov        edi, dword ptr [ebp - 0x20]
48dd40: test       ecx, ecx
48dd42: je         0x48dd99
48dd44: mov        ebx, dword ptr [ebp - 0x44]
48dd47: add        eax, 4
48dd4a: mov        dword ptr [ebp - 8], eax
48dd4d: mov        dword ptr [ebp - 0x24], ecx
48dd50: mov        eax, dword ptr [eax]
48dd52: mov        dword ptr [ebp - 0x1c], eax
48dd55: mov        eax, dword ptr [ebp - 0xc]
48dd58: mul        dword ptr [ebp - 0x1c]
48dd5b: mov        ecx, eax
48dd5d: mov        eax, dword ptr [ebp - 0x10]
48dd60: mul        dword ptr [ebp - 0x1c]
48dd63: add        edx, ecx
48dd65: add        edi, eax
48dd67: mov        eax, dword ptr [ebx]
48dd69: mov        ecx, edi
48dd6b: adc        esi, edx
48dd6d: mov        edi, esi
48dd6f: xor        esi, esi
48dd71: cmp        eax, ecx
48dd73: jae        0x48dd7a
48dd75: add        edi, 1
48dd78: adc        esi, esi
48dd7a: sub        eax, ecx
48dd7c: mov        dword ptr [ebx], eax
48dd7e: add        ebx, 4
48dd81: mov        eax, dword ptr [ebp - 8]
48dd84: add        eax, 4
48dd87: sub        dword ptr [ebp - 0x24], 1
48dd8b: mov        dword ptr [ebp - 8], eax
48dd8e: jne        0x48dd50
48dd90: mov        eax, dword ptr [ebp + 0xc]
48dd93: mov        ebx, dword ptr [ebp - 0x3c]
48dd96: mov        ecx, dword ptr [ebp - 0x28]
48dd99: add        eax, 4
48dd9c: mov        dword ptr [ebp - 0x1c], eax
48dd9f: xor        eax, eax
48dda1: cmp        eax, esi
48dda3: ja         0x48ddf7
48dda5: jb         0x48ddac
48dda7: cmp        dword ptr [ebp - 0x48], edi
48ddaa: jae        0x48ddf7
48ddac: test       ecx, ecx
48ddae: je         0x48ddf4
48ddb0: mov        edx, dword ptr [ebp - 0x44]
48ddb3: xorps      xmm0, xmm0
48ddb6: mov        esi, dword ptr [ebp - 0x1c]
48ddb9: mov        edi, ecx
48ddbb: movlpd     qword ptr [ebp - 0x4c], xmm0
48ddc0: mov        ebx, dword ptr [ebp - 0x48]
48ddc3: mov        eax, dword ptr [ebp - 0x4c]
48ddc6: mov        dword ptr [ebp - 0x48], eax
48ddc9: nop        dword ptr [eax]
48ddd0: mov        ecx, dword ptr [edx]
48ddd2: lea        esi, [esi + 4]
48ddd5: xor        eax, eax
48ddd7: lea        edx, [edx + 4]
48ddda: add        ecx, dword ptr [esi - 4]
48dddd: adc        eax, eax
48dddf: add        ecx, dword ptr [ebp - 0x48]
48dde2: mov        dword ptr [edx - 4], ecx
48dde5: adc        eax, ebx
48dde7: xor        ebx, ebx
48dde9: mov        dword ptr [ebp - 0x48], eax
48ddec: sub        edi, 1
48ddef: jne        0x48ddd0
48ddf1: mov        ebx, dword ptr [ebp - 0x3c]
48ddf4: add        ebx, -1
48ddf7: mov        edx, dword ptr [ebp - 0x40]
48ddfa: lea        eax, [edx - 1]
48ddfd: mov        dword ptr [ebp - 8], eax
48de00: jmp        0x48de05
48de02: mov        edx, dword ptr [ebp - 0x40]
48de05: mov        esi, dword ptr [ebp - 0x58]
48de08: xor        eax, eax
48de0a: mov        ecx, dword ptr [ebp - 0x2c]
48de0d: add        eax, ebx
48de0f: mov        ebx, dword ptr [ebp - 0x50]
48de12: mov        edi, eax
48de14: adc        esi, 0
48de17: mov        dword ptr [ebp - 0x58], edi
48de1a: sub        dword ptr [ebp - 0x44], 4
48de1e: dec        ebx
48de1f: dec        edx
48de20: mov        dword ptr [ebp - 0x50], ebx
48de23: sub        ecx, 4
48de26: mov        dword ptr [ebp - 0x40], edx
48de29: mov        dword ptr [ebp - 0x2c], ecx
48de2c: test       ebx, ebx
48de2e: jns        0x48dc00
48de34: jmp        0x48de3c
48de36: mov        esi, dword ptr [ebp - 0xc]
48de39: mov        edi, dword ptr [ebp - 0x10]
48de3c: mov        ecx, dword ptr [ebp - 8]
48de3f: mov        ebx, dword ptr [ebp + 8]
48de42: inc        ecx
48de43: mov        eax, ecx
48de45: cmp        eax, dword ptr [ebx]
48de47: jae        0x48de5e
48de49: lea        edx, [ebx + 4]
48de4c: lea        edx, [edx + eax*4]
48de4f: nop        
48de50: mov        dword ptr [edx], 0
48de56: lea        edx, [edx + 4]
48de59: inc        eax
48de5a: cmp        eax, dword ptr [ebx]
48de5c: jb         0x48de50
48de5e: mov        dword ptr [ebx], ecx
48de60: test       ecx, ecx
48de62: je         0x48de71
48de64: cmp        dword ptr [ebx + ecx*4], 0
48de68: jne        0x48de71
48de6a: add        ecx, -1
48de6d: mov        dword ptr [ebx], ecx
48de6f: jne        0x48de64
48de71: mov        eax, edi
48de73: mov        edx, esi
48de75: pop        edi
48de76: pop        esi
48de77: pop        ebx
48de78: mov        esp, ebp
48de7a: pop        ebp
48de7b: ret        
48de7c: pop        edi
48de7d: pop        esi
48de7e: xor        eax, eax
48de80: xor        edx, edx
48de82: pop        ebx
48de83: mov        esp, ebp
48de85: pop        ebp
48de86: ret        
48de87: cmp        byte ptr [ecx + 4], 0
48de8b: je         0x48de90
48de8d: mov        eax, dword ptr [ecx]
48de8f: ret        
48de90: push       0
48de92: push       0x1db
48de97: push       0x4ca6d0
48de9c: push       0x4ca738
48dea1: push       0x4c8558
48dea6: call       0x495efa
48deab: int3       
48deac: cmp        byte ptr [ecx + 4], 0
48deb0: jne        0x48deb5
48deb2: mov        eax, dword ptr [ecx]
48deb4: ret        
48deb5: push       0
48deb7: push       0x1e1
48debc: push       0x4ca6d0
48dec1: push       0x4ca500
48dec6: push       0x4c8540
48decb: call       0x495efa
48ded0: int3       
48ded1: cmp        byte ptr [ecx + 4], 0
48ded5: je         0x48dee0
48ded7: or         eax, 0xffffffff
48deda: mov        edx, 0x1fffff
48dedf: ret        
48dee0: mov        eax, 0xffffff
48dee5: xor        edx, edx
48dee7: ret        
... (1167 more instructions in this function)
```

## Function #7 @ `0x475aa0` — 1663 insns, 5000 B

```asm
475aa0: push       ebp
475aa1: mov        ebp, esp
475aa3: push       esi
475aa4: mov        esi, ecx
475aa6: call       0x475a80
475aab: test       byte ptr [ebp + 8], 1
475aaf: je         0x475abb
475ab1: push       0xc
475ab3: push       esi
475ab4: call       0x44c724
475ab9: pop        ecx
475aba: pop        ecx
475abb: mov        eax, esi
475abd: pop        esi
475abe: pop        ebp
475abf: ret        4
475ac2: push       8
475ac4: mov        eax, 0x4ae91b
475ac9: call       0x46a73b
475ace: push       0
475ad0: lea        ecx, [ebp - 0x14]
475ad3: call       0x44cbde
475ad8: mov        esi, dword ptr [0x4d5070]
475ade: mov        ecx, 0x4d5014
475ae3: mov        dword ptr [ebp - 4], 0
475aea: mov        dword ptr [ebp - 0x10], esi
475aed: call       0x44dafc
475af2: mov        ecx, dword ptr [ebp + 8]
475af5: push       eax
475af6: call       0x44dabb
475afb: mov        edi, eax
475afd: test       edi, edi
475aff: jne        0x475b44
475b01: test       esi, esi
475b03: je         0x475b09
475b05: mov        edi, esi
475b07: jmp        0x475b44
475b09: push       dword ptr [ebp + 8]
475b0c: lea        eax, [ebp - 0x10]
475b0f: push       eax
475b10: call       0x475a06
475b15: pop        ecx
475b16: pop        ecx
475b17: cmp        eax, -1
475b1a: je         0x475b54
475b1c: mov        edi, dword ptr [ebp - 0x10]
475b1f: mov        dword ptr [ebp - 0x10], edi
475b22: push       edi
475b23: mov        byte ptr [ebp - 4], 1
475b27: call       0x44ce23
475b2c: mov        eax, dword ptr [edi]
475b2e: pop        ecx
475b2f: mov        esi, dword ptr [eax + 4]
475b32: mov        ecx, esi
475b34: call       dword ptr [0x4cb9d8]
475b3a: mov        ecx, edi
475b3c: call       esi
475b3e: mov        dword ptr [0x4d5070], edi
475b44: lea        ecx, [ebp - 0x14]
475b47: call       0x44cc0f
475b4c: mov        eax, edi
475b4e: call       0x46a7da
475b53: ret        
475b54: call       0x420e60
475b59: int3       
475b5a: push       8
475b5c: mov        eax, 0x4ae91b
475b61: call       0x46a73b
475b66: push       0
475b68: lea        ecx, [ebp - 0x14]
475b6b: call       0x44cbde
475b70: mov        esi, dword ptr [0x4d5074]
475b76: mov        ecx, 0x4d4a38
475b7b: mov        dword ptr [ebp - 4], 0
475b82: mov        dword ptr [ebp - 0x10], esi
475b85: call       0x44dafc
475b8a: mov        ecx, dword ptr [ebp + 8]
475b8d: push       eax
475b8e: call       0x44dabb
475b93: mov        edi, eax
475b95: test       edi, edi
475b97: jne        0x475bdc
475b99: test       esi, esi
475b9b: je         0x475ba1
475b9d: mov        edi, esi
475b9f: jmp        0x475bdc
475ba1: push       dword ptr [ebp + 8]
475ba4: lea        eax, [ebp - 0x10]
475ba7: push       eax
475ba8: call       0x46ba94
475bad: pop        ecx
475bae: pop        ecx
475baf: cmp        eax, -1
475bb2: je         0x475bec
475bb4: mov        edi, dword ptr [ebp - 0x10]
475bb7: mov        dword ptr [ebp - 0x10], edi
475bba: push       edi
475bbb: mov        byte ptr [ebp - 4], 1
475bbf: call       0x44ce23
475bc4: mov        eax, dword ptr [edi]
475bc6: pop        ecx
475bc7: mov        esi, dword ptr [eax + 4]
475bca: mov        ecx, esi
475bcc: call       dword ptr [0x4cb9d8]
475bd2: mov        ecx, edi
475bd4: call       esi
475bd6: mov        dword ptr [0x4d5074], edi
475bdc: lea        ecx, [ebp - 0x14]
475bdf: call       0x44cc0f
475be4: mov        eax, edi
475be6: call       0x46a7da
475beb: ret        
475bec: call       0x420e60
475bf1: int3       
475bf2: push       ebp
475bf3: mov        ebp, esp
475bf5: push       ecx
475bf6: push       ecx
475bf7: push       dword ptr [ebp + 0x18]
475bfa: lea        eax, [ebp - 8]
475bfd: push       dword ptr [ebp + 0x14]
475c00: push       dword ptr [ebp + 0x10]
475c03: push       dword ptr [ebp + 0xc]
475c06: push       eax
475c07: call       0x47899d
475c0c: add        esp, 0x14
475c0f: mov        ecx, dword ptr [eax]
475c11: mov        edx, dword ptr [eax + 4]
475c14: mov        eax, dword ptr [ebp + 8]
475c17: mov        dword ptr [eax], ecx
475c19: mov        dword ptr [eax + 4], edx
475c1c: leave      
475c1d: ret        
475c1e: push       0x48
475c20: mov        eax, 0x4aee77
475c25: call       0x46a7a4
475c2a: mov        ebx, dword ptr [ebp + 0x14]
475c2d: mov        esi, dword ptr [ebp + 8]
475c30: mov        eax, dword ptr [ebp + 0xc]
475c33: mov        edi, dword ptr [ebp + 0x10]
475c36: mov        cl, byte ptr [ebx]
475c38: mov        dword ptr [ebp - 0x48], esi
475c3b: mov        dword ptr [ebp - 0x4c], eax
475c3e: test       cl, cl
475c40: je         0x475c5c
475c42: mov        ch, cl
475c44: mov        edx, ebx
475c46: cmp        ch, cl
475c48: lea        eax, [edi + 1]
475c4b: cmovne     eax, edi
475c4e: inc        edx
475c4f: mov        edi, eax
475c51: mov        ch, byte ptr [edx]
475c53: test       ch, ch
475c55: jne        0x475c46
475c57: mov        dword ptr [ebp - 0x40], eax
475c5a: jmp        0x475c5f
475c5c: mov        dword ptr [ebp - 0x40], edi
475c5f: push       0
475c61: push       edi
475c62: lea        ecx, [ebp - 0x28]
475c65: call       0x44d43f
475c6a: xor        eax, eax
475c6c: inc        eax
475c6d: push       eax
475c6e: mov        dword ptr [ebp - 4], eax
475c71: call       0x44d132
475c76: mov        dword ptr [ebp - 0x50], eax
475c79: lea        eax, [ebp - 0x54]
475c7c: mov        byte ptr [ebp - 4], 2
475c80: push       eax
475c81: call       0x44dd6e
475c86: pop        ecx
475c87: pop        ecx
475c88: lea        ecx, [ebp - 0x54]
475c8b: mov        dword ptr [ebp - 0x3c], eax
475c8e: mov        byte ptr [ebp - 4], 0
475c92: call       0x44cc82
475c97: xor        edx, edx
475c99: mov        dword ptr [ebp - 0x44], 0xfffffffe
475ca0: xor        ecx, ecx
475ca2: xor        ah, ah
475ca4: inc        edx
475ca5: mov        byte ptr [ebp - 0x29], ah
475ca8: xor        edi, edi
475caa: mov        dword ptr [ebp - 0x38], ecx
475cad: mov        dword ptr [ebp - 0x30], edx
475cb0: cmp        dword ptr [ebp - 0x40], ecx
475cb3: jbe        0x475e34
475cb9: mov        al, byte ptr [ebx + edi]
475cbc: test       al, al
475cbe: je         0x475cce
475cc0: mov        ah, byte ptr [ebx]
475cc2: cmp        al, ah
475cc4: je         0x475cce
475cc6: inc        edi
475cc7: mov        al, byte ptr [ebx + edi]
475cca: test       al, al
475ccc: jne        0x475cc2
475cce: cmp        dword ptr [ebp - 0x14], 0xf
475cd2: lea        eax, [ebp - 0x28]
475cd5: cmova      eax, dword ptr [ebp - 0x28]
475cd9: cmp        byte ptr [eax + ecx], 0
475cdd: je         0x475cf5
475cdf: cmp        dword ptr [ebp - 0x14], 0xf
475ce3: lea        eax, [ebp - 0x28]
475ce6: cmova      eax, dword ptr [ebp - 0x28]
475cea: movsx      eax, byte ptr [eax + ecx]
475cee: add        edi, eax
475cf0: jmp        0x475dee
475cf5: add        edi, edx
475cf7: mov        al, byte ptr [ebx + edi]
475cfa: cmp        al, byte ptr [ebx]
475cfc: je         0x475dc6
475d02: test       al, al
475d04: je         0x475dc6
475d0a: push       dword ptr [ebp - 0x4c]
475d0d: mov        ecx, esi
475d0f: call       0x46cf7b
475d14: test       al, al
475d16: jne        0x475da2
475d1c: cmp        byte ptr [ebp + 0x18], 1
475d20: mov        cl, byte ptr [ebx + edi]
475d23: jne        0x475d43
475d25: cmp        byte ptr [esi + 4], 0
475d29: movsx      eax, cl
475d2c: mov        dword ptr [ebp - 0x50], eax
475d2f: jne        0x475d38
475d31: mov        ecx, esi
475d33: call       0x46cfde
475d38: movzx      eax, word ptr [esi + 6]
475d3c: xor        ecx, ecx
475d3e: cmp        dword ptr [ebp - 0x50], eax
475d41: jmp        0x475d8e
475d43: mov        eax, dword ptr [ebp - 0x3c]
475d46: push       ecx
475d47: mov        eax, dword ptr [eax]
475d49: mov        esi, dword ptr [eax + 0x10]
475d4c: mov        ecx, esi
475d4e: call       dword ptr [0x4cb9d8]
475d54: mov        ecx, dword ptr [ebp - 0x3c]
475d57: call       esi
475d59: mov        esi, dword ptr [ebp - 0x48]
475d5c: mov        byte ptr [ebp - 0x31], al
475d5f: cmp        byte ptr [esi + 4], 0
475d63: jne        0x475d6c
475d65: mov        ecx, esi
475d67: call       0x46cfde
475d6c: mov        eax, dword ptr [ebp - 0x3c]
475d6f: movzx      edx, word ptr [esi + 6]
475d73: push       edx
475d74: mov        ecx, dword ptr [eax]
475d76: mov        esi, dword ptr [ecx + 0x10]
475d79: mov        ecx, esi
475d7b: call       dword ptr [0x4cb9d8]
475d81: mov        ecx, dword ptr [ebp - 0x3c]
475d84: call       esi
475d86: mov        esi, dword ptr [ebp - 0x48]
475d89: xor        ecx, ecx
475d8b: cmp        byte ptr [ebp - 0x31], al
475d8e: setne      cl
475d91: test       ecx, ecx
475d93: jne        0x475da2
475d95: mov        ecx, dword ptr [ebp - 0x38]
475d98: mov        ah, 1
475d9a: mov        edx, dword ptr [ebp - 0x30]
475d9d: mov        byte ptr [ebp - 0x29], ah
475da0: jmp        0x475df1
475da2: cmp        dword ptr [ebp - 0x14], 0xf
475da6: lea        edx, [ebp - 0x28]
475da9: mov        eax, dword ptr [ebp - 0x30]
475dac: cmova      edx, dword ptr [ebp - 0x28]
475db0: push       0x7f
475db2: pop        ecx
475db3: cmp        dword ptr [ebp - 0x30], ecx
475db6: movzx      eax, al
475db9: cmovb      ecx, eax
475dbc: mov        eax, dword ptr [ebp - 0x38]
475dbf: mov        byte ptr [edx + eax], cl
475dc2: mov        ecx, eax
475dc4: jmp        0x475deb
475dc6: cmp        dword ptr [ebp - 0x14], 0xf
475dca: lea        edx, [ebp - 0x28]
475dcd: mov        eax, dword ptr [ebp - 0x30]
475dd0: cmova      edx, dword ptr [ebp - 0x28]
475dd4: push       0x7f
475dd6: pop        ecx
475dd7: cmp        dword ptr [ebp - 0x30], ecx
475dda: movzx      eax, al
475ddd: cmovb      ecx, eax
475de0: mov        eax, dword ptr [ebp - 0x38]
475de3: mov        byte ptr [edx + eax], cl
475de6: mov        ecx, eax
475de8: mov        dword ptr [ebp - 0x44], ecx
475deb: mov        edx, dword ptr [ebp - 0x30]
475dee: mov        ah, byte ptr [ebp - 0x29]
475df1: inc        ecx
475df2: mov        dword ptr [ebp - 0x38], ecx
475df5: cmp        ecx, dword ptr [ebp - 0x40]
475df8: jb         0x475cb9
475dfe: test       ah, ah
475e00: je         0x475e34
475e02: push       dword ptr [ebp - 0x4c]
475e05: mov        ecx, esi
475e07: call       0x46cf7b
475e0c: test       al, al
475e0e: jne        0x475e34
475e10: inc        dword ptr [ebp - 0x30]
475e13: mov        ecx, esi
475e15: call       0x46cfb5
475e1a: mov        edx, dword ptr [ebp - 0x30]
475e1d: xor        edi, edi
475e1f: xor        ecx, ecx
475e21: mov        dword ptr [ebp - 0x44], 0xffffffff
475e28: mov        byte ptr [ebp - 0x29], 0
475e2c: mov        dword ptr [ebp - 0x38], ecx
475e2f: jmp        0x475cb9
475e34: lea        ecx, [ebp - 0x28]
475e37: call       0x44d6c4
475e3c: mov        eax, dword ptr [ebp - 0x44]
475e3f: call       0x46a7ee
475e44: ret        
475e45: push       ebp
475e46: mov        ebp, esp
475e48: sub        esp, 0x40
475e4b: mov        eax, dword ptr [0x4d2340]
475e50: xor        eax, ebp
475e52: mov        dword ptr [ebp - 4], eax
475e55: mov        eax, dword ptr [ebp + 0x18]
475e58: mov        ecx, dword ptr [ebp + 0xc]
475e5b: mov        dword ptr [ebp - 0x40], eax
475e5e: mov        eax, dword ptr [ebp + 0x20]
475e61: push       ebx
475e62: mov        ebx, dword ptr [ebp + 0x1c]
475e65: mov        dword ptr [ebp - 0x2c], eax
475e68: xor        eax, eax
475e6a: cmp        dword ptr [ebp + 0x14], 0x3e7
475e71: push       esi
475e72: setg       al
475e75: mov        dword ptr [ebp - 0x34], ecx
475e78: push       edi
475e79: mov        edi, dword ptr [ebp + 8]
475e7c: lea        esi, [ebp - 0x24]
475e7f: add        eax, 3
475e82: mov        dword ptr [ebp - 0x28], esi
475e85: cmp        dword ptr [ebp + 0x14], 0x63
475e89: push       2
475e8b: pop        edx
475e8c: cmovle     eax, edx
475e8f: mov        dword ptr [ebx], 0
475e95: xor        edx, edx
475e97: inc        edx
475e98: cmp        dword ptr [ebp + 0x14], 9
475e9c: push       ecx
475e9d: cmovle     eax, edx
475ea0: mov        dword ptr [ebp - 0x30], eax
475ea3: jmp        0x475ee5
475ea5: mov        eax, dword ptr [ebp - 0x30]
475ea8: cmp        dword ptr [ebx], eax
475eaa: jge        0x475ef0
475eac: cmp        byte ptr [edi + 4], 0
475eb0: jne        0x475eb9
475eb2: mov        ecx, edi
475eb4: call       0x46cfde
475eb9: mov        eax, dword ptr [ebp - 0x2c]
475ebc: movzx      ecx, word ptr [edi + 6]
475ec0: push       ecx
475ec1: push       0x48
475ec3: mov        eax, dword ptr [eax]
475ec5: mov        esi, dword ptr [eax + 0x10]
475ec8: mov        ecx, esi
475eca: call       dword ptr [0x4cb9d8]
475ed0: mov        ecx, dword ptr [ebp - 0x2c]
475ed3: call       esi
475ed5: test       al, al
475ed7: je         0x475ef0
475ed9: mov        ecx, edi
475edb: call       0x46cfb5
475ee0: inc        dword ptr [ebx]
475ee2: push       dword ptr [ebp - 0x34]
475ee5: mov        ecx, edi
475ee7: call       0x46cf7b
475eec: test       al, al
475eee: je         0x475ea5
475ef0: push       dword ptr [ebp - 0x34]
475ef3: mov        ecx, edi
475ef5: call       0x46cf7b
475efa: mov        esi, dword ptr [ebp - 0x30]
475efd: test       al, al
475eff: jne        0x475f4d
475f01: cmp        dword ptr [ebx], esi
475f03: jge        0x475f4d
475f05: cmp        byte ptr [edi + 4], al
475f08: jne        0x475f11
475f0a: mov        ecx, edi
475f0c: call       0x46cfde
475f11: mov        eax, dword ptr [ebp - 0x2c]
475f14: movzx      ecx, word ptr [edi + 6]
475f18: push       0
475f1a: push       ecx
475f1b: mov        eax, dword ptr [eax]
475f1d: mov        esi, dword ptr [eax + 0x38]
475f20: mov        ecx, esi
475f22: call       dword ptr [0x4cb9d8]
475f28: mov        ecx, dword ptr [ebp - 0x2c]
475f2b: call       esi
475f2d: cmp        al, 0x2b
475f2f: jne        0x475f36
475f31: mov        byte ptr [ebp - 0x24], al
475f34: jmp        0x475f3d
475f36: cmp        al, 0x2d
475f38: jne        0x475f4a
475f3a: mov        byte ptr [ebp - 0x24], al
475f3d: lea        esi, [ebp - 0x23]
475f40: mov        ecx, edi
475f42: mov        dword ptr [ebp - 0x28], esi
475f45: call       0x46cfb5
475f4a: mov        esi, dword ptr [ebp - 0x30]
475f4d: push       dword ptr [ebp - 0x34]
475f50: mov        ecx, edi
475f52: call       0x46cf7b
475f57: jmp        0x475fa0
475f59: cmp        dword ptr [ebx], esi
475f5b: jge        0x475fa4
475f5d: cmp        byte ptr [edi + 4], 0
475f61: jne        0x475f6a
475f63: mov        ecx, edi
475f65: call       0x46cfde
475f6a: mov        eax, dword ptr [ebp - 0x2c]
475f6d: movzx      ecx, word ptr [edi + 6]
475f71: push       0
475f73: push       ecx
475f74: mov        eax, dword ptr [eax]
475f76: mov        esi, dword ptr [eax + 0x38]
475f79: mov        ecx, esi
475f7b: call       dword ptr [0x4cb9d8]
475f81: mov        ecx, dword ptr [ebp - 0x2c]
475f84: call       esi
475f86: cmp        al, 0x30
475f88: jne        0x475fa4
475f8a: inc        dword ptr [ebx]
475f8c: mov        ecx, edi
475f8e: call       0x46cfb5
475f93: push       dword ptr [ebp - 0x34]
475f96: mov        ecx, edi
475f98: call       0x46cf7b
475f9d: mov        esi, dword ptr [ebp - 0x30]
475fa0: test       al, al
475fa2: je         0x475f59
475fa4: cmp        dword ptr [ebx], 0
475fa7: mov        esi, dword ptr [ebp - 0x28]
475faa: jle        0x47600b
475fac: mov        byte ptr [esi], 0x30
475faf: inc        esi
475fb0: jmp        0x476008
475fb2: cmp        byte ptr [edi + 4], 0
475fb6: jne        0x475fbf
475fb8: mov        ecx, edi
475fba: call       0x46cfde
475fbf: mov        eax, dword ptr [ebp - 0x2c]
475fc2: movzx      ecx, word ptr [edi + 6]
475fc6: push       0
475fc8: push       ecx
475fc9: mov        eax, dword ptr [eax]
475fcb: mov        esi, dword ptr [eax + 0x38]
475fce: mov        ecx, esi
475fd0: call       dword ptr [0x4cb9d8]
475fd6: mov        ecx, dword ptr [ebp - 0x2c]
475fd9: call       esi
475fdb: mov        esi, dword ptr [ebp - 0x28]
475fde: mov        dl, al
475fe0: lea        ecx, [edx - 0x30]
475fe3: cmp        cl, 9
475fe6: ja         0x476019
475fe8: mov        eax, dword ptr [ebx]
475fea: cmp        eax, dword ptr [ebp - 0x30]
475fed: jge        0x476019
475fef: inc        eax
475ff0: mov        byte ptr [esi], dl
475ff2: mov        ecx, edi
475ff4: mov        dword ptr [ebx], eax
475ff6: call       0x46cfb5
475ffb: lea        ecx, [ebp - 5]
475ffe: cmp        esi, ecx
476000: lea        eax, [esi + 1]
476003: cmovae     eax, esi
476006: mov        esi, eax
476008: mov        dword ptr [ebp - 0x28], esi
47600b: push       dword ptr [ebp - 0x34]
47600e: mov        ecx, edi
476010: call       0x46cf7b
476015: test       al, al
476017: je         0x475fb2
476019: xor        ecx, ecx
47601b: lea        eax, [ebp - 0x24]
47601e: cmp        dword ptr [ebx], ecx
476020: mov        dword ptr [ebp - 0x38], ecx
476023: cmovne     eax, esi
476026: mov        byte ptr [eax], cl
476028: lea        eax, [ebp - 0x38]
... (1163 more instructions in this function)
```

## Function #8 @ `0x489240` — 1614 insns, 4290 B

```asm
489240: mov        edi, edi
489242: push       ebp
489243: mov        ebp, esp
489245: push       ecx
489246: push       esi
489247: push       edi
489248: mov        edi, ecx
48924a: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
489250: cmp        byte ptr [edi + 8], 0
489254: mov        dword ptr [ebp - 4], eax
489257: jne        0x489268
489259: mov        dword ptr [edi + 4], 0
489260: xor        eax, eax
489262: mov        byte ptr [edi + 8], 1
489266: jmp        0x48926b
489268: mov        eax, dword ptr [edi + 4]
48926b: push       eax
48926c: lea        eax, [ebp - 4]
48926f: push       eax
489270: call       0x49f027
489275: add        esp, 8
489278: mov        esi, eax
48927a: mov        dword ptr [edi], esi
48927c: push       dword ptr [ebp - 4]
48927f: call       dword ptr [0x4cc11c]  ; KERNEL32.dll!SetLastError
489285: pop        edi
489286: mov        eax, esi
489288: pop        esi
489289: mov        esp, ebp
48928b: pop        ebp
48928c: ret        
48928d: mov        edi, edi
48928f: push       ebp
489290: mov        ebp, esp
489292: push       esi
489293: mov        esi, ecx
489295: push       dword ptr [esi]
489297: call       0x49ec90
48929c: mov        edx, dword ptr [ebp + 8]
48929f: and        dword ptr [esi], 0
4892a2: pop        ecx
4892a3: mov        eax, dword ptr [edx]
4892a5: mov        dword ptr [esi], eax
4892a7: mov        eax, esi
4892a9: and        dword ptr [edx], 0
4892ac: pop        esi
4892ad: pop        ebp
4892ae: ret        4
4892b1: mov        edi, edi
4892b3: push       esi
4892b4: mov        esi, ecx
4892b6: push       dword ptr [esi + 0x404]
4892bc: call       0x49ec90
4892c1: and        dword ptr [esi + 0x404], 0
4892c8: pop        ecx
4892c9: pop        esi
4892ca: ret        
4892cb: mov        edi, edi
4892cd: push       ebp
4892ce: mov        ebp, esp
4892d0: mov        eax, dword ptr [ebp + 0xc]
4892d3: push       esi
4892d4: mov        esi, dword ptr [ebp + 8]
4892d7: push       edi
4892d8: mov        edi, dword ptr [eax]
4892da: mov        dl, byte ptr [esi]
4892dc: movzx      eax, dl
4892df: mov        ecx, dword ptr [edi + 0x94]
4892e5: cmp        byte ptr [eax + ecx], 0x65
4892e9: je         0x4892fb
4892eb: push       ebx
4892ec: mov        ebx, dword ptr [edi]
4892ee: inc        esi
4892ef: mov        dl, byte ptr [esi]
4892f1: movzx      eax, dl
4892f4: test       byte ptr [ebx + eax*2], 4
4892f8: jne        0x4892ee
4892fa: pop        ebx
4892fb: movzx      eax, dl
4892fe: cmp        byte ptr [eax + ecx], 0x78
489302: jne        0x489307
489304: mov        dl, byte ptr [esi + 2]
489307: mov        eax, dword ptr [edi + 0x88]
48930d: lea        ecx, [esi + 2]
489310: cmovne     ecx, esi
489313: mov        eax, dword ptr [eax]
489315: lea        esi, [ecx + 1]
489318: mov        al, byte ptr [eax]
48931a: mov        byte ptr [ecx], al
48931c: mov        al, byte ptr [esi]
48931e: mov        cl, dl
489320: mov        byte ptr [esi], dl
489322: inc        esi
489323: mov        dl, al
489325: test       cl, cl
489327: jne        0x48931c
489329: pop        edi
48932a: pop        esi
48932b: pop        ebp
48932c: ret        
48932d: mov        edi, edi
48932f: push       ebp
489330: mov        ebp, esp
489332: mov        eax, dword ptr [ebp + 0xc]
489335: push       ebx
489336: mov        eax, dword ptr [eax]
489338: mov        eax, dword ptr [eax + 0x88]
48933e: mov        eax, dword ptr [eax]
489340: mov        bl, byte ptr [eax]
489342: mov        eax, dword ptr [ebp + 8]
489345: mov        cl, byte ptr [eax]
489347: test       cl, cl
489349: je         0x48935c
48934b: mov        dl, cl
48934d: mov        cl, dl
48934f: cmp        dl, bl
489351: je         0x48935c
489353: inc        eax
489354: mov        cl, byte ptr [eax]
489356: mov        dl, cl
489358: test       cl, cl
48935a: jne        0x48934d
48935c: inc        eax
48935d: test       cl, cl
48935f: je         0x489394
489361: jmp        0x48936e
489363: cmp        cl, 0x65
489366: je         0x489374
489368: cmp        cl, 0x45
48936b: je         0x489374
48936d: inc        eax
48936e: mov        cl, byte ptr [eax]
489370: test       cl, cl
489372: jne        0x489363
489374: push       esi
489375: mov        esi, eax
489377: dec        eax
489378: mov        dl, byte ptr [eax]
48937a: cmp        dl, 0x30
48937d: je         0x489377
48937f: cmp        dl, bl
489381: lea        ecx, [eax - 1]
489384: cmovne     ecx, eax
489387: sub        esi, ecx
489389: mov        al, byte ptr [esi + ecx]
48938c: inc        ecx
48938d: mov        byte ptr [ecx], al
48938f: test       al, al
489391: jne        0x489389
489393: pop        esi
489394: pop        ebx
489395: pop        ebp
489396: ret        
489397: mov        edi, edi
489399: push       ebp
48939a: mov        ebp, esp
48939c: mov        eax, dword ptr [ebp + 8]
48939f: cmp        eax, 0xb
4893a2: ja         0x4893c4
4893a4: movzx      eax, byte ptr [eax + 0x4893df]
4893ab: jmp        dword ptr [eax*4 + 0x4893cb]
4893b2: xor        eax, eax
4893b4: inc        eax
4893b5: pop        ebp
4893b6: ret        
4893b7: push       2
4893b9: pop        eax
4893ba: pop        ebp
4893bb: ret        
4893bc: push       4
4893be: jmp        0x4893b9
4893c0: push       8
4893c2: jmp        0x4893b9
4893c4: xor        eax, eax
4893c6: pop        ebp
4893c7: ret        
4893c8: nop        dword ptr [eax]
4893cb: mov        esp, 0xb2004893
4893d0: xchg       ebx, eax
4893d1: dec        eax
4893d2: add        byte ptr [edi - 0x3fffb76d], dh
4893d8: xchg       ebx, eax
4893d9: dec        eax
4893da: add        ah, al
4893dc: xchg       ebx, eax
4893dd: dec        eax
4893de: add        byte ptr [eax], al
4893e0: add        dword ptr [edx], eax
4893e2: add        byte ptr [ebx], al
4893e4: add        eax, dword ptr [eax]
4893e6: add        byte ptr [eax + eax], al
4893e9: add        byte ptr [ebx], al
4893eb: mov        edi, edi
4893ed: push       ebp
4893ee: mov        ebp, esp
4893f0: sub        esp, 0x474
4893f6: mov        eax, dword ptr [0x4d2340]
4893fb: xor        eax, ebp
4893fd: mov        dword ptr [ebp - 4], eax
489400: cmp        dword ptr [ebp + 0x18], 0
489404: mov        eax, dword ptr [ebp + 0x10]
489407: mov        ecx, dword ptr [ebp + 0x1c]
48940a: push       ebx
48940b: push       esi
48940c: mov        esi, dword ptr [ebp + 0x14]
48940f: mov        dword ptr [ebp - 0x460], eax
489415: jne        0x48943a
489417: push       ecx
489418: xor        ebx, ebx
48941a: mov        byte ptr [ecx + 0x1c], 1
48941e: push       ebx
48941f: push       ebx
489420: push       ebx
489421: push       ebx
489422: push       ebx
489423: mov        dword ptr [ecx + 0x18], 0x16
48942a: call       0x496076
48942f: add        esp, 0x18
489432: or         eax, 0xffffffff
489435: jmp        0x489551
48943a: test       esi, esi
48943c: je         0x489442
48943e: test       eax, eax
489440: je         0x489417
489442: mov        edx, dword ptr [ebp + 8]
489445: xor        eax, eax
489447: push       edi
489448: lea        edi, [ebp - 0x470]
48944e: xor        ebx, ebx
489450: stosd      dword ptr es:[edi], eax
489451: stosd      dword ptr es:[edi], eax
489452: stosd      dword ptr es:[edi], eax
489453: stosd      dword ptr es:[edi], eax
489454: mov        eax, edx
489456: mov        edi, dword ptr [ebp - 0x460]
48945c: and        eax, 2
48945f: mov        dword ptr [ebp - 0x474], eax
489465: or         eax, ebx
489467: mov        dword ptr [ebp - 0x470], edi
48946d: mov        dword ptr [ebp - 0x46c], esi
489473: mov        dword ptr [ebp - 0x468], ebx
489479: jne        0x489485
48947b: mov        byte ptr [ebp - 0x464], bl
489481: test       edi, edi
489483: jne        0x48948c
489485: mov        byte ptr [ebp - 0x464], 1
48948c: push       dword ptr [ebp + 0x20]
48948f: lea        eax, [ebp - 0x470]
489495: push       ecx
489496: push       dword ptr [ebp + 0x18]
489499: mov        dword ptr [ebp - 0x460], eax
48949f: lea        ecx, [ebp - 0x45c]
4894a5: push       dword ptr [ebp + 0xc]
4894a8: lea        eax, [ebp - 0x460]
4894ae: push       edx
4894af: push       eax
4894b0: call       0x4899bc
4894b5: lea        ecx, [ebp - 0x45c]
4894bb: mov        dword ptr [ebp - 0xc], ebx
4894be: call       0x489a23
4894c3: mov        dword ptr [ebp - 0x460], eax
4894c9: test       edi, edi
4894cb: je         0x48953d
4894cd: mov        ecx, dword ptr [ebp + 8]
4894d0: and        ecx, 1
4894d3: or         ecx, ebx
4894d5: je         0x4894f8
4894d7: test       esi, esi
4894d9: jne        0x4894df
4894db: test       eax, eax
4894dd: jne        0x489522
4894df: mov        ecx, dword ptr [ebp - 0x468]
4894e5: cmp        ecx, esi
4894e7: je         0x4894ee
4894e9: mov        byte ptr [edi + ecx], bl
4894ec: jmp        0x48953d
4894ee: test       eax, eax
4894f0: js         0x48953d
4894f2: cmp        eax, esi
4894f4: ja         0x489522
4894f6: jmp        0x48953d
4894f8: mov        ecx, dword ptr [ebp - 0x474]
4894fe: or         ecx, ebx
489500: je         0x48951e
489502: test       esi, esi
489504: je         0x48953d
489506: test       eax, eax
489508: jns        0x48950e
48950a: mov        byte ptr [edi], bl
48950c: jmp        0x48953d
48950e: mov        eax, dword ptr [ebp - 0x468]
489514: cmp        eax, esi
489516: jne        0x48953a
489518: mov        byte ptr [esi + edi - 1], bl
48951c: jmp        0x48953d
48951e: test       esi, esi
489520: jne        0x489527
489522: or         esi, 0xffffffff
489525: jmp        0x489543
489527: mov        eax, dword ptr [ebp - 0x468]
48952d: cmp        eax, esi
48952f: jne        0x48953a
489531: push       -2
489533: mov        byte ptr [esi + edi - 1], bl
489537: pop        esi
489538: jmp        0x489543
48953a: mov        byte ptr [edi + eax], bl
48953d: mov        esi, dword ptr [ebp - 0x460]
489543: lea        ecx, [ebp - 0x420]
489549: call       0x4892b1
48954e: mov        eax, esi
489550: pop        edi
489551: mov        ecx, dword ptr [ebp - 4]
489554: pop        esi
489555: xor        ecx, ebp
489557: pop        ebx
489558: call       0x44c771
48955d: leave      
48955e: ret        
48955f: mov        edi, edi
489561: push       ebp
489562: mov        ebp, esp
489564: sub        esp, 0x474
48956a: mov        eax, dword ptr [0x4d2340]
48956f: xor        eax, ebp
489571: mov        dword ptr [ebp - 4], eax
489574: cmp        dword ptr [ebp + 0x18], 0
489578: mov        eax, dword ptr [ebp + 0x10]
48957b: mov        ecx, dword ptr [ebp + 0x1c]
48957e: push       ebx
48957f: push       esi
489580: mov        esi, dword ptr [ebp + 0x14]
489583: mov        dword ptr [ebp - 0x460], eax
489589: jne        0x4895ae
48958b: push       ecx
48958c: xor        ebx, ebx
48958e: mov        byte ptr [ecx + 0x1c], 1
489592: push       ebx
489593: push       ebx
489594: push       ebx
489595: push       ebx
489596: push       ebx
489597: mov        dword ptr [ecx + 0x18], 0x16
48959e: call       0x496076
4895a3: add        esp, 0x18
4895a6: or         eax, 0xffffffff
4895a9: jmp        0x4896d4
4895ae: test       esi, esi
4895b0: je         0x4895b6
4895b2: test       eax, eax
4895b4: je         0x48958b
4895b6: mov        edx, dword ptr [ebp + 8]
4895b9: xor        eax, eax
4895bb: push       edi
4895bc: lea        edi, [ebp - 0x470]
4895c2: xor        ebx, ebx
4895c4: stosd      dword ptr es:[edi], eax
4895c5: stosd      dword ptr es:[edi], eax
4895c6: stosd      dword ptr es:[edi], eax
4895c7: stosd      dword ptr es:[edi], eax
4895c8: mov        eax, edx
4895ca: mov        edi, dword ptr [ebp - 0x460]
4895d0: and        eax, 2
4895d3: mov        dword ptr [ebp - 0x474], eax
4895d9: or         eax, ebx
4895db: mov        dword ptr [ebp - 0x470], edi
4895e1: mov        dword ptr [ebp - 0x46c], esi
4895e7: mov        dword ptr [ebp - 0x468], ebx
4895ed: jne        0x4895f9
4895ef: mov        byte ptr [ebp - 0x464], bl
4895f5: test       edi, edi
4895f7: jne        0x489600
4895f9: mov        byte ptr [ebp - 0x464], 1
489600: push       dword ptr [ebp + 0x20]
489603: lea        eax, [ebp - 0x470]
489609: push       ecx
48960a: push       dword ptr [ebp + 0x18]
48960d: mov        dword ptr [ebp - 0x460], eax
489613: lea        ecx, [ebp - 0x45c]
489619: push       dword ptr [ebp + 0xc]
48961c: lea        eax, [ebp - 0x460]
489622: push       edx
489623: push       eax
489624: call       0x48a79c
489629: lea        ecx, [ebp - 0x45c]
48962f: mov        dword ptr [ebp - 0xc], ebx
489632: call       0x48a808
489637: mov        dword ptr [ebp - 0x460], eax
48963d: test       edi, edi
48963f: je         0x4896c0
489641: mov        ecx, dword ptr [ebp + 8]
489644: and        ecx, 1
489647: or         ecx, ebx
489649: je         0x48966f
48964b: test       esi, esi
48964d: jne        0x489653
48964f: test       eax, eax
489651: jne        0x48969f
489653: mov        ecx, dword ptr [ebp - 0x468]
489659: cmp        ecx, esi
48965b: je         0x489665
48965d: xor        eax, eax
48965f: mov        word ptr [edi + ecx*2], ax
489663: jmp        0x4896c0
489665: test       eax, eax
489667: js         0x4896c0
489669: cmp        eax, esi
48966b: ja         0x48969f
48966d: jmp        0x4896c0
48966f: mov        ecx, dword ptr [ebp - 0x474]
489675: or         ecx, ebx
489677: je         0x48969b
489679: test       esi, esi
48967b: je         0x4896c0
48967d: test       eax, eax
48967f: jns        0x489688
489681: xor        eax, eax
489683: mov        word ptr [edi], ax
489686: jmp        0x4896c0
489688: mov        eax, dword ptr [ebp - 0x468]
48968e: cmp        eax, esi
489690: jne        0x4896ba
489692: xor        eax, eax
489694: mov        word ptr [edi + esi*2 - 2], ax
489699: jmp        0x4896c0
48969b: test       esi, esi
48969d: jne        0x4896a4
48969f: or         esi, 0xffffffff
4896a2: jmp        0x4896c6
4896a4: mov        eax, dword ptr [ebp - 0x468]
4896aa: cmp        eax, esi
4896ac: jne        0x4896ba
4896ae: xor        eax, eax
4896b0: push       -2
4896b2: mov        word ptr [edi + esi*2 - 2], ax
4896b7: pop        esi
4896b8: jmp        0x4896c6
4896ba: xor        ecx, ecx
4896bc: mov        word ptr [edi + eax*2], cx
4896c0: mov        esi, dword ptr [ebp - 0x460]
4896c6: lea        ecx, [ebp - 0x420]
4896cc: call       0x4892b1
4896d1: mov        eax, esi
4896d3: pop        edi
4896d4: mov        ecx, dword ptr [ebp - 4]
4896d7: pop        esi
4896d8: xor        ecx, ebp
4896da: pop        ebx
4896db: call       0x44c771
4896e0: leave      
4896e1: ret        
4896e2: mov        edi, edi
4896e4: push       ebp
4896e5: mov        ebp, esp
4896e7: cmp        dword ptr [ebp + 0x18], 0
4896eb: push       edi
4896ec: jne        0x489711
4896ee: mov        eax, dword ptr [ebp + 0x1c]
4896f1: push       eax
4896f2: mov        byte ptr [eax + 0x1c], 1
4896f6: mov        dword ptr [eax + 0x18], 0x16
4896fd: xor        eax, eax
4896ff: push       eax
489700: push       eax
489701: push       eax
489702: push       eax
489703: push       eax
489704: call       0x496076
489709: add        esp, 0x18
48970c: or         eax, 0xffffffff
48970f: jmp        0x48977e
489711: push       esi
489712: mov        esi, dword ptr [ebp + 0x10]
489715: test       esi, esi
489717: je         0x48975c
489719: cmp        dword ptr [ebp + 0x14], 0
48971d: jbe        0x48975c
48971f: push       dword ptr [ebp + 0x20]
489722: mov        edi, dword ptr [ebp + 0x1c]
489725: push       edi
489726: push       dword ptr [ebp + 0x18]
489729: push       dword ptr [ebp + 0x14]
48972c: push       esi
48972d: push       dword ptr [ebp + 0xc]
489730: push       dword ptr [ebp + 8]
489733: call       0x48b5ec
489738: mov        ecx, eax
48973a: add        esp, 0x1c
48973d: xor        eax, eax
48973f: test       ecx, ecx
489741: jns        0x489745
489743: mov        byte ptr [esi], al
489745: cmp        ecx, -2
489748: jne        0x489758
48974a: mov        byte ptr [edi + 0x1c], 1
48974e: mov        dword ptr [edi + 0x18], 0x22
489755: push       edi
489756: jmp        0x48976d
489758: mov        eax, ecx
48975a: jmp        0x48977d
... (1114 more instructions in this function)
```

## Function #9 @ `0x4a9c20` — 1544 insns, 5000 B

```asm
4a9c20: push       ebx
4a9c21: push       ecx
4a9c22: mov        ebx, 0x4d2e60
4a9c27: mov        ecx, dword ptr [esp + 0xc]
4a9c2b: mov        dword ptr [ebx + 8], ecx
4a9c2e: mov        dword ptr [ebx + 4], eax
4a9c31: mov        dword ptr [ebx + 0xc], ebp
4a9c34: push       ebp
4a9c35: push       ecx
4a9c36: push       eax
4a9c37: pop        eax
4a9c38: pop        ecx
4a9c39: pop        ebp
4a9c3a: pop        ecx
4a9c3b: pop        ebx
4a9c3c: ret        4
4a9c3f: int3       
4a9c40: call       eax
4a9c42: ret        
4a9c43: mov        edi, edi
4a9c45: push       ebp
4a9c46: mov        ebp, esp
4a9c48: cmp        dword ptr [ebp + 8], 0
4a9c4c: je         0x4a9c6b
4a9c4e: push       dword ptr [ebp + 8]
4a9c51: call       0x4a9ced
4a9c56: pop        ecx
4a9c57: test       eax, eax
4a9c59: js         0x4a9c6b
4a9c5b: cmp        eax, 0xe4
4a9c60: jae        0x4a9c6b
4a9c62: mov        eax, dword ptr [eax*8 + 0x4b8a68]
4a9c69: pop        ebp
4a9c6a: ret        
4a9c6b: xor        eax, eax
4a9c6d: pop        ebp
4a9c6e: ret        
4a9c6f: mov        edi, edi
4a9c71: push       ebp
4a9c72: mov        ebp, esp
4a9c74: mov        eax, dword ptr [ebp + 8]
4a9c77: push       ebx
4a9c78: push       esi
4a9c79: push       edi
4a9c7a: test       eax, eax
4a9c7c: je         0x4a9cd9
4a9c7e: cmp        eax, 0x400
4a9c83: je         0x4a9cd9
4a9c85: cmp        eax, 0x800
4a9c8a: je         0x4a9cd9
4a9c8c: cmp        dword ptr [ebp + 0xc], 0
4a9c90: mov        esi, dword ptr [ebp + 0x10]
4a9c93: jne        0x4a9c99
4a9c95: test       esi, esi
4a9c97: jg         0x4a9cd9
4a9c99: test       esi, esi
4a9c9b: js         0x4a9cd9
4a9c9d: push       eax
4a9c9e: call       0x4a9d41
4a9ca3: pop        ecx
4a9ca4: test       eax, eax
4a9ca6: js         0x4a9cd9
4a9ca8: mov        ebx, dword ptr [eax*8 + 0x4b8a6c]
4a9caf: push       0x55
4a9cb1: push       ebx
4a9cb2: call       0x49d510
4a9cb7: mov        edi, eax
4a9cb9: pop        ecx
4a9cba: pop        ecx
4a9cbb: test       esi, esi
4a9cbd: jle        0x4a9cd4
4a9cbf: cmp        edi, esi
4a9cc1: jge        0x4a9cd9
4a9cc3: push       ebx
4a9cc4: push       esi
4a9cc5: push       dword ptr [ebp + 0xc]
4a9cc8: call       0x49f520
4a9ccd: add        esp, 0xc
4a9cd0: test       eax, eax
4a9cd2: jne        0x4a9ce0
4a9cd4: lea        eax, [edi + 1]
4a9cd7: jmp        0x4a9cdb
4a9cd9: xor        eax, eax
4a9cdb: pop        edi
4a9cdc: pop        esi
4a9cdd: pop        ebx
4a9cde: pop        ebp
4a9cdf: ret        
4a9ce0: xor        eax, eax
4a9ce2: push       eax
4a9ce3: push       eax
4a9ce4: push       eax
4a9ce5: push       eax
4a9ce6: push       eax
4a9ce7: call       0x495efa
4a9cec: int3       
4a9ced: mov        edi, edi
4a9cef: push       ebp
4a9cf0: mov        ebp, esp
4a9cf2: push       ebx
4a9cf3: push       esi
4a9cf4: push       edi
4a9cf5: xor        edi, edi
4a9cf7: mov        ebx, 0xe3
4a9cfc: lea        eax, [ebx + edi]
4a9cff: cdq        
4a9d00: sub        eax, edx
4a9d02: mov        esi, eax
4a9d04: sar        esi, 1
4a9d06: push       0x55
4a9d08: push       dword ptr [esi*8 + 0x4b9188]
4a9d0f: push       dword ptr [ebp + 8]
4a9d12: call       0x4abad0
4a9d17: add        esp, 0xc
4a9d1a: test       eax, eax
4a9d1c: je         0x4a9d35
4a9d1e: lea        ecx, [esi - 1]
4a9d21: cmovns     ecx, ebx
4a9d24: mov        ebx, ecx
4a9d26: lea        ecx, [esi + 1]
4a9d29: cmovns     edi, ecx
4a9d2c: cmp        edi, ebx
4a9d2e: jle        0x4a9cfc
4a9d30: or         eax, 0xffffffff
4a9d33: jmp        0x4a9d3c
4a9d35: mov        eax, dword ptr [esi*8 + 0x4b918c]
4a9d3c: pop        edi
4a9d3d: pop        esi
4a9d3e: pop        ebx
4a9d3f: pop        ebp
4a9d40: ret        
4a9d41: mov        edi, edi
4a9d43: push       ebp
4a9d44: mov        ebp, esp
4a9d46: push       esi
4a9d47: push       edi
4a9d48: xor        esi, esi
4a9d4a: mov        edi, 0xe3
4a9d4f: lea        eax, [edi + esi]
4a9d52: cdq        
4a9d53: sub        eax, edx
4a9d55: mov        edx, dword ptr [ebp + 8]
4a9d58: mov        ecx, eax
4a9d5a: sar        ecx, 1
4a9d5c: sub        edx, dword ptr [ecx*8 + 0x4b8a68]
4a9d63: je         0x4a9d7e
4a9d65: test       edx, edx
4a9d67: lea        eax, [ecx - 1]
4a9d6a: cmovns     eax, edi
4a9d6d: mov        edi, eax
4a9d6f: lea        eax, [ecx + 1]
4a9d72: cmovns     esi, eax
4a9d75: cmp        esi, edi
4a9d77: jle        0x4a9d4f
4a9d79: or         eax, 0xffffffff
4a9d7c: jmp        0x4a9d80
4a9d7e: mov        eax, ecx
4a9d80: pop        edi
4a9d81: pop        esi
4a9d82: pop        ebp
4a9d83: ret        
4a9d84: mov        edi, edi
4a9d86: push       ebp
4a9d87: mov        ebp, esp
4a9d89: pop        ebp
4a9d8a: jmp        0x4a9d8f
4a9d8f: push       0xc
4a9d91: push       0x4d1098
4a9d96: call       0x46a620
4a9d9b: and        dword ptr [ebp - 0x1c], 0
4a9d9f: push       0xb
4a9da1: call       0x4961e1
4a9da6: pop        ecx
4a9da7: and        dword ptr [ebp - 4], 0
4a9dab: push       dword ptr [ebp + 0x14]
4a9dae: push       dword ptr [ebp + 0x10]
4a9db1: push       dword ptr [ebp + 0xc]
4a9db4: push       dword ptr [ebp + 8]
4a9db7: call       0x4a9e72
4a9dbc: add        esp, 0x10
4a9dbf: mov        esi, eax
4a9dc1: mov        dword ptr [ebp - 0x1c], esi
4a9dc4: mov        dword ptr [ebp - 4], 0xfffffffe
4a9dcb: call       0x4a9de5
4a9dd0: mov        eax, esi
4a9dd2: mov        ecx, dword ptr [ebp - 0x10]
4a9dd5: mov        dword ptr fs:[0], ecx
4a9ddc: pop        ecx
4a9ddd: pop        edi
4a9dde: pop        esi
4a9ddf: pop        ebx
4a9de0: leave      
4a9de1: ret        
4a9de2: mov        esi, dword ptr [ebp - 0x1c]
4a9de5: push       0xb
4a9de7: call       0x4961f8
4a9dec: pop        ecx
4a9ded: ret        
4a9dee: mov        edi, edi
4a9df0: push       ebp
4a9df1: mov        ebp, esp
4a9df3: push       ecx
4a9df4: push       ecx
4a9df5: push       esi
4a9df6: push       edi
4a9df7: call       0x49590d
4a9dfc: mov        edi, eax
4a9dfe: test       edi, edi
4a9e00: je         0x4a9e62
4a9e02: cmp        dword ptr [ebp + 8], 0
4a9e06: je         0x4a9e62
4a9e08: mov        esi, dword ptr [ebp + 8]
4a9e0b: xor        edx, edx
4a9e0d: mov        dword ptr [ebp - 4], edx
4a9e10: lea        ecx, [esi + 2]
4a9e13: mov        ax, word ptr [esi]
4a9e16: add        esi, 2
4a9e19: cmp        ax, dx
4a9e1c: jne        0x4a9e13
4a9e1e: sub        esi, ecx
4a9e20: sar        esi, 1
4a9e22: jmp        0x4a9e5c
4a9e24: mov        ecx, edx
4a9e26: lea        eax, [ecx + 2]
4a9e29: mov        dword ptr [ebp - 8], eax
4a9e2c: mov        ax, word ptr [ecx]
4a9e2f: add        ecx, 2
4a9e32: cmp        ax, word ptr [ebp - 4]
4a9e36: jne        0x4a9e2c
4a9e38: sub        ecx, dword ptr [ebp - 8]
4a9e3b: sar        ecx, 1
4a9e3d: cmp        ecx, esi
4a9e3f: jbe        0x4a9e59
4a9e41: cmp        word ptr [edx + esi*2], 0x3d
4a9e46: jne        0x4a9e59
4a9e48: push       esi
4a9e49: push       dword ptr [ebp + 8]
4a9e4c: push       edx
4a9e4d: call       0x4ac820
4a9e52: add        esp, 0xc
4a9e55: test       eax, eax
4a9e57: je         0x4a9e68
4a9e59: add        edi, 4
4a9e5c: mov        edx, dword ptr [edi]
4a9e5e: test       edx, edx
4a9e60: jne        0x4a9e24
4a9e62: xor        eax, eax
4a9e64: pop        edi
4a9e65: pop        esi
4a9e66: leave      
4a9e67: ret        
4a9e68: mov        eax, dword ptr [edi]
4a9e6a: lea        eax, [eax + esi*2]
4a9e6d: add        eax, 2
4a9e70: jmp        0x4a9e64
4a9e72: mov        edi, edi
4a9e74: push       ebp
4a9e75: mov        ebp, esp
4a9e77: push       ecx
4a9e78: push       ecx
4a9e79: push       esi
4a9e7a: push       edi
4a9e7b: mov        edi, dword ptr [ebp + 8]
4a9e7e: test       edi, edi
4a9e80: jne        0x4a9e95
4a9e82: call       0x49499c
4a9e87: push       0x16
4a9e89: pop        esi
4a9e8a: mov        dword ptr [eax], esi
4a9e8c: call       0x495eea
4a9e91: mov        eax, esi
4a9e93: jmp        0x4a9f0f
4a9e95: mov        esi, dword ptr [ebp + 0x10]
4a9e98: xor        eax, eax
4a9e9a: push       ebx
4a9e9b: mov        ebx, dword ptr [ebp + 0xc]
4a9e9e: mov        dword ptr [ebp - 4], eax
4a9ea1: mov        dword ptr [edi], eax
4a9ea3: test       ebx, ebx
4a9ea5: je         0x4a9ee6
4a9ea7: test       esi, esi
4a9ea9: je         0x4a9eea
4a9eab: mov        word ptr [ebx], ax
4a9eae: push       dword ptr [ebp + 0x14]
4a9eb1: call       0x4a9dee
4a9eb6: mov        edx, eax
4a9eb8: pop        ecx
4a9eb9: test       edx, edx
4a9ebb: je         0x4a9f0c
4a9ebd: mov        ecx, edx
4a9ebf: lea        eax, [ecx + 2]
4a9ec2: mov        dword ptr [ebp - 8], eax
4a9ec5: mov        ax, word ptr [ecx]
4a9ec8: add        ecx, 2
4a9ecb: cmp        ax, word ptr [ebp - 4]
4a9ecf: jne        0x4a9ec5
4a9ed1: sub        ecx, dword ptr [ebp - 8]
4a9ed4: sar        ecx, 1
4a9ed6: inc        ecx
4a9ed7: mov        dword ptr [edi], ecx
4a9ed9: test       esi, esi
4a9edb: je         0x4a9f0c
4a9edd: cmp        ecx, esi
4a9edf: jbe        0x4a9efd
4a9ee1: push       0x22
4a9ee3: pop        eax
4a9ee4: jmp        0x4a9f0e
4a9ee6: test       esi, esi
4a9ee8: je         0x4a9eae
4a9eea: call       0x49499c
4a9eef: push       0x16
4a9ef1: pop        esi
4a9ef2: mov        dword ptr [eax], esi
4a9ef4: call       0x495eea
4a9ef9: mov        eax, esi
4a9efb: jmp        0x4a9f0e
4a9efd: push       edx
4a9efe: push       esi
4a9eff: push       ebx
4a9f00: call       0x49f520
4a9f05: add        esp, 0xc
4a9f08: test       eax, eax
4a9f0a: jne        0x4a9f13
4a9f0c: xor        eax, eax
4a9f0e: pop        ebx
4a9f0f: pop        edi
4a9f10: pop        esi
4a9f11: leave      
4a9f12: ret        
4a9f13: xor        eax, eax
4a9f15: push       eax
4a9f16: push       eax
4a9f17: push       eax
4a9f18: push       eax
4a9f19: push       eax
4a9f1a: call       0x495efa
4a9f1f: int3       
4a9f20: call       0x4a1170
4a9f25: movzx      eax, al
4a9f28: xor        eax, 1
4a9f2b: ret        
4a9f2c: mov        edi, edi
4a9f2e: push       ebp
4a9f2f: mov        ebp, esp
4a9f31: push       ecx
4a9f32: push       esi
4a9f33: push       edi
4a9f34: mov        edi, dword ptr [ebp + 8]
4a9f37: xor        ecx, ecx
4a9f39: test       edi, edi
4a9f3b: jne        0x4a9f5f
4a9f3d: mov        eax, dword ptr [ebp + 0x20]
4a9f40: push       0x16
4a9f42: pop        esi
4a9f43: push       eax
4a9f44: push       ecx
4a9f45: push       ecx
4a9f46: push       ecx
4a9f47: push       ecx
4a9f48: push       ecx
4a9f49: mov        byte ptr [eax + 0x1c], 1
4a9f4d: mov        dword ptr [eax + 0x18], esi
4a9f50: call       0x496076
4a9f55: add        esp, 0x18
4a9f58: mov        eax, esi
4a9f5a: jmp        0x4aa021
4a9f5f: push       ebx
4a9f60: cmp        dword ptr [ebp + 0xc], ecx
4a9f63: jbe        0x4a9f82
4a9f65: mov        edx, dword ptr [ebp + 0x10]
4a9f68: xor        eax, eax
4a9f6a: test       edx, edx
4a9f6c: mov        byte ptr [edi], cl
4a9f6e: cmovg      eax, edx
4a9f71: inc        eax
4a9f72: cmp        dword ptr [ebp + 0xc], eax
4a9f75: ja         0x4a9f7b
4a9f77: push       0x22
4a9f79: jmp        0x4a9f84
4a9f7b: mov        ebx, dword ptr [ebp + 0x14]
4a9f7e: test       ebx, ebx
4a9f80: jne        0x4a9fa1
4a9f82: push       0x16
4a9f84: mov        eax, dword ptr [ebp + 0x20]
4a9f87: pop        esi
4a9f88: push       eax
4a9f89: push       ecx
4a9f8a: push       ecx
4a9f8b: push       ecx
4a9f8c: push       ecx
4a9f8d: mov        dword ptr [eax + 0x18], esi
4a9f90: push       ecx
4a9f91: mov        byte ptr [eax + 0x1c], 1
4a9f95: call       0x496076
4a9f9a: add        esp, 0x18
4a9f9d: mov        eax, esi
4a9f9f: jmp        0x4aa020
4a9fa1: mov        eax, dword ptr [ebx + 8]
4a9fa4: lea        esi, [edi + 1]
4a9fa7: mov        dword ptr [ebp - 4], eax
4a9faa: mov        byte ptr [edi], 0x30
4a9fad: test       edx, edx
4a9faf: jle        0x4a9fc7
4a9fb1: mov        bl, byte ptr [eax]
4a9fb3: test       bl, bl
4a9fb5: je         0x4a9fba
4a9fb7: inc        eax
4a9fb8: jmp        0x4a9fbc
4a9fba: mov        bl, 0x30
4a9fbc: mov        byte ptr [esi], bl
4a9fbe: inc        esi
4a9fbf: dec        edx
4a9fc0: test       edx, edx
4a9fc2: jg         0x4a9fb1
4a9fc4: mov        ebx, dword ptr [ebp + 0x14]
4a9fc7: mov        byte ptr [esi], cl
4a9fc9: test       edx, edx
4a9fcb: js         0x4a9ff5
4a9fcd: push       dword ptr [ebp + 0x1c]
4a9fd0: push       dword ptr [ebp + 0x18]
4a9fd3: push       dword ptr [ebx]
4a9fd5: push       eax
4a9fd6: push       dword ptr [ebp - 4]
4a9fd9: call       0x4aa048
4a9fde: add        esp, 0x14
4a9fe1: test       al, al
4a9fe3: je         0x4a9ff5
4a9fe5: jmp        0x4a9fea
4a9fe7: mov        byte ptr [esi], 0x30
4a9fea: dec        esi
4a9feb: mov        al, byte ptr [esi]
4a9fed: cmp        al, 0x39
4a9fef: je         0x4a9fe7
4a9ff1: inc        al
4a9ff3: mov        byte ptr [esi], al
4a9ff5: cmp        byte ptr [edi], 0x31
4a9ff8: jne        0x4a9fff
4a9ffa: inc        dword ptr [ebx + 4]
4a9ffd: jmp        0x4aa01e
4a9fff: lea        esi, [edi + 1]
4aa002: mov        ecx, esi
4aa004: lea        edx, [ecx + 1]
4aa007: mov        al, byte ptr [ecx]
4aa009: inc        ecx
4aa00a: test       al, al
4aa00c: jne        0x4aa007
4aa00e: sub        ecx, edx
4aa010: lea        eax, [ecx + 1]
4aa013: push       eax
4aa014: push       esi
4aa015: push       edi
4aa016: call       0x485720
4aa01b: add        esp, 0xc
4aa01e: xor        eax, eax
4aa020: pop        ebx
4aa021: pop        edi
4aa022: pop        esi
4aa023: leave      
4aa024: ret        
4aa025: mov        edi, edi
4aa027: push       ebp
4aa028: mov        ebp, esp
4aa02a: cmp        dword ptr [ebp + 0xc], 0
4aa02e: je         0x4aa044
4aa030: mov        eax, dword ptr [ebp + 8]
4aa033: jmp        0x4aa036
4aa035: inc        eax
4aa036: mov        cl, byte ptr [eax]
4aa038: cmp        cl, 0x30
4aa03b: je         0x4aa035
4aa03d: test       cl, cl
4aa03f: setne      al
4aa042: pop        ebp
4aa043: ret        
4aa044: mov        al, 1
4aa046: pop        ebp
4aa047: ret        
4aa048: mov        edi, edi
4aa04a: push       ebp
4aa04b: mov        ebp, esp
4aa04d: cmp        dword ptr [ebp + 0x18], 0
4aa051: jne        0x4aa05e
4aa053: mov        eax, dword ptr [ebp + 0xc]
4aa056: cmp        byte ptr [eax], 0x35
4aa059: setge      al
4aa05c: pop        ebp
4aa05d: ret        
4aa05e: call       0x4a32f0
4aa063: test       eax, eax
4aa065: jne        0x4aa094
4aa067: mov        edx, dword ptr [ebp + 0xc]
4aa06a: mov        al, byte ptr [edx]
4aa06c: cmp        al, 0x35
4aa06e: jg         0x4aa090
4aa070: jl         0x4aa0d2
4aa072: push       dword ptr [ebp + 0x14]
4aa075: lea        eax, [edx + 1]
4aa078: push       eax
4aa079: call       0x4aa025
4aa07e: pop        ecx
... (1044 more instructions in this function)
```

## Function #10 @ `0x455b30` — 1493 insns, 5000 B

```asm
455b30: push       ebp
455b31: mov        ebp, esp
455b33: sub        esp, 0x64
455b36: mov        eax, dword ptr [0x4d2340]
455b3b: xor        eax, ebp
455b3d: mov        dword ptr [ebp - 4], eax
455b40: mov        eax, dword ptr [ebp + 0xc]
455b43: xorps      xmm0, xmm0
455b46: push       ebx
455b47: mov        ebx, dword ptr [ebp + 8]
455b4a: push       esi
455b4b: push       edi
455b4c: mov        dword ptr [ebp - 0x64], ebx
455b4f: mov        edi, dword ptr [ebx]
455b51: mov        dword ptr [ebp - 0x60], edi
455b54: mov        byte ptr [ebp - 0x34], 0
455b58: mov        dword ptr [ebp - 0x38], 0x4bd14f
455b5f: mov        ecx, dword ptr [edi + 0x1010]
455b65: mov        edx, dword ptr [edi + 0x1014]
455b6b: mov        dword ptr [ebp - 0x1c], ecx
455b6e: mov        ecx, dword ptr [ebx + 0x304]
455b74: movq       qword ptr [ebp - 0x10], xmm0
455b79: mov        byte ptr [ebp - 8], 0
455b7d: mov        dword ptr [ebp - 0x48], ecx
455b80: mov        ecx, dword ptr [edi + 0x840]
455b86: mov        byte ptr [eax], 1
455b89: mov        eax, 1
455b8e: cmp        dword ptr [ebx + 0x2f8], 5
455b95: mov        dword ptr [ebp - 0x30], edx
455b98: mov        dword ptr [ebp - 0x18], ecx
455b9b: mov        dword ptr [ebp - 0x44], 0
455ba2: movlpd     qword ptr [ebp - 0x50], xmm0
455ba7: movlpd     qword ptr [ebp - 0x40], xmm0
455bac: je         0x455bdf
455bae: cmp        dword ptr [ebx + 0x3e8], 0x14
455bb5: jge        0x455de0
455bbb: cmp        dword ptr [ebx + 0x7d8], 3
455bc2: jne        0x455bdf
455bc4: pop        edi
455bc5: pop        esi
455bc6: mov        dword ptr [ebx + 0x3e8], 0x14
455bd0: pop        ebx
455bd1: mov        ecx, dword ptr [ebp - 4]
455bd4: xor        ecx, ebp
455bd6: call       0x44c771
455bdb: mov        esp, ebp
455bdd: pop        ebp
455bde: ret        
455bdf: cmp        byte ptr [edi + 0x1025], 0
455be6: mov        eax, dword ptr [edi + 0x14c]
455bec: mov        dword ptr [ebp - 0x24], eax
455bef: jne        0x455c40
455bf1: push       dword ptr [edi + 0xcf8]
455bf7: mov        esi, dword ptr [0x4d2298]
455bfd: mov        ecx, esi
455bff: call       dword ptr [0x4cb9d8]
455c05: call       esi
455c07: mov        esi, dword ptr [0x4d22a0]
455c0d: add        esp, 4
455c10: mov        ecx, esi
455c12: push       dword ptr [ebx + 0x304]
455c18: call       dword ptr [0x4cb9d8]
455c1e: call       esi
455c20: add        esp, 4
455c23: mov        dword ptr [edi + 0xcf8], eax
455c29: test       eax, eax
455c2b: je         0x455ddb
455c31: mov        eax, dword ptr [ebx + 0x368]
455c37: mov        ecx, dword ptr [ebp - 0x18]
455c3a: mov        dword ptr [edi + 0xcfc], eax
455c40: mov        eax, dword ptr [ebx + 0x540]
455c46: test       byte ptr [eax + 0x40], 7
455c4a: je         0x455c5e
455c4c: cmp        byte ptr [edi + 0xb00], 0
455c53: mov        eax, 5
455c58: cmovne     ecx, eax
455c5b: mov        dword ptr [ebp - 0x18], ecx
455c5e: mov        esi, dword ptr [edi + 0x960]
455c64: mov        dword ptr [ebp - 0x20], esi
455c67: test       esi, esi
455c69: jne        0x455cae
455c6b: cmp        byte ptr [edi + 0xaff], 0
455c72: je         0x455c7d
455c74: mov        dword ptr [ebp - 0x20], 0x4c3704
455c7b: jmp        0x455cae
455c7d: lea        eax, [ecx - 2]
455c80: cmp        eax, 5
455c83: ja         0x455ca7
455c85: jmp        dword ptr [eax*4 + 0x4573f0]
455c8c: mov        dword ptr [ebp - 0x20], 0x4c2b50
455c93: jmp        0x455cae
455c95: mov        dword ptr [ebp - 0x20], 0x4c2b2c
455c9c: jmp        0x455cae
455c9e: mov        dword ptr [ebp - 0x20], 0x4c2c58
455ca5: jmp        0x455cae
455ca7: mov        dword ptr [ebp - 0x20], 0x4c2bb8
455cae: push       0x4bf91c
455cb3: push       ebx
455cb4: call       0x45a6e0
455cb9: add        esp, 8
455cbc: test       eax, eax
455cbe: je         0x455ce3
455cc0: push       dword ptr [ebx + 0x570]
455cc6: mov        esi, dword ptr [0x4d2298]
455ccc: mov        ecx, esi
455cce: call       dword ptr [0x4cb9d8]
455cd4: call       esi
455cd6: add        esp, 4
455cd9: mov        dword ptr [ebx + 0x570], 0
455ce3: mov        eax, dword ptr [ebp - 0x30]
455ce6: xor        esi, esi
455ce8: test       eax, eax
455cea: je         0x455d0c
455cec: cmp        byte ptr [eax], 0
455cef: je         0x455d0c
455cf1: push       eax
455cf2: push       dword ptr [ebp - 0x1c]
455cf5: push       0x4bffe8
455cfa: call       0x44afd0
455cff: mov        esi, eax
455d01: add        esp, 0xc
455d04: test       esi, esi
455d06: je         0x455ddb
455d0c: mov        ecx, dword ptr [ebp - 0x1c]
455d0f: test       esi, esi
455d11: push       0
455d13: cmovne     ecx, esi
455d16: push       ecx
455d17: push       dword ptr [ebp - 0x20]
455d1a: push       ebx
455d1b: call       0x459850
455d20: add        esp, 0x10
455d23: mov        dword ptr [ebp - 0x28], eax
455d26: push       esi
455d27: mov        esi, dword ptr [0x4d2298]
455d2d: mov        ecx, esi
455d2f: call       dword ptr [0x4cb9d8]
455d35: call       esi
455d37: mov        eax, dword ptr [ebp - 0x28]
455d3a: add        esp, 4
455d3d: test       eax, eax
455d3f: jne        0x455de0
455d45: cmp        byte ptr [edi + 0xd6d], al
455d4b: je         0x455d55
455d4d: cmp        byte ptr [edi + 0xd6c], al
455d53: je         0x455d67
455d55: cmp        byte ptr [edi + 0xd7d], 0
455d5c: je         0x455d78
455d5e: cmp        byte ptr [edi + 0xd7c], 0
455d65: jne        0x455d78
455d67: mov        eax, dword ptr [ebp - 0x18]
455d6a: cmp        eax, 1
455d6d: je         0x455d78
455d6f: cmp        eax, 6
455d72: je         0x455d78
455d74: mov        al, 1
455d76: jmp        0x455d7a
455d78: xor        al, al
455d7a: mov        byte ptr [ebx + 0x510], al
455d80: push       dword ptr [ebx + 0x580]
455d86: mov        esi, dword ptr [0x4d2298]
455d8c: mov        ecx, esi
455d8e: call       dword ptr [0x4cb9d8]
455d94: call       esi
455d96: add        esp, 4
455d99: mov        dword ptr [ebx + 0x580], 0
455da3: cmp        dword ptr [edi + 0xb24], 0
455daa: je         0x455df1
455dac: push       0x4c091c
455db1: push       ebx
455db2: call       0x45a6e0
455db7: add        esp, 8
455dba: test       eax, eax
455dbc: jne        0x455df1
455dbe: push       dword ptr [edi + 0xb24]
455dc4: push       0x4c6f78
455dc9: call       0x44afd0
455dce: add        esp, 8
455dd1: mov        dword ptr [ebx + 0x580], eax
455dd7: test       eax, eax
455dd9: jne        0x455dfb
455ddb: mov        eax, 0x1b
455de0: pop        edi
455de1: pop        esi
455de2: pop        ebx
455de3: mov        ecx, dword ptr [ebp - 4]
455de6: xor        ecx, ebp
455de8: call       0x44c771
455ded: mov        esp, ebp
455def: pop        ebp
455df0: ret        
455df1: mov        dword ptr [ebx + 0x580], 0
455dfb: cmp        dword ptr [edi + 0x958], 0
455e02: je         0x455e1f
455e04: push       0x4c1c90
455e09: push       ebx
455e0a: call       0x45a6e0
455e0f: add        esp, 8
455e12: test       eax, eax
455e14: jne        0x455e1f
455e16: mov        eax, dword ptr [edi + 0x958]
455e1c: mov        dword ptr [ebp - 0x44], eax
455e1f: push       0x4c159c
455e24: push       ebx
455e25: call       0x45a6e0
455e2a: add        esp, 8
455e2d: test       eax, eax
455e2f: jne        0x455e7b
455e31: cmp        dword ptr [edi + 0x96c], eax
455e37: je         0x455e7b
455e39: push       dword ptr [ebx + 0x574]
455e3f: mov        esi, dword ptr [0x4d2298]
455e45: mov        ecx, esi
455e47: call       dword ptr [0x4cb9d8]
455e4d: call       esi
455e4f: mov        dword ptr [ebx + 0x574], 0
455e59: push       dword ptr [edi + 0x96c]
455e5f: push       0x4c6f88
455e64: call       0x44afd0
455e69: add        esp, 0xc
455e6c: mov        dword ptr [ebx + 0x574], eax
455e72: test       eax, eax
455e74: jne        0x455e9e
455e76: jmp        0x455ddb
455e7b: push       dword ptr [ebx + 0x574]
455e81: mov        esi, dword ptr [0x4d2298]
455e87: mov        ecx, esi
455e89: call       dword ptr [0x4cb9d8]
455e8f: call       esi
455e91: add        esp, 4
455e94: mov        dword ptr [ebx + 0x574], 0
455e9e: mov        eax, dword ptr [ebp - 0x18]
455ea1: sub        eax, 3
455ea4: je         0x455ec1
455ea6: sub        eax, 1
455ea9: je         0x455eb9
455eab: mov        esi, dword ptr [ebp - 0x24]
455eae: mov        dword ptr [esi], 0
455eb4: jmp        0x455f9d
455eb9: lea        esi, [edi + 0x698]
455ebf: jmp        0x455eeb
455ec1: mov        esi, dword ptr [ebp - 0x24]
455ec4: add        esi, 0x20
455ec7: push       esi
455ec8: call       0x43ed10
455ecd: push       dword ptr [edi + 0xfe4]
455ed3: push       dword ptr [edi + 0x690]
455ed9: push       esi
455eda: push       edi
455edb: call       0x47e840
455ee0: add        esp, 0x14
455ee3: test       eax, eax
455ee5: jne        0x455de0
455eeb: mov        eax, dword ptr [ebp - 0x24]
455eee: mov        dword ptr [eax], esi
455ef0: test       esi, esi
455ef2: je         0x455f9b
455ef8: push       0x4c18d4
455efd: push       ebx
455efe: call       0x45a6e0
455f03: mov        esi, eax
455f05: add        esp, 8
455f08: mov        eax, dword ptr [ebp - 0x24]
455f0b: mov        ecx, dword ptr [eax]
455f0d: or         dword ptr [ecx + 0x48], 2
455f11: test       esi, esi
455f13: je         0x455f2a
455f15: add        esi, 0xd
455f18: cmp        byte ptr [esi], 0x20
455f1b: jne        0x455f26
455f1d: nop        dword ptr [eax]
455f20: inc        esi
455f21: cmp        byte ptr [esi], 0x20
455f24: je         0x455f20
455f26: mov        eax, dword ptr [eax]
455f28: jmp        0x455f37
455f2a: mov        eax, dword ptr [eax]
455f2c: cmp        dword ptr [eax + 0xc], 4
455f30: jne        0x455f37
455f32: mov        esi, 0x4c288c
455f37: push       0
455f39: push       dword ptr [edi + 0x688]
455f3f: push       eax
455f40: call       0x43ec10
455f45: mov        eax, dword ptr [ebp - 0x24]
455f48: push       1
455f4a: push       0
455f4c: push       esi
455f4d: push       dword ptr [eax]
455f4f: call       0x43ee60
455f54: mov        esi, eax
455f56: mov        eax, dword ptr [ebp - 0x24]
455f59: push       0
455f5b: push       0
455f5d: push       dword ptr [eax]
455f5f: call       0x43ec10
455f64: add        esp, 0x28
455f67: test       esi, esi
455f69: jne        0x45730a
455f6f: mov        eax, dword ptr [ebp - 0x24]
455f72: push       dword ptr [eax]
455f74: call       0x43f2a0
455f79: mov        esi, eax
455f7b: add        esp, 4
455f7e: test       esi, esi
455f80: jne        0x45730a
455f86: mov        esi, dword ptr [ebp - 0x24]
455f89: push       dword ptr [esi]
455f8b: call       0x43f1e0
455f90: add        esp, 4
455f93: mov        dword ptr [esi + 8], eax
455f96: mov        dword ptr [esi + 0xc], edx
455f99: jmp        0x455f9d
455f9b: mov        esi, eax
455f9d: push       0x4c15ec
455fa2: push       ebx
455fa3: call       0x45a6e0
455fa8: add        esp, 8
455fab: test       eax, eax
455fad: je         0x455fcd
455faf: push       0x4c2500
455fb4: push       0x4c38f8
455fb9: push       eax
455fba: call       0x457690
455fbf: add        esp, 0xc
455fc2: mov        byte ptr [edi + 0x58e], al
455fc8: jmp        0x45607b
455fcd: mov        eax, dword ptr [ebx + 0x540]
455fd3: test       byte ptr [eax + 0x40], 3
455fd7: je         0x456074
455fdd: mov        eax, dword ptr [ebp - 0x18]
455fe0: cmp        eax, 4
455fe3: je         0x455fea
455fe5: cmp        eax, 3
455fe8: jne        0x455ff8
455fea: cmp        dword ptr [esi + 0xc], 0
455fee: jl         0x456017
455ff0: jg         0x455ff8
455ff2: cmp        dword ptr [esi + 8], 0
455ff6: jb         0x456017
455ff8: cmp        byte ptr [edi + 0xb00], 0
455fff: jne        0x456006
456001: cmp        eax, 2
456004: jne        0x456074
456006: mov        eax, dword ptr [edi + 0xfd8]
45600c: and        eax, dword ptr [edi + 0xfdc]
456012: cmp        eax, -1
456015: jne        0x456074
456017: cmp        byte ptr [ebx + 0x510], 0
45601e: jne        0x45603e
456020: push       ebx
456021: push       edi
456022: call       0x45a170
456027: add        esp, 8
45602a: test       al, al
45602c: je         0x456050
45602e: cmp        dword ptr [ebx + 0x3e8], 0x14
456035: jge        0x45603e
456037: mov        byte ptr [edi + 0x58e], 1
45603e: cmp        byte ptr [edi + 0x58e], 0
456045: je         0x45607b
456047: mov        dword ptr [ebp - 0x38], 0x4c6ffc
45604e: jmp        0x45607b
456050: push       0x4c3e68
456055: push       edi
456056: call       0x447c70
45605b: add        esp, 8
45605e: mov        eax, 0x19
456063: pop        edi
456064: pop        esi
456065: pop        ebx
456066: mov        ecx, dword ptr [ebp - 4]
456069: xor        ecx, ebp
45606b: call       0x44c771
456070: mov        esp, ebp
456072: pop        ebp
456073: ret        
456074: mov        byte ptr [edi + 0x58e], 0
45607b: push       dword ptr [ebx + 0x584]
456081: mov        esi, dword ptr [0x4d2298]
456087: mov        ecx, esi
456089: call       dword ptr [0x4cb9d8]
45608f: call       esi
456091: push       0x4bf77c
456096: push       ebx
456097: mov        dword ptr [ebx + 0x584], 0
4560a1: call       0x45a6e0
4560a6: mov        esi, eax
4560a8: add        esp, 0xc
4560ab: mov        dword ptr [ebp - 0x2c], esi
4560ae: mov        edx, 0x4bd14f
4560b3: test       esi, esi
4560b5: je         0x4561e1
4560bb: cmp        byte ptr [edi + 0x1025], 0
4560c2: je         0x4560e0
4560c4: push       dword ptr [ebx + 0x304]
4560ca: push       dword ptr [edi + 0xcf8]
4560d0: call       0x44a850
4560d5: add        esp, 8
4560d8: test       eax, eax
4560da: je         0x4561dc
4560e0: push       esi
4560e1: call       0x457750
4560e6: mov        esi, eax
4560e8: add        esp, 4
4560eb: mov        dword ptr [ebp - 0x28], esi
4560ee: test       esi, esi
4560f0: je         0x455ddb
4560f6: mov        al, byte ptr [esi]
4560f8: test       al, al
4560fa: jne        0x45610f
4560fc: push       esi
4560fd: mov        esi, dword ptr [0x4d2298]
456103: mov        ecx, esi
456105: call       dword ptr [0x4cb9d8]
45610b: call       esi
45610d: jmp        0x45616d
45610f: cmp        al, 0x5b
456111: jne        0x45613c
456113: mov        ecx, esi
456115: lea        edx, [ecx + 1]
456118: mov        al, byte ptr [ecx]
45611a: inc        ecx
45611b: test       al, al
45611d: jne        0x456118
45611f: sub        ecx, edx
456121: lea        eax, [ecx - 1]
456124: push       eax
456125: lea        eax, [esi + 1]
456128: push       eax
456129: push       esi
45612a: call       0x485720
45612f: push       0x5d
456131: push       esi
456132: call       0x485e00
456137: add        esp, 0x14
45613a: jmp        0x456147
45613c: push       0x3a
45613e: push       esi
45613f: call       0x485e00
456144: add        esp, 8
456147: test       eax, eax
456149: je         0x45614e
45614b: mov        byte ptr [eax], 0
45614e: push       dword ptr [ebx + 0x588]
456154: mov        esi, dword ptr [0x4d2298]
45615a: mov        ecx, esi
45615c: call       dword ptr [0x4cb9d8]
456162: call       esi
456164: mov        eax, dword ptr [ebp - 0x28]
456167: mov        dword ptr [ebx + 0x588], eax
45616d: mov        esi, dword ptr [ebp - 0x2c]
456170: add        esp, 4
456173: mov        ecx, esi
456175: mov        eax, 0x4c3874
45617a: nop        word ptr [eax + eax]
456180: mov        dl, byte ptr [eax]
456182: cmp        dl, byte ptr [ecx]
456184: jne        0x4561a0
456186: test       dl, dl
456188: je         0x45619c
45618a: mov        dl, byte ptr [eax + 1]
45618d: cmp        dl, byte ptr [ecx + 1]
456190: jne        0x4561a0
456192: add        eax, 2
456195: add        ecx, 2
456198: test       dl, dl
45619a: jne        0x456180
45619c: xor        eax, eax
45619e: jmp        0x4561a5
4561a0: sbb        eax, eax
4561a2: or         eax, 1
4561a5: test       eax, eax
4561a7: je         0x4561cd
4561a9: lea        eax, [esi + 5]
4561ac: push       eax
4561ad: push       0x4c6eb8
4561b2: call       0x44afd0
4561b7: add        esp, 8
4561ba: mov        dword ptr [ebx + 0x584], eax
4561c0: test       eax, eax
4561c2: jne        0x456271
4561c8: jmp        0x455ddb
4561cd: mov        dword ptr [ebx + 0x584], 0
4561d7: jmp        0x456271
4561dc: mov        edx, 0x4bd14f
4561e1: mov        eax, dword ptr [ebx + 0x544]
4561e7: mov        eax, dword ptr [eax + 0x40]
4561ea: test       al, 2
4561ec: je         0x4561fa
4561ee: cmp        dword ptr [ebx + 0x368], 0x1bb
4561f8: je         0x456207
4561fa: test       al, 1
4561fc: je         0x456233
4561fe: cmp        dword ptr [ebx + 0x368], 0x50
456205: jne        0x456233
456207: mov        cl, byte ptr [ebx + 0x50a]
45620d: mov        eax, 0x4c2974
456212: test       cl, cl
456214: cmove      eax, edx
... (993 more instructions in this function)
```

## Function #11 @ `0x498254` — 1419 insns, 3901 B

```asm
498254: mov        edi, edi
498256: push       ebp
498257: mov        ebp, esp
498259: push       ecx
49825a: push       ebx
49825b: push       esi
49825c: mov        esi, dword ptr [ebp + 8]
49825f: xor        eax, eax
498261: push       edi
498262: mov        edi, esi
498264: stosd      dword ptr es:[edi], eax
498265: stosd      dword ptr es:[edi], eax
498266: stosd      dword ptr es:[edi], eax
498267: mov        edi, dword ptr [ebp + 0xc]
49826a: mov        eax, dword ptr [ebp + 0x10]
49826d: add        eax, edi
49826f: mov        dword ptr [ebp - 4], eax
498272: cmp        edi, eax
498274: jae        0x4982b5
498276: movzx      ebx, word ptr [edi]
498279: push       ebx
49827a: call       0x4a8600
49827f: pop        ecx
498280: cmp        ax, bx
498283: jne        0x4982ad
498285: add        dword ptr [esi + 4], 2
498289: cmp        ebx, 0xa
49828c: jne        0x4982a3
49828e: push       0xd
498290: pop        ebx
498291: push       ebx
498292: call       0x4a8600
498297: pop        ecx
498298: cmp        ax, bx
49829b: jne        0x4982ad
49829d: inc        dword ptr [esi + 4]
4982a0: inc        dword ptr [esi + 8]
4982a3: add        edi, 2
4982a6: cmp        edi, dword ptr [ebp - 4]
4982a9: jb         0x498276
4982ab: jmp        0x4982b5
4982ad: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4982b3: mov        dword ptr [esi], eax
4982b5: pop        edi
4982b6: mov        eax, esi
4982b8: pop        esi
4982b9: pop        ebx
4982ba: leave      
4982bb: ret        
4982bc: mov        edi, edi
4982be: push       ebp
4982bf: mov        ebp, esp
4982c1: mov        eax, 0x140c
4982c6: call       0x44c960
4982cb: mov        eax, dword ptr [0x4d2340]
4982d0: xor        eax, ebp
4982d2: mov        dword ptr [ebp - 4], eax
4982d5: mov        ecx, dword ptr [ebp + 0xc]
4982d8: mov        eax, ecx
4982da: mov        edx, dword ptr [ebp + 0x14]
4982dd: and        ecx, 0x3f
4982e0: sar        eax, 6
4982e3: imul       ecx, ecx, 0x38
4982e6: push       ebx
4982e7: mov        ebx, dword ptr [ebp + 8]
4982ea: mov        eax, dword ptr [eax*4 + 0x4d5660]
4982f1: push       esi
4982f2: push       edi
4982f3: mov        edi, ebx
4982f5: mov        eax, dword ptr [eax + ecx + 0x18]
4982f9: mov        ecx, dword ptr [ebp + 0x10]
4982fc: add        edx, ecx
4982fe: mov        dword ptr [ebp - 0x1408], eax
498304: xor        eax, eax
498306: stosd      dword ptr es:[edi], eax
498307: mov        dword ptr [ebp - 0x140c], edx
49830d: stosd      dword ptr es:[edi], eax
49830e: stosd      dword ptr es:[edi], eax
49830f: cmp        ecx, edx
498311: jae        0x498386
498313: mov        edi, dword ptr [ebp - 0x1408]
498319: lea        esi, [ebp - 0x1404]
49831f: cmp        ecx, edx
498321: jae        0x49833b
498323: mov        al, byte ptr [ecx]
498325: inc        ecx
498326: cmp        al, 0xa
498328: jne        0x498331
49832a: inc        dword ptr [ebx + 8]
49832d: mov        byte ptr [esi], 0xd
498330: inc        esi
498331: mov        byte ptr [esi], al
498333: inc        esi
498334: lea        eax, [ebp - 5]
498337: cmp        esi, eax
498339: jb         0x49831f
49833b: lea        eax, [ebp - 0x1404]
498341: mov        dword ptr [ebp + 0x10], ecx
498344: sub        esi, eax
498346: lea        eax, [ebp - 0x1408]
49834c: push       0
49834e: push       eax
49834f: push       esi
498350: lea        eax, [ebp - 0x1404]
498356: push       eax
498357: push       edi
498358: call       dword ptr [0x4cc17c]  ; KERNEL32.dll!WriteFile
49835e: test       eax, eax
498360: je         0x49837e
498362: mov        eax, dword ptr [ebp - 0x1408]
498368: add        dword ptr [ebx + 4], eax
49836b: cmp        eax, esi
49836d: jb         0x498386
49836f: mov        ecx, dword ptr [ebp + 0x10]
498372: mov        edx, dword ptr [ebp - 0x140c]
498378: cmp        ecx, edx
49837a: jb         0x498319
49837c: jmp        0x498386
49837e: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
498384: mov        dword ptr [ebx], eax
498386: mov        ecx, dword ptr [ebp - 4]
498389: mov        eax, ebx
49838b: pop        edi
49838c: pop        esi
49838d: xor        ecx, ebp
49838f: pop        ebx
498390: call       0x44c771
498395: leave      
498396: ret        
498397: mov        edi, edi
498399: push       ebp
49839a: mov        ebp, esp
49839c: mov        eax, 0x1410
4983a1: call       0x44c960
4983a6: mov        eax, dword ptr [0x4d2340]
4983ab: xor        eax, ebp
4983ad: mov        dword ptr [ebp - 4], eax
4983b0: mov        ecx, dword ptr [ebp + 0xc]
4983b3: mov        eax, ecx
4983b5: mov        edx, dword ptr [ebp + 0x14]
4983b8: and        ecx, 0x3f
4983bb: sar        eax, 6
4983be: imul       ecx, ecx, 0x38
4983c1: push       ebx
4983c2: mov        ebx, dword ptr [ebp + 8]
4983c5: mov        eax, dword ptr [eax*4 + 0x4d5660]
4983cc: push       esi
4983cd: push       edi
4983ce: mov        edi, ebx
4983d0: mov        eax, dword ptr [eax + ecx + 0x18]
4983d4: mov        ecx, dword ptr [ebp + 0x10]
4983d7: add        edx, ecx
4983d9: mov        dword ptr [ebp - 0x1408], eax
4983df: xor        eax, eax
4983e1: stosd      dword ptr es:[edi], eax
4983e2: mov        dword ptr [ebp - 0x1410], edx
4983e8: stosd      dword ptr es:[edi], eax
4983e9: stosd      dword ptr es:[edi], eax
4983ea: jmp        0x498461
4983ec: lea        esi, [ebp - 0x1404]
4983f2: cmp        ecx, edx
4983f4: jae        0x49841b
4983f6: movzx      eax, word ptr [ecx]
4983f9: add        ecx, 2
4983fc: cmp        eax, 0xa
4983ff: jne        0x49840e
498401: add        dword ptr [ebx + 8], 2
498405: push       0xd
498407: pop        edi
498408: mov        word ptr [esi], di
49840b: add        esi, 2
49840e: mov        word ptr [esi], ax
498411: add        esi, 2
498414: lea        eax, [ebp - 6]
498417: cmp        esi, eax
498419: jb         0x4983f2
49841b: mov        edi, dword ptr [ebp - 0x1408]
498421: lea        eax, [ebp - 0x1404]
498427: sub        esi, eax
498429: mov        dword ptr [ebp + 0x10], ecx
49842c: push       0
49842e: lea        eax, [ebp - 0x140c]
498434: and        esi, 0xfffffffe
498437: push       eax
498438: push       esi
498439: lea        eax, [ebp - 0x1404]
49843f: push       eax
498440: push       edi
498441: call       dword ptr [0x4cc17c]  ; KERNEL32.dll!WriteFile
498447: test       eax, eax
498449: je         0x498467
49844b: mov        eax, dword ptr [ebp - 0x140c]
498451: add        dword ptr [ebx + 4], eax
498454: cmp        eax, esi
498456: jb         0x49846f
498458: mov        ecx, dword ptr [ebp + 0x10]
49845b: mov        edx, dword ptr [ebp - 0x1410]
498461: cmp        ecx, edx
498463: jb         0x4983ec
498465: jmp        0x49846f
498467: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
49846d: mov        dword ptr [ebx], eax
49846f: mov        ecx, dword ptr [ebp - 4]
498472: mov        eax, ebx
498474: pop        edi
498475: pop        esi
498476: xor        ecx, ebp
498478: pop        ebx
498479: call       0x44c771
49847e: leave      
49847f: ret        
498480: mov        edi, edi
498482: push       ebp
498483: mov        ebp, esp
498485: mov        eax, 0x1418
49848a: call       0x44c960
49848f: mov        eax, dword ptr [0x4d2340]
498494: xor        eax, ebp
498496: mov        dword ptr [ebp - 4], eax
498499: mov        ecx, dword ptr [ebp + 0xc]
49849c: mov        eax, ecx
49849e: mov        edx, dword ptr [ebp + 0x10]
4984a1: and        ecx, 0x3f
4984a4: sar        eax, 6
4984a7: imul       ecx, ecx, 0x38
4984aa: push       ebx
4984ab: push       esi
4984ac: mov        eax, dword ptr [eax*4 + 0x4d5660]
4984b3: mov        esi, dword ptr [ebp + 8]
4984b6: push       edi
4984b7: mov        edi, esi
4984b9: mov        eax, dword ptr [eax + ecx + 0x18]
4984bd: mov        ecx, dword ptr [ebp + 0x14]
4984c0: mov        dword ptr [ebp - 0x1410], eax
4984c6: add        ecx, edx
4984c8: xor        eax, eax
4984ca: mov        dword ptr [ebp - 0x140c], ecx
4984d0: stosd      dword ptr es:[edi], eax
4984d1: stosd      dword ptr es:[edi], eax
4984d2: stosd      dword ptr es:[edi], eax
4984d3: mov        edi, edx
4984d5: cmp        edx, ecx
4984d7: jae        0x4985a1
4984dd: mov        esi, dword ptr [ebp - 0x140c]
4984e3: lea        eax, [ebp - 0x6b0]
4984e9: cmp        edi, esi
4984eb: jae        0x49850e
4984ed: movzx      ecx, word ptr [edi]
4984f0: add        edi, 2
4984f3: cmp        ecx, 0xa
4984f6: jne        0x498501
4984f8: push       0xd
4984fa: pop        edx
4984fb: mov        word ptr [eax], dx
4984fe: add        eax, 2
498501: mov        word ptr [eax], cx
498504: add        eax, 2
498507: lea        ecx, [ebp - 8]
49850a: cmp        eax, ecx
49850c: jb         0x4984e9
49850e: push       0
498510: push       0
498512: push       0xd55
498517: lea        ecx, [ebp - 0x1408]
49851d: push       ecx
49851e: lea        ecx, [ebp - 0x6b0]
498524: sub        eax, ecx
498526: sar        eax, 1
498528: push       eax
498529: mov        eax, ecx
49852b: push       eax
49852c: push       0
49852e: push       0xfde9
498533: call       0x49edf3
498538: mov        esi, dword ptr [ebp + 8]
49853b: add        esp, 0x20
49853e: mov        dword ptr [ebp - 0x1418], eax
498544: test       eax, eax
498546: je         0x498599
498548: xor        ebx, ebx
49854a: test       eax, eax
49854c: je         0x498583
49854e: push       0
498550: lea        ecx, [ebp - 0x1414]
498556: sub        eax, ebx
498558: push       ecx
498559: push       eax
49855a: lea        eax, [ebp - 0x1408]
498560: add        eax, ebx
498562: push       eax
498563: push       dword ptr [ebp - 0x1410]
498569: call       dword ptr [0x4cc17c]  ; KERNEL32.dll!WriteFile
49856f: test       eax, eax
498571: je         0x498599
498573: add        ebx, dword ptr [ebp - 0x1414]
498579: mov        eax, dword ptr [ebp - 0x1418]
49857f: cmp        ebx, eax
498581: jb         0x49854e
498583: mov        eax, edi
498585: sub        eax, dword ptr [ebp + 0x10]
498588: mov        dword ptr [esi + 4], eax
49858b: cmp        edi, dword ptr [ebp - 0x140c]
498591: jb         0x4984dd
498597: jmp        0x4985a1
498599: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
49859f: mov        dword ptr [esi], eax
4985a1: mov        ecx, dword ptr [ebp - 4]
4985a4: mov        eax, esi
4985a6: pop        edi
4985a7: pop        esi
4985a8: xor        ecx, ebp
4985aa: pop        ebx
4985ab: call       0x44c771
4985b0: leave      
4985b1: ret        
4985b2: mov        edi, edi
4985b4: push       ebp
4985b5: mov        ebp, esp
4985b7: sub        esp, 0x2c
4985ba: lea        ecx, [ebp - 0x2c]
4985bd: push       esi
4985be: push       0
4985c0: call       0x4890e0
4985c5: mov        eax, dword ptr [ebp + 8]
4985c8: push       1
4985ca: push       0xa
4985cc: push       ecx
4985cd: push       ecx
4985ce: mov        ecx, esp
4985d0: and        dword ptr [ecx + 4], 0
4985d4: mov        dword ptr [ecx], eax
4985d6: lea        eax, [ebp - 0x2c]
4985d9: push       eax
4985da: call       0x498b2b
4985df: add        esp, 0x14
4985e2: lea        ecx, [ebp - 0x2c]
4985e5: mov        esi, eax
4985e7: call       0x489140
4985ec: mov        eax, esi
4985ee: pop        esi
4985ef: leave      
4985f0: ret        
4985f1: mov        edi, edi
4985f3: push       ebp
4985f4: mov        ebp, esp
4985f6: sub        esp, 0x2c
4985f9: lea        ecx, [ebp - 0x2c]
4985fc: push       esi
4985fd: push       0
4985ff: call       0x4890e0
498604: mov        eax, dword ptr [ebp + 8]
498607: push       1
498609: push       0xa
49860b: push       ecx
49860c: push       ecx
49860d: mov        ecx, esp
49860f: and        dword ptr [ecx + 4], 0
498613: mov        dword ptr [ecx], eax
498615: lea        eax, [ebp - 0x2c]
498618: push       eax
498619: call       0x498630
49861e: add        esp, 0x14
498621: lea        ecx, [ebp - 0x2c]
498624: mov        esi, eax
498626: call       0x489140
49862b: mov        eax, esi
49862d: pop        esi
49862e: leave      
49862f: ret        
498630: mov        edi, edi
498632: push       ebp
498633: mov        ebp, esp
498635: sub        esp, 0x14
498638: lea        ecx, [ebp + 0xc]
49863b: push       ebx
49863c: push       esi
49863d: mov        esi, dword ptr [ebp + 0x14]
498640: call       0x48c949
498645: test       al, al
498647: je         0x498675
498649: test       esi, esi
49864b: je         0x49868a
49864d: cmp        esi, 2
498650: jl         0x498657
498652: cmp        esi, 0x24
498655: jle        0x49868a
498657: mov        eax, dword ptr [ebp + 8]
49865a: push       eax
49865b: mov        byte ptr [eax + 0x1c], 1
49865f: mov        dword ptr [eax + 0x18], 0x16
498666: xor        eax, eax
498668: push       eax
498669: push       eax
49866a: push       eax
49866b: push       eax
49866c: push       eax
49866d: call       0x496076
498672: add        esp, 0x18
498675: mov        ecx, dword ptr [ebp + 0x10]
498678: test       ecx, ecx
49867a: je         0x49880e
498680: mov        eax, dword ptr [ebp + 0xc]
498683: mov        dword ptr [ecx], eax
498685: jmp        0x49880e
49868a: mov        eax, dword ptr [ebp + 0xc]
49868d: and        dword ptr [ebp - 0xc], 0
498691: push       edi
498692: mov        edi, dword ptr [ebp + 8]
498695: mov        bl, byte ptr [eax]
498697: mov        dword ptr [ebp - 0x14], eax
49869a: inc        eax
49869b: mov        byte ptr [ebp - 4], bl
49869e: cmp        byte ptr [edi + 0x14], 0
4986a2: mov        dword ptr [ebp + 0xc], eax
4986a5: jne        0x4986ae
4986a7: mov        ecx, edi
4986a9: call       0x4891e0
4986ae: add        edi, 0xc
4986b1: jmp        0x4986bf
4986b3: mov        eax, dword ptr [ebp + 0xc]
4986b6: mov        bl, byte ptr [eax]
4986b8: inc        eax
4986b9: mov        byte ptr [ebp - 4], bl
4986bc: mov        dword ptr [ebp + 0xc], eax
4986bf: push       edi
4986c0: movzx      eax, bl
4986c3: push       8
4986c5: push       eax
4986c6: call       0x48d8b1
4986cb: add        esp, 0xc
4986ce: test       eax, eax
4986d0: jne        0x4986b3
4986d2: movzx      eax, byte ptr [ebp + 0x18]
4986d6: mov        ecx, eax
4986d8: or         ecx, 2
4986db: cmp        bl, 0x2d
4986de: cmovne     ecx, eax
4986e1: mov        dword ptr [ebp - 8], ecx
4986e4: je         0x4986f0
4986e6: cmp        bl, 0x2b
4986e9: je         0x4986f0
4986eb: mov        ecx, dword ptr [ebp + 0xc]
4986ee: jmp        0x4986fc
4986f0: mov        ecx, dword ptr [ebp + 0xc]
4986f3: mov        bl, byte ptr [ecx]
4986f5: inc        ecx
4986f6: mov        byte ptr [ebp - 4], bl
4986f9: mov        dword ptr [ebp + 0xc], ecx
4986fc: push       0x10
4986fe: pop        edx
4986ff: test       esi, esi
498701: je         0x498707
498703: cmp        esi, edx
498705: jne        0x498775
498707: mov        al, bl
498709: sub        al, 0x30
49870b: cmp        al, 9
49870d: ja         0x498717
49870f: movsx      eax, bl
498712: add        eax, -0x30
498715: jmp        0x498735
498717: mov        al, bl
498719: sub        al, 0x61
49871b: cmp        al, 0x19
49871d: ja         0x498727
49871f: movsx      eax, bl
498722: add        eax, -0x57
498725: jmp        0x498735
498727: mov        al, bl
498729: sub        al, 0x41
49872b: cmp        al, 0x19
49872d: ja         0x49876b
49872f: movsx      eax, bl
498732: add        eax, -0x37
498735: test       eax, eax
498737: jne        0x49876b
498739: mov        al, byte ptr [ecx]
49873b: inc        ecx
49873c: mov        byte ptr [ebp - 0x10], al
49873f: mov        dword ptr [ebp + 0xc], ecx
498742: cmp        al, 0x78
498744: je         0x498759
498746: cmp        al, 0x58
498748: je         0x498759
49874a: push       dword ptr [ebp - 0x10]
49874d: lea        ecx, [ebp + 0xc]
498750: call       0x48cf76
498755: push       8
498757: jmp        0x49876d
498759: mov        bl, byte ptr [ecx]
49875b: inc        ecx
49875c: test       esi, esi
49875e: mov        byte ptr [ebp - 4], bl
498761: mov        dword ptr [ebp + 0xc], ecx
498764: cmovne     edx, esi
498767: mov        esi, edx
498769: jmp        0x498775
49876b: push       0xa
49876d: test       esi, esi
49876f: pop        eax
... (919 more instructions in this function)
```

## Function #12 @ `0x44fc90` — 1370 insns, 3921 B

```asm
44fc90: push       ebp
44fc91: mov        ebp, esp
44fc93: mov        ecx, dword ptr [ebp + 0x10]
44fc96: sub        ecx, dword ptr [ebp + 0xc]
44fc99: mov        eax, dword ptr [ebp + 0x14]
44fc9c: cmp        ecx, eax
44fc9e: cmovb      eax, ecx
44fca1: pop        ebp
44fca2: ret        0x10
44fca5: push       8
44fca7: mov        eax, 0x4ae91b
44fcac: call       0x46a73b
44fcb1: push       0
44fcb3: lea        ecx, [ebp - 0x14]
44fcb6: call       0x44cbde
44fcbb: mov        esi, dword ptr [0x4d4a7c]
44fcc1: mov        ecx, 0x4d4a68
44fcc6: mov        dword ptr [ebp - 4], 0
44fccd: mov        dword ptr [ebp - 0x10], esi
44fcd0: call       0x44dafc
44fcd5: mov        ecx, dword ptr [ebp + 8]
44fcd8: push       eax
44fcd9: call       0x44dabb
44fcde: mov        edi, eax
44fce0: test       edi, edi
44fce2: jne        0x44fd27
44fce4: test       esi, esi
44fce6: je         0x44fcec
44fce8: mov        edi, esi
44fcea: jmp        0x44fd27
44fcec: push       dword ptr [ebp + 8]
44fcef: lea        eax, [ebp - 0x10]
44fcf2: push       eax
44fcf3: call       0x44fbc6
44fcf8: pop        ecx
44fcf9: pop        ecx
44fcfa: cmp        eax, -1
44fcfd: je         0x44fd37
44fcff: mov        edi, dword ptr [ebp - 0x10]
44fd02: mov        dword ptr [ebp - 0x10], edi
44fd05: push       edi
44fd06: mov        byte ptr [ebp - 4], 1
44fd0a: call       0x44ce23
44fd0f: mov        eax, dword ptr [edi]
44fd11: pop        ecx
44fd12: mov        esi, dword ptr [eax + 4]
44fd15: mov        ecx, esi
44fd17: call       dword ptr [0x4cb9d8]
44fd1d: mov        ecx, edi
44fd1f: call       esi
44fd21: mov        dword ptr [0x4d4a7c], edi
44fd27: lea        ecx, [ebp - 0x14]
44fd2a: call       0x44cc0f
44fd2f: mov        eax, edi
44fd31: call       0x46a7da
44fd36: ret        
44fd37: call       0x420e60
44fd3c: int3       
44fd3d: push       ebp
44fd3e: mov        ebp, esp
44fd40: push       edi
44fd41: mov        edi, dword ptr [ebp + 8]
44fd44: test       edi, edi
44fd46: je         0x44fd5c
44fd48: mov        eax, dword ptr [edi]
44fd4a: push       esi
44fd4b: push       1
44fd4d: mov        esi, dword ptr [eax]
44fd4f: mov        ecx, esi
44fd51: call       dword ptr [0x4cb9d8]
44fd57: mov        ecx, edi
44fd59: call       esi
44fd5b: pop        esi
44fd5c: pop        edi
44fd5d: pop        ebp
44fd5e: ret        4
44fd61: cmp        dword ptr [ecx], 0
44fd64: je         0x44fd6d
44fd66: push       dword ptr [ecx]
44fd68: call       0x44fd3d
44fd6d: ret        
44fd6e: push       0x5c
44fd70: mov        eax, 0x4ae828
44fd75: call       0x46a7a4
44fd7a: mov        dword ptr [ebp - 0x48], ecx
44fd7d: mov        ecx, dword ptr [ebp + 0x20]
44fd80: mov        eax, dword ptr [ebp + 8]
44fd83: mov        esi, dword ptr [ebp + 0x14]
44fd86: mov        ebx, dword ptr [ebp + 0x1c]
44fd89: mov        dword ptr [ebp - 0x68], eax
44fd8c: mov        dword ptr [ebp - 0x60], esi
44fd8f: mov        dword ptr [ebp - 0x4c], ebx
44fd92: mov        dword ptr [ebp - 0x44], ecx
44fd95: test       ecx, ecx
44fd97: je         0x44fda8
44fd99: mov        al, byte ptr [ebx]
44fd9b: cmp        al, 0x2b
44fd9d: je         0x44fda3
44fd9f: cmp        al, 0x2d
44fda1: jne        0x44fda8
44fda3: xor        edi, edi
44fda5: inc        edi
44fda6: jmp        0x44fdaa
44fda8: xor        edi, edi
44fdaa: mov        eax, dword ptr [esi + 0x14]
44fdad: mov        edx, 0x3000
44fdb2: and        eax, edx
44fdb4: cmp        eax, edx
44fdb6: je         0x44fdbf
44fdb8: mov        edx, 0x4c3260
44fdbd: jmp        0x44fde1
44fdbf: lea        eax, [edi + 2]
44fdc2: mov        edx, 0x4c2dfc
44fdc7: cmp        eax, ecx
44fdc9: ja         0x44fde1
44fdcb: cmp        byte ptr [ebx + edi], 0x30
44fdcf: jne        0x44fde1
44fdd1: mov        cl, byte ptr [ebx + edi + 1]
44fdd5: cmp        cl, 0x78
44fdd8: je         0x44fddf
44fdda: cmp        cl, 0x58
44fddd: jne        0x44fde1
44fddf: mov        edi, eax
44fde1: push       edx
44fde2: push       ebx
44fde3: call       0x49bef0
44fde8: mov        dword ptr [ebp - 0x5c], eax
44fdeb: push       0x2e
44fded: pop        eax
44fdee: mov        word ptr [ebp - 0x50], ax
44fdf2: call       0x49b3b1
44fdf7: mov        eax, dword ptr [eax]
44fdf9: mov        al, byte ptr [eax]
44fdfb: mov        byte ptr [ebp - 0x50], al
44fdfe: lea        eax, [ebp - 0x50]
44fe01: push       eax
44fe02: push       ebx
44fe03: call       0x49bef0
44fe08: add        esp, 0x10
44fe0b: lea        ecx, [ebp - 0x58]
44fe0e: mov        ebx, eax
44fe10: push       dword ptr [esi + 0x30]
44fe13: call       0x44da78
44fe18: lea        eax, [ebp - 0x58]
44fe1b: mov        dword ptr [ebp - 4], 0
44fe22: push       eax
44fe23: call       0x44dd6e
44fe28: pop        ecx
44fe29: lea        ecx, [ebp - 0x58]
44fe2c: mov        dword ptr [ebp - 4], 0xffffffff
44fe33: mov        esi, eax
44fe35: call       0x44cc82
44fe3a: push       0
44fe3c: push       dword ptr [ebp - 0x44]
44fe3f: lea        ecx, [ebp - 0x28]
44fe42: call       0x44d43f
44fe47: cmp        dword ptr [ebp - 0x14], 0xf
44fe4b: lea        eax, [ebp - 0x28]
44fe4e: mov        ecx, dword ptr [ebp - 0x4c]
44fe51: cmova      eax, dword ptr [ebp - 0x28]
44fe55: push       eax
44fe56: mov        eax, dword ptr [ebp - 0x44]
44fe59: add        eax, ecx
44fe5b: mov        dword ptr [ebp - 4], 1
44fe62: push       eax
44fe63: push       ecx
44fe64: mov        ecx, esi
44fe66: call       0x44db44
44fe6b: mov        eax, dword ptr [ebp - 0x60]
44fe6e: lea        ecx, [ebp - 0x58]
44fe71: push       dword ptr [eax + 0x30]
44fe74: call       0x44da78
44fe79: lea        eax, [ebp - 0x58]
44fe7c: mov        byte ptr [ebp - 4], 2
44fe80: push       eax
44fe81: call       0x44fb2e
44fe86: pop        ecx
44fe87: mov        esi, eax
44fe89: mov        byte ptr [ebp - 4], 1
44fe8d: lea        ecx, [ebp - 0x58]
44fe90: mov        dword ptr [ebp - 0x4c], esi
44fe93: call       0x44cc82
44fe98: mov        eax, dword ptr [esi]
44fe9a: mov        esi, dword ptr [eax + 0x14]
44fe9d: lea        eax, [ebp - 0x40]
44fea0: push       eax
44fea1: mov        ecx, esi
44fea3: call       dword ptr [0x4cb9d8]
44fea9: mov        ecx, dword ptr [ebp - 0x4c]
44feac: call       esi
44feae: mov        esi, dword ptr [ebp - 0x4c]
44feb1: mov        ecx, esi
44feb3: mov        byte ptr [ebp - 4], 3
44feb7: call       0x44f8f5
44febc: mov        byte ptr [ebp - 0x4c], al
44febf: mov        eax, dword ptr [ebp - 0x44]
44fec2: cmp        ebx, eax
44fec4: je         0x44fee0
44fec6: mov        ecx, esi
44fec8: call       0x44f8dd
44fecd: cmp        dword ptr [ebp - 0x14], 0xf
44fed1: mov        cl, al
44fed3: lea        eax, [ebp - 0x28]
44fed6: cmova      eax, dword ptr [ebp - 0x28]
44feda: mov        byte ptr [eax + ebx], cl
44fedd: mov        eax, dword ptr [ebp - 0x44]
44fee0: cmp        byte ptr [ebp + 0x24], 0
44fee4: je         0x44ff27
44fee6: cmp        ebx, eax
44fee8: lea        esi, [ebp - 0x40]
44feeb: cmove      ebx, dword ptr [ebp - 0x5c]
44feef: cmp        dword ptr [ebp - 0x2c], 0xf
44fef3: cmova      esi, dword ptr [ebp - 0x40]
44fef7: jmp        0x44ff21
44fef9: test       al, al
44fefb: jle        0x44ff27
44fefd: movsx      ecx, byte ptr [esi]
44ff00: mov        eax, ebx
44ff02: sub        eax, edi
44ff04: cmp        ecx, eax
44ff06: jae        0x44ff27
44ff08: push       dword ptr [ebp - 0x4c]
44ff0b: sub        ebx, ecx
44ff0d: lea        ecx, [ebp - 0x28]
44ff10: push       1
44ff12: push       ebx
44ff13: call       0x44d581
44ff18: lea        eax, [esi + 1]
44ff1b: cmp        byte ptr [eax], 0
44ff1e: cmovg      esi, eax
44ff21: mov        al, byte ptr [esi]
44ff23: cmp        al, 0x7f
44ff25: jne        0x44fef9
44ff27: mov        ebx, dword ptr [ebp - 0x60]
44ff2a: mov        eax, dword ptr [ebp - 0x18]
44ff2d: mov        dword ptr [ebp - 0x44], eax
44ff30: cmp        dword ptr [ebx + 0x24], 0
44ff34: jl         0x44ff49
44ff36: jg         0x44ff3e
44ff38: cmp        dword ptr [ebx + 0x20], 0
44ff3c: jbe        0x44ff49
44ff3e: mov        esi, dword ptr [ebx + 0x20]
44ff41: cmp        esi, eax
44ff43: jbe        0x44ff49
44ff45: sub        esi, eax
44ff47: jmp        0x44ff4b
44ff49: xor        esi, esi
44ff4b: mov        eax, dword ptr [ebx + 0x14]
44ff4e: and        eax, 0x1c0
44ff53: cmp        eax, 0x40
44ff56: je         0x44ffe9
44ff5c: cmp        eax, 0x100
44ff61: je         0x44ffa6
44ff63: push       esi
44ff64: push       dword ptr [ebp + 0x18]
44ff67: lea        eax, [ebp - 0x58]
44ff6a: push       dword ptr [ebp + 0x10]
44ff6d: push       dword ptr [ebp + 0xc]
44ff70: push       eax
44ff71: push       dword ptr [ebp - 0x48]
44ff74: call       0x44f7f5
44ff79: xor        esi, esi
44ff7b: cmp        dword ptr [ebp - 0x14], 0xf
44ff7f: push       edi
44ff80: mov        edx, dword ptr [eax]
44ff82: mov        ecx, dword ptr [eax + 4]
44ff85: lea        eax, [ebp - 0x28]
44ff88: cmova      eax, dword ptr [ebp - 0x28]
44ff8c: push       eax
44ff8d: push       ecx
44ff8e: push       edx
44ff8f: lea        eax, [ebp - 0x58]
44ff92: mov        dword ptr [ebp + 0xc], edx
44ff95: push       eax
44ff96: push       dword ptr [ebp - 0x48]
44ff99: mov        dword ptr [ebp + 0x10], ecx
44ff9c: call       0x44f7c2
44ffa1: add        esp, 0x30
44ffa4: jmp        0x45000b
44ffa6: cmp        dword ptr [ebp - 0x14], 0xf
44ffaa: lea        eax, [ebp - 0x28]
44ffad: push       edi
44ffae: cmova      eax, dword ptr [ebp - 0x28]
44ffb2: push       eax
44ffb3: push       dword ptr [ebp + 0x10]
44ffb6: lea        eax, [ebp - 0x58]
44ffb9: push       dword ptr [ebp + 0xc]
44ffbc: push       eax
44ffbd: push       dword ptr [ebp - 0x48]
44ffc0: call       0x44f7c2
44ffc5: push       esi
44ffc6: push       dword ptr [ebp + 0x18]
44ffc9: mov        ecx, dword ptr [eax]
44ffcb: mov        eax, dword ptr [eax + 4]
44ffce: push       eax
44ffcf: mov        dword ptr [ebp + 0x10], eax
44ffd2: lea        eax, [ebp - 0x58]
44ffd5: push       ecx
44ffd6: push       eax
44ffd7: push       dword ptr [ebp - 0x48]
44ffda: mov        dword ptr [ebp + 0xc], ecx
44ffdd: call       0x44f7f5
44ffe2: add        esp, 0x30
44ffe5: xor        esi, esi
44ffe7: jmp        0x45000b
44ffe9: cmp        dword ptr [ebp - 0x14], 0xf
44ffed: lea        eax, [ebp - 0x28]
44fff0: push       edi
44fff1: cmova      eax, dword ptr [ebp - 0x28]
44fff5: push       eax
44fff6: push       dword ptr [ebp + 0x10]
44fff9: lea        eax, [ebp - 0x58]
44fffc: push       dword ptr [ebp + 0xc]
44ffff: push       eax
450000: push       dword ptr [ebp - 0x48]
450003: call       0x44f7c2
450008: add        esp, 0x18
45000b: mov        edx, dword ptr [eax + 4]
45000e: mov        ecx, dword ptr [eax]
450010: lea        eax, [ebp - 0x28]
450013: cmp        dword ptr [ebp - 0x14], 0xf
450017: mov        dword ptr [ebp + 0xc], ecx
45001a: cmova      eax, dword ptr [ebp - 0x28]
45001e: sub        dword ptr [ebp - 0x44], edi
450021: add        eax, edi
450023: push       dword ptr [ebp - 0x44]
450026: mov        edi, dword ptr [ebp - 0x48]
450029: push       eax
45002a: push       edx
45002b: push       ecx
45002c: lea        eax, [ebp - 0x64]
45002f: mov        dword ptr [ebp + 0x10], edx
450032: push       eax
450033: push       edi
450034: call       0x44f7c2
450039: push       esi
45003a: push       dword ptr [ebp + 0x18]
45003d: mov        esi, dword ptr [ebp - 0x68]
450040: mov        ecx, dword ptr [eax]
450042: mov        eax, dword ptr [eax + 4]
450045: push       eax
450046: push       ecx
450047: push       esi
450048: push       edi
450049: mov        dword ptr [ebp + 0xc], ecx
45004c: mov        dword ptr [ebp + 0x10], eax
45004f: mov        dword ptr [ebx + 0x20], 0
450056: mov        dword ptr [ebx + 0x24], 0
45005d: call       0x44f7f5
450062: add        esp, 0x30
450065: lea        ecx, [ebp - 0x40]
450068: call       0x44d6c4
45006d: lea        ecx, [ebp - 0x28]
450070: call       0x44d6c4
450075: mov        eax, esi
450077: call       0x46a7ee
45007c: ret        0x20
45007f: push       0x6c
450081: mov        eax, 0x4ae8df
450086: call       0x46a7a4
45008b: mov        eax, dword ptr [ebp + 8]
45008e: mov        ebx, dword ptr [ebp + 0xc]
450091: mov        dword ptr [ebp - 0x74], eax
450094: mov        eax, dword ptr [ebp + 0x10]
450097: mov        dword ptr [ebp - 0x6c], eax
45009a: mov        eax, dword ptr [ebp + 0x18]
45009d: push       eax
45009e: mov        dword ptr [ebp - 0x78], eax
4500a1: call       0x44fb2e
4500a6: mov        edi, eax
4500a8: lea        eax, [ebp - 0x5c]
4500ab: pop        ecx
4500ac: push       eax
4500ad: mov        ecx, dword ptr [edi]
4500af: mov        esi, dword ptr [ecx + 0x14]
4500b2: mov        ecx, esi
4500b4: call       dword ptr [0x4cb9d8]
4500ba: mov        ecx, edi
4500bc: call       esi
4500be: cmp        dword ptr [ebp - 0x4c], 0
4500c2: mov        dword ptr [ebp - 4], 0
4500c9: jne        0x4500d1
4500cb: mov        byte ptr [ebp - 0x5e], 0
4500cf: jmp        0x4500db
4500d1: mov        ecx, edi
4500d3: call       0x44f8f5
4500d8: mov        byte ptr [ebp - 0x5e], al
4500db: push       dword ptr [ebp - 0x78]
4500de: call       0x44dd6e
4500e3: mov        edi, eax
4500e5: lea        eax, [ebp - 0x2c]
4500e8: pop        ecx
4500e9: push       eax
4500ea: push       0x4b2173
4500ef: mov        ecx, dword ptr [edi]
4500f1: push       0x4b2158
4500f6: mov        esi, dword ptr [ecx + 0x1c]
4500f9: mov        ecx, esi
4500fb: call       dword ptr [0x4cb9d8]
450101: mov        ecx, edi
450103: call       esi
450105: xor        al, al
450107: mov        byte ptr [ebp - 0x5f], al
45010a: cmp        byte ptr [ebp - 0x5e], al
45010d: je         0x450140
45010f: mov        esi, dword ptr [ebp - 0x6c]
450112: jmp        0x450134
450114: cmp        byte ptr [ebx + 4], 0
450118: jne        0x450121
45011a: mov        ecx, ebx
45011c: call       0x44ea59
450121: mov        al, byte ptr [ebp - 0x5e]
450124: cmp        byte ptr [ebx + 5], al
450127: jne        0x450140
450129: mov        ecx, ebx
45012b: call       0x44ea35
450130: mov        byte ptr [ebp - 0x5f], 1
450134: push       esi
450135: mov        ecx, ebx
450137: call       0x44e9fb
45013c: test       al, al
45013e: je         0x450114
450140: mov        esi, dword ptr [ebp - 0x74]
450143: mov        ecx, ebx
450145: push       dword ptr [ebp - 0x6c]
450148: mov        edi, esi
45014a: mov        dword ptr [ebp - 0x70], edi
45014d: call       0x44e9fb
450152: test       al, al
450154: jne        0x450194
450156: cmp        byte ptr [ebx + 4], al
450159: jne        0x450162
45015b: mov        ecx, ebx
45015d: call       0x44ea59
450162: mov        al, byte ptr [ebx + 5]
450165: cmp        al, byte ptr [ebp - 0x15]
450168: jne        0x45016f
45016a: mov        byte ptr [esi], 0x2b
45016d: jmp        0x450187
45016f: cmp        byte ptr [ebx + 4], 0
450173: jne        0x45017c
450175: mov        ecx, ebx
450177: call       0x44ea59
45017c: mov        al, byte ptr [ebx + 5]
45017f: cmp        al, byte ptr [ebp - 0x16]
450182: jne        0x450194
450184: mov        byte ptr [esi], 0x2d
450187: lea        edi, [esi + 1]
45018a: mov        ecx, ebx
45018c: mov        dword ptr [ebp - 0x70], edi
45018f: call       0x44ea35
450194: cmp        byte ptr [ebp - 0x5e], 0
450198: mov        esi, dword ptr [ebp - 0x6c]
45019b: je         0x4501cb
45019d: jmp        0x4501bf
45019f: cmp        byte ptr [ebx + 4], 0
4501a3: jne        0x4501ac
4501a5: mov        ecx, ebx
4501a7: call       0x44ea59
4501ac: mov        al, byte ptr [ebp - 0x5e]
4501af: cmp        byte ptr [ebx + 5], al
4501b2: jne        0x4501cb
4501b4: mov        ecx, ebx
4501b6: call       0x44ea35
4501bb: mov        byte ptr [ebp - 0x5f], 1
4501bf: push       esi
4501c0: mov        ecx, ebx
4501c2: call       0x44e9fb
4501c7: test       al, al
4501c9: je         0x45019f
4501cb: mov        eax, dword ptr [ebp + 0x14]
4501ce: and        eax, 0xe00
4501d3: push       8
4501d5: pop        ecx
4501d6: cmp        eax, 0x400
4501db: jne        0x4501e2
4501dd: mov        byte ptr [ebp - 0x5d], cl
4501e0: jmp        0x4501fb
4501e2: cmp        eax, 0x800
4501e7: jne        0x4501ef
4501e9: mov        byte ptr [ebp - 0x5d], 0x10
4501ed: jmp        0x4501fb
4501ef: test       eax, eax
4501f1: sete       al
4501f4: dec        al
4501f6: and        al, 0xa
4501f8: mov        byte ptr [ebp - 0x5d], al
4501fb: xor        al, al
4501fd: mov        ecx, ebx
4501ff: push       esi
450200: mov        byte ptr [ebp - 0x60], al
450203: mov        byte ptr [ebp - 0x68], al
450206: mov        byte ptr [ebp - 0x61], al
450209: call       0x44e9fb
45020e: test       al, al
450210: jne        0x4502a2
450216: cmp        byte ptr [ebx + 4], al
450219: jne        0x450222
45021b: mov        ecx, ebx
45021d: call       0x44ea59
... (870 more instructions in this function)
```

## Function #13 @ `0x462a20` — 1351 insns, 3443 B

```asm
462a20: push       ebp
462a21: mov        ebp, esp
462a23: sub        esp, 0x24
462a26: mov        eax, dword ptr [0x4d2340]
462a2b: xor        eax, ebp
462a2d: mov        dword ptr [ebp - 4], eax
462a30: push       esi
462a31: push       edi
462a32: mov        edi, dword ptr [ebp + 8]
462a35: xorps      xmm0, xmm0
462a38: push       0x3a
462a3a: push       edi
462a3b: movups     xmmword ptr [ebp - 0x24], xmm0
462a3f: movups     xmmword ptr [ebp - 0x14], xmm0
462a43: call       0x485e00
462a48: mov        esi, eax
462a4a: add        esp, 8
462a4d: test       esi, esi
462a4f: je         0x462a62
462a51: sub        esi, edi
462a53: cmp        esi, 0x1f
462a56: jae        0x462a5b
462a58: push       esi
462a59: jmp        0x462aa8
462a5b: mov        esi, 0x1f
462a60: jmp        0x462a89
462a62: mov        ecx, edi
462a64: lea        edx, [ecx + 1]
462a67: mov        al, byte ptr [ecx]
462a69: inc        ecx
462a6a: test       al, al
462a6c: jne        0x462a67
462a6e: sub        ecx, edx
462a70: cmp        ecx, 0x1f
462a73: jae        0x462aa2
462a75: mov        esi, edi
462a77: lea        ecx, [esi + 1]
462a7a: nop        word ptr [eax + eax]
462a80: mov        al, byte ptr [esi]
462a82: inc        esi
462a83: test       al, al
462a85: jne        0x462a80
462a87: sub        esi, ecx
462a89: push       esi
462a8a: lea        eax, [ebp - 0x24]
462a8d: push       edi
462a8e: push       eax
462a8f: call       0x49c120
462a94: add        esp, 0xc
462a97: cmp        esi, 0x20
462a9a: jae        0x46378e
462aa0: jmp        0x462ab5
462aa2: mov        esi, 0x1f
462aa7: push       esi
462aa8: lea        eax, [ebp - 0x24]
462aab: push       edi
462aac: push       eax
462aad: call       0x49c120
462ab2: add        esp, 0xc
462ab5: pop        edi
462ab6: mov        byte ptr [ebp + esi - 0x24], 0
462abb: lea        ecx, [ebp - 0x24]
462abe: mov        eax, 0x4c3c0c
462ac3: pop        esi
462ac4: mov        dl, byte ptr [eax]
462ac6: cmp        dl, byte ptr [ecx]
462ac8: jne        0x462ae4
462aca: test       dl, dl
462acc: je         0x462ae0
462ace: mov        dl, byte ptr [eax + 1]
462ad1: cmp        dl, byte ptr [ecx + 1]
462ad4: jne        0x462ae4
462ad6: add        eax, 2
462ad9: add        ecx, 2
462adc: test       dl, dl
462ade: jne        0x462ac4
462ae0: xor        eax, eax
462ae2: jmp        0x462ae9
462ae4: sbb        eax, eax
462ae6: or         eax, 1
462ae9: test       eax, eax
462aeb: jne        0x462b00
462aed: mov        eax, 0x8001
462af2: mov        ecx, dword ptr [ebp - 4]
462af5: xor        ecx, ebp
462af7: call       0x44c771
462afc: mov        esp, ebp
462afe: pop        ebp
462aff: ret        
462b00: lea        ecx, [ebp - 0x24]
462b03: mov        eax, 0x4c3acc
462b08: mov        dl, byte ptr [eax]
462b0a: cmp        dl, byte ptr [ecx]
462b0c: jne        0x462b28
462b0e: test       dl, dl
462b10: je         0x462b24
462b12: mov        dl, byte ptr [eax + 1]
462b15: cmp        dl, byte ptr [ecx + 1]
462b18: jne        0x462b28
462b1a: add        eax, 2
462b1d: add        ecx, 2
462b20: test       dl, dl
462b22: jne        0x462b08
462b24: xor        eax, eax
462b26: jmp        0x462b2d
462b28: sbb        eax, eax
462b2a: or         eax, 1
462b2d: test       eax, eax
462b2f: jne        0x462b44
462b31: mov        eax, 0x8002
462b36: mov        ecx, dword ptr [ebp - 4]
462b39: xor        ecx, ebp
462b3b: call       0x44c771
462b40: mov        esp, ebp
462b42: pop        ebp
462b43: ret        
462b44: lea        ecx, [ebp - 0x24]
462b47: mov        eax, 0x4c3a3c
462b4c: nop        dword ptr [eax]
462b50: mov        dl, byte ptr [eax]
462b52: cmp        dl, byte ptr [ecx]
462b54: jne        0x462b70
462b56: test       dl, dl
462b58: je         0x462b6c
462b5a: mov        dl, byte ptr [eax + 1]
462b5d: cmp        dl, byte ptr [ecx + 1]
462b60: jne        0x462b70
462b62: add        eax, 2
462b65: add        ecx, 2
462b68: test       dl, dl
462b6a: jne        0x462b50
462b6c: xor        eax, eax
462b6e: jmp        0x462b75
462b70: sbb        eax, eax
462b72: or         eax, 1
462b75: test       eax, eax
462b77: jne        0x462b8c
462b79: mov        eax, 0x8003
462b7e: mov        ecx, dword ptr [ebp - 4]
462b81: xor        ecx, ebp
462b83: call       0x44c771
462b88: mov        esp, ebp
462b8a: pop        ebp
462b8b: ret        
462b8c: lea        ecx, [ebp - 0x24]
462b8f: mov        eax, 0x4c37b4
462b94: mov        dl, byte ptr [eax]
462b96: cmp        dl, byte ptr [ecx]
462b98: jne        0x462bb4
462b9a: test       dl, dl
462b9c: je         0x462bb0
462b9e: mov        dl, byte ptr [eax + 1]
462ba1: cmp        dl, byte ptr [ecx + 1]
462ba4: jne        0x462bb4
462ba6: add        eax, 2
462ba9: add        ecx, 2
462bac: test       dl, dl
462bae: jne        0x462b94
462bb0: xor        eax, eax
462bb2: jmp        0x462bb9
462bb4: sbb        eax, eax
462bb6: or         eax, 1
462bb9: test       eax, eax
462bbb: je         0x46377b
462bc1: lea        ecx, [ebp - 0x24]
462bc4: mov        eax, 0x4c3d24
462bc9: nop        dword ptr [eax]
462bd0: mov        dl, byte ptr [eax]
462bd2: cmp        dl, byte ptr [ecx]
462bd4: jne        0x462bf0
462bd6: test       dl, dl
462bd8: je         0x462bec
462bda: mov        dl, byte ptr [eax + 1]
462bdd: cmp        dl, byte ptr [ecx + 1]
462be0: jne        0x462bf0
462be2: add        eax, 2
462be5: add        ecx, 2
462be8: test       dl, dl
462bea: jne        0x462bd0
462bec: xor        eax, eax
462bee: jmp        0x462bf5
462bf0: sbb        eax, eax
462bf2: or         eax, 1
462bf5: test       eax, eax
462bf7: je         0x46377b
462bfd: lea        ecx, [ebp - 0x24]
462c00: mov        eax, 0x4c377c
462c05: mov        dl, byte ptr [eax]
462c07: cmp        dl, byte ptr [ecx]
462c09: jne        0x462c25
462c0b: test       dl, dl
462c0d: je         0x462c21
462c0f: mov        dl, byte ptr [eax + 1]
462c12: cmp        dl, byte ptr [ecx + 1]
462c15: jne        0x462c25
462c17: add        eax, 2
462c1a: add        ecx, 2
462c1d: test       dl, dl
462c1f: jne        0x462c05
462c21: xor        eax, eax
462c23: jmp        0x462c2a
462c25: sbb        eax, eax
462c27: or         eax, 1
462c2a: test       eax, eax
462c2c: jne        0x462c41
462c2e: mov        eax, 0x8005
462c33: mov        ecx, dword ptr [ebp - 4]
462c36: xor        ecx, ebp
462c38: call       0x44c771
462c3d: mov        esp, ebp
462c3f: pop        ebp
462c40: ret        
462c41: lea        ecx, [ebp - 0x24]
462c44: mov        eax, 0x4c2f58
462c49: nop        dword ptr [eax]
462c50: mov        dl, byte ptr [eax]
462c52: cmp        dl, byte ptr [ecx]
462c54: jne        0x462c70
462c56: test       dl, dl
462c58: je         0x462c6c
462c5a: mov        dl, byte ptr [eax + 1]
462c5d: cmp        dl, byte ptr [ecx + 1]
462c60: jne        0x462c70
462c62: add        eax, 2
462c65: add        ecx, 2
462c68: test       dl, dl
462c6a: jne        0x462c50
462c6c: xor        eax, eax
462c6e: jmp        0x462c75
462c70: sbb        eax, eax
462c72: or         eax, 1
462c75: test       eax, eax
462c77: jne        0x462c8c
462c79: mov        eax, 0x2400
462c7e: mov        ecx, dword ptr [ebp - 4]
462c81: xor        ecx, ebp
462c83: call       0x44c771
462c88: mov        esp, ebp
462c8a: pop        ebp
462c8b: ret        
462c8c: lea        ecx, [ebp - 0x24]
462c8f: mov        eax, 0x4c2f38
462c94: mov        dl, byte ptr [eax]
462c96: cmp        dl, byte ptr [ecx]
462c98: jne        0x462cb4
462c9a: test       dl, dl
462c9c: je         0x462cb0
462c9e: mov        dl, byte ptr [eax + 1]
462ca1: cmp        dl, byte ptr [ecx + 1]
462ca4: jne        0x462cb4
462ca6: add        eax, 2
462ca9: add        ecx, 2
462cac: test       dl, dl
462cae: jne        0x462c94
462cb0: xor        eax, eax
462cb2: jmp        0x462cb9
462cb4: sbb        eax, eax
462cb6: or         eax, 1
462cb9: test       eax, eax
462cbb: jne        0x462cd0
462cbd: mov        eax, 0x2200
462cc2: mov        ecx, dword ptr [ebp - 4]
462cc5: xor        ecx, ebp
462cc7: call       0x44c771
462ccc: mov        esp, ebp
462cce: pop        ebp
462ccf: ret        
462cd0: lea        ecx, [ebp - 0x24]
462cd3: mov        eax, 0x4c2f48
462cd8: mov        dl, byte ptr [eax]
462cda: cmp        dl, byte ptr [ecx]
462cdc: jne        0x462cf8
462cde: test       dl, dl
462ce0: je         0x462cf4
462ce2: mov        dl, byte ptr [eax + 1]
462ce5: cmp        dl, byte ptr [ecx + 1]
462ce8: jne        0x462cf8
462cea: add        eax, 2
462ced: add        ecx, 2
462cf0: test       dl, dl
462cf2: jne        0x462cd8
462cf4: xor        eax, eax
462cf6: jmp        0x462cfd
462cf8: sbb        eax, eax
462cfa: or         eax, 1
462cfd: test       eax, eax
462cff: jne        0x462d14
462d01: mov        eax, 0x2000
462d06: mov        ecx, dword ptr [ebp - 4]
462d09: xor        ecx, ebp
462d0b: call       0x44c771
462d10: mov        esp, ebp
462d12: pop        ebp
462d13: ret        
462d14: lea        ecx, [ebp - 0x24]
462d17: mov        eax, 0x4c2a8c
462d1c: nop        dword ptr [eax]
462d20: mov        dl, byte ptr [eax]
462d22: cmp        dl, byte ptr [ecx]
462d24: jne        0x462d40
462d26: test       dl, dl
462d28: je         0x462d3c
462d2a: mov        dl, byte ptr [eax + 1]
462d2d: cmp        dl, byte ptr [ecx + 1]
462d30: jne        0x462d40
462d32: add        eax, 2
462d35: add        ecx, 2
462d38: test       dl, dl
462d3a: jne        0x462d20
462d3c: xor        eax, eax
462d3e: jmp        0x462d45
462d40: sbb        eax, eax
462d42: or         eax, 1
462d45: test       eax, eax
462d47: jne        0x462d5c
462d49: mov        eax, 0xa400
462d4e: mov        ecx, dword ptr [ebp - 4]
462d51: xor        ecx, ebp
462d53: call       0x44c771
462d58: mov        esp, ebp
462d5a: pop        ebp
462d5b: ret        
462d5c: lea        ecx, [ebp - 0x24]
462d5f: mov        eax, 0x4c2d1c
462d64: mov        dl, byte ptr [eax]
462d66: cmp        dl, byte ptr [ecx]
462d68: jne        0x462d84
462d6a: test       dl, dl
462d6c: je         0x462d80
462d6e: mov        dl, byte ptr [eax + 1]
462d71: cmp        dl, byte ptr [ecx + 1]
462d74: jne        0x462d84
462d76: add        eax, 2
462d79: add        ecx, 2
462d7c: test       dl, dl
462d7e: jne        0x462d64
462d80: xor        eax, eax
462d82: jmp        0x462d89
462d84: sbb        eax, eax
462d86: or         eax, 1
462d89: test       eax, eax
462d8b: jne        0x462da0
462d8d: mov        eax, 0x6601
462d92: mov        ecx, dword ptr [ebp - 4]
462d95: xor        ecx, ebp
462d97: call       0x44c771
462d9c: mov        esp, ebp
462d9e: pop        ebp
462d9f: ret        
462da0: lea        ecx, [ebp - 0x24]
462da3: mov        eax, 0x4c3c78
462da8: mov        dl, byte ptr [eax]
462daa: cmp        dl, byte ptr [ecx]
462dac: jne        0x462dc8
462dae: test       dl, dl
462db0: je         0x462dc4
462db2: mov        dl, byte ptr [eax + 1]
462db5: cmp        dl, byte ptr [ecx + 1]
462db8: jne        0x462dc8
462dba: add        eax, 2
462dbd: add        ecx, 2
462dc0: test       dl, dl
462dc2: jne        0x462da8
462dc4: xor        eax, eax
462dc6: jmp        0x462dcd
462dc8: sbb        eax, eax
462dca: or         eax, 1
462dcd: test       eax, eax
462dcf: jne        0x462de4
462dd1: mov        eax, 0x6609
462dd6: mov        ecx, dword ptr [ebp - 4]
462dd9: xor        ecx, ebp
462ddb: call       0x44c771
462de0: mov        esp, ebp
462de2: pop        ebp
462de3: ret        
462de4: lea        ecx, [ebp - 0x24]
462de7: mov        eax, 0x4c2d28
462dec: nop        dword ptr [eax]
462df0: mov        dl, byte ptr [eax]
462df2: cmp        dl, byte ptr [ecx]
462df4: jne        0x462e10
462df6: test       dl, dl
462df8: je         0x462e0c
462dfa: mov        dl, byte ptr [eax + 1]
462dfd: cmp        dl, byte ptr [ecx + 1]
462e00: jne        0x462e10
462e02: add        eax, 2
462e05: add        ecx, 2
462e08: test       dl, dl
462e0a: jne        0x462df0
462e0c: xor        eax, eax
462e0e: jmp        0x462e15
462e10: sbb        eax, eax
462e12: or         eax, 1
462e15: test       eax, eax
462e17: jne        0x462e2c
462e19: mov        eax, 0x6603
462e1e: mov        ecx, dword ptr [ebp - 4]
462e21: xor        ecx, ebp
462e23: call       0x44c771
462e28: mov        esp, ebp
462e2a: pop        ebp
462e2b: ret        
462e2c: lea        ecx, [ebp - 0x24]
462e2f: mov        eax, 0x4c2a9c
462e34: mov        dl, byte ptr [eax]
462e36: cmp        dl, byte ptr [ecx]
462e38: jne        0x462e54
462e3a: test       dl, dl
462e3c: je         0x462e50
462e3e: mov        dl, byte ptr [eax + 1]
462e41: cmp        dl, byte ptr [ecx + 1]
462e44: jne        0x462e54
462e46: add        eax, 2
462e49: add        ecx, 2
462e4c: test       dl, dl
462e4e: jne        0x462e34
462e50: xor        eax, eax
462e52: jmp        0x462e59
462e54: sbb        eax, eax
462e56: or         eax, 1
462e59: test       eax, eax
462e5b: jne        0x462e70
462e5d: mov        eax, 0x6604
462e62: mov        ecx, dword ptr [ebp - 4]
462e65: xor        ecx, ebp
462e67: call       0x44c771
462e6c: mov        esp, ebp
462e6e: pop        ebp
462e6f: ret        
462e70: lea        ecx, [ebp - 0x24]
462e73: mov        eax, 0x4c3c18
462e78: mov        dl, byte ptr [eax]
462e7a: cmp        dl, byte ptr [ecx]
462e7c: jne        0x462e98
462e7e: test       dl, dl
462e80: je         0x462e94
462e82: mov        dl, byte ptr [eax + 1]
462e85: cmp        dl, byte ptr [ecx + 1]
462e88: jne        0x462e98
462e8a: add        eax, 2
462e8d: add        ecx, 2
462e90: test       dl, dl
462e92: jne        0x462e78
462e94: xor        eax, eax
462e96: jmp        0x462e9d
462e98: sbb        eax, eax
462e9a: or         eax, 1
462e9d: test       eax, eax
462e9f: jne        0x462eb4
462ea1: mov        eax, 0x6602
462ea6: mov        ecx, dword ptr [ebp - 4]
462ea9: xor        ecx, ebp
462eab: call       0x44c771
462eb0: mov        esp, ebp
462eb2: pop        ebp
462eb3: ret        
462eb4: lea        ecx, [ebp - 0x24]
462eb7: mov        eax, 0x4c3ad8
462ebc: nop        dword ptr [eax]
462ec0: mov        dl, byte ptr [eax]
462ec2: cmp        dl, byte ptr [ecx]
462ec4: jne        0x462ee0
462ec6: test       dl, dl
462ec8: je         0x462edc
462eca: mov        dl, byte ptr [eax + 1]
462ecd: cmp        dl, byte ptr [ecx + 1]
462ed0: jne        0x462ee0
462ed2: add        eax, 2
462ed5: add        ecx, 2
462ed8: test       dl, dl
462eda: jne        0x462ec0
462edc: xor        eax, eax
462ede: jmp        0x462ee5
462ee0: sbb        eax, eax
462ee2: or         eax, 1
462ee5: test       eax, eax
462ee7: jne        0x462efc
462ee9: mov        eax, 0x6801
462eee: mov        ecx, dword ptr [ebp - 4]
462ef1: xor        ecx, ebp
462ef3: call       0x44c771
462ef8: mov        esp, ebp
462efa: pop        ebp
462efb: ret        
462efc: lea        ecx, [ebp - 0x24]
462eff: mov        eax, 0x4c30b0
462f04: mov        dl, byte ptr [eax]
462f06: cmp        dl, byte ptr [ecx]
462f08: jne        0x462f24
462f0a: test       dl, dl
462f0c: je         0x462f20
462f0e: mov        dl, byte ptr [eax + 1]
462f11: cmp        dl, byte ptr [ecx + 1]
462f14: jne        0x462f24
462f16: add        eax, 2
462f19: add        ecx, 2
462f1c: test       dl, dl
462f1e: jne        0x462f04
... (851 more instructions in this function)
```

## Function #14 @ `0x48a307` — 1341 insns, 3666 B

```asm
48a307: mov        edi, edi
48a309: push       ebx
48a30a: push       edi
48a30b: mov        edi, ecx
48a30d: push       dword ptr [edi + 0x28]
48a310: movzx      eax, byte ptr [edi + 0x2d]
48a314: lea        ebx, [edi + 0x3c]
48a317: push       eax
48a318: push       dword ptr [edi + 4]
48a31b: push       dword ptr [edi]
48a31d: call       0x48b9e7
48a322: mov        ecx, dword ptr [edi + 0x10]
48a325: add        esp, 0x10
48a328: test       al, al
48a32a: lea        eax, [ecx + 4]
48a32d: je         0x48a365
48a32f: push       esi
48a330: mov        dword ptr [edi + 0x10], eax
48a333: movzx      esi, word ptr [ecx]
48a336: mov        ecx, ebx
48a338: call       0x48b963
48a33d: push       dword ptr [edi + 8]
48a340: mov        ecx, dword ptr [ebx + 0x404]
48a346: test       ecx, ecx
48a348: push       esi
48a349: push       eax
48a34a: cmove      ecx, ebx
48a34d: lea        eax, [edi + 0x34]
48a350: push       ecx
48a351: push       eax
48a352: call       0x4a2a56
48a357: add        esp, 0x14
48a35a: pop        esi
48a35b: test       eax, eax
48a35d: je         0x48a37e
48a35f: mov        byte ptr [edi + 0x2c], 1
48a363: jmp        0x48a37e
48a365: mov        edx, dword ptr [ebx + 0x404]
48a36b: test       edx, edx
48a36d: mov        dword ptr [edi + 0x10], eax
48a370: mov        al, byte ptr [ecx]
48a372: cmove      edx, ebx
48a375: mov        byte ptr [edx], al
48a377: mov        dword ptr [edi + 0x34], 1
48a37e: mov        ecx, dword ptr [ebx + 0x404]
48a384: mov        al, 1
48a386: test       ecx, ecx
48a388: cmove      ecx, ebx
48a38b: mov        dword ptr [edi + 0x30], ecx
48a38e: pop        edi
48a38f: pop        ebx
48a390: ret        4
48a393: mov        edi, edi
48a395: push       ebp
48a396: mov        ebp, esp
48a398: push       ecx
48a399: push       ecx
48a39a: push       ebx
48a39b: push       edi
48a39c: mov        edi, ecx
48a39e: mov        edx, dword ptr [edi + 0x10]
48a3a1: lea        eax, [edx + 4]
48a3a4: mov        dword ptr [edi + 0x10], eax
48a3a7: mov        ebx, dword ptr [edx]
48a3a9: mov        dword ptr [ebp - 8], ebx
48a3ac: test       ebx, ebx
48a3ae: je         0x48a3ec
48a3b0: cmp        dword ptr [ebx + 4], 0
48a3b4: je         0x48a3ec
48a3b6: mov        ecx, dword ptr [edi + 0x28]
48a3b9: mov        dl, byte ptr [edi + 0x2d]
48a3bc: mov        eax, dword ptr [edi + 4]
48a3bf: mov        ebx, dword ptr [ebx + 4]
48a3c2: push       esi
48a3c3: mov        esi, dword ptr [edi]
48a3c5: push       ecx
48a3c6: mov        dword ptr [edi + 0x30], ebx
48a3c9: mov        ebx, dword ptr [ebp - 8]
48a3cc: push       edx
48a3cd: push       eax
48a3ce: push       esi
48a3cf: movzx      ebx, word ptr [ebx]
48a3d2: call       0x48b9e7
48a3d7: add        esp, 0x10
48a3da: test       al, al
48a3dc: mov        eax, ebx
48a3de: pop        esi
48a3df: push       0x34
48a3e1: pop        ecx
48a3e2: je         0x48a3f9
48a3e4: mov        byte ptr [edi + 0x38], 1
48a3e8: shr        eax, 1
48a3ea: jmp        0x48a3fd
48a3ec: push       6
48a3ee: pop        eax
48a3ef: push       0x34
48a3f1: mov        dword ptr [edi + 0x30], 0x4c4820
48a3f8: pop        ecx
48a3f9: mov        byte ptr [edi + 0x38], 0
48a3fd: mov        dword ptr [edi + ecx], eax
48a400: mov        al, 1
48a402: pop        edi
48a403: pop        ebx
48a404: leave      
48a405: ret        
48a406: mov        edi, edi
48a408: push       ebx
48a409: push       esi
48a40a: push       edi
48a40b: mov        edi, ecx
48a40d: mov        edx, dword ptr [edi + 0x10]
48a410: lea        eax, [edx + 4]
48a413: mov        dword ptr [edi + 0x10], eax
48a416: mov        eax, 0x7fffffff
48a41b: mov        ebx, dword ptr [edi + 0x24]
48a41e: cmp        ebx, -1
48a421: push       dword ptr [edi + 0x28]
48a424: mov        esi, dword ptr [edx]
48a426: cmove      ebx, eax
48a429: movzx      eax, byte ptr [edi + 0x2d]
48a42d: push       eax
48a42e: push       dword ptr [edi + 4]
48a431: mov        dword ptr [edi + 0x30], esi
48a434: push       dword ptr [edi]
48a436: call       0x48b9e7
48a43b: add        esp, 0x10
48a43e: test       al, al
48a440: je         0x48a45b
48a442: test       esi, esi
48a444: jne        0x48a44e
48a446: mov        esi, 0x4c9598
48a44b: mov        dword ptr [edi + 0x30], esi
48a44e: push       ebx
48a44f: push       esi
48a450: mov        byte ptr [edi + 0x38], 1
48a454: call       0x49d510
48a459: jmp        0x48a46e
48a45b: test       esi, esi
48a45d: jne        0x48a467
48a45f: mov        esi, 0x4c4820
48a464: mov        dword ptr [edi + 0x30], esi
48a467: push       ebx
48a468: push       esi
48a469: call       0x49d6f0
48a46e: pop        ecx
48a46f: pop        ecx
48a470: mov        dword ptr [edi + 0x34], eax
48a473: mov        al, 1
48a475: pop        edi
48a476: pop        esi
48a477: pop        ebx
48a478: ret        
48a479: mov        edi, edi
48a47b: push       ebp
48a47c: mov        ebp, esp
48a47e: sub        esp, 0x1c
48a481: push       ebx
48a482: mov        ebx, ecx
48a484: xor        edx, edx
48a486: inc        edx
48a487: mov        dword ptr [ebp - 0xc], ebx
48a48a: push       esi
48a48b: or         dword ptr [ebx + 0x1c], 0x10
48a48f: mov        eax, dword ptr [ebx + 0x24]
48a492: test       eax, eax
48a494: jns        0x48a4ad
48a496: mov        al, byte ptr [ebx + 0x2d]
48a499: cmp        al, 0x61
48a49b: je         0x48a4a5
48a49d: cmp        al, 0x41
48a49f: je         0x48a4a5
48a4a1: push       6
48a4a3: jmp        0x48a4a7
48a4a5: push       0xd
48a4a7: pop        eax
48a4a8: mov        dword ptr [ebx + 0x24], eax
48a4ab: jmp        0x48a4c1
48a4ad: jne        0x48a4c1
48a4af: mov        cl, byte ptr [ebx + 0x2d]
48a4b2: cmp        cl, 0x67
48a4b5: je         0x48a4bc
48a4b7: cmp        cl, 0x47
48a4ba: jne        0x48a4c1
48a4bc: mov        dword ptr [ebx + 0x24], edx
48a4bf: mov        eax, edx
48a4c1: push       dword ptr [ebx + 8]
48a4c4: lea        esi, [ebx + 0x3c]
48a4c7: add        eax, 0x15d
48a4cc: push       eax
48a4cd: mov        ecx, esi
48a4cf: mov        dword ptr [ebp - 4], esi
48a4d2: call       0x48b8e3
48a4d7: test       al, al
48a4d9: jne        0x48a4ec
48a4db: mov        ecx, esi
48a4dd: call       0x48b963
48a4e2: add        eax, 0xfffffea3
48a4e7: mov        dword ptr [ebx + 0x24], eax
48a4ea: jmp        0x48a4ef
48a4ec: mov        eax, dword ptr [ebx + 0x24]
48a4ef: mov        dword ptr [ebp - 8], eax
48a4f2: lea        ecx, [ebx + 0x30]
48a4f5: mov        eax, dword ptr [esi + 0x404]
48a4fb: test       eax, eax
48a4fd: mov        dword ptr [ebp - 0x14], ecx
48a500: cmove      eax, esi
48a503: and        dword ptr [ebp - 0x1c], 0
48a507: and        dword ptr [ebp - 0x18], 0
48a50b: mov        dword ptr [ecx], eax
48a50d: mov        ecx, dword ptr [ebx + 0x10]
48a510: push       edi
48a511: lea        eax, [ecx + 8]
48a514: mov        dword ptr [ebx + 0x10], eax
48a517: mov        eax, dword ptr [ecx]
48a519: mov        ecx, dword ptr [ecx + 4]
48a51c: mov        dword ptr [ebp - 0x1c], eax
48a51f: lea        eax, [ebx + 0x2d]
48a522: movsx      ebx, byte ptr [eax]
48a525: mov        dword ptr [ebp - 0x18], ecx
48a528: mov        ecx, esi
48a52a: mov        dword ptr [ebp - 0x10], eax
48a52d: call       0x48b963
48a532: mov        ecx, esi
48a534: mov        edi, eax
48a536: call       0x48b97b
48a53b: mov        ecx, dword ptr [ebp - 4]
48a53e: mov        esi, eax
48a540: call       0x48b963
48a545: mov        edx, dword ptr [ebp - 4]
48a548: mov        ecx, eax
48a54a: mov        eax, dword ptr [edx + 0x404]
48a550: test       eax, eax
48a552: cmove      eax, edx
48a555: mov        edx, dword ptr [ebp - 0xc]
48a558: push       dword ptr [edx + 8]
48a55b: push       1
48a55d: push       dword ptr [edx + 4]
48a560: push       dword ptr [edx]
48a562: push       dword ptr [ebp - 8]
48a565: push       ebx
48a566: push       edi
48a567: push       esi
48a568: push       ecx
48a569: push       eax
48a56a: lea        eax, [ebp - 0x1c]
48a56d: push       eax
48a56e: call       0x4a1f4f
48a573: mov        ebx, dword ptr [ebp - 0xc]
48a576: add        esp, 0x2c
48a579: mov        edx, dword ptr [ebp - 0x10]
48a57c: mov        esi, edx
48a57e: mov        edi, dword ptr [ebp - 0x14]
48a581: mov        ecx, edi
48a583: mov        eax, dword ptr [ebx + 0x1c]
48a586: shr        eax, 5
48a589: test       al, 1
48a58b: je         0x48a5b7
48a58d: cmp        dword ptr [ebx + 0x24], 0
48a591: jne        0x48a5b7
48a593: mov        edi, dword ptr [ebx + 8]
48a596: cmp        byte ptr [edi + 0x14], 0
48a59a: jne        0x48a5a6
48a59c: mov        ecx, edi
48a59e: call       0x4891e0
48a5a3: lea        esi, [ebx + 0x2d]
48a5a6: lea        eax, [edi + 0xc]
48a5a9: push       eax
48a5aa: push       dword ptr [ebx + 0x30]
48a5ad: call       0x4892cb
48a5b2: pop        ecx
48a5b3: pop        ecx
48a5b4: lea        ecx, [ebx + 0x30]
48a5b7: mov        al, byte ptr [esi]
48a5b9: cmp        al, 0x67
48a5bb: je         0x48a5c3
48a5bd: mov        esi, ecx
48a5bf: cmp        al, 0x47
48a5c1: jne        0x48a5f0
48a5c3: mov        eax, dword ptr [ebx + 0x1c]
48a5c6: mov        esi, ecx
48a5c8: shr        eax, 5
48a5cb: test       al, 1
48a5cd: jne        0x48a5f0
48a5cf: mov        edi, dword ptr [ebx + 8]
48a5d2: cmp        byte ptr [edi + 0x14], 0
48a5d6: jne        0x48a5e2
48a5d8: mov        ecx, edi
48a5da: call       0x4891e0
48a5df: lea        esi, [ebx + 0x30]
48a5e2: lea        eax, [edi + 0xc]
48a5e5: push       eax
48a5e6: push       dword ptr [ebx + 0x30]
48a5e9: call       0x48932d
48a5ee: pop        ecx
48a5ef: pop        ecx
48a5f0: mov        edx, dword ptr [ebx + 0x30]
48a5f3: pop        edi
48a5f4: mov        al, byte ptr [edx]
48a5f6: cmp        al, 0x2d
48a5f8: jne        0x48a603
48a5fa: or         dword ptr [ebx + 0x1c], 0x40
48a5fe: inc        edx
48a5ff: mov        dword ptr [esi], edx
48a601: mov        al, byte ptr [edx]
48a603: cmp        al, 0x69
48a605: je         0x48a613
48a607: cmp        al, 0x49
48a609: je         0x48a613
48a60b: cmp        al, 0x6e
48a60d: je         0x48a613
48a60f: cmp        al, 0x4e
48a611: jne        0x48a61b
48a613: and        dword ptr [ebx + 0x1c], 0xfffffff7
48a617: mov        byte ptr [ebx + 0x2d], 0x73
48a61b: lea        esi, [edx + 1]
48a61e: mov        cl, byte ptr [edx]
48a620: inc        edx
48a621: test       cl, cl
48a623: jne        0x48a61e
48a625: sub        edx, esi
48a627: mov        al, 1
48a629: pop        esi
48a62a: mov        dword ptr [ebx + 0x34], edx
48a62d: pop        ebx
48a62e: leave      
48a62f: ret        
48a630: mov        edx, dword ptr [ecx + 0x1c]
48a633: mov        eax, edx
48a635: shr        eax, 5
48a638: test       al, 1
48a63a: je         0x48a645
48a63c: or         edx, 0x80
48a642: mov        dword ptr [ecx + 0x1c], edx
48a645: push       0
48a647: call       0x48c05b
48a64c: ret        
48a64d: push       1
48a64f: mov        dword ptr [ecx + 0x24], 8
48a656: mov        dword ptr [ecx + 0x28], 0xa
48a65d: call       0x48bece
48a662: ret        
48a663: mov        edi, edi
48a665: push       esi
48a666: mov        esi, ecx
48a668: push       edi
48a669: mov        edx, dword ptr [esi + 0x10]
48a66c: lea        eax, [edx + 4]
48a66f: mov        dword ptr [esi + 0x10], eax
48a672: mov        edi, dword ptr [edx]
48a674: call       0x4a31a7
48a679: test       eax, eax
48a67b: jne        0x48a6a1
48a67d: mov        eax, dword ptr [esi + 8]
48a680: mov        byte ptr [eax + 0x1c], 1
48a684: mov        dword ptr [eax + 0x18], 0x16
48a68b: xor        eax, eax
48a68d: push       dword ptr [esi + 8]
48a690: push       eax
48a691: push       eax
48a692: push       eax
48a693: push       eax
48a694: push       eax
48a695: call       0x496076
48a69a: add        esp, 0x18
48a69d: xor        al, al
48a69f: jmp        0x48a6e5
48a6a1: push       dword ptr [esi + 0x28]
48a6a4: call       0x489397
48a6a9: pop        ecx
48a6aa: sub        eax, 1
48a6ad: je         0x48a6da
48a6af: sub        eax, 1
48a6b2: je         0x48a6d1
48a6b4: dec        eax
48a6b5: sub        eax, 1
48a6b8: je         0x48a6ca
48a6ba: sub        eax, 4
48a6bd: jne        0x48a67d
48a6bf: mov        eax, dword ptr [esi + 0x14]
48a6c2: cdq        
48a6c3: mov        dword ptr [edi], eax
48a6c5: mov        dword ptr [edi + 4], edx
48a6c8: jmp        0x48a6df
48a6ca: mov        eax, dword ptr [esi + 0x14]
48a6cd: mov        dword ptr [edi], eax
48a6cf: jmp        0x48a6df
48a6d1: mov        ax, word ptr [esi + 0x14]
48a6d5: mov        word ptr [edi], ax
48a6d8: jmp        0x48a6df
48a6da: mov        al, byte ptr [esi + 0x14]
48a6dd: mov        byte ptr [edi], al
48a6df: mov        byte ptr [esi + 0x2c], 1
48a6e3: mov        al, 1
48a6e5: pop        edi
48a6e6: pop        esi
48a6e7: ret        
48a6e8: mov        edi, edi
48a6ea: push       ebp
48a6eb: mov        ebp, esp
48a6ed: mov        cl, byte ptr [ebp + 8]
48a6f0: lea        eax, [ecx - 0x20]
48a6f3: cmp        al, 0x5a
48a6f5: ja         0x48a709
48a6f7: movsx      eax, cl
48a6fa: sub        eax, 0x20
48a6fd: and        eax, 0x7f
48a700: mov        al, byte ptr [eax*2 + 0x4b6d11]
48a707: jmp        0x48a70b
48a709: xor        al, al
48a70b: movzx      ecx, al
48a70e: movzx      eax, byte ptr [ebp + 0xc]
48a712: lea        eax, [eax + ecx*8]
48a715: and        eax, 0x7f
48a718: mov        al, byte ptr [eax*2 + 0x4b6d10]
48a71f: pop        ebp
48a720: ret        8
48a723: mov        edi, edi
48a725: push       ebp
48a726: mov        ebp, esp
48a728: push       ecx
48a729: push       edi
48a72a: mov        edi, dword ptr [ebp + 0xc]
48a72d: mov        eax, ecx
48a72f: mov        dword ptr [ebp - 4], eax
48a732: test       edi, edi
48a734: je         0x48a797
48a736: mov        eax, dword ptr [eax]
48a738: mov        edx, dword ptr [eax + 4]
48a73b: cmp        dword ptr [eax + 8], edx
48a73e: jne        0x48a752
48a740: cmp        byte ptr [eax + 0xc], 0
48a744: mov        eax, dword ptr [ebp + 0x10]
48a747: je         0x48a74d
48a749: add        dword ptr [eax], edi
48a74b: jmp        0x48a797
48a74d: or         dword ptr [eax], 0xffffffff
48a750: jmp        0x48a797
48a752: sub        edx, dword ptr [eax + 8]
48a755: push       ebx
48a756: cmp        edx, edi
48a758: mov        ebx, edi
48a75a: push       esi
48a75b: cmovb      ebx, edx
48a75e: lea        esi, [ebx + ebx]
48a761: push       esi
48a762: push       dword ptr [ebp + 8]
48a765: push       dword ptr [eax]
48a767: call       0x485720
48a76c: mov        ecx, dword ptr [ebp - 4]
48a76f: add        esp, 0xc
48a772: mov        eax, dword ptr [ecx]
48a774: add        dword ptr [eax], esi
48a776: mov        eax, dword ptr [ecx]
48a778: add        dword ptr [eax + 8], ebx
48a77b: mov        eax, dword ptr [ecx]
48a77d: cmp        byte ptr [eax + 0xc], 0
48a781: mov        eax, dword ptr [ebp + 0x10]
48a784: je         0x48a78a
48a786: add        dword ptr [eax], edi
48a788: jmp        0x48a795
48a78a: cmp        ebx, edi
48a78c: je         0x48a793
48a78e: or         dword ptr [eax], 0xffffffff
48a791: jmp        0x48a795
48a793: add        dword ptr [eax], ebx
48a795: pop        esi
48a796: pop        ebx
48a797: pop        edi
48a798: leave      
48a799: ret        0x10
48a79c: mov        edi, edi
48a79e: push       ebp
48a79f: mov        ebp, esp
48a7a1: mov        eax, dword ptr [ebp + 0x18]
48a7a4: mov        edx, ecx
48a7a6: xor        ecx, ecx
48a7a8: mov        dword ptr [edx + 8], eax
48a7ab: xor        eax, eax
48a7ad: mov        word ptr [edx + 0x2e], ax
48a7b1: mov        eax, dword ptr [ebp + 8]
48a7b4: mov        dword ptr [edx], ecx
48a7b6: mov        dword ptr [edx + 4], ecx
48a7b9: mov        dword ptr [edx + 0xc], ecx
48a7bc: mov        dword ptr [edx + 0x10], ecx
48a7bf: mov        dword ptr [edx + 0x43c], ecx
48a7c5: mov        dword ptr [edx + 0x440], ecx
48a7cb: mov        dword ptr [edx + 0x14], ecx
48a7ce: mov        byte ptr [edx + 0x18], cl
48a7d1: mov        dword ptr [edx + 0x1c], ecx
48a7d4: mov        dword ptr [edx + 0x20], ecx
48a7d7: mov        dword ptr [edx + 0x24], ecx
48a7da: mov        byte ptr [edx + 0x2c], cl
48a7dd: mov        dword ptr [edx + 0x34], ecx
48a7e0: mov        byte ptr [edx + 0x38], cl
48a7e3: mov        eax, dword ptr [eax]
48a7e5: mov        ecx, dword ptr [ebp + 0x10]
48a7e8: mov        dword ptr [edx + 0x448], eax
48a7ee: mov        eax, dword ptr [ebp + 0xc]
48a7f1: mov        dword ptr [edx], eax
48a7f3: mov        eax, dword ptr [ebp + 0x14]
... (841 more instructions in this function)
```

## Function #15 @ `0x458450` — 1335 insns, 5000 B

```asm
458450: push       ebp
458451: mov        ebp, esp
458453: sub        esp, 0xc
458456: push       ebx
458457: mov        ebx, dword ptr [ebp + 8]
45845a: or         ecx, 0xffffffff
45845d: push       esi
45845e: push       edi
45845f: xor        esi, esi
458461: mov        byte ptr [ebp - 2], 0
458465: mov        edi, dword ptr [ebx]
458467: xor        dl, dl
458469: mov        eax, 0xffffffbf
45846e: mov        byte ptr [ebp - 1], dl
458471: mov        dword ptr [ebp - 8], esi
458474: cmp        dword ptr [edi + 0xa4c], esi
45847a: cmovne     eax, ecx
45847d: mov        ecx, dword ptr [edi + 0x100]
458483: mov        dword ptr [ebp - 0xc], eax
458486: lea        eax, [ecx - 0x64]
458489: cmp        eax, 0x63
45848c: ja         0x458497
45848e: pop        edi
45848f: pop        esi
458490: xor        eax, eax
458492: pop        ebx
458493: mov        esp, ebp
458495: pop        ebp
458496: ret        
458497: cmp        byte ptr [edi + 0x1029], dl
45849d: je         0x4584b6
45849f: xor        eax, eax
4584a1: mov        ecx, 0x16
4584a6: cmp        byte ptr [edi + 0xaf7], al
4584ac: pop        edi
4584ad: pop        esi
4584ae: cmovne     eax, ecx
4584b1: pop        ebx
4584b2: mov        esp, ebp
4584b4: pop        ebp
4584b5: ret        
4584b6: cmp        byte ptr [ebx + 0x508], dl
4584bc: jne        0x4584c6
4584be: cmp        dword ptr [edi + 0xa4c], esi
4584c4: je         0x458537
4584c6: cmp        ecx, 0x191
4584cc: je         0x4584de
4584ce: cmp        byte ptr [ebx + 0x510], dl
4584d4: je         0x458537
4584d6: cmp        ecx, 0x12c
4584dc: jge        0x458537
4584de: push       dword ptr [ebp - 0xc]
4584e1: lea        eax, [edi + 0xd60]
4584e7: push       eax
4584e8: call       0x459c00
4584ed: mov        dh, al
4584ef: add        esp, 8
4584f2: mov        byte ptr [ebp - 2], dh
4584f5: test       dh, dh
4584f7: jne        0x458500
4584f9: mov        byte ptr [edi + 0x1029], 1
458500: cmp        dword ptr [edi + 0xd64], 8
458507: jne        0x458534
458509: cmp        dword ptr [ebx + 0x3e8], 0xb
458510: jle        0x458534
458512: push       0x4c2fb0
458517: push       edi
458518: call       0x447bb0
45851d: push       1
45851f: push       ebx
458520: call       0x4493b0
458525: mov        eax, dword ptr [ebx]
458527: add        esp, 0x10
45852a: mov        dword ptr [eax + 0x844], 2
458534: mov        dl, byte ptr [ebp - 1]
458537: cmp        byte ptr [ebx + 0x509], 0
45853e: je         0x45857b
458540: mov        eax, dword ptr [edi + 0x100]
458546: cmp        eax, 0x197
45854b: je         0x45855d
45854d: cmp        byte ptr [ebx + 0x510], 0
458554: je         0x45857b
458556: cmp        eax, 0x12c
45855b: jge        0x45857b
45855d: lea        eax, [edi + 0xd70]
458563: push       -0x41
458565: push       eax
458566: call       0x459c00
45856b: mov        dl, al
45856d: add        esp, 8
458570: test       dl, dl
458572: jne        0x45857b
458574: mov        byte ptr [edi + 0x1029], 1
45857b: cmp        byte ptr [ebp - 2], 0
45857f: jne        0x4585f3
458581: test       dl, dl
458583: jne        0x4585f3
458585: cmp        dword ptr [edi + 0x100], 0x12c
45858f: jge        0x458671
458595: cmp        byte ptr [edi + 0xd6c], dl
45859b: jne        0x458671
4585a1: cmp        byte ptr [ebx + 0x510], dl
4585a7: je         0x458671
4585ad: mov        eax, dword ptr [edi + 0x840]
4585b3: cmp        eax, 1
4585b6: je         0x458671
4585bc: cmp        eax, 6
4585bf: je         0x458671
4585c5: push       dword ptr [edi + 0xb20]
4585cb: mov        esi, dword ptr [0x4d22a0]
4585d1: mov        ecx, esi
4585d3: call       dword ptr [0x4cb9d8]
4585d9: call       esi
4585db: add        esp, 4
4585de: mov        dword ptr [edi + 0x140], eax
4585e4: test       eax, eax
4585e6: je         0x458662
4585e8: mov        byte ptr [edi + 0xd6c], 1
4585ef: xor        esi, esi
4585f1: jmp        0x458671
4585f3: mov        eax, dword ptr [edi + 0x840]
4585f9: cmp        eax, 1
4585fc: je         0x45861c
4585fe: cmp        eax, 6
458601: je         0x45861c
458603: cmp        byte ptr [ebx + 0x511], 0
45860a: jne        0x45861c
45860c: push       ebx
45860d: call       0x459cb0
458612: add        esp, 4
458615: mov        dword ptr [ebp - 8], eax
458618: test       eax, eax
45861a: jne        0x458699
45861c: push       dword ptr [edi + 0x140]
458622: mov        esi, dword ptr [0x4d2298]
458628: mov        ecx, esi
45862a: call       dword ptr [0x4cb9d8]
458630: call       esi
458632: add        esp, 4
458635: mov        dword ptr [edi + 0x140], 0
45863f: mov        esi, dword ptr [0x4d22a0]
458645: mov        ecx, esi
458647: push       dword ptr [edi + 0xb20]
45864d: call       dword ptr [0x4cb9d8]
458653: call       esi
458655: add        esp, 4
458658: mov        dword ptr [edi + 0x140], eax
45865e: test       eax, eax
458660: jne        0x45866e
458662: pop        edi
458663: pop        esi
458664: mov        eax, 0x1b
458669: pop        ebx
45866a: mov        esp, ebp
45866c: pop        ebp
45866d: ret        
45866e: mov        esi, dword ptr [ebp - 8]
458671: push       ebx
458672: call       0x459950
458677: add        esp, 4
45867a: test       eax, eax
45867c: je         0x458697
45867e: push       dword ptr [edi + 0x100]
458684: push       0x4c27a8
458689: push       edi
45868a: call       0x447c70
45868f: add        esp, 0xc
458692: mov        esi, 0x16
458697: mov        eax, esi
458699: pop        edi
45869a: pop        esi
45869b: pop        ebx
45869c: mov        esp, ebp
45869e: pop        ebp
45869f: ret        
4586a0: push       ebp
4586a1: mov        ebp, esp
4586a3: sub        esp, 0x30
4586a6: mov        eax, dword ptr [ebp + 0x10]
4586a9: push       ebx
4586aa: push       esi
4586ab: mov        esi, dword ptr [ebp + 8]
4586ae: mov        ecx, dword ptr [eax]
4586b0: push       edi
4586b1: mov        dword ptr [ebp - 0x24], ecx
4586b4: mov        ecx, dword ptr [esi + 0xe8]
4586ba: mov        edi, ecx
4586bc: mov        dword ptr [esi + 0xec], ecx
4586c2: push       dword ptr [eax]
4586c4: mov        dword ptr [ebp - 0x28], ecx
4586c7: push       0xa
4586c9: push       ecx
4586ca: call       0x4842a0
4586cf: mov        ebx, dword ptr [ebp + 0xc]
4586d2: add        esp, 0xc
4586d5: mov        dword ptr [esi + 0xf0], eax
4586db: test       eax, eax
4586dd: je         0x4595d2
4586e3: sub        edi, eax
4586e5: mov        eax, dword ptr [ebp + 0x10]
4586e8: dec        edi
4586e9: add        dword ptr [eax], edi
4586eb: lea        edi, [esi + 0x88]
4586f1: mov        eax, dword ptr [esi + 0xf0]
4586f7: inc        eax
4586f8: mov        dword ptr [esi + 0xe8], eax
4586fe: sub        eax, dword ptr [esi + 0xec]
458704: push       eax
458705: push       edi
458706: push       esi
458707: call       0x45a360
45870c: add        esp, 0xc
45870f: test       eax, eax
458711: jne        0x45967f
458717: cmp        dword ptr [esi + 0xdc], 0
45871e: mov        eax, dword ptr [esi + 0xe0]
458724: mov        dword ptr [esi + 0xf0], eax
45872a: mov        eax, dword ptr [esi + 0xcdc]
458730: mov        dword ptr [esi + 0xf4], eax
458736: jne        0x458752
458738: push       dword ptr [esi + 0xe4]
45873e: push       eax
45873f: push       ebx
458740: push       esi
458741: call       0x45a340
458746: add        esp, 0x10
458749: cmp        eax, 2
45874c: je         0x459650
458752: mov        edx, dword ptr [esi + 0xf4]
458758: mov        al, byte ptr [edx]
45875a: cmp        al, 0xa
45875c: je         0x4591c4
458762: cmp        al, 0xd
458764: je         0x4591c8
45876a: mov        ecx, dword ptr [esi + 0xdc]
458770: lea        eax, [ecx + 1]
458773: mov        dword ptr [esi + 0xdc], eax
458779: test       ecx, ecx
45877b: jne        0x458a4e
458781: mov        eax, dword ptr [ebx + 0x540]
458787: mov        eax, dword ptr [eax + 0x40]
45878a: test       al, 3
45878c: je         0x4588bc
458792: lea        eax, [esi + 0x100]
458798: push       eax
458799: lea        eax, [ebp - 1]
45879c: push       eax
45879d: lea        edi, [ebx + 0x3e8]
4587a3: push       edi
4587a4: lea        eax, [ebp - 0xc]
4587a7: push       eax
4587a8: push       0x4c26ec
4587ad: push       edx
4587ae: call       0x43b8e0
4587b3: add        esp, 0x18
4587b6: cmp        eax, 1
4587b9: jne        0x4587f8
4587bb: cmp        dword ptr [ebp - 0xc], 2
4587bf: jl         0x4596a7
4587c5: lea        eax, [esi + 0x100]
4587cb: push       eax
4587cc: lea        eax, [ebp - 8]
4587cf: push       eax
4587d0: push       0x4c2798
4587d5: push       dword ptr [esi + 0xf4]
4587db: call       0x43b8e0
4587e0: add        esp, 0x10
4587e3: cmp        eax, 2
4587e6: jne        0x4596a7
4587ec: mov        dword ptr [edi], 0
4587f2: mov        byte ptr [ebp - 1], 0x20
4587f6: jmp        0x458807
4587f8: cmp        eax, 4
4587fb: jne        0x45885c
4587fd: cmp        byte ptr [ebp - 1], 0x20
458801: jne        0x4596a7
458807: mov        eax, dword ptr [ebp - 0xc]
45880a: lea        ecx, [eax + eax*4]
45880d: mov        eax, dword ptr [edi]
45880f: lea        eax, [eax + ecx*2]
458812: mov        dword ptr [edi], eax
458814: mov        ecx, eax
458816: cmp        dword ptr [esi + 0x11c], 2
45881d: jne        0x458834
45881f: cmp        eax, 0x14
458822: je         0x458834
458824: push       0x4c6464
458829: push       esi
45882a: call       0x447bb0
45882f: mov        ecx, dword ptr [edi]
458831: add        esp, 8
458834: cmp        ecx, 0x14
458837: jge        0x458918
45883d: mov        eax, dword ptr [ebx + 0x7d4]
458843: push       0x4c5c7c
458848: push       esi
458849: mov        dword ptr [eax], 0xffffffff
45884f: call       0x447bb0
458854: add        esp, 8
458857: jmp        0x458918
45885c: test       eax, eax
45885e: jne        0x4596a7
458864: lea        eax, [esi + 0x100]
45886a: push       eax
45886b: push       0x4c2714
458870: push       dword ptr [esi + 0xf4]
458876: call       0x43b8e0
45887b: add        esp, 0xc
45887e: mov        dword ptr [edi], 0xa
458884: test       eax, eax
458886: jne        0x458918
45888c: push       dword ptr [esi + 0xe4]
458892: push       dword ptr [esi + 0xf4]
458898: push       esi
458899: call       0x45a2c0
45889e: add        esp, 0xc
4588a1: cmp        eax, 1
4588a4: jne        0x4596d6
4588aa: mov        dword ptr [esi + 0x100], 0xc8
4588b4: mov        dword ptr [edi], 0xa
4588ba: jmp        0x458918
4588bc: test       eax, 0x40000
4588c1: je         0x4596d6
4588c7: lea        eax, [esi + 0x100]
4588cd: push       eax
4588ce: lea        eax, [ebp - 2]
4588d1: push       eax
4588d2: lea        edi, [ebx + 0x3ec]
4588d8: push       edi
4588d9: lea        eax, [ebp - 0x10]
4588dc: push       eax
4588dd: push       0x4c2700
4588e2: push       edx
4588e3: call       0x43b8e0
4588e8: add        esp, 0x18
4588eb: cmp        eax, 4
4588ee: jne        0x4596d6
4588f4: cmp        byte ptr [ebp - 2], 0x20
4588f8: jne        0x4596d6
4588fe: mov        eax, dword ptr [ebp - 0x10]
458901: mov        dword ptr [ebx + 0x3e8], 0xb
45890b: lea        eax, [eax + eax*4]
45890e: add        eax, eax
458910: add        dword ptr [edi], eax
458912: lea        edi, [ebx + 0x3e8]
458918: mov        eax, dword ptr [esi + 0x100]
45891e: mov        dword ptr [esi + 0x1038], eax
458924: mov        eax, dword ptr [edi]
458926: mov        dword ptr [esi + 0x1040], eax
45892c: mov        eax, dword ptr [esi + 0xfb4]
458932: test       eax, eax
458934: je         0x45893a
458936: cmp        eax, dword ptr [edi]
458938: jle        0x458942
45893a: mov        eax, dword ptr [edi]
45893c: mov        dword ptr [esi + 0xfb4], eax
458942: mov        eax, dword ptr [esi + 0xfc0]
458948: or         eax, dword ptr [esi + 0xfc4]
45894e: je         0x45896e
458950: cmp        dword ptr [esi + 0x840], 1
458957: jne        0x45896e
458959: cmp        dword ptr [esi + 0x100], 0x1a0
458963: jne        0x45896e
458965: mov        byte ptr [esi + 0x58b], 1
45896c: jmp        0x4589ac
45896e: cmp        byte ptr [esi + 0xaf7], 0
458975: je         0x4589ac
458977: mov        eax, dword ptr [esi + 0x100]
45897d: cmp        eax, 0x190
458982: jl         0x4589ac
458984: cmp        eax, 0x191
458989: jne        0x458994
45898b: cmp        byte ptr [ebx + 0x508], 0
458992: jne        0x4589ac
458994: cmp        eax, 0x197
458999: jne        0x4596c1
45899f: cmp        byte ptr [ebx + 0x509], 0
4589a6: je         0x4596c1
4589ac: mov        eax, dword ptr [edi]
4589ae: cmp        eax, 0xa
4589b1: jne        0x4589cb
4589b3: push       0x4c5184
4589b8: push       esi
4589b9: call       0x447bb0
4589be: push       1
4589c0: push       ebx
4589c1: call       0x4493b0
4589c6: add        esp, 0x10
4589c9: jmp        0x4589ee
4589cb: cmp        eax, 0x14
4589ce: je         0x4589e2
4589d0: cmp        dword ptr [esi + 0x11c], 1
4589d7: jne        0x4589ee
4589d9: cmp        dword ptr [esi + 0x100], 0x65
4589e0: jne        0x4589ee
4589e2: mov        eax, dword ptr [ebx + 0x7d4]
4589e8: mov        dword ptr [eax], 2
4589ee: mov        ecx, dword ptr [esi + 0x100]
4589f4: lea        eax, [ecx - 0x64]
4589f7: cmp        eax, 0x63
4589fa: setbe      al
4589fd: mov        byte ptr [esi + 0x58c], al
458a03: sub        ecx, 0xcc
458a09: je         0x458a1f
458a0b: sub        ecx, 0x64
458a0e: jne        0x458a4e
458a10: cmp        dword ptr [esi + 0x834], ecx
458a16: je         0x458a1f
458a18: mov        byte ptr [esi + 0x10f8], 1
458a1f: mov        dword ptr [esi + 0x88], 0
458a29: mov        dword ptr [esi + 0x8c], 0
458a33: mov        dword ptr [esi + 0x90], 0
458a3d: mov        dword ptr [esi + 0x94], 0
458a47: mov        byte ptr [esi + 0x58c], 1
458a4e: cmp        byte ptr [esi + 0x58c], 0
458a55: jne        0x458b2b
458a5b: cmp        byte ptr [esi + 0xb07], 0
458a62: jne        0x458b2b
458a68: push       0xf
458a6a: push       dword ptr [esi + 0xf4]
458a70: push       0x4c38d4
458a75: call       0x44a840
458a7a: add        esp, 0xc
458a7d: test       eax, eax
458a7f: je         0x458b2b
458a85: lea        eax, [ebp - 0x30]
458a88: push       eax
458a89: mov        eax, dword ptr [esi + 0xf4]
458a8f: push       0xa
458a91: add        eax, 0xf
458a94: push       0
458a96: push       eax
458a97: call       0x460310
458a9c: add        esp, 0x10
458a9f: test       eax, eax
458aa1: jne        0x458af5
458aa3: mov        edi, dword ptr [esi + 0x920]
458aa9: mov        eax, edi
458aab: mov        edx, dword ptr [esi + 0x924]
458ab1: or         eax, edx
458ab3: mov        eax, dword ptr [ebp - 0x30]
458ab6: mov        ecx, dword ptr [ebp - 0x2c]
458ab9: je         0x458acd
458abb: cmp        ecx, edx
458abd: jg         0x4596e6
458ac3: jl         0x458acd
458ac5: cmp        eax, edi
458ac7: ja         0x4596e6
458acd: push       ecx
458ace: push       eax
458acf: push       esi
458ad0: mov        dword ptr [esi + 0x88], eax
458ad6: mov        dword ptr [esi + 0x8c], ecx
458adc: mov        dword ptr [esi + 0x90], eax
458ae2: mov        dword ptr [esi + 0x94], ecx
458ae8: call       0x45c5d0
458aed: add        esp, 0xc
458af0: jmp        0x45914e
458af5: cmp        eax, 1
458af8: jne        0x459700
458afe: mov        eax, dword ptr [esi + 0x920]
458b04: or         eax, dword ptr [esi + 0x924]
458b0a: jne        0x4596e6
458b10: push       2
458b12: push       ebx
458b13: call       0x4493b0
458b18: push       0x4c6ca4
458b1d: push       esi
458b1e: call       0x447bb0
458b23: add        esp, 0x10
458b26: jmp        0x45914e
458b2b: push       0xd
458b2d: push       dword ptr [esi + 0xf4]
458b33: push       0x4c3934
458b38: call       0x44a840
458b3d: add        esp, 0xc
458b40: test       eax, eax
458b42: je         0x458b9a
458b44: push       dword ptr [esi + 0xf4]
458b4a: call       0x457750
458b4f: add        esp, 4
458b52: mov        dword ptr [ebp - 0x14], eax
458b55: test       eax, eax
458b57: je         0x45971a
458b5d: cmp        byte ptr [eax], 0
458b60: mov        edi, dword ptr [0x4d2298]
458b66: mov        ecx, edi
458b68: jne        0x458b7b
458b6a: push       eax
458b6b: call       dword ptr [0x4cb9d8]
458b71: call       edi
458b73: add        esp, 4
458b76: jmp        0x45914e
458b7b: push       dword ptr [esi + 0x106c]
458b81: call       dword ptr [0x4cb9d8]
458b87: call       edi
458b89: mov        eax, dword ptr [ebp - 0x14]
458b8c: add        esp, 4
458b8f: mov        dword ptr [esi + 0x106c], eax
458b95: jmp        0x45914e
... (835 more instructions in this function)
```

## Function #16 @ `0x4101c0` — 1260 insns, 5000 B

```asm
4101c0: push       ebp
4101c1: mov        ebp, esp
4101c3: push       ebx
4101c4: push       edi
4101c5: push       esi
4101c6: sub        esp, 0xe8
4101cc: mov        esi, dword ptr [ebp + 8]
4101cf: mov        edx, dword ptr [ebp + 0xc]
4101d2: mov        dword ptr [ebp - 0x1c], esp
4101d5: mov        dword ptr [ebp - 0x10], 0xffffffff
4101dc: lea        eax, [ebp - 0x18]
4101df: mov        dword ptr [ebp - 0x14], 0x413cc0
4101e6: mov        ecx, dword ptr fs:[0]
4101ed: mov        dword ptr [ebp - 0x18], ecx
4101f0: mov        dword ptr fs:[0], eax
4101f6: mov        eax, dword ptr [edx]
4101f8: cmp        eax, dword ptr [edx + 4]
4101fb: je         0x41211a
410201: lea        esi, [ebp - 0x88]
410207: mov        dword ptr [esp], esi
41020a: mov        dword ptr [esp + 0xc], 0xffffffff
410212: mov        dword ptr [esp + 8], 0x4bbbc4
41021a: mov        dword ptr [esp + 4], 0x20
410222: call       0x414430
410227: mov        dword ptr [esp], esi
41022a: lea        ecx, [ebp - 0xe0]
410230: call       0x4049e0
410235: sub        esp, 4
410238: mov        dword ptr [ebp - 0x2c], 0x5b3a22
41023f: mov        dword ptr [ebp - 0x30], 0x73746e65
410246: mov        dword ptr [ebp - 0x34], 0x7645227b
41024d: mov        dword ptr [ebp - 0x10], 0
410254: lea        eax, [ebp - 0x34]
410257: mov        dword ptr [esp], eax
41025a: lea        ecx, [ebp - 0x88]
410260: call       0x4049e0
410265: sub        esp, 4
410268: mov        eax, dword ptr [ebp + 0xc]
41026b: mov        edx, dword ptr [eax]
41026d: mov        eax, dword ptr [eax + 4]
410270: mov        dword ptr [ebp - 0xc4], eax
410276: xor        esi, esi
410278: lea        edi, [ebp - 0xa0]
41027e: mov        ecx, dword ptr [ebp + 8]
410281: jmp        0x4102af
410283: nop        word ptr cs:[eax + eax]
410290: mov        word ptr [edx + eax], 0x2c
410296: mov        esi, dword ptr [ebp - 0xbc]
41029c: inc        esi
41029d: mov        edx, dword ptr [ebp - 0xb4]
4102a3: add        edx, 0x24
4102a6: mov        ecx, dword ptr [ebp + 8]
4102a9: lea        edi, [ebp - 0xa0]
4102af: cmp        edx, dword ptr [ebp - 0xc4]
4102b5: je         0x41213b
4102bb: cmp        dword ptr [edx + 0x10], 0
4102bf: je         0x4120b0
4102c5: mov        eax, dword ptr [edx + 0x18]
4102c8: cmp        eax, dword ptr [edx + 0x1c]
4102cb: mov        dword ptr [ebp - 0x10], 1
4102d2: je         0x4120b0
4102d8: mov        dword ptr [ebp - 0xbc], esi
4102de: mov        dword ptr [ebp - 0xb4], edx
4102e4: mov        dword ptr [ebp - 0x95], 0x223a22
4102ee: mov        dword ptr [ebp - 0x98], 0x22656d61
4102f8: mov        dword ptr [ebp - 0x9c], 0x4e746e65
410302: mov        dword ptr [ebp - 0xa0], 0x7645227b
41030c: mov        dword ptr [esp], edi
41030f: lea        ecx, [ebp - 0x68]
410312: call       0x4049e0
410317: sub        esp, 4
41031a: mov        ecx, dword ptr [ebp - 0xb4]
410320: cmp        dword ptr [ecx + 0x14], 0x10
410324: mov        eax, ecx
410326: jb         0x41032a
410328: mov        eax, dword ptr [ecx]
41032a: mov        ecx, dword ptr [ecx + 0x10]
41032d: mov        edx, dword ptr [ebp - 0x58]
410330: mov        ebx, dword ptr [ebp - 0x54]
410333: mov        esi, ebx
410335: sub        esi, edx
410337: cmp        ecx, esi
410339: jbe        0x410370
41033b: mov        dword ptr [ebp - 0x10], 0x12
410342: movzx      edx, byte ptr [ebp - 0x34]
410346: mov        byte ptr [esp + 4], dl
41034a: mov        dword ptr [esp + 0xc], ecx
41034e: mov        dword ptr [esp + 8], eax
410352: mov        dword ptr [esp], ecx
410355: lea        ecx, [ebp - 0x68]
410358: call       0x405a30
41035d: sub        esp, 0x10
410360: jmp        0x41039a
410362: nop        word ptr cs:[eax + eax]
410370: lea        esi, [edx + ecx]
410373: mov        dword ptr [ebp - 0x58], esi
410376: lea        edi, [ebp - 0x68]
410379: cmp        ebx, 0x10
41037c: jb         0x410381
41037e: mov        edi, dword ptr [ebp - 0x68]
410381: add        edx, edi
410383: mov        dword ptr [esp + 8], ecx
410387: mov        dword ptr [esp + 4], eax
41038b: mov        dword ptr [esp], edx
41038e: call       0x485720
410393: mov        byte ptr [edi + esi], 0
410397: lea        eax, [ebp - 0x68]
41039a: movsd      xmm0, qword ptr [eax + 0x10]
41039f: movsd      qword ptr [ebp - 0x3c], xmm0
4103a4: movups     xmm0, xmmword ptr [eax]
4103a7: movups     xmmword ptr [ebp - 0x4c], xmm0
4103ab: mov        dword ptr [eax + 0x10], 0
4103b2: mov        dword ptr [eax + 0x14], 0xf
4103b9: mov        byte ptr [eax], 0
4103bc: mov        eax, dword ptr [ebp - 0x3c]
4103bf: mov        ecx, dword ptr [ebp - 0x38]
4103c2: mov        edx, ecx
4103c4: sub        edx, eax
4103c6: cmp        edx, 2
4103c9: jae        0x410400
4103cb: mov        dword ptr [ebp - 0x10], 0x13
4103d2: movzx      eax, byte ptr [ebp - 0x34]
4103d6: mov        byte ptr [esp + 4], al
4103da: mov        dword ptr [esp + 0xc], 2
4103e2: mov        dword ptr [esp + 8], 0x4bc339
4103ea: mov        dword ptr [esp], 2
4103f1: lea        ecx, [ebp - 0x4c]
4103f4: call       0x405a30
4103f9: sub        esp, 0x10
4103fc: jmp        0x41041f
4103fe: nop        
410400: lea        edx, [eax + 2]
410403: mov        dword ptr [ebp - 0x3c], edx
410406: lea        edx, [ebp - 0x4c]
410409: cmp        ecx, 0x10
41040c: jb         0x410411
41040e: mov        edx, dword ptr [ebp - 0x4c]
410411: mov        word ptr [edx + eax], 0x2c22
410417: mov        byte ptr [edx + eax + 2], 0
41041c: lea        eax, [ebp - 0x4c]
41041f: movsd      xmm0, qword ptr [eax + 0x10]
410424: movsd      qword ptr [ebp - 0x24], xmm0
410429: movups     xmm0, xmmword ptr [eax]
41042c: movups     xmmword ptr [ebp - 0x34], xmm0
410430: mov        dword ptr [eax + 0x10], 0
410437: mov        dword ptr [eax + 0x14], 0xf
41043e: mov        byte ptr [eax], 0
410441: mov        eax, dword ptr [ebp - 0x24]
410444: cmp        dword ptr [ebp - 0x20], 0x10
410448: lea        ecx, [ebp - 0x34]
41044b: jb         0x410450
41044d: mov        ecx, dword ptr [ebp - 0x34]
410450: mov        edx, dword ptr [ebp - 0x78]
410453: mov        ebx, dword ptr [ebp - 0x74]
410456: mov        esi, ebx
410458: sub        esi, edx
41045a: cmp        eax, esi
41045c: jbe        0x4104a0
41045e: mov        dword ptr [ebp - 0x10], 0x14
410465: movzx      edx, byte ptr [ebp - 0xb0]
41046c: mov        byte ptr [esp + 4], dl
410470: mov        dword ptr [esp + 0xc], eax
410474: mov        dword ptr [esp + 8], ecx
410478: mov        dword ptr [esp], eax
41047b: lea        ecx, [ebp - 0x88]
410481: call       0x405a30
410486: sub        esp, 0x10
410489: mov        eax, dword ptr [ebp - 0x20]
41048c: cmp        eax, 0x10
41048f: jae        0x4104d5
410491: jmp        0x410507
410493: nop        word ptr cs:[eax + eax]
4104a0: lea        esi, [edx + eax]
4104a3: mov        dword ptr [ebp - 0x78], esi
4104a6: lea        edi, [ebp - 0x88]
4104ac: cmp        ebx, 0x10
4104af: jb         0x4104b7
4104b1: mov        edi, dword ptr [ebp - 0x88]
4104b7: add        edx, edi
4104b9: mov        dword ptr [esp + 8], eax
4104bd: mov        dword ptr [esp + 4], ecx
4104c1: mov        dword ptr [esp], edx
4104c4: call       0x485720
4104c9: mov        byte ptr [edi + esi], 0
4104cd: mov        eax, dword ptr [ebp - 0x20]
4104d0: cmp        eax, 0x10
4104d3: jb         0x410507
4104d5: mov        ecx, dword ptr [ebp - 0x34]
4104d8: lea        edx, [eax + 1]
4104db: cmp        edx, 0x1000
4104e1: jb         0x4104fb
4104e3: mov        esi, dword ptr [ecx - 4]
4104e6: add        ecx, -4
4104e9: sub        ecx, esi
4104eb: cmp        ecx, 0x20
4104ee: jae        0x41227d
4104f4: add        eax, 0x24
4104f7: mov        edx, eax
4104f9: mov        ecx, esi
4104fb: mov        dword ptr [esp + 4], edx
4104ff: mov        dword ptr [esp], ecx
410502: call       0x44c724
410507: mov        dword ptr [ebp - 0x24], 0
41050e: mov        dword ptr [ebp - 0x20], 0xf
410515: mov        byte ptr [ebp - 0x34], 0
410519: mov        eax, dword ptr [ebp - 0x38]
41051c: cmp        eax, 0x10
41051f: jb         0x410553
410521: mov        ecx, dword ptr [ebp - 0x4c]
410524: lea        edx, [eax + 1]
410527: cmp        edx, 0x1000
41052d: jb         0x410547
41052f: mov        esi, dword ptr [ecx - 4]
410532: add        ecx, -4
410535: sub        ecx, esi
410537: cmp        ecx, 0x20
41053a: jae        0x41227d
410540: add        eax, 0x24
410543: mov        edx, eax
410545: mov        ecx, esi
410547: mov        dword ptr [esp + 4], edx
41054b: mov        dword ptr [esp], ecx
41054e: call       0x44c724
410553: mov        dword ptr [ebp - 0x3c], 0
41055a: mov        dword ptr [ebp - 0x38], 0xf
410561: mov        byte ptr [ebp - 0x4c], 0
410565: mov        eax, dword ptr [ebp - 0x54]
410568: cmp        eax, 0x10
41056b: jb         0x4105a6
41056d: mov        ecx, dword ptr [ebp - 0x68]
410570: lea        edx, [eax + 1]
410573: cmp        edx, 0x1000
410579: jb         0x410593
41057b: mov        esi, dword ptr [ecx - 4]
41057e: add        ecx, -4
410581: sub        ecx, esi
410583: cmp        ecx, 0x20
410586: jae        0x41227d
41058c: add        eax, 0x24
41058f: mov        edx, eax
410591: mov        ecx, esi
410593: mov        dword ptr [esp + 4], edx
410597: mov        dword ptr [esp], ecx
41059a: call       0x44c724
41059f: mov        dword ptr [ebp - 0x10], 1
4105a6: mov        word ptr [ebp - 0x28], 0x39
4105ac: mov        dword ptr [ebp - 0x2c], 0x2e352e31
4105b3: mov        dword ptr [ebp - 0x30], 0x2f656369
4105ba: mov        dword ptr [ebp - 0x34], 0x76726553
4105c1: mov        dword ptr [ebp - 0x10], 1
4105c8: lea        eax, [ebp - 0x34]
4105cb: mov        dword ptr [esp], eax
4105ce: lea        ecx, [ebp - 0x68]
4105d1: call       0x4049e0
4105d6: sub        esp, 4
4105d9: mov        dword ptr [ebp - 0xa9], 0x223a22
4105e3: mov        dword ptr [ebp - 0xac], 0x22656372
4105ed: mov        dword ptr [ebp - 0xb0], 0x756f5322
4105f7: mov        dword ptr [ebp - 0x10], 2
4105fe: lea        eax, [ebp - 0xb0]
410604: mov        dword ptr [esp], eax
410607: lea        ecx, [ebp - 0xa0]
41060d: call       0x4049e0
410612: sub        esp, 4
410615: mov        dword ptr [ebp - 0x10], 3
41061c: movzx      eax, byte ptr [ebp - 0x34]
410620: mov        byte ptr [esp], al
410623: lea        eax, [ebp - 0x68]
410626: mov        dword ptr [esp + 8], eax
41062a: lea        eax, [ebp - 0xa0]
410630: mov        dword ptr [esp + 4], eax
410634: lea        ecx, [ebp - 0x4c]
410637: call       0x413810
41063c: sub        esp, 0xc
41063f: mov        eax, dword ptr [ebp - 0x3c]
410642: mov        ecx, dword ptr [ebp - 0x38]
410645: mov        edx, ecx
410647: sub        edx, eax
410649: cmp        edx, 2
41064c: jae        0x410690
41064e: mov        dword ptr [ebp - 0x10], 4
410655: movzx      eax, byte ptr [ebp - 0x34]
410659: mov        byte ptr [esp + 4], al
41065d: mov        dword ptr [esp + 0xc], 2
410665: mov        dword ptr [esp + 8], 0x4bc339
41066d: mov        dword ptr [esp], 2
410674: lea        ecx, [ebp - 0x4c]
410677: call       0x405a30
41067c: sub        esp, 0x10
41067f: jmp        0x4106af
410681: nop        word ptr cs:[eax + eax]
410690: lea        edx, [eax + 2]
410693: mov        dword ptr [ebp - 0x3c], edx
410696: lea        edx, [ebp - 0x4c]
410699: cmp        ecx, 0x10
41069c: jb         0x4106a1
41069e: mov        edx, dword ptr [ebp - 0x4c]
4106a1: mov        word ptr [edx + eax], 0x2c22
4106a7: mov        byte ptr [edx + eax + 2], 0
4106ac: lea        eax, [ebp - 0x4c]
4106af: movsd      xmm0, qword ptr [eax + 0x10]
4106b4: movsd      qword ptr [ebp - 0x24], xmm0
4106b9: movups     xmm0, xmmword ptr [eax]
4106bc: movups     xmmword ptr [ebp - 0x34], xmm0
4106c0: mov        dword ptr [eax + 0x10], 0
4106c7: mov        dword ptr [eax + 0x14], 0xf
4106ce: mov        byte ptr [eax], 0
4106d1: mov        eax, dword ptr [ebp - 0x24]
4106d4: cmp        dword ptr [ebp - 0x20], 0x10
4106d8: lea        ecx, [ebp - 0x34]
4106db: jb         0x4106e0
4106dd: mov        ecx, dword ptr [ebp - 0x34]
4106e0: mov        edx, dword ptr [ebp - 0x78]
4106e3: mov        ebx, dword ptr [ebp - 0x74]
4106e6: mov        esi, ebx
4106e8: sub        esi, edx
4106ea: cmp        eax, esi
4106ec: jbe        0x410720
4106ee: mov        dword ptr [ebp - 0x10], 5
4106f5: movzx      edx, byte ptr [ebp - 0x50]
4106f9: mov        byte ptr [esp + 4], dl
4106fd: mov        dword ptr [esp + 0xc], eax
410701: mov        dword ptr [esp + 8], ecx
410705: mov        dword ptr [esp], eax
410708: lea        ecx, [ebp - 0x88]
41070e: call       0x405a30
410713: sub        esp, 0x10
410716: mov        eax, dword ptr [ebp - 0x20]
410719: cmp        eax, 0x10
41071c: jae        0x410755
41071e: jmp        0x410787
410720: lea        esi, [edx + eax]
410723: mov        dword ptr [ebp - 0x78], esi
410726: lea        edi, [ebp - 0x88]
41072c: cmp        ebx, 0x10
41072f: jb         0x410737
410731: mov        edi, dword ptr [ebp - 0x88]
410737: add        edx, edi
410739: mov        dword ptr [esp + 8], eax
41073d: mov        dword ptr [esp + 4], ecx
410741: mov        dword ptr [esp], edx
410744: call       0x485720
410749: mov        byte ptr [edi + esi], 0
41074d: mov        eax, dword ptr [ebp - 0x20]
410750: cmp        eax, 0x10
410753: jb         0x410787
410755: mov        ecx, dword ptr [ebp - 0x34]
410758: lea        edx, [eax + 1]
41075b: cmp        edx, 0x1000
410761: jb         0x41077b
410763: mov        esi, dword ptr [ecx - 4]
410766: add        ecx, -4
410769: sub        ecx, esi
41076b: cmp        ecx, 0x20
41076e: jae        0x41227d
410774: add        eax, 0x24
410777: mov        edx, eax
410779: mov        ecx, esi
41077b: mov        dword ptr [esp + 4], edx
41077f: mov        dword ptr [esp], ecx
410782: call       0x44c724
410787: mov        dword ptr [ebp - 0x24], 0
41078e: mov        dword ptr [ebp - 0x20], 0xf
410795: mov        byte ptr [ebp - 0x34], 0
410799: mov        eax, dword ptr [ebp - 0x38]
41079c: cmp        eax, 0x10
41079f: jb         0x4107d3
4107a1: mov        ecx, dword ptr [ebp - 0x4c]
4107a4: lea        edx, [eax + 1]
4107a7: cmp        edx, 0x1000
4107ad: jb         0x4107c7
4107af: mov        esi, dword ptr [ecx - 4]
4107b2: add        ecx, -4
4107b5: sub        ecx, esi
4107b7: cmp        ecx, 0x20
4107ba: jae        0x41227d
4107c0: add        eax, 0x24
4107c3: mov        edx, eax
4107c5: mov        ecx, esi
4107c7: mov        dword ptr [esp + 4], edx
4107cb: mov        dword ptr [esp], ecx
4107ce: call       0x44c724
4107d3: mov        dword ptr [ebp - 0x3c], 0
4107da: mov        dword ptr [ebp - 0x38], 0xf
4107e1: mov        byte ptr [ebp - 0x4c], 0
4107e5: mov        eax, dword ptr [ebp - 0x8c]
4107eb: cmp        eax, 0x10
4107ee: jb         0x410825
4107f0: mov        ecx, dword ptr [ebp - 0xa0]
4107f6: lea        edx, [eax + 1]
4107f9: cmp        edx, 0x1000
4107ff: jb         0x410819
410801: mov        esi, dword ptr [ecx - 4]
410804: add        ecx, -4
410807: sub        ecx, esi
410809: cmp        ecx, 0x20
41080c: jae        0x41227d
410812: add        eax, 0x24
410815: mov        edx, eax
410817: mov        ecx, esi
410819: mov        dword ptr [esp + 4], edx
41081d: mov        dword ptr [esp], ecx
410820: call       0x44c724
410825: mov        eax, dword ptr [ebp - 0x54]
410828: cmp        eax, 0x10
41082b: jb         0x410866
41082d: mov        ecx, dword ptr [ebp - 0x68]
410830: lea        edx, [eax + 1]
410833: cmp        edx, 0x1000
410839: jb         0x410853
41083b: mov        esi, dword ptr [ecx - 4]
41083e: add        ecx, -4
410841: sub        ecx, esi
410843: cmp        ecx, 0x20
410846: jae        0x41227d
41084c: add        eax, 0x24
41084f: mov        edx, eax
410851: mov        ecx, esi
410853: mov        dword ptr [esp + 4], edx
410857: mov        dword ptr [esp], ecx
41085a: call       0x44c724
41085f: mov        dword ptr [ebp - 0x10], 1
410866: mov        dword ptr [ebp - 0x10], 1
41086d: lea        eax, [ebp - 0x68]
410870: mov        dword ptr [esp], eax
410873: call       0x416cf0
410878: mov        word ptr [ebp - 0xa4], 0x22
410881: mov        dword ptr [ebp - 0xa8], 0x3a22656d
41088b: mov        dword ptr [ebp - 0xac], 0x6954646c
410895: mov        dword ptr [ebp - 0xb0], 0x69754222
41089f: mov        dword ptr [ebp - 0x10], 6
4108a6: lea        eax, [ebp - 0xb0]
4108ac: mov        dword ptr [esp], eax
4108af: lea        ecx, [ebp - 0xa0]
4108b5: call       0x4049e0
4108ba: sub        esp, 4
4108bd: mov        dword ptr [ebp - 0x10], 7
4108c4: movzx      eax, byte ptr [ebp - 0x34]
4108c8: mov        byte ptr [esp], al
4108cb: lea        eax, [ebp - 0x68]
4108ce: mov        dword ptr [esp + 8], eax
4108d2: lea        eax, [ebp - 0xa0]
4108d8: mov        dword ptr [esp + 4], eax
4108dc: lea        ecx, [ebp - 0x4c]
4108df: call       0x413810
4108e4: sub        esp, 0xc
4108e7: mov        eax, dword ptr [ebp - 0x3c]
4108ea: mov        ecx, dword ptr [ebp - 0x38]
4108ed: mov        edx, ecx
4108ef: sub        edx, eax
4108f1: cmp        edx, 2
4108f4: jae        0x410930
4108f6: mov        dword ptr [ebp - 0x10], 8
4108fd: movzx      eax, byte ptr [ebp - 0x34]
410901: mov        byte ptr [esp + 4], al
410905: mov        dword ptr [esp + 0xc], 2
41090d: mov        dword ptr [esp + 8], 0x4bc339
410915: mov        dword ptr [esp], 2
41091c: lea        ecx, [ebp - 0x4c]
41091f: call       0x405a30
410924: sub        esp, 0x10
410927: jmp        0x41094f
410929: nop        dword ptr [eax]
410930: lea        edx, [eax + 2]
410933: mov        dword ptr [ebp - 0x3c], edx
410936: lea        edx, [ebp - 0x4c]
410939: cmp        ecx, 0x10
41093c: jb         0x410941
41093e: mov        edx, dword ptr [ebp - 0x4c]
410941: mov        word ptr [edx + eax], 0x2c22
410947: mov        byte ptr [edx + eax + 2], 0
41094c: lea        eax, [ebp - 0x4c]
41094f: movsd      xmm0, qword ptr [eax + 0x10]
410954: movsd      qword ptr [ebp - 0x24], xmm0
410959: movups     xmm0, xmmword ptr [eax]
41095c: movups     xmmword ptr [ebp - 0x34], xmm0
410960: mov        dword ptr [eax + 0x10], 0
410967: mov        dword ptr [eax + 0x14], 0xf
41096e: mov        byte ptr [eax], 0
410971: mov        eax, dword ptr [ebp - 0x24]
410974: cmp        dword ptr [ebp - 0x20], 0x10
410978: lea        ecx, [ebp - 0x34]
41097b: jb         0x410980
41097d: mov        ecx, dword ptr [ebp - 0x34]
410980: mov        edx, dword ptr [ebp - 0x78]
410983: mov        ebx, dword ptr [ebp - 0x74]
410986: mov        esi, ebx
410988: sub        esi, edx
41098a: cmp        eax, esi
41098c: jbe        0x4109d0
41098e: mov        dword ptr [ebp - 0x10], 9
410995: movzx      edx, byte ptr [ebp - 0x50]
410999: mov        byte ptr [esp + 4], dl
41099d: mov        dword ptr [esp + 0xc], eax
4109a1: mov        dword ptr [esp + 8], ecx
4109a5: mov        dword ptr [esp], eax
4109a8: lea        ecx, [ebp - 0x88]
4109ae: call       0x405a30
4109b3: sub        esp, 0x10
4109b6: mov        eax, dword ptr [ebp - 0x20]
... (760 more instructions in this function)
```

## Function #17 @ `0x4639c0` — 1260 insns, 4545 B

```asm
4639c0: push       ebp
4639c1: mov        ebp, esp
4639c3: sub        esp, 0x248
4639c9: mov        eax, dword ptr [0x4d2340]
4639ce: xor        eax, ebp
4639d0: mov        dword ptr [ebp - 4], eax
4639d3: mov        eax, dword ptr [ebp + 0xc]
4639d6: mov        ecx, 0x490
4639db: push       ebx
4639dc: push       esi
4639dd: push       edi
4639de: mov        edi, dword ptr [ebp + 8]
4639e1: mov        ebx, eax
4639e3: shl        ebx, 4
4639e6: add        ebx, edi
4639e8: mov        dword ptr [ebp - 0x1d0], eax
4639ee: mov        dword ptr [ebp - 0x1d4], 0xffffffff
4639f8: cmp        dword ptr [edi + 0x358], 2
4639ff: mov        esi, dword ptr [edi]
463a01: mov        dword ptr [ebp - 0x1b0], esi
463a07: mov        dword ptr [ebp - 0x1b4], 0
463a11: mov        dword ptr [ebp - 0x1c8], 0
463a1b: mov        dword ptr [ebp - 0x1ac], ecx
463a21: jne        0x463a40
463a23: cmp        dword ptr [edi + 0x424], -1
463a2a: mov        eax, 0x480
463a2f: cmovne     eax, ecx
463a32: cmp        dword ptr [eax + edi], 2
463a36: je         0x463a40
463a38: mov        eax, dword ptr [edi + 0x34c]
463a3e: jmp        0x463a46
463a40: mov        eax, dword ptr [edi + 0x304]
463a46: push       1
463a48: push       2
463a4a: push       1
463a4c: push       5
463a4e: mov        dword ptr [ebp - 0x1c0], eax
463a54: call       0x44a520
463a59: add        esp, 0x10
463a5c: test       al, al
463a5e: je         0x463a6e
463a60: push       0x4ca2a8
463a65: push       esi
463a66: call       0x447bb0
463a6b: add        esp, 8
463a6e: cmp        byte ptr [edi + 0x51a], 0
463a75: je         0x463aaa
463a77: push       0x4c0ea4
463a7c: push       0x4c11e8
463a81: call       dword ptr [0x4cc018]  ; KERNEL32.dll!GetModuleHandleA
463a87: push       eax
463a88: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
463a8e: test       eax, eax
463a90: jne        0x463aaa
463a92: push       3
463a94: push       2
463a96: push       3
463a98: push       6
463a9a: call       0x44a520
463a9f: add        esp, 0x10
463aa2: test       al, al
463aa4: je         0x463aaa
463aa6: mov        cl, 1
463aa8: jmp        0x463aac
463aaa: xor        cl, cl
463aac: mov        eax, dword ptr [ebx + 0x468]
463ab2: mov        byte ptr [eax + 0x46], cl
463ab5: cmp        dword ptr [edi + 0x358], 2
463abc: jne        0x463ae0
463abe: cmp        dword ptr [edi + 0x424], -1
463ac5: mov        eax, 0x480
463aca: mov        ecx, 0x490
463acf: cmovne     eax, ecx
463ad2: cmp        dword ptr [eax + edi], 2
463ad6: je         0x463ae0
463ad8: mov        eax, dword ptr [edi + 0x4dc]
463ade: jmp        0x463ae6
463ae0: mov        eax, dword ptr [edi + 0x4b0]
463ae6: test       eax, eax
463ae8: je         0x463b2e
463aea: push       3
463aec: push       2
463aee: push       1
463af0: push       6
463af2: call       0x44a520
463af7: add        esp, 0x10
463afa: test       al, al
463afc: je         0x463b0a
463afe: mov        eax, dword ptr [ebx + 0x468]
463b04: mov        byte ptr [eax + 0x47], 1
463b08: jmp        0x463b38
463b0a: push       0x4ca030
463b0f: push       esi
463b10: call       0x447c70
463b15: add        esp, 8
463b18: mov        eax, 0x4d
463b1d: pop        edi
463b1e: pop        esi
463b1f: pop        ebx
463b20: mov        ecx, dword ptr [ebp - 4]
463b23: xor        ecx, ebp
463b25: call       0x44c771
463b2a: mov        esp, ebp
463b2c: pop        ebp
463b2d: ret        
463b2e: mov        eax, dword ptr [ebx + 0x468]
463b34: mov        byte ptr [eax + 0x47], 0
463b38: mov        eax, dword ptr [ebx + 0x468]
463b3e: mov        dword ptr [eax], 0
463b44: cmp        dword ptr [edi + 0x358], 2
463b4b: jne        0x463b6f
463b4d: cmp        dword ptr [edi + 0x424], -1
463b54: mov        eax, 0x480
463b59: mov        ecx, 0x490
463b5e: cmovne     eax, ecx
463b61: cmp        dword ptr [eax + edi], 2
463b65: je         0x463b6f
463b67: mov        al, byte ptr [esi + 0x8cf]
463b6d: jmp        0x463b75
463b6f: mov        al, byte ptr [esi + 0x873]
463b75: test       al, al
463b77: je         0x463bbd
463b79: push       edi
463b7a: call       0x4416b0
463b7f: push       dword ptr [ebp - 0x1d0]
463b85: lea        eax, [ebp - 0x1c8]
463b8b: push       0
463b8d: push       eax
463b8e: push       edi
463b8f: call       0x441710
463b94: add        esp, 0x14
463b97: test       al, al
463b99: jne        0x463bb4
463b9b: mov        ecx, dword ptr [ebx + 0x468]
463ba1: mov        eax, dword ptr [ebp - 0x1c8]
463ba7: mov        dword ptr [ecx], eax
463ba9: mov        eax, dword ptr [ebx + 0x468]
463baf: mov        eax, dword ptr [eax]
463bb1: inc        dword ptr [eax + 0x10]
463bb4: push       edi
463bb5: call       0x4416e0
463bba: add        esp, 4
463bbd: mov        eax, dword ptr [ebx + 0x468]
463bc3: cmp        dword ptr [eax], 0
463bc6: jne        0x464048
463bcc: push       0x38
463bce: lea        eax, [ebp - 0x230]
463bd4: push       0
463bd6: push       eax
463bd7: call       0x485ca0
463bdc: add        esp, 0xc
463bdf: mov        dword ptr [ebp - 0x230], 4
463be9: cmp        byte ptr [edi + 0x4cc], 0
463bf0: je         0x463c26
463bf2: mov        ecx, dword ptr [ebx + 0x468]
463bf8: mov        eax, 0x20
463bfd: mov        edx, 8
463c02: cmp        byte ptr [ecx + 0x47], 0
463c06: cmovne     eax, edx
463c09: mov        dword ptr [ebp - 0x200], eax
463c0f: cmp        byte ptr [esi + 0x89f], 0
463c16: je         0x463c1f
463c18: or         eax, 0x1800
463c1d: jmp        0x463c2b
463c1f: or         eax, 0x200
463c24: jmp        0x463c2b
463c26: mov        eax, 0x1808
463c2b: cmp        byte ptr [edi + 0x4cd], 0
463c32: mov        dword ptr [ebp - 0x200], eax
463c38: jne        0x463c43
463c3a: or         eax, 4
463c3d: mov        dword ptr [ebp - 0x200], eax
463c43: mov        eax, dword ptr [edi + 0x4a4]
463c49: cmp        eax, 7
463c4c: ja         0x46402f
463c52: jmp        dword ptr [eax*4 + 0x4643f0]
463c59: lea        eax, [ebp - 0x230]
463c5f: push       edi
463c60: push       eax
463c61: call       0x462930
463c66: add        esp, 8
463c69: test       eax, eax
463c6b: je         0x463c94
463c6d: pop        edi
463c6e: pop        esi
463c6f: pop        ebx
463c70: mov        ecx, dword ptr [ebp - 4]
463c73: xor        ecx, ebp
463c75: call       0x44c771
463c7a: mov        esp, ebp
463c7c: pop        ebp
463c7d: ret        
463c7e: mov        dword ptr [ebp - 0x210], 0x20
463c88: jmp        0x463c94
463c8a: mov        dword ptr [ebp - 0x210], 8
463c94: mov        edx, dword ptr [edi + 0x358]
463c9a: mov        ecx, 0x480
463c9f: cmp        edx, 2
463ca2: jne        0x463cc1
463ca4: cmp        dword ptr [edi + 0x424], -1
463cab: mov        eax, ecx
463cad: cmovne     eax, dword ptr [ebp - 0x1ac]
463cb4: cmp        dword ptr [eax + edi], edx
463cb7: je         0x463cc1
463cb9: mov        eax, dword ptr [edi + 0x4ec]
463cbf: jmp        0x463cc7
463cc1: mov        eax, dword ptr [edi + 0x4c0]
463cc7: test       eax, eax
463cc9: je         0x463d31
463ccb: cmp        edx, 2
463cce: jne        0x463cec
463cd0: cmp        dword ptr [edi + 0x424], -1
463cd7: mov        eax, 0x490
463cdc: cmovne     ecx, eax
463cdf: cmp        dword ptr [ecx + edi], edx
463ce2: je         0x463cec
463ce4: mov        eax, dword ptr [edi + 0x4ec]
463cea: jmp        0x463cf2
463cec: mov        eax, dword ptr [edi + 0x4c0]
463cf2: push       eax
463cf3: lea        eax, [ebp - 0x230]
463cf9: push       eax
463cfa: call       0x4637a0
463cff: add        esp, 8
463d02: mov        dword ptr [ebp - 0x1ac], eax
463d08: test       eax, eax
463d0a: je         0x463d31
463d0c: push       0x4c31ec
463d11: push       esi
463d12: call       0x447c70
463d17: mov        eax, dword ptr [ebp - 0x1ac]
463d1d: add        esp, 8
463d20: pop        edi
463d21: pop        esi
463d22: pop        ebx
463d23: mov        ecx, dword ptr [ebp - 4]
463d26: xor        ecx, ebp
463d28: call       0x44c771
463d2d: mov        esp, ebp
463d2f: pop        ebp
463d30: ret        
463d31: mov        eax, dword ptr [esi + 0x888]
463d37: test       eax, eax
463d39: je         0x463f0b
463d3f: push       eax
463d40: call       0x481100
463d45: add        esp, 4
463d48: mov        dword ptr [ebp - 0x1bc], eax
463d4e: test       eax, eax
463d50: je         0x4641a3
463d56: lea        ecx, [ebp - 0x1b8]
463d5c: push       ecx
463d5d: lea        ecx, [ebp - 0x1c4]
463d63: push       ecx
463d64: lea        ecx, [ebp - 0x1cc]
463d6a: push       ecx
463d6b: push       eax
463d6c: call       0x463820
463d71: add        esp, 0x10
463d74: mov        dword ptr [ebp - 0x1ac], eax
463d7a: test       eax, eax
463d7c: je         0x463dbe
463d7e: mov        ebx, dword ptr [ebp - 0x1bc]
463d84: push       ebx
463d85: push       0x4c0058
463d8a: push       esi
463d8b: call       0x447c70
463d90: mov        esi, dword ptr [0x4d2298]
463d96: add        esp, 0xc
463d99: mov        ecx, esi
463d9b: push       ebx
463d9c: call       dword ptr [0x4cb9d8]
463da2: call       esi
463da4: mov        eax, dword ptr [ebp - 0x1ac]
463daa: add        esp, 4
463dad: pop        edi
463dae: pop        esi
463daf: pop        ebx
463db0: mov        ecx, dword ptr [ebp - 4]
463db3: xor        ecx, ebp
463db5: call       0x44c771
463dba: mov        esp, ebp
463dbc: pop        ebp
463dbd: ret        
463dbe: push       dword ptr [ebp - 0x1c4]
463dc4: mov        eax, dword ptr [ebp - 0x1cc]
463dca: or         eax, 0x4000
463dcf: push       eax
463dd0: push       0
463dd2: push       0
463dd4: push       0xa
463dd6: call       dword ptr [0x4cc2f8]  ; CRYPT32.dll!CertOpenStore
463ddc: mov        dword ptr [ebp - 0x1ac], eax
463de2: test       eax, eax
463de4: jne        0x463e4b
463de6: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
463dec: mov        ebx, dword ptr [ebp - 0x1c4]
463df2: push       eax
463df3: push       ebx
463df4: push       dword ptr [ebp - 0x1cc]
463dfa: push       0x4bf5a4
463dff: push       esi
463e00: call       0x447c70
463e05: mov        esi, dword ptr [0x4d2298]
463e0b: add        esp, 0x14
463e0e: mov        ecx, esi
463e10: push       ebx
463e11: call       dword ptr [0x4cb9d8]
463e17: call       esi
463e19: add        esp, 4
463e1c: push       dword ptr [ebp - 0x1bc]
463e22: mov        esi, dword ptr [0x4d2298]
463e28: mov        ecx, esi
463e2a: call       dword ptr [0x4cb9d8]
463e30: call       esi
463e32: add        esp, 4
463e35: pop        edi
463e36: pop        esi
463e37: mov        eax, 0x3a
463e3c: pop        ebx
463e3d: mov        ecx, dword ptr [ebp - 4]
463e40: xor        ecx, ebp
463e42: call       0x44c771
463e47: mov        esp, ebp
463e49: pop        ebp
463e4a: ret        
463e4b: push       dword ptr [ebp - 0x1c4]
463e51: mov        esi, dword ptr [0x4d2298]
463e57: mov        ecx, esi
463e59: call       dword ptr [0x4cb9d8]
463e5f: call       esi
463e61: add        esp, 4
463e64: mov        dword ptr [ebp - 0x1dc], 0x14
463e6e: lea        eax, [ebp - 0x18]
463e71: mov        dword ptr [ebp - 0x1d8], eax
463e77: lea        eax, [ebp - 0x1dc]
463e7d: push       0
463e7f: push       0
463e81: push       eax
463e82: lea        eax, [ebp - 0x18]
463e85: push       eax
463e86: push       4
463e88: push       0x28
463e8a: push       dword ptr [ebp - 0x1b8]
463e90: call       dword ptr [0x4cc304]  ; CRYPT32.dll!CryptStringToBinaryW
463e96: test       eax, eax
463e98: je         0x463e1c
463e9a: push       0
463e9c: lea        eax, [ebp - 0x1dc]
463ea2: push       eax
463ea3: push       0x10000
463ea8: push       0
463eaa: push       0x10001
463eaf: push       dword ptr [ebp - 0x1ac]
463eb5: call       dword ptr [0x4cc2dc]  ; CRYPT32.dll!CertFindCertificateInStore
463ebb: push       dword ptr [ebp - 0x1bc]
463ec1: mov        esi, dword ptr [0x4d2298]
463ec7: mov        ecx, esi
463ec9: mov        dword ptr [ebp - 0x1b4], eax
463ecf: call       dword ptr [0x4cb9d8]
463ed5: call       esi
463ed7: add        esp, 4
463eda: cmp        dword ptr [ebp - 0x1b4], 0
463ee1: je         0x463e35
463ee7: push       0
463ee9: push       dword ptr [ebp - 0x1ac]
463eef: lea        eax, [ebp - 0x1b4]
463ef5: mov        dword ptr [ebp - 0x22c], 1
463eff: mov        dword ptr [ebp - 0x228], eax
463f05: call       dword ptr [0x4cc2d0]  ; CRYPT32.dll!CertCloseStore
463f0b: mov        esi, dword ptr [0x4d22a4]
463f11: mov        ecx, esi
463f13: push       0x18
463f15: push       1
463f17: call       dword ptr [0x4cb9d8]
463f1d: call       esi
463f1f: mov        ecx, dword ptr [ebx + 0x468]
463f25: add        esp, 8
463f28: mov        dword ptr [ecx], eax
463f2a: mov        eax, dword ptr [ebx + 0x468]
463f30: mov        eax, dword ptr [eax]
463f32: test       eax, eax
463f34: jne        0x463f74
463f36: push       0x4bf330
463f3b: push       dword ptr [ebp - 0x1b0]
463f41: call       0x447c70
463f46: mov        eax, dword ptr [ebp - 0x1b4]
463f4c: add        esp, 8
463f4f: test       eax, eax
463f51: je         0x4641a3
463f57: push       eax
463f58: call       dword ptr [0x4cc2ec]  ; CRYPT32.dll!CertFreeCertificateContext
463f5e: pop        edi
463f5f: pop        esi
463f60: mov        eax, 0x1b
463f65: pop        ebx
463f66: mov        ecx, dword ptr [ebp - 4]
463f69: xor        ecx, ebp
463f6b: call       0x44c771
463f70: mov        esp, ebp
463f72: pop        ebp
463f73: ret        
463f74: mov        dword ptr [eax + 0x10], 1
463f7b: mov        eax, dword ptr [ebx + 0x468]
463f81: mov        ecx, dword ptr [eax]
463f83: lea        eax, [ecx + 8]
463f86: push       eax
463f87: push       ecx
463f88: push       0
463f8a: push       0
463f8c: lea        eax, [ebp - 0x230]
463f92: push       eax
463f93: mov        eax, dword ptr [0x4d4f5c]
463f98: push       0
463f9a: push       2
463f9c: push       0x4ca560
463fa1: mov        esi, dword ptr [eax + 0xc]
463fa4: mov        ecx, esi
463fa6: push       0
463fa8: call       dword ptr [0x4cb9d8]
463fae: call       esi
463fb0: mov        ecx, dword ptr [ebp - 0x1b4]
463fb6: mov        esi, eax
463fb8: mov        dword ptr [ebp - 0x1b8], esi
463fbe: test       ecx, ecx
463fc0: je         0x463fc9
463fc2: push       ecx
463fc3: call       dword ptr [0x4cc2ec]  ; CRYPT32.dll!CertFreeCertificateContext
463fc9: test       esi, esi
463fcb: je         0x464042
463fcd: push       0x100
463fd2: lea        eax, [ebp - 0x198]
463fd8: push       eax
463fd9: push       esi
463fda: call       0x437e00
463fdf: push       eax
463fe0: push       0x4c03bc
463fe5: push       dword ptr [ebp - 0x1b0]
463feb: call       0x447c70
463ff0: mov        eax, dword ptr [ebx + 0x468]
463ff6: add        esp, 0x18
463ff9: mov        esi, dword ptr [0x4d2298]
463fff: mov        ecx, esi
464001: push       dword ptr [eax]
464003: call       dword ptr [0x4cb9d8]
464009: call       esi
46400b: mov        eax, dword ptr [ebx + 0x468]
464011: add        esp, 4
464014: cmp        dword ptr [ebp - 0x1b8], 0x80090300
46401e: mov        dword ptr [eax], 0
464024: je         0x4641a3
46402a: jmp        0x4643da
46402f: push       0x4c2e78
464034: push       esi
464035: call       0x447c70
46403a: add        esp, 8
46403d: jmp        0x4643da
464042: mov        esi, dword ptr [ebp - 0x1b0]
464048: lea        eax, [ebp - 0x1ec]
46404e: push       eax
46404f: push       dword ptr [ebp - 0x1c0]
464055: push       2
464057: call       0x460470
46405c: add        esp, 0xc
46405f: test       eax, eax
464061: jne        0x46407e
464063: lea        eax, [ebp - 0x1a8]
464069: push       eax
46406a: push       dword ptr [ebp - 0x1c0]
464070: push       0x17
464072: call       0x460470
464077: add        esp, 0xc
46407a: test       eax, eax
46407c: je         0x46408c
46407e: push       0x4c669c
464083: push       esi
464084: call       0x447bb0
464089: add        esp, 8
46408c: mov        eax, dword ptr [ebx + 0x468]
464092: cmp        byte ptr [eax + 0x46], 0
464096: je         0x464103
464098: push       0x4c3df0
46409d: push       0x4c5754
4640a2: push       esi
4640a3: mov        dword ptr [ebp - 0x94], 2
4640ad: mov        byte ptr [ebp - 0x8e], 8
4640b4: mov        dword ptr [ebp - 0x8d], 0x70747468
4640be: mov        dword ptr [ebp - 0x89], 0x312e312f
4640c8: call       0x447bb0
4640cd: push       9
4640cf: call       0x44a1c0
4640d4: mov        word ptr [ebp - 0x90], ax
4640db: movzx      eax, ax
4640de: add        eax, 6
4640e1: mov        dword ptr [ebp - 0x98], eax
4640e7: lea        eax, [ebp - 0x98]
4640ed: push       0x13
4640ef: push       eax
4640f0: lea        eax, [ebp - 0x1f8]
4640f6: push       0x12
... (760 more instructions in this function)
```

## Function #18 @ `0x43a9a0` — 1193 insns, 3652 B

```asm
43a9a0: push       ebp
43a9a1: mov        ebp, esp
43a9a3: sub        esp, 0x4c
43a9a6: mov        eax, dword ptr [0x4d2340]
43a9ab: xor        eax, ebp
43a9ad: mov        dword ptr [ebp - 4], eax
43a9b0: movups     xmm0, xmmword ptr [ebp + 0xc]
43a9b4: push       ebx
43a9b5: push       esi
43a9b6: mov        esi, dword ptr [ebp + 0x1c]
43a9b9: xor        ebx, ebx
43a9bb: mov        byte ptr [ebp - 0x1d], 0
43a9bf: mov        byte ptr [ebp - 0x25], 0
43a9c3: mov        byte ptr [ebp - 0x26], 0
43a9c7: push       edi
43a9c8: mov        edi, dword ptr [ebp + 8]
43a9cb: mov        dword ptr [ebp - 0x1c], edi
43a9ce: movups     xmmword ptr [ebp - 0x14], xmm0
43a9d2: test       esi, esi
43a9d4: je         0x43a9e2
43a9d6: cmp        dword ptr [esi + 0x1108], 0xc0dedbad
43a9e0: je         0x43aa03
43a9e2: mov        eax, 2
43a9e7: pop        edi
43a9e8: pop        esi
43a9e9: pop        ebx
43a9ea: mov        ecx, dword ptr [ebp - 4]
43a9ed: xor        ecx, ebp
43a9ef: call       0x44c771
43a9f4: mov        esp, ebp
43a9f6: pop        ebp
43a9f7: ret        
43a9f8: nop        dword ptr [eax + eax]
43aa00: mov        edi, dword ptr [ebp - 0x1c]
43aa03: xor        eax, eax
43aa05: mov        byte ptr [ebp - 0x15], 0
43aa09: mov        dword ptr [ebp - 0x24], eax
43aa0c: cmp        dword ptr [esi + 8], eax
43aa0f: jne        0x43aa22
43aa11: mov        eax, dword ptr [esi + 0x24]
43aa14: cmp        eax, 2
43aa17: jle        0x43aa22
43aa19: cmp        eax, 0xe
43aa1c: jl         0x43b763
43aa22: push       1
43aa24: push       edi
43aa25: call       0x43a740
43aa2a: add        esp, 8
43aa2d: test       al, al
43aa2f: je         0x43aa3a
43aa31: push       edi
43aa32: call       0x439a20
43aa37: add        esp, 4
43aa3a: mov        eax, dword ptr [esi + 8]
43aa3d: test       eax, eax
43aa3f: je         0x43abb5
43aa45: mov        ecx, dword ptr [esi + 0x24]
43aa48: cmp        ecx, 2
43aa4b: jle        0x43aa5f
43aa4d: cmp        ecx, 0xf
43aa50: jge        0x43aa5f
43aa52: mov        dword ptr [eax], esi
43aa54: mov        eax, dword ptr [esi + 8]
43aa57: test       eax, eax
43aa59: je         0x43abb5
43aa5f: mov        ecx, dword ptr [esi + 0x24]
43aa62: lea        eax, [ecx - 2]
43aa65: cmp        eax, 0xc
43aa68: ja         0x43abb5
43aa6e: cmp        ecx, 8
43aa71: setle      al
43aa74: movzx      eax, al
43aa77: push       eax
43aa78: lea        eax, [ebp - 0x14]
43aa7b: push       eax
43aa7c: push       esi
43aa7d: call       0x448be0
43aa82: add        esp, 0xc
43aa85: test       edx, edx
43aa87: jg         0x43abb5
43aa8d: jl         0x43aa97
43aa8f: test       eax, eax
43aa91: jae        0x43abb5
43aa97: mov        eax, dword ptr [esi + 0x24]
43aa9a: movups     xmm0, xmmword ptr [esi + 0xbc8]
43aaa1: cmp        eax, 3
43aaa4: jne        0x43aad4
43aaa6: sub        esp, 0x10
43aaa9: mov        eax, esp
43aaab: sub        esp, 0x10
43aaae: movups     xmmword ptr [eax], xmm0
43aab1: mov        eax, esp
43aab3: movups     xmm0, xmmword ptr [ebp - 0x14]
43aab7: movups     xmmword ptr [eax], xmm0
43aaba: call       0x454040
43aabf: push       edx
43aac0: push       eax
43aac1: push       0x4bfe6c
43aac6: push       esi
43aac7: call       0x447c70
43aacc: add        esp, 0x30
43aacf: jmp        0x43ab88
43aad4: cmp        eax, 4
43aad7: jne        0x43ab07
43aad9: sub        esp, 0x10
43aadc: mov        eax, esp
43aade: sub        esp, 0x10
43aae1: movups     xmmword ptr [eax], xmm0
43aae4: mov        eax, esp
43aae6: movups     xmm0, xmmword ptr [ebp - 0x14]
43aaea: movups     xmmword ptr [eax], xmm0
43aaed: call       0x454040
43aaf2: push       edx
43aaf3: push       eax
43aaf4: push       0x4bfe3c
43aaf9: push       esi
43aafa: call       0x447c70
43aaff: add        esp, 0x30
43ab02: jmp        0x43ab88
43ab07: mov        edx, dword ptr [esi + 0x88]
43ab0d: mov        eax, edx
43ab0f: mov        ecx, dword ptr [esi + 0x8c]
43ab15: and        eax, ecx
43ab17: mov        ebx, dword ptr [esi + 0x98]
43ab1d: mov        edi, dword ptr [esi + 0x9c]
43ab23: cmp        eax, -1
43ab26: je         0x43ab5a
43ab28: push       ecx
43ab29: push       edx
43ab2a: push       edi
43ab2b: push       ebx
43ab2c: sub        esp, 0x10
43ab2f: mov        eax, esp
43ab31: sub        esp, 0x10
43ab34: movups     xmmword ptr [eax], xmm0
43ab37: mov        eax, esp
43ab39: movups     xmm0, xmmword ptr [ebp - 0x14]
43ab3d: movups     xmmword ptr [eax], xmm0
43ab40: call       0x454040
43ab45: add        esp, 0x20
43ab48: push       edx
43ab49: push       eax
43ab4a: push       0x4c9a08
43ab4f: push       esi
43ab50: call       0x447c70
43ab55: add        esp, 0x20
43ab58: jmp        0x43ab88
43ab5a: push       edi
43ab5b: push       ebx
43ab5c: sub        esp, 0x10
43ab5f: mov        eax, esp
43ab61: sub        esp, 0x10
43ab64: movups     xmmword ptr [eax], xmm0
43ab67: mov        eax, esp
43ab69: movups     xmm0, xmmword ptr [ebp - 0x14]
43ab6d: movups     xmmword ptr [eax], xmm0
43ab70: call       0x454040
43ab75: add        esp, 0x20
43ab78: push       edx
43ab79: push       eax
43ab7a: push       0x4c99c0
43ab7f: push       esi
43ab80: call       0x447c70
43ab85: add        esp, 0x18
43ab88: cmp        dword ptr [esi + 0x24], 8
43ab8c: jle        0x43ab9f
43ab8e: push       2
43ab90: push       dword ptr [esi + 8]
43ab93: call       0x4493b0
43ab98: add        esp, 8
43ab9b: mov        byte ptr [ebp - 0x15], 1
43ab9f: push       1
43aba1: mov        ebx, 0x1c
43aba6: push       ebx
43aba7: push       esi
43aba8: call       0x439c80
43abad: add        esp, 0xc
43abb0: jmp        0x43b633
43abb5: mov        eax, dword ptr [esi + 0x24]
43abb8: cmp        eax, 0x10
43abbb: ja         0x43b772
43abc1: jmp        dword ptr [eax*4 + 0x43b7a0]
43abc8: push       esi
43abc9: call       0x45a760
43abce: mov        ebx, eax
43abd0: add        esp, 4
43abd3: test       ebx, ebx
43abd5: jne        0x43b633
43abdb: push       2
43abdd: push       esi
43abde: call       0x439ab0
43abe3: push       1
43abe5: push       esi
43abe6: call       0x45c960
43abeb: add        esp, 0x10
43abee: mov        dword ptr [ebp - 0x24], 0xffffffff
43abf5: jmp        0x43b633
43abfa: push       2
43abfc: push       esi
43abfd: call       0x45c960
43ac02: mov        eax, dword ptr [esi + 0x640]
43ac08: add        esp, 8
43ac0b: test       eax, eax
43ac0d: je         0x43ac1d
43ac0f: push       9
43ac11: cdq        
43ac12: push       edx
43ac13: push       eax
43ac14: push       esi
43ac15: call       0x438fd0
43ac1a: add        esp, 0x10
43ac1d: mov        eax, dword ptr [esi + 0x644]
43ac23: test       eax, eax
43ac25: je         0x43ac35
43ac27: push       2
43ac29: cdq        
43ac2a: push       edx
43ac2b: push       eax
43ac2c: push       esi
43ac2d: call       0x438fd0
43ac32: add        esp, 0x10
43ac35: lea        eax, [ebp - 0x1d]
43ac38: push       eax
43ac39: lea        eax, [ebp - 0x35]
43ac3c: push       eax
43ac3d: push       esi
43ac3e: call       0x442b10
43ac43: mov        ebx, eax
43ac45: add        esp, 0xc
43ac48: cmp        ebx, 0x59
43ac4b: jne        0x43ac70
43ac4d: push       1
43ac4f: push       esi
43ac50: call       0x439ab0
43ac55: lea        eax, [esi + 0xc]
43ac58: push       eax
43ac59: push       esi
43ac5a: push       dword ptr [edi + 0x28]
43ac5d: lea        eax, [edi + 0x24]
43ac60: push       eax
43ac61: call       0x454170
43ac66: add        esp, 0x18
43ac69: xor        ebx, ebx
43ac6b: jmp        0x43b633
43ac70: cmp        byte ptr [esi + 0x1032], 0
43ac77: je         0x43ac8f
43ac79: push       0x4c5994
43ac7e: push       esi
43ac7f: call       0x447bb0
43ac84: push       dword ptr [esi + 0x78]
43ac87: call       0x439a20
43ac8c: add        esp, 0xc
43ac8f: test       ebx, ebx
43ac91: jne        0x43b633
43ac97: cmp        byte ptr [ebp - 0x35], bl
43ac9a: je         0x43aca3
43ac9c: push       3
43ac9e: jmp        0x43b62a
43aca3: cmp        byte ptr [ebp - 0x1d], 0
43aca7: mov        dword ptr [ebp - 0x24], 0xffffffff
43acae: je         0x43acb7
43acb0: push       8
43acb2: jmp        0x43b62a
43acb7: push       dword ptr [esi + 8]
43acba: call       0x45e140
43acbf: add        esp, 4
43acc2: test       al, al
43acc4: je         0x43accd
43acc6: push       5
43acc8: jmp        0x43b62a
43accd: push       4
43accf: jmp        0x43b62a
43acd4: mov        edi, dword ptr [esi + 8]
43acd7: mov        dword ptr [ebp - 0x2c], 0
43acde: cmp        byte ptr [edi + 0x506], 0
43ace5: je         0x43acef
43ace7: mov        eax, dword ptr [edi + 0x34c]
43aced: jmp        0x43ad06
43acef: cmp        byte ptr [edi + 0x503], 0
43acf6: je         0x43ad00
43acf8: mov        eax, dword ptr [edi + 0x31c]
43acfe: jmp        0x43ad06
43ad00: mov        eax, dword ptr [edi + 0x304]
43ad06: push       dword ptr [edi + 0x364]
43ad0c: mov        dword ptr [ebp - 0x34], eax
43ad0f: push       eax
43ad10: push       edi
43ad11: call       0x454c90
43ad16: add        esp, 0xc
43ad19: mov        dword ptr [ebp - 0x2c], eax
43ad1c: test       eax, eax
43ad1e: je         0x43ad45
43ad20: push       dword ptr [ebp - 0x34]
43ad23: mov        dword ptr [edi + 0x704], eax
43ad29: xor        ebx, ebx
43ad2b: push       0x4c5e94
43ad30: push       esi
43ad31: mov        byte ptr [edi + 0x710], 1
43ad38: call       0x447bb0
43ad3d: add        esp, 0xc
43ad40: cmp        dword ptr [ebp - 0x2c], ebx
43ad43: jne        0x43ad56
43ad45: lea        eax, [ebp - 0x2c]
43ad48: push       eax
43ad49: push       dword ptr [esi + 8]
43ad4c: call       0x4552d0
43ad51: add        esp, 8
43ad54: mov        ebx, eax
43ad56: mov        edi, dword ptr [ebp - 0x1c]
43ad59: push       esi
43ad5a: push       edi
43ad5b: call       0x439590
43ad60: add        esp, 8
43ad63: cmp        dword ptr [ebp - 0x2c], 0
43ad67: je         0x43add9
43ad69: lea        eax, [ebp - 0x1d]
43ad6c: push       eax
43ad6d: push       dword ptr [esi + 8]
43ad70: call       0x454bf0
43ad75: mov        ebx, eax
43ad77: add        esp, 8
43ad7a: test       ebx, ebx
43ad7c: je         0x43ad8e
43ad7e: mov        dword ptr [esi + 8], 0
43ad85: mov        byte ptr [ebp - 0x15], 1
43ad89: jmp        0x43b636
43ad8e: or         eax, 0xffffffff
43ad91: cmp        byte ptr [ebp - 0x1d], 0
43ad95: mov        dword ptr [ebp - 0x24], eax
43ad98: je         0x43adaa
43ad9a: push       8
43ad9c: push       esi
43ad9d: call       0x439ab0
43ada2: add        esp, 8
43ada5: jmp        0x43b636
43adaa: push       dword ptr [esi + 8]
43adad: call       0x45e140
43adb2: add        esp, 4
43adb5: test       al, al
43adb7: je         0x43adc9
43adb9: push       5
43adbb: push       esi
43adbc: call       0x439ab0
43adc1: add        esp, 8
43adc4: jmp        0x43b636
43adc9: push       4
43adcb: push       esi
43adcc: call       0x439ab0
43add1: add        esp, 8
43add4: jmp        0x43b636
43add9: test       ebx, ebx
43addb: je         0x43b636
43ade1: mov        byte ptr [ebp - 0x15], 1
43ade5: jmp        0x43b636
43adea: lea        eax, [ebp - 0x1d]
43aded: push       eax
43adee: push       dword ptr [esi + 8]
43adf1: call       0x457500
43adf6: mov        ebx, eax
43adf8: add        esp, 8
43adfb: mov        eax, dword ptr [esi + 8]
43adfe: cmp        byte ptr [eax + 0x514], 0
43ae05: je         0x43ae27
43ae07: xor        ebx, ebx
43ae09: or         eax, 0xffffffff
43ae0c: push       ebx
43ae0d: push       ebx
43ae0e: push       esi
43ae0f: mov        dword ptr [ebp - 0x24], eax
43ae12: call       0x439c80
43ae17: push       2
43ae19: push       esi
43ae1a: call       0x439ab0
43ae1f: add        esp, 0x14
43ae22: jmp        0x43b633
43ae27: test       ebx, ebx
43ae29: jne        0x43aede
43ae2f: cmp        dword ptr [eax + 0x358], 2
43ae36: jne        0x43ae44
43ae38: cmp        byte ptr [eax + 0x4fc], bl
43ae3e: je         0x43b633
43ae44: push       eax
43ae45: call       0x45e110
43ae4a: add        esp, 4
43ae4d: test       al, al
43ae4f: je         0x43b633
43ae55: or         eax, 0xffffffff
43ae58: mov        dword ptr [ebp - 0x24], eax
43ae5b: push       6
43ae5d: jmp        0x43b62a
43ae62: lea        eax, [ebp - 0x36]
43ae65: push       eax
43ae66: push       0
43ae68: push       dword ptr [esi + 8]
43ae6b: call       0x4485a0
43ae70: add        esp, 0xc
43ae73: mov        ebx, eax
43ae75: cmp        byte ptr [ebp - 0x36], 0
43ae79: je         0x43aec4
43ae7b: test       ebx, ebx
43ae7d: jne        0x43aecc
43ae7f: mov        eax, dword ptr [esi + 8]
43ae82: cmp        dword ptr [eax + 0x358], 2
43ae89: jne        0x43ae93
43ae8b: cmp        byte ptr [eax + 0x4fc], bl
43ae91: je         0x43aea0
43ae93: push       eax
43ae94: call       0x45e140
43ae99: add        esp, 4
43ae9c: test       al, al
43ae9e: je         0x43aea7
43aea0: push       5
43aea2: jmp        0x43b62a
43aea7: or         eax, 0xffffffff
43aeaa: xor        ecx, ecx
43aeac: mov        dword ptr [ebp - 0x24], eax
43aeaf: mov        eax, dword ptr [esi + 8]
43aeb2: cmp        byte ptr [eax + 0x50f], cl
43aeb8: sete       cl
43aebb: add        ecx, 5
43aebe: push       ecx
43aebf: jmp        0x43b62a
43aec4: test       ebx, ebx
43aec6: je         0x43b633
43aecc: push       esi
43aecd: call       0x43d9d0
43aed2: push       1
43aed4: push       ebx
43aed5: push       esi
43aed6: call       0x439c80
43aedb: add        esp, 0x10
43aede: mov        byte ptr [ebp - 0x15], 1
43aee2: jmp        0x43b633
43aee7: lea        eax, [ebp - 0x1d]
43aeea: push       eax
43aeeb: push       dword ptr [esi + 8]
43aeee: call       0x43a8c0
43aef3: mov        ebx, eax
43aef5: add        esp, 8
43aef8: test       ebx, ebx
43aefa: jne        0x43aecc
43aefc: cmp        byte ptr [ebp - 0x1d], al
43aeff: jne        0x43af26
43af01: push       7
43af03: jmp        0x43b62a
43af08: lea        eax, [ebp - 0x1d]
43af0b: push       eax
43af0c: push       dword ptr [esi + 8]
43af0f: call       0x43a820
43af14: mov        ebx, eax
43af16: add        esp, 8
43af19: test       ebx, ebx
43af1b: jne        0x43aecc
43af1d: cmp        byte ptr [ebp - 0x1d], al
43af20: je         0x43b633
43af26: push       8
43af28: push       esi
43af29: call       0x439ab0
43af2e: add        esp, 8
43af31: or         eax, 0xffffffff
43af34: mov        dword ptr [ebp - 0x24], eax
43af37: jmp        0x43b633
43af3c: cmp        byte ptr [esi + 0xb08], 0
43af43: je         0x43af67
43af45: push       0
43af47: push       dword ptr [esi + 8]
43af4a: call       0x4493b0
43af4f: push       0xe
43af51: push       esi
43af52: call       0x439ab0
43af57: add        esp, 0x10
43af5a: xor        ebx, ebx
43af5c: or         eax, 0xffffffff
43af5f: mov        dword ptr [ebp - 0x24], eax
43af62: jmp        0x43b633
43af67: lea        eax, [ebp - 0x25]
43af6a: push       eax
43af6b: push       esi
43af6c: call       0x43a780
43af71: mov        ebx, eax
43af73: add        esp, 8
43af76: test       ebx, ebx
43af78: jne        0x43afba
43af7a: cmp        byte ptr [ebp - 0x25], al
43af7d: jne        0x43af8d
43af7f: mov        dword ptr [ebp - 0x24], eax
43af82: mov        eax, 9
43af87: push       eax
43af88: jmp        0x43b62a
43af8d: mov        eax, dword ptr [esi + 8]
43af90: cmp        byte ptr [eax + 0x50c], 0
43af97: je         0x43afa9
43af99: xor        eax, eax
43af9b: mov        dword ptr [ebp - 0x24], eax
43af9e: mov        eax, 0xa
43afa3: push       eax
43afa4: jmp        0x43b62a
43afa9: or         eax, 0xffffffff
43afac: mov        dword ptr [ebp - 0x24], eax
43afaf: mov        eax, 0xb
... (693 more instructions in this function)
```

## Function #19 @ `0x493ab0` — 1166 insns, 2825 B

```asm
493ab0: mov        edi, edi
493ab2: push       ebp
493ab3: mov        ebp, esp
493ab5: sub        esp, 0xc
493ab8: push       4
493aba: pop        eax
493abb: mov        dword ptr [ebp - 8], eax
493abe: lea        ecx, [ebp - 1]
493ac1: mov        dword ptr [ebp - 0xc], eax
493ac4: lea        eax, [ebp - 8]
493ac7: push       eax
493ac8: lea        eax, [ebp - 1]
493acb: push       eax
493acc: lea        eax, [ebp - 0xc]
493acf: push       eax
493ad0: call       0x494188
493ad5: leave      
493ad6: ret        
493ad7: mov        edi, edi
493ad9: push       ebp
493ada: mov        ebp, esp
493adc: push       esi
493add: mov        esi, dword ptr [ebp + 0xc]
493ae0: test       esi, esi
493ae2: je         0x493b03
493ae4: mov        eax, dword ptr [ebp + 8]
493ae7: test       eax, eax
493ae9: je         0x493b03
493aeb: cmp        eax, esi
493aed: je         0x493b03
493aef: push       edi
493af0: push       0x2e
493af2: pop        ecx
493af3: mov        edi, eax
493af5: rep movsd  dword ptr es:[edi], dword ptr [esi]
493af7: and        dword ptr [eax + 0xc], 0
493afb: push       eax
493afc: call       0x4a41a7
493b01: pop        ecx
493b02: pop        edi
493b03: pop        esi
493b04: pop        ebp
493b05: ret        
493b06: mov        edi, edi
493b08: push       ebp
493b09: mov        ebp, esp
493b0b: sub        esp, 0x20
493b0e: push       esi
493b0f: push       edi
493b10: push       0xb8
493b15: push       1
493b17: mov        edi, ecx
493b19: call       0x4a08f0
493b1e: mov        edx, dword ptr [edi]
493b20: mov        esi, eax
493b22: push       0
493b24: mov        dword ptr [edx], esi
493b26: call       0x49ec90
493b2b: add        esp, 0xc
493b2e: test       esi, esi
493b30: je         0x493b6c
493b32: mov        eax, dword ptr [edi]
493b34: lea        ecx, [ebp - 1]
493b37: mov        dword ptr [ebp - 0x20], eax
493b3a: mov        eax, dword ptr [edi + 4]
493b3d: mov        dword ptr [ebp - 0x1c], eax
493b40: mov        eax, dword ptr [edi + 8]
493b43: mov        dword ptr [ebp - 0x18], eax
493b46: mov        eax, dword ptr [edi + 0xc]
493b49: mov        dword ptr [ebp - 0x14], eax
493b4c: mov        eax, dword ptr [edi + 0x10]
493b4f: push       4
493b51: mov        dword ptr [ebp - 0x10], eax
493b54: pop        eax
493b55: mov        dword ptr [ebp - 8], eax
493b58: mov        dword ptr [ebp - 0xc], eax
493b5b: lea        eax, [ebp - 8]
493b5e: push       eax
493b5f: lea        eax, [ebp - 0x20]
493b62: push       eax
493b63: lea        eax, [ebp - 0xc]
493b66: push       eax
493b67: call       0x4941f6
493b6c: pop        edi
493b6d: pop        esi
493b6e: leave      
493b6f: ret        
493b70: mov        edi, edi
493b72: push       esi
493b73: mov        esi, ecx
493b75: mov        eax, dword ptr [esi + 4]
493b78: mov        eax, dword ptr [eax]
493b7a: push       dword ptr [eax + 0x4c]
493b7d: mov        eax, dword ptr [esi]
493b7f: push       dword ptr [eax]
493b81: call       0x493ad7
493b86: mov        eax, dword ptr [esi + 0x10]
493b89: push       dword ptr [eax]
493b8b: mov        eax, dword ptr [esi + 0xc]
493b8e: push       dword ptr [eax]
493b90: mov        eax, dword ptr [esi]
493b92: push       dword ptr [eax]
493b94: call       0x4937bf
493b99: mov        ecx, dword ptr [esi + 8]
493b9c: add        esp, 0x14
493b9f: mov        dword ptr [ecx], eax
493ba1: test       eax, eax
493ba3: je         0x493c58
493ba9: mov        eax, dword ptr [esi + 0x10]
493bac: mov        eax, dword ptr [eax]
493bae: test       eax, eax
493bb0: je         0x493bf1
493bb2: mov        edx, 0x4d2748
493bb7: push       edi
493bb8: mov        di, word ptr [eax]
493bbb: xor        ecx, ecx
493bbd: inc        ecx
493bbe: cmp        di, word ptr [edx]
493bc1: jne        0x493be1
493bc3: test       di, di
493bc6: je         0x493bdd
493bc8: mov        di, word ptr [eax + 2]
493bcc: cmp        di, word ptr [edx + 2]
493bd0: jne        0x493be1
493bd2: add        eax, 4
493bd5: add        edx, 4
493bd8: test       di, di
493bdb: jne        0x493bb8
493bdd: xor        eax, eax
493bdf: jmp        0x493be5
493be1: sbb        eax, eax
493be3: or         eax, ecx
493be5: pop        edi
493be6: test       eax, eax
493be8: je         0x493bf1
493bea: mov        eax, 0x4d5118
493bef: xchg       dword ptr [eax], ecx
493bf1: mov        eax, dword ptr [esi]
493bf3: push       dword ptr [eax]
493bf5: mov        eax, dword ptr [esi + 4]
493bf8: mov        eax, dword ptr [eax]
493bfa: add        eax, 0x4c
493bfd: push       eax
493bfe: call       0x4a44f1
493c03: mov        eax, dword ptr [esi]
493c05: push       dword ptr [eax]
493c07: call       0x4a4224
493c0c: mov        eax, dword ptr [esi + 4]
493c0f: add        esp, 0xc
493c12: mov        eax, dword ptr [eax]
493c14: test       byte ptr [eax + 0x350], 2
493c1b: jne        0x493c6c
493c1d: test       byte ptr [0x4d2e50], 1
493c24: jne        0x493c6c
493c26: push       dword ptr [eax + 0x4c]
493c29: push       0x4d5520
493c2e: call       0x4a44f1
493c33: mov        eax, dword ptr [0x4d5520]
493c38: pop        ecx
493c39: pop        ecx
493c3a: pop        esi
493c3b: mov        ecx, dword ptr [eax + 0x88]
493c41: mov        dword ptr [0x4d2658], ecx
493c47: mov        ecx, dword ptr [eax]
493c49: mov        dword ptr [0x4d24e8], ecx
493c4f: mov        eax, dword ptr [eax + 4]
493c52: mov        dword ptr [0x4d274c], eax
493c57: ret        
493c58: mov        eax, dword ptr [esi]
493c5a: push       dword ptr [eax]
493c5c: call       0x4a4224
493c61: mov        eax, dword ptr [esi]
493c63: push       dword ptr [eax]
493c65: call       0x4a42a5
493c6a: pop        ecx
493c6b: pop        ecx
493c6c: pop        esi
493c6d: ret        
493c6e: mov        edi, edi
493c70: push       ebp
493c71: mov        ebp, esp
493c73: push       ebx
493c74: push       esi
493c75: push       edi
493c76: xor        edi, edi
493c78: cmp        dword ptr [ebp + 0xc], edi
493c7b: jbe        0x493ca2
493c7d: mov        ebx, dword ptr [ebp + 8]
493c80: movzx      esi, word ptr [ebx + edi*2]
493c84: call       0x488e1f
493c89: push       0x103
493c8e: push       esi
493c8f: push       eax
493c90: call       0x488ee9
493c95: add        esp, 0xc
493c98: test       eax, eax
493c9a: je         0x493ca9
493c9c: inc        edi
493c9d: cmp        edi, dword ptr [ebp + 0xc]
493ca0: jb         0x493c80
493ca2: mov        al, 1
493ca4: pop        edi
493ca5: pop        esi
493ca6: pop        ebx
493ca7: pop        ebp
493ca8: ret        
493ca9: xor        al, al
493cab: jmp        0x493ca4
493cad: mov        edi, edi
493caf: push       ebp
493cb0: mov        ebp, esp
493cb2: push       ebx
493cb3: push       esi
493cb4: mov        esi, dword ptr [ebp + 0xc]
493cb7: xor        ebx, ebx
493cb9: cmp        dword ptr [esi + 8], ebx
493cbc: jne        0x493d0e
493cbe: mov        ecx, dword ptr [esi + 4]
493cc1: lea        eax, [ecx - 2]
493cc4: cmp        eax, 1
493cc7: ja         0x493d0e
493cc9: push       ecx
493cca: push       dword ptr [esi]
493ccc: call       0x493c6e
493cd1: pop        ecx
493cd2: pop        ecx
493cd3: test       al, al
493cd5: je         0x493d0e
493cd7: push       edi
493cd8: push       dword ptr [esi + 4]
493cdb: mov        edi, dword ptr [ebp + 8]
493cde: push       dword ptr [esi]
493ce0: push       0x40
493ce2: push       edi
493ce3: call       0x49d8f0
493ce8: add        esp, 0x10
493ceb: test       eax, eax
493ced: jne        0x493d14
493cef: push       dword ptr [esi + 4]
493cf2: lea        ecx, [edi + 0x120]
493cf8: push       dword ptr [esi]
493cfa: push       0x55
493cfc: push       ecx
493cfd: call       0x49d8f0
493d02: add        esp, 0x10
493d05: pop        edi
493d06: test       eax, eax
493d08: jne        0x493d14
493d0a: mov        al, 1
493d0c: jmp        0x493d10
493d0e: xor        al, al
493d10: pop        esi
493d11: pop        ebx
493d12: pop        ebp
493d13: ret        
493d14: push       ebx
493d15: push       ebx
493d16: push       ebx
493d17: push       ebx
493d18: push       ebx
493d19: call       0x495efa
493d1e: int3       
493d1f: mov        edi, edi
493d21: push       ebp
493d22: mov        ebp, esp
493d24: push       ebx
493d25: push       esi
493d26: mov        esi, dword ptr [ebp + 0xc]
493d29: xor        ebx, ebx
493d2b: cmp        dword ptr [esi + 8], ebx
493d2e: jne        0x493d7e
493d30: cmp        dword ptr [esi + 4], 4
493d34: jne        0x493d7e
493d36: push       4
493d38: push       dword ptr [esi]
493d3a: call       0x493c6e
493d3f: pop        ecx
493d40: pop        ecx
493d41: test       al, al
493d43: je         0x493d7e
493d45: push       edi
493d46: mov        edi, dword ptr [ebp + 8]
493d49: push       1
493d4b: push       0x4c9570
493d50: add        edi, 0x120
493d56: push       0x55
493d58: push       edi
493d59: call       0x4a4030
493d5e: add        esp, 0x10
493d61: test       eax, eax
493d63: jne        0x493d84
493d65: push       dword ptr [esi + 4]
493d68: push       dword ptr [esi]
493d6a: push       0x55
493d6c: push       edi
493d6d: call       0x4a4030
493d72: add        esp, 0x10
493d75: pop        edi
493d76: test       eax, eax
493d78: jne        0x493d84
493d7a: mov        al, 1
493d7c: jmp        0x493d80
493d7e: xor        al, al
493d80: pop        esi
493d81: pop        ebx
493d82: pop        ebp
493d83: ret        
493d84: push       ebx
493d85: push       ebx
493d86: push       ebx
493d87: push       ebx
493d88: push       ebx
493d89: call       0x495efa
493d8e: int3       
493d8f: mov        edi, edi
493d91: push       ebp
493d92: mov        ebp, esp
493d94: push       ecx
493d95: push       ebx
493d96: push       esi
493d97: push       edi
493d98: mov        edi, dword ptr [ebp + 0xc]
493d9b: xor        ebx, ebx
493d9d: cmp        dword ptr [edi + 8], ebx
493da0: jne        0x493e3b
493da6: cmp        dword ptr [edi + 4], 2
493daa: jne        0x493dbb
493dac: push       2
493dae: push       dword ptr [edi]
493db0: call       0x493c6e
493db5: pop        ecx
493db6: pop        ecx
493db7: test       al, al
493db9: jne        0x493dea
493dbb: cmp        dword ptr [edi + 4], 3
493dbf: jne        0x493e3b
493dc1: mov        eax, dword ptr [edi]
493dc3: mov        dword ptr [ebp - 4], eax
493dc6: movzx      esi, word ptr [eax + ebx*2]
493dca: call       0x488e1f
493dcf: push       4
493dd1: push       esi
493dd2: push       eax
493dd3: call       0x488ee9
493dd8: add        esp, 0xc
493ddb: test       eax, eax
493ddd: je         0x493e3b
493ddf: mov        eax, dword ptr [ebp - 4]
493de2: inc        ebx
493de3: cmp        ebx, 3
493de6: jb         0x493dc6
493de8: xor        ebx, ebx
493dea: push       dword ptr [edi + 4]
493ded: mov        esi, dword ptr [ebp + 8]
493df0: push       dword ptr [edi]
493df2: push       0x40
493df4: lea        eax, [esi + 0x80]
493dfa: push       eax
493dfb: call       0x49d8f0
493e00: add        esp, 0x10
493e03: test       eax, eax
493e05: jne        0x493e42
493e07: push       1
493e09: push       0x4c9570
493e0e: add        esi, 0x120
493e14: push       0x55
493e16: push       esi
493e17: call       0x4a4030
493e1c: add        esp, 0x10
493e1f: test       eax, eax
493e21: jne        0x493e42
493e23: push       dword ptr [edi + 4]
493e26: push       dword ptr [edi]
493e28: push       0x55
493e2a: push       esi
493e2b: call       0x4a4030
493e30: add        esp, 0x10
493e33: test       eax, eax
493e35: jne        0x493e42
493e37: mov        al, 1
493e39: jmp        0x493e3d
493e3b: xor        al, al
493e3d: pop        edi
493e3e: pop        esi
493e3f: pop        ebx
493e40: leave      
493e41: ret        
493e42: push       ebx
493e43: push       ebx
493e44: push       ebx
493e45: push       ebx
493e46: push       ebx
493e47: call       0x495efa
493e4c: int3       
493e4d: mov        edi, edi
493e4f: push       ebp
493e50: mov        ebp, esp
493e52: mov        eax, dword ptr [ebp + 0xc]
493e55: cmp        dword ptr [eax + 8], 2
493e59: je         0x493e5f
493e5b: xor        al, al
493e5d: pop        ebp
493e5e: ret        
493e5f: push       dword ptr [eax + 4]
493e62: push       dword ptr [eax]
493e64: mov        eax, dword ptr [ebp + 8]
493e67: add        eax, 0x100
493e6c: push       0x10
493e6e: push       eax
493e6f: call       0x49d8f0
493e74: add        esp, 0x10
493e77: test       eax, eax
493e79: jne        0x493e7f
493e7b: mov        al, 1
493e7d: pop        ebp
493e7e: ret        
493e7f: xor        eax, eax
493e81: push       eax
493e82: push       eax
493e83: push       eax
493e84: push       eax
493e85: push       eax
493e86: call       0x495efa
493e8b: int3       
493e8c: mov        edi, edi
493e8e: push       ebp
493e8f: mov        ebp, esp
493e91: sub        esp, 0x44
493e94: mov        eax, dword ptr [0x4d2340]
493e99: xor        eax, ebp
493e9b: mov        dword ptr [ebp - 4], eax
493e9e: mov        eax, dword ptr [ebp + 0xc]
493ea1: push       ebx
493ea2: push       esi
493ea3: mov        esi, dword ptr [ebp + 8]
493ea6: xor        ebx, ebx
493ea8: push       edi
493ea9: push       0x1ca
493eae: push       ebx
493eaf: push       esi
493eb0: mov        dword ptr [ebp - 0x44], esi
493eb3: mov        dword ptr [ebp - 0x3c], eax
493eb6: call       0x485ca0
493ebb: mov        edx, dword ptr [ebp - 0x3c]
493ebe: lea        ecx, [ebp - 0x30]
493ec1: add        esp, 0xc
493ec4: mov        dword ptr [ebp - 0x38], ecx
493ec7: mov        edi, ebx
493ec9: mov        eax, ebx
493ecb: mov        dword ptr [ebp - 0x40], eax
493ece: cmp        edi, 4
493ed1: jae        0x494055
493ed7: cmp        eax, 2
493eda: je         0x493ef0
493edc: push       0x4c954c
493ee1: push       edx
493ee2: call       0x4a4160
493ee7: mov        edx, dword ptr [ebp - 0x3c]
493eea: pop        ecx
493eeb: pop        ecx
493eec: mov        ecx, eax
493eee: jmp        0x493f04
493ef0: mov        ecx, edx
493ef2: lea        esi, [ecx + 2]
493ef5: mov        ax, word ptr [ecx]
493ef8: add        ecx, 2
493efb: cmp        ax, bx
493efe: jne        0x493ef5
493f00: sub        ecx, esi
493f02: sar        ecx, 1
493f04: mov        eax, dword ptr [ebp - 0x38]
493f07: inc        edi
493f08: mov        esi, dword ptr [ebp - 0x38]
493f0b: add        dword ptr [ebp - 0x38], 0xc
493f0f: mov        dword ptr [eax - 4], edx
493f12: lea        edx, [edx + ecx*2]
493f15: mov        dword ptr [eax], ecx
493f17: mov        eax, dword ptr [ebp - 0x40]
493f1a: mov        dword ptr [esi + 4], eax
493f1d: movzx      eax, word ptr [edx]
493f20: add        edx, 2
493f23: mov        esi, dword ptr [ebp - 0x44]
493f26: mov        dword ptr [ebp - 0x3c], edx
493f29: sub        eax, ebx
493f2b: je         0x493f3c
493f2d: sub        eax, 0x2d
493f30: je         0x493ec9
493f32: sub        eax, 1
493f35: je         0x493fa0
493f37: sub        eax, 0x31
493f3a: je         0x493ec9
493f3c: sub        edi, 1
493f3f: je         0x494047
493f45: sub        edi, 1
493f48: je         0x494001
493f4e: sub        edi, 1
493f51: je         0x493fa8
493f53: sub        edi, 1
493f56: jne        0x494055
493f5c: lea        eax, [ebp - 0x34]
... (666 more instructions in this function)
```

## Function #20 @ `0x4961b0` — 1115 insns, 3224 B

```asm
4961b0: mov        edi, edi
4961b2: push       esi
4961b3: mov        esi, dword ptr [0x4d54c0]
4961b9: test       esi, esi
4961bb: je         0x4961dd
4961bd: imul       eax, esi, 0x18
4961c0: push       edi
4961c1: lea        edi, [eax + 0x4d5340]
4961c7: push       edi
4961c8: call       dword ptr [0x4cbf54]  ; KERNEL32.dll!DeleteCriticalSection
4961ce: dec        dword ptr [0x4d54c0]
4961d4: sub        edi, 0x18
4961d7: sub        esi, 1
4961da: jne        0x4961c7
4961dc: pop        edi
4961dd: mov        al, 1
4961df: pop        esi
4961e0: ret        
4961e1: mov        edi, edi
4961e3: push       ebp
4961e4: mov        ebp, esp
4961e6: imul       eax, dword ptr [ebp + 8], 0x18
4961ea: add        eax, 0x4d5358
4961ef: push       eax
4961f0: call       dword ptr [0x4cbf64]  ; KERNEL32.dll!EnterCriticalSection
4961f6: pop        ebp
4961f7: ret        
4961f8: mov        edi, edi
4961fa: push       ebp
4961fb: mov        ebp, esp
4961fd: imul       eax, dword ptr [ebp + 8], 0x18
496201: add        eax, 0x4d5358
496206: push       eax
496207: call       dword ptr [0x4cc0ac]  ; KERNEL32.dll!LeaveCriticalSection
49620d: pop        ebp
49620e: ret        
49620f: call       0x49fa8b
496214: push       4
496216: call       0x4961e1
49621b: pop        ecx
49621c: ret        
49621d: push       4
49621f: call       0x4961f8
496224: pop        ecx
496225: ret        
496226: push       0x14
496228: push       0x4d0a18
49622d: call       0x46a620
496232: mov        esi, dword ptr [ebp + 8]
496235: cmp        esi, -2
496238: jne        0x496255
49623a: call       0x4949b1
49623f: and        dword ptr [eax], 0
496242: call       0x49499c
496247: mov        dword ptr [eax], 9
49624d: or         eax, 0xffffffff
496250: jmp        0x496321
496255: test       esi, esi
496257: js         0x496266
496259: cmp        esi, dword ptr [0x4d5860]
49625f: jae        0x496266
496261: xor        eax, eax
496263: inc        eax
496264: jmp        0x496268
496266: xor        eax, eax
496268: test       eax, eax
49626a: jne        0x496286
49626c: call       0x4949b1
496271: and        dword ptr [eax], 0
496274: call       0x49499c
496279: mov        dword ptr [eax], 9
49627f: call       0x495eea
496284: jmp        0x49624d
496286: mov        ecx, esi
496288: sar        ecx, 6
49628b: mov        dword ptr [ebp - 0x20], ecx
49628e: mov        eax, esi
496290: and        eax, 0x3f
496293: imul       edx, eax, 0x38
496296: mov        dword ptr [ebp - 0x24], edx
496299: mov        eax, dword ptr [ecx*4 + 0x4d5660]
4962a0: test       byte ptr [eax + edx + 0x28], 1
4962a5: je         0x49626c
4962a7: cmp        dword ptr [ebp + 0x10], 0x7fffffff
4962ae: jbe        0x4962c5
4962b0: call       0x4949b1
4962b5: and        dword ptr [eax], 0
4962b8: call       0x49499c
4962bd: mov        dword ptr [eax], 0x16
4962c3: jmp        0x49627f
4962c5: push       esi
4962c6: call       0x4a7f51
4962cb: pop        ecx
4962cc: or         ebx, 0xffffffff
4962cf: mov        dword ptr [ebp - 0x1c], ebx
4962d2: and        dword ptr [ebp - 4], 0
4962d6: mov        eax, dword ptr [ebp - 0x20]
4962d9: mov        eax, dword ptr [eax*4 + 0x4d5660]
4962e0: mov        ecx, dword ptr [ebp - 0x24]
4962e3: test       byte ptr [eax + ecx + 0x28], 1
4962e8: jne        0x4962ff
4962ea: call       0x49499c
4962ef: mov        dword ptr [eax], 9
4962f5: call       0x4949b1
4962fa: and        dword ptr [eax], 0
4962fd: jmp        0x496313
4962ff: push       dword ptr [ebp + 0x10]
496302: push       dword ptr [ebp + 0xc]
496305: push       esi
496306: call       0x49633f
49630b: add        esp, 0xc
49630e: mov        ebx, eax
496310: mov        dword ptr [ebp - 0x1c], ebx
496313: mov        dword ptr [ebp - 4], 0xfffffffe
49631a: call       0x496337
49631f: mov        eax, ebx
496321: mov        ecx, dword ptr [ebp - 0x10]
496324: mov        dword ptr fs:[0], ecx
49632b: pop        ecx
49632c: pop        edi
49632d: pop        esi
49632e: pop        ebx
49632f: leave      
496330: ret        
496331: mov        esi, dword ptr [ebp + 8]
496334: mov        ebx, dword ptr [ebp - 0x1c]
496337: push       esi
496338: call       0x4a7f74
49633d: pop        ecx
49633e: ret        
49633f: mov        edi, edi
496341: push       ebp
496342: mov        ebp, esp
496344: mov        ecx, dword ptr [ebp + 8]
496347: sub        esp, 0x24
49634a: push       ebx
49634b: push       edi
49634c: cmp        ecx, -2
49634f: jne        0x496369
496351: call       0x4949b1
496356: and        dword ptr [eax], 0
496359: call       0x49499c
49635e: mov        dword ptr [eax], 9
496364: jmp        0x4966c4
496369: test       ecx, ecx
49636b: js         0x4966ac
496371: cmp        ecx, dword ptr [0x4d5860]
496377: jae        0x4966ac
49637d: mov        eax, ecx
49637f: mov        edx, ecx
496381: shr        edx, 6
496384: and        eax, 0x3f
496387: imul       edi, eax, 0x38
49638a: xor        ebx, ebx
49638c: mov        dword ptr [ebp - 8], edx
49638f: inc        ebx
496390: mov        dword ptr [ebp - 0x1c], ebx
496393: mov        eax, dword ptr [edx*4 + 0x4d5660]
49639a: mov        dword ptr [ebp - 0x10], edi
49639d: mov        dl, byte ptr [edi + eax + 0x28]
4963a1: mov        byte ptr [ebp - 1], dl
4963a4: test       bl, dl
4963a6: je         0x4966ac
4963ac: mov        edx, dword ptr [ebp + 0x10]
4963af: cmp        edx, 0x7fffffff
4963b5: jbe        0x4963cf
4963b7: call       0x4949b1
4963bc: and        dword ptr [eax], 0
4963bf: call       0x49499c
4963c4: mov        dword ptr [eax], 0x16
4963ca: jmp        0x4966bf
4963cf: test       edx, edx
4963d1: je         0x4966a8
4963d7: test       byte ptr [ebp - 1], 2
4963db: jne        0x4966a8
4963e1: cmp        dword ptr [ebp + 0xc], 0
4963e5: je         0x4963b7
4963e7: push       esi
4963e8: mov        esi, dword ptr [edi + eax + 0x18]
4963ec: mov        al, byte ptr [edi + eax + 0x29]
4963f0: mov        byte ptr [ebp - 1], al
4963f3: mov        dword ptr [ebp - 0x14], esi
4963f6: xor        esi, esi
4963f8: movsx      eax, al
4963fb: sub        eax, 1
4963fe: je         0x496433
496400: sub        eax, 1
496403: jne        0x496429
496405: mov        eax, edx
496407: not        eax
496409: test       bl, al
49640b: jne        0x496429
49640d: call       0x4949b1
496412: and        dword ptr [eax], esi
496414: call       0x49499c
496419: mov        dword ptr [eax], 0x16
49641f: call       0x495eea
496424: jmp        0x4965df
496429: mov        ebx, edx
49642b: mov        edx, dword ptr [ebp + 0xc]
49642e: mov        dword ptr [ebp - 0xc], edx
496431: jmp        0x4964a7
496433: mov        eax, edx
496435: not        eax
496437: test       bl, al
496439: je         0x49640d
49643b: mov        ebx, edx
49643d: push       4
49643f: pop        eax
496440: shr        ebx, 1
496442: cmp        ebx, eax
496444: cmovb      ebx, eax
496447: push       ebx
496448: call       0x49ece0
49644d: push       0
49644f: mov        esi, eax
496451: call       0x49ec90
496456: push       0
496458: call       0x49ec90
49645d: add        esp, 0xc
496460: mov        dword ptr [ebp - 0xc], esi
496463: test       esi, esi
496465: jne        0x496482
496467: call       0x49499c
49646c: mov        dword ptr [eax], 0xc
496472: call       0x4949b1
496477: mov        dword ptr [eax], 8
49647d: jmp        0x4965df
496482: push       1
496484: push       0
496486: push       0
496488: push       dword ptr [ebp + 8]
49648b: call       0x4a6c36
496490: mov        ecx, dword ptr [ebp - 8]
496493: add        esp, 0x10
496496: mov        ecx, dword ptr [ecx*4 + 0x4d5660]
49649d: mov        dword ptr [edi + ecx + 0x20], eax
4964a1: mov        dword ptr [edi + ecx + 0x24], edx
4964a5: mov        edx, esi
4964a7: mov        eax, dword ptr [ebp - 8]
4964aa: xor        edi, edi
4964ac: mov        dword ptr [ebp - 0x20], edx
4964af: mov        eax, dword ptr [eax*4 + 0x4d5660]
4964b6: mov        dword ptr [ebp - 0x18], eax
4964b9: mov        ecx, eax
4964bb: mov        eax, dword ptr [ebp - 0x10]
4964be: test       byte ptr [eax + ecx + 0x28], 0x48
4964c3: mov        ecx, dword ptr [ebp + 8]
4964c6: je         0x496582
4964cc: mov        edx, dword ptr [ebp - 0x18]
4964cf: mov        al, byte ptr [eax + edx + 0x2a]
4964d3: mov        edx, dword ptr [ebp - 0xc]
4964d6: cmp        al, 0xa
4964d8: je         0x496582
4964de: test       ebx, ebx
4964e0: je         0x496582
4964e6: mov        ecx, dword ptr [ebp - 0x10]
4964e9: inc        edi
4964ea: mov        byte ptr [edx], al
4964ec: inc        edx
4964ed: mov        eax, dword ptr [ebp - 8]
4964f0: dec        ebx
4964f1: cmp        byte ptr [ebp - 1], 0
4964f5: mov        dword ptr [ebp - 0xc], edx
4964f8: mov        eax, dword ptr [eax*4 + 0x4d5660]
4964ff: mov        byte ptr [ecx + eax + 0x2a], 0xa
496504: mov        ecx, dword ptr [ebp + 8]
496507: je         0x496582
496509: mov        eax, dword ptr [ebp - 8]
49650c: mov        ecx, dword ptr [ebp - 0x10]
49650f: mov        eax, dword ptr [eax*4 + 0x4d5660]
496516: mov        al, byte ptr [ecx + eax + 0x2b]
49651a: mov        ecx, dword ptr [ebp + 8]
49651d: cmp        al, 0xa
49651f: je         0x496582
496521: test       ebx, ebx
496523: je         0x496582
496525: mov        ecx, dword ptr [ebp - 0x10]
496528: mov        byte ptr [edx], al
49652a: inc        edx
49652b: mov        eax, dword ptr [ebp - 8]
49652e: dec        ebx
49652f: cmp        byte ptr [ebp - 1], 1
496533: push       2
496535: mov        dword ptr [ebp - 0xc], edx
496538: mov        eax, dword ptr [eax*4 + 0x4d5660]
49653f: pop        edi
496540: mov        byte ptr [ecx + eax + 0x2b], 0xa
496545: mov        ecx, dword ptr [ebp + 8]
496548: jne        0x496582
49654a: mov        eax, dword ptr [ebp - 8]
49654d: mov        ecx, dword ptr [ebp - 0x10]
496550: mov        eax, dword ptr [eax*4 + 0x4d5660]
496557: mov        al, byte ptr [ecx + eax + 0x2c]
49655b: mov        ecx, dword ptr [ebp + 8]
49655e: cmp        al, 0xa
496560: je         0x496582
496562: test       ebx, ebx
496564: je         0x496582
496566: mov        byte ptr [edx], al
496568: inc        edx
496569: mov        eax, dword ptr [ebp - 8]
49656c: dec        ebx
49656d: mov        dword ptr [ebp - 0xc], edx
496570: mov        edx, dword ptr [ebp - 0x10]
496573: push       3
496575: mov        eax, dword ptr [eax*4 + 0x4d5660]
49657c: pop        edi
49657d: mov        byte ptr [edx + eax + 0x2c], 0xa
496582: push       ecx
496583: call       0x4a7b0d
496588: pop        ecx
496589: test       eax, eax
49658b: je         0x4965fc
49658d: mov        eax, dword ptr [ebp - 8]
496590: mov        ecx, dword ptr [ebp - 0x10]
496593: mov        eax, dword ptr [eax*4 + 0x4d5660]
49659a: cmp        byte ptr [ecx + eax + 0x28], 0
49659f: jge        0x4965fc
4965a1: lea        eax, [ebp - 0x24]
4965a4: push       eax
4965a5: push       dword ptr [ebp - 0x14]
4965a8: call       dword ptr [0x4cbfc0]  ; KERNEL32.dll!GetConsoleMode
4965ae: test       eax, eax
4965b0: je         0x4965fc
4965b2: cmp        byte ptr [ebp - 1], 2
4965b6: jne        0x496600
4965b8: push       0
4965ba: lea        eax, [ebp - 0x18]
4965bd: shr        ebx, 1
4965bf: push       eax
4965c0: push       ebx
4965c1: mov        ebx, dword ptr [ebp - 0xc]
4965c4: push       ebx
4965c5: push       dword ptr [ebp - 0x14]
4965c8: call       dword ptr [0x4cc0f0]  ; KERNEL32.dll!ReadConsoleW
4965ce: test       eax, eax
4965d0: jne        0x4965f1
4965d2: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4965d8: push       eax
4965d9: call       0x4949c6
4965de: pop        ecx
4965df: or         edi, 0xffffffff
4965e2: push       esi
4965e3: call       0x49ec90
4965e8: pop        ecx
4965e9: mov        eax, edi
4965eb: pop        esi
4965ec: jmp        0x4966c7
4965f1: mov        eax, dword ptr [ebp - 0x18]
4965f4: mov        ecx, dword ptr [ebp + 0x10]
4965f7: lea        edi, [edi + eax*2]
4965fa: jmp        0x496623
4965fc: mov        byte ptr [ebp - 0x1c], 0
496600: push       0
496602: lea        eax, [ebp - 0x18]
496605: push       eax
496606: push       ebx
496607: mov        ebx, dword ptr [ebp - 0xc]
49660a: push       ebx
49660b: push       dword ptr [ebp - 0x14]
49660e: call       dword ptr [0x4cc0f4]  ; KERNEL32.dll!ReadFile
496614: test       eax, eax
496616: je         0x496674
496618: mov        ecx, dword ptr [ebp + 0x10]
49661b: cmp        dword ptr [ebp - 0x18], ecx
49661e: ja         0x496674
496620: add        edi, dword ptr [ebp - 0x18]
496623: mov        eax, dword ptr [ebp - 8]
496626: mov        edx, dword ptr [ebp - 0x10]
496629: mov        eax, dword ptr [eax*4 + 0x4d5660]
496630: cmp        byte ptr [edx + eax + 0x28], 0
496635: jge        0x4965e2
496637: cmp        byte ptr [ebp - 1], 2
49663b: je         0x496654
49663d: shr        ecx, 1
49663f: push       ecx
496640: push       dword ptr [ebp + 0xc]
496643: push       edi
496644: push       ebx
496645: push       dword ptr [ebp + 8]
496648: call       0x496748
49664d: add        esp, 0x14
496650: mov        edi, eax
496652: jmp        0x4965e2
496654: shr        edi, 1
496656: cmp        byte ptr [ebp - 0x1c], 0
49665a: push       edi
49665b: push       dword ptr [ebp - 0x20]
49665e: push       dword ptr [ebp + 8]
496661: je         0x49666d
496663: call       0x4966cb
496668: add        esp, 0xc
49666b: jmp        0x496650
49666d: call       0x4969f2
496672: jmp        0x496668
496674: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
49667a: push       5
49667c: pop        edi
49667d: cmp        eax, edi
49667f: jne        0x496698
496681: call       0x49499c
496686: mov        dword ptr [eax], 9
49668c: call       0x4949b1
496691: mov        dword ptr [eax], edi
496693: jmp        0x4965df
496698: cmp        eax, 0x6d
49669b: jne        0x4965d8
4966a1: xor        edi, edi
4966a3: jmp        0x4965e2
4966a8: xor        eax, eax
4966aa: jmp        0x4966c7
4966ac: call       0x4949b1
4966b1: and        dword ptr [eax], 0
4966b4: call       0x49499c
4966b9: mov        dword ptr [eax], 9
4966bf: call       0x495eea
4966c4: or         eax, 0xffffffff
4966c7: pop        edi
4966c8: pop        ebx
4966c9: leave      
4966ca: ret        
4966cb: mov        edi, edi
4966cd: push       ebp
4966ce: mov        ebp, esp
4966d0: push       ecx
4966d1: mov        eax, dword ptr [ebp + 0x10]
4966d4: push       esi
4966d5: push       edi
4966d6: mov        edi, dword ptr [ebp + 0xc]
4966d9: mov        ecx, edi
4966db: mov        esi, edi
4966dd: lea        edx, [edi + eax*2]
4966e0: cmp        edi, edx
4966e2: jae        0x49673d
4966e4: push       ebx
4966e5: movzx      eax, word ptr [ecx]
4966e8: cmp        eax, 0x1a
4966eb: je         0x496722
4966ed: cmp        eax, 0xd
4966f0: jne        0x496707
4966f2: lea        ebx, [ecx + 2]
4966f5: cmp        ebx, edx
4966f7: jae        0x496707
4966f9: push       0xa
4966fb: pop        edi
4966fc: cmp        word ptr [ebx], di
4966ff: jne        0x496707
496701: mov        eax, edi
496703: push       4
496705: jmp        0x496709
496707: push       2
496709: lea        edi, [esi + 2]
49670c: mov        word ptr [esi], ax
49670f: pop        ebx
496710: add        ecx, ebx
496712: mov        dword ptr [ebp - 4], edi
496715: mov        eax, edi
496717: mov        edi, dword ptr [ebp + 0xc]
49671a: mov        esi, eax
49671c: cmp        ecx, edx
49671e: jb         0x4966e5
496720: jmp        0x49673c
496722: mov        eax, dword ptr [ebp + 8]
496725: mov        ecx, eax
496727: and        eax, 0x3f
49672a: sar        ecx, 6
49672d: imul       edx, eax, 0x38
496730: mov        ecx, dword ptr [ecx*4 + 0x4d5660]
496737: or         byte ptr [ecx + edx + 0x28], 2
49673c: pop        ebx
49673d: sub        esi, edi
49673f: and        esi, 0xfffffffe
496742: pop        edi
496743: mov        eax, esi
496745: pop        esi
496746: leave      
496747: ret        
496748: mov        edi, edi
49674a: push       ebp
49674b: mov        ebp, esp
49674d: push       ecx
49674e: push       ecx
49674f: push       ebx
496750: push       dword ptr [ebp + 0x10]
496753: mov        ebx, dword ptr [ebp + 0xc]
496756: push       ebx
496757: push       dword ptr [ebp + 8]
49675a: call       0x49689f
49675f: mov        ecx, eax
496761: add        esp, 0xc
496764: test       ecx, ecx
496766: je         0x49689c
49676c: mov        eax, dword ptr [ebp + 8]
49676f: mov        edx, dword ptr [ebp + 8]
496772: and        eax, 0x3f
496775: sar        edx, 6
496778: push       edi
496779: imul       edi, eax, 0x38
49677c: mov        dword ptr [ebp - 4], edx
... (615 more instructions in this function)
```

## Function #21 @ `0x43b910` — 1109 insns, 3688 B

```asm
43b910: push       ebp
43b911: mov        ebp, esp
43b913: mov        eax, 0x2034
43b918: call       0x44c960
43b91d: mov        eax, dword ptr [0x4d2340]
43b922: xor        eax, ebp
43b924: mov        dword ptr [ebp - 4], eax
43b927: mov        eax, dword ptr [ebp + 8]
43b92a: mov        ecx, dword ptr [ebp + 0x20]
43b92d: push       ebx
43b92e: mov        ebx, dword ptr [ebp + 0x18]
43b931: push       esi
43b932: mov        dword ptr [ebp - 0x2028], eax
43b938: mov        eax, dword ptr [ebp + 0xc]
43b93b: push       edi
43b93c: mov        dword ptr [ebp - 0x2014], eax
43b942: mov        eax, dword ptr [ebp + 0x1c]
43b945: push       0
43b947: mov        dword ptr [ebp - 0x200c], ebx
43b94d: mov        dword ptr [ebp - 0x2020], eax
43b953: mov        dword ptr [ebp - 0x201c], ecx
43b959: mov        dword ptr [ebp - 0x202c], 0
43b963: call       0x4976dc
43b968: mov        esi, dword ptr [0x4d22a4]
43b96e: add        esp, 4
43b971: mov        ecx, esi
43b973: mov        dword ptr [ebp - 0x2034], eax
43b979: mov        dword ptr [ebp - 0x2018], edx
43b97f: mov        byte ptr [ebp - 0x2010], 0
43b986: push       0x40
43b988: push       1
43b98a: call       dword ptr [0x4cb9d8]
43b990: call       esi
43b992: mov        edi, eax
43b994: add        esp, 8
43b997: test       edi, edi
43b999: je         0x43c07b
43b99f: cmp        byte ptr [ebp + 0x10], 0
43b9a3: je         0x43c08e
43b9a9: mov        ecx, ebx
43b9ab: lea        edx, [ecx + 1]
43b9ae: nop        
43b9b0: mov        al, byte ptr [ecx]
43b9b2: inc        ecx
43b9b3: test       al, al
43b9b5: jne        0x43b9b0
43b9b7: sub        ecx, edx
43b9b9: cmp        ecx, 0x1388
43b9bf: jbe        0x43b9d7
43b9c1: mov        esi, dword ptr [0x4d2298]
43b9c7: mov        ecx, esi
43b9c9: push       edi
43b9ca: call       dword ptr [0x4cb9d8]
43b9d0: call       esi
43b9d2: jmp        0x43c078
43b9d7: push       0x3b
43b9d9: push       ebx
43b9da: call       0x485e00
43b9df: mov        cl, byte ptr [ebx]
43b9e1: add        esp, 8
43b9e4: mov        dword ptr [ebp - 0x2024], eax
43b9ea: test       cl, cl
43b9ec: je         0x43ba10
43b9ee: nop        
43b9f0: cmp        cl, 0x20
43b9f3: je         0x43b9fa
43b9f5: cmp        cl, 9
43b9f8: jne        0x43ba02
43b9fa: mov        cl, byte ptr [ebx + 1]
43b9fd: inc        ebx
43b9fe: test       cl, cl
43ba00: jne        0x43b9f0
43ba02: mov        dword ptr [ebp - 0x200c], ebx
43ba08: nop        dword ptr [eax + eax]
43ba10: lea        eax, [ebp - 0x2004]
43ba16: mov        byte ptr [ebp - 0x2004], 0
43ba1d: push       eax
43ba1e: lea        eax, [ebp - 0x1004]
43ba24: mov        byte ptr [ebp - 0x1004], 0
43ba2b: push       eax
43ba2c: push       0x4c295c
43ba31: push       ebx
43ba32: call       0x43b8e0
43ba37: add        esp, 0x10
43ba3a: cmp        eax, 1
43ba3d: jl         0x43be2e
43ba43: lea        ebx, [ebp - 0x2004]
43ba49: lea        ecx, [ebx + 1]
43ba4c: nop        dword ptr [eax]
43ba50: mov        al, byte ptr [ebx]
43ba52: inc        ebx
43ba53: test       al, al
43ba55: jne        0x43ba50
43ba57: lea        esi, [ebp - 0x1004]
43ba5d: sub        ebx, ecx
43ba5f: lea        ecx, [esi + 1]
43ba62: mov        al, byte ptr [esi]
43ba64: inc        esi
43ba65: test       al, al
43ba67: jne        0x43ba62
43ba69: sub        esi, ecx
43ba6b: mov        ecx, dword ptr [ebp - 0x200c]
43ba71: add        ecx, esi
43ba73: cmp        esi, 0xfff
43ba79: jae        0x43bef2
43ba7f: cmp        ebx, 0xfff
43ba85: jae        0x43bef2
43ba8b: lea        eax, [esi + ebx]
43ba8e: cmp        eax, 0x1000
43ba93: ja         0x43bef2
43ba99: mov        dl, byte ptr [ecx]
43ba9b: mov        byte ptr [ebp - 0x2005], dl
43baa1: test       esi, esi
43baa3: je         0x43bada
43baa5: mov        al, byte ptr [ecx - 1]
43baa8: dec        ecx
43baa9: cmp        al, 0x20
43baab: je         0x43bab9
43baad: cmp        al, 9
43baaf: jne        0x43bada
43bab1: cmp        al, 0x20
43bab3: je         0x43bab9
43bab5: cmp        al, 9
43bab7: jne        0x43bac6
43bab9: test       esi, esi
43babb: je         0x43bac6
43babd: mov        al, byte ptr [ecx - 1]
43bac0: dec        ecx
43bac1: dec        esi
43bac2: test       al, al
43bac4: jne        0x43bab1
43bac6: cmp        esi, 0x1000
43bacc: jae        0x43c754
43bad2: mov        byte ptr [ebp + esi - 0x1004], 0
43bada: test       ebx, ebx
43badc: je         0x43bb0b
43bade: lea        eax, [ebx - 1]
43bae1: mov        cl, byte ptr [ebp + eax - 0x2004]
43bae8: cmp        cl, 0x20
43baeb: je         0x43baf2
43baed: cmp        cl, 9
43baf0: jne        0x43bb0b
43baf2: cmp        eax, 0x1000
43baf7: jae        0x43c754
43bafd: mov        byte ptr [ebp + eax - 0x2004], 0
43bb05: dec        eax
43bb06: sub        ebx, 1
43bb09: jne        0x43bae1
43bb0b: mov        cl, byte ptr [ebp - 0x2004]
43bb11: lea        eax, [ebp - 0x2004]
43bb17: mov        dword ptr [ebp - 0x200c], eax
43bb1d: test       cl, cl
43bb1f: je         0x43bb39
43bb21: cmp        cl, 0x20
43bb24: je         0x43bb2b
43bb26: cmp        cl, 9
43bb29: jne        0x43bb33
43bb2b: mov        cl, byte ptr [eax + 1]
43bb2e: inc        eax
43bb2f: test       cl, cl
43bb31: jne        0x43bb21
43bb33: mov        dword ptr [ebp - 0x200c], eax
43bb39: cmp        esi, 3
43bb3c: jbe        0x43bb94
43bb3e: cmp        byte ptr [ebp - 0x1004], 0x5f
43bb45: jne        0x43bb94
43bb47: cmp        byte ptr [ebp - 0x1003], 0x5f
43bb4e: jne        0x43bb94
43bb50: push       9
43bb52: lea        eax, [ebp - 0x1004]
43bb58: push       eax
43bb59: push       0x4c46c4
43bb5e: call       0x49c0a0
43bb63: add        esp, 0xc
43bb66: test       eax, eax
43bb68: jne        0x43bb70
43bb6a: or         byte ptr [edi + 0x38], 1
43bb6e: jmp        0x43bb8e
43bb70: push       7
43bb72: lea        eax, [ebp - 0x1004]
43bb78: push       eax
43bb79: push       0x4c46bc
43bb7e: call       0x49c0a0
43bb83: add        esp, 0xc
43bb86: test       eax, eax
43bb88: jne        0x43bb8e
43bb8a: or         byte ptr [edi + 0x38], 2
43bb8e: mov        dl, byte ptr [ebp - 0x2005]
43bb94: cmp        dword ptr [edi + 4], 0
43bb98: jne        0x43bbee
43bb9a: cmp        dl, 0x3d
43bb9d: jne        0x43bee9
43bba3: mov        esi, dword ptr [0x4d22a0]
43bba9: lea        eax, [ebp - 0x1004]
43bbaf: push       eax
43bbb0: mov        ecx, esi
43bbb2: call       dword ptr [0x4cb9d8]
43bbb8: call       esi
43bbba: mov        ebx, dword ptr [ebp - 0x200c]
43bbc0: add        esp, 4
43bbc3: mov        dword ptr [edi + 4], eax
43bbc6: mov        esi, dword ptr [0x4d22a0]
43bbcc: mov        ecx, esi
43bbce: push       ebx
43bbcf: call       dword ptr [0x4cb9d8]
43bbd5: call       esi
43bbd7: add        esp, 4
43bbda: mov        dword ptr [edi + 8], eax
43bbdd: cmp        dword ptr [edi + 4], 0
43bbe1: je         0x43bee9
43bbe7: test       eax, eax
43bbe9: jmp        0x43be28
43bbee: test       ebx, ebx
43bbf0: jne        0x43bc58
43bbf2: lea        eax, [ebp - 0x1004]
43bbf8: push       eax
43bbf9: push       0x4c1850
43bbfe: call       0x44a850
43bc03: add        esp, 8
43bc06: test       eax, eax
43bc08: je         0x43bc2a
43bc0a: cmp        byte ptr [ebp + 0x24], bl
43bc0d: jne        0x43bc21
43bc0f: mov        eax, dword ptr [ebp - 0x2014]
43bc15: cmp        byte ptr [eax + 0x404], bl
43bc1b: jne        0x43bee9
43bc21: mov        byte ptr [edi + 0x30], 1
43bc25: jmp        0x43be2e
43bc2a: lea        eax, [ebp - 0x1004]
43bc30: push       eax
43bc31: push       0x4bf3bc
43bc36: call       0x44a850
43bc3b: add        esp, 8
43bc3e: test       eax, eax
43bc40: je         0x43bc4b
43bc42: mov        byte ptr [edi + 0x32], 1
43bc46: jmp        0x43be2e
43bc4b: cmp        byte ptr [ebp - 0x2005], 0x3d
43bc52: jne        0x43be2e
43bc58: lea        eax, [ebp - 0x1004]
43bc5e: push       eax
43bc5f: push       0x4c1478
43bc64: call       0x44a850
43bc69: add        esp, 8
43bc6c: test       eax, eax
43bc6e: je         0x43bcb4
43bc70: mov        ebx, dword ptr [ebp - 0x200c]
43bc76: lea        esi, [edi + 0xc]
43bc79: push       ebx
43bc7a: push       esi
43bc7b: call       0x43d220
43bc80: add        esp, 8
43bc83: cmp        dword ptr [esi], 0
43bc86: je         0x43bee9
43bc8c: push       dword ptr [edi + 0x10]
43bc8f: mov        esi, dword ptr [0x4d2298]
43bc95: mov        ecx, esi
43bc97: call       dword ptr [0x4cb9d8]
43bc9d: call       esi
43bc9f: push       dword ptr [edi + 0xc]
43bca2: call       0x43d170
43bca7: add        esp, 8
43bcaa: mov        dword ptr [edi + 0x10], eax
43bcad: test       eax, eax
43bcaf: jmp        0x43be28
43bcb4: lea        eax, [ebp - 0x1004]
43bcba: push       eax
43bcbb: push       0x4c0ef0
43bcc0: call       0x44a850
43bcc5: add        esp, 8
43bcc8: test       eax, eax
43bcca: je         0x43bdc0
43bcd0: mov        ebx, dword ptr [ebp - 0x200c]
43bcd6: cmp        byte ptr [ebx], 0x2e
43bcd9: jne        0x43bcdc
43bcdb: inc        ebx
43bcdc: push       ebx
43bcdd: call       0x43d2f0
43bce2: add        esp, 4
43bce5: test       al, al
43bce7: je         0x43bd0d
43bce9: push       0x4c3970
43bcee: mov        dword ptr [ebp - 0x2020], 0x4c3970
43bcf8: call       0x43cf20
43bcfd: add        esp, 4
43bd00: mov        byte ptr [ebp - 0x2005], al
43bd06: mov        ecx, 0x4c3970
43bd0b: jmp        0x43bd35
43bd0d: mov        esi, dword ptr [ebp - 0x2020]
43bd13: mov        eax, ebx
43bd15: test       esi, esi
43bd17: cmovne     eax, esi
43bd1a: push       eax
43bd1b: call       0x43cf20
43bd20: add        esp, 4
43bd23: mov        byte ptr [ebp - 0x2005], al
43bd29: mov        ecx, esi
43bd2b: mov        dword ptr [ebp - 0x2020], ecx
43bd31: test       esi, esi
43bd33: je         0x43bd69
43bd35: test       al, al
43bd37: je         0x43bd95
43bd39: mov        eax, ebx
43bd3b: nop        dword ptr [eax + eax]
43bd40: mov        dl, byte ptr [eax]
43bd42: cmp        dl, byte ptr [ecx]
43bd44: jne        0x43bd60
43bd46: test       dl, dl
43bd48: je         0x43bd5c
43bd4a: mov        dl, byte ptr [eax + 1]
43bd4d: cmp        dl, byte ptr [ecx + 1]
43bd50: jne        0x43bd60
43bd52: add        eax, 2
43bd55: add        ecx, 2
43bd58: test       dl, dl
43bd5a: jne        0x43bd40
43bd5c: xor        eax, eax
43bd5e: jmp        0x43bd65
43bd60: sbb        eax, eax
43bd62: or         eax, 1
43bd65: test       eax, eax
43bd67: jne        0x43bda3
43bd69: lea        esi, [edi + 0x14]
43bd6c: push       ebx
43bd6d: push       esi
43bd6e: call       0x43d220
43bd73: add        esp, 8
43bd76: cmp        dword ptr [esi], 0
43bd79: je         0x43bee9
43bd7f: cmp        byte ptr [ebp - 0x2005], 0
43bd86: jne        0x43be2e
43bd8c: mov        byte ptr [edi + 0x24], 1
43bd90: jmp        0x43be2e
43bd95: push       ecx
43bd96: push       ebx
43bd97: call       0x43cec0
43bd9c: add        esp, 8
43bd9f: test       al, al
43bda1: jne        0x43bd69
43bda3: push       ebx
43bda4: push       0x4c584c
43bda9: push       dword ptr [ebp - 0x2028]
43bdaf: mov        byte ptr [ebp - 0x2010], 1
43bdb6: call       0x447bb0
43bdbb: add        esp, 0xc
43bdbe: jmp        0x43be2e
43bdc0: lea        eax, [ebp - 0x1004]
43bdc6: push       eax
43bdc7: push       0x4c0eb8
43bdcc: call       0x44a850
43bdd1: add        esp, 8
43bdd4: test       eax, eax
43bdd6: je         0x43bddd
43bdd8: lea        esi, [edi + 0x28]
43bddb: jmp        0x43be15
43bddd: lea        eax, [ebp - 0x1004]
43bde3: push       eax
43bde4: push       0x4c1d80
43bde9: call       0x44a850
43bdee: add        esp, 8
43bdf1: test       eax, eax
43bdf3: je         0x43bdfa
43bdf5: lea        esi, [edi + 0x2c]
43bdf8: jmp        0x43be15
43bdfa: lea        eax, [ebp - 0x1004]
43be00: push       eax
43be01: push       0x4bfdf8
43be06: call       0x44a850
43be0b: add        esp, 8
43be0e: test       eax, eax
43be10: je         0x43be2e
43be12: lea        esi, [edi + 0x20]
43be15: mov        ebx, dword ptr [ebp - 0x200c]
43be1b: push       ebx
43be1c: push       esi
43be1d: call       0x43d220
43be22: add        esp, 8
43be25: cmp        dword ptr [esi], 0
43be28: je         0x43bee9
43be2e: mov        eax, dword ptr [ebp - 0x2024]
43be34: test       eax, eax
43be36: je         0x43be9d
43be38: cmp        byte ptr [eax], 0
43be3b: je         0x43be9d
43be3d: lea        ebx, [eax + 1]
43be40: mov        al, byte ptr [ebx]
43be42: mov        dword ptr [ebp - 0x200c], ebx
43be48: test       al, al
43be4a: je         0x43be66
43be4c: nop        dword ptr [eax]
43be50: cmp        al, 0x20
43be52: je         0x43be58
43be54: cmp        al, 9
43be56: jne        0x43be60
43be58: mov        al, byte ptr [ebx + 1]
43be5b: inc        ebx
43be5c: test       al, al
43be5e: jne        0x43be50
43be60: mov        dword ptr [ebp - 0x200c], ebx
43be66: push       0x3b
43be68: push       ebx
43be69: call       0x485e00
43be6e: mov        esi, eax
43be70: add        esp, 8
43be73: mov        dword ptr [ebp - 0x2024], esi
43be79: test       esi, esi
43be7b: jne        0x43ba10
43be81: cmp        byte ptr [ebx], al
43be83: je         0x43be9d
43be85: push       eax
43be86: push       ebx
43be87: call       0x485e00
43be8c: add        esp, 8
43be8f: mov        dword ptr [ebp - 0x2024], eax
43be95: test       eax, eax
43be97: jne        0x43ba10
43be9d: mov        eax, dword ptr [edi + 0x2c]
43bea0: test       eax, eax
43bea2: je         0x43bf60
43bea8: cmp        byte ptr [eax], 0x22
43beab: jne        0x43beae
43bead: inc        eax
43beae: lea        esi, [edi + 0x18]
43beb1: push       esi
43beb2: push       0xa
43beb4: push       0
43beb6: push       eax
43beb7: call       0x460310
43bebc: add        esp, 0x10
43bebf: cmp        eax, 1
43bec2: je         0x43bf51
43bec8: test       eax, eax
43beca: jne        0x43bfa0
43bed0: mov        ecx, dword ptr [esi]
43bed2: mov        eax, ecx
43bed4: mov        edx, dword ptr [esi + 4]
43bed7: or         eax, edx
43bed9: jne        0x43bf20
43bedb: mov        dword ptr [esi], 1
43bee1: mov        dword ptr [esi + 4], eax
43bee4: jmp        0x43bfa0
43bee9: mov        byte ptr [ebp - 0x2010], 1
43bef0: jmp        0x43be9d
43bef2: push       edi
43bef3: call       0x43cdf0
43bef8: push       ebx
43bef9: push       esi
43befa: push       0x4c5550
43beff: push       dword ptr [ebp - 0x2028]
43bf05: call       0x447bb0
43bf0a: add        esp, 0x14
43bf0d: xor        eax, eax
43bf0f: pop        edi
43bf10: pop        esi
43bf11: pop        ebx
43bf12: mov        ecx, dword ptr [ebp - 4]
43bf15: xor        ecx, ebp
43bf17: call       0x44c771
43bf1c: mov        esp, ebp
43bf1e: pop        ebp
43bf1f: ret        
43bf20: or         ebx, 0xffffffff
43bf23: mov        eax, 0x7fffffff
43bf28: sub        ebx, dword ptr [ebp - 0x2034]
43bf2e: sbb        eax, dword ptr [ebp - 0x2018]
43bf34: cmp        eax, edx
43bf36: jl         0x43bf51
43bf38: jg         0x43bf3e
43bf3a: cmp        ebx, ecx
43bf3c: jb         0x43bf51
43bf3e: add        ecx, dword ptr [ebp - 0x2034]
43bf44: mov        dword ptr [esi], ecx
43bf46: adc        edx, dword ptr [ebp - 0x2018]
43bf4c: mov        dword ptr [esi + 4], edx
43bf4f: jmp        0x43bfa0
43bf51: mov        dword ptr [esi], 0xffffffff
43bf57: mov        dword ptr [esi + 4], 0x7fffffff
43bf5e: jmp        0x43bfa0
43bf60: mov        eax, dword ptr [edi + 0x20]
43bf63: test       eax, eax
43bf65: je         0x43bfa0
43bf67: push       eax
43bf68: call       0x460790
43bf6d: mov        dword ptr [edi + 0x1c], edx
43bf70: add        esp, 4
43bf73: mov        ecx, dword ptr [edi + 0x1c]
43bf76: mov        edx, eax
43bf78: mov        dword ptr [edi + 0x18], eax
43bf7b: or         eax, ecx
43bf7d: jne        0x43bf88
43bf7f: mov        dword ptr [edi + 0x18], 1
43bf86: jmp        0x43bf99
43bf88: test       ecx, ecx
43bf8a: jg         0x43bfa0
43bf8c: jl         0x43bf92
43bf8e: test       edx, edx
43bf90: jae        0x43bfa0
43bf92: mov        dword ptr [edi + 0x18], 0
43bf99: mov        dword ptr [edi + 0x1c], 0
43bfa0: cmp        byte ptr [ebp - 0x2010], 0
... (609 more instructions in this function)
```

## Function #22 @ `0x47f680` — 1092 insns, 3649 B

```asm
47f680: push       ebp
47f681: mov        ebp, esp
47f683: sub        esp, 0xc4
47f689: mov        eax, dword ptr [0x4d2340]
47f68e: xor        eax, ebp
47f690: mov        dword ptr [ebp - 4], eax
47f693: mov        eax, dword ptr [ebp + 8]
47f696: mov        ecx, 0x4c201c
47f69b: push       ebx
47f69c: mov        ebx, dword ptr [ebp + 0xc]
47f69f: push       esi
47f6a0: push       edi
47f6a1: mov        dword ptr [ebp - 0x94], 0
47f6ab: mov        edi, dword ptr [ebx]
47f6ad: mov        eax, dword ptr [ebx + eax*4 + 0x420]
47f6b4: mov        dword ptr [ebp - 0x54], eax
47f6b7: mov        dword ptr [ebp - 0x90], edi
47f6bd: mov        eax, dword ptr [edi + 0xa2c]
47f6c3: test       eax, eax
47f6c5: mov        dword ptr [ebp - 0x8c], 0
47f6cf: cmovne     ecx, eax
47f6d2: mov        esi, ecx
47f6d4: mov        dword ptr [ebp - 0x70], ecx
47f6d7: lea        edx, [esi + 1]
47f6da: nop        word ptr [eax + eax]
47f6e0: mov        al, byte ptr [esi]
47f6e2: inc        esi
47f6e3: test       al, al
47f6e5: jne        0x47f6e0
47f6e7: sub        esi, edx
47f6e9: push       0x2f
47f6eb: push       ecx
47f6ec: mov        dword ptr [ebp - 0x74], esi
47f6ef: call       0x485e00
47f6f4: add        esp, 8
47f6f7: test       eax, eax
47f6f9: je         0x47f732
47f6fb: push       dword ptr [ebp - 0x70]
47f6fe: mov        esi, dword ptr [0x4d22a0]
47f704: mov        ecx, esi
47f706: call       dword ptr [0x4cb9d8]
47f70c: call       esi
47f70e: add        esp, 4
47f711: mov        dword ptr [ebp - 0x4c], eax
47f714: test       eax, eax
47f716: jne        0x47f7a8
47f71c: pop        edi
47f71d: pop        esi
47f71e: mov        eax, 0x1b
47f723: pop        ebx
47f724: mov        ecx, dword ptr [ebp - 4]
47f727: xor        ecx, ebp
47f729: call       0x44c771
47f72e: mov        esp, ebp
47f730: pop        ebp
47f731: ret        
47f732: mov        ecx, dword ptr [ebx + 0x32c]
47f738: lea        edx, [ecx + 1]
47f73b: nop        dword ptr [eax + eax]
47f740: mov        al, byte ptr [ecx]
47f742: inc        ecx
47f743: test       al, al
47f745: jne        0x47f740
47f747: sub        ecx, edx
47f749: lea        eax, [esi + 2]
47f74c: mov        esi, dword ptr [0x4d2294]
47f752: add        eax, ecx
47f754: push       eax
47f755: mov        ecx, esi
47f757: call       dword ptr [0x4cb9d8]
47f75d: call       esi
47f75f: mov        ecx, eax
47f761: add        esp, 4
47f764: mov        dword ptr [ebp - 0x4c], ecx
47f767: test       ecx, ecx
47f769: je         0x47f71c
47f76b: mov        esi, dword ptr [ebx + 0x32c]
47f771: mov        edx, esi
47f773: lea        eax, [edx + 1]
47f776: mov        dword ptr [ebp - 0x84], eax
47f77c: nop        dword ptr [eax]
47f780: mov        al, byte ptr [edx]
47f782: inc        edx
47f783: test       al, al
47f785: jne        0x47f780
47f787: mov        eax, dword ptr [ebp - 0x74]
47f78a: sub        edx, dword ptr [ebp - 0x84]
47f790: add        eax, 2
47f793: push       esi
47f794: push       dword ptr [ebp - 0x70]
47f797: add        eax, edx
47f799: push       0x4c0010
47f79e: push       eax
47f79f: push       ecx
47f7a0: call       0x44af50
47f7a5: add        esp, 0x14
47f7a8: lea        eax, [ebp - 0x80]
47f7ab: mov        dword ptr [ebp - 0xb4], 1
47f7b5: mov        dword ptr [ebp - 0xb0], eax
47f7bb: lea        eax, [ebp - 0x64]
47f7be: mov        dword ptr [ebp - 0xa4], eax
47f7c4: lea        eax, [ebp - 0x28]
47f7c7: mov        dword ptr [ebp - 0x98], eax
47f7cd: lea        eax, [ebp - 0xc4]
47f7d3: push       eax
47f7d4: lea        eax, [ebp - 0x6c]
47f7d7: mov        dword ptr [ebp - 0xb8], 0
47f7e1: push       eax
47f7e2: mov        eax, dword ptr [0x4d4f5c]
47f7e7: push       0
47f7e9: push       0
47f7eb: push       0
47f7ed: push       0
47f7ef: push       2
47f7f1: push       0x4c76a4
47f7f6: mov        dword ptr [ebp - 0x7c], 2
47f7fd: mov        dword ptr [ebp - 0x80], 0
47f804: mov        dword ptr [ebp - 0x78], 0
47f80b: mov        dword ptr [ebp - 0xa8], 1
47f815: mov        dword ptr [ebp - 0xac], 0
47f81f: mov        dword ptr [ebp - 0x60], 2
47f826: mov        dword ptr [ebp - 0x64], 0
47f82d: mov        dword ptr [ebp - 0x5c], 0
47f834: mov        dword ptr [ebp - 0x9c], 3
47f83e: mov        dword ptr [ebp - 0xa0], 0
47f848: mov        dword ptr [ebp - 0x6c], 0
47f84f: mov        dword ptr [ebp - 0x68], 0
47f856: mov        esi, dword ptr [eax + 0xc]
47f859: mov        ecx, esi
47f85b: push       0
47f85d: call       dword ptr [0x4cb9d8]
47f863: call       esi
47f865: push       0x4c1b20
47f86a: push       eax
47f86b: push       ebx
47f86c: call       0x480440
47f871: add        esp, 0xc
47f874: test       eax, eax
47f876: je         0x47f8c8
47f878: push       0x4c40d0
47f87d: push       edi
47f87e: call       0x447c70
47f883: mov        esi, dword ptr [0x4d2298]
47f889: add        esp, 8
47f88c: mov        ecx, esi
47f88e: push       dword ptr [ebp - 0x4c]
47f891: call       dword ptr [0x4cb9d8]
47f897: call       esi
47f899: add        esp, 4
47f89c: lea        eax, [ebp - 0x6c]
47f89f: push       eax
47f8a0: mov        eax, dword ptr [0x4d4f5c]
47f8a5: mov        esi, dword ptr [eax + 0x10]
47f8a8: mov        ecx, esi
47f8aa: call       dword ptr [0x4cb9d8]
47f8b0: call       esi
47f8b2: pop        edi
47f8b3: pop        esi
47f8b4: mov        eax, 7
47f8b9: pop        ebx
47f8ba: mov        ecx, dword ptr [ebp - 4]
47f8bd: xor        ecx, ebp
47f8bf: call       0x44c771
47f8c4: mov        esp, ebp
47f8c6: pop        ebp
47f8c7: ret        
47f8c8: push       0
47f8ca: push       dword ptr [ebp - 0x54]
47f8cd: call       0x45c480
47f8d2: push       dword ptr [ebp - 0x4c]
47f8d5: call       0x481100
47f8da: add        esp, 0xc
47f8dd: mov        dword ptr [ebp - 0x84], eax
47f8e3: test       eax, eax
47f8e5: je         0x47f71c
47f8eb: nop        dword ptr [eax + eax]
47f8f0: lea        ecx, [ebp - 0xc4]
47f8f6: push       ecx
47f8f7: lea        ecx, [ebp - 0x94]
47f8fd: push       ecx
47f8fe: lea        ecx, [ebp - 0xac]
47f904: push       ecx
47f905: lea        ecx, [ebp - 0x48]
47f908: push       ecx
47f909: push       0
47f90b: lea        ecx, [ebp - 0xb8]
47f911: push       ecx
47f912: push       0x10
47f914: push       0
47f916: push       0x116
47f91b: push       eax
47f91c: push       dword ptr [ebp - 0x8c]
47f922: lea        eax, [ebp - 0x6c]
47f925: push       eax
47f926: mov        eax, dword ptr [0x4d4f5c]
47f92b: mov        esi, dword ptr [eax + 0x18]
47f92e: mov        ecx, esi
47f930: call       dword ptr [0x4cb9d8]
47f936: call       esi
47f938: push       dword ptr [ebp - 0x84]
47f93e: mov        esi, dword ptr [0x4d2298]
47f944: mov        ecx, esi
47f946: mov        dword ptr [ebp - 0x70], eax
47f949: call       dword ptr [0x4cb9d8]
47f94f: call       esi
47f951: mov        eax, dword ptr [ebp - 0x78]
47f954: add        esp, 4
47f957: test       eax, eax
47f959: je         0x47f97c
47f95b: push       eax
47f95c: mov        eax, dword ptr [0x4d4f5c]
47f961: mov        esi, dword ptr [eax + 0x40]
47f964: mov        ecx, esi
47f966: call       dword ptr [0x4cb9d8]
47f96c: call       esi
47f96e: mov        dword ptr [ebp - 0x78], 0
47f975: mov        dword ptr [ebp - 0x80], 0
47f97c: push       0x4bf668
47f981: push       dword ptr [ebp - 0x70]
47f984: push       ebx
47f985: call       0x480440
47f98a: add        esp, 0xc
47f98d: test       eax, eax
47f98f: jne        0x4803c0
47f995: mov        eax, dword ptr [ebp - 0x64]
47f998: test       eax, eax
47f99a: je         0x47f9fe
47f99c: push       eax
47f99d: mov        word ptr [ebp - 0x40], 0x101
47f9a3: call       dword ptr [0x4cc2a4]  ; WS2_32.dll!htons
47f9a9: mov        esi, dword ptr [ebp - 0x54]
47f9ac: mov        word ptr [ebp - 0x3e], ax
47f9b0: lea        eax, [ebp - 0x50]
47f9b3: push       eax
47f9b4: push       4
47f9b6: lea        eax, [ebp - 0x40]
47f9b9: push       eax
47f9ba: push       esi
47f9bb: push       ebx
47f9bc: call       0x4480a0
47f9c1: add        esp, 0x14
47f9c4: test       eax, eax
47f9c6: jne        0x47fb1d
47f9cc: cmp        dword ptr [ebp - 0x50], 4
47f9d0: jne        0x47fb1d
47f9d6: lea        eax, [ebp - 0x50]
47f9d9: push       eax
47f9da: push       dword ptr [ebp - 0x64]
47f9dd: push       dword ptr [ebp - 0x5c]
47f9e0: push       esi
47f9e1: push       ebx
47f9e2: call       0x4480a0
47f9e7: add        esp, 0x14
47f9ea: test       eax, eax
47f9ec: jne        0x47fb16
47f9f2: mov        eax, dword ptr [ebp - 0x64]
47f9f5: cmp        eax, dword ptr [ebp - 0x50]
47f9f8: jne        0x47fb16
47f9fe: mov        eax, dword ptr [ebp - 0x5c]
47fa01: test       eax, eax
47fa03: je         0x47fa1f
47fa05: push       eax
47fa06: mov        eax, dword ptr [0x4d4f5c]
47fa0b: mov        esi, dword ptr [eax + 0x40]
47fa0e: mov        ecx, esi
47fa10: call       dword ptr [0x4cb9d8]
47fa16: call       esi
47fa18: mov        dword ptr [ebp - 0x5c], 0
47fa1f: mov        eax, dword ptr [ebp - 0x78]
47fa22: mov        dword ptr [ebp - 0x64], 0
47fa29: test       eax, eax
47fa2b: je         0x47fa47
47fa2d: push       eax
47fa2e: mov        eax, dword ptr [0x4d4f5c]
47fa33: mov        esi, dword ptr [eax + 0x40]
47fa36: mov        ecx, esi
47fa38: call       dword ptr [0x4cb9d8]
47fa3e: call       esi
47fa40: mov        dword ptr [ebp - 0x78], 0
47fa47: cmp        dword ptr [ebp - 0x70], 0x90312
47fa4e: mov        dword ptr [ebp - 0x80], 0
47fa55: jne        0x47fc9c
47fa5b: lea        eax, [ebp - 0x58]
47fa5e: push       eax
47fa5f: push       4
47fa61: lea        eax, [ebp - 0x40]
47fa64: push       eax
47fa65: push       dword ptr [ebp - 0x54]
47fa68: push       ebx
47fa69: call       0x45ed80
47fa6e: add        esp, 0x14
47fa71: test       eax, eax
47fa73: jne        0x47fc8c
47fa79: cmp        dword ptr [ebp - 0x58], 4
47fa7d: jne        0x47fc8c
47fa83: mov        al, byte ptr [ebp - 0x3f]
47fa86: cmp        al, 0xff
47fa88: je         0x47fc59
47fa8e: cmp        al, 1
47fa90: jne        0x47fc27
47fa96: push       dword ptr [ebp - 0x3e]
47fa99: call       dword ptr [0x4cc2b0]  ; WS2_32.dll!ntohs
47fa9f: mov        esi, dword ptr [0x4d2294]
47faa5: mov        ecx, esi
47faa7: movzx      eax, ax
47faaa: push       eax
47faab: mov        dword ptr [ebp - 0x74], eax
47faae: mov        dword ptr [ebp - 0x80], eax
47fab1: call       dword ptr [0x4cb9d8]
47fab7: call       esi
47fab9: add        esp, 4
47fabc: mov        dword ptr [ebp - 0x78], eax
47fabf: test       eax, eax
47fac1: je         0x47fbe0
47fac7: lea        ecx, [ebp - 0x58]
47faca: push       ecx
47facb: push       dword ptr [ebp - 0x80]
47face: push       eax
47facf: push       dword ptr [ebp - 0x54]
47fad2: push       ebx
47fad3: call       0x45ed80
47fad8: add        esp, 0x14
47fadb: test       eax, eax
47fadd: jne        0x47fbb7
47fae3: mov        eax, dword ptr [ebp - 0x74]
47fae6: cmp        dword ptr [ebp - 0x58], eax
47fae9: jne        0x47fbb7
47faef: push       dword ptr [ebp - 0x4c]
47faf2: lea        eax, [ebp - 0x48]
47faf5: mov        dword ptr [ebp - 0x8c], eax
47fafb: call       0x481100
47fb00: add        esp, 4
47fb03: mov        dword ptr [ebp - 0x84], eax
47fb09: test       eax, eax
47fb0b: jne        0x47f8f0
47fb11: jmp        0x47f71c
47fb16: push       0x4c4270
47fb1b: jmp        0x47fb22
47fb1d: push       0x4c401c
47fb22: push       edi
47fb23: call       0x447c70
47fb28: mov        esi, dword ptr [0x4d2298]
47fb2e: add        esp, 8
47fb31: mov        ecx, esi
47fb33: push       dword ptr [ebp - 0x4c]
47fb36: call       dword ptr [0x4cb9d8]
47fb3c: call       esi
47fb3e: mov        eax, dword ptr [ebp - 0x5c]
47fb41: add        esp, 4
47fb44: test       eax, eax
47fb46: je         0x47fb5b
47fb48: push       eax
47fb49: mov        eax, dword ptr [0x4d4f5c]
47fb4e: mov        esi, dword ptr [eax + 0x40]
47fb51: mov        ecx, esi
47fb53: call       dword ptr [0x4cb9d8]
47fb59: call       esi
47fb5b: mov        eax, dword ptr [ebp - 0x78]
47fb5e: test       eax, eax
47fb60: je         0x47fb75
47fb62: push       eax
47fb63: mov        eax, dword ptr [0x4d4f5c]
47fb68: mov        esi, dword ptr [eax + 0x40]
47fb6b: mov        ecx, esi
47fb6d: call       dword ptr [0x4cb9d8]
47fb73: call       esi
47fb75: lea        eax, [ebp - 0x6c]
47fb78: push       eax
47fb79: mov        eax, dword ptr [0x4d4f5c]
47fb7e: mov        esi, dword ptr [eax + 0x10]
47fb81: mov        ecx, esi
47fb83: call       dword ptr [0x4cb9d8]
47fb89: call       esi
47fb8b: lea        eax, [ebp - 0x48]
47fb8e: push       eax
47fb8f: mov        eax, dword ptr [0x4d4f5c]
47fb94: mov        esi, dword ptr [eax + 0x24]
47fb97: mov        ecx, esi
47fb99: call       dword ptr [0x4cb9d8]
47fb9f: call       esi
47fba1: pop        edi
47fba2: pop        esi
47fba3: mov        eax, 7
47fba8: pop        ebx
47fba9: mov        ecx, dword ptr [ebp - 4]
47fbac: xor        ecx, ebp
47fbae: call       0x44c771
47fbb3: mov        esp, ebp
47fbb5: pop        ebp
47fbb6: ret        
47fbb7: push       0x4c4240
47fbbc: push       edi
47fbbd: call       0x447c70
47fbc2: mov        esi, dword ptr [0x4d2298]
47fbc8: add        esp, 8
47fbcb: mov        ecx, esi
47fbcd: push       dword ptr [ebp - 0x4c]
47fbd0: call       dword ptr [0x4cb9d8]
47fbd6: call       esi
47fbd8: add        esp, 4
47fbdb: jmp        0x47fb5b
47fbe0: push       dword ptr [ebp - 0x4c]
47fbe3: mov        esi, dword ptr [0x4d2298]
47fbe9: mov        ecx, esi
47fbeb: call       dword ptr [0x4cb9d8]
47fbf1: call       esi
47fbf3: add        esp, 4
47fbf6: lea        eax, [ebp - 0x6c]
47fbf9: push       eax
47fbfa: mov        eax, dword ptr [0x4d4f5c]
47fbff: mov        esi, dword ptr [eax + 0x10]
47fc02: mov        ecx, esi
47fc04: call       dword ptr [0x4cb9d8]
47fc0a: call       esi
47fc0c: lea        eax, [ebp - 0x48]
47fc0f: push       eax
47fc10: mov        eax, dword ptr [0x4d4f5c]
47fc15: mov        esi, dword ptr [eax + 0x24]
47fc18: mov        ecx, esi
47fc1a: call       dword ptr [0x4cb9d8]
47fc20: call       esi
47fc22: jmp        0x47f71c
47fc27: movzx      eax, al
47fc2a: push       eax
47fc2b: movzx      eax, byte ptr [ebp - 0x40]
47fc2f: push       eax
47fc30: push       0x4c464c
47fc35: push       edi
47fc36: call       0x447c70
47fc3b: mov        esi, dword ptr [0x4d2298]
47fc41: add        esp, 0x10
47fc44: mov        ecx, esi
47fc46: push       dword ptr [ebp - 0x4c]
47fc49: call       dword ptr [0x4cb9d8]
47fc4f: call       esi
47fc51: add        esp, 4
47fc54: jmp        0x47fb75
47fc59: movzx      eax, byte ptr [ebp - 0x40]
47fc5d: push       0xff
47fc62: push       eax
47fc63: push       0x4c45ec
47fc68: push       edi
47fc69: call       0x447c70
47fc6e: add        esp, 0x10
47fc71: push       dword ptr [ebp - 0x4c]
47fc74: mov        esi, dword ptr [0x4d2298]
47fc7a: mov        ecx, esi
47fc7c: call       dword ptr [0x4cb9d8]
47fc82: call       esi
47fc84: add        esp, 4
47fc87: jmp        0x47fb75
47fc8c: push       0x4c432c
47fc91: push       edi
47fc92: call       0x447c70
47fc97: add        esp, 8
47fc9a: jmp        0x47fc71
47fc9c: push       dword ptr [ebp - 0x4c]
47fc9f: mov        esi, dword ptr [0x4d2298]
47fca5: mov        ecx, esi
47fca7: call       dword ptr [0x4cb9d8]
47fcad: call       esi
47fcaf: add        esp, 4
47fcb2: lea        eax, [ebp - 0x88]
47fcb8: push       eax
47fcb9: push       1
47fcbb: lea        eax, [ebp - 0x6c]
47fcbe: push       eax
47fcbf: mov        eax, dword ptr [0x4d4f5c]
47fcc4: mov        esi, dword ptr [eax + 8]
47fcc7: mov        ecx, esi
47fcc9: call       dword ptr [0x4cb9d8]
47fccf: call       esi
47fcd1: mov        ecx, dword ptr [0x4d4f5c]
47fcd7: mov        edi, eax
47fcd9: lea        eax, [ebp - 0x6c]
47fcdc: push       eax
47fcdd: mov        esi, dword ptr [ecx + 0x10]
47fce0: mov        ecx, esi
47fce2: call       dword ptr [0x4cb9d8]
47fce8: call       esi
47fcea: push       0x4bfdb0
47fcef: push       edi
47fcf0: push       ebx
47fcf1: call       0x480440
47fcf6: add        esp, 0xc
47fcf9: test       eax, eax
47fcfb: je         0x47fd43
47fcfd: lea        eax, [ebp - 0x48]
47fd00: push       eax
47fd01: mov        eax, dword ptr [0x4d4f5c]
47fd06: mov        esi, dword ptr [eax + 0x24]
47fd09: mov        ecx, esi
47fd0b: call       dword ptr [0x4cb9d8]
47fd11: call       esi
47fd13: mov        eax, dword ptr [0x4d4f5c]
47fd18: push       dword ptr [ebp - 0x88]
47fd1e: mov        esi, dword ptr [eax + 0x40]
47fd21: mov        ecx, esi
47fd23: call       dword ptr [0x4cb9d8]
47fd29: call       esi
... (592 more instructions in this function)
```

## Function #23 @ `0x402c90` — 1084 insns, 4116 B

```asm
402c90: push       ebp
402c91: mov        ebp, esp
402c93: push       ebx
402c94: push       edi
402c95: push       esi
402c96: sub        esp, 0xa8
402c9c: mov        edi, dword ptr [ebp + 0xc]
402c9f: mov        dword ptr [ebp - 0x1c], esp
402ca2: mov        dword ptr [ebp - 0x10], 0xffffffff
402ca9: lea        eax, [ebp - 0x18]
402cac: mov        dword ptr [ebp - 0x14], 0x407190
402cb3: mov        ecx, dword ptr fs:[0]
402cba: mov        dword ptr [ebp - 0x18], ecx
402cbd: mov        dword ptr fs:[0], eax
402cc3: pxor       xmm0, xmm0
402cc7: movdqu     xmmword ptr [ebp - 0x98], xmm0
402ccf: mov        dword ptr [ebp - 0x88], 0
402cd9: mov        dword ptr [ebp - 0x84], 0xf
402ce3: movdqu     xmmword ptr [ebp - 0x80], xmm0
402ce8: mov        dword ptr [ebp - 0x70], 0
402cef: mov        dword ptr [ebp - 0x6c], 0xf
402cf6: mov        esi, dword ptr [edi + 0xc]
402cf9: test       esi, esi
402cfb: je         0x40333e
402d01: pxor       xmm1, xmm1
402d05: movq       qword ptr [ebp - 0x28], xmm1
402d0a: movdqu     xmmword ptr [ebp - 0x38], xmm0
402d0f: push       esi
402d10: call       0x49d3e0
402d15: add        esp, 4
402d18: mov        dword ptr [ebp - 0x10], 0
402d1f: lea        ecx, [ebp - 0x38]
402d22: push       eax
402d23: push       esi
402d24: call       0x405940
402d29: mov        dword ptr [ebp - 0x10], 2
402d30: lea        eax, [ebp - 0x68]
402d33: lea        ecx, [ebp - 0x38]
402d36: push       ecx
402d37: push       eax
402d38: call       0x414c20
402d3d: add        esp, 8
402d40: mov        eax, dword ptr [ebp - 0x6c]
402d43: cmp        eax, 0x10
402d46: mov        edi, dword ptr [ebp + 0xc]
402d49: jb         0x402d7b
402d4b: mov        ecx, dword ptr [ebp - 0x80]
402d4e: lea        esi, [eax + 1]
402d51: cmp        esi, 0x1000
402d57: jb         0x402d71
402d59: mov        edx, dword ptr [ecx - 4]
402d5c: add        ecx, -4
402d5f: sub        ecx, edx
402d61: cmp        ecx, 0x20
402d64: jae        0x403b0b
402d6a: add        eax, 0x24
402d6d: mov        esi, eax
402d6f: mov        ecx, edx
402d71: push       esi
402d72: push       ecx
402d73: call       0x44c724
402d78: add        esp, 8
402d7b: movsd      xmm0, qword ptr [ebp - 0x58]
402d80: lea        eax, [ebp - 0x80]
402d83: movsd      qword ptr [eax + 0x10], xmm0
402d88: movdqu     xmm0, xmmword ptr [ebp - 0x68]
402d8d: movdqu     xmmword ptr [eax], xmm0
402d91: mov        dword ptr [ebp - 0x58], 0
402d98: mov        dword ptr [ebp - 0x54], 0xf
402d9f: mov        byte ptr [ebp - 0x68], 0
402da3: mov        eax, dword ptr [ebp - 0x24]
402da6: cmp        eax, 8
402da9: jb         0x402de1
402dab: mov        ecx, dword ptr [ebp - 0x38]
402dae: lea        esi, [eax*2 + 2]
402db5: cmp        esi, 0x1000
402dbb: jb         0x402dd7
402dbd: mov        edx, dword ptr [ecx - 4]
402dc0: add        ecx, -4
402dc3: sub        ecx, edx
402dc5: cmp        ecx, 0x20
402dc8: jae        0x403b0b
402dce: add        eax, eax
402dd0: add        eax, 0x25
402dd3: mov        esi, eax
402dd5: mov        ecx, edx
402dd7: push       esi
402dd8: push       ecx
402dd9: call       0x44c724
402dde: add        esp, 8
402de1: mov        ecx, dword ptr [ebp - 0x70]
402de4: cmp        dword ptr [ebp - 0x6c], 0x10
402de8: lea        eax, [ebp - 0x80]
402deb: jb         0x402df0
402ded: mov        eax, dword ptr [ebp - 0x80]
402df0: test       ecx, ecx
402df2: je         0x40333e
402df8: mov        esi, eax
402dfa: cmp        ecx, 8
402dfd: jb         0x40350a
402e03: xor        edx, edx
402e05: cmp        ecx, 0x20
402e08: mov        dword ptr [ebp - 0xa8], ecx
402e0e: jb         0x403202
402e14: mov        edx, ecx
402e16: and        edx, 0xffffffe0
402e19: xor        esi, esi
402e1b: movdqa     xmm0, xmmword ptr [0x4b0060]
402e23: jmp        0x402e3b
402e25: nop        word ptr cs:[eax + eax]
402e30: add        esi, 0x20
402e33: cmp        edx, esi
402e35: je         0x4031e5
402e3b: movdqu     xmm2, xmmword ptr [eax + esi]
402e40: pcmpeqb    xmm2, xmm0
402e44: movd       ecx, xmm2
402e48: test       cl, 1
402e4b: jne        0x402fd0
402e51: test       ch, 1
402e54: jne        0x402fdd
402e5a: mov        ebx, ecx
402e5c: shr        ebx, 0x10
402e5f: test       bl, 1
402e62: jne        0x402ff0
402e68: shr        ecx, 0x18
402e6b: test       cl, 1
402e6e: jne        0x403001
402e74: pextrw     ebx, xmm2, 2
402e79: test       bl, 1
402e7c: jne        0x403014
402e82: test       bh, 1
402e85: jne        0x403022
402e8b: pextrw     ebx, xmm2, 3
402e90: test       bl, 1
402e93: jne        0x403035
402e99: test       bh, 1
402e9c: jne        0x403043
402ea2: pextrw     ebx, xmm2, 4
402ea7: test       bl, 1
402eaa: jne        0x403056
402eb0: test       bh, 1
402eb3: jne        0x403064
402eb9: movdqu     xmm1, xmmword ptr [eax + esi + 0x10]
402ebf: pextrw     ebx, xmm2, 5
402ec4: test       bl, 1
402ec7: jne        0x40307d
402ecd: test       bh, 1
402ed0: jne        0x40308b
402ed6: pextrw     ebx, xmm2, 6
402edb: test       bl, 1
402ede: jne        0x40309e
402ee4: test       bh, 1
402ee7: jne        0x4030ac
402eed: pextrw     ebx, xmm2, 7
402ef2: test       bl, 1
402ef5: jne        0x4030bf
402efb: test       bh, 1
402efe: jne        0x4030cd
402f04: pcmpeqb    xmm1, xmm0
402f08: movd       ebx, xmm1
402f0c: test       bl, 1
402f0f: jne        0x4030e3
402f15: test       bh, 1
402f18: jne        0x4030f1
402f1e: mov        ecx, ebx
402f20: shr        ecx, 0x10
402f23: test       cl, 1
402f26: jne        0x403104
402f2c: shr        ebx, 0x18
402f2f: test       bl, 1
402f32: jne        0x403115
402f38: pextrw     ebx, xmm1, 2
402f3d: test       bl, 1
402f40: jne        0x403128
402f46: test       bh, 1
402f49: jne        0x403136
402f4f: pextrw     ebx, xmm1, 3
402f54: test       bl, 1
402f57: jne        0x403149
402f5d: test       bh, 1
402f60: jne        0x403157
402f66: pextrw     ebx, xmm1, 4
402f6b: test       bl, 1
402f6e: jne        0x40316a
402f74: test       bh, 1
402f77: jne        0x403178
402f7d: pextrw     ebx, xmm1, 5
402f82: test       bl, 1
402f85: jne        0x40318b
402f8b: test       bh, 1
402f8e: jne        0x403199
402f94: pextrw     ebx, xmm1, 6
402f99: test       bl, 1
402f9c: jne        0x4031ac
402fa2: test       bh, 1
402fa5: jne        0x4031ba
402fab: pextrw     ebx, xmm1, 7
402fb0: test       bl, 1
402fb3: jne        0x4031cd
402fb9: test       bh, 1
402fbc: je         0x402e30
402fc2: jmp        0x4031db
402fc7: nop        word ptr [eax + eax]
402fd0: mov        byte ptr [eax + esi], 0x2c
402fd4: test       ch, 1
402fd7: je         0x402e5a
402fdd: mov        byte ptr [eax + esi + 1], 0x2c
402fe2: mov        ebx, ecx
402fe4: shr        ebx, 0x10
402fe7: test       bl, 1
402fea: je         0x402e68
402ff0: mov        byte ptr [eax + esi + 2], 0x2c
402ff5: shr        ecx, 0x18
402ff8: test       cl, 1
402ffb: je         0x402e74
403001: mov        byte ptr [eax + esi + 3], 0x2c
403006: pextrw     ebx, xmm2, 2
40300b: test       bl, 1
40300e: je         0x402e82
403014: mov        byte ptr [eax + esi + 4], 0x2c
403019: test       bh, 1
40301c: je         0x402e8b
403022: mov        byte ptr [eax + esi + 5], 0x2c
403027: pextrw     ebx, xmm2, 3
40302c: test       bl, 1
40302f: je         0x402e99
403035: mov        byte ptr [eax + esi + 6], 0x2c
40303a: test       bh, 1
40303d: je         0x402ea2
403043: mov        byte ptr [eax + esi + 7], 0x2c
403048: pextrw     ebx, xmm2, 4
40304d: test       bl, 1
403050: je         0x402eb0
403056: mov        byte ptr [eax + esi + 8], 0x2c
40305b: test       bh, 1
40305e: je         0x402eb9
403064: mov        byte ptr [eax + esi + 9], 0x2c
403069: movdqu     xmm1, xmmword ptr [eax + esi + 0x10]
40306f: pextrw     ebx, xmm2, 5
403074: test       bl, 1
403077: je         0x402ecd
40307d: mov        byte ptr [eax + esi + 0xa], 0x2c
403082: test       bh, 1
403085: je         0x402ed6
40308b: mov        byte ptr [eax + esi + 0xb], 0x2c
403090: pextrw     ebx, xmm2, 6
403095: test       bl, 1
403098: je         0x402ee4
40309e: mov        byte ptr [eax + esi + 0xc], 0x2c
4030a3: test       bh, 1
4030a6: je         0x402eed
4030ac: mov        byte ptr [eax + esi + 0xd], 0x2c
4030b1: pextrw     ebx, xmm2, 7
4030b6: test       bl, 1
4030b9: je         0x402efb
4030bf: mov        byte ptr [eax + esi + 0xe], 0x2c
4030c4: test       bh, 1
4030c7: je         0x402f04
4030cd: mov        byte ptr [eax + esi + 0xf], 0x2c
4030d2: pcmpeqb    xmm1, xmm0
4030d6: movd       ebx, xmm1
4030da: test       bl, 1
4030dd: je         0x402f15
4030e3: mov        byte ptr [eax + esi + 0x10], 0x2c
4030e8: test       bh, 1
4030eb: je         0x402f1e
4030f1: mov        byte ptr [eax + esi + 0x11], 0x2c
4030f6: mov        ecx, ebx
4030f8: shr        ecx, 0x10
4030fb: test       cl, 1
4030fe: je         0x402f2c
403104: mov        byte ptr [eax + esi + 0x12], 0x2c
403109: shr        ebx, 0x18
40310c: test       bl, 1
40310f: je         0x402f38
403115: mov        byte ptr [eax + esi + 0x13], 0x2c
40311a: pextrw     ebx, xmm1, 2
40311f: test       bl, 1
403122: je         0x402f46
403128: mov        byte ptr [eax + esi + 0x14], 0x2c
40312d: test       bh, 1
403130: je         0x402f4f
403136: mov        byte ptr [eax + esi + 0x15], 0x2c
40313b: pextrw     ebx, xmm1, 3
403140: test       bl, 1
403143: je         0x402f5d
403149: mov        byte ptr [eax + esi + 0x16], 0x2c
40314e: test       bh, 1
403151: je         0x402f66
403157: mov        byte ptr [eax + esi + 0x17], 0x2c
40315c: pextrw     ebx, xmm1, 4
403161: test       bl, 1
403164: je         0x402f74
40316a: mov        byte ptr [eax + esi + 0x18], 0x2c
40316f: test       bh, 1
403172: je         0x402f7d
403178: mov        byte ptr [eax + esi + 0x19], 0x2c
40317d: pextrw     ebx, xmm1, 5
403182: test       bl, 1
403185: je         0x402f8b
40318b: mov        byte ptr [eax + esi + 0x1a], 0x2c
403190: test       bh, 1
403193: je         0x402f94
403199: mov        byte ptr [eax + esi + 0x1b], 0x2c
40319e: pextrw     ebx, xmm1, 6
4031a3: test       bl, 1
4031a6: je         0x402fa2
4031ac: mov        byte ptr [eax + esi + 0x1c], 0x2c
4031b1: test       bh, 1
4031b4: je         0x402fab
4031ba: mov        byte ptr [eax + esi + 0x1d], 0x2c
4031bf: pextrw     ebx, xmm1, 7
4031c4: test       bl, 1
4031c7: je         0x402fb9
4031cd: mov        byte ptr [eax + esi + 0x1e], 0x2c
4031d2: test       bh, 1
4031d5: je         0x402e30
4031db: mov        byte ptr [eax + esi + 0x1f], 0x2c
4031e0: jmp        0x402e30
4031e5: mov        ecx, dword ptr [ebp - 0xa8]
4031eb: cmp        ecx, edx
4031ed: je         0x40333e
4031f3: test       cl, 0x18
4031f6: je         0x403500
4031fc: mov        ecx, dword ptr [ebp - 0xa8]
403202: mov        ebx, ecx
403204: and        ebx, 0xfffffff8
403207: lea        esi, [eax + ebx]
40320a: movdqa     xmm2, xmmword ptr [0x4b0090]
403212: movdqa     xmm3, xmmword ptr [0x4b00a0]
40321a: movdqa     xmm4, xmmword ptr [0x4b00b0]
403222: movdqa     xmm5, xmmword ptr [0x4b00c0]
40322a: movdqa     xmm6, xmmword ptr [0x4b00d0]
403232: movdqa     xmm7, xmmword ptr [0x4b00e0]
40323a: jmp        0x40324b
40323c: nop        dword ptr [eax]
403240: add        edx, 8
403243: cmp        ebx, edx
403245: je         0x403330
40324b: movq       xmm1, qword ptr [eax + edx]
403250: movdqa     xmm0, xmm1
403254: pcmpeqb    xmm0, xmmword ptr [0x4b0070]
40325c: movd       ecx, xmm0
403260: test       cl, 1
403263: je         0x403269
403265: mov        byte ptr [eax + edx], 0x2c
403269: movdqa     xmm0, xmm1
40326d: pslld      xmm0, 8
403272: pcmpeqb    xmm0, xmmword ptr [0x4b0080]
40327a: movd       ecx, xmm0
40327e: shr        ecx, 0x10
403281: test       cl, 1
403284: je         0x40328b
403286: mov        byte ptr [eax + edx + 1], 0x2c
40328b: pshuflw    xmm0, xmm1, 0x55
403290: pcmpeqb    xmm0, xmm2
403294: pextrw     ecx, xmm0, 2
403299: test       cl, 1
40329c: je         0x4032a3
40329e: mov        byte ptr [eax + edx + 2], 0x2c
4032a3: movdqa     xmm0, xmm1
4032a7: psllq      xmm0, 0x18
4032ac: pcmpeqb    xmm0, xmm3
4032b0: pextrw     ecx, xmm0, 3
4032b5: test       cl, 1
4032b8: je         0x4032bf
4032ba: mov        byte ptr [eax + edx + 3], 0x2c
4032bf: pshufd     xmm0, xmm1, 0x55
4032c4: pcmpeqb    xmm0, xmm4
4032c8: pextrw     ecx, xmm0, 4
4032cd: test       cl, 1
4032d0: je         0x4032d7
4032d2: mov        byte ptr [eax + edx + 4], 0x2c
4032d7: movdqa     xmm0, xmm1
4032db: pslldq     xmm0, 5
4032e0: pcmpeqb    xmm0, xmm5
4032e4: pextrw     ecx, xmm0, 5
4032e9: test       cl, 1
4032ec: je         0x4032f3
4032ee: mov        byte ptr [eax + edx + 5], 0x2c
4032f3: movdqa     xmm0, xmm1
4032f7: pslldq     xmm0, 6
4032fc: pcmpeqb    xmm0, xmm6
403300: pextrw     ecx, xmm0, 6
403305: test       cl, 1
403308: je         0x40330f
40330a: mov        byte ptr [eax + edx + 6], 0x2c
40330f: pslldq     xmm1, 7
403314: pcmpeqb    xmm1, xmm7
403318: pextrw     ecx, xmm1, 7
40331d: test       cl, 1
403320: je         0x403240
403326: mov        byte ptr [eax + edx + 7], 0x2c
40332b: jmp        0x403240
403330: mov        ecx, dword ptr [ebp - 0xa8]
403336: cmp        ecx, ebx
403338: jne        0x40350a
40333e: mov        esi, dword ptr [edi + 8]
403341: test       esi, esi
403343: je         0x403a75
403349: pxor       xmm0, xmm0
40334d: movq       qword ptr [ebp - 0x28], xmm0
403352: pxor       xmm0, xmm0
403356: movdqu     xmmword ptr [ebp - 0x38], xmm0
40335b: push       esi
40335c: call       0x49d3e0
403361: add        esp, 4
403364: mov        dword ptr [ebp - 0x10], 0
40336b: lea        ecx, [ebp - 0x38]
40336e: push       eax
40336f: push       esi
403370: call       0x405940
403375: mov        dword ptr [ebp - 0x10], 1
40337c: lea        eax, [ebp - 0x68]
40337f: lea        ecx, [ebp - 0x38]
403382: push       ecx
403383: mov        dword ptr [ebp - 0xa8], eax
403389: push       eax
40338a: call       0x414c20
40338f: add        esp, 8
403392: mov        eax, dword ptr [ebp - 0x84]
403398: cmp        eax, 0x10
40339b: jb         0x4033d0
40339d: mov        ecx, dword ptr [ebp - 0x98]
4033a3: lea        esi, [eax + 1]
4033a6: cmp        esi, 0x1000
4033ac: jb         0x4033c6
4033ae: mov        edx, dword ptr [ecx - 4]
4033b1: add        ecx, -4
4033b4: sub        ecx, edx
4033b6: cmp        ecx, 0x20
4033b9: jae        0x403b0b
4033bf: add        eax, 0x24
4033c2: mov        esi, eax
4033c4: mov        ecx, edx
4033c6: push       esi
4033c7: push       ecx
4033c8: call       0x44c724
4033cd: add        esp, 8
4033d0: movsd      xmm0, qword ptr [ebp - 0x58]
4033d5: movsd      qword ptr [ebp - 0x88], xmm0
4033dd: movdqu     xmm0, xmmword ptr [ebp - 0x68]
4033e2: movdqu     xmmword ptr [ebp - 0x98], xmm0
4033ea: mov        dword ptr [ebp - 0x58], 0
4033f1: mov        dword ptr [ebp - 0x54], 0xf
4033f8: mov        byte ptr [ebp - 0x68], 0
4033fc: mov        eax, dword ptr [ebp - 0x24]
4033ff: cmp        eax, 8
403402: jb         0x40343a
403404: mov        ecx, dword ptr [ebp - 0x38]
403407: lea        esi, [eax*2 + 2]
40340e: cmp        esi, 0x1000
403414: jb         0x403430
403416: mov        edx, dword ptr [ecx - 4]
403419: add        ecx, -4
40341c: sub        ecx, edx
40341e: cmp        ecx, 0x20
403421: jae        0x403b0b
403427: add        eax, eax
403429: add        eax, 0x25
40342c: mov        esi, eax
40342e: mov        ecx, edx
403430: push       esi
403431: push       ecx
403432: call       0x44c724
403437: add        esp, 8
40343a: mov        esi, dword ptr [ebp - 0x88]
403440: test       esi, esi
403442: je         0x403a75
403448: cmp        dword ptr [ebp - 0x84], 0x10
40344f: jb         0x403459
403451: mov        edi, dword ptr [ebp - 0x98]
403457: jmp        0x40345f
403459: lea        edi, [ebp - 0x98]
40345f: add        esi, edi
403461: push       0x3d
403463: push       esi
403464: push       edi
403465: call       0x452f90
40346a: cmp        eax, esi
40346c: sete       cl
40346f: sub        eax, edi
403471: cmp        eax, -1
403474: sete       al
403477: or         al, cl
403479: jne        0x403a4f
40347f: pxor       xmm0, xmm0
403483: movdqu     xmmword ptr [ebp - 0x68], xmm0
403488: mov        dword ptr [ebp - 0x58], 0
40348f: mov        dword ptr [ebp - 0x54], 0xf
403496: mov        dword ptr [ebp - 0x10], 3
40349d: lea        ecx, [ebp - 0x38]
4034a0: push       0x4bbd2e
4034a5: call       0x4049e0
4034aa: push       8
4034ac: push       0x4bc2c8
4034b1: push       dword ptr [ebp + 8]
4034b4: call       0x49c0a0
4034b9: add        esp, 0xc
4034bc: test       eax, eax
... (584 more instructions in this function)
```

## Function #24 @ `0x425570` — 1057 insns, 5000 B

```asm
425570: push       ebp
425571: mov        ebp, esp
425573: push       ebx
425574: push       edi
425575: push       esi
425576: and        esp, 0xfffffff0
425579: sub        esp, 0x5f0
42557f: mov        esi, esp
425581: mov        dword ptr [esi + 0x5d8], ebp
425587: mov        dword ptr [esi + 0x5dc], esp
42558d: mov        dword ptr [esi + 0x5e8], 0xffffffff
425597: lea        eax, [esi + 0x5e0]
42559d: mov        dword ptr [esi + 0x5e4], 0x42a170
4255a7: mov        ecx, dword ptr fs:[0]
4255ae: mov        dword ptr [esi + 0x5e0], ecx
4255b4: mov        dword ptr fs:[0], eax
4255ba: xorps      xmm0, xmm0
4255bd: movups     xmmword ptr [esi + 0x4dc], xmm0
4255c4: movaps     xmmword ptr [esi + 0x4d0], xmm0
4255cb: movaps     xmmword ptr [esi + 0x4f0], xmm0
4255d2: movups     xmmword ptr [esi + 0x4fc], xmm0
4255d9: mov        dword ptr [esi + 0x50c], 0xf
4255e3: movaps     xmmword ptr [esi + 0x510], xmm0
4255ea: mov        dword ptr [esi + 0x520], 0
4255f4: mov        dword ptr [esi + 0x524], 0xf
4255fe: movups     xmmword ptr [esi + 0x528], xmm0
425605: mov        dword ptr [esi + 0x538], 0
42560f: mov        dword ptr [esi + 0x53c], 0xf
425619: mov        dword ptr [esi + 0x540], 0
425623: mov        byte ptr [esi + 0x548], 0
42562a: movups     xmmword ptr [esi + 0x54c], xmm0
425631: mov        dword ptr [esi + 0x55c], 0
42563b: mov        dword ptr [esi + 0x560], 0xf
425645: movups     xmmword ptr [esi + 0x5a2], xmm0
42564c: movups     xmmword ptr [esi + 0x594], xmm0
425653: movups     xmmword ptr [esi + 0x584], xmm0
42565a: movups     xmmword ptr [esi + 0x574], xmm0
425661: movups     xmmword ptr [esi + 0x564], xmm0
425668: xorps      xmm1, xmm1
42566b: movsd      qword ptr [esi + 0x5c4], xmm1
425673: movups     xmmword ptr [esi + 0x5b4], xmm0
42567a: mov        dword ptr [esi + 0x70], 0
425681: mov        dword ptr [esi + 0x74], 0
425688: mov        dword ptr [esi + 0x78], 0
42568f: mov        dword ptr [esi + 0x5e8], 0
425699: lea        eax, [esi + 0x4d0]
42569f: mov        dword ptr [esp], eax
4256a2: call       0x407a00
4256a7: lea        eax, [esi + 0x510]
4256ad: mov        edi, dword ptr [esi + 0x4d0]
4256b3: cmp        edi, 0x5265c00
4256b9: mov        ecx, 0x5265c00
4256be: cmovae     edi, ecx
4256c1: cmp        dword ptr [esi + 0x4d4], 0
4256c8: lea        edx, [esi + 0x528]
4256ce: cmovne     edi, ecx
4256d1: mov        dword ptr [esi + 0x38], edi
4256d4: lea        ecx, [esi + 0x4f8]
4256da: mov        dword ptr [esp + 8], edx
4256de: mov        dword ptr [esp + 4], eax
4256e2: mov        dword ptr [esp], ecx
4256e5: call       0x40ffd0
4256ea: test       byte ptr [esi + 0x5b0], 1
4256f1: je         0x427762
4256f7: mov        eax, dword ptr [esi + 0x4d8]
4256fd: mov        ecx, dword ptr [esi + 0x4dc]
425703: mov        dword ptr [esp + 8], ecx
425707: mov        dword ptr [esp + 4], eax
42570b: lea        eax, [esi + 0x4b8]
425711: mov        dword ptr [esp], eax
425714: call       0x416d10
425719: mov        dword ptr [esi + 0xac], 0
425723: mov        dword ptr [esi + 0xb0], 0
42572d: mov        dword ptr [esi + 0xb4], 0
425737: mov        eax, dword ptr [esi + 0x4e8]
42573d: mov        ecx, dword ptr [esi + 0x4e0]
425743: mov        edx, dword ptr [esi + 0x4e4]
425749: mov        dword ptr [esi + 0x5e8], 1
425753: lea        edi, [esi + 0xac]
425759: mov        dword ptr [esp + 0x14], edi
42575d: mov        dword ptr [esp + 0x10], eax
425761: mov        dword ptr [esp + 0xc], edx
425765: mov        dword ptr [esp + 8], ecx
425769: mov        eax, dword ptr [esi + 0x38]
42576c: mov        dword ptr [esp], eax
42576f: mov        dword ptr [esp + 4], 0
425777: call       0x40a9c0
42577c: test       al, al
42577e: je         0x4276ca
425784: mov        eax, dword ptr [esi + 0xac]
42578a: mov        ecx, dword ptr [esi + 0xb0]
425790: mov        dword ptr [esi + 0x118], ecx
425796: jmp        0x4257b9
425798: nop        dword ptr [eax + eax]
4257a0: add        eax, 0x24
4257a3: mov        edx, eax
4257a5: mov        ecx, edi
4257a7: mov        dword ptr [esp + 4], edx
4257ab: mov        dword ptr [esp], ecx
4257ae: call       0x44c724
4257b3: mov        eax, dword ptr [esi + 0x38]
4257b6: add        eax, 0x50
4257b9: cmp        eax, dword ptr [esi + 0x118]
4257bf: je         0x4276ca
4257c5: mov        ecx, eax
4257c7: mov        eax, dword ptr [eax]
4257c9: mov        dword ptr [esi + 0x38], ecx
4257cc: mov        ecx, dword ptr [ecx + 4]
4257cf: mov        dword ptr [esi + 0x5e8], 1
4257d9: mov        dword ptr [esp + 8], ecx
4257dd: mov        dword ptr [esp + 4], eax
4257e1: lea        eax, [esi + 0x4a0]
4257e7: mov        dword ptr [esp], eax
4257ea: call       0x416d10
4257ef: lea        eax, [esi + 0x120]
4257f5: mov        dword ptr [esi + 0xdc], eax
4257fb: mov        byte ptr [esi + 0x3f], 1
4257ff: mov        dword ptr [esi + 0x5e8], 3
425809: mov        dword ptr [esp], 0x4bc26e
425810: lea        ecx, [esi + 0x7c]
425813: call       0x4049e0
425818: sub        esp, 4
42581b: xorps      xmm0, xmm0
42581e: movsd      qword ptr [esi + 0x130], xmm0
425826: xorps      xmm0, xmm0
425829: movaps     xmmword ptr [esi + 0x120], xmm0
425830: cmp        dword ptr [esi + 0x90], 0x10
425837: lea        eax, [esi + 0x7c]
42583a: jb         0x42583f
42583c: mov        eax, dword ptr [esi + 0x7c]
42583f: mov        ecx, dword ptr [esi + 0x8c]
425845: test       ecx, ecx
425847: js         0x427814
42584d: cmp        ecx, 0xf
425850: ja         0x425880
425852: mov        dword ptr [esi + 0x130], ecx
425858: mov        dword ptr [esi + 0x134], 0xf
425862: movups     xmm0, xmmword ptr [eax]
425865: movaps     xmmword ptr [esi + 0x120], xmm0
42586c: jmp        0x42592e
425871: nop        word ptr cs:[eax + eax]
425880: mov        dword ptr [esi + 0x18], eax
425883: mov        dword ptr [esi + 0x1c], ecx
425886: mov        eax, ecx
425888: or         eax, 0xf
42588b: cmp        eax, 0x17
42588e: mov        ecx, 0x16
425893: cmovae     ecx, eax
425896: cmp        eax, 0xfff
42589b: mov        dword ptr [esi + 0x2c], ecx
42589e: jb         0x4258e0
4258a0: lea        eax, [ecx + 0x24]
4258a3: lea        ecx, [esi + 0x120]
4258a9: mov        dword ptr [esi + 0x60], ecx
4258ac: mov        byte ptr [esi + 0x2b], 1
4258b0: mov        dword ptr [esi + 0x5e8], 4
4258ba: mov        dword ptr [esp], eax
4258bd: call       0x44c6f4
4258c2: mov        ecx, eax
4258c4: test       eax, eax
4258c6: je         0x4276b6
4258cc: mov        eax, ecx
4258ce: add        eax, 0x23
4258d1: and        eax, 0xffffffe0
4258d4: mov        dword ptr [eax - 4], ecx
4258d7: jmp        0x425902
4258d9: nop        dword ptr [eax]
4258e0: lea        eax, [ecx + 1]
4258e3: lea        ecx, [esi + 0x120]
4258e9: mov        dword ptr [esi + 0x60], ecx
4258ec: mov        byte ptr [esi + 0x2b], 1
4258f0: mov        dword ptr [esi + 0x5e8], 4
4258fa: mov        dword ptr [esp], eax
4258fd: call       0x44c6f4
425902: mov        dword ptr [esi + 0x120], eax
425908: mov        ecx, dword ptr [esi + 0x1c]
42590b: mov        dword ptr [esi + 0x130], ecx
425911: mov        edx, dword ptr [esi + 0x2c]
425914: mov        dword ptr [esi + 0x134], edx
42591a: inc        ecx
42591b: mov        dword ptr [esp + 8], ecx
42591f: mov        ecx, dword ptr [esi + 0x18]
425922: mov        dword ptr [esp + 4], ecx
425926: mov        dword ptr [esp], eax
425929: call       0x485720
42592e: mov        dword ptr [esi + 0x5e8], 5
425938: lea        eax, [esi + 0x4a0]
42593e: mov        dword ptr [esp], eax
425941: lea        ecx, [esi + 0x138]
425947: call       0x402b50
42594c: sub        esp, 4
42594f: mov        dword ptr [esi + 0x150], 0
425959: lea        eax, [esi + 0x154]
42595f: mov        dword ptr [esi + 0x60], eax
425962: mov        byte ptr [esi + 0x2b], 1
425966: mov        dword ptr [esi + 0x5e8], 4
425970: mov        dword ptr [esp], 0x4bc234
425977: lea        ecx, [esi + 0x410]
42597d: call       0x4049e0
425982: sub        esp, 4
425985: lea        eax, [esi + 0x154]
42598b: xorps      xmm0, xmm0
42598e: movsd      qword ptr [eax + 0x10], xmm0
425993: xorps      xmm0, xmm0
425996: movups     xmmword ptr [eax], xmm0
425999: cmp        dword ptr [esi + 0x424], 0x10
4259a0: lea        eax, [esi + 0x410]
4259a6: jb         0x4259ae
4259a8: mov        eax, dword ptr [esi + 0x410]
4259ae: mov        ecx, dword ptr [esi + 0x420]
4259b4: test       ecx, ecx
4259b6: js         0x42784c
4259bc: cmp        ecx, 0xf
4259bf: ja         0x4259f0
4259c1: mov        dword ptr [esi + 0x164], ecx
4259c7: mov        dword ptr [esi + 0x168], 0xf
4259d1: movups     xmm0, xmmword ptr [eax]
4259d4: lea        eax, [esi + 0x154]
4259da: movups     xmmword ptr [eax], xmm0
4259dd: jmp        0x425a9e
4259e2: nop        word ptr cs:[eax + eax]
4259f0: mov        dword ptr [esi + 0x18], eax
4259f3: mov        dword ptr [esi + 0x1c], ecx
4259f6: mov        eax, ecx
4259f8: or         eax, 0xf
4259fb: cmp        eax, 0x17
4259fe: mov        ecx, 0x16
425a03: cmovae     ecx, eax
425a06: cmp        eax, 0xfff
425a0b: mov        dword ptr [esi + 0x2c], ecx
425a0e: jb         0x425a50
425a10: lea        eax, [ecx + 0x24]
425a13: lea        ecx, [esi + 0x154]
425a19: mov        dword ptr [esi + 0x5c], ecx
425a1c: mov        byte ptr [esi + 0x2a], 1
425a20: mov        dword ptr [esi + 0x5e8], 6
425a2a: mov        dword ptr [esp], eax
425a2d: call       0x44c6f4
425a32: mov        ecx, eax
425a34: test       eax, eax
425a36: je         0x4276b6
425a3c: mov        eax, ecx
425a3e: add        eax, 0x23
425a41: and        eax, 0xffffffe0
425a44: mov        dword ptr [eax - 4], ecx
425a47: jmp        0x425a72
425a49: nop        dword ptr [eax]
425a50: lea        eax, [ecx + 1]
425a53: lea        ecx, [esi + 0x154]
425a59: mov        dword ptr [esi + 0x5c], ecx
425a5c: mov        byte ptr [esi + 0x2a], 1
425a60: mov        dword ptr [esi + 0x5e8], 6
425a6a: mov        dword ptr [esp], eax
425a6d: call       0x44c6f4
425a72: mov        ecx, dword ptr [esi + 0x1c]
425a75: mov        edx, dword ptr [esi + 0x2c]
425a78: mov        dword ptr [esi + 0x154], eax
425a7e: mov        dword ptr [esi + 0x164], ecx
425a84: mov        dword ptr [esi + 0x168], edx
425a8a: inc        ecx
425a8b: mov        dword ptr [esp + 8], ecx
425a8f: mov        ecx, dword ptr [esi + 0x18]
425a92: mov        dword ptr [esp + 4], ecx
425a96: mov        dword ptr [esp], eax
425a99: call       0x485720
425a9e: mov        dword ptr [esi + 0x5e8], 7
425aa8: lea        eax, [esi + 0x4b8]
425aae: mov        dword ptr [esp], eax
425ab1: lea        ecx, [esi + 0x16c]
425ab7: call       0x402b50
425abc: sub        esp, 4
425abf: mov        dword ptr [esi + 0x184], 0
425ac9: lea        eax, [esi + 0x188]
425acf: mov        dword ptr [esi + 0x5c], eax
425ad2: mov        byte ptr [esi + 0x2a], 1
425ad6: mov        dword ptr [esi + 0x5e8], 6
425ae0: mov        dword ptr [esp], 0x4bc265
425ae7: lea        ecx, [esi + 0x488]
425aed: call       0x4049e0
425af2: sub        esp, 4
425af5: mov        eax, dword ptr [esi + 0x38]
425af8: mov        eax, dword ptr [eax + 8]
425afb: lea        ecx, [esi + 0x188]
425b01: mov        dword ptr [esi + 0xa8], ecx
425b07: mov        byte ptr [esi + 0x37], 1
425b0b: mov        dword ptr [esi + 0x5e8], 8
425b15: mov        dword ptr [esp + 4], eax
425b19: lea        eax, [esi + 0x488]
425b1f: mov        dword ptr [esp], eax
425b22: call       0x428150
425b27: sub        esp, 8
425b2a: lea        ecx, [esi + 0x1bc]
425b30: lea        eax, [esi + 0x3f8]
425b36: mov        dword ptr [esi + 0xa8], ecx
425b3c: mov        byte ptr [esi + 0x37], 1
425b40: mov        dword ptr [esp], 0x4bc22b
425b47: mov        ecx, eax
425b49: call       0x4049e0
425b4e: sub        esp, 4
425b51: lea        ecx, [esi + 0x3f8]
425b57: lea        eax, [esi + 0x1bc]
425b5d: xorps      xmm0, xmm0
425b60: movsd      qword ptr [eax + 0x10], xmm0
425b65: xorps      xmm0, xmm0
425b68: movups     xmmword ptr [eax], xmm0
425b6b: cmp        dword ptr [esi + 0x40c], 0x10
425b72: jb         0x425b7a
425b74: mov        ecx, dword ptr [esi + 0x3f8]
425b7a: mov        edx, dword ptr [esi + 0x408]
425b80: test       edx, edx
425b82: js         0x4277fe
425b88: cmp        edx, 0xf
425b8b: ja         0x425bb0
425b8d: mov        dword ptr [esi + 0x1cc], edx
425b93: mov        dword ptr [esi + 0x1d0], 0xf
425b9d: movups     xmm0, xmmword ptr [ecx]
425ba0: movups     xmmword ptr [eax], xmm0
425ba3: jmp        0x425c5e
425ba8: nop        dword ptr [eax + eax]
425bb0: mov        dword ptr [esi + 0x18], ecx
425bb3: mov        dword ptr [esi + 0x1c], edx
425bb6: mov        eax, edx
425bb8: or         eax, 0xf
425bbb: cmp        eax, 0x17
425bbe: mov        ecx, 0x16
425bc3: cmovae     ecx, eax
425bc6: cmp        eax, 0xfff
425bcb: mov        dword ptr [esi + 0x2c], ecx
425bce: jb         0x425c10
425bd0: lea        eax, [ecx + 0x24]
425bd3: lea        ecx, [esi + 0x1bc]
425bd9: mov        dword ptr [esi + 0x58], ecx
425bdc: mov        byte ptr [esi + 0x29], 1
425be0: mov        dword ptr [esi + 0x5e8], 9
425bea: mov        dword ptr [esp], eax
425bed: call       0x44c6f4
425bf2: mov        ecx, eax
425bf4: test       eax, eax
425bf6: je         0x4276b6
425bfc: mov        eax, ecx
425bfe: add        eax, 0x23
425c01: and        eax, 0xffffffe0
425c04: mov        dword ptr [eax - 4], ecx
425c07: jmp        0x425c32
425c09: nop        dword ptr [eax]
425c10: lea        eax, [ecx + 1]
425c13: lea        ecx, [esi + 0x1bc]
425c19: mov        dword ptr [esi + 0x58], ecx
425c1c: mov        byte ptr [esi + 0x29], 1
425c20: mov        dword ptr [esi + 0x5e8], 9
425c2a: mov        dword ptr [esp], eax
425c2d: call       0x44c6f4
425c32: mov        ecx, dword ptr [esi + 0x1c]
425c35: mov        edx, dword ptr [esi + 0x2c]
425c38: mov        dword ptr [esi + 0x1bc], eax
425c3e: mov        dword ptr [esi + 0x1cc], ecx
425c44: mov        dword ptr [esi + 0x1d0], edx
425c4a: inc        ecx
425c4b: mov        dword ptr [esp + 8], ecx
425c4f: mov        ecx, dword ptr [esi + 0x18]
425c52: mov        dword ptr [esp + 4], ecx
425c56: mov        dword ptr [esp], eax
425c59: call       0x485720
425c5e: mov        dword ptr [esi + 0x5e8], 0xa
425c68: lea        eax, [esi + 0x4f8]
425c6e: mov        dword ptr [esp], eax
425c71: lea        ecx, [esi + 0x1d4]
425c77: call       0x402b50
425c7c: sub        esp, 4
425c7f: mov        dword ptr [esi + 0x1ec], 0
425c89: lea        eax, [esi + 0x1f0]
425c8f: mov        dword ptr [esi + 0x58], eax
425c92: mov        byte ptr [esi + 0x29], 1
425c96: mov        dword ptr [esi + 0x5e8], 9
425ca0: mov        dword ptr [esp], 0x4bc1f5
425ca7: lea        ecx, [esi + 0x3e0]
425cad: call       0x4049e0
425cb2: sub        esp, 4
425cb5: xorps      xmm0, xmm0
425cb8: lea        eax, [esi + 0x1f0]
425cbe: movsd      qword ptr [eax + 0x10], xmm0
425cc3: xorps      xmm0, xmm0
425cc6: movups     xmmword ptr [eax], xmm0
425cc9: cmp        dword ptr [esi + 0x3f4], 0x10
425cd0: lea        eax, [esi + 0x3e0]
425cd6: jb         0x425cde
425cd8: mov        eax, dword ptr [esi + 0x3e0]
425cde: mov        ecx, dword ptr [esi + 0x3f0]
425ce4: test       ecx, ecx
425ce6: js         0x427830
425cec: cmp        ecx, 0xf
425cef: ja         0x425d20
425cf1: mov        dword ptr [esi + 0x200], ecx
425cf7: mov        dword ptr [esi + 0x204], 0xf
425d01: movups     xmm0, xmmword ptr [eax]
425d04: lea        eax, [esi + 0x1f0]
425d0a: movups     xmmword ptr [eax], xmm0
425d0d: jmp        0x425dce
425d12: nop        word ptr cs:[eax + eax]
425d20: mov        dword ptr [esi + 0x18], eax
425d23: mov        dword ptr [esi + 0x1c], ecx
425d26: mov        eax, ecx
425d28: or         eax, 0xf
425d2b: cmp        eax, 0x17
425d2e: mov        ecx, 0x16
425d33: cmovae     ecx, eax
425d36: cmp        eax, 0xfff
425d3b: mov        dword ptr [esi + 0x2c], ecx
425d3e: jb         0x425d80
425d40: lea        eax, [ecx + 0x24]
425d43: lea        ecx, [esi + 0x1f0]
425d49: mov        dword ptr [esi + 0x54], ecx
425d4c: mov        byte ptr [esi + 0x28], 1
425d50: mov        dword ptr [esi + 0x5e8], 0xb
425d5a: mov        dword ptr [esp], eax
425d5d: call       0x44c6f4
425d62: mov        ecx, eax
425d64: test       eax, eax
425d66: je         0x4276b6
425d6c: mov        eax, ecx
425d6e: add        eax, 0x23
425d71: and        eax, 0xffffffe0
425d74: mov        dword ptr [eax - 4], ecx
425d77: jmp        0x425da2
425d79: nop        dword ptr [eax]
425d80: lea        eax, [ecx + 1]
425d83: lea        ecx, [esi + 0x1f0]
425d89: mov        dword ptr [esi + 0x54], ecx
425d8c: mov        byte ptr [esi + 0x28], 1
425d90: mov        dword ptr [esi + 0x5e8], 0xb
425d9a: mov        dword ptr [esp], eax
425d9d: call       0x44c6f4
425da2: mov        dword ptr [esi + 0x1f0], eax
425da8: mov        ecx, dword ptr [esi + 0x1c]
425dab: mov        dword ptr [esi + 0x200], ecx
425db1: mov        edx, dword ptr [esi + 0x2c]
425db4: mov        dword ptr [esi + 0x204], edx
425dba: inc        ecx
425dbb: mov        dword ptr [esp + 8], ecx
425dbf: mov        ecx, dword ptr [esi + 0x18]
425dc2: mov        dword ptr [esp + 4], ecx
425dc6: mov        dword ptr [esp], eax
425dc9: call       0x485720
425dce: mov        dword ptr [esi + 0x5e8], 0xc
425dd8: lea        eax, [esi + 0x54c]
425dde: mov        dword ptr [esp], eax
425de1: lea        ecx, [esi + 0x208]
425de7: call       0x402b50
425dec: sub        esp, 4
425def: mov        dword ptr [esi + 0x220], 0
425df9: lea        eax, [esi + 0x224]
425dff: mov        dword ptr [esi + 0x54], eax
425e02: mov        byte ptr [esi + 0x28], 1
425e06: mov        dword ptr [esi + 0x5e8], 0xb
425e10: mov        dword ptr [esp], 0x4bc262
425e17: lea        ecx, [esi + 0x3c8]
425e1d: call       0x4049e0
425e22: sub        esp, 4
425e25: xorps      xmm0, xmm0
425e28: lea        eax, [esi + 0x224]
425e2e: movsd      qword ptr [eax + 0x10], xmm0
425e33: xorps      xmm0, xmm0
425e36: movups     xmmword ptr [eax], xmm0
425e39: cmp        dword ptr [esi + 0x3dc], 0x10
425e40: lea        ecx, [esi + 0x3c8]
425e46: jb         0x425e4e
425e48: mov        ecx, dword ptr [esi + 0x3c8]
425e4e: mov        edx, dword ptr [esi + 0x3d8]
425e54: test       edx, edx
425e56: mov        eax, dword ptr [esi + 0x38]
425e59: js         0x4278c0
425e5f: cmp        edx, 0xf
425e62: ja         0x425e90
425e64: mov        dword ptr [esi + 0x234], edx
425e6a: mov        dword ptr [esi + 0x238], 0xf
425e74: movups     xmm0, xmmword ptr [ecx]
425e77: lea        ecx, [esi + 0x224]
425e7d: movups     xmmword ptr [ecx], xmm0
425e80: jmp        0x425f41
425e85: nop        word ptr cs:[eax + eax]
425e90: mov        dword ptr [esi + 0x18], ecx
425e93: mov        dword ptr [esi + 0x1c], edx
425e96: mov        eax, edx
425e98: or         eax, 0xf
425e9b: cmp        eax, 0x17
425e9e: mov        ecx, 0x16
425ea3: cmovae     ecx, eax
425ea6: cmp        eax, 0xfff
425eab: mov        dword ptr [esi + 0x2c], ecx
425eae: jb         0x425ef0
425eb0: lea        eax, [ecx + 0x24]
425eb3: lea        ecx, [esi + 0x224]
425eb9: mov        dword ptr [esi + 0x50], ecx
425ebc: mov        byte ptr [esi + 0x27], 1
425ec0: mov        dword ptr [esi + 0x5e8], 0xd
425eca: mov        dword ptr [esp], eax
425ecd: call       0x44c6f4
425ed2: mov        ecx, eax
425ed4: test       eax, eax
425ed6: je         0x4276b6
... (557 more instructions in this function)
```

## Function #25 @ `0x418a30` — 1034 insns, 4023 B

```asm
418a30: push       ebp
418a31: mov        ebp, esp
418a33: push       esi
418a34: sub        esp, 0x60
418a37: mov        esi, ecx
418a39: mov        eax, dword ptr [0x4d2340]
418a3e: xor        eax, ebp
418a40: mov        dword ptr [ebp - 8], eax
418a43: mov        byte ptr [ebp - 0xc], 0
418a47: mov        dword ptr [ebp - 0x10], 0x65736f6c
418a4e: mov        dword ptr [ebp - 0x14], 0x43747645
418a55: mov        byte ptr [ebp - 0x18], 0
418a59: mov        dword ptr [ebp - 0x1c], 0x79726575
418a60: mov        dword ptr [ebp - 0x20], 0x51747645
418a67: mov        dword ptr [ebp - 0x24], 0x747865
418a6e: mov        dword ptr [ebp - 0x28], 0x4e747645
418a75: mov        word ptr [ebp - 0x2c], 0x72
418a7b: mov        dword ptr [ebp - 0x30], 0x65646e65
418a82: mov        dword ptr [ebp - 0x34], 0x52747645
418a89: movsd      xmm0, qword ptr [0x4b1337]
418a91: movsd      qword ptr [ebp - 0x3d], xmm0
418a96: movups     xmm0, xmmword ptr [0x4b1328]
418a9d: movups     xmmword ptr [ebp - 0x4c], xmm0
418aa1: movsd      xmm0, qword ptr [0x4b1350]
418aa9: movsd      qword ptr [ebp - 0x54], xmm0
418aae: movups     xmm0, xmmword ptr [0x4b1340]
418ab5: movups     xmmword ptr [ebp - 0x64], xmm0
418ab9: lea        eax, [ebp - 0x64]
418abc: push       eax
418abd: call       dword ptr [0x4cc0b8]  ; KERNEL32.dll!LoadLibraryW
418ac3: mov        dword ptr [esi + 4], eax
418ac6: test       eax, eax
418ac8: je         0x418b2f
418aca: lea        ecx, [ebp - 0x14]
418acd: push       ecx
418ace: push       eax
418acf: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
418ad5: mov        dword ptr [esi + 8], eax
418ad8: test       eax, eax
418ada: je         0x418b2f
418adc: lea        eax, [ebp - 0x28]
418adf: push       eax
418ae0: push       dword ptr [esi + 4]
418ae3: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
418ae9: mov        dword ptr [esi + 0xc], eax
418aec: test       eax, eax
418aee: je         0x418b2f
418af0: lea        eax, [ebp - 0x20]
418af3: push       eax
418af4: push       dword ptr [esi + 4]
418af7: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
418afd: mov        dword ptr [esi + 0x10], eax
418b00: test       eax, eax
418b02: je         0x418b2f
418b04: lea        eax, [ebp - 0x34]
418b07: push       eax
418b08: push       dword ptr [esi + 4]
418b0b: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
418b11: mov        dword ptr [esi + 0x14], eax
418b14: test       eax, eax
418b16: je         0x418b2f
418b18: lea        eax, [ebp - 0x4c]
418b1b: push       eax
418b1c: push       dword ptr [esi + 4]
418b1f: call       dword ptr [0x4cc028]  ; KERNEL32.dll!GetProcAddress
418b25: mov        dword ptr [esi + 0x18], eax
418b28: test       eax, eax
418b2a: setne      al
418b2d: jmp        0x418b31
418b2f: xor        eax, eax
418b31: mov        ecx, dword ptr [ebp - 8]
418b34: xor        ecx, ebp
418b36: mov        edx, dword ptr [0x4d2340]
418b3c: cmp        edx, ecx
418b3e: jne        0x418b46
418b40: add        esp, 0x60
418b43: pop        esi
418b44: pop        ebp
418b45: ret        
418b46: mov        ecx, dword ptr [ebp - 8]
418b49: xor        ecx, ebp
418b4b: call       0x44c771
418b50: push       ebp
418b51: mov        ebp, esp
418b53: push       ebx
418b54: push       edi
418b55: push       esi
418b56: sub        esp, 0x1a8
418b5c: mov        dword ptr [ebp - 0x88], ecx
418b62: mov        dword ptr [ebp - 0x1c], esp
418b65: mov        dword ptr [ebp - 0x10], 0xffffffff
418b6c: lea        eax, [ebp - 0x18]
418b6f: mov        dword ptr [ebp - 0x14], 0x41a3b0
418b76: mov        ecx, dword ptr fs:[0]
418b7d: mov        dword ptr [ebp - 0x18], ecx
418b80: mov        dword ptr fs:[0], eax
418b86: lea        esi, [ebp - 0x1a0]
418b8c: mov        dword ptr [esp], esi
418b8f: mov        dword ptr [esp + 8], 0x94
418b97: mov        dword ptr [esp + 4], 0x4b1358
418b9f: call       0x485720
418ba4: xorps      xmm0, xmm0
418ba7: movsd      qword ptr [ebp - 0x90], xmm0
418baf: xorps      xmm0, xmm0
418bb2: movups     xmmword ptr [ebp - 0xa0], xmm0
418bb9: mov        dword ptr [esp], esi
418bbc: call       0x49d3e0
418bc1: mov        dword ptr [esp + 4], eax
418bc5: mov        dword ptr [esp], esi
418bc8: lea        ecx, [ebp - 0xa0]
418bce: mov        dword ptr [ebp - 0x84], ecx
418bd4: call       0x405940
418bd9: sub        esp, 8
418bdc: xorps      xmm0, xmm0
418bdf: movsd      qword ptr [ebp - 0xfc], xmm0
418be7: xorps      xmm0, xmm0
418bea: movups     xmmword ptr [ebp - 0x10c], xmm0
418bf1: mov        dword ptr [ebp - 0x10], 0
418bf8: mov        dword ptr [esp + 4], 5
418c00: mov        dword ptr [esp], 0x4bd15c
418c07: lea        ecx, [ebp - 0x10c]
418c0d: call       0x405940
418c12: sub        esp, 8
418c15: mov        eax, dword ptr [ebp + 0xc]
418c18: mov        dword ptr [ebp - 0x10], 0xb
418c1f: mov        dword ptr [esp + 8], eax
418c23: lea        eax, [ebp - 0x10c]
418c29: mov        dword ptr [esp + 4], eax
418c2d: lea        eax, [ebp - 0xa0]
418c33: mov        dword ptr [esp], eax
418c36: call       0x4150c0
418c3b: mov        eax, dword ptr [ebp - 0xf8]
418c41: cmp        eax, 8
418c44: jb         0x418c81
418c46: mov        ecx, dword ptr [ebp - 0x10c]
418c4c: lea        esi, [eax*2 + 2]
418c53: cmp        esi, 0x1000
418c59: jb         0x418c75
418c5b: mov        edx, dword ptr [ecx - 4]
418c5e: add        ecx, -4
418c61: sub        ecx, edx
418c63: cmp        ecx, 0x20
418c66: jae        0x419852
418c6c: add        eax, eax
418c6e: add        eax, 0x25
418c71: mov        esi, eax
418c73: mov        ecx, edx
418c75: mov        dword ptr [esp + 4], esi
418c79: mov        dword ptr [esp], ecx
418c7c: call       0x44c724
418c81: movups     xmm0, xmmword ptr [0x4b1448]
418c88: movups     xmmword ptr [ebp - 0xb0], xmm0
418c8f: movups     xmm0, xmmword ptr [0x4b143c]
418c96: movups     xmmword ptr [ebp - 0xbc], xmm0
418c9d: movups     xmm0, xmmword ptr [0x4b142c]
418ca4: movups     xmmword ptr [ebp - 0xcc], xmm0
418cab: movups     xmm0, xmmword ptr [0x4b141c]
418cb2: movups     xmmword ptr [ebp - 0xdc], xmm0
418cb9: movups     xmm0, xmmword ptr [0x4b140c]
418cc0: movups     xmmword ptr [ebp - 0xec], xmm0
418cc7: movups     xmm0, xmmword ptr [0x4b13fc]
418cce: movups     xmmword ptr [ebp - 0xfc], xmm0
418cd5: movups     xmm0, xmmword ptr [0x4b13ec]
418cdc: movups     xmmword ptr [ebp - 0x10c], xmm0
418ce3: xorps      xmm0, xmm0
418ce6: movups     xmmword ptr [ebp - 0x68], xmm0
418cea: xorps      xmm0, xmm0
418ced: movsd      qword ptr [ebp - 0x58], xmm0
418cf2: lea        esi, [ebp - 0x10c]
418cf8: mov        dword ptr [esp], esi
418cfb: call       0x49d3e0
418d00: mov        dword ptr [ebp - 0x10], 0
418d07: mov        dword ptr [esp + 4], eax
418d0b: mov        dword ptr [esp], esi
418d0e: lea        ecx, [ebp - 0x68]
418d11: call       0x405940
418d16: sub        esp, 8
418d19: mov        ecx, dword ptr [ebp + 0xc]
418d1c: mov        eax, dword ptr [ecx + 0x70]
418d1f: cmp        dword ptr [ecx + 0x74], 8
418d23: jb         0x418d2a
418d25: mov        ecx, dword ptr [ecx + 0x60]
418d28: jmp        0x418d2d
418d2a: add        ecx, 0x60
418d2d: mov        edx, dword ptr [ebp - 0x58]
418d30: mov        edi, dword ptr [ebp - 0x54]
418d33: mov        esi, edi
418d35: sub        esi, edx
418d37: cmp        eax, esi
418d39: jbe        0x418ddc
418d3f: mov        dword ptr [ebp - 0x10], 1
418d46: movzx      edx, byte ptr [ebp - 0x10c]
418d4d: mov        byte ptr [esp + 4], dl
418d51: mov        dword ptr [esp + 0xc], eax
418d55: mov        dword ptr [esp + 8], ecx
418d59: mov        dword ptr [esp], eax
418d5c: lea        ecx, [ebp - 0x68]
418d5f: call       0x40cd10
418d64: sub        esp, 0x10
418d67: mov        eax, dword ptr [ebp - 0x58]
418d6a: mov        ecx, dword ptr [ebp - 0x54]
418d6d: cmp        ecx, eax
418d6f: jne        0x418e16
418d75: mov        dword ptr [ebp - 0x10], 1
418d7c: movzx      eax, byte ptr [ebp - 0x10c]
418d83: mov        byte ptr [esp + 4], al
418d87: mov        dword ptr [esp + 0xc], 1
418d8f: mov        dword ptr [esp + 8], 0x4be0e2
418d97: mov        dword ptr [esp], 1
418d9e: lea        ecx, [ebp - 0x68]
418da1: call       0x40cd10
418da6: sub        esp, 0x10
418da9: mov        eax, dword ptr [ebp + 0xc]
418dac: cmp        dword ptr [eax + 0x28], 0
418db0: lea        esi, [ebp - 0x10c]
418db6: jne        0x418e49
418dbc: cmp        dword ptr [eax + 0x40], 0
418dc0: jne        0x41915b
418dc6: cmp        dword ptr [eax + 0x58], 0
418dca: mov        dword ptr [ebp - 0x10], 1
418dd1: jne        0x419480
418dd7: jmp        0x419696
418ddc: lea        esi, [edx + eax]
418ddf: mov        dword ptr [ebp - 0x58], esi
418de2: cmp        edi, 8
418de5: lea        edi, [ebp - 0x68]
418de8: jb         0x418ded
418dea: mov        edi, dword ptr [ebp - 0x68]
418ded: lea        edx, [edi + edx*2]
418df0: add        eax, eax
418df2: mov        dword ptr [esp + 8], eax
418df6: mov        dword ptr [esp + 4], ecx
418dfa: mov        dword ptr [esp], edx
418dfd: call       0x485720
418e02: mov        word ptr [edi + esi*2], 0
418e08: mov        eax, dword ptr [ebp - 0x58]
418e0b: mov        ecx, dword ptr [ebp - 0x54]
418e0e: cmp        ecx, eax
418e10: je         0x418d75
418e16: lea        edx, [eax + 1]
418e19: mov        dword ptr [ebp - 0x58], edx
418e1c: cmp        ecx, 8
418e1f: jb         0x418e26
418e21: mov        ecx, dword ptr [ebp - 0x68]
418e24: jmp        0x418e29
418e26: lea        ecx, [ebp - 0x68]
418e29: mov        word ptr [ecx + eax*2], 0x5d
418e2f: mov        word ptr [ecx + eax*2 + 2], 0
418e36: mov        eax, dword ptr [ebp + 0xc]
418e39: cmp        dword ptr [eax + 0x28], 0
418e3d: lea        esi, [ebp - 0x10c]
418e43: je         0x418dbc
418e49: movsd      xmm0, qword ptr [0x4b1496]
418e51: movsd      qword ptr [ebp - 0xce], xmm0
418e59: movups     xmm0, xmmword ptr [0x4b1488]
418e60: movups     xmmword ptr [ebp - 0xdc], xmm0
418e67: movups     xmm0, xmmword ptr [0x4b1478]
418e6e: movups     xmmword ptr [ebp - 0xec], xmm0
418e75: movups     xmm0, xmmword ptr [0x4b1468]
418e7c: movups     xmmword ptr [ebp - 0xfc], xmm0
418e83: movups     xmm0, xmmword ptr [0x4b1458]
418e8a: movups     xmmword ptr [ebp - 0x10c], xmm0
418e91: xorps      xmm0, xmm0
418e94: movups     xmmword ptr [ebp - 0x80], xmm0
418e98: xorps      xmm0, xmm0
418e9b: movsd      qword ptr [ebp - 0x70], xmm0
418ea0: mov        dword ptr [esp], esi
418ea3: call       0x49d3e0
418ea8: mov        dword ptr [ebp - 0x10], 1
418eaf: mov        dword ptr [esp + 4], eax
418eb3: mov        dword ptr [esp], esi
418eb6: lea        ecx, [ebp - 0x80]
418eb9: call       0x405940
418ebe: sub        esp, 8
418ec1: mov        ecx, dword ptr [ebp + 0xc]
418ec4: mov        eax, dword ptr [ecx + 0x28]
418ec7: cmp        dword ptr [ecx + 0x2c], 8
418ecb: jb         0x418ed2
418ecd: mov        ecx, dword ptr [ecx + 0x18]
418ed0: jmp        0x418ed5
418ed2: add        ecx, 0x18
418ed5: mov        edx, dword ptr [ebp - 0x70]
418ed8: mov        ebx, dword ptr [ebp - 0x6c]
418edb: mov        esi, ebx
418edd: sub        esi, edx
418edf: cmp        eax, esi
418ee1: jbe        0x418f0a
418ee3: mov        dword ptr [ebp - 0x10], 7
418eea: movzx      edx, byte ptr [ebp - 0x50]
418eee: mov        byte ptr [esp + 4], dl
418ef2: mov        dword ptr [esp + 0xc], eax
418ef6: mov        dword ptr [esp + 8], ecx
418efa: mov        dword ptr [esp], eax
418efd: lea        ecx, [ebp - 0x80]
418f00: call       0x40cd10
418f05: sub        esp, 0x10
418f08: jmp        0x418f39
418f0a: lea        esi, [edx + eax]
418f0d: mov        dword ptr [ebp - 0x70], esi
418f10: lea        edi, [ebp - 0x80]
418f13: cmp        ebx, 8
418f16: jb         0x418f1b
418f18: mov        edi, dword ptr [ebp - 0x80]
418f1b: lea        edx, [edi + edx*2]
418f1e: add        eax, eax
418f20: mov        dword ptr [esp + 8], eax
418f24: mov        dword ptr [esp + 4], ecx
418f28: mov        dword ptr [esp], edx
418f2b: call       0x485720
418f30: mov        word ptr [edi + esi*2], 0
418f36: lea        eax, [ebp - 0x80]
418f39: movsd      xmm0, qword ptr [eax + 0x10]
418f3e: movsd      qword ptr [ebp - 0x28], xmm0
418f43: movups     xmm0, xmmword ptr [eax]
418f46: movups     xmmword ptr [ebp - 0x38], xmm0
418f4a: mov        dword ptr [eax + 0x10], 0
418f51: mov        dword ptr [eax + 0x14], 7
418f58: mov        word ptr [eax], 0
418f5d: mov        ecx, dword ptr [ebp - 0x28]
418f60: mov        edx, dword ptr [ebp - 0x24]
418f63: mov        eax, edx
418f65: sub        eax, ecx
418f67: cmp        eax, 2
418f6a: jae        0x418f9f
418f6c: mov        dword ptr [ebp - 0x10], 8
418f73: movzx      eax, byte ptr [ebp - 0x50]
418f77: mov        byte ptr [esp + 4], al
418f7b: mov        dword ptr [esp + 0xc], 2
418f83: mov        dword ptr [esp + 8], 0x4be0e0
418f8b: mov        dword ptr [esp], 2
418f92: lea        ecx, [ebp - 0x38]
418f95: call       0x40cd10
418f9a: sub        esp, 0x10
418f9d: jmp        0x418fc0
418f9f: lea        eax, [ecx + 2]
418fa2: mov        dword ptr [ebp - 0x28], eax
418fa5: lea        eax, [ebp - 0x38]
418fa8: mov        esi, eax
418faa: cmp        edx, 8
418fad: jb         0x418fb2
418faf: mov        esi, dword ptr [ebp - 0x38]
418fb2: mov        dword ptr [esi + ecx*2], 0x5d0027
418fb9: mov        word ptr [esi + ecx*2 + 4], 0
418fc0: movsd      xmm0, qword ptr [eax + 0x10]
418fc5: movsd      qword ptr [ebp - 0x40], xmm0
418fca: movups     xmm0, xmmword ptr [eax]
418fcd: movups     xmmword ptr [ebp - 0x50], xmm0
418fd1: mov        dword ptr [eax + 0x10], 0
418fd8: mov        dword ptr [eax + 0x14], 7
418fdf: mov        word ptr [eax], 0
418fe4: mov        eax, dword ptr [ebp - 0x40]
418fe7: cmp        dword ptr [ebp - 0x3c], 8
418feb: jb         0x418ff2
418fed: mov        ecx, dword ptr [ebp - 0x50]
418ff0: jmp        0x418ff5
418ff2: lea        ecx, [ebp - 0x50]
418ff5: mov        edx, dword ptr [ebp - 0x58]
418ff8: mov        edi, dword ptr [ebp - 0x54]
418ffb: mov        esi, edi
418ffd: sub        esi, edx
418fff: cmp        eax, esi
419001: jbe        0x419032
419003: mov        dword ptr [ebp - 0x10], 9
41900a: movzx      edx, byte ptr [ebp - 0x20]
41900e: mov        byte ptr [esp + 4], dl
419012: mov        dword ptr [esp + 0xc], eax
419016: mov        dword ptr [esp + 8], ecx
41901a: mov        dword ptr [esp], eax
41901d: lea        ecx, [ebp - 0x68]
419020: call       0x40cd10
419025: sub        esp, 0x10
419028: mov        eax, dword ptr [ebp - 0x3c]
41902b: cmp        eax, 8
41902e: jae        0x419068
419030: jmp        0x4190a0
419032: lea        esi, [edx + eax]
419035: mov        dword ptr [ebp - 0x58], esi
419038: cmp        edi, 8
41903b: jb         0x419042
41903d: mov        edi, dword ptr [ebp - 0x68]
419040: jmp        0x419045
419042: lea        edi, [ebp - 0x68]
419045: lea        edx, [edi + edx*2]
419048: add        eax, eax
41904a: mov        dword ptr [esp + 8], eax
41904e: mov        dword ptr [esp + 4], ecx
419052: mov        dword ptr [esp], edx
419055: call       0x485720
41905a: mov        word ptr [edi + esi*2], 0
419060: mov        eax, dword ptr [ebp - 0x3c]
419063: cmp        eax, 8
419066: jb         0x4190a0
419068: mov        ecx, dword ptr [ebp - 0x50]
41906b: lea        esi, [eax*2 + 2]
419072: cmp        esi, 0x1000
419078: jb         0x419094
41907a: mov        edx, dword ptr [ecx - 4]
41907d: add        ecx, -4
419080: sub        ecx, edx
419082: cmp        ecx, 0x20
419085: jae        0x419852
41908b: add        eax, eax
41908d: add        eax, 0x25
419090: mov        esi, eax
419092: mov        ecx, edx
419094: mov        dword ptr [esp + 4], esi
419098: mov        dword ptr [esp], ecx
41909b: call       0x44c724
4190a0: mov        dword ptr [ebp - 0x40], 0
4190a7: mov        dword ptr [ebp - 0x3c], 7
4190ae: mov        word ptr [ebp - 0x50], 0
4190b4: mov        eax, dword ptr [ebp - 0x24]
4190b7: cmp        eax, 8
4190ba: jb         0x4190f4
4190bc: mov        ecx, dword ptr [ebp - 0x38]
4190bf: lea        esi, [eax*2 + 2]
4190c6: cmp        esi, 0x1000
4190cc: jb         0x4190e8
4190ce: mov        edx, dword ptr [ecx - 4]
4190d1: add        ecx, -4
4190d4: sub        ecx, edx
4190d6: cmp        ecx, 0x20
4190d9: jae        0x419852
4190df: add        eax, eax
4190e1: add        eax, 0x25
4190e4: mov        esi, eax
4190e6: mov        ecx, edx
4190e8: mov        dword ptr [esp + 4], esi
4190ec: mov        dword ptr [esp], ecx
4190ef: call       0x44c724
4190f4: mov        dword ptr [ebp - 0x28], 0
4190fb: mov        dword ptr [ebp - 0x24], 7
419102: mov        word ptr [ebp - 0x38], 0
419108: mov        eax, dword ptr [ebp - 0x6c]
41910b: cmp        eax, 8
41910e: jb         0x419148
419110: mov        ecx, dword ptr [ebp - 0x80]
419113: lea        esi, [eax*2 + 2]
41911a: cmp        esi, 0x1000
419120: jb         0x41913c
419122: mov        edx, dword ptr [ecx - 4]
419125: add        ecx, -4
419128: sub        ecx, edx
41912a: cmp        ecx, 0x20
41912d: jae        0x419852
419133: add        eax, eax
419135: add        eax, 0x25
419138: mov        esi, eax
41913a: mov        ecx, edx
41913c: mov        dword ptr [esp + 4], esi
419140: mov        dword ptr [esp], ecx
419143: call       0x44c724
419148: mov        eax, dword ptr [ebp + 0xc]
41914b: lea        esi, [ebp - 0x10c]
419151: cmp        dword ptr [eax + 0x40], 0
419155: je         0x418dc6
41915b: movups     xmm0, xmmword ptr [0x4b14ea]
419162: movups     xmmword ptr [ebp - 0xc0], xmm0
419169: movups     xmm0, xmmword ptr [0x4b14de]
419170: movups     xmmword ptr [ebp - 0xcc], xmm0
419177: movups     xmm0, xmmword ptr [0x4b14ce]
41917e: movups     xmmword ptr [ebp - 0xdc], xmm0
419185: movups     xmm0, xmmword ptr [0x4b14be]
41918c: movups     xmmword ptr [ebp - 0xec], xmm0
419193: movups     xmm0, xmmword ptr [0x4b14ae]
41919a: movups     xmmword ptr [ebp - 0xfc], xmm0
4191a1: movups     xmm0, xmmword ptr [0x4b149e]
4191a8: movups     xmmword ptr [ebp - 0x10c], xmm0
4191af: xorps      xmm0, xmm0
4191b2: movups     xmmword ptr [ebp - 0x80], xmm0
4191b6: xorps      xmm0, xmm0
4191b9: movsd      qword ptr [ebp - 0x70], xmm0
4191be: mov        dword ptr [esp], esi
4191c1: call       0x49d3e0
4191c6: mov        dword ptr [ebp - 0x10], 1
4191cd: mov        dword ptr [esp + 4], eax
4191d1: mov        dword ptr [esp], esi
4191d4: lea        ecx, [ebp - 0x80]
4191d7: call       0x405940
4191dc: sub        esp, 8
4191df: mov        ecx, dword ptr [ebp + 0xc]
4191e2: mov        eax, dword ptr [ecx + 0x40]
4191e5: cmp        dword ptr [ecx + 0x44], 8
4191e9: jb         0x4191f0
4191eb: mov        ecx, dword ptr [ecx + 0x30]
4191ee: jmp        0x4191f3
4191f0: add        ecx, 0x30
4191f3: mov        edx, dword ptr [ebp - 0x70]
4191f6: mov        ebx, dword ptr [ebp - 0x6c]
4191f9: mov        esi, ebx
4191fb: sub        esi, edx
4191fd: cmp        eax, esi
4191ff: jbe        0x419228
419201: mov        dword ptr [ebp - 0x10], 4
419208: movzx      edx, byte ptr [ebp - 0x50]
41920c: mov        byte ptr [esp + 4], dl
419210: mov        dword ptr [esp + 0xc], eax
419214: mov        dword ptr [esp + 8], ecx
419218: mov        dword ptr [esp], eax
41921b: lea        ecx, [ebp - 0x80]
... (534 more instructions in this function)
```

## Function #26 @ `0x4abd50` — 975 insns, 2765 B

```asm
4abd50: mov        edi, edi
4abd52: push       ebp
4abd53: mov        ebp, esp
4abd55: cmp        dword ptr [ebp + 8], 0
4abd59: je         0x4abd6a
4abd5b: cmp        dword ptr [ebp + 0xc], 0
4abd5f: je         0x4abd6a
4abd61: cmp        dword ptr [ebp + 0x10], 0x7fffffff
4abd68: jbe        0x4abd7a
4abd6a: call       0x49499c
4abd6f: mov        dword ptr [eax], 0x16
4abd75: call       0x495eea
4abd7a: mov        eax, 0x7fffffff
4abd7f: pop        ebp
4abd80: ret        
4abd81: mov        edi, edi
4abd83: push       ebp
4abd84: mov        ebp, esp
4abd86: push       1
4abd88: push       dword ptr [ebp + 8]
4abd8b: push       dword ptr [ebp + 0x18]
4abd8e: push       dword ptr [ebp + 0x14]
4abd91: push       dword ptr [ebp + 0x10]
4abd94: push       dword ptr [ebp + 0xc]
4abd97: call       0x4ac235
4abd9c: add        esp, 0x18
4abd9f: pop        ebp
4abda0: ret        
4abda1: mov        edi, edi
4abda3: push       ebp
4abda4: mov        ebp, esp
4abda6: push       1
4abda8: push       dword ptr [ebp + 8]
4abdab: push       dword ptr [ebp + 0x18]
4abdae: push       dword ptr [ebp + 0x14]
4abdb1: push       dword ptr [ebp + 0x10]
4abdb4: push       dword ptr [ebp + 0xc]
4abdb7: call       0x4ac15a
4abdbc: add        esp, 0x18
4abdbf: pop        ebp
4abdc0: ret        
4abdc1: mov        edi, edi
4abdc3: push       ebp
4abdc4: mov        ebp, esp
4abdc6: sub        esp, 0x18
4abdc9: xor        eax, eax
4abdcb: push       esi
4abdcc: mov        dword ptr [ebp - 0x18], eax
4abdcf: mov        dword ptr [ebp - 0x14], eax
4abdd2: mov        dword ptr [ebp - 0x10], eax
4abdd5: mov        dword ptr [ebp - 0xc], eax
4abdd8: mov        dword ptr [ebp - 8], eax
4abddb: mov        byte ptr [ebp - 4], al
4abdde: call       0x492484
4abde3: push       eax
4abde4: lea        eax, [ebp - 0x18]
4abde7: push       eax
4abde8: push       dword ptr [ebp + 0x10]
4abdeb: call       0x4867be
4abdf0: add        esp, 0xc
4abdf3: test       eax, eax
4abdf5: je         0x4abdfc
4abdf7: or         esi, 0xffffffff
4abdfa: jmp        0x4abe1b
4abdfc: push       dword ptr [ebp + 0x20]
4abdff: push       dword ptr [ebp + 0x1c]
4abe02: push       dword ptr [ebp + 0x18]
4abe05: push       dword ptr [ebp + 0x14]
4abe08: push       dword ptr [ebp - 0x10]
4abe0b: push       dword ptr [ebp + 0xc]
4abe0e: push       dword ptr [ebp + 8]
4abe11: call       0x4abe2f
4abe16: add        esp, 0x1c
4abe19: mov        esi, eax
4abe1b: cmp        byte ptr [ebp - 4], 0
4abe1f: je         0x4abe2a
4abe21: push       dword ptr [ebp - 0x10]
4abe24: call       0x49ec90
4abe29: pop        ecx
4abe2a: mov        eax, esi
4abe2c: pop        esi
4abe2d: leave      
4abe2e: ret        
4abe2f: mov        edi, edi
4abe31: push       ebp
4abe32: mov        ebp, esp
4abe34: sub        esp, 0x48
4abe37: push       ebx
4abe38: push       esi
4abe39: push       edi
4abe3a: push       dword ptr [ebp + 0x1c]
4abe3d: lea        eax, [ebp - 0x48]
4abe40: push       dword ptr [ebp + 0x18]
4abe43: push       dword ptr [ebp + 0x14]
4abe46: push       eax
4abe47: call       0x4ac3a5
4abe4c: add        esp, 0x10
4abe4f: lea        edi, [ebp - 0x30]
4abe52: mov        esi, eax
4abe54: push       6
4abe56: pop        ecx
4abe57: rep movsd  dword ptr es:[edi], dword ptr [esi]
4abe59: or         esi, 0xffffffff
4abe5c: cmp        dword ptr [ebp - 0x24], esi
4abe5f: jne        0x4abe7a
4abe61: call       0x4949b1
4abe66: and        dword ptr [eax], 0
4abe69: mov        eax, dword ptr [ebp + 0xc]
4abe6c: mov        dword ptr [eax], esi
4abe6e: call       0x49499c
4abe73: mov        eax, dword ptr [eax]
4abe75: jmp        0x4ac155
4abe7a: call       0x4a7bcd
4abe7f: mov        ebx, dword ptr [ebp + 0xc]
4abe82: mov        dword ptr [ebx], eax
4abe84: cmp        eax, esi
4abe86: jne        0x4abe9f
4abe88: call       0x4949b1
4abe8d: and        dword ptr [eax], 0
4abe90: mov        dword ptr [ebx], esi
4abe92: call       0x49499c
4abe97: mov        dword ptr [eax], 0x18
4abe9d: jmp        0x4abe6e
4abe9f: mov        eax, dword ptr [ebp + 8]
4abea2: lea        esi, [ebp - 0x30]
4abea5: and        dword ptr [ebp - 0x14], 0
4abea9: xor        ecx, ecx
4abeab: inc        ecx
4abeac: mov        dword ptr [ebp - 0x18], 0xc
4abeb3: sub        esp, 0x18
4abeb6: mov        dword ptr [eax], ecx
4abeb8: mov        eax, dword ptr [ebp + 0x14]
4abebb: shr        eax, 7
4abebe: not        eax
4abec0: and        eax, ecx
4abec2: push       6
4abec4: pop        ecx
4abec5: mov        dword ptr [ebp - 0x10], eax
4abec8: mov        edi, esp
4abeca: lea        eax, [ebp - 0x18]
4abecd: push       eax
4abece: push       dword ptr [ebp + 0x10]
4abed1: rep movsd  dword ptr es:[edi], dword ptr [esi]
4abed3: call       0x4ac310
4abed8: mov        edi, eax
4abeda: add        esp, 0x20
4abedd: mov        dword ptr [ebp - 8], edi
4abee0: mov        edx, 0xc0000000
4abee5: cmp        edi, -1
4abee8: jne        0x4abf55
4abeea: mov        ecx, dword ptr [ebp - 0x2c]
4abeed: mov        eax, ecx
4abeef: and        eax, edx
4abef1: cmp        eax, edx
4abef3: jne        0x4abf2a
4abef5: test       byte ptr [ebp + 0x14], 1
4abef9: je         0x4abf2a
4abefb: sub        esp, 0x18
4abefe: lea        eax, [ebp - 0x18]
4abf01: and        ecx, 0x7fffffff
4abf07: lea        esi, [ebp - 0x30]
4abf0a: mov        dword ptr [ebp - 0x2c], ecx
4abf0d: push       6
4abf0f: pop        ecx
4abf10: mov        edi, esp
4abf12: push       eax
4abf13: push       dword ptr [ebp + 0x10]
4abf16: rep movsd  dword ptr es:[edi], dword ptr [esi]
4abf18: call       0x4ac310
4abf1d: mov        edi, eax
4abf1f: add        esp, 0x20
4abf22: mov        dword ptr [ebp - 8], edi
4abf25: cmp        edi, -1
4abf28: jne        0x4abf55
4abf2a: mov        ecx, dword ptr [ebx]
4abf2c: mov        eax, ecx
4abf2e: and        ecx, 0x3f
4abf31: sar        eax, 6
4abf34: imul       ecx, ecx, 0x38
4abf37: mov        eax, dword ptr [eax*4 + 0x4d5660]
4abf3e: and        byte ptr [eax + ecx + 0x28], 0xfe
4abf43: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4abf49: push       eax
4abf4a: call       0x4949c6
4abf4f: pop        ecx
4abf50: jmp        0x4abe6e
4abf55: push       edi
4abf56: call       dword ptr [0x4cc000]  ; KERNEL32.dll!GetFileType
4abf5c: test       eax, eax
4abf5e: jne        0x4abfa7
4abf60: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4abf66: mov        esi, eax
4abf68: push       esi
4abf69: call       0x4949c6
4abf6e: pop        ecx
4abf6f: mov        ecx, dword ptr [ebx]
4abf71: mov        eax, ecx
4abf73: and        ecx, 0x3f
4abf76: sar        eax, 6
4abf79: imul       ecx, ecx, 0x38
4abf7c: push       edi
4abf7d: mov        eax, dword ptr [eax*4 + 0x4d5660]
4abf84: and        byte ptr [eax + ecx + 0x28], 0xfe
4abf89: call       dword ptr [0x4cbf30]  ; KERNEL32.dll!CloseHandle
4abf8f: test       esi, esi
4abf91: jne        0x4abe6e
4abf97: call       0x49499c
4abf9c: mov        dword ptr [eax], 0xd
4abfa2: jmp        0x4abe6e
4abfa7: cmp        eax, 2
4abfaa: jne        0x4abfb3
4abfac: mov        al, byte ptr [ebp - 0x30]
4abfaf: or         al, 0x40
4abfb1: jmp        0x4abfbd
4abfb3: cmp        eax, 3
4abfb6: mov        al, byte ptr [ebp - 0x30]
4abfb9: jne        0x4abfbd
4abfbb: or         al, 8
4abfbd: push       edi
4abfbe: push       dword ptr [ebx]
4abfc0: mov        byte ptr [ebp - 1], al
4abfc3: call       0x4a7d71
4abfc8: mov        dl, byte ptr [ebp - 1]
4abfcb: pop        ecx
4abfcc: pop        ecx
4abfcd: mov        ecx, dword ptr [ebx]
4abfcf: or         dl, 1
4abfd2: mov        eax, ecx
4abfd4: mov        byte ptr [ebp - 0xc], dl
4abfd7: and        ecx, 0x3f
4abfda: sar        eax, 6
4abfdd: imul       ecx, ecx, 0x38
4abfe0: mov        byte ptr [ebp - 0x30], dl
4abfe3: mov        eax, dword ptr [eax*4 + 0x4d5660]
4abfea: mov        byte ptr [eax + ecx + 0x28], dl
4abfee: mov        ecx, dword ptr [ebx]
4abff0: mov        eax, ecx
4abff2: and        ecx, 0x3f
4abff5: sar        eax, 6
4abff8: imul       ecx, ecx, 0x38
4abffb: test       byte ptr [ebp + 0x14], 2
4abfff: mov        eax, dword ptr [eax*4 + 0x4d5660]
4ac006: mov        byte ptr [eax + ecx + 0x29], 0
4ac00b: je         0x4ac02a
4ac00d: push       dword ptr [ebx]
4ac00f: call       0x4ac51e
4ac014: mov        esi, eax
4ac016: pop        ecx
4ac017: test       esi, esi
4ac019: je         0x4ac02a
4ac01b: push       dword ptr [ebx]
4ac01d: call       0x4a8632
4ac022: pop        ecx
4ac023: mov        eax, esi
4ac025: jmp        0x4ac155
4ac02a: lea        eax, [ebp - 1]
4ac02d: mov        byte ptr [ebp - 1], 0
4ac031: push       eax
4ac032: push       dword ptr [ebp + 0x14]
4ac035: lea        esi, [ebp - 0x30]
4ac038: sub        esp, 0x18
4ac03b: push       6
4ac03d: pop        ecx
4ac03e: mov        edi, esp
4ac040: push       dword ptr [ebx]
4ac042: rep movsd  dword ptr es:[edi], dword ptr [esi]
4ac044: call       0x4ac5c8
4ac049: mov        edx, dword ptr [ebx]
4ac04b: mov        esi, eax
4ac04d: add        esp, 0x24
4ac050: test       esi, esi
4ac052: je         0x4ac057
4ac054: push       edx
4ac055: jmp        0x4ac01d
4ac057: mov        al, byte ptr [ebp - 1]
4ac05a: mov        ecx, edx
4ac05c: sar        ecx, 6
4ac05f: and        edx, 0x3f
4ac062: imul       edx, edx, 0x38
4ac065: mov        ecx, dword ptr [ecx*4 + 0x4d5660]
4ac06c: mov        byte ptr [ecx + edx + 0x29], al
4ac070: mov        ecx, dword ptr [ebx]
4ac072: mov        eax, ecx
4ac074: and        ecx, 0x3f
4ac077: sar        eax, 6
4ac07a: imul       esi, ecx, 0x38
4ac07d: mov        ecx, dword ptr [ebp + 0x14]
4ac080: shr        ecx, 0x10
4ac083: mov        edx, dword ptr [eax*4 + 0x4d5660]
4ac08a: xor        cl, byte ptr [edx + esi + 0x2d]
4ac08e: and        cl, 1
4ac091: xor        byte ptr [edx + esi + 0x2d], cl
4ac095: test       byte ptr [ebp - 0xc], 0x48
4ac099: jne        0x4ac0ba
4ac09b: test       byte ptr [ebp + 0x14], 8
4ac09f: je         0x4ac0ba
4ac0a1: mov        ecx, dword ptr [ebx]
4ac0a3: mov        eax, ecx
4ac0a5: and        ecx, 0x3f
4ac0a8: sar        eax, 6
4ac0ab: imul       ecx, ecx, 0x38
4ac0ae: mov        eax, dword ptr [eax*4 + 0x4d5660]
4ac0b5: or         byte ptr [eax + ecx + 0x28], 0x20
4ac0ba: mov        esi, dword ptr [ebp - 0x2c]
4ac0bd: mov        ecx, 0xc0000000
4ac0c2: mov        eax, esi
4ac0c4: and        eax, ecx
4ac0c6: cmp        eax, ecx
4ac0c8: jne        0x4ac153
4ac0ce: test       byte ptr [ebp + 0x14], 1
4ac0d2: je         0x4ac153
4ac0d4: push       dword ptr [ebp - 8]
4ac0d7: call       dword ptr [0x4cbf30]  ; KERNEL32.dll!CloseHandle
4ac0dd: sub        esp, 0x18
4ac0e0: lea        eax, [ebp - 0x18]
4ac0e3: and        esi, 0x7fffffff
4ac0e9: mov        dword ptr [ebp - 0x2c], esi
4ac0ec: lea        esi, [ebp - 0x30]
4ac0ef: push       6
4ac0f1: pop        ecx
4ac0f2: mov        edi, esp
4ac0f4: push       eax
4ac0f5: push       dword ptr [ebp + 0x10]
4ac0f8: rep movsd  dword ptr es:[edi], dword ptr [esi]
4ac0fa: call       0x4ac310
4ac0ff: mov        edx, eax
4ac101: add        esp, 0x20
4ac104: cmp        edx, -1
4ac107: jne        0x4ac13b
4ac109: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4ac10f: push       eax
4ac110: call       0x4949c6
4ac115: mov        ecx, dword ptr [ebx]
4ac117: mov        eax, ecx
4ac119: and        ecx, 0x3f
4ac11c: sar        eax, 6
4ac11f: imul       ecx, ecx, 0x38
4ac122: mov        eax, dword ptr [eax*4 + 0x4d5660]
4ac129: and        byte ptr [eax + ecx + 0x28], 0xfe
4ac12e: push       dword ptr [ebx]
4ac130: call       0x4a7ce0
4ac135: pop        ecx
4ac136: jmp        0x4abf4f
4ac13b: mov        ecx, dword ptr [ebx]
4ac13d: mov        eax, ecx
4ac13f: sar        eax, 6
4ac142: and        ecx, 0x3f
4ac145: imul       ecx, ecx, 0x38
4ac148: mov        eax, dword ptr [eax*4 + 0x4d5660]
4ac14f: mov        dword ptr [eax + ecx + 0x18], edx
4ac153: xor        eax, eax
4ac155: pop        edi
4ac156: pop        esi
4ac157: pop        ebx
4ac158: leave      
4ac159: ret        
4ac15a: push       0x10
4ac15c: push       0x4d10b8
4ac161: call       0x46a620
4ac166: mov        esi, dword ptr [ebp + 0x18]
4ac169: test       esi, esi
4ac16b: jne        0x4ac180
4ac16d: call       0x49499c
4ac172: push       0x16
4ac174: pop        esi
4ac175: mov        dword ptr [eax], esi
4ac177: call       0x495eea
4ac17c: mov        eax, esi
4ac17e: jmp        0x4ac1d9
4ac180: or         dword ptr [esi], 0xffffffff
4ac183: cmp        dword ptr [ebp + 8], 0
4ac187: je         0x4ac16d
4ac189: cmp        dword ptr [ebp + 0x1c], 0
4ac18d: je         0x4ac198
4ac18f: test       dword ptr [ebp + 0x14], 0xfffffe7f
4ac196: jne        0x4ac16d
4ac198: xor        eax, eax
4ac19a: mov        dword ptr [ebp - 0x20], eax
4ac19d: mov        dword ptr [ebp - 0x1c], eax
4ac1a0: mov        dword ptr [ebp - 4], eax
4ac1a3: push       dword ptr [ebp + 0x1c]
4ac1a6: push       dword ptr [ebp + 0x14]
4ac1a9: push       dword ptr [ebp + 0x10]
4ac1ac: push       dword ptr [ebp + 0xc]
4ac1af: push       dword ptr [ebp + 8]
4ac1b2: push       esi
4ac1b3: lea        eax, [ebp - 0x20]
4ac1b6: push       eax
4ac1b7: call       0x4abdc1
4ac1bc: add        esp, 0x1c
4ac1bf: mov        edi, eax
4ac1c1: mov        dword ptr [ebp - 0x1c], edi
4ac1c4: mov        dword ptr [ebp - 4], 0xfffffffe
4ac1cb: call       0x4ac1ef
4ac1d0: test       edi, edi
4ac1d2: je         0x4ac1d7
4ac1d4: or         dword ptr [esi], 0xffffffff
4ac1d7: mov        eax, edi
4ac1d9: mov        ecx, dword ptr [ebp - 0x10]
4ac1dc: mov        dword ptr fs:[0], ecx
4ac1e3: pop        ecx
4ac1e4: pop        edi
4ac1e5: pop        esi
4ac1e6: pop        ebx
4ac1e7: leave      
4ac1e8: ret        
4ac1e9: mov        esi, dword ptr [ebp + 0x18]
4ac1ec: mov        edi, dword ptr [ebp - 0x1c]
4ac1ef: cmp        dword ptr [ebp - 0x20], 0
4ac1f3: je         0x4ac234
4ac1f5: test       edi, edi
4ac1f7: je         0x4ac22c
4ac1f9: mov        edx, dword ptr [esi]
4ac1fb: sar        edx, 6
4ac1fe: mov        eax, dword ptr [esi]
4ac200: and        eax, 0x3f
4ac203: imul       ecx, eax, 0x38
4ac206: mov        eax, dword ptr [edx*4 + 0x4d5660]
4ac20d: mov        bl, byte ptr [eax + ecx + 0x28]
4ac211: and        bl, 0xfe
4ac214: mov        edx, dword ptr [esi]
4ac216: sar        edx, 6
4ac219: mov        eax, dword ptr [esi]
4ac21b: and        eax, 0x3f
4ac21e: imul       ecx, eax, 0x38
4ac221: mov        eax, dword ptr [edx*4 + 0x4d5660]
4ac228: mov        byte ptr [eax + ecx + 0x28], bl
4ac22c: push       dword ptr [esi]
4ac22e: call       0x4a7f74
4ac233: pop        ecx
4ac234: ret        
4ac235: push       0x10
4ac237: push       0x4d10d8
4ac23c: call       0x46a620
4ac241: mov        esi, dword ptr [ebp + 0x18]
4ac244: test       esi, esi
4ac246: jne        0x4ac25b
4ac248: call       0x49499c
4ac24d: push       0x16
4ac24f: pop        esi
4ac250: mov        dword ptr [eax], esi
4ac252: call       0x495eea
4ac257: mov        eax, esi
4ac259: jmp        0x4ac2b4
4ac25b: or         dword ptr [esi], 0xffffffff
4ac25e: cmp        dword ptr [ebp + 8], 0
4ac262: je         0x4ac248
4ac264: cmp        dword ptr [ebp + 0x1c], 0
4ac268: je         0x4ac273
4ac26a: test       dword ptr [ebp + 0x14], 0xfffffe7f
4ac271: jne        0x4ac248
4ac273: xor        eax, eax
4ac275: mov        dword ptr [ebp - 0x20], eax
4ac278: mov        dword ptr [ebp - 0x1c], eax
4ac27b: mov        dword ptr [ebp - 4], eax
4ac27e: push       dword ptr [ebp + 0x1c]
4ac281: push       dword ptr [ebp + 0x14]
4ac284: push       dword ptr [ebp + 0x10]
4ac287: push       dword ptr [ebp + 0xc]
4ac28a: push       dword ptr [ebp + 8]
4ac28d: push       esi
4ac28e: lea        eax, [ebp - 0x20]
4ac291: push       eax
4ac292: call       0x4abe2f
4ac297: add        esp, 0x1c
4ac29a: mov        edi, eax
4ac29c: mov        dword ptr [ebp - 0x1c], edi
4ac29f: mov        dword ptr [ebp - 4], 0xfffffffe
4ac2a6: call       0x4ac2ca
4ac2ab: test       edi, edi
4ac2ad: je         0x4ac2b2
4ac2af: or         dword ptr [esi], 0xffffffff
4ac2b2: mov        eax, edi
4ac2b4: mov        ecx, dword ptr [ebp - 0x10]
4ac2b7: mov        dword ptr fs:[0], ecx
4ac2be: pop        ecx
4ac2bf: pop        edi
4ac2c0: pop        esi
4ac2c1: pop        ebx
4ac2c2: leave      
4ac2c3: ret        
4ac2c4: mov        esi, dword ptr [ebp + 0x18]
4ac2c7: mov        edi, dword ptr [ebp - 0x1c]
4ac2ca: cmp        dword ptr [ebp - 0x20], 0
4ac2ce: je         0x4ac30f
4ac2d0: test       edi, edi
4ac2d2: je         0x4ac307
4ac2d4: mov        edx, dword ptr [esi]
4ac2d6: sar        edx, 6
4ac2d9: mov        eax, dword ptr [esi]
4ac2db: and        eax, 0x3f
4ac2de: imul       ecx, eax, 0x38
4ac2e1: mov        eax, dword ptr [edx*4 + 0x4d5660]
4ac2e8: mov        bl, byte ptr [eax + ecx + 0x28]
4ac2ec: and        bl, 0xfe
4ac2ef: mov        edx, dword ptr [esi]
4ac2f1: sar        edx, 6
4ac2f4: mov        eax, dword ptr [esi]
4ac2f6: and        eax, 0x3f
4ac2f9: imul       ecx, eax, 0x38
... (475 more instructions in this function)
```

## Function #27 @ `0x47c5e0` — 949 insns, 2409 B

```asm
47c5e0: push       ebp
47c5e1: mov        ebp, esp
47c5e3: push       esi
47c5e4: mov        esi, ecx
47c5e6: call       0x47c390
47c5eb: test       byte ptr [ebp + 8], 1
47c5ef: je         0x47c5fb
47c5f1: push       0xc
47c5f3: push       esi
47c5f4: call       0x44c724
47c5f9: pop        ecx
47c5fa: pop        ecx
47c5fb: mov        eax, esi
47c5fd: pop        esi
47c5fe: pop        ebp
47c5ff: ret        4
47c602: push       8
47c604: mov        eax, 0x4ae91b
47c609: call       0x46a73b
47c60e: push       0
47c610: lea        ecx, [ebp - 0x14]
47c613: call       0x44cbde
47c618: mov        esi, dword ptr [0x4d50b4]
47c61e: mov        ecx, 0x4d5094
47c623: mov        dword ptr [ebp - 4], 0
47c62a: mov        dword ptr [ebp - 0x10], esi
47c62d: call       0x44dafc
47c632: mov        ecx, dword ptr [ebp + 8]
47c635: push       eax
47c636: call       0x44dabb
47c63b: mov        edi, eax
47c63d: test       edi, edi
47c63f: jne        0x47c684
47c641: test       esi, esi
47c643: je         0x47c649
47c645: mov        edi, esi
47c647: jmp        0x47c684
47c649: push       dword ptr [ebp + 8]
47c64c: lea        eax, [ebp - 0x10]
47c64f: push       eax
47c650: call       0x47c316
47c655: pop        ecx
47c656: pop        ecx
47c657: cmp        eax, -1
47c65a: je         0x47c694
47c65c: mov        edi, dword ptr [ebp - 0x10]
47c65f: mov        dword ptr [ebp - 0x10], edi
47c662: push       edi
47c663: mov        byte ptr [ebp - 4], 1
47c667: call       0x44ce23
47c66c: mov        eax, dword ptr [edi]
47c66e: pop        ecx
47c66f: mov        esi, dword ptr [eax + 4]
47c672: mov        ecx, esi
47c674: call       dword ptr [0x4cb9d8]
47c67a: mov        ecx, edi
47c67c: call       esi
47c67e: mov        dword ptr [0x4d50b4], edi
47c684: lea        ecx, [ebp - 0x14]
47c687: call       0x44cc0f
47c68c: mov        eax, edi
47c68e: call       0x46a7da
47c693: ret        
47c694: call       0x420e60
47c699: int3       
47c69a: push       ebp
47c69b: mov        ebp, esp
47c69d: push       ecx
47c69e: push       ecx
47c69f: push       dword ptr [ebp + 0x18]
47c6a2: lea        eax, [ebp - 8]
47c6a5: push       dword ptr [ebp + 0x14]
47c6a8: push       dword ptr [ebp + 0x10]
47c6ab: push       dword ptr [ebp + 0xc]
47c6ae: push       eax
47c6af: call       0x47c90b
47c6b4: add        esp, 0x14
47c6b7: mov        ecx, dword ptr [eax]
47c6b9: mov        edx, dword ptr [eax + 4]
47c6bc: mov        eax, dword ptr [ebp + 8]
47c6bf: mov        dword ptr [eax], ecx
47c6c1: mov        dword ptr [eax + 4], edx
47c6c4: leave      
47c6c5: ret        
47c6c6: push       ebp
47c6c7: mov        ebp, esp
47c6c9: sub        esp, 0x44
47c6cc: mov        eax, dword ptr [0x4d2340]
47c6d1: xor        eax, ebp
47c6d3: mov        dword ptr [ebp - 4], eax
47c6d6: mov        eax, dword ptr [ebp + 0x18]
47c6d9: mov        ecx, dword ptr [ebp + 0xc]
47c6dc: mov        dword ptr [ebp - 0x44], eax
47c6df: mov        eax, dword ptr [ebp + 0x20]
47c6e2: push       ebx
47c6e3: mov        ebx, dword ptr [ebp + 0x1c]
47c6e6: mov        dword ptr [ebp - 0x2c], eax
47c6e9: xor        eax, eax
47c6eb: cmp        dword ptr [ebp + 0x14], 0x3e7
47c6f2: push       esi
47c6f3: setg       al
47c6f6: mov        dword ptr [ebp - 0x30], ecx
47c6f9: push       edi
47c6fa: mov        edi, dword ptr [ebp + 8]
47c6fd: lea        esi, [ebp - 0x24]
47c700: add        eax, 3
47c703: mov        dword ptr [ebp - 0x28], esi
47c706: cmp        dword ptr [ebp + 0x14], 0x63
47c70a: push       2
47c70c: pop        edx
47c70d: cmovle     eax, edx
47c710: mov        dword ptr [ebx], 0
47c716: xor        edx, edx
47c718: inc        edx
47c719: cmp        dword ptr [ebp + 0x14], 9
47c71d: push       ecx
47c71e: cmovle     eax, edx
47c721: mov        ecx, edi
47c723: mov        dword ptr [ebp - 0x38], eax
47c726: call       0x44e9fb
47c72b: mov        esi, dword ptr [ebp - 0x38]
47c72e: test       al, al
47c730: jne        0x47c767
47c732: cmp        dword ptr [ebx], esi
47c734: jge        0x47c767
47c736: cmp        byte ptr [edi + 4], al
47c739: jne        0x47c742
47c73b: mov        ecx, edi
47c73d: call       0x44ea59
47c742: mov        eax, dword ptr [ebp - 0x2c]
47c745: movzx      ecx, byte ptr [edi + 5]
47c749: mov        eax, dword ptr [eax + 0xc]
47c74c: test       byte ptr [eax + ecx*2], 0x48
47c750: je         0x47c767
47c752: mov        ecx, edi
47c754: call       0x44ea35
47c759: push       dword ptr [ebp - 0x30]
47c75c: inc        dword ptr [ebx]
47c75e: mov        ecx, edi
47c760: call       0x44e9fb
47c765: jmp        0x47c72e
47c767: push       dword ptr [ebp - 0x30]
47c76a: mov        ecx, edi
47c76c: call       0x44e9fb
47c771: test       al, al
47c773: jne        0x47c806
47c779: cmp        dword ptr [ebx], esi
47c77b: jge        0x47c806
47c781: cmp        byte ptr [edi + 4], al
47c784: jne        0x47c78d
47c786: mov        ecx, edi
47c788: call       0x44ea59
47c78d: mov        al, byte ptr [edi + 5]
47c790: mov        byte ptr [ebp - 0x34], al
47c793: mov        eax, dword ptr [ebp - 0x2c]
47c796: push       0
47c798: push       dword ptr [ebp - 0x34]
47c79b: mov        eax, dword ptr [eax]
47c79d: mov        esi, dword ptr [eax + 0x28]
47c7a0: mov        ecx, esi
47c7a2: call       dword ptr [0x4cb9d8]
47c7a8: mov        ecx, dword ptr [ebp - 0x2c]
47c7ab: call       esi
47c7ad: cmp        al, 0x2b
47c7af: jne        0x47c7b6
47c7b1: mov        byte ptr [ebp - 0x24], al
47c7b4: jmp        0x47c7bd
47c7b6: cmp        al, 0x2d
47c7b8: jne        0x47c806
47c7ba: mov        byte ptr [ebp - 0x24], al
47c7bd: lea        esi, [ebp - 0x23]
47c7c0: mov        dword ptr [ebp - 0x28], esi
47c7c3: jmp        0x47c7ff
47c7c5: mov        eax, dword ptr [ebp - 0x38]
47c7c8: cmp        dword ptr [ebx], eax
47c7ca: jge        0x47c814
47c7cc: cmp        byte ptr [edi + 4], 0
47c7d0: jne        0x47c7d9
47c7d2: mov        ecx, edi
47c7d4: call       0x44ea59
47c7d9: mov        al, byte ptr [edi + 5]
47c7dc: mov        byte ptr [ebp - 0x34], al
47c7df: mov        eax, dword ptr [ebp - 0x2c]
47c7e2: push       0
47c7e4: push       dword ptr [ebp - 0x34]
47c7e7: mov        eax, dword ptr [eax]
47c7e9: mov        esi, dword ptr [eax + 0x28]
47c7ec: mov        ecx, esi
47c7ee: call       dword ptr [0x4cb9d8]
47c7f4: mov        ecx, dword ptr [ebp - 0x2c]
47c7f7: call       esi
47c7f9: cmp        al, 0x30
47c7fb: jne        0x47c814
47c7fd: inc        dword ptr [ebx]
47c7ff: mov        ecx, edi
47c801: call       0x44ea35
47c806: push       dword ptr [ebp - 0x30]
47c809: mov        ecx, edi
47c80b: call       0x44e9fb
47c810: test       al, al
47c812: je         0x47c7c5
47c814: cmp        dword ptr [ebx], 0
47c817: mov        esi, dword ptr [ebp - 0x28]
47c81a: jle        0x47c87f
47c81c: mov        byte ptr [esi], 0x30
47c81f: inc        esi
47c820: jmp        0x47c87c
47c822: cmp        byte ptr [edi + 4], 0
47c826: jne        0x47c82f
47c828: mov        ecx, edi
47c82a: call       0x44ea59
47c82f: mov        al, byte ptr [edi + 5]
47c832: mov        byte ptr [ebp - 0x34], al
47c835: mov        eax, dword ptr [ebp - 0x2c]
47c838: push       0
47c83a: push       dword ptr [ebp - 0x34]
47c83d: mov        eax, dword ptr [eax]
47c83f: mov        esi, dword ptr [eax + 0x28]
47c842: mov        ecx, esi
47c844: call       dword ptr [0x4cb9d8]
47c84a: mov        ecx, dword ptr [ebp - 0x2c]
47c84d: call       esi
47c84f: mov        esi, dword ptr [ebp - 0x28]
47c852: mov        dl, al
47c854: lea        ecx, [edx - 0x30]
47c857: cmp        cl, 9
47c85a: ja         0x47c88d
47c85c: mov        eax, dword ptr [ebx]
47c85e: cmp        eax, dword ptr [ebp - 0x38]
47c861: jge        0x47c88d
47c863: inc        eax
47c864: mov        byte ptr [esi], dl
47c866: mov        ecx, edi
47c868: mov        dword ptr [ebx], eax
47c86a: call       0x44ea35
47c86f: lea        ecx, [ebp - 5]
47c872: cmp        esi, ecx
47c874: lea        eax, [esi + 1]
47c877: cmovae     eax, esi
47c87a: mov        esi, eax
47c87c: mov        dword ptr [ebp - 0x28], esi
47c87f: push       dword ptr [ebp - 0x30]
47c882: mov        ecx, edi
47c884: call       0x44e9fb
47c889: test       al, al
47c88b: je         0x47c822
47c88d: xor        ecx, ecx
47c88f: lea        eax, [ebp - 0x24]
47c892: cmp        dword ptr [ebx], ecx
47c894: mov        dword ptr [ebp - 0x3c], ecx
47c897: cmovne     eax, esi
47c89a: mov        byte ptr [eax], cl
47c89c: lea        eax, [ebp - 0x3c]
47c89f: push       eax
47c8a0: push       0xa
47c8a2: lea        eax, [ebp - 0x40]
47c8a5: push       eax
47c8a6: lea        eax, [ebp - 0x24]
47c8a9: push       eax
47c8aa: call       0x47c9a2
47c8af: add        esp, 0x10
47c8b2: mov        ecx, edi
47c8b4: mov        esi, eax
47c8b6: push       dword ptr [ebp - 0x30]
47c8b9: call       0x44e9fb
47c8be: lea        ecx, [ebp - 0x24]
47c8c1: movzx      eax, al
47c8c4: cmp        dword ptr [ebp - 0x40], ecx
47c8c7: je         0x47c8e0
47c8c9: cmp        dword ptr [ebp - 0x3c], 0
47c8cd: jne        0x47c8e0
47c8cf: cmp        esi, dword ptr [ebp + 0x10]
47c8d2: jl         0x47c8e0
47c8d4: cmp        dword ptr [ebp + 0x14], esi
47c8d7: jl         0x47c8e0
47c8d9: mov        ecx, dword ptr [ebp - 0x44]
47c8dc: mov        dword ptr [ecx], esi
47c8de: jmp        0x47c8e3
47c8e0: or         eax, 2
47c8e3: mov        ecx, dword ptr [ebp - 4]
47c8e6: pop        edi
47c8e7: pop        esi
47c8e8: xor        ecx, ebp
47c8ea: pop        ebx
47c8eb: call       0x44c771
47c8f0: leave      
47c8f1: ret        
47c8f2: push       ebp
47c8f3: mov        ebp, esp
47c8f5: push       esi
47c8f6: mov        esi, dword ptr [ebp + 8]
47c8f9: push       dword ptr [ebp + 0xc]
47c8fc: lea        eax, [esi + 0xb]
47c8ff: push       eax
47c900: push       esi
47c901: call       0x452f90
47c906: sub        eax, esi
47c908: pop        esi
47c909: pop        ebp
47c90a: ret        
47c90b: push       ebp
47c90c: mov        ebp, esp
47c90e: push       esi
47c90f: mov        esi, dword ptr [ebp + 0xc]
47c912: jmp        0x47c921
47c914: movzx      eax, byte ptr [esi]
47c917: lea        ecx, [ebp + 0x14]
47c91a: push       eax
47c91b: call       0x44f8b9
47c920: inc        esi
47c921: cmp        esi, dword ptr [ebp + 0x10]
47c924: jne        0x47c914
47c926: mov        eax, dword ptr [ebp + 8]
47c929: mov        ecx, dword ptr [ebp + 0x14]
47c92c: mov        edx, dword ptr [ebp + 0x18]
47c92f: pop        esi
47c930: mov        dword ptr [eax], ecx
47c932: mov        dword ptr [eax + 4], edx
47c935: pop        ebp
47c936: ret        
47c937: push       ebp
47c938: mov        ebp, esp
47c93a: sub        esp, 0x30
47c93d: push       ebx
47c93e: push       esi
47c93f: lea        eax, [ebp - 0x30]
47c942: mov        ebx, ecx
47c944: push       edi
47c945: push       eax
47c946: mov        dword ptr [ebp - 4], ebx
47c949: call       0x452b17
47c94e: pop        ecx
47c94f: push       0xb
47c951: add        ebx, 0x18
47c954: mov        esi, eax
47c956: pop        ecx
47c957: mov        edi, ebx
47c959: rep movsd  dword ptr es:[edi], dword ptr [esi]
47c95b: mov        ecx, dword ptr [ebp + 0xc]
47c95e: xor        edi, edi
47c960: push       ebx
47c961: push       edi
47c962: call       0x46adbc
47c967: push       eax
47c968: call       0x44de69
47c96d: mov        esi, dword ptr [ebp - 4]
47c970: add        esp, 0xc
47c973: mov        ecx, dword ptr [ebp + 0xc]
47c976: push       ebx
47c977: push       edi
47c978: mov        dword ptr [esi + 8], eax
47c97b: call       0x46adeb
47c980: push       eax
47c981: call       0x44de69
47c986: push       ebx
47c987: push       edi
47c988: push       0x4c0fec
47c98d: mov        dword ptr [esi + 0xc], eax
47c990: call       0x44de69
47c995: add        esp, 0x18
47c998: mov        dword ptr [esi + 0x10], eax
47c99b: pop        edi
47c99c: pop        esi
47c99d: pop        ebx
47c99e: leave      
47c99f: ret        8
47c9a2: push       ebp
47c9a3: mov        ebp, esp
47c9a5: push       ecx
47c9a6: mov        eax, dword ptr [ebp + 8]
47c9a9: cmp        dword ptr [ebp + 0xc], 0
47c9ad: push       ebx
47c9ae: push       esi
47c9af: push       edi
47c9b0: lea        edi, [ebp - 4]
47c9b3: mov        esi, eax
47c9b5: cmovne     edi, dword ptr [ebp + 0xc]
47c9b9: movzx      eax, byte ptr [eax]
47c9bc: jmp        0x47c9c2
47c9be: inc        esi
47c9bf: movzx      eax, byte ptr [esi]
47c9c2: push       eax
47c9c3: call       0x49b280
47c9c8: pop        ecx
47c9c9: test       eax, eax
47c9cb: jne        0x47c9be
47c9cd: mov        bl, byte ptr [esi]
47c9cf: cmp        bl, 0x2d
47c9d2: je         0x47c9dd
47c9d4: cmp        bl, 0x2b
47c9d7: je         0x47c9dd
47c9d9: mov        bl, 0x2b
47c9db: jmp        0x47c9de
47c9dd: inc        esi
47c9de: push       dword ptr [ebp + 0x14]
47c9e1: push       dword ptr [ebp + 0x10]
47c9e4: push       edi
47c9e5: push       esi
47c9e6: call       0x47ca55
47c9eb: add        esp, 0x10
47c9ee: mov        ecx, eax
47c9f0: mov        eax, dword ptr [ebp + 8]
47c9f3: cmp        esi, dword ptr [edi]
47c9f5: jne        0x47c9fb
47c9f7: mov        dword ptr [edi], eax
47c9f9: jmp        0x47c9ff
47c9fb: cmp        eax, dword ptr [edi]
47c9fd: jne        0x47ca03
47c9ff: test       ecx, ecx
47ca01: jne        0x47ca1d
47ca03: cmp        bl, 0x2b
47ca06: jne        0x47ca10
47ca08: cmp        ecx, 0x7fffffff
47ca0e: ja         0x47ca1d
47ca10: cmp        bl, 0x2d
47ca13: jne        0x47ca44
47ca15: cmp        ecx, 0x80000000
47ca1b: jbe        0x47ca44
47ca1d: call       0x49499c
47ca22: mov        dword ptr [eax], 0x22
47ca28: mov        eax, dword ptr [ebp + 0x14]
47ca2b: test       eax, eax
47ca2d: je         0x47ca35
47ca2f: mov        dword ptr [eax], 1
47ca35: xor        eax, eax
47ca37: cmp        bl, 0x2d
47ca3a: sete       al
47ca3d: add        eax, 0x7fffffff
47ca42: jmp        0x47ca50
47ca44: mov        eax, ecx
47ca46: neg        eax
47ca48: cmp        bl, 0x2d
47ca4b: cmove      ecx, eax
47ca4e: mov        eax, ecx
47ca50: pop        edi
47ca51: pop        esi
47ca52: pop        ebx
47ca53: leave      
47ca54: ret        
47ca55: push       ebp
47ca56: mov        ebp, esp
47ca58: sub        esp, 0x14
47ca5b: mov        eax, dword ptr [ebp + 0x14]
47ca5e: xor        ecx, ecx
47ca60: mov        dword ptr [ebp - 0xc], ecx
47ca63: test       eax, eax
47ca65: je         0x47ca69
47ca67: mov        dword ptr [eax], ecx
47ca69: push       ebx
47ca6a: mov        ebx, dword ptr [ebp + 8]
47ca6d: push       esi
47ca6e: push       edi
47ca6f: mov        esi, ebx
47ca71: movzx      eax, byte ptr [ebx]
47ca74: jmp        0x47ca7a
47ca76: inc        esi
47ca77: movzx      eax, byte ptr [esi]
47ca7a: push       eax
47ca7b: call       0x49b280
47ca80: pop        ecx
47ca81: test       eax, eax
47ca83: jne        0x47ca76
47ca85: mov        al, byte ptr [esi]
47ca87: mov        byte ptr [ebp - 1], al
47ca8a: cmp        al, 0x2d
47ca8c: je         0x47ca98
47ca8e: cmp        al, 0x2b
47ca90: je         0x47ca98
47ca92: mov        byte ptr [ebp - 1], 0x2b
47ca96: jmp        0x47ca99
47ca98: inc        esi
47ca99: mov        edi, dword ptr [ebp + 0x10]
47ca9c: test       edi, edi
47ca9e: js         0x47cbb9
47caa4: cmp        edi, 1
47caa7: je         0x47cbb9
47caad: cmp        edi, 0x24
47cab0: jg         0x47cbb9
47cab6: test       edi, edi
47cab8: jle        0x47cad1
47caba: cmp        edi, 0x10
47cabd: jne        0x47caf7
47cabf: cmp        byte ptr [esi], 0x30
47cac2: jne        0x47caf7
47cac4: mov        al, byte ptr [esi + 1]
47cac7: cmp        al, 0x78
47cac9: je         0x47caf4
47cacb: cmp        al, 0x58
47cacd: jne        0x47caf7
47cacf: jmp        0x47caf4
47cad1: cmp        byte ptr [esi], 0x30
47cad4: je         0x47cade
47cad6: push       0xa
47cad8: pop        edi
47cad9: mov        dword ptr [ebp - 8], esi
47cadc: jmp        0x47cb06
47cade: mov        al, byte ptr [esi + 1]
47cae1: cmp        al, 0x78
47cae3: je         0x47caf1
47cae5: cmp        al, 0x58
... (449 more instructions in this function)
```

## Function #28 @ `0x4991a0` — 947 insns, 2414 B

```asm
4991a0: mov        edi, edi
4991a2: push       ebp
4991a3: mov        ebp, esp
4991a5: pop        ebp
4991a6: jmp        0x4a08f0
4991ab: mov        edi, edi
4991ad: push       ebp
4991ae: mov        ebp, esp
4991b0: sub        esp, 0x28
4991b3: lea        ecx, [ebp - 0x28]
4991b6: push       esi
4991b7: push       0
4991b9: call       0x4890e0
4991be: lea        eax, [ebp - 0x28]
4991c1: push       eax
4991c2: push       dword ptr [ebp + 8]
4991c5: call       0x499269
4991ca: pop        ecx
4991cb: pop        ecx
4991cc: lea        ecx, [ebp - 0x28]
4991cf: mov        esi, eax
4991d1: call       0x489140
4991d6: mov        eax, esi
4991d8: pop        esi
4991d9: leave      
4991da: ret        
4991db: mov        edi, edi
4991dd: push       ebp
4991de: mov        ebp, esp
4991e0: push       esi
4991e1: mov        esi, dword ptr [ebp + 8]
4991e4: test       esi, esi
4991e6: jne        0x49920b
4991e8: mov        eax, dword ptr [ebp + 0xc]
4991eb: push       eax
4991ec: mov        byte ptr [eax + 0x1c], 1
4991f0: mov        dword ptr [eax + 0x18], 0x16
4991f7: xor        eax, eax
4991f9: push       eax
4991fa: push       eax
4991fb: push       eax
4991fc: push       eax
4991fd: push       eax
4991fe: call       0x496076
499203: add        esp, 0x18
499206: or         eax, 0xffffffff
499209: jmp        0x499266
49920b: mov        eax, dword ptr [esi + 0xc]
49920e: push       edi
49920f: or         edi, 0xffffffff
499212: nop        
499213: shr        eax, 0xd
499216: test       al, 1
499218: je         0x49925c
49921a: push       dword ptr [ebp + 0xc]
49921d: push       esi
49921e: call       0x4993ed
499223: push       esi
499224: mov        edi, eax
499226: call       0x4a1ead
49922b: add        esp, 0xc
49922e: push       dword ptr [ebp + 0xc]
499231: push       esi
499232: call       0x4a3180
499237: pop        ecx
499238: push       eax
499239: call       0x4a8702
49923e: pop        ecx
49923f: pop        ecx
499240: test       eax, eax
499242: jns        0x499249
499244: or         edi, 0xffffffff
499247: jmp        0x49925c
499249: cmp        dword ptr [esi + 0x1c], 0
49924d: je         0x49925c
49924f: push       dword ptr [esi + 0x1c]
499252: call       0x49ec90
499257: and        dword ptr [esi + 0x1c], 0
49925b: pop        ecx
49925c: push       esi
49925d: call       0x4a6ec3
499262: pop        ecx
499263: mov        eax, edi
499265: pop        edi
499266: pop        esi
499267: pop        ebp
499268: ret        
499269: push       0x10
49926b: push       0x4d0a58
499270: call       0x46a620
499275: mov        esi, dword ptr [ebp + 8]
499278: mov        dword ptr [ebp - 0x20], esi
49927b: test       esi, esi
49927d: jne        0x4992a2
49927f: mov        eax, dword ptr [ebp + 0xc]
499282: mov        byte ptr [eax + 0x1c], 1
499286: mov        dword ptr [eax + 0x18], 0x16
49928d: push       eax
49928e: xor        edi, edi
499290: push       edi
499291: push       edi
499292: push       edi
499293: push       edi
499294: push       edi
499295: call       0x496076
49929a: add        esp, 0x18
49929d: or         eax, 0xffffffff
4992a0: jmp        0x4992e2
4992a2: mov        eax, dword ptr [esi + 0xc]
4992a5: nop        
4992a6: shr        eax, 0xc
4992a9: push       esi
4992aa: test       al, 1
4992ac: je         0x4992b6
4992ae: call       0x4a6ec3
4992b3: pop        ecx
4992b4: jmp        0x49929d
4992b6: xor        edi, edi
4992b8: mov        dword ptr [ebp - 0x1c], edi
4992bb: call       0x488ca6
4992c0: pop        ecx
4992c1: mov        dword ptr [ebp - 4], edi
4992c4: push       dword ptr [ebp + 0xc]
4992c7: push       esi
4992c8: call       0x4991db
4992cd: pop        ecx
4992ce: pop        ecx
4992cf: mov        edi, eax
4992d1: mov        dword ptr [ebp - 0x1c], edi
4992d4: mov        dword ptr [ebp - 4], 0xfffffffe
4992db: call       0x4992f8
4992e0: mov        eax, edi
4992e2: mov        ecx, dword ptr [ebp - 0x10]
4992e5: mov        dword ptr fs:[0], ecx
4992ec: pop        ecx
4992ed: pop        edi
4992ee: pop        esi
4992ef: pop        ebx
4992f0: leave      
4992f1: ret        
4992f2: mov        esi, dword ptr [ebp - 0x20]
4992f5: mov        edi, dword ptr [ebp - 0x1c]
4992f8: push       esi
4992f9: call       0x488cba
4992fe: pop        ecx
4992ff: ret        
499300: mov        edi, edi
499302: push       ebp
499303: mov        ebp, esp
499305: mov        eax, dword ptr [ebp + 8]
499308: test       eax, eax
49930a: jne        0x499320
49930c: call       0x49499c
499311: mov        dword ptr [eax], 0x16
499317: call       0x495eea
49931c: xor        eax, eax
49931e: pop        ebp
49931f: ret        
499320: mov        eax, dword ptr [eax + 0xc]
499323: nop        
499324: shr        eax, 3
499327: and        eax, 1
49932a: pop        ebp
49932b: ret        
49932c: mov        edi, edi
49932e: push       ebp
49932f: mov        ebp, esp
499331: sub        esp, 0x14
499334: mov        eax, dword ptr [ebp + 8]
499337: mov        dword ptr [ebp - 8], eax
49933a: test       eax, eax
49933c: jne        0x499347
49933e: push       eax
49933f: call       0x4994aa
499344: pop        ecx
499345: leave      
499346: ret        
499347: mov        eax, dword ptr [eax + 0xc]
49934a: nop        
49934b: push       eax
49934c: call       0x499456
499351: pop        ecx
499352: test       al, al
499354: jne        0x49935a
499356: xor        eax, eax
499358: leave      
499359: ret        
49935a: lea        eax, [ebp - 8]
49935d: mov        dword ptr [ebp - 0x10], eax
499360: lea        ecx, [ebp - 1]
499363: mov        eax, dword ptr [ebp - 8]
499366: mov        dword ptr [ebp - 0xc], eax
499369: mov        dword ptr [ebp - 0x14], eax
49936c: lea        eax, [ebp - 0xc]
49936f: push       eax
499370: lea        eax, [ebp - 0x10]
499373: push       eax
499374: lea        eax, [ebp - 0x14]
499377: push       eax
499378: call       0x49962e
49937d: leave      
49937e: ret        
49937f: push       1
499381: call       0x4994aa
499386: pop        ecx
499387: ret        
499388: mov        edi, edi
49938a: push       ebp
49938b: mov        ebp, esp
49938d: sub        esp, 0x28
499390: lea        ecx, [ebp - 0x28]
499393: push       esi
499394: push       edi
499395: xor        esi, esi
499397: push       esi
499398: call       0x4890e0
49939d: mov        edi, dword ptr [ebp + 8]
4993a0: test       edi, edi
4993a2: jne        0x4993af
4993a4: push       esi
4993a5: call       0x4994aa
4993aa: pop        ecx
4993ab: mov        esi, eax
4993ad: jmp        0x4993df
4993af: lea        eax, [ebp - 0x28]
4993b2: push       eax
4993b3: push       edi
4993b4: call       0x4993ed
4993b9: pop        ecx
4993ba: pop        ecx
4993bb: test       eax, eax
4993bd: jne        0x4993dc
4993bf: mov        eax, dword ptr [edi + 0xc]
4993c2: nop        
4993c3: shr        eax, 0xb
4993c6: test       al, 1
4993c8: je         0x4993df
4993ca: push       edi
4993cb: call       0x4a3180
4993d0: push       eax
4993d1: call       0x4a8836
4993d6: pop        ecx
4993d7: pop        ecx
4993d8: test       eax, eax
4993da: je         0x4993df
4993dc: or         esi, 0xffffffff
4993df: lea        ecx, [ebp - 0x28]
4993e2: call       0x489140
4993e7: pop        edi
4993e8: mov        eax, esi
4993ea: pop        esi
4993eb: leave      
4993ec: ret        
4993ed: mov        edi, edi
4993ef: push       ebp
4993f0: mov        ebp, esp
4993f2: mov        ecx, dword ptr [ebp + 8]
4993f5: push       ebx
4993f6: push       esi
4993f7: push       edi
4993f8: lea        esi, [ecx + 0xc]
4993fb: mov        edx, dword ptr [esi]
4993fd: nop        
4993fe: mov        eax, edx
499400: and        al, 3
499402: cmp        al, 2
499404: jne        0x49944f
499406: test       dl, 0xc0
499409: je         0x49944f
49940b: mov        edi, dword ptr [ecx]
49940d: mov        ebx, dword ptr [ecx + 4]
499410: sub        edi, ebx
499412: mov        dword ptr [ecx], ebx
499414: and        dword ptr [ecx + 8], 0
499418: test       edi, edi
49941a: jle        0x49944f
49941c: push       ecx
49941d: call       0x4a3180
499422: push       dword ptr [ebp + 0xc]
499425: push       edi
499426: push       ebx
499427: push       eax
499428: call       0x497cfb
49942d: add        esp, 0x14
499430: cmp        edi, eax
499432: je         0x49943f
499434: push       0x10
499436: pop        eax
499437: lock or    dword ptr [esi], eax
49943a: or         eax, 0xffffffff
49943d: jmp        0x499451
49943f: mov        eax, dword ptr [esi]
499441: nop        
499442: shr        eax, 2
499445: test       al, 1
499447: je         0x49944f
499449: push       -3
49944b: pop        eax
49944c: lock and   dword ptr [esi], eax
49944f: xor        eax, eax
499451: pop        edi
499452: pop        esi
499453: pop        ebx
499454: pop        ebp
499455: ret        
499456: mov        edi, edi
499458: push       ebp
499459: mov        ebp, esp
49945b: mov        ecx, dword ptr [ebp + 8]
49945e: mov        eax, ecx
499460: and        al, 3
499462: cmp        al, 2
499464: jne        0x49946f
499466: test       cl, 0xc0
499469: je         0x49946f
49946b: dec        al
49946d: pop        ebp
49946e: ret        
49946f: shr        ecx, 0xb
499472: and        cl, 1
499475: mov        al, cl
499477: pop        ebp
499478: ret        
499479: mov        edi, edi
49947b: push       ebp
49947c: mov        ebp, esp
49947e: mov        eax, dword ptr [ebp + 8]
499481: test       eax, eax
499483: je         0x4994a2
499485: mov        ecx, dword ptr [eax + 0xc]
499488: nop        
499489: mov        eax, ecx
49948b: shr        eax, 0xd
49948e: test       al, 1
499490: je         0x4994a2
499492: push       ecx
499493: call       0x499456
499498: pop        ecx
499499: test       al, al
49949b: jne        0x4994a6
49949d: mov        eax, dword ptr [ebp + 0xc]
4994a0: inc        dword ptr [eax]
4994a2: xor        al, al
4994a4: pop        ebp
4994a5: ret        
4994a6: mov        al, 1
4994a8: pop        ebp
4994a9: ret        
4994aa: mov        edi, edi
4994ac: push       ebp
4994ad: mov        ebp, esp
4994af: sub        esp, 0x20
4994b2: and        dword ptr [ebp - 0xc], 0
4994b6: lea        eax, [ebp - 0xc]
4994b9: and        dword ptr [ebp - 8], 0
4994bd: lea        ecx, [ebp - 1]
4994c0: mov        dword ptr [ebp - 0x20], eax
4994c3: lea        eax, [ebp + 8]
4994c6: mov        dword ptr [ebp - 0x1c], eax
4994c9: lea        eax, [ebp - 8]
4994cc: push       8
4994ce: mov        dword ptr [ebp - 0x18], eax
4994d1: pop        eax
4994d2: mov        dword ptr [ebp - 0x10], eax
4994d5: mov        dword ptr [ebp - 0x14], eax
4994d8: lea        eax, [ebp - 0x10]
4994db: push       eax
4994dc: lea        eax, [ebp - 0x20]
4994df: push       eax
4994e0: lea        eax, [ebp - 0x14]
4994e3: push       eax
4994e4: call       0x499582
4994e9: cmp        byte ptr [ebp + 8], 0
4994ed: mov        eax, dword ptr [ebp - 8]
4994f0: cmovne     eax, dword ptr [ebp - 0xc]
4994f4: leave      
4994f5: ret        
4994f6: push       8
4994f8: push       0x4d0a78
4994fd: call       0x46a620
499502: mov        eax, dword ptr [ebp + 8]
499505: push       dword ptr [eax]
499507: call       0x488ca6
49950c: pop        ecx
49950d: and        dword ptr [ebp - 4], 0
499511: mov        esi, dword ptr [ebp + 0xc]
499514: push       dword ptr [esi + 4]
499517: mov        eax, dword ptr [esi]
499519: push       dword ptr [eax]
49951b: call       0x499479
499520: pop        ecx
499521: pop        ecx
499522: test       al, al
499524: je         0x499558
499526: mov        eax, dword ptr [esi + 8]
499529: cmp        byte ptr [eax], 0
49952c: jne        0x49953c
49952e: mov        eax, dword ptr [esi]
499530: mov        eax, dword ptr [eax]
499532: mov        eax, dword ptr [eax + 0xc]
499535: nop        
499536: shr        eax, 1
499538: test       al, 1
49953a: je         0x499558
49953c: mov        eax, dword ptr [esi]
49953e: push       dword ptr [eax]
499540: call       0x499388
499545: pop        ecx
499546: cmp        eax, -1
499549: je         0x499552
49954b: mov        eax, dword ptr [esi + 4]
49954e: inc        dword ptr [eax]
499550: jmp        0x499558
499552: mov        eax, dword ptr [esi + 0xc]
499555: or         dword ptr [eax], 0xffffffff
499558: mov        dword ptr [ebp - 4], 0xfffffffe
49955f: call       0x499576
499564: mov        ecx, dword ptr [ebp - 0x10]
499567: mov        dword ptr fs:[0], ecx
49956e: pop        ecx
49956f: pop        edi
499570: pop        esi
499571: pop        ebx
499572: leave      
499573: ret        0xc
499576: mov        eax, dword ptr [ebp + 0x10]
499579: push       dword ptr [eax]
49957b: call       0x488cba
499580: pop        ecx
499581: ret        
499582: push       0x2c
499584: push       0x4d0a98
499589: call       0x46a620
49958e: mov        eax, dword ptr [ebp + 8]
499591: push       dword ptr [eax]
499593: call       0x4961e1
499598: pop        ecx
499599: and        dword ptr [ebp - 4], 0
49959d: mov        esi, dword ptr [0x4d50e0]
4995a3: mov        eax, dword ptr [0x4d50dc]
4995a8: lea        ebx, [esi + eax*4]
4995ab: mov        edi, dword ptr [ebp + 0xc]
4995ae: mov        dword ptr [ebp - 0x2c], esi
4995b1: cmp        esi, ebx
4995b3: je         0x499604
4995b5: mov        eax, dword ptr [esi]
4995b7: mov        dword ptr [ebp - 0x20], eax
4995ba: push       dword ptr [edi]
4995bc: push       eax
4995bd: call       0x499479
4995c2: pop        ecx
4995c3: pop        ecx
4995c4: test       al, al
4995c6: je         0x4995ff
4995c8: mov        edx, dword ptr [edi + 8]
4995cb: mov        ecx, dword ptr [edi + 4]
4995ce: mov        eax, dword ptr [edi]
4995d0: lea        edi, [ebp - 0x20]
4995d3: mov        dword ptr [ebp - 0x3c], edi
4995d6: mov        dword ptr [ebp - 0x38], eax
4995d9: mov        dword ptr [ebp - 0x34], ecx
4995dc: mov        dword ptr [ebp - 0x30], edx
4995df: mov        eax, dword ptr [ebp - 0x20]
4995e2: mov        dword ptr [ebp - 0x24], eax
4995e5: mov        dword ptr [ebp - 0x28], eax
4995e8: lea        eax, [ebp - 0x24]
4995eb: push       eax
4995ec: lea        eax, [ebp - 0x3c]
4995ef: push       eax
4995f0: lea        eax, [ebp - 0x28]
4995f3: push       eax
4995f4: lea        ecx, [ebp - 0x19]
4995f7: call       0x4994f6
4995fc: mov        edi, dword ptr [ebp + 0xc]
4995ff: add        esi, 4
499602: jmp        0x4995ae
499604: mov        dword ptr [ebp - 4], 0xfffffffe
49960b: call       0x499622
499610: mov        ecx, dword ptr [ebp - 0x10]
499613: mov        dword ptr fs:[0], ecx
49961a: pop        ecx
49961b: pop        edi
49961c: pop        esi
49961d: pop        ebx
49961e: leave      
49961f: ret        0xc
499622: mov        eax, dword ptr [ebp + 0x10]
499625: push       dword ptr [eax]
499627: call       0x4961f8
49962c: pop        ecx
49962d: ret        
49962e: push       0xc
499630: push       0x4d0ab8
499635: call       0x46a620
49963a: and        dword ptr [ebp - 0x1c], 0
49963e: mov        eax, dword ptr [ebp + 8]
499641: push       dword ptr [eax]
499643: call       0x488ca6
499648: pop        ecx
499649: and        dword ptr [ebp - 4], 0
... (447 more instructions in this function)
```

## Function #29 @ `0x40b930` — 930 insns, 4242 B

```asm
40b930: push       ebp
40b931: mov        ebp, esp
40b933: push       ebx
40b934: push       edi
40b935: push       esi
40b936: sub        esp, 0x12c
40b93c: mov        dword ptr [ebp - 0x1c], esp
40b93f: mov        dword ptr [ebp - 0x10], 0xffffffff
40b946: lea        eax, [ebp - 0x18]
40b949: mov        dword ptr [ebp - 0x14], 0x40d5d0
40b950: mov        ecx, dword ptr fs:[0]
40b957: mov        dword ptr [ebp - 0x18], ecx
40b95a: mov        dword ptr fs:[0], eax
40b960: xorps      xmm0, xmm0
40b963: movups     xmmword ptr [0x4d4438], xmm0
40b96a: mov        dword ptr [0x4d4448], 0
40b974: mov        dword ptr [0x4d444c], 7
40b97e: movups     xmmword ptr [0x4d4450], xmm0
40b985: mov        dword ptr [0x4d4460], 0
40b98f: mov        dword ptr [0x4d4464], 7
40b999: movups     xmmword ptr [ebp - 0xf8], xmm0
40b9a0: mov        dword ptr [ebp - 0xe8], 0
40b9aa: mov        dword ptr [ebp - 0xe4], 7
40b9b4: movups     xmmword ptr [ebp - 0xe0], xmm0
40b9bb: mov        dword ptr [ebp - 0xd0], 0
40b9c5: mov        dword ptr [ebp - 0xcc], 7
40b9cf: movups     xmmword ptr [ebp - 0x138], xmm0
40b9d6: movups     xmmword ptr [ebp - 0x12c], xmm0
40b9dd: mov        dword ptr [ebp - 0x11c], 7
40b9e7: movups     xmmword ptr [ebp - 0x118], xmm0
40b9ee: mov        dword ptr [ebp - 0x108], 0
40b9f8: mov        dword ptr [ebp - 0x104], 7
40ba02: movups     xmmword ptr [ebp - 0x5c], xmm0
40ba06: movups     xmmword ptr [ebp - 0x68], xmm0
40ba0a: movups     xmmword ptr [ebp - 0x78], xmm0
40ba0e: movups     xmmword ptr [ebp - 0x88], xmm0
40ba15: movups     xmmword ptr [ebp - 0x98], xmm0
40ba1c: movups     xmmword ptr [ebp - 0xa8], xmm0
40ba23: mov        dword ptr [ebp - 0x34], 0x4b0542
40ba2a: lea        edx, [ebp - 0xa8]
40ba30: mov        dword ptr [ebp - 0x48], edx
40ba33: mov        eax, dword ptr [ebp - 0x34]
40ba36: mov        ecx, 0xb078eeb1
40ba3b: xor        ecx, dword ptr [eax]
40ba3d: mov        eax, dword ptr [ebp - 0x48]
40ba40: mov        dword ptr [eax], ecx
40ba42: mov        eax, dword ptr [ebp - 0x34]
40ba45: mov        ecx, 0x8b75f1aa
40ba4a: xor        ecx, dword ptr [eax + 4]
40ba4d: mov        eax, dword ptr [ebp - 0x48]
40ba50: mov        dword ptr [eax + 4], ecx
40ba53: mov        eax, dword ptr [ebp - 0x34]
40ba56: mov        ecx, 0x5b360370
40ba5b: xor        ecx, dword ptr [eax + 8]
40ba5e: mov        eax, dword ptr [ebp - 0x48]
40ba61: mov        dword ptr [eax + 8], ecx
40ba64: mov        eax, dword ptr [ebp - 0x34]
40ba67: mov        ecx, 0x5e81b6b5
40ba6c: xor        ecx, dword ptr [eax + 0xc]
40ba6f: mov        eax, dword ptr [ebp - 0x48]
40ba72: mov        dword ptr [eax + 0xc], ecx
40ba75: mov        eax, dword ptr [ebp - 0x34]
40ba78: mov        ecx, 0x241a4f83
40ba7d: xor        ecx, dword ptr [eax + 0x10]
40ba80: mov        eax, dword ptr [ebp - 0x48]
40ba83: mov        dword ptr [eax + 0x10], ecx
40ba86: mov        eax, dword ptr [ebp - 0x34]
40ba89: mov        ecx, 0xc7019877
40ba8e: xor        ecx, dword ptr [eax + 0x14]
40ba91: mov        eax, dword ptr [ebp - 0x48]
40ba94: mov        dword ptr [eax + 0x14], ecx
40ba97: mov        eax, dword ptr [ebp - 0x34]
40ba9a: mov        ecx, 0xcdbfb4ee
40ba9f: xor        ecx, dword ptr [eax + 0x18]
40baa2: mov        eax, dword ptr [ebp - 0x48]
40baa5: mov        dword ptr [eax + 0x18], ecx
40baa8: mov        eax, dword ptr [ebp - 0x34]
40baab: mov        ecx, 0x1499f0c8
40bab0: xor        ecx, dword ptr [eax + 0x1c]
40bab3: mov        eax, dword ptr [ebp - 0x48]
40bab6: mov        dword ptr [eax + 0x1c], ecx
40bab9: mov        eax, dword ptr [ebp - 0x34]
40babc: mov        ecx, 0x1dc3e544
40bac1: xor        ecx, dword ptr [eax + 0x20]
40bac4: mov        eax, dword ptr [ebp - 0x48]
40bac7: mov        dword ptr [eax + 0x20], ecx
40baca: mov        eax, dword ptr [ebp - 0x34]
40bacd: mov        ecx, 0x249bea6d
40bad2: xor        ecx, dword ptr [eax + 0x24]
40bad5: mov        eax, dword ptr [ebp - 0x48]
40bad8: mov        dword ptr [eax + 0x24], ecx
40badb: mov        eax, dword ptr [ebp - 0x34]
40bade: mov        ecx, 0x94670e53
40bae3: xor        ecx, dword ptr [eax + 0x28]
40bae6: mov        eax, dword ptr [ebp - 0x48]
40bae9: mov        dword ptr [eax + 0x28], ecx
40baec: mov        eax, dword ptr [ebp - 0x34]
40baef: mov        ecx, 0xd6947c56
40baf4: xor        ecx, dword ptr [eax + 0x2c]
40baf7: mov        eax, dword ptr [ebp - 0x48]
40bafa: mov        dword ptr [eax + 0x2c], ecx
40bafd: mov        eax, dword ptr [ebp - 0x34]
40bb00: mov        ecx, 0x4b3f52b9
40bb05: xor        ecx, dword ptr [eax + 0x30]
40bb08: mov        eax, dword ptr [ebp - 0x48]
40bb0b: mov        dword ptr [eax + 0x30], ecx
40bb0e: mov        eax, dword ptr [ebp - 0x34]
40bb11: mov        ecx, 0x6934655a
40bb16: xor        ecx, dword ptr [eax + 0x34]
40bb19: mov        eax, dword ptr [ebp - 0x48]
40bb1c: mov        dword ptr [eax + 0x34], ecx
40bb1f: mov        eax, dword ptr [ebp - 0x34]
40bb22: mov        ecx, 0xbff7e691
40bb27: xor        ecx, dword ptr [eax + 0x38]
40bb2a: mov        eax, dword ptr [ebp - 0x48]
40bb2d: mov        dword ptr [eax + 0x38], ecx
40bb30: mov        eax, dword ptr [ebp - 0x34]
40bb33: mov        ecx, 0x24a2d2ea
40bb38: xor        ecx, dword ptr [eax + 0x3c]
40bb3b: mov        eax, dword ptr [ebp - 0x48]
40bb3e: mov        dword ptr [eax + 0x3c], ecx
40bb41: mov        eax, dword ptr [ebp - 0x34]
40bb44: mov        ecx, 0xe39396f1
40bb49: xor        ecx, dword ptr [eax + 0x40]
40bb4c: mov        eax, dword ptr [ebp - 0x48]
40bb4f: mov        dword ptr [eax + 0x40], ecx
40bb52: mov        eax, dword ptr [ebp - 0x34]
40bb55: mov        ecx, 0x3efa3f2a
40bb5a: xor        ecx, dword ptr [eax + 0x44]
40bb5d: mov        eax, dword ptr [ebp - 0x48]
40bb60: mov        dword ptr [eax + 0x44], ecx
40bb63: mov        eax, dword ptr [ebp - 0x34]
40bb66: mov        ecx, 0xc9863c71
40bb6b: xor        ecx, dword ptr [eax + 0x48]
40bb6e: mov        eax, dword ptr [ebp - 0x48]
40bb71: mov        dword ptr [eax + 0x48], ecx
40bb74: mov        eax, dword ptr [ebp - 0x34]
40bb77: mov        ecx, 0xa9ef082b
40bb7c: xor        ecx, dword ptr [eax + 0x4c]
40bb7f: mov        eax, dword ptr [ebp - 0x48]
40bb82: mov        dword ptr [eax + 0x4c], ecx
40bb85: mov        eax, dword ptr [ebp - 0x34]
40bb88: mov        ecx, 0x9afdede7
40bb8d: xor        ecx, dword ptr [eax + 0x50]
40bb90: mov        eax, dword ptr [ebp - 0x48]
40bb93: mov        dword ptr [eax + 0x50], ecx
40bb96: mov        eax, dword ptr [ebp - 0x34]
40bb99: mov        ecx, 0x5bbae68e
40bb9e: xor        ecx, dword ptr [eax + 0x54]
40bba1: mov        eax, dword ptr [ebp - 0x48]
40bba4: mov        dword ptr [eax + 0x54], ecx
40bba7: mov        eax, dword ptr [ebp - 0x34]
40bbaa: mov        ecx, 0x5184b089
40bbaf: xor        ecx, dword ptr [eax + 0x58]
40bbb2: mov        eax, dword ptr [ebp - 0x48]
40bbb5: mov        dword ptr [eax + 0x58], ecx
40bbb8: mov        dword ptr [ebp - 0x10], 5
40bbbf: lea        eax, [ebp - 0xc4]
40bbc5: push       eax
40bbc6: push       1
40bbc8: push       0
40bbca: push       edx
40bbcb: push       0x80000002
40bbd0: call       0x4170c0
40bbd5: mov        byte ptr [ebp - 0xa8], 0
40bbdc: mov        byte ptr [ebp - 0xa7], 0
40bbe3: mov        byte ptr [ebp - 0xa6], 0
40bbea: mov        byte ptr [ebp - 0xa5], 0
40bbf1: mov        byte ptr [ebp - 0xa4], 0
40bbf8: mov        byte ptr [ebp - 0xa3], 0
40bbff: mov        byte ptr [ebp - 0xa2], 0
40bc06: mov        byte ptr [ebp - 0xa1], 0
40bc0d: mov        byte ptr [ebp - 0xa0], 0
40bc14: mov        byte ptr [ebp - 0x9f], 0
40bc1b: mov        byte ptr [ebp - 0x9e], 0
40bc22: mov        byte ptr [ebp - 0x9d], 0
40bc29: mov        byte ptr [ebp - 0x9c], 0
40bc30: mov        byte ptr [ebp - 0x9b], 0
40bc37: mov        byte ptr [ebp - 0x9a], 0
40bc3e: mov        byte ptr [ebp - 0x99], 0
40bc45: mov        byte ptr [ebp - 0x98], 0
40bc4c: mov        byte ptr [ebp - 0x97], 0
40bc53: mov        byte ptr [ebp - 0x96], 0
40bc5a: mov        byte ptr [ebp - 0x95], 0
40bc61: mov        byte ptr [ebp - 0x94], 0
40bc68: mov        byte ptr [ebp - 0x93], 0
40bc6f: mov        byte ptr [ebp - 0x92], 0
40bc76: mov        byte ptr [ebp - 0x91], 0
40bc7d: mov        byte ptr [ebp - 0x90], 0
40bc84: mov        byte ptr [ebp - 0x8f], 0
40bc8b: mov        byte ptr [ebp - 0x8e], 0
40bc92: mov        byte ptr [ebp - 0x8d], 0
40bc99: mov        byte ptr [ebp - 0x8c], 0
40bca0: mov        byte ptr [ebp - 0x8b], 0
40bca7: mov        byte ptr [ebp - 0x8a], 0
40bcae: mov        byte ptr [ebp - 0x89], 0
40bcb5: mov        byte ptr [ebp - 0x88], 0
40bcbc: mov        byte ptr [ebp - 0x87], 0
40bcc3: mov        byte ptr [ebp - 0x86], 0
40bcca: mov        byte ptr [ebp - 0x85], 0
40bcd1: mov        byte ptr [ebp - 0x84], 0
40bcd8: mov        byte ptr [ebp - 0x83], 0
40bcdf: mov        byte ptr [ebp - 0x82], 0
40bce6: mov        byte ptr [ebp - 0x81], 0
40bced: mov        byte ptr [ebp - 0x80], 0
40bcf1: mov        byte ptr [ebp - 0x7f], 0
40bcf5: mov        byte ptr [ebp - 0x7e], 0
40bcf9: mov        byte ptr [ebp - 0x7d], 0
40bcfd: mov        byte ptr [ebp - 0x7c], 0
40bd01: mov        byte ptr [ebp - 0x7b], 0
40bd05: mov        byte ptr [ebp - 0x7a], 0
40bd09: mov        byte ptr [ebp - 0x79], 0
40bd0d: mov        byte ptr [ebp - 0x78], 0
40bd11: mov        byte ptr [ebp - 0x77], 0
40bd15: mov        byte ptr [ebp - 0x76], 0
40bd19: mov        byte ptr [ebp - 0x75], 0
40bd1d: mov        byte ptr [ebp - 0x74], 0
40bd21: mov        byte ptr [ebp - 0x73], 0
40bd25: mov        byte ptr [ebp - 0x72], 0
40bd29: mov        byte ptr [ebp - 0x71], 0
40bd2d: mov        byte ptr [ebp - 0x70], 0
40bd31: mov        byte ptr [ebp - 0x6f], 0
40bd35: mov        byte ptr [ebp - 0x6e], 0
40bd39: mov        byte ptr [ebp - 0x6d], 0
40bd3d: mov        byte ptr [ebp - 0x6c], 0
40bd41: mov        byte ptr [ebp - 0x6b], 0
40bd45: mov        byte ptr [ebp - 0x6a], 0
40bd49: mov        byte ptr [ebp - 0x69], 0
40bd4d: mov        byte ptr [ebp - 0x68], 0
40bd51: mov        byte ptr [ebp - 0x67], 0
40bd55: mov        byte ptr [ebp - 0x66], 0
40bd59: mov        byte ptr [ebp - 0x65], 0
40bd5d: mov        byte ptr [ebp - 0x64], 0
40bd61: mov        byte ptr [ebp - 0x63], 0
40bd65: mov        byte ptr [ebp - 0x62], 0
40bd69: mov        byte ptr [ebp - 0x61], 0
40bd6d: mov        byte ptr [ebp - 0x60], 0
40bd71: mov        byte ptr [ebp - 0x5f], 0
40bd75: mov        byte ptr [ebp - 0x5e], 0
40bd79: mov        byte ptr [ebp - 0x5d], 0
40bd7d: mov        byte ptr [ebp - 0x5c], 0
40bd81: mov        byte ptr [ebp - 0x5b], 0
40bd85: mov        byte ptr [ebp - 0x5a], 0
40bd89: mov        byte ptr [ebp - 0x59], 0
40bd8d: mov        byte ptr [ebp - 0x58], 0
40bd91: mov        byte ptr [ebp - 0x57], 0
40bd95: mov        byte ptr [ebp - 0x56], 0
40bd99: mov        byte ptr [ebp - 0x55], 0
40bd9d: mov        byte ptr [ebp - 0x54], 0
40bda1: mov        byte ptr [ebp - 0x53], 0
40bda5: mov        byte ptr [ebp - 0x52], 0
40bda9: mov        byte ptr [ebp - 0x51], 0
40bdad: mov        byte ptr [ebp - 0x50], 0
40bdb1: mov        byte ptr [ebp - 0x4f], 0
40bdb5: mov        byte ptr [ebp - 0x4e], 0
40bdb9: mov        byte ptr [ebp - 0x4d], 0
40bdbd: test       eax, eax
40bdbf: jne        0x40c3b5
40bdc5: xorps      xmm0, xmm0
40bdc8: movups     xmmword ptr [ebp - 0x98], xmm0
40bdcf: movups     xmmword ptr [ebp - 0xa8], xmm0
40bdd6: mov        word ptr [ebp - 0x88], 0
40bddf: mov        dword ptr [ebp - 0x34], 0x4b059e
40bde6: lea        edx, [ebp - 0xa8]
40bdec: mov        dword ptr [ebp - 0x48], edx
40bdef: mov        eax, dword ptr [ebp - 0x34]
40bdf2: mov        ecx, 0x145b07a1
40bdf7: xor        ecx, dword ptr [eax]
40bdf9: mov        eax, dword ptr [ebp - 0x48]
40bdfc: mov        dword ptr [eax], ecx
40bdfe: mov        eax, dword ptr [ebp - 0x34]
40be01: mov        ecx, 0x79a79ee8
40be06: xor        ecx, dword ptr [eax + 4]
40be09: mov        eax, dword ptr [ebp - 0x48]
40be0c: mov        dword ptr [eax + 4], ecx
40be0f: mov        eax, dword ptr [ebp - 0x34]
40be12: mov        ecx, 0xcc46bd55
40be17: xor        ecx, dword ptr [eax + 8]
40be1a: mov        eax, dword ptr [ebp - 0x48]
40be1d: mov        dword ptr [eax + 8], ecx
40be20: mov        eax, dword ptr [ebp - 0x34]
40be23: mov        ecx, 0x105c56f9
40be28: xor        ecx, dword ptr [eax + 0xc]
40be2b: mov        eax, dword ptr [ebp - 0x48]
40be2e: mov        dword ptr [eax + 0xc], ecx
40be31: mov        eax, dword ptr [ebp - 0x34]
40be34: mov        ecx, 0xb9e70147
40be39: xor        ecx, dword ptr [eax + 0x10]
40be3c: mov        eax, dword ptr [ebp - 0x48]
40be3f: mov        dword ptr [eax + 0x10], ecx
40be42: mov        eax, dword ptr [ebp - 0x34]
40be45: mov        ecx, 0x4767e85a
40be4a: xor        ecx, dword ptr [eax + 0x14]
40be4d: mov        eax, dword ptr [ebp - 0x48]
40be50: mov        dword ptr [eax + 0x14], ecx
40be53: mov        eax, dword ptr [ebp - 0x34]
40be56: mov        ecx, 0x90c710a5
40be5b: xor        ecx, dword ptr [eax + 0x18]
40be5e: mov        eax, dword ptr [ebp - 0x48]
40be61: mov        dword ptr [eax + 0x18], ecx
40be64: mov        eax, dword ptr [ebp - 0x34]
40be67: mov        ecx, 0xdbe17c45
40be6c: xor        ecx, dword ptr [eax + 0x1c]
40be6f: mov        eax, dword ptr [ebp - 0x48]
40be72: mov        dword ptr [eax + 0x1c], ecx
40be75: mov        dword ptr [ebp - 0xbc], 0x4b059e
40be7f: mov        dword ptr [ebp - 0x4c], edx
40be82: mov        eax, dword ptr [ebp - 0xbc]
40be88: movzx      eax, byte ptr [eax + 0x20]
40be8c: xor        al, 0xde
40be8e: mov        ecx, dword ptr [ebp - 0x4c]
40be91: mov        byte ptr [ecx + 0x20], al
40be94: mov        eax, dword ptr [ebp - 0xbc]
40be9a: movzx      eax, byte ptr [eax + 0x21]
40be9e: not        al
40bea0: mov        ecx, dword ptr [ebp - 0x4c]
40bea3: mov        byte ptr [ecx + 0x21], al
40bea6: mov        eax, dword ptr [ebp - 0xc4]
40beac: mov        dword ptr [ebp - 0x34], 4
40beb3: mov        dword ptr [ebp - 0x48], 4
40beba: mov        dword ptr [ebp - 0x10], 1
40bec1: lea        edi, [ebp - 0x48]
40bec4: lea        ecx, [ebp - 0x100]
40beca: lea        esi, [ebp - 0x34]
40becd: push       edi
40bece: push       ecx
40becf: push       esi
40bed0: push       0
40bed2: push       edx
40bed3: push       eax
40bed4: call       0x417140
40bed9: test       eax, eax
40bedb: jne        0x40c1a5
40bee1: cmp        dword ptr [ebp - 0x34], 4
40bee5: jne        0x40c1a5
40beeb: cmp        dword ptr [ebp - 0x48], 4
40beef: jne        0x40c1a5
40bef5: xorps      xmm0, xmm0
40bef8: movups     xmmword ptr [ebp - 0x48], xmm0
40befc: mov        dword ptr [ebp - 0x38], 0
40bf03: mov        dword ptr [ebp - 0x34], 0x4b05c0
40bf0a: lea        edx, [ebp - 0x48]
40bf0d: mov        dword ptr [ebp - 0xbc], edx
40bf13: mov        eax, dword ptr [ebp - 0x34]
40bf16: mov        ecx, 0x5b091983
40bf1b: xor        ecx, dword ptr [eax]
40bf1d: mov        eax, dword ptr [ebp - 0xbc]
40bf23: mov        dword ptr [eax], ecx
40bf25: mov        eax, dword ptr [ebp - 0x34]
40bf28: mov        ecx, 0x2170b36
40bf2d: xor        ecx, dword ptr [eax + 4]
40bf30: mov        eax, dword ptr [ebp - 0xbc]
40bf36: mov        dword ptr [eax + 4], ecx
40bf39: mov        eax, dword ptr [ebp - 0x34]
40bf3c: mov        ecx, 0xbfca7445
40bf41: xor        ecx, dword ptr [eax + 8]
40bf44: mov        eax, dword ptr [ebp - 0xbc]
40bf4a: mov        dword ptr [eax + 8], ecx
40bf4d: mov        eax, dword ptr [ebp - 0x34]
40bf50: mov        ecx, 0x8e26849e
40bf55: xor        ecx, dword ptr [eax + 0xc]
40bf58: mov        eax, dword ptr [ebp - 0xbc]
40bf5e: mov        dword ptr [eax + 0xc], ecx
40bf61: mov        eax, dword ptr [ebp - 0x34]
40bf64: mov        ecx, 0x3309fbc9
40bf69: xor        ecx, dword ptr [eax + 0x10]
40bf6c: mov        eax, dword ptr [ebp - 0xbc]
40bf72: mov        dword ptr [eax + 0x10], ecx
40bf75: lea        eax, [ebp - 0xfc]
40bf7b: mov        ecx, dword ptr [ebp - 0xc4]
40bf81: mov        dword ptr [ebp - 0x34], 4
40bf88: mov        dword ptr [ebp - 0xbc], 4
40bf92: mov        dword ptr [ebp - 0x10], 2
40bf99: lea        esi, [ebp - 0xbc]
40bf9f: push       esi
40bfa0: push       eax
40bfa1: lea        eax, [ebp - 0x34]
40bfa4: push       eax
40bfa5: push       0
40bfa7: push       edx
40bfa8: push       ecx
40bfa9: call       0x417140
40bfae: test       eax, eax
40bfb0: jne        0x40c1b6
40bfb6: cmp        dword ptr [ebp - 0x34], 4
40bfba: jne        0x40c1b6
40bfc0: cmp        dword ptr [ebp - 0xbc], 4
40bfc7: jne        0x40c1b6
40bfcd: lea        eax, [ebp - 0xf8]
40bfd3: xorps      xmm0, xmm0
40bfd6: movups     xmmword ptr [ebp - 0xbc], xmm0
40bfdd: mov        word ptr [ebp - 0xac], 0
40bfe6: mov        dword ptr [ebp - 0x34], 0x4b05d4
40bfed: lea        edx, [ebp - 0xbc]
40bff3: mov        dword ptr [ebp - 0x4c], edx
40bff6: mov        ecx, dword ptr [ebp - 0x34]
40bff9: mov        esi, 0x832e643c
40bffe: xor        esi, dword ptr [ecx]
40c000: mov        ecx, dword ptr [ebp - 0x4c]
40c003: mov        dword ptr [ecx], esi
40c005: mov        ecx, dword ptr [ebp - 0x34]
40c008: mov        esi, 0x106f5bfa
40c00d: xor        esi, dword ptr [ecx + 4]
40c010: mov        ecx, dword ptr [ebp - 0x4c]
40c013: mov        dword ptr [ecx + 4], esi
40c016: mov        ecx, dword ptr [ebp - 0x34]
40c019: mov        esi, 0xc6be1de6
40c01e: xor        esi, dword ptr [ecx + 8]
40c021: mov        ecx, dword ptr [ebp - 0x4c]
40c024: mov        dword ptr [ecx + 8], esi
40c027: mov        ecx, dword ptr [ebp - 0x34]
40c02a: mov        esi, 0xdad96c2e
40c02f: xor        esi, dword ptr [ecx + 0xc]
40c032: mov        ecx, dword ptr [ebp - 0x4c]
40c035: mov        dword ptr [ecx + 0xc], esi
40c038: mov        dword ptr [ebp - 0xc0], 0x4b05d4
40c042: mov        dword ptr [ebp - 0xc8], edx
40c048: mov        ecx, dword ptr [ebp - 0xc0]
40c04e: movzx      ecx, byte ptr [ecx + 0x10]
40c052: xor        cl, 0xbb
40c055: mov        esi, dword ptr [ebp - 0xc8]
40c05b: mov        byte ptr [esi + 0x10], cl
40c05e: mov        ecx, dword ptr [ebp - 0xc0]
40c064: movzx      ecx, byte ptr [ecx + 0x11]
40c068: xor        cl, 0xa
40c06b: mov        esi, dword ptr [ebp - 0xc8]
40c071: mov        byte ptr [esi + 0x11], cl
40c074: mov        ecx, dword ptr [ebp - 0xc4]
40c07a: mov        dword ptr [ebp - 0x10], 3
40c081: push       eax
40c082: call       0x40b310
40c087: add        esp, 4
40c08a: test       al, al
40c08c: je         0x40c1c7
40c092: lea        eax, [ebp - 0xe0]
40c098: xorps      xmm0, xmm0
40c09b: movsd      qword ptr [ebp - 0x24], xmm0
40c0a0: xorps      xmm0, xmm0
40c0a3: movups     xmmword ptr [ebp - 0x34], xmm0
40c0a7: mov        dword ptr [ebp - 0x4c], 0x4b05e6
40c0ae: lea        edx, [ebp - 0x34]
40c0b1: mov        dword ptr [ebp - 0xc0], edx
40c0b7: mov        ecx, dword ptr [ebp - 0x4c]
40c0ba: mov        esi, 0xb8d30f51
40c0bf: xor        esi, dword ptr [ecx]
40c0c1: mov        ecx, dword ptr [ebp - 0xc0]
40c0c7: mov        dword ptr [ecx], esi
40c0c9: mov        ecx, dword ptr [ebp - 0x4c]
40c0cc: mov        esi, 0x3082f32
40c0d1: xor        esi, dword ptr [ecx + 4]
40c0d4: mov        ecx, dword ptr [ebp - 0xc0]
40c0da: mov        dword ptr [ecx + 4], esi
40c0dd: mov        ecx, dword ptr [ebp - 0x4c]
40c0e0: mov        esi, 0xe08fe315
40c0e5: xor        esi, dword ptr [ecx + 8]
40c0e8: mov        ecx, dword ptr [ebp - 0xc0]
40c0ee: mov        dword ptr [ecx + 8], esi
40c0f1: mov        ecx, dword ptr [ebp - 0x4c]
40c0f4: mov        esi, 0x834b4097
40c0f9: xor        esi, dword ptr [ecx + 0xc]
40c0fc: mov        ecx, dword ptr [ebp - 0xc0]
40c102: mov        dword ptr [ecx + 0xc], esi
40c105: mov        ecx, dword ptr [ebp - 0x4c]
40c108: mov        esi, 0xe61ecae7
40c10d: xor        esi, dword ptr [ecx + 0x10]
40c110: mov        ecx, dword ptr [ebp - 0xc0]
40c116: mov        dword ptr [ecx + 0x10], esi
40c119: mov        ecx, dword ptr [ebp - 0x4c]
40c11c: mov        esi, 0xbdc1fd6e
40c121: xor        esi, dword ptr [ecx + 0x14]
40c124: mov        ecx, dword ptr [ebp - 0xc0]
40c12a: mov        dword ptr [ecx + 0x14], esi
40c12d: mov        ecx, dword ptr [ebp - 0xc4]
40c133: mov        dword ptr [ebp - 0x10], 4
40c13a: push       eax
40c13b: call       0x40b310
40c140: add        esp, 4
40c143: mov        byte ptr [ebp - 0x34], 0
40c147: mov        byte ptr [ebp - 0x33], 0
40c14b: mov        byte ptr [ebp - 0x32], 0
40c14f: mov        byte ptr [ebp - 0x31], 0
40c153: mov        byte ptr [ebp - 0x30], 0
40c157: mov        byte ptr [ebp - 0x2f], 0
40c15b: mov        byte ptr [ebp - 0x2e], 0
40c15f: mov        byte ptr [ebp - 0x2d], 0
40c163: mov        byte ptr [ebp - 0x2c], 0
40c167: mov        byte ptr [ebp - 0x2b], 0
40c16b: mov        byte ptr [ebp - 0x2a], 0
40c16f: mov        byte ptr [ebp - 0x29], 0
40c173: mov        byte ptr [ebp - 0x28], 0
40c177: mov        byte ptr [ebp - 0x27], 0
40c17b: mov        byte ptr [ebp - 0x26], 0
40c17f: mov        byte ptr [ebp - 0x25], 0
40c183: mov        byte ptr [ebp - 0x24], 0
40c187: mov        byte ptr [ebp - 0x23], 0
40c18b: mov        byte ptr [ebp - 0x22], 0
40c18f: mov        byte ptr [ebp - 0x21], 0
40c193: mov        byte ptr [ebp - 0x20], 0
40c197: mov        byte ptr [ebp - 0x1f], 0
40c19b: mov        byte ptr [ebp - 0x1e], 0
... (430 more instructions in this function)
```

## Function #30 @ `0x44b8c0` — 918 insns, 3412 B

```asm
44b8c0: push       ebp
44b8c1: mov        ebp, esp
44b8c3: sub        esp, 0xfb4
44b8c9: mov        eax, dword ptr [0x4d2340]
44b8ce: xor        eax, ebp
44b8d0: mov        dword ptr [ebp - 4], eax
44b8d3: mov        eax, dword ptr [ebp + 0x14]
44b8d6: mov        ecx, dword ptr [ebp + 0x10]
44b8d9: push       ebx
44b8da: mov        ebx, dword ptr [ebp + 8]
44b8dd: push       esi
44b8de: push       edi
44b8df: mov        edi, dword ptr [ebp + 0xc]
44b8e2: xor        esi, esi
44b8e4: push       eax
44b8e5: lea        eax, [ebp - 0xf6c]
44b8eb: mov        dword ptr [ebp - 0xf74], ebx
44b8f1: push       eax
44b8f2: lea        eax, [ebp - 0xd6c]
44b8f8: mov        dword ptr [ebp - 0xfa8], edi
44b8fe: push       eax
44b8ff: push       ecx
44b900: mov        dword ptr [ebp - 0xf88], ecx
44b906: mov        dword ptr [ebp - 0xfa4], 0x4b1f50
44b910: mov        dword ptr [ebp - 0xf78], esi
44b916: mov        dword ptr [ebp - 0xfa0], esi
44b91c: call       0x44b230
44b921: add        esp, 0x10
44b924: test       eax, eax
44b926: je         0x44b93c
44b928: pop        edi
44b929: pop        esi
44b92a: or         eax, 0xffffffff
44b92d: pop        ebx
44b92e: mov        ecx, dword ptr [ebp - 4]
44b931: xor        ecx, ebp
44b933: call       0x44c771
44b938: mov        esp, ebp
44b93a: pop        ebp
44b93b: ret        
44b93c: lea        eax, [ebp - 0xf6c]
44b942: mov        dword ptr [ebp - 0xfac], eax
44b948: mov        eax, dword ptr [ebp - 0xf88]
44b94e: cmp        byte ptr [eax], 0
44b951: je         0x44bc18
44b957: movsd      xmm0, qword ptr [0x4b1fb0]
44b95f: mov        ecx, eax
44b961: movsd      qword ptr [ebp - 0xfb4], xmm0
44b969: nop        dword ptr [eax]
44b970: mov        dl, byte ptr [eax]
44b972: cmp        dl, 0x25
44b975: je         0x44b9c5
44b977: mov        dword ptr [ebp - 0xf88], ecx
44b97d: nop        dword ptr [eax]
44b980: push       ebx
44b981: movzx      eax, dl
44b984: mov        ecx, edi
44b986: push       eax
44b987: call       dword ptr [0x4cb9d8]
44b98d: call       edi
44b98f: add        esp, 8
44b992: cmp        eax, -1
44b995: je         0x44bc18
44b99b: mov        eax, dword ptr [ebp - 0xf88]
44b9a1: inc        esi
44b9a2: inc        eax
44b9a3: mov        dword ptr [ebp - 0xf78], esi
44b9a9: mov        dword ptr [ebp - 0xf88], eax
44b9af: mov        ecx, eax
44b9b1: mov        dl, byte ptr [eax]
44b9b3: test       dl, dl
44b9b5: je         0x44bc0f
44b9bb: cmp        dl, 0x25
44b9be: jne        0x44b980
44b9c0: jmp        0x44bc0f
44b9c5: inc        ecx
44b9c6: cmp        byte ptr [ecx], 0x25
44b9c9: jne        0x44b9fd
44b9cb: inc        ecx
44b9cc: push       ebx
44b9cd: mov        dword ptr [ebp - 0xf88], ecx
44b9d3: mov        ecx, edi
44b9d5: push       0x25
44b9d7: call       dword ptr [0x4cb9d8]
44b9dd: call       edi
44b9df: add        esp, 8
44b9e2: cmp        eax, -1
44b9e5: je         0x44bc18
44b9eb: mov        eax, dword ptr [ebp - 0xf88]
44b9f1: inc        esi
44b9f2: mov        dword ptr [ebp - 0xf78], esi
44b9f8: jmp        0x44bc0d
44b9fd: lea        eax, [ebp - 0xf7c]
44ba03: push       eax
44ba04: push       ecx
44ba05: call       0x44b110
44ba0a: mov        edi, dword ptr [ebp - 0xfa0]
44ba10: add        esp, 8
44ba13: test       eax, eax
44ba15: jne        0x44ba1b
44ba17: mov        eax, edi
44ba19: jmp        0x44ba1c
44ba1b: dec        eax
44ba1c: lea        edx, [eax + eax*2]
44ba1f: shl        edx, 3
44ba22: lea        ecx, [edi + 1]
44ba25: mov        dword ptr [ebp - 0xfa0], ecx
44ba2b: mov        dword ptr [ebp - 0xf80], edx
44ba31: mov        ecx, dword ptr [ebp + edx - 0xd68]
44ba38: mov        eax, dword ptr [ebp + edx - 0xd64]
44ba3f: mov        dword ptr [ebp - 0xf70], ecx
44ba45: mov        dword ptr [ebp - 0xf90], eax
44ba4b: test       ecx, 0x4000
44ba51: je         0x44ba8d
44ba53: lea        eax, [eax + eax*2]
44ba56: mov        ebx, dword ptr [ebp + eax*8 - 0xd5c]
44ba5d: mov        dword ptr [ebp - 0xf7c], ebx
44ba63: test       ebx, ebx
44ba65: jns        0x44ba85
44ba67: neg        ebx
44ba69: and        ecx, 0xfffffeff
44ba6f: or         ecx, 4
44ba72: mov        dword ptr [ebp - 0xf7c], ebx
44ba78: mov        dword ptr [ebp - 0xf70], ecx
44ba7e: mov        dword ptr [ebp + edx - 0xd68], ecx
44ba85: mov        eax, dword ptr [ebp - 0xfa0]
44ba8b: jmp        0x44ba9d
44ba8d: mov        ebx, eax
44ba8f: mov        dword ptr [ebp - 0xf70], ecx
44ba95: mov        dword ptr [ebp - 0xf7c], ebx
44ba9b: mov        eax, edi
44ba9d: lea        edi, [eax + 1]
44baa0: mov        dword ptr [ebp - 0xfa0], edi
44baa6: mov        edi, ecx
44baa8: and        edi, 0x10000
44baae: mov        dword ptr [ebp - 0xf88], edi
44bab4: mov        edi, dword ptr [ebp - 0xfa8]
44baba: je         0x44badf
44babc: mov        eax, dword ptr [ebp + edx - 0xd60]
44bac3: lea        eax, [eax + eax*2]
44bac6: mov        edx, dword ptr [ebp + eax*8 - 0xd5c]
44bacd: test       edx, edx
44bacf: mov        eax, 0xffffffff
44bad4: cmovs      edx, eax
44bad7: mov        eax, dword ptr [ebp - 0xfa0]
44badd: jmp        0x44baf3
44badf: test       ecx, 0x8000
44bae5: je         0x44baf0
44bae7: mov        edx, dword ptr [ebp + edx - 0xd60]
44baee: jmp        0x44baf3
44baf0: or         edx, 0xffffffff
44baf3: inc        eax
44baf4: mov        dword ptr [ebp - 0xf94], edx
44bafa: mov        dword ptr [ebp - 0xfa0], eax
44bb00: mov        eax, ecx
44bb02: shr        eax, 3
44bb05: and        eax, 1
44bb08: mov        dword ptr [ebp - 0xf98], eax
44bb0e: mov        eax, dword ptr [ebp - 0xf80]
44bb14: mov        eax, dword ptr [ebp + eax - 0xd6c]
44bb1b: dec        eax
44bb1c: cmp        eax, 6
44bb1f: ja         0x44bbf6
44bb25: jmp        dword ptr [eax*4 + 0x44c5f8]
44bb2c: mov        eax, dword ptr [ebp - 0xf80]
44bb32: mov        edi, dword ptr [ebp + eax - 0xd5c]
44bb39: mov        eax, dword ptr [ebp + eax - 0xd58]
44bb40: mov        dword ptr [ebp - 0xf88], edi
44bb46: mov        edi, dword ptr [ebp - 0xfa8]
44bb4c: mov        dword ptr [ebp - 0xf70], eax
44bb52: test       ecx, 0x20000
44bb58: je         0x44bc2b
44bb5e: and        ecx, 4
44bb61: mov        dword ptr [ebp - 0xf70], ecx
44bb67: jne        0x44bb94
44bb69: dec        ebx
44bb6a: test       ebx, ebx
44bb6c: jle        0x44bb94
44bb6e: nop        
44bb70: push       dword ptr [ebp - 0xf74]
44bb76: mov        ecx, edi
44bb78: push       0x20
44bb7a: call       dword ptr [0x4cb9d8]
44bb80: call       edi
44bb82: add        esp, 8
44bb85: cmp        eax, -1
44bb88: je         0x44bc18
44bb8e: dec        ebx
44bb8f: inc        esi
44bb90: test       ebx, ebx
44bb92: jg         0x44bb70
44bb94: push       dword ptr [ebp - 0xf74]
44bb9a: mov        eax, dword ptr [ebp - 0xf88]
44bba0: mov        ecx, edi
44bba2: movzx      eax, al
44bba5: push       eax
44bba6: call       dword ptr [0x4cb9d8]
44bbac: call       edi
44bbae: add        esp, 8
44bbb1: cmp        eax, -1
44bbb4: je         0x44bc18
44bbb6: inc        esi
44bbb7: cmp        dword ptr [ebp - 0xf70], 0
44bbbe: mov        dword ptr [ebp - 0xf78], esi
44bbc4: je         0x44bbf6
44bbc6: dec        ebx
44bbc7: test       ebx, ebx
44bbc9: jle        0x44bbf6
44bbcb: nop        dword ptr [eax + eax]
44bbd0: push       dword ptr [ebp - 0xf74]
44bbd6: mov        ecx, edi
44bbd8: push       0x20
44bbda: call       dword ptr [0x4cb9d8]
44bbe0: call       edi
44bbe2: add        esp, 8
44bbe5: cmp        eax, -1
44bbe8: je         0x44bc18
44bbea: inc        esi
44bbeb: dec        ebx
44bbec: mov        dword ptr [ebp - 0xf78], esi
44bbf2: test       ebx, ebx
44bbf4: jg         0x44bbd0
44bbf6: mov        ebx, dword ptr [ebp - 0xf74]
44bbfc: mov        ecx, dword ptr [ebp - 0xfac]
44bc02: mov        eax, dword ptr [ecx]
44bc04: add        ecx, 4
44bc07: mov        dword ptr [ebp - 0xfac], ecx
44bc0d: mov        ecx, eax
44bc0f: cmp        byte ptr [eax], 0
44bc12: jne        0x44b970
44bc18: pop        edi
44bc19: mov        eax, esi
44bc1b: pop        esi
44bc1c: pop        ebx
44bc1d: mov        ecx, dword ptr [ebp - 4]
44bc20: xor        ecx, ebp
44bc22: call       0x44c771
44bc27: mov        esp, ebp
44bc29: pop        ebp
44bc2a: ret        
44bc2b: test       ecx, 0x400
44bc31: je         0x44bc52
44bc33: mov        ecx, dword ptr [ebp - 0xf70]
44bc39: mov        dword ptr [ebp - 0xf9c], 8
44bc43: mov        dword ptr [ebp - 0xf90], 0
44bc4d: jmp        0x44bf18
44bc52: test       ecx, 0x800
44bc58: je         0x44bc92
44bc5a: test       ecx, 0x1000
44bc60: mov        dword ptr [ebp - 0xf9c], 0x10
44bc6a: mov        ecx, 0x4b1f50
44bc6f: mov        dword ptr [ebp - 0xf90], 0
44bc79: mov        eax, 0x4b1f78
44bc7e: cmove      eax, ecx
44bc81: mov        ecx, dword ptr [ebp - 0xf70]
44bc87: mov        dword ptr [ebp - 0xfa4], eax
44bc8d: jmp        0x44bf18
44bc92: mov        dword ptr [ebp - 0xf9c], 0xa
44bc9c: test       ecx, 0x200
44bca2: je         0x44bcb9
44bca4: mov        ecx, dword ptr [ebp - 0xf70]
44bcaa: mov        dword ptr [ebp - 0xf90], 0
44bcb4: jmp        0x44bf18
44bcb9: mov        ecx, dword ptr [ebp - 0xf70]
44bcbf: test       ecx, ecx
44bcc1: jg         0x44bceb
44bcc3: mov        eax, dword ptr [ebp - 0xf88]
44bcc9: jl         0x44bccf
44bccb: test       eax, eax
44bccd: jae        0x44bceb
44bccf: neg        eax
44bcd1: mov        dword ptr [ebp - 0xf90], 1
44bcdb: mov        dword ptr [ebp - 0xf88], eax
44bce1: adc        ecx, 0
44bce4: neg        ecx
44bce6: jmp        0x44bf12
44bceb: mov        dword ptr [ebp - 0xf90], 0
44bcf5: jmp        0x44bf18
44bcfa: mov        eax, dword ptr [ebp - 0xf80]
44bd00: mov        eax, dword ptr [ebp + eax - 0xd5c]
44bd07: mov        dword ptr [ebp - 0xf88], eax
44bd0d: test       eax, eax
44bd0f: jne        0x44bd4c
44bd11: cmp        edx, -1
44bd14: je         0x44bd2a
44bd16: cmp        edx, 5
44bd19: jge        0x44bd2a
44bd1b: mov        eax, 0x4bd14f
44bd20: xor        edx, edx
44bd22: mov        dword ptr [ebp - 0xf88], eax
44bd28: jmp        0x44bd77
44bd2a: mov        eax, 0x4b1fa0
44bd2f: and        ecx, 0xfffffff7
44bd32: mov        dword ptr [ebp - 0xf88], eax
44bd38: mov        edx, 5
44bd3d: mov        eax, dword ptr [ebp - 0xf80]
44bd43: mov        dword ptr [ebp + eax - 0xd68], ecx
44bd4a: jmp        0x44bd71
44bd4c: cmp        edx, -1
44bd4f: je         0x44bd59
44bd51: mov        dword ptr [ebp - 0xf70], ecx
44bd57: jmp        0x44bd7d
44bd59: mov        edx, eax
44bd5b: lea        eax, [edx + 1]
44bd5e: mov        dword ptr [ebp - 0xf7c], eax
44bd64: mov        al, byte ptr [edx]
44bd66: inc        edx
44bd67: test       al, al
44bd69: jne        0x44bd64
44bd6b: sub        edx, dword ptr [ebp - 0xf7c]
44bd71: mov        dword ptr [ebp - 0xf70], ecx
44bd77: mov        dword ptr [ebp - 0xf94], edx
44bd7d: cmp        edx, 0x7fffffff
44bd83: mov        eax, edx
44bd85: mov        edx, 0x7fffffff
44bd8a: cmova      eax, edx
44bd8d: sub        ebx, eax
44bd8f: mov        eax, ecx
44bd91: and        eax, 8
44bd94: mov        dword ptr [ebp - 0xf7c], eax
44bd9a: je         0x44bdc7
44bd9c: push       dword ptr [ebp - 0xf74]
44bda2: mov        ecx, edi
44bda4: push       0x22
44bda6: call       dword ptr [0x4cb9d8]
44bdac: call       edi
44bdae: add        esp, 8
44bdb1: cmp        eax, -1
44bdb4: je         0x44bc18
44bdba: mov        ecx, dword ptr [ebp - 0xf70]
44bdc0: inc        esi
44bdc1: mov        dword ptr [ebp - 0xf78], esi
44bdc7: and        ecx, 4
44bdca: mov        dword ptr [ebp - 0xf70], ecx
44bdd0: jne        0x44be01
44bdd2: test       ebx, ebx
44bdd4: jle        0x44be00
44bdd6: push       dword ptr [ebp - 0xf74]
44bddc: mov        ecx, edi
44bdde: dec        ebx
44bddf: push       0x20
44bde1: call       dword ptr [0x4cb9d8]
44bde7: call       edi
44bde9: add        esp, 8
44bdec: cmp        eax, -1
44bdef: je         0x44bc18
44bdf5: inc        esi
44bdf6: mov        dword ptr [ebp - 0xf78], esi
44bdfc: test       ebx, ebx
44bdfe: jg         0x44bdd6
44be00: dec        ebx
44be01: cmp        dword ptr [ebp - 0xf94], 0
44be08: je         0x44be53
44be0a: mov        ecx, dword ptr [ebp - 0xf88]
44be10: mov        al, byte ptr [ecx]
44be12: test       al, al
44be14: je         0x44be53
44be16: push       dword ptr [ebp - 0xf74]
44be1c: movzx      eax, al
44be1f: mov        ecx, edi
44be21: push       eax
44be22: call       dword ptr [0x4cb9d8]
44be28: call       edi
44be2a: mov        ecx, dword ptr [ebp - 0xf88]
44be30: add        esp, 8
44be33: inc        ecx
44be34: mov        dword ptr [ebp - 0xf88], ecx
44be3a: cmp        eax, -1
44be3d: je         0x44bc18
44be43: inc        esi
44be44: sub        dword ptr [ebp - 0xf94], 1
44be4b: mov        dword ptr [ebp - 0xf78], esi
44be51: jne        0x44be10
44be53: cmp        dword ptr [ebp - 0xf70], 0
44be5a: je         0x44be8a
44be5c: test       ebx, ebx
44be5e: jle        0x44be8a
44be60: push       dword ptr [ebp - 0xf74]
44be66: mov        ecx, edi
44be68: dec        ebx
44be69: push       0x20
44be6b: call       dword ptr [0x4cb9d8]
44be71: call       edi
44be73: add        esp, 8
44be76: cmp        eax, -1
44be79: je         0x44bc18
44be7f: inc        esi
44be80: mov        dword ptr [ebp - 0xf78], esi
44be86: test       ebx, ebx
44be88: jg         0x44be60
44be8a: cmp        dword ptr [ebp - 0xf7c], 0
44be91: mov        ebx, dword ptr [ebp - 0xf74]
44be97: je         0x44bbfc
44be9d: push       ebx
44be9e: push       0x22
44bea0: mov        ecx, edi
44bea2: call       dword ptr [0x4cb9d8]
44bea8: call       edi
44beaa: add        esp, 8
44bead: cmp        eax, -1
44beb0: je         0x44bc18
44beb6: inc        esi
44beb7: mov        dword ptr [ebp - 0xf78], esi
44bebd: jmp        0x44bbfc
44bec2: mov        eax, dword ptr [ebp - 0xf80]
44bec8: mov        eax, dword ptr [ebp + eax - 0xd5c]
44becf: mov        dword ptr [ebp - 0xf88], eax
44bed5: test       eax, eax
44bed7: je         0x44c248
44bedd: test       ecx, 0x1000
44bee3: mov        dword ptr [ebp - 0xf9c], 0x10
44beed: mov        ecx, 0x4b1f50
44bef2: mov        dword ptr [ebp - 0xf98], 1
44befc: mov        eax, 0x4b1f78
44bf01: cmove      eax, ecx
44bf04: xor        ecx, ecx
44bf06: mov        dword ptr [ebp - 0xfa4], eax
44bf0c: mov        dword ptr [ebp - 0xf90], ecx
44bf12: mov        dword ptr [ebp - 0xf70], ecx
44bf18: mov        ebx, dword ptr [ebp - 0xf88]
44bf1e: cmp        edx, -1
44bf21: mov        eax, 1
44bf26: cmove      edx, eax
44bf29: lea        eax, [ebp - 0x28]
44bf2c: mov        dword ptr [ebp - 0xf94], edx
44bf32: mov        dword ptr [ebp - 0xf84], eax
44bf38: test       ecx, ecx
44bf3a: jne        0x44bf40
44bf3c: test       ebx, ebx
44bf3e: je         0x44bf98
44bf40: mov        edx, dword ptr [ebp - 0xf70]
44bf46: mov        edi, eax
44bf48: mov        esi, dword ptr [ebp - 0xf9c]
44bf4e: nop        
44bf50: push       ebx
44bf51: push       0
44bf53: push       esi
44bf54: push       edx
44bf55: push       ebx
44bf56: call       0x46a070
44bf5b: mov        dword ptr [ebp - 0xf88], ebx
44bf61: pop        ebx
44bf62: mov        ebx, eax
44bf64: mov        eax, dword ptr [ebp - 0xfa4]
44bf6a: mov        al, byte ptr [ecx + eax]
44bf6d: mov        byte ptr [edi], al
44bf6f: dec        edi
44bf70: test       edx, edx
44bf72: ja         0x44bf50
44bf74: jb         0x44bf7a
44bf76: test       ebx, ebx
44bf78: jne        0x44bf50
44bf7a: mov        esi, dword ptr [ebp - 0xf78]
44bf80: mov        edx, dword ptr [ebp - 0xf94]
44bf86: mov        dword ptr [ebp - 0xf84], edi
44bf8c: mov        edi, dword ptr [ebp - 0xfa8]
44bf92: mov        eax, dword ptr [ebp - 0xf84]
44bf98: mov        ebx, dword ptr [ebp - 0xf7c]
44bf9e: lea        ecx, [ebp - 0x28]
44bfa1: sub        eax, ecx
44bfa3: add        ebx, eax
44bfa5: add        edx, eax
44bfa7: cmp        dword ptr [ebp - 0xf98], 0
44bfae: je         0x44bfd0
44bfb0: cmp        dword ptr [ebp - 0xf9c], 8
44bfb7: jne        0x44bfd0
44bfb9: mov        eax, dword ptr [ebp - 0xf84]
44bfbf: test       edx, edx
44bfc1: jg         0x44bfe6
44bfc3: mov        byte ptr [eax], 0x30
44bfc6: dec        eax
44bfc7: mov        dword ptr [ebp - 0xf84], eax
44bfcd: dec        ebx
44bfce: jmp        0x44c02a
44bfd0: mov        eax, dword ptr [ebp - 0xf84]
44bfd6: mov        dword ptr [ebp - 0xf70], ebx
44bfdc: mov        dword ptr [ebp - 0xf84], eax
44bfe2: test       edx, edx
44bfe4: jle        0x44bfff
44bfe6: sub        ebx, edx
44bfe8: mov        dword ptr [ebp - 0xf70], ebx
44bfee: nop        
44bff0: mov        byte ptr [eax], 0x30
44bff3: dec        edx
44bff4: dec        eax
44bff5: test       edx, edx
44bff7: jg         0x44bff0
44bff9: mov        dword ptr [ebp - 0xf84], eax
44bfff: cmp        dword ptr [ebp - 0xf98], 0
44c006: mov        ecx, eax
44c008: mov        edx, ebx
44c00a: je         0x44c030
44c00c: cmp        dword ptr [ebp - 0xf9c], 0x10
44c013: mov        dword ptr [ebp - 0xf70], ebx
44c019: mov        dword ptr [ebp - 0xf84], ecx
44c01f: jne        0x44c030
44c021: lea        ebx, [edx - 2]
44c024: mov        dword ptr [ebp - 0xf84], ecx
44c02a: mov        dword ptr [ebp - 0xf70], ebx
44c030: mov        edx, dword ptr [ebp - 0xf90]
... (418 more instructions in this function)
```

## Function #31 @ `0x45f450` — 916 insns, 3100 B

```asm
45f450: push       ebp
45f451: mov        ebp, esp
45f453: sub        esp, 0x13c
45f459: mov        eax, dword ptr [0x4d2340]
45f45e: xor        eax, ebp
45f460: mov        dword ptr [ebp - 4], eax
45f463: mov        eax, dword ptr [ebp + 8]
45f466: push       ebx
45f467: mov        ebx, dword ptr [ebp + 0x18]
45f46a: mov        dword ptr [ebp - 0x12c], eax
45f470: mov        eax, dword ptr [ebp + 0xc]
45f473: push       esi
45f474: mov        esi, dword ptr [ebp + 0x1c]
45f477: mov        dword ptr [ebp - 0x130], eax
45f47d: mov        eax, dword ptr [ebp + 0x10]
45f480: push       edi
45f481: mov        dword ptr [ebp - 0x110], eax
45f487: lea        edi, [esi + 8]
45f48a: mov        eax, dword ptr [ebp + 0x20]
45f48d: push       0xf8
45f492: mov        dword ptr [ebp - 0x13c], eax
45f498: lea        eax, [ebp - 0xfc]
45f49e: push       0
45f4a0: push       eax
45f4a1: mov        dword ptr [ebp - 0x124], ebx
45f4a7: mov        dword ptr [ebp - 0x104], 0x6e6b6e75
45f4b1: mov        dword ptr [ebp - 0x100], 0x6e776f
45f4bb: call       0x485ca0
45f4c0: mov        eax, dword ptr [esi + ebx*4 + 0x420]
45f4c7: add        esp, 0xc
45f4ca: mov        ecx, dword ptr [ebp - 0x110]
45f4d0: mov        ebx, dword ptr [esi]
45f4d2: mov        dword ptr [ebp - 0x118], eax
45f4d8: mov        eax, dword ptr [esi + 0x338]
45f4de: cmp        eax, 5
45f4e1: mov        dword ptr [ebp - 0x138], eax
45f4e7: lea        edx, [ecx + 1]
45f4ea: sete       byte ptr [ebp - 0x10a]
45f4f1: mov        al, byte ptr [ecx]
45f4f3: inc        ecx
45f4f4: test       al, al
45f4f6: jne        0x45f4f1
45f4f8: mov        eax, dword ptr [ebx + 0x5c4]
45f4fe: sub        ecx, edx
45f500: xor        edx, edx
45f502: mov        dword ptr [ebp - 0x128], eax
45f508: mov        eax, dword ptr [esi + 4]
45f50b: mov        dword ptr [ebp - 0x134], ecx
45f511: mov        dword ptr [ebp - 0x108], edx
45f517: mov        byte ptr [ebp - 0x109], dl
45f51d: mov        dword ptr [ebp - 0x11c], edx
45f523: cmp        eax, 1
45f526: jl         0x45f52d
45f528: cmp        eax, 0x11
45f52b: jl         0x45f545
45f52d: mov        ecx, dword ptr [ebp - 0x13c]
45f533: cmp        byte ptr [ecx], dl
45f535: jne        0x45f545
45f537: push       1
45f539: push       esi
45f53a: call       0x460070
45f53f: mov        eax, dword ptr [esi + 4]
45f542: add        esp, 8
45f545: dec        eax
45f546: cmp        eax, 0xf
45f549: ja         0x45ffff
45f54f: jmp        dword ptr [eax*4 + 0x46002c]
45f556: cmp        byte ptr [esi + 0x506], dl
45f55c: je         0x45f576
45f55e: push       dword ptr [ebp + 0x14]
45f561: push       dword ptr [ebp - 0x110]
45f567: push       0x4c6238
45f56c: push       dword ptr [esi]
45f56e: call       0x447bb0
45f573: add        esp, 0x10
45f576: cmp        dword ptr [ebp - 0x138], 5
45f57d: je         0x45f5a3
45f57f: mov        eax, dword ptr [ebp - 0x134]
45f585: cmp        eax, 0xff
45f58a: jbe        0x45f5a3
45f58c: push       eax
45f58d: push       0x4ca250
45f592: push       dword ptr [esi]
45f594: call       0x447bb0
45f599: add        esp, 0xc
45f59c: mov        byte ptr [ebp - 0x10a], 1
45f5a3: mov        ecx, dword ptr [ebp - 0x128]
45f5a9: test       ecx, 0xfffffffa
45f5af: je         0x45f5c7
45f5b1: push       ecx
45f5b2: push       0x4c5240
45f5b7: push       dword ptr [esi]
45f5b9: call       0x447bb0
45f5be: mov        ecx, dword ptr [ebp - 0x128]
45f5c4: add        esp, 0xc
45f5c7: test       cl, 1
45f5ca: mov        byte ptr [edi], 5
45f5cd: mov        eax, 0
45f5d2: cmovne     eax, dword ptr [ebp - 0x12c]
45f5d9: mov        dword ptr [ebp - 0x12c], eax
45f5df: test       cl, 4
45f5e2: je         0x45f5f8
45f5e4: mov        byte ptr [ebp - 0x109], 1
45f5eb: mov        ecx, 4
45f5f0: mov        word ptr [edi + 2], 0x100
45f5f6: jmp        0x45f608
45f5f8: mov        byte ptr [edi + 2], 0
45f5fc: mov        ecx, 3
45f601: mov        byte ptr [ebp - 0x109], 0
45f608: mov        dword ptr [ebp - 0x108], ecx
45f60e: test       eax, eax
45f610: je         0x45f61d
45f612: mov        byte ptr [ecx + edi], 2
45f616: inc        ecx
45f617: mov        dword ptr [ebp - 0x108], ecx
45f61d: lea        eax, [ecx - 2]
45f620: mov        byte ptr [edi + 1], al
45f623: lea        eax, [ebp - 0x114]
45f629: push       eax
45f62a: push       ecx
45f62b: push       edi
45f62c: push       dword ptr [ebp - 0x118]
45f632: push       esi
45f633: call       0x4480a0
45f638: add        esp, 0x14
45f63b: test       eax, eax
45f63d: je         0x45f648
45f63f: cmp        eax, 0x51
45f642: jne        0x45f715
45f648: mov        edx, dword ptr [ebp - 0x108]
45f64e: cmp        dword ptr [ebp - 0x114], edx
45f654: je         0x45f679
45f656: push       2
45f658: push       esi
45f659: call       0x460070
45f65e: mov        eax, dword ptr [ebp - 0x114]
45f664: sub        edx, eax
45f666: add        eax, edi
45f668: mov        dword ptr [esi + 0x260], edx
45f66e: mov        dword ptr [esi + 0x264], eax
45f674: jmp        0x460013
45f679: push       4
45f67b: push       esi
45f67c: call       0x460070
45f681: add        esp, 8
45f684: mov        dword ptr [esi + 0x260], 2
45f68e: mov        dword ptr [esi + 0x264], edi
45f694: lea        eax, [ebp - 0x120]
45f69a: push       eax
45f69b: push       dword ptr [esi + 0x260]
45f6a1: push       dword ptr [esi + 0x264]
45f6a7: push       dword ptr [ebp - 0x118]
45f6ad: call       0x447db0
45f6b2: add        esp, 0x10
45f6b5: test       eax, eax
45f6b7: je         0x45f76e
45f6bd: cmp        eax, 0x51
45f6c0: je         0x45f76e
45f6c6: push       0x4c4394
45f6cb: push       ebx
45f6cc: call       0x447c70
45f6d1: add        esp, 8
45f6d4: mov        eax, 7
45f6d9: pop        edi
45f6da: pop        esi
45f6db: pop        ebx
45f6dc: mov        ecx, dword ptr [ebp - 4]
45f6df: xor        ecx, ebp
45f6e1: call       0x44c771
45f6e6: mov        esp, ebp
45f6e8: pop        ebp
45f6e9: ret        
45f6ea: lea        eax, [ebp - 0x114]
45f6f0: push       eax
45f6f1: push       dword ptr [esi + 0x260]
45f6f7: push       dword ptr [esi + 0x264]
45f6fd: push       dword ptr [ebp - 0x118]
45f703: push       esi
45f704: call       0x4480a0
45f709: add        esp, 0x14
45f70c: test       eax, eax
45f70e: je         0x45f739
45f710: cmp        eax, 0x51
45f713: je         0x45f739
45f715: push       0x4c4048
45f71a: push       ebx
45f71b: call       0x447c70
45f720: add        esp, 8
45f723: mov        eax, 7
45f728: pop        edi
45f729: pop        esi
45f72a: pop        ebx
45f72b: mov        ecx, dword ptr [ebp - 4]
45f72e: xor        ecx, ebp
45f730: call       0x44c771
45f735: mov        esp, ebp
45f737: pop        ebp
45f738: ret        
45f739: mov        eax, dword ptr [esi + 0x260]
45f73f: mov        ecx, dword ptr [ebp - 0x114]
45f745: cmp        ecx, eax
45f747: je         0x45f684
45f74d: add        dword ptr [esi + 0x264], ecx
45f753: sub        eax, ecx
45f755: pop        edi
45f756: mov        dword ptr [esi + 0x260], eax
45f75c: xor        eax, eax
45f75e: pop        esi
45f75f: pop        ebx
45f760: mov        ecx, dword ptr [ebp - 4]
45f763: xor        ecx, ebp
45f765: call       0x44c771
45f76a: mov        esp, ebp
45f76c: pop        ebp
45f76d: ret        
45f76e: mov        eax, dword ptr [esi + 0x260]
45f774: mov        ecx, dword ptr [ebp - 0x120]
45f77a: cmp        ecx, eax
45f77c: jne        0x45f74d
45f77e: cmp        byte ptr [edi], 5
45f781: je         0x45f7a7
45f783: push       0x4c435c
45f788: push       ebx
45f789: call       0x447c70
45f78e: add        esp, 8
45f791: mov        eax, 7
45f796: pop        edi
45f797: pop        esi
45f798: pop        ebx
45f799: mov        ecx, dword ptr [ebp - 4]
45f79c: xor        ecx, ebp
45f79e: call       0x44c771
45f7a3: mov        esp, ebp
45f7a5: pop        ebp
45f7a6: ret        
45f7a7: mov        al, byte ptr [edi + 1]
45f7aa: test       al, al
45f7ac: je         0x45fad1
45f7b2: cmp        al, 2
45f7b4: jne        0x45f824
45f7b6: push       6
45f7b8: push       esi
45f7b9: call       0x460070
45f7be: add        esp, 8
45f7c1: mov        ecx, dword ptr [ebp - 0x12c]
45f7c7: test       ecx, ecx
45f7c9: je         0x45f8e4
45f7cf: cmp        dword ptr [ebp - 0x130], 0
45f7d6: je         0x45f8e4
45f7dc: mov        edx, ecx
45f7de: lea        ecx, [edx + 1]
45f7e1: mov        al, byte ptr [edx]
45f7e3: inc        edx
45f7e4: test       al, al
45f7e6: jne        0x45f7e1
45f7e8: sub        edx, ecx
45f7ea: mov        ecx, dword ptr [ebp - 0x130]
45f7f0: mov        dword ptr [ebp - 0x128], edx
45f7f6: lea        eax, [ecx + 1]
45f7f9: mov        dword ptr [ebp - 0x124], eax
45f7ff: nop        
45f800: mov        al, byte ptr [ecx]
45f802: inc        ecx
45f803: test       al, al
45f805: jne        0x45f800
45f807: sub        ecx, dword ptr [ebp - 0x124]
45f80d: mov        dword ptr [ebp - 0x108], ecx
45f813: mov        ecx, dword ptr [ebp - 0x12c]
45f819: mov        byte ptr [edi], 1
45f81c: mov        byte ptr [edi + 1], dl
45f81f: jmp        0x45f8fd
45f824: cmp        al, 1
45f826: jne        0x45f898
45f828: cmp        byte ptr [ebp - 0x109], 0
45f82f: je         0x45f874
45f831: push       5
45f833: push       esi
45f834: call       0x460070
45f839: push       esi
45f83a: push       dword ptr [ebp - 0x124]
45f840: call       0x47f680
45f845: add        esp, 0x10
45f848: test       eax, eax
45f84a: je         0x45ffff
45f850: push       0x4c3f48
45f855: push       ebx
45f856: call       0x447c70
45f85b: add        esp, 8
45f85e: mov        eax, 7
45f863: pop        edi
45f864: pop        esi
45f865: pop        ebx
45f866: mov        ecx, dword ptr [ebp - 4]
45f869: xor        ecx, ebp
45f86b: call       0x44c771
45f870: mov        esp, ebp
45f872: pop        ebp
45f873: ret        
45f874: push       0x4c44ac
45f879: push       ebx
45f87a: call       0x447c70
45f87f: add        esp, 8
45f882: mov        eax, 7
45f887: pop        edi
45f888: pop        esi
45f889: pop        ebx
45f88a: mov        ecx, dword ptr [ebp - 4]
45f88d: xor        ecx, ebp
45f88f: call       0x44c771
45f894: mov        esp, ebp
45f896: pop        ebp
45f897: ret        
45f898: cmp        al, 0xff
45f89a: jne        0x45f8c0
45f89c: push       0x4c444c
45f8a1: push       ebx
45f8a2: call       0x447c70
45f8a7: add        esp, 8
45f8aa: mov        eax, 7
45f8af: pop        edi
45f8b0: pop        esi
45f8b1: pop        ebx
45f8b2: mov        ecx, dword ptr [ebp - 4]
45f8b5: xor        ecx, ebp
45f8b7: call       0x44c771
45f8bc: mov        esp, ebp
45f8be: pop        ebp
45f8bf: ret        
45f8c0: push       0x4c4154
45f8c5: push       ebx
45f8c6: call       0x447c70
45f8cb: add        esp, 8
45f8ce: mov        eax, 7
45f8d3: pop        edi
45f8d4: pop        esi
45f8d5: pop        ebx
45f8d6: mov        ecx, dword ptr [ebp - 4]
45f8d9: xor        ecx, ebp
45f8db: call       0x44c771
45f8e0: mov        esp, ebp
45f8e2: pop        ebp
45f8e3: ret        
45f8e4: xor        eax, eax
45f8e6: mov        word ptr [edi], 1
45f8eb: xor        edx, edx
45f8ed: mov        dword ptr [ebp - 0x108], eax
45f8f3: mov        dword ptr [ebp - 0x128], edx
45f8f9: test       ecx, ecx
45f8fb: je         0x45f941
45f8fd: test       edx, edx
45f8ff: je         0x45f941
45f901: cmp        edx, 0xff
45f907: jb         0x45f92d
45f909: push       0x4c13d8
45f90e: push       ebx
45f90f: call       0x447c70
45f914: add        esp, 8
45f917: mov        eax, 0x2b
45f91c: pop        edi
45f91d: pop        esi
45f91e: pop        ebx
45f91f: mov        ecx, dword ptr [ebp - 4]
45f922: xor        ecx, ebp
45f924: call       0x44c771
45f929: mov        esp, ebp
45f92b: pop        ebp
45f92c: ret        
45f92d: push       edx
45f92e: push       ecx
45f92f: lea        eax, [edi + 2]
45f932: push       eax
45f933: call       0x485720
45f938: mov        edx, dword ptr [ebp - 0x128]
45f93e: add        esp, 0xc
45f941: mov        eax, dword ptr [ebp - 0x108]
45f947: lea        ecx, [edx + 2]
45f94a: mov        edx, dword ptr [ebp - 0x130]
45f950: mov        byte ptr [ecx + edi], al
45f953: inc        ecx
45f954: mov        dword ptr [ebp - 0x124], ecx
45f95a: test       edx, edx
45f95c: je         0x45f99b
45f95e: test       eax, eax
45f960: je         0x45f99b
45f962: cmp        eax, 0xff
45f967: jbe        0x45f98d
45f969: push       0x4c1404
45f96e: push       ebx
45f96f: call       0x447c70
45f974: add        esp, 8
45f977: mov        eax, 0x2b
45f97c: pop        edi
45f97d: pop        esi
45f97e: pop        ebx
45f97f: mov        ecx, dword ptr [ebp - 4]
45f982: xor        ecx, ebp
45f984: call       0x44c771
45f989: mov        esp, ebp
45f98b: pop        ebp
45f98c: ret        
45f98d: push       eax
45f98e: push       edx
45f98f: lea        eax, [ecx + edi]
45f992: push       eax
45f993: call       0x485720
45f998: add        esp, 0xc
45f99b: push       7
45f99d: push       esi
45f99e: call       0x460070
45f9a3: mov        eax, dword ptr [ebp - 0x108]
45f9a9: add        esp, 8
45f9ac: add        eax, dword ptr [ebp - 0x124]
45f9b2: mov        dword ptr [esi + 0x260], eax
45f9b8: mov        dword ptr [esi + 0x264], edi
45f9be: lea        eax, [ebp - 0x114]
45f9c4: push       eax
45f9c5: push       dword ptr [esi + 0x260]
45f9cb: push       dword ptr [esi + 0x264]
45f9d1: push       dword ptr [ebp - 0x118]
45f9d7: push       esi
45f9d8: call       0x4480a0
45f9dd: add        esp, 0x14
45f9e0: test       eax, eax
45f9e2: je         0x45fa0d
45f9e4: cmp        eax, 0x51
45f9e7: je         0x45fa0d
45f9e9: push       0x4c3fec
45f9ee: push       ebx
45f9ef: call       0x447c70
45f9f4: add        esp, 8
45f9f7: mov        eax, 7
45f9fc: pop        edi
45f9fd: pop        esi
45f9fe: pop        ebx
45f9ff: mov        ecx, dword ptr [ebp - 4]
45fa02: xor        ecx, ebp
45fa04: call       0x44c771
45fa09: mov        esp, ebp
45fa0b: pop        ebp
45fa0c: ret        
45fa0d: mov        eax, dword ptr [esi + 0x260]
45fa13: mov        ecx, dword ptr [ebp - 0x114]
45fa19: cmp        eax, ecx
45fa1b: jne        0x45f74d
45fa21: push       8
45fa23: push       esi
45fa24: mov        dword ptr [esi + 0x264], edi
45fa2a: mov        dword ptr [esi + 0x260], 2
45fa34: call       0x460070
45fa39: add        esp, 8
45fa3c: lea        eax, [ebp - 0x120]
45fa42: push       eax
45fa43: push       dword ptr [esi + 0x260]
45fa49: push       dword ptr [esi + 0x264]
45fa4f: push       dword ptr [ebp - 0x118]
45fa55: call       0x447db0
45fa5a: add        esp, 0x10
45fa5d: test       eax, eax
45fa5f: je         0x45fa8a
45fa61: cmp        eax, 0x51
45fa64: je         0x45fa8a
45fa66: push       0x4c42f8
45fa6b: push       ebx
45fa6c: call       0x447c70
45fa71: add        esp, 8
45fa74: mov        eax, 7
45fa79: pop        edi
45fa7a: pop        esi
45fa7b: pop        ebx
45fa7c: mov        ecx, dword ptr [ebp - 4]
45fa7f: xor        ecx, ebp
45fa81: call       0x44c771
45fa86: mov        esp, ebp
45fa88: pop        ebp
45fa89: ret        
45fa8a: mov        eax, dword ptr [esi + 0x260]
45fa90: mov        ecx, dword ptr [ebp - 0x120]
45fa96: cmp        ecx, eax
45fa98: jne        0x45f74d
45fa9e: mov        al, byte ptr [edi + 1]
45faa1: test       al, al
45faa3: je         0x45fad1
45faa5: movzx      eax, al
45faa8: push       eax
45faa9: movzx      eax, byte ptr [edi]
45faac: push       eax
45faad: push       0x4c4680
45fab2: push       ebx
45fab3: call       0x447c70
45fab8: add        esp, 0x10
45fabb: mov        eax, 7
45fac0: pop        edi
45fac1: pop        esi
45fac2: pop        ebx
45fac3: mov        ecx, dword ptr [ebp - 4]
45fac6: xor        ecx, ebp
45fac8: call       0x44c771
45facd: mov        esp, ebp
45facf: pop        ebp
45fad0: ret        
... (416 more instructions in this function)
```

## Function #32 @ `0x468da0` — 897 insns, 2869 B

```asm
468da0: push       ebp
468da1: mov        ebp, esp
468da3: sub        esp, 0x508
468da9: mov        eax, dword ptr [0x4d2340]
468dae: xor        eax, ebp
468db0: mov        dword ptr [ebp - 4], eax
468db3: push       ebx
468db4: mov        ebx, dword ptr [ebp + 8]
468db7: push       esi
468db8: mov        esi, ebx
468dba: push       edi
468dbb: mov        edi, dword ptr [ebp + 0xc]
468dbe: lea        ecx, [esi + 1]
468dc1: mov        al, byte ptr [esi]
468dc3: inc        esi
468dc4: test       al, al
468dc6: jne        0x468dc1
468dc8: sub        esi, ecx
468dca: cmp        dword ptr [edi], 0
468dcd: je         0x468eab
468dd3: mov        ecx, ebx
468dd5: mov        dword ptr [ebp - 0x508], ecx
468ddb: nop        dword ptr [eax + eax]
468de0: mov        al, byte ptr [ecx]
468de2: test       al, al
468de4: je         0x468e09
468de6: movzx      eax, al
468de9: push       eax
468dea: call       0x467a20
468def: mov        ecx, dword ptr [ebp - 0x508]
468df5: add        esp, 4
468df8: test       eax, eax
468dfa: je         0x468e09
468dfc: inc        ecx
468dfd: mov        dword ptr [ebp - 0x508], ecx
468e03: mov        al, byte ptr [ecx]
468e05: test       al, al
468e07: jne        0x468de6
468e09: lea        eax, [ebp - 0x508]
468e0f: push       eax
468e10: lea        eax, [ebp - 0x504]
468e16: push       eax
468e17: lea        eax, [ebp - 0x104]
468e1d: push       eax
468e1e: push       ecx
468e1f: call       0x482bf0
468e24: add        esp, 0x10
468e27: test       al, al
468e29: je         0x468ed4
468e2f: lea        eax, [ebp - 0x104]
468e35: push       0x4c1c88
468e3a: push       eax
468e3b: call       0x44a850
468e40: add        esp, 8
468e43: test       eax, eax
468e45: je         0x468e5f
468e47: lea        eax, [ebp - 0x504]
468e4d: push       0x4c16a8
468e52: push       eax
468e53: call       0x44a850
468e58: add        esp, 8
468e5b: test       eax, eax
468e5d: jne        0x468ea2
468e5f: mov        ecx, dword ptr [ebp - 0x508]
468e65: mov        al, byte ptr [ecx]
468e67: test       al, al
468e69: je         0x468e93
468e6b: nop        dword ptr [eax + eax]
468e70: movzx      eax, al
468e73: push       eax
468e74: call       0x467a20
468e79: mov        ecx, dword ptr [ebp - 0x508]
468e7f: add        esp, 4
468e82: test       eax, eax
468e84: je         0x468e93
468e86: inc        ecx
468e87: mov        dword ptr [ebp - 0x508], ecx
468e8d: mov        al, byte ptr [ecx]
468e8f: test       al, al
468e91: jne        0x468e70
468e93: cmp        byte ptr [ecx], 0x2c
468e96: jne        0x468de0
468e9c: inc        ecx
468e9d: jmp        0x468dd5
468ea2: push       edi
468ea3: call       0x469680
468ea8: add        esp, 4
468eab: lea        eax, [esi + 1]
468eae: push       eax
468eaf: push       ebx
468eb0: call       0x447b20
468eb5: add        esp, 8
468eb8: mov        dword ptr [edi], eax
468eba: test       eax, eax
468ebc: jne        0x468eea
468ebe: pop        edi
468ebf: pop        esi
468ec0: mov        eax, 0x1b
468ec5: pop        ebx
468ec6: mov        ecx, dword ptr [ebp - 4]
468ec9: xor        ecx, ebp
468ecb: call       0x44c771
468ed0: mov        esp, ebp
468ed2: pop        ebp
468ed3: ret        
468ed4: pop        edi
468ed5: pop        esi
468ed6: mov        eax, 0x43
468edb: pop        ebx
468edc: mov        ecx, dword ptr [ebp - 4]
468edf: xor        ecx, ebp
468ee1: call       0x44c771
468ee6: mov        esp, ebp
468ee8: pop        ebp
468ee9: ret        
468eea: mov        ecx, dword ptr [ebp - 4]
468eed: xor        eax, eax
468eef: mov        dword ptr [edi + 4], esi
468ef2: xor        ecx, ebp
468ef4: pop        edi
468ef5: pop        esi
468ef6: pop        ebx
468ef7: call       0x44c771
468efc: mov        esp, ebp
468efe: pop        ebp
468eff: ret        
468f00: push       ebp
468f01: mov        ebp, esp
468f03: sub        esp, 0xc0
468f09: mov        eax, dword ptr [0x4d2340]
468f0e: xor        eax, ebp
468f10: mov        dword ptr [ebp - 4], eax
468f13: mov        eax, dword ptr [ebp + 8]
468f16: mov        dword ptr [ebp - 0x60], eax
468f19: mov        eax, dword ptr [ebp + 0xc]
468f1c: mov        dword ptr [ebp - 0x48], eax
468f1f: mov        eax, dword ptr [ebp + 0x10]
468f22: mov        dword ptr [ebp - 0x54], eax
468f25: mov        eax, dword ptr [ebp + 0x18]
468f28: mov        dword ptr [ebp - 0x64], eax
468f2b: mov        eax, dword ptr [ebp + 0x20]
468f2e: mov        dword ptr [ebp - 0x80], eax
468f31: mov        eax, dword ptr [ebp + 0x24]
468f34: push       ebx
468f35: mov        ebx, dword ptr [ebp + 0x14]
468f38: mov        dword ptr [ebp - 0x84], eax
468f3e: xor        eax, eax
468f40: push       esi
468f41: push       edi
468f42: mov        edi, dword ptr [ebp + 0x1c]
468f45: mov        dword ptr [ebp - 0x5c], eax
468f48: lea        eax, [ebp - 0x7c]
468f4b: push       eax
468f4c: mov        eax, dword ptr [0x4d4f5c]
468f51: push       0x4c7544
468f56: mov        dword ptr [ebp - 0x50], ebx
468f59: mov        esi, dword ptr [eax + 0x44]
468f5c: mov        ecx, esi
468f5e: call       dword ptr [0x4cb9d8]
468f64: call       esi
468f66: test       eax, eax
468f68: je         0x468f80
468f6a: pop        edi
468f6b: pop        esi
468f6c: mov        eax, 4
468f71: pop        ebx
468f72: mov        ecx, dword ptr [ebp - 4]
468f75: xor        ecx, ebp
468f77: call       0x44c771
468f7c: mov        esp, ebp
468f7e: pop        ebp
468f7f: ret        
468f80: mov        eax, dword ptr [ebp - 0x7c]
468f83: push       eax
468f84: mov        ecx, dword ptr [eax + 8]
468f87: mov        eax, dword ptr [0x4d4f5c]
468f8c: mov        dword ptr [ebp - 0x58], ecx
468f8f: mov        esi, dword ptr [eax + 0x40]
468f92: mov        ecx, esi
468f94: call       dword ptr [0x4cb9d8]
468f9a: call       esi
468f9c: push       dword ptr [ebp - 0x58]
468f9f: mov        esi, dword ptr [0x4d2294]
468fa5: mov        ecx, esi
468fa7: call       dword ptr [0x4cb9d8]
468fad: call       esi
468faf: mov        esi, eax
468fb1: add        esp, 4
468fb4: mov        dword ptr [ebp - 0x4c], esi
468fb7: test       esi, esi
468fb9: je         0x4692fe
468fbf: cmp        dword ptr [ebp - 0x48], 0
468fc3: mov        ecx, dword ptr [edi + 0xc]
468fc6: je         0x468fd2
468fc8: test       ecx, ecx
468fca: je         0x46908f
468fd0: jmp        0x468fda
468fd2: test       ecx, ecx
468fd4: jne        0x46908f
468fda: cmp        dword ptr [ebp - 0x54], 0
468fde: lea        edx, [edi + 0x10]
468fe1: mov        eax, dword ptr [edx]
468fe3: je         0x468fef
468fe5: test       eax, eax
468fe7: je         0x46908f
468fed: jmp        0x468ff7
468fef: test       eax, eax
468ff1: jne        0x46908f
468ff7: cmp        dword ptr [ebp - 0x48], 0
468ffb: je         0x469040
468ffd: test       ecx, ecx
468fff: je         0x469040
469001: mov        edx, dword ptr [ebp - 0x48]
469004: mov        bl, byte ptr [edx]
469006: cmp        bl, byte ptr [ecx]
469008: mov        byte ptr [ebp - 0x41], bl
46900b: mov        ebx, dword ptr [ebp - 0x50]
46900e: jne        0x469034
469010: cmp        byte ptr [ebp - 0x41], 0
469014: je         0x469030
469016: mov        bl, byte ptr [edx + 1]
469019: cmp        bl, byte ptr [ecx + 1]
46901c: mov        byte ptr [ebp - 0x41], bl
46901f: mov        ebx, dword ptr [ebp - 0x50]
469022: jne        0x469034
469024: add        edx, 2
469027: add        ecx, 2
46902a: cmp        byte ptr [ebp - 0x41], 0
46902e: jne        0x469004
469030: xor        ecx, ecx
469032: jmp        0x469039
469034: sbb        ecx, ecx
469036: or         ecx, 1
469039: test       ecx, ecx
46903b: jne        0x46908f
46903d: lea        edx, [edi + 0x10]
469040: mov        ecx, dword ptr [ebp - 0x54]
469043: mov        dword ptr [ebp - 0x50], edx
469046: test       ecx, ecx
469048: je         0x469108
46904e: mov        dword ptr [ebp - 0x50], edx
469051: test       eax, eax
469053: je         0x469108
469059: nop        dword ptr [eax]
469060: mov        dl, byte ptr [ecx]
469062: cmp        dl, byte ptr [eax]
469064: jne        0x469080
469066: test       dl, dl
469068: je         0x46907c
46906a: mov        dl, byte ptr [ecx + 1]
46906d: cmp        dl, byte ptr [eax + 1]
469070: jne        0x469080
469072: add        ecx, 2
469075: add        eax, 2
469078: test       dl, dl
46907a: jne        0x469060
46907c: xor        eax, eax
46907e: jmp        0x469085
469080: sbb        eax, eax
469082: or         eax, 1
469085: lea        ecx, [edi + 0x10]
469088: mov        dword ptr [ebp - 0x50], ecx
46908b: test       eax, eax
46908d: je         0x469108
46908f: mov        eax, dword ptr [edi + 8]
469092: test       eax, eax
469094: je         0x4690c6
469096: push       eax
469097: mov        eax, dword ptr [0x4d4f5c]
46909c: mov        esi, dword ptr [eax + 0x24]
46909f: mov        ecx, esi
4690a1: call       dword ptr [0x4cb9d8]
4690a7: call       esi
4690a9: push       dword ptr [edi + 8]
4690ac: mov        esi, dword ptr [0x4d2298]
4690b2: mov        ecx, esi
4690b4: call       dword ptr [0x4cb9d8]
4690ba: call       esi
4690bc: add        esp, 4
4690bf: mov        dword ptr [edi + 8], 0
4690c6: push       dword ptr [edi + 0xc]
4690c9: mov        esi, dword ptr [0x4d2298]
4690cf: mov        ecx, esi
4690d1: call       dword ptr [0x4cb9d8]
4690d7: call       esi
4690d9: add        esp, 4
4690dc: mov        dword ptr [edi + 0xc], 0
4690e3: mov        esi, dword ptr [0x4d2298]
4690e9: lea        eax, [edi + 0x10]
4690ec: mov        ecx, esi
4690ee: mov        dword ptr [ebp - 0x50], eax
4690f1: push       dword ptr [eax]
4690f3: call       dword ptr [0x4cb9d8]
4690f9: call       esi
4690fb: mov        esi, dword ptr [ebp - 0x4c]
4690fe: add        esp, 4
469101: mov        dword ptr [edi + 0x10], 0
469108: mov        eax, dword ptr [edi + 8]
46910b: test       eax, eax
46910d: je         0x4691ec
469113: mov        ecx, ebx
469115: mov        dword ptr [ebp - 0x78], 0
46911c: lea        eax, [ebp - 0x40]
46911f: mov        dword ptr [ebp - 0x74], 5
469126: mov        dword ptr [ebp - 0x70], eax
469129: mov        dword ptr [ebp - 0x3c], 2
469130: mov        dword ptr [ebp - 0x38], 0
469137: lea        edx, [ecx + 1]
46913a: mov        dword ptr [ebp - 0x40], 0
469141: mov        dword ptr [ebp - 0x30], 3
469148: mov        dword ptr [ebp - 0x2c], ebx
46914b: nop        dword ptr [eax + eax]
469150: mov        al, byte ptr [ecx]
469152: inc        ecx
469153: test       al, al
469155: jne        0x469150
469157: sub        ecx, edx
469159: push       ecx
46915a: call       0x44a1f0
46915f: mov        dword ptr [ebp - 0x34], eax
469162: add        esp, 4
469165: mov        eax, dword ptr [ebp - 0x64]
469168: mov        ecx, eax
46916a: mov        dword ptr [ebp - 0x24], 3
469171: mov        dword ptr [ebp - 0x20], eax
469174: lea        edx, [ecx + 1]
469177: mov        al, byte ptr [ecx]
469179: inc        ecx
46917a: test       al, al
46917c: jne        0x469177
46917e: sub        ecx, edx
469180: push       ecx
469181: call       0x44a1f0
469186: push       dword ptr [ebp - 0x58]
469189: mov        dword ptr [ebp - 0x28], eax
46918c: mov        dword ptr [ebp - 0x18], 3
469193: mov        dword ptr [ebp - 0x14], 0
46919a: mov        dword ptr [ebp - 0x1c], 0
4691a1: mov        dword ptr [ebp - 0xc], 9
4691a8: mov        dword ptr [ebp - 8], esi
4691ab: call       0x44a1f0
4691b0: add        esp, 8
4691b3: mov        dword ptr [ebp - 0x10], eax
4691b6: lea        eax, [ebp - 0x78]
4691b9: push       0
4691bb: push       eax
4691bc: mov        eax, dword ptr [0x4d4f5c]
4691c1: push       0
4691c3: push       dword ptr [edi + 8]
4691c6: mov        esi, dword ptr [eax + 0x38]
4691c9: mov        ecx, esi
4691cb: call       dword ptr [0x4cb9d8]
4691d1: call       esi
4691d3: test       eax, eax
4691d5: jne        0x469279
4691db: mov        eax, dword ptr [ebp - 0x10]
4691de: mov        dword ptr [ebp - 0x5c], eax
4691e1: mov        eax, dword ptr [edi + 8]
4691e4: test       eax, eax
4691e6: jne        0x469616
4691ec: push       dword ptr [edi + 0xc]
4691ef: mov        esi, dword ptr [0x4d2298]
4691f5: mov        ecx, esi
4691f7: call       dword ptr [0x4cb9d8]
4691fd: call       esi
4691ff: mov        eax, dword ptr [ebp - 0x50]
469202: add        esp, 4
469205: mov        dword ptr [edi + 0xc], 0
46920c: mov        esi, dword ptr [0x4d2298]
469212: mov        ecx, esi
469214: push       dword ptr [eax]
469216: call       dword ptr [0x4cb9d8]
46921c: call       esi
46921e: mov        eax, dword ptr [ebp - 0x50]
469221: add        esp, 4
469224: mov        esi, dword ptr [ebp - 0x48]
469227: mov        dword ptr [eax], 0
46922d: test       esi, esi
46922f: je         0x4692c1
469235: cmp        byte ptr [esi], 0
469238: je         0x4692c1
46923e: lea        eax, [ebp - 0xc0]
469244: push       eax
469245: push       dword ptr [ebp - 0x54]
469248: push       esi
469249: call       0x469980
46924e: add        esp, 0xc
469251: test       eax, eax
469253: jne        0x4692e7
469259: lea        eax, [ebp - 0xc0]
46925f: push       eax
469260: push       dword ptr [edi]
469262: call       0x469720
469267: add        esp, 8
46926a: test       eax, eax
46926c: jne        0x4692e7
46926e: lea        eax, [ebp - 0xc0]
469274: mov        dword ptr [ebp - 0x48], eax
469277: jmp        0x4692cc
469279: push       eax
46927a: push       0x4c51a8
46927f: push       dword ptr [ebp - 0x60]
469282: call       0x447bb0
469287: mov        eax, dword ptr [0x4d4f5c]
46928c: add        esp, 0xc
46928f: mov        esi, dword ptr [eax + 0x24]
469292: mov        ecx, esi
469294: push       dword ptr [edi + 8]
469297: call       dword ptr [0x4cb9d8]
46929d: call       esi
46929f: push       dword ptr [edi + 8]
4692a2: mov        esi, dword ptr [0x4d2298]
4692a8: mov        ecx, esi
4692aa: call       dword ptr [0x4cb9d8]
4692b0: call       esi
4692b2: add        esp, 4
4692b5: mov        dword ptr [edi + 8], 0
4692bc: jmp        0x4691ec
4692c1: mov        dword ptr [ebp - 0x48], 0
4692c8: test       esi, esi
4692ca: je         0x469314
4692cc: push       esi
4692cd: mov        esi, dword ptr [0x4d22a0]
4692d3: mov        ecx, esi
4692d5: call       dword ptr [0x4cb9d8]
4692db: call       esi
4692dd: add        esp, 4
4692e0: mov        dword ptr [edi + 0xc], eax
4692e3: test       eax, eax
4692e5: jne        0x469314
4692e7: mov        eax, dword ptr [ebp - 0x4c]
4692ea: push       eax
4692eb: mov        esi, dword ptr [0x4d2298]
4692f1: mov        ecx, esi
4692f3: call       dword ptr [0x4cb9d8]
4692f9: call       esi
4692fb: add        esp, 4
4692fe: pop        edi
4692ff: pop        esi
469300: mov        eax, 0x1b
469305: pop        ebx
469306: mov        ecx, dword ptr [ebp - 4]
469309: xor        ecx, ebp
46930b: call       0x44c771
469310: mov        esp, ebp
469312: pop        ebp
469313: ret        
469314: mov        eax, dword ptr [ebp - 0x54]
469317: test       eax, eax
469319: je         0x46936e
46931b: mov        esi, dword ptr [0x4d22a0]
469321: mov        ecx, esi
469323: push       eax
469324: call       dword ptr [0x4cb9d8]
46932a: call       esi
46932c: mov        ecx, dword ptr [ebp - 0x50]
46932f: add        esp, 4
469332: mov        dword ptr [ecx], eax
469334: test       eax, eax
469336: jne        0x46936e
469338: mov        eax, dword ptr [ebp - 0x4c]
46933b: mov        esi, dword ptr [0x4d2298]
469341: mov        ecx, esi
469343: push       eax
469344: call       dword ptr [0x4cb9d8]
46934a: call       esi
46934c: mov        esi, dword ptr [0x4d2298]
469352: add        esp, 4
469355: mov        ecx, esi
469357: push       dword ptr [edi + 0xc]
46935a: call       dword ptr [0x4cb9d8]
469360: call       esi
469362: add        esp, 4
469365: mov        dword ptr [edi + 0xc], 0
46936c: jmp        0x4692fe
46936e: lea        eax, [ebp - 0xa4]
469374: push       eax
469375: lea        eax, [ebp - 0x6c]
469378: push       eax
469379: mov        eax, dword ptr [0x4d4f5c]
46937e: push       0
469380: push       0
469382: push       dword ptr [ebp - 0x48]
469385: mov        esi, dword ptr [eax + 0xc]
469388: mov        ecx, esi
46938a: push       0
46938c: push       2
46938e: push       0x4c7544
469393: push       0
469395: call       dword ptr [0x4cb9d8]
46939b: call       esi
46939d: test       eax, eax
46939f: je         0x4693d9
4693a1: push       dword ptr [ebp - 0x48]
4693a4: call       0x469b20
4693a9: mov        eax, dword ptr [ebp - 0x4c]
4693ac: add        esp, 4
4693af: mov        esi, dword ptr [0x4d2298]
4693b5: mov        ecx, esi
4693b7: push       eax
... (397 more instructions in this function)
```

## Function #33 @ `0x4246f0` — 878 insns, 3268 B

```asm
4246f0: push       ebp
4246f1: mov        ebp, esp
4246f3: push       ebx
4246f4: push       edi
4246f5: push       esi
4246f6: sub        esp, 0xb8
4246fc: mov        esi, dword ptr [ebp + 8]
4246ff: mov        dword ptr [ebp - 0x1c], esp
424702: mov        dword ptr [ebp - 0x10], 0xffffffff
424709: lea        eax, [ebp - 0x18]
42470c: mov        dword ptr [ebp - 0x14], 0x42a140
424713: mov        edx, dword ptr fs:[0]
42471a: mov        dword ptr [ebp - 0x18], edx
42471d: mov        dword ptr fs:[0], eax
424723: xorps      xmm0, xmm0
424726: movups     xmmword ptr [ebp - 0x3c], xmm0
42472a: mov        dword ptr [ebp - 0x2c], 0
424731: mov        dword ptr [ebp - 0x28], 7
424738: movups     xmmword ptr [ebp - 0xc0], xmm0
42473f: mov        dword ptr [ebp - 0xb0], 0
424749: mov        dword ptr [ebp - 0xac], 7
424753: mov        dword ptr [ebp - 0x24], ecx
424756: mov        eax, dword ptr [ecx + 8]
424759: mov        eax, dword ptr [eax + 0x18]
42475c: mov        dword ptr [ebp - 0x20], eax
42475f: mov        dword ptr [esi + 0x10], 0
424766: cmp        dword ptr [esi + 0x14], 8
42476a: mov        eax, esi
42476c: jb         0x424770
42476e: mov        eax, dword ptr [esi]
424770: mov        word ptr [eax], 0
424775: xorps      xmm1, xmm1
424778: movsd      qword ptr [ebp - 0x94], xmm1
424780: movups     xmmword ptr [ebp - 0xa4], xmm0
424787: mov        dword ptr [ebp - 0x10], 0
42478e: lea        ecx, [ebp - 0xa4]
424794: push       0x14
424796: push       0x4bd24c
42479b: call       0x405940
4247a0: mov        dword ptr [ebp - 0x10], 5
4247a7: lea        eax, [ebp - 0xc0]
4247ad: push       eax
4247ae: lea        eax, [ebp - 0xa4]
4247b4: push       eax
4247b5: call       0x430f00
4247ba: add        esp, 8
4247bd: mov        eax, dword ptr [ebp - 0x90]
4247c3: cmp        eax, 8
4247c6: jb         0x424801
4247c8: mov        ecx, dword ptr [ebp - 0xa4]
4247ce: lea        esi, [eax*2 + 2]
4247d5: cmp        esi, 0x1000
4247db: jb         0x4247f7
4247dd: mov        edx, dword ptr [ecx - 4]
4247e0: add        ecx, -4
4247e3: sub        ecx, edx
4247e5: cmp        ecx, 0x20
4247e8: jae        0x424fc7
4247ee: add        eax, eax
4247f0: add        eax, 0x25
4247f3: mov        esi, eax
4247f5: mov        ecx, edx
4247f7: push       esi
4247f8: push       ecx
4247f9: call       0x44c724
4247fe: add        esp, 8
424801: xorps      xmm0, xmm0
424804: movsd      qword ptr [ebp - 0x94], xmm0
42480c: xorps      xmm0, xmm0
42480f: movups     xmmword ptr [ebp - 0xa4], xmm0
424816: mov        dword ptr [ebp - 0x10], 0
42481d: lea        ecx, [ebp - 0xa4]
424823: push       0x14
424825: push       0x4bd24c
42482a: call       0x405940
42482f: mov        dword ptr [ebp - 0x10], 4
424836: push       0
424838: push       0x1d4c
42483d: lea        eax, [ebp - 0xa4]
424843: push       eax
424844: call       0x430bc0
424849: add        esp, 0xc
42484c: mov        ebx, eax
42484e: mov        eax, dword ptr [ebp - 0x90]
424854: cmp        eax, 8
424857: jb         0x424892
424859: mov        ecx, dword ptr [ebp - 0xa4]
42485f: lea        esi, [eax*2 + 2]
424866: cmp        esi, 0x1000
42486c: jb         0x424888
42486e: mov        edx, dword ptr [ecx - 4]
424871: add        ecx, -4
424874: sub        ecx, edx
424876: cmp        ecx, 0x20
424879: jae        0x424fc7
42487f: add        eax, eax
424881: add        eax, 0x25
424884: mov        esi, eax
424886: mov        ecx, edx
424888: push       esi
424889: push       ecx
42488a: call       0x44c724
42488f: add        esp, 8
424892: test       bl, bl
424894: je         0x4248e8
424896: mov        edx, dword ptr [ebp - 0x20]
424899: test       edx, edx
42489b: mov        ecx, dword ptr [ebp + 8]
42489e: je         0x4248b3
4248a0: mov        eax, dword ptr [ebp - 0x24]
4248a3: mov        eax, dword ptr [eax + 8]
4248a6: cmp        dword ptr [eax + 0x18], 0x5ffffe5
4248ad: jb         0x42499a
4248b3: cmp        dword ptr [ecx + 0x14], 0x14
4248b7: jae        0x42495d
4248bd: mov        dword ptr [ebp - 0x10], 0
4248c4: sub        esp, 0xc
4248c7: movzx      eax, byte ptr [ebp - 0xa4]
4248ce: mov        byte ptr [esp + 4], al
4248d2: mov        dword ptr [esp + 8], 0x4beb0c
4248da: mov        dword ptr [esp], 0x14
4248e1: call       0x40b4b0
4248e6: jmp        0x42491a
4248e8: mov        ecx, dword ptr [ebp + 8]
4248eb: cmp        dword ptr [ecx + 0x14], 0x12
4248ef: jae        0x424926
4248f1: mov        dword ptr [ebp - 0x10], 0
4248f8: sub        esp, 0xc
4248fb: movzx      eax, byte ptr [ebp - 0xa4]
424902: mov        byte ptr [esp + 4], al
424906: mov        dword ptr [esp + 8], 0x4bd1bc
42490e: mov        dword ptr [esp], 0x12
424915: call       0x40b4b0
42491a: mov        dword ptr [ebp - 0x10], 0
424921: jmp        0x424e1f
424926: mov        eax, dword ptr [ecx]
424928: mov        dword ptr [ecx + 0x10], 0x12
42492f: movups     xmm0, xmmword ptr [0x4bd1cc]
424936: movups     xmmword ptr [eax + 0x10], xmm0
42493a: movups     xmm0, xmmword ptr [0x4bd1bc]
424941: movups     xmmword ptr [eax], xmm0
424944: mov        dword ptr [eax + 0x20], 0x740075
42494b: mov        word ptr [eax + 0x24], 0
424951: mov        dword ptr [ebp - 0x10], 0
424958: jmp        0x424e1f
42495d: mov        eax, dword ptr [ecx]
42495f: mov        dword ptr [ecx + 0x10], 0x14
424966: movsd      xmm0, qword ptr [0x4beb2c]
42496e: movsd      qword ptr [eax + 0x20], xmm0
424973: movups     xmm0, xmmword ptr [0x4beb1c]
42497a: movups     xmmword ptr [eax + 0x10], xmm0
42497e: movups     xmm0, xmmword ptr [0x4beb0c]
424985: movups     xmmword ptr [eax], xmm0
424988: mov        word ptr [eax + 0x28], 0
42498e: mov        dword ptr [ebp - 0x10], 0
424995: jmp        0x424e1f
42499a: cmp        edx, 1
42499d: je         0x424a14
42499f: mov        edx, dword ptr [ebp - 0x20]
4249a2: lea        ecx, [edx + edx*2]
4249a5: neg        ecx
4249a7: add        cl, byte ptr [eax + edx + 0x1b]
4249ab: add        cl, 3
4249ae: mov        byte ptr [eax + edx + 0x1b], cl
4249b2: mov        ecx, edx
4249b4: add        ecx, -2
4249b7: je         0x424a06
4249b9: mov        edx, dword ptr [ebp - 0x20]
4249bc: test       dl, 1
4249bf: je         0x4249d1
4249c1: lea        ecx, [ecx + ecx*2]
4249c4: neg        ecx
4249c6: sub        cl, byte ptr [eax + edx + 0x1b]
4249ca: add        byte ptr [eax + edx + 0x1a], cl
4249ce: lea        ecx, [edx - 3]
4249d1: cmp        edx, 3
4249d4: je         0x424a06
4249d6: lea        edx, [ecx + ecx*2]
4249d9: neg        edx
4249db: nop        dword ptr [eax + eax]
4249e0: movzx      ebx, byte ptr [eax + ecx + 0x1c]
4249e5: sub        bl, byte ptr [eax + ecx + 0x1d]
4249e9: add        bl, dl
4249eb: mov        byte ptr [eax + ecx + 0x1c], bl
4249ef: mov        bh, dl
4249f1: sub        bh, bl
4249f3: add        bh, byte ptr [eax + ecx + 0x1b]
4249f7: add        bh, 3
4249fa: mov        byte ptr [eax + ecx + 0x1b], bh
4249fe: add        dl, 6
424a01: add        ecx, -2
424a04: jne        0x4249e0
424a06: movzx      ecx, byte ptr [eax + 0x1d]
424a0a: sub        byte ptr [eax + 0x1c], cl
424a0d: mov        dword ptr [ebp - 0x10], 0
424a14: mov        dword ptr [ebp - 0x10], 0
424a1b: lea        eax, [ebp - 0x3c]
424a1e: push       eax
424a1f: push       1
424a21: push       1
424a23: call       0x431a30
424a28: add        esp, 0xc
424a2b: test       al, al
424a2d: je         0x424ab7
424a33: cmp        dword ptr [ebp - 0x28], 8
424a37: lea        esi, [ebp - 0x3c]
424a3a: mov        eax, esi
424a3c: jb         0x424a41
424a3e: mov        eax, dword ptr [ebp - 0x3c]
424a41: push       0x80
424a46: push       eax
424a47: call       dword ptr [0x4cc114]  ; KERNEL32.dll!SetFileAttributesW
424a4d: cmp        dword ptr [ebp - 0x28], 8
424a51: mov        edi, dword ptr [ebp - 0x20]
424a54: jb         0x424a59
424a56: mov        esi, dword ptr [ebp - 0x3c]
424a59: sub        esp, 0x1c
424a5c: movaps     xmm0, xmmword ptr [0x4b1920]
424a63: movups     xmmword ptr [esp + 4], xmm0
424a68: mov        dword ptr [esp], esi
424a6b: mov        dword ptr [esp + 0x18], 0
424a73: mov        dword ptr [esp + 0x14], 0x80
424a7b: call       dword ptr [0x4cbf48]  ; KERNEL32.dll!CreateFileW
424a81: mov        esi, eax
424a83: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424a89: mov        ecx, esi
424a8b: not        ecx
424a8d: mov        edx, eax
424a8f: xor        edx, 0x20
424a92: or         edx, ecx
424a94: jne        0x424bd6
424a9a: push       0x1388
424a9f: call       dword ptr [0x4cc128]  ; KERNEL32.dll!Sleep
424aa5: cmp        dword ptr [ebp - 0x28], 8
424aa9: jb         0x424b3c
424aaf: mov        eax, dword ptr [ebp - 0x3c]
424ab2: jmp        0x424b3f
424ab7: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424abd: push       eax
424abe: push       0x4be632
424ac3: lea        eax, [ebp - 0xa4]
424ac9: push       eax
424aca: call       0x42a590
424acf: add        esp, 0xc
424ad2: mov        edi, dword ptr [ebp + 8]
424ad5: lea        eax, [ebp - 0xa4]
424adb: cmp        edi, eax
424add: je         0x424ddb
424ae3: mov        eax, dword ptr [edi + 0x14]
424ae6: cmp        eax, 8
424ae9: jb         0x424b20
424aeb: mov        ecx, dword ptr [edi]
424aed: lea        esi, [eax*2 + 2]
424af4: cmp        esi, 0x1000
424afa: jb         0x424b16
424afc: mov        edx, dword ptr [ecx - 4]
424aff: add        ecx, -4
424b02: sub        ecx, edx
424b04: cmp        ecx, 0x20
424b07: jae        0x424fc7
424b0d: add        eax, eax
424b0f: add        eax, 0x25
424b12: mov        esi, eax
424b14: mov        ecx, edx
424b16: push       esi
424b17: push       ecx
424b18: call       0x44c724
424b1d: add        esp, 8
424b20: movsd      xmm0, qword ptr [ebp - 0x94]
424b28: movsd      qword ptr [edi + 0x10], xmm0
424b2d: movups     xmm0, xmmword ptr [ebp - 0xa4]
424b34: movups     xmmword ptr [edi], xmm0
424b37: jmp        0x424e1f
424b3c: lea        eax, [ebp - 0x3c]
424b3f: sub        esp, 0x1c
424b42: movaps     xmm0, xmmword ptr [0x4b1920]
424b49: movups     xmmword ptr [esp + 4], xmm0
424b4e: mov        dword ptr [esp], eax
424b51: mov        dword ptr [esp + 0x18], 0
424b59: mov        dword ptr [esp + 0x14], 0x80
424b61: call       dword ptr [0x4cbf48]  ; KERNEL32.dll!CreateFileW
424b67: mov        esi, eax
424b69: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424b6f: mov        ecx, esi
424b71: not        ecx
424b73: mov        edx, eax
424b75: xor        edx, 0x20
424b78: or         edx, ecx
424b7a: jne        0x424bd6
424b7c: push       0x1388
424b81: call       dword ptr [0x4cc128]  ; KERNEL32.dll!Sleep
424b87: cmp        dword ptr [ebp - 0x28], 8
424b8b: jb         0x424b92
424b8d: mov        eax, dword ptr [ebp - 0x3c]
424b90: jmp        0x424b95
424b92: lea        eax, [ebp - 0x3c]
424b95: sub        esp, 0x1c
424b98: movaps     xmm0, xmmword ptr [0x4b1920]
424b9f: movups     xmmword ptr [esp + 4], xmm0
424ba4: mov        dword ptr [esp], eax
424ba7: mov        dword ptr [esp + 0x18], 0
424baf: mov        dword ptr [esp + 0x14], 0x80
424bb7: call       dword ptr [0x4cbf48]  ; KERNEL32.dll!CreateFileW
424bbd: mov        esi, eax
424bbf: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424bc5: mov        ecx, esi
424bc7: not        ecx
424bc9: mov        edx, eax
424bcb: xor        edx, 0x20
424bce: or         edx, ecx
424bd0: je         0x424d09
424bd6: cmp        esi, -1
424bd9: je         0x424c16
424bdb: mov        eax, dword ptr [ebp - 0x24]
424bde: mov        eax, dword ptr [eax + 8]
424be1: add        eax, 0x1c
424be4: lea        ecx, [ebp - 0xc4]
424bea: push       0
424bec: push       ecx
424bed: push       edi
424bee: push       eax
424bef: push       esi
424bf0: call       dword ptr [0x4cc17c]  ; KERNEL32.dll!WriteFile
424bf6: mov        ebx, eax
424bf8: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424bfe: mov        edi, eax
424c00: push       esi
424c01: call       dword ptr [0x4cbf30]  ; KERNEL32.dll!CloseHandle
424c07: test       ebx, ebx
424c09: je         0x424c42
424c0b: cmp        dword ptr [ebp - 0x28], 8
424c0f: jb         0x424c5c
424c11: mov        eax, dword ptr [ebp - 0x3c]
424c14: jmp        0x424c5f
424c16: xorps      xmm0, xmm0
424c19: movups     xmmword ptr [ebp - 0xa4], xmm0
424c20: mov        dword ptr [ebp - 0x94], 0
424c2a: mov        dword ptr [ebp - 0x90], 7
424c34: cmp        eax, 0x20
424c37: je         0x424d27
424c3d: jmp        0x424daf
424c42: lea        eax, [ebp - 0xa4]
424c48: push       edi
424c49: push       0x4be670
424c4e: push       eax
424c4f: call       0x42a590
424c54: add        esp, 0xc
424c57: jmp        0x424cee
424c5c: lea        eax, [ebp - 0x3c]
424c5f: mov        esi, dword ptr [ebp + 8]
424c62: sub        esp, 0x1c
424c65: movaps     xmm0, xmmword ptr [0x4b1930]
424c6c: movups     xmmword ptr [esp + 4], xmm0
424c71: mov        dword ptr [esp], eax
424c74: mov        dword ptr [esp + 0x18], 0
424c7c: mov        dword ptr [esp + 0x14], 0x80
424c84: call       dword ptr [0x4cbf48]  ; KERNEL32.dll!CreateFileW
424c8a: cmp        eax, -1
424c8d: je         0x424cd3
424c8f: mov        dword ptr [ebp - 0x20], eax
424c92: mov        dword ptr [esi + 0x10], 0
424c99: cmp        dword ptr [esi + 0x14], 8
424c9d: mov        eax, esi
424c9f: jb         0x424ca3
424ca1: mov        eax, dword ptr [esi]
424ca3: mov        word ptr [eax], 0
424ca8: mov        eax, dword ptr [ebp - 0x24]
424cab: lea        ecx, [eax + 0x20]
424cae: lea        eax, [ebp - 0x3c]
424cb1: push       esi
424cb2: push       0x1388
424cb7: push       eax
424cb8: call       0x423aa0
424cbd: test       eax, eax
424cbf: je         0x424f9b
424cc5: push       dword ptr [ebp - 0x20]
424cc8: call       dword ptr [0x4cbf30]  ; KERNEL32.dll!CloseHandle
424cce: jmp        0x424e1f
424cd3: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
424cd9: lea        ecx, [ebp - 0xa4]
424cdf: push       eax
424ce0: push       0x4be750
424ce5: push       ecx
424ce6: call       0x42a590
424ceb: add        esp, 0xc
424cee: mov        ecx, dword ptr [ebp + 8]
424cf1: lea        esi, [ebp - 0xa4]
424cf7: push       esi
424cf8: call       0x41dfc0
424cfd: mov        ecx, esi
424cff: call       0x404960
424d04: jmp        0x424e1f
424d09: xorps      xmm0, xmm0
424d0c: movups     xmmword ptr [ebp - 0xa4], xmm0
424d13: mov        dword ptr [ebp - 0x94], 0
424d1d: mov        dword ptr [ebp - 0x90], 7
424d27: cmp        dword ptr [ebp - 0x28], 8
424d2b: jb         0x424d32
424d2d: mov        eax, dword ptr [ebp - 0x3c]
424d30: jmp        0x424d35
424d32: lea        eax, [ebp - 0x3c]
424d35: mov        dword ptr [ebp - 0x10], 1
424d3c: lea        ecx, [ebp - 0x54]
424d3f: push       eax
424d40: call       0x40f110
424d45: mov        dword ptr [ebp - 0x10], 2
424d4c: lea        eax, [ebp - 0xa8]
424d52: push       eax
424d53: lea        eax, [ebp - 0xa4]
424d59: push       eax
424d5a: lea        eax, [ebp - 0x54]
424d5d: push       eax
424d5e: call       0x431f50
424d63: add        esp, 0xc
424d66: mov        ebx, eax
424d68: lea        esi, [ebp - 0x54]
424d6b: mov        ecx, esi
424d6d: call       0x404960
424d72: mov        eax, 0x20
424d77: test       bl, bl
424d79: je         0x424daf
424d7b: mov        eax, dword ptr [ebp - 0xa8]
424d81: cmp        dword ptr [ebp - 0x90], 8
424d88: lea        ecx, [ebp - 0xa4]
424d8e: jb         0x424d96
424d90: mov        ecx, dword ptr [ebp - 0xa4]
424d96: mov        dword ptr [ebp - 0x10], 1
424d9d: push       eax
424d9e: push       ecx
424d9f: push       0x4bdc6a
424da4: push       esi
424da5: call       0x42a590
424daa: add        esp, 0x10
424dad: jmp        0x424dc8
424daf: mov        dword ptr [ebp - 0x10], 1
424db6: lea        ecx, [ebp - 0x54]
424db9: push       eax
424dba: push       0x4be6a4
424dbf: push       ecx
424dc0: call       0x42a590
424dc5: add        esp, 0xc
424dc8: mov        ecx, dword ptr [ebp + 8]
424dcb: lea        esi, [ebp - 0x54]
424dce: push       esi
424dcf: call       0x41dfc0
424dd4: mov        ecx, esi
424dd6: call       0x404960
424ddb: mov        eax, dword ptr [ebp - 0x90]
424de1: cmp        eax, 8
424de4: jb         0x424e1f
424de6: mov        ecx, dword ptr [ebp - 0xa4]
424dec: lea        esi, [eax*2 + 2]
424df3: cmp        esi, 0x1000
424df9: jb         0x424e15
424dfb: mov        edx, dword ptr [ecx - 4]
424dfe: add        ecx, -4
424e01: sub        ecx, edx
424e03: cmp        ecx, 0x20
424e06: jae        0x424fc7
424e0c: add        eax, eax
424e0e: add        eax, 0x25
424e11: mov        esi, eax
424e13: mov        ecx, edx
424e15: push       esi
424e16: push       ecx
424e17: call       0x44c724
424e1c: add        esp, 8
424e1f: mov        dword ptr [ebp - 0x10], 0
424e26: lea        ecx, [ebp - 0xa4]
424e2c: call       0x4287e0
424e31: mov        edx, dword ptr [ebp + 8]
424e34: mov        eax, dword ptr [edx + 0x10]
424e37: cmp        dword ptr [edx + 0x14], 8
424e3b: jb         0x424e3f
424e3d: mov        edx, dword ptr [edx]
424e3f: lea        eax, [edx + eax*2]
424e42: mov        dword ptr [ebp - 0x10], 3
424e49: lea        esi, [ebp - 0x54]
424e4c: lea        ecx, [ebp - 0xa4]
424e52: push       eax
424e53: push       edx
424e54: push       esi
424e55: call       0x429b50
424e5a: lea        ecx, [ebp - 0xa4]
424e60: call       0x428a20
424e65: cmp        dword ptr [ebp - 0x44], 0x1ff
424e6c: jbe        0x424e8f
424e6e: mov        dword ptr [ebp - 0x44], 0x1ff
424e75: mov        eax, dword ptr [ebp - 0x54]
424e78: mov        ecx, dword ptr [ebp - 0x40]
424e7b: cmp        ecx, 0x10
424e7e: lea        esi, [ebp - 0x54]
424e81: mov        edx, esi
424e83: cmovae     edx, eax
424e86: mov        byte ptr [edx + 0x1ff], 0
424e8d: jmp        0x424e98
424e8f: mov        eax, dword ptr [ebp - 0x54]
424e92: mov        ecx, dword ptr [ebp - 0x40]
424e95: lea        esi, [ebp - 0x54]
424e98: cmp        ecx, 0x10
... (378 more instructions in this function)
```

## Function #34 @ `0x403cb0` — 858 insns, 3239 B

```asm
403cb0: push       ebp
403cb1: mov        ebp, esp
403cb3: push       ebx
403cb4: push       edi
403cb5: push       esi
403cb6: sub        esp, 0xa4
403cbc: mov        esi, ecx
403cbe: mov        dword ptr [ebp - 0x1c], esp
403cc1: mov        dword ptr [ebp - 0x10], 0xffffffff
403cc8: lea        eax, [ebp - 0x18]
403ccb: mov        dword ptr [ebp - 0x14], 0x4071a0
403cd2: mov        ecx, dword ptr fs:[0]
403cd9: mov        dword ptr [ebp - 0x18], ecx
403cdc: mov        dword ptr fs:[0], eax
403ce2: mov        ecx, dword ptr [esi + 0x12c]
403ce8: test       ecx, ecx
403cea: je         0x404802
403cf0: call       dword ptr [0x4cb9d8]
403cf6: sub        esp, 0x14
403cf9: movq       xmm0, qword ptr [0x4b00f0]
403d01: movdqu     xmmword ptr [esp], xmm0
403d06: mov        dword ptr [esp + 0x10], 0
403d0e: call       ecx
403d10: test       eax, eax
403d12: jne        0x403d3e
403d14: mov        ecx, dword ptr [esi + 0x12c]
403d1a: call       dword ptr [0x4cb9d8]
403d20: sub        esp, 0x14
403d23: pxor       xmm0, xmm0
403d27: movdqu     xmmword ptr [esp], xmm0
403d2c: mov        dword ptr [esp + 0x10], 0
403d34: call       ecx
403d36: test       eax, eax
403d38: je         0x404802
403d3e: mov        dword ptr [ebp - 0x70], eax
403d41: mov        dword ptr [ebp - 0x20], esi
403d44: mov        eax, dword ptr [ebp + 8]
403d47: pxor       xmm0, xmm0
403d4b: movq       qword ptr [ebp - 0x88], xmm0
403d53: pxor       xmm1, xmm1
403d57: movdqu     xmmword ptr [ebp - 0x98], xmm1
403d5f: movq       qword ptr [ebp - 0x80], xmm0
403d64: mov        dword ptr [ebp - 0x78], 0
403d6b: lea        esi, [ebp - 0x6c]
403d6e: mov        ecx, esi
403d70: push       eax
403d71: call       0x4049e0
403d76: mov        dword ptr [ebp - 0x10], 0
403d7d: lea        eax, [ebp - 0xb0]
403d83: push       esi
403d84: mov        dword ptr [ebp - 0x74], eax
403d87: push       eax
403d88: call       0x414de0
403d8d: add        esp, 8
403d90: mov        eax, dword ptr [ebp - 0x58]
403d93: cmp        eax, 0x10
403d96: jb         0x403dc8
403d98: mov        ecx, dword ptr [ebp - 0x6c]
403d9b: lea        esi, [eax + 1]
403d9e: cmp        esi, 0x1000
403da4: jb         0x403dbe
403da6: mov        edx, dword ptr [ecx - 4]
403da9: add        ecx, -4
403dac: sub        ecx, edx
403dae: cmp        ecx, 0x20
403db1: jae        0x404843
403db7: add        eax, 0x24
403dba: mov        esi, eax
403dbc: mov        ecx, edx
403dbe: push       esi
403dbf: push       ecx
403dc0: call       0x44c724
403dc5: add        esp, 8
403dc8: mov        eax, dword ptr [ebp + 0xc]
403dcb: mov        dword ptr [ebp - 0x98], 1
403dd5: mov        dword ptr [ebp - 0x94], 3
403ddf: mov        dword ptr [ebp - 0x84], 1
403de9: test       eax, eax
403deb: mov        edx, dword ptr [ebp - 0x20]
403dee: je         0x403e26
403df0: mov        ecx, 3
403df5: cmp        dword ptr [eax], 0
403df8: jne        0x403e13
403dfa: mov        dword ptr [ebp - 0x98], 0
403e04: mov        dword ptr [ebp - 0x94], 0
403e0e: mov        ecx, 2
403e13: mov        eax, dword ptr [eax + 4]
403e16: test       eax, eax
403e18: je         0x403e26
403e1a: mov        dword ptr [ebp - 0x98], ecx
403e20: mov        dword ptr [ebp - 0x90], eax
403e26: mov        ecx, dword ptr [edx + 0x130]
403e2c: test       ecx, ecx
403e2e: je         0x4047c2
403e34: cmp        dword ptr [ebp - 0x9c], 8
403e3b: jb         0x403e46
403e3d: mov        eax, dword ptr [ebp - 0xb0]
403e43: mov        dword ptr [ebp - 0x74], eax
403e46: mov        dword ptr [ebp - 0x10], 0xffffffff
403e4d: call       dword ptr [0x4cb9d8]
403e53: mov        dword ptr [ebp - 0x10], 1
403e5a: lea        eax, [ebp - 0x80]
403e5d: lea        edx, [ebp - 0x98]
403e63: push       eax
403e64: push       edx
403e65: push       dword ptr [ebp - 0x74]
403e68: push       dword ptr [ebp - 0x70]
403e6b: call       ecx
403e6d: test       eax, eax
403e6f: je         0x4047c2
403e75: mov        eax, dword ptr [ebp - 0x7c]
403e78: cmp        dword ptr [ebp - 0x80], 1
403e7c: setne      cl
403e7f: test       eax, eax
403e81: setne      dl
403e84: and        dl, cl
403e86: cmp        dl, 1
403e89: jne        0x4047a9
403e8f: pxor       xmm0, xmm0
403e93: movdqu     xmmword ptr [ebp - 0x6c], xmm0
403e98: mov        dword ptr [ebp - 0x5c], 0
403e9f: mov        dword ptr [ebp - 0x58], 0xf
403ea6: mov        esi, dword ptr [ebp - 0x78]
403ea9: test       esi, esi
403eab: je         0x4044e0
403eb1: pxor       xmm0, xmm0
403eb5: movq       qword ptr [ebp - 0x28], xmm0
403eba: pxor       xmm0, xmm0
403ebe: movdqu     xmmword ptr [ebp - 0x38], xmm0
403ec3: push       esi
403ec4: call       0x49d3e0
403ec9: add        esp, 4
403ecc: mov        dword ptr [ebp - 0x10], 2
403ed3: lea        ecx, [ebp - 0x38]
403ed6: push       eax
403ed7: push       esi
403ed8: call       0x405940
403edd: mov        dword ptr [ebp - 0x10], 7
403ee4: lea        eax, [ebp - 0x54]
403ee7: lea        ecx, [ebp - 0x38]
403eea: push       ecx
403eeb: push       eax
403eec: call       0x414c20
403ef1: add        esp, 8
403ef4: mov        eax, dword ptr [ebp - 0x58]
403ef7: cmp        eax, 0x10
403efa: lea        edi, [ebp - 0x6c]
403efd: jb         0x403f2f
403eff: mov        ecx, dword ptr [ebp - 0x6c]
403f02: lea        esi, [eax + 1]
403f05: cmp        esi, 0x1000
403f0b: jb         0x403f25
403f0d: mov        edx, dword ptr [ecx - 4]
403f10: add        ecx, -4
403f13: sub        ecx, edx
403f15: cmp        ecx, 0x20
403f18: jae        0x404843
403f1e: add        eax, 0x24
403f21: mov        esi, eax
403f23: mov        ecx, edx
403f25: push       esi
403f26: push       ecx
403f27: call       0x44c724
403f2c: add        esp, 8
403f2f: movsd      xmm0, qword ptr [ebp - 0x44]
403f34: movsd      qword ptr [ebp - 0x5c], xmm0
403f39: movdqu     xmm0, xmmword ptr [ebp - 0x54]
403f3e: movdqu     xmmword ptr [ebp - 0x6c], xmm0
403f43: mov        dword ptr [ebp - 0x44], 0
403f4a: mov        dword ptr [ebp - 0x40], 0xf
403f51: mov        byte ptr [ebp - 0x54], 0
403f55: mov        eax, dword ptr [ebp - 0x24]
403f58: cmp        eax, 8
403f5b: jb         0x403f93
403f5d: mov        ecx, dword ptr [ebp - 0x38]
403f60: lea        esi, [eax*2 + 2]
403f67: cmp        esi, 0x1000
403f6d: jb         0x403f89
403f6f: mov        edx, dword ptr [ecx - 4]
403f72: add        ecx, -4
403f75: sub        ecx, edx
403f77: cmp        ecx, 0x20
403f7a: jae        0x404843
403f80: add        eax, eax
403f82: add        eax, 0x25
403f85: mov        esi, eax
403f87: mov        ecx, edx
403f89: push       esi
403f8a: push       ecx
403f8b: call       0x44c724
403f90: add        esp, 8
403f93: mov        esi, dword ptr [ebp - 0x5c]
403f96: cmp        dword ptr [ebp - 0x58], 0x10
403f9a: jb         0x403f9f
403f9c: mov        edi, dword ptr [ebp - 0x6c]
403f9f: test       esi, esi
403fa1: je         0x4044e0
403fa7: mov        edx, edi
403fa9: cmp        esi, 8
403fac: jb         0x40481e
403fb2: xor        ecx, ecx
403fb4: cmp        esi, 0x20
403fb7: mov        ebx, esi
403fb9: jb         0x4043a7
403fbf: mov        esi, ebx
403fc1: mov        ecx, ebx
403fc3: and        ecx, 0xffffffe0
403fc6: xor        edx, edx
403fc8: movdqa     xmm0, xmmword ptr [0x4b0060]
403fd0: jmp        0x403feb
403fd2: nop        word ptr cs:[eax + eax]
403fe0: add        edx, 0x20
403fe3: cmp        ecx, edx
403fe5: je         0x404394
403feb: movdqu     xmm2, xmmword ptr [edi + edx]
403ff0: pcmpeqb    xmm2, xmm0
403ff4: movd       eax, xmm2
403ff8: test       al, 1
403ffa: je         0x4041d0
404000: mov        byte ptr [edi + edx], 0x2c
404004: test       ah, 1
404007: jne        0x4041d9
40400d: mov        ebx, eax
40400f: shr        ebx, 0x10
404012: test       bl, 1
404015: je         0x4041ec
40401b: mov        byte ptr [edi + edx + 2], 0x2c
404020: shr        eax, 0x18
404023: test       al, 1
404025: jne        0x4041f7
40402b: pextrw     ebx, xmm2, 2
404030: test       bl, 1
404033: je         0x40420a
404039: mov        byte ptr [edi + edx + 4], 0x2c
40403e: test       bh, 1
404041: jne        0x404213
404047: pextrw     ebx, xmm2, 3
40404c: test       bl, 1
40404f: je         0x404226
404055: mov        byte ptr [edi + edx + 6], 0x2c
40405a: test       bh, 1
40405d: jne        0x40422f
404063: pextrw     ebx, xmm2, 4
404068: test       bl, 1
40406b: je         0x404242
404071: mov        byte ptr [edi + edx + 8], 0x2c
404076: test       bh, 1
404079: jne        0x40424b
40407f: movdqu     xmm1, xmmword ptr [edi + edx + 0x10]
404085: pextrw     ebx, xmm2, 5
40408a: test       bl, 1
40408d: je         0x404264
404093: mov        byte ptr [edi + edx + 0xa], 0x2c
404098: test       bh, 1
40409b: jne        0x40426d
4040a1: pextrw     ebx, xmm2, 6
4040a6: test       bl, 1
4040a9: je         0x404280
4040af: mov        byte ptr [edi + edx + 0xc], 0x2c
4040b4: test       bh, 1
4040b7: jne        0x404289
4040bd: pextrw     ebx, xmm2, 7
4040c2: test       bl, 1
4040c5: je         0x40429c
4040cb: mov        byte ptr [edi + edx + 0xe], 0x2c
4040d0: test       bh, 1
4040d3: jne        0x4042a5
4040d9: pcmpeqb    xmm1, xmm0
4040dd: movd       ebx, xmm1
4040e1: test       bl, 1
4040e4: je         0x4042bb
4040ea: mov        byte ptr [edi + edx + 0x10], 0x2c
4040ef: test       bh, 1
4040f2: jne        0x4042c4
4040f8: mov        eax, ebx
4040fa: shr        eax, 0x10
4040fd: test       al, 1
4040ff: je         0x4042d6
404105: mov        byte ptr [edi + edx + 0x12], 0x2c
40410a: shr        ebx, 0x18
40410d: test       bl, 1
404110: jne        0x4042e2
404116: pextrw     ebx, xmm1, 2
40411b: test       bl, 1
40411e: je         0x4042f5
404124: mov        byte ptr [edi + edx + 0x14], 0x2c
404129: test       bh, 1
40412c: jne        0x4042fe
404132: pextrw     ebx, xmm1, 3
404137: test       bl, 1
40413a: je         0x404311
404140: mov        byte ptr [edi + edx + 0x16], 0x2c
404145: test       bh, 1
404148: jne        0x40431a
40414e: pextrw     ebx, xmm1, 4
404153: test       bl, 1
404156: je         0x40432d
40415c: mov        byte ptr [edi + edx + 0x18], 0x2c
404161: test       bh, 1
404164: jne        0x404336
40416a: pextrw     ebx, xmm1, 5
40416f: test       bl, 1
404172: je         0x404349
404178: mov        byte ptr [edi + edx + 0x1a], 0x2c
40417d: test       bh, 1
404180: jne        0x404352
404186: pextrw     ebx, xmm1, 6
40418b: test       bl, 1
40418e: je         0x404365
404194: mov        byte ptr [edi + edx + 0x1c], 0x2c
404199: test       bh, 1
40419c: jne        0x40436e
4041a2: pextrw     ebx, xmm1, 7
4041a7: test       bl, 1
4041aa: je         0x404381
4041b0: mov        byte ptr [edi + edx + 0x1e], 0x2c
4041b5: test       bh, 1
4041b8: je         0x403fe0
4041be: jmp        0x40438a
4041c3: nop        word ptr cs:[eax + eax]
4041d0: test       ah, 1
4041d3: je         0x40400d
4041d9: mov        byte ptr [edi + edx + 1], 0x2c
4041de: mov        ebx, eax
4041e0: shr        ebx, 0x10
4041e3: test       bl, 1
4041e6: jne        0x40401b
4041ec: shr        eax, 0x18
4041ef: test       al, 1
4041f1: je         0x40402b
4041f7: mov        byte ptr [edi + edx + 3], 0x2c
4041fc: pextrw     ebx, xmm2, 2
404201: test       bl, 1
404204: jne        0x404039
40420a: test       bh, 1
40420d: je         0x404047
404213: mov        byte ptr [edi + edx + 5], 0x2c
404218: pextrw     ebx, xmm2, 3
40421d: test       bl, 1
404220: jne        0x404055
404226: test       bh, 1
404229: je         0x404063
40422f: mov        byte ptr [edi + edx + 7], 0x2c
404234: pextrw     ebx, xmm2, 4
404239: test       bl, 1
40423c: jne        0x404071
404242: test       bh, 1
404245: je         0x40407f
40424b: mov        byte ptr [edi + edx + 9], 0x2c
404250: movdqu     xmm1, xmmword ptr [edi + edx + 0x10]
404256: pextrw     ebx, xmm2, 5
40425b: test       bl, 1
40425e: jne        0x404093
404264: test       bh, 1
404267: je         0x4040a1
40426d: mov        byte ptr [edi + edx + 0xb], 0x2c
404272: pextrw     ebx, xmm2, 6
404277: test       bl, 1
40427a: jne        0x4040af
404280: test       bh, 1
404283: je         0x4040bd
404289: mov        byte ptr [edi + edx + 0xd], 0x2c
40428e: pextrw     ebx, xmm2, 7
404293: test       bl, 1
404296: jne        0x4040cb
40429c: test       bh, 1
40429f: je         0x4040d9
4042a5: mov        byte ptr [edi + edx + 0xf], 0x2c
4042aa: pcmpeqb    xmm1, xmm0
4042ae: movd       ebx, xmm1
4042b2: test       bl, 1
4042b5: jne        0x4040ea
4042bb: test       bh, 1
4042be: je         0x4040f8
4042c4: mov        byte ptr [edi + edx + 0x11], 0x2c
4042c9: mov        eax, ebx
4042cb: shr        eax, 0x10
4042ce: test       al, 1
4042d0: jne        0x404105
4042d6: shr        ebx, 0x18
4042d9: test       bl, 1
4042dc: je         0x404116
4042e2: mov        byte ptr [edi + edx + 0x13], 0x2c
4042e7: pextrw     ebx, xmm1, 2
4042ec: test       bl, 1
4042ef: jne        0x404124
4042f5: test       bh, 1
4042f8: je         0x404132
4042fe: mov        byte ptr [edi + edx + 0x15], 0x2c
404303: pextrw     ebx, xmm1, 3
404308: test       bl, 1
40430b: jne        0x404140
404311: test       bh, 1
404314: je         0x40414e
40431a: mov        byte ptr [edi + edx + 0x17], 0x2c
40431f: pextrw     ebx, xmm1, 4
404324: test       bl, 1
404327: jne        0x40415c
40432d: test       bh, 1
404330: je         0x40416a
404336: mov        byte ptr [edi + edx + 0x19], 0x2c
40433b: pextrw     ebx, xmm1, 5
404340: test       bl, 1
404343: jne        0x404178
404349: test       bh, 1
40434c: je         0x404186
404352: mov        byte ptr [edi + edx + 0x1b], 0x2c
404357: pextrw     ebx, xmm1, 6
40435c: test       bl, 1
40435f: jne        0x404194
404365: test       bh, 1
404368: je         0x4041a2
40436e: mov        byte ptr [edi + edx + 0x1d], 0x2c
404373: pextrw     ebx, xmm1, 7
404378: test       bl, 1
40437b: jne        0x4041b0
404381: test       bh, 1
404384: je         0x403fe0
40438a: mov        byte ptr [edi + edx + 0x1f], 0x2c
40438f: jmp        0x403fe0
404394: cmp        esi, ecx
404396: je         0x4044e0
40439c: mov        ebx, esi
40439e: test       bl, 0x18
4043a1: je         0x404818
4043a7: mov        esi, ebx
4043a9: and        ebx, 0xfffffff8
4043ac: lea        edx, [edi + ebx]
4043af: movdqa     xmm2, xmmword ptr [0x4b0090]
4043b7: movdqa     xmm3, xmmword ptr [0x4b00a0]
4043bf: movdqa     xmm4, xmmword ptr [0x4b00b0]
4043c7: movdqa     xmm5, xmmword ptr [0x4b00c0]
4043cf: movdqa     xmm6, xmmword ptr [0x4b00d0]
4043d7: movdqa     xmm7, xmmword ptr [0x4b00e0]
4043df: jmp        0x4043fb
4043e1: nop        word ptr cs:[eax + eax]
4043f0: add        ecx, 8
4043f3: cmp        ebx, ecx
4043f5: je         0x4044d8
4043fb: movq       xmm1, qword ptr [edi + ecx]
404400: movdqa     xmm0, xmm1
404404: pcmpeqb    xmm0, xmmword ptr [0x4b0070]
40440c: movd       eax, xmm0
404410: test       al, 1
404412: je         0x404418
404414: mov        byte ptr [edi + ecx], 0x2c
404418: movdqa     xmm0, xmm1
40441c: pslld      xmm0, 8
404421: pcmpeqb    xmm0, xmmword ptr [0x4b0080]
404429: movd       eax, xmm0
40442d: shr        eax, 0x10
404430: test       al, 1
404432: je         0x404439
404434: mov        byte ptr [edi + ecx + 1], 0x2c
404439: pshuflw    xmm0, xmm1, 0x55
40443e: pcmpeqb    xmm0, xmm2
404442: pextrw     eax, xmm0, 2
404447: test       al, 1
404449: je         0x404450
40444b: mov        byte ptr [edi + ecx + 2], 0x2c
404450: movdqa     xmm0, xmm1
404454: psllq      xmm0, 0x18
404459: pcmpeqb    xmm0, xmm3
40445d: pextrw     eax, xmm0, 3
404462: test       al, 1
404464: je         0x40446b
404466: mov        byte ptr [edi + ecx + 3], 0x2c
40446b: pshufd     xmm0, xmm1, 0x55
404470: pcmpeqb    xmm0, xmm4
404474: pextrw     eax, xmm0, 4
404479: test       al, 1
40447b: je         0x404482
40447d: mov        byte ptr [edi + ecx + 4], 0x2c
404482: movdqa     xmm0, xmm1
404486: pslldq     xmm0, 5
40448b: pcmpeqb    xmm0, xmm5
40448f: pextrw     eax, xmm0, 5
404494: test       al, 1
404496: je         0x40449d
404498: mov        byte ptr [edi + ecx + 5], 0x2c
40449d: movdqa     xmm0, xmm1
4044a1: pslldq     xmm0, 6
4044a6: pcmpeqb    xmm0, xmm6
4044aa: pextrw     eax, xmm0, 6
4044af: test       al, 1
4044b1: je         0x4044b8
4044b3: mov        byte ptr [edi + ecx + 6], 0x2c
4044b8: pslldq     xmm1, 7
4044bd: pcmpeqb    xmm1, xmm7
4044c1: pextrw     eax, xmm1, 7
4044c6: test       al, 1
4044c8: je         0x4043f0
4044ce: mov        byte ptr [edi + ecx + 7], 0x2c
4044d3: jmp        0x4043f0
4044d8: cmp        esi, ebx
4044da: jne        0x40481e
4044e0: mov        esi, dword ptr [ebp - 0x7c]
4044e3: pxor       xmm0, xmm0
4044e7: movdqu     xmmword ptr [ebp - 0x38], xmm0
4044ec: pxor       xmm0, xmm0
... (358 more instructions in this function)
```

## Function #35 @ `0x496e60` — 835 insns, 2076 B

```asm
496e60: mov        edi, edi
496e62: push       ebp
496e63: mov        ebp, esp
496e65: mov        eax, dword ptr [ebp + 8]
496e68: test       eax, eax
496e6a: je         0x496e86
496e6c: cmp        eax, 1
496e6f: je         0x496e86
496e71: call       0x49499c
496e76: mov        dword ptr [eax], 0x16
496e7c: call       0x495eea
496e81: or         eax, 0xffffffff
496e84: pop        ebp
496e85: ret        
496e86: mov        ecx, 0x4d54c8
496e8b: xchg       dword ptr [ecx], eax
496e8d: pop        ebp
496e8e: ret        
496e8f: mov        edi, edi
496e91: push       ebp
496e92: mov        ebp, esp
496e94: pop        ebp
496e95: jmp        0x49723c
496e9a: mov        edi, edi
496e9c: push       ebp
496e9d: mov        ebp, esp
496e9f: cmp        word ptr [ebp + 8], 0x5c
496ea4: je         0x496eb1
496ea6: cmp        word ptr [ebp + 8], 0x2f
496eab: je         0x496eb1
496ead: xor        al, al
496eaf: pop        ebp
496eb0: ret        
496eb1: mov        al, 1
496eb3: pop        ebp
496eb4: ret        
496eb5: mov        edi, edi
496eb7: push       ebp
496eb8: mov        ebp, esp
496eba: mov        ecx, dword ptr [ebp + 0xc]
496ebd: push       esi
496ebe: mov        esi, dword ptr [ebp + 8]
496ec1: and        dword ptr [ecx], 0
496ec4: and        dword ptr [ecx + 4], 0
496ec8: mov        edx, dword ptr [esi + 0x20]
496ecb: cmp        edx, 0x7fffffff
496ed1: jbe        0x496ee2
496ed3: call       0x49499c
496ed8: mov        dword ptr [eax], 0x84
496ede: xor        al, al
496ee0: jmp        0x496ef1
496ee2: xor        eax, eax
496ee4: add        eax, dword ptr [esi + 0x24]
496ee7: mov        dword ptr [ecx], eax
496ee9: mov        al, 1
496eeb: adc        edx, 0
496eee: mov        dword ptr [ecx + 4], edx
496ef1: pop        esi
496ef2: pop        ebp
496ef3: ret        
496ef4: mov        edi, edi
496ef6: push       ebp
496ef7: mov        ebp, esp
496ef9: push       esi
496efa: push       edi
496efb: call       0x49499c
496f00: mov        edi, dword ptr [eax]
496f02: call       0x49499c
496f07: push       dword ptr [ebp + 0x10]
496f0a: push       dword ptr [ebp + 0xc]
496f0d: and        dword ptr [eax], 0
496f10: push       dword ptr [ebp + 8]
496f13: call       0x4a8088
496f18: add        esp, 0xc
496f1b: mov        esi, eax
496f1d: call       0x49499c
496f22: test       esi, esi
496f24: je         0x496f2c
496f26: mov        dword ptr [eax], edi
496f28: mov        eax, esi
496f2a: jmp        0x496f50
496f2c: cmp        dword ptr [eax], 0x22
496f2f: je         0x496f35
496f31: xor        eax, eax
496f33: jmp        0x496f50
496f35: call       0x49499c
496f3a: push       0
496f3c: push       dword ptr [ebp + 0xc]
496f3f: push       0
496f41: mov        dword ptr [eax], edi
496f43: call       0x4a8088
496f48: mov        ecx, dword ptr [ebp + 0x14]
496f4b: add        esp, 0xc
496f4e: mov        dword ptr [ecx], eax
496f50: pop        edi
496f51: pop        esi
496f52: pop        ebp
496f53: ret        
496f54: mov        edi, edi
496f56: push       ebp
496f57: mov        ebp, esp
496f59: mov        ecx, dword ptr [ebp + 8]
496f5c: push       ebx
496f5d: test       ecx, ecx
496f5f: je         0x496fb1
496f61: movzx      edx, word ptr [ecx]
496f64: xor        ebx, ebx
496f66: mov        eax, edx
496f68: cmp        eax, 0x41
496f6b: jb         0x496f72
496f6d: cmp        eax, 0x5a
496f70: jbe        0x496f7c
496f72: cmp        eax, 0x61
496f75: jb         0x496f85
496f77: cmp        edx, 0x7a
496f7a: ja         0x496f85
496f7c: cmp        word ptr [ecx + 2], 0x3a
496f81: mov        dl, 1
496f83: je         0x496f87
496f85: mov        dl, bl
496f87: test       dl, dl
496f89: lea        eax, [ecx + 4]
496f8c: cmovne     ecx, eax
496f8f: movzx      eax, word ptr [ecx]
496f92: test       ax, ax
496f95: je         0x496fad
496f97: push       eax
496f98: call       0x496e9a
496f9d: add        esp, 4
496fa0: test       al, al
496fa2: je         0x496fb1
496fa4: cmp        word ptr [ecx + 2], bx
496fa8: sete       al
496fab: jmp        0x496fb3
496fad: mov        al, 1
496faf: jmp        0x496fb3
496fb1: xor        al, al
496fb3: pop        ebx
496fb4: pop        ebp
496fb5: ret        
496fb6: mov        edi, edi
496fb8: push       ebp
496fb9: mov        ebp, esp
496fbb: push       esi
496fbc: mov        esi, dword ptr [ebp + 8]
496fbf: mov        eax, esi
496fc1: shr        eax, 4
496fc4: push       edi
496fc5: mov        edi, dword ptr [ebp + 0xc]
496fc8: test       al, 1
496fca: jne        0x496fdc
496fcc: push       edi
496fcd: call       0x496f54
496fd2: test       al, al
496fd4: mov        eax, 0x8100
496fd9: pop        ecx
496fda: je         0x496fe1
496fdc: mov        eax, 0x4140
496fe1: shl        esi, 7
496fe4: not        esi
496fe6: and        esi, 0x80
496fec: or         esi, eax
496fee: test       edi, edi
496ff0: jne        0x496ff6
496ff2: xor        dl, dl
496ff4: jmp        0x49704c
496ff6: push       0x2e
496ff8: push       edi
496ff9: call       0x4a8316
496ffe: mov        edi, eax
497000: pop        ecx
497001: pop        ecx
497002: test       edi, edi
497004: je         0x496ff2
497006: push       0x4c83d8
49700b: push       edi
49700c: call       0x497830
497011: pop        ecx
497012: pop        ecx
497013: test       eax, eax
497015: je         0x49704a
497017: push       0x4c8660
49701c: push       edi
49701d: call       0x497830
497022: pop        ecx
497023: pop        ecx
497024: test       eax, eax
497026: je         0x49704a
497028: push       0x4c75c8
49702d: push       edi
49702e: call       0x497830
497033: pop        ecx
497034: pop        ecx
497035: test       eax, eax
497037: je         0x49704a
497039: push       0x4c7e94
49703e: push       edi
49703f: call       0x497830
497044: pop        ecx
497045: pop        ecx
497046: test       eax, eax
497048: jne        0x496ff2
49704a: mov        dl, 1
49704c: mov        eax, esi
49704e: or         eax, 0x40
497051: test       dl, dl
497053: movzx      ecx, ax
497056: movzx      eax, si
497059: cmove      ecx, eax
49705c: movzx      eax, cx
49705f: mov        ecx, eax
497061: shr        ecx, 3
497064: and        ecx, 0x38
497067: or         ecx, eax
497069: movzx      ecx, cx
49706c: mov        eax, ecx
49706e: shr        eax, 6
497071: and        eax, 7
497074: pop        edi
497075: or         eax, ecx
497077: pop        esi
497078: pop        ebp
497079: ret        
49707a: mov        edi, edi
49707c: push       ebp
49707d: mov        ebp, esp
49707f: mov        edx, dword ptr [ebp + 8]
497082: push       esi
497083: mov        esi, dword ptr [ebp + 0xc]
497086: push       edi
497087: xor        edi, edi
497089: mov        dword ptr [esi], edi
49708b: movzx      ecx, word ptr [edx]
49708e: cmp        ecx, 0x41
497091: jb         0x497098
497093: cmp        ecx, 0x5a
497096: jbe        0x4970a0
497098: lea        eax, [ecx - 0x61]
49709b: cmp        eax, 0x19
49709e: ja         0x4970c9
4970a0: cmp        word ptr [edx + 2], 0x3a
4970a5: jne        0x4970c9
4970a7: cmp        word ptr [edx + 4], di
4970ab: jne        0x4970b9
4970ad: push       2
4970af: call       0x4949c6
4970b4: pop        ecx
4970b5: xor        al, al
4970b7: jmp        0x4970d2
4970b9: lea        eax, [ecx - 0x41]
4970bc: cmp        eax, 0x19
4970bf: ja         0x4970c4
4970c1: add        ecx, 0x20
4970c4: lea        eax, [ecx - 0x60]
4970c7: jmp        0x4970ce
4970c9: call       0x4a7fb6
4970ce: mov        dword ptr [esi], eax
4970d0: mov        al, 1
4970d2: pop        edi
4970d3: pop        esi
4970d4: pop        ebp
4970d5: ret        
4970d6: mov        edi, edi
4970d8: push       ebp
4970d9: mov        ebp, esp
4970db: mov        edx, dword ptr [ebp + 8]
4970de: mov        ecx, edx
4970e0: push       esi
4970e1: push       edi
4970e2: xor        edi, edi
4970e4: lea        esi, [ecx + 2]
4970e7: mov        ax, word ptr [ecx]
4970ea: add        ecx, 2
4970ed: cmp        ax, di
4970f0: jne        0x4970e7
4970f2: sub        ecx, esi
4970f4: sar        ecx, 1
4970f6: cmp        ecx, 5
4970f9: jb         0x497154
4970fb: movzx      eax, word ptr [edx]
4970fe: push       eax
4970ff: call       0x496e9a
497104: add        esp, 4
497107: test       al, al
497109: je         0x497154
49710b: movzx      eax, word ptr [edx + 2]
49710f: push       eax
497110: call       0x496e9a
497115: add        esp, 4
497118: test       al, al
49711a: je         0x497154
49711c: movzx      eax, word ptr [edx + 4]
497120: push       eax
497121: call       0x496e9a
497126: add        esp, 4
497129: test       al, al
49712b: jne        0x497154
49712d: lea        ecx, [edx + 6]
497130: movzx      eax, word ptr [ecx]
497133: test       ax, ax
497136: je         0x497154
497138: mov        edx, eax
49713a: push       edx
49713b: add        ecx, 2
49713e: call       0x496e9a
497143: add        esp, 4
497146: test       al, al
497148: movzx      eax, word ptr [ecx]
49714b: mov        edx, eax
49714d: jne        0x49715a
49714f: test       ax, ax
497152: jne        0x49713a
497154: xor        al, al
497156: pop        edi
497157: pop        esi
497158: pop        ebp
497159: ret        
49715a: test       ax, ax
49715d: je         0x497154
49715f: push       edx
497160: lea        ecx, [ecx + 2]
497163: call       0x496e9a
497168: add        esp, 4
49716b: test       al, al
49716d: jne        0x49717b
49716f: movzx      eax, word ptr [ecx]
497172: mov        edx, eax
497174: test       ax, ax
497177: jne        0x49715f
497179: jmp        0x497180
49717b: cmp        word ptr [ecx], di
49717e: jne        0x497154
497180: mov        al, 1
497182: jmp        0x497156
497184: mov        edi, edi
497186: push       ebp
497187: mov        ebp, esp
497189: sub        esp, 0x210
49718f: mov        eax, dword ptr [0x4d2340]
497194: xor        eax, ebp
497196: mov        dword ptr [ebp - 4], eax
497199: push       esi
49719a: mov        esi, dword ptr [ebp + 8]
49719d: push       0x4c8a7c
4971a2: push       esi
4971a3: call       0x49da00
4971a8: pop        ecx
4971a9: pop        ecx
4971aa: test       eax, eax
4971ac: jne        0x4971b2
4971ae: xor        al, al
4971b0: jmp        0x49722f
4971b2: push       ebx
4971b3: lea        eax, [ebp - 0x210]
4971b9: xor        ebx, ebx
4971bb: push       eax
4971bc: push       0x104
4971c1: lea        eax, [ebp - 0x20c]
4971c7: mov        dword ptr [ebp - 0x210], ebx
4971cd: push       esi
4971ce: push       eax
4971cf: call       0x496ef4
4971d4: mov        edx, eax
4971d6: add        esp, 0x10
4971d9: test       edx, edx
4971db: jne        0x4971ec
4971dd: push       dword ptr [ebp - 0x210]
4971e3: call       0x49a370
4971e8: xor        al, al
4971ea: jmp        0x49722d
4971ec: mov        ecx, edx
4971ee: push       edi
4971ef: lea        edi, [ecx + 2]
4971f2: mov        ax, word ptr [ecx]
4971f5: add        ecx, 2
4971f8: cmp        ax, bx
4971fb: jne        0x4971f2
4971fd: sub        ecx, edi
4971ff: sar        ecx, 1
497201: pop        edi
497202: cmp        ecx, 3
497205: je         0x497212
497207: push       edx
497208: call       0x4970d6
49720d: pop        ecx
49720e: test       al, al
497210: je         0x4971dd
497212: push       esi
497213: call       dword ptr [0x4cbfdc]  ; KERNEL32.dll!GetDriveTypeW
497219: cmp        eax, 1
49721c: jbe        0x497220
49721e: mov        bl, 1
497220: push       dword ptr [ebp - 0x210]
497226: call       0x49a370
49722b: mov        al, bl
49722d: pop        ecx
49722e: pop        ebx
49722f: mov        ecx, dword ptr [ebp - 4]
497232: xor        ecx, ebp
497234: pop        esi
497235: call       0x44c771
49723a: leave      
49723b: ret        
49723c: mov        edi, edi
49723e: push       ebp
49723f: mov        ebp, esp
497241: sub        esp, 0x18
497244: cmp        dword ptr [ebp + 8], 0
497248: jne        0x497258
49724a: push       dword ptr [ebp + 0xc]
49724d: push       0
49724f: call       0x4972bd
497254: pop        ecx
497255: pop        ecx
497256: leave      
497257: ret        
497258: xor        eax, eax
49725a: mov        dword ptr [ebp - 0x18], eax
49725d: mov        dword ptr [ebp - 0x14], eax
497260: mov        dword ptr [ebp - 0x10], eax
497263: mov        dword ptr [ebp - 0xc], eax
497266: mov        dword ptr [ebp - 8], eax
497269: mov        byte ptr [ebp - 4], al
49726c: call       0x492484
497271: push       eax
497272: lea        eax, [ebp - 0x18]
497275: push       eax
497276: push       dword ptr [ebp + 8]
497279: call       0x4867be
49727e: add        esp, 0xc
497281: test       eax, eax
497283: je         0x497299
497285: cmp        byte ptr [ebp - 4], 0
497289: je         0x497294
49728b: push       dword ptr [ebp - 0x10]
49728e: call       0x49ec90
497293: pop        ecx
497294: or         eax, 0xffffffff
497297: leave      
497298: ret        
497299: push       esi
49729a: push       dword ptr [ebp + 0xc]
49729d: push       dword ptr [ebp - 0x10]
4972a0: call       0x4972bd
4972a5: cmp        byte ptr [ebp - 4], 0
4972a9: mov        esi, eax
4972ab: pop        ecx
4972ac: pop        ecx
4972ad: je         0x4972b8
4972af: push       dword ptr [ebp - 0x10]
4972b2: call       0x49ec90
4972b7: pop        ecx
4972b8: mov        eax, esi
4972ba: pop        esi
4972bb: leave      
4972bc: ret        
4972bd: mov        edi, edi
4972bf: push       ebp
4972c0: mov        ebp, esp
4972c2: sub        esp, 0x3c
4972c5: push       ebx
4972c6: mov        ebx, dword ptr [ebp + 0xc]
4972c9: test       ebx, ebx
4972cb: jne        0x4972ec
4972cd: call       0x4949b1
4972d2: and        dword ptr [eax], ebx
4972d4: call       0x49499c
4972d9: mov        dword ptr [eax], 0x16
4972df: call       0x495eea
4972e4: or         eax, 0xffffffff
4972e7: jmp        0x49738f
4972ec: push       esi
4972ed: push       edi
4972ee: push       0x38
4972f0: lea        eax, [ebp - 0x3c]
4972f3: push       0
4972f5: push       eax
4972f6: call       0x485ca0
4972fb: add        esp, 0xc
4972fe: lea        esi, [ebp - 0x3c]
497301: mov        edi, ebx
497303: push       0xe
497305: pop        ecx
497306: rep movsd  dword ptr es:[edi], dword ptr [esi]
497308: mov        edi, dword ptr [ebp + 8]
49730b: test       edi, edi
49730d: jne        0x49732b
49730f: call       0x4949b1
497314: and        dword ptr [eax], edi
497316: call       0x49499c
49731b: mov        dword ptr [eax], 0x16
497321: call       0x495eea
497326: jmp        0x4973b8
49732b: push       0
49732d: push       0x2000000
497332: push       3
497334: push       0
497336: push       7
497338: push       0x80
49733d: push       edi
... (335 more instructions in this function)
```

## Function #36 @ `0x495963` — 812 insns, 2032 B

```asm
495963: cmp        dword ptr [0x4d5348], 0
49596a: je         0x49596f
49596c: xor        eax, eax
49596e: ret        
49596f: push       esi
495970: call       0x4a76c3
495975: mov        esi, eax
495977: test       esi, esi
495979: jne        0x495987
49597b: push       eax
49597c: call       0x49ec90
495981: pop        ecx
495982: or         eax, 0xffffffff
495985: pop        esi
495986: ret        
495987: push       edi
495988: push       esi
495989: call       0x495a49
49598e: pop        ecx
49598f: test       eax, eax
495991: jne        0x495998
495993: or         edi, 0xffffffff
495996: jmp        0x4959a4
495998: mov        dword ptr [0x4d534c], eax
49599d: xor        edi, edi
49599f: mov        dword ptr [0x4d5348], eax
4959a4: push       0
4959a6: call       0x49ec90
4959ab: push       esi
4959ac: call       0x49ec90
4959b1: pop        ecx
4959b2: pop        ecx
4959b3: mov        eax, edi
4959b5: pop        edi
4959b6: pop        esi
4959b7: ret        
4959b8: mov        edi, edi
4959ba: push       ebp
4959bb: mov        ebp, esp
4959bd: mov        eax, dword ptr [ebp + 8]
4959c0: mov        eax, dword ptr [eax]
4959c2: cmp        eax, dword ptr [0x4d5350]
4959c8: je         0x4959d1
4959ca: push       eax
4959cb: call       0x4959ee
4959d0: pop        ecx
4959d1: pop        ebp
4959d2: ret        
4959d3: mov        edi, edi
4959d5: push       ebp
4959d6: mov        ebp, esp
4959d8: mov        eax, dword ptr [ebp + 8]
4959db: mov        eax, dword ptr [eax]
4959dd: cmp        eax, dword ptr [0x4d534c]
4959e3: je         0x4959ec
4959e5: push       eax
4959e6: call       0x4959ee
4959eb: pop        ecx
4959ec: pop        ebp
4959ed: ret        
4959ee: mov        edi, edi
4959f0: push       ebp
4959f1: mov        ebp, esp
4959f3: push       esi
4959f4: mov        esi, dword ptr [ebp + 8]
4959f7: test       esi, esi
4959f9: je         0x495a1a
4959fb: mov        eax, dword ptr [esi]
4959fd: push       edi
4959fe: mov        edi, esi
495a00: jmp        0x495a0e
495a02: push       eax
495a03: call       0x49ec90
495a08: lea        edi, [edi + 4]
495a0b: mov        eax, dword ptr [edi]
495a0d: pop        ecx
495a0e: test       eax, eax
495a10: jne        0x495a02
495a12: push       esi
495a13: call       0x49ec90
495a18: pop        ecx
495a19: pop        edi
495a1a: pop        esi
495a1b: pop        ebp
495a1c: ret        
495a1d: mov        eax, dword ptr [0x4d5348]
495a22: test       eax, eax
495a24: jne        0x495a48
495a26: cmp        dword ptr [0x4d5344], eax
495a2c: je         0x495a46
495a2e: call       0x495963
495a33: test       eax, eax
495a35: je         0x495a40
495a37: call       0x495b6c
495a3c: test       eax, eax
495a3e: jne        0x495a46
495a40: mov        eax, dword ptr [0x4d5348]
495a45: ret        
495a46: xor        eax, eax
495a48: ret        
495a49: mov        edi, edi
495a4b: push       ebp
495a4c: mov        ebp, esp
495a4e: sub        esp, 0xc
495a51: push       ebx
495a52: mov        ebx, dword ptr [ebp + 8]
495a55: push       esi
495a56: push       edi
495a57: xor        edi, edi
495a59: mov        esi, ebx
495a5b: movzx      eax, word ptr [ebx]
495a5e: mov        edx, edi
495a60: mov        dword ptr [ebp - 4], edi
495a63: test       ax, ax
495a66: je         0x495aa2
495a68: push       0x3d
495a6a: mov        ecx, eax
495a6c: pop        ebx
495a6d: cmp        cx, bx
495a70: lea        eax, [edx + 1]
495a73: mov        ecx, esi
495a75: cmove      eax, edx
495a78: mov        edx, eax
495a7a: lea        edi, [ecx + 2]
495a7d: mov        ax, word ptr [ecx]
495a80: add        ecx, 2
495a83: cmp        ax, word ptr [ebp - 4]
495a87: jne        0x495a7d
495a89: sub        ecx, edi
495a8b: sar        ecx, 1
495a8d: lea        esi, [esi + ecx*2]
495a90: add        esi, 2
495a93: movzx      eax, word ptr [esi]
495a96: mov        ecx, eax
495a98: test       ax, ax
495a9b: jne        0x495a6d
495a9d: mov        ebx, dword ptr [ebp + 8]
495aa0: xor        edi, edi
495aa2: lea        eax, [edx + 1]
495aa5: push       4
495aa7: push       eax
495aa8: call       0x4a08f0
495aad: mov        esi, eax
495aaf: pop        ecx
495ab0: pop        ecx
495ab1: test       esi, esi
495ab3: jne        0x495abf
495ab5: push       edi
495ab6: call       0x49ec90
495abb: xor        eax, eax
495abd: jmp        0x495b3e
495abf: movzx      eax, word ptr [ebx]
495ac2: mov        dword ptr [ebp - 8], esi
495ac5: test       ax, ax
495ac8: je         0x495b34
495aca: mov        edx, eax
495acc: mov        ecx, ebx
495ace: lea        edi, [ecx + 2]
495ad1: mov        ax, word ptr [ecx]
495ad4: add        ecx, 2
495ad7: cmp        ax, word ptr [ebp - 4]
495adb: jne        0x495ad1
495add: sub        ecx, edi
495adf: sar        ecx, 1
495ae1: push       0x3d
495ae3: lea        eax, [ecx + 1]
495ae6: pop        ecx
495ae7: mov        dword ptr [ebp - 0xc], eax
495aea: cmp        dx, cx
495aed: je         0x495b27
495aef: push       2
495af1: push       eax
495af2: call       0x4a08f0
495af7: mov        edi, eax
495af9: pop        ecx
495afa: pop        ecx
495afb: test       edi, edi
495afd: je         0x495b44
495aff: push       ebx
495b00: push       dword ptr [ebp - 0xc]
495b03: push       edi
495b04: call       0x49f520
495b09: add        esp, 0xc
495b0c: test       eax, eax
495b0e: jne        0x495b5f
495b10: mov        eax, dword ptr [ebp - 8]
495b13: mov        dword ptr [eax], edi
495b15: add        eax, 4
495b18: mov        dword ptr [ebp - 8], eax
495b1b: xor        eax, eax
495b1d: push       eax
495b1e: call       0x49ec90
495b23: mov        eax, dword ptr [ebp - 0xc]
495b26: pop        ecx
495b27: lea        ebx, [ebx + eax*2]
495b2a: movzx      eax, word ptr [ebx]
495b2d: mov        edx, eax
495b2f: test       ax, ax
495b32: jne        0x495acc
495b34: xor        eax, eax
495b36: push       eax
495b37: call       0x49ec90
495b3c: mov        eax, esi
495b3e: pop        ecx
495b3f: pop        edi
495b40: pop        esi
495b41: pop        ebx
495b42: leave      
495b43: ret        
495b44: push       esi
495b45: call       0x4959ee
495b4a: xor        ebx, ebx
495b4c: push       ebx
495b4d: call       0x49ec90
495b52: push       ebx
495b53: call       0x49ec90
495b58: add        esp, 0xc
495b5b: xor        eax, eax
495b5d: jmp        0x495b3f
495b5f: xor        eax, eax
495b61: push       eax
495b62: push       eax
495b63: push       eax
495b64: push       eax
495b65: push       eax
495b66: call       0x495efa
495b6b: int3       
495b6c: mov        edi, edi
495b6e: push       ebx
495b6f: push       esi
495b70: push       edi
495b71: mov        edi, dword ptr [0x4d5344]
495b77: test       edi, edi
495b79: je         0x495be2
495b7b: mov        eax, dword ptr [edi]
495b7d: test       eax, eax
495b7f: je         0x495bd7
495b81: xor        ebx, ebx
495b83: push       ebx
495b84: push       ebx
495b85: push       -1
495b87: push       eax
495b88: push       ebx
495b89: push       ebx
495b8a: call       0x49ed31
495b8f: mov        ebx, eax
495b91: add        esp, 0x18
495b94: test       ebx, ebx
495b96: je         0x495be2
495b98: push       2
495b9a: push       ebx
495b9b: call       0x4a08f0
495ba0: mov        esi, eax
495ba2: pop        ecx
495ba3: pop        ecx
495ba4: test       esi, esi
495ba6: je         0x495be9
495ba8: push       ebx
495ba9: push       esi
495baa: push       -1
495bac: push       dword ptr [edi]
495bae: xor        ebx, ebx
495bb0: push       ebx
495bb1: push       ebx
495bb2: call       0x49ed31
495bb7: add        esp, 0x18
495bba: test       eax, eax
495bbc: je         0x495bdb
495bbe: push       ebx
495bbf: push       esi
495bc0: call       0x4a7748
495bc5: push       ebx
495bc6: call       0x49ec90
495bcb: add        edi, 4
495bce: add        esp, 0xc
495bd1: mov        eax, dword ptr [edi]
495bd3: test       eax, eax
495bd5: jne        0x495b83
495bd7: xor        eax, eax
495bd9: jmp        0x495be5
495bdb: push       esi
495bdc: call       0x49ec90
495be1: pop        ecx
495be2: or         eax, 0xffffffff
495be5: pop        edi
495be6: pop        esi
495be7: pop        ebx
495be8: ret        
495be9: push       0
495beb: jmp        0x495bdc
495bed: mov        edi, edi
495bef: push       ebp
495bf0: mov        ebp, esp
495bf2: push       esi
495bf3: call       0x495c15
495bf8: mov        esi, eax
495bfa: test       esi, esi
495bfc: je         0x495c10
495bfe: push       dword ptr [ebp + 8]
495c01: push       esi
495c02: call       0x495d46
495c07: pop        ecx
495c08: pop        ecx
495c09: xor        ecx, ecx
495c0b: test       eax, eax
495c0d: cmovne     esi, ecx
495c10: mov        eax, esi
495c12: pop        esi
495c13: pop        ebp
495c14: ret        
495c15: mov        edi, edi
495c17: push       esi
495c18: call       0x49ef9b
495c1d: mov        esi, eax
495c1f: test       esi, esi
495c21: je         0x495c44
495c23: mov        eax, dword ptr [esi + 0x38]
495c26: test       eax, eax
495c28: jne        0x495c51
495c2a: push       0x24
495c2c: call       0x49ece0
495c31: push       0
495c33: mov        dword ptr [esi + 0x38], eax
495c36: call       0x49ec90
495c3b: mov        eax, dword ptr [esi + 0x38]
495c3e: pop        ecx
495c3f: pop        ecx
495c40: test       eax, eax
495c42: jne        0x495c51
495c44: call       0x49499c
495c49: mov        dword ptr [eax], 0xc
495c4f: xor        eax, eax
495c51: pop        esi
495c52: ret        
495c53: mov        edi, edi
495c55: push       ebp
495c56: mov        ebp, esp
495c58: push       ecx
495c59: push       ecx
495c5a: mov        eax, dword ptr [ebp + 8]
495c5d: mov        ecx, 0x1e13380
495c62: push       ebx
495c63: push       esi
495c64: push       edi
495c65: mov        ebx, dword ptr [eax]
495c67: mov        eax, dword ptr [eax + 4]
495c6a: push       0
495c6c: push       ecx
495c6d: push       eax
495c6e: push       ebx
495c6f: mov        dword ptr [ebp - 8], eax
495c72: call       0x44c840
495c77: mov        edi, eax
495c79: lea        eax, [edi + 0x46]
495c7c: push       eax
495c7d: mov        dword ptr [ebp - 4], eax
495c80: call       0x495d0c
495c85: pop        ecx
495c86: mov        ecx, 0x15180
495c8b: imul       ecx
495c8d: mov        esi, edx
495c8f: mov        ecx, eax
495c91: mov        eax, edi
495c93: mov        edx, 0x1e13380
495c98: mov        edi, dword ptr [ebp - 8]
495c9b: imul       edx
495c9d: sub        ebx, eax
495c9f: sbb        edi, edx
495ca1: sub        ebx, ecx
495ca3: sbb        edi, esi
495ca5: mov        esi, dword ptr [ebp + 8]
495ca8: mov        dword ptr [esi], ebx
495caa: mov        dword ptr [esi + 4], edi
495cad: test       edi, edi
495caf: jg         0x495cf6
495cb1: jl         0x495cb7
495cb3: test       ebx, ebx
495cb5: jae        0x495cf6
495cb7: mov        eax, 0x1e13380
495cbc: add        ebx, eax
495cbe: mov        eax, dword ptr [ebp - 4]
495cc1: mov        dword ptr [esi], ebx
495cc3: adc        edi, 0
495cc6: dec        eax
495cc7: push       eax
495cc8: mov        dword ptr [esi + 4], edi
495ccb: mov        dword ptr [ebp - 4], eax
495cce: call       0x4869cb
495cd3: pop        ecx
495cd4: test       al, al
495cd6: je         0x495cec
495cd8: mov        eax, dword ptr [ebp + 0xc]
495cdb: add        ebx, 0x15180
495ce1: mov        dword ptr [esi], ebx
495ce3: adc        edi, 0
495ce6: mov        dword ptr [esi + 4], edi
495ce9: mov        byte ptr [eax], 1
495cec: mov        esi, dword ptr [ebp - 4]
495cef: pop        edi
495cf0: mov        eax, esi
495cf2: pop        esi
495cf3: pop        ebx
495cf4: leave      
495cf5: ret        
495cf6: mov        esi, dword ptr [ebp - 4]
495cf9: push       esi
495cfa: call       0x4869cb
495cff: pop        ecx
495d00: test       al, al
495d02: je         0x495cef
495d04: mov        ecx, dword ptr [ebp + 0xc]
495d07: mov        byte ptr [ecx], 1
495d0a: jmp        0x495cef
495d0c: mov        edi, edi
495d0e: push       ebp
495d0f: mov        ebp, esp
495d11: mov        eax, dword ptr [ebp + 8]
495d14: push       esi
495d15: mov        esi, 0x190
495d1a: push       edi
495d1b: lea        ecx, [eax - 1]
495d1e: add        eax, 0x12b
495d23: cdq        
495d24: idiv       esi
495d26: push       0x64
495d28: mov        esi, eax
495d2a: mov        eax, ecx
495d2c: cdq        
495d2d: pop        edi
495d2e: idiv       edi
495d30: pop        edi
495d31: sub        esi, eax
495d33: mov        eax, ecx
495d35: cdq        
495d36: and        edx, 3
495d39: add        eax, edx
495d3b: sar        eax, 2
495d3e: add        eax, -0x11
495d41: add        eax, esi
495d43: pop        esi
495d44: pop        ebp
495d45: ret        
495d46: mov        edi, edi
495d48: push       ebp
495d49: mov        ebp, esp
495d4b: sub        esp, 0xc
495d4e: push       esi
495d4f: mov        esi, dword ptr [ebp + 8]
495d52: test       esi, esi
495d54: jne        0x495d6c
495d56: call       0x49499c
495d5b: push       0x16
495d5d: pop        esi
495d5e: mov        dword ptr [eax], esi
495d60: call       0x495eea
495d65: mov        eax, esi
495d67: jmp        0x495e8e
495d6c: push       edi
495d6d: push       9
495d6f: or         eax, 0xffffffff
495d72: mov        edi, esi
495d74: pop        ecx
495d75: rep stosd  dword ptr es:[edi], eax
495d77: mov        edi, dword ptr [ebp + 0xc]
495d7a: test       edi, edi
495d7c: jne        0x495d8f
495d7e: call       0x49499c
495d83: push       0x16
495d85: pop        esi
495d86: mov        dword ptr [eax], esi
495d88: call       0x495eea
495d8d: jmp        0x495dc2
495d8f: mov        ecx, dword ptr [edi + 4]
495d92: mov        eax, dword ptr [edi]
495d94: mov        dword ptr [ebp - 0xc], eax
495d97: mov        dword ptr [ebp - 8], ecx
495d9a: cmp        ecx, -1
495d9d: jg         0x495da8
495d9f: jl         0x495db8
495da1: cmp        eax, 0xffff5740
495da6: jb         0x495db8
495da8: push       7
495daa: pop        edx
495dab: cmp        ecx, edx
495dad: jl         0x495dc9
495daf: jg         0x495db8
495db1: cmp        eax, 0x9358efdf
495db6: jbe        0x495dc9
495db8: call       0x49499c
495dbd: push       0x16
495dbf: pop        esi
495dc0: mov        dword ptr [eax], esi
495dc2: mov        eax, esi
495dc4: jmp        0x495e8d
495dc9: push       ebx
495dca: lea        eax, [ebp - 1]
495dcd: mov        byte ptr [ebp - 1], 0
495dd1: push       eax
495dd2: lea        eax, [ebp - 0xc]
495dd5: push       eax
... (312 more instructions in this function)
```

## Function #37 @ `0x49e00f` — 808 insns, 2252 B

```asm
49e00f: push       ebp
49e010: mov        ebp, esp
49e012: pop        ebp
49e013: jmp        0x49e280
49e018: push       ebp
49e019: mov        ebp, esp
49e01b: mov        edx, dword ptr [ebp + 8]
49e01e: push       ebx
49e01f: push       esi
49e020: push       edi
49e021: mov        eax, dword ptr [edx + 4]
49e024: test       eax, eax
49e026: je         0x49e09e
49e028: lea        ecx, [eax + 8]
49e02b: cmp        byte ptr [ecx], 0
49e02e: je         0x49e09e
49e030: test       byte ptr [edx], 0x80
49e033: mov        edi, dword ptr [ebp + 0xc]
49e036: je         0x49e03d
49e038: test       byte ptr [edi], 0x10
49e03b: jne        0x49e09e
49e03d: mov        ebx, dword ptr [edi + 4]
49e040: xor        esi, esi
49e042: cmp        eax, ebx
49e044: je         0x49e076
49e046: lea        eax, [ebx + 8]
49e049: mov        bl, byte ptr [ecx]
49e04b: cmp        bl, byte ptr [eax]
49e04d: jne        0x49e069
49e04f: test       bl, bl
49e051: je         0x49e065
49e053: mov        bl, byte ptr [ecx + 1]
49e056: cmp        bl, byte ptr [eax + 1]
49e059: jne        0x49e069
49e05b: add        ecx, 2
49e05e: add        eax, 2
49e061: test       bl, bl
49e063: jne        0x49e049
49e065: mov        eax, esi
49e067: jmp        0x49e06e
49e069: sbb        eax, eax
49e06b: or         eax, 1
49e06e: test       eax, eax
49e070: je         0x49e076
49e072: xor        eax, eax
49e074: jmp        0x49e0a1
49e076: test       byte ptr [edi], 2
49e079: je         0x49e080
49e07b: test       byte ptr [edx], 8
49e07e: je         0x49e09a
49e080: mov        eax, dword ptr [ebp + 0x10]
49e083: test       byte ptr [eax], 1
49e086: je         0x49e08d
49e088: test       byte ptr [edx], 1
49e08b: je         0x49e09a
49e08d: test       byte ptr [eax], 2
49e090: je         0x49e097
49e092: test       byte ptr [edx], 2
49e095: je         0x49e09a
49e097: xor        esi, esi
49e099: inc        esi
49e09a: mov        eax, esi
49e09c: jmp        0x49e0a1
49e09e: xor        eax, eax
49e0a0: inc        eax
49e0a1: pop        edi
49e0a2: pop        esi
49e0a3: pop        ebx
49e0a4: pop        ebp
49e0a5: ret        
49e0a6: push       0x10
49e0a8: push       0x4d0d98
49e0ad: call       0x46a620
49e0b2: xor        ebx, ebx
49e0b4: mov        eax, dword ptr [ebp + 0x10]
49e0b7: mov        ecx, dword ptr [eax + 4]
49e0ba: test       ecx, ecx
49e0bc: je         0x49e1cc
49e0c2: cmp        byte ptr [ecx + 8], bl
49e0c5: je         0x49e1cc
49e0cb: mov        edx, dword ptr [eax + 8]
49e0ce: test       edx, edx
49e0d0: jne        0x49e0da
49e0d2: cmp        dword ptr [eax], ebx
49e0d4: jge        0x49e1cc
49e0da: mov        ecx, dword ptr [eax]
49e0dc: mov        esi, dword ptr [ebp + 0xc]
49e0df: test       ecx, ecx
49e0e1: js         0x49e0e8
49e0e3: add        esi, 0xc
49e0e6: add        esi, edx
49e0e8: mov        dword ptr [ebp - 4], ebx
49e0eb: mov        edi, dword ptr [ebp + 0x14]
49e0ee: test       cl, cl
49e0f0: jns        0x49e112
49e0f2: test       byte ptr [edi], 0x10
49e0f5: je         0x49e112
49e0f7: mov        eax, dword ptr [0x4d50d4]
49e0fc: mov        dword ptr [ebp - 0x1c], eax
49e0ff: test       eax, eax
49e101: je         0x49e112
49e103: mov        ecx, eax
49e105: call       dword ptr [0x4cb9d8]
49e10b: call       dword ptr [ebp - 0x1c]
49e10e: mov        ecx, eax
49e110: jmp        0x49e11d
49e112: mov        eax, dword ptr [ebp + 8]
49e115: test       cl, 8
49e118: je         0x49e136
49e11a: mov        ecx, dword ptr [eax + 0x18]
49e11d: test       ecx, ecx
49e11f: je         0x49e1de
49e125: test       esi, esi
49e127: je         0x49e1de
49e12d: mov        dword ptr [esi], ecx
49e12f: lea        eax, [edi + 8]
49e132: push       eax
49e133: push       ecx
49e134: jmp        0x49e16d
49e136: test       byte ptr [edi], 1
49e139: je         0x49e178
49e13b: cmp        dword ptr [eax + 0x18], 0
49e13f: je         0x49e1de
49e145: test       esi, esi
49e147: je         0x49e1de
49e14d: push       dword ptr [edi + 0x14]
49e150: push       dword ptr [eax + 0x18]
49e153: push       esi
49e154: call       0x485720
49e159: add        esp, 0xc
49e15c: cmp        dword ptr [edi + 0x14], 4
49e160: jne        0x49e1b8
49e162: cmp        dword ptr [esi], 0
49e165: je         0x49e1b8
49e167: lea        eax, [edi + 8]
49e16a: push       eax
49e16b: push       dword ptr [esi]
49e16d: call       0x483eea
49e172: pop        ecx
49e173: pop        ecx
49e174: mov        dword ptr [esi], eax
49e176: jmp        0x49e1b8
49e178: mov        ecx, dword ptr [eax + 0x18]
49e17b: cmp        dword ptr [edi + 0x18], ebx
49e17e: jne        0x49e1a3
49e180: test       ecx, ecx
49e182: je         0x49e1de
49e184: test       esi, esi
49e186: je         0x49e1de
49e188: push       dword ptr [edi + 0x14]
49e18b: lea        eax, [edi + 8]
49e18e: push       eax
49e18f: push       ecx
49e190: call       0x483eea
49e195: pop        ecx
49e196: pop        ecx
49e197: push       eax
49e198: push       esi
49e199: call       0x485720
49e19e: add        esp, 0xc
49e1a1: jmp        0x49e1b8
49e1a3: test       ecx, ecx
49e1a5: je         0x49e1de
49e1a7: test       esi, esi
49e1a9: je         0x49e1de
49e1ab: test       byte ptr [edi], 4
49e1ae: push       0
49e1b0: pop        ebx
49e1b1: setne      bl
49e1b4: inc        ebx
49e1b5: mov        dword ptr [ebp - 0x20], ebx
49e1b8: mov        dword ptr [ebp - 4], 0xfffffffe
49e1bf: mov        eax, ebx
49e1c1: jmp        0x49e1ce
49e1c3: xor        eax, eax
49e1c5: inc        eax
49e1c6: ret        
49e1c7: mov        esp, dword ptr [ebp - 0x18]
49e1ca: jmp        0x49e1de
49e1cc: xor        eax, eax
49e1ce: mov        ecx, dword ptr [ebp - 0x10]
49e1d1: mov        dword ptr fs:[0], ecx
49e1d8: pop        ecx
49e1d9: pop        edi
49e1da: pop        esi
49e1db: pop        ebx
49e1dc: leave      
49e1dd: ret        
49e1de: call       0x49914e
49e1e3: int3       
49e1e4: push       8
49e1e6: push       0x4d0db8
49e1eb: call       0x46a620
49e1f0: mov        edx, dword ptr [ebp + 0x10]
49e1f3: mov        ecx, dword ptr [ebp + 0xc]
49e1f6: cmp        dword ptr [edx], 0
49e1f9: jge        0x49e1ff
49e1fb: mov        edi, ecx
49e1fd: jmp        0x49e205
49e1ff: lea        edi, [ecx + 0xc]
49e202: add        edi, dword ptr [edx + 8]
49e205: mov        dword ptr [ebp - 4], 0
49e20c: mov        esi, dword ptr [ebp + 0x14]
49e20f: push       esi
49e210: push       edx
49e211: push       ecx
49e212: mov        ebx, dword ptr [ebp + 8]
49e215: push       ebx
49e216: call       0x49e0a6
49e21b: add        esp, 0x10
49e21e: sub        eax, 1
49e221: je         0x49e244
49e223: sub        eax, 1
49e226: jne        0x49e25c
49e228: lea        eax, [esi + 8]
49e22b: push       eax
49e22c: push       dword ptr [ebx + 0x18]
49e22f: call       0x483eea
49e234: pop        ecx
49e235: pop        ecx
49e236: push       1
49e238: push       eax
49e239: push       dword ptr [esi + 0x18]
49e23c: push       edi
49e23d: call       0x49dcad
49e242: jmp        0x49e25c
49e244: lea        eax, [esi + 8]
49e247: push       eax
49e248: push       dword ptr [ebx + 0x18]
49e24b: call       0x483eea
49e250: pop        ecx
49e251: pop        ecx
49e252: push       eax
49e253: push       dword ptr [esi + 0x18]
49e256: push       edi
49e257: call       0x49dc9d
49e25c: mov        dword ptr [ebp - 4], 0xfffffffe
49e263: mov        ecx, dword ptr [ebp - 0x10]
49e266: mov        dword ptr fs:[0], ecx
49e26d: pop        ecx
49e26e: pop        edi
49e26f: pop        esi
49e270: pop        ebx
49e271: leave      
49e272: ret        
49e273: xor        eax, eax
49e275: inc        eax
49e276: ret        
49e277: mov        esp, dword ptr [ebp - 0x18]
49e27a: call       0x49914e
49e27f: int3       
49e280: push       ebp
49e281: mov        ebp, esp
49e283: push       ebx
49e284: push       esi
49e285: push       edi
49e286: push       dword ptr [ebp + 0x10]
49e289: call       0x49e92c
49e28e: pop        ecx
49e28f: call       0x49da97
49e294: mov        ecx, dword ptr [ebp + 0x18]
49e297: xor        esi, esi
49e299: mov        edx, dword ptr [ebp + 8]
49e29c: mov        ebx, 0x1fffffff
49e2a1: mov        edi, 0x19930522
49e2a6: cmp        dword ptr [eax + 0x20], esi
49e2a9: jne        0x49e2cd
49e2ab: cmp        dword ptr [edx], 0xe06d7363
49e2b1: je         0x49e2cd
49e2b3: cmp        dword ptr [edx], 0x80000026
49e2b9: je         0x49e2cd
49e2bb: mov        eax, dword ptr [ecx]
49e2bd: and        eax, ebx
49e2bf: cmp        eax, edi
49e2c1: jb         0x49e2cd
49e2c3: test       byte ptr [ecx + 0x20], 1
49e2c7: jne        0x49e37a
49e2cd: test       byte ptr [edx + 4], 0x66
49e2d1: je         0x49e2f9
49e2d3: cmp        dword ptr [ecx + 4], esi
49e2d6: je         0x49e37a
49e2dc: cmp        dword ptr [ebp + 0x1c], esi
49e2df: jne        0x49e37a
49e2e5: push       ecx
49e2e6: push       dword ptr [ebp + 0x14]
49e2e9: push       dword ptr [ebp + 0xc]
49e2ec: call       0x49dc7a
49e2f1: add        esp, 0xc
49e2f4: jmp        0x49e37a
49e2f9: cmp        dword ptr [ecx + 0xc], esi
49e2fc: jne        0x49e31c
49e2fe: mov        eax, dword ptr [ecx]
49e300: and        eax, ebx
49e302: cmp        eax, 0x19930521
49e307: jb         0x49e30e
49e309: cmp        dword ptr [ecx + 0x1c], esi
49e30c: jne        0x49e31c
49e30e: cmp        eax, edi
49e310: jb         0x49e37a
49e312: mov        eax, dword ptr [ecx + 0x20]
49e315: shr        eax, 2
49e318: test       al, 1
49e31a: je         0x49e37a
49e31c: cmp        dword ptr [edx], 0xe06d7363
49e322: jne        0x49e35e
49e324: cmp        dword ptr [edx + 0x10], 3
49e328: jb         0x49e35e
49e32a: cmp        dword ptr [edx + 0x14], edi
49e32d: jbe        0x49e35e
49e32f: mov        eax, dword ptr [edx + 0x1c]
49e332: mov        esi, dword ptr [eax + 8]
49e335: test       esi, esi
49e337: je         0x49e35e
49e339: movzx      eax, byte ptr [ebp + 0x24]
49e33d: push       eax
49e33e: push       dword ptr [ebp + 0x20]
49e341: push       dword ptr [ebp + 0x1c]
49e344: push       ecx
49e345: push       dword ptr [ebp + 0x14]
49e348: mov        ecx, esi
49e34a: push       dword ptr [ebp + 0x10]
49e34d: push       dword ptr [ebp + 0xc]
49e350: push       edx
49e351: call       dword ptr [0x4cb9d8]
49e357: call       esi
49e359: add        esp, 0x20
49e35c: jmp        0x49e37d
49e35e: push       dword ptr [ebp + 0x20]
49e361: push       dword ptr [ebp + 0x1c]
49e364: push       dword ptr [ebp + 0x24]
49e367: push       ecx
49e368: push       dword ptr [ebp + 0x14]
49e36b: push       dword ptr [ebp + 0x10]
49e36e: push       dword ptr [ebp + 0xc]
49e371: push       edx
49e372: call       0x49e382
49e377: add        esp, 0x20
49e37a: xor        eax, eax
49e37c: inc        eax
49e37d: pop        edi
49e37e: pop        esi
49e37f: pop        ebx
49e380: pop        ebp
49e381: ret        
49e382: push       ebp
49e383: mov        ebp, esp
49e385: sub        esp, 0x64
49e388: push       ebx
49e389: push       esi
49e38a: push       edi
49e38b: mov        edi, dword ptr [ebp + 0x18]
49e38e: xor        eax, eax
49e390: push       edi
49e391: push       dword ptr [ebp + 0x14]
49e394: mov        dword ptr [ebp - 0x10], eax
49e397: push       dword ptr [ebp + 0xc]
49e39a: mov        byte ptr [ebp - 0x18], al
49e39d: call       0x4a9bda
49e3a2: mov        ecx, eax
49e3a4: add        esp, 0xc
49e3a7: mov        dword ptr [ebp - 8], ecx
49e3aa: cmp        ecx, -1
49e3ad: jl         0x49e71f
49e3b3: cmp        ecx, dword ptr [edi + 4]
49e3b6: jge        0x49e71f
49e3bc: mov        ebx, dword ptr [ebp + 8]
49e3bf: cmp        dword ptr [ebx], 0xe06d7363
49e3c5: jne        0x49e4c2
49e3cb: cmp        dword ptr [ebx + 0x10], 3
49e3cf: jne        0x49e4c2
49e3d5: cmp        dword ptr [ebx + 0x14], 0x19930520
49e3dc: je         0x49e3f4
49e3de: cmp        dword ptr [ebx + 0x14], 0x19930521
49e3e5: je         0x49e3f4
49e3e7: cmp        dword ptr [ebx + 0x14], 0x19930522
49e3ee: jne        0x49e4c2
49e3f4: xor        esi, esi
49e3f6: cmp        dword ptr [ebx + 0x1c], esi
49e3f9: jne        0x49e4c2
49e3ff: call       0x49da97
49e404: cmp        dword ptr [eax + 0x10], esi
49e407: je         0x49e6b5
49e40d: call       0x49da97
49e412: mov        ebx, dword ptr [eax + 0x10]
49e415: call       0x49da97
49e41a: mov        byte ptr [ebp - 0x18], 1
49e41e: mov        eax, dword ptr [eax + 0x14]
49e421: mov        dword ptr [ebp - 4], eax
49e424: test       ebx, ebx
49e426: je         0x49e71f
49e42c: cmp        dword ptr [ebx], 0xe06d7363
49e432: jne        0x49e45e
49e434: cmp        dword ptr [ebx + 0x10], 3
49e438: jne        0x49e45e
49e43a: cmp        dword ptr [ebx + 0x14], 0x19930520
49e441: je         0x49e455
49e443: cmp        dword ptr [ebx + 0x14], 0x19930521
49e44a: je         0x49e455
49e44c: cmp        dword ptr [ebx + 0x14], 0x19930522
49e453: jne        0x49e45e
49e455: cmp        dword ptr [ebx + 0x1c], esi
49e458: je         0x49e71f
49e45e: call       0x49da97
49e463: cmp        dword ptr [eax + 0x1c], esi
49e466: je         0x49e4ca
49e468: call       0x49da97
49e46d: mov        eax, dword ptr [eax + 0x1c]
49e470: mov        dword ptr [ebp - 0xc], eax
49e473: call       0x49da97
49e478: push       dword ptr [ebp - 0xc]
49e47b: push       ebx
49e47c: mov        dword ptr [eax + 0x1c], esi
49e47f: call       0x49df33
49e484: pop        ecx
49e485: pop        ecx
49e486: test       al, al
49e488: jne        0x49e4ca
49e48a: mov        edi, dword ptr [ebp - 0xc]
49e48d: cmp        dword ptr [edi], esi
49e48f: jle        0x49e6ba
49e495: mov        eax, dword ptr [edi + 4]
49e498: push       0x4d2ee0
49e49d: mov        ecx, dword ptr [esi + eax + 4]
49e4a1: call       0x49dcfb
49e4a6: test       al, al
49e4a8: jne        0x49e6bf
49e4ae: mov        eax, dword ptr [ebp - 0x10]
49e4b1: add        esi, 0x10
49e4b4: inc        eax
49e4b5: mov        dword ptr [ebp - 0x10], eax
49e4b8: cmp        eax, dword ptr [edi]
49e4ba: jge        0x49e6ba
49e4c0: jmp        0x49e495
49e4c2: mov        edx, dword ptr [ebp + 0x10]
49e4c5: mov        dword ptr [ebp - 4], edx
49e4c8: jmp        0x49e4d0
49e4ca: mov        edx, dword ptr [ebp - 4]
49e4cd: mov        ecx, dword ptr [ebp - 8]
49e4d0: xor        eax, eax
49e4d2: mov        dword ptr [ebp - 0x30], edi
49e4d5: mov        dword ptr [ebp - 0x2c], eax
49e4d8: cmp        dword ptr [ebx], 0xe06d7363
49e4de: jne        0x49e684
49e4e4: cmp        dword ptr [ebx + 0x10], 3
49e4e8: jne        0x49e684
49e4ee: cmp        dword ptr [ebx + 0x14], 0x19930520
49e4f5: je         0x49e50d
49e4f7: cmp        dword ptr [ebx + 0x14], 0x19930521
49e4fe: je         0x49e50d
49e500: cmp        dword ptr [ebx + 0x14], 0x19930522
49e507: jne        0x49e684
49e50d: cmp        dword ptr [edi + 0xc], eax
49e510: jbe        0x49e624
49e516: push       dword ptr [ebp + 0x20]
49e519: lea        eax, [ebp - 0x30]
49e51c: push       edi
49e51d: push       dword ptr [ebp + 0x14]
49e520: push       ecx
49e521: push       eax
49e522: lea        eax, [ebp - 0x40]
49e525: push       eax
49e526: call       0x483a19
49e52b: mov        edx, dword ptr [ebp - 0x3c]
49e52e: add        esp, 0x18
49e531: mov        eax, dword ptr [ebp - 0x40]
49e534: mov        dword ptr [ebp - 0x28], eax
49e537: mov        dword ptr [ebp - 0xc], edx
49e53a: cmp        edx, dword ptr [ebp - 0x34]
49e53d: jae        0x49e624
49e543: imul       ecx, edx, 0x14
49e546: mov        dword ptr [ebp - 0x1c], ecx
49e549: mov        eax, dword ptr [eax]
49e54b: lea        edi, [ebp - 0x64]
49e54e: push       5
49e550: mov        esi, dword ptr [eax + 0x10]
49e553: mov        eax, dword ptr [ebp - 8]
49e556: add        esi, ecx
49e558: pop        ecx
49e559: rep movsd  dword ptr es:[edi], dword ptr [esi]
49e55b: cmp        dword ptr [ebp - 0x64], eax
49e55e: jg         0x49e608
49e564: cmp        eax, dword ptr [ebp - 0x60]
49e567: jg         0x49e608
49e56d: xor        ecx, ecx
49e56f: mov        dword ptr [ebp - 0x10], ecx
49e572: cmp        dword ptr [ebp - 0x58], ecx
49e575: je         0x49e608
49e57b: mov        edx, dword ptr [ebx + 0x1c]
49e57e: mov        eax, dword ptr [edx + 0xc]
49e581: mov        esi, dword ptr [eax]
49e583: add        eax, 4
49e586: mov        dword ptr [ebp - 0x20], eax
49e589: mov        eax, dword ptr [ebp - 0x54]
49e58c: mov        dword ptr [ebp - 0x24], esi
49e58f: mov        dword ptr [ebp - 0x14], eax
49e592: mov        esi, eax
49e594: lea        edi, [ebp - 0x50]
49e597: movsd      dword ptr es:[edi], dword ptr [esi]
49e598: movsd      dword ptr es:[edi], dword ptr [esi]
49e599: movsd      dword ptr es:[edi], dword ptr [esi]
... (308 more instructions in this function)
```

## Function #38 @ `0x49a5d0` — 793 insns, 2202 B

```asm
49a5d0: mov        edi, edi
49a5d2: push       ebp
49a5d3: mov        ebp, esp
49a5d5: movsd      xmm1, qword ptr [ebp + 8]
49a5da: sub        esp, 0x10
49a5dd: xorps      xmm0, xmm0
49a5e0: ucomisd    xmm1, xmm0
49a5e4: lahf       
49a5e5: test       ah, 0x44
49a5e8: jp         0x49a5ff
49a5ea: mov        eax, dword ptr [ebp + 0x10]
49a5ed: movsd      qword ptr [ebp - 8], xmm0
49a5f2: fld        qword ptr [ebp - 8]
49a5f5: mov        dword ptr [eax], 0
49a5fb: mov        esp, ebp
49a5fd: pop        ebp
49a5fe: ret        
49a5ff: mov        edx, dword ptr [ebp + 0xc]
49a602: xor        eax, eax
49a604: mov        ecx, edx
49a606: and        ecx, 0x7ff00000
49a60c: or         eax, ecx
49a60e: jne        0x49a6a6
49a614: mov        ecx, dword ptr [ebp + 8]
49a617: mov        eax, edx
49a619: and        eax, 0xfffff
49a61e: or         ecx, eax
49a620: je         0x49a6a6
49a626: push       ebx
49a627: xor        ebx, ebx
49a629: movsd      qword ptr [ebp - 0x10], xmm1
49a62e: comisd     xmm0, xmm1
49a632: mov        edx, dword ptr [ebp - 0x10]
49a635: push       esi
49a636: push       edi
49a637: mov        edi, dword ptr [ebp - 0xc]
49a63a: mov        dword ptr [ebp - 4], 0
49a641: seta       bl
49a644: and        edi, 0xfffff
49a64a: bsr        esi, edi
49a64d: setne      al
49a650: test       al, al
49a652: je         0x49a659
49a654: add        esi, 0x20
49a657: jmp        0x49a65c
49a659: bsr        esi, edx
49a65c: mov        ecx, 0x34
49a661: mov        eax, edx
49a663: sub        ecx, esi
49a665: mov        edx, edi
49a667: call       0x4a3300
49a66c: and        edx, 0xffefffff
49a672: test       ebx, ebx
49a674: je         0x49a67c
49a676: or         edx, 0x80000000
49a67c: mov        dword ptr [ebp + 0xc], edx
49a67f: lea        edx, [esi - 0x431]
49a685: mov        dword ptr [ebp + 8], eax
49a688: movsd      xmm0, qword ptr [ebp + 8]
49a68d: movsd      qword ptr [ebp - 0x10], xmm0
49a692: mov        ecx, dword ptr [ebp - 0xc]
49a695: pop        edi
49a696: and        ecx, 0xbfefffff
49a69c: pop        esi
49a69d: or         ecx, 0x3fe00000
49a6a3: pop        ebx
49a6a4: jmp        0x49a6c9
49a6a6: movsd      qword ptr [ebp - 0x10], xmm1
49a6ab: mov        ecx, dword ptr [ebp - 0xc]
49a6ae: shr        edx, 0x14
49a6b1: and        ecx, 0xbfefffff
49a6b7: and        edx, 0x7ff
49a6bd: or         ecx, 0x3fe00000
49a6c3: sub        edx, 0x3fe
49a6c9: mov        eax, dword ptr [ebp - 0x10]
49a6cc: mov        dword ptr [ebp - 8], eax
49a6cf: mov        eax, dword ptr [ebp + 0x10]
49a6d2: mov        dword ptr [ebp - 4], ecx
49a6d5: fld        qword ptr [ebp - 8]
49a6d8: mov        dword ptr [eax], edx
49a6da: mov        esp, ebp
49a6dc: pop        ebp
49a6dd: ret        
49a6de: mov        edi, edi
49a6e0: push       ebp
49a6e1: mov        ebp, esp
49a6e3: cmp        dword ptr [ebp + 8], 0
49a6e7: jne        0x49a6fe
49a6e9: call       0x49499c
49a6ee: mov        dword ptr [eax], 0x16
49a6f4: call       0x495eea
49a6f9: or         eax, 0xffffffff
49a6fc: pop        ebp
49a6fd: ret        
49a6fe: mov        eax, dword ptr [ebp + 0xc]
49a701: test       eax, eax
49a703: je         0x49a6e9
49a705: push       0
49a707: push       dword ptr [eax + 4]
49a70a: push       dword ptr [eax]
49a70c: push       dword ptr [ebp + 8]
49a70f: call       0x49543a
49a714: add        esp, 0x10
49a717: pop        ebp
49a718: ret        
49a719: mov        edi, edi
49a71b: push       ebp
49a71c: mov        ebp, esp
49a71e: sub        esp, 0x28
49a721: lea        ecx, [ebp - 0x28]
49a724: push       esi
49a725: push       0
49a727: call       0x4890e0
49a72c: lea        eax, [ebp - 0x28]
49a72f: push       eax
49a730: push       dword ptr [ebp + 8]
49a733: call       0x49ad57
49a738: pop        ecx
49a739: pop        ecx
49a73a: lea        ecx, [ebp - 0x28]
49a73d: mov        esi, eax
49a73f: call       0x489140
49a744: mov        eax, esi
49a746: pop        esi
49a747: leave      
49a748: ret        
49a749: mov        edi, edi
49a74b: push       ebp
49a74c: mov        ebp, esp
49a74e: sub        esp, 0x28
49a751: lea        ecx, [ebp - 0x28]
49a754: push       esi
49a755: push       edi
49a756: push       0
49a758: call       0x4890e0
49a75d: lea        eax, [ebp - 0x28]
49a760: push       eax
49a761: push       dword ptr [ebp + 8]
49a764: call       0x49add7
49a769: pop        ecx
49a76a: pop        ecx
49a76b: lea        ecx, [ebp - 0x28]
49a76e: mov        esi, eax
49a770: mov        edi, edx
49a772: call       0x489140
49a777: mov        edx, edi
49a779: mov        eax, esi
49a77b: pop        edi
49a77c: pop        esi
49a77d: leave      
49a77e: ret        
49a77f: mov        edi, edi
49a781: push       ebp
49a782: mov        ebp, esp
49a784: pop        ebp
49a785: jmp        0x49ab84
49a78a: mov        edi, edi
49a78c: push       ebp
49a78d: mov        ebp, esp
49a78f: push       ecx
49a790: push       ecx
49a791: mov        al, byte ptr [ebp + 0x10]
49a794: cmp        al, 1
49a796: je         0x49a7c4
49a798: cmp        al, 2
49a79a: je         0x49a7c4
49a79c: mov        eax, dword ptr [ebp + 8]
49a79f: xorps      xmm0, xmm0
49a7a2: movlpd     qword ptr [ebp - 8], xmm0
49a7a7: mov        edx, dword ptr [ebp - 4]
49a7aa: mov        ecx, dword ptr [ebp - 8]
49a7ad: cmp        eax, dword ptr [ebp + 0xc]
49a7b0: je         0x49a7c0
49a7b2: cmp        byte ptr [eax], 0xa
49a7b5: jne        0x49a7bd
49a7b7: add        ecx, 1
49a7ba: adc        edx, 0
49a7bd: inc        eax
49a7be: jmp        0x49a7ad
49a7c0: mov        eax, ecx
49a7c2: leave      
49a7c3: ret        
49a7c4: mov        ecx, dword ptr [ebp + 8]
49a7c7: xorps      xmm0, xmm0
49a7ca: movlpd     qword ptr [ebp - 8], xmm0
49a7cf: mov        edx, dword ptr [ebp - 4]
49a7d2: mov        eax, dword ptr [ebp - 8]
49a7d5: cmp        ecx, dword ptr [ebp + 0xc]
49a7d8: je         0x49a7eb
49a7da: cmp        word ptr [ecx], 0xa
49a7de: jne        0x49a7e6
49a7e0: add        eax, 1
49a7e3: adc        edx, 0
49a7e6: add        ecx, 2
49a7e9: jmp        0x49a7d5
49a7eb: shld       edx, eax, 1
49a7ef: add        eax, eax
49a7f1: leave      
49a7f2: ret        
49a7f3: mov        edi, edi
49a7f5: push       ebp
49a7f6: mov        ebp, esp
49a7f8: mov        eax, 0x1020
49a7fd: call       0x44c960
49a802: mov        eax, dword ptr [0x4d2340]
49a807: xor        eax, ebp
49a809: mov        dword ptr [ebp - 4], eax
49a80c: mov        eax, dword ptr [ebp + 0x14]
49a80f: push       ebx
49a810: push       dword ptr [ebp + 8]
49a813: mov        dword ptr [ebp - 0x100c], eax
49a819: call       0x4a3180
49a81e: pop        ecx
49a81f: mov        ecx, dword ptr [ebp + 8]
49a822: mov        ebx, eax
49a824: cmp        dword ptr [ecx + 8], 0
49a828: jne        0x49a835
49a82a: mov        eax, dword ptr [ebp + 0xc]
49a82d: mov        edx, dword ptr [ebp + 0x10]
49a830: jmp        0x49a9ac
49a835: mov        eax, dword ptr [ecx]
49a837: sub        eax, dword ptr [ecx + 4]
49a83a: push       esi
49a83b: push       edi
49a83c: push       0
49a83e: cdq        
49a83f: push       2
49a841: push       edx
49a842: push       eax
49a843: call       0x44c840
49a848: push       dword ptr [ebp - 0x100c]
49a84e: mov        ecx, ebx
49a850: mov        dword ptr [ebp - 0x1008], eax
49a856: mov        esi, ebx
49a858: mov        dword ptr [ebp - 0x1014], edx
49a85e: and        ecx, 0x3f
49a861: sar        esi, 6
49a864: imul       edi, ecx, 0x38
49a867: push       0
49a869: mov        eax, dword ptr [esi*4 + 0x4d5660]
49a870: push       dword ptr [edi + eax + 0x24]
49a874: push       dword ptr [edi + eax + 0x20]
49a878: push       ebx
49a879: call       0x4a6c94
49a87e: mov        ecx, dword ptr [esi*4 + 0x4d5660]
49a885: add        esp, 0x14
49a888: mov        dword ptr [ebp - 0x1010], eax
49a88e: mov        eax, edx
49a890: mov        edx, dword ptr [ebp - 0x1010]
49a896: mov        dword ptr [ebp - 0x1020], eax
49a89c: cmp        edx, dword ptr [edi + ecx + 0x20]
49a8a0: jne        0x49a9a5
49a8a6: cmp        eax, dword ptr [edi + ecx + 0x24]
49a8aa: jne        0x49a9a5
49a8b0: xor        esi, esi
49a8b2: lea        eax, [ebp - 0x101c]
49a8b8: push       esi
49a8b9: push       eax
49a8ba: push       0x1000
49a8bf: lea        eax, [ebp - 0x1004]
49a8c5: push       eax
49a8c6: push       dword ptr [edi + ecx + 0x18]
49a8ca: call       dword ptr [0x4cc0f4]  ; KERNEL32.dll!ReadFile
49a8d0: test       eax, eax
49a8d2: je         0x49a9a5
49a8d8: push       dword ptr [ebp - 0x100c]
49a8de: push       esi
49a8df: push       dword ptr [ebp + 0x10]
49a8e2: push       dword ptr [ebp + 0xc]
49a8e5: push       ebx
49a8e6: call       0x4a6c94
49a8eb: add        esp, 0x14
49a8ee: cmp        edx, esi
49a8f0: jl         0x49a9a5
49a8f6: jg         0x49a900
49a8f8: cmp        eax, esi
49a8fa: jb         0x49a9a5
49a900: mov        ebx, dword ptr [ebp - 0x1014]
49a906: mov        eax, dword ptr [ebp - 0x101c]
49a90c: cmp        ebx, esi
49a90e: jg         0x49a9a5
49a914: jl         0x49a922
49a916: cmp        dword ptr [ebp - 0x1008], eax
49a91c: ja         0x49a9a5
49a922: lea        edi, [ebp - 0x1004]
49a928: xorps      xmm0, xmm0
49a92b: add        edi, eax
49a92d: movlpd     qword ptr [ebp - 0x1018], xmm0
49a935: lea        ecx, [ebp - 0x1004]
49a93b: cmp        dword ptr [ebp - 0x1008], esi
49a941: jne        0x49a947
49a943: cmp        ebx, esi
49a945: je         0x49a98c
49a947: mov        edx, dword ptr [ebp - 0x1014]
49a94d: mov        esi, dword ptr [ebp - 0x1018]
49a953: cmp        ecx, edi
49a955: jae        0x49a98c
49a957: mov        al, byte ptr [ecx]
49a959: cmp        al, 0xd
49a95b: jne        0x49a96d
49a95d: lea        eax, [edi - 1]
49a960: cmp        ecx, eax
49a962: jae        0x49a979
49a964: cmp        byte ptr [ecx + 1], 0xa
49a968: jne        0x49a979
49a96a: inc        ecx
49a96b: jmp        0x49a979
49a96d: movzx      eax, al
49a970: movsx      eax, byte ptr [eax + 0x4d2500]
49a977: add        ecx, eax
49a979: add        esi, 1
49a97c: adc        edx, 0
49a97f: inc        ecx
49a980: cmp        esi, dword ptr [ebp - 0x1008]
49a986: jne        0x49a953
49a988: cmp        edx, ebx
49a98a: jne        0x49a953
49a98c: lea        eax, [ebp - 0x1004]
49a992: sub        ecx, eax
49a994: mov        eax, ecx
49a996: cdq        
49a997: add        eax, dword ptr [ebp - 0x1010]
49a99d: adc        edx, dword ptr [ebp - 0x1020]
49a9a3: jmp        0x49a9aa
49a9a5: or         edx, 0xffffffff
49a9a8: mov        eax, edx
49a9aa: pop        edi
49a9ab: pop        esi
49a9ac: mov        ecx, dword ptr [ebp - 4]
49a9af: xor        ecx, ebp
49a9b1: pop        ebx
49a9b2: call       0x44c771
49a9b7: leave      
49a9b8: ret        
49a9b9: mov        edi, edi
49a9bb: push       ebp
49a9bc: mov        ebp, esp
49a9be: sub        esp, 0x24
49a9c1: push       ebx
49a9c2: push       esi
49a9c3: push       edi
49a9c4: push       dword ptr [ebp + 8]
49a9c7: call       0x4a3180
49a9cc: mov        edx, eax
49a9ce: mov        dword ptr [ebp - 0x20], eax
49a9d1: and        eax, 0x3f
49a9d4: sar        edx, 6
49a9d7: imul       eax, eax, 0x38
49a9da: xor        ebx, ebx
49a9dc: pop        ecx
49a9dd: inc        ebx
49a9de: mov        dword ptr [ebp - 0x24], edx
49a9e1: mov        ecx, dword ptr [edx*4 + 0x4d5660]
49a9e8: xor        edi, edi
49a9ea: mov        dword ptr [ebp - 0x1c], ecx
49a9ed: mov        dword ptr [ebp - 0x18], eax
49a9f0: mov        dword ptr [ebp - 0xc], edi
49a9f3: mov        al, byte ptr [ecx + eax + 0x29]
49a9f7: mov        byte ptr [ebp - 0x14], al
49a9fa: cmp        al, bl
49a9fc: jne        0x49aa06
49a9fe: push       2
49aa00: pop        esi
49aa01: mov        dword ptr [ebp - 8], esi
49aa04: jmp        0x49aa09
49aa06: mov        dword ptr [ebp - 8], ebx
49aa09: mov        eax, dword ptr [ebp + 8]
49aa0c: mov        ecx, dword ptr [eax + 8]
49aa0f: mov        dword ptr [ebp - 0x10], ecx
49aa12: test       ecx, ecx
49aa14: jne        0x49aa21
49aa16: mov        eax, dword ptr [ebp + 0xc]
49aa19: mov        edx, dword ptr [ebp + 0x10]
49aa1c: jmp        0x49ab7f
49aa21: mov        ecx, dword ptr [eax]
49aa23: sub        ecx, dword ptr [eax + 4]
49aa26: mov        esi, dword ptr [ebp - 0x1c]
49aa29: mov        eax, ecx
49aa2b: cdq        
49aa2c: mov        ecx, eax
49aa2e: mov        dword ptr [ebp - 4], edx
49aa31: mov        eax, dword ptr [ebp - 0x10]
49aa34: cdq        
49aa35: add        ecx, eax
49aa37: mov        eax, dword ptr [ebp - 4]
49aa3a: mov        dword ptr [ebp - 0x10], ecx
49aa3d: adc        eax, edx
49aa3f: mov        edx, dword ptr [ebp - 0x18]
49aa42: mov        dword ptr [ebp - 4], eax
49aa45: cmp        byte ptr [esi + edx + 0x28], 0
49aa4a: mov        esi, dword ptr [ebp - 8]
49aa4d: jl         0x49aa63
49aa4f: mov        ebx, dword ptr [ebp - 0xc]
49aa52: push       ebx
49aa53: push       esi
49aa54: push       eax
49aa55: push       ecx
49aa56: call       0x44c840
49aa5b: push       ebx
49aa5c: mov        ebx, esi
49aa5e: jmp        0x49ab65
49aa63: push       dword ptr [ebp + 0x1c]
49aa66: mov        esi, dword ptr [ebp - 0x20]
49aa69: push       2
49aa6b: push       edi
49aa6c: push       edi
49aa6d: push       esi
49aa6e: call       0x4a6c94
49aa73: add        esp, 0x14
49aa76: cmp        eax, dword ptr [ebp + 0xc]
49aa79: jne        0x49aac6
49aa7b: cmp        edx, dword ptr [ebp + 0x10]
49aa7e: jne        0x49aac6
49aa80: mov        esi, dword ptr [ebp + 8]
49aa83: push       dword ptr [ebp - 0x14]
49aa86: mov        eax, dword ptr [ebp - 0x10]
49aa89: mov        ecx, dword ptr [esi + 4]
49aa8c: add        eax, ecx
49aa8e: push       eax
49aa8f: push       ecx
49aa90: call       0x49a78a
49aa95: mov        ecx, eax
49aa97: add        esp, 0xc
49aa9a: add        ecx, dword ptr [ebp - 0x10]
49aa9d: mov        eax, dword ptr [esi + 0xc]
49aaa0: adc        edx, dword ptr [ebp - 4]
49aaa3: nop        
49aaa4: shr        eax, 5
49aaa7: test       bl, al
49aaa9: je         0x49ab54
49aaaf: mov        al, byte ptr [ebp - 0x14]
49aab2: cmp        al, bl
49aab4: je         0x49aaba
49aab6: cmp        al, 2
49aab8: jne        0x49aabd
49aaba: push       2
49aabc: pop        ebx
49aabd: add        ecx, ebx
49aabf: adc        edx, edi
49aac1: jmp        0x49ab54
49aac6: push       dword ptr [ebp + 0x1c]
49aac9: push       edi
49aaca: push       dword ptr [ebp + 0x10]
49aacd: push       dword ptr [ebp + 0xc]
49aad0: push       esi
49aad1: call       0x4a6c94
49aad6: and        eax, edx
49aad8: add        esp, 0x14
49aadb: or         edx, 0xffffffff
49aade: cmp        eax, edx
49aae0: jne        0x49aae9
49aae2: mov        eax, edx
49aae4: jmp        0x49ab7f
49aae9: cmp        dword ptr [ebp - 4], edi
49aaec: jg         0x49ab1d
49aaee: mov        eax, 0x200
49aaf3: mov        dword ptr [ebp - 4], eax
49aaf6: jl         0x49aafd
49aaf8: cmp        dword ptr [ebp - 0x10], eax
49aafb: ja         0x49ab1d
49aafd: mov        eax, dword ptr [ebp + 8]
49ab00: mov        eax, dword ptr [eax + 0xc]
49ab03: nop        
49ab04: shr        eax, 6
49ab07: test       bl, al
49ab09: je         0x49ab1d
49ab0b: mov        eax, dword ptr [ebp + 8]
49ab0e: mov        eax, dword ptr [eax + 0xc]
49ab11: nop        
49ab12: shr        eax, 8
49ab15: test       bl, al
49ab17: jne        0x49ab1d
49ab19: mov        edx, edi
49ab1b: jmp        0x49ab27
49ab1d: mov        eax, dword ptr [ebp + 8]
49ab20: mov        eax, dword ptr [eax + 0x18]
49ab23: cdq        
49ab24: mov        dword ptr [ebp - 4], eax
49ab27: mov        ecx, dword ptr [ebp - 0x24]
49ab2a: mov        eax, dword ptr [ebp - 0x18]
49ab2d: mov        ecx, dword ptr [ecx*4 + 0x4d5660]
49ab34: test       byte ptr [eax + ecx + 0x28], 4
49ab39: je         0x49ab51
49ab3b: mov        al, byte ptr [ebp - 0x14]
49ab3e: cmp        al, bl
49ab40: je         0x49ab46
49ab42: cmp        al, 2
49ab44: jne        0x49ab49
49ab46: push       2
49ab48: pop        ebx
49ab49: mov        ecx, dword ptr [ebp - 4]
49ab4c: jmp        0x49aabd
49ab51: mov        ecx, dword ptr [ebp - 4]
49ab54: push       dword ptr [ebp - 0xc]
49ab57: mov        ebx, dword ptr [ebp - 8]
49ab5a: push       ebx
49ab5b: push       edx
49ab5c: push       ecx
49ab5d: call       0x44c840
49ab62: push       dword ptr [ebp - 0xc]
... (293 more instructions in this function)
```

## Function #39 @ `0x41b100` — 759 insns, 2669 B

```asm
41b100: push       ebp
41b101: mov        ebp, esp
41b103: push       ebx
41b104: push       edi
41b105: push       esi
41b106: sub        esp, 0xa8
41b10c: mov        dword ptr [ebp - 0x20], ecx
41b10f: mov        edx, dword ptr [ebp + 0xc]
41b112: mov        dword ptr [ebp - 0x1c], esp
41b115: mov        dword ptr [ebp - 0x10], 0xffffffff
41b11c: lea        eax, [ebp - 0x18]
41b11f: mov        dword ptr [ebp - 0x14], 0x423710
41b126: mov        ecx, dword ptr fs:[0]
41b12d: mov        dword ptr [ebp - 0x18], ecx
41b130: mov        dword ptr fs:[0], eax
41b136: xorps      xmm0, xmm0
41b139: movups     xmmword ptr [ebp - 0xb4], xmm0
41b140: mov        dword ptr [ebp - 0xa4], 0
41b14a: mov        dword ptr [ebp - 0xa0], 7
41b154: movups     xmmword ptr [ebp - 0x9c], xmm0
41b15b: mov        dword ptr [ebp - 0x8c], 0
41b165: mov        dword ptr [ebp - 0x88], 7
41b16f: movups     xmmword ptr [ebp - 0x84], xmm0
41b176: mov        dword ptr [ebp - 0x74], 0
41b17d: mov        dword ptr [ebp - 0x70], 7
41b184: mov        dword ptr [edx + 0x10], 0
41b18b: cmp        dword ptr [edx + 0x14], 8
41b18f: mov        eax, edx
41b191: jb         0x41b195
41b193: mov        eax, dword ptr [edx]
41b195: mov        word ptr [eax], 0
41b19a: mov        dword ptr [ebp - 0x10], 0
41b1a1: lea        eax, [ebp - 0x9c]
41b1a7: push       eax
41b1a8: push       1
41b1aa: push       0
41b1ac: call       0x431a30
41b1b1: add        esp, 0xc
41b1b4: test       al, al
41b1b6: je         0x41b568
41b1bc: mov        eax, dword ptr [ebp - 0x20]
41b1bf: cmp        byte ptr [eax + 0x18], 0
41b1c3: jne        0x41b1e4
41b1c5: push       dword ptr [ebp + 0xc]
41b1c8: lea        eax, [ebp - 0x9c]
41b1ce: push       eax
41b1cf: call       0x41e560
41b1d4: add        esp, 8
41b1d7: mov        esi, 4
41b1dc: test       al, al
41b1de: je         0x41b8f4
41b1e4: lea        eax, [ebp - 0x84]
41b1ea: mov        dword ptr [ebp - 0x3c], eax
41b1ed: push       eax
41b1ee: push       dword ptr [ebp + 8]
41b1f1: call       0x42c6e0
41b1f6: add        esp, 8
41b1f9: cmp        eax, 1
41b1fc: je         0x41b216
41b1fe: cmp        eax, 2
41b201: jne        0x41b642
41b207: push       0x4becee
41b20c: push       3
41b20e: call       0x41cc30
41b213: add        esp, 8
41b216: xorps      xmm0, xmm0
41b219: movsd      qword ptr [ebp - 0x28], xmm0
41b21e: xorps      xmm0, xmm0
41b221: movups     xmmword ptr [ebp - 0x38], xmm0
41b225: lea        ecx, [ebp - 0x38]
41b228: push       0x11
41b22a: push       0x4be14c
41b22f: call       0x405940
41b234: mov        dword ptr [ebp - 0x10], 2
41b23b: lea        eax, [ebp - 0xb4]
41b241: push       eax
41b242: lea        eax, [ebp - 0x38]
41b245: push       eax
41b246: call       0x430f00
41b24b: add        esp, 8
41b24e: mov        eax, dword ptr [ebp - 0x24]
41b251: cmp        eax, 8
41b254: jb         0x41b28c
41b256: mov        ecx, dword ptr [ebp - 0x38]
41b259: lea        esi, [eax*2 + 2]
41b260: cmp        esi, 0x1000
41b266: jb         0x41b282
41b268: mov        edx, dword ptr [ecx - 4]
41b26b: add        ecx, -4
41b26e: sub        ecx, edx
41b270: cmp        ecx, 0x20
41b273: jae        0x41ba21
41b279: add        eax, eax
41b27b: add        eax, 0x25
41b27e: mov        esi, eax
41b280: mov        ecx, edx
41b282: push       esi
41b283: push       ecx
41b284: call       0x44c724
41b289: add        esp, 8
41b28c: push       2
41b28e: push       0
41b290: push       0
41b292: call       dword ptr [0x4cc1e8]  ; ADVAPI32.dll!OpenSCManagerW
41b298: mov        dword ptr [ebp - 0x20], eax
41b29b: test       eax, eax
41b29d: lea        esi, [ebp - 0x38]
41b2a0: je         0x41b6e4
41b2a6: xorps      xmm0, xmm0
41b2a9: movsd      qword ptr [ebp - 0x28], xmm0
41b2ae: xorps      xmm0, xmm0
41b2b1: movups     xmmword ptr [ebp - 0x38], xmm0
41b2b5: mov        dword ptr [ebp - 0x10], 0
41b2bc: lea        ecx, [ebp - 0x38]
41b2bf: push       0x2f
41b2c1: push       0x4b155a
41b2c6: call       0x405940
41b2cb: xorps      xmm0, xmm0
41b2ce: movsd      qword ptr [ebp - 0x44], xmm0
41b2d3: xorps      xmm0, xmm0
41b2d6: movups     xmmword ptr [ebp - 0x54], xmm0
41b2da: mov        dword ptr [ebp - 0x10], 6
41b2e1: lea        ecx, [ebp - 0x54]
41b2e4: push       0x26
41b2e6: push       0x4b15ba
41b2eb: call       0x405940
41b2f0: xorps      xmm0, xmm0
41b2f3: movsd      qword ptr [ebp - 0x5c], xmm0
41b2f8: xorps      xmm0, xmm0
41b2fb: movups     xmmword ptr [ebp - 0x6c], xmm0
41b2ff: mov        dword ptr [ebp - 0x10], 7
41b306: lea        ecx, [ebp - 0x6c]
41b309: push       0x11
41b30b: push       0x4be14c
41b310: call       0x405940
41b315: mov        dword ptr [ebp - 0x10], 8
41b31c: push       dword ptr [ebp + 0xc]
41b31f: lea        eax, [ebp - 0x38]
41b322: push       eax
41b323: lea        eax, [ebp - 0x9c]
41b329: push       eax
41b32a: lea        eax, [ebp - 0x54]
41b32d: push       eax
41b32e: lea        eax, [ebp - 0x6c]
41b331: push       eax
41b332: push       dword ptr [ebp - 0x20]
41b335: call       0x41ec60
41b33a: add        esp, 0x18
41b33d: mov        esi, eax
41b33f: mov        eax, dword ptr [ebp - 0x58]
41b342: cmp        eax, 8
41b345: jb         0x41b37d
41b347: mov        ecx, dword ptr [ebp - 0x6c]
41b34a: lea        edi, [eax*2 + 2]
41b351: cmp        edi, 0x1000
41b357: jb         0x41b373
41b359: mov        edx, dword ptr [ecx - 4]
41b35c: add        ecx, -4
41b35f: sub        ecx, edx
41b361: cmp        ecx, 0x20
41b364: jae        0x41ba21
41b36a: add        eax, eax
41b36c: add        eax, 0x25
41b36f: mov        edi, eax
41b371: mov        ecx, edx
41b373: push       edi
41b374: push       ecx
41b375: call       0x44c724
41b37a: add        esp, 8
41b37d: mov        eax, dword ptr [ebp - 0x40]
41b380: cmp        eax, 8
41b383: jb         0x41b3bb
41b385: mov        ecx, dword ptr [ebp - 0x54]
41b388: lea        edi, [eax*2 + 2]
41b38f: cmp        edi, 0x1000
41b395: jb         0x41b3b1
41b397: mov        edx, dword ptr [ecx - 4]
41b39a: add        ecx, -4
41b39d: sub        ecx, edx
41b39f: cmp        ecx, 0x20
41b3a2: jae        0x41ba21
41b3a8: add        eax, eax
41b3aa: add        eax, 0x25
41b3ad: mov        edi, eax
41b3af: mov        ecx, edx
41b3b1: push       edi
41b3b2: push       ecx
41b3b3: call       0x44c724
41b3b8: add        esp, 8
41b3bb: mov        eax, dword ptr [ebp - 0x24]
41b3be: cmp        eax, 8
41b3c1: jb         0x41b3f9
41b3c3: mov        ecx, dword ptr [ebp - 0x38]
41b3c6: lea        edi, [eax*2 + 2]
41b3cd: cmp        edi, 0x1000
41b3d3: jb         0x41b3ef
41b3d5: mov        edx, dword ptr [ecx - 4]
41b3d8: add        ecx, -4
41b3db: sub        ecx, edx
41b3dd: cmp        ecx, 0x20
41b3e0: jae        0x41ba21
41b3e6: add        eax, eax
41b3e8: add        eax, 0x25
41b3eb: mov        edi, eax
41b3ed: mov        ecx, edx
41b3ef: push       edi
41b3f0: push       ecx
41b3f1: call       0x44c724
41b3f6: add        esp, 8
41b3f9: test       esi, esi
41b3fb: je         0x41b761
41b401: push       0x7d0
41b406: call       dword ptr [0x4cc128]  ; KERNEL32.dll!Sleep
41b40c: xorps      xmm0, xmm0
41b40f: movsd      qword ptr [ebp - 0x28], xmm0
41b414: xorps      xmm0, xmm0
41b417: movups     xmmword ptr [ebp - 0x38], xmm0
41b41b: mov        dword ptr [ebp - 0x10], 0
41b422: lea        ecx, [ebp - 0x38]
41b425: push       0x2f
41b427: push       0x4b155a
41b42c: call       0x405940
41b431: xorps      xmm0, xmm0
41b434: movsd      qword ptr [ebp - 0x44], xmm0
41b439: xorps      xmm0, xmm0
41b43c: movups     xmmword ptr [ebp - 0x54], xmm0
41b440: mov        dword ptr [ebp - 0x10], 3
41b447: lea        ecx, [ebp - 0x54]
41b44a: push       0x26
41b44c: push       0x4b15ba
41b451: call       0x405940
41b456: xorps      xmm0, xmm0
41b459: movsd      qword ptr [ebp - 0x5c], xmm0
41b45e: xorps      xmm0, xmm0
41b461: movups     xmmword ptr [ebp - 0x6c], xmm0
41b465: mov        dword ptr [ebp - 0x10], 4
41b46c: lea        ecx, [ebp - 0x6c]
41b46f: push       0x11
41b471: push       0x4be14c
41b476: call       0x405940
41b47b: mov        dword ptr [ebp - 0x10], 5
41b482: push       dword ptr [ebp + 0xc]
41b485: lea        eax, [ebp - 0x38]
41b488: push       eax
41b489: lea        eax, [ebp - 0x9c]
41b48f: push       eax
41b490: lea        eax, [ebp - 0x54]
41b493: push       eax
41b494: lea        eax, [ebp - 0x6c]
41b497: push       eax
41b498: push       dword ptr [ebp - 0x20]
41b49b: call       0x41ec60
41b4a0: add        esp, 0x18
41b4a3: mov        esi, eax
41b4a5: mov        eax, dword ptr [ebp - 0x58]
41b4a8: cmp        eax, 8
41b4ab: jb         0x41b4e3
41b4ad: mov        ecx, dword ptr [ebp - 0x6c]
41b4b0: lea        edi, [eax*2 + 2]
41b4b7: cmp        edi, 0x1000
41b4bd: jb         0x41b4d9
41b4bf: mov        edx, dword ptr [ecx - 4]
41b4c2: add        ecx, -4
41b4c5: sub        ecx, edx
41b4c7: cmp        ecx, 0x20
41b4ca: jae        0x41ba21
41b4d0: add        eax, eax
41b4d2: add        eax, 0x25
41b4d5: mov        edi, eax
41b4d7: mov        ecx, edx
41b4d9: push       edi
41b4da: push       ecx
41b4db: call       0x44c724
41b4e0: add        esp, 8
41b4e3: mov        eax, dword ptr [ebp - 0x40]
41b4e6: cmp        eax, 8
41b4e9: jb         0x41b521
41b4eb: mov        ecx, dword ptr [ebp - 0x54]
41b4ee: lea        edi, [eax*2 + 2]
41b4f5: cmp        edi, 0x1000
41b4fb: jb         0x41b517
41b4fd: mov        edx, dword ptr [ecx - 4]
41b500: add        ecx, -4
41b503: sub        ecx, edx
41b505: cmp        ecx, 0x20
41b508: jae        0x41ba21
41b50e: add        eax, eax
41b510: add        eax, 0x25
41b513: mov        edi, eax
41b515: mov        ecx, edx
41b517: push       edi
41b518: push       ecx
41b519: call       0x44c724
41b51e: add        esp, 8
41b521: mov        eax, dword ptr [ebp - 0x24]
41b524: cmp        eax, 8
41b527: jb         0x41b763
41b52d: mov        ecx, dword ptr [ebp - 0x38]
41b530: lea        edi, [eax*2 + 2]
41b537: cmp        edi, 0x1000
41b53d: jb         0x41b559
41b53f: mov        edx, dword ptr [ecx - 4]
41b542: add        ecx, -4
41b545: sub        ecx, edx
41b547: cmp        ecx, 0x20
41b54a: jae        0x41ba21
41b550: add        eax, eax
41b552: add        eax, 0x25
41b555: mov        edi, eax
41b557: mov        ecx, edx
41b559: push       edi
41b55a: push       ecx
41b55b: call       0x44c724
41b560: add        esp, 8
41b563: jmp        0x41b763
41b568: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
41b56e: lea        ecx, [ebp - 0x38]
41b571: push       eax
41b572: push       0x4bd8c6
41b577: push       ecx
41b578: call       0x42a590
41b57d: add        esp, 0xc
41b580: mov        edi, dword ptr [ebp + 0xc]
41b583: lea        eax, [ebp - 0x38]
41b586: cmp        edi, eax
41b588: je         0x41b5ee
41b58a: mov        eax, dword ptr [edi + 0x14]
41b58d: cmp        eax, 8
41b590: jb         0x41b5c7
41b592: mov        ecx, dword ptr [edi]
41b594: lea        esi, [eax*2 + 2]
41b59b: cmp        esi, 0x1000
41b5a1: jb         0x41b5bd
41b5a3: mov        edx, dword ptr [ecx - 4]
41b5a6: add        ecx, -4
41b5a9: sub        ecx, edx
41b5ab: cmp        ecx, 0x20
41b5ae: jae        0x41ba21
41b5b4: add        eax, eax
41b5b6: add        eax, 0x25
41b5b9: mov        esi, eax
41b5bb: mov        ecx, edx
41b5bd: push       esi
41b5be: push       ecx
41b5bf: call       0x44c724
41b5c4: add        esp, 8
41b5c7: movsd      xmm0, qword ptr [ebp - 0x28]
41b5cc: movsd      qword ptr [edi + 0x10], xmm0
41b5d1: movups     xmm0, xmmword ptr [ebp - 0x38]
41b5d5: movups     xmmword ptr [edi], xmm0
41b5d8: mov        esi, 4
41b5dd: mov        eax, dword ptr [ebp - 0x70]
41b5e0: cmp        eax, 8
41b5e3: jae        0x41b8fc
41b5e9: jmp        0x41b935
41b5ee: mov        eax, dword ptr [ebp - 0x24]
41b5f1: cmp        eax, 8
41b5f4: jb         0x41b62c
41b5f6: mov        ecx, dword ptr [ebp - 0x38]
41b5f9: lea        esi, [eax*2 + 2]
41b600: cmp        esi, 0x1000
41b606: jb         0x41b622
41b608: mov        edx, dword ptr [ecx - 4]
41b60b: add        ecx, -4
41b60e: sub        ecx, edx
41b610: cmp        ecx, 0x20
41b613: jae        0x41ba21
41b619: add        eax, eax
41b61b: add        eax, 0x25
41b61e: mov        esi, eax
41b620: mov        ecx, edx
41b622: push       esi
41b623: push       ecx
41b624: call       0x44c724
41b629: add        esp, 8
41b62c: mov        esi, 4
41b631: mov        eax, dword ptr [ebp - 0x70]
41b634: cmp        eax, 8
41b637: jae        0x41b8fc
41b63d: jmp        0x41b935
41b642: mov        ecx, dword ptr [ebp - 0x20]
41b645: add        ecx, 0x1c
41b648: mov        dword ptr [ebp - 0x54], 0
41b64f: mov        dword ptr [ebp - 0x50], 0
41b656: mov        dword ptr [ebp - 0x4c], 0
41b65d: mov        dword ptr [ebp - 0x10], 1
41b664: lea        eax, [ebp - 0x54]
41b667: lea        edx, [ebp - 0x38]
41b66a: push       eax
41b66b: push       0x4b1540
41b670: push       0x4bbb79
41b675: push       edx
41b676: call       0x40f550
41b67b: lea        ecx, [ebp - 0x54]
41b67e: call       0x40ced0
41b683: mov        edi, dword ptr [ebp + 0xc]
41b686: lea        eax, [ebp - 0x38]
41b689: cmp        edi, eax
41b68b: je         0x41b77d
41b691: mov        eax, dword ptr [edi + 0x14]
41b694: cmp        eax, 8
41b697: jb         0x41b6ce
41b699: mov        ecx, dword ptr [edi]
41b69b: lea        esi, [eax*2 + 2]
41b6a2: cmp        esi, 0x1000
41b6a8: jb         0x41b6c4
41b6aa: mov        edx, dword ptr [ecx - 4]
41b6ad: add        ecx, -4
41b6b0: sub        ecx, edx
41b6b2: cmp        ecx, 0x20
41b6b5: jae        0x41ba21
41b6bb: add        eax, eax
41b6bd: add        eax, 0x25
41b6c0: mov        esi, eax
41b6c2: mov        ecx, edx
41b6c4: push       esi
41b6c5: push       ecx
41b6c6: call       0x44c724
41b6cb: add        esp, 8
41b6ce: movsd      xmm0, qword ptr [ebp - 0x28]
41b6d3: movsd      qword ptr [edi + 0x10], xmm0
41b6d8: movups     xmm0, xmmword ptr [ebp - 0x38]
41b6dc: movups     xmmword ptr [edi], xmm0
41b6df: jmp        0x41b7bb
41b6e4: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
41b6ea: mov        dword ptr [ebp - 0x10], 0
41b6f1: push       eax
41b6f2: push       0x4bd7aa
41b6f7: push       esi
41b6f8: call       0x42a590
41b6fd: add        esp, 0xc
41b700: mov        edi, dword ptr [ebp + 0xc]
41b703: lea        eax, [ebp - 0x38]
41b706: cmp        edi, eax
41b708: je         0x41b9d1
41b70e: mov        eax, dword ptr [edi + 0x14]
41b711: cmp        eax, 8
41b714: jb         0x41b74b
41b716: mov        ecx, dword ptr [edi]
41b718: lea        esi, [eax*2 + 2]
41b71f: cmp        esi, 0x1000
41b725: jb         0x41b741
41b727: mov        edx, dword ptr [ecx - 4]
41b72a: add        ecx, -4
41b72d: sub        ecx, edx
41b72f: cmp        ecx, 0x20
41b732: jae        0x41ba21
41b738: add        eax, eax
41b73a: add        eax, 0x25
41b73d: mov        esi, eax
41b73f: mov        ecx, edx
41b741: push       esi
41b742: push       ecx
41b743: call       0x44c724
41b748: add        esp, 8
41b74b: movsd      xmm0, qword ptr [ebp - 0x28]
41b750: movsd      qword ptr [edi + 0x10], xmm0
41b755: movups     xmm0, xmmword ptr [ebp - 0x38]
41b759: movups     xmmword ptr [edi], xmm0
41b75c: jmp        0x41ba0b
41b761: xor        esi, esi
41b763: push       dword ptr [ebp - 0x20]
41b766: call       dword ptr [0x4cc1a0]  ; ADVAPI32.dll!CloseServiceHandle
41b76c: mov        eax, dword ptr [ebp - 0x70]
41b76f: cmp        eax, 8
41b772: jae        0x41b8fc
41b778: jmp        0x41b935
41b77d: mov        eax, dword ptr [ebp - 0x24]
41b780: cmp        eax, 8
41b783: jb         0x41b7bb
41b785: mov        ecx, dword ptr [ebp - 0x38]
41b788: lea        esi, [eax*2 + 2]
41b78f: cmp        esi, 0x1000
41b795: jb         0x41b7b1
41b797: mov        edx, dword ptr [ecx - 4]
41b79a: add        ecx, -4
41b79d: sub        ecx, edx
41b79f: cmp        ecx, 0x20
41b7a2: jae        0x41ba21
41b7a8: add        eax, eax
41b7aa: add        eax, 0x25
41b7ad: mov        esi, eax
41b7af: mov        ecx, edx
41b7b1: push       esi
41b7b2: push       ecx
41b7b3: call       0x44c724
41b7b8: add        esp, 8
41b7bb: mov        eax, dword ptr [edi + 0x10]
41b7be: mov        ecx, dword ptr [edi + 0x14]
41b7c1: mov        edx, ecx
41b7c3: sub        edx, eax
41b7c5: cmp        edx, 2
41b7c8: jae        0x41b844
41b7ca: mov        dword ptr [ebp - 0x10], 0
41b7d1: sub        esp, 0x10
41b7d4: movzx      eax, byte ptr [ebp - 0x38]
41b7d8: mov        byte ptr [esp + 4], al
41b7dc: mov        dword ptr [esp + 0xc], 2
41b7e4: mov        dword ptr [esp + 8], 0x4bf03c
41b7ec: mov        dword ptr [esp], 2
... (259 more instructions in this function)
```

## Function #40 @ `0x4a5530` — 758 insns, 1881 B

```asm
4a5530: mov        edi, edi
4a5532: push       ebp
4a5533: mov        ebp, esp
4a5535: sub        esp, 0xf4
4a553b: mov        eax, dword ptr [0x4d2340]
4a5540: xor        eax, ebp
4a5542: mov        dword ptr [ebp - 4], eax
4a5545: push       ebx
4a5546: push       esi
4a5547: mov        esi, dword ptr [ebp + 8]
4a554a: push       edi
4a554b: call       0x49ef4a
4a5550: mov        ebx, eax
4a5552: call       0x49ef4a
4a5557: push       esi
4a5558: mov        edi, dword ptr [eax + 0x34c]
4a555e: call       0x4a574e
4a5563: cmp        dword ptr [ebx + 0x64], 0
4a5567: mov        esi, eax
4a5569: pop        ecx
4a556a: push       0x78
4a556c: lea        eax, [ebp - 0xf4]
4a5572: mov        ecx, 0x1002
4a5577: push       eax
4a5578: push       7
4a557a: pop        eax
4a557b: cmovne     ecx, eax
4a557e: push       ecx
4a557f: push       esi
4a5580: call       dword ptr [0x4cc010]  ; KERNEL32.dll!GetLocaleInfoW
4a5586: test       eax, eax
4a5588: jne        0x4a558f
4a558a: and        dword ptr [edi], eax
4a558c: inc        eax
4a558d: jmp        0x4a55c2
4a558f: lea        eax, [ebp - 0xf4]
4a5595: push       eax
4a5596: push       dword ptr [ebx + 0x54]
4a5599: call       0x497830
4a559e: pop        ecx
4a559f: pop        ecx
4a55a0: test       eax, eax
4a55a2: jne        0x4a55b8
4a55a4: push       esi
4a55a5: call       0x4a56b4
4a55aa: pop        ecx
4a55ab: test       eax, eax
4a55ad: je         0x4a55b8
4a55af: or         dword ptr [edi], 4
4a55b2: mov        dword ptr [edi + 8], esi
4a55b5: mov        dword ptr [edi + 4], esi
4a55b8: mov        eax, dword ptr [edi]
4a55ba: shr        eax, 2
4a55bd: not        eax
4a55bf: and        eax, 1
4a55c2: mov        ecx, dword ptr [ebp - 4]
4a55c5: pop        edi
4a55c6: pop        esi
4a55c7: xor        ecx, ebp
4a55c9: pop        ebx
4a55ca: call       0x44c771
4a55cf: leave      
4a55d0: ret        4
4a55d3: mov        edi, edi
4a55d5: push       ebp
4a55d6: mov        ebp, esp
4a55d8: push       ecx
4a55d9: mov        ecx, dword ptr [ebp + 8]
4a55dc: push       esi
4a55dd: push       edi
4a55de: test       ecx, ecx
4a55e0: je         0x4a5684
4a55e6: xor        eax, eax
4a55e8: cmp        word ptr [ecx], ax
4a55eb: je         0x4a5684
4a55f1: mov        esi, 0x4c8d38
4a55f6: mov        edx, ecx
4a55f8: mov        di, word ptr [edx]
4a55fb: cmp        di, word ptr [esi]
4a55fe: jne        0x4a561e
4a5600: test       di, di
4a5603: je         0x4a561a
4a5605: mov        di, word ptr [edx + 2]
4a5609: cmp        di, word ptr [esi + 2]
4a560d: jne        0x4a561e
4a560f: add        edx, 4
4a5612: add        esi, 4
4a5615: test       di, di
4a5618: jne        0x4a55f8
4a561a: mov        edx, eax
4a561c: jmp        0x4a5623
4a561e: sbb        edx, edx
4a5620: or         edx, 1
4a5623: test       edx, edx
4a5625: je         0x4a5684
4a5627: mov        esi, 0x4c8d30
4a562c: mov        edx, ecx
4a562e: mov        di, word ptr [edx]
4a5631: cmp        di, word ptr [esi]
4a5634: jne        0x4a5652
4a5636: test       di, di
4a5639: je         0x4a5657
4a563b: mov        di, word ptr [edx + 2]
4a563f: cmp        di, word ptr [esi + 2]
4a5643: jne        0x4a5652
4a5645: add        edx, 4
4a5648: add        esi, 4
4a564b: test       di, di
4a564e: jne        0x4a562e
4a5650: jmp        0x4a5657
4a5652: sbb        eax, eax
4a5654: or         eax, 1
4a5657: test       eax, eax
4a5659: jne        0x4a567b
4a565b: push       2
4a565d: lea        eax, [ebp - 4]
4a5660: push       eax
4a5661: mov        eax, dword ptr [ebp + 0xc]
4a5664: push       0x2000000b
4a5669: push       dword ptr [eax + 8]
4a566c: call       dword ptr [0x4cc010]  ; KERNEL32.dll!GetLocaleInfoW
4a5672: test       eax, eax
4a5674: je         0x4a569f
4a5676: mov        eax, dword ptr [ebp - 4]
4a5679: jmp        0x4a56b0
4a567b: push       ecx
4a567c: call       0x4985b2
4a5681: pop        ecx
4a5682: jmp        0x4a56b0
4a5684: push       2
4a5686: lea        eax, [ebp - 4]
4a5689: push       eax
4a568a: mov        eax, dword ptr [ebp + 0xc]
4a568d: push       0x20001004
4a5692: push       dword ptr [eax + 8]
4a5695: call       dword ptr [0x4cc010]  ; KERNEL32.dll!GetLocaleInfoW
4a569b: test       eax, eax
4a569d: jne        0x4a56a3
4a569f: xor        eax, eax
4a56a1: jmp        0x4a56b0
4a56a3: mov        eax, dword ptr [ebp - 4]
4a56a6: test       eax, eax
4a56a8: jne        0x4a56b0
4a56aa: call       dword ptr [0x4cbfb0]  ; KERNEL32.dll!GetACP
4a56b0: pop        edi
4a56b1: pop        esi
4a56b2: leave      
4a56b3: ret        
4a56b4: mov        edi, edi
4a56b6: push       ebp
4a56b7: mov        ebp, esp
4a56b9: movzx      ecx, word ptr [ebp + 8]
4a56bd: xor        eax, eax
4a56bf: cmp        cx, word ptr [eax + 0x4b8948]
4a56c6: je         0x4a56d5
4a56c8: add        eax, 2
4a56cb: cmp        eax, 0x14
4a56ce: jb         0x4a56bf
4a56d0: xor        eax, eax
4a56d2: inc        eax
4a56d3: pop        ebp
4a56d4: ret        
4a56d5: xor        eax, eax
4a56d7: pop        ebp
4a56d8: ret        
4a56d9: mov        edi, edi
4a56db: push       ebp
4a56dc: mov        ebp, esp
4a56de: push       ecx
4a56df: push       esi
4a56e0: push       edi
4a56e1: call       0x49ef4a
4a56e6: mov        esi, dword ptr [ebp + 8]
4a56e9: mov        edi, eax
4a56eb: push       2
4a56ed: lea        eax, [ebp - 4]
4a56f0: mov        ecx, esi
4a56f2: push       eax
4a56f3: and        ecx, 0x3ff
4a56f9: push       0x20000001
4a56fe: or         ecx, 0x400
4a5704: push       ecx
4a5705: call       dword ptr [0x4cc010]  ; KERNEL32.dll!GetLocaleInfoW
4a570b: test       eax, eax
4a570d: je         0x4a5748
4a570f: cmp        esi, dword ptr [ebp - 4]
4a5712: je         0x4a5743
4a5714: cmp        dword ptr [ebp + 0xc], 0
4a5718: je         0x4a5743
4a571a: mov        esi, dword ptr [edi + 0x50]
4a571d: lea        ecx, [esi + 2]
4a5720: mov        ax, word ptr [esi]
4a5723: add        esi, 2
4a5726: test       ax, ax
4a5729: jne        0x4a5720
4a572b: push       dword ptr [edi + 0x50]
4a572e: sub        esi, ecx
4a5730: sar        esi, 1
4a5732: call       0x4a57a2
4a5737: pop        ecx
4a5738: xor        ecx, ecx
4a573a: cmp        eax, esi
4a573c: setne      cl
4a573f: mov        eax, ecx
4a5741: jmp        0x4a574a
4a5743: xor        eax, eax
4a5745: inc        eax
4a5746: jmp        0x4a574a
4a5748: xor        eax, eax
4a574a: pop        edi
4a574b: pop        esi
4a574c: leave      
4a574d: ret        
4a574e: mov        edi, edi
4a5750: push       ebp
4a5751: mov        ebp, esp
4a5753: mov        edx, dword ptr [ebp + 8]
4a5756: push       esi
4a5757: xor        esi, esi
4a5759: movzx      ecx, word ptr [edx]
4a575c: add        edx, 2
4a575f: test       cx, cx
4a5762: je         0x4a579d
4a5764: push       edi
4a5765: push       5
4a5767: pop        edi
4a5768: lea        eax, [ecx - 0x61]
4a576b: cmp        ax, di
4a576e: ja         0x4a5778
4a5770: add        ecx, 0xffd9
4a5776: jmp        0x4a5786
4a5778: lea        eax, [ecx - 0x41]
4a577b: cmp        ax, di
4a577e: ja         0x4a5786
4a5780: add        ecx, 0xfff9
4a5786: shl        esi, 4
4a5789: movzx      eax, cx
4a578c: add        esi, -0x30
4a578f: movzx      ecx, word ptr [edx]
4a5792: add        esi, eax
4a5794: add        edx, 2
4a5797: test       cx, cx
4a579a: jne        0x4a5768
4a579c: pop        edi
4a579d: mov        eax, esi
4a579f: pop        esi
4a57a0: pop        ebp
4a57a1: ret        
4a57a2: mov        edi, edi
4a57a4: push       ebp
4a57a5: mov        ebp, esp
4a57a7: mov        ecx, dword ptr [ebp + 8]
4a57aa: xor        edx, edx
4a57ac: movzx      eax, word ptr [ecx]
4a57af: add        ecx, 2
4a57b2: cmp        ax, 0x41
4a57b6: jb         0x4a57be
4a57b8: cmp        ax, 0x5a
4a57bc: jbe        0x4a57c7
4a57be: add        eax, -0x61
4a57c1: cmp        ax, 0x19
4a57c5: ja         0x4a57ca
4a57c7: inc        edx
4a57c8: jmp        0x4a57ac
4a57ca: mov        eax, edx
4a57cc: pop        ebp
4a57cd: ret        
4a57ce: mov        edi, edi
4a57d0: push       ebp
4a57d1: mov        ebp, esp
4a57d3: pop        ebp
4a57d4: jmp        0x4a57d9
4a57d9: mov        edi, edi
4a57db: push       ebp
4a57dc: mov        ebp, esp
4a57de: sub        esp, 0x30
4a57e1: mov        eax, dword ptr [0x4d2340]
4a57e6: xor        eax, ebp
4a57e8: mov        dword ptr [ebp - 4], eax
4a57eb: mov        eax, dword ptr [ebp + 0xc]
4a57ee: mov        dword ptr [ebp - 0x30], eax
4a57f1: push       esi
4a57f2: mov        esi, dword ptr [ebp + 8]
4a57f5: test       eax, eax
4a57f7: jne        0x4a580f
4a57f9: call       0x49499c
4a57fe: push       0x16
4a5800: pop        esi
4a5801: mov        dword ptr [eax], esi
4a5803: call       0x495eea
4a5808: mov        eax, esi
4a580a: jmp        0x4a5977
4a580f: push       ebx
4a5810: xor        ebx, ebx
4a5812: push       edi
4a5813: mov        dword ptr [eax], ebx
4a5815: mov        edi, ebx
4a5817: mov        eax, dword ptr [esi]
4a5819: mov        edx, ebx
4a581b: mov        dword ptr [ebp - 0x28], ebx
4a581e: mov        dword ptr [ebp - 0x24], edi
4a5821: mov        dword ptr [ebp - 0x20], edx
4a5824: mov        dword ptr [ebp - 0x1c], ebx
4a5827: test       eax, eax
4a5829: je         0x4a5889
4a582b: push       0x2a
4a582d: pop        ecx
4a582e: mov        word ptr [ebp - 0xc], cx
4a5832: push       0x3f
4a5834: pop        ecx
4a5835: mov        word ptr [ebp - 0xa], cx
4a5839: xor        ecx, ecx
4a583b: mov        word ptr [ebp - 8], cx
4a583f: lea        ecx, [ebp - 0xc]
4a5842: push       ecx
4a5843: push       eax
4a5844: call       0x49da00
4a5849: pop        ecx
4a584a: pop        ecx
4a584b: test       eax, eax
4a584d: jne        0x4a5867
4a584f: lea        eax, [ebp - 0x24]
4a5852: push       eax
4a5853: push       ebx
4a5854: push       ebx
4a5855: push       dword ptr [esi]
4a5857: call       0x4a5a3d
4a585c: mov        edi, eax
4a585e: add        esp, 0x10
4a5861: test       edi, edi
4a5863: jne        0x4a58e0
4a5865: jmp        0x4a587a
4a5867: lea        ecx, [ebp - 0x24]
4a586a: push       ecx
4a586b: push       eax
4a586c: push       dword ptr [esi]
4a586e: call       0x4a5af1
4a5873: add        esp, 0xc
4a5876: test       eax, eax
4a5878: jne        0x4a5897
4a587a: add        esi, 4
4a587d: mov        eax, dword ptr [esi]
4a587f: test       eax, eax
4a5881: jne        0x4a582b
4a5883: mov        edi, dword ptr [ebp - 0x24]
4a5886: mov        edx, dword ptr [ebp - 0x20]
4a5889: mov        ebx, edx
4a588b: mov        esi, edi
4a588d: sub        ebx, edi
4a588f: sar        ebx, 2
4a5892: inc        ebx
4a5893: xor        eax, eax
4a5895: jmp        0x4a58bd
4a5897: mov        edi, eax
4a5899: jmp        0x4a58e0
4a589b: mov        ecx, dword ptr [esi]
4a589d: lea        eax, [ecx + 2]
4a58a0: mov        dword ptr [ebp - 0x10], eax
4a58a3: mov        ax, word ptr [ecx]
4a58a6: add        ecx, 2
4a58a9: cmp        ax, word ptr [ebp - 0x28]
4a58ad: jne        0x4a58a3
4a58af: sub        ecx, dword ptr [ebp - 0x10]
4a58b2: mov        eax, dword ptr [ebp - 0x14]
4a58b5: sar        ecx, 1
4a58b7: inc        eax
4a58b8: add        eax, ecx
4a58ba: add        esi, 4
4a58bd: mov        dword ptr [ebp - 0x14], eax
4a58c0: cmp        esi, edx
4a58c2: jne        0x4a589b
4a58c4: push       2
4a58c6: push       eax
4a58c7: push       ebx
4a58c8: call       0x494293
4a58cd: mov        esi, eax
4a58cf: add        esp, 0xc
4a58d2: test       esi, esi
4a58d4: jne        0x4a58ef
4a58d6: push       eax
4a58d7: call       0x49ec90
4a58dc: pop        ecx
4a58dd: or         edi, 0xffffffff
4a58e0: lea        ecx, [ebp - 0x24]
4a58e3: call       0x4a5991
4a58e8: mov        eax, edi
4a58ea: jmp        0x4a5975
4a58ef: lea        eax, [esi + ebx*4]
4a58f2: mov        ebx, dword ptr [ebp - 0x20]
4a58f5: mov        dword ptr [ebp - 0x2c], eax
4a58f8: mov        edx, eax
4a58fa: mov        dword ptr [ebp - 0x10], edx
4a58fd: cmp        edi, ebx
4a58ff: je         0x4a595d
4a5901: mov        eax, esi
4a5903: sub        eax, edi
4a5905: mov        dword ptr [ebp - 0xc], eax
4a5908: mov        ecx, dword ptr [edi]
4a590a: lea        eax, [ecx + 2]
4a590d: mov        dword ptr [ebp - 0x18], eax
4a5910: mov        ax, word ptr [ecx]
4a5913: add        ecx, 2
4a5916: cmp        ax, word ptr [ebp - 0x28]
4a591a: jne        0x4a5910
4a591c: sub        ecx, dword ptr [ebp - 0x18]
4a591f: sar        ecx, 1
4a5921: lea        eax, [ecx + 1]
4a5924: mov        ecx, edx
4a5926: sub        ecx, dword ptr [ebp - 0x2c]
4a5929: push       eax
4a592a: push       dword ptr [edi]
4a592c: mov        dword ptr [ebp - 0x18], eax
4a592f: mov        eax, dword ptr [ebp - 0x14]
4a5932: sar        ecx, 1
4a5934: sub        eax, ecx
4a5936: push       eax
4a5937: push       edx
4a5938: call       0x49d8f0
4a593d: add        esp, 0x10
4a5940: test       eax, eax
4a5942: jne        0x4a5984
4a5944: mov        eax, dword ptr [ebp - 0xc]
4a5947: mov        edx, dword ptr [ebp - 0x10]
4a594a: mov        dword ptr [eax + edi], edx
4a594d: add        edi, 4
4a5950: mov        eax, dword ptr [ebp - 0x18]
4a5953: lea        edx, [edx + eax*2]
4a5956: mov        dword ptr [ebp - 0x10], edx
4a5959: cmp        edi, ebx
4a595b: jne        0x4a5908
4a595d: mov        eax, dword ptr [ebp - 0x30]
4a5960: mov        dword ptr [eax], esi
4a5962: xor        eax, eax
4a5964: push       eax
4a5965: call       0x49ec90
4a596a: pop        ecx
4a596b: lea        ecx, [ebp - 0x24]
4a596e: call       0x4a5991
4a5973: xor        eax, eax
4a5975: pop        edi
4a5976: pop        ebx
4a5977: mov        ecx, dword ptr [ebp - 4]
4a597a: xor        ecx, ebp
4a597c: pop        esi
4a597d: call       0x44c771
4a5982: leave      
4a5983: ret        
4a5984: xor        eax, eax
4a5986: push       eax
4a5987: push       eax
4a5988: push       eax
4a5989: push       eax
4a598a: push       eax
4a598b: call       0x495efa
4a5990: int3       
4a5991: mov        edi, edi
4a5993: push       esi
4a5994: push       edi
4a5995: mov        edi, ecx
4a5997: mov        esi, dword ptr [edi]
4a5999: jmp        0x4a59a6
4a599b: push       dword ptr [esi]
4a599d: call       0x49ec90
4a59a2: pop        ecx
4a59a3: add        esi, 4
4a59a6: cmp        esi, dword ptr [edi + 4]
4a59a9: jne        0x4a599b
4a59ab: push       dword ptr [edi]
4a59ad: call       0x49ec90
4a59b2: pop        ecx
4a59b3: pop        edi
4a59b4: pop        esi
4a59b5: ret        
4a59b6: mov        edi, edi
4a59b8: push       esi
4a59b9: mov        esi, ecx
4a59bb: push       edi
4a59bc: mov        edi, dword ptr [esi + 8]
4a59bf: cmp        dword ptr [esi + 4], edi
4a59c2: je         0x4a59c8
4a59c4: xor        eax, eax
4a59c6: jmp        0x4a5a3a
4a59c8: cmp        dword ptr [esi], 0
4a59cb: jne        0x4a59f3
4a59cd: push       4
4a59cf: push       4
4a59d1: call       0x4a08f0
4a59d6: push       0
4a59d8: mov        dword ptr [esi], eax
4a59da: call       0x49ec90
4a59df: mov        eax, dword ptr [esi]
4a59e1: add        esp, 0xc
4a59e4: test       eax, eax
4a59e6: je         0x4a5a00
4a59e8: mov        dword ptr [esi + 4], eax
4a59eb: add        eax, 0x10
4a59ee: mov        dword ptr [esi + 8], eax
4a59f1: jmp        0x4a59c4
4a59f3: sub        edi, dword ptr [esi]
4a59f5: sar        edi, 2
... (258 more instructions in this function)
```

## Function #41 @ `0x431f50` — 747 insns, 2584 B

```asm
431f50: push       ebp
431f51: mov        ebp, esp
431f53: push       ebx
431f54: push       edi
431f55: push       esi
431f56: sub        esp, 0x4bc
431f5c: mov        dword ptr [ebp - 0x1c], esp
431f5f: mov        dword ptr [ebp - 0x10], 0xffffffff
431f66: lea        eax, [ebp - 0x18]
431f69: mov        dword ptr [ebp - 0x14], 0x432d10
431f70: mov        ecx, dword ptr fs:[0]
431f77: mov        dword ptr [ebp - 0x18], ecx
431f7a: mov        dword ptr fs:[0], eax
431f80: lea        eax, [ebp - 0x4c8]
431f86: push       0x200
431f8b: push       0
431f8d: push       eax
431f8e: call       0x485ca0
431f93: add        esp, 0xc
431f96: push       0x1023
431f9b: call       0x44c6f4
431fa0: add        esp, 4
431fa3: test       eax, eax
431fa5: je         0x432787
431fab: mov        edi, dword ptr [ebp + 8]
431fae: mov        ecx, eax
431fb0: add        ecx, 0x23
431fb3: and        ecx, 0xffffffe0
431fb6: mov        dword ptr [ecx - 4], eax
431fb9: mov        dword ptr [ebp - 0x34], ecx
431fbc: lea        esi, [ecx + 0x1000]
431fc2: mov        dword ptr [ebp - 0x2c], esi
431fc5: push       0x1000
431fca: push       0
431fcc: push       ecx
431fcd: call       0x485ca0
431fd2: add        esp, 0xc
431fd5: mov        dword ptr [ebp - 0x30], esi
431fd8: cmp        dword ptr [edi + 0x10], 0
431fdc: je         0x4322ac
431fe2: mov        ecx, dword ptr [ebp + 0x10]
431fe5: mov        edx, dword ptr [ebp + 0xc]
431fe8: mov        dword ptr [edx + 0x10], 0
431fef: cmp        dword ptr [edx + 0x14], 8
431ff3: mov        eax, edx
431ff5: jb         0x431ff9
431ff7: mov        eax, dword ptr [edx]
431ff9: mov        word ptr [eax], 0
431ffe: mov        dword ptr [ecx], 0
432004: push       0x4bd528
432009: call       dword ptr [0x4cc020]  ; KERNEL32.dll!GetModuleHandleW
43200f: test       eax, eax
432011: je         0x4322ac
432017: mov        esi, eax
432019: call       dword ptr [0x4cbfd0]  ; KERNEL32.dll!GetCurrentProcessId
43201f: mov        dword ptr [ebp - 0x9c], eax
432025: mov        ebx, dword ptr [0x4cc028]
43202b: push       0x4bbd65
432030: push       esi
432031: call       ebx
432033: mov        edi, eax
432035: push       0x4bbc4b
43203a: push       esi
43203b: call       ebx
43203d: mov        dword ptr [ebp - 0x20], edi
432040: test       edi, edi
432042: setne      dl
432045: mov        dword ptr [ebp - 0x78], eax
432048: test       eax, eax
43204a: setne      cl
43204d: and        cl, dl
43204f: cmp        cl, 1
432052: jne        0x4322ac
432058: xorps      xmm0, xmm0
43205b: movups     xmmword ptr [ebp - 0x90], xmm0
432062: mov        dword ptr [ebp - 0x7c], 7
432069: mov        dword ptr [ebp - 0x80], 0
432070: lea        eax, [ebp - 0x2c8]
432076: push       0x208
43207b: push       0
43207d: push       eax
43207e: call       0x485ca0
432083: add        esp, 0xc
432086: mov        edi, dword ptr [ebp + 8]
432089: cmp        dword ptr [edi + 0x10], 3
43208d: jb         0x432391
432093: xorps      xmm0, xmm0
432096: movups     xmmword ptr [ebp - 0x70], xmm0
43209a: cmp        dword ptr [edi + 0x14], 8
43209e: mov        eax, edi
4320a0: jb         0x4320a4
4320a2: mov        eax, dword ptr [edi]
4320a4: mov        dword ptr [ebp - 0x60], 2
4320ab: mov        dword ptr [ebp - 0x5c], 7
4320b2: mov        eax, dword ptr [eax]
4320b4: mov        dword ptr [ebp - 0x70], eax
4320b7: mov        word ptr [ebp - 0x6c], 0
4320bd: lea        eax, [ebp - 0x70]
4320c0: push       0x104
4320c5: lea        ecx, [ebp - 0x2c8]
4320cb: push       ecx
4320cc: push       eax
4320cd: call       dword ptr [0x4cc0e0]  ; KERNEL32.dll!QueryDosDeviceW
4320d3: mov        esi, eax
4320d5: mov        eax, dword ptr [ebp - 0x5c]
4320d8: cmp        eax, 8
4320db: jb         0x432113
4320dd: mov        ecx, dword ptr [ebp - 0x70]
4320e0: lea        ebx, [eax*2 + 2]
4320e7: cmp        ebx, 0x1000
4320ed: jb         0x432109
4320ef: mov        edx, dword ptr [ecx - 4]
4320f2: add        ecx, -4
4320f5: sub        ecx, edx
4320f7: cmp        ecx, 0x20
4320fa: jae        0x432787
432100: add        eax, eax
432102: add        eax, 0x25
432105: mov        ebx, eax
432107: mov        ecx, edx
432109: push       ebx
43210a: push       ecx
43210b: call       0x44c724
432110: add        esp, 8
432113: test       esi, esi
432115: je         0x432391
43211b: mov        eax, dword ptr [edi + 0x10]
43211e: xorps      xmm0, xmm0
432121: movsd      qword ptr [ebp - 0x48], xmm0
432126: xorps      xmm0, xmm0
432129: movups     xmmword ptr [ebp - 0x58], xmm0
43212d: cmp        eax, 1
432130: jbe        0x43279e
432136: add        eax, -2
432139: cmp        dword ptr [edi + 0x14], 8
43213d: jb         0x432141
43213f: mov        edi, dword ptr [edi]
432141: add        edi, 4
432144: mov        dword ptr [ebp - 0x10], 0
43214b: lea        ecx, [ebp - 0x58]
43214e: push       eax
43214f: push       edi
432150: call       0x405940
432155: xorps      xmm0, xmm0
432158: movsd      qword ptr [ebp - 0xac], xmm0
432160: xorps      xmm0, xmm0
432163: movups     xmmword ptr [ebp - 0xbc], xmm0
43216a: lea        esi, [ebp - 0x2c8]
432170: push       esi
432171: call       0x49d3e0
432176: add        esp, 4
432179: mov        dword ptr [ebp - 0x10], 1
432180: lea        ecx, [ebp - 0xbc]
432186: push       eax
432187: push       esi
432188: call       0x405940
43218d: mov        dword ptr [ebp - 0x10], 2
432194: sub        esp, 0xc
432197: movzx      eax, byte ptr [ebp - 0xa0]
43219e: mov        byte ptr [esp], al
4321a1: lea        eax, [ebp - 0x58]
4321a4: mov        dword ptr [esp + 8], eax
4321a8: lea        eax, [ebp - 0xbc]
4321ae: mov        dword ptr [esp + 4], eax
4321b2: lea        ecx, [ebp - 0x70]
4321b5: call       0x416780
4321ba: mov        eax, dword ptr [ebp - 0x7c]
4321bd: cmp        eax, 8
4321c0: jb         0x4321fb
4321c2: mov        ecx, dword ptr [ebp - 0x90]
4321c8: lea        esi, [eax*2 + 2]
4321cf: cmp        esi, 0x1000
4321d5: jb         0x4321f1
4321d7: mov        edx, dword ptr [ecx - 4]
4321da: add        ecx, -4
4321dd: sub        ecx, edx
4321df: cmp        ecx, 0x20
4321e2: jae        0x432787
4321e8: add        eax, eax
4321ea: add        eax, 0x25
4321ed: mov        esi, eax
4321ef: mov        ecx, edx
4321f1: push       esi
4321f2: push       ecx
4321f3: call       0x44c724
4321f8: add        esp, 8
4321fb: movsd      xmm0, qword ptr [ebp - 0x60]
432200: movsd      qword ptr [ebp - 0x80], xmm0
432205: movups     xmm0, xmmword ptr [ebp - 0x70]
432209: movups     xmmword ptr [ebp - 0x90], xmm0
432210: mov        dword ptr [ebp - 0x60], 0
432217: mov        dword ptr [ebp - 0x5c], 7
43221e: mov        word ptr [ebp - 0x70], 0
432224: mov        eax, dword ptr [ebp - 0xa8]
43222a: cmp        eax, 8
43222d: jb         0x432268
43222f: mov        ecx, dword ptr [ebp - 0xbc]
432235: lea        esi, [eax*2 + 2]
43223c: cmp        esi, 0x1000
432242: jb         0x43225e
432244: mov        edx, dword ptr [ecx - 4]
432247: add        ecx, -4
43224a: sub        ecx, edx
43224c: cmp        ecx, 0x20
43224f: jae        0x432787
432255: add        eax, eax
432257: add        eax, 0x25
43225a: mov        esi, eax
43225c: mov        ecx, edx
43225e: push       esi
43225f: push       ecx
432260: call       0x44c724
432265: add        esp, 8
432268: mov        eax, dword ptr [ebp - 0x44]
43226b: cmp        eax, 8
43226e: jb         0x432305
432274: mov        ecx, dword ptr [ebp - 0x58]
432277: lea        esi, [eax*2 + 2]
43227e: cmp        esi, 0x1000
432284: jb         0x4322a0
432286: mov        edx, dword ptr [ecx - 4]
432289: add        ecx, -4
43228c: sub        ecx, edx
43228e: cmp        ecx, 0x20
432291: jae        0x432787
432297: add        eax, eax
432299: add        eax, 0x25
43229c: mov        esi, eax
43229e: mov        ecx, edx
4322a0: push       esi
4322a1: push       ecx
4322a2: call       0x44c724
4322a7: add        esp, 8
4322aa: jmp        0x432305
4322ac: xor        ebx, ebx
4322ae: mov        ecx, dword ptr [ebp - 0x34]
4322b1: test       ecx, ecx
4322b3: je         0x4322e1
4322b5: mov        eax, dword ptr [ebp - 0x2c]
4322b8: sub        eax, ecx
4322ba: cmp        eax, 0x1000
4322bf: jb         0x4322d7
4322c1: mov        edx, dword ptr [ecx - 4]
4322c4: add        ecx, -4
4322c7: sub        ecx, edx
4322c9: cmp        ecx, 0x20
4322cc: jae        0x432787
4322d2: add        eax, 0x23
4322d5: mov        ecx, edx
4322d7: push       eax
4322d8: push       ecx
4322d9: call       0x44c724
4322de: add        esp, 8
4322e1: mov        eax, dword ptr [ebp - 0x18]
4322e4: mov        dword ptr fs:[0], eax
4322ea: and        bl, 1
4322ed: mov        eax, ebx
4322ef: add        esp, 0x4bc
4322f5: pop        esi
4322f6: pop        edi
4322f7: pop        ebx
4322f8: pop        ebp
4322f9: ret        
4322fa: nop        word ptr [eax + eax]
432300: add        esi, eax
432302: mov        dword ptr [ebp - 0x30], esi
432305: mov        esi, dword ptr [ebp - 0x34]
432308: mov        edi, dword ptr [ebp - 0x30]
43230b: sub        edi, esi
43230d: mov        dword ptr [ebp - 0x10], 0xffffffff
432314: mov        ecx, dword ptr [ebp - 0x20]
432317: call       dword ptr [0x4cb9d8]
43231d: mov        dword ptr [ebp - 0x10], 0
432324: lea        eax, [ebp - 0xa4]
43232a: push       eax
43232b: push       edi
43232c: push       esi
43232d: push       0x40
43232f: call       ecx
432331: test       eax, eax
432333: jns        0x4323dd
432339: cmp        eax, 0xc0000004
43233e: jne        0x432391
432340: mov        eax, dword ptr [ebp - 0xa4]
432346: cmp        eax, 0x10000000
43234b: ja         0x432391
43234d: mov        esi, dword ptr [ebp - 0x34]
432350: mov        ecx, dword ptr [ebp - 0x30]
432353: mov        edi, ecx
432355: sub        edi, esi
432357: mov        edx, eax
432359: sub        edx, edi
43235b: jb         0x432300
43235d: jbe        0x432305
43235f: mov        edi, dword ptr [ebp - 0x2c]
432362: sub        edi, esi
432364: cmp        eax, edi
432366: jbe        0x43237a
432368: lea        ecx, [ebp - 0x34]
43236b: lea        edx, [ebp - 0x2c8]
432371: push       edx
432372: push       eax
432373: call       0x40b5e0
432378: jmp        0x432305
43237a: lea        esi, [ecx + edx]
43237d: push       edx
43237e: push       0
432380: push       ecx
432381: call       0x485ca0
432386: add        esp, 0xc
432389: mov        dword ptr [ebp - 0x30], esi
43238c: jmp        0x432305
432391: xor        ebx, ebx
432393: mov        eax, dword ptr [ebp - 0x7c]
432396: cmp        eax, 8
432399: jb         0x4322ae
43239f: mov        ecx, dword ptr [ebp - 0x90]
4323a5: lea        esi, [eax*2 + 2]
4323ac: cmp        esi, 0x1000
4323b2: jb         0x4323ce
4323b4: mov        edx, dword ptr [ecx - 4]
4323b7: add        ecx, -4
4323ba: sub        ecx, edx
4323bc: cmp        ecx, 0x20
4323bf: jae        0x432787
4323c5: add        eax, eax
4323c7: add        eax, 0x25
4323ca: mov        esi, eax
4323cc: mov        ecx, edx
4323ce: push       esi
4323cf: push       ecx
4323d0: call       0x44c724
4323d5: add        esp, 8
4323d8: jmp        0x4322ae
4323dd: mov        ecx, dword ptr [ebp - 0x34]
4323e0: lea        eax, [ecx + 8]
4323e3: mov        dword ptr [ebp - 0x94], eax
4323e9: mov        word ptr [ebp - 0x26], 0xffff
4323ef: xor        eax, eax
4323f1: mov        dword ptr [ebp - 0x40], 0xffffffff
4323f8: xor        ebx, ebx
4323fa: xor        edi, edi
4323fc: mov        dword ptr [ebp - 0x98], ecx
432402: jmp        0x432413
432404: test       esi, esi
432406: mov        ebx, dword ptr [ebp - 0x38]
432409: mov        eax, dword ptr [ebp - 0x3c]
43240c: jne        0x43277b
432412: inc        edi
432413: mov        ecx, dword ptr [ebp - 0x98]
432419: cmp        edi, dword ptr [ecx]
43241b: jae        0x432773
432421: lea        ecx, [edi + edi*8]
432424: lea        ecx, [ecx + ecx*2]
432427: add        ecx, edi
432429: mov        edx, dword ptr [ebp - 0x94]
43242f: lea        esi, [edx + ecx]
432432: mov        dword ptr [ebp - 0x20], esi
432435: mov        ecx, dword ptr [edx + ecx + 4]
432439: cmp        dword ptr [ebp - 0x40], ecx
43243c: je         0x432460
43243e: test       eax, eax
432440: mov        esi, dword ptr [ebp - 0x20]
432443: je         0x43244f
432445: push       eax
432446: call       dword ptr [0x4cbf30]  ; KERNEL32.dll!CloseHandle
43244c: mov        ecx, dword ptr [esi + 4]
43244f: push       ecx
432450: push       0
432452: push       0x40
432454: call       dword ptr [0x4cc0d8]  ; KERNEL32.dll!OpenProcess
43245a: mov        ecx, dword ptr [esi + 4]
43245d: mov        dword ptr [ebp - 0x40], ecx
432460: test       eax, eax
432462: je         0x432412
432464: mov        ecx, dword ptr [ebp - 0x40]
432467: cmp        ecx, dword ptr [ebp - 0x9c]
43246d: je         0x432412
43246f: mov        dword ptr [ebp - 0x24], edi
432472: mov        edi, eax
432474: call       dword ptr [0x4cbfcc]  ; KERNEL32.dll!GetCurrentProcess
43247a: push       0
43247c: push       0
43247e: push       0x100000
432483: lea        ecx, [ebp - 0xbc]
432489: push       ecx
43248a: push       eax
43248b: mov        eax, dword ptr [ebp - 0x20]
43248e: push       dword ptr [eax + 8]
432491: mov        dword ptr [ebp - 0x3c], edi
432494: push       edi
432495: call       dword ptr [0x4cbf5c]  ; KERNEL32.dll!DuplicateHandle
43249b: test       eax, eax
43249d: je         0x43254e
4324a3: movzx      edx, word ptr [ebp - 0x26]
4324a7: cmp        dx, -1
4324ab: mov        dword ptr [ebp - 0x38], ebx
4324ae: je         0x432563
4324b4: xorps      xmm0, xmm0
4324b7: movups     xmmword ptr [ebp - 0x58], xmm0
4324bb: mov        dword ptr [ebp - 0x44], 7
4324c2: mov        word ptr [ebp - 0x26], dx
4324c6: mov        eax, dword ptr [ebp - 0x20]
4324c9: cmp        word ptr [eax + 0x12], dx
4324cd: mov        edi, dword ptr [ebp - 0x24]
4324d0: jne        0x43255a
4324d6: mov        esi, dword ptr [ebp - 0xbc]
4324dc: mov        dword ptr [ebp - 0x48], 0
4324e3: push       0x204
4324e8: push       0
4324ea: lea        eax, [ebp - 0x2c0]
4324f0: push       eax
4324f1: call       0x485ca0
4324f6: add        esp, 0xc
4324f9: mov        dword ptr [ebp - 0x2c8], esi
4324ff: mov        eax, dword ptr [ebp - 0x78]
432502: mov        dword ptr [ebp - 0x2c4], eax
432508: push       0
43250a: push       0
43250c: lea        eax, [ebp - 0x2c8]
432512: push       eax
432513: push       0x432cb0
432518: push       0
43251a: push       0
43251c: call       dword ptr [0x4cbf4c]  ; KERNEL32.dll!CreateThread
432522: test       eax, eax
432524: je         0x4326ce
43252a: mov        esi, eax
43252c: push       0x64
43252e: push       eax
43252f: call       dword ptr [0x4cc168]  ; KERNEL32.dll!WaitForSingleObject
432535: cmp        eax, 0x102
43253a: jne        0x4325e7
432540: push       0
432542: push       esi
432543: call       dword ptr [0x4cc13c]  ; KERNEL32.dll!TerminateThread
432549: jmp        0x4326c7
43254e: mov        eax, dword ptr [ebp - 0x3c]
432551: mov        edi, dword ptr [ebp - 0x24]
432554: inc        edi
432555: jmp        0x432413
43255a: mov        bl, 1
43255c: xor        esi, esi
43255e: jmp        0x432713
432563: mov        esi, dword ptr [ebp - 0xbc]
432569: mov        dword ptr [ebp - 0x10], 0xffffffff
432570: mov        ecx, dword ptr [ebp - 0x78]
432573: call       dword ptr [0x4cb9d8]
432579: mov        dword ptr [ebp - 0x10], 3
432580: lea        eax, [ebp - 0xa0]
432586: push       eax
432587: push       0x200
43258c: lea        eax, [ebp - 0x4c8]
432592: push       eax
432593: push       2
432595: push       esi
432596: call       ecx
432598: mov        dx, 0xffff
43259c: test       eax, eax
43259e: js         0x4324b4
4325a4: mov        eax, dword ptr [ebp - 0x4c4]
4325aa: test       eax, eax
4325ac: je         0x4324b4
4325b2: cmp        word ptr [ebp - 0x4c8], 8
4325ba: jb         0x4324b4
4325c0: mov        ecx, dword ptr [eax]
4325c2: mov        esi, 0x690046
4325c7: xor        ecx, esi
4325c9: mov        eax, dword ptr [eax + 4]
4325cc: mov        esi, 0x65006c
4325d1: xor        eax, esi
4325d3: or         eax, ecx
4325d5: jne        0x4324b4
4325db: mov        eax, dword ptr [ebp - 0x20]
4325de: movzx      edx, word ptr [eax + 0x12]
4325e2: jmp        0x4324b4
4325e7: cmp        dword ptr [ebp - 0xc0], 0
4325ee: js         0x4326c7
4325f4: movzx      eax, word ptr [ebp - 0x2c0]
4325fb: test       eax, eax
4325fd: je         0x4326c7
432603: mov        edx, dword ptr [ebp - 0x2bc]
432609: test       edx, edx
43260b: je         0x4326c7
432611: mov        dword ptr [ebp - 0x74], esi
432614: shr        eax, 1
432616: xorps      xmm0, xmm0
432619: movsd      qword ptr [ebp - 0x60], xmm0
43261e: xorps      xmm0, xmm0
432621: movups     xmmword ptr [ebp - 0x70], xmm0
432625: mov        dword ptr [ebp - 0x10], 5
43262c: lea        ecx, [ebp - 0x70]
43262f: push       eax
432630: push       edx
432631: call       0x405940
432636: mov        eax, dword ptr [ebp - 0x44]
432639: cmp        eax, 8
43263c: mov        edi, dword ptr [ebp + 0xc]
43263f: jb         0x432677
432641: mov        ecx, dword ptr [ebp - 0x58]
... (247 more instructions in this function)
```

## Function #42 @ `0x49f5f0` — 747 insns, 2059 B

```asm
49f5f0: mov        edi, edi
49f5f2: push       ebp
49f5f3: mov        ebp, esp
49f5f5: cmp        byte ptr [ebp + 8], 0
49f5f9: jne        0x49f622
49f5fb: push       esi
49f5fc: mov        esi, 0x4d5528
49f601: cmp        dword ptr [esi], 0
49f604: je         0x49f616
49f606: cmp        dword ptr [esi], -1
49f609: je         0x49f613
49f60b: push       dword ptr [esi]
49f60d: call       dword ptr [0x4cbfa8]  ; KERNEL32.dll!FreeLibrary
49f613: and        dword ptr [esi], 0
49f616: add        esi, 4
49f619: cmp        esi, 0x4d5584
49f61f: jne        0x49f601
49f621: pop        esi
49f622: mov        al, 1
49f624: pop        ebp
49f625: ret        
49f626: mov        edi, edi
49f628: push       esi
49f629: call       0x49fc23
49f62e: mov        esi, eax
49f630: test       esi, esi
49f632: je         0x49f640
49f634: mov        ecx, esi
49f636: call       dword ptr [0x4cb9d8]
49f63c: call       esi
49f63e: pop        esi
49f63f: ret        
49f640: xor        eax, eax
49f642: inc        eax
49f643: pop        esi
49f644: ret        
49f645: mov        edi, edi
49f647: push       ebp
49f648: mov        ebp, esp
49f64a: push       esi
49f64b: call       0x49fc4d
49f650: mov        esi, eax
49f652: test       esi, esi
49f654: je         0x49f67d
49f656: push       dword ptr [ebp + 0x28]
49f659: mov        ecx, esi
49f65b: push       dword ptr [ebp + 0x24]
49f65e: push       dword ptr [ebp + 0x20]
49f661: push       dword ptr [ebp + 0x1c]
49f664: push       dword ptr [ebp + 0x18]
49f667: push       dword ptr [ebp + 0x14]
49f66a: push       dword ptr [ebp + 0x10]
49f66d: push       dword ptr [ebp + 0xc]
49f670: push       dword ptr [ebp + 8]
49f673: call       dword ptr [0x4cb9d8]
49f679: call       esi
49f67b: jmp        0x49f69d
49f67d: push       dword ptr [ebp + 0x1c]
49f680: push       dword ptr [ebp + 0x18]
49f683: push       dword ptr [ebp + 0x14]
49f686: push       dword ptr [ebp + 0x10]
49f689: push       dword ptr [ebp + 0xc]
49f68c: push       0
49f68e: push       dword ptr [ebp + 8]
49f691: call       0x49f92a
49f696: push       eax
49f697: call       dword ptr [0x4cbf38]  ; KERNEL32.dll!CompareStringW
49f69d: pop        esi
49f69e: pop        ebp
49f69f: ret        0x24
49f6a2: mov        edi, edi
49f6a4: push       ebp
49f6a5: mov        ebp, esp
49f6a7: sub        esp, 0x10
49f6aa: push       esi
49f6ab: call       0x49fc78
49f6b0: mov        esi, eax
49f6b2: test       esi, esi
49f6b4: je         0x49f6ce
49f6b6: push       dword ptr [ebp + 0x14]
49f6b9: mov        ecx, esi
49f6bb: push       dword ptr [ebp + 0x10]
49f6be: push       dword ptr [ebp + 0xc]
49f6c1: push       dword ptr [ebp + 8]
49f6c4: call       dword ptr [0x4cb9d8]
49f6ca: call       esi
49f6cc: jmp        0x49f6f1
49f6ce: push       4
49f6d0: lea        eax, [ebp + 8]
49f6d3: mov        dword ptr [ebp - 0xc], eax
49f6d6: lea        ecx, [ebp - 1]
49f6d9: pop        eax
49f6da: mov        dword ptr [ebp - 8], eax
49f6dd: mov        dword ptr [ebp - 0x10], eax
49f6e0: lea        eax, [ebp - 8]
49f6e3: push       eax
49f6e4: lea        eax, [ebp - 0xc]
49f6e7: push       eax
49f6e8: lea        eax, [ebp - 0x10]
49f6eb: push       eax
49f6ec: call       0x49fe22
49f6f1: pop        esi
49f6f2: leave      
49f6f3: ret        0x10
49f6f6: mov        edi, edi
49f6f8: push       ebp
49f6f9: mov        ebp, esp
49f6fb: pop        ebp
49f6fc: jmp        dword ptr [0x4cbf8c]
49f702: mov        edi, edi
49f704: push       ebp
49f705: mov        ebp, esp
49f707: pop        ebp
49f708: jmp        dword ptr [0x4cbf90]
49f70e: mov        edi, edi
49f710: push       ebp
49f711: mov        ebp, esp
49f713: pop        ebp
49f714: jmp        dword ptr [0x4cbf94]
49f71a: mov        edi, edi
49f71c: push       ebp
49f71d: mov        ebp, esp
49f71f: pop        ebp
49f720: jmp        dword ptr [0x4cbf98]
49f726: mov        edi, edi
49f728: push       ebp
49f729: mov        ebp, esp
49f72b: mov        eax, dword ptr [0x4d600c]
49f730: pop        ebp
49f731: jmp        eax
49f733: mov        edi, edi
49f735: push       ebp
49f736: mov        ebp, esp
49f738: push       esi
49f739: call       0x49fca3
49f73e: mov        esi, eax
49f740: test       esi, esi
49f742: je         0x49f765
49f744: push       dword ptr [ebp + 0x20]
49f747: mov        ecx, esi
49f749: push       dword ptr [ebp + 0x1c]
49f74c: push       dword ptr [ebp + 0x18]
49f74f: push       dword ptr [ebp + 0x14]
49f752: push       dword ptr [ebp + 0x10]
49f755: push       dword ptr [ebp + 0xc]
49f758: push       dword ptr [ebp + 8]
49f75b: call       dword ptr [0x4cb9d8]
49f761: call       esi
49f763: jmp        0x49f785
49f765: push       dword ptr [ebp + 0x1c]
49f768: push       dword ptr [ebp + 0x18]
49f76b: push       dword ptr [ebp + 0x14]
49f76e: push       dword ptr [ebp + 0x10]
49f771: push       dword ptr [ebp + 0xc]
49f774: push       0
49f776: push       dword ptr [ebp + 8]
49f779: call       0x49f92a
49f77e: push       eax
49f77f: call       dword ptr [0x4cbfd8]  ; KERNEL32.dll!GetDateFormatW
49f785: pop        esi
49f786: pop        ebp
49f787: ret        0x1c
49f78a: mov        edi, edi
49f78c: push       ebp
49f78d: mov        ebp, esp
49f78f: push       esi
49f790: call       0x49fcce
49f795: push       dword ptr [ebp + 0x14]
49f798: mov        esi, eax
49f79a: push       dword ptr [ebp + 0x10]
49f79d: push       dword ptr [ebp + 0xc]
49f7a0: test       esi, esi
49f7a2: je         0x49f7b3
49f7a4: push       dword ptr [ebp + 8]
49f7a7: mov        ecx, esi
49f7a9: call       dword ptr [0x4cb9d8]
49f7af: call       esi
49f7b1: jmp        0x49f7c4
49f7b3: push       0
49f7b5: push       dword ptr [ebp + 8]
49f7b8: call       0x49f92a
49f7bd: push       eax
49f7be: call       dword ptr [0x4cc010]  ; KERNEL32.dll!GetLocaleInfoW
49f7c4: pop        esi
49f7c5: pop        ebp
49f7c6: ret        0x10
49f7c9: mov        edi, edi
49f7cb: push       ebp
49f7cc: mov        ebp, esp
49f7ce: push       esi
49f7cf: call       0x49fcf9
49f7d4: push       dword ptr [ebp + 0x1c]
49f7d7: mov        esi, eax
49f7d9: push       dword ptr [ebp + 0x18]
49f7dc: push       dword ptr [ebp + 0x14]
49f7df: push       dword ptr [ebp + 0x10]
49f7e2: push       dword ptr [ebp + 0xc]
49f7e5: test       esi, esi
49f7e7: je         0x49f7f8
49f7e9: push       dword ptr [ebp + 8]
49f7ec: mov        ecx, esi
49f7ee: call       dword ptr [0x4cb9d8]
49f7f4: call       esi
49f7f6: jmp        0x49f809
49f7f8: push       0
49f7fa: push       dword ptr [ebp + 8]
49f7fd: call       0x49f92a
49f802: push       eax
49f803: call       dword ptr [0x4cc050]  ; KERNEL32.dll!GetTimeFormatW
49f809: pop        esi
49f80a: pop        ebp
49f80b: ret        0x18
49f80e: mov        edi, edi
49f810: push       ebp
49f811: mov        ebp, esp
49f813: push       esi
49f814: call       0x49fd24
49f819: mov        esi, eax
49f81b: test       esi, esi
49f81d: je         0x49f831
49f81f: push       dword ptr [ebp + 0xc]
49f822: mov        ecx, esi
49f824: push       dword ptr [ebp + 8]
49f827: call       dword ptr [0x4cb9d8]
49f82d: call       esi
49f82f: jmp        0x49f845
49f831: push       0
49f833: push       dword ptr [ebp + 0xc]
49f836: push       dword ptr [ebp + 8]
49f839: call       dword ptr [0x4cc058]  ; KERNEL32.dll!GetUserDefaultLCID
49f83f: push       eax
49f840: call       0x49f8eb
49f845: pop        esi
49f846: pop        ebp
49f847: ret        8
49f84a: mov        edi, edi
49f84c: push       ebp
49f84d: mov        ebp, esp
49f84f: pop        ebp
49f850: jmp        dword ptr [0x4cc078]
49f856: mov        edi, edi
49f858: push       ebp
49f859: mov        ebp, esp
49f85b: push       esi
49f85c: call       0x49fd4f
49f861: mov        esi, eax
49f863: test       esi, esi
49f865: je         0x49f876
49f867: push       dword ptr [ebp + 8]
49f86a: mov        ecx, esi
49f86c: call       dword ptr [0x4cb9d8]
49f872: call       esi
49f874: jmp        0x49f889
49f876: push       1
49f878: push       0
49f87a: push       dword ptr [ebp + 8]
49f87d: call       0x49f92a
49f882: push       eax
49f883: call       dword ptr [0x4cc08c]  ; KERNEL32.dll!IsValidLocale
49f889: pop        esi
49f88a: pop        ebp
49f88b: ret        4
49f88e: mov        edi, edi
49f890: push       ebp
49f891: mov        ebp, esp
49f893: push       esi
49f894: call       0x49fd7a
49f899: mov        esi, eax
49f89b: test       esi, esi
49f89d: je         0x49f8c6
49f89f: push       dword ptr [ebp + 0x28]
49f8a2: mov        ecx, esi
49f8a4: push       dword ptr [ebp + 0x24]
49f8a7: push       dword ptr [ebp + 0x20]
49f8aa: push       dword ptr [ebp + 0x1c]
49f8ad: push       dword ptr [ebp + 0x18]
49f8b0: push       dword ptr [ebp + 0x14]
49f8b3: push       dword ptr [ebp + 0x10]
49f8b6: push       dword ptr [ebp + 0xc]
49f8b9: push       dword ptr [ebp + 8]
49f8bc: call       dword ptr [0x4cb9d8]
49f8c2: call       esi
49f8c4: jmp        0x49f8e6
49f8c6: push       dword ptr [ebp + 0x1c]
49f8c9: push       dword ptr [ebp + 0x18]
49f8cc: push       dword ptr [ebp + 0x14]
49f8cf: push       dword ptr [ebp + 0x10]
49f8d2: push       dword ptr [ebp + 0xc]
49f8d5: push       0
49f8d7: push       dword ptr [ebp + 8]
49f8da: call       0x49f92a
49f8df: push       eax
49f8e0: call       dword ptr [0x4cc0a8]  ; KERNEL32.dll!LCMapStringW
49f8e6: pop        esi
49f8e7: pop        ebp
49f8e8: ret        0x24
49f8eb: mov        edi, edi
49f8ed: push       ebp
49f8ee: mov        ebp, esp
49f8f0: push       esi
49f8f1: call       0x49fda5
49f8f6: mov        esi, eax
49f8f8: test       esi, esi
49f8fa: je         0x49f914
49f8fc: push       dword ptr [ebp + 0x14]
49f8ff: mov        ecx, esi
49f901: push       dword ptr [ebp + 0x10]
49f904: push       dword ptr [ebp + 0xc]
49f907: push       dword ptr [ebp + 8]
49f90a: call       dword ptr [0x4cb9d8]
49f910: call       esi
49f912: jmp        0x49f925
49f914: push       dword ptr [ebp + 0x10]
49f917: push       dword ptr [ebp + 0xc]
49f91a: push       dword ptr [ebp + 8]
49f91d: call       0x4a9c6f
49f922: add        esp, 0xc
49f925: pop        esi
49f926: pop        ebp
49f927: ret        0x10
49f92a: mov        edi, edi
49f92c: push       ebp
49f92d: mov        ebp, esp
49f92f: push       esi
49f930: call       0x49fdd0
49f935: mov        esi, eax
49f937: test       esi, esi
49f939: je         0x49f94d
49f93b: push       dword ptr [ebp + 0xc]
49f93e: mov        ecx, esi
49f940: push       dword ptr [ebp + 8]
49f943: call       dword ptr [0x4cb9d8]
49f949: call       esi
49f94b: jmp        0x49f956
49f94d: push       dword ptr [ebp + 8]
49f950: call       0x4a9c43
49f955: pop        ecx
49f956: pop        esi
49f957: pop        ebp
49f958: ret        8
49f95b: mov        edi, edi
49f95d: push       ebp
49f95e: mov        ebp, esp
49f960: push       esi
49f961: mov        esi, dword ptr [0x4d6060]
49f967: cmp        esi, -1
49f96a: je         0x49f99e
49f96c: test       esi, esi
49f96e: jne        0x49f98f
49f970: push       0x4b84c4
49f975: push       0x4b84c0
49f97a: push       0x4c168c
49f97f: push       0x18
49f981: call       0x49fb56
49f986: mov        esi, eax
49f988: add        esp, 0x10
49f98b: test       esi, esi
49f98d: je         0x49f99e
49f98f: push       dword ptr [ebp + 8]
49f992: mov        ecx, esi
49f994: call       dword ptr [0x4cb9d8]
49f99a: call       esi
49f99c: jmp        0x49f9a0
49f99e: xor        eax, eax
49f9a0: pop        esi
49f9a1: pop        ebp
49f9a2: ret        4
49f9a5: mov        edi, edi
49f9a7: push       esi
49f9a8: mov        esi, dword ptr [0x4d6064]
49f9ae: cmp        esi, -1
49f9b1: je         0x49f9e0
49f9b3: test       esi, esi
49f9b5: jne        0x49f9d6
49f9b7: push       0x4b84c8
49f9bc: push       0x4b84c4
49f9c1: push       0x4c167c
49f9c6: push       0x19
49f9c8: call       0x49fb56
49f9cd: mov        esi, eax
49f9cf: add        esp, 0x10
49f9d2: test       esi, esi
49f9d4: je         0x49f9e0
49f9d6: mov        ecx, esi
49f9d8: call       dword ptr [0x4cb9d8]
49f9de: call       esi
49f9e0: pop        esi
49f9e1: ret        
49f9e2: mov        edi, edi
49f9e4: push       ebp
49f9e5: mov        ebp, esp
49f9e7: push       esi
49f9e8: mov        esi, dword ptr [0x4d6068]
49f9ee: cmp        esi, -1
49f9f1: je         0x49fa27
49f9f3: test       esi, esi
49f9f5: jne        0x49fa16
49f9f7: push       0x4b84cc
49f9fc: push       0x4b84c8
49fa01: push       0x4c1ef4
49fa06: push       0x1a
49fa08: call       0x49fb56
49fa0d: mov        esi, eax
49fa0f: add        esp, 0x10
49fa12: test       esi, esi
49fa14: je         0x49fa27
49fa16: push       dword ptr [ebp + 8]
49fa19: mov        ecx, esi
49fa1b: push       -6
49fa1d: call       dword ptr [0x4cb9d8]
49fa23: call       esi
49fa25: jmp        0x49fa2c
49fa27: mov        eax, 0xc0000225
49fa2c: pop        esi
49fa2d: pop        ebp
49fa2e: ret        4
49fa31: mov        edi, edi
49fa33: push       ebp
49fa34: mov        ebp, esp
49fa36: push       esi
49fa37: mov        esi, dword ptr [0x4d606c]
49fa3d: cmp        esi, -1
49fa40: je         0x49fa76
49fa42: test       esi, esi
49fa44: jne        0x49fa65
49fa46: push       0x4b84d0
49fa4b: push       0x4b84cc
49fa50: push       0x4c18ac
49fa55: push       0x1b
49fa57: call       0x49fb56
49fa5c: mov        esi, eax
49fa5e: add        esp, 0x10
49fa61: test       esi, esi
49fa63: je         0x49fa76
49fa65: push       dword ptr [ebp + 8]
49fa68: mov        ecx, esi
49fa6a: push       -6
49fa6c: call       dword ptr [0x4cb9d8]
49fa72: call       esi
49fa74: jmp        0x49fa7b
49fa76: mov        eax, 0xc0000225
49fa7b: pop        esi
49fa7c: pop        ebp
49fa7d: ret        4
49fa80: call       0x49fc4d
49fa85: test       eax, eax
49fa87: setne      al
49fa8a: ret        
49fa8b: call       0x49fc23
49fa90: call       0x49fc4d
49fa95: call       0x49fc78
49fa9a: call       0x49fca3
49fa9f: call       0x49fcce
49faa4: call       0x49fcf9
49faa9: call       0x49fd24
49faae: call       0x49fd4f
49fab3: call       0x49fd7a
49fab8: call       0x49fda5
49fabd: jmp        0x49fdd0
49fac2: mov        eax, dword ptr [0x4d600c]
49fac7: cmp        eax, -1
49faca: jne        0x49fad0
49facc: xor        eax, eax
49face: jmp        0x49faed
49fad0: test       eax, eax
49fad2: jne        0x49faef
49fad4: push       0x4b8480
49fad9: push       0x4b8478
49fade: push       0x4c3bec
49fae3: push       3
49fae5: call       0x49fb56
49faea: add        esp, 0x10
49faed: test       eax, eax
49faef: setne      al
49faf2: ret        
49faf3: mov        edi, edi
49faf5: push       ebp
49faf6: mov        ebp, esp
49faf8: push       0x800
49fafd: push       0
49faff: push       dword ptr [ebp + 8]
49fb02: call       dword ptr [0x4cc0b4]  ; KERNEL32.dll!LoadLibraryExW
49fb08: test       eax, eax
49fb0a: jne        0x49fb54
49fb0c: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
49fb12: cmp        eax, 0x57
49fb15: jne        0x49fb52
49fb17: push       7
49fb19: push       0x4c9564
49fb1e: push       dword ptr [ebp + 8]
49fb21: call       0x49d850
49fb26: add        esp, 0xc
49fb29: test       eax, eax
49fb2b: je         0x49fb52
49fb2d: push       7
49fb2f: push       0x4c9554
49fb34: push       dword ptr [ebp + 8]
49fb37: call       0x49d850
49fb3c: add        esp, 0xc
49fb3f: test       eax, eax
... (247 more instructions in this function)
```

## Function #43 @ `0x45e2c0` — 742 insns, 2746 B

```asm
45e2c0: push       ebp
45e2c1: mov        ebp, esp
45e2c3: sub        esp, 0x2c
45e2c6: mov        eax, dword ptr [ebp + 0xc]
45e2c9: push       ebx
45e2ca: push       esi
45e2cb: push       edi
45e2cc: mov        edi, dword ptr [ebp + 8]
45e2cf: add        eax, 0x108
45e2d4: push       edi
45e2d5: mov        dword ptr [ebp - 0x24], 0
45e2dc: mov        ebx, dword ptr [edi]
45e2de: lea        eax, [edi + eax*4]
45e2e1: mov        esi, dword ptr [edi + 0x7d0]
45e2e7: mov        dword ptr [ebp - 0x10], eax
45e2ea: mov        eax, dword ptr [eax]
45e2ec: mov        dword ptr [ebp - 0x20], eax
45e2ef: call       0x45e110
45e2f4: add        esp, 4
45e2f7: test       al, al
45e2f9: jne        0x45ed4b
45e2ff: mov        byte ptr [edi + 0x514], al
45e305: nop        word ptr [eax + eax]
45e310: cmp        dword ptr [esi + 0x4018], 0
45e317: jne        0x45e59b
45e31d: push       dword ptr [ebp + 0x14]
45e320: push       dword ptr [ebp + 0x10]
45e323: push       0x4c61e0
45e328: push       ebx
45e329: call       0x447bb0
45e32e: mov        edi, dword ptr [0x4d2298]
45e334: add        esp, 0x10
45e337: mov        ecx, edi
45e339: push       dword ptr [ebx + 0x140]
45e33f: call       dword ptr [0x4cb9d8]
45e345: call       edi
45e347: add        esp, 4
45e34a: mov        dword ptr [ebx + 0x140], 0
45e354: call       0x4578b0
45e359: mov        dword ptr [ebp - 4], eax
45e35c: test       eax, eax
45e35e: je         0x45ec5b
45e364: push       dword ptr [ebp + 0x14]
45e367: push       dword ptr [ebp + 0x10]
45e36a: push       0x4c2724
45e36f: call       0x44afd0
45e374: mov        edi, eax
45e376: add        esp, 0xc
45e379: test       edi, edi
45e37b: je         0x45ec4f
45e381: push       1
45e383: push       edi
45e384: push       0x4c2bec
45e389: push       dword ptr [ebp + 8]
45e38c: call       0x459850
45e391: add        esp, 0x10
45e394: mov        dword ptr [ebp - 8], eax
45e397: push       edi
45e398: mov        edi, dword ptr [0x4d2298]
45e39e: mov        ecx, edi
45e3a0: call       dword ptr [0x4cb9d8]
45e3a6: call       edi
45e3a8: mov        edi, dword ptr [ebp - 8]
45e3ab: add        esp, 4
45e3ae: test       edi, edi
45e3b0: jne        0x45e574
45e3b6: mov        edx, dword ptr [ebp + 8]
45e3b9: mov        ecx, 0x4c3e14
45e3be: mov        eax, 0x4c3e94
45e3c3: mov        dword ptr [ebp - 8], 0x4bd14f
45e3ca: cmp        dword ptr [edx + 0x358], 1
45e3d1: cmovne     eax, ecx
45e3d4: mov        cl, byte ptr [edx + 0x50a]
45e3da: mov        dword ptr [ebp - 0x1c], eax
45e3dd: mov        eax, dword ptr [ebp + 0x10]
45e3e0: cmp        eax, dword ptr [edx + 0x304]
45e3e6: je         0x45e3f8
45e3e8: push       0x3a
45e3ea: push       eax
45e3eb: call       0x485e00
45e3f0: add        esp, 8
45e3f3: test       eax, eax
45e3f5: setne      cl
45e3f8: push       dword ptr [ebp + 0x14]
45e3fb: test       cl, cl
45e3fd: mov        edx, 0x4bd14f
45e402: mov        eax, 0x4c2974
45e407: cmove      eax, edx
45e40a: push       eax
45e40b: push       dword ptr [ebp + 0x10]
45e40e: mov        eax, 0x4c297c
45e413: cmove      eax, edx
45e416: push       eax
45e417: push       0x4c2720
45e41c: call       0x44afd0
45e421: add        esp, 0x14
45e424: mov        dword ptr [ebp - 0xc], eax
45e427: test       eax, eax
45e429: je         0x45ec4f
45e42f: push       0x4bf77c
45e434: push       dword ptr [ebp + 8]
45e437: call       0x457830
45e43c: add        esp, 8
45e43f: test       eax, eax
45e441: jne        0x45e45d
45e443: push       dword ptr [ebp - 0xc]
45e446: push       0x4c6f58
45e44b: call       0x44afd0
45e450: mov        edi, eax
45e452: add        esp, 8
45e455: test       edi, edi
45e457: je         0x45ec01
45e45d: push       0x4c0d04
45e462: push       dword ptr [ebp + 8]
45e465: call       0x457830
45e46a: test       eax, eax
45e46c: mov        ecx, 0x4c6fc4
45e471: mov        eax, 0x4bd14f
45e476: push       0x4bf91c
45e47b: push       dword ptr [ebp + 8]
45e47e: cmovne     ecx, eax
45e481: mov        dword ptr [ebp - 0x18], ecx
45e484: call       0x457830
45e489: add        esp, 0x10
45e48c: test       eax, eax
45e48e: jne        0x45e4a4
45e490: cmp        dword ptr [ebx + 0x9e0], eax
45e496: je         0x45e4a4
45e498: mov        eax, dword ptr [ebp + 8]
45e49b: mov        eax, dword ptr [eax + 0x570]
45e4a1: mov        dword ptr [ebp - 8], eax
45e4a4: mov        eax, dword ptr [ebp + 8]
45e4a7: mov        edx, 0x4bd14f
45e4ac: push       dword ptr [ebp - 0x18]
45e4af: mov        ecx, edx
45e4b1: push       dword ptr [ebp - 8]
45e4b4: mov        eax, dword ptr [eax + 0x56c]
45e4ba: test       eax, eax
45e4bc: cmovne     ecx, eax
45e4bf: mov        eax, edx
45e4c1: push       ecx
45e4c2: test       edi, edi
45e4c4: cmovne     eax, edi
45e4c7: push       eax
45e4c8: push       dword ptr [ebp - 0x1c]
45e4cb: lea        eax, [ebp - 4]
45e4ce: push       dword ptr [ebp - 0xc]
45e4d1: push       0x4bff78
45e4d6: push       eax
45e4d7: call       0x457920
45e4dc: add        esp, 0x20
45e4df: mov        dword ptr [ebp - 8], eax
45e4e2: test       edi, edi
45e4e4: je         0x45e4fa
45e4e6: push       edi
45e4e7: mov        edi, dword ptr [0x4d2298]
45e4ed: mov        ecx, edi
45e4ef: call       dword ptr [0x4cb9d8]
45e4f5: call       edi
45e4f7: add        esp, 4
45e4fa: push       dword ptr [ebp - 0xc]
45e4fd: mov        edi, dword ptr [0x4d2298]
45e503: mov        ecx, edi
45e505: call       dword ptr [0x4cb9d8]
45e50b: call       edi
45e50d: mov        eax, dword ptr [ebp - 8]
45e510: add        esp, 4
45e513: test       eax, eax
45e515: jne        0x45e562
45e517: push       dword ptr [ebp - 4]
45e51a: mov        edi, dword ptr [ebp + 8]
45e51d: push       1
45e51f: push       edi
45e520: call       0x457e00
45e525: add        esp, 0xc
45e528: mov        dword ptr [ebp - 8], eax
45e52b: test       eax, eax
45e52d: jne        0x45e562
45e52f: lea        eax, [ebp - 4]
45e532: push       0x4c716c
45e537: push       eax
45e538: call       0x457920
45e53d: add        esp, 8
45e540: mov        dword ptr [ebp - 8], eax
45e543: test       eax, eax
45e545: jne        0x45e562
45e547: push       dword ptr [ebp + 0xc]
45e54a: push       eax
45e54b: lea        eax, [ebx + 0x1058]
45e551: push       eax
45e552: lea        eax, [ebp - 4]
45e555: push       edi
45e556: push       eax
45e557: call       0x457aa0
45e55c: add        esp, 0x14
45e55f: mov        dword ptr [ebp - 8], eax
45e562: mov        dword ptr [ebp - 4], 0
45e569: test       eax, eax
45e56b: jne        0x45ec2c
45e571: mov        edi, dword ptr [ebp - 8]
45e574: lea        eax, [ebp - 4]
45e577: push       eax
45e578: call       0x4578d0
45e57d: add        esp, 4
45e580: test       edi, edi
45e582: jne        0x45ec46
45e588: mov        dword ptr [esi + 0x4000], edi
45e58e: mov        edi, dword ptr [ebp + 8]
45e591: mov        dword ptr [esi + 0x4018], 1
45e59b: push       1
45e59d: push       0
45e59f: push       ebx
45e5a0: call       0x448be0
45e5a5: add        esp, 0xc
45e5a8: test       edx, edx
45e5aa: jl         0x45ed60
45e5b0: jg         0x45e5ba
45e5b2: test       eax, eax
45e5b4: je         0x45ed60
45e5ba: push       dword ptr [ebp + 0xc]
45e5bd: push       edi
45e5be: call       0x449400
45e5c3: add        esp, 8
45e5c6: test       al, al
45e5c8: je         0x45ed4b
45e5ce: cmp        dword ptr [esi + 0x4004], 0
45e5d5: mov        dword ptr [ebp - 0xc], 0
45e5dc: je         0x45eab3
45e5e2: lea        edx, [esi + 0x4000]
45e5e8: nop        dword ptr [eax + eax]
45e5f0: mov        eax, dword ptr [esi + 0x400c]
45e5f6: cmp        eax, edx
45e5f8: jae        0x45ec67
45e5fe: lea        ecx, [ebp - 0x14]
45e601: push       ecx
45e602: push       1
45e604: push       eax
45e605: push       dword ptr [ebp - 0x20]
45e608: push       edi
45e609: call       0x447fc0
45e60e: mov        edi, eax
45e610: add        esp, 0x14
45e613: cmp        edi, 0x51
45e616: je         0x45ed4b
45e61c: push       dword ptr [ebp + 8]
45e61f: call       0x45c790
45e624: add        esp, 4
45e627: test       eax, eax
45e629: jne        0x45ed54
45e62f: test       edi, edi
45e631: jne        0x45eaa6
45e637: cmp        dword ptr [ebp - 0x14], edi
45e63a: jle        0x45eb7c
45e640: cmp        dword ptr [esi + 0x4004], 1
45e647: jle        0x45e6d2
45e64d: mov        ecx, dword ptr [esi + 0x4010]
45e653: mov        eax, ecx
45e655: mov        edx, dword ptr [esi + 0x4014]
45e65b: or         eax, edx
45e65d: mov        dword ptr [esi + 0x400c], esi
45e663: je         0x45e68e
45e665: sub        ecx, 1
45e668: mov        dword ptr [esi + 0x4010], ecx
45e66e: sbb        edx, edi
45e670: mov        dword ptr [esi + 0x4014], edx
45e676: js         0x45ea9c
45e67c: jg         0x45e686
45e67e: test       ecx, ecx
45e680: je         0x45ea9c
45e686: mov        edi, dword ptr [ebp + 8]
45e689: jmp        0x45ea87
45e68e: mov        edi, dword ptr [ebp + 8]
45e691: lea        eax, [ebp - 0x28]
45e694: push       eax
45e695: lea        eax, [ebp - 0x1c]
45e698: mov        dword ptr [ebp - 0x1c], 0
45e69f: push       eax
45e6a0: push       1
45e6a2: push       esi
45e6a3: push       edi
45e6a4: call       0x469c20
45e6a9: add        esp, 0x14
45e6ac: cmp        eax, -1
45e6af: jne        0x45ea87
45e6b5: push       0x4c6450
45e6ba: push       ebx
45e6bb: call       0x447bb0
45e6c0: add        esp, 8
45e6c3: mov        dword ptr [esi + 0x4004], 0
45e6cd: jmp        0x45ea7d
45e6d2: mov        ecx, dword ptr [esi + 0x4000]
45e6d8: lea        edx, [esi + 0x4000]
45e6de: mov        eax, dword ptr [esi + 0x400c]
45e6e4: inc        ecx
45e6e5: mov        dword ptr [edx], ecx
45e6e7: cmp        byte ptr [eax], 0xa
45e6ea: je         0x45e6fb
45e6ec: mov        edi, dword ptr [ebp + 8]
45e6ef: inc        eax
45e6f0: mov        dword ptr [esi + 0x400c], eax
45e6f6: jmp        0x45ea8d
45e6fb: cmp        byte ptr [ebx + 0xb01], 0
45e702: je         0x45e71c
45e704: push       ecx
45e705: push       dword ptr [esi + 0x4008]
45e70b: push       1
45e70d: push       ebx
45e70e: call       0x4480e0
45e713: add        esp, 0x10
45e716: lea        edx, [esi + 0x4000]
45e71c: cmp        byte ptr [ebx + 0xb15], 0
45e723: mov        edi, dword ptr [ebp + 8]
45e726: jne        0x45e750
45e728: push       dword ptr [edx]
45e72a: xor        eax, eax
45e72c: cmp        byte ptr [ebx + 0xafc], al
45e732: push       dword ptr [esi + 0x4008]
45e738: setne      al
45e73b: add        eax, 2
45e73e: push       eax
45e73f: push       edi
45e740: call       0x447d50
45e745: add        esp, 0x10
45e748: test       eax, eax
45e74a: jne        0x45ed4d
45e750: mov        eax, dword ptr [esi + 0x4000]
45e756: cdq        
45e757: add        dword ptr [ebx + 0x1050], eax
45e75d: adc        dword ptr [ebx + 0x1054], edx
45e763: mov        eax, dword ptr [esi + 0x4000]
45e769: cdq        
45e76a: add        dword ptr [ebx + 0xa8], eax
45e770: adc        dword ptr [ebx + 0xac], edx
45e776: mov        ecx, dword ptr [esi + 0x4008]
45e77c: mov        al, byte ptr [ecx]
45e77e: cmp        al, 0xd
45e780: je         0x45e9ab
45e786: cmp        al, 0xa
45e788: je         0x45e9ab
45e78e: mov        eax, dword ptr [esi + 0x4000]
45e794: push       0x11
45e796: mov        byte ptr [ecx + eax], 0
45e79a: push       dword ptr [esi + 0x4008]
45e7a0: push       0x4c3920
45e7a5: call       0x44a840
45e7aa: add        esp, 0xc
45e7ad: test       eax, eax
45e7af: je         0x45e7bf
45e7b1: mov        edi, dword ptr [ebx + 0x100]
45e7b7: cmp        edi, 0x191
45e7bd: je         0x45e7e6
45e7bf: push       0x13
45e7c1: push       dword ptr [esi + 0x4008]
45e7c7: push       0x4c390c
45e7cc: call       0x44a840
45e7d1: add        esp, 0xc
45e7d4: test       eax, eax
45e7d6: je         0x45e841
45e7d8: mov        edi, dword ptr [ebx + 0x100]
45e7de: cmp        edi, 0x197
45e7e4: jne        0x45e841
45e7e6: push       dword ptr [esi + 0x4008]
45e7ec: call       0x457750
45e7f1: add        esp, 4
45e7f4: mov        dword ptr [ebp - 0x1c], eax
45e7f7: test       eax, eax
45e7f9: je         0x45ec5b
45e7ff: cmp        edi, 0x197
45e805: push       eax
45e806: sete       cl
45e809: movzx      ecx, cl
45e80c: push       ecx
45e80d: push       dword ptr [ebp + 8]
45e810: call       0x4581b0
45e815: mov        edi, dword ptr [0x4d2298]
45e81b: add        esp, 0xc
45e81e: mov        ecx, edi
45e820: mov        dword ptr [ebp - 0x18], eax
45e823: push       dword ptr [ebp - 0x1c]
45e826: call       dword ptr [0x4cb9d8]
45e82c: call       edi
45e82e: mov        eax, dword ptr [ebp - 0x18]
45e831: add        esp, 4
45e834: test       eax, eax
45e836: jne        0x45ed4d
45e83c: jmp        0x45e98b
45e841: push       0xf
45e843: push       dword ptr [esi + 0x4008]
45e849: push       0x4c38d4
45e84e: call       0x44a840
45e853: add        esp, 0xc
45e856: test       eax, eax
45e858: je         0x45e8a1
45e85a: mov        ecx, dword ptr [ebx + 0x100]
45e860: lea        eax, [ecx - 0xc8]
45e866: cmp        eax, 0x64
45e869: jae        0x45e87f
45e86b: push       ecx
45e86c: push       0x4c5d0c
45e871: push       ebx
45e872: call       0x447bb0
45e877: add        esp, 0xc
45e87a: jmp        0x45e98b
45e87f: lea        eax, [esi + 0x4010]
45e885: push       eax
45e886: mov        eax, dword ptr [esi + 0x4008]
45e88c: push       0xa
45e88e: add        eax, 0xf
45e891: push       0
45e893: push       eax
45e894: call       0x460310
45e899: add        esp, 0x10
45e89c: jmp        0x45e98b
45e8a1: push       0x4c17d8
45e8a6: push       0x4c38ac
45e8ab: push       dword ptr [esi + 0x4008]
45e8b1: call       0x457690
45e8b6: add        esp, 0xc
45e8b9: test       al, al
45e8bb: jne        0x45e984
45e8c1: push       0x12
45e8c3: push       dword ptr [esi + 0x4008]
45e8c9: push       0x4c38f8
45e8ce: call       0x44a840
45e8d3: add        esp, 0xc
45e8d6: test       eax, eax
45e8d8: je         0x45e93b
45e8da: mov        ecx, dword ptr [ebx + 0x100]
45e8e0: lea        eax, [ecx - 0xc8]
45e8e6: cmp        eax, 0x64
45e8e9: jae        0x45e8ff
45e8eb: push       ecx
45e8ec: push       0x4c5d40
45e8f1: push       ebx
45e8f2: call       0x447bb0
45e8f7: add        esp, 0xc
45e8fa: jmp        0x45e98b
45e8ff: push       0x4c2500
45e904: push       0x4c38f8
45e909: push       dword ptr [esi + 0x4008]
45e90f: call       0x457690
45e914: add        esp, 0xc
45e917: test       al, al
45e919: je         0x45e98b
45e91b: push       0x4c6118
45e920: push       ebx
45e921: call       0x447bb0
45e926: mov        edi, dword ptr [ebp + 8]
45e929: push       edi
45e92a: mov        byte ptr [esi + 0x401c], 1
45e931: call       0x469bf0
45e936: add        esp, 0xc
45e939: jmp        0x45e98e
45e93b: push       0x4c17d8
45e940: push       0x4c3898
45e945: push       dword ptr [esi + 0x4008]
45e94b: call       0x457690
45e950: add        esp, 0xc
45e953: test       al, al
45e955: jne        0x45e984
45e957: lea        edi, [ebx + 0x100]
45e95d: push       edi
45e95e: lea        eax, [ebp - 0x24]
45e961: push       eax
45e962: push       0x4c2788
45e967: push       dword ptr [esi + 0x4008]
45e96d: call       0x43b8e0
45e972: add        esp, 0x10
45e975: cmp        eax, 2
45e978: jne        0x45e98b
45e97a: mov        eax, dword ptr [edi]
45e97c: mov        dword ptr [ebx + 0x103c], eax
45e982: jmp        0x45e98b
45e984: mov        byte ptr [esi + 0x401d], 1
45e98b: mov        edi, dword ptr [ebp + 8]
45e98e: lea        edx, [esi + 0x4000]
45e994: mov        dword ptr [esi + 0x400c], esi
45e99a: mov        dword ptr [edx], 0
45e9a0: mov        dword ptr [esi + 0x4008], esi
45e9a6: jmp        0x45ea8d
45e9ab: mov        dword ptr [esi + 0x400c], esi
45e9b1: cmp        dword ptr [ebx + 0x100], 0x197
45e9bb: jne        0x45ea65
45e9c1: cmp        byte ptr [ebx + 0x1029], 0
45e9c8: jne        0x45ea65
45e9ce: mov        edx, dword ptr [esi + 0x4010]
45e9d4: mov        eax, edx
45e9d6: mov        ecx, dword ptr [esi + 0x4014]
45e9dc: or         eax, ecx
45e9de: mov        dword ptr [esi + 0x4004], 2
45e9e8: je         0x45e9fc
45e9ea: push       ecx
45e9eb: push       edx
45e9ec: push       0x4c5120
45e9f1: push       ebx
45e9f2: call       0x447bb0
45e9f7: add        esp, 0x10
45e9fa: jmp        0x45ea6f
45e9fc: cmp        byte ptr [esi + 0x401c], 0
45ea03: je         0x45ea65
... (242 more instructions in this function)
```

## Function #44 @ `0x497a80` — 700 insns, 1999 B

```asm
497a80: mov        edi, edi
497a82: push       ebp
497a83: mov        ebp, esp
497a85: cmp        dword ptr [ebp + 8], 0
497a89: je         0x497a91
497a8b: cmp        dword ptr [ebp + 0xc], 0
497a8f: jne        0x497aa1
497a91: call       0x49499c
497a96: mov        dword ptr [eax], 0x16
497a9c: call       0x495eea
497aa1: mov        eax, 0x7fffffff
497aa6: pop        ebp
497aa7: ret        
497aa8: mov        edi, edi
497aaa: push       ebp
497aab: mov        ebp, esp
497aad: sub        esp, 0x28
497ab0: lea        ecx, [ebp - 0x28]
497ab3: push       esi
497ab4: push       0
497ab6: call       0x4890e0
497abb: lea        eax, [ebp - 0x28]
497abe: push       eax
497abf: push       dword ptr [ebp + 0x10]
497ac2: push       dword ptr [ebp + 0xc]
497ac5: push       dword ptr [ebp + 8]
497ac8: call       0x497cfb
497acd: add        esp, 0x10
497ad0: lea        ecx, [ebp - 0x28]
497ad3: mov        esi, eax
497ad5: call       0x489140
497ada: mov        eax, esi
497adc: pop        esi
497add: leave      
497ade: ret        
497adf: mov        edi, edi
497ae1: push       ebp
497ae2: mov        ebp, esp
497ae4: sub        esp, 0x30
497ae7: mov        edx, dword ptr [ebp + 0x10]
497aea: mov        ecx, dword ptr [ebp + 8]
497aed: mov        eax, dword ptr [ebp + 0xc]
497af0: mov        dword ptr [ebp - 0x10], ecx
497af3: mov        dword ptr [ebp - 8], eax
497af6: mov        dword ptr [ebp - 0xc], edx
497af9: push       ebx
497afa: mov        ebx, dword ptr [ebp + 0x14]
497afd: push       esi
497afe: push       edi
497aff: test       edx, edx
497b01: je         0x497cf4
497b07: test       eax, eax
497b09: jne        0x497b35
497b0b: xor        eax, eax
497b0d: mov        byte ptr [ebx + 0x24], 1
497b11: push       ebx
497b12: push       eax
497b13: push       eax
497b14: push       eax
497b15: mov        dword ptr [ebx + 0x20], eax
497b18: push       eax
497b19: mov        byte ptr [ebx + 0x1c], 1
497b1d: push       eax
497b1e: mov        dword ptr [ebx + 0x18], 0x16
497b25: call       0x496076
497b2a: add        esp, 0x18
497b2d: or         eax, 0xffffffff
497b30: jmp        0x497cf6
497b35: mov        eax, ecx
497b37: mov        esi, ecx
497b39: and        eax, 0x3f
497b3c: sar        esi, 6
497b3f: imul       edi, eax, 0x38
497b42: mov        dword ptr [ebp - 0x14], esi
497b45: mov        eax, dword ptr [esi*4 + 0x4d5660]
497b4c: mov        dword ptr [ebp - 0x18], edi
497b4f: mov        al, byte ptr [edi + eax + 0x29]
497b53: mov        byte ptr [ebp - 1], al
497b56: cmp        al, 2
497b58: je         0x497b5e
497b5a: cmp        al, 1
497b5c: jne        0x497b66
497b5e: mov        eax, edx
497b60: not        eax
497b62: test       al, 1
497b64: je         0x497b0b
497b66: mov        edx, dword ptr [ebp - 0x14]
497b69: xor        esi, esi
497b6b: mov        eax, dword ptr [edx*4 + 0x4d5660]
497b72: test       byte ptr [edi + eax + 0x28], 0x20
497b77: je         0x497b8a
497b79: push       ebx
497b7a: push       2
497b7c: push       esi
497b7d: push       esi
497b7e: push       ecx
497b7f: call       0x4a6c76
497b84: mov        ecx, dword ptr [ebp - 0x10]
497b87: add        esp, 0x14
497b8a: push       ebx
497b8b: mov        edi, esi
497b8d: push       ecx
497b8e: mov        dword ptr [ebp - 0x24], edi
497b91: call       0x497e0c
497b96: pop        ecx
497b97: pop        ecx
497b98: test       al, al
497b9a: je         0x497be3
497b9c: movsx      eax, byte ptr [ebp - 1]
497ba0: sub        eax, esi
497ba2: je         0x497bcb
497ba4: sub        eax, 1
497ba7: je         0x497bb2
497ba9: sub        eax, 1
497bac: jne        0x497c8c
497bb2: push       dword ptr [ebp - 0xc]
497bb5: lea        eax, [ebp - 0x30]
497bb8: push       dword ptr [ebp - 8]
497bbb: push       eax
497bbc: call       0x498254
497bc1: add        esp, 0xc
497bc4: mov        esi, eax
497bc6: jmp        0x497c7a
497bcb: push       ebx
497bcc: push       dword ptr [ebp - 0xc]
497bcf: lea        eax, [ebp - 0x30]
497bd2: push       dword ptr [ebp - 8]
497bd5: push       dword ptr [ebp - 0x10]
497bd8: push       eax
497bd9: call       0x497e89
497bde: add        esp, 0x14
497be1: jmp        0x497bc4
497be3: mov        edx, dword ptr [ebp - 0x14]
497be6: mov        ecx, dword ptr [ebp - 0x18]
497be9: mov        eax, dword ptr [edx*4 + 0x4d5660]
497bf0: cmp        byte ptr [eax + ecx + 0x28], 0
497bf5: jge        0x497c4c
497bf7: movsx      eax, byte ptr [ebp - 1]
497bfb: sub        eax, esi
497bfd: je         0x497c38
497bff: sub        eax, 1
497c02: je         0x497c24
497c04: sub        eax, 1
497c07: jne        0x497c92
497c0d: push       dword ptr [ebp - 0xc]
497c10: lea        eax, [ebp - 0x30]
497c13: push       dword ptr [ebp - 8]
497c16: push       dword ptr [ebp - 0x10]
497c19: push       eax
497c1a: call       0x498397
497c1f: add        esp, 0x10
497c22: jmp        0x497bc4
497c24: push       dword ptr [ebp - 0xc]
497c27: lea        eax, [ebp - 0x30]
497c2a: push       dword ptr [ebp - 8]
497c2d: push       dword ptr [ebp - 0x10]
497c30: push       eax
497c31: call       0x498480
497c36: jmp        0x497c1f
497c38: push       dword ptr [ebp - 0xc]
497c3b: lea        eax, [ebp - 0x30]
497c3e: push       dword ptr [ebp - 8]
497c41: push       dword ptr [ebp - 0x10]
497c44: push       eax
497c45: call       0x4982bc
497c4a: jmp        0x497c1f
497c4c: mov        ecx, dword ptr [eax + ecx + 0x18]
497c50: lea        edi, [ebp - 0x30]
497c53: xor        eax, eax
497c55: stosd      dword ptr es:[edi], eax
497c56: push       esi
497c57: stosd      dword ptr es:[edi], eax
497c58: stosd      dword ptr es:[edi], eax
497c59: lea        eax, [ebp - 0x2c]
497c5c: push       eax
497c5d: push       dword ptr [ebp - 0xc]
497c60: push       dword ptr [ebp - 8]
497c63: push       ecx
497c64: call       dword ptr [0x4cc17c]  ; KERNEL32.dll!WriteFile
497c6a: test       eax, eax
497c6c: jne        0x497c77
497c6e: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
497c74: mov        dword ptr [ebp - 0x30], eax
497c77: lea        esi, [ebp - 0x30]
497c7a: lea        edi, [ebp - 0x24]
497c7d: movsd      dword ptr es:[edi], dword ptr [esi]
497c7e: movsd      dword ptr es:[edi], dword ptr [esi]
497c7f: movsd      dword ptr es:[edi], dword ptr [esi]
497c80: mov        eax, dword ptr [ebp - 0x20]
497c83: test       eax, eax
497c85: jne        0x497cef
497c87: mov        edi, dword ptr [ebp - 0x24]
497c8a: xor        esi, esi
497c8c: mov        edx, dword ptr [ebp - 0x14]
497c8f: mov        ecx, dword ptr [ebp - 0x18]
497c92: test       edi, edi
497c94: je         0x497cc2
497c96: push       5
497c98: pop        eax
497c99: cmp        edi, eax
497c9b: jne        0x497cb4
497c9d: mov        byte ptr [ebx + 0x1c], 1
497ca1: mov        dword ptr [ebx + 0x18], 9
497ca8: mov        byte ptr [ebx + 0x24], 1
497cac: mov        dword ptr [ebx + 0x20], eax
497caf: jmp        0x497b2d
497cb4: push       ebx
497cb5: push       edi
497cb6: call       0x494a48
497cbb: pop        ecx
497cbc: pop        ecx
497cbd: jmp        0x497b2d
497cc2: mov        eax, dword ptr [edx*4 + 0x4d5660]
497cc9: test       byte ptr [eax + ecx + 0x28], 0x40
497cce: je         0x497cd8
497cd0: mov        eax, dword ptr [ebp - 8]
497cd3: cmp        byte ptr [eax], 0x1a
497cd6: je         0x497cf4
497cd8: mov        byte ptr [ebx + 0x1c], 1
497cdc: mov        dword ptr [ebx + 0x18], 0x1c
497ce3: mov        byte ptr [ebx + 0x24], 1
497ce7: mov        dword ptr [ebx + 0x20], esi
497cea: jmp        0x497b2d
497cef: sub        eax, dword ptr [ebp - 0x1c]
497cf2: jmp        0x497cf6
497cf4: xor        eax, eax
497cf6: pop        edi
497cf7: pop        esi
497cf8: pop        ebx
497cf9: leave      
497cfa: ret        
497cfb: push       0x14
497cfd: push       0x4d0a38
497d02: call       0x46a620
497d07: mov        edi, dword ptr [ebp + 8]
497d0a: cmp        edi, -2
497d0d: jne        0x497d2d
497d0f: mov        eax, dword ptr [ebp + 0x14]
497d12: mov        byte ptr [eax + 0x24], 1
497d16: and        dword ptr [eax + 0x20], 0
497d1a: mov        byte ptr [eax + 0x1c], 1
497d1e: mov        dword ptr [eax + 0x18], 9
497d25: or         eax, 0xffffffff
497d28: jmp        0x497dee
497d2d: test       edi, edi
497d2f: js         0x497d40
497d31: cmp        edi, dword ptr [0x4d5860]
497d37: jae        0x497d40
497d39: xor        eax, eax
497d3b: inc        eax
497d3c: xor        esi, esi
497d3e: jmp        0x497d44
497d40: xor        esi, esi
497d42: mov        eax, esi
497d44: test       eax, eax
497d46: jne        0x497d6d
497d48: mov        eax, dword ptr [ebp + 0x14]
497d4b: mov        byte ptr [eax + 0x24], 1
497d4f: mov        dword ptr [eax + 0x20], esi
497d52: mov        byte ptr [eax + 0x1c], 1
497d56: mov        dword ptr [eax + 0x18], 9
497d5d: push       eax
497d5e: push       esi
497d5f: push       esi
497d60: push       esi
497d61: push       esi
497d62: push       esi
497d63: call       0x496076
497d68: add        esp, 0x18
497d6b: jmp        0x497d25
497d6d: mov        ecx, edi
497d6f: sar        ecx, 6
497d72: mov        dword ptr [ebp - 0x20], ecx
497d75: mov        eax, edi
497d77: and        eax, 0x3f
497d7a: imul       edx, eax, 0x38
497d7d: mov        dword ptr [ebp - 0x24], edx
497d80: mov        eax, dword ptr [ecx*4 + 0x4d5660]
497d87: test       byte ptr [eax + edx + 0x28], 1
497d8c: je         0x497d48
497d8e: push       edi
497d8f: call       0x4a7f51
497d94: pop        ecx
497d95: or         ebx, 0xffffffff
497d98: mov        dword ptr [ebp - 0x1c], ebx
497d9b: mov        dword ptr [ebp - 4], esi
497d9e: mov        eax, dword ptr [ebp - 0x20]
497da1: mov        eax, dword ptr [eax*4 + 0x4d5660]
497da8: mov        ecx, dword ptr [ebp - 0x24]
497dab: test       byte ptr [ecx + eax + 0x28], 1
497db0: jne        0x497dc9
497db2: mov        eax, dword ptr [ebp + 0x14]
497db5: mov        byte ptr [eax + 0x1c], 1
497db9: mov        dword ptr [eax + 0x18], 9
497dc0: mov        byte ptr [eax + 0x24], 1
497dc4: mov        dword ptr [eax + 0x20], esi
497dc7: jmp        0x497de0
497dc9: push       dword ptr [ebp + 0x14]
497dcc: push       dword ptr [ebp + 0x10]
497dcf: push       dword ptr [ebp + 0xc]
497dd2: push       edi
497dd3: call       0x497adf
497dd8: add        esp, 0x10
497ddb: mov        ebx, eax
497ddd: mov        dword ptr [ebp - 0x1c], ebx
497de0: mov        dword ptr [ebp - 4], 0xfffffffe
497de7: call       0x497e04
497dec: mov        eax, ebx
497dee: mov        ecx, dword ptr [ebp - 0x10]
497df1: mov        dword ptr fs:[0], ecx
497df8: pop        ecx
497df9: pop        edi
497dfa: pop        esi
497dfb: pop        ebx
497dfc: leave      
497dfd: ret        
497dfe: mov        edi, dword ptr [ebp + 8]
497e01: mov        ebx, dword ptr [ebp - 0x1c]
497e04: push       edi
497e05: call       0x4a7f74
497e0a: pop        ecx
497e0b: ret        
497e0c: mov        edi, edi
497e0e: push       ebp
497e0f: mov        ebp, esp
497e11: push       ecx
497e12: push       ebx
497e13: push       esi
497e14: mov        esi, dword ptr [ebp + 8]
497e17: push       edi
497e18: push       esi
497e19: call       0x4a7b0d
497e1e: pop        ecx
497e1f: test       eax, eax
497e21: je         0x497e82
497e23: mov        edi, esi
497e25: and        esi, 0x3f
497e28: sar        edi, 6
497e2b: imul       ebx, esi, 0x38
497e2e: mov        eax, dword ptr [edi*4 + 0x4d5660]
497e35: cmp        byte ptr [eax + ebx + 0x28], 0
497e3a: jge        0x497e82
497e3c: mov        esi, dword ptr [ebp + 0xc]
497e3f: cmp        byte ptr [esi + 0x14], 0
497e43: jne        0x497e4c
497e45: mov        ecx, esi
497e47: call       0x4891e0
497e4c: mov        eax, dword ptr [esi + 0xc]
497e4f: cmp        dword ptr [eax + 0xa8], 0
497e56: jne        0x497e66
497e58: mov        eax, dword ptr [edi*4 + 0x4d5660]
497e5f: cmp        byte ptr [eax + ebx + 0x29], 0
497e64: je         0x497e82
497e66: lea        eax, [ebp - 4]
497e69: push       eax
497e6a: mov        eax, dword ptr [edi*4 + 0x4d5660]
497e71: push       dword ptr [eax + ebx + 0x18]
497e75: call       dword ptr [0x4cbfc0]  ; KERNEL32.dll!GetConsoleMode
497e7b: test       eax, eax
497e7d: setne      al
497e80: jmp        0x497e84
497e82: xor        al, al
497e84: pop        edi
497e85: pop        esi
497e86: pop        ebx
497e87: leave      
497e88: ret        
497e89: mov        edi, edi
497e8b: push       ebp
497e8c: mov        ebp, esp
497e8e: push       -1
497e90: push       0x4afd02
497e95: mov        eax, dword ptr fs:[0]
497e9b: push       eax
497e9c: sub        esp, 0x70
497e9f: mov        eax, dword ptr [0x4d2340]
497ea4: xor        eax, ebp
497ea6: mov        dword ptr [ebp - 0x10], eax
497ea9: push       ebx
497eaa: push       esi
497eab: push       edi
497eac: push       eax
497ead: lea        eax, [ebp - 0xc]
497eb0: mov        dword ptr fs:[0], eax
497eb6: mov        eax, dword ptr [ebp + 0xc]
497eb9: mov        edx, eax
497ebb: mov        esi, dword ptr [ebp + 0x10]
497ebe: and        eax, 0x3f
497ec1: mov        ebx, dword ptr [ebp + 0x18]
497ec4: imul       ecx, eax, 0x38
497ec7: sar        edx, 6
497eca: mov        dword ptr [ebp - 0x64], esi
497ecd: mov        dword ptr [ebp - 0x3c], ebx
497ed0: mov        dword ptr [ebp - 0x44], edx
497ed3: mov        eax, dword ptr [edx*4 + 0x4d5660]
497eda: mov        dword ptr [ebp - 0x4c], ecx
497edd: mov        eax, dword ptr [ecx + eax + 0x18]
497ee1: mov        dword ptr [ebp - 0x68], eax
497ee4: mov        eax, dword ptr [ebp + 0x14]
497ee7: add        eax, esi
497ee9: mov        dword ptr [ebp - 0x50], eax
497eec: call       dword ptr [0x4cbfc4]  ; KERNEL32.dll!GetConsoleOutputCP
497ef2: cmp        byte ptr [ebx + 0x14], 0
497ef6: mov        dword ptr [ebp - 0x70], eax
497ef9: jne        0x497f02
497efb: mov        ecx, ebx
497efd: call       0x4891e0
497f02: mov        eax, dword ptr [ebx + 0xc]
497f05: mov        esi, dword ptr [ebp + 8]
497f08: mov        edi, esi
497f0a: mov        ecx, dword ptr [eax + 8]
497f0d: xor        eax, eax
497f0f: stosd      dword ptr es:[edi], eax
497f10: mov        dword ptr [ebp - 0x74], ecx
497f13: stosd      dword ptr es:[edi], eax
497f14: stosd      dword ptr es:[edi], eax
497f15: mov        eax, dword ptr [ebp - 0x64]
497f18: mov        edx, eax
497f1a: mov        dword ptr [ebp - 0x2c], edx
497f1d: cmp        eax, dword ptr [ebp - 0x50]
497f20: jae        0x498233
497f26: mov        edi, dword ptr [ebp - 0x4c]
497f29: xor        ebx, ebx
497f2b: mov        dword ptr [ebp - 0x54], ebx
497f2e: mov        al, byte ptr [edx]
497f30: mov        byte ptr [ebp - 0x2d], al
497f33: mov        eax, dword ptr [ebp - 0x44]
497f36: mov        dword ptr [ebp - 0x40], ebx
497f39: mov        dword ptr [ebp - 0x34], 1
497f40: cmp        ecx, 0xfde9
497f46: jne        0x49807c
497f4c: mov        eax, dword ptr [eax*4 + 0x4d5660]
497f53: mov        ecx, ebx
497f55: add        eax, 0x2e
497f58: add        eax, edi
497f5a: mov        dword ptr [ebp - 0x54], eax
497f5d: cmp        byte ptr [eax], 0
497f60: je         0x497f69
497f62: inc        ecx
497f63: inc        eax
497f64: cmp        ecx, 5
497f67: jl         0x497f5d
497f69: mov        edi, dword ptr [ebp - 0x50]
497f6c: sub        edi, edx
497f6e: mov        dword ptr [ebp - 0x34], ecx
497f71: test       ecx, ecx
497f73: jle        0x49801f
497f79: mov        eax, dword ptr [ebp - 0x54]
497f7c: movzx      eax, byte ptr [eax]
497f7f: movsx      eax, byte ptr [eax + 0x4d2500]
497f86: inc        eax
497f87: mov        dword ptr [ebp - 0x38], eax
497f8a: sub        eax, ecx
497f8c: mov        dword ptr [ebp - 0x48], eax
497f8f: cmp        eax, edi
497f91: jg         0x4981bc
497f97: mov        edi, ebx
497f99: mov        ebx, dword ptr [ebp - 0x54]
497f9c: mov        al, byte ptr [ebx]
497f9e: mov        byte ptr [ebp + edi - 0x18], al
497fa2: inc        edi
497fa3: inc        ebx
497fa4: cmp        edi, ecx
497fa6: jl         0x497f9c
497fa8: mov        esi, dword ptr [ebp - 0x48]
497fab: xor        ebx, ebx
497fad: test       esi, esi
497faf: jle        0x497fc4
497fb1: push       esi
497fb2: lea        eax, [ebp - 0x18]
497fb5: add        eax, ecx
497fb7: push       edx
497fb8: push       eax
497fb9: call       0x485720
497fbe: mov        ecx, dword ptr [ebp - 0x34]
497fc1: add        esp, 0xc
497fc4: mov        edi, dword ptr [ebp - 0x4c]
497fc7: mov        edx, ebx
497fc9: mov        esi, dword ptr [ebp - 0x44]
497fcc: mov        eax, dword ptr [esi*4 + 0x4d5660]
497fd3: add        eax, edi
497fd5: mov        byte ptr [eax + edx + 0x2e], bl
497fd9: inc        edx
497fda: cmp        edx, ecx
497fdc: jl         0x497fcc
497fde: push       dword ptr [ebp - 0x3c]
497fe1: mov        esi, dword ptr [ebp + 8]
497fe4: lea        eax, [ebp - 0x18]
497fe7: mov        dword ptr [ebp - 0x6c], eax
497fea: lea        ecx, [ebp - 0x7c]
497fed: xor        eax, eax
497fef: xorps      xmm0, xmm0
497ff2: cmp        dword ptr [ebp - 0x38], 4
497ff6: push       ecx
497ff7: sete       al
497ffa: movlpd     qword ptr [ebp - 0x7c], xmm0
497fff: inc        eax
498000: push       eax
498001: mov        dword ptr [ebp - 0x34], eax
498004: lea        eax, [ebp - 0x6c]
... (200 more instructions in this function)
```

## Function #45 @ `0x4a4160` — 690 insns, 1782 B

```asm
4a4160: mov        edi, edi
4a4162: push       ebp
4a4163: mov        ebp, esp
4a4165: push       ebx
4a4166: push       esi
4a4167: push       edi
4a4168: mov        edi, dword ptr [ebp + 8]
4a416b: mov        esi, edi
4a416d: movzx      eax, word ptr [edi]
4a4170: test       ax, ax
4a4173: je         0x4a419c
4a4175: mov        ebx, dword ptr [ebp + 0xc]
4a4178: mov        ecx, eax
4a417a: nop        word ptr [eax + eax]
4a4180: push       ecx
4a4181: push       ebx
4a4182: call       0x4862db
4a4187: add        esp, 8
4a418a: test       eax, eax
4a418c: jne        0x4a419c
4a418e: movzx      eax, word ptr [esi + 2]
4a4192: add        esi, 2
4a4195: mov        ecx, eax
4a4197: test       ax, ax
4a419a: jne        0x4a4180
4a419c: sub        esi, edi
4a419e: sar        esi, 1
4a41a0: pop        edi
4a41a1: mov        eax, esi
4a41a3: pop        esi
4a41a4: pop        ebx
4a41a5: pop        ebp
4a41a6: ret        
4a41a7: mov        edi, edi
4a41a9: push       ebp
4a41aa: mov        ebp, esp
4a41ac: mov        eax, dword ptr [ebp + 8]
4a41af: lock inc   dword ptr [eax + 0xc]
4a41b3: mov        ecx, dword ptr [eax + 0x7c]
4a41b6: test       ecx, ecx
4a41b8: je         0x4a41bd
4a41ba: lock inc   dword ptr [ecx]
4a41bd: mov        ecx, dword ptr [eax + 0x84]
4a41c3: test       ecx, ecx
4a41c5: je         0x4a41ca
4a41c7: lock inc   dword ptr [ecx]
4a41ca: mov        ecx, dword ptr [eax + 0x80]
4a41d0: test       ecx, ecx
4a41d2: je         0x4a41d7
4a41d4: lock inc   dword ptr [ecx]
4a41d7: mov        ecx, dword ptr [eax + 0x8c]
4a41dd: test       ecx, ecx
4a41df: je         0x4a41e4
4a41e1: lock inc   dword ptr [ecx]
4a41e4: push       esi
4a41e5: push       6
4a41e7: lea        ecx, [eax + 0x28]
4a41ea: pop        esi
4a41eb: cmp        dword ptr [ecx - 8], 0x4d2748
4a41f2: je         0x4a41fd
4a41f4: mov        edx, dword ptr [ecx]
4a41f6: test       edx, edx
4a41f8: je         0x4a41fd
4a41fa: lock inc   dword ptr [edx]
4a41fd: cmp        dword ptr [ecx - 0xc], 0
4a4201: je         0x4a420d
4a4203: mov        edx, dword ptr [ecx - 4]
4a4206: test       edx, edx
4a4208: je         0x4a420d
4a420a: lock inc   dword ptr [edx]
4a420d: add        ecx, 0x10
4a4210: sub        esi, 1
4a4213: jne        0x4a41eb
4a4215: pop        esi
4a4216: push       dword ptr [eax + 0x9c]
4a421c: call       0x4a43ed
4a4221: pop        ecx
4a4222: pop        ebp
4a4223: ret        
4a4224: mov        edi, edi
4a4226: push       ebp
4a4227: mov        ebp, esp
4a4229: mov        eax, dword ptr [ebp + 8]
4a422c: test       eax, eax
4a422e: je         0x4a42a3
4a4230: lock dec   dword ptr [eax + 0xc]
4a4234: mov        ecx, dword ptr [eax + 0x7c]
4a4237: test       ecx, ecx
4a4239: je         0x4a423e
4a423b: lock dec   dword ptr [ecx]
4a423e: mov        ecx, dword ptr [eax + 0x84]
4a4244: test       ecx, ecx
4a4246: je         0x4a424b
4a4248: lock dec   dword ptr [ecx]
4a424b: mov        ecx, dword ptr [eax + 0x80]
4a4251: test       ecx, ecx
4a4253: je         0x4a4258
4a4255: lock dec   dword ptr [ecx]
4a4258: mov        ecx, dword ptr [eax + 0x8c]
4a425e: test       ecx, ecx
4a4260: je         0x4a4265
4a4262: lock dec   dword ptr [ecx]
4a4265: push       esi
4a4266: push       6
4a4268: lea        ecx, [eax + 0x28]
4a426b: pop        esi
4a426c: cmp        dword ptr [ecx - 8], 0x4d2748
4a4273: je         0x4a427e
4a4275: mov        edx, dword ptr [ecx]
4a4277: test       edx, edx
4a4279: je         0x4a427e
4a427b: lock dec   dword ptr [edx]
4a427e: cmp        dword ptr [ecx - 0xc], 0
4a4282: je         0x4a428e
4a4284: mov        edx, dword ptr [ecx - 4]
4a4287: test       edx, edx
4a4289: je         0x4a428e
4a428b: lock dec   dword ptr [edx]
4a428e: add        ecx, 0x10
4a4291: sub        esi, 1
4a4294: jne        0x4a426c
4a4296: pop        esi
4a4297: push       dword ptr [eax + 0x9c]
4a429d: call       0x4a4416
4a42a2: pop        ecx
4a42a3: pop        ebp
4a42a4: ret        
4a42a5: mov        edi, edi
4a42a7: push       ebp
4a42a8: mov        ebp, esp
4a42aa: push       ecx
4a42ab: push       esi
4a42ac: mov        esi, dword ptr [ebp + 8]
4a42af: mov        eax, dword ptr [esi + 0x88]
4a42b5: test       eax, eax
4a42b7: je         0x4a4325
4a42b9: cmp        eax, 0x4d2608
4a42be: je         0x4a4325
4a42c0: mov        eax, dword ptr [esi + 0x7c]
4a42c3: test       eax, eax
4a42c5: je         0x4a4325
4a42c7: cmp        dword ptr [eax], 0
4a42ca: jne        0x4a4325
4a42cc: mov        eax, dword ptr [esi + 0x84]
4a42d2: test       eax, eax
4a42d4: je         0x4a42ee
4a42d6: cmp        dword ptr [eax], 0
4a42d9: jne        0x4a42ee
4a42db: push       eax
4a42dc: call       0x49ec90
4a42e1: push       dword ptr [esi + 0x88]
4a42e7: call       0x4a37f1
4a42ec: pop        ecx
4a42ed: pop        ecx
4a42ee: mov        eax, dword ptr [esi + 0x80]
4a42f4: test       eax, eax
4a42f6: je         0x4a4310
4a42f8: cmp        dword ptr [eax], 0
4a42fb: jne        0x4a4310
4a42fd: push       eax
4a42fe: call       0x49ec90
4a4303: push       dword ptr [esi + 0x88]
4a4309: call       0x4a3b0d
4a430e: pop        ecx
4a430f: pop        ecx
4a4310: push       dword ptr [esi + 0x7c]
4a4313: call       0x49ec90
4a4318: push       dword ptr [esi + 0x88]
4a431e: call       0x49ec90
4a4323: pop        ecx
4a4324: pop        ecx
4a4325: mov        eax, dword ptr [esi + 0x8c]
4a432b: push       ebx
4a432c: push       edi
4a432d: test       eax, eax
4a432f: je         0x4a4376
4a4331: cmp        dword ptr [eax], 0
4a4334: jne        0x4a4376
4a4336: mov        eax, dword ptr [esi + 0x90]
4a433c: sub        eax, 0xfe
4a4341: push       eax
4a4342: call       0x49ec90
4a4347: mov        eax, dword ptr [esi + 0x94]
4a434d: mov        edi, 0x80
4a4352: sub        eax, edi
4a4354: push       eax
4a4355: call       0x49ec90
4a435a: mov        eax, dword ptr [esi + 0x98]
4a4360: sub        eax, edi
4a4362: push       eax
4a4363: call       0x49ec90
4a4368: push       dword ptr [esi + 0x8c]
4a436e: call       0x49ec90
4a4373: add        esp, 0x10
4a4376: push       dword ptr [esi + 0x9c]
4a437c: call       0x4a443f
4a4381: pop        ecx
4a4382: push       6
4a4384: pop        eax
4a4385: lea        ebx, [esi + 0xa0]
4a438b: mov        dword ptr [ebp - 4], eax
4a438e: lea        edi, [esi + 0x28]
4a4391: cmp        dword ptr [edi - 8], 0x4d2748
4a4398: je         0x4a43b7
4a439a: mov        eax, dword ptr [edi]
4a439c: test       eax, eax
4a439e: je         0x4a43b4
4a43a0: cmp        dword ptr [eax], 0
4a43a3: jne        0x4a43b4
4a43a5: push       eax
4a43a6: call       0x49ec90
4a43ab: push       dword ptr [ebx]
4a43ad: call       0x49ec90
4a43b2: pop        ecx
4a43b3: pop        ecx
4a43b4: mov        eax, dword ptr [ebp - 4]
4a43b7: cmp        dword ptr [edi - 0xc], 0
4a43bb: je         0x4a43d3
4a43bd: mov        eax, dword ptr [edi - 4]
4a43c0: test       eax, eax
4a43c2: je         0x4a43d0
4a43c4: cmp        dword ptr [eax], 0
4a43c7: jne        0x4a43d0
4a43c9: push       eax
4a43ca: call       0x49ec90
4a43cf: pop        ecx
4a43d0: mov        eax, dword ptr [ebp - 4]
4a43d3: add        ebx, 4
4a43d6: add        edi, 0x10
4a43d9: sub        eax, 1
4a43dc: mov        dword ptr [ebp - 4], eax
4a43df: jne        0x4a4391
4a43e1: pop        edi
4a43e2: pop        ebx
4a43e3: push       esi
4a43e4: call       0x49ec90
4a43e9: pop        ecx
4a43ea: pop        esi
4a43eb: leave      
4a43ec: ret        
4a43ed: mov        edi, edi
4a43ef: push       ebp
4a43f0: mov        ebp, esp
4a43f2: mov        ecx, dword ptr [ebp + 8]
4a43f5: test       ecx, ecx
4a43f7: je         0x4a440f
4a43f9: cmp        ecx, 0x4b82a0
4a43ff: je         0x4a440f
4a4401: xor        eax, eax
4a4403: inc        eax
4a4404: lock xadd  dword ptr [ecx + 0xb0], eax
4a440c: inc        eax
4a440d: pop        ebp
4a440e: ret        
4a440f: mov        eax, 0x7fffffff
4a4414: pop        ebp
4a4415: ret        
4a4416: mov        edi, edi
4a4418: push       ebp
4a4419: mov        ebp, esp
4a441b: mov        ecx, dword ptr [ebp + 8]
4a441e: test       ecx, ecx
4a4420: je         0x4a4438
4a4422: cmp        ecx, 0x4b82a0
4a4428: je         0x4a4438
4a442a: or         eax, 0xffffffff
4a442d: lock xadd  dword ptr [ecx + 0xb0], eax
4a4435: dec        eax
4a4436: pop        ebp
4a4437: ret        
4a4438: mov        eax, 0x7fffffff
4a443d: pop        ebp
4a443e: ret        
4a443f: mov        edi, edi
4a4441: push       ebp
4a4442: mov        ebp, esp
4a4444: push       esi
4a4445: mov        esi, dword ptr [ebp + 8]
4a4448: test       esi, esi
4a444a: je         0x4a446d
4a444c: cmp        esi, 0x4b82a0
4a4452: je         0x4a446d
4a4454: mov        eax, dword ptr [esi + 0xb0]
4a445a: nop        
4a445b: test       eax, eax
4a445d: jne        0x4a446d
4a445f: push       esi
4a4460: call       0x4a3bfb
4a4465: push       esi
4a4466: call       0x49ec90
4a446b: pop        ecx
4a446c: pop        ecx
4a446d: pop        esi
4a446e: pop        ebp
4a446f: ret        
4a4470: push       0xc
4a4472: push       0x4d0f98
4a4477: call       0x46a620
4a447c: and        dword ptr [ebp - 0x1c], 0
4a4480: call       0x49ef4a
4a4485: lea        edi, [eax + 0x4c]
4a4488: mov        ecx, dword ptr [0x4d2e50]
4a448e: test       dword ptr [eax + 0x350], ecx
4a4494: je         0x4a449c
4a4496: mov        esi, dword ptr [edi]
4a4498: test       esi, esi
4a449a: jne        0x4a44d9
4a449c: push       4
4a449e: call       0x4961e1
4a44a3: pop        ecx
4a44a4: and        dword ptr [ebp - 4], 0
4a44a8: push       dword ptr [0x4d5520]
4a44ae: push       edi
4a44af: call       0x4a44f1
4a44b4: pop        ecx
4a44b5: pop        ecx
4a44b6: mov        esi, eax
4a44b8: mov        dword ptr [ebp - 0x1c], esi
4a44bb: mov        dword ptr [ebp - 4], 0xfffffffe
4a44c2: call       0x4a44d0
4a44c7: test       esi, esi
4a44c9: je         0x4a44eb
4a44cb: jmp        0x4a44d9
4a44cd: mov        esi, dword ptr [ebp - 0x1c]
4a44d0: push       4
4a44d2: call       0x4961f8
4a44d7: pop        ecx
4a44d8: ret        
4a44d9: mov        eax, esi
4a44db: mov        ecx, dword ptr [ebp - 0x10]
4a44de: mov        dword ptr fs:[0], ecx
4a44e5: pop        ecx
4a44e6: pop        edi
4a44e7: pop        esi
4a44e8: pop        ebx
4a44e9: leave      
4a44ea: ret        
4a44eb: call       0x49914e
4a44f0: int3       
4a44f1: mov        edi, edi
4a44f3: push       ebp
4a44f4: mov        ebp, esp
4a44f6: push       esi
4a44f7: mov        esi, dword ptr [ebp + 0xc]
4a44fa: push       edi
4a44fb: test       esi, esi
4a44fd: je         0x4a453b
4a44ff: mov        eax, dword ptr [ebp + 8]
4a4502: test       eax, eax
4a4504: je         0x4a453b
4a4506: mov        edi, dword ptr [eax]
4a4508: cmp        edi, esi
4a450a: jne        0x4a4510
4a450c: mov        eax, esi
4a450e: jmp        0x4a453d
4a4510: push       esi
4a4511: mov        dword ptr [eax], esi
4a4513: call       0x4a41a7
4a4518: pop        ecx
4a4519: test       edi, edi
4a451b: je         0x4a450c
4a451d: push       edi
4a451e: call       0x4a4224
4a4523: cmp        dword ptr [edi + 0xc], 0
4a4527: pop        ecx
4a4528: jne        0x4a450c
4a452a: cmp        edi, 0x4d2688
4a4530: je         0x4a450c
4a4532: push       edi
4a4533: call       0x4a42a5
4a4538: pop        ecx
4a4539: jmp        0x4a450c
4a453b: xor        eax, eax
4a453d: pop        edi
4a453e: pop        esi
4a453f: pop        ebp
4a4540: ret        
4a4541: mov        edi, edi
4a4543: push       ebp
4a4544: mov        ebp, esp
4a4546: push       ecx
4a4547: push       ecx
4a4548: push       ebx
4a4549: push       esi
4a454a: push       edi
4a454b: call       0x49ef4a
4a4550: mov        esi, dword ptr [ebp + 8]
4a4553: mov        ebx, eax
4a4555: xor        ecx, ecx
4a4557: xor        edx, edx
4a4559: mov        dword ptr [ebp - 8], edx
4a455c: lea        eax, [ebx + 0x2a0]
4a4562: mov        dword ptr [ebx + 0x58], edx
4a4565: mov        word ptr [eax], cx
4a4568: lea        edi, [ebx + 0x50]
4a456b: mov        dword ptr [ebp - 4], eax
4a456e: lea        ecx, [ebx + 0x54]
4a4571: lea        eax, [esi + 0x80]
4a4577: mov        dword ptr [edi], esi
4a4579: mov        dword ptr [ecx], eax
4a457b: cmp        word ptr [eax], dx
4a457e: je         0x4a4595
4a4580: push       ecx
4a4581: push       0x16
4a4583: push       0x4b8830
4a4588: call       0x4a4750
4a458d: add        esp, 0xc
4a4590: lea        ecx, [ebx + 0x54]
4a4593: xor        edx, edx
4a4595: mov        eax, dword ptr [edi]
4a4597: push       edi
4a4598: cmp        word ptr [eax], dx
4a459b: je         0x4a45e5
4a459d: mov        eax, dword ptr [ecx]
4a459f: cmp        word ptr [eax], dx
4a45a2: je         0x4a45ab
4a45a4: call       0x4a47bd
4a45a9: jmp        0x4a45b0
4a45ab: call       0x4a4b40
4a45b0: xor        eax, eax
4a45b2: pop        ecx
4a45b3: cmp        dword ptr [ebx + 0x58], eax
4a45b6: jne        0x4a45f6
4a45b8: push       edi
4a45b9: push       0x40
4a45bb: push       0x4b8520
4a45c0: call       0x4a4750
4a45c5: add        esp, 0xc
4a45c8: test       eax, eax
4a45ca: je         0x4a45eb
4a45cc: mov        eax, dword ptr [ebx + 0x54]
4a45cf: xor        ecx, ecx
4a45d1: push       edi
4a45d2: cmp        word ptr [eax], cx
4a45d5: je         0x4a45de
4a45d7: call       0x4a47bd
4a45dc: jmp        0x4a45ea
4a45de: call       0x4a4b40
4a45e3: jmp        0x4a45ea
4a45e5: call       0x4a4c5a
4a45ea: pop        ecx
4a45eb: xor        eax, eax
4a45ed: cmp        dword ptr [ebx + 0x58], eax
4a45f0: je         0x4a473c
4a45f6: test       esi, esi
4a45f8: je         0x4a4612
4a45fa: xor        ebx, ebx
4a45fc: cmp        word ptr [esi], bx
4a45ff: jne        0x4a4612
4a4601: cmp        word ptr [esi + 0x100], bx
4a4608: jne        0x4a4612
4a460a: call       dword ptr [0x4cbfb0]  ; KERNEL32.dll!GetACP
4a4610: jmp        0x4a4627
4a4612: lea        eax, [esi + 0x100]
4a4618: neg        esi
4a461a: push       edi
4a461b: sbb        esi, esi
4a461d: and        esi, eax
4a461f: push       esi
4a4620: call       0x4a4ce1
4a4625: pop        ecx
4a4626: pop        ecx
4a4627: mov        esi, eax
4a4629: test       esi, esi
4a462b: je         0x4a473c
4a4631: cmp        esi, 0xfde8
4a4637: je         0x4a473c
4a463d: movzx      eax, si
4a4640: push       eax
4a4641: call       dword ptr [0x4cc088]  ; KERNEL32.dll!IsValidCodePage
4a4647: test       eax, eax
4a4649: je         0x4a473c
4a464f: mov        eax, dword ptr [ebp + 0xc]
4a4652: test       eax, eax
4a4654: je         0x4a4658
4a4656: mov        dword ptr [eax], esi
4a4658: mov        edi, dword ptr [ebp + 0x10]
4a465b: test       edi, edi
4a465d: je         0x4a4727
4a4663: mov        ecx, dword ptr [ebp - 4]
4a4666: lea        ebx, [edi + 0x120]
4a466c: xor        eax, eax
4a466e: mov        word ptr [ebx], ax
4a4671: lea        edx, [ecx + 2]
4a4674: mov        ax, word ptr [ecx]
4a4677: add        ecx, 2
4a467a: cmp        ax, word ptr [ebp - 8]
4a467e: jne        0x4a4674
4a4680: sub        ecx, edx
4a4682: sar        ecx, 1
4a4684: lea        eax, [ecx + 1]
4a4687: push       eax
4a4688: push       dword ptr [ebp - 4]
4a468b: push       0x55
4a468d: push       ebx
4a468e: call       0x49d8f0
4a4693: add        esp, 0x10
4a4696: test       eax, eax
4a4698: jne        0x4a4743
4a469e: push       0x40
... (190 more instructions in this function)
```

## Function #46 @ `0x4a3490` — 686 insns, 1766 B

```asm
4a3490: mov        edi, edi
4a3492: push       ebp
4a3493: mov        ebp, esp
4a3495: sub        esp, 0x10
4a3498: push       ebx
4a3499: push       esi
4a349a: mov        esi, dword ptr [ebp + 8]
4a349d: push       edi
4a349e: xor        edi, edi
4a34a0: mov        dword ptr [ebp - 0x10], esi
4a34a3: mov        dword ptr [ebp - 4], edi
4a34a6: mov        dword ptr [ebp - 0xc], edi
4a34a9: cmp        dword ptr [esi + 0xac], edi
4a34af: jne        0x4a34cf
4a34b1: cmp        dword ptr [esi + 0xb0], edi
4a34b7: jne        0x4a34cf
4a34b9: mov        dword ptr [ebp - 4], edi
4a34bc: mov        ebx, 0x4d2608
4a34c1: mov        dword ptr [ebp - 8], edi
4a34c4: lea        edi, [esi + 0x88]
4a34ca: jmp        0x4a37ab
4a34cf: push       0x50
4a34d1: push       1
4a34d3: call       0x4a08f0
4a34d8: push       edi
4a34d9: mov        ebx, eax
4a34db: call       0x49ec90
4a34e0: add        esp, 0xc
4a34e3: test       ebx, ebx
4a34e5: jne        0x4a34ef
4a34e7: xor        eax, eax
4a34e9: inc        eax
4a34ea: jmp        0x4a37ec
4a34ef: push       4
4a34f1: push       1
4a34f3: call       0x4a08f0
4a34f8: mov        edi, eax
4a34fa: push       0
4a34fc: mov        dword ptr [ebp - 8], edi
4a34ff: call       0x49ec90
4a3504: add        esp, 0xc
4a3507: test       edi, edi
4a3509: jne        0x4a3514
4a350b: push       ebx
4a350c: call       0x49ec90
4a3511: pop        ecx
4a3512: jmp        0x4a34e7
4a3514: cmp        dword ptr [esi + 0xac], 0
4a351b: je         0x4a375f
4a3521: push       4
4a3523: push       1
4a3525: call       0x4a08f0
4a352a: mov        edi, eax
4a352c: push       0
4a352e: mov        dword ptr [ebp - 4], edi
4a3531: call       0x49ec90
4a3536: add        esp, 0xc
4a3539: test       edi, edi
4a353b: jne        0x4a354f
4a353d: push       ebx
4a353e: call       0x49ec90
4a3543: mov        eax, dword ptr [ebp - 8]
4a3546: push       eax
4a3547: call       0x49ec90
4a354c: pop        ecx
4a354d: jmp        0x4a3511
4a354f: mov        edi, dword ptr [esi + 0xac]
4a3555: lea        eax, [ebx + 0xc]
4a3558: push       eax
4a3559: push       0x15
4a355b: push       edi
4a355c: lea        eax, [ebp - 0x10]
4a355f: push       1
4a3561: push       eax
4a3562: call       0x4a0950
4a3567: lea        ecx, [ebx + 0x10]
4a356a: mov        esi, eax
4a356c: push       ecx
4a356d: push       0x14
4a356f: push       edi
4a3570: lea        eax, [ebp - 0x10]
4a3573: push       1
4a3575: push       eax
4a3576: call       0x4a0950
4a357b: or         esi, eax
4a357d: lea        eax, [ebx + 0x14]
4a3580: push       eax
4a3581: push       0x16
4a3583: push       edi
4a3584: lea        eax, [ebp - 0x10]
4a3587: push       1
4a3589: push       eax
4a358a: call       0x4a0950
4a358f: or         esi, eax
4a3591: lea        eax, [ebx + 0x18]
4a3594: push       eax
4a3595: push       0x17
4a3597: push       edi
4a3598: lea        eax, [ebp - 0x10]
4a359b: push       1
4a359d: push       eax
4a359e: call       0x4a0950
4a35a3: add        esp, 0x50
4a35a6: or         esi, eax
4a35a8: lea        eax, [ebx + 0x1c]
4a35ab: push       eax
4a35ac: push       0x18
4a35ae: push       edi
4a35af: lea        eax, [ebp - 0x10]
4a35b2: push       1
4a35b4: push       eax
4a35b5: call       0x4a0950
4a35ba: or         esi, eax
4a35bc: lea        eax, [ebx + 0x20]
4a35bf: push       eax
4a35c0: push       0x50
4a35c2: push       edi
4a35c3: lea        eax, [ebp - 0x10]
4a35c6: push       1
4a35c8: push       eax
4a35c9: call       0x4a0950
4a35ce: or         esi, eax
4a35d0: lea        eax, [ebx + 0x24]
4a35d3: push       eax
4a35d4: push       0x51
4a35d6: push       edi
4a35d7: lea        eax, [ebp - 0x10]
4a35da: push       1
4a35dc: push       eax
4a35dd: call       0x4a0950
4a35e2: or         esi, eax
4a35e4: lea        eax, [ebx + 0x28]
4a35e7: push       eax
4a35e8: push       0x1a
4a35ea: push       edi
4a35eb: lea        eax, [ebp - 0x10]
4a35ee: push       0
4a35f0: push       eax
4a35f1: call       0x4a0950
4a35f6: add        esp, 0x50
4a35f9: or         esi, eax
4a35fb: lea        eax, [ebx + 0x29]
4a35fe: push       eax
4a35ff: push       0x19
4a3601: push       edi
4a3602: push       0
4a3604: lea        eax, [ebp - 0x10]
4a3607: push       eax
4a3608: call       0x4a0950
4a360d: or         esi, eax
4a360f: lea        eax, [ebx + 0x2a]
4a3612: push       eax
4a3613: push       0x54
4a3615: push       edi
4a3616: lea        eax, [ebp - 0x10]
4a3619: push       0
4a361b: push       eax
4a361c: call       0x4a0950
4a3621: or         esi, eax
4a3623: lea        eax, [ebx + 0x2b]
4a3626: push       eax
4a3627: push       0x55
4a3629: push       edi
4a362a: lea        eax, [ebp - 0x10]
4a362d: push       0
4a362f: push       eax
4a3630: call       0x4a0950
4a3635: or         esi, eax
4a3637: lea        eax, [ebx + 0x2c]
4a363a: push       eax
4a363b: push       0x56
4a363d: push       edi
4a363e: lea        eax, [ebp - 0x10]
4a3641: push       0
4a3643: push       eax
4a3644: call       0x4a0950
4a3649: add        esp, 0x50
4a364c: or         esi, eax
4a364e: lea        eax, [ebx + 0x2d]
4a3651: push       eax
4a3652: push       0x57
4a3654: push       edi
4a3655: lea        eax, [ebp - 0x10]
4a3658: push       0
4a365a: push       eax
4a365b: call       0x4a0950
4a3660: or         esi, eax
4a3662: lea        eax, [ebx + 0x2e]
4a3665: push       eax
4a3666: push       0x52
4a3668: push       edi
4a3669: lea        eax, [ebp - 0x10]
4a366c: push       0
4a366e: push       eax
4a366f: call       0x4a0950
4a3674: or         esi, eax
4a3676: lea        eax, [ebx + 0x2f]
4a3679: push       eax
4a367a: push       0x53
4a367c: push       edi
4a367d: lea        eax, [ebp - 0x10]
4a3680: push       0
4a3682: push       eax
4a3683: call       0x4a0950
4a3688: or         esi, eax
4a368a: lea        eax, [ebx + 0x38]
4a368d: push       eax
4a368e: push       0x15
4a3690: push       edi
4a3691: lea        eax, [ebp - 0x10]
4a3694: push       2
4a3696: push       eax
4a3697: call       0x4a0950
4a369c: add        esp, 0x50
4a369f: or         esi, eax
4a36a1: lea        eax, [ebx + 0x3c]
4a36a4: push       eax
4a36a5: push       0x14
4a36a7: push       edi
4a36a8: lea        eax, [ebp - 0x10]
4a36ab: push       2
4a36ad: push       eax
4a36ae: call       0x4a0950
4a36b3: or         esi, eax
4a36b5: lea        eax, [ebx + 0x40]
4a36b8: push       eax
4a36b9: push       0x16
4a36bb: push       edi
4a36bc: lea        eax, [ebp - 0x10]
4a36bf: push       2
4a36c1: push       eax
4a36c2: call       0x4a0950
4a36c7: or         esi, eax
4a36c9: lea        eax, [ebx + 0x44]
4a36cc: push       eax
4a36cd: push       0x17
4a36cf: push       edi
4a36d0: lea        eax, [ebp - 0x10]
4a36d3: push       2
4a36d5: push       eax
4a36d6: call       0x4a0950
4a36db: or         esi, eax
4a36dd: lea        eax, [ebx + 0x48]
4a36e0: push       eax
4a36e1: push       0x50
4a36e3: push       edi
4a36e4: lea        eax, [ebp - 0x10]
4a36e7: push       2
4a36e9: push       eax
4a36ea: call       0x4a0950
4a36ef: add        esp, 0x50
4a36f2: or         esi, eax
4a36f4: lea        eax, [ebx + 0x4c]
4a36f7: push       eax
4a36f8: push       0x51
4a36fa: push       edi
4a36fb: lea        eax, [ebp - 0x10]
4a36fe: push       2
4a3700: push       eax
4a3701: call       0x4a0950
4a3706: add        esp, 0x14
4a3709: or         eax, esi
4a370b: je         0x4a3733
4a370d: push       ebx
4a370e: call       0x4a37f1
4a3713: push       ebx
4a3714: call       0x49ec90
4a3719: mov        eax, dword ptr [ebp - 8]
4a371c: push       eax
4a371d: call       0x49ec90
4a3722: mov        eax, dword ptr [ebp - 4]
4a3725: push       eax
4a3726: call       0x49ec90
4a372b: add        esp, 0x10
4a372e: jmp        0x4a34e7
4a3733: mov        edx, dword ptr [ebx + 0x1c]
4a3736: jmp        0x4a3743
4a3738: lea        ecx, [eax - 0x30]
4a373b: cmp        cl, 9
4a373e: ja         0x4a374b
4a3740: mov        byte ptr [edx], cl
4a3742: inc        edx
4a3743: mov        al, byte ptr [edx]
4a3745: test       al, al
4a3747: jne        0x4a3738
4a3749: jmp        0x4a376b
4a374b: cmp        al, 0x3b
4a374d: jne        0x4a3742
4a374f: mov        esi, edx
4a3751: mov        cl, byte ptr [esi + 1]
4a3754: mov        byte ptr [esi], cl
4a3756: lea        esi, [esi + 1]
4a3759: test       cl, cl
4a375b: jne        0x4a3751
4a375d: jmp        0x4a3743
4a375f: push       0x14
4a3761: pop        ecx
4a3762: mov        esi, 0x4d2608
4a3767: mov        edi, ebx
4a3769: rep movsd  dword ptr es:[edi], dword ptr [esi]
4a376b: mov        esi, dword ptr [ebp + 8]
4a376e: xor        ecx, ecx
4a3770: inc        ecx
4a3771: lea        edi, [esi + 0x88]
4a3777: mov        eax, dword ptr [edi]
4a3779: mov        eax, dword ptr [eax]
4a377b: mov        dword ptr [ebx], eax
4a377d: mov        eax, dword ptr [edi]
4a377f: mov        eax, dword ptr [eax + 4]
4a3782: mov        dword ptr [ebx + 4], eax
4a3785: mov        eax, dword ptr [edi]
4a3787: mov        eax, dword ptr [eax + 8]
4a378a: mov        dword ptr [ebx + 8], eax
4a378d: mov        eax, dword ptr [edi]
4a378f: mov        eax, dword ptr [eax + 0x30]
4a3792: mov        dword ptr [ebx + 0x30], eax
4a3795: mov        eax, dword ptr [edi]
4a3797: mov        eax, dword ptr [eax + 0x34]
4a379a: mov        dword ptr [ebx + 0x34], eax
4a379d: mov        eax, dword ptr [ebp - 8]
4a37a0: mov        dword ptr [eax], ecx
4a37a2: mov        eax, dword ptr [ebp - 4]
4a37a5: test       eax, eax
4a37a7: je         0x4a37ab
4a37a9: mov        dword ptr [eax], ecx
4a37ab: mov        eax, dword ptr [esi + 0x84]
4a37b1: test       eax, eax
4a37b3: je         0x4a37b8
4a37b5: lock dec   dword ptr [eax]
4a37b8: mov        ecx, dword ptr [esi + 0x7c]
4a37bb: test       ecx, ecx
4a37bd: je         0x4a37d9
4a37bf: or         eax, 0xffffffff
4a37c2: lock xadd  dword ptr [ecx], eax
4a37c6: jne        0x4a37d9
4a37c8: push       dword ptr [edi]
4a37ca: call       0x49ec90
4a37cf: push       dword ptr [esi + 0x7c]
4a37d2: call       0x49ec90
4a37d7: pop        ecx
4a37d8: pop        ecx
4a37d9: mov        eax, dword ptr [ebp - 4]
4a37dc: mov        dword ptr [esi + 0x84], eax
4a37e2: mov        eax, dword ptr [ebp - 8]
4a37e5: mov        dword ptr [esi + 0x7c], eax
4a37e8: xor        eax, eax
4a37ea: mov        dword ptr [edi], ebx
4a37ec: pop        edi
4a37ed: pop        esi
4a37ee: pop        ebx
4a37ef: leave      
4a37f0: ret        
4a37f1: mov        edi, edi
4a37f3: push       ebp
4a37f4: mov        ebp, esp
4a37f6: push       esi
4a37f7: mov        esi, dword ptr [ebp + 8]
4a37fa: test       esi, esi
4a37fc: je         0x4a38ec
4a3802: mov        eax, dword ptr [esi + 0xc]
4a3805: cmp        eax, dword ptr [0x4d2614]
4a380b: je         0x4a3814
4a380d: push       eax
4a380e: call       0x49ec90
4a3813: pop        ecx
4a3814: mov        eax, dword ptr [esi + 0x10]
4a3817: cmp        eax, dword ptr [0x4d2618]
4a381d: je         0x4a3826
4a381f: push       eax
4a3820: call       0x49ec90
4a3825: pop        ecx
4a3826: mov        eax, dword ptr [esi + 0x14]
4a3829: cmp        eax, dword ptr [0x4d261c]
4a382f: je         0x4a3838
4a3831: push       eax
4a3832: call       0x49ec90
4a3837: pop        ecx
4a3838: mov        eax, dword ptr [esi + 0x18]
4a383b: cmp        eax, dword ptr [0x4d2620]
4a3841: je         0x4a384a
4a3843: push       eax
4a3844: call       0x49ec90
4a3849: pop        ecx
4a384a: mov        eax, dword ptr [esi + 0x1c]
4a384d: cmp        eax, dword ptr [0x4d2624]
4a3853: je         0x4a385c
4a3855: push       eax
4a3856: call       0x49ec90
4a385b: pop        ecx
4a385c: mov        eax, dword ptr [esi + 0x20]
4a385f: cmp        eax, dword ptr [0x4d2628]
4a3865: je         0x4a386e
4a3867: push       eax
4a3868: call       0x49ec90
4a386d: pop        ecx
4a386e: mov        eax, dword ptr [esi + 0x24]
4a3871: cmp        eax, dword ptr [0x4d262c]
4a3877: je         0x4a3880
4a3879: push       eax
4a387a: call       0x49ec90
4a387f: pop        ecx
4a3880: mov        eax, dword ptr [esi + 0x38]
4a3883: cmp        eax, dword ptr [0x4d2640]
4a3889: je         0x4a3892
4a388b: push       eax
4a388c: call       0x49ec90
4a3891: pop        ecx
4a3892: mov        eax, dword ptr [esi + 0x3c]
4a3895: cmp        eax, dword ptr [0x4d2644]
4a389b: je         0x4a38a4
4a389d: push       eax
4a389e: call       0x49ec90
4a38a3: pop        ecx
4a38a4: mov        eax, dword ptr [esi + 0x40]
4a38a7: cmp        eax, dword ptr [0x4d2648]
4a38ad: je         0x4a38b6
4a38af: push       eax
4a38b0: call       0x49ec90
4a38b5: pop        ecx
4a38b6: mov        eax, dword ptr [esi + 0x44]
4a38b9: cmp        eax, dword ptr [0x4d264c]
4a38bf: je         0x4a38c8
4a38c1: push       eax
4a38c2: call       0x49ec90
4a38c7: pop        ecx
4a38c8: mov        eax, dword ptr [esi + 0x48]
4a38cb: cmp        eax, dword ptr [0x4d2650]
4a38d1: je         0x4a38da
4a38d3: push       eax
4a38d4: call       0x49ec90
4a38d9: pop        ecx
4a38da: mov        eax, dword ptr [esi + 0x4c]
4a38dd: cmp        eax, dword ptr [0x4d2654]
4a38e3: je         0x4a38ec
4a38e5: push       eax
4a38e6: call       0x49ec90
4a38eb: pop        ecx
4a38ec: pop        esi
4a38ed: pop        ebp
4a38ee: ret        
4a38ef: int3       
4a38f0: mov        edi, edi
4a38f2: push       ebp
4a38f3: mov        ebp, esp
4a38f5: sub        esp, 0x18
4a38f8: push       ebx
4a38f9: push       esi
4a38fa: push       edi
4a38fb: mov        edi, dword ptr [ebp + 8]
4a38fe: xor        esi, esi
4a3900: mov        dword ptr [ebp - 0x18], edi
4a3903: mov        dword ptr [ebp - 0x14], esi
4a3906: cmp        dword ptr [edi + 0xb0], esi
4a390c: jne        0x4a3923
4a390e: cmp        dword ptr [edi + 0xac], esi
4a3914: jne        0x4a3923
4a3916: mov        dword ptr [ebp - 4], esi
4a3919: mov        ebx, 0x4d2608
4a391e: jmp        0x4a3abb
4a3923: xor        esi, esi
4a3925: inc        esi
4a3926: push       0x50
4a3928: push       esi
4a3929: mov        dword ptr [ebp - 0x10], esi
4a392c: call       0x4a08f0
4a3931: mov        ebx, eax
4a3933: pop        ecx
4a3934: pop        ecx
4a3935: test       ebx, ebx
4a3937: jne        0x4a3940
4a3939: mov        eax, esi
4a393b: jmp        0x4a3b08
4a3940: lea        eax, [edi + 0x88]
4a3946: mov        edi, ebx
4a3948: mov        esi, dword ptr [eax]
4a394a: push       0x14
4a394c: pop        ecx
4a394d: rep movsd  dword ptr es:[edi], dword ptr [esi]
4a394f: push       4
4a3951: mov        dword ptr [ebp - 8], eax
4a3954: call       0x49ece0
4a3959: xor        esi, esi
4a395b: mov        dword ptr [ebp - 4], eax
4a395e: push       esi
4a395f: call       0x49ec90
4a3964: pop        ecx
4a3965: pop        ecx
4a3966: mov        ecx, dword ptr [ebp - 4]
4a3969: test       ecx, ecx
4a396b: jne        0x4a397c
4a396d: push       ebx
4a396e: call       0x49ec90
4a3973: xor        eax, eax
4a3975: pop        ecx
4a3976: inc        eax
4a3977: jmp        0x4a3b08
4a397c: mov        edi, dword ptr [ebp + 8]
4a397f: mov        dword ptr [ecx], esi
4a3981: cmp        dword ptr [edi + 0xb0], esi
4a3987: je         0x4a3a8e
... (186 more instructions in this function)
```

## Function #47 @ `0x42acb0` — 676 insns, 2452 B

```asm
42acb0: push       ebp
42acb1: mov        ebp, esp
42acb3: push       ebx
42acb4: push       edi
42acb5: push       esi
42acb6: sub        esp, 0xc
42acb9: mov        edi, ecx
42acbb: mov        esi, dword ptr [ebp + 8]
42acbe: push       esi
42acbf: call       0x49d3e0
42acc4: add        esp, 4
42acc7: mov        edx, dword ptr [edi + 0x10]
42acca: cmp        dword ptr [edi + 0x14], 8
42acce: jb         0x42acd4
42acd0: mov        ebx, dword ptr [edi]
42acd2: jmp        0x42acd6
42acd4: mov        ebx, edi
42acd6: cmp        eax, edx
42acd8: mov        dword ptr [ebp - 0x14], edx
42acdb: mov        dword ptr [ebp - 0x18], eax
42acde: cmovb      edx, eax
42ace1: xor        ecx, ecx
42ace3: mov        eax, esi
42ace5: mov        edi, esi
42ace7: mov        esi, ebx
42ace9: cmp        edx, 8
42acec: jae        0x42acfe
42acee: mov        dword ptr [ebp - 0x10], ebx
42acf1: mov        ebx, ecx
42acf3: or         ebx, 4
42acf6: cmp        ebx, edx
42acf8: jbe        0x42ad21
42acfa: mov        ebx, ecx
42acfc: jmp        0x42ad40
42acfe: movdqu     xmm0, xmmword ptr [ebx]
42ad02: movdqu     xmm1, xmmword ptr [eax]
42ad06: pcmpeqw    xmm1, xmm0
42ad0a: mov        edi, ebx
42ad0c: pmovmskb   ebx, xmm1
42ad10: cmp        ebx, 0xffff
42ad16: mov        esi, eax
42ad18: je         0x42ad73
42ad1a: xor        ecx, ecx
42ad1c: jmp        0x42adad
42ad21: movq       xmm0, qword ptr [esi]
42ad25: movq       xmm1, qword ptr [edi]
42ad29: pcmpeqw    xmm1, xmm0
42ad2d: pmovmskb   eax, xmm1
42ad31: movzx      esi, al
42ad34: cmp        esi, 0xff
42ad3a: jne        0x42adc6
42ad40: cmp        ebx, edx
42ad42: mov        ecx, dword ptr [ebp + 8]
42ad45: mov        esi, dword ptr [ebp - 0x10]
42ad48: jae        0x42ad63
42ad4a: nop        word ptr [eax + eax]
42ad50: movzx      eax, word ptr [ecx + ebx*2]
42ad54: cmp        word ptr [esi + ebx*2], ax
42ad58: jne        0x42adf7
42ad5e: inc        ebx
42ad5f: cmp        edx, ebx
42ad61: jne        0x42ad50
42ad63: mov        eax, dword ptr [ebp - 0x14]
42ad66: cmp        eax, dword ptr [ebp - 0x18]
42ad69: seta       al
42ad6c: sbb        al, 0
42ad6e: movsx      eax, al
42ad71: jmp        0x42aded
42ad73: mov        ecx, edi
42ad75: lea        edi, [esi + 0x10]
42ad78: mov        eax, ecx
42ad7a: lea        esi, [ecx + 0x10]
42ad7d: xor        ecx, ecx
42ad7f: nop        
42ad80: lea        ebx, [ecx + 0x10]
42ad83: cmp        ebx, edx
42ad85: ja         0x42ae06
42ad87: movdqu     xmm0, xmmword ptr [esi]
42ad8b: movdqu     xmm1, xmmword ptr [edi]
42ad8f: pcmpeqw    xmm1, xmm0
42ad93: pmovmskb   ebx, xmm1
42ad97: add        edi, 0x10
42ad9a: add        esi, 0x10
42ad9d: add        ecx, 8
42ada0: cmp        ebx, 0xffff
42ada6: je         0x42ad80
42ada8: mov        esi, dword ptr [ebp + 8]
42adab: mov        edi, eax
42adad: movzx      eax, bx
42adb0: not        eax
42adb2: tzcnt      eax, eax
42adb6: shr        eax, 1
42adb8: add        eax, ecx
42adba: movzx      ecx, word ptr [edi + eax*2]
42adbe: xor        edx, edx
42adc0: cmp        cx, word ptr [esi + eax*2]
42adc4: jmp        0x42ade3
42adc6: movzx      eax, si
42adc9: not        eax
42adcb: tzcnt      eax, eax
42adcf: shr        eax, 1
42add1: or         ecx, eax
42add3: mov        eax, dword ptr [ebp - 0x10]
42add6: movzx      eax, word ptr [eax + ecx*2]
42adda: xor        edx, edx
42addc: mov        esi, dword ptr [ebp + 8]
42addf: cmp        ax, word ptr [esi + ecx*2]
42ade3: setae      dl
42ade6: lea        eax, [edx*2 - 1]
42aded: add        esp, 0xc
42adf0: pop        esi
42adf1: pop        edi
42adf2: pop        ebx
42adf3: pop        ebp
42adf4: ret        4
42adf7: setae      al
42adfa: movzx      eax, al
42adfd: lea        eax, [eax*2 - 1]
42ae04: jmp        0x42aded
42ae06: add        ecx, 8
42ae09: mov        ebx, eax
42ae0b: jmp        0x42acee
42ae10: push       ebp
42ae11: mov        ebp, esp
42ae13: push       ebx
42ae14: push       edi
42ae15: push       esi
42ae16: sub        esp, 0x160
42ae1c: mov        edx, dword ptr [ebp + 8]
42ae1f: mov        dword ptr [ebp - 0x1c], esp
42ae22: mov        dword ptr [ebp - 0x10], 0xffffffff
42ae29: lea        eax, [ebp - 0x18]
42ae2c: mov        dword ptr [ebp - 0x14], 0x42c6b0
42ae33: mov        ecx, dword ptr fs:[0]
42ae3a: mov        dword ptr [ebp - 0x18], ecx
42ae3d: mov        dword ptr fs:[0], eax
42ae43: mov        eax, edx
42ae45: xorps      xmm0, xmm0
42ae48: movups     xmmword ptr [ebp - 0x60], xmm0
42ae4c: mov        dword ptr [ebp - 0x50], 0
42ae53: mov        dword ptr [ebp - 0x4c], 7
42ae5a: movups     xmmword ptr [ebp - 0x44], xmm0
42ae5e: mov        dword ptr [ebp - 0x34], 0
42ae65: mov        dword ptr [ebp - 0x30], 7
42ae6c: lea        ecx, [edx - 1]
42ae6f: mov        dword ptr [ebp - 0x24], ecx
42ae72: mov        ecx, 1
42ae77: jmp        0x42ae94
42ae79: nop        dword ptr [eax]
42ae80: mov        word ptr [edx + eax*2], 0x20
42ae86: mov        word ptr [edx + eax*2 + 2], 0
42ae8d: mov        ecx, dword ptr [ebp - 0x28]
42ae90: inc        ecx
42ae91: mov        eax, dword ptr [ebp + 8]
42ae94: cmp        ecx, eax
42ae96: jge        0x42b02a
42ae9c: mov        eax, dword ptr [ebp + 0xc]
42ae9f: mov        dword ptr [ebp - 0x28], ecx
42aea2: mov        esi, dword ptr [eax + ecx*4]
42aea5: xorps      xmm0, xmm0
42aea8: movsd      qword ptr [ebp - 0x15c], xmm0
42aeb0: xorps      xmm0, xmm0
42aeb3: movups     xmmword ptr [ebp - 0x16c], xmm0
42aeba: push       esi
42aebb: call       0x49d3e0
42aec0: add        esp, 4
42aec3: mov        dword ptr [ebp - 0x10], 1
42aeca: lea        ecx, [ebp - 0x16c]
42aed0: push       eax
42aed1: push       esi
42aed2: call       0x405940
42aed7: cmp        dword ptr [ebp - 0x158], 8
42aede: lea        eax, [ebp - 0x16c]
42aee4: jb         0x42aeec
42aee6: mov        eax, dword ptr [ebp - 0x16c]
42aeec: mov        ecx, dword ptr [ebp - 0x15c]
42aef2: mov        edx, dword ptr [ebp - 0x34]
42aef5: mov        ebx, dword ptr [ebp - 0x30]
42aef8: mov        esi, ebx
42aefa: sub        esi, edx
42aefc: cmp        ecx, esi
42aefe: jbe        0x42af80
42af04: mov        dword ptr [ebp - 0x10], 2
42af0b: sub        esp, 0x10
42af0e: movzx      edx, byte ptr [ebp - 0x9c]
42af15: mov        byte ptr [esp + 4], dl
42af19: mov        dword ptr [esp + 0xc], ecx
42af1d: mov        dword ptr [esp + 8], eax
42af21: mov        dword ptr [esp], ecx
42af24: lea        ecx, [ebp - 0x44]
42af27: call       0x40cd10
42af2c: mov        eax, dword ptr [ebp - 0x158]
42af32: cmp        eax, 8
42af35: jb         0x42afb2
42af37: mov        ecx, dword ptr [ebp - 0x16c]
42af3d: lea        esi, [eax*2 + 2]
42af44: cmp        esi, 0x1000
42af4a: jb         0x42af66
42af4c: mov        edx, dword ptr [ecx - 4]
42af4f: add        ecx, -4
42af52: sub        ecx, edx
42af54: cmp        ecx, 0x20
42af57: jae        0x42b56d
42af5d: add        eax, eax
42af5f: add        eax, 0x25
42af62: mov        esi, eax
42af64: mov        ecx, edx
42af66: push       esi
42af67: push       ecx
42af68: call       0x44c724
42af6d: add        esp, 8
42af70: mov        ecx, dword ptr [ebp - 0x28]
42af73: cmp        ecx, dword ptr [ebp - 0x24]
42af76: jge        0x42ae90
42af7c: jmp        0x42afbe
42af7e: nop        
42af80: lea        esi, [edx + ecx]
42af83: mov        dword ptr [ebp - 0x34], esi
42af86: lea        edi, [ebp - 0x44]
42af89: cmp        ebx, 8
42af8c: jb         0x42af91
42af8e: mov        edi, dword ptr [ebp - 0x44]
42af91: lea        edx, [edi + edx*2]
42af94: add        ecx, ecx
42af96: push       ecx
42af97: push       eax
42af98: push       edx
42af99: call       0x485720
42af9e: add        esp, 0xc
42afa1: mov        word ptr [edi + esi*2], 0
42afa7: mov        eax, dword ptr [ebp - 0x158]
42afad: cmp        eax, 8
42afb0: jae        0x42af37
42afb2: mov        ecx, dword ptr [ebp - 0x28]
42afb5: cmp        ecx, dword ptr [ebp - 0x24]
42afb8: jge        0x42ae90
42afbe: mov        eax, dword ptr [ebp - 0x34]
42afc1: mov        ecx, dword ptr [ebp - 0x30]
42afc4: cmp        ecx, eax
42afc6: jne        0x42b010
42afc8: mov        dword ptr [ebp - 0x10], 1
42afcf: sub        esp, 0x10
42afd2: movzx      eax, byte ptr [ebp - 0x16c]
42afd9: mov        byte ptr [esp + 4], al
42afdd: mov        dword ptr [esp + 0xc], 1
42afe5: mov        dword ptr [esp + 8], 0x4bf0ee
42afed: mov        dword ptr [esp], 1
42aff4: lea        ecx, [ebp - 0x44]
42aff7: call       0x40cd10
42affc: jmp        0x42ae8d
42b001: nop        word ptr cs:[eax + eax]
42b010: lea        edx, [eax + 1]
42b013: mov        dword ptr [ebp - 0x34], edx
42b016: lea        edx, [ebp - 0x44]
42b019: cmp        ecx, 8
42b01c: jb         0x42ae80
42b022: mov        edx, dword ptr [ebp - 0x44]
42b025: jmp        0x42ae80
42b02a: xorps      xmm0, xmm0
42b02d: movups     xmmword ptr [ebp - 0xb4], xmm0
42b034: mov        dword ptr [ebp - 0xa4], 0
42b03e: mov        dword ptr [ebp - 0xa0], 7
42b048: mov        dword ptr [ebp - 0x10], 3
42b04f: call       0x41c830
42b054: mov        byte ptr [ebp - 0x28], al
42b057: lea        ecx, [ebp - 0x16c]
42b05d: call       0x41a670
42b062: mov        dword ptr [ebp - 0x10], 4
42b069: call       0x41dcc0
42b06e: mov        eax, 0x4bdcfa
42b073: mov        ecx, 0x4bdd4e
42b078: cmp        byte ptr [ebp - 0x28], 0
42b07c: cmovne     ecx, eax
42b07f: push       ecx
42b080: push       0x4be52c
42b085: push       3
42b087: call       0x41cc30
42b08c: add        esp, 0xc
42b08f: push       0x12
42b091: push       0x4be14c
42b096: push       0x12
42b098: push       0x4d463c
42b09d: call       0x49d8f0
42b0a2: add        esp, 0x10
42b0a5: movups     xmm0, xmmword ptr [0x4b19a0]
42b0ac: movups     xmmword ptr [ebp - 0xc4], xmm0
42b0b3: cmp        dword ptr [ebp - 0x30], 8
42b0b7: jb         0x42b0be
42b0b9: mov        eax, dword ptr [ebp - 0x44]
42b0bc: jmp        0x42b0c1
42b0be: lea        eax, [ebp - 0x44]
42b0c1: push       eax
42b0c2: push       0x4bee24
42b0c7: push       3
42b0c9: call       0x41cc30
42b0ce: add        esp, 0xc
42b0d1: mov        dword ptr [ebp - 0x9c], 0
42b0db: call       dword ptr [0x4cbfcc]  ; KERNEL32.dll!GetCurrentProcess
42b0e1: lea        ecx, [ebp - 0x9c]
42b0e7: push       ecx
42b0e8: push       eax
42b0e9: call       dword ptr [0x4cc094]  ; KERNEL32.dll!IsWow64Process
42b0ef: cmp        dword ptr [ebp - 0x9c], 0
42b0f6: je         0x42b110
42b0f8: lea        eax, [ebp - 0xc4]
42b0fe: push       eax
42b0ff: call       dword ptr [0x4cc22c]  ; ADVAPI32.dll!StartServiceCtrlDispatcherW
42b105: test       eax, eax
42b107: je         0x42b129
42b109: xor        edi, edi
42b10b: jmp        0x42b3ab
42b110: push       0x4bec08
42b115: push       1
42b117: call       0x41cc30
42b11c: mov        edi, 0xc
42b121: add        esp, 8
42b124: jmp        0x42b3ab
42b129: mov        eax, dword ptr [ebp + 8]
42b12c: cmp        eax, 1
42b12f: jg         0x42b140
42b131: call       0x41e070
42b136: mov        edi, 1
42b13b: jmp        0x42b3ab
42b140: mov        ecx, dword ptr [ebp + 0xc]
42b143: test       ecx, ecx
42b145: je         0x42b390
42b14b: cmp        dword ptr [ecx], 0
42b14e: je         0x42b390
42b154: mov        dword ptr [ebp - 0x64], 0
42b15b: mov        dword ptr [ebp - 0x84], eax
42b161: mov        dword ptr [ebp - 0x88], eax
42b167: mov        dword ptr [ebp - 0x80], ecx
42b16a: mov        dword ptr [ebp - 0x9c], 0x4b19b0
42b174: mov        dword ptr [ebp - 0x68], 0
42b17b: mov        dword ptr [ebp - 0x7c], 0
42b182: mov        dword ptr [ebp - 0x78], 0
42b189: mov        word ptr [ebp - 0x70], 0x2d
42b18f: mov        word ptr [ebp - 0x6c], 0
42b195: movaps     xmm0, xmmword ptr [0x4b1a30]
42b19c: movups     xmmword ptr [ebp - 0x98], xmm0
42b1a3: mov        dword ptr [ebp - 0x74], 0
42b1aa: cmp        eax, 0x33
42b1ad: jb         0x42b1be
42b1af: shl        eax, 2
42b1b2: push       eax
42b1b3: call       0x49b3e0
42b1b8: add        esp, 4
42b1bb: mov        dword ptr [ebp - 0x64], eax
42b1be: mov        dword ptr [ebp - 0x24], 0
42b1c5: mov        dword ptr [ebp - 0x48], 0
42b1cc: mov        dword ptr [ebp - 0x2c], 0
42b1d3: mov        eax, dword ptr [ebp - 0x48]
42b1d6: mov        ecx, eax
42b1d8: mov        eax, ecx
42b1da: mov        dword ptr [ebp - 0x48], eax
42b1dd: mov        dword ptr [ebp - 0x10], 5
42b1e4: nop        word ptr cs:[eax + eax]
42b1f0: lea        ecx, [ebp - 0x9c]
42b1f6: call       0x42b9e0
42b1fb: test       al, al
42b1fd: je         0x42b2f7
42b203: mov        edx, dword ptr [ebp - 0x68]
42b206: test       edx, edx
42b208: mov        ecx, dword ptr [ebp - 0x24]
42b20b: jne        0x42b314
42b211: mov        edx, dword ptr [ebp - 0x90]
42b217: cmp        edx, 6
42b21a: jg         0x42b233
42b21c: test       ecx, ecx
42b21e: je         0x42b233
42b220: push       ecx
42b221: push       edx
42b222: push       0x4be798
42b227: push       1
42b229: call       0x41cc30
42b22e: add        esp, 0x10
42b231: jmp        0x42b1f0
42b233: mov        cl, 1
42b235: cmp        edx, 9
42b238: je         0x42b1d8
42b23a: cmp        edx, 4
42b23d: jg         0x42b26c
42b23f: cmp        edx, 2
42b242: jg         0x42b28f
42b244: cmp        edx, 1
42b247: je         0x42b2b7
42b249: cmp        edx, 2
42b24c: jne        0x42b54d
42b252: mov        dword ptr [ebp - 0x24], 2
42b259: mov        ecx, dword ptr [ebp - 0x78]
42b25c: lea        edx, [ebp - 0x60]
42b25f: call       0x42c190
42b264: mov        dword ptr [ebp - 0x2c], eax
42b267: jmp        0x42b1d3
42b26c: cmp        edx, 6
42b26f: jg         0x42b4e2
42b275: cmp        edx, 5
42b278: je         0x42b2d1
42b27a: cmp        edx, 6
42b27d: jne        0x42b54d
42b283: mov        dword ptr [ebp - 0x24], 3
42b28a: jmp        0x42b1d3
42b28f: cmp        edx, 3
42b292: je         0x42b2eb
42b294: cmp        edx, 4
42b297: jne        0x42b54d
42b29d: mov        dword ptr [ebp - 0x24], 5
42b2a4: mov        ecx, dword ptr [ebp - 0x78]
42b2a7: lea        edx, [ebp - 0x60]
42b2aa: call       0x42c190
42b2af: mov        dword ptr [ebp - 0x2c], eax
42b2b2: jmp        0x42b1d3
42b2b7: mov        dword ptr [ebp - 0x24], 1
42b2be: mov        ecx, dword ptr [ebp - 0x78]
42b2c1: lea        edx, [ebp - 0x60]
42b2c4: call       0x42c190
42b2c9: mov        dword ptr [ebp - 0x2c], eax
42b2cc: jmp        0x42b1d3
42b2d1: mov        dword ptr [ebp - 0x24], 6
42b2d8: mov        ecx, dword ptr [ebp - 0x78]
42b2db: lea        edx, [ebp - 0x60]
42b2de: call       0x42c190
42b2e3: mov        dword ptr [ebp - 0x2c], eax
42b2e6: jmp        0x42b1d3
42b2eb: mov        dword ptr [ebp - 0x24], 4
42b2f2: jmp        0x42b1d3
42b2f7: push       dword ptr [ebp - 0x24]
42b2fa: push       0x4be432
42b2ff: push       3
42b301: mov        byte ptr [ebp - 0x1d], al
42b304: call       0x41cc30
42b309: movzx      ebx, byte ptr [ebp - 0x1d]
42b30d: add        esp, 0xc
42b310: xor        edi, edi
42b312: jmp        0x42b330
42b314: push       edx
42b315: push       0x4bf09c
42b31a: push       1
42b31c: mov        byte ptr [ebp - 0x1d], al
42b31f: call       0x41cc30
42b324: movzx      ebx, byte ptr [ebp - 0x1d]
42b328: mov        edi, 1
42b32d: add        esp, 0xc
42b330: mov        eax, dword ptr [ebp - 0x64]
42b333: test       eax, eax
42b335: je         0x42b340
42b337: push       eax
42b338: call       0x49a370
42b33d: add        esp, 4
42b340: test       bl, bl
42b342: jne        0x42b3ab
42b344: mov        ecx, dword ptr [ebp - 0x24]
42b347: test       ecx, ecx
42b349: je         0x42b390
42b34b: cmp        byte ptr [ebp - 0x28], 0
42b34f: jne        0x42b448
42b355: mov        dword ptr [ebp - 0x10], 4
42b35c: push       ecx
42b35d: call       0x41e540
42b362: add        esp, 4
42b365: test       al, al
42b367: mov        ecx, dword ptr [ebp - 0x24]
42b36a: je         0x42b448
42b370: test       byte ptr [ebp - 0x48], 1
42b374: je         0x42b4c3
42b37a: push       0x4bea3c
42b37f: push       1
42b381: call       0x41cc30
42b386: mov        edi, 2
42b38b: add        esp, 8
42b38e: jmp        0x42b3ab
42b390: mov        dword ptr [ebp - 0x10], 4
42b397: push       0x4beab4
42b39c: push       1
42b39e: call       0x41cc30
42b3a3: mov        edi, 1
42b3a8: add        esp, 8
42b3ab: lea        ecx, [ebp - 0x16c]
42b3b1: call       0x41a730
42b3b6: mov        eax, dword ptr [ebp - 0x30]
42b3b9: cmp        eax, 8
42b3bc: jb         0x42b3f4
42b3be: mov        ecx, dword ptr [ebp - 0x44]
42b3c1: lea        esi, [eax*2 + 2]
42b3c8: cmp        esi, 0x1000
42b3ce: jb         0x42b3ea
42b3d0: mov        edx, dword ptr [ecx - 4]
42b3d3: add        ecx, -4
42b3d6: sub        ecx, edx
42b3d8: cmp        ecx, 0x20
42b3db: jae        0x42b56d
42b3e1: add        eax, eax
42b3e3: add        eax, 0x25
42b3e6: mov        esi, eax
42b3e8: mov        ecx, edx
42b3ea: push       esi
42b3eb: push       ecx
42b3ec: call       0x44c724
42b3f1: add        esp, 8
42b3f4: mov        eax, dword ptr [ebp - 0x4c]
... (176 more instructions in this function)
```

## Function #48 @ `0x431180` — 658 insns, 2209 B

```asm
431180: push       ebp
431181: mov        ebp, esp
431183: push       ebx
431184: push       edi
431185: push       esi
431186: sub        esp, 0x34
431189: mov        esi, dword ptr [ebp + 0xc]
43118c: mov        edi, dword ptr [ebp + 8]
43118f: mov        dword ptr [esi + 0x10], 0
431196: cmp        dword ptr [esi + 0x14], 8
43119a: mov        eax, esi
43119c: jb         0x4311a0
43119e: mov        eax, dword ptr [esi]
4311a0: mov        word ptr [eax], 0
4311a5: test       edi, edi
4311a7: je         0x43124c
4311ad: lea        eax, [ebp - 0x40]
4311b0: push       eax
4311b1: push       1
4311b3: push       edi
4311b4: call       dword ptr [0x4cc1a4]  ; ADVAPI32.dll!ControlService
4311ba: push       edi
4311bb: call       dword ptr [0x4cc1d0]  ; ADVAPI32.dll!DeleteService
4311c1: mov        bl, 1
4311c3: test       eax, eax
4311c5: jne        0x4312a2
4311cb: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4311d1: cmp        eax, 0x430
4311d6: je         0x4312a2
4311dc: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4311e2: lea        edi, [ebp - 0x24]
4311e5: push       eax
4311e6: push       0x4bd9c4
4311eb: push       edi
4311ec: call       0x42a590
4311f1: add        esp, 0xc
4311f4: cmp        esi, edi
4311f6: je         0x4312ac
4311fc: mov        eax, dword ptr [esi + 0x14]
4311ff: cmp        eax, 8
431202: jb         0x431239
431204: mov        ecx, dword ptr [esi]
431206: lea        edi, [eax*2 + 2]
43120d: cmp        edi, 0x1000
431213: jb         0x43122f
431215: mov        edx, dword ptr [ecx - 4]
431218: add        ecx, -4
43121b: sub        ecx, edx
43121d: cmp        ecx, 0x20
431220: jae        0x4312e8
431226: add        eax, eax
431228: add        eax, 0x25
43122b: mov        edi, eax
43122d: mov        ecx, edx
43122f: push       edi
431230: push       ecx
431231: call       0x44c724
431236: add        esp, 8
431239: movsd      xmm0, qword ptr [ebp - 0x14]
43123e: movsd      qword ptr [esi + 0x10], xmm0
431243: movups     xmm0, xmmword ptr [ebp - 0x24]
431247: movups     xmmword ptr [esi], xmm0
43124a: jmp        0x4312a0
43124c: cmp        dword ptr [esi + 0x14], 0x12
431250: jae        0x431275
431252: sub        esp, 0xc
431255: movzx      eax, byte ptr [ebp - 0x40]
431259: mov        byte ptr [esp + 4], al
43125d: mov        dword ptr [esp + 8], 0x4bd2ca
431265: mov        dword ptr [esp], 0x12
43126c: mov        ecx, esi
43126e: call       0x40b4b0
431273: jmp        0x4312a0
431275: mov        eax, dword ptr [esi]
431277: mov        dword ptr [esi + 0x10], 0x12
43127e: movups     xmm0, xmmword ptr [0x4bd2da]
431285: movups     xmmword ptr [eax + 0x10], xmm0
431289: movups     xmm0, xmmword ptr [0x4bd2ca]
431290: movups     xmmword ptr [eax], xmm0
431293: mov        dword ptr [eax + 0x20], 0x730072
43129a: mov        word ptr [eax + 0x24], 0
4312a0: xor        ebx, ebx
4312a2: mov        eax, ebx
4312a4: add        esp, 0x34
4312a7: pop        esi
4312a8: pop        edi
4312a9: pop        ebx
4312aa: pop        ebp
4312ab: ret        
4312ac: mov        eax, dword ptr [ebp - 0x10]
4312af: cmp        eax, 8
4312b2: jb         0x4312a0
4312b4: mov        ecx, dword ptr [ebp - 0x24]
4312b7: lea        esi, [eax*2 + 2]
4312be: cmp        esi, 0x1000
4312c4: jb         0x4312dc
4312c6: mov        edx, dword ptr [ecx - 4]
4312c9: add        ecx, -4
4312cc: sub        ecx, edx
4312ce: cmp        ecx, 0x20
4312d1: jae        0x4312e8
4312d3: add        eax, eax
4312d5: add        eax, 0x25
4312d8: mov        esi, eax
4312da: mov        ecx, edx
4312dc: push       esi
4312dd: push       ecx
4312de: call       0x44c724
4312e3: add        esp, 8
4312e6: jmp        0x4312a0
4312e8: sub        esp, 0x14
4312eb: xorps      xmm0, xmm0
4312ee: movups     xmmword ptr [esp], xmm0
4312f2: mov        dword ptr [esp + 0x10], 0
4312fa: call       0x495efa
4312ff: int3       
431300: push       ebp
431301: mov        ebp, esp
431303: push       ebx
431304: push       edi
431305: push       esi
431306: sub        esp, 0x80
43130c: mov        edi, dword ptr [ebp + 0xc]
43130f: mov        esi, dword ptr [ebp + 8]
431312: mov        dword ptr [ebp - 0x40], 0
431319: mov        dword ptr [ebp - 0x3c], 0
431320: mov        dword ptr [ebp - 0x30], 0
431327: mov        dword ptr [ebp - 0x4c], 8
43132e: xorps      xmm0, xmm0
431331: movups     xmmword ptr [ebp - 0x7c], xmm0
431335: movups     xmmword ptr [ebp - 0x8c], xmm0
43133c: movups     xmmword ptr [ebp - 0x6c], xmm0
431340: mov        dword ptr [ebp - 0x5c], 0
431347: mov        dword ptr [ebp - 0x2c], 0
43134e: mov        dword ptr [ebp - 0x48], 0
431355: mov        dword ptr [ebp - 0x38], 0
43135c: mov        dword ptr [ebp - 0x58], 0
431363: mov        dword ptr [ebp - 0x54], 0
43136a: mov        dword ptr [ebp - 0x44], 0
431371: mov        dword ptr [edi + 0x10], 0
431378: cmp        dword ptr [edi + 0x14], 8
43137c: mov        eax, edi
43137e: jb         0x431382
431380: mov        eax, dword ptr [edi]
431382: mov        word ptr [eax], 0
431387: cmp        dword ptr [esi + 0x10], 0
43138b: je         0x431466
431391: push       1
431393: push       0
431395: push       0
431397: call       dword ptr [0x4cc1e8]  ; ADVAPI32.dll!OpenSCManagerW
43139d: test       eax, eax
43139f: je         0x431498
4313a5: mov        ebx, eax
4313a7: cmp        dword ptr [esi + 0x14], 8
4313ab: jb         0x4313af
4313ad: mov        esi, dword ptr [esi]
4313af: push       0x60000
4313b4: push       esi
4313b5: push       ebx
4313b6: call       dword ptr [0x4cc1ec]  ; ADVAPI32.dll!OpenServiceW
4313bc: test       eax, eax
4313be: je         0x43154a
4313c4: lea        esi, [ebp - 0x44]
4313c7: lea        ecx, [ebp - 0x2c]
4313ca: push       esi
4313cb: push       0
4313cd: push       ecx
4313ce: push       4
4313d0: mov        dword ptr [ebp - 0x34], eax
4313d3: push       eax
4313d4: call       dword ptr [0x4cc1f0]  ; ADVAPI32.dll!QueryServiceObjectSecurity
4313da: test       eax, eax
4313dc: mov        dword ptr [ebp - 0x50], ebx
4313df: je         0x4315ca
4313e5: lea        eax, [ebp - 0x54]
4313e8: lea        ecx, [ebp - 0x48]
4313eb: lea        edx, [ebp - 0x58]
4313ee: push       eax
4313ef: push       ecx
4313f0: push       edx
4313f1: push       dword ptr [ebp - 0x2c]
4313f4: call       dword ptr [0x4cc1d4]  ; ADVAPI32.dll!GetSecurityDescriptorDacl
4313fa: test       eax, eax
4313fc: je         0x431666
431402: lea        eax, [ebp - 0x30]
431405: push       eax
431406: push       0x4be3d8
43140b: call       0x4afe26  ; ADVAPI32.dll!ConvertStringSidToSidW
431410: test       eax, eax
431412: je         0x431746
431418: lea        ecx, [ebp - 0x4c]
43141b: lea        edx, [ebp - 0x3c]
43141e: lea        eax, [ebp - 0x40]
431421: push       ecx
431422: push       edx
431423: push       0
431425: push       eax
431426: push       0
431428: push       dword ptr [ebp - 0x30]
43142b: push       0
43142d: call       dword ptr [0x4cc1e0]  ; ADVAPI32.dll!LookupAccountSidW
431433: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
431439: cmp        eax, 0x7a
43143c: setne      al
43143f: mov        ebx, dword ptr [ebp - 0x40]
431442: test       ebx, ebx
431444: sete       cl
431447: or         cl, al
431449: cmp        cl, 1
43144c: jne        0x4317fc
431452: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
431458: lea        esi, [ebp - 0x28]
43145b: push       eax
43145c: push       0x4bda38
431461: jmp        0x431755
431466: cmp        dword ptr [edi + 0x14], 0x12
43146a: jae        0x431518
431470: sub        esp, 0xc
431473: movzx      eax, byte ptr [ebp - 0x28]
431477: mov        byte ptr [esp + 4], al
43147b: mov        dword ptr [esp + 8], 0x4bd2ca
431483: mov        dword ptr [esp], 0x12
43148a: mov        ecx, edi
43148c: call       0x40b4b0
431491: xor        ebx, ebx
431493: jmp        0x431904
431498: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
43149e: lea        esi, [ebp - 0x28]
4314a1: push       eax
4314a2: push       0x4bd7aa
4314a7: push       esi
4314a8: call       0x42a590
4314ad: add        esp, 0xc
4314b0: cmp        edi, esi
4314b2: je         0x431621
4314b8: mov        eax, dword ptr [edi + 0x14]
4314bb: cmp        eax, 8
4314be: jb         0x4314f5
4314c0: mov        ecx, dword ptr [edi]
4314c2: lea        esi, [eax*2 + 2]
4314c9: cmp        esi, 0x1000
4314cf: jb         0x4314eb
4314d1: mov        edx, dword ptr [ecx - 4]
4314d4: add        ecx, -4
4314d7: sub        ecx, edx
4314d9: cmp        ecx, 0x20
4314dc: jae        0x431a0a
4314e2: add        eax, eax
4314e4: add        eax, 0x25
4314e7: mov        esi, eax
4314e9: mov        ecx, edx
4314eb: push       esi
4314ec: push       ecx
4314ed: call       0x44c724
4314f2: add        esp, 8
4314f5: movsd      xmm0, qword ptr [ebp - 0x18]
4314fa: movsd      qword ptr [edi + 0x10], xmm0
4314ff: movups     xmm0, xmmword ptr [ebp - 0x28]
431503: movups     xmmword ptr [edi], xmm0
431506: mov        dword ptr [ebp - 0x18], 0
43150d: mov        word ptr [ebp - 0x28], 0
431513: jmp        0x43165f
431518: mov        eax, dword ptr [edi]
43151a: mov        dword ptr [edi + 0x10], 0x12
431521: movups     xmm0, xmmword ptr [0x4bd2da]
431528: movups     xmmword ptr [eax + 0x10], xmm0
43152c: movups     xmm0, xmmword ptr [0x4bd2ca]
431533: movups     xmmword ptr [eax], xmm0
431536: mov        dword ptr [eax + 0x20], 0x730072
43153d: mov        word ptr [eax + 0x24], 0
431543: xor        ebx, ebx
431545: jmp        0x431904
43154a: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
431550: lea        esi, [ebp - 0x28]
431553: push       eax
431554: push       0x4bd98e
431559: push       esi
43155a: call       0x42a590
43155f: add        esp, 0xc
431562: cmp        edi, esi
431564: je         0x43167a
43156a: mov        eax, dword ptr [edi + 0x14]
43156d: cmp        eax, 8
431570: jb         0x4315a7
431572: mov        ecx, dword ptr [edi]
431574: lea        esi, [eax*2 + 2]
43157b: cmp        esi, 0x1000
431581: jb         0x43159d
431583: mov        edx, dword ptr [ecx - 4]
431586: add        ecx, -4
431589: sub        ecx, edx
43158b: cmp        ecx, 0x20
43158e: jae        0x431a0a
431594: add        eax, eax
431596: add        eax, 0x25
431599: mov        esi, eax
43159b: mov        ecx, edx
43159d: push       esi
43159e: push       ecx
43159f: call       0x44c724
4315a4: add        esp, 8
4315a7: movsd      xmm0, qword ptr [ebp - 0x18]
4315ac: movsd      qword ptr [edi + 0x10], xmm0
4315b1: movups     xmm0, xmmword ptr [ebp - 0x28]
4315b5: movups     xmmword ptr [edi], xmm0
4315b8: mov        dword ptr [ebp - 0x18], 0
4315bf: mov        word ptr [ebp - 0x28], 0
4315c5: jmp        0x4316b8
4315ca: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4315d0: cmp        eax, 0x7a
4315d3: jne        0x4316c6
4315d9: mov        ebx, dword ptr [ebp - 0x44]
4315dc: call       dword ptr [0x4cc02c]  ; KERNEL32.dll!GetProcessHeap
4315e2: push       ebx
4315e3: push       8
4315e5: push       eax
4315e6: call       dword ptr [0x4cc060]  ; KERNEL32.dll!HeapAlloc
4315ec: mov        dword ptr [ebp - 0x2c], eax
4315ef: test       eax, eax
4315f1: je         0x431872
4315f7: push       esi
4315f8: push       ebx
4315f9: push       eax
4315fa: push       4
4315fc: push       dword ptr [ebp - 0x34]
4315ff: call       dword ptr [0x4cc1f0]  ; ADVAPI32.dll!QueryServiceObjectSecurity
431605: test       eax, eax
431607: jne        0x4313e5
43160d: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
431613: lea        esi, [ebp - 0x28]
431616: push       eax
431617: push       0x4bd5c2
43161c: jmp        0x431881
431621: mov        eax, dword ptr [ebp - 0x14]
431624: cmp        eax, 8
431627: jb         0x43165f
431629: mov        ecx, dword ptr [ebp - 0x28]
43162c: lea        esi, [eax*2 + 2]
431633: cmp        esi, 0x1000
431639: jb         0x431655
43163b: mov        edx, dword ptr [ecx - 4]
43163e: add        ecx, -4
431641: sub        ecx, edx
431643: cmp        ecx, 0x20
431646: jae        0x431a0a
43164c: add        eax, eax
43164e: add        eax, 0x25
431651: mov        esi, eax
431653: mov        ecx, edx
431655: push       esi
431656: push       ecx
431657: call       0x44c724
43165c: add        esp, 8
43165f: xor        ebx, ebx
431661: jmp        0x4318d1
431666: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
43166c: lea        esi, [ebp - 0x28]
43166f: push       eax
431670: push       0x4bd836
431675: jmp        0x431755
43167a: mov        eax, dword ptr [ebp - 0x14]
43167d: cmp        eax, 8
431680: jb         0x4316b8
431682: mov        ecx, dword ptr [ebp - 0x28]
431685: lea        esi, [eax*2 + 2]
43168c: cmp        esi, 0x1000
431692: jb         0x4316ae
431694: mov        edx, dword ptr [ecx - 4]
431697: add        ecx, -4
43169a: sub        ecx, edx
43169c: cmp        ecx, 0x20
43169f: jae        0x431a0a
4316a5: add        eax, eax
4316a7: add        eax, 0x25
4316aa: mov        esi, eax
4316ac: mov        ecx, edx
4316ae: push       esi
4316af: push       ecx
4316b0: call       0x44c724
4316b5: add        esp, 8
4316b8: push       ebx
4316b9: call       dword ptr [0x4cc1a0]  ; ADVAPI32.dll!CloseServiceHandle
4316bf: xor        ebx, ebx
4316c1: jmp        0x4318d1
4316c6: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
4316cc: lea        esi, [ebp - 0x28]
4316cf: push       eax
4316d0: push       0x4bd5c2
4316d5: push       esi
4316d6: call       0x42a590
4316db: add        esp, 0xc
4316de: cmp        edi, esi
4316e0: je         0x4317b5
4316e6: mov        eax, dword ptr [edi + 0x14]
4316e9: cmp        eax, 8
4316ec: jb         0x431723
4316ee: mov        ecx, dword ptr [edi]
4316f0: lea        esi, [eax*2 + 2]
4316f7: cmp        esi, 0x1000
4316fd: jb         0x431719
4316ff: mov        edx, dword ptr [ecx - 4]
431702: add        ecx, -4
431705: sub        ecx, edx
431707: cmp        ecx, 0x20
43170a: jae        0x431a0a
431710: add        eax, eax
431712: add        eax, 0x25
431715: mov        esi, eax
431717: mov        ecx, edx
431719: push       esi
43171a: push       ecx
43171b: call       0x44c724
431720: add        esp, 8
431723: movsd      xmm0, qword ptr [ebp - 0x18]
431728: movsd      qword ptr [edi + 0x10], xmm0
43172d: movups     xmm0, xmmword ptr [ebp - 0x28]
431731: movups     xmmword ptr [edi], xmm0
431734: mov        dword ptr [ebp - 0x18], 0
43173b: mov        word ptr [ebp - 0x28], 0
431741: jmp        0x431899
431746: call       dword ptr [0x4cc008]  ; KERNEL32.dll!GetLastError
43174c: lea        esi, [ebp - 0x28]
43174f: push       eax
431750: push       0x4bda78
431755: push       esi
431756: call       0x42a590
43175b: add        esp, 0xc
43175e: cmp        edi, esi
431760: je         0x4317b5
431762: mov        eax, dword ptr [edi + 0x14]
431765: cmp        eax, 8
431768: jb         0x43179f
43176a: mov        ecx, dword ptr [edi]
43176c: lea        esi, [eax*2 + 2]
431773: cmp        esi, 0x1000
431779: jb         0x431795
43177b: mov        edx, dword ptr [ecx - 4]
43177e: add        ecx, -4
431781: sub        ecx, edx
431783: cmp        ecx, 0x20
431786: jae        0x431a0a
43178c: add        eax, eax
43178e: add        eax, 0x25
431791: mov        esi, eax
431793: mov        ecx, edx
431795: push       esi
431796: push       ecx
431797: call       0x44c724
43179c: add        esp, 8
43179f: movsd      xmm0, qword ptr [ebp - 0x18]
4317a4: movsd      qword ptr [edi + 0x10], xmm0
4317a9: movups     xmm0, xmmword ptr [ebp - 0x28]
4317ad: movups     xmmword ptr [edi], xmm0
4317b0: jmp        0x431899
4317b5: mov        eax, dword ptr [ebp - 0x14]
4317b8: cmp        eax, 8
4317bb: jb         0x431899
4317c1: mov        ecx, dword ptr [ebp - 0x28]
4317c4: lea        esi, [eax*2 + 2]
4317cb: cmp        esi, 0x1000
4317d1: jb         0x4317ed
4317d3: mov        edx, dword ptr [ecx - 4]
4317d6: add        ecx, -4
4317d9: sub        ecx, edx
4317db: cmp        ecx, 0x20
4317de: jae        0x431a0a
4317e4: add        eax, eax
4317e6: add        eax, 0x25
4317e9: mov        esi, eax
4317eb: mov        ecx, edx
4317ed: push       esi
4317ee: push       ecx
4317ef: call       0x44c724
4317f4: add        esp, 8
4317f7: jmp        0x431899
4317fc: lea        eax, [ebx*2 + 2]
431803: inc        ebx
431804: mov        ecx, 0xffffffff
431809: cmovns     ecx, eax
43180c: push       ecx
43180d: call       0x44c763
431812: add        esp, 4
431815: test       eax, eax
431817: mov        dword ptr [ebp - 0x10], eax
43181a: je         0x43184f
43181c: mov        ecx, eax
43181e: mov        eax, dword ptr [ebp - 0x3c]
431821: test       eax, eax
431823: je         0x431911
431829: lea        ecx, [eax*2 + 2]
431830: inc        eax
431831: mov        eax, 0xffffffff
431836: cmovns     eax, ecx
431839: push       eax
43183a: call       0x44c763
43183f: mov        ecx, dword ptr [ebp - 0x10]
431842: add        esp, 4
431845: mov        esi, eax
431847: test       eax, eax
... (158 more instructions in this function)
```

## Function #49 @ `0x481200` — 651 insns, 1989 B

```asm
481200: push       ebp
481201: mov        ebp, esp
481203: mov        eax, dword ptr [ebp + 0x10]
481206: sub        esp, 0x20
481209: mov        ecx, dword ptr [ebp + 0xc]
48120c: push       ebx
48120d: push       esi
48120e: mov        esi, dword ptr [ebp + 8]
481211: push       edi
481212: push       eax
481213: push       ecx
481214: mov        dword ptr [esi + 8], eax
481217: lea        eax, [ebp - 0x10]
48121a: push       eax
48121b: mov        dword ptr [esi], 0
481221: mov        dword ptr [esi + 4], ecx
481224: call       0x4819d0
481229: add        esp, 0xc
48122c: test       eax, eax
48122e: je         0x4814d6
481234: mov        edi, dword ptr [ebp - 8]
481237: lea        eax, [ebp - 0x20]
48123a: push       edi
48123b: push       dword ptr [ebp - 0xc]
48123e: push       eax
48123f: call       0x4819d0
481244: add        esp, 0xc
481247: test       eax, eax
481249: je         0x4814d6
48124f: push       edi
481250: lea        ecx, [esi + 0x30]
481253: push       eax
481254: push       ecx
481255: call       0x4819d0
48125a: add        esp, 0xc
48125d: test       eax, eax
48125f: je         0x4814d6
481265: push       edi
481266: push       eax
481267: lea        eax, [esi + 0x40]
48126a: push       eax
48126b: call       0x4819d0
481270: add        esp, 0xc
481273: test       eax, eax
481275: je         0x4814d6
48127b: mov        edi, dword ptr [ebp - 0x18]
48127e: lea        eax, [ebp - 0x10]
481281: push       edi
481282: push       dword ptr [ebp - 0x1c]
481285: mov        dword ptr [esi + 0x10], 0
48128c: push       eax
48128d: mov        dword ptr [esi + 0x14], 0x4b623a
481294: mov        dword ptr [esi + 0x18], 0x4b623b
48129b: call       0x4819d0
4812a0: mov        ebx, eax
4812a2: add        esp, 0xc
4812a5: test       ebx, ebx
4812a7: je         0x4814d6
4812ad: cmp        byte ptr [ebp - 3], 0
4812b1: jne        0x4812e5
4812b3: push       dword ptr [ebp - 8]
4812b6: lea        eax, [esi + 0x10]
4812b9: push       dword ptr [ebp - 0xc]
4812bc: push       eax
4812bd: call       0x4819d0
4812c2: add        esp, 0xc
4812c5: test       eax, eax
4812c7: je         0x4814d6
4812cd: push       edi
4812ce: lea        eax, [ebp - 0x10]
4812d1: push       ebx
4812d2: push       eax
4812d3: call       0x4819d0
4812d8: mov        ebx, eax
4812da: add        esp, 0xc
4812dd: test       ebx, ebx
4812df: je         0x4814d6
4812e5: movups     xmm0, xmmword ptr [ebp - 0x10]
4812e9: push       edi
4812ea: lea        eax, [esi + 0x30]
4812ed: push       ebx
4812ee: push       eax
4812ef: movups     xmmword ptr [esi + 0x20], xmm0
4812f3: call       0x4819d0
4812f8: push       edi
4812f9: push       eax
4812fa: lea        eax, [esi + 0x50]
4812fd: push       eax
4812fe: call       0x4819d0
481303: add        esp, 0x18
481306: test       eax, eax
481308: je         0x4814d6
48130e: push       edi
48130f: push       eax
481310: lea        eax, [ebp - 0x10]
481313: push       eax
481314: call       0x4819d0
481319: mov        ebx, eax
48131b: add        esp, 0xc
48131e: test       ebx, ebx
481320: je         0x4814d6
481326: push       dword ptr [ebp - 8]
481329: lea        ecx, [esi + 0x60]
48132c: push       dword ptr [ebp - 0xc]
48132f: push       ecx
481330: call       0x4819d0
481335: add        esp, 0xc
481338: test       eax, eax
48133a: je         0x4814d6
481340: push       dword ptr [ebp - 8]
481343: push       eax
481344: lea        eax, [esi + 0x70]
481347: push       eax
481348: call       0x4819d0
48134d: add        esp, 0xc
481350: test       eax, eax
481352: je         0x4814d6
481358: push       edi
481359: lea        eax, [esi + 0x80]
48135f: push       ebx
481360: push       eax
481361: call       0x4819d0
481366: add        esp, 0xc
481369: test       eax, eax
48136b: je         0x4814d6
481371: push       edi
481372: push       eax
481373: lea        eax, [esi + 0x90]
481379: push       eax
48137a: call       0x4819d0
48137f: mov        ebx, eax
481381: add        esp, 0xc
481384: test       ebx, ebx
481386: je         0x4814d6
48138c: push       dword ptr [esi + 0x98]
481392: lea        ecx, [esi + 0xa0]
481398: push       dword ptr [esi + 0x94]
48139e: push       ecx
48139f: call       0x4819d0
4813a4: add        esp, 0xc
4813a7: test       eax, eax
4813a9: je         0x4814d6
4813af: push       dword ptr [esi + 0x98]
4813b5: push       eax
4813b6: lea        eax, [esi + 0xb0]
4813bc: push       eax
4813bd: call       0x4819d0
4813c2: add        esp, 0xc
4813c5: test       eax, eax
4813c7: je         0x4814d6
4813cd: mov        byte ptr [esi + 0xdd], 0
4813d4: mov        byte ptr [esi + 0xcd], 0
4813db: mov        byte ptr [ebp - 3], 0
4813df: mov        byte ptr [esi + 0xed], 0
4813e6: mov        dword ptr [esi + 0xd0], 0
4813f0: mov        dword ptr [esi + 0xc0], 0
4813fa: mov        dword ptr [esi + 0xc8], 0x4bd14f
481404: mov        dword ptr [esi + 0xc4], 0x4bd14f
48140e: mov        dword ptr [esi + 0xd8], 0x4bd14f
481418: mov        dword ptr [esi + 0xd4], 0x4bd14f
481422: mov        dword ptr [esi + 0xe0], 0
48142c: mov        dword ptr [esi + 0xe8], 0x4bd14f
481436: mov        dword ptr [esi + 0xe4], 0x4bd14f
481440: cmp        ebx, edi
481442: jae        0x4814cd
481448: push       edi
481449: lea        eax, [ebp - 0x10]
48144c: push       ebx
48144d: push       eax
48144e: call       0x4819d0
481453: add        esp, 0xc
481456: test       eax, eax
481458: je         0x4814d6
48145a: mov        cl, byte ptr [ebp - 3]
48145d: cmp        cl, 1
481460: jne        0x481486
481462: movups     xmm0, xmmword ptr [ebp - 0x10]
481466: movups     xmmword ptr [esi + 0xc0], xmm0
48146d: cmp        eax, edi
48146f: jae        0x4814cd
481471: push       edi
481472: push       eax
481473: lea        eax, [ebp - 0x10]
481476: push       eax
481477: call       0x4819d0
48147c: add        esp, 0xc
48147f: test       eax, eax
481481: je         0x4814d6
481483: mov        cl, byte ptr [ebp - 3]
481486: cmp        cl, 2
481489: jne        0x4814af
48148b: movups     xmm0, xmmword ptr [ebp - 0x10]
48148f: movups     xmmword ptr [esi + 0xd0], xmm0
481496: cmp        eax, edi
481498: jae        0x4814cd
48149a: push       edi
48149b: push       eax
48149c: lea        eax, [ebp - 0x10]
48149f: push       eax
4814a0: call       0x4819d0
4814a5: add        esp, 0xc
4814a8: test       eax, eax
4814aa: je         0x4814d6
4814ac: mov        cl, byte ptr [ebp - 3]
4814af: cmp        cl, 3
4814b2: jne        0x4814cd
4814b4: push       dword ptr [ebp - 8]
4814b7: lea        eax, [esi + 0xe0]
4814bd: push       dword ptr [ebp - 0xc]
4814c0: push       eax
4814c1: call       0x4819d0
4814c6: add        esp, 0xc
4814c9: test       eax, eax
4814cb: je         0x4814d6
4814cd: pop        edi
4814ce: pop        esi
4814cf: xor        eax, eax
4814d1: pop        ebx
4814d2: mov        esp, ebp
4814d4: pop        ebp
4814d5: ret        
4814d6: pop        edi
4814d7: pop        esi
4814d8: or         eax, 0xffffffff
4814db: pop        ebx
4814dc: mov        esp, ebp
4814de: pop        ebp
4814df: ret        
4814e0: push       ebp
4814e1: mov        ebp, esp
4814e3: sub        esp, 0x114
4814e9: mov        eax, dword ptr [ebp + 8]
4814ec: push       ebx
4814ed: mov        ebx, dword ptr [ebp + 0xc]
4814f0: push       edi
4814f1: mov        edi, dword ptr [eax]
4814f3: mov        dword ptr [ebp - 0x14], edi
4814f6: cmp        byte ptr [edi + 0x89c], 0
4814fd: jne        0x48150b
4814ff: test       ebx, ebx
481501: je         0x48150b
481503: pop        edi
481504: xor        eax, eax
481506: pop        ebx
481507: mov        esp, ebp
481509: pop        ebp
48150a: ret        
48150b: push       dword ptr [ebp + 0x14]
48150e: lea        eax, [ebp - 0x114]
481514: push       dword ptr [ebp + 0x10]
481517: push       eax
481518: call       0x481200
48151d: add        esp, 0xc
481520: test       eax, eax
481522: je         0x48152f
481524: pop        edi
481525: mov        eax, 0x3c
48152a: pop        ebx
48152b: mov        esp, ebp
48152d: pop        ebp
48152e: ret        
48152f: lea        eax, [ebp - 0x94]
481535: push       esi
481536: push       eax
481537: call       0x4824c0
48153c: mov        esi, eax
48153e: add        esp, 4
481541: test       esi, esi
481543: je         0x4818f3
481549: cmp        byte ptr [edi + 0x89c], 0
481550: je         0x481562
481552: push       esi
481553: push       0x4bfa90
481558: push       ebx
481559: push       edi
48155a: call       0x441680
48155f: add        esp, 0x10
481562: test       ebx, ebx
481564: jne        0x481576
481566: push       esi
481567: push       ebx
481568: push       0x4c57b0
48156d: push       edi
48156e: call       0x447bb0
481573: add        esp, 0x10
481576: push       esi
481577: mov        esi, dword ptr [0x4d2298]
48157d: mov        ecx, esi
48157f: call       dword ptr [0x4cb9d8]
481585: call       esi
481587: lea        eax, [ebp - 0xc4]
48158d: push       eax
48158e: call       0x4824c0
481593: mov        esi, eax
481595: add        esp, 8
481598: test       esi, esi
48159a: je         0x4818f3
4815a0: cmp        byte ptr [edi + 0x89c], 0
4815a7: je         0x4815b9
4815a9: push       esi
4815aa: push       0x4c08f4
4815af: push       ebx
4815b0: push       edi
4815b1: call       0x441680
4815b6: add        esp, 0x10
4815b9: test       ebx, ebx
4815bb: jne        0x4815cc
4815bd: push       esi
4815be: push       0x4c5824
4815c3: push       edi
4815c4: call       0x447bb0
4815c9: add        esp, 0xc
4815cc: push       esi
4815cd: mov        esi, dword ptr [0x4d2298]
4815d3: mov        ecx, esi
4815d5: call       dword ptr [0x4cb9d8]
4815db: call       esi
4815dd: mov        edx, dword ptr [ebp - 0x100]
4815e3: xor        ecx, ecx
4815e5: mov        esi, dword ptr [ebp - 0xfc]
4815eb: add        esp, 4
4815ee: mov        dword ptr [ebp - 4], ecx
4815f1: cmp        edx, esi
4815f3: jae        0x481605
4815f5: movzx      eax, byte ptr [edx]
4815f8: inc        edx
4815f9: shl        ecx, 8
4815fc: or         ecx, eax
4815fe: cmp        edx, esi
481600: jb         0x4815f5
481602: mov        dword ptr [ebp - 4], ecx
481605: cmp        byte ptr [edi + 0x89c], 0
48160c: je         0x48164d
48160e: push       ecx
48160f: push       0x4bf4b0
481614: call       0x44afd0
481619: mov        esi, eax
48161b: add        esp, 8
48161e: test       esi, esi
481620: je         0x4818f3
481626: push       esi
481627: push       0x4c0ec0
48162c: push       ebx
48162d: push       edi
48162e: call       0x441680
481633: add        esp, 0x10
481636: push       esi
481637: mov        esi, dword ptr [0x4d2298]
48163d: mov        ecx, esi
48163f: call       dword ptr [0x4cb9d8]
481645: call       esi
481647: mov        ecx, dword ptr [ebp - 4]
48164a: add        esp, 4
48164d: test       ebx, ebx
48164f: jne        0x481664
481651: push       ecx
481652: lea        eax, [ecx + 1]
481655: push       eax
481656: push       0x4c67cc
48165b: push       edi
48165c: call       0x447bb0
481661: add        esp, 0x10
481664: lea        eax, [ebp - 0xf4]
48166a: push       0
48166c: push       eax
48166d: call       0x4821d0
481672: mov        esi, eax
481674: add        esp, 8
481677: test       esi, esi
481679: je         0x4818f3
48167f: cmp        byte ptr [edi + 0x89c], 0
481686: je         0x481698
481688: push       esi
481689: push       0x4c0a30
48168e: push       ebx
48168f: push       edi
481690: call       0x441680
481695: add        esp, 0x10
481698: test       ebx, ebx
48169a: jne        0x4816ab
48169c: push       esi
48169d: push       0x4c5834
4816a2: push       edi
4816a3: call       0x447bb0
4816a8: add        esp, 0xc
4816ab: push       esi
4816ac: mov        esi, dword ptr [0x4d2298]
4816b2: mov        ecx, esi
4816b4: call       dword ptr [0x4cb9d8]
4816ba: call       esi
4816bc: push       dword ptr [ebp - 0xdc]
4816c2: lea        eax, [ebp - 0x24]
4816c5: push       dword ptr [ebp - 0xe0]
4816cb: push       eax
4816cc: call       0x4825b0
4816d1: mov        esi, eax
4816d3: add        esp, 0x10
4816d6: test       esi, esi
4816d8: je         0x4818f3
4816de: cmp        byte ptr [edi + 0x89c], 0
4816e5: je         0x4816f7
4816e7: push       esi
4816e8: push       0x4c102c
4816ed: push       ebx
4816ee: push       edi
4816ef: call       0x441680
4816f4: add        esp, 0x10
4816f7: test       ebx, ebx
4816f9: jne        0x48170a
4816fb: push       esi
4816fc: push       0x4c589c
481701: push       edi
481702: call       0x447bb0
481707: add        esp, 0xc
48170a: push       esi
48170b: mov        esi, dword ptr [0x4d2298]
481711: mov        ecx, esi
481713: call       dword ptr [0x4cb9d8]
481719: call       esi
48171b: lea        eax, [ebp - 0xb4]
481721: push       0
481723: push       eax
481724: call       0x4821d0
481729: mov        esi, eax
48172b: add        esp, 0xc
48172e: test       esi, esi
481730: je         0x4818f3
481736: cmp        byte ptr [edi + 0x89c], 0
48173d: je         0x48174f
48173f: push       esi
481740: push       0x4c1798
481745: push       ebx
481746: push       edi
481747: call       0x441680
48174c: add        esp, 0x10
48174f: test       ebx, ebx
481751: jne        0x481762
481753: push       esi
481754: push       0x4c58b8
481759: push       edi
48175a: call       0x447bb0
48175f: add        esp, 0xc
481762: push       esi
481763: mov        esi, dword ptr [0x4d2298]
481769: mov        ecx, esi
48176b: call       dword ptr [0x4cb9d8]
481771: call       esi
481773: lea        eax, [ebp - 0xa4]
481779: push       0
48177b: push       eax
48177c: call       0x4821d0
481781: mov        esi, eax
481783: add        esp, 0xc
481786: test       esi, esi
481788: je         0x4818f3
48178e: cmp        byte ptr [edi + 0x89c], 0
481795: je         0x4817a7
481797: push       esi
481798: push       0x4c17a4
48179d: push       ebx
48179e: push       edi
48179f: call       0x441680
4817a4: add        esp, 0x10
4817a7: test       ebx, ebx
4817a9: jne        0x4817ba
4817ab: push       esi
4817ac: push       0x4c58cc
4817b1: push       edi
4817b2: call       0x447bb0
4817b7: add        esp, 0xc
4817ba: push       esi
4817bb: mov        esi, dword ptr [0x4d2298]
4817c1: mov        ecx, esi
4817c3: call       dword ptr [0x4cb9d8]
4817c9: call       esi
4817cb: push       dword ptr [ebp - 0x6c]
4817ce: lea        eax, [ebp - 0x24]
4817d1: push       dword ptr [ebp - 0x70]
4817d4: push       eax
4817d5: call       0x4825b0
4817da: mov        esi, eax
4817dc: add        esp, 0x10
4817df: test       esi, esi
4817e1: je         0x4818f3
4817e7: cmp        byte ptr [edi + 0x89c], 0
4817ee: je         0x481800
4817f0: push       esi
4817f1: push       0x4c1014
4817f6: push       ebx
4817f7: push       edi
4817f8: call       0x441680
4817fd: add        esp, 0x10
481800: test       ebx, ebx
481802: jne        0x481813
481804: push       esi
481805: push       0x4c587c
48180a: push       edi
48180b: call       0x447bb0
481810: add        esp, 0xc
481813: lea        eax, [ebp - 0x64]
... (151 more instructions in this function)
```

## Function #50 @ `0x443d00` — 642 insns, 2129 B

```asm
443d00: push       ebp
443d01: mov        ebp, esp
443d03: sub        esp, 0x20
443d06: push       esi
443d07: lea        eax, [ebp - 0x10]
443d0a: push       edi
443d0b: push       eax
443d0c: call       0x453f90
443d11: mov        esi, dword ptr [ebp + 8]
443d14: mov        edi, eax
443d16: sub        esp, 0xc
443d19: mov        ecx, esp
443d1b: sub        esp, 0x10
443d1e: mov        eax, esp
443d20: movups     xmm0, xmmword ptr [edi]
443d23: mov        edx, dword ptr [esi + 0xcc0]
443d29: movups     xmmword ptr [ebp - 0x20], xmm0
443d2d: movups     xmm0, xmmword ptr [edx + 0x20]
443d31: movups     xmmword ptr [ecx], xmm0
443d34: movups     xmm0, xmmword ptr [edi]
443d37: movups     xmmword ptr [eax], xmm0
443d3a: call       0x454040
443d3f: add        esp, 0x20
443d42: test       edx, edx
443d44: jl         0x443daa
443d46: jg         0x443d4f
443d48: cmp        eax, 0x3e8
443d4d: jb         0x443daa
443d4f: push       0x443cd0
443d54: lea        eax, [ebp - 8]
443d57: mov        dword ptr [ebp - 8], esi
443d5a: push       eax
443d5b: push       dword ptr [esi + 0xcc0]
443d61: mov        dword ptr [ebp - 4], 0
443d68: push       esi
443d69: call       0x4404a0
443d6e: add        esp, 0x10
443d71: test       al, al
443d73: je         0x443d9c
443d75: push       1
443d77: push       dword ptr [ebp - 4]
443d7a: push       esi
443d7b: call       0x442bd0
443d80: push       0x443cd0
443d85: lea        eax, [ebp - 8]
443d88: push       eax
443d89: push       dword ptr [esi + 0xcc0]
443d8f: push       esi
443d90: call       0x4404a0
443d95: add        esp, 0x1c
443d98: test       al, al
443d9a: jne        0x443d75
443d9c: mov        eax, dword ptr [esi + 0xcc0]
443da2: movups     xmm0, xmmword ptr [ebp - 0x20]
443da6: movups     xmmword ptr [eax + 0x20], xmm0
443daa: pop        edi
443dab: pop        esi
443dac: mov        esp, ebp
443dae: pop        ebp
443daf: ret        
443db0: push       ebp
443db1: mov        ebp, esp
443db3: sub        esp, 0x18
443db6: push       ebx
443db7: mov        ebx, dword ptr [ebp + 8]
443dba: push       esi
443dbb: push       edi
443dbc: mov        edi, dword ptr [ebp + 0xc]
443dbf: xor        esi, esi
443dc1: push       edi
443dc2: push       ebx
443dc3: mov        dword ptr [ebp - 8], esi
443dc6: mov        byte ptr [ebp - 3], 0
443dca: call       0x443a30
443dcf: add        esp, 8
443dd2: test       eax, eax
443dd4: setne      al
443dd7: test       byte ptr [ebx + 0xd60], 0x28
443dde: mov        byte ptr [ebp - 1], al
443de1: je         0x443df3
443de3: mov        eax, dword ptr [edi + 0x540]
443de9: test       byte ptr [eax + 0x40], 3
443ded: je         0x443df3
443def: mov        al, 1
443df1: jmp        0x443df5
443df3: xor        al, al
443df5: cmp        byte ptr [edi + 0x509], 0
443dfc: mov        byte ptr [ebp - 4], al
443dff: je         0x443e1c
443e01: test       byte ptr [ebx + 0xd70], 0x28
443e08: je         0x443e1c
443e0a: mov        eax, dword ptr [edi + 0x540]
443e10: test       byte ptr [eax + 0x40], 3
443e14: je         0x443e1c
443e16: mov        byte ptr [ebp - 2], 1
443e1a: jmp        0x443e21
443e1c: xor        al, al
443e1e: mov        byte ptr [ebp - 2], al
443e21: mov        eax, dword ptr [ebp + 0x14]
443e24: mov        byte ptr [eax], 0
443e27: mov        eax, dword ptr [ebp + 0x18]
443e2a: mov        byte ptr [eax], 0
443e2d: lea        eax, [ebp - 0x14]
443e30: push       eax
443e31: push       dword ptr [ebx + 0xcc0]
443e37: push       edi
443e38: call       0x440170
443e3d: mov        esi, eax
443e3f: add        esp, 0xc
443e42: mov        dword ptr [ebp - 0x18], esi
443e45: test       esi, esi
443e47: je         0x44451c
443e4d: cmp        dword ptr [esi], 2
443e50: mov        eax, 0x4bf3c8
443e55: mov        ecx, 0x4bf4b4
443e5a: cmovne     ecx, eax
443e5d: push       ecx
443e5e: push       esi
443e5f: push       dword ptr [ebp - 0x14]
443e62: push       0x4c63b4
443e67: push       ebx
443e68: call       0x447bb0
443e6d: mov        dl, byte ptr [ebp - 1]
443e70: add        esp, 0x14
443e73: test       dl, dl
443e75: je         0x443f05
443e7b: mov        eax, dword ptr [esi]
443e7d: test       eax, eax
443e7f: jne        0x443ec1
443e81: cmp        byte ptr [ebx + 0xb14], al
443e87: je         0x443eac
443e89: push       0x4c5364
443e8e: push       ebx
443e8f: call       0x447bb0
443e94: mov        eax, dword ptr [ebp + 0x18]
443e97: push       ebx
443e98: mov        byte ptr [eax], 1
443e9b: call       0x440210
443ea0: add        esp, 0xc
443ea3: xor        al, al
443ea5: pop        edi
443ea6: pop        esi
443ea7: pop        ebx
443ea8: mov        esp, ebp
443eaa: pop        ebp
443eab: ret        
443eac: push       0x4c67e8
443eb1: push       ebx
443eb2: call       0x447bb0
443eb7: mov        eax, dword ptr [esi]
443eb9: add        esp, 8
443ebc: xor        dl, dl
443ebe: mov        byte ptr [ebp - 1], dl
443ec1: cmp        eax, 2
443ec4: jne        0x443eed
443ec6: push       dword ptr [ebx + 0x78]
443ec9: call       0x439310
443ece: add        esp, 4
443ed1: test       al, al
443ed3: jne        0x443eea
443ed5: push       0x4c6bd8
443eda: push       ebx
443edb: call       0x447bb0
443ee0: add        esp, 8
443ee3: xor        dl, dl
443ee5: mov        byte ptr [ebp - 1], dl
443ee8: jmp        0x443eed
443eea: mov        dl, byte ptr [ebp - 1]
443eed: cmp        dword ptr [esi], -1
443ef0: jne        0x443f05
443ef2: push       0x4c6bac
443ef7: push       ebx
443ef8: call       0x447bb0
443efd: add        esp, 8
443f00: xor        dl, dl
443f02: mov        byte ptr [ebp - 1], dl
443f05: mov        esi, dword ptr [esi + 8]
443f08: mov        dword ptr [ebp - 0xc], esi
443f0b: test       esi, esi
443f0d: je         0x44451c
443f13: mov        eax, dword ptr [ebp - 0xc]
443f16: xor        ecx, ecx
443f18: mov        esi, dword ptr [esi]
443f1a: mov        dword ptr [ebp - 0x10], ecx
443f1d: mov        eax, dword ptr [eax + 8]
443f20: mov        dword ptr [ebp - 0xc], eax
443f23: cmp        byte ptr [esi + 0x51b], cl
443f29: jne        0x4444bb
443f2f: cmp        byte ptr [esi + 0x500], cl
443f35: jne        0x4444bb
443f3b: mov        eax, dword ptr [ebp - 0x18]
443f3e: cmp        dword ptr [eax], 2
443f41: jne        0x443f4c
443f43: mov        ecx, dword ptr [esi + 0x5d4]
443f49: mov        dword ptr [ebp - 0x10], ecx
443f4c: test       dl, dl
443f4e: jne        0x443f9f
443f50: test       ecx, ecx
443f52: jne        0x4444bb
443f58: cmp        byte ptr [esi + 0x2c4], cl
443f5e: jne        0x443f79
443f60: push       dword ptr [esi + 0x2b0]
443f66: push       0x4c5cd4
443f6b: push       ebx
443f6c: call       0x447bb0
443f71: add        esp, 0xc
443f74: jmp        0x4444b8
443f79: cmp        dword ptr [esi + 0x420], -1
443f80: jne        0x443f9f
443f82: push       dword ptr [esi + 0x2b0]
443f88: mov        byte ptr [ebp - 3], 1
443f8c: push       0x4c5ca4
443f91: push       ebx
443f92: call       0x447bb0
443f97: add        esp, 0xc
443f9a: jmp        0x4444b8
443f9f: mov        ecx, dword ptr [edi + 0x7dc]
443fa5: mov        eax, dword ptr [esi + 0x7dc]
443fab: test       ecx, ecx
443fad: je         0x443ff8
443faf: test       eax, eax
443fb1: je         0x4444bb
443fb7: mov        dl, byte ptr [ecx]
443fb9: cmp        dl, byte ptr [eax]
443fbb: jne        0x443fd7
443fbd: test       dl, dl
443fbf: je         0x443fd3
443fc1: mov        dl, byte ptr [ecx + 1]
443fc4: cmp        dl, byte ptr [eax + 1]
443fc7: jne        0x443fd7
443fc9: add        ecx, 2
443fcc: add        eax, 2
443fcf: test       dl, dl
443fd1: jne        0x443fb7
443fd3: xor        eax, eax
443fd5: jmp        0x443fdc
443fd7: sbb        eax, eax
443fd9: or         eax, 1
443fdc: test       eax, eax
443fde: jne        0x4444b8
443fe4: mov        al, byte ptr [edi + 0x7e0]
443fea: cmp        al, byte ptr [esi + 0x7e0]
443ff0: jne        0x4444b8
443ff6: jmp        0x444000
443ff8: test       eax, eax
443ffa: jne        0x4444bb
444000: mov        ecx, dword ptr [esi + 0x540]
444006: mov        edx, dword ptr [edi + 0x540]
44400c: mov        eax, dword ptr [ecx + 0x44]
44400f: xor        eax, dword ptr [edx + 0x44]
444012: test       al, 1
444014: je         0x444037
444016: push       dword ptr [ecx + 0x40]
444019: call       0x443600
44401e: add        esp, 4
444021: cmp        eax, dword ptr [edx + 0x40]
444024: jne        0x4444b8
44402a: cmp        byte ptr [esi + 0x7e1], 0
444031: je         0x4444b8
444037: mov        al, byte ptr [edi + 0x506]
44403d: cmp        al, byte ptr [esi + 0x506]
444043: jne        0x4444b8
444049: mov        al, byte ptr [edi + 0x507]
44404f: cmp        al, byte ptr [esi + 0x507]
444055: jne        0x4444b8
44405b: test       al, al
44405d: je         0x44407d
44405f: lea        eax, [esi + 0x324]
444065: push       eax
444066: lea        eax, [edi + 0x324]
44406c: push       eax
44406d: call       0x443ac0
444072: add        esp, 8
444075: test       al, al
444077: je         0x4444b8
44407d: mov        al, byte ptr [edi + 0x503]
444083: cmp        al, byte ptr [esi + 0x503]
444089: jne        0x4444b8
44408f: mov        al, byte ptr [edi + 0x504]
444095: cmp        al, byte ptr [esi + 0x504]
44409b: jne        0x4444b8
4440a1: cmp        byte ptr [edi + 0x506], 0
4440a8: je         0x444145
4440ae: lea        eax, [esi + 0x344]
4440b4: push       eax
4440b5: lea        eax, [edi + 0x344]
4440bb: push       eax
4440bc: call       0x443a80
4440c1: add        esp, 8
4440c4: test       al, al
4440c6: je         0x4444b8
4440cc: mov        al, byte ptr [edi + 0x50f]
4440d2: cmp        al, byte ptr [esi + 0x50f]
4440d8: jne        0x4444b8
4440de: cmp        dword ptr [edi + 0x358], 2
4440e5: jne        0x444145
4440e7: mov        eax, dword ptr [edi + 0x540]
4440ed: test       byte ptr [eax + 0x44], 1
4440f1: je         0x44411a
4440f3: lea        eax, [esi + 0x4d0]
4440f9: push       eax
4440fa: lea        eax, [edi + 0x4d0]
444100: push       eax
444101: call       0x440da0
444106: add        esp, 8
444109: test       al, al
44410b: je         0x4444b8
444111: cmp        dword ptr [esi + 0x480], 2
444118: jmp        0x44413f
44411a: lea        eax, [esi + 0x4a4]
444120: push       eax
444121: lea        eax, [edi + 0x4a4]
444127: push       eax
444128: call       0x440da0
44412d: add        esp, 8
444130: test       al, al
444132: je         0x4444b8
444138: cmp        dword ptr [esi + 0x460], 2
44413f: jne        0x4444b8
444145: mov        dl, byte ptr [ebp - 1]
444148: mov        eax, dword ptr [esi]
44414a: test       dl, dl
44414c: jne        0x444152
44414e: test       eax, eax
444150: jmp        0x44415e
444152: test       eax, eax
444154: je         0x444164
444156: mov        ecx, dword ptr [edi]
444158: mov        eax, dword ptr [eax + 0x78]
44415b: cmp        eax, dword ptr [ecx + 0x78]
44415e: jne        0x4444bb
444164: mov        ecx, dword ptr [edi + 0x7c4]
44416a: test       ecx, ecx
44416c: jne        0x444177
44416e: cmp        word ptr [edi + 0x7c8], cx
444175: je         0x4441dd
444177: mov        ax, word ptr [esi + 0x7c8]
44417e: cmp        ax, word ptr [edi + 0x7c8]
444185: jne        0x4444bb
44418b: mov        eax, dword ptr [esi + 0x7cc]
444191: cmp        eax, dword ptr [edi + 0x7cc]
444197: jne        0x4444bb
44419d: test       ecx, ecx
44419f: je         0x4441dd
4441a1: mov        eax, dword ptr [esi + 0x7c4]
4441a7: test       eax, eax
4441a9: je         0x4444bb
4441af: nop        
4441b0: mov        dl, byte ptr [eax]
4441b2: cmp        dl, byte ptr [ecx]
4441b4: jne        0x4441d0
4441b6: test       dl, dl
4441b8: je         0x4441cc
4441ba: mov        dl, byte ptr [eax + 1]
4441bd: cmp        dl, byte ptr [ecx + 1]
4441c0: jne        0x4441d0
4441c2: add        eax, 2
4441c5: add        ecx, 2
4441c8: test       dl, dl
4441ca: jne        0x4441b0
4441cc: xor        eax, eax
4441ce: jmp        0x4441d5
4441d0: sbb        eax, eax
4441d2: or         eax, 1
4441d5: test       eax, eax
4441d7: jne        0x4444b8
4441dd: mov        ecx, dword ptr [edi + 0x540]
4441e3: mov        ebx, dword ptr [ecx + 0x44]
4441e6: test       bl, bl
4441e8: js         0x444263
4441ea: mov        ecx, dword ptr [esi + 0x3d8]
4441f0: mov        eax, dword ptr [edi + 0x3d8]
4441f6: mov        dl, byte ptr [eax]
4441f8: cmp        dl, byte ptr [ecx]
4441fa: jne        0x444216
4441fc: test       dl, dl
4441fe: je         0x444212
444200: mov        dl, byte ptr [eax + 1]
444203: cmp        dl, byte ptr [ecx + 1]
444206: jne        0x444216
444208: add        eax, 2
44420b: add        ecx, 2
44420e: test       dl, dl
444210: jne        0x4441f6
444212: xor        eax, eax
444214: jmp        0x44421b
444216: sbb        eax, eax
444218: or         eax, 1
44421b: test       eax, eax
44421d: jne        0x4444b5
444223: mov        ecx, dword ptr [esi + 0x3dc]
444229: mov        eax, dword ptr [edi + 0x3dc]
44422f: nop        
444230: mov        dl, byte ptr [eax]
444232: cmp        dl, byte ptr [ecx]
444234: jne        0x444250
444236: test       dl, dl
444238: je         0x44424c
44423a: mov        dl, byte ptr [eax + 1]
44423d: cmp        dl, byte ptr [ecx + 1]
444240: jne        0x444250
444242: add        eax, 2
444245: add        ecx, 2
444248: test       dl, dl
44424a: jne        0x444230
44424c: xor        eax, eax
44424e: jmp        0x444255
444250: sbb        eax, eax
444252: or         eax, 1
444255: test       eax, eax
444257: jne        0x4444b5
44425d: mov        ecx, dword ptr [edi + 0x540]
444263: cmp        byte ptr [edi + 0x506], 0
44426a: je         0x44427e
44426c: test       bl, 1
44426f: jne        0x44427e
444271: cmp        byte ptr [edi + 0x50f], 0
444278: je         0x44436b
44427e: mov        eax, dword ptr [esi + 0x540]
444284: push       dword ptr [eax]
444286: push       dword ptr [ecx]
444288: call       0x44a850
44428d: add        esp, 8
444290: test       eax, eax
444292: jne        0x4442c1
444294: mov        eax, dword ptr [esi + 0x540]
44429a: push       dword ptr [eax + 0x40]
44429d: call       0x443600
4442a2: mov        ecx, dword ptr [edi + 0x540]
4442a8: add        esp, 4
4442ab: cmp        eax, dword ptr [ecx + 0x40]
4442ae: jne        0x4444b5
4442b4: cmp        byte ptr [esi + 0x7e1], 0
4442bb: je         0x4444b5
4442c1: cmp        byte ptr [edi + 0x503], 0
4442c8: je         0x4442e6
4442ca: push       dword ptr [esi + 0x31c]
4442d0: push       dword ptr [edi + 0x31c]
4442d6: call       0x44a850
4442db: add        esp, 8
4442de: test       eax, eax
4442e0: je         0x4444b5
4442e6: cmp        byte ptr [edi + 0x504], 0
4442ed: je         0x444301
4442ef: mov        eax, dword ptr [edi + 0x36c]
4442f5: cmp        eax, dword ptr [esi + 0x36c]
4442fb: jne        0x4444b5
444301: push       dword ptr [esi + 0x304]
444307: push       dword ptr [edi + 0x304]
44430d: call       0x44a850
444312: add        esp, 8
444315: test       eax, eax
444317: je         0x4444b5
44431d: mov        eax, dword ptr [edi + 0x368]
444323: cmp        eax, dword ptr [esi + 0x368]
444329: jne        0x4444b5
44432f: mov        eax, dword ptr [edi + 0x540]
444335: test       byte ptr [eax + 0x44], 1
444339: je         0x44436b
44433b: lea        eax, [esi + 0x4a4]
444341: push       eax
444342: lea        eax, [edi + 0x4a4]
444348: push       eax
444349: call       0x440da0
44434e: add        esp, 8
444351: test       al, al
444353: je         0x4444b5
444359: cmp        dword ptr [esi + 0x460], 2
444360: je         0x44436b
444362: mov        byte ptr [ebp - 3], 1
444366: jmp        0x4444b5
44436b: mov        bh, byte ptr [ebp - 4]
44436e: test       bh, bh
444370: je         0x4443fb
444376: mov        ecx, dword ptr [esi + 0x3d8]
44437c: mov        eax, dword ptr [edi + 0x3d8]
444382: mov        dl, byte ptr [eax]
444384: cmp        dl, byte ptr [ecx]
444386: jne        0x4443a2
444388: test       dl, dl
44438a: je         0x44439e
44438c: mov        dl, byte ptr [eax + 1]
44438f: cmp        dl, byte ptr [ecx + 1]
444392: jne        0x4443a2
444394: add        eax, 2
444397: add        ecx, 2
44439a: test       dl, dl
44439c: jne        0x444382
44439e: xor        eax, eax
4443a0: jmp        0x4443a7
4443a2: sbb        eax, eax
4443a4: or         eax, 1
4443a7: test       eax, eax
4443a9: jne        0x4443e0
4443ab: mov        ecx, dword ptr [esi + 0x3dc]
4443b1: mov        eax, dword ptr [edi + 0x3dc]
4443b7: mov        dl, byte ptr [eax]
4443b9: cmp        dl, byte ptr [ecx]
4443bb: jne        0x4443d7
4443bd: test       dl, dl
... (142 more instructions in this function)
```
