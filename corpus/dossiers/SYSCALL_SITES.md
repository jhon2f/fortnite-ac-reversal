# EAC Every SYSCALL Site — byte-decoded + SSN resolved

Generated: 2026-11-23 13:48:49

For every `0f 05` (syscall) byte sequence in every PE's exec sections, capstone-decoded ±16 instructions and extracted the preceding `mov eax, <SSN>` that sets the syscall number.

## Summary

| binary | syscall sites | SSN resolved | SSN unknown (register-set) |
|---|---:|---:|---:|
| driver | 115 | 8 | 107 |
| bdll | 237 | 3 | 234 |
| adll | 8 | 1 | 7 |
| eossdk | 37 | 2 | 35 |
| launcher | 20 | 0 | 20 |

## driver

### Top-20 most-frequent SSN values

| SSN | count | likely Windows API hint |
|---|---:|---|
| `0x71b153` | 1 |  |
| `0x8db8952a` | 1 |  |
| `0x3b9990` | 1 |  |
| `0x828753e3` | 1 |  |
| `0x48c92949` | 1 |  |
| `0x243892b8` | 1 |  |
| `0x57d31aa8` | 1 |  |
| `0x89c87d8b` | 1 |  |

### First 10 syscall sites (byte-verified context)

**Site 1: `0x14001cc0b`** — SSN = `runtime`

```asm
  0x14001cbcb: ror byte ptr [rcx - 0x47], 0xff
```

**Site 2: `0x140030bf5`** — SSN = `runtime`

```asm
  0x140030bd3: call 0x14027c200
  0x140030bd8: mov rdx, qword ptr [rsp + 0xa8]
  0x140030be0: movabs rax, 0xd2d2d2f338ac6c8
  0x140030bea: imul rax, r14
  0x140030bee: movabs rcx, 0x2e050f2045dbba05
  0x140030bf8: xor rcx, rsi
```

**Site 3: `0x14005117b`** — SSN = `runtime`

```asm
  0x140051161: neg rdx
  0x140051164: mov rdx, qword ptr [r8 + rdx]
  0x140051168: movabs r9, 0xbbd1e2df054d91a1
  0x140051172: imul r9, rsi
  0x140051176: movabs r8, 0x1a8041050ffa293e
  0x140051180: xor r8, rax
```

**Site 4: `0x1400e70db`** — SSN = `runtime`

```asm
  0x1400e709b: push qword ptr [rbp + 0xc]
```

**Site 5: `0x140148cb2`** — SSN = `runtime`

```asm
  0x140148c9a: sub rdi, rcx
  0x140148c9d: movabs r15, 0x98be55faf06a9187
  0x140148ca7: add r15, rdi
  0x140148caa: add rcx, r13
  0x140148cad: movabs r13, 0x6741aa050f956e79
  0x140148cb7: add r13, rcx
```

**Site 6: `0x140174a17`** — SSN = `runtime`

```asm
  0x1401749f3: mov qword ptr [r12], rcx
  0x1401749f7: movabs rdx, 0x833fbb37609cba8a
  0x140174a01: add rdx, rax
  0x140174a04: mov qword ptr [r12 + 0x198], rdx
  0x140174a0c: add rcx, qword ptr [r12 + 0xc0]
  0x140174a14: movabs rax, 0x6435e89ec3050f19
```

**Site 7: `0x14019bced`** — SSN = `runtime`

```asm
  0x14019bcda: call 0x14027c200
  0x14019bcdf: lea rcx, [rsp + 0xcf]
  0x14019bce7: xor edx, edx
  0x14019bce9: mov r8, rdi
  0x14019bcec: call 0x14027c200
  0x14019bcf1: test esi, esi
```

**Site 8: `0x1401e0d4b`** — SSN = `runtime`

```asm
  0x1401e0d0b: or byte ptr [rdi], bh
```

**Site 9: `0x140240da2`** — SSN = `runtime`

```asm
  0x140240d62: ret 0x894d
```

**Site 10: `0x1403aac77`** — SSN = `runtime`

