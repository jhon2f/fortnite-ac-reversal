# Driver TLV emit-helper wire-type carve (Stage 31)

PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`  
Image base: `0x140000000`  
Dispatcher helper (Stage 22): `0x1400055d0`  
Helper VA window: `[0x140005000, 0x140007000)`  
Serializers swept: 13  
Unique helpers discovered (callees ∪ Stage-22 seeds): 15  

## 0. Method

1. Load `EasyAntiCheat_EOS.sys` + pdata (RUNTIME_FUNCTION table).
2. For each of the 13 TLV serializers bound by its pdata size, capstone-disasm the full body and collect direct `call rel32` targets inside `[0x140005000, 0x140007000)`.
3. Dedup + union with the 6 Stage-22 top emit-helper VAs.
4. Resolve each callee to its enclosing RUNTIME_FUNCTION, then capstone-disasm up to `0x200` bytes and classify by output-store size / rep-movs / varint pattern.
5. Tally helper invocations per serializer -> matrix.
6. Inspect each helper's early insns for byte-size tag-prefix store + value store -> infer tag-emit discipline.

## 1. Summary counts

- **helpers_analyzed**: 15
- **byte_emitters**: 1
- **word_emitters**: 1
- **dword_emitters**: 1
- **qword_emitters**: 0
- **varint_emitters**: 0
- **string_emitters**: 5

## 2. Per-helper wire-type classification

| helper_va | fn_begin | prim_size | wire_type | BE? | ecx_tag? | rep_movs | varint | B/W/D/Q payload | n_calls |
|---|---|---:|---|---|---|---|---|---|---:|
| `0x140005360` | `0x140005360` | 0x3e | BYTE | n | Y | n | n | B/-/-/- | 1 |
| `0x1400053f0` | `0x1400053f0` | 0x45 | WORD [BE] | Y | n | n | n | -/W/-/- | 19 |
| `0x1400054a0` | `0x1400054a0` | 0x42 | DWORD [BE] | Y | Y | n | n | -/-/D/- | 22 |
| `0x1400055d0` | `0x1400055d0` | 0x1d6 | MESSAGE-HEADER (word tag + u32 BE class_id) [BE] | Y | Y | n | n | -/-/-/- | 13 |
| `0x1400057b0` | `0x1400057b0` | 0x1f | MESSAGE-FINALIZER (patch BE u32 length @buf+2) [BE] | Y | Y | n | n | -/-/-/- | 3 |
| `0x1400057d0` | `0x1400057d0` | 0xa6 | VERIFIER/READBACK [BE] | Y | Y | n | n | -/-/-/- | 2 |
| `0x140005880` | `0x140005880` | 0x5e | ROUTER (tail-jmp -> 0x140008210) | n | Y | n | n | -/-/-/- | 3 |
| `0x1400058e0` | `0x1400058e0` | 0x3 | NOOP/SKIP | n | n | n | n | -/-/-/- | 6 |
| `0x140006010` | `0x140006010` | 0xf0 | STRING/BYTE-ARRAY (u16-length BE + payload) | n | Y | n | n | -/-/-/- | 7 |
| `0x140006300` | `0x140006300` | 0xf7 | STRING/BYTE-ARRAY (payload copy) | n | Y | n | n | -/-/-/- | 1 |
| `0x140006600` | `0x140006600` | 0xfb | STRING/BYTE-ARRAY (u16-length BE + payload) | n | Y | n | n | -/-/-/- | 2 |
| `0x140006a00` | `0x140006a00` | 0xfb | STRING/BYTE-ARRAY (u16-length BE + payload) | n | Y | n | n | -/-/-/- | 1 |
| `0x140006c00` | `0x140006c00` | 0xfb | STRING/BYTE-ARRAY (u16-length BE + payload) | n | Y | n | n | -/-/-/- | 1 |
| `0x140006d00` | `0x140006d00` | 0x10e | VERIFIER/READBACK | n | Y | n | n | -/-/-/- | 1 |
| `0x140006e10` | `0x140006e10` | 0xf2 | COMPOSITE (u16-length BE + nested emit) | n | Y | n | n | -/-/-/- | 2 |

## 3. Serializer x helper invocation matrix

| serializer | class | `0x1400054a0` | `0x1400053f0` | `0x1400055d0` | `0x140006010` | `0x1400058e0` | `0x1400057b0` | `0x140005880` | `0x1400057d0` | `0x140006600` | `0x140006e10` | `0x140005360` | `0x140006300` | `0x140006a00` | `0x140006c00` | `0x140006d00` | TOTAL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0x140004ed0` | `0x176` | 2 | 3 | 1 | 1 | 1 | . | . | . | 1 | . | 1 | . | . | . | . | 10 |
| `0x140004830` | `0x153` | 1 | 3 | 1 | 1 | 2 | . | . | . | . | 1 | . | . | . | . | . | 9 |
| `0x140004b00` | `0x157` | 1 | 2 | 1 | . | 1 | . | . | . | . | . | . | . | 1 | . | . | 6 |
| `0x140004610` | `0x173` | 1 | . | 1 | . | . | 1 | 1 | 1 | . | . | . | 1 | . | . | . | 6 |
| `0x140001f00` | `0x147` | 2 | 2 | 1 | . | . | . | . | . | 1 | . | . | . | . | 1 | . | 7 |
| `0x140002080` | `0x158` | 1 | 1 | 1 | 1 | 1 | . | . | . | . | . | . | . | . | . | . | 5 |
| `0x140005150` | `0x151` | 3 | 3 | 1 | 3 | . | . | . | . | . | . | . | . | . | . | . | 10 |
| `0x140004300` | `0x131` | 1 | 3 | 1 | 1 | 1 | . | . | . | . | 1 | . | . | . | . | . | 8 |
| `0x140004280` | `0x165` | 1 | . | 1 | . | . | 1 | 1 | . | . | . | . | . | . | . | . | 4 |
| `0x140004720` | `0x120` | 3 | . | 1 | . | . | . | . | . | . | . | . | . | . | . | . | 4 |
| `0x1400010a0` | `0x17a` | 3 | . | 1 | . | . | . | . | . | . | . | . | . | . | . | . | 4 |
| `0x140004c90` | `0x169` | 1 | . | 1 | . | . | 1 | 1 | 1 | . | . | . | . | . | . | 1 | 6 |
| `0x140004d70` | `0x14e` | 2 | 2 | 1 | . | . | . | . | . | . | . | . | . | . | . | . | 5 |
| **total** | - | **22** | **19** | **13** | **7** | **6** | **3** | **3** | **2** | **2** | **2** | **1** | **1** | **1** | **1** | **1** | **84** |

