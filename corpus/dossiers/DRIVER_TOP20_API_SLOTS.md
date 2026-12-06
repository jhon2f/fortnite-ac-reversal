# Driver — Top-20 dyn-resolved API slots: CONTEXT-based candidate labels (Stage 52)

For each of the Top-20 resolved-API `.rdata` slots recovered in Stage 43, this report inspects the 128 bytes before every call site to recover:

* **arg_count** — maximum ABI arg-index (rcx=0, rdx=1, r8=2, r9=3, `[rsp+0x20..]`=4..N) written in the pre-call window across all caller sites, taken as the mode.
* **nearby_strings** — union of ASCII / UTF-16LE strings reached via `lea reg, [rip+disp]` landing in `.rdata` / `.data`.
* **frame_size** — median prologue `sub rsp, imm` across enclosing wrappers (hints at buffer-filling APIs).

Candidate APIs are drawn from a curated per-arg-count pool (ZwXxx/NtXxx/Fltmgr/Io/Ob/Ps/Ke/Rtl).  Scores are bumped by string-keyword matches and large stack frames.  **No runtime values are inferred**; the labels are 'plausible APIs consistent with the surrounding context', not confirmed resolutions — minidump required for ground truth.

## Per-slot context table

| rank | slot_va | callers | arg_count (argc hist) | frame_size | nearby_strings | top-3 candidate APIs |
|---:|---|---:|---|---:|---|---|
| 1 | `0x140313e78` | 35 | 5 (5:28, 7:1, 8:2, 9:2, 10:2) | 0x228 | _(none)_ | ZwQuerySystemInformation (1) / KeWaitForSingleObject (1) / ObReferenceObjectByHandle (1) |
| 2 | `0x140314970` | 35 | 5 (5:26, 10:1, 11:1, 12:7) | 0x518 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 3 | `0x140315190` | 22 | 4 (4:17, 7:4, 8:1) | 0xa8 | _(none)_ | ZwOpenProcess / NtOpenProcess (1) / ZwQueryInformationProcess / NtQueryInformationProcess (1) / ZwQueryInformationThread (1) |
| 4 | `0x140317b50` | 22 | 5 (5:22) | 0x858 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 5 | `0x140317ec8` | 22 | 6 (2:2, 3:4, 4:4, 6:10, 7:2) | 0x568 | _(none)_ | ZwEnumerateKey (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / ZwQueryKey (1) |
| 6 | `0x140314058` | 20 | 5 (5:18, 11:1, 12:1) | 0x738 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 7 | `0x140314138` | 19 | 5 (5:17, 10:1, 11:1) | 0x758 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 8 | `0x140315bc8` | 19 | 5 (5:17, 10:1, 12:1) | 0x558 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 9 | `0x140313d60` | 18 | 5 (5:17, 12:1) | 0x738 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 10 | `0x140317780` | 18 | 5 (5:17, 10:1) | 0x708 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 11 | `0x140317968` | 18 | 5 (5:16, 9:1, 12:1) | 0x6f8 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 12 | `0x140315c70` | 17 | 5 (5:15, 9:1, 10:1) | 0x498 | _(none)_ | ZwQuerySystemInformation (2) / ZwQueryInformationProcess / NtQueryInformationProcess (2) / KeWaitForSingleObject (1) |
| 13 | `0x1403142f0` | 14 | 4 (4:6, 5:2, 7:1, 9:2, 10:1, 11:1, 12:1) | 0xc8 | _(none)_ | ZwOpenProcess / NtOpenProcess (1) / ZwQueryInformationProcess / NtQueryInformationProcess (1) / ZwQueryInformationThread (1) |
| 14 | `0x140315b30` | 14 | 6 (6:14) | 0x148 | _(none)_ | ZwQueryKey (1) / ZwEnumerateKey (1) / ZwEnumerateValueKey (1) |
| 15 | `0x140317ad0` | 14 | 3 (2:5, 3:5, 4:3, 6:1) | 0x858 | _(none)_ | ExAllocatePoolWithTag (1) / RtlCopyUnicodeString (1) / RtlCompareUnicodeString (1) |
| 16 | `0x1403139d8` | 13 | 3 (3:13) | 0x38 | _(none)_ | ExAllocatePoolWithTag (1) / RtlCopyUnicodeString (1) / RtlCompareUnicodeString (1) |
| 17 | `0x140318ae8` | 13 | 4 (3:1, 4:12) | 0x198 | _(none)_ | ZwOpenProcess / NtOpenProcess (1) / ZwQueryInformationProcess / NtQueryInformationProcess (1) / ZwQueryInformationThread (1) |
| 18 | `0x1403158f0` | 12 | 4 (4:5, 6:2, 11:2, 12:3) | 0x1a8 | _(none)_ | ZwOpenProcess / NtOpenProcess (1) / ZwQueryInformationProcess / NtQueryInformationProcess (1) / ZwQueryInformationThread (1) |
| 19 | `0x140315f00` | 12 | 5 (5:10, 10:1, 11:1) | 0x138 | _(none)_ | ZwQuerySystemInformation (1) / KeWaitForSingleObject (1) / ObReferenceObjectByHandle (1) |
| 20 | `0x140317ca8` | 12 | 5 (5:6, 7:2, 9:1, 10:3) | 0x328 | _(none)_ | ZwQuerySystemInformation (1) / KeWaitForSingleObject (1) / ObReferenceObjectByHandle (1) |

## Per-slot detail

### #1 — slot `0x140313e78` (stage-43 fanout=35, observed=35)

- arg_count mode: **5**  (histogram: 5→28, 7→1, 8→2, 9→2, 10→2)
- median frame_size: `0x228`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=1)
    * `KeWaitForSingleObject`  (score=1)
    * `ObReferenceObjectByHandle`  (score=1)