```asm
  0x1403aac37: movsb byte ptr [rdi], byte ptr [rsi]
  0x1403aac38: and al, 0x40
```

## bdll

### Top-20 most-frequent SSN values

| SSN | count | likely Windows API hint |
|---|---:|---|
| `0x4800268c` | 1 |  |
| `0x335dbe48` | 1 |  |
| `0xddd37ee` | 1 |  |

### First 10 syscall sites (byte-verified context)

**Site 1: `0x18001916b`** — SSN = `runtime`

```asm
  0x18001914e: imul r13, rax
  0x180019152: xor r13, rbx
  0x180019155: movabs rax, 0x212a4d240e22fee9
  0x18001915f: imul rax, r13
  0x180019163: movabs r14, 0x50f21640993cbc9
  0x18001916d: xor r14, rax
```

**Site 2: `0x1800272f7`** — SSN = `runtime`

```asm
  0x1800272e7: imul ebp, dword ptr [rsp + 0x38]
  0x1800272ec: xor ebp, dword ptr [rsp + 0x34]
  0x1800272f0: mov eax, ebp
  0x1800272f2: mov r10, r14
  0x1800272f5: xor edx, edx
  0x1800272f7: syscall 
```

**Site 3: `0x180027410`** — SSN = `runtime`

```asm
  0x1800273fa: imul eax, esi, 0x978a3752
  0x180027400: xor eax, ecx
  0x180027402: xor eax, 0xc13e8e7d
  0x180027407: mov r10, 0xffffffffffffffff
  0x18002740e: mov edx, ebp
  0x180027410: syscall 
```

**Site 4: `0x180027578`** — SSN = `runtime`

```asm
  0x180027561: imul eax, esi, 0x978a3752
  0x180027567: xor eax, ecx
  0x180027569: xor eax, 0xc13e8e7d
  0x18002756e: mov r10, 0xffffffffffffffff
  0x180027575: mov edx, r15d
  0x180027578: syscall 
```

**Site 5: `0x180029638`** — SSN = `runtime`

```asm
  0x18002961c: movabs rax, 0x3ffffffffffff
  0x180029626: and r10, rax
  0x180029629: shl rdx, 0x32
  0x18002962d: or r10, rdx
  0x180029630: mov qword ptr [rbp - 0x20], r10
  0x180029634: movabs r8, 0x9aeea24c050f1509
```

**Site 6: `0x18003bb0d`** — SSN = `runtime`

```asm
  0x18003baf9: xor ecx, 0x53224cc1
  0x18003baff: imul ecx, ebp
  0x18003bb02: imul eax, r12d, 0x9ff548e6
  0x18003bb09: xor eax, ecx
  0x18003bb0b: xor eax, 0xe1050f5c
  0x18003bb10: mov r10, qword ptr [rsp + 0x30]
```

**Site 7: `0x18003bb15`** — SSN = `runtime`

```asm
  0x18003baff: imul ecx, ebp
  0x18003bb02: imul eax, r12d, 0x9ff548e6
  0x18003bb09: xor eax, ecx
  0x18003bb0b: xor eax, 0xe1050f5c
  0x18003bb10: mov r10, qword ptr [rsp + 0x30]
  0x18003bb15: syscall 
```

**Site 8: `0x1800438c9`** — SSN = `runtime`

```asm
  0x1800438b2: imul eax, edi, 0x10e5bc74
  0x1800438b8: xor eax, ecx
  0x1800438ba: xor eax, 0x3687cb5f
  0x1800438bf: lea rdx, [rsp + 0x2c]
  0x1800438c4: mov r10, qword ptr [rsp + 0x48]
  0x1800438c9: syscall 
```

**Site 9: `0x180043979`** — SSN = `runtime`

```asm
  0x180043967: imul eax, edi, 0x36e687dc
  0x18004396d: xor eax, ecx
  0x18004396f: xor eax, 0xa5933082
  0x180043974: mov r10, rbx
  0x180043977: xor edx, edx
  0x180043979: syscall 
```

**Site 10: `0x180043ede`** — SSN = `runtime`

