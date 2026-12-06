# svc.exe — main-loop work-item opcode -> handler map (Stage 71)

Loop span **0x4257a0..0x4276b0** (backedge).  
Scanned 1821 instructions; recorded 110 direct/IAT calls.  
Opcode-byte cmp back-window per call: **48 bytes**.  
Detection dispatcher helper VA: **0x413440** (24-event emitter, see Stage 63).  

## Methodology

For every `call <imm>` and `call dword ptr [IAT]` inside the loop body, we walked back up to 0x30 bytes looking for a byte-sized compare against a small immediate (`cmp al/bl/cl/dl, imm`, `cmp byte ptr [reg+0], imm`) — including dword-reg compares whose source was a prior `movzx reg, byte ptr [X+0]`. The matched immediate is treated as the opcode value; the following call is its handler. The walkback is cut off at any intervening `call` to prevent crossing another dispatch.

## Opcode -> handler map

**No strict byte-opcode cmp preceding a call was found in the loop body.**

Root cause: in the actual loop, [rec+0x00] is dereferenced as a DWORD (e.g. `004257c7: mov eax, dword ptr [eax]`) — a buffer-pointer field, not an 8-bit opcode. Stage 60's 48-access count at offset 0x00 was counting those DWORD reads, not byte-sized opcode cmps. The main loop is therefore not an opcode switch; it is a straight-line per-record pipeline where each iteration applies a fixed sequence of ~14 stage handlers to one work-item record. We fall back to classifying each distinct direct call target in the loop as a "stage handler" (stage index = first-appearance order).

| Stage | Call sites | Handler VA | Tags |
| ----- | ---------- | ---------- | ---- |
| 0 | 33 | 0x0044c724 | HELPER_FREE |
| 1 | 1 | 0x00416d10 | HELPER_MAP |
| 2 | 17 | 0x004049e0 | HELPER_STRING |
| 3 | 22 | 0x0044c6f4 | HELPER_ALLOC |
| 4 | 11 | 0x00485720 | HELPER_MEMCPY |
| 5 | 12 | 0x00402b50 | HELPER_STRING |
| 6 | 2 | 0x00428150 | HELPER_COMPOSITE |
| 7 | 4 | 0x00414430 | HELPER_FORMAT |
| 8 | 3 | 0x004139f0 | HELPER_VECTOR |
| 9 | 1 | 0x00413440 | DETECTION_DISPATCH |
| 10 | 1 | 0x0040a2a0 | HELPER_LOG |
| 11 | 2 | 0x00428c30 | HELPER_VECTOR |
| 12 | 1 | 0x00428fc0 | HELPER_VECTOR |

Distinct stage indices: **13**  
Strict byte-opcode cmp hits (opcodes_resolved): **0**  
Distinct handler VAs (across all opcodes): **13**  
Opcodes reaching dispatcher 0x413440: **1**  
Opcodes doing pipe I/O: **0**  
Opcodes doing telemetry: **0**  
Opcodes with UNKNOWN role: **0**  
Most-fired opcode: **0x0** (33 call sites)

## Per-handler disasm (first 0x200 B each)

### 0x00402b50 — tags: HELPER_STRING

- Primary handler for opcodes: 0x05
- Total call-site hits in loop: 12

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0044c6f4 | 2 |   |
| 0x00485720 | 1 |   |

