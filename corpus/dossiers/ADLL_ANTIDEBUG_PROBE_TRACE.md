# ADLL anti-debug probe backward trace
- Binary: `EasyAntiCheat.packed (1).dll` (ImageBase `0x180000000`, AMD64, VMProtect-packed)
- Error-emission site: `0x180092420`
- Scan window: `[0x180090420, 0x1800924a0)` (0x2000 back + 0x80 fwd)
- Error strings known from Stage 65:
  - `0x1800f75e0` = "Debugger has been detected. Please unload it and try again"
  - `0x1800fe872` = "launcher_error.error_debugger"
- Total insns disassembled: **1589**

## 1  Error-emission site backward disasm (raw)

```text
  0x1800922b8  4c894c2438            mov qword ptr [rsp + 0x38], r9
  0x1800922bd  488db424a0000000      lea rsi, [rsp + 0xa0]
  0x1800922c5  4889742430            mov qword ptr [rsp + 0x30], rsi
  0x1800922ca  48894c2428            mov qword ptr [rsp + 0x28], rcx
  0x1800922cf  4889442420            mov qword ptr [rsp + 0x20], rax
  0x1800922d4  41b901000000          mov r9d, 1
  0x1800922da  4c89d1                mov rcx, r10
  0x1800922dd  49b85bfe835825b5b502  movabs r8, 0x2b5b5255883fe5b
  0x1800922e7  e8ca85f8ff            call 0x18001a8b6
  0x1800922ec  488d9c2400010000      lea rbx, [rsp + 0x100]
  0x1800922f4  49b88031ab171a67ce6a  movabs r8, 0x6ace671a17ab3180
  0x1800922fe  4889f1                mov rcx, rsi
  0x180092301  4889da                mov rdx, rbx
  0x180092304  e823c4feff            call 0x18007e72c
  0x180092309  488b4638              mov rax, qword ptr [rsi + 0x38]
  0x18009230d  4883f810              cmp rax, 0x10
  0x180092311  7225                  jb 0x180092338
  0x180092313  488b8c24c0000000      mov rcx, qword ptr [rsp + 0xc0]
  0x18009231b  488d5001              lea rdx, [rax + 1]
  0x18009231f  4881fa00100000        cmp rdx, 0x1000
  0x180092326  720b                  jb 0x180092333
  0x180092328  4883c028              add rax, 0x28
  0x18009232c  488b49f8              mov rcx, qword ptr [rcx - 8]
  0x180092330  4889c2                mov rdx, rax
  0x180092333  e8f15d0300            call 0x1800c8129
  0x180092338  488b8424b8000000      mov rax, qword ptr [rsp + 0xb8]
  0x180092340  4883f810              cmp rax, 0x10
  0x180092344  7225                  jb 0x18009236b
  0x180092346  488b8c24a0000000      mov rcx, qword ptr [rsp + 0xa0]
  0x18009234e  488d5001              lea rdx, [rax + 1]
  0x180092352  4881fa00100000        cmp rdx, 0x1000
  0x180092359  720b                  jb 0x180092366
  0x18009235b  4883c028              add rax, 0x28
  0x18009235f  488b49f8              mov rcx, qword ptr [rcx - 8]
  0x180092363  4889c2                mov rdx, rax
  0x180092366  e8be5d0300            call 0x1800c8129
  0x18009236b  488d8c2480000000      lea rcx, [rsp + 0x80]
  0x180092373  48ba574cfac1f0078f29  movabs rdx, 0x298f07f0c1fa4c57
  0x18009237d  e88e91f7ff            call 0x18000b510
  0x180092382  488b842418010000      mov rax, qword ptr [rsp + 0x118]
  0x18009238a  4883bc243801000010    cmp qword ptr [rsp + 0x138], 0x10
  0x180092393  7208                  jb 0x18009239d
  0x180092395  4c8bbc2420010000      mov r15, qword ptr [rsp + 0x120]
  0x18009239d  4883f810              cmp rax, 0x10
  0x1800923a1  7208                  jb 0x1800923ab
  0x1800923a3  488b9c2400010000      mov rbx, qword ptr [rsp + 0x100]
  0x1800923ab  48b8ffffffffffff7f00  movabs rax, 0x7fffffffffffff
  0x1800923b5  4821d8                and rax, rbx
  0x1800923b8  48c1eb37              shr rbx, 0x37
  0x1800923bc  48895c2440            mov qword ptr [rsp + 0x40], rbx
  0x1800923c1  48b9d4deaaa29291699b  movabs rcx, 0x9b699192a2aaded4
  0x1800923cb  48894c2430            mov qword ptr [rsp + 0x30], rcx
  0x1800923d0  4889442420            mov qword ptr [rsp + 0x20], rax
  0x1800923d5  c74424383a750000      mov dword ptr [rsp + 0x38], 0x753a
  0x1800923dd  e9b91d0000            jmp 0x18009419b
  0x1800923e2  4c89fd                mov rbp, r15
  0x1800923e5  48bbb5b320107cbb9778  movabs rbx, 0x7897bb7c1020b3b5
  0x1800923ef  49bcffffffff1f000000  movabs r12, 0x1fffffffff
  0x1800923f9  488d157bd10600        lea rdx, [rip + 0x6d17b]
  0x180092400  4c8db424a0000000      lea r14, [rsp + 0xa0]
  0x180092408  49b8680da41b960b8a00  movabs r8, 0x8a0b961ba40d68
  0x180092412  41b918000000          mov r9d, 0x18
  0x180092418  4c89f1                mov rcx, r14
  0x18009241b  e848dbf7ff            call 0x18000ff68
  0x180092420  ff15aae60600          call qword ptr [rip + 0x6e6aa]  <-- EMIT
  0x180092426  488dbc24a0020000      lea rdi, [rsp + 0x2a0]
  0x18009242e  4989f8                mov r8, rdi
  0x180092431  4489c1                mov ecx, r8d
  0x180092434  81e1ffffff01          and ecx, 0x1ffffff
  0x18009243a  49c1e819              shr r8, 0x19
  0x18009243e  89442420              mov dword ptr [rsp + 0x20], eax
  0x180092442  48ba8497ee20d3010000  movabs rdx, 0x1d320ee9784
  0x18009244c  41b931f95500          mov r9d, 0x55f931
  0x180092452  e826e70000            call 0x1800a0b7d
  0x180092457  488db424c0020000      lea rsi, [rsp + 0x2c0]
  0x18009245f  4889f8                mov rax, rdi
  0x180092462  4c21e0                and rax, r12
  0x180092465  48c1ef25              shr rdi, 0x25
  0x180092469  4889442420            mov qword ptr [rsp + 0x20], rax
  0x18009246e  4c8dbc2480010000      lea r15, [rsp + 0x180]
```