```asm
  0x180043eb5: mov qword ptr [rsp + 0x38], r15
  0x180043eba: mov qword ptr [rsp + 0x40], 0
  0x180043ec3: mov qword ptr [rsp + 0x48], 0
  0x180043ecc: mov qword ptr [rsp + 0x50], 0
  0x180043ed5: mov qword ptr [rsp + 0x58], 0
  0x180043ede: syscall 
```

## adll

### Top-20 most-frequent SSN values

| SSN | count | likely Windows API hint |
|---|---:|---|
| `0x7ceb59a1` | 1 |  |

### First 10 syscall sites (byte-verified context)

**Site 1: `0x1800197f2`** — SSN = `0x7ceb59a1`

```asm
  0x1800197dd: mov r9, qword ptr [rip + 0xe07dc]
  0x1800197e4: sub r9, rax
  0x1800197e7: mov r8, r13
  0x1800197ea: call r9
  0x1800197ed: test rax, rax
  0x1800197f0: je 0x180019d05
```

**Site 2: `0x18006b66d`** — SSN = `runtime`

```asm
  0x18006b649: imul edx, ebp, 0x7fc001bd
  0x18006b64f: xor edx, 0xa0c7b480
  0x18006b655: imul r8d, ebp, 0x3caea932
  0x18006b65c: xor r8d, 0x4029e1e7
  0x18006b663: imul r10d, ebp, 0x54f4366e
  0x18006b66a: movabs r11, 0x49918e173a050f95
```

**Site 3: `0x1800978bd`** — SSN = `runtime`

```asm
  0x1800978ae: lea rdi, [rsp + 0x70]
  0x1800978b3: mov rcx, rdi
  0x1800978b6: xor edx, edx
  0x1800978b8: mov r8, rbx
  0x1800978bb: call 0x1800e88a0
  0x1800978c0: mov rcx, rbp
```

**Site 4: `0x18009790b`** — SSN = `runtime`

```asm
  0x1800978f3: mov rax, qword ptr [rsp + 0x68]
  0x1800978f8: lea r14, [rax + 0x348]
  0x1800978ff: mov rcx, rdi
  0x180097902: xor edx, edx
  0x180097904: mov r8, qword ptr [rsp + 0x60]
  0x180097909: call 0x1800e88a0
```

**Site 5: `0x180097c97`** — SSN = `runtime`

```asm
  0x180097c7b: movabs r8, 0xe84ed427be85a422
  0x180097c85: xor r8, rax
  0x180097c88: mov rdx, qword ptr [rip + 0x66209]
  0x180097c8f: sub rdx, rbp
  0x180097c92: mov rcx, rbx
  0x180097c95: call 0x1800e8c60
```

**Site 6: `0x1800aae88`** — SSN = `runtime`

```asm
  0x1800aae6c: and ecx, 0x1ff
  0x1800aae72: shr rax, 9
  0x1800aae76: movabs r11, 0x5f96a2632b294ab2
  0x1800aae80: imul r11, r10
  0x1800aae84: mov r10, qword ptr [rip + 0x50fcd]
  0x1800aae8b: sub r10, r11
```

**Site 7: `0x1800acf80`** — SSN = `runtime`

```asm
  0x1800acf68: imul rcx, rsi
  0x1800acf6c: mov rdx, qword ptr [rip + 0x51075]
  0x1800acf73: neg rcx
  0x1800acf76: mov rdx, qword ptr [rdx + rcx]
  0x1800acf7a: movabs rcx, 0x1c26050f809939a0
  0x1800acf84: imul rcx, rsi
```

**Site 8: `0x18229d77f`** — SSN = `runtime`

```asm
```

## eossdk

### Top-20 most-frequent SSN values

| SSN | count | likely Windows API hint |
|---|---:|---|
| `0x74d28548` | 1 |  |
| `0x28` | 1 |  |

### First 10 syscall sites (byte-verified context)

**Site 1: `0x1800d900e`** — SSN = `runtime`