```asm
00402b50: push     ebp
00402b51: mov      ebp, esp
00402b53: push     ebx
00402b54: push     edi
00402b55: push     esi
00402b56: push     eax
00402b57: mov      esi, ecx
00402b59: mov      edi, dword ptr [ebp + 8]
00402b5c: xorps    xmm0, xmm0
00402b5f: movsd    qword ptr [ecx + 0x10], xmm0
00402b64: xorps    xmm0, xmm0
00402b67: movups   xmmword ptr [ecx], xmm0
00402b6a: mov      ebx, dword ptr [edi + 0x10]
00402b6d: cmp      dword ptr [edi + 0x14], 0x10
00402b71: jb       0x402b75
00402b73: mov      edi, dword ptr [edi]
00402b75: test     ebx, ebx
00402b77: js       0x402bfd
00402b7d: cmp      ebx, 0xf
00402b80: ja       0x402b94
00402b82: mov      dword ptr [esi + 0x10], ebx
00402b85: mov      dword ptr [esi + 0x14], 0xf
00402b8c: movups   xmm0, xmmword ptr [edi]
00402b8f: movups   xmmword ptr [esi], xmm0
00402b92: jmp      0x402bf1
00402b94: mov      eax, ebx
00402b96: or       eax, 0xf
00402b99: cmp      eax, 0x17
00402b9c: mov      ecx, 0x16
00402ba1: cmovae   ecx, eax
00402ba4: cmp      eax, 0xfff
00402ba9: mov      dword ptr [ebp - 0x10], ecx
00402bac: jb       0x402bce
00402bae: lea      eax, [ecx + 0x24]
00402bb1: push     eax
00402bb2: call     0x44c6f4
00402bb7: add      esp, 4
00402bba: test     eax, eax
00402bbc: je       0x402c02
00402bbe: mov      ecx, eax
```

### 0x004049e0 — tags: HELPER_STRING

- Primary handler for opcodes: 0x02
- Total call-site hits in loop: 17

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x00485720 | 2 |   |
| 0x0044c6f4 | 2 |   |
| 0x0049c010 | 1 |   |

```asm
004049e0: push     ebp
004049e1: mov      ebp, esp
004049e3: push     ebx
004049e4: push     edi
004049e5: push     esi
004049e6: push     eax
004049e7: mov      esi, ecx
004049e9: mov      ebx, dword ptr [ebp + 8]
004049ec: xorps    xmm0, xmm0
004049ef: movsd    qword ptr [ecx + 0x10], xmm0
004049f4: xorps    xmm0, xmm0
004049f7: movups   xmmword ptr [ecx], xmm0
004049fa: push     ebx
004049fb: call     0x49c010
00404a00: add      esp, 4
00404a03: test     eax, eax
00404a05: js       0x404a9e
00404a0b: mov      edi, eax
00404a0d: cmp      eax, 0xf
00404a10: ja       0x404a2d
00404a12: mov      dword ptr [esi + 0x10], edi
00404a15: mov      dword ptr [esi + 0x14], 0xf
00404a1c: push     edi
00404a1d: push     ebx
00404a1e: push     esi
00404a1f: call     0x485720
00404a24: add      esp, 0xc
00404a27: mov      byte ptr [esi + edi], 0
00404a2b: jmp      0x404a92
00404a2d: mov      eax, edi
00404a2f: or       eax, 0xf
00404a32: cmp      eax, 0x17
00404a35: mov      ecx, 0x16
00404a3a: cmovae   ecx, eax
00404a3d: cmp      eax, 0xfff
00404a42: jb       0x404a67
00404a44: mov      dword ptr [ebp - 0x10], ecx
00404a47: lea      eax, [ecx + 0x24]
00404a4a: push     eax
00404a4b: call     0x44c6f4
```

### 0x0040a2a0 — tags: HELPER_LOG

- Primary handler for opcodes: 0x0a
- Total call-site hits in loop: 1

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x00413ed0 | 1 |   |
| 0x0040d6e0 | 1 |   |
| 0x0040d7c0 | 1 |   |
| 0x00409040 | 1 |   |
| 0x00406360 | 1 |   |
| 0x0044c724 | 1 |   |

