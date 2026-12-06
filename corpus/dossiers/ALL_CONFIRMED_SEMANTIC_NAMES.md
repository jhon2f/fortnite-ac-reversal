# EAC — ALL adversarially-verified cluster semantic names (v1 + v2)

> **SUPERSEDED (audit 2026-12-03):** v1+v2 list (83 labels). Current authoritative list: `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md` (**104** confirmed labels; 6,076 functions inherit, 42.1%).

**83 CONFIRMED across both workflows (958 total findings).**

Each confirmed label has: byte-level evidence + adversarial verifier reasoning.

---

## `0x14038f750` — VMP handler body — pop operand, write result, jmp next-handler (rbp)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 3374
- **Confidence**: high

**What it does**: Each function in this cluster is one leaf VMP bytecode handler inside the virtualized region (0x14038d063 primary context). The body loads the next virtual-IP into rbp from the VM state at r12+0x1a0, reads the current operand slot at r12+0x190 (writing a scalar through the pointer there), zeros/updates the vector result slot at r12+0x198, and ends with `jmp rbp` to transfer to the next handler. With 3374 members (60.23% of the whole driver) this is the dominant VMP handler template; many are reached via the tail `call 0x14038d063` sequence visible at the end of each stub. No calls, no imports, no strings, no constants — pure VM state shuffling.

**Evidence**: At 0x14038f750: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp`. Tail at 0x14038f7b4 `call 0x14038d063` matches the known VMP primary context prologue anchor.

**Verifier reasoning**: Capstone disassembly at 0x14038f750 reproduces every cited instruction byte-for-byte: mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp. Tail body at 0x14038f7b4 is `call 0x14038d063`, matching the known VMP primary-context prologue anchor. Alt-dispatch path at 0x14038f798 performs the canonical VMP frame-reset idiom (mov rsp,r12; call 0x14038d18e; lea rsp,[rsp+0x1c0]; call [rsp+8]). No imports, no strings

---

## `0x1403914b5` — VMP handler with sub-dispatcher call pair (direct+indirect)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 618
- **Confidence**: high

**What it does**: These 618 handlers call two VMP machinery routines in sequence: a direct call to a sub-dispatcher inside the VMP region (e.g. 0x14038d3d8, 0x1403902ad), an indirect `call [rsp+8]` to the stack-stored next-handler, then jmp tail into the body of the virtualized function being emulated. The pattern is: realign stack with `mov rsp,r12; lea rsp,[rsp±0x1c0]`, store a handler index at [rsp+0x190] (values 0/1/2), re-enter the VMP dispatcher, finally tail-jmp into non-VMP code (e.g. 0x141053173). This is the invocation frame used when a VM instruction requires dispatching through more than one lower-level VMP primitive.

**Evidence**: 0x1403914b8 `call 0x14038d3d8`, 0x1403914c5 `call [rsp+8]`, 0x1403914dd `call 0x1403902ad`, then at 0x1403914ea `jmp 0x141053173`. Three code paths write 0/1/2 to [rsp+0x190] (handler selector).

**Verifier reasoning**: Disassembly reproduces the described frame exactly: 0x1403914b8 call 0x14038d3d8 (VMP sub-dispatcher inside VMP region), 0x1403914c5 call [rsp+8] (indirect next-handler), 0x1403914d1 mov qword [rsp+0x190], 0 (selector), 0x1403914dd call 0x1403902ad, 0x1403914ea jmp 0x141053173 (tail into the emulated function body). Two sibling paths at 0x1403914ef and 0x140391508 write immediates 1 and 2 respectively to [rsp+0x190] before falling into the same call 0x1403902ad path, confirming the 0/1/2 selecto

---

## `0x180390a33` — VMP continuation-pop tail trampoline (3-case)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 531
- **Confidence**: high

**What it does**: Each of the 531 functions is a tiny 72-byte VMP-generated tail trampoline that advances a continuation-list stored in the VM context pointed to by r12. It loads the current target into rbp from [r12+0x1a0], dereferences the list head at [r12+0x198] one step, writes the next-node pointer back into both the head and current-target slots, stamps an exit-kind code (0, 1, or 2) into [r12+0x1a8], and tail-jumps via `jmp rbp` to the popped target. The three alternate entry points (mov rbx,1 / mov rbx,2 / fallthrough rbx=0) distinguish which exit-kind the dispatcher was reached through. There are no calls, no imports, no constants - just r12-relative stack-less dispatch.

**Evidence**: Rep 0x180390a33: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp` followed by `mov rbx,1; jmp 0x180390a51` and `mov rbx,2; jmp 0x180390a51`. terminal=jmp, 0 calls, 0 imports, 0 constants, size=72B. Occupies 18.35% of all bdll functions - consistent with 'top 3 VMP exit signature classes = 82% of all exits' known fact.

**Verifier reasoning**: Direct byte verification at 0x180390a33 shows exactly the described structure. Primary entry: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp`. The two alternate entries at 0x180390a63 and 0x180390a6f are `mov rbx,1; jmp 0x180390a51` and `mov rbx,2; jmp 0x180390a51` — both converge to the common epilogue at 0x180390a51 that writes rbx into [r12+0x1a8] and tail-jumps via `jmp rbp`. Refute path fails: the

---

## `0x18039221f` — VMP handler shell wrapping an inline-obf work fn + 3-case tag exit

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 119
- **Confidence**: high

**What it does**: Each function is a VMP-generated handler shell that (a) re-anchors rsp from r12 (`mov rsp, r12`), (b) calls the common VMP register-restore epilogue at 0x180390039, (c) calls an inner inline-obf hash-resolved work function (unique per shell - e.g. 0x18012f144), (d) calls the common VMP register-save prologue at 0x1803920f4, (e) stamps a per-handler 64-bit magic tag (e.g. 0x75fdc677cb3c44d5) into [r12] and tail-jmps to the shared VMP context-update trampoline 0x180c17e70. Three alternate entry points write a 0/1/2 sub-tag into [rsp+0x198] before falling into the common tail. This is exactly the pattern observed in C12's callers (e.g. 0x1803ab01d calls 0x180390039 -> 0x18001dc50 -> 0x1803920f4 then stamps 0x4fc2d725ea8cf968). The 119 members are the shells that wrap 119 distinct inner work fns.

**Evidence**: Rep 0x18039221f: `mov rsp,r12; call 0x180390039; call 0x18012f144; call 0x1803920f4; movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp,8; jmp 0x180c17e70`. 0x180390039 = VMP bulk xmm/gpr reload; 0x1803920f4 = VMP save + pushfq; 0x180c17e70 begins with `mov rax,[r12]; movabs rcx,0x47442de83500680c; add rcx,rax; mov [r12],rcx` (VM context mutation using additive magic). Direct-calls=3, terminal=jmp.

**Verifier reasoning**: Byte-level disasm confirms the shell structure: `mov rsp,r12; call 0x180390039 (VMP xmm/gpr reload); lea rsp,[rsp+0x1c0]; call 0x18012f144 (inner work fn); lea rsp,[rsp-0x1c0]; mov [rsp+0x198],0; call 0x1803920f4 (VMP save+pushfq); movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp,8; jmp 0x180c17e70`. Alternate entries at 0x180392268/0x180392281 write 1 and 2 (respectively) into [rsp+0x198] and jump to the common tail at 0x180392248. 0x180390039 verified as VMP bulk register-r

---

## `0x18021e49c` — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 99
- **Confidence**: high

**What it does**: Each function is a large inline-obfuscated import stub that resolves and invokes ~30-40 API pointers in sequence via the recurring Murmur-style finalizer multiplier 0x94d049bb133111eb. For every call site it (1) computes a mixed hash `h = (x*K) ^ ((x*K) >> variable); h *= K; h ^= input`, (2) loads a RIP-relative table entry `mov rax, [rip+T]` and recovers the real pointer via `sub rax, h`, (3) `call rax`/`r8`/`r10` with assembled argument stack. Two direct calls into 0x1802925d0 (MSVC CRT memset jump-table) and 0x180291f30 (MSVC CRT memcpy jump-table) do bulk buffer init/copy. 5138 bytes, 1022 instructions, 40 indirect calls - a fat orchestrator sequencing many syscalls.

**Evidence**: Rep 0x18021e49c prologue `push r15/r14/r13/r12/rsi/rdi/rbp/rbx; sub rsp,0x208; movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rdx,0x20; shr rdx,cl; xor rsi,rdx; imul rsi,rax; xor rsi,rdi`. Multiple constants of form `movabs rax, K; imul rax, rsi; movabs rdx, K2; xor rdx, rax`. First indirect `mov rax,[rip+0xe09e1]; sub rax,r8; call rax` at 0x18021e528-0x18021e54a. Direct calls to 0x1802925d0 and 0x180291f30. 40 indirect calls through r8/r10/rax = resolved function pointers.

**Verifier reasoning**: Verified 8-push + `sub rsp, 0x208` prologue. `movabs rax, 0x94d049bb133111eb` at 0x18021e4b5 (note finding mis-cited the VA as 0x18021e4eb — that is the next movabs for a per-site mix constant). The resolve-pattern is exactly `imul reg, 0x94d049bb133111eb; shr; shr; xor; imul; xor rdi; ... mov rax, [rip+0xe09e1]; sub rax, r8; call rax` at 0x18021e528-0x18021e54a — confirmed. One attribution nit: 0x94d049bb133111eb is NOT the Murmur3 finalizer (which is 0xff51afd7ed558ccd / 0xc4ceb9fe1a85ec53). I

---

## `0x18001e4ca` — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 87
- **Confidence**: high

**What it does**: Medium-sized hash-resolved API wrapper. Resolves 2 API pointers via the same Murmur-mixing `imul 0x94d049bb133111eb` + `sub rip-table, hash` pattern, then invokes them. The direct call to 0x180291f30 is the MSVC CRT small-memcpy jump table, and the second direct target 0x18022df70 is a 5-byte thunk to 0x1800d983a (another inline-obf wrapper). Typical usage: resolve API A, call it, memcpy result into a buffer, resolve API B, call it. 1514 bytes, 372 instructions, 2 direct + 2 indirect calls.

**Evidence**: Rep 0x18001e4ca prologue 8-pushes + `sub rsp,0x78`. Hash seed 0x94d049bb133111eb at 0x18001e4eb; indirect `call r8` at 0x18001e677 and `call r10` at 0x18001e855; direct `call 0x18022df70` (thunk) at 0x18001e72f; direct `call 0x180291f30` (memcpy JT) at 0x18001ea18. 5 recurring constants per rep (seed + 4 unique per-site mix constants).

**Verifier reasoning**: 8-push + `sub rsp, 0x78` prologue verified. Hash seed 0x94d049bb133111eb at 0x18001e4eb verified. All four claimed call sites verified by direct disasm: `call r8` at 0x18001e677, `call r10` at 0x18001e855, `call 0x18022df70` at 0x18001e72f, `call 0x180291f30` at 0x18001ea18. 0x18022df70 is a 5-byte `jmp 0x1800d983a` thunk as claimed. 0x180291f30 confirmed as size-dispatched small-memcpy JT: `cmp r8, 0xf; ja ...; lea r10,[rip-...]; mov r9d,[r10+r8*4+...]; add r9,r10; jmp r9` — exactly the 16-case

---

## `0x180073be0` — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 77
- **Confidence**: high

**What it does**: Hash-resolved API wrapper with a heavier arithmetic component: 17 `neg` and 42 `imul` instructions suggest each call site also obfuscates its arguments or return value through a 2-complement/negation layer in addition to the standard hash mix. Resolves and indirect-calls 9 APIs. No direct calls (no shared CRT helpers). 1768 bytes, 375 instructions.

**Evidence**: Rep 0x180073be0 top mnemonics mov=90 movabs=45 imul=42 xor=34 neg=17. Hash seed 0x94d049bb133111eb at 0x180073bf6. 9 indirect calls through r8/r10/rax. Direct_calls=0 - this cluster does not use the shared memcpy/memset intrinsic bridges.

**Verifier reasoning**: Mnemonic counts match exactly: mov=90, movabs=45, imul=42, xor=34, neg=17, direct=0, indirect=9. Hash seed at 0x180073bf6 confirmed. Caveat on the 'neg-heavy' interpretation: inspection of every neg shows TWO distinct roles — (a) 9/17 negs are the resolve chain `imul reg, r13; mov tbl,[rip+T]; neg reg; mov rax, [tbl+reg]` (this cluster uses a NEGATED-INDEX table lookup rather than the subtraction-from-table form seen in F3/F4 — a legitimate distinguishing feature of the cluster); (b) 6/17 negs a

---

## `0x180161a10` — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 76
- **Confidence**: high

**What it does**: Medium-large hash-resolved API orchestrator that assembles argument blocks on the stack (20 `lea` instructions = many pointer-into-locals addresses) and invokes 22 resolved APIs. Zero direct calls = uses only hash-resolved indirect dispatch, no CRT intrinsic bridges. Several members live adjacent in VA (0x18015xxxx cluster) suggesting a single compilation unit of related API-dispatch orchestrators. 2364 bytes, 475 instructions.

**Evidence**: Rep 0x180161a10 8-push prologue + large stack frame. Top mnemonics mov=106 movabs=84 xor=64 imul=54 lea=20 call=22. Hot constants include 0xe83eba3f6adcff0c, 0xd8bbc13ec6a340e1, 0xc0071ef79d7038fc, 0xbdc933238fb0b148 (per-site mix constants, not the universal seed - the universal seed is also used per inline-obf pattern). Member VAs 0x180152xxx-0x18016bxxx cluster tightly.

**Verifier reasoning**: All mnemonic counts match exactly: mov=106, movabs=84, xor=64, imul=54, lea=20, call=22, direct=0, indirect=22. Refute-path test: 10 of 22 indirect calls are preceded (within 8 preceding instructions) by a `lea` into an argument register (rcx/rdx/r8/r9), confirming that lea instructions are populating pointer args before indirect calls. The other 12 may use rax/direct-reg args or rsp-based args. 8-push prologue + large frame verified.

---

## `0x1400193c1` — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 69
- **Confidence**: high

**What it does**: Each function in this cluster takes a key in rcx, derives an index and a payload through the MurmurHash3 fmix64 finalizer constant `0xff51afd7ed558ccd` plus additional pseudorandom 64-bit multipliers, then does a `lock cmpxchg dword ptr [rdx + rcx], esi` to atomically update one slot of a hash-table at a RIP-relative address (`rip+0x2ff831`). On failure it branches to a retry/rehash path. These are concurrent slot writers — 69 such adjacent helpers suggest a hash-index-sharded registry (one leaf-writer per slot class).

**Evidence**: 0x1400193ca `movabs rax, 0xff51afd7ed558ccd` (fmix64 constant); 0x1400193d7 `imul rdx,rax`; 0x1400193e9 `shr rdi,cl` + `xor rdi,rdx` (fmix shift-xor); 0x14001941c `lock cmpxchg dword ptr [rdx+rcx], esi` to a global table at rip+0x2ff831.

**Verifier reasoning**: Byte disassembly shows the exact MurmurHash3 fmix64 constant 0xff51afd7ed558ccd at 0x1400193ca, followed by imul/shr/xor/imul producing the fmix-mangled index in rdi. The critical instruction 0x14001941c is `lock cmpxchg dword ptr [rdx + rcx], esi` with rdx loaded from `[rip+0x2ff831]` (global table base) and rcx = negated obfuscated offset derived from fmix(key). `jne 0x1400195ab` on failure matches the CAS-retry path. Subsequent non-atomic writes at 0x14001943f, 0x14001945a, 0x14001947a popula

---

## `0x140220000` — Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 66
- **Confidence**: high

**What it does**: Each function is a ~2.7 KB inline-obfuscated body that performs 20+ indirect calls through rax/r8/r9/r10 after the usual `movabs K; imul rSEED; xor` arithmetic produces each target pointer. There are no direct calls — every callee is computed. These look like medium-complexity command/branch dispatchers where the switch table has been replaced by hash-recovered function pointers (common EAC anti-tamper obfuscation).

**Evidence**: 0x14022001e `movabs ...,0xff51afd7ed558ccd`; 24 indirect calls listed in deep JSON (`rax`/`r8`/`r9` targets); terminal `ret`; 86 movabs, 69 imul confirm heavy inline-obf.

**Verifier reasoning**: Disassembly at 0x140220000 shows the canonical inline-obf arithmetic chain starting at 0x14022001e: movabs rax,0xff51afd7ed558ccd; imul rdx,rax; shr/xor fmix finalizer; xor r13,rsi. Multiple hashed indirect-call targets are computed: 0x14022011e `call rax` (target = load [rip+0xf8028] minus obfuscated constant), 0x140220160 `call r8` (target = movabs ^ imul chain), with heavy movabs/imul density (the deep-JSON-reported 86 movabs / 69 imul is consistent with visible density). No direct-call targe

---

## `0x1401894ed` — Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 53
- **Confidence**: medium

**What it does**: Each function pushes all 8 non-volatile GPRs (rbx/rsi/rdi/r12-r15/rbp), saves xmm6 on shadow space, writes zero to a single struct field (e.g. `mov qword ptr [rbp+0x1f8], 0`), restores xmm6, pops the 8 GPRs, and returns. No calls, no inline-obf, no constants. The 53 adjacent members presumably differ only in the struct offset being cleared — this is a family of auto-generated "zero one field" setter stubs, with heavy register preservation that suggests they were inlined during an outer obfuscation pass that disallowed scratch-register use.

**Evidence**: 0x1401894f2-0x1401894fd push rbp/r15/r14/r13/r12/rsi/rdi/rbx; 0x140189509 `movaps [rsp+0x50], xmm6`; 0x14018950e `mov qword ptr [rbp+0x1f8], 0`; 0x14018951a-0x14018952e symmetric restore; 0x14018952f `ret`. Deep JSON shows 0 calls, 0 constants, 25 insns.

**Verifier reasoning**: Disassembly reproduces every cited instruction: push rbp/r15/r14/r13/r12/rsi/rdi/rbx at 0x1401894f2-0x1401894fd; sub rsp,0x68; movaps [rsp+0x50],xmm6 at 0x140189509; mov qword [rbp+0x1f8],0 at 0x14018950e; symmetric movaps/pop/ret at 0x14018951a-0x14018952f. The body stores the second parameter into rbp via `lea rbp,[rdx+0x80]` at 0x140189502, so the effective zeroed field is [rdx+0x278]. No calls, no imports, no inline-obf constants in the body — total 25 instructions. Refute path (external cal

---

## `0x1401226b2` — Inline-obf mid-size fn with single r12-dispatched indirect call

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 51
- **Confidence**: high

**What it does**: Each ~256 B inline-obf body performs the usual MurmurHash3-style arithmetic chain to compute a single callee pointer loaded into r12 and `call r12`, then returns. Registers r12-containing-callee is the standard EAC inline-obf idiom for 'hash-resolved indirect call'. No imports and no strings — the resolved target is another in-module obfuscated routine.

**Evidence**: 0x1401226c5 `movabs ...,0xff51afd7ed558ccd`; 3 additional pseudorandom 64-bit constants at 0x140122738/0x140122746/0x140122756; indirect call site 0x140122785 `call r12`; top mnem 15 mov + 6 xor + 5 imul + 4 movabs.

**Verifier reasoning**: Disassembly shows the described fmix64 constant 0xff51afd7ed558ccd at 0x1401226c5 with imul rdx/shr/xor chain, plus three additional pseudorandom 64-bit constants at 0x140122738, 0x140122746, 0x140122756 (matching dossier fingerprint). The single indirect call `call r12` is at 0x140122785, where r12 is loaded via `mov r12,[rip+0x1f3425]; sub r12,rcx` at 0x140122764-0x14012276b — the canonical inline-obf hash-resolved indirect-call idiom. One caveat: the call site sits inside a `add r14, 0x200; s

