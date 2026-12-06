# svc.exe — main anti-cheat loop work-item (0x24 B) record format

Loop header **0x4257a0**, backedge **0x4276b0**.
Scanned 1812 instructions in body (0x1f10 bytes).

## Main loop skeleton

From dispatcher context (service-body @ 0x425570) + scan of this span:

```asm
; prologue just before loop (see SVC_SCM_DISPATCH_TABLE.md:292-319)
0x425784  mov   eax, [esi+0xac]      ; eax = queue head pointer
0x42578a  mov   ecx, [esi+0xb0]      ; ecx = queue tail pointer
0x425790  mov   [esi+0x118], ecx     ; stash tail snapshot
0x425796  jmp   0x4257b9             ; enter loop at comparator

; loop increment / backedge landing
0x4257a0  add   eax, 0x24            ; advance to next 0x24-byte record
0x4257a3  mov   edx, eax             ; edx = record ptr alias
0x4257a5  mov   ecx, edi             ; ecx = this (edi holds service ptr)
0x4257a7  mov   [esp+4], edx         ; pass record ptr to handlers
...
0x4276b0  jmp/jcc 0x4257a0           ; backedge: next record
```

## Work-item record offset-by-offset layout (0x24 B)

Observed in-loop field accesses (reg in {eax, edx, ...} aliased to record ptr):

| Offset | Accesses | Example access | Interpretation |
| ------ | -------- | -------------- | -------------- |
| 0x00 | 48 | `004257c7: mov eax, dword ptr [eax]` | type / opcode byte — used in cmp/switch chain |
| 0x04 | 1 | `004257cc: mov ecx, dword ptr [ecx + 4]` | parameter / handle / pointer field |
| 0x08 | 1 | `00425af8: mov eax, dword ptr [eax + 8]` | payload field #1 |
| 0x10 | 16 | `0042598e: movsd qword ptr [eax + 0x10], xmm0` | payload field #3 |
| 0x14 | 2 | `00427553: mov dword ptr [edi + 0x14], 0xf` | payload field #4 |
| 0x18 | 7 | `00426fac: movups xmmword ptr [eax + 0x18], xmm2` | payload field #5 |
| 0x1c | 1 | `00427400: mov dword ptr [ecx + 0x1c], 0` | payload field #6 |
| 0x20 | 1 | `00427407: mov dword ptr [ecx + 0x20], 0` | payload field #7 / tail marker |

Distinct record offsets accessed: **8**.

## Producer sites (stores INTO record slots)

| VA | Offset | Store |
| -- | ------ | ----- |
| 0x0042755a | 0x00 | `byte ptr [edi], 0` |
| 0x00426dee | 0x10 | `dword ptr [eax + 0x10], 0` |
| 0x0042754c | 0x10 | `dword ptr [edi + 0x10], 0` |
| 0x004273f9 | 0x18 | `dword ptr [ecx + 0x18], 0` |
| 0x004275b3 | 0x18 | `byte ptr [edi + 0x18], 0` |
| 0x00427400 | 0x1c | `dword ptr [ecx + 0x1c], 0` |
| 0x00427407 | 0x20 | `dword ptr [ecx + 0x20], 0` |
| 0x00427553 | 0x14 | `dword ptr [edi + 0x14], 0xf` |

## Consumer sites (reads FROM record slots inside main loop)

| VA | Offset | Read |
| -- | ------ | ---- |
| 0x004257c7 | 0x00 | `eax, dword ptr [eax]` |
| 0x004275bf | 0x00 | `ecx, dword ptr [edi]` |
| 0x004257cc | 0x04 | `ecx, dword ptr [ecx + 4]` |
| 0x00425af8 | 0x08 | `eax, dword ptr [eax + 8]` |
| 0x00427570 | 0x18 | `ecx, dword ptr [edi + 0x18]` |
| 0x004275b7 | 0x14 | `eax, dword ptr [edi + 0x14]` |

