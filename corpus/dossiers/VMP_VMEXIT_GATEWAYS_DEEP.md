# VMP VMEXIT gateway deep-dive

- Binary: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`
- ImageBase: `0x140000000`
- Gateways analyzed: **23**
- Linear-disasm window: 800 insns (extended to 3200 for runaway)
- E9-chain follow-depth: 8
- Callee fingerprint window: 200 insns

## Host-service category tally

| category | gateways | share |
|---|---:|---:|
| `shared_epilogue` | 11 | 47.8% |
| `vm_dispatcher_reentry` | 6 | 26.1% |
| `vm_opcode_body` | 4 | 17.4% |
| `spinwait` | 1 | 4.3% |
| `memory_op` | 1 | 4.3% |

## Top destination VAs (fan-in)

| destination VA | fan-in |
|---|---:|
| `0x14026e200` | 4 |
| `0x14003f224` | 1 |
| `0x1401e3c08` | 1 |
| `0x1401ee3ff` | 1 |
| `0x14027c200` | 1 |
| `0x14153ec28` | 1 |

## Per-gateway full exit-path trace

### Gateway 1: `0x14003f224` (from handler `0x14003f2cc`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 67 insns
- Terminator     : `jmp 0x14003f224` @ `0x14003f336`
- Category       : **spinwait**
- E9 chain       : 2 hops -> final `cycle`
    - hop 1: `0x14003f224` -> `tail_call_rel32` term=`jmp 0x14003f224` 
    - hop 2: `0x14003f224` -> `cycle` term=`-` 

### Gateway 2: `0x1400772ce` (from handler `0x14007728c`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 21 insns
- Terminator     : `jmp rdi` @ `0x140077321`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `rdi` source=`other` value=`None` def=`add rdi, qword ptr [r12 + 0xb8]`

### Gateway 3: `0x1401e3df6` (from handler `0x1401e3bbd`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 14 insns
- Terminator     : `jmp 0x1401e3c08` @ `0x1401e3e3c`
- Category       : **shared_epilogue**
- E9 chain       : 1 hops -> final `ret`
    - hop 1: `0x1401e3c08` -> `ret` term=`ret` 

### Gateway 4: `0x1401e8401` (from handler `0x1401e80c9`)

- Stage-26 class : `ret`
- Walked class   : `ret` after 32 insns
- Terminator     : `ret` @ `0x1401e847f`
- Category       : **shared_epilogue**
- Returned RAX   : kind=`other` value=`None` last-write=`imul rax, rdx`

### Gateway 5: `0x1401e90bb` (from handler `0x1401e8ec1`)

- Stage-26 class : `ret`
- Walked class   : `ret` after 10 insns
- Terminator     : `ret` @ `0x1401e90cb`
- Category       : **shared_epilogue**
- Returned RAX   : kind=`no_rax_write` value=`None` last-write=`no rax write before ret`

### Gateway 6: `0x1401e90ab` (from handler `0x1401e8f82`)

- Stage-26 class : `ret`
- Walked class   : `ret` after 15 insns
- Terminator     : `ret` @ `0x1401e90cb`
- Category       : **shared_epilogue**
- Returned RAX   : kind=`other` value=`None` last-write=`test rax, rsi`

### Gateway 7: `0x1401ee563` (from handler `0x1401ee4a8`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 8 insns
- Terminator     : `jmp 0x1401ee3ff` @ `0x1401ee57d`
- Category       : **shared_epilogue**
- E9 chain       : 1 hops -> final `ret`
    - hop 1: `0x1401ee3ff` -> `ret` term=`ret` 

### Gateway 8: `0x1401eed43` (from handler `0x1401eec04`)

- Stage-26 class : `ret`
- Walked class   : `ret` after 20 insns
- Terminator     : `ret` @ `0x1401eed75`
- Category       : **shared_epilogue**
- Returned RAX   : kind=`other` value=`None` last-write=`test rax, r13`

### Gateway 9: `0x1401eed43` (from handler `0x1401eeca2`)

- Stage-26 class : `ret`
- Walked class   : `ret` after 20 insns
- Terminator     : `ret` @ `0x1401eed75`
- Category       : **shared_epilogue**
- Returned RAX   : kind=`other` value=`None` last-write=`test rax, r13`

### Gateway 10: `0x1401f0c59` (from handler `0x1401f0bec`)

- Stage-26 class : `call_extern`
- Walked class   : `ret` after 282 insns
- Terminator     : `ret` @ `0x1401f1214`
- Category       : **memory_op**
- Returned RAX   : kind=`other` value=`None` last-write=`cmp eax, 0x96ddf60f`
- Hints          : memory_op=1, memset_const=1
- Callee VA      : `0x14027c200`  term=`ret`

### Gateway 11: `0x14026dbce` (from handler `0x14026d098`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 26 insns
- Terminator     : `jmp 0x14026dc4c` @ `0x14026dc45`
- Category       : **shared_epilogue**
- E9 chain       : 5 hops -> final `ret`
    - hop 1: `0x14026dc4c` -> `tail_call_rel32` term=`jmp 0x14026dc8c` 
    - hop 2: `0x14026dc8c` -> `tail_call_rel32` term=`jmp 0x14026e15f` 
    - hop 3: `0x14026e15f` -> `tail_call_rel32` term=`jmp 0x14026e19a` 
    - hop 4: `0x14026e19a` -> `tail_call_rel32` term=`jmp 0x14026e200` 
    - hop 5: `0x14026e200` -> `ret` term=`ret` 

### Gateway 12: `0x14026d924` (from handler `0x14026d6bb`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 22 insns
- Terminator     : `jmp 0x14026dbce` @ `0x14026d980`
- Category       : **shared_epilogue**
- E9 chain       : 6 hops -> final `ret`
    - hop 1: `0x14026dbce` -> `tail_call_rel32` term=`jmp 0x14026dc4c` 
    - hop 2: `0x14026dc4c` -> `tail_call_rel32` term=`jmp 0x14026dc8c` 
    - hop 3: `0x14026dc8c` -> `tail_call_rel32` term=`jmp 0x14026e15f` 
    - hop 4: `0x14026e15f` -> `tail_call_rel32` term=`jmp 0x14026e19a` 
    - hop 5: `0x14026e19a` -> `tail_call_rel32` term=`jmp 0x14026e200` 
    - hop 6: `0x14026e200` -> `ret` term=`ret` 

### Gateway 13: `0x14026d924` (from handler `0x14026d877`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 22 insns
- Terminator     : `jmp 0x14026dbce` @ `0x14026d980`
- Category       : **shared_epilogue**
- E9 chain       : 6 hops -> final `ret`
    - hop 1: `0x14026dbce` -> `tail_call_rel32` term=`jmp 0x14026dc4c` 
    - hop 2: `0x14026dc4c` -> `tail_call_rel32` term=`jmp 0x14026dc8c` 
    - hop 3: `0x14026dc8c` -> `tail_call_rel32` term=`jmp 0x14026e15f` 
    - hop 4: `0x14026e15f` -> `tail_call_rel32` term=`jmp 0x14026e19a` 
    - hop 5: `0x14026e19a` -> `tail_call_rel32` term=`jmp 0x14026e200` 
    - hop 6: `0x14026e200` -> `ret` term=`ret` 

### Gateway 14: `0x14026e15f` (from handler `0x14026dd34`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 16 insns
- Terminator     : `jmp 0x14026e19a` @ `0x14026e196`
- Category       : **shared_epilogue**
- E9 chain       : 2 hops -> final `ret`
    - hop 1: `0x14026e19a` -> `tail_call_rel32` term=`jmp 0x14026e200` 
    - hop 2: `0x14026e200` -> `ret` term=`ret` 

### Gateway 15: `0x140530167` (from handler `0x14052e9dc`)

- Stage-26 class : `runaway`
- Walked class   : `runaway` after 800 insns
- Terminator     : `add rsi, rcx` @ `0x140530e54`
- Category       : **vm_opcode_body**
- Extended walk  : term=`jmp 0x140531151` class=`tail_call_rel32` insns=951

### Gateway 16: `0x14060549c` (from handler `0x140604b8e`)

- Stage-26 class : `runaway`
- Walked class   : `runaway` after 800 insns
- Terminator     : `and edx, r14d` @ `0x1406060cd`
- Category       : **vm_opcode_body**
- Extended walk  : term=`mov eax, esi` class=`runaway` insns=3200

### Gateway 17: `0x140838bd5` (from handler `0x1408380d0`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 372 insns
- Terminator     : `jmp rcx` @ `0x140839256`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `rcx` source=`other` value=`None` def=`add rcx, rax`

### Gateway 18: `0x140fd5a0a` (from handler `0x140fd5994`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 42 insns
- Terminator     : `jmp r9` @ `0x140fd5ac2`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `r9` source=`other` value=`None` def=`add r9, rax`

### Gateway 19: `0x14153ea3a` (from handler `0x14153dfa1`)

- Stage-26 class : `tail_call_rel32`
- Walked class   : `tail_call_rel32` after 104 insns
- Terminator     : `jmp 0x14153ec28` @ `0x14153ec24`
- Category       : **vm_opcode_body**
- E9 chain       : 1 hops -> final `runaway`
    - hop 1: `0x14153ec28` -> `runaway` term=`setne r13b` 

### Gateway 20: `0x14197a581` (from handler `0x14197a541`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 62 insns
- Terminator     : `jmp rdx` @ `0x14197a69d`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `rdx` source=`other` value=`None` def=`add rdx, rcx`

### Gateway 21: `0x141e0b637` (from handler `0x141e0b5a6`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 95 insns
- Terminator     : `jmp r9` @ `0x141e0b7ad`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `r9` source=`other` value=`None` def=`add r9, rdi`

### Gateway 22: `0x141ee0437` (from handler `0x141ee031d`)

- Stage-26 class : `jmp_reg`
- Walked class   : `jmp_reg` after 24 insns
- Terminator     : `jmp rdi` @ `0x141ee0499`
- Category       : **vm_dispatcher_reentry**
- Jump register  : `rdi` source=`other` value=`None` def=`add rdi, r11`

### Gateway 23: `0x14271e532` (from handler `0x14271e151`)

- Stage-26 class : `runaway`
- Walked class   : `runaway` after 800 insns
- Terminator     : `mov r9, rcx` @ `0x14271f2dc`
- Category       : **vm_opcode_body**
- Extended walk  : term=`jmp 0x14272057d` class=`tail_call_rel32` insns=1889

## Gateway membership per category

### `shared_epilogue` (11)

| src_handler | gateway | terminator |
|---|---|---|
| `0x1401e3bbd` | `0x1401e3df6` | `jmp 0x1401e3c08` |
| `0x1401e80c9` | `0x1401e8401` | `ret` |
| `0x1401e8ec1` | `0x1401e90bb` | `ret` |
| `0x1401e8f82` | `0x1401e90ab` | `ret` |
| `0x1401ee4a8` | `0x1401ee563` | `jmp 0x1401ee3ff` |
| `0x1401eec04` | `0x1401eed43` | `ret` |
| `0x1401eeca2` | `0x1401eed43` | `ret` |
| `0x14026d098` | `0x14026dbce` | `jmp 0x14026dc4c` |
| `0x14026d6bb` | `0x14026d924` | `jmp 0x14026dbce` |
| `0x14026d877` | `0x14026d924` | `jmp 0x14026dbce` |
| `0x14026dd34` | `0x14026e15f` | `jmp 0x14026e19a` |

### `vm_dispatcher_reentry` (6)

| src_handler | gateway | terminator |
|---|---|---|
| `0x14007728c` | `0x1400772ce` | `jmp rdi` |
| `0x1408380d0` | `0x140838bd5` | `jmp rcx` |
| `0x140fd5994` | `0x140fd5a0a` | `jmp r9` |
| `0x14197a541` | `0x14197a581` | `jmp rdx` |
| `0x141e0b5a6` | `0x141e0b637` | `jmp r9` |
| `0x141ee031d` | `0x141ee0437` | `jmp rdi` |

### `vm_opcode_body` (4)

| src_handler | gateway | terminator |
|---|---|---|
| `0x14052e9dc` | `0x140530167` | `add rsi, rcx` |
| `0x140604b8e` | `0x14060549c` | `and edx, r14d` |
| `0x14153dfa1` | `0x14153ea3a` | `jmp 0x14153ec28` |
| `0x14271e151` | `0x14271e532` | `mov r9, rcx` |

### `spinwait` (1)

| src_handler | gateway | terminator |
|---|---|---|
| `0x14003f2cc` | `0x14003f224` | `jmp 0x14003f224` |

### `memory_op` (1)

| src_handler | gateway | terminator |
|---|---|---|
| `0x1401f0bec` | `0x1401f0c59` | `ret` |

## Top-5 most-called host destinations

The VM delegates most heavily to these addresses.

| destination VA | fan-in | note |
|---|---:|---|
| `0x14026e200` | 4 | in `.text` |
| `0x14003f224` | 1 | in `.text` |
| `0x1401e3c08` | 1 | in `.text` |
| `0x1401ee3ff` | 1 | in `.text` |
| `0x14027c200` | 1 | in `.text` |

## Key findings

- **Gateway 10 (0x1401f0c59) -> 0x14027c200 is the ONLY gateway
  that delegates to a recognizable native host primitive.** The
  callee starts with `movzx edx, dl; movabs r9, 0x0101010101010101;
  imul rdx, r9; movq xmm0, rdx; movlhps xmm0, xmm0; movups [rcx],
  xmm0; ...` -- the textbook x64 memset byte-broadcast prologue.

- **The top destination 0x14026e200 (fan-in 4) is NOT a service
  function; it is the shared function EPILOGUE** of the enclosing
  native caller. Its body reads `mov rbx,[rsp+0x238]; movaps xmm6,
  [rsp+0x1d0]; add rsp,0x1e0; pop r15/r14/r13/r12/rdi/rsi/rbp; ret`.
  Four gateways (11-14) chain through a tree of E9 jumps that all
  collapse into this single restore+ret sink, meaning those VM
  'exits' are structurally returning the enclosing native function
  (which hosts the VM) back to its caller.

- **13 of 23 gateways (shared_epilogue + vm_dispatcher_reentry) are
  VM-internal glue**, not host-service entries. The VM exits merely
  to restore saved state and either (a) return to the host code
  that invoked the VM or (b) re-enter the dispatcher via a computed
  jump whose target is loaded from VM context (`r12`-based).

- **4 'runaway' gateways look like inlined VM-opcode bodies**
  (long arithmetic-heavy sequences with movabs 64-bit constants
  xored against stack slots, classic VMP constant-obfuscated code).

- **Zero gateways reach crypto, kernel introspection, logging/
  telemetry, or Windows API imports.** The driver's one real
  IAT entry (`FLTMGR!FltRegisterFilter`) is not reached from any
  VMEXIT gateway, and the driver's syscall and crypto work happen
  OUTSIDE the VM in other native functions.

## Category legend

- `crypto`               - SHA/MD5/xxHash/FNV constants spotted
- `kernel_introspection` - CPUID / RDMSR / RDTSC / SIDT / SGDT / SLDT / SYSCALL
- `memory_op`            - `rep movs`/`stos`, memcpy/memset-shaped code,
                           or memset byte-broadcast immediate
- `windows_api`          - IAT thunk to Nt*/Zw*/Ex*/Ps*/Mm*/Ke*/Rtl*/Flt*
- `logging_telemetry`    - Dbg*/Etw* imports
- `abi_glue`             - tiny ret-only stub returning a scalar
- `shared_epilogue`      - ret-shaped exit; multiple gateways
                           funnel into a single restore+ret sink
- `vm_dispatcher_reentry`- jmp reg where reg is computed from
                           VM context (r12/rbp/rsp slot)
- `vm_opcode_body`       - runaway/long arithmetic-heavy body,
                           likely the VM opcode's native body
- `spinwait`             - gateway tail-calls back to itself
- `unclassified`         - no decisive hint in walked window