---

## `0x14038e2c1` — VMP handler — 128-bit XMM operand move

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 51
- **Confidence**: high

**What it does**: This cluster is the XMM/SSE variant of cluster #1: loads next-IP into rbp from VM state at r12+0x198, reads a 16-byte operand via `movups xmm1,[r12+0x160]`, writes it through the result pointer at [r12+0xf0], updates VM bookkeeping fields, and `jmp rbp`. These 51 handlers are the VMP's 128-bit SIMD move handlers.

**Evidence**: 0x14038e2d1 `movups xmm1,[r12+0x160]`; 0x14038e2da `movups [rax], xmm1`; 0x14038e2f0 `jmp rbp`; tail call to 0x14038d063 (known VMP primary context prologue) at 0x14038e31a.

**Verifier reasoning**: Disassembly byte-for-byte reproduces the claim: 0x14038e2c1 mov rbp,[r12+0x198] (next-IP); 0x14038e2c9 mov rax,[r12+0xf0] (result pointer); 0x14038e2d1 movups xmm1,[r12+0x160] (16-byte operand load); 0x14038e2da movups [rax],xmm1 (16-byte store through result pointer); 0x14038e2dd-0x14038e2e8 zero [r12+0x1a0], move rax to [r12+0x198] (VM bookkeeping); 0x14038e2f0 jmp rbp. Alt-path VMP frame-reset at 0x14038e2fe-0x14038e31a terminates with `call 0x14038d063` matching the VMP primary-context prolo

---

## `0x44dd6e` — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b)

- **Source**: v1 / svc top-30 clusters
- **Members**: 37
- **Confidence**: high

**What it does**: Each function in this cluster is an MSVC CRT-style routine wrapped in structured exception handling. The prologue is the diagnostic three-tuple `push imm8` (frame size for the scope record) + `mov eax, <funclet_table_rva>` + `call 0x46a73b` which is the shared __EH_prolog builder (confirmed: 0x46a73b sets up SEH frame via `push qword ptr fs:[rip]` and a movabs GS-cookie XOR). After the prolog the body performs several (direct_calls=9+) helper calls: typically heap allocator 0x44c6f4, context accessors 0x44dabb/0x44dafc, and sub-handlers. They terminate in `int3` pads after an unwound tail — i.e. SEH-wrapped processing frames. These are generated by one compiler template and specialise per callsite.

**Evidence**: 0x44dd6e: `push 8; mov eax,0x4ae91b; call 0x46a73b`. 0x46a73b prologue uses `push qword ptr fs:[rip]` and `movabs eax,[0xff50c533...]` (GS cookie seed) — canonical MSVC __EH_prolog. Direct_calls_out includes 0x46a73b,0x44c6f4,0x44dabb,0x44dafc. 14 callers, 9 direct outcalls, int3 terminal.

**Verifier reasoning**: Bytes at 0x44dd6e decode exactly as 'push 8; mov eax, 0x4ae91b; call 0x46a73b'. The callee 0x46a73b is a textbook MSVC __EH_prolog variant: 'push eax; push fs:[0]; lea eax,[esp+0xc]; sub esp,[esp+0xc]; push ebx/esi/edi; mov [eax],ebp; mov ebp,eax; mov eax,[0x4d2340]; xor eax,ebp; push eax; push [ebp-4]; mov [ebp-4],-1; lea eax,[ebp-0xc]; mov fs:[0],eax; ret'. That is literally the _EH_prolog3 pattern with GS cookie XOR and SEH node install. mov eax,imm32 before the call plants the scope-table po

---

## `0x48b203` — MSVC CRT formatted-I/O argument fetch / stream state reader

- **Source**: v1 / svc top-30 clusters
- **Members**: 34
- **Confidence**: medium

**What it does**: Each member reads the printf-style `_FormatCtx` passed in rcx: offset +0x10 is the arg pointer, bumped by 4 and dereferenced; +0x28, +0x2e, and +4 are the output buffer, flag word, and arg count. The function tests the fetched value, early-returns on NULL/zero, and then fans out to a single downstream helper (direct_calls=1). The `mov edi,edi` hotpatch prologue is MSVC's /hotpatch default. These are the per-conversion-specifier handlers of the runtime's stream engine (iteratively advancing the va_list pointer stored at ctx+0x10).

**Evidence**: 0x48b203: `mov edi,edi; push rbp; mov ebp,esp; push rcx x3` then `mov edx,[rdi+0x10]; lea eax,[rdx+4]; mov [rdi+0x10],eax; mov ebx,[rdx]` — va_list increment pattern. Downstream callee 0x48b999. `mov edi,edi` hotpatch is MSVC's `/hotpatch` prologue.

**Verifier reasoning**: The 'bump [edi+0x10] by 4 then deref' is consistent with va_list traversal, but the decisive proof is the callee 0x48b999: it switches on [ebp+0x14] (type tag) via a cascade of 'sub eax,1 / je' and explicitly compares [ebp+0x10] (char code) against 0x63 ('c') and 0x73 ('s') -- the printf conversion-specifier characters. The outer function reads [edi+0x28] (flags), [edi+0x2e] (width, word), [edi+4] (precision/count) and [edi+0x30] is updated to the next node pointer -- all consistent with a forma

---

## `0x499cd9` — MSVC CRT stream wrapper: validate FILE*, set errno=EINVAL on failure, invoke inner op

- **Source**: v1 / svc top-30 clusters
- **Members**: 34
- **Confidence**: high

**What it does**: Each member is a thin lowio/stdio entry: hotpatch prologue, 0x20-byte local frame, test the FILE* argument at [rbp+8]; on NULL it writes `errno=0x16 (EINVAL)` into `*(dst+0x18)` and sets `*(dst+0x1c)=1` (the MSVC `_invalid_parameter_handler` flag), pushes 5 zeros and tail-calls `_invoke_watson`-style helper 0x496076, then returns -1. On the valid path it calls the inner stream op (also 0x496076 / 0x4a3180 etc.). These are the `fread`/`fwrite`/`fseek`/`ftell` validation shims generated by MSVC's `_INVALID_PARAMETER` macro.

**Evidence**: 0x499cd9: `cmp [rbp+8],0; jne; mov [rax+0x1c],1; mov [rax+0x18],0x16` (EINVAL) then `push rax x5; call 0x496076; or eax,0xffffffff; leave; ret`. Callee 0x4a3180 explicitly performs the same `mov [rax],0x16; call 0x495eea; or eax,-1` pattern — confirmed MSVC `_validate_stream`.

**Verifier reasoning**: Bytes verified: 'cmp [ebp+8],0; jne valid; mov eax,[ebp+0x10]; push eax; mov byte[eax+0x1c],1; mov dword[eax+0x18],0x16; push eax x5; call 0x496076; add esp,0x18; or eax,-1'. 0x16 is EINVAL, the all-ones return matches MSVC CRT fail path, and callee 0x4a3180 exhibits the clean canonical _validate_stream pattern 'mov [eax],0x16; call 0x495eea (__acrt_errno_map_os_error/_errno); or eax,-1; ret'. The twin-callee layout (a pointer resolver + the _invoke_watson-style reporter) matches the UCRT _INVAL

---

## `0x46df86` — SEH-wrapped object constructor (__EH_prolog + heap alloc + init)

- **Source**: v1 / svc top-30 clusters
- **Members**: 30
- **Confidence**: high

**What it does**: Same `push imm; mov eax,funclet_rva; call 0x46a7a4` SEH-prolog as cluster #1 but using the alternate EH prolog (0x46a7a4). After the prolog the body calls heap-allocator 0x44c6f4 to allocate a sub-object (`push 0x10; call 0x44c6f4`), null-checks it, stores the pointer into the local scope, then invokes a small ladder of initializer helpers. Each is an object-constructor template compiled by MSVC inside a try/except frame, so a throw during construction unwinds via the shared frame record.

**Evidence**: 0x46df86: `push 0x5c; mov eax,0x4aefb2; call 0x46a7a4; …; push 0x10; call 0x44c6f4; mov esi,eax`. 0x46a7a4 shares the EH-prolog signature with 0x46a73b. Direct_calls=8, terminal `ret`, int3 pad.

**Verifier reasoning**: Verified: 'push 0x5c; mov eax,0x4aefb2; call 0x46a7a4' then arg sanitize/null-check, then 'push 0x10; call 0x44c6f4; mov esi,eax'. 0x46a7a4 is the same _EH_prolog3 skeleton as 0x46a73b (push eax; push fs:[0]; sub esp,[esp+0xc]; install SEH; GS XOR; ret) -- just a sibling thunk used for a different scope-table shape. 0x44c6f4 is an allocator (double-attempt wrapper around 0x492a20 + 0x49b3e0 OOM path, ~operator new behavior). A 0x10-byte alloc stored into the SEH frame is the canonical 'C++ try-w

---

## `0x180022c8e` — inline-obf hash-dispatched helper (mid-size, no IAT)

- **Source**: v1 / adll top-30 clusters
- **Members**: 28
- **Confidence**: high

**What it does**: Each of the 28 functions is a mid-sized obfuscated worker that takes an encrypted pointer/handle in RDX, decrypts it via the universal SEED chain (movabs rax,0x94d049bb133111eb; imul rdx,rax; shr/xor/imul/xor rdx), then walks an object at RDI (sees [rdi+0x130], [rdi+0x138] on entry) and makes 17 indirect calls through decoded function slots. They have zero IAT imports because the real targets are resolved at runtime out of the global VM function-table (hash dispatched).

**Evidence**: 0x180022c8e prologue push r15..push rbx; sub rsp,0x88; movabs rax,0x94d049bb133111eb @0x180022ca7; imul rdx,rax; shr r12,0x20; mov rcx,rdx; shr rcx,0x3c; shr r12,cl; xor r12,rdx; imul r12,rax; xor r12,rsi (classic MBA decrypt), then mov r14,[rdi+0x138]; imul eax,r12d,0x74f1b68; xor eax,[rdi+0x130]; cmp eax,0xb4851a6e (encoded vtable tag check). 19 direct-call, 17 indirect-call shape confirms hash-dispatch worker.

