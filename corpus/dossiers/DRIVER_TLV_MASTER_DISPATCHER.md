# driver TLV Master Dispatcher 0x1400055D0 - Full Carve

Binary: `EasyAntiCheat_EOS.sys`  
Dispatcher VA: `0x1400055d0`  
Carve window: `0x800` bytes (stopped at first boundary `ret` @ `0x1400057a6`, dispatcher byte length = `0x1d6`)  
Class-id scan range: `[0x120, 0x196]`  

## Summary counts

- cmp-edx-classid branches: **0**
- cmp -> jcc branch pairs captured: **0**
- distinct class_ids with branch: **0**
- rel32 CALLs to sub-helpers: **1**
- computed jmp mem sites: **0**
- recovered jump-table entries in .rdata: **0**

## Full disasm head of dispatcher

```
00000001400055d0: push     rsi
00000001400055d1: push     rdi
00000001400055d2: sub      rsp, 0x28
00000001400055d6: test     rcx, rcx
00000001400055d9: je       0x14000567a
00000001400055df: mov      rsi, rcx
00000001400055e2: and      byte ptr [rcx + 0x44], 0xf0
00000001400055e6: mov      qword ptr [rcx + 0x48], 0
00000001400055ee: movzx    ecx, byte ptr [rcx + 0x40]
00000001400055f2: mov      eax, 0x80007
00000001400055f7: cmp      ecx, 3
00000001400055fa: ja       0x14000579f
0000000140005600: cmp      ecx, 2
0000000140005603: je       0x14000579f
0000000140005609: mov      edi, edx
000000014000560b: lea      r9, [rsi + 0x48]
000000014000560f: mov      r8d, dword ptr [rsi + 0x10]
0000000140005613: mov      rdx, qword ptr [rsi + 8]
0000000140005617: mov      cx, 0x8001
000000014000561b: call     0x1400053f0
0000000140005620: test     eax, eax
0000000140005622: jne      0x14000579f
0000000140005628: mov      eax, edi
000000014000562a: bswap    eax
000000014000562c: mov      rcx, qword ptr [rsi + 8]
0000000140005630: mov      dword ptr [rcx + 6], eax
0000000140005633: mov      qword ptr [rsi + 0x48], 0xa
000000014000563b: mov      dword ptr [rsi + 0x28], edi
000000014000563e: mov      eax, 4
0000000140005643: lea      rcx, [rip + 0x2ca0c6]
000000014000564a: nop      word ptr [rax + rax]
0000000140005650: cmp      dword ptr [rcx], edi
0000000140005652: je       0x140005684
0000000140005654: cmp      dword ptr [rcx + 0xc], edi
0000000140005657: je       0x14000568a
0000000140005659: cmp      dword ptr [rcx + 0x18], edi
000000014000565c: je       0x140005690
000000014000565e: cmp      dword ptr [rcx + 0x24], edi
0000000140005661: je       0x140005696
0000000140005663: cmp      dword ptr [rcx + 0x30], edi
0000000140005666: je       0x140005699
0000000140005668: add      rax, 5
000000014000566c: add      rcx, 0x3c
0000000140005670: cmp      rax, 0x77
0000000140005674: jne      0x140005650
0000000140005676: xor      eax, eax
0000000140005678: jmp      0x1400056a9
000000014000567a: mov      eax, 0x80005
000000014000567f: jmp      0x14000579f
0000000140005684: add      rax, -4
0000000140005688: jmp      0x140005699
000000014000568a: add      rax, -3
000000014000568e: jmp      0x140005699
0000000140005690: add      rax, -2
0000000140005694: jmp      0x140005699
0000000140005696: dec      rax
0000000140005699: lea      rax, [rax + rax*2]
000000014000569d: lea      rcx, [rip + 0x2ca06c]
00000001400056a4: movzx    eax, byte ptr [rcx + rax*4 + 8]
00000001400056a9: mov      byte ptr [rsi + 0x42], al
00000001400056ac: mov      rax, qword ptr [rsi + 8]
00000001400056b0: add      rax, 0xa
00000001400056b4: mov      ecx, 4
00000001400056b9: lea      r8, [rip + 0x2ca050]
00000001400056c0: xor      edx, edx
00000001400056c2: nop      word ptr cs:[rax + rax]
00000001400056d0: cmp      dword ptr [r8], edi
00000001400056d3: je       0x1400056fd
00000001400056d5: cmp      dword ptr [r8 + 0xc], edi
00000001400056d9: je       0x140005703
00000001400056db: cmp      dword ptr [r8 + 0x18], edi
00000001400056df: je       0x140005709
00000001400056e1: cmp      dword ptr [r8 + 0x24], edi
00000001400056e5: je       0x14000570f
00000001400056e7: cmp      dword ptr [r8 + 0x30], edi
00000001400056eb: je       0x140005712
00000001400056ed: add      rcx, 5
00000001400056f1: add      r8, 0x3c
00000001400056f5: cmp      rcx, 0x77
00000001400056f9: jne      0x1400056d0
00000001400056fb: jmp      0x140005726
00000001400056fd: add      rcx, -4
0000000140005701: jmp      0x140005712
0000000140005703: add      rcx, -3
0000000140005707: jmp      0x140005712
0000000140005709: add      rcx, -2
000000014000570d: jmp      0x140005712
000000014000570f: dec      rcx
0000000140005712: lea      rcx, [rcx + rcx*2]
0000000140005716: lea      rdx, [rip + 0x2c9ff3]
000000014000571d: movsxd   rdx, dword ptr [rdx + rcx*4 + 8]
0000000140005722: shl      rdx, 2
0000000140005726: add      rdx, rax
0000000140005729: mov      qword ptr [rsi + 0x38], rdx
000000014000572d: mov      ecx, 4
0000000140005732: lea      r8, [rip + 0x2c9fd7]
0000000140005739: xor      edx, edx
000000014000573b: nop      dword ptr [rax + rax]
0000000140005740: cmp      dword ptr [r8], edi
0000000140005743: je       0x14000576d
0000000140005745: cmp      dword ptr [r8 + 0xc], edi
0000000140005749: je       0x140005773
000000014000574b: cmp      dword ptr [r8 + 0x18], edi
000000014000574f: je       0x140005779
0000000140005751: cmp      dword ptr [r8 + 0x24], edi
0000000140005755: je       0x14000577f
0000000140005757: cmp      dword ptr [r8 + 0x30], edi
000000014000575b: je       0x140005782
000000014000575d: add      rcx, 5
0000000140005761: add      r8, 0x3c
0000000140005765: cmp      rcx, 0x77
0000000140005769: jne      0x140005740
000000014000576b: jmp      0x140005796
000000014000576d: add      rcx, -4
0000000140005771: jmp      0x140005782
0000000140005773: add      rcx, -3
0000000140005777: jmp      0x140005782
0000000140005779: add      rcx, -2
000000014000577d: jmp      0x140005782
000000014000577f: dec      rcx
0000000140005782: lea      rcx, [rcx + rcx*2]
0000000140005786: lea      rdx, [rip + 0x2c9f83]
000000014000578d: movsxd   rdx, dword ptr [rdx + rcx*4 + 4]
0000000140005792: shl      rdx, 2
0000000140005796: add      rax, rdx
0000000140005799: mov      qword ptr [rsi + 0x30], rax
000000014000579d: xor      eax, eax
000000014000579f: add      rsp, 0x28
00000001400057a3: pop      rdi
00000001400057a4: pop      rsi
00000001400057a5: ret      
```

