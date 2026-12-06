# ADLL VMP-wrapped anti-debug helper 0x1800472bc - deep carve
- Binary: `EasyAntiCheat.packed (1).dll` (AMD64, ImageBase `0x180000000`)
- Fn start: `0x1800472bc`
- Section: `.text`
- Decoded body: **0x140 bytes** / **74 insns**
- Classification: **`native_body`**
- has `syscall`: False
- has `ret`: True

## 1. Fn body disasm (head, up to 64 insns)

```asm
  0x1800472bc  56                    push rsi
  0x1800472bd  57                    push rdi
  0x1800472be  53                    push rbx
  0x1800472bf  4883ec40              sub rsp, 0x40
  0x1800472c3  4889d6                mov rsi, rdx
  0x1800472c6  4889cf                mov rdi, rcx
  0x1800472c9  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
  0x1800472d3  480fafd0              imul rdx, rax
  0x1800472d7  4889d3                mov rbx, rdx
  0x1800472da  48c1eb20              shr rbx, 0x20
  0x1800472de  4889d1                mov rcx, rdx
  0x1800472e1  48c1e93c              shr rcx, 0x3c
  0x1800472e5  48d3eb                shr rbx, cl
  0x1800472e8  4831d3                xor rbx, rdx
  0x1800472eb  480fafd8              imul rbx, rax
  0x1800472ef  4831f3                xor rbx, rsi
  0x1800472f2  4c8d4728              lea r8, [rdi + 0x28]
  0x1800472f6  48b8369e7c3dcf998c7c  movabs rax, 0x7c8c99cf3d7c9e36
  0x180047300  480fafc3              imul rax, rbx
  0x180047304  48b96d2923d61ad693cf  movabs rcx, 0xcf93d61ad623296d
  0x18004730e  4831f1                xor rcx, rsi
  0x180047311  4831c1                xor rcx, rax
  0x180047314  48b81fe352ca41538264  movabs rax, 0x64825341ca52e31f
  0x18004731e  480fafc3              imul rax, rbx
  0x180047322  4c8b0d8f390b00        mov r9, qword ptr [rip + 0xb398f]
  0x180047329  4929c1                sub r9, rax
  0x18004732c  488d542438            lea rdx, [rsp + 0x38]
  0x180047331  41ffd1                call r9
  0x180047334  48837f1000            cmp qword ptr [rdi + 0x10], 0
  0x180047339  7404                  je 0x18004733f
  0x18004733b  31ff                  xor edi, edi
  0x18004733d  eb72                  jmp 0x1800473b1
  0x18004733f  31c0                  xor eax, eax
  0x180047341  864720                xchg byte ptr [rdi + 0x20], al
  0x180047344  488b5718              mov rdx, qword ptr [rdi + 0x18]
  0x180047348  48b8068138762e1745e4  movabs rax, 0xe445172e76388106
  0x180047352  480fafc3              imul rax, rbx
  0x180047356  48b9f74dc61738e2555e  movabs rcx, 0x5e55e23817c64df7
  0x180047360  4831f1                xor rcx, rsi
  0x180047363  4831c1                xor rcx, rax
  0x180047366  48b8569bb088af2c49c7  movabs rax, 0xc7492caf88b09b56
  0x180047370  480fafc3              imul rax, rbx
  0x180047374  4c8b0545390b00        mov r8, qword ptr [rip + 0xb3945]
  0x18004737b  4929c0                sub r8, rax
  0x18004737e  41ffd0                call r8
  0x180047381  488d4708              lea rax, [rdi + 8]
  0x180047385  4889442428            mov qword ptr [rsp + 0x28], rax
  0x18004738a  c744242000000000      mov dword ptr [rsp + 0x20], 0
  0x180047392  4c8d059ffbffff        lea r8, [rip - 0x461]
  0x180047399  31c9                  xor ecx, ecx
  0x18004739b  31d2                  xor edx, edx
  0x18004739d  4989f9                mov r9, rdi
  0x1800473a0  ff1512970b00          call qword ptr [rip + 0xb9712]
  0x1800473a6  48894710              mov qword ptr [rdi + 0x10], rax
  0x1800473aa  4885c0                test rax, rax
  0x1800473ad  400f95c7              setne dil
  0x1800473b1  488b4c2438            mov rcx, qword ptr [rsp + 0x38]
  0x1800473b6  48b8091f330e05d5c38d  movabs rax, 0x8dc3d5050e331f09
  0x1800473c0  480fafc3              imul rax, rbx
  0x1800473c4  48ba9a6e3650efdfc1d3  movabs rdx, 0xd3c1dfef50366e9a
  0x1800473ce  4831d6                xor rsi, rdx
  0x1800473d1  4831c6                xor rsi, rax
  0x1800473d4  48b81a22f1413bd88e35  movabs rax, 0x358ed83b41f1221a
  0x1800473de  480fafc3              imul rax, rbx
```

## 2. VMP K-chain trace

_body did not hit a jmp into the VMP handler range; no K-chain to walk._

## 3. Syscall site inventory (SSN + inferred Nt* API)

_no `0F 05` syscall instructions found in the decoded body._

## 4. PEB / NtGlobalFlag / BeingDebugged access

- `gs:` segment reads: **0**
- `[reg+0x60]` (TEB.PEB) loads: **0**
- `[reg+0x02]` (PEB.BeingDebugged): **0**
- `[reg+0xBC]` (PEB.NtGlobalFlag): **0**
- `test|and|cmp ,0x70` (FLG_HEAP_* debug flags): **0**

## 5. Direct IAT calls in body

| addr | thunk | API |
|---|---|---|
| `0x1800473a0` | `0x180100ab8` | `KERNEL32.dll!CreateThread` |

### Indirect register calls (VMP dispatch candidates)

- `0x180047331` `call r9`
- `0x18004737e` `call r8`
- `0x1800473ef` `call r8`

### Direct `call imm` targets in body

_none_

## 6. Direct E8 callers of `0x1800472bc` (preflight anti-debug gates)

**2** direct caller(s):

### caller #1: `0x18008f48a` (section `.text`)
```asm
  0x18008f470 cli 
  0x18008f471 mov r8, rax
  0x18008f474 call 0x180007838
  0x18008f479 movabs rdx, 0x74b60fc63c364c6e
  0x18008f483 lea rcx, [r13 + 0x3d8]
  0x18008f48a call 0x1800472bc
```
### caller #2: `0x180092134` (section `.text`)
```asm
  0x18009211d mov qword ptr [r13 + 0xd0], rax
  0x180092124 test rax, rax
  0x180092127 je 0x1800923e2
  0x18009212d lea rcx, [r13 + 0x68]
  0x180092131 mov rdx, r12
  0x180092134 call 0x1800472bc
```

## 7. Full anti-debug probe inventory (observed inside this helper)

1. VMP-encrypted IAT-thunk dispatches (3): `0x180047331`, `0x18004737e`, `0x1800473ef`

## 8. Probe mechanism summary

fn 0x1800472bc is native code that performs **VMP-encrypted IAT-slot resolution**: 3 indirect `call reg` sites use the pattern `movabs K; imul rbx; mov r,[rip+disp]; sub r,rax; call r` to decrypt and invoke an imported API through a VMP-keyed IAT thunk. The polynomial key chain is rooted in `rdx = r12` from the caller (Stage 74 signature). This is NOT a syscall-based probe; it is an IAT-indirection anti-debug probe whose target APIs cannot be identified statically without resolving the VMP-encrypted thunks. One plaintext IAT call to CreateThread is present, implying the helper spawns a watcher thread as part of the probe plumbing..