- sample pre-call insns (one representative site):

```
0x14002ad51  imul rax, rbp
0x14002ad55  movabs r15, 0x87e86063b378aa43
0x14002ad5f  xor r15, r12
0x14002ad62  xor r15, rax
0x14002ad65  imul r14, rbp
0x14002ad69  mov rax, qword ptr [rip + 0x2e9108]
0x14002ad70  sub rax, r14
0x14002ad73  mov qword ptr [rsp + 0x1e0], rcx
0x14002ad7b  mov qword ptr [rsp + 0x20], rcx
0x14002ad80  xor r13d, r13d
0x14002ad83  mov rcx, rsi
0x14002ad86  xor edx, edx
0x14002ad88  mov r8, r15
0x14002ad8b  mov r9, rdi
```

### #2 — slot `0x140314970` (stage-43 fanout=35, observed=35)

- arg_count mode: **5**  (histogram: 5→26, 10→1, 11→1, 12→7)
- median frame_size: `0x518`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x140068fc8  movabs rax, 0x11f7a4dfe5ad1ffe
0x140068fd2  imul rax, rbp
0x140068fd6  movabs r13, 0x23e2933daf27acfb
0x140068fe0  xor r13, r12
0x140068fe3  movabs r12, 0x8e93202d7124237c
0x140068fed  xor r13, rax
0x140068ff0  imul r12, rbp
0x140068ff4  mov rax, qword ptr [rip + 0x2ab975]
0x140068ffb  sub rax, r12
0x140068ffe  mov qword ptr [rsp + 0x20], rbx
0x140069003  lea r9, [rsp + 0x4e0]
0x14006900b  mov rcx, rsi
0x14006900e  xor edx, edx
0x140069010  mov r8, r13
```

### #3 — slot `0x140315190` (stage-43 fanout=22, observed=22)

- arg_count mode: **4**  (histogram: 4→17, 7→4, 8→1)
- median frame_size: `0xa8`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwOpenProcess / NtOpenProcess`  (score=1)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=1)
    * `ZwQueryInformationThread`  (score=1)
- sample pre-call insns (one representative site):