```asm
0040a2a0: push     ebp
0040a2a1: mov      ebp, esp
0040a2a3: push     ebx
0040a2a4: push     edi
0040a2a5: push     esi
0040a2a6: sub      esp, 0xbc
0040a2ac: mov      dword ptr [ebp - 0x1c], esp
0040a2af: mov      dword ptr [ebp - 0x10], 0xffffffff
0040a2b6: lea      eax, [ebp - 0x18]
0040a2b9: mov      dword ptr [ebp - 0x14], 0x40d5a0
0040a2c0: mov      ecx, dword ptr fs:[0]
0040a2c7: mov      dword ptr [ebp - 0x18], ecx
0040a2ca: mov      dword ptr fs:[0], eax
0040a2d0: xorps    xmm0, xmm0
0040a2d3: movups   xmmword ptr [ebp - 0xb0], xmm0
0040a2da: mov      dword ptr [ebp - 0xa0], 0
0040a2e4: mov      dword ptr [ebp - 0x9c], 7
0040a2ee: mov      dword ptr [ebp - 0x10], 0
0040a2f5: push     0
0040a2f7: push     0x40b930
0040a2fc: push     0x4d4468
0040a301: call     0x413ed0
0040a306: add      esp, 0xc
0040a309: mov      ecx, dword ptr [ebp + 0xc]
0040a30c: mov      eax, dword ptr [0x4d4430]
0040a311: lea      edx, [eax - 1]
0040a314: cmp      edx, 2
0040a317: jb       0x40a32b
0040a319: cmp      eax, 3
0040a31c: je       0x40a3ce
0040a322: cmp      eax, 7
0040a325: jne      0x40a59b
0040a32b: lea      eax, [ebp - 0xb0]
0040a331: push     eax
0040a332: push     0x4d4438
0040a337: call     0x40d6e0
0040a33c: add      esp, 8
0040a33f: test     al, al
0040a341: je       0x40a59b
0040a347: mov      eax, dword ptr [ebp + 8]
```

### 0x00413440 — tags: DETECTION_DISPATCH

- Primary handler for opcodes: 0x09
- Total call-site hits in loop: 1

String references:

- 0x004b0bd7: `riverInitResult`
- 0x004b0bc7: `AntiCheat.Info.DriverInitResult`
- 0x004b0b22: `inationAbnormal`
- 0x004b0b18: `g.GameTerminationAbnormal`
- 0x004b0b08: `AntiCheat.Warning.GameTerminationAbnormal`
- 0x004b0c99: `r.Theia`
- 0x004b0c8b: `AntiCheat.Error.Theia`
- 0x004b0abe: `onError`
- 0x004b0ab1: `GameApplicationError`
- 0x004b0aa1: `AntiCheat.Error.GameApplicationError`
- 0x004b0c39: `riverUnloadDuration`
- 0x004b0c29: `AntiCheat.Info.DriverUnloadDuration`

```asm
00413440: push     ebp
00413441: mov      ebp, esp
00413443: push     esi
00413444: sub      esp, 0x30
00413447: mov      esi, dword ptr [ebp + 8]
0041344a: mov      eax, dword ptr [ebp + 0xc]
0041344d: mov      ecx, dword ptr [0x4d2340]
00413453: xor      ecx, ebp
00413455: mov      dword ptr [ebp - 8], ecx
00413458: mov      eax, dword ptr [eax]
0041345a: cmp      eax, 0xa
0041345d: jle      0x4134a3
0041345f: cmp      eax, 0x10
00413462: jg       0x4134f2
00413468: cmp      eax, 0xd
0041346b: jg       0x413577
00413471: cmp      eax, 0xb
00413474: je       0x4136f6
0041347a: cmp      eax, 0xc
0041347d: je       0x413678
00413483: cmp      eax, 0xd
00413486: jne      0x4137c0
0041348c: movups   xmm0, xmmword ptr [0x4b0bd7]
00413493: movups   xmmword ptr [ebp - 0x24], xmm0
00413497: movups   xmm0, xmmword ptr [0x4b0bc7]
0041349e: jmp      0x4137d2
004134a3: cmp      eax, 4
004134a6: jle      0x41352f
004134ac: cmp      eax, 7
004134af: jg       0x4135e6
004134b5: cmp      eax, 5
004134b8: je       0x41378d
004134be: cmp      eax, 6
004134c1: je       0x41375a
004134c7: cmp      eax, 7
004134ca: jne      0x4137c0
004134d0: movups   xmm0, xmmword ptr [0x4b0b22]
004134d7: movups   xmmword ptr [ebp - 0x1a], xmm0
004134db: movups   xmm0, xmmword ptr [0x4b0b18]
004134e2: movups   xmmword ptr [ebp - 0x24], xmm0
```

### 0x004139f0 — tags: HELPER_VECTOR

- Primary handler for opcodes: 0x08
- Total call-site hits in loop: 3

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0044c6f4 | 2 |   |
| 0x00402b50 | 2 |   |