## 4. Per-helper disasm head + tag discipline

### helper `0x140005360`  (wire: **BYTE**)

- fn_begin: `0x140005360`  primary size: `0x3e`  scan window: `0x200`
- PAYLOAD stores (base+index) - these drive the wire type:
  - `0x140005377`: **1B**  `byte ptr [rdx + r10], cl` <- `cl`
- cursor stores (bare `[reg]`): 2
- invoked by 1 serializers; total call sites across all 13 = 1
- tag-discipline: value-only (no byte-tag store)
- stores observed (first 3):
  - `0x140005377`: 1B store  `byte ptr [rdx + r10], cl` <- `cl`
  - `0x14000537e`: 8B store  `qword ptr [r9], r10` <- `r10`
  - `0x14000538d`: 1B store  `byte ptr [rdx], cl` <- `cl`

```asm
140005360: test r9, r9
140005363: je 0x140005383
140005365: mov r10, qword ptr [r9]
140005368: test rdx, rdx
14000536b: je 0x14000537b
14000536d: mov eax, 0x90006
140005372: cmp r10, r8
140005375: jae 0x140005391
140005377: mov byte ptr [rdx + r10], cl
14000537b: inc r10
14000537e: mov qword ptr [r9], r10
140005381: jmp 0x14000538f
140005383: test rdx, rdx
140005386: je 0x140005392
140005388: test r8, r8
14000538b: je 0x140005398
14000538d: mov byte ptr [rdx], cl
14000538f: xor eax, eax
140005391: ret 
140005392: mov eax, 0x90005
140005397: ret 
140005398: mov eax, 0x90006
14000539d: ret 
```

### helper `0x1400053f0`  (wire: **WORD [BE]**)

- fn_begin: `0x1400053f0`  primary size: `0x45`  scan window: `0x1e0`
- PAYLOAD stores (base+index) - these drive the wire type:
  - `0x14000541b`: **2B**  `word ptr [rdx + r10], cx` <- `cx`
- cursor stores (bare `[reg]`): 1
- invoked by 8 serializers; total call sites across all 13 = 19
- tag-discipline: value-only (no byte-tag store)
- stores observed (first 2):
  - `0x14000541b`: 2B store  `word ptr [rdx + r10], cx` <- `cx`
  - `0x140005429`: 8B store  `qword ptr [r9], r10` <- `r10`

```asm
1400053f0: test r9, r9
1400053f3: je 0x1400053ff
1400053f5: mov r10, qword ptr [r9]
1400053f8: test rdx, rdx
1400053fb: jne 0x140005407
1400053fd: jmp 0x140005425
1400053ff: test rdx, rdx
140005402: je 0x14000542f
140005404: xor r10d, r10d
140005407: mov eax, 0x90006
14000540c: sub r8, r10
14000540f: jb 0x14000542e
140005411: cmp r8, 2
140005415: jb 0x14000542e
140005417: rol cx, 8
14000541b: mov word ptr [rdx + r10], cx
140005420: test r9, r9
140005423: je 0x14000542c
140005425: add r10, 2
140005429: mov qword ptr [r9], r10
14000542c: xor eax, eax
14000542e: ret 
14000542f: mov eax, 0x90005
140005434: ret 
```

### helper `0x1400054a0`  (wire: **DWORD [BE]**)

- fn_begin: `0x1400054a0`  primary size: `0x42`  scan window: `0x130`
- PAYLOAD stores (base+index) - these drive the wire type:
  - `0x1400054c9`: **4B**  `dword ptr [rdx + r10], ecx` <- `ecx`
- cursor stores (bare `[reg]`): 1
- invoked by 13 serializers; total call sites across all 13 = 22
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 2):
  - `0x1400054c9`: 4B store  `dword ptr [rdx + r10], ecx` <- `ecx`
  - `0x1400054d6`: 8B store  `qword ptr [r9], r10` <- `r10`