```
0x1400c7986  movabs rax, 0xba656882851e9bd
0x1400c7990  imul rax, rdi
0x1400c7994  movabs r9, 0xfc02f8c4d8f43ab7
0x1400c799e  xor r9, rbx
0x1400c79a1  xor r9, rax
0x1400c79a4  imul edx, edi, 0xa775b761
0x1400c79aa  xor edx, 0x50389ff4
0x1400c79b0  movabs rax, 0x9984839c9b75db6a
0x1400c79ba  imul rax, rdi
0x1400c79be  mov r10, qword ptr [rip + 0x24d7cb]
0x1400c79c5  sub r10, rax
0x1400c79c8  mov rcx, r11
0x1400c79cb  mov r8, rsi
0x1400c79ce  mov r14, r11
```

### #4 — slot `0x140317b50` (stage-43 fanout=22, observed=22)

- arg_count mode: **5**  (histogram: 5→22)
- median frame_size: `0x858`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x1401f16d6  movabs rcx, 0xa98ccf26f7d53428
0x1401f16e0  imul rcx, rbx
0x1401f16e4  movabs rsi, 0x9cca7981ac2191b9
0x1401f16ee  mov r13, qword ptr [rsp + 0x68]
0x1401f16f3  xor rsi, r13
0x1401f16f6  xor rsi, rcx
0x1401f16f9  imul r12, rbx
0x1401f16fd  mov r10, qword ptr [rip + 0x12644c]
0x1401f1704  sub r10, r12
0x1401f1707  mov qword ptr [rsp + 0x20], rax
0x1401f170c  lea r9, [rsp + 0x788]
0x1401f1714  mov rcx, rdi
0x1401f1717  xor edx, edx
0x1401f1719  mov r8, rsi
```

### #5 — slot `0x140317ec8` (stage-43 fanout=22, observed=22)

- arg_count mode: **6**  (histogram: 2→2, 3→4, 4→4, 6→10, 7→2)
- median frame_size: `0x568`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwEnumerateKey`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `ZwQueryKey`  (score=1)
- sample pre-call insns (one representative site):

```
0x140208e64  mov qword ptr [rsp + 0x30], r14
0x140208e69  mov edx, dword ptr [rsp + 0x60]
0x140208e6d  mov dword ptr [rsp + 0x28], edx
0x140208e71  mov rdx, qword ptr [rsp + 0x110]
0x140208e79  mov qword ptr [rsp + 0x20], rdx
0x140208e7e  lea r8, [rsp + 0x70]
0x140208e83  mov rdx, rbp
0x140208e86  call rax
0x140208e88  mov rdx, qword ptr [rsp + 0xe8]
0x140208e90  test rdx, rdx
0x140208e93  je 0x140208ea9
0x140208e95  mov rax, qword ptr [rip + 0x10f02c]
0x140208e9c  sub rax, qword ptr [rsp + 0xe0]
0x140208ea4  mov rcx, rsi
```

### #6 — slot `0x140314058` (stage-43 fanout=20, observed=20)

- arg_count mode: **5**  (histogram: 5→18, 11→1, 12→1)
- median frame_size: `0x738`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x140030ee4  movabs rax, 0x4f6d02814df2a1bc
0x140030eee  imul rax, rbp
0x140030ef2  movabs r15, 0x82c008fba81423f9
0x140030efc  xor r15, rsi
0x140030eff  xor r15, rax
0x140030f02  imul r14, rbp
0x140030f06  mov rax, qword ptr [rip + 0x2e314b]
0x140030f0d  mov qword ptr [rsp + 0x58], r14
0x140030f12  sub rax, r14
0x140030f15  mov qword ptr [rsp + 0x20], rcx
0x140030f1a  lea r9, [rsp + 0x6e8]
0x140030f22  mov rcx, r12
0x140030f25  xor edx, edx
0x140030f27  mov r8, r15
```

### #7 — slot `0x140314138` (stage-43 fanout=19, observed=19)

- arg_count mode: **5**  (histogram: 5→17, 10→1, 11→1)
- median frame_size: `0x758`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x140034271  movabs rax, 0x60eed52a1cedeb6f
0x14003427b  imul rax, rsi
0x14003427f  xor rax, rbp
0x140034282  movabs r8, 0x15e370e8c5bbdce7
0x14003428c  xor r8, rax
0x14003428f  imul r12, rsi
0x140034293  mov rax, qword ptr [rip + 0x2dfe9e]
0x14003429a  mov qword ptr [rsp + 0x48], r12
0x14003429f  sub rax, r12
0x1400342a2  mov qword ptr [rsp + 0x20], rcx
0x1400342a7  lea r9, [rsp + 0x708]
0x1400342af  mov rcx, r14
0x1400342b2  xor edx, edx
0x1400342b4  mov qword ptr [rsp + 0x28], r8
```

