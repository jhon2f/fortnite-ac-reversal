# ADLL VM-detect / CPUID probe deep carve  (fn @ `0x18007e860`)
- Binary: `EasyAntiCheat.packed (1).dll` (AMD64, VMProtect-packed, ImageBase `0x180000000`)
- Function: `0x18007e860..0x18008dfc3` (size `0xf763`, from `RUNTIME_FUNCTIONS_adll.txt`)
- Section: `.text`
- Linear decoded insns: **12507**
- Task-spec head window `0x600`: insns in `[0x18007e860, 0x18007ee60)` carry no CPUID; Stage 95 identified CPUID at `0x18008975a` and `0x180089769`, i.e. `+0xaefa` / `+0xaf09` into the body, so the full `0xf763` body was swept to cover every VM-detect primitive.

## 1  CPUID sites

**2 CPUID instruction(s) found.**

### CPUID #1 @ `0x18008975a`  leaf=**dynamic** (`mov eax, dword ptr [rsp + 0xc8]`)  subleaf=`0x0`

- leaf setter: `mov eax, dword ptr [rsp + 0xc8]` @ `0x18008974e`
- subleaf setter: `xor ecx, ecx` @ `0x180089755`
- downstream compares / branches:
  - `and edx, r10d` @ `0x1800897a7`
  - `or r9d, edx` @ `0x1800897c8`
  - `and eax, r10d` @ `0x1800897cb`
  - `or r8d, eax` @ `0x1800897d6`

```text
  0x1800896da  488d942420090000      lea rdx, [rsp + 0x920]
  0x1800896e2  4531c0                xor r8d, r8d
  0x1800896e5  ff9424b8020000        call qword ptr [rsp + 0x2b8]
  0x1800896ec  89842428090000        mov dword ptr [rsp + 0x928], eax
  0x1800896f3  418b8d9c000000        mov ecx, dword ptr [r13 + 0x9c]
  0x1800896fa  338c2458050000        xor ecx, dword ptr [rsp + 0x558]
  0x180089701  81f9cc421ef6          cmp ecx, 0xf61e42cc
  0x180089707  7523                  jne 0x18008972c
  0x180089709  4981c590000000        add r13, 0x90
  0x180089710  488b8c2488020000      mov rcx, qword ptr [rsp + 0x288]
  0x180089718  4c89ea                mov rdx, r13
  0x18008971b  4189c0                mov r8d, eax
  0x18008971e  ff942430050000        call qword ptr [rsp + 0x530]
  0x180089725  89842428090000        mov dword ptr [rsp + 0x928], eax
  0x18008972c  4c8da42450010000      lea r12, [rsp + 0x150]
  0x180089734  4c89e1                mov rcx, r12
  0x180089737  31d2                  xor edx, edx
  0x180089739  488b742468            mov rsi, qword ptr [rsp + 0x68]
  0x18008973e  4989f0                mov r8, rsi
  0x180089741  e85af10500            call 0x1800e88a0
  0x180089746  c684243401000000      mov byte ptr [rsp + 0x134], 0
  0x18008974e  8b8424c8000000        mov eax, dword ptr [rsp + 0xc8]
  0x180089755  31c9                  xor ecx, ecx
  0x180089757  4c87c3                xchg rbx, r8
  0x18008975a  0fa2                  cpuid   <-- CPUID
  0x18008975c  4c87c3                xchg rbx, r8
  0x18008975f  4189c0                mov r8d, eax
  0x180089762  31c9                  xor ecx, ecx
  0x180089764  31c0                  xor eax, eax
  0x180089766  4c87cb                xchg rbx, r9
  0x180089769  0fa2                  cpuid 
  0x18008976b  4c87cb                xchg rbx, r9
  0x18008976e  89c8                  mov eax, ecx
  0x180089770  44898c2428010000      mov dword ptr [rsp + 0x128], r9d
  0x180089778  8994242c010000        mov dword ptr [rsp + 0x12c], edx
  0x18008977f  4489c2                mov edx, r8d
  0x180089782  8b8c2490050000        mov ecx, dword ptr [rsp + 0x590]
  0x180089789  d3ea                  shr edx, cl
  0x18008978b  4589c1                mov r9d, r8d
  0x18008978e  8b8c2480050000        mov ecx, dword ptr [rsp + 0x580]
  0x180089795  41d3e9                shr r9d, cl
  0x180089798  89842430010000        mov dword ptr [rsp + 0x130], eax
  0x18008979f  448b942488050000      mov r10d, dword ptr [rsp + 0x588]
  0x1800897a7  4421d2                and edx, r10d
  0x1800897aa  44238c2478050000      and r9d, dword ptr [rsp + 0x578]
  0x1800897b2  4489c0                mov eax, r8d
  0x1800897b5  8b8c2470050000        mov ecx, dword ptr [rsp + 0x570]
  0x1800897bc  d3e8                  shr eax, cl
```
### CPUID #2 @ `0x180089769`  leaf=`0x0`  subleaf=`0x0`