**Verifier reasoning**: Byte verification: prologue 8x push + sub rsp,0x88 (bytes at 0x180022c8e-0x180022ca0) matches. SEED 0x94d049bb133111eb at 0x180022ca7 confirmed. MBA decrypt chain (imul rdx,rax; shr r12; xor r12,rdx; imul r12,rax; xor r12,rsi) at 0x180022cb1-0x180022ccd confirmed. Object walk mov r14,[rdi+0x138] at 0x180022cd0 confirmed. Encoded vtable tag check imul eax,r12d,0x74f1b68 / xor eax,[rdi+0x130] / cmp eax,0xb4851a6e at 0x180022cd7-0x180022ce4 confirmed byte-for-byte. Dossier shows indirect_calls=17 (

---

## `0x407750` — MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math)

- **Source**: v1 / svc top-30 clusters
- **Members**: 27
- **Confidence**: medium

**What it does**: Each member is an MSVC-style string/buffer grow helper for CStringT or CAtlArray. The signature is `push rbp; mov; push rbx/rdi/rsi; sub esp,0x10; mov esi,[rbp+8]; mov ebx,[rcx+0x10]` (reads cur_size). Then `xor eax,0x7fffffff; cmp eax,esi; jb overflow` — the INT32_MAX overflow guard. The function proceeds to write `0x7fffffff` as the cap, adds the new size, and calls 0x44c6f4 (alloc) + 0x485720 (memcpy, verified classical rep/movs copy). int3 terminal matches `__CxxThrowException` unreachable paths.

**Evidence**: 0x407750: `xor eax,0x7fffffff; cmp eax,esi; jb 0x40788d` (INT_MAX overflow check); `mov dword[rbp-0x10],0x7fffffff`. Callees include 0x44c6f4 (heap) and 0x485720 (confirmed memcpy via rep/movs + 0x20/0x80 size thresholds). int3 terminal.

**Verifier reasoning**: Bytes verified: 'mov esi,[ebp+8]; mov ebx,[ecx+0x10]; mov eax,ebx; xor eax,0x7fffffff; cmp eax,esi; jb overflow; add esi,ebx; mov edi,[ecx+0x14]; mov dword[ebp-0x10],0x7fffffff; ...'. The xor-with-INT_MAX-then-compare is the classic MSVC saturating overflow guard before a length-based alloc; writing 0x7fffffff into a local corresponds to the cap under overflow. Followed by alloc via 0x44c6f4 and memcpy via 0x485720 (I confirmed 0x485720 is a full memcpy with 0x20/0x80 size thresholds and overlap

---

## `0x40a070` — MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy)

- **Source**: v1 / svc top-30 clusters
- **Members**: 27
- **Confidence**: medium

**What it does**: Each member reads `[rcx+0x14]` (ref count/length), compares against 0x10/0x1000 size thresholds, loads the backing buffer `[rcx]`, decrements a shared refcount via `[rdx-4]`, and uses `movups` to copy 16-byte aligned chunks. These are the MSVC inline-expanded CStringT `Reset()`/`CopyBeforeWrite()` templates. int3 pads terminate dead paths.

**Evidence**: 0x40a070: `mov eax,[rcx+0x14]; cmp eax,0x10; jb short; mov edx,[rcx]; lea ebx,[rax+1]; cmp ebx,0x1000`; later `mov edi,[rdx-4]; add edx,-4` (rewinds to CStringData header, 4-byte refcount). movups usage for the inline copy fast-path.

**Verifier reasoning**: Bytes verified: 'mov esi,[ebp+8]; cmp ecx,esi; je skip; mov eax,[ecx+0x14] (length); cmp eax,0x10; jb short; mov edx,[ecx] (data ptr); lea ebx,[eax+1]; cmp ebx,0x1000; jb short; mov edi,[edx-4] (ref count at header-4); add edx,-4 (rewind to CStringData)'. The 'load data ptr, then access *(data-4)' pattern is uniquely CStringData layout (CStringData header immediately precedes the exposed character pointer; nRefs at offset 0 relative to CStringData, i.e. -4 bytes from the data pointer). Threshold

---

## `0x180126771` — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: Multi-round xorshift-multiply mixer that folds 6-8 baked-in 64-bit salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1 at 0x18012678d-0x1801267b5) with the caller-supplied r8/r9 using the shared multiplier 0x94d049bb133111eb. The 1822-byte body ends with 12 indirect calls, meaning the mixer output is used to index a hashed function-pointer table or to tag the pointer before an indirect call. The sole literal string referenced is W:\?\ at 0x180126b7d, the Win32 DOS-namespace prefix used with NtOpenFile/NtCreateFile, so this cluster is the hashed path-resolution dispatcher for raw volume access.

**Evidence**: 0x18012677d sub rsp,0xA8; 0x18012678d movabs r10,0x64ee5ebc386dc5be; 0x1801267bc movabs rax,0x94d049bb133111eb; string xref at 0x180126b7d -> 0x1803048ea W:\\?\\

**Verifier reasoning**: Deep-JSON + capstone linear sweep both confirm size=1822, 7 direct + 12 indirect calls, terminal=ret. Constants list verifies all four cited salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1) at the exact cited VAs 0x18012678d-0x1801267ab, plus the shared multiplier 0x94d049bb133111eb at 0x1801267bc. Refute path (`no callable dispatch`) is clearly false - 12 indirect call sites (r8, rax, r10) are present at 0x180126b3a..0x180126cc8. One nit: the cited string li

---

## `0x180011f44` — Single-round inline-obf mixer -> one indirect call (hashed trampoline)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: 203-byte leaf function implementing one round of the shared xorshift-multiply mixer: multiplies its 3rd arg r8 by 0x94d049bb133111eb, extracts a variable 4-bit rotation (shr rcx,0x3c), XORs the high half with the product, then uses the resulting 64-bit value as a pointer/key for a single indirect call. Six additional baked salts (0xb835fb347c4cf383, 0x8d98883c08b9e43b etc.) are mixed in to differentiate this call-site hash from its siblings.

**Evidence**: 0x180011f4c movabs r11,0x94d049bb133111eb; 0x180011f59 imul rsi,r11; 0x180011f67 shr rcx,0x3c; shr r10,cl; one indirect call in deep-JSON

**Verifier reasoning**: Capstone disasm at 0x180011f44 shows exactly the claimed prologue: push rsi; sub rsp,0x20; mov r9,rcx; movabs r11,0x94d049bb133111eb; imul rsi,r11; shr r10,0x20; mov rcx,rsi; shr rcx,0x3c; shr r10,cl - standard xorshift-multiply mixer round. Function ends with ret at 0x18001200e, size=203 (matches deep JSON). Exactly 1 indirect call (`call r10` at 0x180011ff9) where r10 is loaded as `[rip+0x2e42d8] - (r10*0xcb1f7baf94734a6d)` i.e. target depends on both the data pointer and mixer output - NOT a 

---

## `0x1800263e2` — Two-call inline-obf trampoline (hash-tagged pair dispatcher)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: 431-byte mixer that consumes four args plus an extra from [rsp+0xA8], runs several rounds of the 0x94d049bb133111eb xorshift-multiply mixer, and then performs two indirect calls - typical shape of an obfuscated callback-pair invoker (e.g. cbPre(ctx); cbPost(ctx)). The 11 movabs instructions carry per-site salts (0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc).

**Evidence**: 0x180026406 movabs rax,0x94d049bb133111eb; 0x180026413 imul rbp,rax; 0x18002641a shr rdx,0x20; 0x180026421 shr rcx,0x3c; 2 indirect calls

**Verifier reasoning**: Deep JSON: size=431, 0 direct + 2 indirect calls, 11 constants including every cited salt (0x94d049bb133111eb, 0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc) at exact cited VAs. Capstone shows two indirect calls at 0x18002649d (call r14) and 0x18002654e (call r10), each loading from DIFFERENT rip-relative pointer slots (r14 <- [rip+0x2d040c]-salt; r10 <- [rip+0x2d0360]-salt). Different slot + different salt => different resolved callees, so refute path (`two call

---

## `0x1800403d0` — LoadLibraryW module-loader wrapper (inline-obf)

- **Source**: v1 / adll top-30 clusters
- **Members**: 24
- **Confidence**: high

**What it does**: 24 variants of an obfuscated dynamic-library loader stub. Each takes an encrypted DWORD/pointer, decodes it via SEED, synthesizes a wide module-name string on the stack (the `movabs r13,...; movabs r9,...` pair at the top holds two UTF-16 ciphertext chunks that are XOR-folded with r12 after SEED-decrypt), then invokes KERNEL32!LoadLibraryW once and returns the HMODULE. The 2 direct + 2 indirect calls are: the IAT LoadLibraryW thunk + a free-the-decoded-string helper, plus two guarded indirect dispatches on success.

**Evidence**: 0x1800403d0 first six insns match the inline-obf shape; at 0x1800403e6 and 0x1800403f0 two large literals (0xe9590660ecd83a4c, 0x4639cd9c54dc6ac3) are loaded before the SEED imul chain — these are the XOR-encrypted module-name ciphertexts. IAT ref is exactly `KERNEL32.dll!LoadLibraryW`, direct_calls=2 indirect_calls=2.

**Verifier reasoning**: Byte verification: prologue 8x push + sub rsp,0x88 confirmed. Two ciphertext constants 0xe9590660ecd83a4c and 0x4639cd9c54dc6ac3 at 0x1800403e6 and 0x1800403f0 confirmed. SEED at 0x1800403fa confirmed, decrypt chain into r12 at 0x180040404-0x180040423 confirmed. Dossier confirms: iat_refs=['KERNEL32.dll!LoadLibraryW'], indirect_calls=[['0x180040675', '0x180100b10', 'KERNEL32.dll!LoadLibraryW'], ['0x1800406cc', 'r9', None]], direct_calls=2 (both to 0x1800e88a0 — inline string-decode helper). Load

---

## `0x18006ece6` — Multi-callback inline-obf state machine (8 hashed callbacks)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 22
- **Confidence**: high

**What it does**: 1955-byte, 415-instruction body heavy on imul/xor/neg/sub that runs the xorshift-multiply mixer with input multipliers 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68 and produces 8 hashed pointer targets invoked via indirect calls. The neg bursts imply branch-free sign-tagging of pointers (XOR-mask then subtract) used to hide the real function addresses until the moment of the call.

**Evidence**: 0x18006ecfe movabs rdx,0x94d049bb133111eb; top_mnemonics mov:103 imul:49 xor:42 neg:15; 8 indirect calls in deep-JSON

**Verifier reasoning**: Deep JSON: size=1955, 415 insns, 0 direct + 8 indirect calls, terminal=ret. Top_mnemonics confirms mov:103 imul:49 xor:42 neg:15 as cited. Capstone verifies all four cited input salts (0xba8ee149eca6fcad at 0x18006ef35, 0xf71ef7c3038a0afa at 0x18006ef48, 0x9971d2475b44e22f at 0x18006ef56, 0x74cba44572b10e68 at 0x18006ef80) plus the shared 0x94d049bb133111eb at 0x18006ecfe. Refute path (`neg bursts are abs-value not pointer-unmask`) is partially right: early negs at 0x18006ee9d / 0x18006eeb3 use 

---

## `0x180219721` — Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 20
- **Confidence**: high

**What it does**: 2983-byte, 590-instruction routine that first unmasks 15-20 hashed callback pointers via the shared 0x94d049bb133111eb mixer (movabs x86), stashes them on the 0x4F8-byte stack frame, then fans out to 29 indirect call sites and one direct call before tail-jumping. Typical of a per-tick or per-event handler coordinator where each callback represents a step in a telemetry or anti-cheat probe sequence.

**Evidence**: 0x18021972d sub rsp,0x4F8; 0x18021973a movabs rax,0x94d049bb133111eb; 29 indirect + 1 direct call

**Verifier reasoning**: Deep JSON authoritatively reports size=2983, 590 insns, 1 direct + 29 indirect calls, terminal=jmp. Capstone linear sweep hits a ret at 0x180219f08 after 414 insns, but that is only the first return - remaining 176 insns are reached via the 23 test/jcc branches (top_mnemonics `test:23 cmp` = clear CFG). Prologue `sub rsp,0x4F8` confirmed at 0x18021972d. Shared multiplier 0x94d049bb133111eb confirmed at 0x18021973a. Refute path (`29 indirects resolve to same handler, unrolled loop`) is unsupporte

---

## `0x1401d9c7d` — Disk/MBR/partition device-identity fingerprint serializer

- **Source**: v1 / driver clusters 21-60
- **Members**: 19
- **Confidence**: high

**What it does**: A 6394-byte obfuscated serializer that converts raw physical-disk descriptors (MBR signature, partition offset, LUN, SCSI GUID, IP/MAC) into deterministic ASCII fingerprints via a bank of _snwprintf-like calls. Each format string is prefixed `W:` (write-token for the TLV emitter), covering disk-signature forms such as `W:MBR:%08x`, `W:Part:%u`, `W:CD:%u`, `W:%016llx-%016llx`, `W::lun=%llx`, `W:%u.%u.%u.%u` (IPv4) and `W:%02x:...` (MAC/GUID). The siblings replicate the same shape for other transports (volume, network adapter, USB VID/PID, SMART strings).

**Evidence**: Rep 0x1401d9c7d has 8 literal format strings at 0x14031d1XX with the W: prefix; 1275 ins, 20 indirect calls (per-field sub-serializers), murmur3-fmix constant 0xff51afd7ed558ccd confirms inline-obf wrapper

**Verifier reasoning**: Capstone at 0x1401d9c7d confirms 8-reg push, sub rsp,0x388 then movabs 0xff51afd7ed558ccd inline-obf fmix. Deep JSON string_refs enumerates exactly the W:-prefixed device-identity format strings: W:CD:%u, W:%02x*8 (GUID), W:%u.%u.%u.%u (IPv4), W:%02x:%02x:%02x:%02x:%02x:%02x (MAC), W:%016llx-%016llx, W::lun=%llx, plus two more at 0x14031d1XX. 20 indirect calls match the per-field sub-serializer pattern. The TLV-emitter routing claim is NOT directly verifiable: 0x1401d9c7d has 0 static callers an

---

## `0x180197ab6` — Inline-obf hashed-vtable dispatcher (24-slot)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 19
- **Confidence**: high

**What it does**: 2249-byte routine whose first act is to materialise three large 64-bit keys (0xe874dc8897b2ab23 at +0x16, 0x6c26ae14814e8fc3 at +0x20, 0x94d049bb133111eb at +0x2A) and fan them through 53 imul/43 xor ops to reconstruct a 24-entry vtable in registers/stack; it then issues 24 indirect calls and tail-jumps out. Characteristic of EAC's object-oriented module layer where virtual-call targets are stored as salted hashes.

**Evidence**: 0x180197acc movabs r15,0xe874dc8897b2ab23; 0x180197ae0 movabs rax,0x94d049bb133111eb; 24 indirect + 0 direct calls; terminal jmp

**Verifier reasoning**: Deep JSON: size=2249, 466 insns, 0 direct + 24 indirect calls, terminal=jmp. Constants list confirms the three materialised 64-bit keys the agent cited at the exact VAs: 0xe874dc8897b2ab23 at 0x180197acc (offset +0x16), 0x6c26ae14814e8fc3 at 0x180197ad6 (+0x20), 0x94d049bb133111eb at 0x180197ae0 (+0x2A). Top_mnemonics mov:198 imul:53 xor:43 call:24 matches. Refute path (`24 unrolled calls of same pointer`) requires every indirect to share one [rip+K] base; given 58 distinct salts and 16 neg-base

---

## `0x1800449a4` — inline-obf indirect-fan-out helper (callback batch invoker)

- **Source**: v1 / adll top-30 clusters
- **Members**: 19
- **Confidence**: high

**What it does**: 19 medium functions (~300 insn) with 0 direct calls and 15 indirect calls — they dereference a decrypted table pointer (SEED-decoded input), then issue a batch of indirect `call` through resolved slots. The `neg` mnemonic (9×) is the signature of the chain `mov rax,[rip+T]; neg rax; call [rax+K]` that walks negative-offset slots relative to a decrypted anchor — Epic's standard runtime-function-table invocation pattern.

**Evidence**: 0x1800449a4 constants 0xd02a611dd64838ae and 0x820a9d764fd42eae loaded at 0x1800449bf/0x1800449c9 then imul'd with SEED at 0x1800449f3; top mnemonics show neg=9 and 15 indirect calls with 0 direct — matches the `imul; neg; call [rax+off]` runtime-fn-table dispatch idiom.

**Verifier reasoning**: Byte verification: constants 0xd02a611dd64838ae at 0x1800449bf and 0x820a9d764fd42eae at 0x1800449c9 confirmed. SEED at 0x1800449f3 confirmed. Dossier: direct_calls=0, indirect_calls=15, neg=9, iat_refs=[] — all exactly as claimed. 15 indirect calls through registers (mostly rax, with r8 and r13) confirms 'indirect fan-out / callback batch invoker'. Minor precision issue: the author described the pattern as 'mov rax,[rip+T]; neg rax; call [rax+K]', but the actual byte pattern (e.g. 0x180044a33-0

---

## `0x18001ead4` — LoadLibraryW module-loader wrapper variant-B (smaller)

- **Source**: v1 / adll top-30 clusters
- **Members**: 19
- **Confidence**: high

**What it does**: A smaller (208 insn) sibling of Cluster #3: 19 functions that resolve a single encoded module name and call LoadLibraryW once, with lighter post-processing (2 direct + 2 indirect). These are the inlined one-shot loader stubs used at specific call-sites where only one dependent dll is required.

**Evidence**: Identical shape to #3 but shorter: 0x18001ead4 holds SEED at 0x18001eb1d after two ciphertext constants 0xecd984e27131f865, 0xdf63ff3356a6705a; single IAT entry `KERNEL32.dll!LoadLibraryW`; 975 B vs. 1035 B; 208 vs. 225 insns.

**Verifier reasoning**: Byte verification: prologue 8x push + sub rsp,0x88 confirmed. Ciphertexts 0xecd984e27131f865 at 0x18001eaf5 and 0xdf63ff3356a6705a at 0x18001eaff confirmed. SEED at 0x18001eb1d confirmed. MBA decrypt into r12 at 0x18001eb27-0x18001eb43 confirmed. Dossier: size 975 B, 208 insn (both exactly as claimed), direct_calls=2 (both to 0x1800e88a0), indirect_calls=2 with ['0x18001ed10', '0x180100b10', 'KERNEL32.dll!LoadLibraryW'] — single IAT LoadLibraryW ref, called ONCE. My initial wide scan showed 8 Lo

---

## `0x1800a25a2` — Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 18
- **Confidence**: high

**What it does**: The second-largest function in the DLL at 13322 bytes / 2457 insns, with a 0x7F8 stack frame that saves XMM6. It materialises six baked keys (0xf5e45916a7daa0dc, 0xf244f3edfddd0441, 0xf0fca9280e57569e, 0xc431ecb869967587, 0x78ab53e3f1490ae4, 0x4bce23d5919ddb33) plus the shared 0x94d049bb133111eb multiplier, then performs 29 direct and 56 indirect calls - this is the top-level state machine that drives an entire subsystem (likely module init / probe orchestration).

**Evidence**: 0x1800a25ad sub rsp,0x7F8; 0x1800a25b5 movaps [rsp+0x7E0],xmm6; 0x1800a260c movabs rax,0x94d049bb133111eb; 85 total calls

**Verifier reasoning**: Deep JSON: size=13322, 2457 insns (2nd largest fn in DLL as claimed), 29 direct + 56 indirect calls (total 85), terminal=jmp. All six cited keys verified at exact cited VAs: 0xf5e45916a7daa0dc@0x1800a25d0, 0xf244f3edfddd0441@0x1800a25da, 0xf0fca9280e57569e@0x1800a25e4, 0xc431ecb869967587@0x1800a25ee, 0x78ab53e3f1490ae4@0x1800a25f8, 0x4bce23d5919ddb33@0x1800a2602, plus shared 0x94d049bb133111eb@0x1800a260c. Prologue sub rsp,0x7F8 and xmm6 save at 0x1800a25b5 confirmed. Refute path (`flattened unr

---

## `0x18022d2d0` — x86 single-instruction emulator stubs for cmpxchg16b / string-op / port-IO family

- **Source**: v2 / bdll 381-480
- **Members**: 16
- **Confidence**: high

**What it does**: Clusters 381-396 are sixteen tiny wrappers that each execute exactly one x86 instruction — cmpxchg16b, LOCK cmpxchg16b, insb/insw/insd, outsb/outsw/outsd, scasb/w/d/q, stosb/w/d/q — on operands loaded from a caller-supplied register-state block (r8) and an effective-address pointer (r9), writing results back. Collectively they form an x86 opcode dispatch table, exactly the shape of a safe-single-step / instruction-simulation surface used by EAC's integrity engine to replay or trap suspect instructions.

**Evidence**: Disasm at 0x18022d2d0: push rbx; mov rax,[r8]; mov rcx,[r8+8]; mov rdx,[r8+0x10]; mov rbx,[r8+0x18]; cmpxchg16b xmmword ptr [r9]; mov [r8],rax; mov [r8+8],rcx; mov [r8+0x10],rdx; mov [r8+0x18],rbx; pop rbx; ret. 0x18022d580 has identical shape around insb, 0x18022d830 around outsb, 0x18022da40 around scasb, 0x18022db20 around stosb. All sit contiguously at 0x18022d2d0..0x18022db71 with 0 callers in-module, consistent with a function-pointer table.

**Verifier reasoning**: Disasm at 0x18022d2d0 shows push rbx; mov rax,[r8]; mov rcx,[r8+8]; mov rdx,[r8+0x10]; mov rbx,[r8+0x18]; cmpxchg16b [r9]; writeback to r8 slots; pop rbx; ret. Immediate neighbors 0x18022d300 (lock cmpxchg16b), 0x18022d580/0x590 (insb/insw), 0x18022d830/0x840 (outsb/outsw), 0x18022da40/0xa50 (scasb/scasw), 0x18022db20/0xb30 (stosb/stosw) all share the same r8=state / r9=effective-addr load-op-store shape with exactly one native instruction each. 1:1 mnemonic-to-cluster-member correspondence is c

---

## `0x14003c5af` — Inline-obf arithmetic chain (large leaf)

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: A 889-byte leaf of the pervasive inline-obf idiom: murmur3-fmix64 constant 0xff51afd7ed558ccd is multiplied against a seed, mixed with per-function unique 64-bit XOR keys (0x6f04d343c0829f53, etc.), and used to compute `[rip+T]-rax` pointer displacements. 238 ins dominated by imul/xor/shr, 2 indirect calls only. No IAT, no strings — it is pure VMP-obfuscated glue that resolves a small number of per-call pointers and dispatches to them.

**Evidence**: Hot consts include 0xff51afd7ed558ccd fmix and 4 unique 64-bit keys; mnemonic profile 75 mov / 29 xor / 24 imul matches canonical inline-obf arith chain

**Verifier reasoning**: Disassembly confirms 8-reg push, sub rsp,0x78, immediate movabs 0xff51afd7ed558ccd fmix multiplier, then `imul rdx,rax; shr; xor` canonical fmix64 seed expansion. Constants list has 6 per-function unique 64-bit keys (0x6f04d343c0829f53, 0x6ef36c9f2ff77e05, 0xaff2afb5c2143520, 0x3a90f4770a545529, 0xe99ef570709fa4c5) matching the documented inline-obf idiom. Direct calls out = 0, indirect calls = 2 (both via `call rax` at 0x14003c656 and 0x14003c8f2) where rax is a decoded `[rip+T]-rax` resolved p

---

## `0x14038d9e3` — VMP context WRMSR intrinsic helper

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: An 11-instruction, 67-byte stub inside the VMP region (0x14038dXXX+): loads rbp=[r12+0x1a4] (next-handler), ecx/edx/eax from the virtual CPU context at [r12+0x198/0x19c/0x1a0], executes `wrmsr`, zeros the result slot, then `jmp rbp` back into the VM dispatcher. Each sibling is a drop-in copy for a different MSR dispatch slot. R12 is the VMP virtual-CPU context block.

**Evidence**: Disasm at 0x14038da03 shows literal `wrmsr` with ecx/edx/eax sourced from [r12+0x198/19c/1a0] and `jmp rbp` tail — classic VMP intrinsic shape

**Verifier reasoning**: Capstone at 0x14038d9e3: `mov rbp,[r12+0x1a4]; mov eax,[r12+0x198]; mov ecx,[r12+0x19c]; mov edx,[r12+0x1a0]; wrmsr; xor rbx,rbx; mov [r12+0x1a0],rbx; mov [r12+0x198],rax; jmp rbp`. Literal wrmsr opcode present, operand sources are the virtual-VCPU slots at [r12+0x198/19c/1a0], continuation pointer is [r12+0x1a4], result zeroed and jmp rbp returns to next handler. 11 ins, 67 bytes, terminal jmp — exactly matches the VMP intrinsic shape. The claim's refute path (R12+0x198 not being VCPU state) do

---

## `0x14039a9df` — VMP context CRx-read intrinsic helper

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: A 52-byte, 9-instruction sibling family of cluster 26 that performs `mov rax, cr4` (or cr0/cr3 in siblings) inside the VMP VCPU, saves the result into the virtual context at [r12+0x1a0], zeros the error slot [r12+0x1a8], and `jmp rbp`. Companion fault-leg `mov rbx,1; jmp` sets the carry/error indicator. Each cluster member provides one CRx access for a different virtual instruction slot.

**Evidence**: Disasm at 0x14039a9e7 shows literal `mov rax, cr4` then writeback to R12+0x198/0x1a0 and `jmp rbp`, identical shape to the wrmsr helper of cluster 26

**Verifier reasoning**: Capstone at 0x14039a9df: `mov rbp,[r12+0x198]; mov rax,cr4; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp`. Literal `mov rax, cr4` opcode (0F 20 E0) present — the captured register IS a control register, directly matching the claim. Writeback paths go to the same VCPU state block at [r12+0x198]/[r12+0x1a0] with error slot zeroed at [r12+0x1a8]. 9 ins, 52 bytes, terminal jmp. The explicit refute path (captured register is not a CRx) does not trigger. Companio

---

## `0x1800515c3` — pure inline-obf computation / table initializer (zero calls)

- **Source**: v1 / adll top-30 clusters
- **Members**: 14
- **Confidence**: high

**What it does**: 14 leaf functions with 0 direct AND 0 indirect calls, 200-700 instructions dominated by mov/xor/imul/sub/shl/shr. They are pure MBA transforms that consume an input, run it through 20+ chained `movabs K; imul SEED; xor; shl; shr` rounds, and write to a global table. Note 11 members are in the adjacent 0x1800a9*** region — this looks like a bank of per-algorithm constant generators (e.g. per-tenant handshake-key schedule) loaded into RW tables during init.

**Evidence**: 0x1800515c3 has direct_calls_count=0 indirect_calls_count=0, 683 insns, top mnemonics mov/xor/imul/movabs/sub/shl/shr — a pure arithmetic body. Confirmed by disasm: five movabs ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED, then one big MBA chain writing through [rip+0xac17e] at 0x18005163b. 11 of 14 members cluster in 0x1800a8e95-0x1800aa095 range → table-generator bank.

**Verifier reasoning**: Byte verification: 5 ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED at 0x18005160b confirmed. Decrypt chain through rbx at 0x180051615-0x180051634 confirmed. Dossier: direct_calls=0, indirect_calls=0, 683 insn, 2873 B, mnemonics mov=276 xor=90 imul=50 movabs=36 sub=35 shl=26 shr=20 add=20 — pure MBA arithmetic body with ZERO calls, exactly as claimed. 'Pure inline-obf computation, zero calls' CONFIRMED. One minor refinement: claim says 'writes to a global table'; actual b

---

## `0x180074b3a` — tail-call policy/handler dispatcher (jmp-terminal)

- **Source**: v1 / adll top-30 clusters
- **Members**: 14
- **Confidence**: high

**What it does**: 14 very-large (~940 insn, ~4.7 kB) obfuscated orchestrators that end in `jmp` rather than `ret` — they are terminal dispatchers that tail-call into a resolved handler. 8 direct + 34 indirect calls each; the body is a decision tree that selects one of many runtime-registered handlers and transfers execution to it without allocating a new frame.

**Evidence**: 0x180074b3a terminal=jmp, direct_calls=8 indirect_calls=34, size 4704 B; starts with SEED chain at 0x180074b7a, followed by three ciphertext constants (0xa8fcccbde01398a9, 0x3385c8aad5beb924, 0x801de2978ab13de4) consumed by the usual imul/xor pattern.

**Verifier reasoning**: Byte verification: prologue + sub rsp,0xd58 confirmed. Ciphertexts 0xa8fcccbde01398a9 at 0x180074b66, 0x3385c8aad5beb924 at 0x180074b70, SEED at 0x180074b7a all confirmed. MBA decrypt into r13 confirmed. Third ciphertext 0x801de2978ab13de4 at 0x180074bcc also confirmed (claim listed it). Dossier: terminal=jmp (CONFIRMED tail-dispatch semantic), size 4704 B, 940 insn, direct_calls=8, indirect_calls=34 — all match exactly. No IAT refs (34 indirect targets via resolved slots in r8/rax/r9/etc.). Ref

---

## `0x14009762e` — Pure inline-obf arithmetic leaf (no calls)

- **Source**: v1 / driver clusters 21-60
- **Members**: 13
- **Confidence**: high

**What it does**: A 1701-byte, 416-instruction obf chain that performs no calls at all: it mixes a seed through fmix and 4 unique 64-bit keys, repeatedly resolves `qword [rip+T]-rax` displacements, and returns a computed value. These are constant-folding/decoder helpers that produce resolved pointers or magic values consumed by callers — effectively per-site key-schedule generators.

**Evidence**: Zero direct/indirect calls; 157 mov / 49 xor / 35 imul / 20 movabs / 29 cmp / 13 shr with fmix constant

**Verifier reasoning**: Deep JSON shows direct_calls_count=0 and indirect_calls_count=0 for 0x14009762e. Verified directly by disassembling the full 0x14009762e..0x140097cd3 range with capstone: 0 `call` instructions, 0 indirect `jmp`, 1 `ret`. Prologue 8-reg push + sub rsp,0xa8. Constants include the fmix multiplier 0xff51afd7ed558ccd plus 19 per-function unique 64-bit keys. Mnemonic histogram 157 mov / 49 xor / 35 imul matches the claim. Explicit refute path (exits via indirect jmp to external code) does NOT trigger.

---

## `0x18021569e` — inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each function pushes all 8 non-volatile regs, allocates a large frame (0xe8..0xf8), runs the inline-obf mixer on the first argument to derive a selector key, reads TEB (gs:[0x30]) once, then dispatches through 10-14 indirect function pointers loaded from the caller-supplied context block. Classic obfuscated virtual-dispatch trampoline that resolves callees at runtime from a per-object vtable.

**Evidence**: 0x1802156b4 movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rsi,0x20; shr rsi,cl; xor rsi,rdx; imul rsi,rax (canonical inline-obf mixer). gs:[0x30] TEB access at 0x1802156ea. 14 indirect calls through rax/r8/r9/qword[rsp+...].

**Verifier reasoning**: 8 GPR pushes + sub rsp,0xf8 + canonical 0x94d049bb133111eb mixer (imul/shr 0x20/shr 0x3c/shr cl/xor/imul/xor) + TEB read gs:[0x30] at 0x1802156ea + indirect call r8 (r8 = [rip+off]-mixed) at 0x180215753. All refute-path markers present.

---

## `0x18013a602` — inline-obf leaf with 2 indirect calls

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each is an inline-obfuscated mid-sized routine (~130 insns, 541B) that mixes a 64-bit input argument through the 0x94d049bb constant, derives a shift count from the mix, and uses the mixed value to compute offsets/selectors into a parameter block before invoking 1-2 indirect callees. The pop/xor ratio (16 pop, 11 xor) is a signature of full 8-register save+restore wrapping obfuscated logic.

**Evidence**: 0x18013a625 movabs rax,0x94d049bb133111eb; imul r10,rax; shr r11,0x20; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi (standard mixer). Followed by imul ecx,r11d,-0x5c (constant-folded obf step).

**Verifier reasoning**: 8 GPR pushes, mixer movabs 0x94d049bb133111eb at 0x18013a625 with full imul r10,rax; shr r11,0x20; shr rcx,0x3c; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi sequence. imul ecx,r11d,-0x5c constant-folded post-step at 0x18013a659 confirmed verbatim.

---

## `0x18000bcfa` — SHA-1 block compression with CPUID feature probe (inline-obf header)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Scalar fallback implementation of SHA-1 block compression. The prologue mixes its SHA state pointer/length argument through the standard inline-obf mixer, then issues cpuid (likely to decide between SSE/AVX accelerated paths and this scalar body). The main body is a fully-unrolled 80-round SHA-1 compression operating on 16 big-endian 32-bit input words (16 bswap ops confirm one load per message word) and the 5-word state (a,b,c,d,e) using rol-based mixing + ADD-based round aggregation. No direct or indirect calls, no callers: dispatched via function pointer from a crypto vtable.

**Evidence**: 0x18000bd13 movabs r9,0xedda79941a18f147 (mixer); 0x18000bd6d xchg rbx,r10; 0x18000bd70 cpuid; 0x18000bd72 xchg rbx,r10 (CPU feature probe). Body at 0x18000beef+ shows rol r8d,cl; xor r9d,esi; and r9d,edi; xor r9d,esi (optimized SHA-1 Ch function = (X AND Y) XOR ((NOT X) AND Z) rewritten as ((Y XOR Z) AND X) XOR Z). bswap ecx at 0x18000bf12 loads big-endian 32-bit message words. Mnemonic profile matches fully unrolled SHA-1 (224 rol, 329 xor, 323 add, 16 bswap, 1771 total insns).

**Verifier reasoning**: Prologue mixer confirmed; cpuid at 0x18000bd70 wrapped by xchg rbx,r10 exactly as claimed. Body uses left-rotation (rol) with variable cl (SHA-1 uses ROTL by 5/30; SHA-256 would be ror). Ch function rewrite ((Y^Z)&X)^Z at 0x18000bef2-0x18000bf05 and bswap ecx loading 32-bit BE word at 0x18000bf12 from [r12+0x10] (message schedule) all consistent with unrolled SHA-1 scalar fallback. Refute path (would need ror and SHA-256 rotations) falsified.

---

## `0x180084320` — inline-obf leaf (pure compute, no calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Pure inline-obf leaf functions: receive one or two 64-bit inputs, run them through 3 rounds of the EAC obfuscation mixer (imul by 0x94d049bb..., shr-shift-xor, imul again, xor by a per-site mask), and return a 64-bit opaque token. Likely integrity cookies, PE-section fingerprints, or anti-tamper magic constants used as function-identity tags.

**Evidence**: Hot constants 0x94d049bb133111eb + 0x426e076a7fc0755f + 0x4cbc1ac7f53998a0 (three XOR masks per mixer step). 65 insns, zero direct/indirect calls, mnemonic (movabs 9, imul 7, xor 10) is textbook three-round inline-obf hash.

**Verifier reasoning**: All three cited constants (0x94d049bb133111eb, 0x426e076a7fc0755f, 0x4cbc1ac7f53998a0) present at 0x180084326/0x180084348/0x18008435c. No outbound calls. Caveat: body contains a byte-load loop movzx ebx,byte[rax+r11] with cmp rbx,r10;jne back - it hashes/scans caller-supplied bytes rather than being 'pure compute', but 'leaf' (no calls) is accurate and the mixer structure matches.

---

## `0x18013d760` — XMM-save thunk around single indirect call (context table dispatch)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each thunk establishes a C++-style stack frame (8 GPR pushes + XMM6 save + 0x48-byte home area), loads one XOR-encoded parameter (slot-pair at ctx+0x148 XOR ctx+0x1f8), loads a function pointer from ctx+0x130, and calls through it once with masked arguments. These are per-virtual-method adapter stubs for EAC's XOR-protected vtable (ptr XORed against a sibling slot).

**Evidence**: 0x18013d77c movaps [rsp+0x30], xmm6; 0x18013d781 mov rdx,[rbp+0x148]; 0x18013d788 xor rdx,[rbp+0x1f8] (XOR-masked function pointer); 0x18013d79a mov rax,[rbp+0x130]; 0x18013d7a8 call rax (indirect). 8 push + 8 pop of all non-volatile GPRs.

**Verifier reasoning**: movaps [rsp+0x30],xmm6 at 0x18013d77c + mov rdx,[rbp+0x148]; xor rdx,[rbp+0x1f8] at 0x18013d781-788 + mov rax,[rbp+0x130]; call rax at 0x18013d79a/0x18013d7a8 - exactly one indirect call with XOR-unmasked arg. Minor nit: the XOR produces an argument (split into r8d&0xf and rdx>>4) rather than the function pointer itself, but the vtable-adapter structure matches.

---

## `0x1801bfc50` — XOR-cookie-authenticated callback thunk (2 direct calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Thunks that unseal an XOR-protected cookie or capability stored at ctx+0x920 (XOR constant 0x2e4bef43d1101fb7 or sibling), decompose it into (index AND 0x1ff | shr 9), and invoke one of 2 fixed target functions (one being 0x180185f38, a resolver). Used to look up one of 512 per-handle objects after authenticating the handle.

**Evidence**: 0x1801bfcaa movabs rcx,0x2e4bef43d1101fb7; xor rcx,[rbp+0x920] (XOR-masked cookie read); 0x1801bfcc9 call 0x180185f38 (direct). movaps xmm6/7, movdqa saves. 8 push/pop + 4 xmm saves.

**Verifier reasoning**: movabs rcx,0x2e4bef43d1101fb7 at 0x1801bfcaa + xor rcx,[rbp+0x920] at 0x1801bfcb4 + and r8d,0x1ff; shr r9,9 index/bank decomposition at 0x1801bfcbe-cc5 + call 0x180185f38 at 0x1801bfcc9. Second XOR-cookie-authenticated direct call (movabs 0x54ad74d252d146ad; xor rcx,[rbp+0x920]; call 0x180064e7a) at 0x1801bfcce-cee confirms the '2 direct calls' claim.

---

## `0x1801abb68` — inline-obf orchestrator (5 direct + 6 indirect calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Mid-sized inline-obf multi-step routines: run many rounds of the mixer on 2-3 inputs (builder state + request), do 5 direct calls to sibling helpers, and 6 indirect virtual calls through the resulting index. These are composite request-dispatch nodes in the EAC obfuscated control flow, equivalent to switch-cases that select one of 6 cold paths based on mixed input keys.

**Evidence**: Hot constants 0xa1ffb29dc2121253 + 0x94d049bb133111eb + 0x693f59b773ab2bee. 281 insns, 72 mov + 56 xor + 43 imul + 35 movabs (dense multi-round mixer).

**Verifier reasoning**: All three cited hot constants present verbatim: 0xa1ffb29dc2121253 at 0x1801abb7e, 0x94d049bb133111eb at 0x1801abb88, 0x693f59b773ab2bee at 0x1801abbaa. Large 0x268 frame, dense mixer chain (multiple movabs+imul rounds before first call at 0x1801abbe6 = call 0x1802925d0). Refute path (<3 mixer rounds) falsified.

---

## `0x180110e48` — inline-obf single-callee wrapper with mixed branch

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Inline-obf wrappers that mix one input, compare the mixed value against a hard-coded obfuscated magic, and route to one of two sibling handlers (1 direct + 2 indirect). Serves as a 2-way obfuscated selector (if-obfuscated-input-matches-tag then primary else fallback).

**Evidence**: Hot const 0x94d049bb133111eb + 0xc9b8fed98c0eef99 + 0xbe3fc6e1fbf7a205. 111 insn, 40 mov + 9 movabs + 7 imul + 6 cmp + 4 je — inline-obf header followed by a single decision branch.

**Verifier reasoning**: All three cited constants present verbatim: 0x94d049bb133111eb at 0x180110e74, 0xc9b8fed98c0eef99 at 0x180110ea6, 0xbe3fc6e1fbf7a205 at 0x180110eb0. Mixer imul r9,rax; shr rdx; shr rcx,0x3c; shr rdx,cl; xor r9,rdx; imul r9,rax; xor r9,rbx at 0x180110e7e-ea3. A `cmp rsi,rbp; je 0x180110fe6` at 0x180110e93-96 indicates a decision branch consistent with the 2-way selector claim.

---

## `0x140002080` — driver early-boot init chain

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: These are the plain-language init shims the driver executes before VMP hands control over: they test boolean flags, pop context off the stack, and tail-jmp into the next init step; the whole cluster forms a hand-written linear bring-up chain around the FltRegisterFilter site.

**Evidence**: VA range 0x140002080-0x140005060 is the driver's non-obfuscated early init region, 7 direct calls into neighbor init helpers (0x1400058e0, 0x1400055d0, 0x1400054a0), no fmix64 constants, pop/test prologue

**Verifier reasoning**: All 5 members live in the 0x140001f00-0x140005060 window, well below the obf region. Per-member profile (deep JSON): zero fmix64 constants anywhere, zero indirect calls in every member, jmp terminal, direct tail-calls strictly into neighbour helpers (0x1400058e0, 0x1400055d0, 0x1400054a0, 0x140006010, 0x1400053f0, 0x140001680, etc.). 8 KB window around rep contains 270 int3 fill bytes, matching MSVC's inter-function padding for a compiler-emitted non-obf init section. No VMP exit signature, no i

---

## `0x140002aa0` — driver init helper w/ SSE ctx zero

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: These helpers zero a block of adjacent 128-bit context slots with movups and then invoke the sibling early-init helpers to populate them; they are the 'allocate+clear+register' primitives for driver-global state structures that are consumed later by the registry callback and filter-manager handlers.

**Evidence**: movups x9 (zeroing/initialising 128-bit context slots), 5 direct calls into neighbor init helpers 0x140005550 / 0x140005440 / 0x140006100, no obfuscation constants

**Verifier reasoning**: Direct disasm of 0x140002aa0 is unambiguous: `xorps xmm0,xmm0; movups [r14+0x80],xmm0; movups [r14+0x70],xmm0; movups [r14+0x60],xmm0; movups [r14+0x50],xmm0; movups [r14+0x40],xmm0; movups [r14+0x30],xmm0; movups [r14+0x20],xmm0; movups [r14+0x10],xmm0; movups [r14],xmm0` -- 9 consecutive SSE stores of a zeroed xmm0, clearing a 144-byte struct starting at r14. Refute path ('movups moving real payload, so this is memcpy') is explicitly falsified: the source register is immediately zeroed by xorp

---

## `0x140173402` — SHA-256 round / message-schedule helper

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: Each member performs a vectorised SHA-256-style message-schedule expansion: movdqa loads of the 16-word window, psrlq/shuf lane shifts for sigma0/sigma1, inline xor/imul/add mixing, and then calls into the intrinsic to copy the expanded block into the state struct; placement adjacent to the confirmed SHA-256 symbol makes attribution strong.

**Evidence**: Representative sits immediately before known anchor 0x1401737ce (SHA-256 instance A). movdqa x19 and psrlq x7 on 128-bit lanes, 4 direct calls to the byte-move intrinsics

**Verifier reasoning**: Stronger than the original claim -- this is not a 'message-schedule helper' emulating sigma0/sigma1 with psrlq, it uses actual Intel SHA extensions. Direct disasm of 0x140173402 shows 32 occurrences of `sha256rnds2` and 33 of `paddd`, plus 64 `movdqa`, 7 `psrlq`. sha256rnds2 is the SHA-NI SHA-256 round instruction (two-round compute). All 5 members are near-byte-identical (sizes 942-971 B, 188-193 insns, each with exactly 2 memset + 2 memmove_small calls and 1 indirect) -- clearly a cloned compr

---

## `0x1800b14e0` — inline-obf pointer-arithmetic leaf (indirect-dispatch)

- **Source**: v1 / adll clusters 31-80
- **Members**: 5
- **Confidence**: high

**What it does**: Each function in the cluster is a short VMP/inline-obf wrapper that deobfuscates its RCX/RDX arguments with the 0x94d049bb133111eb multiplicative seed, resolves a target address stored in an obfuscated stack slot, then issues one or two `call qword ptr [...]` indirect dispatches to a hash-resolved callee. The 8-GPR save + small frame means these are mid-tree leaves in the obfuscated callgraph rather than end-leaves.

**Evidence**: Hot const 0x94d049bb133111eb at prologue; 8x push GPR save; 7 imul / 6 movabs / 6 shr / 6 xor; 0 direct, 1-2 indirect calls; ret-terminated. Pattern matches EAC's inline-obf chain `movabs K; imul rSEED; shr rDST,0x20; xor rDST,r...`.

**Verifier reasoning**: At 0x1800b14e0 the prologue is `push r15/r14/r13/r12/rsi/rdi/rbx; sub rsp,0x60` (7 GPR saves, not 8 as claimed) and the magic 0x94d049bb133111eb appears at 0x1800b1508 driving the standard `imul*K; mov r8,rdx; shr r8,0x20; mov rcx,rdx; shr rcx,0x3c; shr r8,cl; xor r8,rdx; imul r8,rax; xor r8,r9` MBA chain. The chain input is R9 (arg4), not RCX/RDX as the finding text states, but the recovered R14/R12 scalar is then consumed to compute two indirect-call targets of the form `mov r13,[rip+T]; sub r

---

## `0x1800ade19` — inline-obf medium orchestrator (jmp tail-call)

- **Source**: v1 / adll clusters 31-80
- **Members**: 5
- **Confidence**: high

**What it does**: Medium-size inline-obf dispatch nodes: each deobfuscates several arguments with the 0x94d049bb133111eb seed, performs a sequence of `cmp/jne` state checks (the 24 `jne` + 25 `cmp`), then tail-calls (jmp) one of a handful of worker routines resolved indirectly through an obfuscated vtable/jumptable. They are the second tier of the VMP-hidden control graph.

**Evidence**: 0x1800ade19 size 1840 B / 412 instr; 43 imul + 39 movabs + 24 jne against hot 0x94d049bb133111eb; 2 direct + 9 indirect calls; terminates in jmp (tail-call).

**Verifier reasoning**: Prologue at 0x1800ade19 is 8 GPR pushes + `sub rsp,0x498`. Seed 0x94d049bb133111eb appears at 0x1800ade32 and drives `imul rdx,rax; shr r14,0x20; shr rcx,0x3c; shr r14,cl; xor r14,rdx; imul r14,rax; xor r14,rbx` — identical MBA chain. The recovered R14 is then re-materialised across the function via `imul rXXd, r14d, <K>; xor rXXd, <C>` 32-bit variants (e.g. 0x1800ade67, 0x1800ade9f, 0x1800adeee). Multiple state compares `cmp rbp,r12 jb`, `cmp eax,1 je`, `cmp rdx,r8 jae` select among branches (m

---

## `0x18000b510` — inline-obf indirect-dispatch leaf (push/pop frame)

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: Each member saves 8 GPRs, deobfuscates its RCX/RDX with the standard inline-obf chain, then pop-restores and routes through 1-2 indirect calls. These are the 'small dispatcher' siblings of cluster #31 — slightly simpler argument shape (fewer imul chains) but identical dispatch behaviour. Callers = 2 shows they are shared helpers.

**Evidence**: size 327 B / 85 instr; 11 movabs + 8 imul + 8 xor + 12 pop with hot seed 0x94d049bb133111eb; 0 direct, 1-2 indirect calls.

**Verifier reasoning**: Prologue at 0x18000b510 is `push r15/r14/r12/rsi/rdi/rbx; sub rsp,0x28` (6 saves). Seed 0x94d049bb133111eb at 0x18000b523 drives the same MBA chain into R14. The function then iterates an object array: `mov rdi,[rsi]; mov r15,[rsi+8]; loop: mov rcx,rdi; mov rdx,rbx; call r12; add rdi,0x20; cmp rdi,r15; jne loop` (0x18000b545-0x18000b5aa). R12 is resolved via `mov r12,[rip+0xee589]; sub r12,imul*K` — a hash-resolved per-element callee, exactly the 'inline-obf indirect-dispatch leaf' pattern. A se

---

## `0x18007e860` — ErrRpt (error-report) registry state-machine init

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: The representative is the EAC-EOS 'last-init' error-reporting orchestrator. It stamps `GetSystemTimeAsFileTime` into `ErrRpt_LastInitTime`, writes the ProductId / SandboxId / DeploymentId that the host supplied into the WOW6432Node registry hive, and advances the `ErrRpt_ServiceState` DWORD through an enormous 3186-instr state machine (77 direct calls, 122 indirect) that also serialises diagnostic info strings. The three sibling VAs replay the same pattern for alternate boot paths (service-mode / usermode / fallback).

**Evidence**: size 63,331 B / 3186 instr; IAT ref KERNEL32!GetSystemTimeAsFileTime; string refs include `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`, `ErrRpt_LastInitInfo1/2`, `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitDeploymentId`.

**Verifier reasoning**: The dossier record for 0x18007e860 (adll_deep.json) exactly matches the finding: size 63331, insn_count 3186, direct_calls_count 77, indirect_calls_count 122, iat_refs=['KERNEL32.dll!GetSystemTimeAsFileTime'], and string_refs explicitly include 'Software\\Wow6432Node\\EasyAntiCheat_EOS' (0x180100258), 'ErrRpt_ServiceState' (0x1800ffe66), 'ErrRpt_LastInitTime' (0x1800ffec0), plus ErrRpt_LastInitProductId/SandboxId/DeploymentId per the earlier string_refs enumeration (26 string refs total). The se

---

## `0x18002046b` — LoadLibraryW dynamic-import wrapper

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: Each member deobfuscates a wide-string DLL name (standard imul*K / shr / xor chain against the 0x94d049bb133111eb seed), invokes KERNEL32!LoadLibraryW on the recovered string, then tail-calls into a resolver that hashes the exported symbol table to locate a target function pointer. This is adll's on-demand module-loading primitive — the usermode half of the manual-map/syscall-resolver pipeline alongside 0x18009bcae (known manual-mapper).

**Evidence**: size 993 B; IAT ref KERNEL32!LoadLibraryW; 27 imul + 27 movabs with seed 0x94d049bb133111eb; 2 direct + 2 indirect calls; terminates with jmp.

**Verifier reasoning**: Prologue at 0x18002046b is 8 GPR pushes + `sub rsp,0x78`, seed at 0x1800204ac drives standard MBA into R13. A `lock cmpxchg qword ptr [rcx+r14], r15` at 0x180020529 implements the init-once guard. Two decode loops build the wide-string buffer `[rsp+0x21]`: first a dword loop (0x180020608-0x180020633) `mov r11d,[r11+rdi*4]; xor r11d,eax; mov [r12+rdi*4],r11d; imul eax,edx; add eax,r8d; rol eax,cl; add rdi,r15; cmp against r10` (keystream-based decrypt), then a byte loop (0x180020699-0x1800206bc) 

---

## `0x421b20` — mid-level orchestrator (direct+indirect dispatch mix)

- **Source**: v1 / svc clusters 81-150
- **Members**: 4
- **Confidence**: medium

**What it does**: ~566 B, 178 insn, 7 direct + 12 indirect calls — mid-tier worker that fans into 7 named leafs (incl. 0x44c6f4=hot utility, 0x44d132=hot leaf, 0x44ccb7=cluster-144 helper, 0x4839ac, 0x483ea0) and 12 vtable slots: coordinates per-object init/validate step using mixed static calls + virtual dispatch.

**Evidence**: 0x421b20 calls 0x44c6f4 + 0x44d132 + 0x44ccb7 + 0x4225f0 + 0x4839ac + 0x483ea0 + 0x421e70; 19 total call sites in 178 insn (dense dispatcher).

**Verifier reasoning**: Full SEH prologue (fs:[rip]/[rbp-0x14]=0x423890 scope table, [rbp-0x10] trylevel). Direct calls to 0x44c6f4 (size=8 allocator) and 0x44d132 (size=1 allocator), stored at [obj+0x30]/[obj+4]; direct call to 0x4225f0 (sibling worker); direct call to 0x44ccb7 (conditional finaliser). The 12 indirect-call sites appear in 6 virtual-dispatch PAIRS of form `mov ecx,<vtbl slot>; call [rip+0x4cb9d8]; call rcx/rbx/rdi` - MSVC CFG indirect-call guard (__guard_dispatch_icall_fptr) emitted by /guard:cf, so 12

---

## `0x1801f2ce9` — 0x58-byte object constructor (zero-init + allocator call)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Thin wrapper that allocates a fixed-size structure (0x58 bytes), zero-initialises it with five xmm0 stores plus a final qword store, and returns the pointer in RAX. Classic C++ object factory pattern; the allocator at 0x180229dcb is b.dll's internal arena/pool allocator (cmd=1).

**Evidence**: At 0x1801f2ced: mov ecx,1; mov edx,0x58; call 0x180229dcb (allocator); test rax,rax; je skip; xorps xmm0,xmm0; movups [rax+0x40], [rax+0x30], [rax+0x20], [rax+0x10], [rax] = 5x16-byte zero; mov qword[rax+0x50],0 — zeroes the entire 0x58-byte struct.

**Verifier reasoning**: Byte-level match verbatim: sub rsp,0x28; mov ecx,1; mov edx,0x58; call 0x180229dcb; test rax,rax; je 0x1801f2d1f; xorps xmm0,xmm0; five 16-byte movups zero stores at [rax], [rax+0x10], [rax+0x20], [rax+0x30], [rax+0x40]; mov qword[rax+0x50],0; add rsp,0x28; ret. Exactly 0x58 bytes zeroed (5*16 + 8 = 88 = 0x58). Null-check-guarded, no writes on failure path. Shape is textbook allocate-and-zero C++ factory; ecx=1 and edx=0x58 are the allocator kind+size convention. Refute path fails: the test/je g

---

## `0x180239437` — MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Pure epilogue-only function recovered by the extractor as a separate entity because another function jumps directly to it as a shared tail. Restores spilled RBX/RBP/RDI from the stack, deallocates the frame, pops three nonvolatile GPRs (r15/r14/r12) and returns. Common MSVC code-folding for Brotli/large-stack helpers.

**Evidence**: Exact sequence at 0x180239437: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret — followed immediately by int3 padding.

**Verifier reasoning**: Byte-exact match: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret; followed by int3 padding (0x180239451-457). This is a 15-byte shared MSVC epilogue thunk that other functions tail-jmp into for return-path folding. The 3 nonvolatile reloads from [rsp+0x58/0x60/0x68] and 3 pops (r15/r14/r12) match a frame of 0x30 locals plus 3 pushes before the sub — standard MSVC prologue-shape. No deviations from the claim.

---

## `0x18023c082` — MSVC shared epilogue tail (4-mov + 3-pop + ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Shared MSVC epilogue referenced via `jmp` from multiple hot-path returns inside the compressor engine; restores four nonvolatile GPRs from spill slots, pops three register-save pushes, returns. Pure code-folding artefact.

**Evidence**: 9 instructions: 4 mov (reloads RBX, RBP, RSI, RDI from saved slots), add rsp, pop r14, pop r13, pop r12, ret; followed by int3 padding.

**Verifier reasoning**: Byte-exact: mov r14,[rsp+0x50]; mov r12,[rsp+0x58]; mov rdi,[rsp+0x98]; mov rbx,[rsp+0x88]; add rsp,0x60; pop r15; pop r13; pop rsi; ret; int3 padding. Exactly 4 NV reloads + add 0x60 + 3 pops + ret = 9 instructions as claimed. The 4+3+1 shape matches folded epilogue for a frame that had three pushes before the 0x60 sub and spilled four additional NVs into the stack slots. Refute path fails: the reload offsets are internally consistent (0x50/0x58 for the two low slots, 0x88/0x98 for the two high

---

## `0x180241663` — MSVC shared epilogue tail (add+6 pop+ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Another shared return-path tail folded out of large functions. Deallocates 0x18 of locals, pops six nonvolatile registers, returns. Three sibling copies with identical structure but minor stack size differences.

**Evidence**: Exact bytes at 0x180241663: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret — 15-byte thunk, followed by int3 padding.

**Verifier reasoning**: Byte-exact: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret; followed by int3 padding (0x180241672+). Exactly 15 bytes, add+6 pops+ret, matching the claim precisely. Six NV register pops in reverse-push order (r15,r14,r13,r12,rdi,rbx) is the canonical order MSVC emits for 6 push-saves. Pure code-fold of a shared return path.

---

## `0x14006718f` — VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Pair of inline-obf leaf helpers that take a parameter-tuple in registers, mix it through the EAC obfuscator's standard `movabs K;imul rSEED;shr rX,imm;xor rDST,rX` chain (seed = fmix64 constant 0xff51afd7ed558ccd), then perform exactly one indirect call via a scrambled function-pointer and return. They are protection trampolines - cover for a real call target decoded at runtime from the mixed value.

**Evidence**: size 206B, 55 ins; prl push/push/sub/mov/movabs/mov; top mnem shr+xor+imul+movabs; hot const 0xff51afd7ed558ccd (MurmurHash3 fmix64 multiplier) + 0x85819f0639bcd922/0xc06cb06deca7bda7; dc=0 ic=1 strs=0 iat=0; VAs {0x14006718f,0x140234410}

**Verifier reasoning**: Full disasm confirms fmix64 obf mixer with exactly one indirect call. Body: `movabs r11, 0xff51afd7ed558ccd; imul r10,r11; shr/xor` mixing of rcx/r8/rdx, then resolve callee via `mov r10,[rip+0x2ad69a]; sub r10,r11; call r10` at 0x140067249, `test rax,rax; setne al; ret`. Zero direct calls, zero strings, zero IAT. Member 0x140234410 has the same prologue shape (push rsi/rdi; sub rsp,0x28; movabs 0xff51afd7ed558ccd; imul) and resolves an identical scrambled-pointer indirect. Topology and semantic

---

## `0x1400685c6` — VMP inline-obf helper w/ single indirect dispatch

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Clone of #121 topology - inline fmix64 mixer that resolves a function pointer in a register, performs one `call rX`, then returns. Serves as an indirection shim so the real callee is never a plain import and only observable at runtime after the mix.

**Evidence**: 218B, 57 ins; prl push/sub/mov/mov/movabs/mov; mov:14 xor:7 imul:6 shr:4; consts {0xff51afd7ed558ccd,0x12225a1d9db265e1,0x7e568a7181aeaadb,0xead0544fb592866e}; dc=0 ic=1 strs=0 iat=0

**Verifier reasoning**: Clone of #121 topology confirmed. Prologue `push rsi; sub rsp,0x30; movabs rdx, 0xff51afd7ed558ccd; imul rsi,rdx; shr/xor` then resolve callee `mov r10,[rip+T]; sub r10,r8; call r10` at 0x140068686, then evaluate expected via `imul ecx,esi,0x329bb154; xor ecx,0x462615f7; cmp eax,ecx; setg al; ret`. ic=1, dc=0, strs=0, iat=0. Matches the stated `fmix64 mixer + single indirect call + bool-return` shape.

---

## `0x1400819cf` — VMP register-spill + inline-obf no-call leaf (8x push/pop balanced)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: medium

**What it does**: Large register-pressure leaves that spill all 8 non-volatile regs, run a straight-line obf arithmetic-with-lea pointer chain, and return. Shape fits a custom integer-field decoder or a per-record TLV field extractor baked out to leaf form by the obfuscator.

**Evidence**: 299B, 90 ins; prl push x6; mnem push:8 pop:8 (full NV-reg save); mov:18 lea:7 add:7 xor:6 imul:5; single hot const 0xff51afd7ed558ccd; dc=0 ic=0; term=ret

**Verifier reasoning**: Prologue confirmed: `push r15/r14/r13/r12/rsi/rdi/rbp/rbx` (full 8 NV-reg spill), reads a 16-bit count from `movzx r10d, word ptr [rsp+0x70]`, loops with heavy lea/cmove, no direct or indirect calls (dc=0, ic=0), and returns after matching pop sequence. One fmix64 const present. Topology claim is exact. The specific `TLV field extractor` interpretation is speculative (I did not verify by field/record inspection), but the structural label `register-pressure inline-obf no-call leaf` is correct.

---

## `0x1400a1ffd` — Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Orchestrator-level function: constructs ~18 distinct callees in registers via fmix64 mix+per-site keys and dispatches each as `call rX`, with large nop pads between fragments. Reads like a multi-step pipeline (e.g. per-stage telemetry build or integrity-probe chain) where each stage is address-encrypted.

**Evidence**: 2115B, 446 ins; prl push x6; mov:196 xor:41 nop:37 movabs:35 imul:31 call:18 ic=18 dc=0; term=jmp; strs=0 iat=0; obf consts including fmix64

**Verifier reasoning**: 446 ins, 18 call-reg sites verified, 37 nop pads, 35 movabs (fmix64 const present at 0x1400a2022), zero direct calls, zero strings/iat. Prologue builds a 0x168 local frame with `lea rbp,[rsp+0x80]` and reads parameters at `[rbp+0x130]`,`[rbp+0x148]`. Matches the stated 'orchestrator that constructs each callee via scrambled register math then `call rX`'. The trailing `jmp 0x1400a2823` is a branch to an epilogue block that ends `pop rbx/rdi/rsi/rbp; ret` — standard split-epilogue, not a tail-disp

---

## `0x18022ddc0` — cld + indirect-call + jmp rax ABI-safety trampoline

- **Source**: v2 / bdll 381-480
- **Members**: 1
- **Confidence**: high

**What it does**: Cluster 397: 8-byte three-insn thunk that clears DF (as required by the Windows x64 ABI before calling foreign code), invokes a resolver/dispatcher (0x180228ff5), then tail-jumps through RAX to whatever target the resolver returned. Classic lazy-resolve / per-thunk redirector used throughout VM-heavy binaries.

**Evidence**: 0x18022ddc0: cld; call 0x180228ff5; jmp rax. Only 8 bytes, 0 callers in-module (installed by table), direct=1 indirect=0, terminal jmp.

**Verifier reasoning**: Disasm is exactly three instructions / 8 bytes: cld; call 0x180228ff5; jmp rax. Tail-indirect through the resolver's return value is the canonical shape of a lazy-resolve / per-thunk redirector; cld restores x64 ABI DF=0 invariant before the resolver runs. 0 in-module callers matches installation via a trampoline table.

---

## `0x18022de30` — full-GPR + XMM CPU-context snapshot builder

- **Source**: v2 / bdll 381-480
- **Members**: 1
- **Confidence**: high

**What it does**: Cluster 398: reserves a 0xB8-byte frame, then writes every integer register (rax, rcx, rdx, rbp, r8, r9, r10, r11, rsi, rdi, rbx) and multiple XMM registers (xmm0..xmm2+) into fixed stack slots — the classic layout of a CONTEXT-style capture or an exception/VEH filter state dump. Called with one direct subcall, used as the "capture current CPU" prolog for a diagnostic/anti-debug routine.

**Evidence**: Disasm at 0x18022de30: sub rsp,0xb8; mov [rsp],rax; mov [rsp+8],rcx; mov [rsp+0x10],rdx; mov [rsp+0x18],rbp; mov [rsp+0x20],r8; mov [rsp+0x28],r9; mov [rsp+0x30],r10; mov [rsp+0x38],r11; mov [rsp+0x40],rsi; mov [rsp+0x48],rdi; mov [rsp+0x50],rbx; movups [rsp+0x58],xmm0; movups [rsp+0x68],xmm1; movups [rsp+0x78],xmm2. Mnemonics overwhelmingly mov (27) and movups (12).

**Verifier reasoning**: Disasm shows sub rsp,0xB8 then fixed-offset stores of rax/rcx/rdx/rbp/r8/r9/r10/r11/rsi/rdi/rbx at [rsp+0..+0x50] and movups xmm0..xmm5 at [rsp+0x58,+0x68,+0x78,+0x88,+0x98,+0xa8], followed by mov rcx,rsp; mov rbp,rsp; call 0x180229050. The 0xB8-byte frame exactly sizes a GPR+XMM0-5 context, and rcx=rsp passes the snapshot as arg1. Matches a CONTEXT-style register capture prolog, not a plain memcpy (no loop, fixed per-register offsets, GPR/XMM interleaving).

---

## `0x18023fbd2` — AVX-VPMULLQ SIMD |a*c - b*d| accumulator (cross-product L1)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: Hot inner loop streaming 16-byte strides through two input vectors. Each iteration does pmovzxdq to load 32->64-bit, vpmullq xmm,xmm6 and vpmullq xmm,xmm5, psubq to form a*c - b*d, vpabsq to take absolute value, then paddq into two running accumulators xmm4/xmm7. After the loop combines them and horizontally reduces via psrldq/paddq into rdi. Classic 'vectorized signed L1 cross-product norm', likely a geometric/image fingerprint or dHash-style perceptual hash step.

**Evidence**: At 0x18023fc00..0x18023fc58 observed: pmovzxdq xmm1,[...]; vpmullq xmm3,xmm1,xmm6; pmovzxdq+vpmullq xmm2,xmm1,xmm5; psubq xmm3,xmm2; vpabsq xmm0,xmm3; paddq xmm7,xmm0; vpmullq xmm3,xmm1,xmm6; vpmullq xmm2,xmm1,xmm5; psubq; vpabsq; paddq xmm4,xmm0; cmp r10,rdx; jb loop. Final horizontal reduce via psrldq 8 + paddq + movq rdi,xmm4.

**Verifier reasoning**: Disassembly at 0x18023fbd2 matches the claim exactly. xmm5 is broadcast-replicated via `punpcklqdq xmm5,xmm5` (scalar d), xmm6 is loaded `movq xmm6,[rdx+0x1000]` and broadcast via `punpcklqdq xmm6,xmm6` (scalar c) — two independent broadcast multipliers. The hot loop at 0x18023fc00..0x18023fc58 does exactly: `pmovzxdq xmm1,[rcx+rax-8]; vpmullq xmm3,xmm1,xmm6; pmovzxdq xmm1,[rax-8]; vpmullq xmm2,xmm1,xmm5; psubq xmm3,xmm2; vpabsq xmm0,xmm3; paddq xmm7,xmm0` and the same shape with xmm4 for the se

---

## `0x18023f0b3` — xxHash64 scalar single-shot digest (short-input path)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: Standalone function containing the complete xxHash64 32-byte-per-iteration round schedule using all five primes. Already CONFIRMED in prior pass; re-stated here for continuity because clusters 532/534/536/537/538/539/540 are co-located xxHash helpers sharing the same prime set.

**Evidence**: Constants 0x9E3779B185EBCA87 (PRIME64_1), 0xC2B2AE3D27D4EB4F (PRIME64_2), 0x165667B19E3779F9 (PRIME64_3 via 541/539), 0x85EBCA77C2B2AE63 (PRIME64_4), 0x27D4EB2F165667C5 (PRIME64_5); imul=20, rol=12 — the textbook xxh64 round shape.

**Verifier reasoning**: Disassembly is textbook xxh64 bulk. Prologue loads the four lane seeds: `r11 = r8 + (PRIME1+PRIME2) [0x60EA27EEADC0B5D6]`, `rbx = r8 + PRIME2 [0xC2B2AE3D27D4EB4F]`, `rdi = r8 + (-PRIME1) [0x61C8864E7A143579]`, with r8 itself as the fourth lane — this is exactly the XXH64 v1..v4 seed initialization. Then the inner body applies the stripe round to all four lanes: `mov rax,[rcx+k]; imul rax,PRIME2 (rbp); add lane,rax; rol lane,31; imul lane,PRIME1 (r14)` with k = 0/8/16/24 and `add rcx,0x20`. Later

---

## `0x18023f2e0` — xxHash64 four-lane 32-byte stripe round (bulk-block path)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: 343-byte / 84-insn routine that loads PRIME64_1 and PRIME64_2 up-front, calls memcpy(0x180291f30) to copy a 32-byte stripe into a local buffer, then performs the four-accumulator xxh64 stripe round (imul x16, rol x8, add x12). Entry path used when the caller has a full 32-byte block; terminal jae closes the bulk loop.

**Evidence**: Constants at 0x18023f2e5 = 0xC2B2AE3D27D4EB4F (PRIME2), 0x18023f2f4 = 0x9E3779B185EBCA87 (PRIME1); direct_call to 0x180291f30 (confirmed memcpy wrapper from prior pass); top mnemonics imul=16, rol=8, add=12 — matches xxh64 round_small(v, in)=rol(v + in*PRIME2, 31)*PRIME1.

**Verifier reasoning**: Prologue loads PRIME2 into r14 and PRIME1 into r15, checks `test ecx,ecx; je end` (if nothing to consume, skip). It computes `(0x20 - ecx)` as bytes needed, then `add rcx,0x28; add rcx,rbx; call 0x180291f30` — this is a memcpy of the input into the state buffer at [rbx+0x28] (confirmed memcpy wrapper from prior pass). After the buffer is full, it runs four explicit xxh64 rounds on state fields: input from [rbx+0x28/0x30/0x38/0x40], accumulators at [rbx+8/0x10/0x18/0x20], each round is exactly `r

---

## `0x18023f49b` — xxHash64 avalanche/finalization (mergeAccumulator + tail-merge)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: 170-byte routine with no outbound calls that materializes PRIME1, PRIME3, PRIME4 via movabs, then runs imul x11 / rol x8 / xor x4 — the exact shape of xxh64's merge_round and avalanche (h ^= v*PRIME2 rotated; h = h*PRIME1 + PRIME4; final h ^= h >> 33; h *= PRIME2; ...). Terminal jmp to a successor hints at tail-call chain into the length-tail handler.

**Evidence**: Constants 0x18023f4e0=0x9E3779B185EBCA87 (PRIME1), 0x18023f4ed=0x7A1435883D4D519D (an xxh3 secret-slice constant, also appears in 531), 0x18023f50a=0x85EBCA77C2B2AE63 (PRIME4); mnemonic profile imul=11 rol=8 xor=4 add=3 matches avalanche.

**Verifier reasoning**: Disassembly shows the xxh64 converge rotations `rol rdx,7; rol rax,1; rol r8,0xc; rol r9,0x12` (the characteristic {1,7,12,18} converge pattern) followed by combine `lea r11,[r9+r8]; add r11,rdx; add r11,rax`. Then for each of the four pre-multiplied lanes it runs the merge_round: `imul lane, PRIME1; xor r11, lane; imul r11, PRIME1; sub r11, 0x7A1435883D4D519D`, repeated four times. Standard xxh64 merge_round is `h ^= lane*PRIME1_rot31; h = h*PRIME1 + PRIME4` — EAC's variant substitutes `sub r11

---

## `0x413f20` — MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrapping small-object init

- **Source**: v1 / svc clusters 31-80
- **Members**: 0
- **Confidence**: high

**What it does**: Each function installs an MSVC _SEH3 structured-exception frame (ScopeTable pointer at [ebp-0x14], chains the fs:[0] handler), zero-initializes a small local aggregate with xorps/movups, calls 3-8 inner helpers inside the __try, then on cleanup restores the previous handler and falls into int3 after the GS cookie check. These are the C++ try/catch bodies around atomic operations elsewhere in the service.

**Evidence**: 0x413f20: push ebp; sub esp,0x58; mov [ebp-14h],0x414420 (ScopeTable); mov ecx,fs:[0]; mov [ebp-18h],ecx; mov fs:[0],eax -- canonical MSVC _SEH3 trio; xorps xmm0 + movups [ebp-38h],xmm0 zero-inits local; direct_targets include 0x495efa (__fail_fast with int 0x29).

**Verifier reasoning**: Textbook MSVC _SEH3 prologue verified byte-for-byte: `mov [ebp-0x1c], esp; mov [ebp-0x10], 0xffffffff; mov [ebp-0x14], 0x414420; mov ecx, fs:[0]; mov [ebp-0x18], ecx; mov fs:[0], eax`. The agent calls 0x414420 a 'ScopeTable', which is slightly off terminology-wise: 0x414420 disassembles to `mov eax, 0x4cdec8; jmp 0x483ce0` - this is the per-function _except_handler3 **stub** that loads the real scope table pointer (0x4cdec8) into eax and jumps to the shared _except_handler3 at 0x483ce0. The scop

---

## `0x440da0` — Record deep-equality comparator -- 8 field compares dispatched to common sub-comparator 0x44a8c0

- **Source**: v1 / svc clusters 31-80
- **Members**: 0
- **Confidence**: high

**What it does**: Each cluster member compares two identically-laid-out structures slot-by-slot: a 4+4-byte header plus a 3-byte tag followed by up to eight sub-objects pushed as pointer pairs into the common comparator at 0x44a8c0. Any mismatch short-circuits to the failure epilogue (jne 0x440e7f) which returns 0. These are hash-record / certificate-field / telemetry-tuple equality checks.

**Evidence**: 0x440da0: compares [esi] vs [edi], [esi+4] vs [edi+4], then three byte compares at +0x28/+0x29/+0x2A, then 8 identical 'push [edi+N]; push [esi+N]; call 0x44a8c0; add esp,8; test eax,eax; jne fail'; terminal int3.

**Verifier reasoning**: Per-field dispatch pattern verified: cmp [esi]/[edi], cmp [esi+4]/[edi+4], three byte compares at +0x28/+0x29/+0x2A, then push/push/call 0x44a8c0 for each of 8 pointer-pair fields. Each mismatch jumps to the shared failure label 0x440e7f. The refute path is cleared: 0x44a8c0 is NOT memcmp over a bounded length. 0x44a8c0 opens `test eax,eax; je...; test ecx,ecx; je...; mov [ebp+8],eax; mov [ebp+0xc],ecx; pop ebp; jmp 0x44a850` with branches returning 1 (both null = equal) or 0 (one null = unequal

---

## `0x18000d322` — SHA-1 hardware-accelerated compression (SHA-NI)

- **Source**: v2 / bdll 201-280
- **Members**: 0
- **Confidence**: high

**What it does**: Single-block SHA-1 compression using the Intel SHA-NI extension instructions (sha1rnds4, sha1nexte, sha1msg1, sha1msg2). Loads 16-word state with movdqu/movaps, runs 20 sha1rnds4 rounds and 20 sha1nexte updates. Already confirmed in prior workflow pass.

**Evidence**: Prologue 'sub rsp;movaps xmm,xmm;...'; mnemonic histogram sha1rnds4=20, sha1nexte=20, sha1msg1=16, sha1msg2=16, xorps=15 - exact SHA-1 round shape.

**Verifier reasoning**: Mnemonic histogram is textbook SHA-1 SHA-NI: sha1rnds4=20 (×4 rounds = 80 SHA-1 rounds exactly), sha1nexte=20, sha1msg1=16, sha1msg2=16, xorps=15 for IV mixing, movaps callee-saves, terminal=ret, no direct/indirect calls (pure leaf). No vpshufb/pclmulqdq in top mnemonics; 0 direct_calls and 0 indirect_calls confirm leaf-style compression function. The 20/20/16/16 ratio is the signature of a single-block SHA-1 compression kernel.

---

## `0x1800d4ba4` — SHA-256 hardware-accelerated round function (SHA-NI)

- **Source**: v2 / bdll 201-280
- **Members**: 0
- **Confidence**: high

**What it does**: Runs the 64-round SHA-256 compression using sha256rnds2+paddd. Confirmed in prior pass; cluster is isolated by its 32 sha256rnds2 + 21 pshufd + 45 movdqa signature.

**Evidence**: Mnemonics include sha256rnds2=32 (two rounds each x 32 = 64 rounds).

**Verifier reasoning**: sha256rnds2 appears 32 times — each sha256rnds2 processes 2 rounds, so exactly 64 SHA-256 rounds. Supporting mnemonics: paddd=32 (round-constant adds), movdqa=45, pshufd=21 (byte-swap/endian), mov=147, movabs=20 (round-constant loads). Leaf-style (0 direct, 0 indirect calls), terminal=ret. Signature matches the finding's claim exactly.

---

## `0x1800f4d14` — Localization .cfg file loader / parser (EasyAntiCheat\Localization\*.cfg)

- **Source**: v2 / bdll 201-280
- **Members**: 0
- **Confidence**: high

**What it does**: 21,850-byte orchestrator that enumerates '%Localization%\\*.cfg' files, chooses the 'en_us' default, opens each, and parses an INI/brace-structured format (error strings 'Expected ''{'' at position %i' and 'File not found'). Returns parsed token map to the caller.

**Evidence**: String refs to L'EasyAntiCheat\\Localization\\', L'*.cfg', 'en_us', L'No localization directory specified', L'File not found ', L'Expected ''{'' at position %i'; 47 direct + 96 indirect calls; orchestrator-shape histogram.

**Verifier reasoning**: Extremely strong string evidence: W:'EasyAntiCheat\\Localization\\', W:'*.cfg', A:'en_us' (twice), W:'No localization directory specified', W:'File not found ', W:'Expected \'{\' at position %i', W:'Expected an expression at position %i', W:'Expected \'=\' at position %i', W:'Config file data empty', W:'Config parsing error' — exactly a directory-enumeration + brace/INI-style config parser. 47 direct + 96 indirect calls, 21,850-byte orchestrator shape. 143 total calls is characteristic of a top-

---

## `0x1801090e0` — EOS-protocol message framer / size-and-integrity validator

- **Source**: v2 / bdll 201-280
- **Members**: 0
- **Confidence**: high

**What it does**: 10,660-byte message dispatcher that validates inbound protocol frames, emitting telemetry tokens 'MessageTooSmallA/B/C', 'MessageTooLarge', 'MMCorruptedData', 'CorruptedData' on specific size/structure failures. Routes well-formed messages to one of 62 indirect handlers (an opcode-specific jumptable).

**Evidence**: String refs are precisely a size/integrity error label set; 62 indirect calls characteristic of opcode-dispatch table; 27 direct calls to shared decode helpers.

**Verifier reasoning**: String refs are a precise size-validation/integrity label set: 'MessageTooSmallA', 'MessageTooSmallB', 'MessageTooSmallC', 'MessageTooLarge', 'MMCorruptedData', 'CorruptedData' — telemetry tokens emitted on distinct size/structure failure paths. cmp=107 and je=62 in the mnemonic histogram indicate many size-compare branches; indirect_calls=62 matches an opcode-dispatch fan-out. 27 direct calls to shared helpers (incl. memcpy wrappers 0x180291f30, 0x1802925d0). Message-framer/validator role is we

---

## `0x1800c8fa0` — SSE unrolled 16-byte block mover/copier

- **Source**: v2 / adll 81-160
- **Members**: 0
- **Confidence**: high

**What it does**: 164 instructions dominated by 30 movdqu + 8 movdqa with 18 ret paths and zero calls; copies/initializes 16-byte aligned blocks via SIMD, likely an inlined SSE memcpy / zero-fill primitive for small-to-medium buffers.

**Evidence**: movdqu x30, movdqa x8, ret x18, no calls, prologue mov->lea->cmp->ja (size branch).

**Verifier reasoning**: Disassembly shows prologue `mov rax,rcx; lea r10,[rip-0xc8faa]; cmp r8,0xf; ja 0x1800c90c0; mov r9d,[r10+r8*4+0x2217090]; add r9,r10; jmp r9` - that is a classic RVA-table dispatch indexed by r8 (0..15) to small fixed-size copy handlers (byte, word, dword, qword, qword+dword+word+byte, etc.), each of which reads from [rdx] and writes to [rax] then rets. The ja fallthrough at 0xc90c0 is the SSE unrolled path (source of the 30 movdqu / 8 movdqa). Cluster twin 0x1800c9680 is byte-identical in struc

---

## `0x1800e2300` — identity-key parser / prefix classifier

- **Source**: v2 / adll 81-160
- **Members**: 0
- **Confidence**: high

**What it does**: 4567 B, 1101 ins, 16 direct calls, references string 'A: identity'; initial code computes rdx-rcx and compares with 3, i.e. inspects a 3-byte prefix/header, then fans out to parsing handlers. Consistent with an identity-string/key tokenizer.

**Evidence**: String 'A: identity' at 0x1800e23d3; disasm shows sub rax,rcx; cmp rax,3; 16 direct calls; 3 callers.

**Verifier reasoning**: Disasm confirms the function reads input, not writes it: `mov rax,rdx; sub rax,rcx; cmp rax,3; jl 0x1800e34bc` requires at least 3 bytes between rcx(=cur) and rdx(=end). `movzx ebx,[rcx]; lea rdi,[rcx+1]` loads first byte and bumps cursor. `cmp ebx,0x80; jb exit` rejects when high bit is clear, then `and ebx,0x3f` keeps the low 6 bits and `cmovne eax,ebx` selects it as a type index. That is the exact shape of a prefix-classifying parser (varint/HPACK-/UTF-8-adjacent frame), after which it fans o

---

## `0x18008f1b6` — launcher-preinit-orchestrator-arm64-win10-22H2

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: Huge VMP-wrapped launcher pre-flight: loads kernel32/user32/gdi32 via LoadLibraryW, sets temp-path env var, detects ARM64 CPU (writes 'ARM64 CPU is not supported.' with key 'launcher_error.error_unsupported_arm64'), reads RtlGetVersion-equivalent and enforces Windows 10 22H2 minimum (key 'launcher_error.error_win10_22h2_required'), and calls six KERNEL32 IATs (GetModuleHandleW, GetTempPathW, LoadLibraryW, SetEnvironmentVariableW, CreateEventW, GetLastError).

**Evidence**: String refs at 0x18008f7fb and 0x18008fa5b to error_unsupported_arm64 / error_win10_22h2_required; six KERNEL32 IATs listed; 3115 insns; prologue push x4; 'A:%i.%i.%i' version formatter.

**Verifier reasoning**: Deep JSON for 0x18008f1b6 confirms every claim: insn_count=3115 (matches), size 30718 bytes, six KERNEL32 IATs match exactly (CreateEventW, GetLastError, GetModuleHandleW, GetTempPathW, LoadLibraryW, SetEnvironmentVariableW). String refs include 'launcher_error.error_unsupported_arm64' @ 0x18008f7fb, 'ARM64 CPU is not supported.' @ 0x18008f824, 'launcher_error.error_win10_22h2_required' @ 0x18008fa5b, 'Windows 10 version 22H2 or newer is required...' @ 0x18008fa70, and '%i.%i.%i' @ 0x18008fb7c. 

---

## `0x180097740` — eac-service-controller-sc-manager-driver

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: Service-manager driver: OpenSCManagerW, OpenServiceW, QueryServiceConfigW/QueryServiceStatus, StartServiceW, WaitForSingleObject, GetExitCodeProcess; surfaces 'An incompatible Easy Anti-Cheat service is already running', 'Easy Anti-Cheat cannot run under Windows Safe Mode', 'Cannot create service {0}', and 'Easy Anti-Cheat is not installed.' with i18n keys launcher_error.error_incompatible_service/error_safe_mode/setup_error.error_service_ex/setup_error.error_not_installed.

**Evidence**: 10 ADVAPI32/KERNEL32 service IATs; 8 distinct service-related error strings; 3120 insns; VMP-handler 0x94d049bb133111eb present.

**Verifier reasoning**: Deep JSON confirms: insn_count=3120 (matches 3120), 10 service/handle IATs match exactly (OpenSCManagerW, OpenServiceW, QueryServiceConfigW, QueryServiceStatus, StartServiceW, CloseServiceHandle, CloseHandle, GetExitCodeProcess, GetLastError, WaitForSingleObject). Strings observed: 'An incompatible Easy Anti-Cheat service is already running...' + 'launcher_error.error_incompatible_service', 'Easy Anti-Cheat cannot run under Windows Safe Mode' + 'launcher_error.error_safe_mode', 'setup_error.erro

---

## `0x18009bb6e` — service-ipc-bridge-filemap-event

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: IPC bridge to the EAC service: OpenFileMappingW/MapViewOfFile for shared command buffer, OpenEventW/SetEvent/WaitForSingleObject for handshake, CloseHandle on teardown; surfaces generic 'Unexpected error. {0}' with code suffix '(Code: {0})' under key launcher_error.error_generic_ex.

**Evidence**: 7 KERNEL32 IATs (MapViewOfFile, OpenFileMappingW, OpenEventW, SetEvent, WaitForSingleObject, CloseHandle, GetLastError); repeated error_generic_ex refs with '(Code: {0})'; 3107 insns.

**Verifier reasoning**: Deep JSON confirms: insn_count=3107 (matches), 7 KERNEL32 IATs match exactly (CloseHandle, GetLastError, MapViewOfFile, OpenEventW, OpenFileMappingW, SetEvent, WaitForSingleObject). Strings include repeated 'launcher_error.error_generic_ex' + 'Unexpected error. {0}' (6+ occurrences) and '(Code: {0})' (2 refs @ 0x18009e1ed and 0x18009ed7d), plus 'Initialization timeout.' @ 0x18009f1ba. VMP key 0x94d049bb133111eb at 0x18009bb90. The OpenFileMappingW+MapViewOfFile+OpenEventW+SetEvent+WaitForSingleO

---

## `0x1800a6a9b` — vmp-leaf-handler-small-mba-128B

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: Small VMP virtual-machine opcode handler leaf (~34 insns, 138 B): mixed-boolean-arithmetic sequence composed of imul/movabs/shr/xor over 2 scratch regs, terminates with jmp into dispatcher. Representative of the 'short VMP handler' micro-family parameterised by distinct per-handler 64-bit constants.

**Evidence**: Shared VMP key 0x94d049bb133111eb plus three handler-local constants; indirect/direct calls = 0; terminal jmp; prologue push/push/shl/or.

**Verifier reasoning**: Deep JSON: insn_count=34 (matches), size=138 bytes (finding text says 138 B in description; the name tag '128B' is a typo), prologue push/push/shl/or/mov/movabs (matches). Zero IATs, zero direct/indirect calls, terminal jmp (matches). Constants: shared VMP key 0x94d049bb133111eb at 0x1800a6aa9 plus three handler-local 64-bit keys 0x644b221efbd9c641, 0x2d07497153d713ad, 0x1d65757833b12032. Mnemonic mix (mov/movabs/imul/xor/shr/push/shl/or) is the classic MBA-flavored VMP handler leaf. Semantic id

---

## `0x1800a6f3a` — vmp-leaf-handler-small-mba-133B

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: Near-sibling of #164: 33-instruction VMP handler with the same shape (movabs/imul/xor/shr), different handler-local keys (0x1b7368560f0be966, 0xac02f1c586fb0345, 0xd549a92c5cfc1726). Dispatcher reaches it via indirect jmp with zero direct callers.

**Evidence**: Same VMP constant 0x94d049bb133111eb; prologue push/push/mov/mov; terminal jmp; no IAT, no calls.

**Verifier reasoning**: Deep JSON: insn_count=33 (matches), size=133 bytes (matches 133B), prologue push/push/mov/mov/movabs/mov (matches 'push/push/mov/mov' prefix). Terminal jmp, zero IATs, zero direct/indirect calls (all match). Constants: VMP key 0x94d049bb133111eb at 0x1800a6f42, then the three claimed handler-local keys 0x1b7368560f0be966, 0xac02f1c586fb0345, 0xd549a92c5cfc1726 at 0x1800a6f81/0x1800a6f8f/0x1800a6f9f. Same mnemonic shape (imul/movabs/xor/shr) as #164. Confirmed.

---

## `0x1800a73ce` — vmp-leaf-handler-mba-137B-pop3

- **Source**: v2 / adll 161-240
- **Members**: 0
- **Confidence**: high

**What it does**: Variant VMP handler with 3-push/3-pop register save pattern, 36 insns; same MBA-style body (imul/movabs/xor) with distinct keys 0x77829e127fa85af3/0xc41d54651b0ab792/0xc522bbbd014b3887.

**Evidence**: VMP key 0x94d049bb133111eb; prologue push/push/push/mov; terminal jmp; 0 calls.

**Verifier reasoning**: Deep JSON: insn_count=36 (matches), size=137 bytes (matches 137B), prologue push/push/push/mov/mov/movabs (matches 3-push prologue). Terminal jmp, zero IATs, zero calls (match). Top mnemonics include 3 pushes + 3 pops confirming the save/restore pattern. VMP key 0x94d049bb133111eb at 0x1800a73d7 plus the three claimed handler-local keys 0x77829e127fa85af3, 0xc41d54651b0ab792, 0xc522bbbd014b3887 at 0x1800a7412/0x1800a7420/0x1800a7430. Confirmed as a variant leaf with wider register save.

---