```asm
  0x1800d8ff5: add r10d, 0x8000
  0x1800d8ffc: sar r10d, 0x10
  0x1800d9000: imul eax, r10d, 0x7ffffd8e
  0x1800d9007: add eax, 0x4000
  0x1800d900c: shr eax, 0xf
  0x1800d900f: add eax, 0x2055
```

**Site 2: `0x180127b74`** — SSN = `runtime`

```asm
  0x180127b66: je 0x180127b8d
  0x180127b68: cmp eax, 0x80
  0x180127b6d: jne 0x180127be8
  0x180127b6f: test r9d, r9d
  0x180127b72: jle 0x180128087
  0x180127b78: mov eax, r9d
```

**Site 3: `0x1802a6f0c`** — SSN = `runtime`

```asm
  0x1802a6ef3: ret 
  0x1802a6ef4: ud2 
  0x1802a6ef6: lea rcx, [rip + 0x1810df9]
  0x1802a6efd: lea r8, [rip + 0x1810f6f]
  0x1802a6f04: lea r9, [rip + 0x28bc76d]
  0x1802a6f0b: mov edx, 0x50f
```

**Site 4: `0x180387bcc`** — SSN = `runtime`

```asm
  0x180387bbb: test eax, eax
  0x180387bbd: jle 0x1803882d4
  0x180387bc3: xor r13d, r13d
  0x180387bc6: xorps xmm6, xmm6
  0x180387bc9: xor ebp, ebp
  0x180387bcb: jmp 0x1803880df
```

**Site 5: `0x18049bd6c`** — SSN = `runtime`

```asm
  0x18049bd5b: sub rcx, 1
  0x18049bd5f: cmovb rcx, rdi
  0x18049bd63: inc rbx
  0x18049bd66: cmp rbx, qword ptr [r8 + 8]
  0x18049bd6a: jae 0x18049c27f
  0x18049bd70: mov r15, qword ptr [r9]
```

**Site 6: `0x1804beabd`** — SSN = `runtime`

```asm
  0x1804beaa0: mov qword ptr [r15], r12
  0x1804beaa3: lea rcx, [r15 + 8]
  0x1804beaa7: movaps xmmword ptr [rsp + 0x1d0], xmm6
  0x1804beaaf: lea rdx, [rsp + 0x50]
  0x1804beab4: lea r8, [rsp + 0x1d0]
  0x1804beabc: call 0x18019efd0
```

**Site 7: `0x1806ade2b`** — SSN = `runtime`

```asm
  0x1806addeb: push rbp
  0x1806added: push rax
  0x1806addee: retf 0xcf48
  0x1806addf1: js 0x1806adda8
```

**Site 8: `0x1806b41c5`** — SSN = `runtime`

```asm
  0x1806b41a1: loop 0x1806b4165
  0x1806b41a4: mov al, 0xa6
  0x1806b41a7: mov bl, 0xc5
  0x1806b41a9: cmpsb byte ptr [rsi], byte ptr [rdi]
  0x1806b41aa: add eax, 0x3d2bbbc6
  0x1806b41af: sbb dword ptr [rip - 0x11cc65f5], ebp
```

**Site 9: `0x1806bc3c3`** — SSN = `runtime`

```asm
  0x1806bc383: movabs byte ptr [0x7ab9a6d6284b02bb], al
```

**Site 10: `0x1806c540f`** — SSN = `runtime`

```asm
  0x1806c53d7: mov ecx, 0x18b06350
  0x1806c53dc: cmpsd dword ptr [rsi], dword ptr [rdi]
  0x1806c53dd: adc dword ptr [rax], ebp
  0x1806c53df: xchg ebx, eax
  0x1806c53e0: call qword ptr [rcx]
  0x1806c53e2: mov ebp, 0xb3309b
```

## launcher

### Top-20 most-frequent SSN values

| SSN | count | likely Windows API hint |
|---|---:|---|

### First 10 syscall sites (byte-verified context)

**Site 1: `0x140005537`** — SSN = `runtime`