- leaf setter: `xor eax, eax` @ `0x180089764`
- subleaf setter: `xor ecx, ecx` @ `0x180089762`
- downstream compares / branches:
  - `and edx, r10d` @ `0x1800897a7`
  - `or r9d, edx` @ `0x1800897c8`
  - `and eax, r10d` @ `0x1800897cb`
  - `or r8d, eax` @ `0x1800897d6`

```text
  0x180089701  81f9cc421ef6          cmp ecx, 0xf61e42cc
  0x180089707  7523                  jne 0x18008972c
  0x180089709  4981c590000000        add r13, 0x90
  0x180089710  488b8c2488020000      mov rcx, qword ptr [rsp + 0x288]
  0x180089718  4c89ea                mov rdx, r13
  0x18008971b  4189c0                mov r8d, eax
  0x18008971e  ff942430050000        call qword ptr [rsp + 0x530]
  0x180089725  89842428090000        mov dword ptr [rsp + 0x928], eax
  0x18008972c  4c8da42450010000      lea r12, [rsp + 0x150]
  0x180089734  4c89e1                mov rcx, r12
  0x180089737  31d2                  xor edx, edx
  0x180089739  488b742468            mov rsi, qword ptr [rsp + 0x68]
  0x18008973e  4989f0                mov r8, rsi
  0x180089741  e85af10500            call 0x1800e88a0
  0x180089746  c684243401000000      mov byte ptr [rsp + 0x134], 0
  0x18008974e  8b8424c8000000        mov eax, dword ptr [rsp + 0xc8]
  0x180089755  31c9                  xor ecx, ecx
  0x180089757  4c87c3                xchg rbx, r8
  0x18008975a  0fa2                  cpuid 
  0x18008975c  4c87c3                xchg rbx, r8
  0x18008975f  4189c0                mov r8d, eax
  0x180089762  31c9                  xor ecx, ecx
  0x180089764  31c0                  xor eax, eax
  0x180089766  4c87cb                xchg rbx, r9
  0x180089769  0fa2                  cpuid   <-- CPUID
  0x18008976b  4c87cb                xchg rbx, r9
  0x18008976e  89c8                  mov eax, ecx
  0x180089770  44898c2428010000      mov dword ptr [rsp + 0x128], r9d
  0x180089778  8994242c010000        mov dword ptr [rsp + 0x12c], edx
  0x18008977f  4489c2                mov edx, r8d
  0x180089782  8b8c2490050000        mov ecx, dword ptr [rsp + 0x590]
  0x180089789  d3ea                  shr edx, cl
  0x18008978b  4589c1                mov r9d, r8d
  0x18008978e  8b8c2480050000        mov ecx, dword ptr [rsp + 0x580]
  0x180089795  41d3e9                shr r9d, cl
  0x180089798  89842430010000        mov dword ptr [rsp + 0x130], eax
  0x18008979f  448b942488050000      mov r10d, dword ptr [rsp + 0x588]
  0x1800897a7  4421d2                and edx, r10d
  0x1800897aa  44238c2478050000      and r9d, dword ptr [rsp + 0x578]
  0x1800897b2  4489c0                mov eax, r8d
  0x1800897b5  8b8c2470050000        mov ecx, dword ptr [rsp + 0x570]
  0x1800897bc  d3e8                  shr eax, cl
  0x1800897be  8b8c2468050000        mov ecx, dword ptr [rsp + 0x568]
  0x1800897c5  41d3e8                shr r8d, cl
  0x1800897c8  4109d1                or r9d, edx
  0x1800897cb  4421d0                and eax, r10d
  0x1800897ce  4423842460050000      and r8d, dword ptr [rsp + 0x560]
  0x1800897d6  4109c0                or r8d, eax
```