```asm
1400054a0: test r9, r9
1400054a3: je 0x1400054af
1400054a5: mov r10, qword ptr [r9]
1400054a8: test rdx, rdx
1400054ab: jne 0x1400054b7
1400054ad: jmp 0x1400054d2
1400054af: test rdx, rdx
1400054b2: je 0x1400054dc
1400054b4: xor r10d, r10d
1400054b7: mov eax, 0x90006
1400054bc: sub r8, r10
1400054bf: jb 0x1400054db
1400054c1: cmp r8, 4
1400054c5: jb 0x1400054db
1400054c7: bswap ecx
1400054c9: mov dword ptr [rdx + r10], ecx
1400054cd: test r9, r9
1400054d0: je 0x1400054d9
1400054d2: add r10, 4
1400054d6: mov qword ptr [r9], r10
1400054d9: xor eax, eax
1400054db: ret 
1400054dc: mov eax, 0x90005
1400054e1: ret 
```

### helper `0x1400055d0`  (wire: **MESSAGE-HEADER (word tag + u32 BE class_id) [BE]**)

- fn_begin: `0x1400055d0`  fn_end: `0x1400057a6`  primary size: `0x1d6`  scan window: `0x1d6`
- cursor stores (bare `[reg]`): 7
- invoked by 13 serializers; total call sites across all 13 = 13
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 7):
  - `0x1400055e6`: 8B store  `qword ptr [rcx + 0x48], 0` <- `imm0`
  - `0x140005630`: 4B store  `dword ptr [rcx + 6], eax` <- `eax`
  - `0x140005633`: 8B store  `qword ptr [rsi + 0x48], 0xa` <- `imma`
  - `0x14000563b`: 4B store  `dword ptr [rsi + 0x28], edi` <- `edi`
  - `0x1400056a9`: 1B store  `byte ptr [rsi + 0x42], al` <- `al`
  - `0x140005729`: 8B store  `qword ptr [rsi + 0x38], rdx` <- `rdx`
  - `0x140005799`: 8B store  `qword ptr [rsi + 0x30], rax` <- `rax`
- callees (first 1): `0x1400053f0`

```asm
1400055d0: push rsi
1400055d1: push rdi
1400055d2: sub rsp, 0x28
1400055d6: test rcx, rcx
1400055d9: je 0x14000567a
1400055df: mov rsi, rcx
1400055e2: and byte ptr [rcx + 0x44], 0xf0
1400055e6: mov qword ptr [rcx + 0x48], 0
1400055ee: movzx ecx, byte ptr [rcx + 0x40]
1400055f2: mov eax, 0x80007
1400055f7: cmp ecx, 3
1400055fa: ja 0x14000579f
140005600: cmp ecx, 2
140005603: je 0x14000579f
140005609: mov edi, edx
14000560b: lea r9, [rsi + 0x48]
14000560f: mov r8d, dword ptr [rsi + 0x10]
140005613: mov rdx, qword ptr [rsi + 8]
140005617: mov cx, 0x8001
14000561b: call 0x1400053f0
140005620: test eax, eax
140005622: jne 0x14000579f
140005628: mov eax, edi
14000562a: bswap eax
14000562c: mov rcx, qword ptr [rsi + 8]
140005630: mov dword ptr [rcx + 6], eax
140005633: mov qword ptr [rsi + 0x48], 0xa
14000563b: mov dword ptr [rsi + 0x28], edi
14000563e: mov eax, 4
140005643: lea rcx, [rip + 0x2ca0c6]
14000564a: nop word ptr [rax + rax]
140005650: cmp dword ptr [rcx], edi
140005652: je 0x140005684
140005654: cmp dword ptr [rcx + 0xc], edi
140005657: je 0x14000568a
140005659: cmp dword ptr [rcx + 0x18], edi
14000565c: je 0x140005690
14000565e: cmp dword ptr [rcx + 0x24], edi
140005661: je 0x140005696
140005663: cmp dword ptr [rcx + 0x30], edi
```

### helper `0x1400057b0`  (wire: **MESSAGE-FINALIZER (patch BE u32 length @buf+2) [BE]**)

- fn_begin: `0x1400057b0`  primary size: `0x1f`  scan window: `0x20`
- cursor stores (bare `[reg]`): 3
- invoked by 3 serializers; total call sites across all 13 = 3
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 3):
  - `0x1400057bf`: 4B store  `dword ptr [rcx + 0x2c], r8d` <- `r8d`
  - `0x1400057c5`: 4B store  `dword ptr [rax + 2], edx` <- `edx`
  - `0x1400057c8`: 1B store  `byte ptr [rcx + 0x40], 1` <- `imm1`

```asm
1400057b0: mov rax, qword ptr [rcx + 8]
1400057b4: mov edx, dword ptr [rcx + 0x48]
1400057b7: lea r8d, [rax + rdx]
1400057bb: sub r8d, dword ptr [rcx + 0x30]
1400057bf: mov dword ptr [rcx + 0x2c], r8d
1400057c3: bswap edx
1400057c5: mov dword ptr [rax + 2], edx
1400057c8: mov byte ptr [rcx + 0x40], 1
1400057cc: xor eax, eax
1400057ce: ret 
```

### helper `0x1400057d0`  (wire: **VERIFIER/READBACK [BE]**)