## 2  Conditional branches whose target lands in the error path

### branch #1: `je 0x1800923e2` @ `0x180092127` -> `0x1800923e2`
- flag setter: `test rax, rax` @ `0x180092124`
- condition register (parent): `rax`
- last write to `rax`: `call qword ptr [rip + 0x6e993]` @ `0x180092117`
  - **direct IAT call** -> `KERNEL32.dll!CreateEventW` (slot `0x180100ab0`)
### branch #2: `je 0x1800923e2` @ `0x18009213b` -> `0x1800923e2`
- flag setter: `test al, al` @ `0x180092139`
- condition register (parent): `rax`
- last write to `rax`: `call 0x1800472bc` @ `0x180092134`
  - **direct `call` to local helper** `0x1800472bc` (candidate VMP-wrapped probe)

## 3  IAT calls in scan window (candidate direct probes)

| addr | thunk | API |
|---|---|---|
| `0x180090ca1` | `0x180100ae0` | `KERNEL32.dll!GetModuleHandleW` |
| `0x1800918e5` | `0x180100b40` | `KERNEL32.dll!SetEnvironmentVariableW` |
| `0x180091c99` | `0x180100af8` | `KERNEL32.dll!GetTempPathW` |
| `0x180092117` | `0x180100ab0` | `KERNEL32.dll!CreateEventW` |
| `0x180092420` | `0x180100ad0` | `KERNEL32.dll!GetLastError` |

## 4  Indirect register calls in scan window (VMP dispatch suspects)

| addr | mnemonic | callee reg | last writer of reg |
|---|---|---|---|
| `0x180090525` | `call rax` | `rax` | `xor rax, rcx` @`0x180090501` |
| `0x1800912a2` | `call rax` | `rax` | `xor al, 0xde` @`0x180091259` |

## 5  NtQueryInformationProcess class-constant occurrences

| addr | insn | class | meaning |
|---|---|---|---|
| `0x180091119` | `mov qword ptr [rsp + 0x198], 7` | `0x7` | ProcessDebugPort |
| `0x180091637` | `mov r8d, 7` | `0x7` | ProcessDebugPort |

## 6  PEB / TEB access patterns (BeingDebugged / NtGlobalFlag)

- `gs:` segment reads: **1**
  - `mov rax, qword ptr gs:[0x30]` @ `0x18009208a` (gs:+0x30)
- `[reg+0x60]` reads (TEB.ProcessEnvironmentBlock): **1**
  - `mov qword ptr [rsp + 0x60], rcx` @ `0x1800921d5`
- `[reg+0x02]` / `[reg+0xBC]` reads (BeingDebugged / NtGlobalFlag): **0**

## 7  Synthesis - most likely probe mechanism

Candidates (ranked):

1. local-helper probe at `0x1800472bc` (return value tested by `test al, al` @ `0x180092139`) - likely VMP-wrapped anti-debug function
2. IAT probe `KERNEL32.dll!CreateEventW` @ `0x180092117` -> flag `test rax, rax` @ `0x180092124` -> `je` into error BB
3. NtQIP(ProcessDebugPort) via constant `0x7` @ `0x180091119`
4. NtQIP(ProcessDebugPort) via constant `0x7` @ `0x180091637`
5. 2 register-indirect `call` instruction(s) (VMP dispatch candidates)

**Most likely:** local-helper probe at `0x1800472bc` (return value tested by `test al, al` @ `0x180092139`) - likely VMP-wrapped anti-debug function

**VMP dispatch chain depth (last indirect call `0x1800912a2`):** `1` arithmetic ops before terminal load/call.