```asm
004139f0: push     ebp
004139f1: mov      ebp, esp
004139f3: push     ebx
004139f4: push     edi
004139f5: push     esi
004139f6: sub      esp, 0x40
004139f9: mov      dword ptr [ebp - 0x24], ecx
004139fc: mov      eax, dword ptr [ebp + 8]
004139ff: mov      dword ptr [ebp - 0x1c], esp
00413a02: mov      dword ptr [ebp - 0x10], 0xffffffff
00413a09: lea      ecx, [ebp - 0x18]
00413a0c: mov      dword ptr [ebp - 0x14], 0x413d00
00413a13: mov      edx, dword ptr fs:[0]
00413a1a: mov      dword ptr [ebp - 0x18], edx
00413a1d: mov      dword ptr fs:[0], ecx
00413a24: test     eax, eax
00413a26: je       0x413af2
00413a2c: cmp      eax, 0x4ec4ec5
00413a31: jae      0x413b05
00413a37: imul     esi, eax, 0x34
00413a3a: cmp      eax, 0x4f
00413a3d: jb       0x413a5f
00413a3f: lea      eax, [esi + 0x23]
00413a42: mov      dword ptr [esp], eax
00413a45: call     0x44c6f4
00413a4a: test     eax, eax
00413a4c: je       0x413b0a
00413a52: mov      edi, eax
00413a54: add      edi, 0x23
00413a57: and      edi, 0xffffffe0
00413a5a: mov      dword ptr [edi - 4], eax
00413a5d: jmp      0x413a69
00413a5f: mov      dword ptr [esp], esi
00413a62: call     0x44c6f4
00413a67: mov      edi, eax
00413a69: mov      eax, dword ptr [ebp + 0x10]
00413a6c: mov      ecx, dword ptr [ebp + 0xc]
00413a6f: mov      edx, dword ptr [ebp - 0x24]
00413a72: mov      dword ptr [edx], edi
00413a74: mov      dword ptr [edx + 4], edi
```

### 0x00414430 — tags: HELPER_FORMAT

- Primary handler for opcodes: 0x07
- Total call-site hits in loop: 4

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x00415cc0 | 1 |   |
| 0x0048900f | 1 |   |

```asm
00414430: push     ebp
00414431: mov      ebp, esp
00414433: push     ebx
00414434: push     edi
00414435: push     esi
00414436: sub      esp, 8
00414439: mov      edi, dword ptr [ebp + 8]
0041443c: mov      ebx, dword ptr [ebp + 0x10]
0041443f: mov      eax, dword ptr [0x4d2340]
00414444: xor      eax, ebp
00414446: mov      dword ptr [ebp - 0x10], eax
00414449: lea      esi, [ebp + 0x14]
0041444c: mov      dword ptr [ebp - 0x14], esi
0041444f: call     0x415cc0
00414454: push     esi
00414455: push     0
00414457: push     ebx
00414458: push     -1
0041445a: push     dword ptr [ebp + 0xc]
0041445d: push     edi
0041445e: push     dword ptr [eax + 4]
00414461: push     dword ptr [eax]
00414463: call     0x48900f
00414468: add      esp, 0x20
0041446b: mov      ecx, eax
0041446d: test     eax, eax
0041446f: mov      eax, 0xffffffff
00414474: cmovns   eax, ecx
00414477: js       0x41447d
00414479: mov      byte ptr [edi + eax], 0
0041447d: mov      ecx, dword ptr [ebp - 0x10]
00414480: xor      ecx, ebp
00414482: mov      edx, dword ptr [0x4d2340]
00414488: cmp      edx, ecx
0041448a: jne      0x414494
0041448c: add      esp, 8
0041448f: pop      esi
00414490: pop      edi
00414491: pop      ebx
00414492: pop      ebp
```

### 0x00416d10 — tags: HELPER_MAP

- Primary handler for opcodes: 0x01
- Total call-site hits in loop: 1

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x00416f30 | 2 |   |
| 0x004cbf78 | 1 | KERNEL32.dll!FileTimeToSystemTime  |
| 0x00414430 | 1 |   |
| 0x00485ca0 | 1 |   |