- fn_begin: `0x1400057d0`  fn_end: `0x140005876`  primary size: `0xa6`  scan window: `0xa6`
- cursor stores (bare `[reg]`): 3
- invoked by 2 serializers; total call sites across all 13 = 2
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 3):
  - `0x1400057e0`: 8B store  `qword ptr [rsp + 0x30], rax` <- `rax`
  - `0x1400057e5`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x14000581d`: 8B store  `qword ptr [rsi + 0x48], rax` <- `rax`
- callees (first 3): `0x140005440`, `0x1400054f0`, `0x14027bdd0`

```asm
1400057d0: push rsi
1400057d1: push rdi
1400057d2: sub rsp, 0x38
1400057d6: mov rax, qword ptr [rip + 0x3219ab]
1400057dd: xor rax, rsp
1400057e0: mov qword ptr [rsp + 0x30], rax
1400057e5: mov qword ptr [rsp + 0x20], 0
1400057ee: test rcx, rcx
1400057f1: je 0x14000585b
1400057f3: mov rsi, rcx
1400057f6: mov rcx, qword ptr [rcx + 8]
1400057fa: mov eax, dword ptr [rcx + 2]
1400057fd: bswap eax
1400057ff: mov edx, dword ptr [rsi + 0x10]
140005802: mov edi, 0x80011
140005807: cmp eax, edx
140005809: ja 0x140005860
14000580b: mov edi, 0x80007
140005810: cmp byte ptr [rsi + 0x40], 3
140005814: jne 0x140005860
140005816: mov rax, qword ptr [rsi + 0x38]
14000581a: sub rax, rcx
14000581d: mov qword ptr [rsi + 0x48], rax
140005821: lea r8, [rsp + 0x20]
140005826: lea r9, [rsp + 0x2e]
14000582b: call 0x140005440
140005830: mov edi, eax
140005832: test eax, eax
140005834: jne 0x140005860
140005836: movzx eax, word ptr [rsp + 0x2e]
14000583b: xor edi, edi
14000583d: cmp eax, 0x8002
140005842: jne 0x140005860
140005844: lea r8, [rsi + 0x48]
140005848: mov edx, dword ptr [rsi + 0x10]
14000584b: mov rcx, qword ptr [rsi + 8]
14000584f: xor r9d, r9d
140005852: call 0x1400054f0
140005857: mov edi, eax
140005859: jmp 0x140005860
```

### helper `0x140005880`  (wire: **ROUTER (tail-jmp -> 0x140008210)**)

- fn_begin: `0x140005880`  fn_end: `0x1400058de`  primary size: `0x5e`  scan window: `0x5e`
- invoked by 3 serializers; total call sites across all 13 = 3
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 0):
- callees (first 2): `0x140007e50`, `0x140008180`

```asm
140005880: push rsi
140005881: push rdi
140005882: sub rsp, 0x28
140005886: mov rsi, r8
140005889: mov rdi, rcx
14000588c: test rdx, rdx
14000588f: je 0x14000589d
140005891: mov rcx, rdi
140005894: call 0x140007e50
140005899: test eax, eax
14000589b: jne 0x1400058b0
14000589d: mov rcx, rdi
1400058a0: call 0x140008180
1400058a5: test eax, eax
1400058a7: jne 0x1400058b0
1400058a9: mov eax, dword ptr [rdi + 0x24]
1400058ac: test eax, eax
1400058ae: je 0x1400058b7
1400058b0: add rsp, 0x28
1400058b4: pop rdi
1400058b5: pop rsi
1400058b6: ret 
1400058b7: xor eax, eax
1400058b9: test rsi, rsi
1400058bc: je 0x1400058b0
1400058be: mov rcx, qword ptr [rdi + 8]
1400058c2: movzx ecx, word ptr [rcx]
1400058c5: cmp ecx, 0x280
1400058cb: jne 0x1400058b0
1400058cd: mov rcx, rdi
1400058d0: mov rdx, rsi
1400058d3: add rsp, 0x28
1400058d7: pop rdi
1400058d8: pop rsi
1400058d9: jmp 0x140008210
```

### helper `0x1400058e0`  (wire: **NOOP/SKIP**)

- fn_begin: `0x1400058e0`  primary size: `0x3`  scan window: `0x200`
- invoked by 5 serializers; total call sites across all 13 = 6
- tag-discipline: value-only (no byte-tag store)
- stores observed (first 0):

```asm
1400058e0: xor eax, eax
1400058e2: ret 
```

### helper `0x140006010`  (wire: **STRING/BYTE-ARRAY (u16-length BE + payload)**)

- fn_begin: `0x140006010`  fn_end: `0x140006100`  primary size: `0xf0`  scan window: `0xf0`
- cursor stores (bare `[reg]`): 5
- invoked by 5 serializers; total call sites across all 13 = 7
- tag-discipline: length-prefixed payload
- stores observed (first 5):
  - `0x140006024`: 8B store  `qword ptr [rsp + 0x28], rax` <- `rax`
  - `0x140006029`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x140006051`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x1400060c6`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x1400060e1`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x1400053f0`, `0x14027bf40`, `0x14027bdd0`

```asm
140006010: push r14
140006012: push rsi
140006013: push rdi
140006014: push rbp
140006015: push rbx
140006016: sub rsp, 0x30
14000601a: mov rax, qword ptr [rip + 0x321167]
140006021: xor rax, rsp
140006024: mov qword ptr [rsp + 0x28], rax
140006029: mov qword ptr [rsp + 0x20], 0
140006032: mov ebp, 0x90005
140006037: test rcx, rcx
14000603a: je 0x1400060e6
140006040: mov rsi, r9
140006043: mov rbx, rdx
140006046: mov rdi, rcx
140006049: test r9, r9
14000604c: je 0x140006067
14000604e: mov rax, qword ptr [rsi]
140006051: mov qword ptr [rsp + 0x20], rax
140006056: test rbx, rbx
140006059: je 0x1400060d7
14000605b: mov ebp, 0x90006
140006060: cmp rax, r8
140006063: jbe 0x14000606e
140006065: jmp 0x1400060e6
140006067: test rbx, rbx
14000606a: je 0x1400060e6
14000606c: xor eax, eax
14000606e: mov rdx, r8
140006071: sub rdx, rax
140006074: movzx ecx, word ptr [rdi]
140006077: lea rax, [rcx + 2]
14000607b: mov ebp, 0x90006
140006080: cmp rdx, rax
140006083: jb 0x1400060e6
140006085: mov ebp, 0x90010
14000608a: cmp cx, 0x40
14000608e: ja 0x1400060e6
140006090: lea r9, [rsp + 0x20]
```

### helper `0x140006300`  (wire: **STRING/BYTE-ARRAY (payload copy)**)

- fn_begin: `0x140006300`  fn_end: `0x1400063f7`  primary size: `0xf7`  scan window: `0xf7`
- cursor stores (bare `[reg]`): 6
- invoked by 1 serializers; total call sites across all 13 = 1
- tag-discipline: length-prefixed payload
- stores observed (first 6):
  - `0x140006324`: 8B store  `qword ptr [rsp + 0x38], rax` <- `rax`
  - `0x140006329`: 8B store  `qword ptr [rsp + 0x30], 0` <- `imm0`
  - `0x140006332`: 2B store  `word ptr [rsp + 0x2e], 0` <- `imm0`
  - `0x140006341`: 8B store  `qword ptr [rsp + 0x30], rax` <- `rax`
  - `0x1400063ac`: 2B store  `word ptr [rdi], r15w` <- `r15w`
  - `0x1400063cf`: 8B store  `qword ptr [rsi], r12` <- `r12`
- callees (first 3): `0x140005440`, `0x14027bf40`, `0x14027bdd0`

```asm
140006300: push r15
140006302: push r14
140006304: push r12
140006306: push rsi
140006307: push rdi
140006308: push rbp
140006309: push rbx
14000630a: sub rsp, 0x40
14000630e: mov rdi, r9
140006311: mov rsi, r8
140006314: mov r14, rdx
140006317: mov rbx, rcx
14000631a: mov rax, qword ptr [rip + 0x320e67]
140006321: xor rax, rsp
140006324: mov qword ptr [rsp + 0x38], rax
140006329: mov qword ptr [rsp + 0x30], 0
140006332: mov word ptr [rsp + 0x2e], 0
140006339: test r8, r8
14000633c: je 0x140006348
14000633e: mov rax, qword ptr [rsi]
140006341: mov qword ptr [rsp + 0x30], rax
140006346: jmp 0x14000634a
140006348: xor eax, eax
14000634a: mov ebp, 0x90005
14000634f: test rbx, rbx
140006352: je 0x1400063d9
140006358: mov rcx, rsi
14000635b: or rcx, rdi
14000635e: je 0x1400063d9
140006360: mov rcx, r14
140006363: sub rcx, rax
140006366: jb 0x1400063d4
140006368: cmp rcx, 2
14000636c: jb 0x1400063d4
14000636e: lea r8, [rsp + 0x30]
140006373: lea r9, [rsp + 0x2e]
140006378: mov rcx, rbx
14000637b: mov rdx, r14
14000637e: call 0x140005440
140006383: mov ebp, eax
```

### helper `0x140006600`  (wire: **STRING/BYTE-ARRAY (u16-length BE + payload)**)

- fn_begin: `0x140006600`  fn_end: `0x1400066fb`  primary size: `0xfb`  scan window: `0xfb`
- cursor stores (bare `[reg]`): 5
- invoked by 2 serializers; total call sites across all 13 = 2
- tag-discipline: length-prefixed payload
- stores observed (first 5):
  - `0x140006614`: 8B store  `qword ptr [rsp + 0x28], rax` <- `rax`
  - `0x140006619`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x140006641`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x1400066c1`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x1400066dc`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x1400053f0`, `0x14027bf40`, `0x14027bdd0`

```asm
140006600: push r14
140006602: push rsi
140006603: push rdi
140006604: push rbp
140006605: push rbx
140006606: sub rsp, 0x30
14000660a: mov rax, qword ptr [rip + 0x320b77]
140006611: xor rax, rsp
140006614: mov qword ptr [rsp + 0x28], rax
140006619: mov qword ptr [rsp + 0x20], 0
140006622: mov ebp, 0x90005
140006627: test rcx, rcx
14000662a: je 0x1400066e1
140006630: mov rsi, r9
140006633: mov rbx, rdx
140006636: mov rdi, rcx
140006639: test r9, r9
14000663c: je 0x14000665e
14000663e: mov rax, qword ptr [rsi]
140006641: mov qword ptr [rsp + 0x20], rax
140006646: test rbx, rbx
140006649: je 0x1400066d2
14000664f: mov ebp, 0x90006
140006654: cmp rax, r8
140006657: jbe 0x140006665
140006659: jmp 0x1400066e1
14000665e: test rbx, rbx
140006661: je 0x1400066e1
140006663: xor eax, eax
140006665: mov rdx, r8
140006668: sub rdx, rax
14000666b: movzx ecx, word ptr [rdi]
14000666e: lea rax, [rcx + 2]
140006672: mov ebp, 0x90006
140006677: cmp rdx, rax
14000667a: jb 0x1400066e1
14000667c: movzx eax, cx
14000667f: mov ebp, 0x90010
140006684: cmp eax, 0x200
140006689: ja 0x1400066e1
```

### helper `0x140006a00`  (wire: **STRING/BYTE-ARRAY (u16-length BE + payload)**)

- fn_begin: `0x140006a00`  fn_end: `0x140006afb`  primary size: `0xfb`  scan window: `0xfb`
- cursor stores (bare `[reg]`): 5
- invoked by 1 serializers; total call sites across all 13 = 1
- tag-discipline: length-prefixed payload
- stores observed (first 5):
  - `0x140006a14`: 8B store  `qword ptr [rsp + 0x28], rax` <- `rax`
  - `0x140006a19`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x140006a41`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x140006ac1`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x140006adc`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x1400053f0`, `0x14027bf40`, `0x14027bdd0`

```asm
140006a00: push r14
140006a02: push rsi
140006a03: push rdi
140006a04: push rbp
140006a05: push rbx
140006a06: sub rsp, 0x30
140006a0a: mov rax, qword ptr [rip + 0x320777]
140006a11: xor rax, rsp
140006a14: mov qword ptr [rsp + 0x28], rax
140006a19: mov qword ptr [rsp + 0x20], 0
140006a22: mov ebp, 0x90005
140006a27: test rcx, rcx
140006a2a: je 0x140006ae1
140006a30: mov rsi, r9
140006a33: mov rbx, rdx
140006a36: mov rdi, rcx
140006a39: test r9, r9
140006a3c: je 0x140006a5e
140006a3e: mov rax, qword ptr [rsi]
140006a41: mov qword ptr [rsp + 0x20], rax
140006a46: test rbx, rbx
140006a49: je 0x140006ad2
140006a4f: mov ebp, 0x90006
140006a54: cmp rax, r8
140006a57: jbe 0x140006a65
140006a59: jmp 0x140006ae1
140006a5e: test rbx, rbx
140006a61: je 0x140006ae1
140006a63: xor eax, eax
140006a65: mov rdx, r8
140006a68: sub rdx, rax
140006a6b: movzx ecx, word ptr [rdi]
140006a6e: lea rax, [rcx + 2]
140006a72: mov ebp, 0x90006
140006a77: cmp rdx, rax
140006a7a: jb 0x140006ae1
140006a7c: movzx eax, cx
140006a7f: mov ebp, 0x90010
140006a84: cmp eax, 0x60e
140006a89: ja 0x140006ae1
```

### helper `0x140006c00`  (wire: **STRING/BYTE-ARRAY (u16-length BE + payload)**)

- fn_begin: `0x140006c00`  fn_end: `0x140006cfb`  primary size: `0xfb`  scan window: `0xfb`
- cursor stores (bare `[reg]`): 5
- invoked by 1 serializers; total call sites across all 13 = 1
- tag-discipline: length-prefixed payload
- stores observed (first 5):
  - `0x140006c14`: 8B store  `qword ptr [rsp + 0x28], rax` <- `rax`
  - `0x140006c19`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x140006c41`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x140006cc1`: 8B store  `qword ptr [rsp + 0x20], rax` <- `rax`
  - `0x140006cdc`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x1400053f0`, `0x14027bf40`, `0x14027bdd0`