### #8 — slot `0x140315bc8` (stage-43 fanout=19, observed=19)

- arg_count mode: **5**  (histogram: 5→17, 10→1, 12→1)
- median frame_size: `0x558`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x140123bca  movabs rax, 0x20d830b3555f4f83
0x140123bd4  imul rax, rdi
0x140123bd8  movabs r8, 0xd6eaffd3afb9c0a8
0x140123be2  xor r8, qword ptr [rsp + 0x60]
0x140123be7  xor r8, rax
0x140123bea  mov r13, r9
0x140123bed  imul r13, rdi
0x140123bf1  mov rax, qword ptr [rip + 0x1f1fd0]
0x140123bf8  sub rax, r13
0x140123bfb  mov qword ptr [rsp + 0x20], rdx
0x140123c00  lea r9, [rsp + 0x520]
0x140123c08  mov rcx, rbx
0x140123c0b  xor edx, edx
0x140123c0d  mov qword ptr [rsp + 0x48], r8
```

### #9 — slot `0x140313d60` (stage-43 fanout=18, observed=18)

- arg_count mode: **5**  (histogram: 5→17, 12→1)
- median frame_size: `0x738`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x1400271b7  movabs rax, 0x45088ad254faba88
0x1400271c1  imul rax, rbp
0x1400271c5  movabs r8, 0x21dc5278490c20dd
0x1400271cf  xor r8, rsi
0x1400271d2  xor r8, rax
0x1400271d5  imul r12, rbp
0x1400271d9  mov rax, qword ptr [rip + 0x2ecb80]
0x1400271e0  mov qword ptr [rsp + 0x58], r12
0x1400271e5  sub rax, r12
0x1400271e8  mov qword ptr [rsp + 0x20], rcx
0x1400271ed  lea r9, [rsp + 0x6e8]
0x1400271f5  mov rcx, r14
0x1400271f8  xor edx, edx
0x1400271fa  mov qword ptr [rsp + 0x30], r8
```

### #10 — slot `0x140317780` (stage-43 fanout=18, observed=18)

- arg_count mode: **5**  (histogram: 5→17, 10→1)
- median frame_size: `0x708`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x1401e5047  lea r14, [rsp + 0x6d8]
0x1401e504f  movabs rax, 0xc21d7da06b68bfdd
0x1401e5059  imul rax, r15
0x1401e505d  movabs r12, 0xdc9b45d9d9e8a179
0x1401e5067  xor r12, rsi
0x1401e506a  xor r12, rax
0x1401e506d  imul rdi, r15
0x1401e5071  mov rax, qword ptr [rip + 0x132708]
0x1401e5078  sub rax, rdi
0x1401e507b  mov qword ptr [rsp + 0x20], rcx
0x1401e5080  lea r9, [rsp + 0x6d0]
0x1401e5088  mov rcx, r14
0x1401e508b  xor edx, edx
0x1401e508d  mov r8, r12
```

### #11 — slot `0x140317968` (stage-43 fanout=18, observed=18)

- arg_count mode: **5**  (histogram: 5→16, 9→1, 12→1)
- median frame_size: `0x6f8`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x1401eaf37  lea rbp, [rsp + 0x6c8]
0x1401eaf3f  movabs rax, 0x8543a53276ad69d3
0x1401eaf49  imul rax, rbx
0x1401eaf4d  movabs r15, 0x7e90e002a0439203
0x1401eaf57  xor r15, rsi
0x1401eaf5a  xor r15, rax
0x1401eaf5d  imul r14, rbx
0x1401eaf61  mov rax, qword ptr [rip + 0x12ca00]
0x1401eaf68  sub rax, r14
0x1401eaf6b  mov qword ptr [rsp + 0x20], rcx
0x1401eaf70  lea r9, [rsp + 0x6c0]
0x1401eaf78  mov rcx, rbp
0x1401eaf7b  xor edx, edx
0x1401eaf7d  mov r8, r15
```