IAT callees seen: KERNEL32.dll!FileTimeToSystemTime

String references:

- 0x004bbf0e: `%04d-%02d-%02dT%02d:%02d:%02d.%03dZ`

```asm
00416d10: push     ebp
00416d11: mov      ebp, esp
00416d13: push     ebx
00416d14: push     edi
00416d15: push     esi
00416d16: sub      esp, 0x3c
00416d19: mov      edi, dword ptr [ebp + 8]
00416d1c: mov      eax, dword ptr [ebp + 0x10]
00416d1f: mov      ecx, dword ptr [ebp + 0xc]
00416d22: mov      dword ptr [ebp - 0x1c], esp
00416d25: mov      dword ptr [ebp - 0x10], 0xffffffff
00416d2c: lea      edx, [ebp - 0x18]
00416d2f: mov      dword ptr [ebp - 0x14], 0x4170b0
00416d36: mov      esi, dword ptr fs:[0]
00416d3d: mov      dword ptr [ebp - 0x18], esi
00416d40: mov      dword ptr fs:[0], edx
00416d47: xorps    xmm0, xmm0
00416d4a: movups   xmmword ptr [edi], xmm0
00416d4d: mov      dword ptr [edi + 0x10], 0
00416d54: mov      dword ptr [edi + 0x14], 0xf
00416d5b: mov      edx, ecx
00416d5d: or       edx, eax
00416d5f: je       0x416e93
00416d65: mov      dword ptr [ebp - 0x48], ecx
00416d68: mov      dword ptr [ebp - 0x44], eax
00416d6b: lea      eax, [ebp - 0x40]
00416d6e: lea      ecx, [ebp - 0x48]
00416d71: push     eax
00416d72: push     ecx
00416d73: call     dword ptr [0x4cbf78]
00416d79: test     eax, eax
00416d7b: je       0x416e93
00416d81: mov      dword ptr [ebp - 0x10], 0
00416d88: sub      esp, 0x10
00416d8b: movzx    eax, byte ptr [ebp - 0x20]
00416d8f: mov      byte ptr [esp + 4], al
00416d93: mov      dword ptr [esp + 0xc], 0
00416d9b: mov      dword ptr [esp + 8], 0x20
00416da3: mov      dword ptr [esp], 0x20
00416daa: mov      ecx, edi
```

### 0x00428150 — tags: HELPER_COMPOSITE

- Primary handler for opcodes: 0x06
- Total call-site hits in loop: 2

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0044c724 | 2 |   |
| 0x00402b50 | 1 |   |
| 0x00414430 | 1 |   |
| 0x004049e0 | 1 |   |

```asm
00428150: push     ebp
00428151: mov      ebp, esp
00428153: push     ebx
00428154: push     edi
00428155: push     esi
00428156: sub      esp, 0x50
00428159: mov      edi, ecx
0042815b: mov      esi, dword ptr [ebp + 0xc]
0042815e: mov      eax, dword ptr [ebp + 8]
00428161: mov      dword ptr [ebp - 0x1c], esp
00428164: mov      dword ptr [ebp - 0x10], 0xffffffff
0042816b: lea      ecx, [ebp - 0x18]
0042816e: mov      dword ptr [ebp - 0x14], 0x42a180
00428175: mov      edx, dword ptr fs:[0]
0042817c: mov      dword ptr [ebp - 0x18], edx
0042817f: mov      dword ptr fs:[0], ecx
00428186: mov      ecx, edi
00428188: push     eax
00428189: call     0x402b50
0042818e: lea      eax, [edi + 0x18]
00428191: mov      dword ptr [ebp - 0x24], eax
00428194: xorps    xmm0, xmm0
00428197: movups   xmmword ptr [edi + 0x18], xmm0
0042819b: mov      dword ptr [edi + 0x28], 0
004281a2: mov      dword ptr [edi + 0x2c], 0xf
004281a9: mov      dword ptr [ebp - 0x20], edi
004281ac: mov      dword ptr [edi + 0x30], 1
004281b3: mov      dword ptr [ebp - 0x10], 0
004281ba: lea      eax, [ebp - 0x5c]
004281bd: push     esi
004281be: push     0x4bbbc4
004281c3: push     0x20
004281c5: push     eax
004281c6: call     0x414430
004281cb: add      esp, 0x10
004281ce: lea      ecx, [ebp - 0x3c]
004281d1: lea      eax, [ebp - 0x5c]
004281d4: push     eax
004281d5: call     0x4049e0
004281da: mov      ebx, dword ptr [ebp - 0x24]
```