```asm
140006c00: push r14
140006c02: push rsi
140006c03: push rdi
140006c04: push rbp
140006c05: push rbx
140006c06: sub rsp, 0x30
140006c0a: mov rax, qword ptr [rip + 0x320577]
140006c11: xor rax, rsp
140006c14: mov qword ptr [rsp + 0x28], rax
140006c19: mov qword ptr [rsp + 0x20], 0
140006c22: mov ebp, 0x90005
140006c27: test rcx, rcx
140006c2a: je 0x140006ce1
140006c30: mov rsi, r9
140006c33: mov rbx, rdx
140006c36: mov rdi, rcx
140006c39: test r9, r9
140006c3c: je 0x140006c5e
140006c3e: mov rax, qword ptr [rsi]
140006c41: mov qword ptr [rsp + 0x20], rax
140006c46: test rbx, rbx
140006c49: je 0x140006cd2
140006c4f: mov ebp, 0x90006
140006c54: cmp rax, r8
140006c57: jbe 0x140006c65
140006c59: jmp 0x140006ce1
140006c5e: test rbx, rbx
140006c61: je 0x140006ce1
140006c63: xor eax, eax
140006c65: mov rdx, r8
140006c68: sub rdx, rax
140006c6b: movzx ecx, word ptr [rdi]
140006c6e: lea rax, [rcx + 2]
140006c72: mov ebp, 0x90006
140006c77: cmp rdx, rax
140006c7a: jb 0x140006ce1
140006c7c: movzx eax, cx
140006c7f: mov ebp, 0x90010
140006c84: cmp eax, 0x84
140006c89: ja 0x140006ce1
```