## Opcode switch table (cmp CONST -> branch target)

| Opcode | cmp VA | lhs | je/jcc | Handler / branch target |
| ------ | ------ | --- | ------ | ----------------------- |
| 0x00 | 0x00426e26 | `dword ptr [esi + 0xf0]` | je | 0x004270f3 |
| 0x00 | 0x004270f3 | `dword ptr [esi + 0x108]` | je | 0x004273d0 |
| 0x0f | 0x0042584d | `ecx` | ja | 0x00425880 |
| 0x0f | 0x004259bc | `ecx` | ja | 0x004259f0 |
| 0x0f | 0x00425b88 | `edx` | ja | 0x00425bb0 |
| 0x0f | 0x00425cec | `ecx` | ja | 0x00425d20 |
| 0x0f | 0x00425e5f | `edx` | ja | 0x00425e90 |
| 0x0f | 0x0042603f | `edx` | ja | 0x00426060 |
| 0x0f | 0x00426205 | `edx` | ja | 0x00426230 |
| 0x0f | 0x004263d5 | `edx` | ja | 0x00426400 |
| 0x0f | 0x004265a5 | `edx` | ja | 0x004265d0 |
| 0x0f | 0x00426e7d | `edx` | ja | 0x00426ea1 |
| 0x0f | 0x0042714e | `ecx` | ja | 0x00427172 |
| 0x10 | 0x00425830 | `dword ptr [esi + 0x90]` | jb | 0x0042583f |
| 0x10 | 0x00425999 | `dword ptr [esi + 0x424]` | jb | 0x004259ae |
| 0x10 | 0x00425b6b | `dword ptr [esi + 0x40c]` | jb | 0x00425b7a |
| 0x10 | 0x00425cc9 | `dword ptr [esi + 0x3f4]` | jb | 0x00425cde |
| 0x10 | 0x00425e39 | `dword ptr [esi + 0x3dc]` | jb | 0x00425e4e |
| 0x10 | 0x0042601c | `dword ptr [esi + 0x3c4]` | jb | 0x00426031 |
| 0x10 | 0x004261e2 | `dword ptr [esi + 0x3ac]` | jb | 0x004261f7 |
| 0x10 | 0x004263b2 | `dword ptr [esi + 0x394]` | jb | 0x004263c7 |
| 0x10 | 0x00426582 | `dword ptr [esi + 0x37c]` | jb | 0x00426597 |
| 0x10 | 0x00426855 | `eax` | jb | 0x0042688f |
| 0x10 | 0x004268a4 | `eax` | jb | 0x00426836 |
| 0x10 | 0x0042695d | `eax` | jb | 0x00426998 |
| 0x10 | 0x004269bd | `eax` | jb | 0x0042692c |
| 0x10 | 0x00426a06 | `eax` | jb | 0x00426a40 |
| 0x10 | 0x00426a46 | `eax` | jb | 0x00426a80 |
| 0x10 | 0x00426a86 | `eax` | jb | 0x00426ac0 |
| 0x10 | 0x00426ac6 | `eax` | jb | 0x00426b00 |
| 0x10 | 0x00426b06 | `eax` | jb | 0x00426b40 |
| 0x10 | 0x00426b46 | `eax` | jb | 0x00426b80 |
| 0x10 | 0x00426b86 | `eax` | jb | 0x00426bc0 |
| 0x10 | 0x00426bc6 | `eax` | jb | 0x00426c00 |
| 0x10 | 0x00426c06 | `eax` | jb | 0x00426c40 |
| 0x10 | 0x00426c46 | `eax` | jb | 0x00426c80 |
| 0x10 | 0x00426c86 | `eax` | jb | 0x00426cc0 |
| 0x10 | 0x00426cc6 | `eax` | jb | 0x00426d00 |
| 0x10 | 0x00426d06 | `eax` | jb | 0x00426d40 |
| 0x10 | 0x00426d46 | `eax` | jb | 0x00426d80 |
| 0x10 | 0x00426d86 | `eax` | jb | 0x00426dc7 |
| 0x10 | 0x00426e5a | `dword ptr [esi + 0x90]` | jb | 0x00426e69 |
| 0x10 | 0x00427004 | `eax` | jb | 0x00427040 |
| 0x10 | 0x00427061 | `eax` | jb | 0x0042709b |
| 0x10 | 0x004270bc | `eax` | jb | 0x004270f3 |
| 0x10 | 0x00427131 | `dword ptr [esi + 0x90]` | jb | 0x00427140 |
| 0x10 | 0x004272d5 | `eax` | jb | 0x00427310 |
| 0x10 | 0x00427331 | `eax` | jb | 0x0042736b |
| 0x10 | 0x0042738c | `eax` | jb | 0x004273d0 |
| 0x10 | 0x0042747e | `eax` | jb | 0x004274b8 |
| 0x10 | 0x004274d9 | `eax` | jb | 0x00427513 |
| 0x10 | 0x0042756b | `eax` | jb | 0x004275a5 |
| 0x10 | 0x004275ba | `eax` | jb | 0x0042754c |
| 0x10 | 0x0042764b | `eax` | jb | 0x00427681 |
| 0x10 | 0x00427687 | `eax` | jb | 0x004257b3 |
| 0x20 | 0x00426870 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004268c2 | `ecx` | jb | 0x00426820 |
| 0x20 | 0x004268e7 | `edi` | jae | 0x004276b6 |
| 0x20 | 0x0042697c | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004269e4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426a24 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426a64 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426aa4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426ae4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426b24 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426b64 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426ba4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426be4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426c24 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426c64 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426ca4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426ce4 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426d24 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426d64 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00426da1 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00427022 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x0042707f | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004270d7 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004272f3 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x0042734f | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004273a7 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x0042749c | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004274f7 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x00427586 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004275d8 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x0042760d | `edi` | jae | 0x004276b6 |
| 0x20 | 0x00427669 | `ecx` | jae | 0x004276b6 |
| 0x20 | 0x004276ad | `ecx` | jb | 0x004257a0 |
| 0xfff | 0x00425896 | `eax` | jb | 0x004258e0 |
| 0xfff | 0x00425a06 | `eax` | jb | 0x00425a50 |
| 0xfff | 0x00425bc6 | `eax` | jb | 0x00425c10 |
| 0xfff | 0x00425d36 | `eax` | jb | 0x00425d80 |
| 0xfff | 0x00425ea6 | `eax` | jb | 0x00425ef0 |
| 0xfff | 0x00426076 | `eax` | jb | 0x004260c0 |
| 0xfff | 0x00426246 | `eax` | jb | 0x00426290 |
| 0xfff | 0x00426416 | `eax` | jb | 0x00426460 |
| 0xfff | 0x004265e6 | `eax` | jb | 0x00426630 |
| 0xfff | 0x00426eb7 | `eax` | jb | 0x00426eed |
| 0xfff | 0x00427188 | `eax` | jb | 0x004271be |
| 0x1000 | 0x00426860 | `edx` | jb | 0x00426883 |
| 0x1000 | 0x004268ae | `edx` | jb | 0x0042682a |
| 0x1000 | 0x004268d8 | `eax` | jb | 0x004268f5 |
| 0x1000 | 0x0042696c | `edx` | jb | 0x0042698c |
| 0x1000 | 0x004269d0 | `edx` | jb | 0x00426920 |
| 0x1000 | 0x00426a14 | `edx` | jb | 0x00426a34 |
| 0x1000 | 0x00426a54 | `edx` | jb | 0x00426a74 |
| 0x1000 | 0x00426a94 | `edx` | jb | 0x00426ab4 |
| 0x1000 | 0x00426ad4 | `edx` | jb | 0x00426af4 |
| 0x1000 | 0x00426b14 | `edx` | jb | 0x00426b34 |
| 0x1000 | 0x00426b54 | `edx` | jb | 0x00426b74 |
| 0x1000 | 0x00426b94 | `edx` | jb | 0x00426bb4 |
| 0x1000 | 0x00426bd4 | `edx` | jb | 0x00426bf4 |
| 0x1000 | 0x00426c14 | `edx` | jb | 0x00426c34 |
| 0x1000 | 0x00426c54 | `edx` | jb | 0x00426c74 |
| 0x1000 | 0x00426c94 | `edx` | jb | 0x00426cb4 |
| 0x1000 | 0x00426cd4 | `edx` | jb | 0x00426cf4 |
| 0x1000 | 0x00426d14 | `edx` | jb | 0x00426d34 |
| 0x1000 | 0x00426d54 | `edx` | jb | 0x00426d74 |
| 0x1000 | 0x00426d91 | `edx` | jb | 0x00426db1 |
| 0x1000 | 0x00427012 | `edx` | jb | 0x00427032 |
| 0x1000 | 0x0042706f | `edx` | jb | 0x0042708f |
| 0x1000 | 0x004270c7 | `edx` | jb | 0x004270e7 |
| 0x1000 | 0x004272e3 | `edx` | jb | 0x00427303 |
| 0x1000 | 0x0042733f | `edx` | jb | 0x0042735f |
| 0x1000 | 0x00427397 | `edx` | jb | 0x004273b7 |
| 0x1000 | 0x0042748c | `edx` | jb | 0x004274ac |
| 0x1000 | 0x004274e7 | `edx` | jb | 0x00427507 |
| 0x1000 | 0x00427576 | `edx` | jb | 0x00427599 |
| 0x1000 | 0x004275c4 | `edx` | jb | 0x00427540 |
| 0x1000 | 0x004275fe | `eax` | jb | 0x0042761b |
| 0x1000 | 0x00427659 | `edx` | jb | 0x00427675 |
| 0x1000 | 0x00427699 | `edx` | jb | 0x004257a7 |