### 0x00428c30 — tags: HELPER_VECTOR

- Primary handler for opcodes: 0x0b
- Total call-site hits in loop: 2

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0044c6f4 | 2 |   |

```asm
00428c30: push     ebp
00428c31: mov      ebp, esp
00428c33: push     ebx
00428c34: push     edi
00428c35: push     esi
00428c36: sub      esp, 0x28
00428c39: mov      esi, dword ptr [ecx]
00428c3b: mov      eax, dword ptr [ecx + 4]
00428c3e: sub      eax, esi
00428c40: sar      eax, 2
00428c43: imul     ebx, eax, 0xc4ec4ec5
00428c49: inc      ebx
00428c4a: mov      dword ptr [ebp - 0x10], ecx
00428c4d: mov      ecx, dword ptr [ecx + 8]
00428c50: sub      ecx, esi
00428c52: sar      ecx, 2
00428c55: imul     edx, ecx, 0xc4ec4ec5
00428c5b: mov      ecx, edx
00428c5d: shr      ecx, 1
00428c5f: mov      edi, 0x4ec4ec4
00428c64: sub      edi, ecx
00428c66: add      ecx, edx
00428c68: cmp      ecx, ebx
00428c6a: cmovbe   ecx, ebx
00428c6d: cmp      edx, edi
00428c6f: mov      edx, 0x4ec4ec4
00428c74: cmova    ecx, edx
00428c77: cmp      ecx, 0x4ec4ec5
00428c7d: jae      0x428fa0
00428c83: mov      edi, dword ptr [ebp + 8]
00428c86: mov      eax, edi
00428c88: sub      eax, esi
00428c8a: imul     edx, ecx, 0x34
00428c8d: mov      dword ptr [ebp - 0x18], edx
00428c90: test     ecx, ecx
00428c92: mov      dword ptr [ebp - 0x20], ebx
00428c95: je       0x428d4e
00428c9b: mov      esi, eax
00428c9d: cmp      ecx, 0x4f
00428ca0: jb       0x428ccc
```

### 0x00428fc0 — tags: HELPER_VECTOR

- Primary handler for opcodes: 0x0c
- Total call-site hits in loop: 1

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0044c6f4 | 2 |   |
| 0x00402b50 | 1 |   |
| 0x004139f0 | 1 |   |

```asm
00428fc0: push     ebp
00428fc1: mov      ebp, esp
00428fc3: push     ebx
00428fc4: push     edi
00428fc5: push     esi
00428fc6: sub      esp, 0x50
00428fc9: mov      dword ptr [ebp - 0x1c], esp
00428fcc: mov      dword ptr [ebp - 0x10], 0xffffffff
00428fd3: lea      eax, [ebp - 0x18]
00428fd6: mov      dword ptr [ebp - 0x14], 0x42a1a0
00428fdd: mov      edx, dword ptr fs:[0]
00428fe4: mov      dword ptr [ebp - 0x18], edx
00428fe7: mov      dword ptr fs:[0], eax
00428fed: mov      eax, dword ptr [ecx]
00428fef: mov      edx, dword ptr [ecx + 4]
00428ff2: sub      edx, eax
00428ff4: sar      edx, 2
00428ff7: imul     esi, edx, 0x38e38e39
00428ffd: inc      esi
00428ffe: mov      dword ptr [ebp - 0x28], ecx
00429001: mov      ecx, dword ptr [ecx + 8]
00429004: sub      ecx, eax
00429006: sar      ecx, 2
00429009: imul     ebx, ecx, 0x38e38e39
0042900f: mov      ecx, ebx
00429011: shr      ecx, 1
00429013: mov      edx, 0x71c71c7
00429018: sub      edx, ecx
0042901a: add      ecx, ebx
0042901c: cmp      ecx, esi
0042901e: mov      dword ptr [ebp - 0x48], esi
00429021: mov      edi, ecx
00429023: cmovbe   edi, esi
00429026: cmp      ebx, edx
00429028: mov      ecx, 0x71c71c7
0042902d: cmova    edi, ecx
00429030: cmp      edi, 0x71c71c8
00429036: jae      0x4293b0
0042903c: mov      edx, dword ptr [ebp + 8]
0042903f: mov      esi, edx
```