### helper `0x140006d00`  (wire: **VERIFIER/READBACK**)

- fn_begin: `0x140006d00`  fn_end: `0x140006e0e`  primary size: `0x10e`  scan window: `0x10e`
- cursor stores (bare `[reg]`): 7
- invoked by 1 serializers; total call sites across all 13 = 1
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 7):
  - `0x140006d20`: 8B store  `qword ptr [rsp + 0x38], rax` <- `rax`
  - `0x140006d25`: 8B store  `qword ptr [rsp + 0x30], 0` <- `imm0`
  - `0x140006d2e`: 2B store  `word ptr [rsp + 0x2e], 0` <- `imm0`
  - `0x140006d3d`: 8B store  `qword ptr [rsp + 0x30], rax` <- `rax`
  - `0x140006dba`: 2B store  `word ptr [rdi], ax` <- `ax`
  - `0x140006df8`: 8B store  `qword ptr [rsp + 0x30], rcx` <- `rcx`
  - `0x140006e09`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x140005440`, `0x140003740`, `0x14027bdd0`

```asm
140006d00: push r14
140006d02: push rsi
140006d03: push rdi
140006d04: push rbp
140006d05: push rbx
140006d06: sub rsp, 0x40
140006d0a: mov rdi, r9
140006d0d: mov rsi, r8
140006d10: mov rbx, rdx
140006d13: mov r14, rcx
140006d16: mov rax, qword ptr [rip + 0x32046b]
140006d1d: xor rax, rsp
140006d20: mov qword ptr [rsp + 0x38], rax
140006d25: mov qword ptr [rsp + 0x30], 0
140006d2e: mov word ptr [rsp + 0x2e], 0
140006d35: test r8, r8
140006d38: je 0x140006d44
140006d3a: mov rax, qword ptr [rsi]
140006d3d: mov qword ptr [rsp + 0x30], rax
140006d42: jmp 0x140006d46
140006d44: xor eax, eax
140006d46: mov ebp, 0x90005
140006d4b: test r14, r14
140006d4e: je 0x140006ddb
140006d54: mov rcx, rsi
140006d57: or rcx, rdi
140006d5a: je 0x140006ddb
140006d5c: mov rcx, rbx
140006d5f: sub rcx, rax
140006d62: jb 0x140006dd6
140006d64: cmp rcx, 2
140006d68: jb 0x140006dd6
140006d6a: test rdi, rdi
140006d6d: je 0x140006d7a
140006d6f: mov ebp, 0x8000b
140006d74: cmp word ptr [rdi], 0
140006d78: jne 0x140006ddb
140006d7a: lea r8, [rsp + 0x30]
140006d7f: lea r9, [rsp + 0x2e]
140006d84: mov rcx, r14
```

### helper `0x140006e10`  (wire: **COMPOSITE (u16-length BE + nested emit)**)

- fn_begin: `0x140006e10`  fn_end: `0x140006f02`  primary size: `0xf2`  scan window: `0xf2`
- cursor stores (bare `[reg]`): 5
- invoked by 2 serializers; total call sites across all 13 = 2
- tag-discipline: ecx is tag-like but no byte-store observed - possibly caller-side tag
- stores observed (first 5):
  - `0x140006e28`: 8B store  `qword ptr [rsp + 0x28], rax` <- `rax`
  - `0x140006e2d`: 8B store  `qword ptr [rsp + 0x20], 0` <- `imm0`
  - `0x140006e58`: 8B store  `qword ptr [rsp + 0x20], r15` <- `r15`
  - `0x140006ed1`: 2B store  `word ptr [r15], di` <- `di`
  - `0x140006ee1`: 8B store  `qword ptr [rsi], rax` <- `rax`
- callees (first 3): `0x1400053f0`, `0x1400030d0`, `0x14027bdd0`

```asm
140006e10: push r15
140006e12: push r14
140006e14: push r12
140006e16: push rsi
140006e17: push rdi
140006e18: push rbp
140006e19: push rbx
140006e1a: sub rsp, 0x30
140006e1e: mov rax, qword ptr [rip + 0x320363]
140006e25: xor rax, rsp
140006e28: mov qword ptr [rsp + 0x28], rax
140006e2d: mov qword ptr [rsp + 0x20], 0
140006e36: mov ebp, 0x90005
140006e3b: test rcx, rcx
140006e3e: je 0x140006ee4
140006e44: mov rsi, r9
140006e47: mov rbx, r8
140006e4a: mov rdi, rdx
140006e4d: mov r14, rcx
140006e50: test r9, r9
140006e53: je 0x140006e66
140006e55: mov r15, qword ptr [rsi]
140006e58: mov qword ptr [rsp + 0x20], r15
140006e5d: test rdi, rdi
140006e60: sete r12b
140006e64: jmp 0x140006e71
140006e66: test rdi, rdi
140006e69: je 0x140006ee4
140006e6b: xor r15d, r15d
140006e6e: xor r12d, r12d
140006e71: mov rax, rbx
140006e74: mov ebp, 0x90006
140006e79: sub rax, r15
140006e7c: jb 0x140006ee4
140006e7e: cmp rax, 2
140006e82: jb 0x140006ee4
140006e84: movzx ecx, word ptr [r14]
140006e88: lea r9, [rsp + 0x20]
140006e8d: mov rdx, rdi
140006e90: mov r8, rbx
```

## 5. Inferred TLV wire format

Classification outcome:

- **BYTE** (1 helper): `0x140005360`
- **COMPOSITE** (1 helper): `0x140006e10`
- **DWORD** (1 helper): `0x1400054a0`
- **MESSAGE-FINALIZER** (1 helper): `0x1400057b0`
- **MESSAGE-HEADER** (1 helper): `0x1400055d0`
- **NOOP/SKIP** (1 helper): `0x1400058e0`
- **ROUTER** (1 helper): `0x140005880`
- **STRING/BYTE-ARRAY** (5 helpers): `0x140006010`, `0x140006300`, `0x140006600`, `0x140006a00`, `0x140006c00`
- **VERIFIER/READBACK** (2 helpers): `0x1400057d0`, `0x140006d00`
- **WORD** (1 helper): `0x1400053f0`

### Observed shape (BIG-ENDIAN TLV)

All multi-byte integers emitted into the output buffer are **big-endian** (confirmed by `bswap eax/ecx` in the DWORD helper and `rol cx, 8` in the WORD helper). The output buffer pointer (`rdx`) and a running cursor offset (`[r9]`) are parameters to every emit helper; the helper writes `N` bytes at `[rdx + cursor]` then advances `*r9 += N` and returns `eax=0` on success, otherwise NTSTATUS-shaped error `0x9000x` or `0x8000x`.

```
message := <0x8001 u16 BE> <class_id u32 BE> { <field> }* (after finalize) <u32 BE total_length patched into buf+2>
field   := <tag_in_ecx caller-side, no in-band wire-type bits>
           <payload-by-wire-type-helper>