### #12 — slot `0x140315c70` (stage-43 fanout=17, observed=17)

- arg_count mode: **5**  (histogram: 5→15, 9→1, 10→1)
- median frame_size: `0x498`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=2)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=2)
    * `KeWaitForSingleObject`  (score=1)
- sample pre-call insns (one representative site):

```
0x140126361  movabs rax, 0x726bab58c2d0f955
0x14012636b  imul rax, r13
0x14012636f  movabs r8, 0x75706a3fdb847916
0x140126379  xor r8, rsi
0x14012637c  xor r8, rax
0x14012637f  imul r9, r13
0x140126383  mov rax, qword ptr [rip + 0x1ef8e6]
0x14012638a  mov qword ptr [rsp + 0x40], r9
0x14012638f  sub rax, r9
0x140126392  mov qword ptr [rsp + 0x20], rdx
0x140126397  lea r9, [rsp + 0x460]
0x14012639f  mov rcx, rbx
0x1401263a2  xor edx, edx
0x1401263a4  mov qword ptr [rsp + 0x38], r8
```

### #13 — slot `0x1403142f0` (stage-43 fanout=14, observed=14)

- arg_count mode: **4**  (histogram: 4→6, 5→2, 7→1, 9→2, 10→1, 11→1, 12→1)
- median frame_size: `0xc8`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwOpenProcess / NtOpenProcess`  (score=1)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=1)
    * `ZwQueryInformationThread`  (score=1)
- sample pre-call insns (one representative site):

```
0x14003fb07  mov qword ptr [rsp + 0x60], r8
0x14003fb0c  xor r14, r8
0x14003fb0f  xor r14, rax
0x14003fb12  mov r9, rcx
0x14003fb15  and r9, r10
0x14003fb18  shr rcx, 0x30
0x14003fb1c  imul rbx, rbp
0x14003fb20  mov rax, qword ptr [rip + 0x2d47c9]
0x14003fb27  sub rax, rbx
0x14003fb2a  movabs r15, 0xb63d9dbb65e6f157
0x14003fb34  movabs r12, 0xa131a473fc660fb8
0x14003fb3e  movabs r8, 0xac178fc255c9755
0x14003fb48  mov qword ptr [rsp + 0x40], r8
0x14003fb4d  mov r8, r14
```

### #14 — slot `0x140315b30` (stage-43 fanout=14, observed=14)

- arg_count mode: **6**  (histogram: 6→14)
- median frame_size: `0x148`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQueryKey`  (score=1)
    * `ZwEnumerateKey`  (score=1)
    * `ZwEnumerateValueKey`  (score=1)
- sample pre-call insns (one representative site):

```
0x140121507  jne 0x140121ad9
0x14012150d  mov r8d, dword ptr [r15]
0x140121510  mov rax, qword ptr [rdi + rbx + 0x10]
0x140121515  mov ecx, dword ptr [rdi + rbx + 0x18]
0x140121519  mov rdx, qword ptr [rsp + 0x40]
0x14012151e  movabs r9, 0xd436f8e5c4438ffe
0x140121528  imul rdx, r9
0x14012152c  mov r10, qword ptr [rip + 0x1f45fd]
0x140121533  sub r10, rdx
0x140121536  mov qword ptr [rsp + 0x28], rax
0x14012153b  mov dword ptr [rsp + 0x20], ecx
0x14012153f  mov rcx, qword ptr [rsp + 0x50]
0x140121544  mov rdx, r14
0x140121547  mov r9, r13
```

### #15 — slot `0x140317ad0` (stage-43 fanout=14, observed=14)