### 0x0044c6f4 — tags: HELPER_ALLOC

- Primary handler for opcodes: 0x03
- Total call-site hits in loop: 22

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x00492a20 | 1 |   |
| 0x0049b3e0 | 1 |   |

```asm
0044c6f4: push     ebp
0044c6f5: mov      ebp, esp
0044c6f7: jmp      0x44c706
0044c6f9: push     dword ptr [ebp + 8]
0044c6fc: call     0x492a20
0044c701: pop      ecx
0044c702: test     eax, eax
0044c704: je       0x44c715
0044c706: push     dword ptr [ebp + 8]
0044c709: call     0x49b3e0
0044c70e: pop      ecx
0044c70f: test     eax, eax
0044c711: je       0x44c6f9
0044c713: pop      ebp
0044c714: ret      
```

### 0x0044c724 — tags: HELPER_FREE

- Primary handler for opcodes: 0x00
- Total call-site hits in loop: 33

Direct callees from handler window:

| Target | Hits | IAT? |
| ------ | ---- | ---- |
| 0x0046a122 | 1 |   |

```asm
0044c724: push     ebp
0044c725: mov      ebp, esp
0044c727: push     dword ptr [ebp + 8]
0044c72a: call     0x46a122
0044c72f: pop      ecx
0044c730: pop      ebp
0044c731: ret      
```

### 0x00485720 — tags: HELPER_MEMCPY

- Primary handler for opcodes: 0x04
- Total call-site hits in loop: 11

```asm
00485720: push     edi
00485721: push     esi
00485722: mov      esi, dword ptr [esp + 0x10]
00485726: mov      ecx, dword ptr [esp + 0x14]
0048572a: mov      edi, dword ptr [esp + 0xc]
0048572e: mov      eax, ecx
00485730: mov      edx, ecx
00485732: add      eax, esi
00485734: cmp      edi, esi
00485736: jbe      0x485740
00485738: cmp      edi, eax
0048573a: jb       0x4859d4
00485740: cmp      ecx, 0x20
00485743: jb       0x485c1b
00485749: cmp      ecx, 0x80
0048574f: jae      0x485764
00485751: bt       dword ptr [0x4d2418], 1
00485759: jb       0x485bed
0048575f: jmp      0x485947
00485764: bt       dword ptr [0x4d4f68], 1
0048576c: jae      0x485777
0048576e: rep movsb byte ptr es:[edi], byte ptr [esi]
00485770: mov      eax, dword ptr [esp + 0xc]
00485774: pop      esi
00485775: pop      edi
00485776: ret      
```

## Summary tags

- STATUS_UPDATE opcodes:      0
- PIPE_IO opcodes:            0
- DETECTION_DISPATCH opcodes: 1
- SIGNATURE_VERIFY opcodes:   0
- TELEMETRY opcodes:          0
- CLEANUP opcodes:            0
- UNKNOWN opcodes:            0

## Cross-check: all direct targets in loop body

| Target | Hits | Mapped as opcode handler? | Annotation |
| ------ | ---- | ------------------------- | ---------- |
| 0x0044c724 | 33 | yes |  |
| 0x0044c6f4 | 22 | yes |  |
| 0x004049e0 | 17 | yes |  |
| 0x00402b50 | 12 | yes |  |
| 0x00485720 | 11 | yes |  |
| 0x00414430 | 4 | yes |  |
| 0x004139f0 | 3 | yes |  |
| 0x00428150 | 2 | yes |  |
| 0x00428c30 | 2 | yes |  |
| 0x00416d10 | 1 | yes |  |
| 0x00413440 | 1 | yes |  (24-event dispatcher) |
| 0x0040a2a0 | 1 | yes |  |
| 0x00428fc0 | 1 | yes |  |