```asm
  0x140005524: pcmpeqb xmm10, xmm5
  0x140005529: pextrw r9d, xmm10, 5
  0x14000552f: test r9b, 1
  0x140005533: je 0x14000553a
  0x140005535: mov byte ptr [rdi + rcx + 5], 0x2c
  0x14000553a: movdqa xmm10, xmm9
```

**Site 2: `0x14001cbfe`** — SSN = `runtime`

```asm
  0x14001cbec: test rcx, rcx
  0x14001cbef: je 0x14001cc58
  0x14001cbf1: mov edx, 0x9c
  0x14001cbf6: mov r8d, 0x9c4
  0x14001cbfc: call 0x14006dbf0
  0x14001cc01: test eax, eax
```

**Site 3: `0x14004b96a`** — SSN = `runtime`

```asm
  0x14004b959: mov r8, qword ptr [rcx - 8]
  0x14004b95d: add rcx, -8
  0x14004b961: sub rcx, r8
  0x14004b964: cmp rcx, 0x20
  0x14004b968: jae 0x14004be7d
  0x14004b96e: add rax, rax
```

**Site 4: `0x14006c3ff`** — SSN = `runtime`

```asm
  0x14006c3f2: mov rax, rcx
  0x14006c3f5: mov rdi, rdx
  0x14006c3f8: push rdx
  0x14006c3f9: mov rsi, r8
  0x14006c3fc: mov rdx, r9
  0x14006c3ff: syscall 
```

**Site 5: `0x14007d875`** — SSN = `runtime`

```asm
  0x14007d84e: mov qword ptr [rip + 0x41fd93], rcx
  0x14007d855: lea rcx, [rip + 0x50e44]
  0x14007d85c: mov qword ptr [rip + 0x41fd8d], rcx
  0x14007d863: lea rcx, [rip + 0x50ea6]
  0x14007d86a: mov qword ptr [rip + 0x41fd87], rcx
  0x14007d871: lea rcx, [rip + 0x50f28]
```

**Site 6: `0x14007d883`** — SSN = `runtime`

```asm
  0x14007d85c: mov qword ptr [rip + 0x41fd8d], rcx
  0x14007d863: lea rcx, [rip + 0x50ea6]
  0x14007d86a: mov qword ptr [rip + 0x41fd87], rcx
  0x14007d871: lea rcx, [rip + 0x50f28]
  0x14007d878: mov qword ptr [rip + 0x41fd81], rcx
  0x14007d87f: lea rcx, [rip + 0x50f4a]
```

**Site 7: `0x14007d891`** — SSN = `runtime`

```asm
  0x14007d86a: mov qword ptr [rip + 0x41fd87], rcx
  0x14007d871: lea rcx, [rip + 0x50f28]
  0x14007d878: mov qword ptr [rip + 0x41fd81], rcx
  0x14007d87f: lea rcx, [rip + 0x50f4a]
  0x14007d886: mov qword ptr [rip + 0x41fd7b], rcx
  0x14007d88d: lea rcx, [rip + 0x50f5c]
```

**Site 8: `0x14007d89f`** — SSN = `runtime`

```asm
```

**Site 9: `0x14007d8ad`** — SSN = `runtime`

```asm
  0x14007d886: mov qword ptr [rip + 0x41fd7b], rcx
  0x14007d88d: lea rcx, [rip + 0x50f5c]
  0x14007d894: mov qword ptr [rip + 0x41fd75], rcx
  0x14007d89b: lea rcx, [rip + 0x50f6e]
  0x14007d8a2: mov qword ptr [rip + 0x41fd6f], rcx
  0x14007d8a9: lea rcx, [rip + 0x50f80]
```

**Site 10: `0x14007d8bb`** — SSN = `runtime`

```asm
  0x14007d894: mov qword ptr [rip + 0x41fd75], rcx
  0x14007d89b: lea rcx, [rip + 0x50f6e]
  0x14007d8a2: mov qword ptr [rip + 0x41fd6f], rcx
  0x14007d8a9: lea rcx, [rip + 0x50f80]
  0x14007d8b0: mov qword ptr [rip + 0x41fd69], rcx
  0x14007d8b7: lea rcx, [rip + 0x50f92]
```