- arg_count mode: **3**  (histogram: 2→5, 3→5, 4→3, 6→1)
- median frame_size: `0x858`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ExAllocatePoolWithTag`  (score=1)
    * `RtlCopyUnicodeString`  (score=1)
    * `RtlCompareUnicodeString`  (score=1)
- sample pre-call insns (one representative site):

```
0x1401f04e2  mov r10, qword ptr [rip + 0x1275c7]
0x1401f04e9  sub r10, rax
0x1401f04ec  mov r8, qword ptr [rsp + 0x90]
0x1401f04f4  call r10
0x1401f04f7  mov rax, rbp
0x1401f04fa  imul rax, r12
0x1401f04fe  mov rcx, r13
0x1401f0501  xor rcx, r14
0x1401f0504  xor rcx, rax
0x1401f0507  mov rax, rbp
0x1401f050a  imul rax, rbx
0x1401f050e  mov r8, qword ptr [rip + 0x1275bb]
0x1401f0515  sub r8, rax
0x1401f0518  mov rdx, rdi
```

### #16 — slot `0x1403139d8` (stage-43 fanout=13, observed=13)

- arg_count mode: **3**  (histogram: 3→13)
- median frame_size: `0x38`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ExAllocatePoolWithTag`  (score=1)
    * `RtlCopyUnicodeString`  (score=1)
    * `RtlCompareUnicodeString`  (score=1)
- sample pre-call insns (one representative site):

```
0x14001d440  movabs r8, 0x5c1259c149b20d89
0x14001d44a  xor edx, edx
0x14001d44c  xchg qword ptr [rsi + 0x278], rdx
0x14001d453  test rdx, rdx
0x14001d456  je 0x14001d47c
0x14001d458  mov rax, r13
0x14001d45b  imul rax, rbx
0x14001d45f  mov rcx, rdi
0x14001d462  xor rcx, r8
0x14001d465  xor rcx, rax
0x14001d468  mov rax, r13
0x14001d46b  imul rax, rbp
0x14001d46f  mov r8, qword ptr [rip + 0x2f6562]
0x14001d476  sub r8, rax
```

### #17 — slot `0x140318ae8` (stage-43 fanout=13, observed=13)

- arg_count mode: **4**  (histogram: 3→1, 4→12)
- median frame_size: `0x198`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwOpenProcess / NtOpenProcess`  (score=1)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=1)
    * `ZwQueryInformationThread`  (score=1)
- sample pre-call insns (one representative site):

```
0x140245e50  imul rax, r8
0x140245e54  mov r8, r13
0x140245e57  movabs r9, 0x5abf8c7dc430a23c
0x140245e61  xor r8, r9
0x140245e64  xor r8, rax
0x140245e67  mov r9, rcx
0x140245e6a  movabs rax, 0xffffffffffff
0x140245e74  and r9, rax
0x140245e77  shr rcx, 0x30
0x140245e7b  mov rax, rsi
0x140245e7e  movabs r10, 0x792682ad92389365
0x140245e88  imul rax, r10
0x140245e8c  mov r10, qword ptr [rip + 0xd2c55]
0x140245e93  sub r10, rax
```

### #18 — slot `0x1403158f0` (stage-43 fanout=12, observed=12)

- arg_count mode: **4**  (histogram: 4→5, 6→2, 11→2, 12→3)
- median frame_size: `0x1a8`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwOpenProcess / NtOpenProcess`  (score=1)
    * `ZwQueryInformationProcess / NtQueryInformationProcess`  (score=1)
    * `ZwQueryInformationThread`  (score=1)
- sample pre-call insns (one representative site):

```
0x14011740c  mov r8, r13
0x14011740f  call rax
0x140117411  movabs rax, 0x10b479dbb925f1b
0x14011741b  imul rax, r15
0x14011741f  movabs rdi, 0x5909a1e2b0dfca39
0x140117429  xor rdi, rbp
0x14011742c  xor rdi, rax
0x14011742f  imul r12, r15
0x140117433  mov rax, qword ptr [rip + 0x1fe4b6]
0x14011743a  sub rax, r12
0x14011743d  lea r8, [rsp + 0xf0]
0x140117445  lea rcx, [rsp + 0x60]
0x14011744a  mov rdx, rbx
0x14011744d  mov r9, rdi
```