## Common prefix emit sequence

Output-buffer writes that happen *before* the first class_id conditional branch (and before any class_id-specific code path).

| addr | insn |
|---|---|
| `0x1400055e6` | `mov qword ptr [rcx + 0x48], 0` |
| `0x140005630` | `mov dword ptr [rcx + 6], eax` |
| `0x140005633` | `mov qword ptr [rsi + 0x48], 0xa` |
| `0x14000563b` | `mov dword ptr [rsi + 0x28], edi` |
| `0x1400056a9` | `mov byte ptr [rsi + 0x42], al` |
| `0x140005729` | `mov qword ptr [rsi + 0x38], rdx` |
| `0x140005799` | `mov qword ptr [rsi + 0x30], rax` |

## Per-class-id branch table

_No `cmp edx, <class_id>` + jcc pairs were found inside the dispatcher body._

This strongly indicates the dispatcher does **not** switch on edx/class_id as an if/else ladder. Instead it treats class_id as a key for the 119-entry type table at `0x1402CF710` and performs all per-class emit *at the callsite*. In other words, the 13 serializers do the per-class formatting themselves; `0x1400055D0` is a shared *framer* that applies a fixed common-prefix + looks up the matching (flag_a, flag_b) pair for the class_id and emits those as part of the TLV header.

## Sub-helper call sites

| call VA | target VA |
|---|---|
| `0x14000561b` | `0x1400053f0` |

## Computed jumps / jump-table sites in dispatcher

_No `jmp qword ptr [...]` instructions found in the dispatcher body._

## .rdata LEA references from dispatcher head

| lea VA | target VA | section | text |
|---|---|---|---|
| `0x140005643` | `0x1402cf710` | .rdata | `lea rcx, [rip + 0x2ca0c6]` |
| `0x14000569d` | `0x1402cf710` | .rdata | `lea rcx, [rip + 0x2ca06c]` |
| `0x1400056b9` | `0x1402cf710` | .rdata | `lea r8, [rip + 0x2ca050]` |
| `0x140005716` | `0x1402cf710` | .rdata | `lea rdx, [rip + 0x2c9ff3]` |
| `0x140005732` | `0x1402cf710` | .rdata | `lea r8, [rip + 0x2c9fd7]` |
| `0x140005786` | `0x1402cf710` | .rdata | `lea rdx, [rip + 0x2c9f83]` |

## Jump-table body in .rdata

_No .rdata pointer-table of length >= 4 whose entries all land in `.text` is referenced by a LEA inside this dispatcher body._

Combined with the absence of `jmp qword ptr [...]` and the absence of `cmp edx, <class_id>` ladder, this confirms that **the dispatcher is not a per-class-id switch**. Per-class formatting lives in the 13 caller-side serializers; this function is the shared TLV *framer* / type-table lookup helper.

## Interpretation

- The dispatcher's byte length is `0x1d6`.
- Common-prefix emit writes: 7.
- Per-class_id branches in the body: 0.
- Computed jumps: 0.
- The function reads the 119-entry type table at `0x1402CF710` (see driver_tlv_119_enumerate.py and `DRIVER_TLV_CLASSES_119.md`) and uses the matching row's `(flag_a, flag_b)` pair to format the TLV header. Routing is **not** by an edx-ladder but by a linear-search loop over the 119-entry table.
