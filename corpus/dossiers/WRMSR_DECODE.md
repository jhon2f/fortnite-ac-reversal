# EAC Driver WRMSR / RDMSR Deep Decode

Generated: 2026-11-23 13:58:05

For every WRMSR and RDMSR instruction site identified in the cpu_fault catalog (§5aj), byte-decode the preceding instructions and extract the MSR number (ECX) + value (EDX:EAX).

## WRMSR sites — which MSR is being written, with what value

| site VA | MSR # | MSR name | EDX:EAX value | Combined u64 |
|---|---|---|---|---|
| `0x1403ae173` | `runtime` | **runtime-set** | runtime | runtime |
| `0x1403b28b4` | `runtime` | **runtime-set** | runtime | runtime |
| `0x1403ba756` | `runtime` | **runtime-set** | runtime | runtime |

## RDMSR sites — which MSR is being read

| site VA | MSR # | MSR name |
|---|---|---|
| `0x1400809a1` | `runtime` | **runtime-set** |
| `0x1403af7da` | `runtime` | **runtime-set** |
| `0x14041e362` | `runtime` | **runtime-set** |

## Byte-level evidence — per-site disasm

### WRMSR @ `0x1403ae173`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x1403ae133: movabs rax, 0xd75e517314a1723a
  0x1403ae13d: mov qword ptr [r12], rax
  0x1403ae141: and rsp, 0xfffffffffffffff0
  0x1403ae145: sub rsp, 8
  0x1403ae149: jmp 0x142b4d278
  0x1403ae14e: jmp 0x14010b28a
  0x1403ae153: mov rbp, qword ptr [r12 + 0x1a4]
  0x1403ae15b: mov eax, dword ptr [r12 + 0x198]
  0x1403ae163: mov ecx, dword ptr [r12 + 0x19c]
  0x1403ae16b: mov edx, dword ptr [r12 + 0x1a0]
  0x1403ae173: wrmsr 
  0x1403ae175: jmp rbp
```

### WRMSR @ `0x1403b28b4`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x1403b2874: or byte ptr [rax - 0x73], cl
  0x1403b2877: movsb byte ptr [rdi], byte ptr [rsi]
  0x1403b2878: and al, 0x40
```

### WRMSR @ `0x1403ba756`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x1403ba71b: mov qword ptr [r12], rax
  0x1403ba71f: and rsp, 0xfffffffffffffff0
  0x1403ba723: sub rsp, 8
  0x1403ba727: jmp 0x141aa76ec
  0x1403ba72c: jmp 0x14017206d
  0x1403ba731: jmp 0x1401720ae
  0x1403ba736: mov rbp, qword ptr [r12 + 0x1a4]
  0x1403ba73e: mov eax, dword ptr [r12 + 0x198]
  0x1403ba746: mov ecx, dword ptr [r12 + 0x19c]
  0x1403ba74e: mov edx, dword ptr [r12 + 0x1a0]
  0x1403ba756: wrmsr 
  0x1403ba758: xor rbx, rbx
```

### RDMSR @ `0x1400809a1`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x140080981: mov qword ptr [rbp - 0x10], rcx
  0x140080985: imul eax, edx, 0xce822ffd
  0x14008098b: xor eax, 0xe39b6984
  0x140080990: mov dword ptr [rbp - 0x14], eax
  0x140080993: shl dl, 4
  0x140080996: neg dl
  0x140080998: xor dl, 0xe1
  0x14008099b: mov byte ptr [rbp - 1], dl
  0x14008099e: mov ecx, dword ptr [rbp - 8]
  0x1400809a1: rdmsr 
  0x1400809a3: mov edx, edx
  0x1400809a5: mov rcx, qword ptr [rbp - 0x10]
```

### RDMSR @ `0x1403af7da`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x1403af79a: add byte ptr [r9 + r9*4 - 0x1c], r9b
  0x1403af79f: call 0x14038d3d8
  0x1403af7a4: lea rsp, [rsp + 0x1c0]
  0x1403af7ac: call qword ptr [rsp + 8]
  0x1403af7b0: lea rsp, [rsp - 0x1c0]
  0x1403af7b8: call 0x14038d2b0
  0x1403af7bd: and rsp, 0xfffffffffffffff0
  0x1403af7c1: sub rsp, 8
  0x1403af7c5: jmp 0x140180277
  0x1403af7ca: mov rbp, qword ptr [r12 + 0x19c]
  0x1403af7d2: mov ecx, dword ptr [r12 + 0x198]
  0x1403af7da: rdmsr 
```

### RDMSR @ `0x14041e362`

MSR decode: `runtime-set`

Preceding instructions (byte-decoded):

```asm
  0x14041e327: push rsp
  0x14041e328: and al, 8
  0x14041e32a: lea rsp, [rsp - 0x1c0]
  0x14041e332: call 0x14038d063
  0x14041e337: movabs rax, 0x78e04a7b95ffad6f
  0x14041e341: mov qword ptr [r12], rax
  0x14041e345: and rsp, 0xfffffffffffffff0
  0x14041e349: sub rsp, 8
  0x14041e34d: jmp 0x1418fc1a4
  0x14041e352: mov rbp, qword ptr [r12 + 0x19c]
  0x14041e35a: mov ecx, dword ptr [r12 + 0x198]
  0x14041e362: rdmsr 
```