## Key callees from loop body

| Target | Hits | Annotation |
| ------ | ---- | ---------- |
| 0x0044c724 | 33 |  |
| 0x0044c6f4 | 22 |  |
| 0x004049e0 | 17 |  |
| 0x00402b50 | 12 |  |
| 0x00485720 | 11 |  |
| 0x00414430 | 4 |  |
| 0x004139f0 | 3 |  |
| 0x00428150 | 2 |  |
| 0x00428c30 | 2 |  |
| 0x00416d10 | 1 |  |
| 0x00413440 | 1 |  |
| 0x0040a2a0 | 1 |  |
| 0x00428fc0 | 1 |  |
| 0x00495efa | 1 |  |

Total direct/IAT calls inside body: 111.

## Loop termination condition (last ~0x30 B before backedge)

```asm
00427681: mov eax, dword ptr [esi + 0x4b4]
00427687: cmp eax, 0x10
0042768a: jb 0x4257b3
00427690: mov ecx, dword ptr [esi + 0x4a0]
00427696: lea edx, [eax + 1]
00427699: cmp edx, 0x1000
0042769f: jb 0x4257a7
004276a5: mov edi, dword ptr [ecx - 4]
004276a8: add ecx, -4
004276ab: sub ecx, edi
004276ad: cmp ecx, 0x20
004276b0: jb 0x4257a0
004276b6: xorps xmm0, xmm0
```

Termination (derived): **cmp eax, [esi+0x118]; je 0x4276ca — iterator eax compared against queue tail pointer stashed at [esi+0x118] in prologue; exit (je) when head == tail. Backedge jb 0x4276b0 -> 0x4257a0 is a bounds-guarded continue (add eax, 0x24; next record).**.