### #19 — slot `0x140315f00` (stage-43 fanout=12, observed=12)

- arg_count mode: **5**  (histogram: 5→10, 10→1, 11→1)
- median frame_size: `0x138`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=1)
    * `KeWaitForSingleObject`  (score=1)
    * `ObReferenceObjectByHandle`  (score=1)
- sample pre-call insns (one representative site):

```
0x14012f98d  movabs rcx, 0xed58f41a501dfa02
0x14012f997  imul rcx, r13
0x14012f99b  movabs rdi, 0x6c65d1dd991b7fb0
0x14012f9a5  xor rdi, r15
0x14012f9a8  xor rdi, rcx
0x14012f9ab  imul rsi, r13
0x14012f9af  mov r10, qword ptr [rip + 0x1e654a]
0x14012f9b6  sub r10, rsi
0x14012f9b9  mov qword ptr [rsp + 0x20], rax
0x14012f9be  xor ebp, ebp
0x14012f9c0  lea r9, [rsp + 0x100]
0x14012f9c8  mov rcx, rbx
0x14012f9cb  xor edx, edx
0x14012f9cd  mov r8, rdi
```

### #20 — slot `0x140317ca8` (stage-43 fanout=12, observed=12)

- arg_count mode: **5**  (histogram: 5→6, 7→2, 9→1, 10→3)
- median frame_size: `0x328`
- nearby strings: _(none in .rdata reach)_
- top-3 candidate APIs:
    * `ZwQuerySystemInformation`  (score=1)
    * `KeWaitForSingleObject`  (score=1)
    * `ObReferenceObjectByHandle`  (score=1)
- sample pre-call insns (one representative site):

```
0x1401f8274  movabs rcx, 0x9e9a339897ee956a
0x1401f827e  imul rcx, r12
0x1401f8282  movabs rdi, 0x938883c3106db5f7
0x1401f828c  xor rdi, r14
0x1401f828f  xor rdi, rcx
0x1401f8292  imul rsi, r12
0x1401f8296  mov r10, qword ptr [rip + 0x11fa0b]
0x1401f829d  sub r10, rsi
0x1401f82a0  mov qword ptr [rsp + 0x20], rax
0x1401f82a5  xor r15d, r15d
0x1401f82a8  lea r9, [rsp + 0x2f0]
0x1401f82b0  mov rcx, r13
0x1401f82b3  xor edx, edx
0x1401f82b5  mov r8, rdi
```

## Capability summary

- Top-20 slots analysed: **20**
- Slots with at least one printable string hint: **0**
- Slots whose top candidate scores clearly above runner-up (single-best): **0**
- Slots left ambiguous (top-2 within 2 score points): **20**
- Most-frequently-selected top candidate across the 20 slots: **`ZwQuerySystemInformation`**  (appears as rank-1 for 12 slot(s))

### Dominant arg-count distribution

| arg_count | slots |
|---:|---:|
| 3 | 2 |
| 4 | 4 |
| 5 | 12 |
| 6 | 2 |

### Honest caveats

* Argument-marshalling detection measures the HIGHEST ABI arg-slot written within 128 B of the call.  Register reuse for temporaries can inflate the count; a 2-arg API preceded by a `mov r8, …` temp will register as arg_count=3.
* String hints are indirect: a nearby `lea rcx, [rip+disp]` to a `.rdata` string is often *the first argument* of the API (e.g. UNICODE_STRING name), which pins RtlInitUnicodeString, ObReferenceObjectByName, ZwOpenKey / ZwOpenFile when the string looks like an NT path.
* Frame-size > 0x400 strongly correlates with info-class queries that marshal a user buffer onto the local stack — ZwQueryInformationProcess / ZwQuerySystemInformation / ZwQueryKey family.
* Without a live minidump, the slot's actual QWORD value cannot be dereferenced — a true `fmix64` pre-image of the hashed export name is required to ground-truth each label.  Stage 51 (name-hash ↔ exported-API cross-join) is the only oracle that converts these candidates to confirmed labels.
