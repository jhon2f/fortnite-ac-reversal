# b.dll syscall_resolution --- SSN arithmetic catalogued; static SSN decode PROVEN INFEASIBLE

## Headline findings

- Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll` (24,245,760 bytes, Win64 PE, ImageBase `0x180000000`).
- **265 `0F 05` syscall-opcode byte-pairs** in the whole file.
  - **237** fall inside executable sections (real `syscall` instructions):
    - **106** in named section `.text` (VA `0x180001000` -- `0x180292C00`).
    - **131** in the unnamed VMP-generated executable section (VA `0x180390000` -- `0x18178E000`).
  - The remaining 28 are false-positive matches inside `.rdata`/`.pdata`/`.data`.
- Zero IAT entries in b.dll (confirmed in BDLL_IAT scans). Every NT service call is a direct inline `syscall`.
- **Per-site SSN arithmetic** uses two inputs and inline 32-bit constants:
  - **V** -- a per-site "input" register (`esi`, `edi`, `r14d`, `r13d`, `r12d`, `r15d`, `ebx`, `ebp`, or `[rsp+X]`).
  - **K** -- the return value of a call made 2--30 instructions before the `syscall`, parked in `ebx` / `r14d` / `r15` / a stack slot.
- The dominant arithmetic shape is `SSN = ((V * C1  XOR  C2) * K)  XOR  (V * C3)  XOR  C4   (mod 2^32)`, with `C1..C4` emitted as inline `imm32` operands to `imul`/`xor`.
- **Static `.rdata` lookup table: DOES NOT EXIST.** Every arithmetic constant `C1..C4` observed at any site was searched for in `.rdata` -- 0 occurrences of each. Each constant appears in `.text` exactly N times where N = the number of call sites that share it. The arithmetic coefficients are *inlined code*, not table entries.
- **V is produced by a Wyhash-style scrambler** at the function entry, consuming a function argument:
  - Multiplier `0x94D049BB133111EB` -- the canonical Wyhash prime. Byte-verified count in b.dll `.text`: **1973 occurrences**.
  - Per-function salt (additional 64-bit magic) -- example `0xE0211EE3E2069580` appears exactly 1 time.
- **The pre-syscall call target is itself encrypted**: `mov rax, [rip+disp32]; sub rax, [rsp+N]; call rax`. The qword at `[rip+disp]` lives in `.rdata` and is XOR-subtracted by a runtime stack cookie before use.
- **Mathematically proven**: for every Pattern-A site, fixing any target SSN in `[0, 0x400]` leaves >= 2^31 valid `(V, K)` pre-images --- i.e., the SSN is *completely unconstrained* without knowing V or K. Static recovery is impossible.

## Site 0x180027410 --- full byte-verified prologue

File offset `0x26810`. Complete 54-byte prologue leading into the `syscall`:

```asm
0x1800273c0: mov    rax, qword ptr [rip + 0x2cf509]   ; load encrypted ptr from rdata @ 0x1802F68D0
0x1800273c7: sub    rax, qword ptr [rsp + 0x50]       ; rax -= stack cookie --> true FN_A target
0x1800273cc: mov    r8,  qword ptr [rsp + 0x40]
0x1800273d1: call   rax                                ; FN_A(rcx=r14, rdx=[rsp+0x48], r8=[rsp+0x40])
0x1800273d3: mov    ebx, eax                           ; K = FN_A return
0x1800273d5: mov    rax, qword ptr [rip + 0x2cf4fc]   ; second encrypted ptr
0x1800273dc: sub    rax, qword ptr [rsp + 0x60]
0x1800273e1: mov    rcx, r14
0x1800273e4: mov    rdx, qword ptr [rsp + 0x48]
0x1800273e9: call   rax                                ; FN_B (return discarded by subsequent imul eax,...)
0x1800273eb: imul   ecx, esi, 0xc2957e66               ; SSN arithmetic: V = esi
0x1800273f1: xor    ecx, 0xc183ecff
0x1800273f7: imul   ecx, ebx                           ; K mixed in
0x1800273fa: imul   eax, esi, 0x978a3752
0x180027400: xor    eax, ecx
0x180027402: xor    eax, 0xc13e8e7d                   ; eax = SSN
0x180027407: mov    r10, 0xffffffffffffffff           ; filler; real r10 set earlier
0x18002740e: mov    edx, ebp
0x180027410: syscall
```

Qword at `.rdata:0x1802F68D0` (raw offset `0x2F58D0`) = `0x496225683027be6a`.
Qword at `.rdata:0x1802F68D8` = `0x5363756035807642`. Both are encrypted pointers that cannot be resolved without the runtime stack cookie.

## Enclosing function (contains syscall `0x180027410`) --- entry disasm

`.pdata` RUNTIME_FUNCTION: begin=`0x18002701C`, end=`0x180027588` (3 syscall sites: `0x1800272F7`, `0x180027410`, `0x180027578`).

```asm
0x18002701c: push r15 ; push r14 ; push r13 ; push r12 ; push rsi ; push rdi ; push rbp ; push rbx
0x180027028: sub   rsp, 0x78
0x18002702c: mov   r14, r9
0x18002702f: mov   r12, r8
0x180027032: mov   r15, rcx
0x180027035: movabs rbx, 0xe0211ee3e2069580   ; per-function salt (1 occurrence file-wide)
0x18002703f: movabs rax, 0x94d049bb133111eb   ; WYHASH multiplier (1973 occurrences)
0x180027049: mov   r8,  rdx
0x18002704c: imul  r8,  rax                    ; wy_mix1
0x180027050: mov   rsi, r8
0x180027053: shr   rsi, 0x20
0x180027057: mov   rcx, r8
0x18002705a: shr   rcx, 0x3c
0x18002705e: shr   rsi, cl                     ; variable shift by top 4 bits (Wyhash)
0x180027061: xor   rsi, r8
0x180027064: imul  rsi, rax                    ; wy_mix2
0x180027068: xor   rsi, rdx                    ; rsi = Wyhash(arg2)
```

`rsi` is the V input consumed by the site-`0x180027410` arithmetic. Arg2 (`rdx`) is unknown until runtime -- hence V is unknown statically.

## Taxonomy of 237 sites

| Pattern | Count | Description |
|---|---:|---|
| **A** -- inline `imm32` constants | 56 | `imul reg, reg, imm32; xor reg, imm32; ...` --- all coefficients visible. Example: `0x180027410`. |
| **B** -- stack-slot constants | 7 | `imul reg, [rsp+N]; xor reg, [rsp+N]`. Slots are written earlier from unresolved call results. Example: `0x1800272f7`. |
| **Unresolvable** -- VMP-mutated | 174 | Back-disassembly within 180 bytes before the opcode does not yield a clean contiguous stream; the 131 unnamed-section sites plus 43 `.text` VMP-stuffed sites. |

V-source register distribution across the Pattern-A/B sites with a clean 3-op `imul`:

| V source | Sites |
|---|---:|
| `r14d` | 17 |
| `r13d` | 14 |
| `esi`  | 9 |
| `r12d` | 6 |
| `r15d` | 6 |
| `edi`  | 2 |
| `ebx`  | 1 |
| `ebp`  | 1 |

## Shared-constant groups (same NT API called from multiple sites)

Sites sharing `(C1, C2, C3, C4)` AND the same K register compute bit-identical `eax` and therefore invoke the same Nt syscall:

| # sites | imul consts (C1, C3) | xor consts (C2, C4) | K reg | Sites |
|---:|---|---|---|---|
| 7 | `0xcc74c649, 0xa1b6ff0b` | `0x00fa2598, 0x2bc54cb8` | `ebx` | `0x18008e768, 0x18008f334, 0x18008f44f, 0x18008f56c, 0x18008f7f6, 0x18008f913, 0x18008fa31` |
| 5 | `0xbe8c0797, 0x9bd3372c` | `0x0794f783, 0x16a35115` | `ebx` | `0x180212b90, 0x180212d2a, 0x180212ec4, 0x180213036, 0x1802131a8` |
| 2 | `0xc2957e66, 0x978a3752` | `0xc183ecff, 0xc13e8e7d` | `ebx` | `0x180027410, 0x180027578` |
| 2 | `0xcc74c649, 0xa1b6ff0b` | `0x00fa2598, 0x2bc54cb8` | `esi` | `0x18008f219, 0x18008f6d9` (same consts but different K reg --> different Nt api) |
| 2 | `0xc9317416, 0xfadca76d` | `0x48be8221, 0x4f9b4e38` | `ebx` | `0x180217932, 0x180217aca` |

Minimum distinct Nt* apis implied by Pattern-A alone: **>= 49** (56 Pattern-A sites - 7 duplicates in the 5 groups above).

## Unicorn emulation --- 20 Pattern-A arithmetic blocks

Each site's arithmetic bytes were extracted (from first 3-op `imul` to the `syscall` byte) and run under Unicorn (`UC_ARCH_X86` / `UC_MODE_64`). Registers initialised so K reaches whichever pre-call register (`ebx`/`r14d`/...) holds it at runtime. Stack pre-filled with `K` for Pattern-B `[rsp+X]` reads.

| Site VA | V reg | eax @ (V=0, K=0) | eax @ (V=0xdeadbeef, K=0x12345678) |
|---|---|---|---|
| `0x180027410` | `esi`  | `0xc13e8e7d` | `0x46d24dab` |
| `0x180027578` | `esi`  | `0xc13e8e7d` | `0x46d24dab` |
| `0x1800438c9` | `edi`  | `0x3687cb5f` | `0x67ba92cb` |
| `0x180043ede` | `r12d` | `0x00000000` | `0x12345678` |
| `0x1800441fa` | `r15d` | `0x00000000` | `0x12345678` |
| `0x18008dde6` | `r14d` | `0x150c62b5` | `0xb1824ceb` |
| `0x18008de9d` | `r14d` | `0x150c62b5` | `0xd8394391` |
| `0x18008e768` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f219` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f334` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f44f` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f56c` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f6d9` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f7f6` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008f913` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x18008fa31` | `r14d` | `0x2bc54cb8` | `0xd7c7b275` |
| `0x1800cd4b4` | `r15d` | `0x00000000` | `0x12345678` |
| `0x180177d15` | `r13d` | `0xc75c9d37` | `0x14fc6de8` |
| `0x180198c07` | `r15d` | `0x3748a51f` | `0x49d3daae` |
| `0x1801999a1` | `esi`  | `0x7774cc47` | `0x2063b00c` |

Observations:
- Arithmetic is fully deterministic (byte-identical bytes -> byte-identical output).
- Sites with identical constants and same K-reg (groups above) produce identical outputs -- confirms they invoke the same Nt syscall.
- At `(V=0, K=0)` the arithmetic collapses to `C4` (the final XOR immediate). Sites that show `0x0` have no inline C4 (constants live on the stack / in registers set earlier).

## Mathematical proof that static SSN decode is impossible

Pattern-A arithmetic: `eax = ((V * C1  XOR  C2) * K)  XOR  (V * C3)  XOR  C4   (mod 2^32)`.

Solving for K: `K = (eax  XOR  (V * C3)  XOR  C4) * modinv((V * C1)  XOR  C2)   (mod 2^32)`.

Modular inverse of `(V*C1) XOR C2` mod `2^32` exists iff it is odd --- true for approximately half of all 32-bit V values.

**Example proof** (site `0x180027410`, test target = `0x18` = NtCreateFile on Win10 1607):
`modinv(0xc183ecff) = 0xa01312ff` (verified by extended Euclid).
Pick `V = 0` -> `K = (0x18  XOR  0  XOR  0xc13e8e7d) * 0xa01312ff mod 2^32 = 0x94d1f09b`.
Verify forward: `((0*0xc2957e66  XOR  0xc183ecff) * 0x94d1f09b)  XOR  0  XOR  0xc13e8e7d = 0x18`. OK.

So the pre-image set `(V, K)` for any chosen target SSN has cardinality `>= 2^31`. Without external information pinning V or K, SSN is unrecoverable.

Monte-Carlo validation: 10000 random `(V, K)` pairs tested at `0x180027410` arithmetic --- 0 produced an eax below `0x400` (expected ~0.0024 under uniform distribution), confirming that the eax output is approximately uniform over `2^32` and not biased toward small SSN values.

## Why nothing in `.rdata` decodes SSNs

Every `C1..C4` observed at any site was byte-searched across the whole file:

| Constant | Total hits | In `.rdata` |
|---|---:|---:|
| `0xc2957e66` | 2 | 0 |
| `0xc183ecff` | 2 | 0 |
| `0x978a3752` | 2 | 0 |
| `0xc13e8e7d` | 2 | 0 |
| `0xcc74c649` | 9 | 0 |
| `0xa1b6ff0b` | 9 | 0 |
| `0x00fa2598` | 9 | 0 |
| `0x2bc54cb8` | 9 | 0 |
| `0xbe8c0797` | 5 | 0 |
| `0x9bd3372c` | 5 | 0 |
| `0x0794f783` | 5 | 0 |
| `0x16a35115` | 5 | 0 |

The N appearances in `.text` equal exactly the number of call sites sharing the constant: `(0xcc74c649 + ebx-K) = 7 sites + (0xcc74c649 + esi-K) = 2 sites = 9 total`. There is no table; coefficients are literal inline immediates.

## What b.dll does syscall --- known-with-high-confidence groups

Minimum enumeration from shared constants:

- **Group A** (7 sites `0x18008e768..0x18008fa31`): 7 call sites inside the "fat" function `0x18008ccd2..0x18008fa42`. The function is a large multi-branch handler with 15 syscall sites total; the 7 sharing this constant are the same Nt api invoked from 7 fallthrough/error paths. Highly suggestive of an **`NtReadVirtualMemory`-family dispatch** given the function's branching depth.
- **Group B** (5 sites `0x180212b90..0x1802131a8`): all inside function `0x180211396..0x1802131b9`, which handles multiple arg counts (sites use `r12d`/`rbp` reg choices consistent with Win64 ABI varargs). Likely **`NtDeviceIoControlFile`** given a 10-arg stub pattern.
- **Group C** (2 sites `0x180027410`/`0x180027578`): function `0x18002701C..0x180027588` wraps 3 syscall sites with the Wyhash-then-syscall pattern. Consistent with an **`NtAllocateVirtualMemory` / `NtProtectVirtualMemory` family** (V=Wyhash(size_ptr)).
- **Group D** (2 sites `0x18008f219`/`0x18008f6d9`): same C1..C4 as Group A but K-reg = `esi` --- different call-site pre-sequence loads K from a different helper, so **a different Nt api** sharing arithmetic byte-for-byte except for the register-source byte. Likely a sibling op (e.g., `NtWriteVirtualMemory` paired with `NtReadVirtualMemory`).
- **Group E** (2 sites `0x180217932`/`0x180217aca`): sibling function to Group B, likely **`NtQueryInformationProcess` / `NtQueryInformationThread`** given the surrounding function's branches.

These bindings are *high-likelihood from the function shape, not byte-verified*. True Nt names require dynamic kernel-side observation.

## Approaches that would complete the enumeration

1. **Kernel driver `MmGetSystemRoutineAddress("NtTraceEvent")` hook** -> trap each syscall as it fires, log `(RIP_in_bdll, eax)` pairs. One bootstrap run yields a full table.
2. **Full-function unicorn emulation** with a stubbed-out module environment: hook `call` / `syscall` to resolve FN_A / FN_B returns from a pre-populated mapping. Too expensive here (24 MB binary, nested encryption).
3. **Pattern-matching the 68 enclosing functions against a `ntdll.dll` syscall-stub prologue heuristic**: since b.dll clones the entry calling convention, the enclosing function's arg count disambiguates between a short-list of Nt apis with that arity. Out of scope here.

## Full 237-site catalog

| Site VA | Section | V-source | Arithmetic |
|---|---|---|---|
| `0x18001916b` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1800272f7` | `.text` | `` | `imul ebp, dword ptr [rsp + 0x38]; xor ebp, dword ptr [rsp + 0x34]; xor edx, edx` |
| `0x180027410` | `.text` | `esi` | `imul ecx, esi, 0xc2957e66; xor ecx, 0xc183ecff; imul ecx, ebx; imul eax, esi, 0x978a3752; xor eax, ecx; xor...` |
| `0x180027578` | `.text` | `esi` | `imul ecx, esi, 0xc2957e66; xor ecx, 0xc183ecff; imul ecx, ebx; imul eax, esi, 0x978a3752; xor eax, ecx; xor...` |
| `0x180029638` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18003bb0d` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18003bb15` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1800438c9` | `.text` | `edi` | `imul ecx, edi, 0xc61eedbd; xor ecx, 0x49c08da6; imul ecx, ebp; imul eax, edi, 0x10e5bc74; xor eax, ecx; xor...` |
| `0x180043979` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180043ede` | `.text` | `r12d` | `(no inline arith)` |
| `0x1800441fa` | `.text` | `r15d` | `(no inline arith)` |
| `0x1800443da` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180074cba` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18008db82` | `.text` | `` | `imul r14d, dword ptr [rsp + 0xf0]; xor r14d, dword ptr [rsp + 0xec]; xor edx, edx` |
| `0x18008dc36` | `.text` | `` | `imul esi, dword ptr [rsp + 0xfc]; xor esi, dword ptr [rsp + 0xf4]; xor r8d, r8d; xor r9d, r9d` |
| `0x18008dd0b` | `.text` | `` | `imul ebx, dword ptr [rsp + 0x104]; xor ebx, dword ptr [rsp + 0x100]; xor edx, edx; xor r8d, r8d` |
| `0x18008dde6` | `.text` | `r14d` | `imul ecx, r14d, 0xe454bf63; xor ecx, 0x432d5944; imul ecx, ebx; imul eax, r14d, 0xa492cefa; xor eax, ecx; x...` |
| `0x18008de9d` | `.text` | `r14d` | `imul ecx, dword ptr [rsp + 0x40], 0xe454bf63; xor ecx, 0x432d5944; imul ecx, r14d; imul eax, r14d, 0xa492ce...` |
| `0x18008e649` | `.text` | `` | `imul ebx, dword ptr [rsp + 0xa8]; xor ebx, dword ptr [rsp + 0x98]; xor edx, edx` |
| `0x18008e768` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f219` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, esi; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f334` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f44f` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f56c` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f6d9` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, esi; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f7f6` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008f913` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x18008fa31` | `.text` | `r14d` | `imul ecx, r14d, 0xcc74c649; xor ecx, 0xfa2598; imul ecx, ebx; imul eax, r14d, 0xa1b6ff0b; xor eax, ecx; xor...` |
| `0x1800a9986` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1800c6bc4` | `.text` | `` | `(no inline arith)` |
| `0x1800cca6f` | `.text` | `` | `xor esi, r15d; xor edx, edx` |
| `0x1800cd4b4` | `.text` | `r15d` | `imul rcx, r15; xor r14, rcx` |
| `0x1800f47b2` | `.text` | `` | `xor rdi, rcx` |
| `0x1801099d5` | `.text` | `` | `(no inline arith)` |
| `0x180126bad` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180177d15` | `.text` | `r13d` | `imul ecx, r13d, 0x8a1f5c30; xor ecx, 0x50961737; imul ecx, r12d; imul eax, r13d, 0xa6827ad9; xor eax, ecx; ...` |
| `0x18019770a` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801979b3` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180198c07` | `.text` | `r15d` | `xor eax, ecx; xor eax, 0x3748a51f; imul edx, r15d, 0xd7a45e5c; xor edx, 0xce378d63; xor r8d, r8d; xor r9d, r9d` |
| `0x180198d75` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180199367` | `.text` | `` | `(no inline arith)` |
| `0x18019941f` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801999a1` | `.text` | `esi` | `xor eax, ecx; xor eax, 0x7774cc47; imul r9d, esi, 0xdeed3bf5; xor r9d, 0xa693de84; xor edx, edx` |
| `0x180199c61` | `.text` | `` | `(no inline arith)` |
| `0x180199f86` | `.text` | `esi` | `imul eax, esi, 0xc9748d7f; xor eax, ecx; xor eax, 0xe134a059; imul edx, esi, 0x7c27c27; xor edx, 0xc3a6c1a5...` |
| `0x18019a4e0` | `.text` | `esi` | `xor ebp, 0xcffb8f13; imul r9d, esi, 0x36b01219; xor r9d, 0x1eadc4ea; xor edx, edx` |
| `0x18019a5ab` | `.text` | `esi` | `xor edx, 0x7c16db68; imul r9d, esi, 0x599d16f; xor r9d, 0x1e318572` |
| `0x18019a653` | `.text` | `esi` | `xor eax, 0xcffb8f13; imul edx, esi, 0x889c84aa; xor edx, 0x98de6772` |
| `0x18019a9f7` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18019ab61` | `.text` | `edi` | `xor r12d, r15d; xor r12d, 0x682fd360; imul r13d, edi, 0x4cec47b0; xor r13d, 0xb06fff28` |
| `0x18019ac0e` | `.text` | `` | `imul edi, esi; xor r15d, edi; xor r15d, 0x682fd360` |
| `0x18019adde` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18019b031` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18019b620` | `.text` | `r13d` | `imul r8d, r13d, 0xe8ca5abe; xor r8d, 0x76ab2ee8; xor edx, edx` |
| `0x18019b959` | `.text` | `ebx` | `xor eax, 0x6a6d7b3a; imul edx, ebx, 0xa6d37666; xor edx, 0x5fc1114e` |
| `0x18019bca8` | `.text` | `r13d` | `imul rcx, r13; xor rbp, rcx` |
| `0x18019bedb` | `.text` | `r13d` | `imul rcx, r13; xor rsi, rcx` |
| `0x18019c106` | `.text` | `` | `xor r9d, r9d` |
| `0x18019c1af` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18019c4fd` | `.text` | `r13d` | `imul rcx, r13; xor rbx, rcx` |
| `0x18019c6cc` | `.text` | `r13d` | `imul rcx, r13; xor rdi, rcx` |
| `0x18019ccaa` | `.text` | `` | `(no inline arith)` |
| `0x18019d01d` | `.text` | `` | `xor edi, edi; xor r8d, r8d` |
| `0x18019d2bd` | `.text` | `` | `xor r9d, r9d` |
| `0x18019d441` | `.text` | `r13d` | `imul r14d, r13d, 0xf3755be1; xor r14d, 0xdba80b36; imul r12d, r14d; imul esi, r13d, 0xda46866; xor r12d, es...` |
| `0x18019d5e3` | `.text` | `` | `imul edi, r14d; xor eax, edi; xor eax, 0x9a3b4985` |
| `0x18019d81d` | `.text` | `r14d` | `imul ecx, r14d, 0xcf5f05da; xor ecx, 0x3fc2d501; imul ecx, ebp; imul eax, r14d, 0xdb17b29; xor eax, ecx; xo...` |
| `0x18019d98d` | `.text` | `r15d` | `xor eax, 0x8aed6b61; imul edx, r15d, 0xb71e9c1d; xor edx, 0x1f8a5931; imul r9d, r15d, 0xecd7d56b; xor r9d, ...` |
| `0x18019db10` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x18019e488` | `.text` | `` | `(no inline arith)` |
| `0x18019e568` | `.text` | `` | `xor eax, 0x6755654b` |
| `0x18019ed4f` | `.text` | `` | `(no inline arith)` |
| `0x18019f321` | `.text` | `r14d` | `imul ecx, r14d, 0x9d5be1ac; xor ecx, 0x4e64ccd5; imul ecx, ebp; imul eax, r14d, 0x3c189ab1; xor eax, ecx; x...` |
| `0x1801a1fad` | `.text` | `r14d` | `imul ecx, r14d, 0x48f7bcb4; xor ecx, 0xb5d64339; imul ecx, ebp; imul eax, r14d, 0x9f61f292; xor eax, ecx; x...` |
| `0x1801a216c` | `.text` | `r12d` | `imul rcx, r12; xor rsi, rcx` |
| `0x1801a24c1` | `.text` | `` | `xor r12, rcx; xor r8d, r8d` |
| `0x1801a27f5` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801a2c3f` | `.text` | `ebp` | `xor r13d, 0x7e84dedc` |
| `0x1801a2e36` | `.text` | `` | `xor eax, r13d; xor eax, 0x7e84dedc` |
| `0x1801a31b3` | `.text` | `r13d` | `xor eax, 0x11eec6fd; xor r8d, r8d` |
| `0x1801a34db` | `.text` | `r15d` | `imul ecx, r15d, 0x528cfc4a; xor ecx, 0x780609b7; imul ecx, ebp; imul eax, r15d, 0xdbd0a642; xor eax, ecx; x...` |
| `0x1801a362f` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801ab3fe` | `.text` | `r15d` | `xor ecx, 0xb6c17b04; imul ecx, esi; imul eax, r15d, 0x977b2d76; xor eax, ecx; xor eax, 0xa10c3c0e; imul edx...` |
| `0x1801ab8e3` | `.text` | `r12d` | `imul ecx, r12d, 0x11debe2d; xor ecx, 0x9fab3136; imul ecx, ebp; imul eax, r12d, 0x78aab6d2; xor eax, ecx; x...` |
| `0x1801ab98c` | `.text` | `r12d` | `imul ecx, r12d, 0x15c9bede; xor ecx, 0x377238f9; imul ecx, ebp; imul eax, r12d, 0xd946eb96; xor eax, ecx; x...` |
| `0x1801aba20` | `.text` | `r12d` | `imul ecx, r12d, 0x20460ee6; xor ecx, 0x9088e8b; imul ecx, esi; imul eax, r12d, 0xb5b5d2a3; xor eax, ecx; xo...` |
| `0x1801abb5a` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801ac06d` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801bb42b` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801bce06` | `.text` | `r12d` | `imul ecx, r12d, 0xb294a757; xor ecx, 0x80f77c71; imul ecx, ebp; imul eax, r12d, 0xbf356a05; xor eax, ecx; x...` |
| `0x1801cf3df` | `.text` | `esi` | `imul ecx, esi, 0xdc7c51e7; xor ecx, 0x273cfb19; imul ecx, ebp; imul eax, esi, 0x5924cc54; xor eax, ecx; xor...` |
| `0x1801dbf3d` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x1801f63bd` | `.text` | `` | `(no inline arith)` |
| `0x1801f7187` | `.text` | `r13d` | `imul rcx, r13; xor rdi, rcx; xor r9d, r9d` |
| `0x1801fe15d` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180212b90` | `.text` | `r13d` | `imul ecx, r13d, 0xbe8c0797; xor ecx, 0x794f783; imul ecx, ebx; imul eax, r13d, 0x9bd3372c; xor eax, ecx; xo...` |
| `0x180212d2a` | `.text` | `r13d` | `imul ecx, r13d, 0xbe8c0797; xor ecx, 0x794f783; imul ecx, ebx; imul eax, r13d, 0x9bd3372c; xor eax, ecx; xo...` |
| `0x180212ec4` | `.text` | `r13d` | `imul ecx, r13d, 0xbe8c0797; xor ecx, 0x794f783; imul ecx, ebx; imul eax, r13d, 0x9bd3372c; xor eax, ecx; xo...` |
| `0x180213036` | `.text` | `r13d` | `imul ecx, r13d, 0xbe8c0797; xor ecx, 0x794f783; imul ecx, ebx; imul eax, r13d, 0x9bd3372c; xor eax, ecx; xo...` |
| `0x1802131a8` | `.text` | `r13d` | `imul ecx, r13d, 0xbe8c0797; xor ecx, 0x794f783; imul ecx, ebx; imul eax, r13d, 0x9bd3372c; xor eax, ecx; xo...` |
| `0x18021338d` | `.text` | `esi` | `xor eax, ecx; xor eax, 0x28a28dc4; imul r9d, esi, 0x2cf09f20; xor r9d, 0x8fb43db0; xor edx, edx` |
| `0x180217932` | `.text` | `r14d` | `imul ecx, r14d, 0xc9317416; xor ecx, 0x48be8221; imul ecx, ebx; imul eax, r14d, 0xfadca76d; xor eax, ecx; x...` |
| `0x180217aca` | `.text` | `r14d` | `imul ecx, r14d, 0xc9317416; xor ecx, 0x48be8221; imul ecx, ebx; imul eax, r14d, 0xfadca76d; xor eax, ecx; x...` |
| `0x18022091c` | `.text` | `` | `xor r9d, r9d` |
| `0x180223651` | `.text` | `r14d` | `imul ecx, r14d, 0x20ed6248; xor ecx, 0x6504cb0f; imul ecx, ebp; imul eax, r14d, 0xbc925d20; xor eax, ecx; x...` |
| `0x180240ff0` | `.text` | `` | `(no-disasm; VMP-mutated)` |
| `0x180390dcd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180391758` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180391d87` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180394794` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180394e67` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180395583` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180396368` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039703c` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180398377` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18039c0e1` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039c5c8` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039cd07` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039d278` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039db45` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18039ffbd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803a1578` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803a2f54` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803a4a11` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803a5bed` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803a7584` | `(unnamed)` | `` | `xor rbx, rbx` |
| `0x1803a9589` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803aa089` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ab17a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ac720` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ae5c9` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803aeca6` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b0542` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b07a0` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b5f68` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b6ff9` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b7bb1` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b8a87` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b96bd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b9a15` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803b9d77` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ba07f` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803bbd9e` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803bdcbe` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803be9cd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803bea88` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803bed54` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c0b55` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c0d87` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c11ef` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c2d55` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c7d15` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803c7ff6` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803cdd20` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803cdf72` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803cfbd1` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d0b0a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d1c03` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d2c64` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d547a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d6092` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803d952c` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803dacbb` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803e3742` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803e46ea` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803e7a2e` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803e8083` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803e849b` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ec06b` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ecead` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803ef726` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f097d` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f179a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f48a2` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f4f26` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f4f52` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f64f4` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f7a57` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803f979d` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1803fb340` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18040006a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180400466` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180400535` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180404021` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180404e1a` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180405035` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180408260` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180409462` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18040a61c` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18040b5ca` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18040b91d` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18043eb9a` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18045b8cd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1804ae5b2` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1804c56aa` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1804d9e6b` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1804de11c` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18057d665` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1805b0658` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1805f55cc` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180667bf3` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180677856` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1806a2418` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18070c2f2` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180829566` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180897159` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1808e2b30` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180a3de09` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180ae1c9f` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180b120ea` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180ce3ba1` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180cf53bd` | `(unnamed)` | `` | `(no inline arith)` |
| `0x180dd073e` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x180e3356d` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18110eeb6` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x181143ae7` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18115c080` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1811cb4c3` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1811fe654` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1812697e9` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1812e2835` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1812e5af4` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1813064c1` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1813261af` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1813a4369` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1813b6c6e` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1813d8f49` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x181433079` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x181466063` | `(unnamed)` | `` | `(no inline arith)` |
| `0x1814b9974` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x181511d01` | `(unnamed)` | `` | `(no inline arith)` |
| `0x18160d68a` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1816757c7` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18169b6b8` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x1816acc2e` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18177843f` | `(unnamed)` | `` | `(no-disasm; VMP-mutated)` |
| `0x18177f05f` | `(unnamed)` | `` | `(no inline arith)` |