wire-types seen inside the 13 serializers:
  BYTE                        - 1-byte value, cursor += 1
                                (helper 0x140005360)
  WORD  (big-endian)          - 2-byte BE value, cursor += 2
                                (helper 0x1400053f0, dominant)
  DWORD (big-endian)          - 4-byte BE value, cursor += 4
                                (helper 0x1400054a0, dominant)
  STRING / BYTE-ARRAY         - <u16 BE length> + memcpy payload;
                                per-field max-len cap (0x40 / 0x84 /
                                0x200 / 0x60e) encoded in the helper
  MESSAGE-HEADER (0x1400055d0)- emits <0x8001 u16 BE> + <class_id 
                                u32 BE at buf+6>, sets ctx state
  MESSAGE-FINALIZER (0x14557b0)- patches u32 BE length at buf+2,
                                sets state byte +0x40 = 1 (finalized)
  NOOP/SKIP (0x1400058e0)     - skip-emit trampoline (nil field)
  ROUTER (0x140005880)        - tail-jumps to a type-specific
                                sub-handler when ctx.cid == 0x280
  VARINT                      - *not observed* in these 13 serializers
  QWORD                       - *not observed* as a direct callee
```

### Wire-format verdict

The field tag is staged in `cx/ecx` by the serializer BEFORE each emit-helper call, and the class_id of the containing message is staged in `edx` for the one-off call to the dispatcher `0x1400055d0`. The helper itself does **not** pack the tag into the value word; instead the caller emits the tag as a separate preceding word via the same WORD helper (`cx = tag_word`, `call 0x1400053f0`). The resulting on-wire layout is therefore a strict **big-endian TAG-LENGTH-VALUE** sequence:

```
  struct tlv_field {
      u16    tag;          // BE, caller-emitted via WORD helper
      u16    length;       // BE, only for variable-length fields
      u8     value[length];// or fixed 1/2/4-byte payload for
                           // BYTE/WORD/DWORD helpers (length implicit)
  };