## 1b  CPUID distinct leaves + known meaning

| leaf | meaning |
|---|---|
| `0x0` | vendor id string (max basic leaf + 'GenuineIntel'/'AuthenticAMD'/HV vendor) |

## 1c  CPUID leaf-1 ECX bit-31 (hypervisor-present) checks

_no `bt ecx,31` / `test ecx,0x80000000` / `shr ecx,31` found downstream of CPUID leaf=1._  The probe does *not* check the dedicated hypervisor-present bit.

## 2  RDTSC / RDTSCP timing probes

_none_

## 3  Descriptor-table probes (SIDT/SGDT/SLDT/STR/SMSW)

_none_ -- this probe does not rely on the classic descriptor-table leakage (Red Pill / No Pill / Scooby Doo).

## 4  Port I/O (IN/OUT - VMware backdoor 0x5658 etc.)

_none_ -- user-mode, so ring-0 `in`/`out` would #GP anyway, and no such instruction is present in the body.

## 5  VMX / HV extras (vmcall/vmread/vmwrite/vmxon/...)

_none_

## 6  Hypervisor / CPU vendor strings present in `.rdata`

_none_ -- no classic hypervisor vendor literal is present in `.rdata`.

## 6b  Inline vendor-fingerprint 4-byte compares in fn body

_none_ -- fn body contains no `cmp/sub/xor reg, imm32` with a 4-byte chunk of any known hypervisor vendor string.  The function is *not* doing an inline vendor-string check against `VBoxVBoxVBox` / `VMwareVMware` / `KVMKVMKVM` / `Hv#1`.

## 7  Synthesis - what this probe actually does

Findings:

1. Two CPUID instructions, used together with the leaves below.
2. CPUID @ `0x180089769` with leaf `0x0` -> vendor id string (max basic leaf + 'GenuineIntel'/'AuthenticAMD'/HV vendor).
3. No CPUID leaf-1 ECX bit-31 hypervisor-present check -- so this is **not** an ordinary 'HV bit' VM-detect.
4. No SIDT/SGDT/SLDT/STR/SMSW -- not a Red-Pill-style probe.
5. No IN/OUT -- not a VMware-backdoor-port probe.
6. No RDTSC/RDTSCP -- despite Stage 95's `{timing}` category, the only timing API used is `GetSystemTimeAsFileTime` (IAT call at `0x18007ef81`); the function records wall-clock deltas for `ErrRpt_LastInitTime` / `ErrRpt_LastUnloadDuration` rather than nanosecond-level anti-debug timing.
7. No inline 4-byte vendor-string compare -- the CPUID output is not matched against `VBoxVBoxVBox` / `VMwareVMware` / `KVMKVMKVM` / `Hv#1`.

## 8  Action on detection (branch targets after CPUIDs)

- CPUID @ `0x18008975a` downstream Jcc targets:
  - `jbe 0x180089876` @ `0x180089841` -> `0x180089876` (in-fn)
  - `jbe 0x18008986f` @ `0x18008985e` -> `0x18008986f` (in-fn)
  - `je 0x180089972` @ `0x1800898a1` -> `0x180089972` (in-fn)
- CPUID @ `0x180089769` downstream Jcc targets:
  - `jbe 0x180089876` @ `0x180089841` -> `0x180089876` (in-fn)
  - `jbe 0x18008986f` @ `0x18008985e` -> `0x18008986f` (in-fn)
  - `je 0x180089972` @ `0x1800898a1` -> `0x180089972` (in-fn)