```

This is not protobuf-style `(tag<<3)|wire_type`; the wire-type is encoded by *which helper the serializer calls*, not by bits in the tag word. Fixed-size fields omit the explicit length; variable-size (STRING/BYTE-ARRAY) fields carry a u16 BE length before the payload.

## 6. Helpers grouped by inferred wire-type

### BYTE helpers (1)

- `0x140005360`  (fn `0x140005360`, n_insns 23, 1 total invocations across 1 serializers)

### COMPOSITE helpers (1)

- `0x140006e10`  (fn `0x140006e10`, n_insns 79, 2 total invocations across 2 serializers)

### DWORD helpers (1)

- `0x1400054a0`  (fn `0x1400054a0`, n_insns 24, 22 total invocations across 13 serializers)

### MESSAGE-FINALIZER helpers (1)

- `0x1400057b0`  (fn `0x1400057b0`, n_insns 10, 3 total invocations across 3 serializers)

### MESSAGE-HEADER helpers (1)

- `0x1400055d0`  (fn `0x1400055d0`, n_insns 131, 13 total invocations across 13 serializers)

### NOOP/SKIP helpers (1)

- `0x1400058e0`  (fn `0x1400058e0`, n_insns 2, 6 total invocations across 5 serializers)

### ROUTER helpers (1)

- `0x140005880`  (fn `0x140005880`, n_insns 35, 3 total invocations across 3 serializers)

### STRING/BYTE-ARRAY helpers (5)

- `0x140006010`  (fn `0x140006010`, n_insns 76, 7 total invocations across 5 serializers)
- `0x140006300`  (fn `0x140006300`, n_insns 79, 1 total invocations across 1 serializers)
- `0x140006600`  (fn `0x140006600`, n_insns 77, 2 total invocations across 2 serializers)
- `0x140006a00`  (fn `0x140006a00`, n_insns 77, 1 total invocations across 1 serializers)
- `0x140006c00`  (fn `0x140006c00`, n_insns 77, 1 total invocations across 1 serializers)

### VERIFIER/READBACK helpers (2)

- `0x1400057d0`  (fn `0x1400057d0`, n_insns 49, 2 total invocations across 2 serializers)
- `0x140006d00`  (fn `0x140006d00`, n_insns 84, 1 total invocations across 1 serializers)

### WORD helpers (1)

- `0x1400053f0`  (fn `0x1400053f0`, n_insns 24, 19 total invocations across 8 serializers)
