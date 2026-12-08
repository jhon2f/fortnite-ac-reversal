# EAC — EVERY_FUNCTION_DOSSIER (deep semantic names per cluster)

Result of 27-agent workflow (1.96M tokens, 27min). Each slice covered a range of function clusters. Every finding has semantic name + prose + confidence + evidence + adversarial verification verdict.

---

## Slice: driver top-20 largest clusters

**20 cluster findings.** Verify coverage: 8 verified.

### Cluster #1 `0x14038f750` (3374 members) — VMP handler body — pop operand, write result, jmp next-handler (rbp) [high] [VERIFIED]

**What it does**: Each function in this cluster is one leaf VMP bytecode handler inside the virtualized region (0x14038d063 primary context). The body loads the next virtual-IP into rbp from the VM state at r12+0x1a0, reads the current operand slot at r12+0x190 (writing a scalar through the pointer there), zeros/updates the vector result slot at r12+0x198, and ends with `jmp rbp` to transfer to the next handler. With 3374 members (60.23% of the whole driver) this is the dominant VMP handler template; many are reached via the tail `call 0x14038d063` sequence visible at the end of each stub. No calls, no imports, no strings, no constants — pure VM state shuffling.

**Evidence**: At 0x14038f750: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp`. Tail at 0x14038f7b4 `call 0x14038d063` matches the known VMP primary context prologue anchor.

**Adversarial verdict**: `confirmed` — Capstone disassembly at 0x14038f750 reproduces every cited instruction byte-for-byte: mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp. Tail body at 0x14038f7b4 is `call 0x14038d063`, matching the known VMP p

**Corrected label**: VMP leaf handler: store-rbx-to-[rax], advance VIP to [r12+0x1a0], jmp rbp

---

### Cluster #2 `0x1403914b5` (618 members) — VMP handler with sub-dispatcher call pair (direct+indirect) [high] [VERIFIED]

**What it does**: These 618 handlers call two VMP machinery routines in sequence: a direct call to a sub-dispatcher inside the VMP region (e.g. 0x14038d3d8, 0x1403902ad), an indirect `call [rsp+8]` to the stack-stored next-handler, then jmp tail into the body of the virtualized function being emulated. The pattern is: realign stack with `mov rsp,r12; lea rsp,[rsp±0x1c0]`, store a handler index at [rsp+0x190] (values 0/1/2), re-enter the VMP dispatcher, finally tail-jmp into non-VMP code (e.g. 0x141053173). This is the invocation frame used when a VM instruction requires dispatching through more than one lower-level VMP primitive.

**Evidence**: 0x1403914b8 `call 0x14038d3d8`, 0x1403914c5 `call [rsp+8]`, 0x1403914dd `call 0x1403902ad`, then at 0x1403914ea `jmp 0x141053173`. Three code paths write 0/1/2 to [rsp+0x190] (handler selector).

**Adversarial verdict**: `confirmed` — Disassembly reproduces the described frame exactly: 0x1403914b8 call 0x14038d3d8 (VMP sub-dispatcher inside VMP region), 0x1403914c5 call [rsp+8] (indirect next-handler), 0x1403914d1 mov qword [rsp+0x190], 0 (selector), 0x1403914dd call 0x1403902ad, 0x1403914ea jmp 0x141053173 (tail into the emulate

**Corrected label**: VMP handler frame: sub-dispatcher + next-handler indirect + 3-way selector tail jmp

---

### Cluster #3 `0x1400193c1` (69 members) — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index) [high] [VERIFIED]

**What it does**: Each function in this cluster takes a key in rcx, derives an index and a payload through the MurmurHash3 fmix64 finalizer constant `0xff51afd7ed558ccd` plus additional pseudorandom 64-bit multipliers, then does a `lock cmpxchg dword ptr [rdx + rcx], esi` to atomically update one slot of a hash-table at a RIP-relative address (`rip+0x2ff831`). On failure it branches to a retry/rehash path. These are concurrent slot writers — 69 such adjacent helpers suggest a hash-index-sharded registry (one leaf-writer per slot class).

**Evidence**: 0x1400193ca `movabs rax, 0xff51afd7ed558ccd` (fmix64 constant); 0x1400193d7 `imul rdx,rax`; 0x1400193e9 `shr rdi,cl` + `xor rdi,rdx` (fmix shift-xor); 0x14001941c `lock cmpxchg dword ptr [rdx+rcx], esi` to a global table at rip+0x2ff831.

**Adversarial verdict**: `confirmed` — Byte disassembly shows the exact MurmurHash3 fmix64 constant 0xff51afd7ed558ccd at 0x1400193ca, followed by imul/shr/xor/imul producing the fmix-mangled index in rdi. The critical instruction 0x14001941c is `lock cmpxchg dword ptr [rdx + rcx], esi` with rdx loaded from `[rip+0x2ff831]` (global table

**Corrected label**: Hashed-slot concurrent registry writer (lock cmpxchg with fmix64-indexed offsets across 4 parallel tables)

---

### Cluster #4 `0x140220000` (66 members) — Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets) [high] [VERIFIED]

**What it does**: Each function is a ~2.7 KB inline-obfuscated body that performs 20+ indirect calls through rax/r8/r9/r10 after the usual `movabs K; imul rSEED; xor` arithmetic produces each target pointer. There are no direct calls — every callee is computed. These look like medium-complexity command/branch dispatchers where the switch table has been replaced by hash-recovered function pointers (common EAC anti-tamper obfuscation).

**Evidence**: 0x14022001e `movabs ...,0xff51afd7ed558ccd`; 24 indirect calls listed in deep JSON (`rax`/`r8`/`r9` targets); terminal `ret`; 86 movabs, 69 imul confirm heavy inline-obf.

**Adversarial verdict**: `confirmed` — Disassembly at 0x140220000 shows the canonical inline-obf arithmetic chain starting at 0x14022001e: movabs rax,0xff51afd7ed558ccd; imul rdx,rax; shr/xor fmix finalizer; xor r13,rsi. Multiple hashed indirect-call targets are computed: 0x14022011e `call rax` (target = load [rip+0xf8028] minus obfuscat

**Corrected label**: Inline-obf dispatcher (fmix-recovered indirect-call function-pointer resolution, no direct branches)

---

### Cluster #5 `0x1401894ed` (53 members) — Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper) [medium] [VERIFIED]

**What it does**: Each function pushes all 8 non-volatile GPRs (rbx/rsi/rdi/r12-r15/rbp), saves xmm6 on shadow space, writes zero to a single struct field (e.g. `mov qword ptr [rbp+0x1f8], 0`), restores xmm6, pops the 8 GPRs, and returns. No calls, no inline-obf, no constants. The 53 adjacent members presumably differ only in the struct offset being cleared — this is a family of auto-generated "zero one field" setter stubs, with heavy register preservation that suggests they were inlined during an outer obfuscation pass that disallowed scratch-register use.

**Evidence**: 0x1401894f2-0x1401894fd push rbp/r15/r14/r13/r12/rsi/rdi/rbx; 0x140189509 `movaps [rsp+0x50], xmm6`; 0x14018950e `mov qword ptr [rbp+0x1f8], 0`; 0x14018951a-0x14018952e symmetric restore; 0x14018952f `ret`. Deep JSON shows 0 calls, 0 constants, 25 insns.

**Adversarial verdict**: `confirmed` — Disassembly reproduces every cited instruction: push rbp/r15/r14/r13/r12/rsi/rdi/rbx at 0x1401894f2-0x1401894fd; sub rsp,0x68; movaps [rsp+0x50],xmm6 at 0x140189509; mov qword [rbp+0x1f8],0 at 0x14018950e; symmetric movaps/pop/ret at 0x14018951a-0x14018952f. The body stores the second parameter into

**Corrected label**: Templated struct-field clearing stub: zero qword at fixed offset off a struct pointer, with full non-volatile-reg save/restore

---

### Cluster #6 `0x1401226b2` (51 members) — Inline-obf mid-size fn with single r12-dispatched indirect call [high] [VERIFIED]

**What it does**: Each ~256 B inline-obf body performs the usual MurmurHash3-style arithmetic chain to compute a single callee pointer loaded into r12 and `call r12`, then returns. Registers r12-containing-callee is the standard EAC inline-obf idiom for 'hash-resolved indirect call'. No imports and no strings — the resolved target is another in-module obfuscated routine.

**Evidence**: 0x1401226c5 `movabs ...,0xff51afd7ed558ccd`; 3 additional pseudorandom 64-bit constants at 0x140122738/0x140122746/0x140122756; indirect call site 0x140122785 `call r12`; top mnem 15 mov + 6 xor + 5 imul + 4 movabs.

**Adversarial verdict**: `confirmed` — Disassembly shows the described fmix64 constant 0xff51afd7ed558ccd at 0x1401226c5 with imul rdx/shr/xor chain, plus three additional pseudorandom 64-bit constants at 0x140122738, 0x140122746, 0x140122756 (matching dossier fingerprint). The single indirect call `call r12` is at 0x140122785, where r12

**Corrected label**: Inline-obf hash-resolved indirect call (r12) inside a stride-0x200 iteration loop

---

### Cluster #7 `0x14038e2c1` (51 members) — VMP handler — 128-bit XMM operand move [high] [VERIFIED]

**What it does**: This cluster is the XMM/SSE variant of cluster #1: loads next-IP into rbp from VM state at r12+0x198, reads a 16-byte operand via `movups xmm1,[r12+0x160]`, writes it through the result pointer at [r12+0xf0], updates VM bookkeeping fields, and `jmp rbp`. These 51 handlers are the VMP's 128-bit SIMD move handlers.

**Evidence**: 0x14038e2d1 `movups xmm1,[r12+0x160]`; 0x14038e2da `movups [rax], xmm1`; 0x14038e2f0 `jmp rbp`; tail call to 0x14038d063 (known VMP primary context prologue) at 0x14038e31a.

**Adversarial verdict**: `confirmed` — Disassembly byte-for-byte reproduces the claim: 0x14038e2c1 mov rbp,[r12+0x198] (next-IP); 0x14038e2c9 mov rax,[r12+0xf0] (result pointer); 0x14038e2d1 movups xmm1,[r12+0x160] (16-byte operand load); 0x14038e2da movups [rax],xmm1 (16-byte store through result pointer); 0x14038e2dd-0x14038e2e8 zero [

**Corrected label**: VMP leaf handler: 128-bit xmm operand copy from VM slot [r12+0x160] to [[r12+0xf0]], jmp rbp

---

### Cluster #8 `0x140007d00` (36 members) — Non-VMP MSVC dispatcher stub with /GS cookie (table-adjacent family) [high] [UNCERTAIN]

**What it does**: This is a family of 36 regular (non-inline-obfuscated) MSVC functions sitting back-to-back at VAs 0x140001000-0x140007a80, each ~335 B. They use the standard MSVC prologue (8 NV pushes + sub rsp,0x38), load the /GS cookie from `[rip+0x31f465]`, xor it with rsp, store in local frame, perform 2–3 direct calls (including the /GS epilogue call to 0x14027bdd0 = __security_check_cookie), set an `ebp = 0x90005` status/tag constant, and branch on parameter nullness. callers_count=2 shows they are invoked from a dispatch table. The 0x90005 tag plus regular layout strongly indicates a family of **minor-function / IOCTL / filter-callback dispatch stubs** generated by a single templated source.

**Evidence**: 0x140007d1c `mov rax,[rip+0x31f465]` (__security_cookie global); 0x140007e37 `call 0x14027bdd0` (__security_check_cookie known anchor); 0x140007d4d `mov ebp, 0x90005` constant; 36 members at predictable 0x140 byte stride (0x140007300, ..0x140007a80, 0x140007c00-class).

**Adversarial verdict**: `uncertain` — The byte-level claims are confirmed: 0x140007d1c mov rax,[rip+0x31f465] (/GS cookie load); 0x140007d23 xor rax,rsp; 0x140007e37 call 0x14027bdd0 — verified independently as __security_check_cookie (cmp rcx,[rip+0xab3b1]; rol/ror rcx,0x10 pattern). The mov ebp,0x90005 at 0x140007d4d is present. The f

**Corrected label**: MSVC /GS record-list parser (validate size>=4, read count from sub-helper, loop per-record into a parser callee) — not an IOCTL dispatcher

---

### Cluster #9 `0x1400d92b5` (35 members) — Large inline-obf byte-stream parser / state machine (memset-init buffer) [high] 

**What it does**: Each function is a ~3.2 KB body dominated by compare/branch (56 cmp, 44 je, 38 jmp, 32 movzx) atop the standard inline-obf arithmetic. The single direct call is to `0x14027c200` (= `__memset` SSE intrinsic, verified by its `movabs r9,0x0101010101010101; imul rdx,r9; movq xmm0; movlhps` splat prologue) which pre-zeroes a local buffer; the remainder parses/consumes bytes with movzx-into-register and compares against literals, with no indirect calls. These are pure parsing state-machines — likely message/record decoders for the telemetry or configuration protocol.

**Evidence**: 0x1400d931f `call 0x14027c200` (verified __memset SSE intrinsic at that VA: 0x14027c206 `movabs r9,0x101010101010101`); hot constant 0xc0000000010101 at 0x1400d93c1 (NTSTATUS-like); top mnem mov=232 cmp=56 je=44 movzx=32 shows table-driven lexer.

---

### Cluster #10 `0x1401ee216` (30 members) — Inline-obf dispatcher — 6× r10-indirect callees, tail-jmp [high] 

**What it does**: Each ~2 KB body uses the inline-obf arithmetic to resolve 4–6 target pointers into r10 (and one into r8) and `call r10` on each, then tail-`jmp`s to a continuation. The uniform r10-staging indicates these use the EAC convention where resolved callees are always parked in r10 before invocation. Serves as a mid-tier routing node — hash-resolves and sequentially calls a handful of sub-handlers before transferring control.

**Evidence**: 6 indirect calls all through r10/r8 at 0x1401ee327/0x1401ee3e8/0x1401ee4a5/0x1401ee566/0x1401ee648/0x1401ee6bb; constants 0xff51afd7ed558ccd + four 64-bit random multipliers; 40 movabs + 38 imul; terminal `jmp`.

---

### Cluster #11 `0x1400d4122` (29 members) — Inline-obf mid fn — single r9-dispatched callee [high] 

**What it does**: A ~900 B inline-obf body that computes a single callee pointer through the MurmurHash3-style chain, parks it in r9, `call r9`, then returns. The 8 push + 8 pop sequence is the full non-volatile register save (so the callee may clobber all scratch regs). 29 copies suggest a per-callsite thunk cluster produced by the obfuscator.

**Evidence**: Single indirect call at 0x1400d4492 `call r9`; constant 0xff51afd7ed558ccd at 0x1400d4135; 29 movabs + 23 imul; prologue push×6; ret terminal.

---

### Cluster #12 `0x14013952b` (27 members) — Inline-obf mid fn — 2× r10-dispatched callees [high] 

**What it does**: A ~740 B inline-obf body that resolves two callees via the standard MurmurHash3 chain, places each in r10 and `call r10` sequentially, then returns. Essentially a two-step pipeline wrapper (resolve A → call A → resolve B → call B → return).

**Evidence**: Indirect calls at 0x1401395fe and 0x140139658 both `call r10`; 0xff51afd7ed558ccd at 0x140139543; 18 movabs + 15 imul; ret.

---

### Cluster #13 `0x140211a1c` (25 members) — Large inline-obf serializer — 4× memset + 20 indirect sub-processors [high] 

**What it does**: Each ~2.8 KB body makes 4 direct calls to 0x14027c200 (= __memset SSE) to zero local buffers and then performs 20 indirect calls through rax/r9/r10/r13/r8 to a chain of sub-formatters. Terminal ret. The repeated memset-then-fill pattern is the classic report/telemetry record builder: zero a struct, populate fields via resolved helpers, hand off. 25 such functions suggest 25 distinct record types being serialized.

**Evidence**: Four direct calls all to 0x14027c200 (memset intrinsic) at 0x140211a8a/0x140211b5d/0x140211d61/0x1402120f5; 20 indirect calls incl. `call qword ptr [r13]` at 0x140211e6b (vtable dispatch); 88 movabs + 78 xor + 75 imul.

---

### Cluster #14 `0x14023e1ff` (23 members) — Large inline-obf fn — 17 hash-dispatched helper calls (rax/r10/r8) [high] 

**What it does**: Each ~2 KB body contains no direct calls and 17 indirect calls — each target resolved by the MurmurHash3-style chain and placed in rax, r10 or r8. Plus heavy and/shr/sub arithmetic (22 and + 19 sub + 17 shr) suggesting bit-field masking before each sub-call. Looks like a manifest-style field collector that extracts packed bit-fields from an input structure and routes each to a hash-resolved handler.

**Evidence**: No direct calls; 17 indirect calls at 0x14023e2f1..0x14023e5a2 (rax×5, r10×3, r8+); constants 0xff51afd7ed558ccd + pseudorandom multipliers; 57 movabs + 51 xor + 41 imul; 22 and + 17 shr indicates bit-field work.

---

### Cluster #15 `0x1400c5f46` (23 members) — Inline-obf mid fn — 2× memset-init + 1 indirect sub-processor [high] 

**What it does**: Each ~800 B inline-obf body calls __memset (0x14027c200) twice to zero two local buffers/structs and then calls one indirect target via r10 to populate them, before returning. Essentially a scoped two-buffer prep-and-fill helper.

**Evidence**: Two direct calls to 0x14027c200 at 0x1400c5fcd and 0x1400c623f; one indirect `call r10` at 0x1400c6230; constant 0xff51afd7ed558ccd at 0x1400c5f6c; 16 movabs + 20 imul.

---

### Cluster #16 `0x14014c94c` (23 members) — Large inline-obf fn — memset-init + 8 multi-register indirect dispatch [high] 

**What it does**: Each ~1.6 KB body calls __memset (0x14027c200) once to clear a buffer, then performs 8 indirect calls through a mix of rax/r10/r8/rdx. Heavy and-mask + shr activity (25 and + 13 shr) indicates bit-packed input decomposition. Likely a field-dispatch helper that unpacks a structure header and invokes 8 per-field handlers.

**Evidence**: Single direct call 0x14014c9cf -> 0x14027c200; 8 indirect calls via rax/r10/r8/rdx at 0x14014caad..0x14014cf21; constant 0xff51afd7ed558ccd at 0x14014c965; 59 movabs + 40 xor + 36 imul + 25 and.

---

### Cluster #17 `0x1402053de` (22 members) — Inline-obf mid fn — memcpy wrapper + 2× r9-dispatched callees [high] 

**What it does**: Each ~540 B inline-obf body calls `0x14027bf40` (= __memmove_small / MSVC-CRT memcpy intrinsic, known anchor) once and performs two indirect calls via r9. Takes a src/dst pair, copies a buffer, then hash-resolves and invokes two per-buffer handlers. Common EAC pattern for post-copy processing (e.g. decrypt-then-dispatch).

**Evidence**: Direct call 0x1402055d2 -> 0x14027bf40 (confirmed __memmove_small anchor); 2 indirect `call r9` at 0x1402054f7 and 0x140205596; constant 0xff51afd7ed558ccd at 0x1402053f1.

---

### Cluster #18 `0x140238e22` (22 members) — Huge inline-obf dispatcher — memset + 20 hash-routed callees, tail-jmp [high] 

**What it does**: Each ~2.9 KB body begins with one __memset call to zero a working buffer, then performs 20 indirect calls via rax/r10 (each target hash-decoded), and tail-jmps to a continuation. 29 nops indicate deliberate code alignment/padding injected by the obfuscator. Very similar to cluster #13 but with tail-jmp exit rather than ret — likely a sibling family that passes control to a cleanup/return trampoline rather than returning itself.

**Evidence**: Direct call 0x14023940a -> 0x14027c200 (memset); 20 indirect calls at 0x14023942d..0x140239634 (rax×6+, r10×3+); 29 nop; constant 0xff51afd7ed558ccd at 0x140238e42; terminal `jmp`.

---

### Cluster #19 `0x1402173f8` (21 members) — Large inline-obf fn — memset + stack-vtable indirect dispatch (11×) [high] 

**What it does**: Each ~2.1 KB body uses __memset at 0x14027c200 once to zero a buffer, then does 11 indirect calls — several via `qword ptr [rsp + 0x58/0xc8/0xd0/0xb8]`, i.e. invoking function pointers loaded from a stack-resident table. That stack-vtable pattern suggests a struct-of-callbacks passed to the function, each slot invoked in turn after buffer prep.

**Evidence**: Direct call 0x140217969 -> 0x14027c200 (memset); indirect call-via-memory sites at 0x14021785a / 0x1402178eb / 0x14021793e / 0x140217955 (`call qword ptr [rsp + ...]`); constant 0xff51afd7ed558ccd at 0x14021740e.

---

### Cluster #20 `0x14022bf08` (20 members) — Massive inline-obf main dispatcher (9.4 KB, 90× rax-indirect callees) [high] 

**What it does**: The largest cluster by per-function size — each body is ~9.4 KB with 1674 instructions and performs 90 indirect calls, all via `call rax`, with each rax resolved via the inline-obf MurmurHash3 chain (238 movabs + 168 imul + 190 xor). Prologue is non-standard (push×4 + sub + lea) and the function tail-jmps rather than returns. 116 nops indicate alignment padding. This is almost certainly the driver's top-level command/message dispatcher — a single function that resolves and invokes ~90 handlers based on an input discriminator, used as the entry point into the inline-obfuscated service layer.

**Evidence**: 90 indirect calls all `call rax` at 0x14022d420..onwards (8-sample shown in dossier); 238 movabs instructions; 116 nops; terminal `jmp`; constant 0xff51afd7ed558ccd at 0x14022bf1e plus four additional 64-bit pseudorandom multipliers; 9422-byte function size — largest in the top-20.

---

## Slice: driver clusters 21-60

**40 cluster findings.** Verify coverage: 8 verified.

### Cluster #21 `0x1401d9c7d` (19 members) — Disk/MBR/partition device-identity fingerprint serializer [high] [VERIFIED]

**What it does**: A 6394-byte obfuscated serializer that converts raw physical-disk descriptors (MBR signature, partition offset, LUN, SCSI GUID, IP/MAC) into deterministic ASCII fingerprints via a bank of _snwprintf-like calls. Each format string is prefixed `W:` (write-token for the TLV emitter), covering disk-signature forms such as `W:MBR:%08x`, `W:Part:%u`, `W:CD:%u`, `W:%016llx-%016llx`, `W::lun=%llx`, `W:%u.%u.%u.%u` (IPv4) and `W:%02x:...` (MAC/GUID). The siblings replicate the same shape for other transports (volume, network adapter, USB VID/PID, SMART strings).

**Evidence**: Rep 0x1401d9c7d has 8 literal format strings at 0x14031d1XX with the W: prefix; 1275 ins, 20 indirect calls (per-field sub-serializers), murmur3-fmix constant 0xff51afd7ed558ccd confirms inline-obf wrapper

**Adversarial verdict**: `confirmed` — Capstone at 0x1401d9c7d confirms 8-reg push, sub rsp,0x388 then movabs 0xff51afd7ed558ccd inline-obf fmix. Deep JSON string_refs enumerates exactly the W:-prefixed device-identity format strings: W:CD:%u, W:%02x*8 (GUID), W:%u.%u.%u.%u (IPv4), W:%02x:%02x:%02x:%02x:%02x:%02x (MAC), W:%016llx-%016llx

**Corrected label**: Device-identity (MBR/partition/CD/LUN/IP/MAC/GUID) fingerprint serializer; downstream TLV routing inferred from W: tag prefix but not statically provable (both ends reachable only via VMP).

---

### Cluster #22 `0x1400a3e36` (16 members) — Buffer-zeroing scan-frame initializer [high] [UNCERTAIN]

**What it does**: A 292-byte helper that preserves all 8 non-volatile GPRs, allocates a 0x648 local scratch frame, fetches two caller work pointers, then calls a __memset intrinsic (0x14027c200) and a secondary zero-fill (0x14025c070) to prep two struct regions (0x1d0 and 0x2 bytes) before returning. Sibling VAs at 0x140004XXX/0x140006XXX (adjacent-address families) are drop-in copies of the same prologue+memset pattern used to initialize fixed-shape per-scan contexts.

**Evidence**: Disasm shows 8-reg push, sub rsp,0x648, two back-to-back memset-shape calls with imm r8d sizes (0x1d0, 2); 70 ins, 3 direct calls, 0 indirect, ret terminal

**Adversarial verdict**: `uncertain` — Prologue, 0x648 frame, and FIRST call are confirmed: `lea rcx,[rsp+0x50]; xor edx,edx; mov r8d,0x1d0; call 0x14027c200` is a true memset(ptr,0,0x1d0) — 0x14027c200's body is unambiguously a byte-broadcast bulk memset (movabs 0x0101010101010101, movq/movlhps, aligned movaps loop). HOWEVER the 'second

**Corrected label**: Context initializer: memset-zero a 0x1d0-byte scratch region, then call a struct-init helper (0x14025c070) that writes a 3-field {type, size=2, flag=0x378} descriptor and returns 0x100000; this is NOT a dual zero-fill.

---

### Cluster #23 `0x1400129f2` (15 members) — Object-field clear thunk (6-insn stack helper) [high] [REFUTED]

**What it does**: A tiny 20-byte thunk: spill rdx into [rsp+0x10], push rbp, compute rbp=rdx+0x30, zero the qword at [rbp-0x10] (i.e. caller object offset +0x20), pop rbp, ret. All 15 members live at 0x140012XXX in a tight address block, each clearing one fixed qword field of a shared struct — they are per-field object clear/release thunks referenced by vtables or RTTI-adjacent code.

**Evidence**: Rep disasm: mov [rsp+0x10],rdx; push rbp; lea rbp,[rdx+0x30]; mov qword[rbp-0x10],0; pop rbp; ret — exactly 6 ins, 20B. Adjacent VAs 0x140012a48/0x140012aed/... fit a vtable-thunk table

**Adversarial verdict**: `refuted` — Disassembly of ALL 15 cluster members (0x1400129f2, 0x140012a48, 0x140012aed, 0x140012b43, 0x140012be7, 0x140012e98, 0x140012f4a, 0x140012fb8, 0x14001302e, 0x14001309d, 0x14001310a, 0x140013176, 0x140013220, 0x140013284, 0x1400d28a1) shows every single thunk clears the SAME effective offset [rdx+0x2

**Corrected label**: Duplicated clone thunks that all zero the same qword field [rdx+0x20]; 15 copies emitted inline (two encoding variants with identical effect), likely VMP-adjacent trampoline duplication, NOT per-field distinct clear/release vtable thunks.

---

### Cluster #24 `0x14003c5af` (15 members) — Inline-obf arithmetic chain (large leaf) [high] [VERIFIED]

**What it does**: A 889-byte leaf of the pervasive inline-obf idiom: murmur3-fmix64 constant 0xff51afd7ed558ccd is multiplied against a seed, mixed with per-function unique 64-bit XOR keys (0x6f04d343c0829f53, etc.), and used to compute `[rip+T]-rax` pointer displacements. 238 ins dominated by imul/xor/shr, 2 indirect calls only. No IAT, no strings — it is pure VMP-obfuscated glue that resolves a small number of per-call pointers and dispatches to them.

**Evidence**: Hot consts include 0xff51afd7ed558ccd fmix and 4 unique 64-bit keys; mnemonic profile 75 mov / 29 xor / 24 imul matches canonical inline-obf arith chain

**Adversarial verdict**: `confirmed` — Disassembly confirms 8-reg push, sub rsp,0x78, immediate movabs 0xff51afd7ed558ccd fmix multiplier, then `imul rdx,rax; shr; xor` canonical fmix64 seed expansion. Constants list has 6 per-function unique 64-bit keys (0x6f04d343c0829f53, 0x6ef36c9f2ff77e05, 0xaff2afb5c2143520, 0x3a90f4770a545529, 0xe

**Corrected label**: Inline-obf arithmetic chain leaf (fmix64 + 5 unique per-function 64-bit keys) resolving two indirect call targets via decoded `[rip+T]-rax` displacements.

---

### Cluster #25 `0x14019e05c` (15 members) — Mid-size obf dispatcher with sub-calls [high] [REFUTED]

**What it does**: A 3679-byte function in the inline-obf family that performs its mixing (fmix + 4 unique 64-bit keys) and then branches to 4 direct + 6 indirect sub-targets. 689 ins with 17 internal jmps show it is a decision-tree dispatcher: a main hashed switch that routes to resolved callees. Siblings share identical prologue and mix shape but with different unique constants.

**Evidence**: 272 mov / 63 xor / 56 imul / 52 movabs; fmix constant present; 4 direct + 6 indirect calls, 17 jmp internal routing

**Adversarial verdict**: `refuted` — Explicit refute path: 'Refuted if the direct callees turn out to be unrelated helpers rather than per-case handler routines reached from a jump ladder.' Deep JSON direct_calls_out = [0x14027c200, 0x14027c200, 0x14027bf40, 0x14027bf40] — the four direct callees are TWO calls to 0x14027c200 (confirmed

**Corrected label**: Mid-size inline-obf worker that uses libc intrinsics (memset ×2, memmove ×2) for buffer prep and dispatches work via 6 indirect resolved targets; it is not a jump-ladder-dispatched case handler.

---

### Cluster #26 `0x14038d9e3` (15 members) — VMP context WRMSR intrinsic helper [high] [VERIFIED]

**What it does**: An 11-instruction, 67-byte stub inside the VMP region (0x14038dXXX+): loads rbp=[r12+0x1a4] (next-handler), ecx/edx/eax from the virtual CPU context at [r12+0x198/0x19c/0x1a0], executes `wrmsr`, zeros the result slot, then `jmp rbp` back into the VM dispatcher. Each sibling is a drop-in copy for a different MSR dispatch slot. R12 is the VMP virtual-CPU context block.

**Evidence**: Disasm at 0x14038da03 shows literal `wrmsr` with ecx/edx/eax sourced from [r12+0x198/19c/1a0] and `jmp rbp` tail — classic VMP intrinsic shape

**Adversarial verdict**: `confirmed` — Capstone at 0x14038d9e3: `mov rbp,[r12+0x1a4]; mov eax,[r12+0x198]; mov ecx,[r12+0x19c]; mov edx,[r12+0x1a0]; wrmsr; xor rbx,rbx; mov [r12+0x1a0],rbx; mov [r12+0x198],rax; jmp rbp`. Literal wrmsr opcode present, operand sources are the virtual-VCPU slots at [r12+0x198/19c/1a0], continuation pointer 

**Corrected label**: VMP wrmsr intrinsic: reads ECX/EDX/EAX from VCPU state slots [r12+0x198/19c/1a0], executes wrmsr, writes rax back to [r12+0x198] and zeros [r12+0x1a0], tail-jmps to next-handler pointer at [r12+0x1a4].

---

### Cluster #27 `0x14039a9df` (15 members) — VMP context CRx-read intrinsic helper [high] [VERIFIED]

**What it does**: A 52-byte, 9-instruction sibling family of cluster 26 that performs `mov rax, cr4` (or cr0/cr3 in siblings) inside the VMP VCPU, saves the result into the virtual context at [r12+0x1a0], zeros the error slot [r12+0x1a8], and `jmp rbp`. Companion fault-leg `mov rbx,1; jmp` sets the carry/error indicator. Each cluster member provides one CRx access for a different virtual instruction slot.

**Evidence**: Disasm at 0x14039a9e7 shows literal `mov rax, cr4` then writeback to R12+0x198/0x1a0 and `jmp rbp`, identical shape to the wrmsr helper of cluster 26

**Adversarial verdict**: `confirmed` — Capstone at 0x14039a9df: `mov rbp,[r12+0x198]; mov rax,cr4; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp`. Literal `mov rax, cr4` opcode (0F 20 E0) present — the captured register IS a control register, directly matching the claim. Writeback paths go to the sam

**Corrected label**: VMP cr4-read intrinsic: executes `mov rax, cr4`, writes result to VCPU slot [r12+0x198] and [r12+0x1a0], zeros fault indicator at [r12+0x1a8] (fault leg sets rbx=1), tail-jmps to continuation stored in [r12+0x198] at entry.

---

### Cluster #28 `0x14009762e` (13 members) — Pure inline-obf arithmetic leaf (no calls) [high] [VERIFIED]

**What it does**: A 1701-byte, 416-instruction obf chain that performs no calls at all: it mixes a seed through fmix and 4 unique 64-bit keys, repeatedly resolves `qword [rip+T]-rax` displacements, and returns a computed value. These are constant-folding/decoder helpers that produce resolved pointers or magic values consumed by callers — effectively per-site key-schedule generators.

**Evidence**: Zero direct/indirect calls; 157 mov / 49 xor / 35 imul / 20 movabs / 29 cmp / 13 shr with fmix constant

**Adversarial verdict**: `confirmed` — Deep JSON shows direct_calls_count=0 and indirect_calls_count=0 for 0x14009762e. Verified directly by disassembling the full 0x14009762e..0x140097cd3 range with capstone: 0 `call` instructions, 0 indirect `jmp`, 1 `ret`. Prologue 8-reg push + sub rsp,0xa8. Constants include the fmix multiplier 0xff5

**Corrected label**: Pure inline-obf arithmetic leaf (fmix64 + 19 unique 64-bit keys), zero calls or indirect branches; computes resolved values and returns — effective key-schedule / displacement generator.

---

### Cluster #29 `0x140026f10` (12 members) — Major scan/telemetry orchestrator [high] 

**What it does**: A 13503-byte, 2384-instruction mega-function with 33 direct and 97 indirect calls. It is the top-level orchestrator in a scan subsystem: it builds frame state, walks a long sequence of resolved helpers (likely enumeration of threads/modules/processes/devices), aggregates results, and routes them through the inline-obf resolver. 954 mov + 206 lea + 157 movabs indicate heavy struct marshalling.

**Evidence**: 130 call ins, 33 direct + 97 indirect; fmix constant + 4 unique keys; 206 lea (buffer prep) + 102 test (branching on resolved results)

---

### Cluster #30 `0x1400b641b` (11 members) — Inline-obf mid dispatcher (jmp-tail) [high] 

**What it does**: A 1717-byte obf function that performs 1 direct and 13 indirect calls and tail-jumps rather than returning. 91 mov + 57 movabs + 44 imul + 36 xor + 11 neg (pointer-negation idiom) show the canonical `neg rax` fingerprint used by the EAC obf resolver. It computes multiple resolved targets and chains them, ending in a tail trampoline.

**Evidence**: 11 `neg` instructions (pointer-negation marker of the inline-obf resolver), jmp terminal, fmix constant + 4 unique 64-bit keys

---

### Cluster #31 `0x140053b2e` (11 members) — Sequenced sub-routine ladder (9 direct calls) [high] 

**What it does**: A 350-byte, 102-instruction helper that saves 8 registers and invokes exactly 9 direct callees in sequence, reusing the inline-obf fmix mixer for in-between computations. This is a scripted multi-step pipeline — likely a scan-phase kickoff that chains init -> gather -> hash -> submit -> cleanup helpers.

**Evidence**: 9 direct, 0 indirect calls; 39 mov / 8 push / 8 pop canonical pipeline shape; 5 imul with fmix for intermixed obf steps

---

### Cluster #32 `0x14017b16f` (10 members) — Lock-OR interlocked bitfield updater (inline-obf) [high] 

**What it does**: A 386-byte, 85-instruction function distinctive for using 4 `lock or` instructions — it performs atomic bit-set operations on resolved pointers after running the fmix+XOR obf mixer to compute both value and address. This is an interlocked flags/accounting bitfield mutator used to mark state in shared maps.

**Evidence**: 4 `lock or` + 4 `or` + 4 `shr` + 13 imul with fmix constant — bit-manipulation shape atop the inline-obf resolver

---

### Cluster #33 `0x1400eaadf` (10 members) — Inline-obf leaf with tail-call [high] 

**What it does**: A 286-byte, 65-instruction obf leaf that prepares one resolved callee and tail-jumps to it. Nearly 1:1 ratio of movabs:imul:xor (11:9:9) is the signature of a minimal fmix pointer resolution followed by `jmp rax`. Siblings differ only in the unique 64-bit keys used.

**Evidence**: 1 indirect call + jmp terminal; fmix constant and 4 unique keys; 65-ins length matches a 2-step resolver

---

### Cluster #34 `0x14008bcf9` (10 members) — Inline-obf 2-step resolver + branch [high] 

**What it does**: A 315-byte sibling of the same resolver family as cluster 33 but with a conditional branch (3 je + 3 cmp) between two obf stages — it resolves a pointer, tests a sentinel (likely NULL or a magic token), and either proceeds to the second mix or exits. Standard inline-obf gatekeeper leaf.

**Evidence**: 13 xor / 12 mov / 11 movabs / 10 imul / 3 cmp / 3 je — gatekeeper shape; fmix + 4 unique keys

---

### Cluster #35 `0x14017feb3` (10 members) — Handle/table manipulator with 48-bit mask (0xFFFFFFFFFFFF) [high] 

**What it does**: A 224-byte, 54-instruction helper that masks a value with 0xFFFFFFFFFFFF (48-bit handle extraction), uses SSE scratch (`movaps`), and calls 2 direct + 2 indirect sub-helpers. The 48-bit mask + and/shr idiom is the classic pattern for stripping tag/type bits from a packed handle (e.g. an HANDLE with ownership-bits or a tagged pointer in an internal object table).

**Evidence**: Hot constant 0xffffffffffff + and/shr + movaps + 4 calls (2 direct 2 indirect); prologue mov -> push x3

---

### Cluster #36 `0x140275420` (10 members) — Bit-array locator helper (bit-offset -> byte+bit) [high] 

**What it does**: A 149-byte helper that computes a bit-array index: `and edx,7` isolates the bit-within-byte, `sar rax,3` converts the bit offset to a byte offset, and uses `cqo` for signed arithmetic. It then adjusts both a base pointer (rcx-rax) and a mask into a bitmap buffer. This is a bit-array get/set/scan helper rather than generic signed division. Called twice (2 direct, 0 indirect).

**Evidence**: Disasm: `mov eax,0x3f; sub rax,r14; cqo; and edx,7; add rax,rdx; sar rax,3; sub rcx,rax` — canonical bit-offset lowering sequence

---

### Cluster #37 `0x140180020` (10 members) — Inline-obf constant/pointer decoder (pure arithmetic) [high] 

**What it does**: A 446-byte, 120-instruction function with zero calls that chains fmix with 4 unique 64-bit keys. Disassembly shows it combines two inputs (rdx and r11 via `shl rdx,0x1c | or rdx,...`), runs them through the fmix round, multiplies by a per-function key, compares against another key, and branches. These are constant decoders that recover resolved pointers or lengths from obfuscated inputs.

**Evidence**: Zero calls; 37 mov / 15 imul / 15 shr / 15 xor / 11 movabs; fmix + 4 unique keys; `cmp r11,rsi; jbe` final bounds-check on decoded value

---

### Cluster #38 `0x140046024` (9 members) — SHA-256 compression round function [high] 

**What it does**: A 5717-byte, 1803-instruction function dominated by rol/add/xor/bswap (224 rol, 329 xor, 325 add, 16 bswap) — the arithmetic fingerprint of SHA-256's message schedule + compression. The 16 `bswap` ins match big-endian loads of a 16-word message block, and 224 rotates are consistent with SHA-256's two sigma functions per round across 64 rounds. The 9 sibling functions are likely SHA-256 variants wrapped by the obf resolver (K-constants hidden in imul-based lookups).

**Evidence**: mnemonic histogram 329 xor / 325 add / 224 rol / 16 bswap exactly matches a SHA-256 compression function — compare to known SHA-256 at 0x1401737ce

---

### Cluster #39 `0x14001cb3d` (9 members) — Two-key inline-obf resolver with indirect-jmp tail [high] 

**What it does**: A 321-byte, 67-instruction obf leaf that performs the canonical `imul fmix; shr 0x20/0x3c; xor; imul fmix` round followed by two independent key-mix steps with distinct 64-bit constants (0x5a7c5b38cc18fc00, 0x3517ee2a901ecbe0). Both results are used with `neg rax`+`qword [rip+T]` indexing to resolve two pointers; final jmp dispatches on one.

**Evidence**: Disasm: double rip-relative decode (`[rip+0x2fc165]` and `[rip+0x2fc151]`) after fmix mixing; 2 indirect calls + jmp tail

---

### Cluster #40 `0x14021e781` (9 members) — Multi-step obf resolver with 7 indirect calls [high] 

**What it does**: A 1882-byte, 442-instruction obf function that executes multiple fmix rounds interleaved with 7 indirect calls and 22 shr/71 xor operations — a chained indirect dispatcher that resolves and invokes a small sequence of targets, each pointer recovered from a distinct set of unique keys. Sibling functions reuse the chain shape with different keys and callee tables.

**Evidence**: 7 indirect calls + 0 direct; 139 mov / 71 xor / 53 imul / 25 movabs / 22 shr; fmix + 4 unique keys

---

### Cluster #41 `0x14022973b` (9 members) — Inline-obf leaf with 2 indirect calls and jmp tail [high] 

**What it does**: A 1785-byte, 361-instruction function in the obf-resolver family that performs its full fmix+key chain, invokes 2 indirect sub-targets, and tail-jumps. 127 mov / 38 xor / 34 movabs / 33 imul / 20 add / 15 cmp show it also does some light bounds-checking, so it is a validated resolver that confirms a condition before dispatching.

**Evidence**: 2 indirect calls, jmp terminal; 15 cmp + 20 add indicate bounds validation; fmix constant + 4 unique keys

---

### Cluster #42 `0x140213286` (9 members) — Large obf orchestrator with 40 total calls [high] 

**What it does**: A 5743-byte, 1040-instruction orchestrator with 11 direct + 29 indirect calls — comparable to cluster 29 but slightly smaller. Heavy on mov/xor/imul/movabs and uses the fmix+key chain for per-call pointer resolution. Serves as a scan-subsystem orchestrator: build state, iterate a long helper list (many resolved via obf), aggregate output.

**Evidence**: 40 total calls (11 direct + 29 indirect), 1040 ins, fmix + 4 unique keys, 19 nop (alignment pads around resolved call sites)

---

### Cluster #43 `0x1401c11dd` (9 members) — Obf dispatcher terminating in INT (bugcheck/trap) [high] 

**What it does**: A 1425-byte obf dispatcher that resolves many callees (14 indirect) and whose tail is an `int` instruction — a software trap used for bugcheck/KeBugCheckEx or deliberate abort when the obf resolver detects tampering (an inconsistent key or a decoded sentinel). Preloads 5 unique 64-bit constants at entry, matching a validation-heavy routine.

**Evidence**: Terminal `int` opcode; disasm shows 5 upfront movabs loads (0xedc684a2, 0xd0fcce91, 0xca17abd7, 0x90c86695, 0x34b14bc4); 14 indirect calls

---

### Cluster #44 `0x14006e62c` (9 members) — Obf bounds-checked branch leaf [high] 

**What it does**: A 770-byte, 188-instruction obf leaf heavy on cmp (14) + ja (8) — an inline-obf function that validates a decoded value lies in a range and branches to one of several resolved paths (2 indirect calls + jmp tail). Typical of per-element record walkers that fan out by type-tag.

**Evidence**: 14 cmp + 8 ja (unsigned above) — range-select branches; 2 indirect + jmp tail; fmix + 4 unique keys

---

### Cluster #45 `0x140121b16` (9 members) — Signed-byte-read obf leaf (movsx)  [medium] 

**What it does**: A 555-byte, 119-instruction obf leaf distinctive for 4 `movsx` ins — it loads signed bytes (likely from a decoded buffer) and runs them through the fmix+key chain. Combined with 2 indirect calls, it is a per-byte signed-extraction helper used when the decoded field is signed (tag, status code, or signed offset).

**Evidence**: 4 movsx + 8 add + 4 shr + 14 movabs + 20 imul; fmix + 4 unique keys; 2 indirect calls

---

### Cluster #46 `0x140241e96` (9 members) — SSE-assisted parallel mixer (movdqa/psrlq) [high] 

**What it does**: An 840-byte, 181-instruction function that saves xmm6/xmm7 non-volatile SSE registers, loads two caller 64-bit halves into r15 via `shl rdx,0x24 | or r15,rdx`, and performs an fmix mix with parallel SSE shifts (12 movdqa + 9 psrlq). Calls 4 direct + 1 indirect sub-mixers. It is a composite hash finalizer that uses SSE for 2x64-bit parallel bit-shift work atop the standard inline-obf chain.

**Evidence**: Disasm shows `movdqa xmmword[rsp+0x1a0], xmm7` + `movaps xmmword[rsp+0x190], xmm6` preservation and 9 psrlq; fmix const at 0x140241eca

---

### Cluster #47 `0x14039c37f` (9 members) — VMP context RDMSR intrinsic helper [high] 

**What it does**: A 67-byte, 11-instruction sibling of cluster 26 but for reads: loads ecx=[r12+0x198] (MSR selector), executes `rdmsr`, writes eax/edx back into the virtual VCPU state at [r12+0x198]/[r12+0x19c], zeros the error slot, then `jmp rbp` into the VMP dispatcher. 9 members cover one MSR-read dispatch slot each inside the VMP alt-context region.

**Evidence**: Disasm at 0x14039c38f shows literal `rdmsr` with ecx fetched from [r12+0x198] and `jmp rbp` tail; tail-after at 0x14039c3c2 jumps into 0x14038d18e (VMP common tail)

---

### Cluster #48 `0x14020065c` (8 members) — Mega obf orchestrator (largest in bucket) [high] 

**What it does**: A 15594-byte, 2760-instruction function with 16 direct + 115 indirect calls — the single largest orchestrator in this range. Uses the fmix chain, a 48-bit mask (0xffffffffffff) for tagged-handle extraction, and 115 je branches (one per decision point). Likely a high-level scan/collection subsystem coordinator that drives many sub-helpers through the obf resolver.

**Evidence**: 131 call total (16 direct + 115 indirect), 115 je branches, fmix + 0xffffffffffff handle mask, 1155 mov for heavy struct marshalling

---

### Cluster #49 `0x140248b50` (8 members) — CMPSW word-step iterator stub [high] 

**What it does**: A 19-byte, 10-instruction stub that saves rsi/rdi, loads source and destination pointers from [r8] and [r9], executes one `cmpsw` (compare word + auto-increment rsi/rdi), writes the updated pointers back, and returns. 8 members live at adjacent 0x140248XXX addresses and look like JIT-shipped single-step iterators used by the VMP decoder to advance paired 16-bit scan positions.

**Evidence**: Disasm shows literal `cmpsw word[rsi], word[rdi]` with pre/post pointer save-restore through [r8]/[r9]; 10 ins total, ret terminal; 8 adjacent VAs 0x140248B30-F90

---

### Cluster #50 `0x140003740` (7 members) — Early driver dispatch/init helper [medium] 

**What it does**: A 337-byte, 103-instruction helper in the low-address driver-init region (0x140002XXX-0x140004XXX) that saves 4 registers, uses test/jne to validate 6 parameters, and dispatches to 6 direct callees. 1 caller indicates it is a shared helper invoked once by the driver entry path. Likely a bootstrap router that fans out to initialization sub-routines (device create, filter register, callback register).

**Evidence**: VA in init range, 6 direct calls, 13 test + 6 jne (parameter validation pattern), 1 caller, no obf constants

---

### Cluster #51 `0x1400cd7ae` (7 members) — Obf helper with 6 direct + 2 indirect calls [high] 

**What it does**: A 1060-byte, 234-instruction function that mixes 6 direct callees with 2 indirect ones in an inline-obf wrapper (fmix + 4 unique 64-bit keys). 17 cmp + 15 movzx + 35 xor indicate byte-wise field extraction followed by validation and dispatch — a typed-record walker that uses obf-resolved helpers for some branches and plain calls for others.

**Evidence**: Mnemonic mix 39 mov / 35 xor / 31 imul / 24 movabs / 17 cmp / 15 movzx; fmix constant + 4 unique keys; 6 direct + 2 indirect calls

---

### Cluster #52 `0x1401ea788` (7 members) — Obf leaf with 1 direct + 1 indirect call and jmp tail [high] 

**What it does**: A 1607-byte, 337-instruction obf function that uses the fmix+key chain to resolve exactly one indirect target while calling one direct helper, and tail-jumps rather than returning. 126 mov + 19 add + 16 cmp + 11 je + 10 sub suggest a conditional dispatcher that chooses between two paths based on a decoded value.

**Evidence**: 1 direct + 1 indirect call, jmp terminal, fmix constant + 4 unique keys; 11 je + 16 cmp decision-tree shape

---

### Cluster #53 `0x140052ffd` (7 members) — Mid-size orchestrator (direct-call heavy) [high] 

**What it does**: A 2216-byte, 534-instruction orchestrator with 28 direct + 9 indirect calls and only moderate obf overhead (22 xor / 30 movabs). 241 mov + 34 lea + 30 cmp indicate it is a structured driver that walks a static call table rather than a fully obf-resolved one — likely a less-obfuscated staging orchestrator that marshals data between several named helpers before handing results to the resolver.

**Evidence**: 37 call ins (28 direct + 9 indirect), 241 mov + 34 lea show struct prep, fmix constant present but with fewer unique keys than pure-obf siblings

---

### Cluster #54 `0x1400538a5` (7 members) — Object-builder with 3 direct calls (jmp tail) [high] 

**What it does**: A 649-byte, 152-instruction helper distinctive for 20 lea + 20 movabs — it computes multiple rip-relative string/buffer addresses, assembles them into a struct, invokes 3 direct sub-helpers (init/append/finalize), and tail-jumps. Siblings follow the same shape. These are telemetry-record or message-builder helpers that lay out a composite object before forwarding it.

**Evidence**: 20 lea + 20 movabs (address/constant loads), 3 direct calls, jmp terminal; fmix + 4 unique keys

---

### Cluster #55 `0x14021d192` (7 members) — Tagged-handle hashed vtable dispatcher [high] 

**What it does**: A 93-byte, 31-instruction stub that computes a decoded 24-bit tag (`and ecx, 0xffffff`) and a 24-bit-shifted key (`shr r9, 0x18`) from caller-provided handle qwords, then loads a function pointer from [rbp+0x1c0] and `call rax`. It is a hashed-id dispatcher that selects a handler from a per-object function table using the decoded tag.

**Evidence**: Disasm at 0x14021d1bc: `xor r9, [rbp+0x268]; and ecx, 0xffffff; shr r9, 0x18; mov rax, [rbp+0x1c0]; call rax` — classic tagged-vtable lookup

---

### Cluster #56 `0x140007bc0` (6 members) — GS-cookie-protected driver dispatcher [high] 

**What it does**: A 307-byte, 101-instruction function that loads the __security_cookie, XORs it with rbp, stores the guard, aligns a stack buffer to 0x10 via `and rax, -0x10`, then calls 0x140249890 (a likely _alloca_probe / memset). 4 direct calls, callers=3. Used in low-address driver-init region as a dispatcher that prepares a protected scratch buffer before chaining init helpers.

**Evidence**: Disasm shows cookie-load (`mov rax,[rip+0x31f5a0]; xor rax,rbp`), stack-align (`lea rax,[r8+0xf]; and rax,-0x10`), and probe/memset call — canonical GS+alloca prologue

---

### Cluster #57 `0x140006500` (6 members) — GS-protected parameter validator (returns NT status) [high] 

**What it does**: A 251-byte, 77-instruction function in the low-address range that sets ebp=0x90005 (NT STATUS-style code), establishes a GS cookie guard (`mov rax,[rip+0x320c77]; xor rax,rsp`), validates parameters with test/je against rcx, rdx, rsi, and returns the preset status when any check fails. 6 members are a family of IOCTL/dispatch stubs that differ only in the exact status constant and check order.

**Evidence**: Disasm shows `mov ebp, 0x90005` (STATUS-like code), GS cookie setup; 7 test + 6 je parameter-validation branches, 3 direct calls

---

### Cluster #58 `0x1400bd958` (6 members) — Inline-obf leaf with 2 indirect calls (jmp tail) [high] 

**What it does**: A 616-byte, 136-instruction obf leaf that performs the full fmix+key chain and dispatches to 2 indirect targets, ending with a tail jmp. 25 mov / 21 movabs / 18 imul / 18 xor + 6 cmp show it is another compact resolver with minimal gating, structurally identical to clusters 33/41 but with distinct unique 64-bit keys.

**Evidence**: fmix + 4 unique keys (0xd68ab99c75ea9d8a, 0x63bf14594e0ff78a, etc.); 2 indirect calls, jmp terminal

---

### Cluster #59 `0x140101398` (6 members) — Large obf arithmetic chain with indirect-only calls [high] 

**What it does**: A 7106-byte, 1520-instruction obf function with 2 direct + 20 indirect calls — large but call-light compared to orchestrators. 471 mov / 289 xor / 203 imul / 94 movabs / 76 shr shows it is an arithmetic-heavy decoder that resolves many pointers via the inline-obf chain (fmix + 4 unique keys) and routes them. Fits the shape of a large record walker/mixer rather than a hub.

**Evidence**: 203 imul / 76 shr / 94 movabs with fmix constant; 20 indirect vs. 2 direct calls — indirect-heavy resolver pattern

---

### Cluster #60 `0x1400ab945` (6 members) — Short obf gating leaf (cmp/je heavy) [high] 

**What it does**: A 320-byte, 92-instruction obf leaf in the resolver family with a distinctly branchy shape: 8 cmp + 6 je + 5 test — a gating function that evaluates 6+ conditions on the decoded value before finally invoking at most 1 indirect target and returning. Siblings adjust the key set and condition count.

**Evidence**: 8 cmp + 6 je + 5 test + 5 shr + 9 xor / 8 imul / 4 movabs with fmix constant; 1 indirect call, ret terminal

---

## Slice: driver clusters 61-120

**60 cluster findings.** Verify coverage: 8 verified.

### Cluster #61 `0x14002e662` (6 members) — inline-obf memmove-fanout wrapper [high] [REFUTED]

**What it does**: Each function is a medium-weight obfuscated helper that computes several Murmur3-style scrambled offsets/sizes (imul by 0xff51afd7ed558ccd then shr/xor) and uses them to issue multiple inline __memmove_small calls into local/caller buffers; the jmp terminal hands control back through a VMP exit stub, so this is the 'serialize a handful of mixed-length fields' idiom emitted by the obfuscator.

**Evidence**: 3 direct calls to the __memmove_small intrinsic at 0x14027bf40, Murmur3 fmix64 avalanche constant 0xff51afd7ed558ccd in hot consts, 459 insns heavy on mov/xor/imul/movabs with jmp terminal

**Adversarial verdict**: `refuted` — Two independent problems destroy the 'memmove-fanout' label. (1) The claim tacitly assumes 0x14027c200 is a memcpy-adjacent primitive. Direct disassembly of 0x14027c200 shows it is MEMSET: `movabs r9,0x0101010101010101; imul rdx,r9; movq xmm0,rdx; movlhps xmm0,xmm0; movups [rcx],xmm0; ...` -- textbo

**Corrected label**: inline-obf mem-intrinsic fanout (memmove_small / memset / memcmp mix, not memmove-specific)

---

### Cluster #62 `0x1400ac77b` (6 members) — obf bulk byte-stream serializer [high] [REFUTED]

**What it does**: Each member builds a packed byte stream by alternating inline-obf arithmetic (K*imul*shr*xor chains using the fmix64 constant) with calls to the two byte-move intrinsics; the shape is characteristic of a TLV / telemetry record emitter that computes field lengths through obfuscated arithmetic and copies payload bytes into a caller-supplied buffer.

**Evidence**: 6 direct calls split between 0x14027bf40 (__memmove_small) and 0x14027c200 (second memcpy intrinsic), 503 insns, 72 movabs + 68 imul + 64 xor, ret terminal

**Adversarial verdict**: `refuted` — The finding's own refute path ('If 0x14027c200 turns out to be something other than a memcpy/memmove intrinsic...the byte-stream serializer framing would need to be downgraded') fires directly: 0x14027c200 is MEMSET, verified by capstone (byte-broadcast via imul by 0x0101010101010101 then movups of 

**Corrected label**: obf alloc-clear-copy-compare field builder (memmove_small + memset + memcmp mix)

---

### Cluster #63 `0x1401b0ddb` (6 members) — obf memcpy leaf wrapper [high] [REFUTED]

**What it does**: Thin obfuscated wrappers that compute one mangled length/pointer via a single imul/shr/xor chain and issue exactly one byte-move intrinsic call before returning; the indirect call appears to be a VMP-mediated tail into the next handler, so these are the 'copy-one-field' leaves of the serializer family.

**Evidence**: 478B / 106 insns, exactly 1 direct call to 0x14027c200 (memcpy intrinsic) and 1 indirect, fmix64 const 0xff51afd7ed558ccd present

**Adversarial verdict**: `refuted` — The REP is explicitly labelled 'memcpy leaf' with 'exactly 1 direct call to 0x14027c200 (memcpy intrinsic)', but 0x14027c200 is MEMSET (verified above). Deep JSON confirms rep 0x1401b0ddb has exactly one direct call and it targets 0x14027c200 -- so the rep is a memset leaf, not a memcpy leaf. Cluste

**Corrected label**: obf single-intrinsic leaf (predominantly memmove_small; rep itself is a memset leaf)

---

### Cluster #64 `0x1401e391c` (6 members) — obf dispatcher w/ intrinsic tail [high] [REFUTED]

**What it does**: Larger obfuscated dispatchers that fan out through many indirect calls (per-opcode / per-subcommand handlers) while still invoking the memcpy intrinsic a couple of times for structured copies; jmp terminal plus high indirect-call count is the fingerprint of a VMP-embedded switch over sub-handlers.

**Evidence**: 2236B, 2 direct calls to 0x14027c200, 14 indirect calls, jmp terminal, fmix64 const present

**Adversarial verdict**: `refuted` — Dispatcher framing survives: rep has 14 indirect calls and jmp terminal; larger members (0x1401e9b18, 0x1400842c4) have 13-15 indirects + jmp terminal; smaller tail members (0x1401e41d8) have 1 indirect + ret -- consistent with sub-handlers extracted from the same dispatch body. But the 'memcpy intr

**Corrected label**: obf fan-out dispatcher w/ memset buffer-init tail (not memcpy)

---

### Cluster #65 `0x140002080` (5 members) — driver early-boot init chain [high] [VERIFIED]

**What it does**: These are the plain-language init shims the driver executes before VMP hands control over: they test boolean flags, pop context off the stack, and tail-jmp into the next init step; the whole cluster forms a hand-written linear bring-up chain around the FltRegisterFilter site.

**Evidence**: VA range 0x140002080-0x140005060 is the driver's non-obfuscated early init region, 7 direct calls into neighbor init helpers (0x1400058e0, 0x1400055d0, 0x1400054a0), no fmix64 constants, pop/test prologue

**Adversarial verdict**: `confirmed` — All 5 members live in the 0x140001f00-0x140005060 window, well below the obf region. Per-member profile (deep JSON): zero fmix64 constants anywhere, zero indirect calls in every member, jmp terminal, direct tail-calls strictly into neighbour helpers (0x1400058e0, 0x1400055d0, 0x1400054a0, 0x14000601

**Corrected label**: driver early-init tail-chain (non-obfuscated bring-up)

---

### Cluster #66 `0x140002aa0` (5 members) — driver init helper w/ SSE ctx zero [high] [VERIFIED]

**What it does**: These helpers zero a block of adjacent 128-bit context slots with movups and then invoke the sibling early-init helpers to populate them; they are the 'allocate+clear+register' primitives for driver-global state structures that are consumed later by the registry callback and filter-manager handlers.

**Evidence**: movups x9 (zeroing/initialising 128-bit context slots), 5 direct calls into neighbor init helpers 0x140005550 / 0x140005440 / 0x140006100, no obfuscation constants

**Adversarial verdict**: `confirmed` — Direct disasm of 0x140002aa0 is unambiguous: `xorps xmm0,xmm0; movups [r14+0x80],xmm0; movups [r14+0x70],xmm0; movups [r14+0x60],xmm0; movups [r14+0x50],xmm0; movups [r14+0x40],xmm0; movups [r14+0x30],xmm0; movups [r14+0x20],xmm0; movups [r14+0x10],xmm0; movups [r14],xmm0` -- 9 consecutive SSE store

**Corrected label**: driver init helper: /GS-protected 144-byte SSE-zero + neighbour-register

---

### Cluster #67 `0x140173402` (5 members) — SHA-256 round / message-schedule helper [high] [VERIFIED]

**What it does**: Each member performs a vectorised SHA-256-style message-schedule expansion: movdqa loads of the 16-word window, psrlq/shuf lane shifts for sigma0/sigma1, inline xor/imul/add mixing, and then calls into the intrinsic to copy the expanded block into the state struct; placement adjacent to the confirmed SHA-256 symbol makes attribution strong.

**Evidence**: Representative sits immediately before known anchor 0x1401737ce (SHA-256 instance A). movdqa x19 and psrlq x7 on 128-bit lanes, 4 direct calls to the byte-move intrinsics

**Adversarial verdict**: `confirmed` — Stronger than the original claim -- this is not a 'message-schedule helper' emulating sigma0/sigma1 with psrlq, it uses actual Intel SHA extensions. Direct disasm of 0x140173402 shows 32 occurrences of `sha256rnds2` and 33 of `paddd`, plus 64 `movdqa`, 7 `psrlq`. sha256rnds2 is the SHA-NI SHA-256 ro

**Corrected label**: SHA-NI (SHA-256) hardware-accelerated compression core

---

### Cluster #68 `0x14002f71a` (5 members) — obf 2-way memcpy leaf [high] [REFUTED]

**What it does**: Short obfuscated leaves that compute two mangled length/pointer pairs through inline imul/shr/xor chains and issue two memmove intrinsic calls in sequence - the 'copy header then payload' idiom common throughout the telemetry builders.

**Evidence**: 398B/104 insns, 2 direct calls both to 0x14027bf40 (__memmove_small), fmix64 const 0xff51afd7ed558ccd, ret terminal

**Adversarial verdict**: `refuted` — The 'exactly 2 memmove_small calls = 2-way copy' pattern holds for only 1 of 6 members. Per-member deep JSON: 0x14002f71a (rep) = 2 memmove_small; 0x14002f8a8 = 7 memmove_small (not 2); 0x14002f5b2 = 1 memmove_small; 0x140067cc6 = 1 memmove_small; 0x1401ef386 = 1 memmove_small; 0x140104de8 = 1 memcm

**Corrected label**: obf memmove/memcmp micro-leaf (highly variable call count, not uniformly 2-way)

---

### Cluster #69 `0x1401404b9` (5 members) — obf dual-memcpy helper [high] 

**What it does**: Larger sibling of cluster 68 - computes two obfuscated (ptr,len) pairs and issues two memcpy intrinsic calls, but through the alternate intrinsic variant at 0x14027c200 (likely the aligned/wider path). Acts as the paired copy primitive used by medium-sized serializers.

**Evidence**: 622B/148 insns, 2 direct calls to 0x14027c200 (second memcpy intrinsic), fmix64 const present

---

### Cluster #70 `0x14006dbf8` (5 members) — obf indirect-only dispatcher [high] 

**What it does**: These are mid-weight obfuscated dispatch stubs whose five call sites are all indirect through hash-resolved pointers; combined with the jmp terminal they act as VMP-embedded command dispatchers that compute a target through imul/xor hashing (using 0x7FFFFFFFF as index mask) and jump to the resolved handler without ever using a static import.

**Evidence**: 1166B/269 insns, zero direct calls, 5 indirect calls, jmp terminal, fmix64 const, 7FFFFFFFF mask constant

---

### Cluster #71 `0x140139a08` (5 members) — obf large record serializer [high] 

**What it does**: Heavy obfuscated serializer that emits a whole record of many fields: each (len, data) pair is derived through an inline fmix64-style scramble and copied with the memcpy intrinsic; the 9 indirect calls look like per-field value-fetch callbacks. This is the top of the telemetry-builder family.

**Evidence**: 2978B/602 insns, 11 direct calls to 0x14027c200 memcpy intrinsic, 9 indirect, 97 xor + 68 imul + 65 movabs

---

### Cluster #72 `0x140161516` (5 members) — obf indirect-call leaf [high] 

**What it does**: Short obfuscated leaves whose only outgoing control flow is three indirect calls through hash-resolved pointers; they compute one or two scrambled parameters, invoke the resolved target, and return. These are the atomic 'call one virtualised sub-primitive' units of the obf toolkit.

**Evidence**: 389B/108 insns, 0 direct calls, 3 indirect calls, ret terminal, fmix64 const

---

### Cluster #73 `0x1402648c0` (5 members) — non-obf block-cipher / big-int core [medium] 

**What it does**: Non-obfuscated, numerically heavy routines that load pairs of 32/64-bit lanes via movd/movq, chain long add/cmp sequences and store back - the shape of a bignum multiply-add or block-cipher mixing core in the crypto blob; they sit next to the other non-obf crypto routines in the 0x14026xxxx..0x14027xxxx region.

**Evidence**: VA range 0x140263c40-0x140277e20 is the plaintext crypto region, 2567B/605 insns, 78 add + 40 cmp + 28 movd + 24 movq, NO fmix64 constant, 'mov,mov,mov,push' frameless prologue

---

### Cluster #74 `0x140004ed0` (4 members) — telemetry TLV orchestrator (msg class dispatch) [high] 

**What it does**: These are the plain-language telemetry dispatchers that sit around the confirmed TLV serializer: they test the message class code, pop the caller frame, and tail-jmp into one of ~11 per-class subbuilders in the 0x1400050xx-0x1400058xx region. This is the entry fan-out for the telemetry pipeline before VMP control hand-off.

**Evidence**: VA 0x140004ed0 is 32 bytes before the confirmed anchor 0x140004ef0 (telemetry TLV serializer msg 0x176); 11 direct calls to neighboring 0x14000xxx helpers including 0x1400058e0/0x1400055d0/0x1400054a0; jmp terminal; no obfuscation

---

### Cluster #75 `0x1400fa3f2` (4 members) — obf single-memmove leaf w/ stack frame [high] 

**What it does**: Variant of cluster 63 that reserves real stack space (sub rsp,imm) to stage a temporary buffer, performs one obfuscated size calculation, and invokes __memmove_small once to populate it before returning; the extra stack reserve distinguishes it from the frameless leaves.

**Evidence**: 453B/102 insns, 1 direct call to 0x14027bf40 (__memmove_small), push/push/push/sub prologue (adds stack space), fmix64 const

---

### Cluster #76 `0x1400f866b` (4 members) — obf stub w/ trap terminal [high] 

**What it does**: Very small obfuscated helpers whose last instruction is an int3/trap - they execute a brief imul/xor mixer, make a single indirect call (typically a status check), and fall into an int3. This is the VMP integrity-failure return pattern: when the check fails the whole handler runs off the end into int3.

**Evidence**: 186B/52 insns, terminal 'int' (int3/trap), 1 indirect call, fmix64 const

---

### Cluster #77 `0x14009c49e` (4 members) — obf bounds-checked serializer [medium] 

**What it does**: Obfuscated writer that validates each output offset against a cap using cmp/jae before performing one or more inline memmove calls; the heavy cmp/jae signature over the otherwise obf-shaped body says this is the 'bounds-guarded field append' variant of the serializer family.

**Evidence**: 1640B/439 insns, dominant cmp (44) + jae (22) + 1 direct call to __memmove_small, fmix64 const, ret terminal

---

### Cluster #78 `0x14009cb06` (4 members) — pure inline-obf mixer [high] 

**What it does**: Leaf obfuscated mixers with no outgoing calls at all - they ingest a seed (rcx), run several fmix64 scramble rounds (movabs K; imul rSEED; shr; xor), and return the mixed value. These are the 'hash this one scalar' units reused across constant resolution / id derivation sites.

**Evidence**: 303B/85 insns, 0 direct AND 0 indirect calls, fmix64 const 0xff51afd7ed558ccd, ret terminal

---

### Cluster #79 `0x1400510fc` (4 members) — obf hash-dispatch stub [high] 

**What it does**: Tiny stubs that prologue-load a Murmur3 constant into a register, mix a seed, use the result to index into a handler pointer table (indirect call), and jmp onward - the canonical 'hash a tag then jmp to resolved handler' micro-stub that the obf pass emits by the thousand.

**Evidence**: 251B/50 insns, push/sub/mov/movabs prologue, 1 indirect call, jmp terminal, fmix64 const

---

### Cluster #80 `0x1400ab809` (4 members) — obf conditional indirect-call leaf [high] 

**What it does**: Obfuscated leaves that guard their single indirect call with multiple je/test branches (the outer fmix64 scramble decides which test fires); the 2x occurrence of 0xff51afd7ed558ccd in the hot-constant list shows two mixer rounds, confirming this is a double-hashed condition wrapper around a per-tag callback.

**Evidence**: 316B/82 insns, 0 direct / 1 indirect, 7 je + 4 test, pop x10, fmix64 const twice in hot consts

---

### Cluster #81 `0x1400a2b1f` (4 members) — pure obf scalar mixer (medium) [high] 

**What it does**: Medium-sized self-contained obf mixers: they chain multiple imul*K / xor / add / cmp rounds without ever calling out, returning a scrambled 64-bit value. Larger sibling of cluster 78; these are used where a stronger multi-round hash of a seed is needed (e.g. generating per-record id).

**Evidence**: 550B/137 insns, 0 direct / 0 indirect, fmix64 const, add x8 + cmp x8 + xor x12

---

### Cluster #82 `0x14013a74e` (4 members) — obf large record emitter (memcpy-heavy) [high] 

**What it does**: Sibling of cluster 71 - very large obfuscated record builder: many inline-obf field-size computations followed by memcpy intrinsic calls, interleaved with per-field value-fetch callbacks (indirect calls). Variant that tail-jmps into a VMP exit rather than returning.

**Evidence**: 3071B/583 insns, 8 direct calls to 0x14027c200 (memcpy intrinsic), 11 indirect, fmix64 const, jmp terminal

---

### Cluster #83 `0x14010a94c` (4 members) — pure obf comparison/validator [high] 

**What it does**: No-call obf routines with a cmp-heavy spine - they hash an input via fmix64 and compare it against embedded 64-bit magic values to produce a boolean/code result. These are the 'is this tag/id a known value' verifiers used to gate handler selection.

**Evidence**: 338B/92 insns, 0 direct / 0 indirect, 8 cmp, 14 xor, fmix64 const, ret terminal

---

### Cluster #84 `0x140103e49` (4 members) — obf triple-memmove helper (shl-heavy) [high] 

**What it does**: Obfuscated copier that first packs several small fields into a scratch register bank via shl/or sequences, then flushes three memmove intrinsic calls in a row to emit the packed group; the jmp terminal continues to the next VMP handler. Looks like a small-table packer (bitfield -> bytes).

**Evidence**: 550B/140 insns, 3 direct calls to 0x14027bf40 (__memmove_small), shl x11 (bit-packing prepass), fmix64 const, jmp terminal

---

### Cluster #85 `0x1402738d0` (4 members) — 4x4 float matrix/vector math routine [high] 

**What it does**: Non-obfuscated single-precision FP routines: they take an integer in rcx, convert it to float, compute a chain of mulss/addss against rip-relative constants, and write the result back. The shape matches a 4x4 matrix-vector product or a polynomial evaluator used by the game-visible math layer (e.g. per-frame counters -> float).

**Evidence**: movaps x21 + addss x19 + mulss x17 + cvtsi2ss x4, no calls, sub/movss/xorps/movaps prologue, in plaintext 0x1402738xx region

---

### Cluster #86 `0x140002490` (3 members) — driver init table walker [high] 

**What it does**: Plain-language driver init helpers that walk a table of registration callbacks: they load each entry via lea, test for null, and tail-jmp into the sibling init callees; two of the four callees are repeated, so the walker handles paired 'register/unregister' entries.

**Evidence**: VA 0x140002490 is in the early-init region, 4 direct calls to neighbors 0x1400054f0 / 0x1400053a0 (called twice), jmp terminal, no fmix64 const, lea/push/test heavy

---

### Cluster #87 `0x140006f10` (3 members) — driver init wrapper w/ /GS cookie [high] 

**What it does**: Early-init wrappers that bracket a protected call with the MSVC /GS cookie primitive (0x14027bdd0): they prep a frame, call one or two init helpers, and tail-jmp through the /GS check. The /GS cookie call anchors these as non-obfuscated MSVC-emitted code (likely DriverEntry-adjacent paths).

**Evidence**: 3 direct calls including 0x14027bdd0 (confirmed __security_check_cookie) plus 0x1400039c0 and 0x140005440, jmp terminal, no obf

---

### Cluster #88 `0x14001f28f` (3 members) — pure obf scramble w/ byte decode [high] 

**What it does**: Large self-contained obf mixers that additionally do byte-level decode (movzx x9): they ingest a scrambled byte buffer, run multiple fmix64 passes, and tail-jmp into a VMP exit. The combination of movzx and heavy multiply/xor says this unpacks an encoded blob into a numeric result (likely a VMP-encoded immediate).

**Evidence**: 1045B/243 insns, 0 direct / 0 indirect, 42 xor + 37 imul + 22 movabs + 9 movzx, fmix64 const, jmp terminal

---

### Cluster #89 `0x14002d4b2` (3 members) — obf conditional dual-memmove copier [high] 

**What it does**: Medium obf copier: picks between two memmove paths based on a scrambled tag (two indirect calls likely feed status/length from callbacks), then emits two memmove intrinsic calls to write header+body into a destination buffer before tail-jmping onward.

**Evidence**: 771B/188 insns, 2 direct calls to 0x14027bf40 memmove, 2 indirect, fmix64 const, jmp terminal

---

### Cluster #90 `0x14003fa4f` (3 members) — obf mega-dispatcher (memcpy + 32 indirect) [high] 

**What it does**: Top-of-the-food-chain obf dispatcher: hashes incoming tags through two different Murmur-style constants and selects among 32 indirect handler slots, interleaved with occasional memcpy-intrinsic emits for inline parameter marshalling. Very similar in role to the primary VMP dispatcher but at a higher semantic level (sub-handler fan-out).

**Evidence**: 3613B/732 insns, 3 direct calls to 0x14027c200 memcpy, 32 indirect calls (!), hot consts include 0xcd50c1477a23612c and fmix64, jmp terminal

---

### Cluster #91 `0x1402149d8` (3 members) — obf tiny decode-and-callback leaf [high] 

**What it does**: Tiny leaves that compute a single mangled scalar through an imul/shr/xor pass and invoke one indirect callback with it; smaller cousins of cluster 79 without the jmp tail (ordinary ret).

**Evidence**: 188B/48 insns, push/sub/mov/mov prologue (frameless-ish), 1 indirect call, fmix64 const, ret terminal

---

### Cluster #92 `0x140052d16` (3 members) — obf scramble + single indirect, tail jmp [high] 

**What it does**: Sibling of cluster 79/91 - a short obf stub that mixes a seed, issues one indirect callback, and tail-jmps through a VMP continuation. Combined these clusters (72/79/91/92/117) are the 'one-indirect obf stub' family that appears tens of thousands of times in VMP output.

**Evidence**: 331B/86 insns, 0 direct / 1 indirect, fmix64 const, jmp terminal

---

### Cluster #93 `0x1400612ec` (3 members) — stack adjust / forwarder stub [high] 

**What it does**: Trivially small thunks that create a tiny stack frame, lea a struct pointer, and return - they look like load-effective-address shims used to compute a derived pointer from an argument and hand it back (likely '&this->field' accessors).

**Evidence**: 31B/8 insns, one mov + push + sub + lea + add + pop + ret, no calls, no obf

---

### Cluster #94 `0x1401e3388` (3 members) — obf single-memcpy w/ branching [high] 

**What it does**: Branches on a scrambled tag, optionally invokes two indirect callbacks to assemble (len,ptr), then emits a single memcpy intrinsic before tail-jmping onward. The 'copy one conditional field' variant of the serializer family.

**Evidence**: 537B/135 insns, 1 direct call to 0x14027c200, 2 indirect, 6 je + 6 cmp, fmix64 const, jmp terminal

---

### Cluster #95 `0x140066e22` (3 members) — obf internal-helper caller [medium] 

**What it does**: Thin obf wrappers whose single direct call is to a non-intrinsic interior function (0x14014ff6f), not a byte-move; so these wrap some obfuscated internal utility (likely another small mixer or cryptographic step) rather than a copy. Role is 'invoke this specific internal helper after scrambling args'.

**Evidence**: 260B/62 insns, 1 direct call to 0x14014ff6f (interior address, non-intrinsic), 1 indirect, fmix64 const, ret terminal

---

### Cluster #96 `0x1400676bd` (3 members) — obf memcpy+memmove pair wrapper [high] 

**What it does**: Short wrappers that invoke both byte-move intrinsic variants once each - likely copying one aligned region via the wider intrinsic and one trailing fragment via the small intrinsic. 'Head+tail copy' primitive.

**Evidence**: 247B/68 insns, 2 direct calls split across BOTH 0x14027c200 and 0x14027bf40 (both byte-move intrinsics), fmix64 const, ret terminal

---

### Cluster #97 `0x14006b1a6` (3 members) — obf single-indirect decoder (framed) [high] 

**What it does**: Framed tiny leaves: allocate a few qwords of scratch stack, load a fmix64 constant via movabs, scramble an input, call one indirect target, return. Variant of the one-indirect-stub family with an extra scratch slot.

**Evidence**: 195B/41 insns, push/sub/mov/movabs prologue, 1 indirect call, fmix64 const, ret terminal

---

### Cluster #98 `0x140150062` (3 members) — obf 64x64->128 multiplier mixer [high] 

**What it does**: No-call mixers that use the x86 MUL instruction to perform a 64x64->128 widening multiply then fold both halves into the result (similar to wyhash/xxhash finalizer). Distinct from the imul-only clusters because they use the full-product form - likely the slower but higher-avalanche hash finalizer variant.

**Evidence**: 227B/58 insns, 0 calls, 'mul' x2 instruction (64x64 full-product), fmix64 const, ret terminal

---

### Cluster #99 `0x1400fffd5` (3 members) — obf top-level record orchestrator [high] 

**What it does**: Sibling of cluster 104 - very high-fanout record builder. 26 memmove calls arranged in sequence say this emits a single large packed record composed of many small fixed-size fields; the 9 indirect calls fetch dynamic values for those fields. One of the 'build the big telemetry message' entry points.

**Evidence**: 2191B/527 insns, 26 direct calls (all to 0x14027bf40 memmove in sampled), 9 indirect, 'orchestrator' tag

---

### Cluster #100 `0x140212529` (3 members) — obf tiny branch-decoder [high] 

**What it does**: Short branch-heavy leaves that hash an input, cmp it against several embedded magic values, and call one indirect target when a match is found; otherwise fall-through to ret. Micro-dispatcher for a handful (2-3) of tag values.

**Evidence**: 202B/52 insns, push/sub/mov/movabs prologue, 0 direct / 1 indirect, 5 cmp + 3 jne + 3 je, fmix64 const

---

### Cluster #101 `0x1400c7788` (3 members) — obf mega state-machine (14 KiB) [high] 

**What it does**: Massive obfuscated state machines - 14 KiB, 3300 insns - that fan out through 36 indirect handler slots with inline memmove emits and interior calls. Fits the 'protocol state machine' profile: likely the main protocol/message loop for the EAC-EOS driver-to-service channel, with each state being a per-opcode indirect call.

**Evidence**: 14753B/3306 insns (largest in this range), 11 direct calls (including 0x14027bf40 memmove and 0x1402481e0 interior fn), 36 indirect, hot fmix64 const

---

### Cluster #102 `0x14016a2c3` (3 members) — obf fatal-path logger (W:\EasyAntiCheat_EOS\ fmt) [high] 

**What it does**: Huge obfuscated routines carrying the EAC-EOS build-path string 'W:\EasyAntiCheat_EOS\' - the hallmark of an assertion / fatal-path logger that captures __FILE__-style context. Each member formats a diagnostic record carrying the originating source path and tail-dispatches it through many indirect callbacks (log sink, telemetry sink, crash dump).

**Evidence**: 4893B/903 insns, 13 direct + 34 indirect, string ref 0x14031d47e -> 'W:\EasyAntiCheat_EOS\' (build path), fmix64 const

---

### Cluster #103 `0x1401be860` (3 members) — minimal frame-adjust thunk [high] 

**What it does**: Trivial thunks that reserve a tiny stack frame, lea a pointer out of an argument, and return - basically '&arg[N]' accessors or cdecl-to-fastcall shims. Cousins of cluster 93.

**Evidence**: 33B/10 insns, mov/push/push/sub/lea/add/pop/ret pattern, no calls, no obf

---

### Cluster #104 `0x140100b07` (3 members) — obf top-level record orchestrator (sibling of C99) [high] 

**What it does**: Virtual twin of cluster 99 - same 26-direct / 9-indirect shape at an adjacent VA (0x140100b07 vs 0x1400fffd5). Together they form a pair of large record builders, likely emitting two related but differently-shaped telemetry blobs (probably request vs response, or two message classes that share the same TLV header).

**Evidence**: 2192B/530 insns, 26 direct calls (all to 0x14027bf40 in sampled), 9 indirect, tagged 'orchestrator'

---

### Cluster #105 `0x1401a367d` (3 members) — obf large parser (movzx/cmp heavy) [high] 

**What it does**: Large obfuscated byte-level parsers: they walk an input buffer with movzx, chain many cmp/je comparisons against fmix64-scrambled magic bytes, and build a status word masked against 0xC0000000010101 (NT STATUS layout). Reads like an obf'd DER/TLV/registry-blob parser that emits NTSTATUS results.

**Evidence**: 3187B/831 insns, 1 direct / 0 indirect, 62 cmp + 48 je + 32 movzx + 40 jmp + 28 or, fmix64 const, hot const 0xc0000000010101 (NT STATUS mask), jmp terminal

---

### Cluster #106 `0x140262760` (3 members) — non-obf format/stream routine (3-arg home-saved) [medium] 

**What it does**: Non-obfuscated public routines in the crypto/util region that take 3 arguments (home-saved in the shadow space), allocate a sizable frame (sub rsp,0x88), and chain many direct helper calls plus one memmove - fits 'format a structured output into a caller-supplied buffer' (printf-like or ASN.1 encoder).

**Evidence**: VA 0x14026xxxx (plaintext region), 1490B/351 insns, 16 direct calls including 0x14027bf40 (memmove), 0x140260ae0 and 0x1402611b0 (interior helpers), 'mov qword ptr [rsp+8..24]' home-saves of rcx/rdx/r8 (3-arg public fn), mov/mov/mov/push prologue

---

### Cluster #107 `0x14038ed52` (3 members) — VMP handler - atomic compare-exchange emulator [high] 

**What it does**: Each member is a VMP virtual-op handler implementing atomic compare-exchange: it fetches the three operands (ptr, expected, desired) from the VM context block through r12, performs the real 'lock cmpxchg' on the host memory location, writes the resulting EFLAGS back into the VM flags slot, and continues through 'jmp rbp' into the next dispatch. Classic VMP primitive for virtualising cmpxchg.

**Evidence**: Disasm confirms: loads VM-op fields from r12 context (r12+0x1a4 next-handler, r12+0xf0 state, r12+0x198..0x1a0 operands), issues 'lock cmpxchg [rcx], ebx', captures EFLAGS via pushfq/pop rdi back into r12+0x1a0, then jmp rbp into the next VMP handler

---

### Cluster #108 `0x140443fb2` (3 members) — VMP handler - XSETBV emulator [high] 

**What it does**: VMP handlers that virtualise the privileged XSETBV instruction (write to XCR0 / XSAVE control). They pull ECX (XCR selector), EAX, EDX from the VM context, execute the real xsetbv on the CPU, and continue. Only three such handlers exist because the instruction has a narrow operand shape. This confirms the VM protects XSAVE-state-manipulation code paths.

**Evidence**: Disasm confirms: r12-context load (r12+0x1a4 next-handler, r12+0x198/0x19c/0x1a0 for ECX/EAX/EDX), executes 'xsetbv', then jmp rbp into next handler - same r12-dispatch pattern as cluster 107

---

### Cluster #109 `0x140003d80` (2 members) — driver init table dispatcher [high] 

**What it does**: Non-obfuscated driver init dispatchers that run a sequence of 9 init callees, test each return value, and branch to failure cleanup on nonzero. The pattern (lea/test/call/jne) is the plain MSVC 'walk an init table and bail on first failure' idiom used by DriverEntry-side bring-up.

**Evidence**: VA in early-init region, 9 direct calls to neighbor init helpers (0x14027c200, 0x1400054f0, 0x140005440), no obf, 17 test + 9 jne + 10 xor

---

### Cluster #110 `0x140004550` (2 members) — driver init small wrapper [high] 

**What it does**: Short non-obfuscated driver bring-up wrappers that sequence three sub-steps of init with error returns in between (push/push for register save, sub rsp for shadow space, then three calls with test checks). Clearly hand-written MSVC code around DriverEntry.

**Evidence**: 183B/43 insns, push/push/sub/mov prologue, 3 direct calls to 0x140004300 / 0x140005880 / 0x140004450 (all early-init helpers), no obf, test-based branching

---

### Cluster #111 `0x140008640` (2 members) — big-endian 32-bit word loader / hash state init [high] 

**What it does**: Non-obfuscated routines that load an 8-field hash-context struct from rcx (rdi after save) and then repeatedly build 32-bit big-endian words from 4 consecutive bytes via movzx/shl 24/16/8/or (classic 'load big-endian u32 from message block'). Fingerprint matches the SHA family message-schedule byte-ingest step.

**Evidence**: 570B/164 insns, 39 movzx + 39 mov + 19 add + 15 shl + 15 or (byte-wise pack into u32 via shl+or), no calls, no obf; disasm confirms 7 qword struct loads from rdi (hash context)

---

### Cluster #112 `0x140008d20` (2 members) — BMI2 bit-manipulation / SHA sigma [high] 

**What it does**: Non-obfuscated routines heavy on BMI2 shrx (variable right shift) interleaved with movzx/and - exactly the shape of a ROTR-based sigma function (sigma0/sigma1 of SHA-256) implemented with shrx for parallel rotation. Sits next to the byte-loader cluster 111 and the heavier sibling cluster 113, together forming the SHA-like crypto block.

**Evidence**: 732B/216 insns, 15 shrx + 15 nop + 24 sub + 21 shr + 18 movzx + 18 and, no calls, no obf; shrx is a BMI2 variable-count shift

---

### Cluster #113 `0x140009860` (2 members) — BMI2 hash round (shrx/andn-heavy, SHA-ish) [high] 

**What it does**: Larger sibling of cluster 112: BMI2 andn (x & ~y) and shrx chains over 32/64-bit lanes with 0x8000000000000000 as a probe mask. The andn pattern is a direct implementation of Ch/Maj functions in SHA-256 (Ch = (e & f) ^ (~e & g) expressed with andn), and the mask constant is the ECC/bignum high-bit test. Strong fit for a SHA-256 round or P-256 big-int helper.

**Evidence**: 1401B/396 insns, 42 shr + 42 movzx + 30 shrx + 30 andn + 20 add, hot constant 0x8000000000000000 (MSB bit mask / bignum sign bit)

---

### Cluster #114 `0x14000a820` (2 members) — BMI2 bignum/ECC field op (shrx/bzhi) [high] 

**What it does**: Non-obfuscated bignum arithmetic kernels: they index a state struct at r10+/-0x70 range (multi-limb big-integer), load 8-qword-wide limbs, and do BMI2 bzhi (zero-high-bits) + shrx (variable rotate) to perform modular reduction. Strong signature of a P-256 (or similar) field subtract/reduce step for ECDSA.

**Evidence**: 628B/175 insns, 22 shr + 20 add + 14 shrx + 10 bzhi, 0x8000000000000000 mask constant, disasm confirms 'r10 = rcx+0x70; r14 = *(r10-0x60); rax = r14 - rdi' - subtraction over 8-qword-spaced state

---

### Cluster #115 `0x14008091f` (2 members) — RDMSR probe w/ inline-obf result mix [high] 

**What it does**: Anti-cheat CPU-state probes: they invoke RDMSR (privileged Model-Specific Register read) twice, then run a fmix64-style Murmur3 mixer on the MSR result (imul by the 0xff51afd7ed558ccd avalanche K then reduce and XOR against a 32-bit magic 0x557798DA). The result is a hashed fingerprint of CPU state used to detect virtualization / hypervisor presence (specific MSRs picked would reveal which).

**Evidence**: Disasm confirms: push rbp / sub rsp,0x20 / movabs r8,0xff51afd7ed558ccd / 'imul r9,r8; shr; xor; imul; xor' chain / 'imul eax,edx,0xd9197dfc; xor eax,0x557798da' / and rdmsr x2 in mnemonic histogram

---

### Cluster #116 `0x14000fcd2` (2 members) — obf serializer w/ triple intrinsic set [high] 

**What it does**: Medium obf serializer that uniquely uses three byte-move intrinsics (the small/large memmove plus a third variant at 0x14027be40 - presumably memset or aligned memcpy). The extra non-fmix64 constants suggest it also computes a non-standard hash (second K used as a secondary mixer), so this family serializes records whose field IDs are double-hashed before emission.

**Evidence**: 782B/189 insns, 6 direct calls hitting 0x14027c200, 0x14027be40 (third byte-move intrinsic) AND 0x14027bf40 variants, fmix64 const + extra consts 0xba043e2e0f619b90 / 0x92953dd2a0ea5e6, ret terminal

---

### Cluster #117 `0x14002f08e` (2 members) — obf indirect-call leaf (pop-heavy) [high] 

**What it does**: Obf leaves that preserve 8 callee-saved regs (push x8 / pop x16 - restore pattern), hash a tag through fmix64, and invoke four indirect callbacks (likely the four 'validate/fetch/write/commit' phases of a per-tag operation). Larger relative of cluster 72.

**Evidence**: 481B/120 insns, 0 direct / 4 indirect, 16 pop (large register restore), fmix64 const, ret terminal

---

### Cluster #118 `0x14003d76f` (2 members) — obf large handler w/ int3 trap tail [high] 

**What it does**: Large obfuscated handlers that run a long inline mixer chain, dispatch through 7 indirect callbacks, and if they reach the end of the function unexpectedly fall into int3. The int3 tail is the VMP 'unreachable - integrity violation' sentinel; cluster 118 is the big-body variant of cluster 76.

**Evidence**: 2115B/465 insns, 0 direct / 7 indirect, 56 movabs + 54 xor + 50 imul (dense obf), terminal 'int' (int3), fmix64 const + unique const 0x722900f48251e4c0

---

### Cluster #119 `0x14004b82e` (2 members) — obf mega-handler w/ int3 trap tail [high] 

**What it does**: Largest 'trap-tail' obfuscated routines: dense inline mixer over 800+ instructions, 15 indirect sub-handlers, two direct calls into the data-adjacent region (0x14025xxxx - likely rdata string/struct refs) and one memcpy call; falls into int3 at the end as the VMP integrity sentinel. Forms the heavy twin of cluster 118.

**Evidence**: 4154B/844 insns (second largest in range), 4 direct + 15 indirect, 0x14027c200 in sampled calls, string-like interior addrs (0x14025c0c0 / 0x14025f87c in data section), terminal 'int', fmix64 const + unique 0xaadba254931fb033

---

### Cluster #120 `0x14018c520` (2 members) — large non-obf XMM/register-save prologue stub [high] 

**What it does**: Non-obfuscated framing stubs: they home an rdx argument to [rsp+0x10], push 8 callee-saved GPRs, allocate 0x48 of stack, and xorps/movaps-zero a 0x40-byte region at rbp+0x20. This is the setup header of a larger C function that initialises a local struct before falling through - the extracted entry may be the prologue broken out as its own function by the lifter, or genuinely a reusable init helper.

**Evidence**: 82B/30 insns, movaps x7 of xmm0 (zeroing) into [rbp+0x20..0x50] along with push x8 of callee-save GPRs, sub rsp,0x48, no calls, ret terminal

---

## Slice: driver clusters 121-200

**80 cluster findings.** Verify coverage: 8 verified.

### Cluster #121 `0x14006718f` (2 members) — VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail) [high] [VERIFIED]

**What it does**: Pair of inline-obf leaf helpers that take a parameter-tuple in registers, mix it through the EAC obfuscator's standard `movabs K;imul rSEED;shr rX,imm;xor rDST,rX` chain (seed = fmix64 constant 0xff51afd7ed558ccd), then perform exactly one indirect call via a scrambled function-pointer and return. They are protection trampolines - cover for a real call target decoded at runtime from the mixed value.

**Evidence**: size 206B, 55 ins; prl push/push/sub/mov/movabs/mov; top mnem shr+xor+imul+movabs; hot const 0xff51afd7ed558ccd (MurmurHash3 fmix64 multiplier) + 0x85819f0639bcd922/0xc06cb06deca7bda7; dc=0 ic=1 strs=0 iat=0; VAs {0x14006718f,0x140234410}

**Adversarial verdict**: `confirmed` — Full disasm confirms fmix64 obf mixer with exactly one indirect call. Body: `movabs r11, 0xff51afd7ed558ccd; imul r10,r11; shr/xor` mixing of rcx/r8/rdx, then resolve callee via `mov r10,[rip+0x2ad69a]; sub r10,r11; call r10` at 0x140067249, `test rax,rax; setne al; ret`. Zero direct calls, zero str

**Corrected label**: VMP inline-obf scalar mixer leaf, indirect-call then ret (not tail)

---

### Cluster #122 `0x14006725d` (2 members) — VMP inline-obf arithmetic chain (no-call pure-fmix64 scrambler) [high] [REFUTED]

**What it does**: Zero-call pure-arithmetic scramblers. Each runs a short chain of movabs/imul/add/xor/shr on 1-2 input regs using the fmix64 multiplier plus two per-site literals, branches on an intermediate equality, and returns the finalized integer. These are per-call-site opcode/constant decoders used inline by the obfuscator to reconstruct a cleartext value right before it is consumed.

**Evidence**: 180B, 50 ins; prl push/push/mov/test/je/mov; mnem xor:8 mov:7 imul:4 add:4 movabs:3 shr:3; hot consts {0xff51afd7ed558ccd,0x16cb25eac92a24b2,0x4a74564646757415}; dc=0 ic=0 iat=0 strs=0 term=ret; VAs {0x14006725d,0x1400d105c}

**Adversarial verdict**: `refuted` — The function is NOT a one-site inline cleartext decoder. The body at 0x1400672d0..0x14006730a is a two-level nested loop scanning memory: `cmp word ptr [rax], 0; movzx esi, word ptr [rdx]; xor si, word ptr [rax + r11]; test si, cx; jne ...; add r9, r8; add rax, 2; cmp r9, r10; jne 0x1400672d0`. It w

**Corrected label**: VMP inline-obf UTF-16 masked-compare scan loop (wchar table lookup)

---

### Cluster #123 `0x1400685c6` (2 members) — VMP inline-obf helper w/ single indirect dispatch [high] [VERIFIED]

**What it does**: Clone of #121 topology - inline fmix64 mixer that resolves a function pointer in a register, performs one `call rX`, then returns. Serves as an indirection shim so the real callee is never a plain import and only observable at runtime after the mix.

**Evidence**: 218B, 57 ins; prl push/sub/mov/mov/movabs/mov; mov:14 xor:7 imul:6 shr:4; consts {0xff51afd7ed558ccd,0x12225a1d9db265e1,0x7e568a7181aeaadb,0xead0544fb592866e}; dc=0 ic=1 strs=0 iat=0

**Adversarial verdict**: `confirmed` — Clone of #121 topology confirmed. Prologue `push rsi; sub rsp,0x30; movabs rdx, 0xff51afd7ed558ccd; imul rsi,rdx; shr/xor` then resolve callee `mov r10,[rip+T]; sub r10,r8; call r10` at 0x140068686, then evaluate expected via `imul ecx,esi,0x329bb154; xor ecx,0x462615f7; cmp eax,ecx; setg al; ret`. 

**Corrected label**: VMP inline-obf mixer leaf: single indirect dispatch with imul/xor-literal result check

---

### Cluster #124 `0x140242c08` (2 members) — VMP inline-obf tail-jump scrambler (xchg/pop recrafts rsp, jmps rax) [high] [REFUTED]

**What it does**: Obfuscator tail-dispatch stub - mixes a target via fmix64+per-site keys, then uses push/xchg/pop stack games to overwrite the return address and tail-`jmp` into the recovered target. This is an anti-static-xref trick that makes the eventual control-flow destination appear only as data.

**Evidence**: 222B, 51 ins; term=jmp; mnem mov:11 imul:9 xor:9 movabs:5 xchg:2 pop:2 push:2; 5 hot obf consts including fmix64; dc=0 ic=0; VAs {0x140242c08,0x1400808bb}

**Adversarial verdict**: `refuted` — The 'xchg/pop recrafts rsp, jmps rax' description is factually wrong. The two xchg instructions at 0x140242c68 and 0x140242c6d are `xchg rbx, rdi` straddling a `cpuid` at 0x140242c6b — the standard MSVC pattern for preserving rbx across CPUID (which clobbers ebx). There is NO rsp-overwrite; the func

**Corrected label**: VMP inline-obf tail-dispatch resolver w/ CPUID-guarded fmix64 (cluster contains rdmsr outlier)

---

### Cluster #125 `0x1400819cf` (2 members) — VMP register-spill + inline-obf no-call leaf (8x push/pop balanced) [medium] [VERIFIED]

**What it does**: Large register-pressure leaves that spill all 8 non-volatile regs, run a straight-line obf arithmetic-with-lea pointer chain, and return. Shape fits a custom integer-field decoder or a per-record TLV field extractor baked out to leaf form by the obfuscator.

**Evidence**: 299B, 90 ins; prl push x6; mnem push:8 pop:8 (full NV-reg save); mov:18 lea:7 add:7 xor:6 imul:5; single hot const 0xff51afd7ed558ccd; dc=0 ic=0; term=ret

**Adversarial verdict**: `confirmed` — Prologue confirmed: `push r15/r14/r13/r12/rsi/rdi/rbp/rbx` (full 8 NV-reg spill), reads a 16-bit count from `movzx r10d, word ptr [rsp+0x70]`, loops with heavy lea/cmove, no direct or indirect calls (dc=0, ic=0), and returns after matching pop sequence. One fmix64 const present. Topology claim is ex

**Corrected label**: VMP inline-obf no-call NV-spill leaf (8x push/pop, word-count driven loop with cmove)

---

### Cluster #126 `0x14009cc83` (2 members) — VMP inline-obf arithmetic chain w/ cmp cascade (branchy scrambler) [high] [REFUTED]

**What it does**: Branchy pure-compute scrambler - 4 cmp decisions along the fmix64 chain select one of several arithmetic shapes before returning the decoded value. Same role as #122 but with multi-way selection, typical of EAC's 'multi-key one-site' inline decoder.

**Evidence**: 232B, 66 ins; add:7 xor:7 movabs:5 imul:4 cmp:4; obf consts {fmix64,0x2fd1fa1f63dc7d4c,0x295612c29089c501,...}; dc=0 ic=0 strs=0

**Adversarial verdict**: `refuted` — Not a 'pure-compute scrambler'. Full disasm shows a two-phase range-table lookup: (1) phase at 0x14009ccae..0x14009cd3e does a jump-list-style walk over 32-byte records starting at `lea r10,[r9+8]` with count `[r9]`, scaling index `shl rsi,5` and reading `[r10+rsi+8]` (len) + `[r10+rsi]` (offset) an

**Corrected label**: VMP-obfuscated range-table lookup over 32-byte records (returns bool + offset-in-range)

---

### Cluster #127 `0x1400a1ffd` (2 members) — Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy) [high] [VERIFIED]

**What it does**: Orchestrator-level function: constructs ~18 distinct callees in registers via fmix64 mix+per-site keys and dispatches each as `call rX`, with large nop pads between fragments. Reads like a multi-step pipeline (e.g. per-stage telemetry build or integrity-probe chain) where each stage is address-encrypted.

**Evidence**: 2115B, 446 ins; prl push x6; mov:196 xor:41 nop:37 movabs:35 imul:31 call:18 ic=18 dc=0; term=jmp; strs=0 iat=0; obf consts including fmix64

**Adversarial verdict**: `confirmed` — 446 ins, 18 call-reg sites verified, 37 nop pads, 35 movabs (fmix64 const present at 0x1400a2022), zero direct calls, zero strings/iat. Prologue builds a 0x168 local frame with `lea rbp,[rsp+0x80]` and reads parameters at `[rbp+0x130]`,`[rbp+0x148]`. Matches the stated 'orchestrator that constructs 

**Corrected label**: VMP-obfuscated 18-stage indirect-dispatch orchestrator (stage targets resolved from fmix64 of inputs)

---

### Cluster #128 `0x1400f68da` (2 members) — VMP inline-obf helper (neg-pair sign scrambler, single ic) [high] [UNCERTAIN]

**What it does**: Signed-domain variant of the standard EAC mixer - uses two `neg` operations to fold a signed intermediate during the fmix64 chain before a single indirect dispatch. The signed negation is characteristic of this particular obfuscation template.

**Evidence**: 252B, 51 ins; prl push/sub/mov/movabs/mov/imul; movabs:11 mov:10 imul:9 xor:7 shr:4 neg:2; 11 constants; dc=0 ic=1

**Adversarial verdict**: `uncertain` — Topology matches (1 indirect call, 2 neg, fmix64 mixer, ret term), but the 'signed-domain fold' interpretation is inaccurate. The two `neg` ops at 0x1400f6923 and 0x1400f693f are NOT signed-arithmetic folds — they are used for table-index subtraction: `imul rcx,rsi; mov rdx,[rip+0x223cbd]; neg rcx; 

**Corrected label**: VMP inline-obf mixer w/ neg-as-pointer-subtract table reads + single indirect call

---

### Cluster #129 `0x1400cb9a9` (2 members) — Obf wrapper around CRT memcpy+memset pair with GS cookie [high] 

**What it does**: Mid-size scratch-buffer builder: obfuscation-mixes a size/pointer, allocates on stack, calls the memset intrinsic to zero it, then one or more memmove_small calls to fill fields and returns. Typical shape for a stack-local serializer that assembles a small blob before handing it off.

**Evidence**: 709B, 156 ins; direct calls include 0x14027bf40 (__memmove_small) + 0x14027c200 (__memset byte-splat) verified by disasm; obf consts including fmix64; dc=6 ic=0

---

### Cluster #130 `0x1400f9498` (2 members) — Large obf telemetry/serializer builder (4 memmove calls) [high] 

**What it does**: Large buffer-assembly state machine: fetches/mixes several fields, invokes __memmove_small up to four times to place them at computed offsets in an output struct, then tail-jumps into a continuation. Matches the telemetry/TLV builder family (counterpart to known 0x140004ef0 TLV serializer).

**Evidence**: 3930B, 831 ins; dc=4 ic=2 all four dc hit 0x14027bf40 (__memmove_small, verified); fmix64 hot const; term=jmp; callers=2

---

### Cluster #131 `0x140214a94` (2 members) — VMP push/pop stack-rewrite indirect dispatch (full NV save) [high] 

**What it does**: Full-NV-save obfuscation stub: saves all non-volatiles, mixes a target via the standard obf chain, performs a single indirect call, pops, returns. Equivalent to #123 but with extra register pressure, implying its call target writes many NV regs.

**Evidence**: 202B, 64 ins; prl push x6; pop:14 push:7 - NV save+rewrite; mov:11 imul:5 xor:4 movabs:4; dc=0 ic=1; fmix64 const

---

### Cluster #132 `0x1400dc117` (2 members) — Tiny tail-stub (65 B, 7 push/7 pop, single direct call) [high] 

**What it does**: Micro-trampoline - saves callee-saved regs, forwards all args to 0x1400dc7c2 (the real function), restores and returns. These adjacent twins (0x1400dc117 and 0x1400dc158) are back-to-back trampolines likely synthesized by VMP to split one logical function into two export-shaped pieces.

**Evidence**: 65B, 24 ins; prl mov/push x5; push:7 pop:7 call:1 to 0x1400dc7c2; single const 0x351b0dc60422d885

---

### Cluster #133 `0x1401ce974` (2 members) — Large obf dispatcher terminating in int3 guard (19 ic) [high] 

**What it does**: Big arithmetic-heavy dispatcher that constructs ~19 call targets via the fmix64 mixer, invokes each as `call rX`, zeroes a buffer via the memset intrinsic, and ends with an int3/ud2-style trap as an anti-tamper fall-through guard. Matches EAC's 'never-fall-off' convention on critical probes.

**Evidence**: 2152B, 429 ins; term=int (int3); dc=1 (to 0x14027c200 __memset), ic=19; mov:125 movabs:74 imul:59 xor:45 neg:14; fmix64 const

---

### Cluster #134 `0x1400ee067` (2 members) — Mega obf state machine (6666 B, 25 direct calls all to __memset) [high] 

**What it does**: Huge orchestrator that zero-inits many stack-local sub-structures in sequence via repeated __memset calls, interleaved with fmix64 obf field writes - the shape of a complex 'build-then-emit' builder (e.g. the full TLV message assembler for one of EAC's heartbeat packets).

**Evidence**: 6666B, 1381 ins; dc=25 ic=0; first several dc verified -> 0x14027c200 (__memset byte-splat intrinsic); mov:395 xor:279 imul:195 movabs:163; fmix64 const; inferred role orchestrator

---

### Cluster #135 `0x1400f149b` (2 members) — Obf getter wrapper calling scrambler helper 0x14014ff6f [high] 

**What it does**: Thin wrapper that calls the shared 64-bit fmix64 helper 0x14014ff6f (passes a value+seed pair) then does one indirect call on the mixed result. In effect this is the common 'decode a function pointer and invoke it' idiom factored into a single call site.

**Evidence**: 155B, 38 ins; dc=1 -> 0x14014ff6f (fmix64 scrambler, verified in disasm); ic=1; const 0xffffffffffff + fmix64 derivs

---

### Cluster #136 `0x14012f743` (2 members) — Mid obf helper w/ __memcmp intrinsic call [high] 

**What it does**: Compares two buffers (via the shared memcmp intrinsic at 0x14027be40) under an obf pointer calculation, branches accordingly, and dispatches via two indirect calls. Likely a tag/signature comparator in a protocol parser (match-signature-then-dispatch).

**Evidence**: 487B, 111 ins; dc=1 -> 0x14027be40 (__memcmp intrinsic, verified: 'sub rdx,rcx;cmp r8,8;jb;...mov al,[rcx];cmp al,[rcx+rdx]'); ic=2; fmix64 obf consts

---

### Cluster #137 `0x14011142e` (2 members) — Allocation+init wrapper (__memset + registry/helper trio) [medium] 

**What it does**: Caller allocates/zeroes a small block via __memset, hands the block to an in-module initializer (0x14025c070), and then invokes 0x140248240 for registration/publication. Shape fits a 'make object + install it into global list' pair used in driver callback registration or module-state tables.

**Evidence**: 179B, 46 ins; dc=3 to 0x14027c200 (__memset), 0x14025c070, 0x140248240; lea:7 push:5 pop:5 call:3; no obf consts (unusual)

---

### Cluster #138 `0x14011736f` (2 members) — Large obf virtual-dispatcher (24 indirect calls, no direct) [high] 

**What it does**: A vtable-style dispatcher: computes 24 call targets from obf fmix64 mixes against a base pointer (lea-heavy) and invokes each. Matches a dispatch-all driver like the driver's module-dispatch array where each entry is called once (or iterated over).

**Evidence**: 1129B, 271 ins; dc=0 ic=24; mov:124 lea:23 call:24 sub:25; obf consts incl 0x2001e3811035bd46+fmix64

---

### Cluster #139 `0x140118a48` (2 members) — Huge pure-arithmetic obf compute block (zero calls, 2940 B) [high] 

**What it does**: Callee-less compute - a giant inline arithmetic block implementing one monolithic transformation (likely the expanded form of a 64-bit scrambler/encoder used to compute a per-build integrity value or heartbeat nonce). Being self-contained prevents static x-ref to its purpose.

**Evidence**: 2940B, 668 ins; dc=0 ic=0 strs=0 iat=0; mov:280 imul:117 add:97 movabs:51 xor:46 shl:11 and:10; fmix64 obf consts

---

### Cluster #140 `0x140134390` (2 members) — Small obf mixer w/ single indirect (sibling of #121) [high] 

**What it does**: Near-identical twin of cluster #121 - fmix64 scrambling followed by exactly one `call rX`. Different cluster id because of a minor prologue-signature difference (`push/sub` vs `push/push/sub`).

**Evidence**: 181B, 40 ins; prl push/sub/mov/mov/movabs/mov; mov:11 movabs:6 xor:6 imul:5 shr:3; dc=0 ic=1; fmix64 + 4 obf consts

---

### Cluster #141 `0x14013c84c` (2 members) — Branchy obf scrambler (no-call, 5x je cascade) [high] 

**What it does**: Pure-compute 5-way branchy scrambler - cascades through five je-checked arithmetic variants to pick the correct decoded value for a particular use site. Common shape for 'select one of N literals' encoded into a single leaf.

**Evidence**: 320B, 85 ins; dc=0 ic=0; xor:16 mov:13 imul:11 movabs:9 shr:6 je:5 cmp:4; 5 obf consts incl fmix64

---

### Cluster #142 `0x140229e34` (2 members) — Obf table-driven comparator (cmp-heavy, 14 cmp, no calls) [medium] 

**What it does**: Table walker with multiple compares - reads several fields from a struct (lea+mov) and runs a long comparison chain against mixed literal keys, returning a classification code. Looks like a tag/opcode classifier for one of EAC's protocol parsers.

**Evidence**: 698B, 178 ins; dc=0 ic=0; cmp:14 xor:14 add:12 movabs:11 imul:9 lea:8; fmix64+4 obf consts

---

### Cluster #143 `0x140160cbd` (2 members) — Obf parser w/ 3 direct helpers (incl memset) [high] 

**What it does**: Obf-driven parser body: zeroes a work buffer via memset, calls two in-module helpers (0x14025c198/0x14025c28c) on the parsed state, and performs many `or` bit-merges - fitting the pattern of extracting a bitfield-encoded descriptor (e.g. a flags blob or a packed record header) into a cleartext struct.

**Evidence**: 1703B, 417 ins; dc=3 -> 0x14025c198, 0x14025c28c, 0x14027c200 (__memset verified); or:21 cmp:35 xor:52 je:18; fmix64

---

### Cluster #144 `0x1401737ce` (2 members) — SHA-256 with SHA-NI (sha256rnds2) - known anchor [high] 

**What it does**: Pair of SHA-256 compression-function implementations using Intel SHA extensions (sha256rnds2+sha256msg1/2). Each processes 64-byte message blocks into the running 32-byte digest. The paired VA 0x140243410 is a sibling compiled with the same template (likely mapped IV path).

**Evidence**: 2568B, 549 ins; sha256rnds2:32, paddd:32, pshufd:21, movdqa:45; no calls; the repo's anchor confirms this is SHA-256 instance B; VAs {0x1401737ce,0x140243410}

---

### Cluster #145 `0x1402412ca` (2 members) — Obf multi-call wrapper (3 dc = memset+2x memmove_small) [high] 

**What it does**: Builder - allocates+zeroes a buffer (memset), copies two fields in with memmove_small, applies some obf permutations, and tail-jumps out. Typical 'two-field blob emit' site used repeatedly in telemetry assembly.

**Evidence**: 766B, 196 ins; dc=3 -> 0x14027c200, 0x14027bf40, 0x14027bf40 (memset + 2x memmove_small); mov:58 xor:36 movabs:17; obf consts

---

### Cluster #146 `0x1401c60d9` (2 members) — Large obf copier (2 memmove_small + 26 indirect calls) [high] 

**What it does**: Big orchestrator that performs 26 obf-indirected sub-calls interleaved with two memmove copies - structurally a pipeline that gathers 26 pieces of data via indirect helpers and copies two consolidated buffers at the end. Matches a 'gather sensor results into report' flow.

**Evidence**: 3430B, 627 ins; dc=2 both -> 0x14027bf40 (memmove_small); ic=26; mov:219 movabs:85 xor:66 imul:62 nop:47; fmix64

---

### Cluster #147 `0x1401d6395` (2 members) — Obf multi-stage pipeline (9 ic, no dc, tail-jmp) [high] 

**What it does**: Mid-size obf-indirect caller that invokes nine fmix64-decoded helpers in sequence then tail-jmps to a continuation. Smaller sibling of #146 - same gather-dispatch shape with 9 subsystems instead of 26.

**Evidence**: 949B, 220 ins; dc=0 ic=9 term=jmp; mov:83 movabs:26 xor:22 imul:21 nop:17; fmix64

---

### Cluster #148 `0x1401ea386` (2 members) — Obf wrapper (memset + 2x memmove_small, tail-jmp) [high] 

**What it does**: Blob-assembly wrapper - zeroes a stack struct, copies two fields in via memmove_small, performs two indirect post-processing calls, and tail-jmps to its continuation. Equivalent of #145 with added post-call indirects.

**Evidence**: 1026B, 227 ins; dc=3 -> 0x14027c200,0x14027bf40,0x14027bf40; ic=2; mov:54 movabs:30 xor:26 imul:25; fmix64

---

### Cluster #149 `0x14025c5fc` (2 members) — Un-obfuscated bit-field parser (status=0x80200001 on malformed input) [high] 

**What it does**: Cleartext bit-field header decoder for a compressed/structured stream: reads a type byte, verifies magic (`cmp r9d,5`), then shifts and masks individual flag bits from the next bytes into the destination struct's state field. Returns 0x80200001 on magic mismatch. Likely the Oodle/LZ block header parser (see cluster #152's 'VeryFast/SuperFast' Oodle strings).

**Evidence**: 501B, 129 ins; prl mov/mov/mov/mov (NO push); dc=0 ic=0 strs=0 iat=0; NO obf consts; shr:12 and:18 not:6 cmp:7; disasm shows 'cmp r9d,5;jne;mov eax,0x80200001;jmp...or [rdx+0x20],0x20;shr al,7;mov [rdx+0xf0],al'

---

### Cluster #150 `0x140261940` (2 members) — Un-obfuscated block processor calling memcpy/memset intrinsics [high] 

**What it does**: Cleartext decompression-block handler: aligns a 0x230-byte scratchpad to 32 bytes, memmoves input chunks in/out of it, memsets intermediate state. The 32-byte alignment plus intrinsic usage is the classic shape of Oodle/LZ inner engines operating on SIMD-friendly match buffers.

**Evidence**: 1665B, 410 ins; mov-chain prl; dc=3 -> 0x14027bf40,0x14027c200,0x14027bf40; cmp:48 lea:38 add:32 sub:18; NO obf const; disasm shows 'push rbp;push r12..r15;sub rsp,0x230;lea rbp,[rsp+0x40];and rbp,0xffffffe0' (32-byte align scratchpad)

---

### Cluster #151 `0x140261fe0` (2 members) — Un-obfuscated SIMD byte-splatter (movq+paddb memory engine) [high] 

**What it does**: Clean SIMD routine that shuffles small chunks via `movq`/`paddb` into an output buffer and spills via memmove_small. paddb+movq = classic LZ-copy loop (short-match byte broadcast where dst-src<16). Direct partner of #150 in the Oodle/LZ engine.

**Evidence**: 1880B, 450 ins; dc=2 -> memmove_small+memset; mov:139 cmp:50 lea:40 movq:33 paddb:11; no obf const

---

### Cluster #152 `0x140275900` (2 members) — Oodle compression dispatch (uses 'identity/VeryFast/SuperFast' level table) [high] 

**What it does**: Top-level compression driver - selects one of the compression strategies (' identity' = no compression, 'VeryFast', 'SuperFast', ...) by looking up the string table at 0x14031dbc8 and routing to the corresponding block-encoder helper. The strategy names match RAD Oodle / Epic compression tiers.

**Evidence**: 4567B, 1101 ins; mov-chain prl; dc=16, four of which are 0x14027bf40 (memmove) and one to 0x140262740; string ref 0x1402759d3 -> 0x14031dbc8 which contains ' identity\x00…VeryFast\x00…SuperFast\x00…' (verified by read_at); callers=3

---

### Cluster #153 `0x140269060` (2 members) — Un-obfuscated bitstream state machine (large mov loop + 2 helpers) [medium] 

**What it does**: Tight bitstream decode loop (mov-heavy, many and/inc) that calls two neighbor helpers for buffer refill/output. Partner of #150-152; probably the LZ-match copy loop body of the Oodle engine.

**Evidence**: 3490B, 786 ins; mov-chain prl; dc=2 -> 0x140261140, 0x140261160 (adjacent in-module); mov:400 and:46 inc:22 shr(shrx variants); callers=1

---

### Cluster #154 `0x14026a400` (2 members) — Un-obfuscated division-by-constants arithmetic (magic 0x5555…/0x6666… multipliers) [high] 

**What it does**: Arithmetic-heavy routine that performs divisions by small constants (3, 5) via multiplicative magic reciprocals and dispatches to 15 neighbor helpers. Shape fits decimal/digit decomposition or percentage/level computation - likely compression ratio/stat tracker in the Oodle engine.

**Evidence**: 2610B, 619 ins; dc=15 -> 0x140262740,0x140272e60,0x140273040 (repeated); hot consts 0x5555555555555556 (div-by-3 magic), 0x6666666666666667 (div-by-5 magic); mov-chain prl

---

### Cluster #155 `0x14026b9c0` (2 members) — Un-obfuscated SIMD LZ-match engine (movq+paddb+shr-and) [high] 

**What it does**: Flagship LZ-decode inner engine: large match-copy + literal-copy state machine with heavy movq/paddb shuffling for small copies and memmove for long. The movq+paddb+shr+and fingerprint matches the Oodle/LZ77 decompressor hot loop.

**Evidence**: 5337B, 1395 ins; mov-chain prl; dc=4 incl 0x14027bf40 twice and 0x140261140/0x140261160; mov:366 lea:129 add:129 cmp:90 movzx:85 movq:81 and:63 shr:61

---

### Cluster #156 `0x14026e240` (2 members) — Un-obfuscated SIMD LZ engine (sibling of #155) [high] 

**What it does**: Second instance of the LZ decompression engine - likely a different quality-tier (e.g. 'Kraken' vs 'Mermaid' in Oodle terminology). Behaviourally symmetric to #155 with a trimmed inner match loop.

**Evidence**: 4751B, 1264 ins; near-identical mnemonic profile to #155 (mov:284 lea:127 add:117 movq:81 movzx:81 and:63 shr:60); same dc set

---

### Cluster #157 `0x140270f60` (2 members) — Un-obfuscated top-level compression orchestrator (21 dc) [high] 

**What it does**: Top-level orchestrator with 21 memmove calls - assembles/parses an entire compressed stream by moving chunks between buffers while iterating over a plan array. The 0-caller status in the in-module graph suggests this is reached via function pointer (one of the Oodle strategy selectors).

**Evidence**: 4264B, 1114 ins; mov-chain prl; dc=21 all to 0x14027bf40 (memmove_small verified); mov:291 add:139 cmp:128 sub:98 lea:74; callers=0 (entry)

---

### Cluster #158 `0x140001020` (1 members) — Public entry parameter validator (returns HRESULT-style 0x8000x codes) [high] 

**What it does**: Entry-point parameter validator: checks for NULL rcx/r8, ensures rdx>=0x50 size, verifies non-zero fields at [r8+0x10]/[r8+0x18], returning distinct status codes 0x80005/0x80012/0x80016 per failure class, then delegates to 0x1400055b0/c0. Classic 'public API gateway'.

**Evidence**: 121B, 37 ins; disasm: 'mov eax,0x80005;test rcx,rcx;je;test r8,r8;je;cmp rdx,0x50;jb;cmp [r8+0x10],0;je;mov eax,0x80012...'; dc=2 -> 0x1400055c0,0x1400055b0; VA in the .text prologue zone

---

### Cluster #159 `0x140001b60` (1 members) — Public entry dispatcher - argument fanout to 7 helpers [high] 

**What it does**: Fans a parsed request out to seven helpers (allocators/registrars). Two of the seven are the same helper 0x1400053f0 (acquire+release or init+finalize pair). Shape = compound initializer for a request/handle object.

**Evidence**: 316B, 97 ins; dc=7 -> 0x1400053f0 (twice),0x1400054a0,0x140006010,0x140005f60,…; callers=1; mov:38 test:10 call:7 lea:6

---

### Cluster #160 `0x140001ca0` (1 members) — Public entry dispatcher with memset + cmove slow-path [high] 

**What it does**: Larger sibling of #159 - memsets an output struct, then picks one of two alternative helpers via cmove-driven selection (5 cmove instructions), calls 0x140005440 twice (likely field-set), and routes to finisher. 5-way conditional move is characteristic of a selector returning from a small flag enum.

**Evidence**: 398B, 116 ins; dc=8 incl 0x14027c200 (memset), 0x140005440 (twice), 0x140007250, 0x140006100; cmove:5 test:15 lea:9

---

### Cluster #161 `0x140004280` (1 members) — Entry dispatcher chaining validator → 3 workers [high] 

**What it does**: Small routing stub that invokes the central parameter validator 0x1400055d0, calls two neighbor helpers (0x1400054a0 and 0x1400057b0), then tail-routes through 0x140005880. Shape = 'validate args; perform operation; publish result'.

**Evidence**: 112B, 39 ins; dc=4 -> 0x1400055d0 (validator, cluster #163), 0x1400054a0, 0x1400057b0, 0x140005880 (cluster #165); callers=2

---

### Cluster #162 `0x1400047d0` (1 members) — Tail-jmp router to 0x140005880 after a check [high] 

**What it does**: Small decision stub - after calling 0x140004720 for a pre-check and testing the result, either errors out or tail-jmps into 0x140005880 (shared post-validation entry). Thin router between two API families.

**Evidence**: 85B, 32 ins; dc=2 -> 0x140004720, 0x140005880; term=jmp; mov:9 pop:6 push:3 test:3 call:2 je:2

---

### Cluster #163 `0x1400055d0` (1 members) — Central parameter validator (callers=13, one dc to 0x1400053f0) [high] 

**What it does**: Shared validator for the family of public entrypoints 0x140001020/0x140004280/0x140001b60/… It walks a parameter structure with many cmp+je checks (20 cmp, 17 je), accumulates offsets with add+lea, and calls 0x1400053f0 at the end (likely 'install validated params into context'). High caller count confirms shared-helper role.

**Evidence**: 470B, 131 ins; prl push/push/sub/test/je/mov; callers=13; dc=1 -> 0x1400053f0; cmp:20 add:19 je:17 jmp:13 lea:10; mov:20

---

### Cluster #164 `0x1400057d0` (1 members) — /GS-protected param post-processor (ends in __security_check_cookie) [high] 

**What it does**: Shared post-processing helper called by 11 public API wrappers. Performs two in-module calls (field write + commit) and ends with a /GS cookie check, meaning it stored stack-local sensitive data. Pair with #163 as validator+committer bookends.

**Evidence**: 166B, 49 ins; dc=3 -> 0x140005440, 0x1400054f0, 0x14027bdd0 (__security_check_cookie anchor confirmed); callers=11

---

### Cluster #165 `0x140005880` (1 members) — Shared dispatch stub routing to #166 or #168 [high] 

**What it does**: Small 13-caller router: after a test+je, tail-jmps into either 0x140007e50 (full handler) or 0x140008180 (lightweight handler). Shape = 'if X then full-path else fast-path' thin trampoline.

**Evidence**: 94B, 35 ins; dc=2 -> 0x140007e50 (cluster #166, /GS wrapper), 0x140008180 (cluster #168); term=jmp; callers=13

---

### Cluster #166 `0x140007e50` (1 members) — /GS-protected handler w/ cookie + memmove_small [high] 

**What it does**: Primary request handler: /GS-protected (standard cookie load+xor-rsp prologue), zero-inits using memmove_small, performs the main work in 0x1400054a0 and 0x140002ec0, cookie-checks and returns. Typical shape of the top-level request processor for one of the public APIs.

**Evidence**: 424B, 122 ins; dc=4 -> 0x14027bf40 (memmove_small), 0x1400054a0, 0x140002ec0, 0x14027bdd0 (__security_check_cookie anchor); disasm shows standard /GS prologue 'mov rax,[rip+…];xor rax,rsp;mov [rsp+0x30],rax'

---

### Cluster #167 `0x140008000` (1 members) — /GS-protected multi-call handler (2x cookie refs, 1 indirect) [high] 

**What it does**: Sibling of #166 but slightly different split - calls two field accessors (0x1400054f0 twice), runs an indirect (callback invocation), and tail-jmps out. Also /GS-protected (one __security_check_cookie call).

**Evidence**: 381B, 113 ins; dc=4 -> 0x140005440, 0x14027bdd0, 0x1400054f0, 0x1400054f0; ic=1; term=jmp; mov:46 je:9 jmp:9 test:8 cmp:7 lea:6 call:5

---

### Cluster #168 `0x140008180` (1 members) — Fast-path lightweight handler (test-chain + 1 ic) [high] 

**What it does**: Lightweight handler reached by the fast path from #165: validates fields in the request record via chained null- and byte-tests, returning 0x80007 on failure, otherwise performs a single indirect callback and returns. No stack frame beyond push rsi + sub rsp,0x20 (fits a trivial pass-through).

**Evidence**: 136B, 43 ins; prl push/sub/test/je; dc=0 ic=1; mov:17 test:4 je:4 jmp:4 cmp:2 jne:2; disasm shows 'test rcx,rcx;je;mov eax,0x80007;cmp byte [rcx+0x40],1;jne;mov rcx,[rsi];test rcx,rcx;je;cmp [rcx+8],0'

---

### Cluster #169 `0x140008210` (1 members) — /GS-protected validator-worker (2 dc incl cookie) [high] 

**What it does**: /GS-protected worker that validates and extracts a byte-packed field (many movzx), calls the in-module helper 0x140002fb0 to commit changes, and cookie-checks on return. Processes a byte-oriented substructure in the request.

**Evidence**: 329B, 94 ins; dc=2 -> 0x140002fb0, 0x14027bdd0 (__security_check_cookie); mov:23 movzx:8 cmp:7 add:7 test:6 pop:6 je:5

---

### Cluster #170 `0x140008360` (1 members) — Zero-call BMI1/SIMD init loop (529 B, inc+paddd+movzx) [high] 

**What it does**: Initializes a 0x200-entry (512) table in [rdi+0x20] with SIMD-accumulated values from a pointer at [rdi+0x10]. Lays out an inflate-ready Huffman/distance table ahead of the main decode. 512-slot sizing fits the RFC1951 Huffman code-length tables.

**Evidence**: 529B, 131 ins; prl 8x push; dc=0 ic=0; movzx:18 inc:17 mov:16 add:11 paddd:7; disasm shows 'mov rdi,rcx;mov rsi,[rdi+0x10];lea rdi,[rdi+0x20];mov ecx,0x200;xor eax,eax' (512-entry init with SIMD)

---

### Cluster #171 `0x140009000` (1 members) — BMI2 bitstream reader (andn/shrx/vpinsrb packed-byte extract) [high] 

**What it does**: Fast bitstream reader using BMI2 shrx/andn and VPINSRB to extract packed bytes from a buffer window. Produces one byte per loop into an SSE register via vpinsrb. Serves as the pre-read for the Huffman decoder in cluster #174.

**Evidence**: 745B, 190 ins; dc=0 ic=0; andn:15 vpinsrb:15 movzx:15 shrx:15; disasm shows 'add rsi,0x90;mov r9,[rsi-0x58];mov r10,[rsi-0x50];sub rcx,r9'; adjacent to inflate anchor

---

### Cluster #172 `0x140009de0` (1 members) — BMI2 bulk bit-reader (sibling of #171, 1399 B) [high] 

**What it does**: Larger variant of #171 (processes 16-byte chunks via 30 shrx/andn/vpinsrb cycles). Reads a wide bitstream window into SIMD lanes for the Huffman decoder; the 0x8000…0 constant is the sign bit used for mask termination.

**Evidence**: 1399B, 328 ins; andn:30 shrx:30 vpinsrb:30 movzx:30; hot const 0x8000000000000000; adjacent to inflate anchor; disasm 'add rsi,0x70;mov rax,[rsi-0x58];sub rax,[rsi-0x68];cmp rax,0x10;jb'

---

### Cluster #173 `0x14000a5c0` (1 members) — BMI2 bitfield extractor (bzhi+shrx heavy) [high] 

**What it does**: Pure bitfield-extract helper using `bzhi` (zero-high-bits-starting-at-N) and `shrx` to pull N-bit codes out of the bit accumulator. The canonical Huffman code-length lookup helper for the inflate decoder.

**Evidence**: 598B, 165 ins; add:20 shrx:14 shr:12 bzhi:10; const 0x8000000000000000; adjacent to #174 inflate anchor

---

### Cluster #174 `0x14000bb97` (1 members) — RFC1951 inflate decoder (known anchor) [high] 

**What it does**: Full RFC1951 DEFLATE inflate decoder. Consumes the bitstream via helpers #170-#173, decodes literal/length and distance Huffman codes, performs match copy via memmove_small and literal expansion via memset. Known semantic anchor confirmed.

**Evidence**: 10772B, 2434 ins; known anchor per the repo's notes; dc=11 incl 0x14027bf40 (memmove_small) and 0x14027c200 (memset); fmix64 const; term=jmp; top mnem mov:697 xor:329 imul:253 cmp:168

---

### Cluster #175 `0x140016e3a` (1 members) — Obf 1-call stub terminating in int3 [high] 

**What it does**: Obf arithmetic chain → one indirect call → falls through to int3 if the indirect path returns unexpectedly. Fits an anti-tamper guard: the indirect call must never return, so any fall-through traps.

**Evidence**: 447B, 113 ins; dc=0 ic=1; term=int; mov:22 xor:18 imul:16 cmp:10 jne:10; fmix64 + 4 obf consts

---

### Cluster #176 `0x140017084` (1 members) — Large obf dispatcher (4 dc + 8 ic, tail-jmp) [high] 

**What it does**: Large obf-driven state machine that memsets a work buffer, memcopies three fields in, performs eight obf-indirect subsystem calls, and tail-jmps to a continuation. Matches a 'collect multi-sensor evidence into report' orchestrator.

**Evidence**: 3657B, 744 ins; dc=4 -> 0x14027c200 (memset), 0x14027bf40 x3 (memmove_small); ic=8; mov:214 cmp:74 add:61 movabs:59 xor:54 imul:48 je:34; fmix64

---

### Cluster #177 `0x140017ecd` (1 members) — Obf tail-jmp wrapper with memmove_small [high] 

**What it does**: Obf state-updater that copies one buffer via memmove_small, performs extensive fmix64-based obfuscated arithmetic on the result, and tail-jmps out. Fits a 'copy-then-mutate-then-continue' pipeline stage.

**Evidence**: 751B, 182 ins; dc=1 -> 0x14027bf40 (memmove_small); term=jmp; mov:44 cmp:18 add:11 movabs:9 push:8 imul:8; fmix64

---

### Cluster #178 `0x14001c5fc` (1 members) — SHA-1 compression (SHA-NI sha1rnds4/sha1nexte/sha1msg1/2) - known anchor [high] 

**What it does**: Single SHA-1 compression function using Intel SHA extensions (sha1rnds4/sha1nexte/sha1msg1/sha1msg2) - processes 64-byte blocks into the 20-byte SHA-1 state. Matches the repo's SHA-1 anchor.

**Evidence**: 703B, 163 ins; sha1rnds4:20, sha1nexte:20, sha1msg1:16, sha1msg2:16, movaps:29, xorps:15; prl sub/movaps/movaps/… (xmm spill); known anchor

---

### Cluster #179 `0x14001cf3d` (1 members) — Mega obf orchestrator with int3 tail (2745 B, 28 ic) [high] 

**What it does**: Large anti-tamper orchestrator: zeros eight buffers via memset, performs 28 obf-indirected calls (sensor/measurement helpers), falls through to int3. Sister of #133 - critical probe pipeline that must not return via fall-through.

**Evidence**: 2745B, 626 ins; dc=8 all -> 0x14027c200 (__memset); ic=28; term=int; mov:183 imul:82 xor:77 movabs:58 je:37 call:36; fmix64

---

### Cluster #180 `0x14002308a` (1 members) — Branchy obf no-call scrambler (9 je cascade) [high] 

**What it does**: Larger sibling of #126/#141 - 9-way je cascade over arithmetic variants, with movzx-based byte-level selection. Pure-compute scrambler selecting among many literal decoders.

**Evidence**: 315B, 90 ins; dc=0 ic=0; xor:11 je:9 imul:7 cmp:7 movzx:6 movabs:5; fmix64 + 4 obf consts

---

### Cluster #181 `0x1400231c5` (1 members) — Obf tail-jmp mixer (compact fmix64 + jmp) [high] 

**What it does**: Pure-compute scrambler that finalizes a value then tail-jmps into a successor function (not callee - raw jmp into another basic block). Used by the VMP to split one logical function across two addresses for xref obfuscation.

**Evidence**: 236B, 61 ins; prl push/push/mov/movabs/mov/imul (opens fmix64 mix); term=jmp; dc=0 ic=0; fmix64 + 4 obf consts

---

### Cluster #182 `0x14002f8a8` (1 members) — Obf 7-memmove bulk-assembler (big TLV emit) [high] 

**What it does**: Blob assembler - seven memmove_small calls in sequence into a stack buffer, each copying one of the fmix64-decoded fields. Classic shape for a TLV packet builder that packs seven fields of varying width into an outbound message.

**Evidence**: 806B, 183 ins; dc=7 ALL to 0x14027bf40 (memmove_small verified); ic=2; mov:47 movabs:23 pop:16 imul:15; fmix64

---

### Cluster #183 `0x140039b13` (1 members) — Obf single-memmove tail-jmp wrapper [high] 

**What it does**: Thin wrapper - computes a destination pointer via fmix64, copies a fixed-size record via memmove_small, tail-jmps to next stage. One field at a time.

**Evidence**: 257B, 73 ins; dc=1 -> 0x14027bf40 (memmove_small); term=jmp; mov:15 xor:11 imul:9 add:5; fmix64

---

### Cluster #184 `0x14003c507` (1 members) — Obf helper calling shared scrambler 0x14014ff6f [high] 

**What it does**: Invokes the shared fmix64 helper 0x14014ff6f to decode a target, then performs one indirect call on the result. Alternate wrapper style to #135 (same semantic).

**Evidence**: 168B, 47 ins; dc=1 -> 0x14014ff6f (fmix64 helper verified in disasm); ic=1; mov:15 push:5 pop:5 movabs:4; consts 0xffffffffffff + fmix64 derivs

---

### Cluster #185 `0x14003c928` (1 members) — Obf 1-dc + 1-ic wrapper with memmove_small [high] 

**What it does**: Obf mixer + 1 memmove_small + 1 indirect call - copies one field, performs a decoded call, returns. Compact 'copy-and-invoke' primitive.

**Evidence**: 335B, 102 ins; dc=1 -> 0x14027bf40 (memmove_small); ic=1; mov:31 xor:9 cmp:8 jne:5 movabs:4; fmix64

---

### Cluster #186 `0x1400479f8` (1 members) — Obf scrambler wrapper (dc=0x14014ff6f) with tail-jmp [high] 

**What it does**: Calls the shared fmix64 helper, mixes the output further, and tail-jmps into the decoded target. Third variant of the 0x14014ff6f-based indirection family (alongside #135 and #184).

**Evidence**: 159B, 37 ins; dc=1 -> 0x14014ff6f (shared fmix64 helper); term=jmp; movabs:6 push:4 pop:4; obf consts incl 0xffffffffffff

---

### Cluster #187 `0x140047a97` (1 members) — Zero-call obf arithmetic (fmix64 finalizer, early-opening prologue) [high] 

**What it does**: Pure-compute decoder with an early-opening fmix64 chain (rare prologue shape). Executes several arithmetic variants gated by jbe/cmp and returns the final mixed value. A specialized decoder for a unique literal set.

**Evidence**: 325B, 75 ins; prl push/mov/movabs/mov/imul (fmix64 opens in first 5 instructions); dc=0 ic=0; add:9 imul:8 xor:8 cmp:4 jbe:3; 5 obf consts

---

### Cluster #188 `0x14004ea0f` (1 members) — Obf 1-dc + 4-ic dispatcher with int3 tail [high] 

**What it does**: Zero-a-buffer, four indirect calls, fall-through int3. Smaller sibling of #133/#179 - 4-stage critical probe that must not return via fall-through.

**Evidence**: 394B, 103 ins; dc=1 -> 0x14027c200 (memset); ic=4; term=int; mov:27 xor:11 imul:10 movabs:9 push:8 pop:8 sub:5 call:5; obf consts incl fmix64

---

### Cluster #189 `0x1400523e7` (1 members) — Large obf state walker (1 dc, 9 ic) [high] 

**What it does**: Mid-large orchestrator - copies a parameter via memmove_small then performs nine obf-indirect subsystem calls. Sister of #146/#147 at smaller scale.

**Evidence**: 1726B, 416 ins; dc=1 -> 0x14027bf40 (memmove_small); ic=9; mov:184 cmp:29 movabs:27 sub:21 add:19 lea:16; fmix64

---

### Cluster #190 `0x140052aa5` (1 members) — Pure-compute obf leaf (no calls, full NV save) [high] 

**What it does**: Full-NV-save pure-compute leaf - large register pressure for a single arithmetic transformation (likely nested fmix64 cascades returning a 64-bit value used as a jump-table index or flag word).

**Evidence**: 315B, 89 ins; prl 7x push; dc=0 ic=0; mov:28 push:7 movabs:7 cmp:7 pop:7 imul:5 xor:5; fmix64 + 4 obf consts

---

### Cluster #191 `0x140052c20` (1 members) — Obf compact no-call scrambler (2-prologue variant) [high] 

**What it does**: Pure-compute fmix64 mixer with 3-way je selection. Smaller cousin of #187 using the 2-push prologue form.

**Evidence**: 246B, 68 ins; prl push/push/mov/movabs/mov/imul; dc=0 ic=0; mov:13 xor:9 cmp:6 movabs:5 imul:5 shr:4 add:4 je:3; fmix64 + 4 obf consts

---

### Cluster #192 `0x140052f14` (1 members) — Obf 2-indirect mixer wrapper (push/sub prologue) [high] 

**What it does**: Mixer that resolves two function pointers via fmix64 and calls each - a tiny 2-stage indirected pipeline (e.g. 'measure' then 'commit' pair).

**Evidence**: 233B, 57 ins; dc=0 ic=2; mov:11 xor:8 movabs:7 imul:7 push:3 sub:3 shr:3 add:3; fmix64 + 4 obf consts

---

### Cluster #193 `0x14005b07f` (1 members) — Obf one-indirect mixer with sign-mask const 0xffffff…ff [high] 

**What it does**: Pure-compute fmix64 mixer finalized with a 56-bit mask (0xffffff…ff) to restrict output range, followed by a single indirect call. The 56-bit mask strongly suggests packed-pointer manipulation (top-byte-ignore style tagging).

**Evidence**: 205B, 53 ins; dc=0 ic=1; mov:14 xor:7 shr:6 movabs:5 imul:5; consts incl 0xffffffffffffff (56-bit mask) + fmix64

---

### Cluster #194 `0x14005dc5b` (1 members) — Large obf orchestrator (8 dc + 10 ic, int3 tail) [high] 

**What it does**: Flagship anti-tamper orchestrator - zeros state via memset, calls several in-module helpers (0x14025c070/0x14025c0c0/0x14025f9e0 - the integrity primitives band), performs 10 obf-indirect probes, and falls through to int3. Largest 'critical measurement' pipeline of the 121-200 range.

**Evidence**: 2581B, 536 ins; term=int; dc=8 -> 0x14027c200 (memset), 0x14025c070, 0x14025c0c0, 0x14025f9e0, 0x14025f87c,…; ic=10; mov:167 xor:63 cmp:39 imul:38 movabs:32 jne:32; fmix64

---

### Cluster #195 `0x14006203c` (1 members) — Tiny obf memcmp-wrapper (99 B, 1 dc to memcmp intrinsic) [high] 

**What it does**: Compact wrapper that mixes two pointer/size args via the standard fmix64 chain and invokes the memcmp intrinsic. Likely a 'compare tag with mixed key' primitive used in dispatch routing.

**Evidence**: 99B, 24 ins; prl sub/mov/movabs/mov/imul/mov (fmix64 opens at ins 3); dc=1 -> 0x14027be40 (memcmp intrinsic verified); mov:6 movabs:3 imul:3 shr:3 xor:3

---

### Cluster #196 `0x140065eb1` (1 members) — Obf 1-dc memset wrapper with neg-heavy sign play [high] 

**What it does**: Zero-a-buffer wrapper with an unusually heavy use of `neg` (9 occurrences) in the surrounding fmix64 mix. The nine negations suggest the obfuscator chose a sign-domain variant of the mixer for this call site (similar fingerprint to #128).

**Evidence**: 428B, 94 ins; dc=1 -> 0x14027c200 (memset); mov:33 imul:14 movabs:13 neg:9 xor:6 push:3 shr:3 pop:3; fmix64

---

### Cluster #197 `0x1400668ec` (1 members) — Obf byte-level comparator (13 movzx, 11 cmp, no calls) [high] 

**What it does**: Byte-stream comparator with fmix64-mixed per-byte keys - reads bytes (13 movzx), compares each against a mixed literal, routes via 9 jne, tail-jmps out. Shape of a per-byte signature matcher (e.g. magic/preamble check).

**Evidence**: 429B, 103 ins; dc=0 ic=0 term=jmp; xor:14 movzx:13 imul:11 cmp:11 jne:9 mov:9 movabs:6; fmix64

---

### Cluster #198 `0x1400670fe` (1 members) — Obf 1-shl mixer (open with push/mov/shl/movabs fmix64) [high] 

**What it does**: Pure-compute fmix64 mixer opening with an unusual `shl` preamble (likely zero-extend-and-shift of a byte argument) before the standard imul/shr/xor chain. Returns the mixed 64-bit value - decoder for a specific byte-indexed constant.

**Evidence**: 145B, 38 ins; prl push/mov/shl/movabs/mov/imul; dc=0 ic=0 term=ret; mov:7 xor:6 imul:4 movabs:3 shr:3 lea:2 cmp:2; consts fmix64 + 2 derivs

---

### Cluster #199 `0x140067311` (1 members) — Obf byte-test cascade (7 test, 8 je, no calls, tail-jmp) [high] 

**What it does**: Byte-level flag-tester - extracts bytes via movzx, test-masks them, chains 8 je branches to pick a decoded value, tail-jmps out. Specialized predicate for a flag byte with multiple bit interpretations.

**Evidence**: 242B, 74 ins; dc=0 ic=0 term=jmp; xor:9 je:8 test:7 mov:6 movzx:6 shr:5 push:4 imul:4; fmix64

---

### Cluster #200 `0x1400677b4` (1 members) — Obf sete-pair boolean decoder (162 B, 2 sete, no calls) [high] 

**What it does**: Pure-compute predicate that combines two sete-produced booleans with the fmix64 chain to return a cleaned up boolean/small-int flag. Shape of 'is-matching(Mixed(x), Mixed(y))' helper where each cmp is sete'd and the two bools are combined into one decision.

**Evidence**: 162B, 43 ins; dc=0 ic=0; mov:8 xor:5 movabs:4 imul:4 shr:3 test:3 je:3 sete:2; fmix64 + 3 obf derivs

---

## Slice: bdll top-20 largest clusters

**20 cluster findings.** Verify coverage: 8 verified.

### Cluster #1 `0x180390a33` (531 members) — VMP continuation-pop tail trampoline (3-case) [high] [VERIFIED]

**What it does**: Each of the 531 functions is a tiny 72-byte VMP-generated tail trampoline that advances a continuation-list stored in the VM context pointed to by r12. It loads the current target into rbp from [r12+0x1a0], dereferences the list head at [r12+0x198] one step, writes the next-node pointer back into both the head and current-target slots, stamps an exit-kind code (0, 1, or 2) into [r12+0x1a8], and tail-jumps via `jmp rbp` to the popped target. The three alternate entry points (mov rbx,1 / mov rbx,2 / fallthrough rbx=0) distinguish which exit-kind the dispatcher was reached through. There are no calls, no imports, no constants - just r12-relative stack-less dispatch.

**Evidence**: Rep 0x180390a33: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp` followed by `mov rbx,1; jmp 0x180390a51` and `mov rbx,2; jmp 0x180390a51`. terminal=jmp, 0 calls, 0 imports, 0 constants, size=72B. Occupies 18.35% of all bdll functions - consistent with 'top 3 VMP exit signature classes = 82% of all exits' known fact.

**Adversarial verdict**: `confirmed` — Direct byte verification at 0x180390a33 shows exactly the described structure. Primary entry: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp`. The two alternate entries at 0x180390a63 and 0x180390a6f are `

**Corrected label**: VMP continuation-pop tail trampoline (3-case exit-kind)

---

### Cluster #2 `0x18039221f` (119 members) — VMP handler shell wrapping an inline-obf work fn + 3-case tag exit [high] [VERIFIED]

**What it does**: Each function is a VMP-generated handler shell that (a) re-anchors rsp from r12 (`mov rsp, r12`), (b) calls the common VMP register-restore epilogue at 0x180390039, (c) calls an inner inline-obf hash-resolved work function (unique per shell - e.g. 0x18012f144), (d) calls the common VMP register-save prologue at 0x1803920f4, (e) stamps a per-handler 64-bit magic tag (e.g. 0x75fdc677cb3c44d5) into [r12] and tail-jmps to the shared VMP context-update trampoline 0x180c17e70. Three alternate entry points write a 0/1/2 sub-tag into [rsp+0x198] before falling into the common tail. This is exactly the pattern observed in C12's callers (e.g. 0x1803ab01d calls 0x180390039 -> 0x18001dc50 -> 0x1803920f4 then stamps 0x4fc2d725ea8cf968). The 119 members are the shells that wrap 119 distinct inner work fns.

**Evidence**: Rep 0x18039221f: `mov rsp,r12; call 0x180390039; call 0x18012f144; call 0x1803920f4; movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp,8; jmp 0x180c17e70`. 0x180390039 = VMP bulk xmm/gpr reload; 0x1803920f4 = VMP save + pushfq; 0x180c17e70 begins with `mov rax,[r12]; movabs rcx,0x47442de83500680c; add rcx,rax; mov [r12],rcx` (VM context mutation using additive magic). Direct-calls=3, terminal=jmp.

**Adversarial verdict**: `confirmed` — Byte-level disasm confirms the shell structure: `mov rsp,r12; call 0x180390039 (VMP xmm/gpr reload); lea rsp,[rsp+0x1c0]; call 0x18012f144 (inner work fn); lea rsp,[rsp-0x1c0]; mov [rsp+0x198],0; call 0x1803920f4 (VMP save+pushfq); movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp

**Corrected label**: VMP handler shell: reload-regs, call inline-obf work fn, save-regs, stamp per-handler magic + 3-case sub-tag, jmp to VM context mutator

---

### Cluster #3 `0x18021e49c` (99 members) — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls) [high] [VERIFIED]

**What it does**: Each function is a large inline-obfuscated import stub that resolves and invokes ~30-40 API pointers in sequence via the recurring Murmur-style finalizer multiplier 0x94d049bb133111eb. For every call site it (1) computes a mixed hash `h = (x*K) ^ ((x*K) >> variable); h *= K; h ^= input`, (2) loads a RIP-relative table entry `mov rax, [rip+T]` and recovers the real pointer via `sub rax, h`, (3) `call rax`/`r8`/`r10` with assembled argument stack. Two direct calls into 0x1802925d0 (MSVC CRT memset jump-table) and 0x180291f30 (MSVC CRT memcpy jump-table) do bulk buffer init/copy. 5138 bytes, 1022 instructions, 40 indirect calls - a fat orchestrator sequencing many syscalls.

**Evidence**: Rep 0x18021e49c prologue `push r15/r14/r13/r12/rsi/rdi/rbp/rbx; sub rsp,0x208; movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rdx,0x20; shr rdx,cl; xor rsi,rdx; imul rsi,rax; xor rsi,rdi`. Multiple constants of form `movabs rax, K; imul rax, rsi; movabs rdx, K2; xor rdx, rax`. First indirect `mov rax,[rip+0xe09e1]; sub rax,r8; call rax` at 0x18021e528-0x18021e54a. Direct calls to 0x1802925d0 and 0x180291f30. 40 indirect calls through r8/r10/rax = resolved function pointers.

**Adversarial verdict**: `confirmed` — Verified 8-push + `sub rsp, 0x208` prologue. `movabs rax, 0x94d049bb133111eb` at 0x18021e4b5 (note finding mis-cited the VA as 0x18021e4eb — that is the next movabs for a per-site mix constant). The resolve-pattern is exactly `imul reg, 0x94d049bb133111eb; shr; shr; xor; imul; xor rdi; ... mov rax, 

**Corrected label**: Inline-obf hash-resolved API orchestrator (XL) using SplitMix64-family finalizer K=0x94d049bb133111eb; resolve = (imul K; shr/xor mix) then [rip+T] - hash → call reg

---

### Cluster #4 `0x18001e4ca` (87 members) — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy) [high] [VERIFIED]

**What it does**: Medium-sized hash-resolved API wrapper. Resolves 2 API pointers via the same Murmur-mixing `imul 0x94d049bb133111eb` + `sub rip-table, hash` pattern, then invokes them. The direct call to 0x180291f30 is the MSVC CRT small-memcpy jump table, and the second direct target 0x18022df70 is a 5-byte thunk to 0x1800d983a (another inline-obf wrapper). Typical usage: resolve API A, call it, memcpy result into a buffer, resolve API B, call it. 1514 bytes, 372 instructions, 2 direct + 2 indirect calls.

**Evidence**: Rep 0x18001e4ca prologue 8-pushes + `sub rsp,0x78`. Hash seed 0x94d049bb133111eb at 0x18001e4eb; indirect `call r8` at 0x18001e677 and `call r10` at 0x18001e855; direct `call 0x18022df70` (thunk) at 0x18001e72f; direct `call 0x180291f30` (memcpy JT) at 0x18001ea18. 5 recurring constants per rep (seed + 4 unique per-site mix constants).

**Adversarial verdict**: `confirmed` — 8-push + `sub rsp, 0x78` prologue verified. Hash seed 0x94d049bb133111eb at 0x18001e4eb verified. All four claimed call sites verified by direct disasm: `call r8` at 0x18001e677, `call r10` at 0x18001e855, `call 0x18022df70` at 0x18001e72f, `call 0x180291f30` at 0x18001ea18. 0x18022df70 is a 5-byte 

**Corrected label**: Inline-obf hash-resolved API wrapper (M): 2 resolved indirect calls + MSVC small-memcpy + thunk-to-inner-wrapper

---

### Cluster #5 `0x180073be0` (77 members) — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith) [high] [VERIFIED]

**What it does**: Hash-resolved API wrapper with a heavier arithmetic component: 17 `neg` and 42 `imul` instructions suggest each call site also obfuscates its arguments or return value through a 2-complement/negation layer in addition to the standard hash mix. Resolves and indirect-calls 9 APIs. No direct calls (no shared CRT helpers). 1768 bytes, 375 instructions.

**Evidence**: Rep 0x180073be0 top mnemonics mov=90 movabs=45 imul=42 xor=34 neg=17. Hash seed 0x94d049bb133111eb at 0x180073bf6. 9 indirect calls through r8/r10/rax. Direct_calls=0 - this cluster does not use the shared memcpy/memset intrinsic bridges.

**Adversarial verdict**: `confirmed` — Mnemonic counts match exactly: mov=90, movabs=45, imul=42, xor=34, neg=17, direct=0, indirect=9. Hash seed at 0x180073bf6 confirmed. Caveat on the 'neg-heavy' interpretation: inspection of every neg shows TWO distinct roles — (a) 9/17 negs are the resolve chain `imul reg, r13; mov tbl,[rip+T]; neg r

**Corrected label**: Inline-obf hash-resolved API wrapper (M): 9 indirect calls using NEGATED-INDEX table resolve pattern + signed-16-bit field bounds check on [r14+8..e]

---

### Cluster #6 `0x180161a10` (76 members) — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea) [high] [VERIFIED]

**What it does**: Medium-large hash-resolved API orchestrator that assembles argument blocks on the stack (20 `lea` instructions = many pointer-into-locals addresses) and invokes 22 resolved APIs. Zero direct calls = uses only hash-resolved indirect dispatch, no CRT intrinsic bridges. Several members live adjacent in VA (0x18015xxxx cluster) suggesting a single compilation unit of related API-dispatch orchestrators. 2364 bytes, 475 instructions.

**Evidence**: Rep 0x180161a10 8-push prologue + large stack frame. Top mnemonics mov=106 movabs=84 xor=64 imul=54 lea=20 call=22. Hot constants include 0xe83eba3f6adcff0c, 0xd8bbc13ec6a340e1, 0xc0071ef79d7038fc, 0xbdc933238fb0b148 (per-site mix constants, not the universal seed - the universal seed is also used per inline-obf pattern). Member VAs 0x180152xxx-0x18016bxxx cluster tightly.

**Adversarial verdict**: `confirmed` — All mnemonic counts match exactly: mov=106, movabs=84, xor=64, imul=54, lea=20, call=22, direct=0, indirect=22. Refute-path test: 10 of 22 indirect calls are preceded (within 8 preceding instructions) by a `lea` into an argument register (rcx/rdx/r8/r9), confirming that lea instructions are populati

**Corrected label**: Inline-obf hash-resolved API orchestrator (L): 22 indirect calls, ~half pre-populated via lea-into-arg-reg argument assembly

---

### Cluster #7 `0x1801ebd17` (73 members) — Inline-obf hash-resolved API orchestrator (XL, 4 memcpy + 17 indirect, mem-indirect call targets) [high] [UNCERTAIN]

**What it does**: Large orchestrator that stashes resolved function pointers in stack-local slots and indirect-calls them via `call qword ptr [rsp+N]` rather than via GPR - meaning each invocation reads the already-resolved handler from a fixed local slot. Performs 4 direct memcpys (all to 0x180291f30) interleaved with 17 memory-indirect calls. 4936 bytes, 948 instructions, 406 mov instructions = heavy state-threading through locals. Likely a top-level protocol-handler driver that loads a method-table into local shadow space and invokes selected methods repeatedly.

**Evidence**: Rep 0x1801ebd17: indirect calls like `call qword ptr [rsp+0x228]`, `call qword ptr [rsp+0x220]`, `call qword ptr [rsp+0x1f0]`, `call qword ptr [rsp+0x1d8]`, `call qword ptr [rax+0x20]`. Four direct calls all to 0x180291f30 (MSVC memcpy JT) at 0x1801ec39d / 0x1801ec738 / 0x1801ec941 / 0x1801ecdae. Hash seed 0x94d049bb133111eb at 0x1801ebd2d.

**Adversarial verdict**: `uncertain` — Structural counts confirm: 17 indirect + 4 direct calls (all 4 direct → 0x180291f30 memcpy JT at 0x1801ec39d/0x1801ec738/0x1801ec941/0x1801ecdae — verified). Hash seed at 0x1801ebd2d (implied by presence of 59 movabs). HOWEVER the finding's semantic framing is incomplete: of the 17 indirect calls, o

**Corrected label**: Inline-obf hash-resolved orchestrator (XL): 9 resolved-ptr [rsp+N] calls + 8 COM/vtable-style [rax+0x20..0x4e0] calls + 4 MSVC-memcpy — likely a parser/dispatcher driving a vtable object

---

### Cluster #8 `0x180022706` (72 members) — Inline-obf hash-resolved API wrapper (S, 2 indirect, pair-of-fields input) [high] [REFUTED]

**What it does**: Compact hash-resolved API wrapper that takes an input record whose first two qwords (`[rsi]`, `[rsi+8]`) are loaded and fed into two resolved API calls. 440 bytes, 100 instructions, 0 direct calls, 2 indirect calls. Pattern: receive rsi pointing to {ptr, ptr}, resolve two hashed API pointers, invoke each. Typical of a 'dispatch pair' - e.g. open-handle + query-handle combos.

**Evidence**: Rep 0x180022706 prologue 6-push + `sub rsp,0x38`. `mov r15,[rsi]; mov rbx,[rsi+8]` at 0x180022742/0x180022745. Hash seed 0x94d049bb133111eb at 0x180022719. Two indirect calls: `call r8` at 0x18002279a and `call r10` at 0x1800228ac.

**Adversarial verdict**: `refuted` — Structural claims (size=440B, 100 instrs, 2 indirect, 0 direct, seed 0x94d049bb133111eb at 0x180022719, `call r8` at 0x18002279a, `call r10` at 0x1800228ac) all verified. BUT the semantic interpretation 'pair-of-fields input: ptr, ptr → dispatch pair → open-handle + query-handle combo' is REFUTED by

**Corrected label**: Inline-obf hash-resolved range-processor (S): 2 indirect calls over a [begin,end) iterator pair at [rsi]/[rsi+8]; computes element count via (end-begin)>>stride_log2 and uses it for the second call

---

### Cluster #9 `0x180038620` (70 members) — Inline-obf hash-resolved API wrapper (XS, single indirect, 4x seed re-load) [high] 

**What it does**: Smallest of the import-wrapper family: 301 bytes, 63 instructions, 1 indirect call. Notable for reloading the Murmur-seed `0x94d049bb133111eb` four separate times into rcx (compiler emits each hash round with its own re-materialization rather than keeping it in a register) - clearly compiler-generated inline obfuscation rather than hand-rolled. Resolves one API and calls it. Likely wraps a single simple syscall (e.g. NtClose, GetCurrentProcess). Many members sit in a contiguous VA block (0x18007cd72..0x180081aec = 50 adjacent functions spaced ~0x17e apart), consistent with an auto-generated table of leaf import stubs.

**Evidence**: Rep 0x180038620 constants list has `0x94d049bb133111eb` appearing 4 times at 0x18003862b, 0x180038650, 0x180038661, 0x180038686 (also visible in disassembly). Single `call rax` at 0x180038741 following `mov rax,[rip+0x2be541]; sub rax,r9`. Members include 50 adjacent fns in [0x18007cd72, 0x180081aec].

---

### Cluster #10 `0x18001252c` (38 members) — Inline-obf hash-resolved API wrapper (S, 2 memcpy + 2 indirect) [high] 

**What it does**: Compact hash-resolved API wrapper that resolves two API pointers and sandwiches them around two bulk-memcpy calls to 0x180291f30 (MSVC CRT memcpy JT). Classic shape: call API A, memcpy result into caller buffer, call API B, memcpy result into caller buffer. 786 bytes, 186 instructions. Argument wrangling via 8 push/pop pairs for register preservation around the memcpys.

**Evidence**: Rep 0x18001252c: direct calls to 0x180291f30 at 0x1800126a3 and 0x1800127f7; indirect `call r8` at 0x18001266e and `call r10` at 0x180012791. Hash seed 0x94d049bb133111eb at 0x180012542. Push/pop counts both =8 symmetric.

---

### Cluster #11 `0x18000dd14` (33 members) — Inline-obf hash-resolved API wrapper (XS, 2-reg save prologue, single indirect) [high] 

**What it does**: A leaner import-stub variant with a `push/push/sub/mov` prologue (only 2 callee-saved regs preserved rather than the 6-8 of the standard wrappers). Resolves a single API via the universal hash-mix and indirect-calls it through r10. 311 bytes, 68 instructions. Consistent with wrapping a single lightweight API that does not need the full non-volatile GPR save (so fewer live values across the call).

**Evidence**: Rep 0x18000dd14 prologue sequence `push, push, sub, mov, movabs, mov` (vs the dominant 8-push prologue). Single `call r10` at 0x18000de30. Hash seed 0x94d049bb133111eb at 0x18000dd1d.

---

### Cluster #12 `0x18001dc50` (32 members) — Inline-obf hash-resolved worker fn, called from VMP shells (5 memcpy + 1 indirect, has callers) [high] 

**What it does**: Unique among the top-20 in having non-zero callers_count (2 callers, both C2-style VMP handler shells). These are the inline-obf hash-resolved WORK functions invoked inside VMP handler shells (Cluster #2 family) between the 0x180390039 restore and 0x1803920f4 save bracketing. Each resolves one API via hash-mix, performs up to 5 memcpy-driven buffer shuffles (to 0x180291f30), and returns. 1852 bytes, 355 instructions.

**Evidence**: Rep 0x18001dc50 has callers_count=2 at 0x1803ab01d and 0x1803bdb80 - BOTH are confirmed C2-style VMP handler shells (verified by disasm: `mov rsp,r12; call 0x180390039; call 0x18001dc50; call 0x1803920f4; movabs rax,0x4fc2d725ea8cf968; mov [r12],rax; jmp 0x180c17e70`). Direct calls: one to 0x18022b500 (__chkstk/_alloca_probe) at 0x18001dc61 for the 0x1c0-byte stack frame, four to 0x180291f30 (memcpy JT). Indirect `call rax` at 0x18001e218.

---

### Cluster #13 `0x18019c835` (31 members) — Inline-obf hash-resolved API wrapper (M, 1 memset + 8 indirect, bit-manip heavy) [high] 

**What it does**: Hash-resolved API wrapper distinguished by top-level `imul`/`xor` dominance (51 imul, 49 xor) plus bit-field manipulation (14 `or`, 10 `and`, 10 `shr`) suggesting it packs or unpacks bitfield-encoded arguments before/after each of its 8 indirect API calls. Uses a direct call to 0x1802925d0 (MSVC CRT memset JT) for buffer zero-init rather than memcpy. 1506 bytes, 331 instructions.

**Evidence**: Rep 0x18019c835 top mnemonics: mov=93 imul=51 xor=49 movabs=32 or=14 sub=12 shr=10 and=10. Direct call to 0x1802925d0 (memset JT, verified by `movabs r11, 0x101010101010101; imul r11, rdx; movq xmm0, r11`) at 0x18019cbb2. 8 indirect calls via rax/r10.

---

### Cluster #14 `0x1801d461e` (31 members) — Inline-obf hash-resolved API mega-orchestrator (XXL, 103 calls, tail-jmp exit) [high] 

**What it does**: Large driver function: 6292 bytes, 1278 instructions, 7 direct + 96 indirect calls, tail-jmp terminal. Most direct calls land on 0x1802925d0 (memset JT) for repeatedly zero-initializing output buffers between API invocations. Memory-indirect calls `call qword ptr [rax+N]` indicate method-table/vtable-driven dispatch after resolving a base handle via hash. This is a high-level protocol/state-machine driver that sequences dozens of APIs and tail-jmps to a continuation (not a VMP exit - it is a flat orchestrator ending in a tail-call).

**Evidence**: Rep 0x1801d461e prologue 8-push + large frame. Direct call targets include 0x1802925d0 (memset JT) at 0x1801d48e6 / 0x1801d4ad6 / 0x1801d4ba0 / 0x1801d4e2c / 0x1801d506b. Indirect calls include `call qword ptr [rax+8]` at 0x1801d4737 (vtable-style). 96 total indirect calls - the highest in the top-20.

---

### Cluster #15 `0x1801fbe32` (29 members) — Inline-obf hash-resolved API mega-orchestrator (XXXL, 11KB, 30 direct + 69 indirect) [high] 

**What it does**: Largest cluster-representative in the top-20: 11171 bytes, 2207 instructions, 30 direct + 69 indirect calls. Direct-call targets are a mix of 0x1802925d0 (memset JT) and 0x180291e30 (memcmp helper) - meaning this driver not only initializes and populates buffers but also compares them (likely for verification/check routines). With 843 mov and 108 cmp instructions, this is a top-level verification/state-sequencer that resolves 69 APIs and performs 30 CRT intrinsic operations in a single flat function.

**Evidence**: Rep 0x1801fbe32: first direct calls 0x1801fbead / 0x1801fbebf / 0x1801fbed1 / 0x1801fbf02 all target 0x1802925d0 (memset JT). Another direct call 0x1801fbffa targets 0x180291e30 (verified memcmp by `sub rdx,rcx; cmp r8,8; mov al,[rcx]; cmp al,[rcx+rdx]`). Hash seed 0x94d049bb133111eb at 0x1801fbe59. 2207 instructions - the biggest in this review.

---

### Cluster #16 `0x1801824b8` (29 members) — Inline-obf hash-resolved API wrapper (S, mov-dominated, single indirect) [high] 

**What it does**: Single-API hash-resolved wrapper distinguished by mov-dominance (73 of 189 instructions are mov) and symmetric push=pop=8 - meaning it mostly shuffles data between stack locals and argument registers, resolves one API, invokes it via r10, and returns. 818 bytes. First constant is a non-seed value 0xd8d02ca030e1491d (likely a subtle hash-input key for this particular API) with the universal seed 0x94d049bb133111eb following.

**Evidence**: Rep 0x1801824b8: top mnemonics mov=73 movabs=16 xor=12 shr=11 imul=10 push=8 pop=8. Single `call r10` at 0x1801827d2. Hash seed 0x94d049bb133111eb at 0x1801824fa (preceded by key constant 0xd8d02ca030e1491d at 0x1801824f0).

---

### Cluster #17 `0x18006df56` (29 members) — Inline-obf hash-resolved API wrapper (S, 2 indirect, tail-jmp) [high] 

**What it does**: Compact hash-resolved API wrapper with tail-jmp terminal: resolves two API pointers, calls the first via r8, then uses its return value as context for further hash-mix and the second indirect call via r10 (sometimes as tail-call). 430 bytes, 104 instructions. The intermediate inline-obf sequence after the first `call r8` (visible at 0x18006e03c-0x18006e099 with constants 0xf1c17c8902d8a395, 0xf23ab2aa7acf842b, 0x5a8083b8694dac85) feeds the first API's result through another hash mix before the second call.

**Evidence**: Rep 0x18006df56: indirect `call r8` at 0x18006e026 followed by `mov r14, rax; mov r9,[rdi]; mov rdx,[rdi+0x10]; sub rdx,r9`; then further hash-mixes using multiple movabs constants; `call r10` at 0x18006e0c5. Terminal=jmp. Hash seed 0x94d049bb133111eb at 0x18006df7c.

---

### Cluster #18 `0x1800d3e10` (28 members) — Inline-obf hash-resolved API wrapper (S, 2 indirect, tail-jmp, alt per-site constant) [high] 

**What it does**: Near-twin of Cluster #17 but with different per-site mix constants (first mix constants 0x5b7b86ffb5f6a593 and 0x4bd50a95a0c1b47 appear BEFORE the universal seed, inverting the usual ordering). Same shape: 516 bytes, 120 instructions, 0 direct + 2 indirect calls, tail-jmp terminal. The reordered constant layout is likely a different compiler codegen variant of the same 'resolve-A, feed-into-B, tail-call' wrapper.

**Evidence**: Rep 0x1800d3e10: constants at 0x1800d3e29 = 0x5b7b86ffb5f6a593, 0x1800d3e33 = 0x4bd50a95a0c1b47, 0x1800d3e3d = 0x94d049bb133111eb (seed appears third, not first). `call r8` at 0x1800d3f07; `call r10` at 0x1800d3fbc. Terminal=jmp.

---

### Cluster #19 `0x18010e0ce` (28 members) — Inline-obf hash-resolved API orchestrator (M, 2 memcpy + 12 indirect, neg-heavy) [high] 

**What it does**: Mid-size orchestrator mixing the neg-based obfuscation of Cluster #5 (22 neg instructions) with the memcpy-bracketing of Cluster #10 (2 memcpys to 0x180291f30) around 12 indirect API calls. 2308 bytes, 445 instructions. Resolves 12 API pointers, uses neg-based 2-complement obfuscation when shuffling arguments/returns, and performs 2 memcpys between API calls. Returns normally (terminal=ret).

**Evidence**: Rep 0x18010e0ce: direct calls to 0x180291f30 (memcpy JT) at 0x18010e3cc / 0x18010e5e6. Indirect `call rax` at 0x18010e307, `call r8` at 0x18010e346, `call rax` at 0x18010e35d, `call r10` at 0x18010e417, `call rdx` at 0x18010e454 (etc, 12 total). Top mnemonics show neg=22. Hash seed 0x94d049bb133111eb at 0x18010e0ee.

---

### Cluster #20 `0x18000b1c0` (26 members) — Inline-obf hash-resolved vtable-dispatch wrapper (S, call [rax]/[rax+8]) [high] 

**What it does**: Small hash-resolved wrapper that resolves a BASE pointer via the standard inline-obf hash-mix, then invokes TWO methods from a vtable laid out at that base: `call qword ptr [rax]` (vtable slot 0) followed by `call qword ptr [rax+8]` (vtable slot 1). 472 bytes, 121 instructions, 0 direct + 2 memory-indirect calls. Distinct from the other clusters because the indirect call operand is `qword ptr [rax]`/`qword ptr [rax+8]` (reading through a resolved vtable) rather than directly calling the resolved register. Models a COM-style IUnknown-type 2-method dispatch.

**Evidence**: Rep 0x18000b1c0 indirect calls: `call qword ptr [rax]` at 0x18000b294 and `call qword ptr [rax+8]` at 0x18000b2b0. Top mnemonics unusual: pop=16 (vs push=8) - heavy pop activity around the two method calls. Hash seed 0x94d049bb133111eb at 0x18000b1d6.

---

## Slice: bdll clusters 21-60

**40 cluster findings.** Verify coverage: 8 verified.

### Cluster #21 `0x180126771` (26 members) — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler) [high] [VERIFIED]

**What it does**: Multi-round xorshift-multiply mixer that folds 6-8 baked-in 64-bit salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1 at 0x18012678d-0x1801267b5) with the caller-supplied r8/r9 using the shared multiplier 0x94d049bb133111eb. The 1822-byte body ends with 12 indirect calls, meaning the mixer output is used to index a hashed function-pointer table or to tag the pointer before an indirect call. The sole literal string referenced is W:\?\ at 0x180126b7d, the Win32 DOS-namespace prefix used with NtOpenFile/NtCreateFile, so this cluster is the hashed path-resolution dispatcher for raw volume access.

**Evidence**: 0x18012677d sub rsp,0xA8; 0x18012678d movabs r10,0x64ee5ebc386dc5be; 0x1801267bc movabs rax,0x94d049bb133111eb; string xref at 0x180126b7d -> 0x1803048ea W:\\?\\

**Adversarial verdict**: `confirmed` — Deep-JSON + capstone linear sweep both confirm size=1822, 7 direct + 12 indirect calls, terminal=ret. Constants list verifies all four cited salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1) at the exact cited VAs 0x18012678d-0x1801267ab, plus the shared multiplie

**Corrected label**: Large inline-obf hashed-dispatch orchestrator (DOS-namespace path handler via `\\?\` prefix at 0x1803048ea)

---

### Cluster #22 `0x180011f44` (26 members) — Single-round inline-obf mixer -> one indirect call (hashed trampoline) [high] [VERIFIED]

**What it does**: 203-byte leaf function implementing one round of the shared xorshift-multiply mixer: multiplies its 3rd arg r8 by 0x94d049bb133111eb, extracts a variable 4-bit rotation (shr rcx,0x3c), XORs the high half with the product, then uses the resulting 64-bit value as a pointer/key for a single indirect call. Six additional baked salts (0xb835fb347c4cf383, 0x8d98883c08b9e43b etc.) are mixed in to differentiate this call-site hash from its siblings.

**Evidence**: 0x180011f4c movabs r11,0x94d049bb133111eb; 0x180011f59 imul rsi,r11; 0x180011f67 shr rcx,0x3c; shr r10,cl; one indirect call in deep-JSON

**Adversarial verdict**: `confirmed` — Capstone disasm at 0x180011f44 shows exactly the claimed prologue: push rsi; sub rsp,0x20; mov r9,rcx; movabs r11,0x94d049bb133111eb; imul rsi,r11; shr r10,0x20; mov rcx,rsi; shr rcx,0x3c; shr r10,cl - standard xorshift-multiply mixer round. Function ends with ret at 0x18001200e, size=203 (matches d

**Corrected label**: Single-round obf mixer + bounded key compare -> one hashed indirect dispatch

---

### Cluster #23 `0x1800263e2` (26 members) — Two-call inline-obf trampoline (hash-tagged pair dispatcher) [high] [VERIFIED]

**What it does**: 431-byte mixer that consumes four args plus an extra from [rsp+0xA8], runs several rounds of the 0x94d049bb133111eb xorshift-multiply mixer, and then performs two indirect calls - typical shape of an obfuscated callback-pair invoker (e.g. cbPre(ctx); cbPost(ctx)). The 11 movabs instructions carry per-site salts (0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc).

**Evidence**: 0x180026406 movabs rax,0x94d049bb133111eb; 0x180026413 imul rbp,rax; 0x18002641a shr rdx,0x20; 0x180026421 shr rcx,0x3c; 2 indirect calls

**Adversarial verdict**: `confirmed` — Deep JSON: size=431, 0 direct + 2 indirect calls, 11 constants including every cited salt (0x94d049bb133111eb, 0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc) at exact cited VAs. Capstone shows two indirect calls at 0x18002649d (call r14) and 0x18002654e (call r10), e

**Corrected label**: Two-callback obf dispatcher: per-element visitor loop + finalizer (hashed pair)

---

### Cluster #24 `0x18006ece6` (22 members) — Multi-callback inline-obf state machine (8 hashed callbacks) [high] [VERIFIED]

**What it does**: 1955-byte, 415-instruction body heavy on imul/xor/neg/sub that runs the xorshift-multiply mixer with input multipliers 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68 and produces 8 hashed pointer targets invoked via indirect calls. The neg bursts imply branch-free sign-tagging of pointers (XOR-mask then subtract) used to hide the real function addresses until the moment of the call.

**Evidence**: 0x18006ecfe movabs rdx,0x94d049bb133111eb; top_mnemonics mov:103 imul:49 xor:42 neg:15; 8 indirect calls in deep-JSON

**Adversarial verdict**: `confirmed` — Deep JSON: size=1955, 415 insns, 0 direct + 8 indirect calls, terminal=ret. Top_mnemonics confirms mov:103 imul:49 xor:42 neg:15 as cited. Capstone verifies all four cited input salts (0xba8ee149eca6fcad at 0x18006ef35, 0xf71ef7c3038a0afa at 0x18006ef48, 0x9971d2475b44e22f at 0x18006ef56, 0x74cba445

**Corrected label**: Multi-callback obf state machine (8 hashed indirect targets; mixes abs-idiom negs with pointer-unmask negs)

---

### Cluster #25 `0x180219721` (20 members) — Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp) [high] [VERIFIED]

**What it does**: 2983-byte, 590-instruction routine that first unmasks 15-20 hashed callback pointers via the shared 0x94d049bb133111eb mixer (movabs x86), stashes them on the 0x4F8-byte stack frame, then fans out to 29 indirect call sites and one direct call before tail-jumping. Typical of a per-tick or per-event handler coordinator where each callback represents a step in a telemetry or anti-cheat probe sequence.

**Evidence**: 0x18021972d sub rsp,0x4F8; 0x18021973a movabs rax,0x94d049bb133111eb; 29 indirect + 1 direct call

**Adversarial verdict**: `confirmed` — Deep JSON authoritatively reports size=2983, 590 insns, 1 direct + 29 indirect calls, terminal=jmp. Capstone linear sweep hits a ret at 0x180219f08 after 414 insns, but that is only the first return - remaining 176 insns are reached via the 23 test/jcc branches (top_mnemonics `test:23 cmp` = clear C

**Corrected label**: Large inline-obf fan-out dispatcher (~29 hashed callbacks, tail-jmp exit)

---

### Cluster #26 `0x180197ab6` (19 members) — Inline-obf hashed-vtable dispatcher (24-slot) [high] [VERIFIED]

**What it does**: 2249-byte routine whose first act is to materialise three large 64-bit keys (0xe874dc8897b2ab23 at +0x16, 0x6c26ae14814e8fc3 at +0x20, 0x94d049bb133111eb at +0x2A) and fan them through 53 imul/43 xor ops to reconstruct a 24-entry vtable in registers/stack; it then issues 24 indirect calls and tail-jumps out. Characteristic of EAC's object-oriented module layer where virtual-call targets are stored as salted hashes.

**Evidence**: 0x180197acc movabs r15,0xe874dc8897b2ab23; 0x180197ae0 movabs rax,0x94d049bb133111eb; 24 indirect + 0 direct calls; terminal jmp

**Adversarial verdict**: `confirmed` — Deep JSON: size=2249, 466 insns, 0 direct + 24 indirect calls, terminal=jmp. Constants list confirms the three materialised 64-bit keys the agent cited at the exact VAs: 0xe874dc8897b2ab23 at 0x180197acc (offset +0x16), 0x6c26ae14814e8fc3 at 0x180197ad6 (+0x20), 0x94d049bb133111eb at 0x180197ae0 (+0

**Corrected label**: Inline-obf hashed-dispatch tail-jmp coordinator (24 indirect callbacks; vtable-style unrolled dispatch, plausible)

---

### Cluster #27 `0x1800a25a2` (18 members) — Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls) [high] [VERIFIED]

**What it does**: The second-largest function in the DLL at 13322 bytes / 2457 insns, with a 0x7F8 stack frame that saves XMM6. It materialises six baked keys (0xf5e45916a7daa0dc, 0xf244f3edfddd0441, 0xf0fca9280e57569e, 0xc431ecb869967587, 0x78ab53e3f1490ae4, 0x4bce23d5919ddb33) plus the shared 0x94d049bb133111eb multiplier, then performs 29 direct and 56 indirect calls - this is the top-level state machine that drives an entire subsystem (likely module init / probe orchestration).

**Evidence**: 0x1800a25ad sub rsp,0x7F8; 0x1800a25b5 movaps [rsp+0x7E0],xmm6; 0x1800a260c movabs rax,0x94d049bb133111eb; 85 total calls

**Adversarial verdict**: `confirmed` — Deep JSON: size=13322, 2457 insns (2nd largest fn in DLL as claimed), 29 direct + 56 indirect calls (total 85), terminal=jmp. All six cited keys verified at exact cited VAs: 0xf5e45916a7daa0dc@0x1800a25d0, 0xf244f3edfddd0441@0x1800a25da, 0xf0fca9280e57569e@0x1800a25e4, 0xc431ecb869967587@0x1800a25ee

**Corrected label**: Mega-orchestrator / module-manager (13.3 KB, 85 calls, branchy state machine with xmm6-preserving 0x7F8 frame)

---

### Cluster #28 `0x1801f8097` (18 members) — Pure-arithmetic inline-obf hash block (no calls, 689 insns) [medium] [REFUTED]

**What it does**: 2916-byte, 689-instruction body with zero calls, zero IAT, and no 0x94d049bb133111eb constant - instead it uses its own multipliers (0xfc4e0cd1b8a2bbf9, 0xf9b84cddd7b0a757, 0x7a4303aa7f293314, 0x76420da774ab79d3, 0x5fdf0e8f239f6708). Heavy mov:278, xor:90, imul:49, shl:28, shr:20 with no control flow out = a complete block cipher / keyed hash computation, almost certainly the inline body of a cryptographic primitive (custom SipHash-style PRF or a per-session subkey schedule).

**Evidence**: direct_calls_count=0 indirect_calls_count=0 iat_refs=[]; 0x1801f80b4 movabs rbx,0xfc4e0cd1b8a2bbf9; mov:278 imul:49 xor:90 shl:28

**Adversarial verdict**: `refuted` — The specific negative claim `no 0x94d049bb133111eb constant - instead it uses its own multipliers` is FALSE: the constants list in the deep JSON explicitly contains `['0x1801f80e6', '0x94d049bb133111eb']`. The shared multiplier IS present at offset +0x4F into the function. All five of the `own multi

**Corrected label**: Pure-arithmetic inline-obf hash/mixer block (no calls, 689 insns; uses shared 0x94d049bb133111eb multiplier plus local salts; crypto-primitive vs. chained-subkey-mixer interpretation is unresolved)

---

### Cluster #29 `0x180270a80` (18 members) — Compression/LZ decoder inner function (GS-cookie + prefetcht0 window-copy) [medium] 

**What it does**: 2365 bytes, 604 insns, located in the un-obfuscated library region 0x180240000-0x180280000. Opens with the MSVC /GS cookie (mov rax,[rip+0x99565]; xor rax,rsp; mov [rsp+0x1B0],rax), then walks a context struct at r11/rcx with offsets +8,+34,+60. The 21 prefetcht0 instructions plus the tight add/cmp/jae/jne profile are diagnostic of an LZ/Huffman decoder's hash-chain lookup or match-copy inner loop; the recurring magic 0xcf1bbcdcbb000000 is a per-library constant embedded in the hash table/state.

**Evidence**: 0x180270a94 mov rax,[rip+0x99565]; 0x180270a9b xor rax,rsp; prefetcht0=21; constants all 0xcf1bbcdcbb000000; no obf multiplier

---

### Cluster #30 `0x1800084c1` (17 members) — Medium leaf inline-obf mixer (1 indirect call tail) [high] 

**What it does**: 322-byte, 71-instruction leaf that performs the canonical xorshift-multiply round (movabs rdx,0x94d049bb133111eb; imul; shr 0x20; shr 0x3c; variable rot; xor) with one additional salt 0x8fcf286fde7b0050, then performs a single indirect call on the mixer output. The 17 members are siblings each carrying different salts (0x9353ea71ea3a5cf7, 0x90e1c57ba9447026) but identical mixer shape.

**Evidence**: 0x1800084d4 movabs rdx,0x94d049bb133111eb; 0x1800084e1 imul r8,rdx; 0x1800084ef shr rcx,0x3c; shr rdi,cl; 1 indirect call

---

### Cluster #31 `0x180190cc1` (16 members) — Mid-size multi-round inline-obf mixer (2 indirect calls) [high] 

**What it does**: 1801-byte, 460-instruction routine that executes ~5 rounds of the 0x94d049bb133111eb mixer with per-site salts (0x9d2b2aa4a668b902, 0xb3bc05657e3b703, 0xd5c3ca0021f0e717, 0xb4118820718efb2), interspersing 44 add/22 cmp/18 lea/15 movzx to walk a byte buffer, then takes 2 indirect calls. Shape consistent with a hashed byte-stream validator (e.g. verify-signature or decode-and-dispatch).

**Evidence**: 0x180190cd3 movabs rax,0x94d049bb133111eb; top_mnemonics mov:123 xor:64 imul:48 add:44 movzx:15; 2 indirect calls

---

### Cluster #32 `0x180079fa9` (16 members) — Small 2-round inline-obf mixer tail-call trampoline [high] 

**What it does**: 328-byte, 69-instruction leaf: runs two rounds of the shared mixer (one movabs x3 plus 0xd945e5167d126e78, 0xcede280595297e50, 0x6d69ddce9480c96b, 0xf6e654aa11ebb108 as salts) and tail-jumps to a resolved target via jmp through one of two indirect call/jmp sites. Terminal jmp distinguishes it from cluster 30's ret.

**Evidence**: 0x180079fb3 movabs rax,0x94d049bb133111eb; 0x180079fc0 imul rdx,rax; 0x180079fce shr rcx,0x3c; terminal=jmp

---

### Cluster #33 `0x180011a72` (15 members) — Mixed direct+indirect inline-obf helper (5 direct + 2 indirect calls) [medium] 

**What it does**: 765-byte, 184-instruction routine that materialises three salts 0xf32e2634254e151d, 0xcd73077be34d7424, 0xcd4419f4915f21d5 plus 0x94d049bb133111eb, then performs 5 direct calls to sibling helpers and 2 indirect calls. With callers=2, each member of this cluster is itself a helper used in a tight call chain - likely field-serialiser / telemetry emitter chained from a higher orchestrator.

**Evidence**: 0x180011a8d movabs rax,0xf32e2634254e151d; 0x180011a97 movabs r15,0xcd73077be34d7424; direct=5 indirect=2 callers=2

---

### Cluster #34 `0x180181ad2` (14 members) — 4-way inline-obf hashed dispatcher [high] 

**What it does**: 657-byte, 159-instruction routine with the 0x94d049bb133111eb mixer and per-site salts 0x9f94789890338230, 0x554ffbf1a39c4b1, 0x44851ecda74fc3da, 0xdb98431907e479d3, producing four hashed pointers that are invoked via 4 indirect calls. Classic shape of an inline-obfuscated vtable-of-4 invoker.

**Evidence**: top_mnemonics mov:62 pop:16 movabs:15 imul:11 xor:10; 4 indirect calls; terminal ret

---

### Cluster #35 `0x18022d1e0` (14 members) — MSVC rep-cmpsw/cmpsd/movsb intrinsic thunk (10-insn stub) [high] 

**What it does**: Trivial 19-byte wrapper: push rsi; push rdi; mov rsi,[r8]; mov rdi,[r9]; cmpsw [rsi],[rdi]; mov [r8],rsi; mov [r9],rdi; pop rdi; pop rsi; ret. These are the thunk bodies MSVC emits for the __cmpsw / __cmpsd / __movsb string intrinsics, used by the compression library in the 0x180240000-0x180280000 region for buffer comparison and copy. All 14 cluster members are nearly identical 10-insn stubs located in CRT-flavoured code pages (0x18022c-0x18022d, 0x180291f20).

**Evidence**: 0x18022d1e8 cmpsw word ptr [rsi],word ptr [rdi]; 0x18022d208 cmpsd dword ptr [rsi],[rdi]; 10 insns per member

---

### Cluster #36 `0x180394a93` (14 members) — VMProtect inter-handler bridge / register-restore trampoline [high] 

**What it does**: Tiny 10-instruction bridge that pops a saved native register from the VM-context block at [r12+0x1a0], stores a 16-byte xmm1 pair from [r12+0x180] into the user-supplied pointer, zeroes the slot, and jmp rbp into the next native island. Exactly the shape of a VMProtect handler-exit stub that transitions between virtualised regions. All 14 members live in the known VMP region 0x180392000-0x18040a000 (0x1803aa6bb, 0x1803e9449, 0x180409dc7 etc).

**Evidence**: 0x180394a93 mov rbp,[r12+0x1a0]; 0x180394aa3 movups xmm1,[r12+0x180]; 0x180394ac2 jmp rbp; all members in VMP page range

---

### Cluster #37 `0x1800919d9` (13 members) — Large multi-round inline-obf dispatcher (16 indirect, tail-jmp) [high] 

**What it does**: 3542-byte, 736-instruction orchestrator-size helper: materialises salts 0x2a957ad47aa85285, 0xc7a42eb05a270177, 0x1d5af454275da437, 0xd4a256303d6a9dcc with the shared 0x94d049bb133111eb multiplier through 88 movabs / 65 xor / 63 imul; fans out via 16 indirect calls and tail-jumps. Behaves as a sibling of cluster 25 one size tier smaller - a per-event handler dispatcher.

**Evidence**: 0x1800919fa movabs rdx,0x94d049bb133111eb; movabs:88 imul:63 xor:65; 16 indirect calls; terminal jmp

---

### Cluster #38 `0x180249db0` (13 members) — Compression/LZ library large function (0xcf1bbcdc hash state, GS-cookie region) [medium] 

**What it does**: 2853-byte, 762-instruction routine in the 0x180249000 third-party library region. Uses two 0xcf1bbcdcb7a56463 / 0xcf1bbcdcbb000000 state constants, no obf multipliers, and heavy cmp:85/add:61/lea:56/jae:21 - characteristic of compressor outer-loop control (block-boundary / symbol-dispatch). Called from 1 caller and makes 4 direct calls to sibling library helpers; same library family as clusters 29, 48, 53, 58, 59.

**Evidence**: 0x180249dcb mov rax,[rcx+0x70]; constants 0xcf1bbcdcb7a56463 / 0xcf1bbcdcbb000000; 4 direct 0 indirect; in 0x180240000 library range

---

### Cluster #39 `0x1800846f2` (12 members) — Small inline-obf tail-call trampoline (1 indirect, jmp terminal) [high] 

**What it does**: 266-byte, 71-instruction leaf: xorshift-multiply mixer with the 0x94d049bb133111eb multiplier and salts 0x8ea69548e4d16323, 0x612d24ea52b9589, 0xa802282fbfea101c, 0x829ec7fcb5354fa9, computes one hashed pointer and tail-jumps via a single indirect jmp. Identical semantic to cluster 32 but with a different push-pop balance.

**Evidence**: top_mnemonics mov:21 push:7 pop:7 movabs:6 imul:6 xor:5; terminal=jmp; 1 indirect call

---

### Cluster #40 `0x180106442` (11 members) — Non-frame leaf inline-obf mixer (sub-rsp prologue, 1 indirect call) [high] 

**What it does**: 193-byte, 40-instruction leaf with sub rsp,0x48; mov; movabs; mov prologue - doesn't save non-volatile GPRs, so it's the smallest/leafiest shape of the mixer family. Runs one round of 0x94d049bb133111eb mixer with salts 0x625dd297848bbc74, 0xe648d015d90de1b1, 0x8830474b11631d6c, 0x168a32f5e69cf907 and ends in one indirect call.

**Evidence**: 0x180106442 sub rsp,0x48; 0x180106449 movabs r9,0x94d049bb133111eb; 0x180106464 shr rcx,0x3c; shr rax,cl; 1 indirect

---

### Cluster #41 `0x180177d4e` (9 members) — Tiny leaf inline-obf mixer (181B, 1 indirect call) [high] 

**What it does**: 181-byte, 38-instruction near-minimal mixer: sub rsp,0x28; mov rax,rcx; movabs rdx,0x94d049bb133111eb; imul r11,rdx; the standard shr 0x20 / shr 0x3c / variable-rot / xor; imul; xor with original input. One indirect call; essentially the inlined resolve_and_call primitive used thousands of times in the DLL.

**Evidence**: 0x180177d55 movabs rdx,0x94d049bb133111eb; 0x180177d62 imul r11,rdx; 0x180177d70 shr rcx,0x3c; shr r10,cl; xor r10,r11; 1 indirect

---

### Cluster #42 `0x180048740` (9 members) — Mid-size inline-obf dispatcher (5 indirect, tail-jmp) [high] 

**What it does**: 1150-byte, 264-instruction dispatcher with heavy xor:41/imul:32/movabs:22/cmp:20/je:11/jne:9 - a mixer-plus-decision-tree that produces 5 hashed callbacks reached via indirect call/jmp. Salts: 0x80ed6a117d4cd8fd, 0xa0ddabdabd513ff4, 0xd4e9f62e47021f75, 0xcd1e0ecaa86c4476.

**Evidence**: top_mnemonics xor:41 imul:32 movabs:22 cmp:20 je:11 jne:9; 5 indirect calls; terminal jmp

---

### Cluster #43 `0x18018bbbc` (9 members) — Pure inline-obf mixer (no calls, 117 insns) [high] 

**What it does**: 438-byte, 117-instruction leaf with zero direct or indirect calls. Runs the 0x94d049bb133111eb xorshift-multiply mixer with 11 movabs / 15 imul / 15 xor / 15 shr and salts 0x4a09eff1b3e68378, 0x705d68873b34d687, 0x8a43afc7a6a32ba, 0x9423f44c92ce400d. This is a keyed hash that returns a value in a register - used by other inline-obf sites to compute a static hash constant at runtime (anti-string).

**Evidence**: direct_calls_count=0 indirect_calls_count=0; top_mnemonics imul:15 shr:15 xor:15 movabs:11; constants begin with 0x94d049bb133111eb

---

### Cluster #44 `0x18004f2c4` (9 members) — Large inline-obf fan-out dispatcher (10 indirect, tail-jmp) [high] 

**What it does**: 2096-byte, 432-instruction dispatcher: 74 movabs chain unmasks 8-10 hashed callback pointers with salts 0xf0568850d52720dd, 0xc8eaeb6235407f9f, 0x9e08127f6b492626, 0x4ded588af2faaa93 and the shared 0x94d049bb133111eb, then issues 2 direct and 10 indirect calls before tail-jumping. Scaled-up sibling of cluster 42.

**Evidence**: 0x18004f2da movabs rdx,0x94d049bb133111eb; top_mnemonics movabs:74 imul:56 xor:54; 2 direct + 10 indirect calls; terminal jmp

---

### Cluster #45 `0x180223bf1` (9 members) — Inline-obf helper callee (callers=4, 1 direct call) [medium] 

**What it does**: 758-byte, 184-instruction helper reached by 4 callers - unusual for the family. Runs the 0x94d049bb133111eb mixer with salts 0x7e645a74a68e0ebe, 0xf8802a0964b1dfd0, 0xc52f698c13ea9694, 0x5dc3089d561a9f7d and performs 1 direct call to a sibling helper. Multiple callers imply this is a shared sub-primitive (e.g. shared keyed hasher used by several outer dispatchers).

**Evidence**: callers=4 direct=1 indirect=0; 0x180223bf1 push r15..rbx; movabs with 0x94d049bb133111eb family constants

---

### Cluster #46 `0x1800d0e58` (9 members) — Mid inline-obf 2+2 dispatcher [high] 

**What it does**: 1066-byte, 227-instruction mixer with large salts 0xdf3ed23fc487a9fe, 0xcd62bf6390225d89, 0xb1fe7ec953a2cab3, 0x52d4a998b1643a73 materialised in r10/rdi/r15 by three leading movabs, then 2 direct + 2 indirect calls, terminal jmp. Mid-tier shape similar to cluster 44 but smaller.

**Evidence**: 0x1800d0e6e movabs r10,0xdf3ed23fc487a9fe; 0x1800d0e78 movabs rdi,0xcd62bf6390225d89; 2 direct + 2 indirect; terminal jmp

---

### Cluster #47 `0x18023c5f0` (9 members) — Stack-argument-forwarding thunk (shuffles 7+ stack args, tail-calls one callee) [high] 

**What it does**: 107-byte, 19-instruction thunk with prologue sub rsp,0x68 and a mov-chain that reads 7 stack-passed parameters from [rsp+0x90]..[rsp+0xC0] and re-lays them onto [rsp+0x20]..[rsp+0x58] (home + extra), then calls 0x18023ec10 and returns. This is a varargs / wide-argument shim - the compiler emits it when calling an inner function with more-than-register params. All 9 members have the same shape and most are in the stdlib-like region 0x18023c000-0x180276000.

**Evidence**: 0x18023c5f0 sub rsp,0x68; mov eax,[rsp+0xC0]; mov [rsp+0x58],eax; ... 0x18023c651 call 0x18023ec10; 0x18023c65a ret; top_mnemonics mov:15 sub:1 call:1 add:1 ret:1

---

### Cluster #48 `0x180264070` (9 members) — Compression/LZ decoder inner loop (prefetcht0, GS-cookie) [medium] 

**What it does**: 1599-byte, 426-instruction function in the 0x180264000 library region - opens with GS-cookie (mov rax,[rip+0xA5F75]; xor rax,rsp; mov [rsp+0x160],rax), walks a context struct via [rcx+0x70] / [rcx+0x38] / [rcx+0x34] and performs 17 prefetcht0 ops. Same library family as clusters 29, 38, 53, 58; this is a window-copy or hash-chain-probe inner loop. One direct call to a sibling leaf; 6 callers suggest it is a hot leaf of the decoder.

**Evidence**: 0x180264084 mov rax,[rip+0xA5F75]; 0x18026408b xor rax,rsp; prefetcht0=17; constants 0xcf1bbcdcbb000000; callers=6

---

### Cluster #49 `0x180199dad` (8 members) — Large inline-obf dispatcher (19 indirect, tail-jmp) [high] 

**What it does**: 2702-byte, 548-instruction orchestrator with salts 0xf91d630980f7e12d, 0xd1a6315b72acea8f, 0xab2d8c806e815e78, 0xfe6ab35fa0f06ee6 plus the shared 0x94d049bb133111eb; 70 movabs materialise 15-19 hashed callbacks that fan out via 2 direct + 19 indirect calls. Sits structurally between clusters 25 (29 indirect) and 37 (16 indirect).

**Evidence**: 0x180199dcb movabs r8,0xf91d630980f7e12d; movabs:70 imul:79 xor:74; 2 direct + 19 indirect; terminal jmp

---

### Cluster #50 `0x1800e6886` (8 members) — 3-round inline-obf mixer (3-register prologue, 1 indirect call) [high] 

**What it does**: 578-byte, 117-instruction mixer with push rsi; push rdi; push rbx; sub rsp prologue (saves only 3 GPRs). Uses the 0x94d049bb133111eb multiplier with three extra salts 0xe489fc3f715c28f, 0x4e5eca92ce103299, 0xb93af3dad1a18664, 0x2f221810862e67de and produces 1 hashed indirect call. Smaller/thinner sibling of cluster 30.

**Evidence**: 0x1800e6890 movabs rax,0x94d049bb133111eb; 0x1800e689a imul r10,rax; 0x1800e68ab shr rcx,0x3c; shr rsi,cl; 1 indirect

---

### Cluster #51 `0x18014cb8c` (8 members) — Pure inline-obf mixer with byte-level ops (no calls, 153 insns) [high] 

**What it does**: 647-byte, 153-instruction call-free mixer with 13 movzx / 12 cmp / 7 shl / 6 or - indicates byte-by-byte accumulation into a 64-bit state. Runs the 0x94d049bb133111eb mixer with salts 0xdd050de91140df6d, 0xdd99f93c4022726d, 0x7efab3304c3405f1, 0x5cf14cf302a0a7df. Looks like a keyed string-hash function (consumes a byte array, returns a 64-bit hash).

**Evidence**: 0x18014cb95 movabs rdi,0xdd050de91140df6d; 0x18014cb9f movabs r10,0x94d049bb133111eb; direct=0 indirect=0; movzx:13 shl:7 or:6

---

### Cluster #52 `0x1801f8bfb` (8 members) — Mid inline-obf 1+1 dispatcher (4-salt mixer, 1 direct + 1 indirect call) [high] 

**What it does**: 912-byte, 210-instruction routine with the shared 0x94d049bb133111eb mixer plus salts 0x3f685461d8ba291c, 0x68837c0c8f52248c, 0xbacb68346fc8683, 0x5968af66e51af74f; makes exactly one direct call to a sibling and one indirect call on the mixer output, then ret.

**Evidence**: 0x1801f8c17 movabs rax,0x94d049bb133111eb; 1 direct + 1 indirect; push 8 / pop 8

---

### Cluster #53 `0x180241ec0` (8 members) — Compression library mid-size function (0xcf1bbcdc family, GS-cookie region) [medium] 

**What it does**: 2087-byte, 546-instruction routine in the 0x180241000 library region with prologue mov [rsp+0x10],rbx; mov [rsp+0x18],r8; push rbp..r15; sub rsp,0x90. Reads a context struct via [rcx+0x70]/[rcx+0x108]/[rcx+0x114]/[rcx+0x100] - typical of a stateful decoder or parser. Uses 0xcf1bbcdcbb000000 as the sole hot constant family. 4 direct calls, no indirect. Sibling of clusters 29/38/48/58.

**Evidence**: 0x180241ec0 mov [rsp+0x10],rbx; 0x180241eea mov r10d,[rcx+0x114]; constants 0xcf1bbcdcbb000000 x5; 4 direct 0 indirect

---

### Cluster #54 `0x1800909a4` (7 members) — Large inline-obf fan-out orchestrator (4 direct + 14 indirect) [high] 

**What it does**: 3696-byte, 719-instruction orchestrator-tier routine with 132 movabs and 102 imul - the salt materialisation uses 0x492faf039c530782, 0x47c938014b557513, 0x83ee84b8e7586777, 0x88acb4733e977e60 plus the shared 0x94d049bb133111eb. Produces 14 hashed callback invocations alongside 4 direct calls to sibling helpers. Mid-weight orchestrator (between clusters 27 and 37).

**Evidence**: 0x1800909b7 movabs rax,0x492faf039c530782; 0x1800909c1 movabs rdx,0x94d049bb133111eb; movabs:132 imul:102; 4 direct + 14 indirect; terminal jmp

---

### Cluster #55 `0x1800cf62d` (7 members) — Small 2-round inline-obf mixer (push rsi + sub rsp, 1 indirect) [high] 

**What it does**: 181-byte, 42-instruction leaf mixer: push rsi; sub rsp,0x20; movabs rsi,0xcf8b081564ee946b; movabs r10,0x94d049bb133111eb; imul rdx,r10; the standard shr 0x20 / shr 0x3c / variable rot / xor. One indirect call. Salts: 0x96337b191989b63e, 0xca4268dfc37651a3, 0xf5843d7fff714d80.

**Evidence**: 0x1800cf635 movabs rsi,0xcf8b081564ee946b; 0x1800cf63f movabs r10,0x94d049bb133111eb; 0x1800cf65a shr rcx,0x3c; 1 indirect; terminal ret

---

### Cluster #56 `0x18018bf5e` (7 members) — Mid-size inline-obf dispatcher (5 indirect, tail-jmp, cmp-heavy) [medium] 

**What it does**: 928-byte, 233-instruction dispatcher that is cmp-dominant (15 cmp / 8 je) with the 0x94d049bb133111eb mixer and salts 0x88db50ea7fdf8a9b, 0x229787209699d34c, 0xa912224a79097e3d, 0xdfd4e55652373f79. The cmp/je profile indicates a small switch over an enum before dispatching to one of 5 hashed callbacks.

**Evidence**: 0x18018bf76 movabs rax,0x94d049bb133111eb; cmp:15 je:8; 5 indirect; terminal jmp

---

### Cluster #57 `0x18014cf43` (7 members) — Medium 2-round inline-obf mixer (3-register prologue, 1 indirect) [high] 

**What it does**: 425-byte, 102-instruction mixer: push rsi; push rdi; push rbx; sub rsp,0x30. Runs the 0x94d049bb133111eb mixer on r8 with salts 0x3f3bba641268a0d7, 0x25f2a744ea8fda31, 0x1c7854249f5d13e9, 0xb4b02f3720320612 and makes one indirect call. Sibling of clusters 41/50/55 at a different size tier.

**Evidence**: 0x18014cf50 movabs r9,0x94d049bb133111eb; 0x18014cf5d imul r10,r9; 0x18014cf6b shr rcx,0x3c; 1 indirect

---

### Cluster #58 `0x18025ea60` (7 members) — Compression library top-level orchestrator (37 direct calls, 51 jmp) [medium] 

**What it does**: 3715-byte, 1055-instruction function in the un-obfuscated library region. Opens with the compact calling-convention spill mov [rsp+0x20],r9; mov [rsp+0x18],r8; mov [rsp+0x10],rdx; push rbp,rbx,rsi,rdi,r12..r15; lea rbp,[rsp-0x17]; sub rsp,0x98 and makes 37 direct calls (no indirects) with 51 jmp instructions - a classic hand-written state machine orchestrator, fanning out across cluster-38/48/53-type helpers. Uses the 0xcf1bbcdcb7a56463 / 0xcf1bbcdcbf9b0000 constant family. This is the public entrypoint of the embedded library.

**Evidence**: 0x18025ea7b lea rbp,[rsp-0x17]; 37 direct 0 indirect; jmp:51 call:37; constants 0xcf1bbcdcb7a56463 / 0xcf1bbcdcbfa56300 / 0xcf1bbcdcbf9b0000

---

### Cluster #59 `0x1802797e0` (7 members) — Compression library mid orchestrator (6 direct, no indirect, no obf) [medium] 

**What it does**: 2429-byte, 628-instruction function in the 0x180279000 range with the same calling-convention-spill prologue as cluster 58 but shorter: 6 direct calls, no indirects, no obf multiplier. cmp:69/add:54/lea:45/jae:23/jne:18 is the typical outer-loop shape of a block decoder. Second-tier orchestrator peer of cluster 58.

**Evidence**: 0x1802797e0 mov [rsp+?],r9/r8/rdx (arg spill); 6 direct 0 indirect; top_mnemonics cmp:69 jae:23 jne:18; no 0x94d049bb constant

---

### Cluster #60 `0x1801906a3` (6 members) — Tiny inline-obf mixer (push rsi only, no call, tail-jmp) [high] 

**What it does**: 130-byte, 31-instruction near-minimal mixer: push rsi; a shift+or to combine two inputs (shl r11,0x2A; or r11,r9); movabs rdx,0x94d049bb133111eb; the canonical shr 0x20 / shr 0x3c / variable-rot / xor sequence; then tail-jumps. No direct or indirect calls at all - the tail-jmp is a pure jmp to a fixed target (resolved at link time). Salts 0xa0d8c96b9fd891e0, 0x406fe5c0429bbc3e, 0x2d191aab816d3a82.

**Evidence**: 0x1801906b2 shl r11,0x2A; or r11,r9; 0x1801906b9 movabs rdx,0x94d049bb133111eb; 0x1801906c6 imul r9,rdx; direct=0 indirect=0; terminal=jmp

---

## Slice: bdll clusters 61-120

**60 cluster findings.** Verify coverage: 8 verified.

### Cluster #61 `0x18021569e` (6 members) — inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect) [high] [VERIFIED]

**What it does**: Each function pushes all 8 non-volatile regs, allocates a large frame (0xe8..0xf8), runs the inline-obf mixer on the first argument to derive a selector key, reads TEB (gs:[0x30]) once, then dispatches through 10-14 indirect function pointers loaded from the caller-supplied context block. Classic obfuscated virtual-dispatch trampoline that resolves callees at runtime from a per-object vtable.

**Evidence**: 0x1802156b4 movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rsi,0x20; shr rsi,cl; xor rsi,rdx; imul rsi,rax (canonical inline-obf mixer). gs:[0x30] TEB access at 0x1802156ea. 14 indirect calls through rax/r8/r9/qword[rsp+...].

**Adversarial verdict**: `confirmed` — 8 GPR pushes + sub rsp,0xf8 + canonical 0x94d049bb133111eb mixer (imul/shr 0x20/shr 0x3c/shr cl/xor/imul/xor) + TEB read gs:[0x30] at 0x1802156ea + indirect call r8 (r8 = [rip+off]-mixed) at 0x180215753. All refute-path markers present.

---

### Cluster #62 `0x18013a602` (6 members) — inline-obf leaf with 2 indirect calls [high] [VERIFIED]

**What it does**: Each is an inline-obfuscated mid-sized routine (~130 insns, 541B) that mixes a 64-bit input argument through the 0x94d049bb constant, derives a shift count from the mix, and uses the mixed value to compute offsets/selectors into a parameter block before invoking 1-2 indirect callees. The pop/xor ratio (16 pop, 11 xor) is a signature of full 8-register save+restore wrapping obfuscated logic.

**Evidence**: 0x18013a625 movabs rax,0x94d049bb133111eb; imul r10,rax; shr r11,0x20; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi (standard mixer). Followed by imul ecx,r11d,-0x5c (constant-folded obf step).

**Adversarial verdict**: `confirmed` — 8 GPR pushes, mixer movabs 0x94d049bb133111eb at 0x18013a625 with full imul r10,rax; shr r11,0x20; shr rcx,0x3c; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi sequence. imul ecx,r11d,-0x5c constant-folded post-step at 0x18013a659 confirmed verbatim.

---

### Cluster #63 `0x18000bcfa` (6 members) — SHA-1 block compression with CPUID feature probe (inline-obf header) [high] [VERIFIED]

**What it does**: Scalar fallback implementation of SHA-1 block compression. The prologue mixes its SHA state pointer/length argument through the standard inline-obf mixer, then issues cpuid (likely to decide between SSE/AVX accelerated paths and this scalar body). The main body is a fully-unrolled 80-round SHA-1 compression operating on 16 big-endian 32-bit input words (16 bswap ops confirm one load per message word) and the 5-word state (a,b,c,d,e) using rol-based mixing + ADD-based round aggregation. No direct or indirect calls, no callers: dispatched via function pointer from a crypto vtable.

**Evidence**: 0x18000bd13 movabs r9,0xedda79941a18f147 (mixer); 0x18000bd6d xchg rbx,r10; 0x18000bd70 cpuid; 0x18000bd72 xchg rbx,r10 (CPU feature probe). Body at 0x18000beef+ shows rol r8d,cl; xor r9d,esi; and r9d,edi; xor r9d,esi (optimized SHA-1 Ch function = (X AND Y) XOR ((NOT X) AND Z) rewritten as ((Y XOR Z) AND X) XOR Z). bswap ecx at 0x18000bf12 loads big-endian 32-bit message words. Mnemonic profile matches fully unrolled SHA-1 (224 rol, 329 xor, 323 add, 16 bswap, 1771 total insns).

**Adversarial verdict**: `confirmed` — Prologue mixer confirmed; cpuid at 0x18000bd70 wrapped by xchg rbx,r10 exactly as claimed. Body uses left-rotation (rol) with variable cl (SHA-1 uses ROTL by 5/30; SHA-256 would be ror). Ch function rewrite ((Y^Z)&X)^Z at 0x18000bef2-0x18000bf05 and bswap ecx loading 32-bit BE word at 0x18000bf12 fr

---

### Cluster #64 `0x180084320` (6 members) — inline-obf leaf (pure compute, no calls) [high] [VERIFIED]

**What it does**: Pure inline-obf leaf functions: receive one or two 64-bit inputs, run them through 3 rounds of the EAC obfuscation mixer (imul by 0x94d049bb..., shr-shift-xor, imul again, xor by a per-site mask), and return a 64-bit opaque token. Likely integrity cookies, PE-section fingerprints, or anti-tamper magic constants used as function-identity tags.

**Evidence**: Hot constants 0x94d049bb133111eb + 0x426e076a7fc0755f + 0x4cbc1ac7f53998a0 (three XOR masks per mixer step). 65 insns, zero direct/indirect calls, mnemonic (movabs 9, imul 7, xor 10) is textbook three-round inline-obf hash.

**Adversarial verdict**: `confirmed` — All three cited constants (0x94d049bb133111eb, 0x426e076a7fc0755f, 0x4cbc1ac7f53998a0) present at 0x180084326/0x180084348/0x18008435c. No outbound calls. Caveat: body contains a byte-load loop movzx ebx,byte[rax+r11] with cmp rbx,r10;jne back - it hashes/scans caller-supplied bytes rather than being

---

### Cluster #65 `0x18013d760` (6 members) — XMM-save thunk around single indirect call (context table dispatch) [high] [VERIFIED]

**What it does**: Each thunk establishes a C++-style stack frame (8 GPR pushes + XMM6 save + 0x48-byte home area), loads one XOR-encoded parameter (slot-pair at ctx+0x148 XOR ctx+0x1f8), loads a function pointer from ctx+0x130, and calls through it once with masked arguments. These are per-virtual-method adapter stubs for EAC's XOR-protected vtable (ptr XORed against a sibling slot).

**Evidence**: 0x18013d77c movaps [rsp+0x30], xmm6; 0x18013d781 mov rdx,[rbp+0x148]; 0x18013d788 xor rdx,[rbp+0x1f8] (XOR-masked function pointer); 0x18013d79a mov rax,[rbp+0x130]; 0x18013d7a8 call rax (indirect). 8 push + 8 pop of all non-volatile GPRs.

**Adversarial verdict**: `confirmed` — movaps [rsp+0x30],xmm6 at 0x18013d77c + mov rdx,[rbp+0x148]; xor rdx,[rbp+0x1f8] at 0x18013d781-788 + mov rax,[rbp+0x130]; call rax at 0x18013d79a/0x18013d7a8 - exactly one indirect call with XOR-unmasked arg. Minor nit: the XOR produces an argument (split into r8d&0xf and rdx>>4) rather than the fu

---

### Cluster #66 `0x1801bfc50` (6 members) — XOR-cookie-authenticated callback thunk (2 direct calls) [high] [VERIFIED]

**What it does**: Thunks that unseal an XOR-protected cookie or capability stored at ctx+0x920 (XOR constant 0x2e4bef43d1101fb7 or sibling), decompose it into (index AND 0x1ff | shr 9), and invoke one of 2 fixed target functions (one being 0x180185f38, a resolver). Used to look up one of 512 per-handle objects after authenticating the handle.

**Evidence**: 0x1801bfcaa movabs rcx,0x2e4bef43d1101fb7; xor rcx,[rbp+0x920] (XOR-masked cookie read); 0x1801bfcc9 call 0x180185f38 (direct). movaps xmm6/7, movdqa saves. 8 push/pop + 4 xmm saves.

**Adversarial verdict**: `confirmed` — movabs rcx,0x2e4bef43d1101fb7 at 0x1801bfcaa + xor rcx,[rbp+0x920] at 0x1801bfcb4 + and r8d,0x1ff; shr r9,9 index/bank decomposition at 0x1801bfcbe-cc5 + call 0x180185f38 at 0x1801bfcc9. Second XOR-cookie-authenticated direct call (movabs 0x54ad74d252d146ad; xor rcx,[rbp+0x920]; call 0x180064e7a) at

---

### Cluster #67 `0x1801abb68` (6 members) — inline-obf orchestrator (5 direct + 6 indirect calls) [high] [VERIFIED]

**What it does**: Mid-sized inline-obf multi-step routines: run many rounds of the mixer on 2-3 inputs (builder state + request), do 5 direct calls to sibling helpers, and 6 indirect virtual calls through the resulting index. These are composite request-dispatch nodes in the EAC obfuscated control flow, equivalent to switch-cases that select one of 6 cold paths based on mixed input keys.

**Evidence**: Hot constants 0xa1ffb29dc2121253 + 0x94d049bb133111eb + 0x693f59b773ab2bee. 281 insns, 72 mov + 56 xor + 43 imul + 35 movabs (dense multi-round mixer).

**Adversarial verdict**: `confirmed` — All three cited hot constants present verbatim: 0xa1ffb29dc2121253 at 0x1801abb7e, 0x94d049bb133111eb at 0x1801abb88, 0x693f59b773ab2bee at 0x1801abbaa. Large 0x268 frame, dense mixer chain (multiple movabs+imul rounds before first call at 0x1801abbe6 = call 0x1802925d0). Refute path (<3 mixer round

---

### Cluster #68 `0x180110e48` (6 members) — inline-obf single-callee wrapper with mixed branch [high] [VERIFIED]

**What it does**: Inline-obf wrappers that mix one input, compare the mixed value against a hard-coded obfuscated magic, and route to one of two sibling handlers (1 direct + 2 indirect). Serves as a 2-way obfuscated selector (if-obfuscated-input-matches-tag then primary else fallback).

**Evidence**: Hot const 0x94d049bb133111eb + 0xc9b8fed98c0eef99 + 0xbe3fc6e1fbf7a205. 111 insn, 40 mov + 9 movabs + 7 imul + 6 cmp + 4 je — inline-obf header followed by a single decision branch.

**Adversarial verdict**: `confirmed` — All three cited constants present verbatim: 0x94d049bb133111eb at 0x180110e74, 0xc9b8fed98c0eef99 at 0x180110ea6, 0xbe3fc6e1fbf7a205 at 0x180110eb0. Mixer imul r9,rax; shr rdx; shr rcx,0x3c; shr rdx,cl; xor r9,rdx; imul r9,rax; xor r9,rbx at 0x180110e7e-ea3. A `cmp rsi,rbp; je 0x180110fe6` at 0x1801

---

### Cluster #69 `0x180272f20` (6 members) — static-lib typed-field marshaller (append primitive to buffer builder) [high] 

**What it does**: Each function is a typed primitive-field appender on a serialization builder: checks (dst >= buf.end), calls a buffer-grow helper (0x180261560) if needed, then calls the generic byte-blit helper (0x180261d60) with width=4 and tag=0. Width (and possibly tag) differs per cluster member, producing a family of {put_u8, put_u16, put_u32, put_u64, put_f32, put_f64}-style serializer wrappers.

**Evidence**: 0x180272f34 mov eax,[rcx+0x2c]; add rax,[rcx+8] (end = base+len); 0x180272f47 cmp rdx,rax; jae; mov r9d,4 (width=4); call 0x180261560 (grow); mov dword[rsp+0x28],0; mov dword[rsp+0x20],4; call 0x180261d60 (append). 6 near-identical siblings at +0x80 strides (0x180272f20, +0xa0, +0x210, +0x290, +0x420, +0x4a0).

---

### Cluster #70 `0x18018cb4a` (5 members) — inline-obf single-indirect-call branching helper [high] 

**What it does**: Inline-obf helpers that compute a mixed selector, then follow a short chain of cmp/je/add/sub to compute a numeric result (possibly a decoded size or offset) and conclude with one indirect call. These look like inline-obf TLV-length decoders or framed-record parsers.

**Evidence**: Const 0x94d049bb133111eb + 0x653dbd1f241bc938 + 0x1a4eb2fe823055ca. 94 insns, 8 push/pop + 5 cmp + 5 je + 5 add + 4 sub — inline-obf plus multi-branch.

---

### Cluster #71 `0x1801dfa5e` (5 members) — inline-obf 8-reg-save with 1 direct callee [high] 

**What it does**: Inline-obf routines that mix 1-2 arguments through two mask rounds, compare the result against a tag with a 4-way jne chain, and tail into one direct sibling. Equivalent to a small 4-arm switch over an obfuscated input tag.

**Evidence**: Constants 0x94d049bb133111eb + 0xf7ffa0f23aef68bf + 0x24de97faa7ae62ad. 15 mov + 14 pop + 7 push + 7 imul + 7 xor + 4 cmp + 4 jne.

---

### Cluster #72 `0x18005ee7a` (5 members) — inline-obf orchestrator with tail jmp (6 direct + 2 indirect) [high] 

**What it does**: Each function mixes inputs, then performs a 6-call sequence plus 2 indirect dispatches and ends with a tail-jmp to a downstream stage. The shl/sub pattern suggests packing fields into a 64-bit record before forwarding. Classic obf pipeline-stage with tail-call continuation.

**Evidence**: Const 0x94d049bb133111eb + 0x53f665780d4df3ec + 0x957319fe821d3b21. 200 insn, 6 direct calls, terminal jmp (tail-call to next stage). 13 sub + 8 shl (lots of bit-packing).

---

### Cluster #73 `0x1800493c9` (5 members) — inline-obf bounded-loop with 2 indirect calls and tail-jmp [medium] 

**What it does**: Each routine runs a bounded ja-loop (14 cmps + 8 ja branches) whose body re-mixes state with the obf constants and at the loop tail dispatches via one of 2 indirect calls; function exits with a tail jmp. Looks like an inline-obf iterator over a small bounded array of handles invoking callbacks.

**Evidence**: Const 0x94d049bb133111eb + 0xcee6f28ed3549ea1 + 0xd8ce4976af0c68ed. 187 insn with 14 cmp + 8 ja + 19 imul + 25 xor — bounded loop body with obf mixing.

---

### Cluster #74 `0x18017acaa` (5 members) — inline-obf 3-save leaf (1 indirect call) [high] 

**What it does**: Smaller inline-obf helpers that only save 3 non-volatile regs and allocate a modest frame. Mix input, compute a payload offset or selector, and perform 1 indirect call to a resolved callback. Narrow adapter on a specific vtable slot.

**Evidence**: Const 0x94d049bb133111eb + 0x7a36b0ad187f76da + 0xc292127df08a88f3 + 0x917a21c6b69f252f. 98 insns, prologue push/push/push/sub (3 reg saves only).

---

### Cluster #75 `0x1801f2bd3` (5 members) — inline-obf small FP/bit-width normalizer with 43-bit mask [medium] 

**What it does**: Small inline-obf helpers that mix an input and then apply a 2^43-1 mask, implying extraction of a sub-word bit field. Followed by a single indirect dispatch using the masked value as an index. Likely inline-obf part of a packed-int extractor used in telemetry serialization.

**Evidence**: 0x1801f2bde movabs r8,0x94d049bb133111eb; 0x1801f2c37 movabs r8,0x7ffffffffff (= 2^43-1 mask). Const 0xc9a02890235f6fe3 + 0xd615e7e7657a63b6. 38 insns, prologue push/sub/mov/mov.

---

### Cluster #76 `0x180207a4a` (5 members) — inline-obf pure-compute leaf (sub prologue, no calls) [high] 

**What it does**: Tiny inline-obf leaf: takes an input, runs one or two rounds of the EAC mixer, combines two masks via shl/or, and returns a 64-bit opaque token. Pure function, 1 caller — used as an inlineable but function-wrapped integrity constant computation (e.g., per-call-site identity hash).

**Evidence**: Const 0x94d049bb133111eb + 0xa3842dfa42d73171. 32 insns, zero calls, prologue sub/mov/movabs/mov. 11 mov + 5 imul + 5 xor + 3 shr + 2 sub + 2 movabs + 1 shl + 1 or.

---

### Cluster #77 `0x1802384b0` (5 members) — shared epilogue block (restore 7 regs + ret) [high] 

**What it does**: Common epilogue stubs that different sibling functions jmp into to perform their 'restore 7 non-volatile GPRs + rsp adjust + ret'. Produced by MSVC's code-folding / /opt:icf tail-merging on functions that share an identical epilogue. Pure jump-targets, not callable directly.

**Evidence**: 0x1802384b0: mov rbx,[rsp+0x68]; mov rbp,[rsp+0x70]; add rsp,0x30; pop r15; pop r14; pop r13; pop rdi; pop rsi; ret. 23 bytes, 9 insns, no calls, no constants.

---

### Cluster #78 `0x1802616b0` (5 members) — static-lib stream builder / bit-reservoir manager [medium] 

**What it does**: Static-library helpers operating on a large state block with fields at offsets 0x8 (buffer pointer), 0x80 (cursor), 0x104/0x108/0x110 (bit-width/pending counters). Performs lea rbp, lea with masks, and shl by a dynamic count — classic bit-reservoir / symbol-table construction used in Zstd FSE or Huffman table builders. 2 direct outbound calls, terminal ret, 1 caller.

**Evidence**: 0x1802616d0 mov rsi,[rcx+0x80] (buffer); 0x1802616da mov ecx,[rcx+0x104]; dec ecx; mov r11d,1; mov r13d,r11d; shl r13d,cl (compute 1<<(bits-1), a bit-reservoir mask). Reads rcx+0x8, 0x80, 0x104 (state struct). Non-obf (no 0x94d049bb).

---

### Cluster #79 `0x18024f950` (5 members) — static-lib Zstd/LZ-decoder step (shared signature w/ 81, 97-99) [medium] 

**What it does**: Each function is a step in a static-linked LZ/range decoder operating on the same wide context struct (reads [rcx+0x8], +0x70, +0x80, +0x100, +0x104, +0x108, +0x110+). The 0xcf1bbcdc* top bits are shared between all siblings, indicating a common constant family (Huffman/FSE normalization anchor or range-coder state tag). 26 movdqu copies 128-bit descriptors; 18 direct calls dispatch to sibling helpers. Together with clusters 80, 81, 97-100 this is the body of EAC's embedded compressor/decoder in the 0x18023*-0x18028* static-lib region.

**Evidence**: Hot constants 0xcf1bbcdcbfa56300, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000 (compile-time table seeds, shared with clusters 81,97,98,99). 0x18024f96c mov r13,[rcx+0x8]; mov rax,[rcx+0x70]; mov r15,[rcx+0x80]; mov r11d,[rcx+0x108]; mov r9d,[rcx+0x104]; mov ecx,[rcx+0x100]; mov edx,1; shl edx,cl (reconstruct 1<<state_bits). 896 insn, 18 direct calls, 26 movdqu.

---

### Cluster #80 `0x18025b420` (5 members) — static-lib Zstd/LZ-decoder step (match-copy) [medium] 

**What it does**: Static-library routines that compute (buffer_base + offset + length) end-pointers, clamp against limits (10 cmovb), copy-match or symbol-decode, and call forward 19 times into the shared decoder tree. Same struct layout as cluster 79; the step operates on a destination slice and advances through literals/matches. Classic LZ4/Zstd match-copy state machine body.

**Evidence**: 0x18025b444 mov r15,[rsp+0xe0]; mov r14,rcx; add r15,r9; mov rsi,r8; mov r8,[r14+8]; mov ebp,[r14+0x18]; mov edi,[r14+0x110]; lea r11,[r8+rbp] (building dst_end = base+size). 609 insns, 19 direct calls, 10 cmovb (bounded min/clamp). No inline-obf constants.

---

### Cluster #81 `0x18025a590` (5 members) — static-lib Zstd/LZ-decoder top-level block processor [medium] 

**What it does**: Largest step in the family (3713B, 1065 insns): orchestrates one full decoder iteration, invoking 29 sibling helpers to decode literals, maintain Huffman/FSE state (from the 0xcf1bbcdc* seed), and advance the output cursor. Shares struct layout and constant family with clusters 79, 80, 97-99 — this is the compressor/decompressor top-level loop body of the embedded static library.

**Evidence**: Hot const 0xcf1bbcdcb7a56463 shared with cluster 79. 0x18025a590 saves 8 GPRs, mov r13,rcx; mov r12,r9; mov r14,[rbp+0x7f] (incoming size); add r14,r9; reads [rcx+0x18] and [rcx+0x110]. 1065 insn, 29 direct calls, 48 je (dense branching).

---

### Cluster #82 `0x1801391e5` (4 members) — inline-obf bounded compute with 1 direct call [high] 

**What it does**: Inline-obf helpers with 8-reg save that run the mixer several rounds and invoke exactly 1 direct sibling callee from inside a bounded computation. These are bounded obf transformers that pre-process a request before forwarding to a single downstream worker.

**Evidence**: Const 0x94d049bb133111eb + 0x952cb58fc522e410 + 0x3a2f0af6e8e14551. 121 insn, 32 mov + 16 xor + 8 imul + 7 movabs + 6 add + 5 shr. Prologue push/push/push/push.

---

### Cluster #83 `0x180200836` (4 members) — inline-obf 8-reg-save with 2 indirect calls [high] 

**What it does**: Inline-obf 2-indirect-call wrappers: mix input twice (with the repeated 0x4296cf599d4751df mask), compare, then dispatch via two indirect function pointers resolved from the input context. Narrow vtable-call-site adapters.

**Evidence**: Const 0x94d049bb133111eb + 0x4296cf599d4751df (appears twice — same mask used in two rounds). 77 insns, 16 mov + 8 push + 8 pop + 7 movabs + 7 imul + 7 xor + 4 shr + 4 cmp.

---

### Cluster #84 `0x180067050` (4 members) — inline-obf giant orchestrator (huge call graph) [high] 

**What it does**: Giant state-machine orchestrators (7KB each, 1500 insn). Heavily inline-obfuscated with 200+ imul mixer rounds, 31 direct calls to sibling helpers, and a handful of indirect virtual dispatches. These are the top-level request-processing engines of bdll — likely the request-dispatcher or integrity-check scheduler that handles each incoming job.

**Evidence**: 7184 B, 1497 insns. Const 0x94d049bb133111eb + 0x8701aae495b4fd65 + 0x5628b40b5abf39d5. 452 mov + 306 xor + 205 imul + 187 movabs (saturated inline-obf), 31 direct + 3 indirect calls.

---

### Cluster #85 `0x180290e90` (4 members) — non-obf wide-string / sized-buffer length helper [medium] 

**What it does**: Each is a non-obfuscated static helper that walks a wide (2-byte) element buffer: adds 2 to a cursor, computes end = base + len*2 with lea [rcx + rdi*2]. Likely a wide-string length or copy-until-terminator helper from the static library or a UTF-16 serializer.

**Evidence**: 0x180290ead add rcx,2; 0x180290eb4 lea r12d,[rdi+1]; 0x180290ebb lea r11,[rcx+rdi*2] (stride-2 pointer arithmetic, classic UTF-16 or wide-char). 40 insn, no obf constants, 1 caller.

---

### Cluster #86 `0x1801c1c70` (4 members) — inline-obf 8-reg-save with 3 indirect dispatches [high] 

**What it does**: Inline-obf dispatchers: mix input through the canonical 3-step hash, derive a (handle, key) pair, compare `[r9]` for NULL (test r15,r15; je early-out), and if valid make 3 indirect calls through resolved pointers. Broad-dispatch obfuscated nodes that handle 3-way callback fan-out.

**Evidence**: 0x1801c1c89 movabs rax,0x94d049bb133111eb; imul rbp,rax; shr r8,0x20; shr r8,cl (canonical mixer). Const 0x10b01861adde6140 + 0x938d42ebbf2ad341. 103 insn, 0 direct + 3 indirect calls.

---

### Cluster #87 `0x1801ad714` (4 members) — inline-obf mid-helper (3 direct + 2 indirect) [high] 

**What it does**: Inline-obf 5-call fan-out helpers: run 2-3 mixer rounds, then invoke 3 direct sibling functions and 2 indirect callbacks, in a fixed order. These are mid-tier coordination nodes between the top orchestrators (cluster 84/111) and the leaf-dispatchers.

**Evidence**: Const 0x94d049bb133111eb + 0xdda3c0d8a06a1420 + 0xb02c4adb6364d9e0. 99 insn, 8 push + 8 pop + 10 xor + 7 imul.

---

### Cluster #88 `0x18004f09c` (4 members) — inline-obf small leaf with neg/mask pattern [medium] 

**What it does**: Small inline-obf leaves (push/mov/movabs prologue) that mix input, then apply a 3-way neg + cmp + je cascade (sign flips and three-value branch). Likely an obf-wrapped tri-state tag decoder returning one of three enum values.

**Evidence**: Const 0x94d049bb133111eb + 0xfbd0a58d90a75ce9 + 0x62144d58ebfb7e45. 50 insn, 16 mov + 6 imul + 4 movabs + 4 xor + 4 cmp + 3 shr + 3 neg + 3 je.

---

### Cluster #89 `0x1801c6386` (4 members) — inline-obf dense mixer (1 direct + 2 indirect) [high] 

**What it does**: Inline-obf wrappers with heavy mixer bodies (22 movabs = 5-6 round constants) that aggregate a result through many obf stages, then invoke 1 direct helper plus 2 indirect dispatches. Likely fused obf-check-and-dispatch for sensitive operations (e.g., verify integrity blob then fire callback).

**Evidence**: Const 0x94d049bb133111eb + 0x2a767bac123fa076 + 0x13f47f9ee175edcf + 0xb0569bec21c6546d. 179 insn, 48 mov + 22 movabs + 16 pop + 15 imul + 15 xor (many mixer rounds).

---

### Cluster #90 `0x180082ba4` (4 members) — inline-obf pure-compute leaf (small) [high] 

**What it does**: Very small (163B) inline-obf leaves: single-input, one or two mixer rounds, cmp+je selector, ret. Likely used to compute inline-obf identity cookies at specific call sites. No external calls.

**Evidence**: Const 0x94d049bb133111eb + 0x701049f59da993f6 + 0xf85b643ca8c1e541. 45 insn, 0 direct + 0 indirect.

---

### Cluster #91 `0x18013f40b` (4 members) — inline-obf 3-direct-call sequencer [high] 

**What it does**: Inline-obf 3-direct-call sequencers: mix input, invoke callee A, feed its result into the mixer, invoke callee B, same for C. Classic obfuscated pipeline of three stages with per-stage mixing. No indirect dispatch.

**Evidence**: Const 0x94d049bb133111eb + 0xe80638796e584c87 + 0x86437006f0ee6838. 85 insn, 8 push + 8 pop + 7 movabs + 7 xor + 5 imul + 3 call (all direct).

---

### Cluster #92 `0x1800d8b34` (4 members) — inline-obf tail-call funclet with movaps saves (4 siblings adjacent) [high] 

**What it does**: These are inline-obf SEH funclets or try-filter bodies for a single parent function (all four live within 0x1000 bytes of each other). Each pushes 8 GPRs, saves 4 XMMs via movaps (wide reg preservation), mixes the SEH context record, invokes 3 direct + 2 indirect handlers, and tail-jmps out to the shared epilogue / continuation.

**Evidence**: Const 0x865633027227975b + 0x94d049bb133111eb + 0x1af378dbb647f788. 180 insn, 8 push + 8 movaps + 8 pop + 29 xor + 21 imul. Terminal jmp (tail-call). Four siblings are adjacent (0x1800d8b34, +0x64f, +0x978, -0xcd4) suggesting SEH funclets of a common parent.

---

### Cluster #93 `0x1801c146e` (4 members) — inline-obf hash-table lookup leaf (tail-jmp) [high] 

**What it does**: Inline-obf hash-chain lookup: mix the lookup key, mix again with a per-site mask, xor to produce an authentication tag, compare against `[chain_node + 0x18]`, follow `[chain_node]` to the next node if mismatched. Terminal jmp forwards the located node to the caller. Equivalent to an obfuscated std::unordered_map::find walking the bucket chain.

**Evidence**: 0x1801c1472 movabs r11,0x94d049bb133111eb; 0x1801c1497 mov r8,rdx (key); 0x1801c14a4 mov rcx,[r9+0x10]; 0x1801c14a8 movabs rdx,0x9046ceff6dac302f; imul rdx,r10; 0x1801c14b6 movabs r11,0xe3a7cc1a2293b25; xor r11,rdx; 0x1801c14c3 cmp [r9+0x18],r11; jbe; mov r9,[r9]. Linked-list / hash-chain walk with obf-protected key.

---

### Cluster #94 `0x180131dd6` (4 members) — inline-obf 3-indirect-dispatch tail-call hub [high] 

**What it does**: Inline-obf hubs that mix a handle, resolve 3 function pointers from distinct slots in a descriptor, make 3 indirect calls (likely init / work / teardown triples), then tail-jmp to a dedicated epilogue. Heavy movabs count (19) indicates many per-site XOR masks.

**Evidence**: Const 0x94d049bb133111eb + 0xf3ce17b9b0953317 + 0x1224dda3dffd39a3. 165 insn, 8 push + 24 pop + 19 movabs + 17 xor + 16 imul. Terminal jmp. 3 indirect calls.

---

### Cluster #95 `0x180237a80` (4 members) — static-lib Zstd/compressor sub-routine (wide-ctx reads) [medium] 

**What it does**: Static-lib helpers over a very large context struct (fields at +0xc98, +0xca0, +0xdd8, +0xde0, +0x1350). The `lea r14,[rdx+0x1350]` points at an internal sub-struct inside the context; 5 direct calls perform block-level compressor/serializer operations. Belongs to the same embedded compression library as clusters 79-81, 97-100.

**Evidence**: 0x180237a93 mov r11,[rcx+0x10]; 0x180237a97 lea r14,[rdx+0x1350]; mov r10,[rcx+0x18]; mov rdi,[rdx+0xc98]; mov r12,[rdx+0xde0]; mov rbp,[rdx+0xdd8]; mov rbx,[rdx+0xca0] (very wide ctx struct with offsets 0x1350, 0xc98, 0xde0, 0xdd8, 0xca0). 188 insn, 5 direct calls, 3 callers.

---

### Cluster #96 `0x180261d3b` (4 members) — shared epilogue (restore 5 regs + ret) [high] 

**What it does**: Shared tail-exit stubs with specific stack frame (0x98 bytes) and reg-restore set (r15/r14/rsi/rbx). Produced by MSVC /opt:icf when multiple sibling functions had identical epilogues. Jumped to as the common exit point.

**Evidence**: 0x180261d3b mov rax,[rsp+0xe0]; add rsp,0x98; pop r15; pop r14; pop rsi; pop rbx; ret. 22 bytes, 7 insn, no calls.

---

### Cluster #97 `0x180246200` (4 members) — static-lib Zstd/LZ-decoder step (with sete-counter) [medium] 

**What it does**: Decoder step reading state fields +0x18, +0x70, +0x108, +0x114, computing a bump count (sete al; add eax,r9d), and advancing with 26 SIMD (movdqu) descriptor moves. Same context/constant family as clusters 79-81, 98-99. Terminal ret.

**Evidence**: Hot const 0xcf1bbcdcbb000000 (table seed shared with clusters 79-81). 0x18024621c mov r15d,[rcx+0x18]; mov r9d,[rcx+0x114]; test r9d,r9d; sete al; add eax,r9d (compute max(1,r9d)); 26 movdqu. 670 insn, 10 direct calls.

---

### Cluster #98 `0x18024cda0` (4 members) — static-lib Zstd/LZ-decoder step (tail-jmp variant) [medium] 

**What it does**: Decoder step that terminates by tail-jumping into a successor stage (ret-tail-call optimization). 20 seta (set-if-above) suggests many bounded-comparison micro-updates typical of range-decoder state updates. Same struct and constants as 79/81/97/99.

**Evidence**: Hot const 0xcf1bbcdcb7a56463 + 0xcf1bbcdcbb000000. 967 insn, 320 mov + 111 cmp + 86 add + 69 lea. Reads [rcx+0x70], [rcx+0x8], [rcx+0x80], [rcx+0x100]. 13 direct calls, terminal jmp (tail-call).

---

### Cluster #99 `0x18025bd00` (4 members) — static-lib Zstd/LZ-decoder top orchestrator (variant B) [medium] 

**What it does**: Top-level decoder driver variant B (vs cluster 81 variant A). 37 direct calls into sibling decoder helpers. Uses the MSVC `lea rbp, [rsp-0x17]` trick to create a biased frame pointer for accessing large frame slots with 8-bit disp8. Cluster 81 and 99 together form the two decoder-flavour top-levels.

**Evidence**: Const 0xcf1bbcdcbfa56300, 0xcf1bbcdcb7a56463. 979 insn, 378 mov + 85 cmp + 78 sub + 66 lea + 53 jmp. 37 direct calls (heavy fan-out). lea rbp,[rsp-0x17] negative-offset frame-pointer trick (MSVC x64 idiom for large alloca'd frames).

---

### Cluster #100 `0x180278034` (4 members) — static-lib bounded short-write loop (write-all-retry) [medium] 

**What it does**: Static-library routines that iterate while (written < total), each iteration advances by the return value of 0x180277b60 (likely a write-chunk function that returns how many bytes it emitted), with a fixed opcode/flag 3 passed to it. These are bounded 'write all of buffer, retrying short writes' loops — classic stream write-loop wrappers.

**Evidence**: 0x18027805c mov r14d,r9d; sub r14d,ecx; cmp edi,r14d; jae early-exit; then loop at 0x180278080: mov edx,edi; add rdx,rbp; mov dword[rsp+0x20],3; mov rcx,r15; call 0x180277b60; add edi,eax; cmp edi,r14d; jb back-edge. 470 insn, 1 direct call in the loop.

---

### Cluster #101 `0x18027870e` (4 members) — two-instruction unwind trampoline (lea+jmp) [high] 

**What it does**: Micro-trampolines that compute a specific offset from rsp (lea rax,[rsp+0xf8]) and jump into a shared continuation address. These are MSVC SEH unwind helpers / `__unwind` thunks that materialize the original caller's frame pointer in rax before jumping to a shared cleanup block. Four instances exist, each with a different [rsp+imm] offset for different-sized frames.

**Evidence**: 0x18027870e lea rax,[rsp+0xf8]; jmp 0x1802786c6. 10 bytes, 2 instructions.

---

### Cluster #102 `0x1801f2e92` (3 members) — inline-obf small leaf with tail-jmp [high] 

**What it does**: Tiny (28-insn) inline-obf leaves: mix input and tail-jmp to a resolved target without any explicit call. These act as obf-protected forwarders from one function identity to another.

**Evidence**: Const 0x94d049bb133111eb + 0x902a613b2b8bc3e + 0x357b1a651c97cb5c. 28 insn, prologue push/mov/mov/movabs, terminal jmp.

---

### Cluster #103 `0x180007f60` (3 members) — inline-obf 4-round mixer with 1 direct + 2 indirect [high] 

**What it does**: Inline-obf wrappers that run the obf mixer four times (the seed constant appearing 4x), aggregating a strongly-mixed hash from 2-3 inputs. Then dispatch via 1 direct and 2 indirect targets. Multi-round mixing suggests use as an identity/signature check before unlocking a sensitive callback.

**Evidence**: Const 0x94d049bb133111eb repeated 4+ times (4 mixer rounds in a row), plus 0x872f77c3d4fddb2c. 171 insn, 59 mov + 25 movabs + 18 imul + 17 xor + 8 jmp.

---

### Cluster #104 `0x18001445f` (3 members) — inline-obf 8-reg-save tail-jmp (2 direct + 1 indirect) [high] 

**What it does**: Each saves 8 GPRs, mixes, invokes 2 direct siblings and 1 indirect callback, then restores ALL 8 regs and tail-jmps to a continuation (hence 16 pops total: the function restores regs before the tail-call to let the destination run with a clean caller frame).

**Evidence**: Const 0x94d049bb133111eb + 0x7ef3766fcb23bf9f + 0x8ac23a1197b3d0e4. 128 insn, 8 push + 16 pop (two pop-sets, frame-restore-then-tail-call) + 15 movabs. Terminal jmp.

---

### Cluster #105 `0x1801db744` (3 members) — inline-obf orchestrator (4 direct + 2 indirect, 8-reg) [high] 

**What it does**: Inline-obf middle-tier nodes between large orchestrators (84/111) and small leaves — perform several mixer rounds, 4 direct calls to peer helpers, and 2 indirect dispatches. The constant family (0x4a6b... + 0x19659...) is distinct from clusters 92/94, implying a different per-subsystem key set.

**Evidence**: Const 0x4a6b6162898543d7 + 0x94d049bb133111eb + 0x19659318c6ceb7ab. 203 insn, 53 mov + 40 xor + 27 imul + 24 movabs.

---

### Cluster #106 `0x180019a62` (3 members) — inline-obf 9-direct-call sequencer with packed-key (no indirect) [high] 

**What it does**: Each packs two upper/lower halves into a single 64-bit key via `shl r8,0x23; or r9,r8` (35-bit high, 29-bit low), mixes through the standard EAC hash, performs 6 movups (XMM-wide struct moves of a 16-byte descriptor), and sequences 9 direct calls on helpers. Classic obf-packed-key multi-step composite operation (e.g., emit 9 TLV fields after authenticating a packed handle).

**Evidence**: 0x180019a85 shl r8,0x23; or r9,r8 (pack two 35-bit fields into one 64-bit record); 0x180019a8c movabs rax,0x94d049bb133111eb; imul rdx,rax; ... (standard mixer on the packed record). movups 6 + movabs 5 + call 9 (all direct). Const 0xb923d7f8a9b34890 + 0xc24a502f8bb0b3e0.

---

### Cluster #107 `0x18001adfb` (3 members) — inline-obf tail-jmp with 4-mask preload (1 direct + 2 indirect) [high] 

**What it does**: Preloads four XOR masks into callee-saved GPRs (r15/r12/rdi/rbx), runs the EAC mixer, and uses the masks one at a time throughout the body to unmask four distinct per-site secrets. Ends in a tail-jmp. The simultaneous preload style is a signature of a nested obf scope that has 4 encrypted locals.

**Evidence**: 0x18001ae0d-0x18001ae35 movabs rbx,0xdf334c259f447797; movabs rdi,0x73f18cd82bbafa2c; movabs r12,0x4f042f079cba5869; movabs r15,0x2ffa52297314050b (four XOR masks preloaded); movabs rax,0x94d049bb133111eb; imul rdx,rcx,rax (mixer). Terminal jmp.

---

### Cluster #108 `0x1801adbd3` (3 members) — inline-obf 7-way obf-switch (1 indirect, tail-jmp) [high] 

**What it does**: Inline-obf 7-way comparison chains: mix input, then execute 7 cmp/jne pairs against 7 obf-derived tags, with fall-through performing an indirect dispatch. Equivalent to an obf-protected 7-case switch. Terminal jmp.

**Evidence**: Const 0xf71aaa0709509731 + 0x9ae84446c24118c8 + 0x94d049bb133111eb. 119 insn, 23 mov + 20 xor + 12 imul + 7 cmp + 7 jne.

---

### Cluster #109 `0x1800345a8` (3 members) — inline-obf bit-shift-heavy helper (55-bit mantissa mask) [medium] 

**What it does**: Inline-obf helpers performing 35 shr operations plus a 2^55-1 mask — extracting the 52-bit mantissa (plus implicit bit) from a double-precision float field, processing it via the EAC mixer, and dispatching once indirectly. Likely an obf-wrapped float normalizer / canonicalizer used in telemetry serialization.

**Evidence**: Const 0x94d049bb133111eb + 0x580c33c4108cc9e5 + 0x1d3a35b24a0d24f1 + 0x7fffffffffffff (= 2^55-1, double-precision mantissa mask). 238 insn, 132 mov + 35 shr + 13 xor + 11 imul.

---

### Cluster #110 `0x1801f3116` (3 members) — inline-obf small 55-bit-mask mixer (variant of 109) [high] 

**What it does**: Compact (36-insn) counterpart of cluster 109: same 2^55-1 mantissa-style mask, same mixer, same 1-indirect-call terminal shape, in a simpler form. These are likely the leaf-level float-field normalizers while cluster 109 handles the composite case.

**Evidence**: Const 0x94d049bb133111eb + 0x4e41e314984ec61a + 0x7fffffffffffff. 36 insn, 1 indirect call.

---

### Cluster #111 `0x180041e9f` (3 members) — inline-obf top-tier orchestrator (45 direct + 9 indirect) [high] 

**What it does**: One of bdll's top-level dispatchers (3KB, 45 direct calls, 9 indirect). Packs two 62-bit values from caller via shl/or, mixes, and routes through 45 sibling helpers. Comparable in role to cluster 84 but with higher fan-out (45 vs 31). These three functions are the primary top-level request orchestrators of the module.

**Evidence**: 3038 B, 679 insn. Const 0x94d049bb133111eb + 0xc4f316dace5b0c8c. 301 mov + 54 call + 45 lea + 42 movabs. Prologue saves 8 GPRs + sub rsp,0x128 (huge local frame). 0x180041ee0 shl rbx,0x3e; or rbx,[rsp+0x190] (packed 62-bit field).

---

### Cluster #112 `0x180194197` (3 members) — inline-obf top-tier orchestrator (28 direct + 25 indirect, vtable-heavy) [high] 

**What it does**: Top-level orchestrators with 25 indirect calls (much higher than cluster 111 or 84), meaning these walk through a vtable or callback registry extensively. Likely the dynamic dispatch core — e.g., the engine that iterates registered hooks/handlers and fires each via function pointer. 28 direct calls perform fixed structural work (setup, logging, cleanup).

**Evidence**: 3873 B, 837 insn. Const 0x94d049bb133111eb + 0x717bcd7e32cad3e4 + 0x6f5ae52a2f5a7ec5. 427 mov + 53 movabs + 53 call + 25 indirect. Prologue: 8 GPR push + sub rsp,0x148.

---

### Cluster #113 `0x1801816ca` (3 members) — inline-obf pure-leaf cmp/jmp chain (no calls) [high] 

**What it does**: Inline-obf pure-compute functions with a 10-cmp decision tree and 6-way jmp dispatch returning different values; equivalent to a 10-arm obf-authenticated enum classifier. No outbound calls.

**Evidence**: Const 0x94d049bb133111eb + 0xee93d71bcf4e37b0 + 0x4ea8b55a20a0f5a1. 109 insn, 8 push + 8 pop + 10 cmp + 8 imul + 7 xor + 6 jmp. Zero direct/indirect calls.

---

### Cluster #114 `0x180085c7c` (3 members) — inline-obf tree/list walker with 24 indirect callbacks [high] 

**What it does**: Walks a linked structure through pointer field +0x220 (parent/next), skipping nodes where [node+0x30] is zero (filter condition), while mixing a packed 45-bit key via the EAC mixer. For each selected node, invokes one of 24 indirect callbacks. This is an obf-protected tree-traversal visitor over a registered object tree.

**Evidence**: 0x180085cc9 shl r15,0x2d; or r15,r8 (pack 45-bit field); 0x180085cfb mov rdi,[rdi+0x220]; test rdi,rdi; je; cmp [rdi+0x30],0; je ...; jmp back (walks a linked list through +0x220). Const 0x94d049bb133111eb + 0x69ba08b64954a96 + 0x6a511b1c7278c2f5. 691 insn, 24 indirect calls.

---

### Cluster #115 `0x1801bfe08` (3 members) — XMM-save thunk around single direct call (XOR-cookie unlock) [high] 

**What it does**: Short wrappers that save xmm6/7/8, unseal a 64-bit cookie from ctx+0x920 (XOR against 0xfc2dd6e0a7befa42 or sibling), extract a 7-bit bucket index from a +0x8e0 slot, and call exactly one direct helper (0x1800102ba) with the decoded index. Co-located with cluster 66 — both are XOR-cookie-authenticated slot accessors for the same ctx+0x920 cookie.

**Evidence**: 0x1801bfe36 movabs rax,0xfc2dd6e0a7befa42; 0x1801bfe40 mov rcx,[rbp+0x920]; xor rcx,rax (unseal cookie); 0x1801bfe54 and r8d,0x7f; shr rdx,7 (compute index/bucket from offset 0x8e0). 0x1801bfe5c call 0x1800102ba (direct).

---

### Cluster #116 `0x1800c6810` (3 members) — inline-obf 3-round small leaf with jne chain [high] 

**What it does**: Tiny obf leaves with 3 mixer rounds and a 5-cmp / 2-jne short decision tree; returns a mixed boolean or small enum. Likely obfuscated feature-flag or integrity-cookie checks.

**Evidence**: Const 0x94d049bb133111eb + 0x5f2bb456786865b8 + 0xf5a54b1a4bc9b340. 36 insn, 10 mov + 5 cmp + 3 movabs + 3 imul + 3 shr + 3 xor + 2 jne. Zero calls.

---

### Cluster #117 `0x18016e6eb` (3 members) — inline-obf SSE-copy helper (64-byte block) with 2 direct calls [medium] 

**What it does**: Inline-obf helpers that mix input, perform 4 movaps (aligned XMM save) and 4 movups (unaligned XMM store) — a short 64-byte buffer copy via SIMD — and invoke 2 direct siblings. Likely obf-authenticated 64-byte block copy (e.g., register-save / crypto-block move).

**Evidence**: Const 0x94d049bb133111eb + 0x7698a3969cd59a33 + 0xd2775ea18b78271c. 79 insn, 17 mov + 11 xor + 9 movabs + 9 imul + 6 lea + 4 movaps + 4 movups.

---

### Cluster #118 `0x1801b5f29` (3 members) — non-obf stable-merge inner loop (weighted keys) [high] 

**What it does**: Iterates two ranges from their ends toward the start, reading a per-byte key weight from a 32-bit lookup table at `[r14 + byte*4]`, picking the larger-keyed byte, and writing it at `[r12]` (walking backwards). Classic stable-merge inner loop for sorting by a weight table — used for Unicode collation or sorted-insertion. Calls memcpy (0x180291f30) for a prefix copy before entering the merge.

**Evidence**: 0x1801b5f5b sub r15,rbx; call 0x180291f30 (memcpy stub — known VMP memcpy wrapper per anchors); then 0x1801b5f8d loop: movzx eax,[rbx]; movzx edx,[r8]; mov r9d,[r14+rdx*4]; cmp r9d,[r14+rax*4]; jg; mov [r12],dl; dec r8; dec r12; cmp r8,rsi; jne back (back-to-back decrementing merge). 2 direct calls, no obf constants.

---

### Cluster #119 `0x1801c2396` (3 members) — inline-obf SIMD saturating-pack (packuswb) leaf [high] 

**What it does**: Inline-obf leaf that mixes input, loads two 128-bit constant tables from .rdata, performs two packuswb saturating-pack operations, and returns. Likely a SIMD-accelerated byte-vector compressor or saturation-clamp routine used inside EAC's telemetry byte-array normalizer.

**Evidence**: Const 0x94d049bb133111eb + 0x820093bf06573a4d + 0x1da62c1e51c7670e + 0xd74a58c5758d6bef + 0x1576cafe661dc0a6. 0x1801c2400 movdqa xmm0,[rip+0x125a38]; movdqa xmm1,[rip+0x125b00] (load two 128-bit lookup tables); 40 insn, 2 packuswb (pack-with-saturation), 0 calls.

---

### Cluster #120 `0x1801901a8` (3 members) — calloc(1, 0x1a0) wrapper = HeapAlloc + jmp memset-zero [high] 

**What it does**: Textbook `calloc(1, sizeof)` wrapper: calls the EAC allocator (0x180229dcb) requesting 0x1a0 bytes with flag ecx=1, then tail-jumps to the memset stub (0x1802925d0) with (dst=rax, val=0, len=0x1a0) to zero-initialize. Returns the pointer (or NULL on alloc failure). Three siblings differ by the constant size they allocate for distinct object types.

**Evidence**: 0x1801901a8 sub rsp,0x28; mov ecx,1; mov edx,0x1a0; call 0x180229dcb (allocator); test rax,rax; je fail; mov r8d,0x1a0; mov rcx,rax; xor edx,edx; add rsp,0x28; jmp 0x1802925d0 (memset). 14 insn total.

---

## Slice: bdll clusters 121-200

**80 cluster findings.** Verify coverage: 8 verified.

### Cluster #121 `0x1801a11aa` (3 members) — inline-obf keyed scalar/pointer decoder [high] [UNCERTAIN]

**What it does**: Each function in this cluster decrypts a small set of obfuscated 64-bit values with the shared multiplier 0x94d049bb133111eb as a cross-site fingerprint, then tail-calls one indirect target computed from the mixed result. The chain is: multiply input by mul, split high/low halves, variable-shift by (hi>>60), XOR fold, remultiply, then XOR against five rotating per-site constants to materialise a pointer/offset. Any non-NULL branch guards a dependent call (direct=1, indirect=1).

**Evidence**: At 0x1801a11ba: movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rbx,0x20; shr rcx,0x3c; shr rbx,cl; xor rbx,rdx; imul rbx,rax — the canonical EAC inline-obf arithmetic chain (one of 23,315 sites). Chain uses 5 secondary keys (0x99b6..., 0xcca0..., 0xd337..., 0x2992...) to decrypt a pointer/scalar then dispatch.

**Adversarial verdict**: `uncertain` — The inline-obf arithmetic chain is confirmed verbatim at 0x1801a11ba (movabs 0x94d049bb133111eb; imul rdx,rax; mov rbx,rdx; shr rbx,0x20; mov rcx,rdx; shr rcx,0x3c; shr rbx,cl; xor rbx,rdx; imul rbx,rax). The five secondary keys 0x99b615a478155f37, 0xcca030548bd9df9d, 0xd33719855274b267, 0x299281bff

**Corrected label**: obfuscated byte-to-word widening copy with keyed length/stride and 0x180292970 (strlen-shape) call

---

### Cluster #122 `0x1801f2ce9` (3 members) — 0x58-byte object constructor (zero-init + allocator call) [high] [VERIFIED]

**What it does**: Thin wrapper that allocates a fixed-size structure (0x58 bytes), zero-initialises it with five xmm0 stores plus a final qword store, and returns the pointer in RAX. Classic C++ object factory pattern; the allocator at 0x180229dcb is b.dll's internal arena/pool allocator (cmd=1).

**Evidence**: At 0x1801f2ced: mov ecx,1; mov edx,0x58; call 0x180229dcb (allocator); test rax,rax; je skip; xorps xmm0,xmm0; movups [rax+0x40], [rax+0x30], [rax+0x20], [rax+0x10], [rax] = 5x16-byte zero; mov qword[rax+0x50],0 — zeroes the entire 0x58-byte struct.

**Adversarial verdict**: `confirmed` — Byte-level match verbatim: sub rsp,0x28; mov ecx,1; mov edx,0x58; call 0x180229dcb; test rax,rax; je 0x1801f2d1f; xorps xmm0,xmm0; five 16-byte movups zero stores at [rax], [rax+0x10], [rax+0x20], [rax+0x30], [rax+0x40]; mov qword[rax+0x50],0; add rsp,0x28; ret. Exactly 0x58 bytes zeroed (5*16 + 8 =

**Corrected label**: allocate-and-zero 0x58-byte struct via 0x180229dcb(kind=1, size=0x58)

---

### Cluster #123 `0x180239437` (3 members) — MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret) [high] [VERIFIED]

**What it does**: Pure epilogue-only function recovered by the extractor as a separate entity because another function jumps directly to it as a shared tail. Restores spilled RBX/RBP/RDI from the stack, deallocates the frame, pops three nonvolatile GPRs (r15/r14/r12) and returns. Common MSVC code-folding for Brotli/large-stack helpers.

**Evidence**: Exact sequence at 0x180239437: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret — followed immediately by int3 padding.

**Adversarial verdict**: `confirmed` — Byte-exact match: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret; followed by int3 padding (0x180239451-457). This is a 15-byte shared MSVC epilogue thunk that other functions tail-jmp into for return-path folding. The 3 nonvolatile reloads f

**Corrected label**: shared MSVC epilogue thunk (restore rbx/rbp/rdi, add 0x30, pop r15/r14/r12, ret)

---

### Cluster #124 `0x180239ec0` (3 members) — Brotli meta-block header writer / context-model byte dispatcher [medium] [UNCERTAIN]

**What it does**: Each function reads a context-mode byte from a decoder state, dispatches on bit 5-6 (& 0x60 cmp 0x60), then forwards the original four argument registers (rcx/rdx/r8/r9) plus the context flag to a sibling. Matches Brotli literal/insert/distance context selection where three modes (MSB6, UTF8, Signed) are chosen by the high bits of the context mask.

**Evidence**: At 0x180239edb calls 0x18023a0c0 and masks the returned flags with 0x60 (context-mode nibble); 0x60 constant + movzx+cmp+jne pattern.

**Adversarial verdict**: `uncertain` — The 0x60 mask-dispatch is confirmed: 0x180239edb call 0x18023a0c0; mov r10d,eax; and r10d,0x60; cmp r10b,0x60; jne 0x180239f49. All four argument registers (rcx/rdx/r8/r9) are preserved into rsi/rdi/rbx/r11 across the call. However, the 'Brotli meta-block header writer / context-model byte dispatche

**Corrected label**: two-bit (mask 0x60) dispatch wrapper that forwards (rcx,rdx,r8,r9) + flag to sibling; Brotli attribution unverified

---

### Cluster #125 `0x18023c082` (3 members) — MSVC shared epilogue tail (4-mov + 3-pop + ret) [high] [VERIFIED]

**What it does**: Shared MSVC epilogue referenced via `jmp` from multiple hot-path returns inside the compressor engine; restores four nonvolatile GPRs from spill slots, pops three register-save pushes, returns. Pure code-folding artefact.

**Evidence**: 9 instructions: 4 mov (reloads RBX, RBP, RSI, RDI from saved slots), add rsp, pop r14, pop r13, pop r12, ret; followed by int3 padding.

**Adversarial verdict**: `confirmed` — Byte-exact: mov r14,[rsp+0x50]; mov r12,[rsp+0x58]; mov rdi,[rsp+0x98]; mov rbx,[rsp+0x88]; add rsp,0x60; pop r15; pop r13; pop rsi; ret; int3 padding. Exactly 4 NV reloads + add 0x60 + 3 pops + ret = 9 instructions as claimed. The 4+3+1 shape matches folded epilogue for a frame that had three pushe

**Corrected label**: shared MSVC epilogue thunk (reload r14/r12/rdi/rbx, add 0x60, pop r15/r13/rsi, ret)

---

### Cluster #126 `0x180241663` (3 members) — MSVC shared epilogue tail (add+6 pop+ret) [high] [VERIFIED]

**What it does**: Another shared return-path tail folded out of large functions. Deallocates 0x18 of locals, pops six nonvolatile registers, returns. Three sibling copies with identical structure but minor stack size differences.

**Evidence**: Exact bytes at 0x180241663: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret — 15-byte thunk, followed by int3 padding.

**Adversarial verdict**: `confirmed` — Byte-exact: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret; followed by int3 padding (0x180241672+). Exactly 15 bytes, add+6 pops+ret, matching the claim precisely. Six NV register pops in reverse-push order (r15,r14,r13,r12,rdi,rbx) is the canonical order MSVC emits for 6 p

**Corrected label**: shared MSVC epilogue thunk (add 0x18, pop r15/r14/r13/r12/rdi/rbx, ret)

---

### Cluster #127 `0x18023f9e0` (3 members) — Knuth multiplicative hash histogram builder (frequency table) [high] [UNCERTAIN]

**What it does**: Zero-initialises a 4096-byte (1024×u32) histogram at [rdi+0x1000], then iterates `rbx-1` times reading 16-bit windows from rsi, hashing each with Knuth's 0x9e3779b9 into a 10-bit bucket, and incrementing the count. Afterwards divides a running count by 10 using 0xcccccccccccccccd reciprocal — a Brotli static-dictionary / command-length statistics pass.

**Evidence**: At 0x18023fa28: imul ecx,ecx,0x9e3779b9 (Fibonacci / golden-ratio hash); shr rcx,0x16 (→10-bit bucket index); inc dword[rdi+rcx*4] (histogram slot). Followed by movabs rax,0xcccccccccccccccd (unsigned div-by-10 reciprocal).

**Adversarial verdict**: `uncertain` — Confirmed: (a) memset of 0x1000 bytes at rdi via call 0x1802925d0 with r8d=0x1000, edx=0 (0x18023f9f5-fa00); (b) extra qword zero at [rdi+0x1000]; (c) sliding window loop reads 16-bit words from [rsi+rax] (movzx ecx, word[rsi+rax]) then hashes with Knuth 0x9e3779b9 (imul ecx,ecx,0x9e3779b9) and extr

**Corrected label**: stride-5 sliding-window u16 Knuth-hash (x*0x9e3779b9) 1024-bucket histogram over [rsi,rsi+rbx] into [rdi..rdi+0x1000]; running count at [rdi+0x1000] += count/5

---

### Cluster #128 `0x180273020` (3 members) — Brotli ring-buffer append / dictionary-match extender [medium] [UNCERTAIN]

**What it does**: Each sibling in this cluster is a dictionary-match-extending helper: it loads the decoder-state base pointer [rcx+8] and a length field [rcx+0x2c], range-checks the current output position against that sum, and returns 0 if still in-bounds (trivial path) or falls into an expansion routine that spills r14 and iterates a copy. Siblings are specialised per match-type (short/mid/far copy).

**Evidence**: At 0x180273031: mov r10d,[rcx+0x2c] reads a 4-byte offset field; lea rbx,[r10+rax]; cmp rdx,rbx; jae — range check against an upper bound. Three sibling functions 0x180273020/230/440 all begin identically and reference the same decoder-state fields.

**Adversarial verdict**: `uncertain` — Confirmed: prologue pushes rbx/rbp/rsi/r12 and subs 0x38; loads rax=[rcx+8] and r10d=dword[rcx+0x2c]; computes rbx=r10+rax (upper bound); cmp rdx,rbx; jae 0x180273053 — on the fallthrough (rdx < sum), returns xor eax,eax (zero) after restoring the frame. On the taken branch, spills r14 and continues

**Corrected label**: bounds-check helper: if rdx < ([rcx+8] + dword[rcx+0x2c]) return 0, else enter extend-copy path using [rcx+0x70]

---

### Cluster #129 `0x180273087` (3 members) — Brotli rolling-hash slot updater (hasher H2/H3) [high] 

**What it does**: Each function reads an 8-byte window from the current input pointer rbx, multiplies by Brotli's hash constant 0xcf1bbcdcbf9b0000 (the top bits of `kHashMul64` variant), right-shifts by (0x40 - hash_bits) stored in [r11+0x108], and uses the result as an index into the hash-table buckets at r14. Then stores the current position r10d (and increments). Three siblings implement H2/H3/H4 variants with different bit widths.

**Evidence**: At 0x1802730a0: mov rax,[rbx]; lea rbx,[rbx+1]; movabs r13,0xcf1bbcdcbf9b0000; imul rax,r13; mov ecx,edi; shr rax,cl; mov edx,[r14+rax*4]; mov [rcx],r10d; inc r10d — Brotli encoder hasher primitive.

---

### Cluster #130 `0x1802730f2` (3 members) — Brotli encoder state-save/restore prologue for backtracking [medium] 

**What it does**: Thin wrapper that snapshots current encoder state registers (saves r14, r15, rbx to [rsp+..]), calls a sibling backtrack-evaluator, and then restores / returns. Pattern consistent with Brotli's commands_capacity re-evaluation when a new metablock is attempted.

**Evidence**: 57 bytes, mov-heavy, 4 pop + 1 call + 1 add + 1 ret; wrapped around a single sibling call.

---

### Cluster #131 `0x180274b60` (3 members) — Brotli backward-reference / Zopfli-cost searcher [high] 

**What it does**: Each sibling is a specialised copy-length / distance cost evaluator for a different hash-chain depth. Iterates a backward-reference candidate list (reads [input-d], computes a 64-bit hash with the Brotli multiplier, compares bytes, accumulates match length into an edge-cost that feeds Brotli's Shortest-Path commands selector).

**Evidence**: 1115-byte function with 124 movs, 29 cmps, 20 adds; three hot constants all 0xcf1bbcdcbb000000 — Brotli's `kHashMul64Long`. Called 6 times from a single parent pipeline.

---

### Cluster #132 `0x1802759b0` (3 members) — Brotli greedy block-match finder (deeper variant) [high] 

**What it does**: Larger sibling family of 131: scans forward in the input buffer, for each position computes two candidate matches (short/long) via the Brotli hash table, chooses the better by length-vs-distance cost, emits a command. The 4 direct calls are to specific encoders for literal runs, distance insert, copy-command flush, and histogram update.

**Evidence**: 1427-byte function, 149 movs, 35 cmps, direct=4 (calls four helpers), same 0xcf1bbcdcbb000000 Brotli hash constant, 6 callers (same pipeline as cluster-131).

---

### Cluster #133 `0x180278cc0` (3 members) — Brotli literal/insert cost estimator (ring-buffer bounded) [medium] 

**What it does**: Bounds-checks a target position against the ring-buffer size derived from decoder-state fields, then enters a loop computing an entropy-based literal cost. Three siblings cover insert/copy/distance axes of the Brotli `BROTLI_METRIC_*` interface.

**Evidence**: 80-byte function, 5 push/5 pop (push r12/r14/r15/rdi/rsi + rdx/rcx spill), test [rdx+8] + [rdx+0x2c] and cmp r9 against their sum, jae branches — classic decoder-state bounds pattern.

---

### Cluster #134 `0x18027cc30` (3 members) — Brotli meta-block boundary optimiser (shortest-path DP) [high] 

**What it does**: Each sibling implements a dynamic-programming loop over candidate meta-block split points: it maintains a cost array (lea+add+mov pattern), looks up a cumulative probability model, picks min-cost boundary and writes the chosen split length. Consistent with Brotli's `ChooseContextMap`/`PartitionBlocks` in its reference implementation.

**Evidence**: 2345-byte function, 247 movs, 60 cmps, 44 leas, 16 jae (bounds), 14 jmp, same 0xcf1bbcdcbb000000 Brotli hash constant.

---

### Cluster #135 `0x180049299` (2 members) — inline-obf keyed indirect-call trampoline (jmp terminal) [high] 

**What it does**: Decrypts a target pointer with the EAC inline-obf chain (identical arithmetic shape to cluster-121) and tail-jumps to it. The difference from 121 is the terminal: these use `jmp` instead of `ret` — call-site-optimised thunks that consume the obfuscated callee address and forward arguments.

**Evidence**: 74 instructions, same 0x94d049bb133111eb multiplier + 5 per-site keys, 8 movabs/8 xor/7 imul, 1 indirect call, terminal jmp.

---

### Cluster #136 `0x180089f19` (2 members) — obfuscated syscall dispatcher super-function (int3 terminal) [high] 

**What it does**: Massive obfuscated resolver that walks a pre-decoded Zw*/Nt* function-hash table in TEB/PEB, resolves 39 syscalls on the fly using the inline-obf chain (each resolution one keyed mix), and dispatches them inline. The int3 terminal indicates an unreachable catch-all (control always leaves via one of the indirect calls or a hashed error path).

**Evidence**: 8354-byte function, 298 movabs + 246 xor + 217 imul (dense inline-obf), 39 indirect calls, terminal int3 (tells unwind this never returns). Starts with 4x push.

---

### Cluster #137 `0x18001043e` (2 members) — inline-obf arithmetic leaf (tail-jmp, no calls) [high] 

**What it does**: Pure arithmetic decoder — takes inputs, runs the full 5-round keyed mix, and tail-jumps to a computed address (or a previously pushed return address). No calls, no memory stores beyond the obfuscation state; it exists to produce an obfuscated scalar/pointer that the jumper consumes.

**Evidence**: 90 instructions, 17 xor + 15 imul + 13 mov + 8 movabs, 0 calls, terminal jmp; same 0x94d049bb133111eb head multiplier + 5 per-site keys.

---

### Cluster #138 `0x180025c43` (2 members) — inline-obf conditional-branch leaf (compare-heavy) [high] 

**What it does**: Each function in the cluster decrypts one or more obfuscated magic values and performs a chain of `cmp` branches against them — likely obfuscated feature-flag or error-code tests. Terminal ret because it returns a boolean / selected scalar to the caller.

**Evidence**: 83 instructions, 24 mov + 7 cmp + 7 movabs + 5 xor + 5 imul + 3 shr + 6 push/6 pop; same 0x94d049bb133111eb anchor.

---

### Cluster #139 `0x1801ed36c` (2 members) — obfuscated virtual-method vtable dispatcher [high] 

**What it does**: Each sibling decrypts 19 different obfuscated function pointers (one per use), calls them in sequence or in a case tree. Pattern of lea+sub+obf matches a hand-rolled C++ vtable where the method slot index is obfuscated and the pointer is reconstructed via arithmetic.

**Evidence**: 849-byte function, 48 mov + 21 movabs + 20 sub + 19 lea + 19 call (all indirect); same 0x94d049bb133111eb multiplier.

---

### Cluster #140 `0x180032cab` (2 members) — SHA-256 / BLAKE-style compression function (round-heavy) [high] 

**What it does**: A fully-unrolled hash compression function — 128 rotates indicates ~2 rotates per round × 64 rounds, matching SHA-256 unrolled with register-allocation inlining. Mixes W[i] values with per-round constants and schedule, outputs a 256-bit state. The obfuscation wrapper is applied to the round constants (hence 56 movabs instead of a 64-entry constant table).

**Evidence**: 5934-byte function, 645 mov + 176 xor + 144 add + 128 rol + 48 and + 42 or — classic ARX/SHA pattern. Hot constants include 0x78a8ec5eac8263cc (not a standard IV but a per-round obfuscated mix).

---

### Cluster #141 `0x180176cb8` (2 members) — inline-obf state-machine driver with vtable call [high] 

**What it does**: Drives a small state machine: decrypts an object pointer, calls a direct helper to validate, then makes 2 obfuscated indirect calls (likely setter + getter on the object). Returns ret. Each sibling specialises on a different object type (determined by the keys).

**Evidence**: 480-byte function, 1 direct + 2 indirect calls, 11 movabs + 11 imul + 12 xor; same 0x94d049bb133111eb anchor.

---

### Cluster #142 `0x180040b00` (2 members) — inline-obf early-exit parameter validator (sete pair) [high] 

**What it does**: Each function begins by checking two parameters (ptr non-null + non-zero size) with `sete` / `or` to combine both into one branch. On the fast-exit path it jumps away; otherwise it runs the inline-obf mixer and tail-calls the real worker. Classic obfuscated memcpy-style parameter guard.

**Evidence**: At 0x180040b04: test r9,r9; sete cl; sub rdx,rax; sete r10b; or r10b,cl; jne skip — two zero-checks ORed. Then enters the standard 0x94d049bb133111eb chain; terminal jmp.

---

### Cluster #143 `0x180042c0e` (2 members) — inline-obf crypto helper with shift-mix (shl heavy) [high] 

**What it does**: Mixes input bytes through a shift-and-add chain (shl 12 times), then feeds the result through three sub-calls (likely block-cipher rounds or GHash multiplies). Consistent with a keyed KDF or HMAC-style absorption — shift-dominated suggests big-endian field packing.

**Evidence**: 613 bytes, 38 mov + 14 movabs + 12 shl + 11 lea + 9 imul + 9 xor + 9 add, 3 direct calls, same 0x94d049bb133111eb anchor.

---

### Cluster #144 `0x180043b2e` (2 members) — inline-obf indirect-call fan-out (3 vtable slots) [high] 

**What it does**: Decrypts three obfuscated function pointers from the same base object, calls them in sequence (each after its own keyed decode), and tail-jumps to a fourth target. Matches a C++ composite action — e.g. `obj->Begin(); obj->Do(x); obj->Flush(); return obj->Chain(...)`.

**Evidence**: 365 bytes, 15 movabs + 11 imul + 11 xor; 3 indirect calls; terminal jmp; same 0x94d049bb133111eb anchor.

---

### Cluster #145 `0x18004d61e` (2 members) — inline-obf scalar accumulator with divide [high] 

**What it does**: Loads a counter and a divisor from the obfuscated-key set, divides via multiplicative reciprocal (the 5 shrs), feeds the quotient to one indirect call. Likely a rate/time-window accumulator for anti-cheat heuristics (e.g. 'calls-per-second-X' threshold evaluator).

**Evidence**: 51 instructions, 19 mov + 6 xor + 5 imul + 5 shr + 4 movabs, 1 indirect call. Same 0x94d049bb133111eb anchor.

---

### Cluster #146 `0x1800508bf` (2 members) — orchestrator for ntdll resolution (W:ntdll.dll string ref) [high] 

**What it does**: Top-level module-resolver / IAT-bootstrap: locates `ntdll.dll` by its wide-char name, walks its PEB-linked loader entry, hashes export names to match wanted syscalls, and populates an internal thunk table. Makes 88 direct (to internal helpers) + 105 indirect (to resolved ntdll functions) calls; ends in int3 because the final path tail-calls into the main service loop and never returns.

**Evidence**: 13808-byte function; references string `W:ntdll.dll` at 0x1803045a6; 88 direct + 105 indirect calls; terminal int3 (noreturn). Same 0x94d049bb133111eb anchor.

---

### Cluster #147 `0x1801ede68` (2 members) — huge Brotli-style decoder state machine (mov-dominated) [high] 

**What it does**: Monolithic decoder/decompressor driver: consumes a bitstream, dispatches 100+ cases based on command opcodes, emits output bytes to a ring buffer. The 63 indirect calls fan out to obfuscated per-opcode handlers (literal / copy / block-switch / meta-block header). Likely the Brotli or custom LZ77 decoder used to unpack internal payloads.

**Evidence**: 19151 bytes, 1287 movs, 155 cmps, 102 je (big switch), 100 adds, 16 direct + 63 indirect calls. Same 0x94d049bb133111eb anchor.

---

### Cluster #148 `0x18006a8f7` (2 members) — inline-obf indirect fan-out (3 calls, bool-branch) [high] 

**What it does**: Branches through 4 `je` cases, each dispatching one of 3 obfuscated indirect calls. Essentially an obfuscated 3-way state machine: depending on a decoded tag, invokes one of three handlers (open/process/close style).

**Evidence**: 328 bytes, 10 xor + 8 push/8 pop + 6 movabs + 6 imul + 4 je; 3 indirect calls; same 0x94d049bb133111eb anchor.

---

### Cluster #149 `0x1801b96ac` (2 members) — inline-obf integer divider (idiv pair) [high] 

**What it does**: Decrypts two obfuscated divisors, performs two signed divisions (cdq/idiv pair) and returns the combined result. Likely used for modulo-over-prime hashing or for computing a bounded random number (rejection sampling modulus).

**Evidence**: 55 instructions, 9 imul + 9 xor + 2 cdq + 2 idiv + 4 test + 3 shr; only hot constant is 0x94d049bb133111eb.

---

### Cluster #150 `0x180071cde` (2 members) — inline-obf 8-way state machine (6 direct + 2 indirect) [high] 

**What it does**: Main driver that steps through a sequence of 6 internal helpers (likely init / setup / verify / sample / record / commit of an anti-cheat probe cycle), then ends by indirect-calling two external hooks and tail-jumping to a cleanup routine.

**Evidence**: 867 bytes, 69 movs + 18 movabs + 12 xor + 11 imul; 6 direct + 2 indirect calls; terminal jmp. 0x94d049bb133111eb anchor.

---

### Cluster #151 `0x180130942` (2 members) — inline-obf bool-returning validator (double indirect call) [high] 

**What it does**: Pre-decodes two keyed function pointers, invokes each with the caller's parameters, returns (through jmp) to a decision handler on pass/fail. Classical obfuscated predicate: runs the test closures, returns truth.

**Evidence**: 522 bytes, 40 mov + 16 pop + 14 movabs + 14 xor + 11 imul + 8 push + 6 cmp; 2 indirect calls; terminal jmp.

---

### Cluster #152 `0x180086959` (2 members) — inline-obf 7-slot indirect dispatcher with repeated NULL check [high] 

**What it does**: Decodes 7 obfuscated vtable slots from an object, test/je-guards each against NULL (skip-if-absent), and calls present ones in sequence. Matches a notification-fan-out where an object has up to 7 optional callback hooks.

**Evidence**: 677 bytes, 61 mov + 14 movabs + 13 test + 13 jne + 9 imul + 9 xor + 8 push + 8 je; 7 indirect calls. Two of these have hot constant 0x4bfd2edf9794fe96 in addition to the 0x94d049bb133111eb anchor.

---

### Cluster #153 `0x180086d8b` (2 members) — inline-obf pointer-arithmetic chain (ret terminal) [high] 

**What it does**: Short obfuscated helper that produces a pointer by mixing a base + an index through the 5-round chain, performs one validation cmp, and returns via one indirect call. Matches the 'array-slot getter' pattern.

**Evidence**: 71 instructions, 17 mov + 9 xor + 8 imul + 6 movabs + 4 cmp + 3 shr; 1 indirect call; 5 keys including 0x94d049bb133111eb.

---

### Cluster #154 `0x18008ccd2` (2 members) — obfuscated syscall batch resolver (noreturn) [high] 

**What it does**: Sibling of cluster-136 but smaller: resolves 75 syscalls via inline-obf hash-matching against ntdll's exports, caches them in a private table, and makes 18 direct calls to internal setup routines. Ends in int3 because control forks into never-returning worker threads.

**Evidence**: 11632 bytes, 686 mov + 334 xor + 314 imul + 311 movabs; 18 direct + 75 indirect calls; terminal int3. 0x94d049bb133111eb anchor.

---

### Cluster #155 `0x180226ca2` (2 members) — X.509 certificate loader/parser (.cer string ref) [high] 

**What it does**: Each sibling loads a certificate file: scans path tokens for `.cer`, maps the file (via one of b.dll's zero-import resolved syscalls), parses the DER TLV structure (lots of lea / cmp / je for tag walking), validates issuer/subject against pinned hashes 0x81af6dbf... and 0xf07c69c256ba7497, builds an in-memory `X509_CERT` struct. One indirect call per required crypto primitive (hash/verify/decode).

**Evidence**: 3640-byte function; references string `W:.cer` at 0x18030451a; 38 direct + 7 indirect calls; 301 mov + 59 cmp + 47 lea; hot constants include 0x81af6dbf49214690.

---

### Cluster #156 `0x180098fe3` (2 members) — inline-obf bit-shifter / bitstream reader (shr-dense) [high] 

**What it does**: Each function reads obfuscated bitfields from a stream buffer. The 73 shrs across 416 instructions indicates extraction of fixed-width fields of varying widths (classic bitstream reader unrolled). Two indirect calls feed the extracted values into obfuscated handlers.

**Evidence**: 1501 bytes, 252 mov + 73 shr + 24 movabs + 16 xor + 15 imul; 2 indirect calls; 0x94d049bb133111eb anchor.

---

### Cluster #157 `0x18012ccd2` (2 members) — inline-obf 3-call sequencer (lea-stable prologue) [high] 

**What it does**: Thin orchestrator that lea-loads a local buffer, calls two direct helpers to populate it, then issues one obfuscated indirect call to transmit/process. The 7 nops around the call sites are MSVC's `/hotpatch` padding — this function was built to accept live patching (e.g. by the anti-cheat update channel).

**Evidence**: 341 bytes, 28 mov + 9 xor + 8 movabs + 7 imul + 3 call (2 direct, 1 indirect); 0x94d049bb133111eb anchor; 7 nops suggest hot-patch target. Callers=2.

---

### Cluster #158 `0x18019dc0c` (2 members) — huge obfuscated processor with negation (neg-heavy) [medium] 

**What it does**: Large obfuscated transform combining lots of twos-complement negations (29 negs is unusual) with multiplicative mixing and 45 indirect callbacks. Could be an arithmetic-coding entropy stage or a bignum operation — the negation pattern fits signed Montgomery reductions or ECC point negation.

**Evidence**: 5613 bytes, 381 mov + 141 imul + 135 movabs + 131 xor + 29 neg + 26 lea; 11 direct + 45 indirect calls; terminal jmp; 0x94d049bb133111eb anchor.

---

### Cluster #159 `0x1800e594b` (2 members) — inline-obf 3-call chained dispatcher (1 direct + 2 indirect) [high] 

**What it does**: Decodes and dispatches three sequential calls on a decoded object: one to a static helper (direct) and two to decoded callbacks (indirect). Classic obfuscated 'validate then act twice' primitive.

**Evidence**: 91 instructions, 34 mov + 9 movabs + 9 xor + 7 imul + 5 nop; 1 direct + 2 indirect calls; terminal jmp; 0x94d049bb133111eb anchor.

---

### Cluster #160 `0x1800f1afc` (2 members) — inline-obf bitmask builder with saturation (0x7fffffffff) [high] 

**What it does**: Each sibling decrypts a 64-bit value via the inline-obf chain then clamps/masks the low 39 bits (0x7fffffffff) — typical for a seconds-since-epoch / ticks-since-boot value that must fit a specific field size. One indirect call writes the masked result into a telemetry slot.

**Evidence**: 225 bytes, 13 mov + 6 push + 6 shr + 6 xor + 6 pop + 5 movabs + 5 imul; hot constant 0x7fffffffff = 2^39-1 (39-bit saturate / TAI second-count mask).

---

### Cluster #161 `0x1800ffd11` (2 members) — bignum multi-precision adder/multiplier (adc+setb heavy) [high] 

**What it does**: Fully unrolled bignum arithmetic (likely 384-bit or 512-bit): 50 pairs of `setb+adc` propagate carries across limbs; 114 imul do schoolbook multiplication. Matches an RSA / ECC field arithmetic routine for signature verification of the EAC update channel.

**Evidence**: 2879 bytes, 191 mov + 161 add + 114 imul + 81 shr + 66 xor + 50 shl + 50 setb + 50 adc — the exact adc+setb pattern used for schoolbook bignum addition carry propagation. Also has 0xb76ee3921c7ddfdb and other key-sized constants.

---

### Cluster #162 `0x180174b19` (2 members) — inline-obf 12-way indirect dispatcher [high] 

**What it does**: Decodes 12 obfuscated function pointers in one function, calls each in a fixed sequence (12 indirect calls back-to-back after lea/sub arg setup). Looks like a 12-step initialisation sequence or 12-callback publisher.

**Evidence**: 380 bytes, 31 mov + 14 sub + 12 lea + 12 call (all indirect), 4 movabs + 4 imul + 4 xor; terminal jmp.

---

### Cluster #163 `0x18011c2cd` (2 members) — obfuscated big-switch handler (39 indirect) [high] 

**What it does**: Large dispatcher: decodes a tag parameter, routes it to one of 32 obfuscated callbacks via a keyed jump table, plus 7 direct helpers for common paths. Classic 'message pump' / command handler shape at the intersection of inline-obf and dispatcher architectures.

**Evidence**: 3910 bytes, 370 mov + 61 movabs + 52 lea + 41 sub + 39 xor + 39 call (7 direct + 32 indirect); 0x94d049bb133111eb anchor.

---

### Cluster #164 `0x18011db78` (2 members) — NTSTATUS-table -> errno translator big-switch [medium] 

**What it does**: Sequential cmp/je chain against 47+ NTSTATUS values, each mapped to a smaller internal error code. The 0xc0000000010101 constant is used as a mask template to detect the NTSTATUS SEVERITY+FACILITY+code layout. Returns the translated error after jumping through the dense switch.

**Evidence**: 3122 bytes, 221 mov + 104 xor + 71 imul + 60 cmp + 47 je + 42 jmp; hot constant 0xc0000000010101 looks like a tagged NTSTATUS base (0xc0000000 | sub-code); 0x94d049bb133111eb anchor.

---

### Cluster #165 `0x18021f8ae` (2 members) — inline-obf small leaf with ret (bool getter) [high] 

**What it does**: Pushes 3 nonvolatiles, decodes 5 obfuscated keys, calls one internal validator, returns bool. Classic small obfuscated predicate.

**Evidence**: 52 instructions, 8 mov + 7 movabs + 7 xor + 6 pop + 5 imul + 4 shr + 3 push; 1 direct call; terminal ret; 0x94d049bb133111eb anchor.

---

### Cluster #166 `0x1802150fc` (2 members) — inline-obf branched leaf (5 je paths) [high] 

**What it does**: 5-way early-exit obfuscated validator: decodes 4 test values, compares the input against each in turn, jumping to a common exit on match. Typical 'is this one of N known values?' obfuscated check.

**Evidence**: 79 instructions, 13 mov + 10 xor + 8 imul + 5 movabs + 5 je + 4 shr + 4 test + 4 cmp; 0x94d049bb133111eb anchor.

---

### Cluster #167 `0x180125fd5` (2 members) — inline-obf medium orchestrator (13 calls) [high] 

**What it does**: Each sibling runs a 13-step operation: 10 hot-helper calls and 3 obfuscated callback invocations. The dense shl (15) + lea (24) hints at bit packing / serialisation. Likely a telemetry frame builder.

**Evidence**: 1294 bytes, 112 mov + 26 movabs + 24 pop + 24 lea + 18 xor + 17 imul + 15 shl + 14 sub; 10 direct + 3 indirect calls; terminal jmp.

---

### Cluster #168 `0x18012d22f` (2 members) — inline-obf 6-call validator with bool result [high] 

**What it does**: Decodes 5-6 configuration parameters, iterates through 13 je guard checks, makes 2 direct helper calls and 4 obfuscated indirect callbacks. Likely a 'verify X before Y' guard with 4 pluggable predicates.

**Evidence**: 1099 bytes, 72 mov + 24 xor + 21 cmp + 20 movabs + 16 imul + 15 add + 13 je + 9 sub; 2 direct + 4 indirect calls; 0x94d049bb133111eb anchor.

---

### Cluster #169 `0x1801f2c72` (2 members) — minimal inline-obf arithmetic leaf (tiny mixer) [high] 

**What it does**: Smallest useful inline-obf form: decodes exactly one obfuscated 64-bit value with one round of the keyed mix (one shr/xor), ORs it into a shifted base, and tail-jumps. Used as a one-shot pointer-fixup thunk in hot code where the full 5-round mix would be too expensive.

**Evidence**: 28 instructions, 7 mov + 4 movabs + 4 imul + 4 xor + 3 shr + 1 push + 1 shl + 1 or; 0x94d049bb133111eb anchor.

---

### Cluster #170 `0x180140808` (2 members) — obfuscated heavy-frame caller (8 GPR + 4 xmm NV save, 2 keyed calls) [high] 

**What it does**: Each sibling saves the entire nonvolatile register set (8 GPRs + xmm6-9), then invokes two helpers passing a hard-coded obfuscation key as the first argument. The key-param pattern (movabs rcx/rdx, K; call) is EAC's 'encrypted member access' convention — the callee reads/writes a field of the object at [rbp+base] using the key K to XOR-decrypt the slot's contents in place. After the two calls it extracts a float from [rbp+0xb8] via `and 0x7fffff; shr 0x17` (IEEE-754 field decoding).

**Evidence**: At 0x18014080d: push rbp,r15,r14,r13,r12,rsi,rdi,rbx; sub rsp,0x78; movdqa [rsp+0x30],xmm9; movdqa [rsp+0x40],xmm8; movaps [rsp+0x50],xmm7; movaps [rsp+0x60],xmm6; movabs rdx,0x9103907232c0bbb5; call ...; mov rdx,[rbp+0x50]; movabs rcx,0x971634e44842d817; call — two keyed helper calls with movabs-passed keys.

---

### Cluster #171 `0x1801b5c20` (2 members) — inline-obf state-save orchestrator (5 calls, jmp terminal) [high] 

**What it does**: Each sibling saves up to 8 registers, decodes 4 obf keys, walks a small state-tree through 13 cmps, makes 4 direct helper calls and one indirect final-step call, tail-jumps to a cleanup. Looks like a 'begin-transaction' routine.

**Evidence**: 777 bytes, 63 mov + 16 pop + 13 cmp + 12 movabs + 10 sub + 8 push + 8 imul + 8 xor; 4 direct + 1 indirect calls; 0x94d049bb133111eb anchor.

---

### Cluster #172 `0x1801bfd10` (2 members) — keyed null-check vtable method dispatcher (0x7c5eea... key) [high] 

**What it does**: Both siblings load a specific object-field at offset 0x928 (an optional sub-object pointer), null-check it, and if present issue one keyed helper call with the constant 0x7c5eea7ab4795754 as the obfuscation key. Matches 'if (self->callback) self->callback_keyed(arg)' with encrypted member access.

**Evidence**: At 0x1801bfd10: 8 pushes (rbp..rbx) + save xmm6-8; mov rcx,[rbp+0x928]; test rcx,rcx; je skip; movabs rdx,0x7c5eea7ab4795754; call — same keyed-field-call pattern as cluster 170 but guarded by an explicit null-check on a specific far-offset member [rbp+0x928].

---

### Cluster #173 `0x1801ea5dc` (2 members) — inline-obf short predicate (single indirect call) [high] 

**What it does**: Decodes 3 keys, runs the inline-obf mixer once, invokes one obfuscated callback, returns. Classic small keyed indirect-call wrapper.

**Evidence**: 50 instructions, 17 mov + 5 push + 5 pop + 5 xor + 5 imul + 4 movabs + 3 shr; 1 indirect call; 0x94d049bb133111eb anchor.

---

### Cluster #174 `0x18020586c` (2 members) — NV register-save prologue (SEH funclet or try-block entry) [high] 

**What it does**: Each sibling is a stub function that preserves the full nonvolatile register set, performs one trivial compare against a flag at [rbp+0x30e] (likely 'is dispatch requested?'), and if not, restores and returns. This is characteristic of a C++ SEH __finally funclet or a compiler-emitted scope entry that only acts when a specific flag is set.

**Evidence**: At 0x18020586c: identical 8-GPR save + xmm6-8 save as cluster 170/172 but body collapses to `cmp byte[rbp+0x30e],1; jne +2` then immediate epilogue — the body is essentially empty except for the compare. Followed by full register restore.

---

### Cluster #175 `0x18020dda0` (2 members) — obfuscated tiny wrapper with 2 indirect calls [medium] 

**What it does**: Small 75-byte wrapper: decodes one obfuscated value via a single xor-chain (not the full 5-round mix), invokes two indirect callbacks in sequence, returns. Likely a lightweight 'pre-hook, post-hook' wrapper around a short critical section.

**Evidence**: 22 instructions, 8 mov + 4 xor + 2 call + 1 movabs; hot constant 0x67d364e45eea0b1e (single key).

---

### Cluster #176 `0x18022b5f0` (2 members) — MSVC memcpy small-size jump table (lengths 0-15, SSE) [high] 

**What it does**: This is the MSVC CRT inline memcpy variant for buffers <=15 bytes: computes a jump-table offset from the length r8, jumps to an unrolled hand-written copy for that exact byte count. Each cluster sibling (0x18022b5f0 and 0x18022bc30) is one of the two canonical copies (likely one is memcpy and the other is memmove-forward or a reverse variant). Confirmed to be the MSVC intrinsic family referenced in the context (b.dll's `__memmove_small` and `__memcpy` are known at 0x180291f30 for the big variant).

**Evidence**: At 0x18022b5fa: cmp r8,0xf; ja +X; mov r9d,[r10 + r8*4 + 0x38a000]; add r9,r10; jmp r9 — canonical MSVC `__memcpy` small-size dispatch; followed by 16 compact copy helpers (mov qword/dword/word/byte in pairs) for each length 0..15.

---

### Cluster #177 `0x18022b8a0` (2 members) — SSE memcpy aligned-chunk main loop (reverse direction) [high] 

**What it does**: Each sibling is a specialised 16-byte-at-a-time SSE memcpy / memmove copy loop (one forward, one backward) with alignment peeling: head unaligned copy, align destination, main loop doing 128-byte copies via movaps + movups, then a tail. This is the body the cluster-176 jump table calls into for lengths >=16.

**Evidence**: At 0x18022b8a0: movups xmm2,[rdx]; sub rdx,rcx; add rcx,r8; movups xmm0,[rcx+rdx-0x10]; sub rcx,0x10 ... test cl,0xf (alignment check), then fall through to `shr r9,7; je...` 128-byte chunked loop.

---

### Cluster #178 `0x18022bee0` (2 members) — AVX memcpy jump table + AVX non-temporal main loop [high] 

**What it does**: The AVX-CPU variant of memcpy: head jump-table for small sizes (0..15, same layout as the SSE one), then falls into a vmovdqu/vmovntdq main loop that uses non-temporal stores (vmovntdq) for cache-friendly bulk copies. Dispatched based on the CPUID AVX feature bit by the module's CPU-feature router.

**Evidence**: At 0x18022beea: cmp r8,0xf; ja +X; mov r9d,[r10+r8*4+0x38a0e0]; jmp r9 (identical shape to cluster-176 but at a different table offset). Mnemonic histogram: 43 vmovdqu + 15 vmovntdq + 8 vmovdqa.

---

### Cluster #179 `0x18022dda0` (2 members) — hash-resolved import thunk (sub+call+add+jmp rax) [high] 

**What it does**: Each 15-byte sibling is a per-API thunk for b.dll's zero-import hash-resolved API dispatch: calls a specific 'resolve-this-API-by-hash' helper (different helper per sibling: 0x180228f6e, 0x180228f9a, ...), which returns the resolved real function pointer in rax, then tail-jumps to it preserving the original argument registers (rcx/rdx/r8/r9 untouched). This matches the known architectural fact 'b.dll has ZERO imports (direct syscalls + hash-dispatched resolution)'.

**Evidence**: Exact pattern: sub rsp,0x20; call 0x180228f6e (resolver); add rsp,0x20; jmp rax — the resolver returns the resolved API address in rax, and this thunk forwards.

---

### Cluster #180 `0x18022ddd0` (2 members) — hash-resolved import thunk with 3-arg save (longer variant) [high] 

**What it does**: Longer variant of cluster 179: for calls where the resolver might clobber rcx/rdx/r8, the thunk spills them into shadow space, calls the resolver, restores them, and jumps. Same hash-dispatched-resolution convention. The resolver target differs per sibling (one-to-one per resolved API).

**Evidence**: At 0x18022ddd0: sub rsp,0x38; mov [rsp+0x20],rcx; mov [rsp+0x28],rdx; mov [rsp+0x30],r8; call 0x180228fc6 (resolver); mov rcx,[rsp+0x20]; mov rdx,[rsp+0x28]; mov r8,[rsp+0x30]; add rsp,0x38; jmp rax.

---

### Cluster #181 `0x18022e504` (2 members) — PE/ELF header-field setter (bitfield splitter) [medium] 

**What it does**: Parses a bit-packed header byte at [r8+1] into individual boolean fields in a destination struct at [rdx+0xf0], [rdx+0xf1], etc. The error code 0x80200001 (looks like a BG_E_... BITS or custom error) indicates a specific header-validation failure path. Both siblings parse closely related formats.

**Evidence**: At 0x18022e52e: mov al,[r8+1]; shr al,7; mov [rdx+0xf0],al; mov al,[r8+1]; shr al,6; and al,bpl; mov [rdx+0xf1],al — extracting bit 7, then bit 6, from a single byte into separate struct fields. Early error exit mov eax,0x80200001 (HRESULT-like).

---

### Cluster #182 `0x180232e11` (2 members) — 1-byte ret placeholder (no-op function) [high] 

**What it does**: Pure no-op functions — possibly vestigial callback slots that the CRT or an EAC module patches at runtime, or compile-time placeholders for optional hooks. Many Windows CRT tables contain such stubs (e.g. _initterm's null terminator).

**Evidence**: Exactly one byte: 0xC3 (ret) at 0x180232e11, followed by int3 padding. Same at 0x1802333da.

---

### Cluster #183 `0x18028023d` (2 members) — UTF-8 / byte-string scanner (inc+cmp+movzx) [medium] 

**What it does**: Byte-at-a-time scanner: 11 inc instructions driving a pointer across a buffer, 6 movzx loading individual bytes, 6 test/jne for classifying them. Matches a UTF-8 decoder / path-normaliser / JSON tokeniser. The split (terminal mov not ret) means this is one lobe of a larger function.

**Evidence**: 612 bytes, 65 mov + 11 lea + 11 cmp + 11 inc + 6 movzx + 6 test + 6 jne + 6 je; 1 direct call; terminal mov (non-ret — split funclet).

---

### Cluster #184 `0x180250b13` (2 members) — MSVC shared epilogue tail (small variant, 18 bytes) [high] 

**What it does**: Shared epilogue that also commits one in-flight value (esi → [r11+0x2c], likely a position/offset update in a decoder state) before popping nonvolatiles. Jumped-to from multiple return paths of its parent function to centralise the state commit.

**Evidence**: 18 bytes: mov rbp,[rsp+0x48]; mov [r11+0x2c],esi; pop r15; pop r14; pop r13; pop rdi; pop rsi; ret — epilogue with one pre-return write back to a state struct.

---

### Cluster #185 `0x1802819a0` (2 members) — Brotli literal/insert-only emitter (single call) [medium] 

**What it does**: Thin inner function with many stack-passed parameters performing one call to a sub-worker (likely a Brotli command-list extender). The caller count of 2 and the specific stack-arg layout matches 'entry from 2 similar outer helpers' in the compressor.

**Evidence**: 136 bytes, 18 mov + 5 push + 2 sub + 1 call + 1 ja; reads [rsp+0x108]/[rsp+0xe0]/[rsp+0xe8]/[rsp+0xb8]/[rsp+0xb0] — many stack args, typical of a called helper deep in a nested pipeline. 2 callers.

---

### Cluster #186 `0x18023b500` (2 members) — compressor inner loop (lea+shr dominated) [medium] 

**What it does**: Pure arithmetic loop: iterates over an input buffer with explicit lea/add/cmp bookkeeping, shr for extracting bit-fields, test/branch for early-exit checks. Consistent with an inner Brotli/Huffman code-length computation or a canonical Huffman code assembler.

**Evidence**: 574 bytes, 39 mov + 21 cmp + 18 add + 15 lea + 7 shr + 7 sub + 6 test; no calls; terminal ret. 2 callers.

---

### Cluster #187 `0x18023b140` (2 members) — SWAR byte-fill / canonical-Huffman code emitter (0x101010101010101) [high] 

**What it does**: Each sibling builds a byte-table in 8-byte strides using SWAR 0x101010101010101 multiplies to broadcast a code-length value across 8 bytes at once. Classic canonical-Huffman code-length table builder (the 'decoder-table fill' step in zlib/Brotli/deflate decoders). The 6 callers are the different Huffman tables the decoder initialises per meta-block.

**Evidence**: At 0x18023b140: large prologue saving 7 NV GPRs + 0x18 locals; hot constant 0x101010101010101 — the canonical SWAR broadcast for setting every byte of a qword to a value. 237 instructions with many lea + shl + inc. 6 callers.

---

### Cluster #188 `0x18024007d` (2 members) — MSVC /GS __security_check_cookie epilogue [high] 

**What it does**: Both siblings are epilogue-only functions carved out by the compiler for frames that end in a GS-cookie check: load the saved cookie, XOR with current rsp, call the security_check_cookie helper (same semantic as the driver's 0x14027bdd0 anchor), then tear down the frame. Shared by multiple parent returns to minimise cookie-check code size.

**Evidence**: Exact bytes at 0x18024007d: mov rcx,[rsp+0x2c0]; xor rcx,rsp; call 0x180185a78 (= __security_check_cookie); add rsp,0x2e0; pop r14; pop r13; pop rdi; pop rsi; pop rbx; ret.

---

### Cluster #189 `0x180241380` (2 members) — small 4-way call dispatcher (early je-chain) [high] 

**What it does**: Classic C-switch dispatch: 3 je comparisons each leading to one of 4 direct calls, each with its own balanced sub/add stack frame and ret. Essentially an inlined jump-table with branches. Likely an 'opcode handler' dispatcher for a small 4-command protocol.

**Evidence**: 179 bytes, 17 mov + 4 sub + 4 call + 4 add + 4 ret + 3 je + 1 cmp + 1 jne.

---

### Cluster #190 `0x18024148c` (2 members) — obfuscated hash-table lookup (Brotli hash-dict probe) [high] 

**What it does**: Probes a Brotli static dictionary using four hash variants (one per bucket width — H2/H3/H4/H5), compares the returned key against a target, and returns the match info. The four 0xcf1bbcdcb* constants map to different `kHashMul` suffixes used in the Brotli C reference.

**Evidence**: 471 bytes, 35 mov + 12 sub + 11 movabs + 10 imul + 9 je + 8 jmp + 6 lea; hot constants 0xcf1bbcdcb7a56463 / 0xcf1bbcdcbf9b0000 / 0xcf1bbcdcbfa56300 / 0xcf1bbcdcbb000000 — multiple Brotli hash-multiplier variants side-by-side.

---

### Cluster #191 `0x1802416c0` (2 members) — compressor meta-block optimiser (large mov/cmp DP) [medium] 

**What it does**: Dense bookkeeping function with heavy lea/cmp/sub — walks a cost table and picks optimal transitions, calling 4 helpers for the sub-steps. Fits Brotli's block-split-and-literal-cost recomputation stage.

**Evidence**: 2035 bytes, 197 mov + 47 cmp + 39 add + 37 lea + 35 sub + 14 test + 14 jne + 12 jae; 4 direct calls; 1 caller (specialised entry).

---

### Cluster #192 `0x180251ea0` (2 members) — compressor command emitter (movdqu-batched) [medium] 

**What it does**: Command-queue writer: appends compressor commands into an output buffer using 16-byte SSE stores (10 movdqu) for bulk fills, with scalar fallbacks for tail bytes. The 9 direct calls likely invoke each command-type's packer (literal, insert, copy, distance...).

**Evidence**: 1481 bytes, 164 mov + 36 cmp + 30 add + 25 sub + 25 lea + 12 jmp + 10 movdqu + 9 call (all direct).

---

### Cluster #193 `0x180254c50` (2 members) — compressor range-check / stream-parse routine [medium] 

**What it does**: Heavily-branched buffer walker with 18 jae bounds-checks. Walks structured compressor state, dispatches to 8 helper routines based on cmp outcomes. Likely the block-split boundary computer or the entropy-coding partitioner.

**Evidence**: 2050 bytes, 169 mov + 65 cmp + 47 lea + 44 add + 27 sub + 20 xor + 19 jmp + 18 jae; 8 direct calls.

---

### Cluster #194 `0x180255460` (2 members) — compressor top-level pipeline driver (20 helper calls) [high] 

**What it does**: Orchestrates an entire compression pass: calls 20 specialised helpers (hash-table build, backward-reference search, cost estimate, meta-block split, literal/insert/copy emit, histogram, block-splitter, canonical Huffman build, bitstream flush). The 4 Brotli-hash constants are embedded directly, indicating this function builds all hash views at once.

**Evidence**: 3157 bytes, 276 mov + 86 cmp + 61 lea + 55 sub + 42 add + 41 jmp + 36 je + 27 jne + 20 calls (all direct). Constants: 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000 — full Brotli hash-constant family.

---

### Cluster #195 `0x180291102` (2 members) — MSVC shared epilogue tail (6 pop + ret) [high] 

**What it does**: Pure shared epilogue: pops six nonvolatiles and returns. Jumped-to from multiple parent functions as a code-folded tail.

**Evidence**: 18 bytes, 8 instructions: mov (one), 6 pop, ret.

---

### Cluster #196 `0x1802737d0` (2 members) — Brotli static-dictionary transform applier [high] 

**What it does**: Looks up and applies a static-dictionary transform: reads from a decoder state, hash-locates a candidate transform using the 0xcf1bbcdcbb000000 hash, computes the transformed output bytes. Matches Brotli's 121-transform static dictionary lookup.

**Evidence**: 691 bytes, 73 mov + 20 cmp + 12 add + 10 sub + 8 push + 8 pop + 7 lea + 7 jne; hot constants 0xcf1bbcdcbb000000. 6 callers (shared across sibling compressor stages).

---

### Cluster #197 `0x1802801a0` (2 members) — bit-counting / size-class lookup (shl+dec+cmovb) [medium] 

**What it does**: Performs 3 shifts and 2 decrements against the input, uses `cmovb` (conditional on below) to select between two computed sizes — classic 'round up to power of two' / 'size-class from length' helper used by allocators or by Huffman code-length normalisers.

**Evidence**: 157 bytes, 19 mov + 5 push + 3 sub + 3 cmp + 3 shl + 2 dec + 1 cmovb + 1 lea; no calls. 1 caller.

---

### Cluster #198 `0x18027b800` (2 members) — compressor command-list writer (very large mov-dominated) [medium] 

**What it does**: Large flat-control function that iterates command structures and emits them to the output buffer. Combines bounds-checks (jae), command-field extraction (mov/lea), and 5 helper calls likely for emit-literal/emit-copy/emit-distance/emit-insert/flush.

**Evidence**: 2831 bytes, 296 mov + 75 cmp + 55 add + 50 lea + 37 sub + 24 jae + 20 jne + 18 jmp; 5 direct calls.

---

### Cluster #199 `0x18027e0a0` (2 members) — compressor inner small orchestrator (3 calls, aligned SSE) [medium] 

**What it does**: Pushes 8 regs, uses 5 movups for 16-byte block copies (likely to initialise a local command buffer), issues 3 direct helper calls. Smaller sibling of cluster-192; likely a per-command finaliser.

**Evidence**: 311 bytes, 34 mov + 8 push + 6 lea + 5 movups + 4 cmp + 4 xor + 3 add + 3 call; 3 callers.

---

### Cluster #200 `0x18027ee7d` (2 members) — MSVC shared epilogue tail (sub+add+8 pop+ret) [high] 

**What it does**: Shared epilogue that undoes a frame with specific stack adjustments (both sub and add present, likely one is a saved-RBP style and one is the actual deallocation). Pops 8 nonvolatiles. Common target for code-folding tail-jumps across sibling compressor routines.

**Evidence**: 28 bytes, 12 instructions: 8 pop + mov + sub + add + ret — no branches, no calls.

---

## Slice: adll top-30 clusters

**30 cluster findings.** Verify coverage: 8 verified.

### Cluster #1 `0x180022c8e` (28 members) — inline-obf hash-dispatched helper (mid-size, no IAT) [high] [VERIFIED]

**What it does**: Each of the 28 functions is a mid-sized obfuscated worker that takes an encrypted pointer/handle in RDX, decrypts it via the universal SEED chain (movabs rax,0x94d049bb133111eb; imul rdx,rax; shr/xor/imul/xor rdx), then walks an object at RDI (sees [rdi+0x130], [rdi+0x138] on entry) and makes 17 indirect calls through decoded function slots. They have zero IAT imports because the real targets are resolved at runtime out of the global VM function-table (hash dispatched).

**Evidence**: 0x180022c8e prologue push r15..push rbx; sub rsp,0x88; movabs rax,0x94d049bb133111eb @0x180022ca7; imul rdx,rax; shr r12,0x20; mov rcx,rdx; shr rcx,0x3c; shr r12,cl; xor r12,rdx; imul r12,rax; xor r12,rsi (classic MBA decrypt), then mov r14,[rdi+0x138]; imul eax,r12d,0x74f1b68; xor eax,[rdi+0x130]; cmp eax,0xb4851a6e (encoded vtable tag check). 19 direct-call, 17 indirect-call shape confirms hash-dispatch worker.

**Adversarial verdict**: `confirmed` — Byte verification: prologue 8x push + sub rsp,0x88 (bytes at 0x180022c8e-0x180022ca0) matches. SEED 0x94d049bb133111eb at 0x180022ca7 confirmed. MBA decrypt chain (imul rdx,rax; shr r12; xor r12,rdx; imul r12,rax; xor r12,rsi) at 0x180022cb1-0x180022ccd confirmed. Object walk mov r14,[rdi+0x138] at 

**Corrected label**: inline-obf hash-dispatched worker (vtable-tag-gated, 17 indirect dispatches)

---

### Cluster #2 `0x18004dd10` (26 members) — giant inline-obf state-machine dispatcher [high] [UNCERTAIN]

**What it does**: A family of 26 very-large (~1000-1200 insn, ~6 kB) obfuscated dispatchers. Each decrypts its RDX argument with the SEED chain, then executes a long chain of MBA-encoded `movabs K; imul rSEED; xor` steps that produce case indices into 28 indirect call slots and 7 direct calls. The hot constants show SEED repeated 4+ times at the top of the function, meaning several arguments are individually decrypted — these are multi-input state-machines (e.g. an event-dispatch step that decodes self-ptr, handler-table, and payload-key).

**Evidence**: 0x18004dd10 first four hot constants are all 0x94d049bb133111eb (SEED) at 0x18004dd84/0x18004dda9/0x18004ddba/0x18004dddf — three independent argument decryptions. Terminal ret with 7 direct + 28 indirect calls and 1224 insns puts it in the dispatcher band. Consistent prologue (8× push + sub rsp,>0x80) across all 26 members.

**Adversarial verdict**: `uncertain` — Macro label confirmed: dossier shows size 6171 B, 1224 insn, direct=7 indirect=28, 200 movabs / 150 imul — matches 'giant inline-obf multi-step dispatcher'. But the specific sub-claim 'three independent SEED-decrypt chains / three independent argument decryptions' is REFUTED by bytes: at 0x18004dd84

**Corrected label**: giant inline-obf multi-key dispatcher (two keys derived from one encrypted stack-slot via paired SEED chains)

---

### Cluster #3 `0x1800403d0` (24 members) — LoadLibraryW module-loader wrapper (inline-obf) [high] [VERIFIED]

**What it does**: 24 variants of an obfuscated dynamic-library loader stub. Each takes an encrypted DWORD/pointer, decodes it via SEED, synthesizes a wide module-name string on the stack (the `movabs r13,...; movabs r9,...` pair at the top holds two UTF-16 ciphertext chunks that are XOR-folded with r12 after SEED-decrypt), then invokes KERNEL32!LoadLibraryW once and returns the HMODULE. The 2 direct + 2 indirect calls are: the IAT LoadLibraryW thunk + a free-the-decoded-string helper, plus two guarded indirect dispatches on success.

**Evidence**: 0x1800403d0 first six insns match the inline-obf shape; at 0x1800403e6 and 0x1800403f0 two large literals (0xe9590660ecd83a4c, 0x4639cd9c54dc6ac3) are loaded before the SEED imul chain — these are the XOR-encrypted module-name ciphertexts. IAT ref is exactly `KERNEL32.dll!LoadLibraryW`, direct_calls=2 indirect_calls=2.

**Adversarial verdict**: `confirmed` — Byte verification: prologue 8x push + sub rsp,0x88 confirmed. Two ciphertext constants 0xe9590660ecd83a4c and 0x4639cd9c54dc6ac3 at 0x1800403e6 and 0x1800403f0 confirmed. SEED at 0x1800403fa confirmed, decrypt chain into r12 at 0x180040404-0x180040423 confirmed. Dossier confirms: iat_refs=['KERNEL32

**Corrected label**: latched LoadLibraryW module-cache stub (cmpxchg-guarded, single-shot)

---

### Cluster #4 `0x1800449a4` (19 members) — inline-obf indirect-fan-out helper (callback batch invoker) [high] [VERIFIED]

**What it does**: 19 medium functions (~300 insn) with 0 direct calls and 15 indirect calls — they dereference a decrypted table pointer (SEED-decoded input), then issue a batch of indirect `call` through resolved slots. The `neg` mnemonic (9×) is the signature of the chain `mov rax,[rip+T]; neg rax; call [rax+K]` that walks negative-offset slots relative to a decrypted anchor — Epic's standard runtime-function-table invocation pattern.

**Evidence**: 0x1800449a4 constants 0xd02a611dd64838ae and 0x820a9d764fd42eae loaded at 0x1800449bf/0x1800449c9 then imul'd with SEED at 0x1800449f3; top mnemonics show neg=9 and 15 indirect calls with 0 direct — matches the `imul; neg; call [rax+off]` runtime-fn-table dispatch idiom.

**Adversarial verdict**: `confirmed` — Byte verification: constants 0xd02a611dd64838ae at 0x1800449bf and 0x820a9d764fd42eae at 0x1800449c9 confirmed. SEED at 0x1800449f3 confirmed. Dossier: direct_calls=0, indirect_calls=15, neg=9, iat_refs=[] — all exactly as claimed. 15 indirect calls through registers (mostly rax, with r8 and r13) co

**Corrected label**: inline-obf table-resolved indirect fan-out invoker (SEED->neg->table-read->call reg, 15 slots)

---

### Cluster #5 `0x18001ead4` (19 members) — LoadLibraryW module-loader wrapper variant-B (smaller) [high] [VERIFIED]

**What it does**: A smaller (208 insn) sibling of Cluster #3: 19 functions that resolve a single encoded module name and call LoadLibraryW once, with lighter post-processing (2 direct + 2 indirect). These are the inlined one-shot loader stubs used at specific call-sites where only one dependent dll is required.

**Evidence**: Identical shape to #3 but shorter: 0x18001ead4 holds SEED at 0x18001eb1d after two ciphertext constants 0xecd984e27131f865, 0xdf63ff3356a6705a; single IAT entry `KERNEL32.dll!LoadLibraryW`; 975 B vs. 1035 B; 208 vs. 225 insns.

**Adversarial verdict**: `confirmed` — Byte verification: prologue 8x push + sub rsp,0x88 confirmed. Ciphertexts 0xecd984e27131f865 at 0x18001eaf5 and 0xdf63ff3356a6705a at 0x18001eaff confirmed. SEED at 0x18001eb1d confirmed. MBA decrypt into r12 at 0x18001eb27-0x18001eb43 confirmed. Dossier: size 975 B, 208 insn (both exactly as claime

**Corrected label**: short latched LoadLibraryW cache stub (variant-B, 208 insn)

---

### Cluster #6 `0x18003c676` (16 members) — LoadLibraryW module-loader + symbol resolver (direct=4) [high] [UNCERTAIN]

**What it does**: 16 functions that combine Cluster-3 behaviour with a small follow-on chain of 4 direct calls — typical `LoadLibraryW → GetProcAddress* via internal hash-resolver → store resolved pointer` sequence. The imul-heavy block builds a 64-bit symbol hash inline from stacked plaintext chunks, hands it to the resolver.

**Evidence**: 0x18003c676: 3 ciphertext constants (0xf38b8aa3a81811ca, 0xb0c1801ce1d6836a, 0x7164d02c6733aacb) + SEED at 0x18003c6aa; IAT=[LoadLibraryW]; direct_calls=4 indirect_calls=2; 290 insns.

**Adversarial verdict**: `uncertain` — Byte verification: three ciphertext constants 0xf38b8aa3a81811ca, 0xb0c1801ce1d6836a, 0x7164d02c6733aacb at 0x18003c68c/0x18003c696/0x18003c6a0 confirmed. SEED at 0x18003c6aa confirmed. Dossier: direct_calls=4, indirect_calls=2 (one is LoadLibraryW at 0x18003ca55 via IAT 0x180100b10), 290 insn, 1421

**Corrected label**: latched LoadLibraryW cache stub with multi-chunk wide-name synthesis (4 string-decode calls to 0x1800e88a0 before single LoadLibraryW)

---

### Cluster #7 `0x1800515c3` (14 members) — pure inline-obf computation / table initializer (zero calls) [high] [VERIFIED]

**What it does**: 14 leaf functions with 0 direct AND 0 indirect calls, 200-700 instructions dominated by mov/xor/imul/sub/shl/shr. They are pure MBA transforms that consume an input, run it through 20+ chained `movabs K; imul SEED; xor; shl; shr` rounds, and write to a global table. Note 11 members are in the adjacent 0x1800a9*** region — this looks like a bank of per-algorithm constant generators (e.g. per-tenant handshake-key schedule) loaded into RW tables during init.

**Evidence**: 0x1800515c3 has direct_calls_count=0 indirect_calls_count=0, 683 insns, top mnemonics mov/xor/imul/movabs/sub/shl/shr — a pure arithmetic body. Confirmed by disasm: five movabs ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED, then one big MBA chain writing through [rip+0xac17e] at 0x18005163b. 11 of 14 members cluster in 0x1800a8e95-0x1800aa095 range → table-generator bank.

**Adversarial verdict**: `confirmed` — Byte verification: 5 ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED at 0x18005160b confirmed. Decrypt chain through rbx at 0x180051615-0x180051634 confirmed. Dossier: direct_calls=0, indirect_calls=0, 683 insn, 2873 B, mnemonics mov=276 xor=90 imul=50 movabs=36 sub=35 shl=26 

**Corrected label**: pure-arithmetic inline-obf stack-resident key-schedule generator (zero call sites, builds array on rsp)

---

### Cluster #8 `0x180074b3a` (14 members) — tail-call policy/handler dispatcher (jmp-terminal) [high] [VERIFIED]

**What it does**: 14 very-large (~940 insn, ~4.7 kB) obfuscated orchestrators that end in `jmp` rather than `ret` — they are terminal dispatchers that tail-call into a resolved handler. 8 direct + 34 indirect calls each; the body is a decision tree that selects one of many runtime-registered handlers and transfers execution to it without allocating a new frame.

**Evidence**: 0x180074b3a terminal=jmp, direct_calls=8 indirect_calls=34, size 4704 B; starts with SEED chain at 0x180074b7a, followed by three ciphertext constants (0xa8fcccbde01398a9, 0x3385c8aad5beb924, 0x801de2978ab13de4) consumed by the usual imul/xor pattern.

**Adversarial verdict**: `confirmed` — Byte verification: prologue + sub rsp,0xd58 confirmed. Ciphertexts 0xa8fcccbde01398a9 at 0x180074b66, 0x3385c8aad5beb924 at 0x180074b70, SEED at 0x180074b7a all confirmed. MBA decrypt into r13 confirmed. Third ciphertext 0x801de2978ab13de4 at 0x180074bcc also confirmed (claim listed it). Dossier: te

**Corrected label**: inline-obf tail-call policy dispatcher (8 direct helpers + 34 indirect handlers, jmp-terminal)

---

### Cluster #9 `0x180041a71` (12 members) — small inline-obf import-resolution helper [medium] 

**What it does**: 12 small (~239 insn) functions with 1 direct + 9 indirect calls — the shape of a per-API resolver that hashes an encoded name, looks it up in a 9-slot indirect table, then invokes it. These are the per-function thunks that sit between generic inline-obf callers and the real NTDLL/KERNEL32 target.

**Evidence**: 0x180041a71: SEED at 0x180041ab3 after two ciphertext constants (0xa1e28f6a0d1035bc, 0x9b0c09ab13ce4dd5); direct=1 indirect=9; no IAT (uses runtime resolver).

---

### Cluster #10 `0x18008e986` (11 members) — IPC/shared-mapping teardown helper (CloseHandle/SetEvent/UnmapViewOfFile) [high] 

**What it does**: 11 functions that tear down an inter-process mapped-file + event handshake: UnmapViewOfFile on a decoded base, SetEvent on a paired signal object, CloseHandle on the section/event handles. The 16 indirect calls hit the global IAT-replacement table for those three APIs plus auxiliary cleanup slots. Context: this is the mirror of 0x18009bcae (known manual-map fn that does OpenEventW×3 + OpenFileMappingW + MapViewOfFile) — Cluster #10 is its teardown counterpart.

**Evidence**: 0x18008e986 IAT=[CloseHandle, SetEvent, UnmapViewOfFile]; 164 insns; SEED at 0x18008e99b; post-decrypt branch `cmp byte ptr [rsi+0xb8],1; jne ...` (state flag on the mapping object). Member 0x1800473fc is a sibling of known 0x1800473a0 CreateThread site — same IPC subsystem.

---

### Cluster #11 `0x18005436a` (9 members) — inline-obf arithmetic leaf (small, 2 indirect) [high] 

**What it does**: 9 tiny leaves (~72 insn) that do one SEED decrypt of an argument, apply 3-5 MBA transforms, and make 2 indirect calls through a decoded function pointer. These are the smallest reusable units in the inline-obf hierarchy — single-step 'load encoded arg → call decoded fn' bridges.

**Evidence**: 0x18005436a prologue push/push/sub/mov; SEED at 0x18005437d; followed by 4 ciphertext constants (0x9ec4dbc89d6218f7, 0x8fabf8b9df2587fe, 0x5d91960d41f1fda9, 0xf128d13a629af2d); indirect=2 direct=0; 72 insns.

---

### Cluster #12 `0x180007c08` (9 members) — WoW64/bitness-detection orchestrator (huge, string 'SysWOW64') [high] 

**What it does**: 9 huge (~13 kB, 2540 insn) obfuscated orchestrators. The representative references the wide string `SysWOW64` and performs 47 direct + 80 indirect calls — it is the top-level environment-probing routine that detects whether the loader is running under WoW64, enumerates system directories, and routes into bitness-appropriate loaders (Cluster #3 and #6). Terminal jmp → tail-chains into the next orchestrator.

**Evidence**: 0x180007c08 string_refs=[(0x180009260 → 0x1801003ac, 'W:SysWOW64')]; size 13284 B; 127 total calls; SEED at 0x180007c1e; terminal jmp. Siblings 0x1800a3d36 / 0x1800734f8 lie near known 0x1800473a0 (CreateThread) and 0x180066ce2 (arch detector) — same bootstrap stack.

---

### Cluster #13 `0x18000b658` (9 members) — inline-obf jump-thunk / tail delegator [high] 

**What it does**: 9 small (~95 insn) functions terminating in `jmp` with exactly 1 indirect call, 0 direct. They SEED-decrypt a pointer, derive a single destination, and tail-call it. These are the 'obfuscated jmp [reg]' pattern — effectively encrypted function pointers whose decode step is hidden inside an inline-obf stub.

**Evidence**: 0x18000b658 jmp_count=3 terminal=jmp indirect=1; SEED at 0x18000b673 followed by 4 ciphertext constants (0xc7c9bd6f806fbbf7 .. 0x7b96cd4b0b799d41) — classic 4-term XOR-mix before tail jmp.

---

### Cluster #14 `0x180066ce2` (9 members) — OS/CPU-architecture identity reporter (strings A:x86-32/x86-64/ARM64) [high] 

**What it does**: 9 huge (15.7 kB, 2894 insn) obfuscated builders that format the process' OS + architecture identity. The representative embeds the ASCII literals `A:x86-32`, `A:x86-64`, `A:ARM64`, `A:Unknown`, and the printf template `A:%u.%u %s (Build %u.%u)` — constructing the telemetry string sent later to the EAC/EOS backend. 82 direct + 91 indirect calls → chained through runtime-fn-table plus formatter helpers.

**Evidence**: 0x180066ce2 string_refs contain `A:x86-32`, `A:x86-64`, `A:ARM64`, `A:Unknown`, `A:%u.%u %s (Build %u.%u)`; SEED at 0x180066d34 after 5 stacked ciphertext movabs loads (0xbc279df924c9627b..0x4ab5fbe7f2e63394); size 15758 B; caller=1 → called once from the parent bootstrap orchestrator.

---

### Cluster #15 `0x18004511c` (8 members) — bitfield-extractor / NT-struct walker (shr/and heavy) [medium] 

**What it does**: 8 large (~4.8 kB, 882 insn) obfuscated functions dominated by `shr` (49) and `and` (46). They SEED-decrypt a base address and then extract many bit-fields from an NT structure (likely PEB/LDR/TEB walking or a parsed PE header), producing 14 indirect calls parameterised by extracted field values. Terminal jmp = tail-dispatch into the next stage.

**Evidence**: 0x18004511c top_mnemonics shr=49, and=46, lea=74, movabs=131; SEED at 0x180045137; mem-layout access pattern typical of PEB/LDR_DATA walks. direct=2 indirect=14 terminal=jmp; siblings 0x18005fbe5 / 0x18006052c / 0x180060d76 live in same orchestrator band.

---

### Cluster #16 `0x1800501a0` (7 members) — inline-obf 4-input mixing leaf [high] 

**What it does**: 7 tiny functions (~75 insn) with FOUR independent SEED loads in a row — each decrypts a different argument. They combine 4 encoded inputs into a single result via MBA, make 2 indirect calls with the mixed values. Used as a 4-arg wrapper for calls that need multiple encrypted parameters (e.g. NtCreateFile-shaped calls with handle/attrs/opts/flags).

**Evidence**: 0x1800501a0 constants list begins with SEED four times at 0x1800501aa/0x1800501cf/0x1800501e0/0x180050205 — four distinct argument-decrypt chains. Prologue push/push/push/sub/mov/movabs; size 337 B; 75 insns.

---

### Cluster #17 `0x1800b2592` (7 members) — byte-buffer transformer (add/movzx heavy, likely UTF/CRC/hash accumulator) [medium] 

**What it does**: 7 mid-sized (~458 insn) functions dominated by `add=42` and `movzx=15` with 64 `xor` and 48 `imul`. The pattern is a per-byte loop: `movzx eax,[rsi]; add running_hash,eax; imul running_hash, K; xor running_hash, rotated` — a Rabin/Karp or FNV-style hash loop over an obfuscation-decoded byte stream. Only 2 indirect calls → leaf-like; 54 jmp_count indicates a tight byte-wise inner loop with early-exit branches.

**Evidence**: 0x1800b2592: top mnemonics mov=119, xor=64, imul=48, add=42, movzx=15, jmp_count=54, direct=0 indirect=2; SEED at 0x1800b25a4; subsequent ciphertext constants (0xe9eeb12bcff14cfc, 0x6a4527dfff97d411, 0xcfe508648103b627, 0xcfa8db760ef3ec37) consumed as per-round seeds.

---

### Cluster #18 `0x18003d13f` (7 members) — inline-obf arithmetic leaf (7-member sibling of #16) [high] 

**What it does**: 7 very small leaves (~72 insn, 333 B), 0 direct + 2 indirect, almost identical mnemonic profile to Cluster #16 (movabs=11, imul=10, xor=10) but with only one SEED decrypt instead of four. These are the single-argument variant of the 4-input mixer — simplest inline-obf wrapper that resolves one encrypted fn-ptr.

**Evidence**: 0x18003d13f SEED at 0x18003d151 (just one copy, unlike #16's four), then 4 ciphertext constants (0xe8b16e91692e4d94, 0xc22494fc3bd594b4, 0xff003b16b14654f, 0xcd874406e8cb3635); 72 insns; direct=0 indirect=2 terminal=ret.

---

### Cluster #19 `0x1800a179e` (7 members) — inline-obf vtable/callback walker (direct+indirect mix) [medium] 

**What it does**: 7 mid-large functions (~469 insn, 2.3 kB) with 6 direct + 22 indirect calls — walks a decoded callback table and invokes each entry with per-slot encrypted arguments. A typical use: iterating over registered scan/anti-cheat probe callbacks.

**Evidence**: 0x1800a179e: SEED at 0x1800a17c2; direct=6 indirect=22; 469 insns; 17 jmps; sibling 0x180096a7c lives in the same 0x18009xxxx region as known FNV-1a site 0x18089efb0 — hinting at probe-list iterator chained with per-callback hashing.

---

### Cluster #20 `0x180043a29` (7 members) — inline-obf predicate / policy test leaf (test-heavy) [medium] 

**What it does**: 7 small (~144 insn, 622 B) leaves with `test=5` and 3 indirect calls. Each performs a SEED-decoded integrity probe (computes a hash, compares against an encoded expected value, then conditionally invokes one of three indirect handlers for pass/fail/suspicious outcomes). Probe-policy micro-decider.

**Evidence**: 0x180043a29 top mnemonics include test=5, shr=5; direct=0 indirect=3; SEED at 0x180043a50; 4 ciphertext constants consumed as expected-hash targets.

---

### Cluster #21 `0x1800a7db2` (7 members) — shared inline-obf helper (internally reused, 4 callers) [medium] 

**What it does**: 7 small-to-mid helpers (~186 insn) with 1 direct + 0 indirect calls and a notable callers_count=4 (vs the normal 0 across the rest of the top-30). These are internal library routines reused across several obfuscated worker functions — a thin encrypt/decrypt or lookup helper that does NOT fan out to indirect callback tables but only forwards to one direct helper. All 7 VAs are adjacent in the 0x1800a7***-0x1800a8*** band → packed library section.

**Evidence**: 0x1800a7db2 callers=4 (highest in top-30 non-trivial clusters), direct=1 indirect=0; SEED at 0x1800a7dcc; terminal=jmp (tail-call into the single direct callee). All 7 members in 0x1800a77f0..0x1800a8bb0 range.

---

### Cluster #22 `0x1800609cb` (6 members) — inline-obf indirect-fan leaf (jmp-terminal, 8-slot) [medium] 

**What it does**: 6 mid-small functions (~206 insn) with 0 direct + 8 indirect calls and jmp terminal. They decrypt an argument, dispatch to one of 8 resolved handlers via indirect call, then tail-jump into the winning handler. 8-way function-pointer switch.

**Evidence**: 0x1800609cb: direct=0 indirect=8 jmp_count=15 terminal=jmp; top mnemonics push=8 sub=8 shr=8 call=8 — symmetrical 8-slot shape; SEED at 0x1800609e4.

---

### Cluster #23 `0x1800a6c99` (6 members) — fixed-size 0x58-byte rep-movsd memcpy stub (NOT obfuscated) [high] 

**What it does**: 6 tiny (18 B, 9 insn) trivial memcpy thunks implementing `rep movsd` for a FIXED count of 0x16 dwords (0x58 bytes). Classic MSVC `memmove` idiom for a small inline-expanded context block. The one non-obfuscated cluster in the top-30 — almost certainly the per-call-site inlined copy of a 0x58-byte scan-context structure. Callers: 0 in this report (callers probably jmp'd to them).

**Evidence**: 0x1800a6c99: push rsi; push rdi; mov rdi,rcx; mov ecx,0x16; mov rsi,rdx; rep movsd dword ptr [rdi], dword ptr [rsi]; pop rdi; pop rsi; ret — nine instructions total, 18 B exactly. All 6 members (0x1800a6c99, 0x1800a6f28, 0x1800a7263, 0x1800c87a0, 0x1800c8b50, 0x1800e8c50) share the identical body. ECX=0x16 → 22*4 = 0x58 bytes copied.

---

### Cluster #24 `0x1800b7799` (6 members) — inline-obf 15-way indirect dispatcher (jmp-terminal) [medium] 

**What it does**: 6 mid-large (~401 insn, 1.9 kB) obfuscated dispatchers: 0 direct + 15 indirect calls, jmp terminal, test=17 lea=18. They branch on SEED-decoded input through a 15-slot indirect table, tail-jumping to the chosen handler — the larger sibling of Cluster #22.

**Evidence**: 0x1800b7799 direct=0 indirect=15 terminal=jmp; SEED at 0x1800b77e9 after ciphertexts 0xcd7ba30641a8e488, 0xa12eedd1f96b8b3f; test=17 for case-selection cascade.

---

### Cluster #25 `0x18008ed5a` (5 members) — inline-obf 15-slot indirect leaf (jmp-terminal, smaller) [medium] 

**What it does**: 5 smaller (~184 insn, 913 B) functions with 0 direct + 15 indirect calls and jmp terminal. Identical dispatch shape to Cluster #24 but shorter — the leaf-grade 15-way switch variant used where no additional decode-side logic is required.

**Evidence**: 0x18008ed5a direct=0 indirect=15 terminal=jmp; SEED at 0x18008ed6d; subsequent ciphertexts 0x3a2b63149bfa9bc2, 0xd0153f7db7be5c97 consumed as switch-key material.

---

### Cluster #26 `0x180072f62` (5 members) — inline-obf hash-check / integrity leaf [medium] 

**What it does**: 5 small functions (~141 insn, 565 B) with cmp=7 and 2 indirect calls. SEED-decode input, compute a 64-bit mix against 4 stacked ciphertext constants, compare, branch to one of two indirect handlers. Micro integrity / expected-value verifier.

**Evidence**: 0x180072f62: top mnemonics include cmp=7, shr=7; direct=0 indirect=2; SEED at 0x180072f7a; ciphertexts 0xd13690b56ac425f6, 0x7e4ef7df9379e998, 0xd2417f960d13b93d, 0x1133868b7d370cb6.

---

### Cluster #27 `0x1800b1778` (5 members) — small inline-obf stack-marshaller (push/pop heavy) [medium] 

**What it does**: 5 tiny (~83 insn, 331 B) functions with top mnemonics push=7, pop=7, shr=5 — balanced push/pop pairs, limited movabs=6. They do a SEED decode then marshall arguments onto the stack for 2 indirect calls. Argument-packer wrapper.

**Evidence**: 0x1800b1778 top mnemonics mov=30 push=7 pop=7 movabs=6 imul=6 shr=5 xor=4; direct=0 indirect=2; SEED at 0x1800b179b; 4 subsequent ciphertext constants.

---

### Cluster #28 `0x18004f8e6` (5 members) — inline-obf small leaf (push/xor heavy) [medium] 

**What it does**: 5 tiny (~81 insn, 314 B) sibling of Cluster #27 but with xor=8 instead of extra mov/pop — slightly different final mixing stage. Same role (small SEED-decode-then-2-indirect leaf) with a different final XOR-fold topology.

**Evidence**: 0x18004f8e6 push=7 pop=7 xor=8 movabs=6 imul=6; direct=0 indirect=2; SEED at 0x18004f8fb; ciphertexts 0x93e1b6ad5a68bcf7, 0x6a1a2240b2862c5c, 0xe058f0c1bedf4599, 0xc680003d15610732.

---

### Cluster #29 `0x18002084c` (5 members) — LoadLibraryW module loader variant-C (jmp-terminal) [high] 

**What it does**: 5 functions sized ~1 kB, 2 direct + 2 indirect, terminal jmp. Same `KERNEL32.dll!LoadLibraryW` imported as Clusters #3/#5/#6 but ends in a tail-call rather than ret — this is the variant used when the loader hands off to a resolver without returning to its caller.

**Evidence**: 0x18002084c: IAT=[LoadLibraryW]; direct=2 indirect=2 terminal=jmp (unique vs #3/#5/#6 which are terminal=ret); SEED at 0x18002088d after 4 ciphertext movabs (0xee9dd9927c2ef59e..0x4107877db35d682f).

---

### Cluster #30 `0x180042f6e` (5 members) — inline-obf mid-size 9-slot indirect invoker (ret-terminal) [medium] 

**What it does**: 5 mid-sized (~313 insn, 1.5 kB) functions with 1 direct + 9 indirect calls, terminal ret. SEED-decrypt input, select one of 9 indirect targets, invoke, finalize. Larger ret-terminal version of Clusters #22/#25 (which are jmp-terminal).

**Evidence**: 0x180042f6e: direct=1 indirect=9 terminal=ret jmp_count=8; SEED at 0x180042f97; ciphertexts 0x97f648849b9add8c, 0x2f0ddf5bdf77460d, 0x2178c4dd6b7276f2, 0x80ca739a56163a46.

---

## Slice: adll clusters 31-80

**50 cluster findings.** Verify coverage: 8 verified.

### Cluster #31 `0x1800b14e0` (5 members) — inline-obf pointer-arithmetic leaf (indirect-dispatch) [high] [VERIFIED]

**What it does**: Each function in the cluster is a short VMP/inline-obf wrapper that deobfuscates its RCX/RDX arguments with the 0x94d049bb133111eb multiplicative seed, resolves a target address stored in an obfuscated stack slot, then issues one or two `call qword ptr [...]` indirect dispatches to a hash-resolved callee. The 8-GPR save + small frame means these are mid-tree leaves in the obfuscated callgraph rather than end-leaves.

**Evidence**: Hot const 0x94d049bb133111eb at prologue; 8x push GPR save; 7 imul / 6 movabs / 6 shr / 6 xor; 0 direct, 1-2 indirect calls; ret-terminated. Pattern matches EAC's inline-obf chain `movabs K; imul rSEED; shr rDST,0x20; xor rDST,r...`.

**Adversarial verdict**: `confirmed` — At 0x1800b14e0 the prologue is `push r15/r14/r13/r12/rsi/rdi/rbx; sub rsp,0x60` (7 GPR saves, not 8 as claimed) and the magic 0x94d049bb133111eb appears at 0x1800b1508 driving the standard `imul*K; mov r8,rdx; shr r8,0x20; mov rcx,rdx; shr rcx,0x3c; shr r8,cl; xor r8,rdx; imul r8,rax; xor r8,r9` MBA

**Corrected label**: inline-obf arg(R9)-seeded indirect-dispatch leaf (2 hash-resolved calls, ret)

---

### Cluster #32 `0x1800ade19` (5 members) — inline-obf medium orchestrator (jmp tail-call) [high] [VERIFIED]

**What it does**: Medium-size inline-obf dispatch nodes: each deobfuscates several arguments with the 0x94d049bb133111eb seed, performs a sequence of `cmp/jne` state checks (the 24 `jne` + 25 `cmp`), then tail-calls (jmp) one of a handful of worker routines resolved indirectly through an obfuscated vtable/jumptable. They are the second tier of the VMP-hidden control graph.

**Evidence**: 0x1800ade19 size 1840 B / 412 instr; 43 imul + 39 movabs + 24 jne against hot 0x94d049bb133111eb; 2 direct + 9 indirect calls; terminates in jmp (tail-call).

**Adversarial verdict**: `confirmed` — Prologue at 0x1800ade19 is 8 GPR pushes + `sub rsp,0x498`. Seed 0x94d049bb133111eb appears at 0x1800ade32 and drives `imul rdx,rax; shr r14,0x20; shr rcx,0x3c; shr r14,cl; xor r14,rdx; imul r14,rax; xor r14,rbx` — identical MBA chain. The recovered R14 is then re-materialised across the function via

**Corrected label**: inline-obf state-machine orchestrator (hash-resolved indirect dispatch, tail-jmp)

---

### Cluster #33 `0x1800c260e` (5 members) — inline-obf argument-unpack leaf (ret-terminated) [high] [UNCERTAIN]

**What it does**: Argument-unpacking leaves: each function takes a packed 64-bit argument, applies the standard `imul K; shr 0x20; xor` MBA chain to recover a pointer/value, performs a small bit-test, and issues exactly one indirect call before returning. Essentially per-call-site stubs that reverse the inline-obf encoding of one parameter.

**Evidence**: size 419 B / 100 instr; 13 imul, 12 movabs, 15 xor; prologue push/push/push/sub (3 pushes + stack reserve); seed 0x94d049bb133111eb; 0 direct, 1 indirect call; ret.

**Adversarial verdict**: `uncertain` — Prologue at 0x1800c260e is `push rsi/rdi/rbx; sub rsp,0x30` (3 pushes + frame) and the standard seed/MBA chain (0x94d049bb133111eb at 0x1800c261e) deobfuscates RCX (arg1) into RBX. One indirect call via `mov r10,[rip+0x3a003]; sub r10,imul*K; call r10` at 0x1800c26d8, ret-terminated — structural cla

**Corrected label**: inline-obf stream-tag decoder leaf (byte-tag match 0x18, advance [rsi], hash-resolved callee)

---

### Cluster #34 `0x1800ce480` (5 members) — big-integer / curve field-arithmetic helper (aligned SIMD) [medium] [REFUTED]

**What it does**: Each member performs big-integer or elliptic-curve field arithmetic on an operand loaded from `[rcx+0x18]` (observed at 0x1800ce4aa). The 64-byte-aligned stack frame holds a 4- or 8-limb representation; the add/movd/movq/and mix implements limb-wise addc / subtract-with-borrow / reduce operations. No external imports and only 2 direct callees makes this a self-contained crypto/math primitive — likely the Curve25519/Ed25519 field or Poly1305 accumulator shared across adll's attestation path.

**Evidence**: size 2567 B / 605 instr; mnemonic profile dominated by 138 mov + 78 add + 40 cmp + 31 lea + 28 movd + 24 movq + 16 and; NO hot inline-obf constant; prologue reserves 0x130 stack then `lea rbp,[rsp+0x60]; and rbp,0xffffffffffffffc0` (64-byte align) at 0x1800ce4a1 — classic SIMD state layout.

**Adversarial verdict**: `refuted` — The 64-byte stack-align claim is real (`sub rsp,0x130; lea rbp,[rsp+0x60]; and rbp,0xffffffffffffffc0` at 0x1800ce49a-0x1800ce4a6), but everything downstream contradicts 'big-integer / curve field arithmetic'. The function reads a context struct at RCX with fields at [+0x18/+0x20/+0x28/+0x30/+0x38/+

**Corrected label**: byte-SIMD predictor/filter reconstruction (paddb + 4-neighbor table, 64-B aligned scratch)

---

### Cluster #35 `0x18000b510` (4 members) — inline-obf indirect-dispatch leaf (push/pop frame) [high] [VERIFIED]

**What it does**: Each member saves 8 GPRs, deobfuscates its RCX/RDX with the standard inline-obf chain, then pop-restores and routes through 1-2 indirect calls. These are the 'small dispatcher' siblings of cluster #31 — slightly simpler argument shape (fewer imul chains) but identical dispatch behaviour. Callers = 2 shows they are shared helpers.

**Evidence**: size 327 B / 85 instr; 11 movabs + 8 imul + 8 xor + 12 pop with hot seed 0x94d049bb133111eb; 0 direct, 1-2 indirect calls.

**Adversarial verdict**: `confirmed` — Prologue at 0x18000b510 is `push r15/r14/r12/rsi/rdi/rbx; sub rsp,0x28` (6 saves). Seed 0x94d049bb133111eb at 0x18000b523 drives the same MBA chain into R14. The function then iterates an object array: `mov rdi,[rsi]; mov r15,[rsi+8]; loop: mov rcx,rdi; mov rdx,rbx; call r12; add rdi,0x20; cmp rdi,r

**Corrected label**: inline-obf array-walker w/ per-element hash-resolved indirect callback (stride 0x20)

---

### Cluster #36 `0x18007e860` (4 members) — ErrRpt (error-report) registry state-machine init [high] [VERIFIED]

**What it does**: The representative is the EAC-EOS 'last-init' error-reporting orchestrator. It stamps `GetSystemTimeAsFileTime` into `ErrRpt_LastInitTime`, writes the ProductId / SandboxId / DeploymentId that the host supplied into the WOW6432Node registry hive, and advances the `ErrRpt_ServiceState` DWORD through an enormous 3186-instr state machine (77 direct calls, 122 indirect) that also serialises diagnostic info strings. The three sibling VAs replay the same pattern for alternate boot paths (service-mode / usermode / fallback).

**Evidence**: size 63,331 B / 3186 instr; IAT ref KERNEL32!GetSystemTimeAsFileTime; string refs include `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`, `ErrRpt_LastInitInfo1/2`, `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitDeploymentId`.

**Adversarial verdict**: `confirmed` — The dossier record for 0x18007e860 (adll_deep.json) exactly matches the finding: size 63331, insn_count 3186, direct_calls_count 77, indirect_calls_count 122, iat_refs=['KERNEL32.dll!GetSystemTimeAsFileTime'], and string_refs explicitly include 'Software\\Wow6432Node\\EasyAntiCheat_EOS' (0x180100258

**Corrected label**: EAC-EOS ErrRpt service-state registry writer / init-telemetry orchestrator

---

### Cluster #37 `0x18002046b` (4 members) — LoadLibraryW dynamic-import wrapper [high] [VERIFIED]

**What it does**: Each member deobfuscates a wide-string DLL name (standard imul*K / shr / xor chain against the 0x94d049bb133111eb seed), invokes KERNEL32!LoadLibraryW on the recovered string, then tail-calls into a resolver that hashes the exported symbol table to locate a target function pointer. This is adll's on-demand module-loading primitive — the usermode half of the manual-map/syscall-resolver pipeline alongside 0x18009bcae (known manual-mapper).

**Evidence**: size 993 B; IAT ref KERNEL32!LoadLibraryW; 27 imul + 27 movabs with seed 0x94d049bb133111eb; 2 direct + 2 indirect calls; terminates with jmp.

**Adversarial verdict**: `confirmed` — Prologue at 0x18002046b is 8 GPR pushes + `sub rsp,0x78`, seed at 0x1800204ac drives standard MBA into R13. A `lock cmpxchg qword ptr [rcx+r14], r15` at 0x180020529 implements the init-once guard. Two decode loops build the wide-string buffer `[rsp+0x21]`: first a dword loop (0x180020608-0x180020633

**Corrected label**: init-once LoadLibraryW resolver w/ dword+byte in-stack wide-string decrypt and cached module handle

---

### Cluster #38 `0x18003f3b0` (4 members) — inline-obf fan-out call site (4 direct callees) [high] [REFUTED]

**What it does**: Each function in the cluster is a 'fan-out' dispatcher: after the inline-obf arg recovery, it issues 4 direct calls to sibling helpers plus 2 indirect calls through resolved function pointers, then tail-jumps to the next stage. The high direct-call count distinguishes it from the pure-leaf clusters — these are composition nodes in the obfuscated control graph (e.g. 'call hash_resolve; call alloc; call writer; call finalize').

**Evidence**: size 785 B / 176 instr; 20 imul + 18 movabs; seed 0x94d049bb133111eb; 4 direct calls + 2 indirect; terminal jmp.

**Adversarial verdict**: `refuted` — Finding claims 'fan-out call site (4 direct callees + 2 indirect) composition node'. Direct-callees list from the dossier is `[0x1800e88a0, 0x1800e88a0, 0x1800e88a0, 0x1800e88a0]` — all four hits go to ONE callee, not four sibling helpers. Disassembly of 0x1800e88a0 proves it is MSVC's memset intrin

**Corrected label**: init-once hash-resolver w/ memset scratch-clear x4 + obf-keyed decrypt + indirect tail-dispatch (sibling of LoadLibraryW resolver)

---

### Cluster #39 `0x18006cb6c` (4 members) — tiny inline-obf one-shot indirect call [high] 

**What it does**: Micro-helpers: save one callee-saved reg, reserve a tiny shadow space, run the imul*K deobf on a single arg, test a flag, perform one indirect call, and return. These are per-call-site stubs generated to hide a single external callsite behind the inline-obf arg protocol — basically parameter-shim trampolines.

**Evidence**: size 140 B / 36 instr; 5 imul + 4 movabs + 5 xor + 4 shr; seed 0x94d049bb133111eb; 0 direct, 1 indirect; prologue `push; sub; mov; mov`.

---

### Cluster #40 `0x1800a22aa` (4 members) — SHA-1 compression (sha1rnds4 hardware intrinsic) [high] 

**What it does**: Every member implements the full SHA-1 message schedule and compression function using the x86 SHA-NI `sha1rnds4` intrinsic (plus explicit rol/add/xor for message expansion). The four siblings are per-callsite specialisations (different block-count unrolls or output-placement variants) shared between adll's X.509 chain verifier and its code-integrity hash verification. Pure arithmetic — no IAT refs, no obf seed.

**Evidence**: size 6175 B / 1913 instr; 328 xor + 322 add + 224 rol + 20 sha1rnds4 + 31 movaps; prologue saves 8 GPR + 4 XMM registers; 0 calls (pure leaf). Matches known anchor 0x1800a22aa = 'SHA-1 w/ X.509 chain'.

---

### Cluster #41 `0x1800c2258` (4 members) — inline-obf string/buffer parser (movzx-heavy leaf) [high] 

**What it does**: Pure-leaf byte/character parsers: 13 movzx + 7 shl + 6 or is the fingerprint of a byte-wise reader that packs successive bytes into a wider register. The surrounding 18 xor / 15 imul form the inline-obf deobfuscation of a packed input pointer. These are self-contained decoders — likely hex/ASCII→int, UTF-8 decode, or network-byte-order field extractors used by adll's config/payload parser.

**Evidence**: size 642 B / 152 instr; 19 movabs + 18 xor + 15 imul + 13 movzx + 12 cmp + 7 shl + 6 or against seed 0x94d049bb133111eb; 0 calls.

---

### Cluster #42 `0x1800e02d0` (4 members) — float-math / timing-noise leaf (SSE scalar) [medium] 

**What it does**: Scalar single-precision FP chains with cvtsi2ss integer→float conversion and a long mulss/addss sequence over XMM constants loaded via RIP-relative movss. The four siblings share the same shape (different constants). Classic signature of either (a) deterministic PRNG mixing in float space, (b) anti-VM timing arithmetic (fused multiply-add fingerprints), or (c) coordinate/rotation math. Given adll's role as the packed anti-cheat, most likely a timing/entropy mixer used to hinder emulation.

**Evidence**: size 359 B / 69 instr; 21 movaps + 19 addss + 17 mulss + 4 xorps + 4 cvtsi2ss; prologue `sub rsp,0x48; movss xmm4,[rip+0xab18]; xorps xmm5,xmm5` at 0x1800e02d0; no inline-obf constant.

---

### Cluster #43 `0x180006258` (3 members) — inline-obf mul-high / divmod leaf [high] 

**What it does**: Pure-leaf arithmetic helpers that extend the standard inline-obf (`imul; shr 0x20; xor`) with explicit unsigned `mul` (producing RDX:RAX) — the fingerprint of either a 64×64→128-bit multiply used in reciprocal division, or a Barrett/Mongtomery reduction. Used inline inside the deobfuscation of pointer values that exceed 32-bit range.

**Evidence**: size 234 B / 60 instr; 9 movabs + 8 xor + 7 imul + 4 shr + 2 mul against seed 0x94d049bb133111eb; 0 calls.

---

### Cluster #44 `0x1800065fb` (3 members) — inline-obf large dispatcher (23 indirect calls) [high] 

**What it does**: Large dispatchers: each walks a table of 20+ hash-identified function pointers, deobfuscates each entry (imul*K / shr / xor), and issues indirect calls in sequence. The 2 direct callees are stable helpers (likely hash-resolve + argument-pack); the 21 indirects are the dispatched workers. This is a top-level 'do one phase of initialisation' routine — several of these drive adll's bring-up alongside the known entrypoint VM dispatcher at 0x1800545aa.

**Evidence**: size 2231 B / 463 instr; 66 movabs + 55 imul + 51 xor + 23 call; 2 direct + 21 indirect calls; seed 0x94d049bb133111eb; terminal jmp.

---

### Cluster #45 `0x18000710e` (3 members) — inline-obf 2-indirect-call shim (R12 shadow-arg) [high] 

**What it does**: Shim functions with a 5th-argument (loaded from `[rsp+0x90]` into r12) that get deobfuscated via the standard imul*K chain. Each performs two indirect calls — one to resolve a target, the second to invoke it with the recovered 5th argument. The extra-argument shape distinguishes them from clusters #31/#35.

**Evidence**: size 329 B / 86 instr; 8 push+8 pop + 9 movabs + 7 imul; `mov r12,[rsp+0x90]` at 0x180007124 shows an extra shadow-space argument; seed 0x94d049bb133111eb; 0 direct + 2 indirect.

---

### Cluster #46 `0x180070701` (3 members) — inline-obf small leaf with early flag check [high] 

**What it does**: Small leaves that deobfuscate an argument, then do an early-out `test; j[cc]` on a derived flag before issuing a single indirect call. The three `test` ops are the fingerprint of nullptr/sanity checks on the recovered pointer. Essentially 'if (arg_valid) call [resolver]; return;'.

**Evidence**: size 258 B / 63 instr; 8 movabs + 8 xor + 7 imul + 3 test; seed 0x94d049bb133111eb; prologue `push/push/sub/mov`; 1 indirect call.

---

### Cluster #47 `0x1800aaac5` (3 members) — inline-obf state-compare branch tree [high] 

**What it does**: Branching helpers whose job is to compare a deobfuscated state field against four distinct constants (4 cmp + 4 jne) and hand off to one of several continuations via a single direct call plus structured ret. The push/pop-heavy profile shows they manipulate the full callee-saved set as a mini register-frame for the compare tree.

**Evidence**: size 284 B / 83 instr; 14 pop + 7 push + 7 imul + 7 xor + 4 cmp + 4 jne against seed 0x94d049bb133111eb; 1 direct call.

---

### Cluster #48 `0x1800a65b3` (3 members) — tiny inline-obf argument-rewrite tail-jump [high] 

**What it does**: Arg-rewrite thunks: shuffle up to five registers (as seen at 0x1800a65b3 — r9→rax, r8→r9, edx→r8d, rcx→r10/r11), apply the inline-obf `imul K; shr 0x20; shr cl; xor` pointer-decode (0x1800a65cd-0x1800a65e5), then tail-jump to the real callee. These are the EAC equivalent of PLT-style wrappers that unpack the obfuscated call protocol.

**Evidence**: size 118 B / 28 instr; 4 imul + 4 movabs + 4 xor + 3 shr; seed 0x94d049bb133111eb at 0x1800a65c0 (`movabs rdx, 0x94d049bb133111eb`); 0 calls; terminal jmp (tail).

---

### Cluster #49 `0x1800a6b25` (3 members) — tiny inline-obf mask-and-jump trampoline [high] 

**What it does**: Micro-trampolines that deobfuscate an argument, strip the top 8 bits with the 0xffffffffffffff mask (useful on tagged pointers), then tail-jump to the real function. The 8-bit tag strip is a strong signature of pointer-tagging (common in GC/typed-handle systems and in anti-tamper schemes that pack a type-code into high bits).

**Evidence**: size 129 B / 29 instr; 5 movabs + 4 imul + 4 shr + 4 xor + 1 and; hot const 0xffffffffffffff (56-bit mask); seed 0x94d049bb133111eb; terminal jmp.

---

### Cluster #50 `0x18006aa70` (3 members) — inline-obf 3-indirect dispatcher (ret-terminated) [high] 

**What it does**: Three-way indirect dispatchers: each deobfuscates three distinct function-pointer values (one imul*K chain per target) and issues three sequential indirect calls — e.g. 'init context; do work; cleanup context'. The ret terminal rather than tail-jmp indicates these are leaf callees of upper-tier orchestrators.

**Evidence**: size 400 B / 102 instr; 14 movabs + 10 imul + 10 xor + 16 pop; 0 direct + 3 indirect; seed 0x94d049bb133111eb.

---

### Cluster #51 `0x1800b5715` (3 members) — inline-obf small leaf with single indirect call [high] 

**What it does**: Lightweight gated callers: deobfuscate an argument, run four compare-and-branch checks against expected magic values, then (if validation passes) fall through to a single indirect call. Likely acts as per-callsite input-validation shims for one of adll's hash-dispatched APIs.

**Evidence**: size 291 B / 75 instr; 8 imul + 6 movabs + 9 xor + 4 cmp + 3 shr; seed 0x94d049bb133111eb; prologue push/push/sub/mov; 0 direct, 1 indirect.

---

### Cluster #52 `0x1800c55fe` (3 members) — HTTP POST request builder / network stage [high] 

**What it does**: Large builders for outbound HTTP POST requests: emit the literal `POST ` method token, then via 19 direct + 32 indirect calls assemble the request-URI, header lines, and body before handing the composed buffer to a transport callee. The three siblings differ in which backend channel they target — these feed the usermode service's api.epicgames.dev / datarouter.ol.epicgames.com endpoints documented elsewhere in the project.

**Evidence**: size 4258 B / 864 instr; 51 call total (19 direct + 32 indirect); string ref `A:POST ` at 0x1800c5c40 -> 0x1800ff6ae; seed 0x94d049bb133111eb at 0x1800c5622.

---

### Cluster #53 `0x180056674` (3 members) — inline-obf mid-leaf with 1 direct + 2 indirect calls [high] 

**What it does**: Mid-size helpers that run the inline-obf deobf, make one direct call (typically to a shared hash-resolver), accumulate (9 add) the resolved results into a context block, then issue two indirect calls to act on that context. Functions as a 'resolve-then-use' combo node.

**Evidence**: size 459 B / 122 instr; 11 movabs + 11 imul + 12 xor + 9 add + 7 push + 14 pop; seed 0x94d049bb133111eb; 1 direct, 2 indirect.

---

### Cluster #54 `0x18005683f` (3 members) — inline-obf bit-field extractor leaf [high] 

**What it does**: Bit-field extraction helpers: the dominant 35 shr + heavy mov traffic (131 movs) against a pointer deobfuscated with the standard imul*K chain is the signature of structure-field unpacking — e.g. reading a bitmap of 1/2/4-bit fields packed into a 64-bit word and streaming them out into a scratch buffer. The two indirect calls likely emit the extracted fields into a serializer.

**Evidence**: size 764 B / 234 instr; 131 mov + 35 shr + 13 xor + 11 imul; seed 0x94d049bb133111eb; 2 indirect calls.

---

### Cluster #55 `0x1800a5e9f` (3 members) — calloc-style alloc+tail-init wrapper [high] 

**What it does**: Each member is a thin wrapper that calls the shared allocator 0x1800c8155 with (count=1, size=struct-size), tests for null, and on success tail-jumps to a zero-init / constructor routine passing (ptr, 0, size). The three variants differ only in the struct size (0x1a0 in the rep). This is an inlined `calloc + placement-init` idiom.

**Evidence**: size 50 B / 14 instr; prologue at 0x1800a5e9f: `sub rsp,0x28; mov ecx,1; mov edx,0x1a0; call 0x1800c8155; test rax,rax; je ...; mov r8d,0x1a0; mov rcx,rax; xor edx,edx; add rsp,0x28; jmp 0x1800e88a0`.

---

### Cluster #56 `0x1800a6ba6` (3 members) — inline alloc + manual SSE zero-init [high] 

**What it does**: Same allocator-call pattern as cluster 55, but instead of tail-jumping to a zero-init helper, the function zeros the returned 0x58-byte block inline via five movups+xmm0 stores and one qword store. Fastpath specialisation for small, fixed-size structures.

**Evidence**: size 59 B / 15 instr; at 0x1800a6ba6: `sub rsp,0x28; mov ecx,1; mov edx,0x58; call 0x1800c8155; test rax,rax; je ...; xorps xmm0,xmm0; movups [rax+0x40],xmm0; movups [rax+0x30],xmm0; ... movups [rax],xmm0; mov qword ptr [rax+0x50],0`.

---

### Cluster #57 `0x1800012e0` (2 members) — bit-stream reader / byte-packing decoder [high] 

**What it does**: Streaming bit/byte reader. The prologue loads a reader-state struct (positions at 0x00/0x10/0x18/0x20/0x38 and a byte flag at 0x50) and the body streams bytes with movzx, then packs them into a wider accumulator via shl/or. Classic deflate/Huffman or zstd bitstream fill-buffer loop. No inline-obf — this is a performance-critical crypto/compression primitive.

**Evidence**: size 570 B / 164 instr; 39 movzx + 19 add + 15 shl + 15 or + 8 push + 6 and; prologue saves 8 GPRs and reads a context struct: `mov rbx,[rdi+0x18]; mov rbp,[rdi+0x10]; mov rsi,[rdi]; mov r8,[rdi+0x20]; mov r9,[rdi+0x38]; movzx edx,byte ptr [rdi+0x50]`.

---

### Cluster #58 `0x1800019c0` (2 members) — BMI2 FSE / zstd-style decoder stage [high] 

**What it does**: Pure-leaf decoder leveraging BMI2 `shrx` (non-flag-modifying variable shift) extensively. Combined with the 18 and + 24 sub, the pattern matches a Finite-State-Entropy (FSE) / zstd 'decodeSymbol+updateState' inner loop. The 15 nops are the branch-align padding emitted by MSVC/clang for tight hotloops. Operates on a state struct supplied via RCX.

**Evidence**: size 732 B / 216 instr; 24 sub + 21 shr + 18 movzx + 18 and + 15 nop + 15 shrx (BMI2); 0 calls, 0 IAT.

---

### Cluster #59 `0x180002500` (2 members) — BMI2 bit-reader with andn/shrx + range check [high] 

**What it does**: Larger relative of cluster 58: the prologue computes the number of bytes remaining in a stream (`[rsi-0x78] - [rsi-0x88]`) and bails out when fewer than 0x0f bytes are available (the FSE 'need-refill' check). 30 pairs of (shrx, andn) implement the zero-cost bit-extract pattern `value = andn(mask_above, val) >> pos`, which is the BMI2 idiom for reading variable-width codes from a bitstream. With the 0x8000000000000000 sign-bit constant this reads/sign-extends signed FSE deltas.

**Evidence**: size 1401 B / 396 instr; 42 shr + 42 movzx + 30 shrx + 30 andn + 29 nop; hot constant 0x8000000000000000 (signed-bit mask); prologue at 0x180002500: `add rsi,0x90; mov rax,[rsi-0x78]; sub rax,[rsi-0x88]; cmp rax,0xf; jb 0x180002a63; mov rax,[rsi-0x60]`.

---

### Cluster #60 `0x1800034c0` (2 members) — BMI2 bzhi+shrx variable-width bit extractor [high] 

**What it does**: Companion of clusters 58-59: uses `bzhi` (zero high bits from position) ten times — the single-instruction encoding for `val & ((1<<n)-1)` — paired with `shrx` to extract and align a bit-run from a packed word. In FSE/zstd this is the symbol-table probe (`state & (tableSize-1)`). 20 adds are the accumulator increments walking the bitstream.

**Evidence**: size 628 B / 175 instr; 22 shr + 20 add + 14 shrx + 10 bzhi (BMI2 zero-high-bits); hot constant 0x8000000000000000; 0 calls.

---

### Cluster #61 `0x180004ef8` (2 members) — inline-obf 11-indirect fan-out callsite [high] 

**What it does**: Branch-heavy orchestrator: 22 jne + 13 je guards gate 11 indirect calls, each targeting a function pointer that was independently deobfuscated through the standard imul*K pipeline. Acts as a conditional multiplexer that selects one of up to 11 workers based on the decoded state of an input descriptor.

**Evidence**: size 1300 B / 331 instr; 22 movabs + 22 xor + 22 jne + 15 imul + 13 je + 11 call (all indirect); seed 0x94d049bb133111eb at 0x180004f0e (`movabs rax, 0x94d049bb133111eb`), followed by the canonical `imul rdx,rax; mov rbp,rdx; shr rbp,0x20` chain.

---

### Cluster #62 `0x18000b15a` (2 members) — inline-obf bounded leaf with range check [high] 

**What it does**: Small leaves that deobfuscate a pointer + length pair, perform 2-3 bounded-range checks (3 cmp + 2 jbe), and on success issue a single indirect call with the validated pair. These look like safe-copy or safe-accessor shims that wrap raw dispatch in bounds validation.

**Evidence**: size 198 B / 50 instr; 6 movabs + 6 xor + 5 imul + 3 shr + 3 cmp + 2 jbe; seed 0x94d049bb133111eb; 1 indirect call.

---

### Cluster #63 `0x18000fe48` (2 members) — inline-obf two-direct-call combiner [high] 

**What it does**: 'Two-step' combiners: deobfuscate two arguments, make a direct call to (presumably) an input validator / allocator, use 5 cmps to inspect its result, then make a second direct call to the real worker. These are static-callee variants of the resolve-then-use pattern — faster but less flexible than the indirect-dispatch siblings.

**Evidence**: size 287 B / 80 instr; 7 movabs + 7 xor + 5 imul + 5 cmp + 3 shr + 7 push + 7 pop; 2 direct, 0 indirect; seed 0x94d049bb133111eb.

---

### Cluster #64 `0x18001889f` (2 members) — inline-obf state-switch with 8-way jmp [high] 

**What it does**: Eight-way state branch: the 8 unconditional jmps (combined with 8 add and 8 pop) are the arms of a computed-goto / jump-table switch that steps a state machine. Each arm converges on the shared tail that performs a single indirect call and returns. Essentially a hand-rolled coroutine / state-selector.

**Evidence**: size 681 B / 169 instr; 14 movabs + 14 xor + 11 imul + 8 add + 8 jmp + 8 pop; seed 0x94d049bb133111eb; 1 indirect; terminal jmp.

---

### Cluster #65 `0x18003b706` (2 members) — inline-obf mixed-call orchestrator (2d + 2i) [high] 

**What it does**: Mixed-protocol combiner nodes that use two direct calls (to shared helpers) and two indirect calls (to deobfuscated targets). The 1-caller linkage marks them as pinch-points — a single upper-tier orchestrator funnels into these before fanning out through the resolved indirect targets.

**Evidence**: size 341 B / 89 instr; 9 movabs + 8 xor + 6 imul + 5 shr + 4 call; 2 direct + 2 indirect; seed 0x94d049bb133111eb.

---

### Cluster #66 `0x18002ae06` (2 members) — inline-obf 51-bit-masked leaf (floating/NaN-boxing?) [medium] 

**What it does**: Trampoline that performs the inline-obf argument decode and then masks the result with 0x7ffffffffffff — exactly the 52-bit significand mask used in NaN-boxed tagged values. Likely strips a type-tag from a NaN-boxed handle before tail-jumping to the typed handler. Candidate signature of the EAC usermode handle-table implementation.

**Evidence**: size 237 B / 58 instr; 8 movabs + 7 imul + 7 xor + 4 shr; hot constant 0x7ffffffffffff (51-bit mask — IEEE-754 double mantissa width); seed 0x94d049bb133111eb; 1 indirect call; tail jmp.

---

### Cluster #67 `0x1800a6629` (2 members) — inline-obf medium combiner (1d + 1i, many movs) [high] 

**What it does**: Medium combiner with very high mov count (89) relative to size — moves data into a large stack-resident structure during preparation, then issues one direct and one indirect call. Behaves like a 'pack then dispatch' node that assembles call arguments into an anonymous descriptor struct before invocation.

**Evidence**: size 879 B / 207 instr; 89 mov + 19 imul + 18 xor + 13 movabs; seed 0x94d049bb133111eb; 1 direct + 1 indirect.

---

### Cluster #68 `0x18005d293` (2 members) — inline-obf 3-indirect fan-out tail-jmp [high] 

**What it does**: Three-way indirect fan-out with tail-jmp exit — a sibling of cluster #50 but using jmp instead of ret, meaning the final indirect call is actually an indirect jump. Likely used when the last worker 'takes over' the current stack frame, saving a redundant return.

**Evidence**: size 640 B / 160 instr; 19 movabs + 17 xor + 16 imul + 24 pop; 0 direct + 3 indirect; terminal jmp; seed 0x94d049bb133111eb.

---

### Cluster #69 `0x1800c41d9` (2 members) — inline-obf test-gated 4-indirect fan-out [high] 

**What it does**: Branch-rich multiplexer: 8 pairs of test+jne gate four indirect calls, selecting one of several workers based on the state of a decoded flags bitmask. Each test probes a single flag bit of the deobfuscated input before the corresponding call fires.

**Evidence**: size 500 B / 131 instr; 12 movabs + 8 imul + 8 xor + 8 test + 8 jne; 0 direct + 4 indirect; seed 0x94d049bb133111eb.

---

### Cluster #70 `0x1800bcad3` (2 members) — inline-obf shift-heavy serializer (73 shr, 250 mov) [high] 

**What it does**: Shift-and-store serializer. 73 shrs combined with 250 movs is the fingerprint of a routine that progressively right-shifts a wide value to emit it byte-by-byte (or nybble-by-nybble) into a destination buffer. Likely a hex/base-N encoder or a telemetry-record writer that packs multi-word integers into a wire format.

**Evidence**: size 1484 B / 412 instr; 250 mov + 73 shr + 24 movabs + 16 imul + 16 xor; seed 0x94d049bb133111eb; 2 indirect.

---

### Cluster #71 `0x180049fa2` (2 members) — inline-obf DLL-name wide-string handler (`.dll`) [high] 

**What it does**: Each member deobfuscates a Unicode module-name argument via the imul*K chain, appends/compares against the literal `.dll`, and dispatches via a single indirect call — the module-resolution partner of the LoadLibraryW wrapper in cluster 37. Likely used in adll's hash-dispatched import table to validate a candidate module filename before probing it.

**Evidence**: size 309 B / 67 instr; 12 movabs + 8 imul + 8 xor + 5 shr; string ref `W:.dll` at 0x18004a07c -> 0x1800ffc26; seed 0x94d049bb133111eb at 0x180049faa (`movabs r8, 0x94d049bb133111eb`); 1 indirect call.

---

### Cluster #72 `0x18006cbf8` (2 members) — inline-obf very-large orchestrator (38 direct calls) [high] 

**What it does**: Top-tier orchestrator: assembles a context, invokes 38 distinct direct helpers in sequence, and funnels the final step through 4 indirect calls. The sheer scale (1615 instr / 7.8 KB) and direct-call dominance mark this as one of adll's main phase controllers — e.g. 'collect system context → serialise → encrypt → submit'. One of only two siblings, so very few call sites.

**Evidence**: size 7785 B / 1615 instr; 503 mov + 322 xor + 223 imul + 201 movabs + 42 call; 38 direct + 4 indirect; seed 0x94d049bb133111eb.

---

### Cluster #73 `0x1800bc8c1` (2 members) — inline-obf mid-leaf 1d + 2i with 16 pops [high] 

**What it does**: Mid-tier combiner that saves/restores more than the usual 8 callee-saved regs (16 pops = push+pop pairs across a nested frame), runs the inline-obf arg decode, makes a single direct call to a helper, and then issues two indirect calls — resembling cluster 53 but with a heavier register-frame cost.

**Evidence**: size 530 B / 136 instr; 27 mov + 16 pop + 15 movabs + 13 xor + 12 imul + 9 add; 1 direct + 2 indirect; seed 0x94d049bb133111eb.

---

### Cluster #74 `0x1800afc01` (2 members) — inline-obf huge orchestrator (25d + 36i, 51 tests) [high] 

**What it does**: Large branch-heavy orchestrator with both pointer-tag stripping (0xffffffffffffff) and inline-obf: 51 tests gate the 25 direct + 36 indirect calls, making this a decision-dense state machine. 76 leas indicate structured address-of computations across many stack locals — probably assembling a nested argument tree. One of adll's top-level phase controllers alongside cluster 72.

**Evidence**: size 4053 B / 885 instr; 293 mov + 89 xor + 76 lea + 75 movabs + 63 imul + 61 call + 51 test; hot const 0xffffffffffffff (tag strip); 25 direct + 36 indirect; terminal jmp; seed 0x94d049bb133111eb.

---

### Cluster #75 `0x1800acb56` (2 members) — inline-obf 6-indirect sequential invoker [high] 

**What it does**: Six-indirect call executor: deobfuscate six distinct target pointers, invoke each in sequence with no branching. Reads like an 'initialise six subsystems' pass. The 8 sub operations likely stage shadow-space arguments between the calls.

**Evidence**: size 322 B / 81 instr; 8 movabs + 8 sub + 7 imul + 6 call (all indirect) + 6 pop; 0 direct + 6 indirect; seed 0x94d049bb133111eb.

---

### Cluster #76 `0x1800ae549` (2 members) — inline-obf branchy mid-orchestrator (7d + 22i) [high] 

**What it does**: Mid-tier orchestrator that uses 21 test + 22 je to conditionally select amongst 22 indirect call targets (plus 7 direct ones). Sits one tier below cluster 74 in the orchestration hierarchy — likely a per-phase dispatcher invoked from the mega-orchestrators.

**Evidence**: size 2499 B / 545 instr; 168 mov + 66 xor + 55 imul + 53 movabs + 29 call + 22 je + 21 test; 7 direct + 22 indirect; terminal jmp; seed 0x94d049bb133111eb.

---

### Cluster #77 `0x1800c065c` (2 members) — COM-style virtual-method invoker (hash-tagged this-pointer) [medium] 

**What it does**: Each member loads a 'this' pointer from `[rcx]`, a byte flag from `[rcx+8]`, reads a vtable pointer at `[this]`, and calls the slot at `[vtable+0x58]` passing a method-identifier hash constant (0xd86fbb4ac10c3082 for the rep) in rcx and the original 'this' in r8. Classic COM/custom-OO vtable invocation — the hash is the FNV/xxHash-style method selector. The second cluster member uses a different hash, i.e. it invokes a different method.

**Evidence**: size 75 B / 22 instr; at 0x1800c065c: `mov rsi,[rcx]; mov dl,[rcx+8]; mov rax,[rsi]; movabs rcx, 0xd86fbb4ac10c3082; mov r8,rsi; call qword ptr [rax+0x58]`; hot const 0xd86fbb4ac10c3082 (unique — NOT the shared 0x94d049bb133111eb).

---

### Cluster #78 `0x1800c28f8` (2 members) — inline-obf small leaf with tail-jmp [high] 

**What it does**: Small 'decode and tail-dispatch' leaves: standard inline-obf argument unpack followed by a minimal validation (4 cmps) and a single indirect tail-jmp into the recovered callee. Variant of cluster 48 with a somewhat larger body (more intermediate state carried on the stack via the 3 subs).

**Evidence**: size 365 B / 98 instr; 8 movabs + 13 xor + 12 imul + 4 cmp + 3 sub + 5 push + 5 pop; seed 0x94d049bb133111eb; 0 direct + 1 indirect; terminal jmp.

---

### Cluster #79 `0x1800c86b0` (2 members) — MSVC CRT reverse-direction SSE memmove [high] 

**What it does**: Each member is a reverse-copy memmove backend: walks RCX/R8 downwards in 16-byte chunks, uses `movups` for the fast path and detects misalignment via `test cl,0xf` to switch to a double-load shuffled store. This is the MSVC CRT `memmove`/`memcpy` SSE-inlined reverse copy used when source < destination. Paired with cluster 80/81 forward copy.

**Evidence**: At 0x1800c86b0: `movups xmm2,[rdx]; sub rdx,rcx; add rcx,r8; movups xmm0,[rcx+rdx-0x10]; sub rcx,0x10; sub r8,0x10; test cl,0xf; je ...; mov r9,rcx; and rcx,~0xf; movups xmm1,xmm0; movups xmm0,[rcx+rdx]; movups [r9],xmm1`.

---

### Cluster #80 `0x1800c8b70` (2 members) — MSVC CRT small-size memcpy jump-table (0..0xf bytes) [high] 

**What it does**: Each member is the length-indexed fast path of the MSVC CRT `__memcpy`/`memmove` intrinsic for sizes 0..15 bytes. The length-table at image_base+0x2217000 (via rip-relative lea) indexes into 16 tiny handlers that perform one of (byte copy, word copy, 4-byte copy, 8-byte copy, or combinations) and ret. Sizes > 0xf tail-jump into the AVX/SSE bulk copy. Direct analogue of the bdll anchor 0x180291f30 'MSVC CRT small memcpy jump table'.

**Evidence**: At 0x1800c8b70: `mov rax,rcx; lea r10,[rip-0xc8b7a]; cmp r8,0xf; ja 0x1800c8c90; nop; mov r9d,[r10+r8*4+0x2217000]; add r9,r10; jmp r9`. The jmp r9 then dispatches into 16 ret-terminated micro-handlers (observed 19 ret in the top-mnemonic histogram).

---

## Slice: svc top-30 clusters

**30 cluster findings.** Verify coverage: 8 verified.

### Cluster #1 `0x44dd6e` (37 members) — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b) [high] [VERIFIED]

**What it does**: Each function in this cluster is an MSVC CRT-style routine wrapped in structured exception handling. The prologue is the diagnostic three-tuple `push imm8` (frame size for the scope record) + `mov eax, <funclet_table_rva>` + `call 0x46a73b` which is the shared __EH_prolog builder (confirmed: 0x46a73b sets up SEH frame via `push qword ptr fs:[rip]` and a movabs GS-cookie XOR). After the prolog the body performs several (direct_calls=9+) helper calls: typically heap allocator 0x44c6f4, context accessors 0x44dabb/0x44dafc, and sub-handlers. They terminate in `int3` pads after an unwound tail — i.e. SEH-wrapped processing frames. These are generated by one compiler template and specialise per callsite.

**Evidence**: 0x44dd6e: `push 8; mov eax,0x4ae91b; call 0x46a73b`. 0x46a73b prologue uses `push qword ptr fs:[rip]` and `movabs eax,[0xff50c533...]` (GS cookie seed) — canonical MSVC __EH_prolog. Direct_calls_out includes 0x46a73b,0x44c6f4,0x44dabb,0x44dafc. 14 callers, 9 direct outcalls, int3 terminal.

**Adversarial verdict**: `confirmed` — Bytes at 0x44dd6e decode exactly as 'push 8; mov eax, 0x4ae91b; call 0x46a73b'. The callee 0x46a73b is a textbook MSVC __EH_prolog variant: 'push eax; push fs:[0]; lea eax,[esp+0xc]; sub esp,[esp+0xc]; push ebx/esi/edi; mov [eax],ebp; mov ebp,eax; mov eax,[0x4d2340]; xor eax,ebp; push eax; push [ebp

**Corrected label**: MSVC _EH_prolog3-wrapped function (scope table rva at eax; install SEH + GS cookie via 0x46a73b)

---

### Cluster #2 `0x48b203` (34 members) — MSVC CRT formatted-I/O argument fetch / stream state reader [medium] [VERIFIED]

**What it does**: Each member reads the printf-style `_FormatCtx` passed in rcx: offset +0x10 is the arg pointer, bumped by 4 and dereferenced; +0x28, +0x2e, and +4 are the output buffer, flag word, and arg count. The function tests the fetched value, early-returns on NULL/zero, and then fans out to a single downstream helper (direct_calls=1). The `mov edi,edi` hotpatch prologue is MSVC's /hotpatch default. These are the per-conversion-specifier handlers of the runtime's stream engine (iteratively advancing the va_list pointer stored at ctx+0x10).

**Evidence**: 0x48b203: `mov edi,edi; push rbp; mov ebp,esp; push rcx x3` then `mov edx,[rdi+0x10]; lea eax,[rdx+4]; mov [rdi+0x10],eax; mov ebx,[rdx]` — va_list increment pattern. Downstream callee 0x48b999. `mov edi,edi` hotpatch is MSVC's `/hotpatch` prologue.

**Adversarial verdict**: `confirmed` — The 'bump [edi+0x10] by 4 then deref' is consistent with va_list traversal, but the decisive proof is the callee 0x48b999: it switches on [ebp+0x14] (type tag) via a cascade of 'sub eax,1 / je' and explicitly compares [ebp+0x10] (char code) against 0x63 ('c') and 0x73 ('s') -- the printf conversion-

**Corrected label**: printf/scanf format-engine per-argument fetcher (bumps va-list pointer at ctx+0x10, dispatches via 0x48b999 which keys on specifier chars 'c'/'s')

---

### Cluster #3 `0x499cd9` (34 members) — MSVC CRT stream wrapper: validate FILE*, set errno=EINVAL on failure, invoke inner op [high] [VERIFIED]

**What it does**: Each member is a thin lowio/stdio entry: hotpatch prologue, 0x20-byte local frame, test the FILE* argument at [rbp+8]; on NULL it writes `errno=0x16 (EINVAL)` into `*(dst+0x18)` and sets `*(dst+0x1c)=1` (the MSVC `_invalid_parameter_handler` flag), pushes 5 zeros and tail-calls `_invoke_watson`-style helper 0x496076, then returns -1. On the valid path it calls the inner stream op (also 0x496076 / 0x4a3180 etc.). These are the `fread`/`fwrite`/`fseek`/`ftell` validation shims generated by MSVC's `_INVALID_PARAMETER` macro.

**Evidence**: 0x499cd9: `cmp [rbp+8],0; jne; mov [rax+0x1c],1; mov [rax+0x18],0x16` (EINVAL) then `push rax x5; call 0x496076; or eax,0xffffffff; leave; ret`. Callee 0x4a3180 explicitly performs the same `mov [rax],0x16; call 0x495eea; or eax,-1` pattern — confirmed MSVC `_validate_stream`.

**Adversarial verdict**: `confirmed` — Bytes verified: 'cmp [ebp+8],0; jne valid; mov eax,[ebp+0x10]; push eax; mov byte[eax+0x1c],1; mov dword[eax+0x18],0x16; push eax x5; call 0x496076; add esp,0x18; or eax,-1'. 0x16 is EINVAL, the all-ones return matches MSVC CRT fail path, and callee 0x4a3180 exhibits the clean canonical _validate_st

**Corrected label**: MSVC/UCRT _INVALID_PARAMETER stream-validation shim (NULL FILE* -> errno=EINVAL, flags byte=1, invoke watson, return -1)

---

### Cluster #4 `0x46df86` (30 members) — SEH-wrapped object constructor (__EH_prolog + heap alloc + init) [high] [VERIFIED]

**What it does**: Same `push imm; mov eax,funclet_rva; call 0x46a7a4` SEH-prolog as cluster #1 but using the alternate EH prolog (0x46a7a4). After the prolog the body calls heap-allocator 0x44c6f4 to allocate a sub-object (`push 0x10; call 0x44c6f4`), null-checks it, stores the pointer into the local scope, then invokes a small ladder of initializer helpers. Each is an object-constructor template compiled by MSVC inside a try/except frame, so a throw during construction unwinds via the shared frame record.

**Evidence**: 0x46df86: `push 0x5c; mov eax,0x4aefb2; call 0x46a7a4; …; push 0x10; call 0x44c6f4; mov esi,eax`. 0x46a7a4 shares the EH-prolog signature with 0x46a73b. Direct_calls=8, terminal `ret`, int3 pad.

**Adversarial verdict**: `confirmed` — Verified: 'push 0x5c; mov eax,0x4aefb2; call 0x46a7a4' then arg sanitize/null-check, then 'push 0x10; call 0x44c6f4; mov esi,eax'. 0x46a7a4 is the same _EH_prolog3 skeleton as 0x46a73b (push eax; push fs:[0]; sub esp,[esp+0xc]; install SEH; GS XOR; ret) -- just a sibling thunk used for a different s

**Corrected label**: SEH-wrapped C++ constructor template (_EH_prolog3 via 0x46a7a4 + heap alloc via 0x44c6f4 + null-check init)

---

### Cluster #5 `0x47754c` (28 members) — Indirect jump thunk / one-instruction dispatch stub [high] [REFUTED]

**What it does**: Each member is a 1-instruction `jmp qword ptr [reg+disp]` thunk. These are hand-rolled trampolines that read a function pointer out of a register-relative structure and jump; the CALL site sets the register up. Primary uses are vtable/vcall stubs and runtime-resolved import proxies.

**Evidence**: 0x47754c: single insn `jmp qword ptr [rsi - 0x75]`, size 10 B (nop-pads). 28 instances are 6-byte strided in .text (0x4afdea..0x4afe56) which is consistent with an auto-generated thunk table.

**Adversarial verdict**: `refuted` — The cluster's 6-byte-strided members at 0x4afdea..0x4afe56 are STANDARD MSVC-emitted PE IAT jump thunks of the form 'jmp dword ptr [absolute]'. I resolved the targets against the import table: 0x4cc1a8 = ADVAPI32.dll!ConvertStringSecurityDescriptorToSecurityDescriptorW, 0x4cc23c/40/44 = ncrypt.dll!N

**Corrected label**: Standard MSVC-emitted PE IAT jump thunks (`jmp dword ptr [__imp_<WinAPI>]`); loader-resolved imports to ADVAPI32/ncrypt/tbs/kernel32

---

### Cluster #6 `0x407750` (27 members) — MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math) [medium] [VERIFIED]

**What it does**: Each member is an MSVC-style string/buffer grow helper for CStringT or CAtlArray. The signature is `push rbp; mov; push rbx/rdi/rsi; sub esp,0x10; mov esi,[rbp+8]; mov ebx,[rcx+0x10]` (reads cur_size). Then `xor eax,0x7fffffff; cmp eax,esi; jb overflow` — the INT32_MAX overflow guard. The function proceeds to write `0x7fffffff` as the cap, adds the new size, and calls 0x44c6f4 (alloc) + 0x485720 (memcpy, verified classical rep/movs copy). int3 terminal matches `__CxxThrowException` unreachable paths.

**Evidence**: 0x407750: `xor eax,0x7fffffff; cmp eax,esi; jb 0x40788d` (INT_MAX overflow check); `mov dword[rbp-0x10],0x7fffffff`. Callees include 0x44c6f4 (heap) and 0x485720 (confirmed memcpy via rep/movs + 0x20/0x80 size thresholds). int3 terminal.

**Adversarial verdict**: `confirmed` — Bytes verified: 'mov esi,[ebp+8]; mov ebx,[ecx+0x10]; mov eax,ebx; xor eax,0x7fffffff; cmp eax,esi; jb overflow; add esi,ebx; mov edi,[ecx+0x14]; mov dword[ebp-0x10],0x7fffffff; ...'. The xor-with-INT_MAX-then-compare is the classic MSVC saturating overflow guard before a length-based alloc; writing

**Corrected label**: ATL/MFC-style length-prefixed buffer grow-and-append helper (INT_MAX overflow guard + alloc 0x44c6f4 + memcpy 0x485720)

---

### Cluster #7 `0x40a070` (27 members) — MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy) [medium] [VERIFIED]

**What it does**: Each member reads `[rcx+0x14]` (ref count/length), compares against 0x10/0x1000 size thresholds, loads the backing buffer `[rcx]`, decrements a shared refcount via `[rdx-4]`, and uses `movups` to copy 16-byte aligned chunks. These are the MSVC inline-expanded CStringT `Reset()`/`CopyBeforeWrite()` templates. int3 pads terminate dead paths.

**Evidence**: 0x40a070: `mov eax,[rcx+0x14]; cmp eax,0x10; jb short; mov edx,[rcx]; lea ebx,[rax+1]; cmp ebx,0x1000`; later `mov edi,[rdx-4]; add edx,-4` (rewinds to CStringData header, 4-byte refcount). movups usage for the inline copy fast-path.

**Adversarial verdict**: `confirmed` — Bytes verified: 'mov esi,[ebp+8]; cmp ecx,esi; je skip; mov eax,[ecx+0x14] (length); cmp eax,0x10; jb short; mov edx,[ecx] (data ptr); lea ebx,[eax+1]; cmp ebx,0x1000; jb short; mov edi,[edx-4] (ref count at header-4); add edx,-4 (rewind to CStringData)'. The 'load data ptr, then access *(data-4)' p

**Corrected label**: MFC/ATL CSimpleStringT copy-on-write / release helper (CStringData* = data_ptr-4, 0x10 short-string + 0x1000 fast-path thresholds)

---

### Cluster #8 `0x45a6e0` (27 members) — strlen-then-dispatch via global ctx callback slot (logger/emit) [medium] [REFUTED]

**What it does**: Each member measures a C string (`mov al,[rdi]; test r8b,r8b; jne loop; sub edi,ecx` — length computed via pointer subtraction), then fetches the global context pointer from [rbp+8], chases to `*(ctx+0x688)` and, if non-NULL, pushes length+buffer and calls into the stored callback. This is the project-wide logging/trace emit used by diagnostic callers (12 callers for the representative).

**Evidence**: 0x45a6e0: `lea ecx,[rdi+1]; mov al,[rdi]; test r8b,r8b; jne loop; sub edi,ecx` — classic strlen via inc-until-null. `mov esi,[rax]; mov esi,[rsi+0x688]; test; je skip; push rdi; push rbx; …` — fetches callback at fixed offset and invokes. Single downstream helper 0x44a8f0.

**Adversarial verdict**: `refuted` — The inline strlen portion is real: 'mov ecx,[edi+1]; mov al,[edi]; inc edi; test al,al; jne; sub edi,ecx' computes length via pointer subtraction. However, the claim that ctx+0x688 is a 'callback slot' is wrong. Full disasm shows: 'mov esi,[eax]; mov esi,[esi+0x688]; test esi,esi; je; push edi; push

**Corrected label**: Linked-list name/token lookup walking chain at ctx+0x688 via [node+4]; strlen input, compare each node's string via 0x44a8f0, require ':'/';' delimiter boundary (search-path / module-name resolver)

---

### Cluster #9 `0x41fc70` (23 members) — Inline-obfuscation long arithmetic body (movabs K; imul SEED; mov DST,[rip+T]; sub DST,rax) sled [medium] 

**What it does**: Each function is a very long (~4 KiB) block whose first disassemblable instructions are only the few ABI-level setup moves — the rest is the EAC inline-obf pattern noted in the environment (23,315 total sites across the binary family): a movabs 64-bit constant K, an imul by a per-site seed, loads of a RIP-relative target pointer, and subtractions that materialise a hidden pointer at run-time. Capstone linear sweep stops after ~8 insns because the obfuscation embeds data between instructions that aren't valid x86 from the current address. The 4 callers invoke these as hidden-pointer resolvers.

**Evidence**: 0x41fc70: insn_count=8 yet size=4064; terminal `movabs`; disassembler decodes `push rbp;…; sub esp,0x30; mov esi,ecx; movabs eax,[0x4589e831004d2340]` — the imm64 starts with `004d2340` which is a RIP-relative data section address inside .data embedded in the immediate. This is textbook EAC inline-obfuscation preamble. 23 fns, prologue push/mov/push/push/push/sub, terminal movabs.

---

### Cluster #10 `0x411a80` (23 members) — Non-code data gap / embedded blob inside .text (0 insn decoded) [medium] 

**What it does**: Each member spans several KiB inside .text but Capstone decodes zero instructions. These are inter-function data regions: jump tables, PGO counter blobs, obfuscation keystream payloads, or dead zones between legitimate functions. They are listed as 'functions' only because the recovery heuristic saw a function symbol at that VA; the body is pure data.

**Evidence**: 0x411a80: insn_count=0, prologue=[], terminal='?'. 23 entries like 0x412e4f, 0x480b03 are mid-byte positions inside larger regions — not function starts in the C ABI sense.

---

### Cluster #11 `0x49575b` (23 members) — 1-argument forwarder trampoline (push [rbp+8]; call X; pop rcx; ret) [high] 

**What it does**: Each member is the MSVC cdecl 1-argument forwarder template: take the first stack argument, push it, call a target, clean the arg, and return. These are compiler-emitted wrappers around private helpers exposed via public symbols (e.g., stdio public entry that defers to the internal `_lock`-held implementation).

**Evidence**: 0x49575b: `push qword[rbp+8]; call 0x488cba; pop rcx; ret`. 4 insns. 23 identical-shape fns across .text. The callee 0x488cba itself is a 3-insn wrapper: `add eax,0x20; push rax; call qword[rip+0x4cc0ac]` — i.e. these forwarders funnel into an IAT-indirect call.

---

### Cluster #12 `0x4a3424` (19 members) — Init-once / atexit-registered one-shot initializer (xchg flag, call registrar) [medium] 

**What it does**: Each member performs MSVC's `once_flag`/`std::call_once`-style initializer: it fetches a per-site movabs cookie, calls an initializer predicate (returns bool in al), on false branch registers 0x49fa31 (atexit/destructor hook), then stores 1 via `xchg dword [rdx], ecx` into the flag slot at 0x4d58ac. These are generated per static-local initializer in C++.

**Evidence**: 0x4a3424: `movabs eax,[0x75c08590004d58ac]` — imm64's low dword 0x004d58ac is the flag address; `call 0x4a3470; test al,al; jne; lea eax,[rbp-4]; push; call 0x49fa31; … mov edx,0x4d58ac; … xchg dword[rdx],ecx; leave; ret`. 0x49fa31 (from sibling clusters) is the atexit-register path.

---

### Cluster #13 `0x49f6f6` (19 members) — IAT import thunk with hotpatch pad (mov edi,edi; push rbp; mov ebp,esp; pop rbp; jmp qword [rip+IAT]) [high] 

**What it does**: Each member is a 12-byte stdcall thunk that forwards to a function pointer in the IAT. The `mov edi,edi; push rbp; mov ebp,esp; pop rbp` is a 5-byte MSVC hotpatchable prologue immediately followed by `jmp qword ptr [rip+disp32]`. The disp32 points into the IAT section — these resolve runtime imports (CRT/Windows API) for the 245 imports svc uses.

**Evidence**: 0x49f6f6: `mov edi,edi; push rbp; mov ebp,esp; pop rbp; jmp qword [rip+0x4cbf8c]`. Successive thunks 0x49f702/0x49f70e/0x49f71a target IAT slots at rip+0x4cbf90/94/98 — consecutive IAT entries.

---

### Cluster #14 `0x45a2c0` (18 members) — Policy/flag dispatcher: read ctx[+0x918], branch on flag, call policy callback [medium] 

**What it does**: Each member reads a policy pointer from a service-wide context at `[rax+0x918]`, performs a cheap sbb-to-bool classification (`cmp edi,5; sbb eax,eax`) to encode <5 vs >=5, then if the policy slot is non-null, pushes (edi, eax, [rsi]) and tail-calls a shared policy handler 0x45a270. Pattern matches per-event-type filter/dispatch in the service event loop. int3 pads indicate noreturn sinks.

**Evidence**: 0x45a2c0: `mov esi,[rax+0x918]; cmp edi,5; sbb eax,eax; mov [rbp-4],eax; test esi,esi; je; push rdi; push rax; push qword[rsi]; call 0x45a270` — classic indirect dispatch with 3 args.

---

### Cluster #15 `0x4946dc` (17 members) — Linked-list walker with per-node XOR-masked pointers (inline-obf pointer decoding) [medium] 

**What it does**: Each member traverses a node chain where each node's pointer fields are XOR-masked with an inline-obf constant loaded via movabs. Pattern: load mask K, `mov ebx,[rsi+4]; mov esi,[rsi+8]; xor ebx,eax; xor esi,eax` (decode pointers), `and ecx,0x1f` (bit-index inside 32-slot bucket). Represents an obfuscated hash-bucket or protected linked-list used elsewhere in the service.

**Evidence**: 0x4946dc: `movabs eax,[0x168bc88b004d2340]; and ecx,0x1f; mov ebx,[rsi+4]; xor edx,eax; mov esi,[rsi+8]; xor ebx,eax; xor esi,eax`. The imm64's low dword 0x004d2340 is a real data VA; the high dword is the XOR seed.

---

### Cluster #16 `0x4941ea` (17 members) — Deref-and-call thunk (fetch field from arg struct, invoke 1-arg callee) [high] 

**What it does**: Each member reads `[rbp+0x10]` (second stack arg, a pointer-to-struct), fetches the first qword, pushes it as the single argument, calls a fixed internal routine, cleans the stack, and returns. These are generated wrappers used to adapt member-pointer invocation into cdecl call sites (vtable-like indirection via struct head).

**Evidence**: 0x4941ea: `mov eax,[rbp+0x10]; push qword[rax]; call 0x4961f8; pop rcx; ret`. 5 insns, 12 B. Callee 0x4961f8 does `imul eax,[rbp+8],0x18; add eax,0x4d5358; push rax; call qword[rip+0x4cc0ac]` — an indexed-table + IAT indirect, so these thunks are member-dispatchers over a fixed table at 0x4d5358.

---

### Cluster #17 `0x43a090` (15 members) — Context field reader+flag (returns pair: int value and 16-bit/32-bit flag) [high] 

**What it does**: Each member reads two fields from a service context pointer: `[rdx+0x420]` is copied into an out-parameter, and `[rdx+0x7d0]` is tested to select the return value between 0x10000 (default) and 1. These are small introspection accessors — likely used by the service's status/health queries and by snapshot builders.

**Evidence**: 0x43a090: `mov ecx,[rdx+0x420]; mov [rax],ecx; mov eax,0x10000; cmp dword[rdx+0x7d0],0; mov ecx,1; cmovne eax,ecx; pop rbp; ret`. 11 trailing int3 pads. Tiny (48 B).

---

### Cluster #18 `0x402c90` (14 members) — Large state-machine / report-builder orchestrator (~1100 insn, 57 direct calls) [medium] 

**What it does**: Each member is a top-level composer: it drives the main service routine by sequencing many sub-helpers (heap wrapper 0x44c6f4, memset wrapper 0x44c724, format builders 0x414c20, logger 0x405940, etc.). The `mov,push,add,test,lea,cmp,call,je` mnemonic profile is characteristic of a message/report assembler that concatenates fields into a buffer (hence large mov/add counts). int3 terminal indicates a top-level routine in the service orchestration layer (telemetry packet or event-batch builder).

**Evidence**: 0x402c90: size 4128 B, 1094 insn, 57 direct calls including 0x44c724 (memset wrapper) and 0x414c20 (field-copy); terminal int3; 1 caller. Callers=1 confirms it's a leaf-of-main.

---

### Cluster #19 `0x490fbb` (13 members) — Character-at-a-time CRT stream scanner (loop while helper returns non-zero) [medium] 

**What it does**: Each member is a `do { c = get_byte(stream); if (c==-1) break; } while (consume(c, mode, dst));` loop. The body calls one producer (0x490b45, returns a byte in eax/-1 EOF) and one consumer (0x48d8b1 with 3 args: byte, mode=8, dst). Matches MSVC `_filbuf`/`_fgetc`-based scanning helpers used by scanf-family formatters.

**Evidence**: 0x490fbb: `call 0x490b45; mov ebx,eax; cmp ebx,-1; je done; push qword[rbp+0xc]; movzx ecx,bl; push 8; push rcx; call 0x48d8b1; add esp,0xc; test eax,eax; jne loop`. -1 == EOF sentinel.

---

### Cluster #20 `0x4a8f56` (12 members) — CRT buffered I/O flusher (fflush inner / _flsbuf) [medium] 

**What it does**: Each member calls 0x4a3180 (validate FILE*), tests `flags & 0xC0` (buffered + write-mode), then computes `[rcx] - [rcx+4]` (bytes in buffer), writes the base back into [rcx] (reset ptr), and dispatches to 0x497cfb (lowio write) and 0x4a6bf6 (buffer sync). Classic _flsbuf flush path.

**Evidence**: 0x4a8f56: `call 0x4a3180; mov ecx,[rbp+0xc]; mov ecx,[rcx+0xc]; test cl,0xc0; je skip; mov ecx,[rbp+0xc]; mov eax,[rcx+4]; mov esi,[rcx]; sub esi,eax; mov [rcx],eax` — the sub/store pattern is the 'bytes buffered = cur - base; reset cur = base' pattern of _flsbuf.

---

### Cluster #21 `0x4ab662` (12 members) — UTF-8 encoder / wide-char serializer (multibyte emit by range) [medium] 

**What it does**: Each member encodes a Unicode codepoint into a UTF-8 byte stream: if `cp == 0` writes NUL then returns size 0; if `cp & ~0x7f == 0` emits one byte; `test ecx,0xffffff80; jne` triggers multibyte path for codepoints >0x7F. Writes length into *[rbp+0x10]. Used anywhere the service converts wide strings to UTF-8 (telemetry JSON, log lines).

**Evidence**: 0x4ab662: `mov edx,[rbp+8]; test edx,edx; jne; … mov [rax],ecx; mov [rax+4],ecx; xor eax,eax; ret` (zero-path); `mov ecx,[rbp+0xc]; test ecx,ecx; jne; mov [rdx],cl; jmp zero_sz` (ASCII-fast path); `test ecx,0xffffff80; jne` (multibyte).

---

### Cluster #22 `0x46e528` (11 members) — Master orchestrator / top-level request or plugin dispatcher (3.1KB, 102 calls, 24 indirects) [medium] 

**What it does**: Each member is a top-level request processor: huge mov-heavy body (281 mov, 102 call, 66 lea) that reads a packed request structure, routes through many sub-handlers (allocator 0x44c6f4, context accessors 0x44da78/0x44dabb, SEH-wrapped children 0x46feb5/0x46ffc3), and uses 24 indirect calls through vtable/function-pointer tables — consistent with a plug-in or command dispatcher. Ret terminal; 2 callers — i.e. invoked from one or two service entry points.

**Evidence**: 0x46e528: `push rbp; mov; call 0x46a7a4 (EH prolog)` (first direct call is the EH setup). Direct_calls_out includes 0x46a7a4, 0x44da78, 0x46ffc3, 0x46feb5, 0x44cc82 and 0x44da78 recurrently; 24 indirect calls through [rip+disp] tables.

---

### Cluster #23 `0x46a44d` (11 members) — Global variable clear/initialise leaf (`mov [rip+K], 0; ret`) [high] 

**What it does**: Each member is a 2-instruction leaf that writes a constant (0) into a named global, then returns. Used as initialization helpers and reset leaves invoked from startup / teardown. Short enough to be inlined elsewhere; kept as functions because they are referenced via function pointer tables or CRT init.

**Evidence**: 0x46a44d: `mov dword[rip+0x4d4f70], 0; ret`. 11 B, 2 insns. The 11 members all cluster around 0x483xxx and 0x48/0x49-range globals, suggesting they clear sibling slots in a status/state table.

---

### Cluster #24 `0x4169c0` (10 members) — Block-cipher / hash round transform (6 iterations of movabs-K; xor; rol; sub) [medium] 

**What it does**: Each member performs six fixed-size rounds mixing a 32-bit state at 0x4d4490..0x4d449c with per-round movabs constants: `movabs eax,[K]; xor ecx,edx; rol edx,0x1b; sub eax,edx; mov [state], ...`. The push of 0x4d44a0 (round-constant table) and callback 0x413ed0 (round helper) and the 6 rol/xor/sub/movabs counts are the fingerprint of a 6-round ARX-style transform — likely a custom cipher or integrity MAC used inside the obfuscated inline-obf chain.

**Evidence**: 0x4169c0: `push 0x4d44a0; call 0x413ed0; … movabs eax,[0x4494158b004d4490]; xor ecx,edx; rol edx,0x1b; sub eax,edx; mov [rip+0x4d4490],ecx`. Mnemonic profile: 6× movabs, 6× rol, 6× xor, 6× sub.

---

### Cluster #25 `0x448030` (10 members) — Function-pointer table dispatcher (IAT-indirect validate + `call rsi` to table slot) [medium] 

**What it does**: Each member picks one of two callbacks from an in-struct function table at `[rsi + rcx*4 + 0x438]` (with rcx being `cmp eax,[rsi+0x424]` sete, i.e. a boolean selector), then first calls an IAT thunk at `[rip+0x4cb9d8]` (likely a lock / `WaitForSingleObject` style), then `call rsi` to invoke the selected callback. int3 pad terminal.

**Evidence**: 0x448030: `cmp eax,[rsi+0x424]; sete cl; push qword[rbp+0x10]; push rcx; push rsi; mov esi,[rsi+rcx*4+0x438]; mov ecx,esi; call qword[rip+0x4cb9d8]; call rsi`. 2 indirect calls; terminal int3.

---

### Cluster #26 `0x41e540` (10 members) — Small-enum range check via BT on 7-bit bitmap (`cmp eax,6; ja; bt 0x61,eax`) [high] 

**What it does**: Each member is a tiny predicate: reject if argument > 6; otherwise `bt 0x61, arg` tests membership in the set {0, 5, 6} (bits 0b1100001). Returns 0 if member, 1 otherwise. Used to gate specific enum values (e.g., fail-only-on-certain-status-codes).

**Evidence**: 0x41e540: `mov eax,[rbp+8]; cmp eax,6; ja default; mov ecx,0x61; bt ecx,eax; jae default; xor eax,eax; pop rbp; ret; default: mov al,1; pop rbp; ret`.

---

### Cluster #27 `0x46ac94` (10 members) — CString push_back of a word/wchar (size check + append + grow to next pow2) [medium] 

**What it does**: Each member implements `appendChar`-style on a resizable string: reads current length `[rdi+0x10]` and capacity `[rdi+0x14]`, if length>=capacity grows via helper 0x46a9b0 (realloc with policy), updates length, then writes a 16-bit value from [rbp+8] into the buffer end via 0x478a01. Pattern for wide-char string building used throughout telemetry text.

**Evidence**: 0x46ac94: `mov ebx,[rdi+0x10]; cmp ebx,[rdi+0x14]; jae grow; lea esi,[rbx+1]; push rsi; push rbx; call 0x46a9b0; mov [rdi+0x10],esi; cmp dword[rdi+0x14],7; jbe; mov edi,[rdi]; mov ax,word[rbp+8]`.

---

### Cluster #28 `0x46ba94` (10 members) — SEH-wrapped mid-complexity processor (EH-prolog + 17 direct calls) [high] 

**What it does**: Each member is a mid-sized service routine wrapped in __EH_prolog (identical pattern to clusters #1/#4 but body is larger): 366 instructions, 17 direct outcalls, int3-padded dead paths, ret terminal. Callees include the heap wrapper (0x44c6f4), context fetchers (0x44daa3 / 0x44da78), siblings (0x46ba5d, 0x421020) — i.e. a sub-processor within the request pipeline that handles a specific sub-request kind.

**Evidence**: 0x46ba94: `push rbp; mov; call 0x46a73b (EH prolog)`; subsequent calls to 0x44c6f4 (alloc), 0x44daa3 (ctx-chain accessor confirmed by disasm: `mov ecx,[rcx+4]; test ecx,ecx; je; mov eax,[rcx+0x18]; …; ret`), 0x420ea0, 0x421020.

---

### Cluster #29 `0x4a8702` (10 members) — CRT low-I/O fd-table validator (checks fd range, sets errno=EBADF) [high] 

**What it does**: Each member performs MSVC's lowio fd check: on `fd == -2` (special 'closed' marker) it writes `EBADF (9)` into `*(dst+0x18)`, flags closed (`*(dst+0x24)=1`, `*(dst+0x1c)=1`), returns 9. On `fd < 0` or `fd >= _nhandle` (loaded from global `[rip+0x4d5860]`) it falls into the same error path. Otherwise it fetches the osfhnd entry and returns it. This is the MSVC `_get_osfhandle`/`_osfile_safe` family.

**Evidence**: 0x4a8702: `cmp esi,-2; jne; mov eax,[rbp+0xc]; and dword[rax+0x20],0; mov byte[rax+0x24],1; mov byte[rax+0x1c],1; mov dword[rax+0x18],9; jmp done`. `cmp esi,[rip+0x4d5860]; jae error` — _nhandle compare. Sentinel 9 == EBADF.

---

### Cluster #30 `0x47461e` (9 members) — Wide-string init: zero 16-byte struct via 4× STOSD then wcslen-style scan [high] 

**What it does**: Each member initialises a 16-byte control struct at rsi to zero via `rep stosd`-equivalent 4× `stosd`, resets two length/capacity fields `[rsi+0x10]=[rsi+0x14]=0`, then iterates a UTF-16 input `[rcx]` step 2 until null terminator — a wcslen. It is the constructor-like setup for a wide-string accumulator used alongside cluster #27's push_back wchar.

**Evidence**: 0x47461e: `xor eax,eax; mov edi,esi; stosd; stosd; stosd; stosd` (16 B zero); `xor edi,edi; mov [rsi+0x10],edi; mov [rsi+0x14],edi`; loop `mov ax,word[rcx]; add ecx,2; cmp ax,di; jne loop` — wcslen over UTF-16.

---

## Slice: svc clusters 31-80

**50 cluster findings.** Verify coverage: 8 verified.

### Cluster #31 `0x413f20` (0 members) — MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrapping small-object init [high] [VERIFIED]

**What it does**: Each function installs an MSVC _SEH3 structured-exception frame (ScopeTable pointer at [ebp-0x14], chains the fs:[0] handler), zero-initializes a small local aggregate with xorps/movups, calls 3-8 inner helpers inside the __try, then on cleanup restores the previous handler and falls into int3 after the GS cookie check. These are the C++ try/catch bodies around atomic operations elsewhere in the service.

**Evidence**: 0x413f20: push ebp; sub esp,0x58; mov [ebp-14h],0x414420 (ScopeTable); mov ecx,fs:[0]; mov [ebp-18h],ecx; mov fs:[0],eax -- canonical MSVC _SEH3 trio; xorps xmm0 + movups [ebp-38h],xmm0 zero-inits local; direct_targets include 0x495efa (__fail_fast with int 0x29).

**Adversarial verdict**: `confirmed` — Textbook MSVC _SEH3 prologue verified byte-for-byte: `mov [ebp-0x1c], esp; mov [ebp-0x10], 0xffffffff; mov [ebp-0x14], 0x414420; mov ecx, fs:[0]; mov [ebp-0x18], ecx; mov fs:[0], eax`. The agent calls 0x414420 a 'ScopeTable', which is slightly off terminology-wise: 0x414420 disassembles to `mov eax,

**Corrected label**: MSVC _SEH3 __try/__except frame; [ebp-0x14]=0x414420 is the _except_handler3 stub (not the scope table itself) that loads scope ptr 0x4cdec8 and tail-jumps to _except_handler3 at 0x483ce0

---

### Cluster #32 `0x440da0` (0 members) — Record deep-equality comparator -- 8 field compares dispatched to common sub-comparator 0x44a8c0 [high] [VERIFIED]

**What it does**: Each cluster member compares two identically-laid-out structures slot-by-slot: a 4+4-byte header plus a 3-byte tag followed by up to eight sub-objects pushed as pointer pairs into the common comparator at 0x44a8c0. Any mismatch short-circuits to the failure epilogue (jne 0x440e7f) which returns 0. These are hash-record / certificate-field / telemetry-tuple equality checks.

**Evidence**: 0x440da0: compares [esi] vs [edi], [esi+4] vs [edi+4], then three byte compares at +0x28/+0x29/+0x2A, then 8 identical 'push [edi+N]; push [esi+N]; call 0x44a8c0; add esp,8; test eax,eax; jne fail'; terminal int3.

**Adversarial verdict**: `confirmed` — Per-field dispatch pattern verified: cmp [esi]/[edi], cmp [esi+4]/[edi+4], three byte compares at +0x28/+0x29/+0x2A, then push/push/call 0x44a8c0 for each of 8 pointer-pair fields. Each mismatch jumps to the shared failure label 0x440e7f. The refute path is cleared: 0x44a8c0 is NOT memcmp over a bou

**Corrected label**: Record deep-equality comparator: 2 dwords + 3 bytes + 8 string-pointer fields, each pointer-pair routed through null-safe strcmp wrapper 0x44a8c0

---

### Cluster #33 `0x42fb70` (0 members) — Byte/TLV walker state machine -- large mov-heavy parser over a packed blob [medium] [REFUTED]

**What it does**: Each function walks a serialized byte stream keeping an offset in a register, repeatedly loading u8/u16 fields via movzx, branching on tag values with cmp/jb, and calling peer sub-parsers (0x406f50/0x407150) for nested records. Uses a GS cookie because it allocates a sizable local buffer; terminates in int3 after __security_check_cookie -- characteristic of MSVC /GS parse-then-return routines. Family is the data-in path for telemetry/manifest decoding.

**Evidence**: 1120 B, 329 insns, 102 movs, 36 cmps, 50 jmps, 13 movzx, 11 jb (bound checks); direct calls to 0x406f50/0x407150 (siblings in same TU) and 0x44c724 (__security_check_cookie wrapper).

**Adversarial verdict**: `refuted` — Extended disassembly contradicts 'byte/TLV walker state machine'. The function is actually a SEH3-wrapped **constructor** (ScopeTable stub at 0x430bb0 verified, TryLevel=-1, fs chain). Inside the __try it: (1) tests bool flags at [ecx+0xd] and [eax+0xd], (2) checks a 32-bit magic 0x06666666 at [eax+

**Corrected label**: SEH3-wrapped factory/constructor: allocates 40-byte record, populates from two MSVC std::string arguments after a 0x06666666 magic sentinel check

---

### Cluster #34 `0x442120` (0 members) — Variant selector thunk for the _vsnprintf_s-family formatter at 0x447c70 [high] [REFUTED]

**What it does**: These 96-byte stubs validate 1-2 arguments, choose one of two formatter invocations, and forward to the common 0x447c70 bounded-format routine with different format/mode selectors. The int3 terminator is dead-byte pad after __security_check_cookie. They are per-call-site format wrappers (log INFO, log ERR) around a shared snprintf helper.

**Evidence**: 0x442120: cmp;ja early-reject, two call 0x447c70 tails; 0x447c70 opens with push ebp/sub esp,0x108; mov eax,[0x4d2340]; xor eax,ebp; mov [ebp-4],eax (GS cookie), then calls 0x44af70 formatter -- classic MSVC _vsnprintf_s shape with 0x100-byte buffer.

**Adversarial verdict**: `refuted` — This is NOT a 'variant selector thunk for a _vsnprintf_s-family formatter'. The two pushed string pointers (0x4c2eec, 0x4c2eb0) are NOT printf format strings - they are plain libcurl error messages: 'CURL_SSLVERSION_MAX incompatible with CURL_SSLVERSION' and 'Unrecognized parameter value passed via 

**Corrected label**: libcurl Curl_ssl_setopt CURLOPT_SSLVERSION range validator; emits one of two error log messages via logger 0x447c70 (which internally vsnprintf's to ctx+0x5a0)

---

### Cluster #35 `0x48d4e6` (0 members) — MSVC CRT mbstring/locale inner helper (short lea/add/movzx inner loop) [medium] [REFUTED]

**What it does**: Each member is a short MSVC CRT inner helper -- the mov edi,edi hot-patch pad plus a push/pop frame -- that computes a byte-class lookup or state transition for mbstring/wcstring (cluster members are all neighbours in the CRT), handing off to the common 0x48d898 sub-helper. These are the routines used by _mbbtombc/mbrtowc/_isctype_l style helpers.

**Evidence**: 0x48d4e6 sits inside the 0x489000-0x48E000 CRT region; prologue 'mov edi,edi; push ebp; mov ebp,esp' is the Windows hot-patch pad; single direct call to 0x48d898; mix of movzx/xor/cmove.

**Adversarial verdict**: `refuted` — This is not an MSVC mbstring/locale helper. The inner body is pure **integer-to-decimal string conversion**: `mov eax, ebx; push 0xA; pop ecx; div ecx; mov ebx, eax; lea ecx, [edx+0x30]` - i.e. repeat (value /= 10; store (value % 10)+'0'). The surrounding frame reads `[edi+0x3c]` and `[edi+0x3c+0x40

**Corrected label**: MSVC CRT inner helper for wide-char %d/%u emission: writes decimal digits backward into a UTF-16 buffer via repeated div-by-10 + '0' add

---

### Cluster #36 `0x49f645` (0 members) — MSVC per-FILE locked-I/O / IAT varargs wrapper with hot-patch pad [medium] [REFUTED]

**What it does**: Each entry stacks a variadic call frame, triggers a per-slot CRT one-time init guard (cluster-50 thunk) to lazy-register something (likely a locale or a critical section), then indirectly calls a resolved IAT slot (kernel32/user32 API). These are user-facing wrappers that pass through to kernel32 TLS/CRT helpers while guaranteeing registration-once semantics.

**Evidence**: 0x49f645 prologue 'mov edi,edi; push ebp; mov ebp,esp; push; call 0x49fc4d' (one-time init guard) then 5 calls of which 3 are indirect through [0x4cc0XX] IAT slots; 19 pushes to lay varargs.

**Adversarial verdict**: `refuted` — This is not a 'locked-I/O / varargs wrapper with one-time-init guard'. 0x49fc4d is not a one-time-init thunk - it is a **downlevel NLS API resolver**: it reads a static slot at [0x4d6004], returns 0 if uninitialized (sentinel -1) or the cached fn pointer otherwise; if the cache is stale it calls 0x4

**Corrected label**: MSVC CRT downlevel NLS shim: lazy-resolves Vista+ CompareStringEx/LCMapStringEx via 0x49fc4d; on XP-era systems falls back to kernel32!CompareStringW ([0x4cbf38])

---

### Cluster #37 `0x416d10` (0 members) — SEH3-wrapped buffer/container initializer (zero-init + populate with ScopeTable 0x4170b0) [high] [UNCERTAIN]

**What it does**: Each function builds an output aggregate at the pointer in [ebp+8] by chaining an SEH3 frame (so any failure in the copy helpers unwinds safely), zero-initializing the aggregate via xorps/movups, and then calling 1-2 string/wmemcpy/sprintf helpers with the arguments at [ebp+C]/[ebp+10]. Characteristic of 'constructor-with-exception-safety' bodies.

**Evidence**: 0x416d10: push ebp; sub esp,0x3c; mov [ebp-14h],0x4170b0 (ScopeTable); zero-inits via xorps/movups [edi],xmm0; later calls 0x485ca0 (string/buffer copy) and 0x402c20; terminal int3.

**Adversarial verdict**: `uncertain` — The SEH3 framing is CONFIRMED: ScopeTable stub at 0x4170b0 decodes as `mov eax, 0x4cdfa8; jmp +0x6cc26`, canonical _except_handler3 thunk. TryLevel=-1 at [ebp-0x10], fs:[0] chained at [ebp-0x18]. The std::string short-string capacity init is CONFIRMED: `mov [edi+0x10], 0; mov [edi+0x14], 0xF` is the

**Corrected label**: SEH3-wrapped FILETIME->std::string formatter: zero-inits SSO buffer via memset intrinsic (0x485ca0), calls FileTimeToSystemTime ([0x4cbf78]) to decode, then stringifies

---

### Cluster #38 `0x4078b0` (0 members) — One-time-init / lazy-initialization worker driving EnterCriticalSection via 0x44c77f [high] [UNCERTAIN]

**What it does**: Each function performs the once-only portion of a lazy initializer: it moves/shuffles state across 41 move insns, then on the single branch where init is still pending calls the shared gatekeeper 0x44c77f which enters the global CS at 0x4d48fc, re-checks the sentinel at [esi] and marks it done (-1). Used to initialize process-wide tables (TLS, locale, logger) exactly once.

**Evidence**: 0x4078b0 single direct target = 0x44c77f; 0x44c77f begins 'push edi; mov edi,0x4d48fc; push edi; call dword ptr [0x4cbf2c]; mov esi,[ebp+8]; cmp dword ptr [esi],0; jne; mov [esi],0xffffffff' -- canonical double-checked-lock init pattern around the global critical section at 0x4d48fc.

**Adversarial verdict**: `uncertain` — The 'double-checked lazy-init via gatekeeper 0x44c77f' structural pattern is CONFIRMED, but the specific synchronization primitive is misidentified. 0x44c77f disassembles as: `mov edi, 0x4d48fc; push edi; call [0x4cbf2c]` where [0x4cbf2c] = **KERNEL32.AcquireSRWLockExclusive** (NOT EnterCriticalSect

**Corrected label**: Lazy once-init via MSVC _Init_global_once pattern: gatekeeper 0x44c77f uses SRWLOCK at 0x4d48fc (AcquireSRWLockExclusive [0x4cbf2c] / ReleaseSRWLockExclusive [0x4cc0f8]); init body gathers CPUID.1 feature bits

---

### Cluster #39 `0x43fa80` (0 members) — memmove-based buffer shuffler with indirect callback dispatch [medium] 

**What it does**: Each function treats its first argument as a buffer descriptor (base+length), uses the shared memmove at 0x485720 to compact/relocate contents, then invokes two indirect function pointers stored inside the descriptor (an on-grow callback and a per-element visitor). This is the growable-container resize / vector::reserve pattern.

**Evidence**: 0x43fa80 direct targets: 0x485720 (MSVC memmove with ERMSB bt check) and 0x43f980 (sibling); two indirect calls; 9 adds, 6 cmps, 6 tests; int3 terminal under GS cookie.

---

### Cluster #40 `0x43df90` (0 members) — Function-pointer-array / vtable iterator -- pushes context then calls 6 slot pointers [high] 

**What it does**: Each member loads a pointer to a 6-slot function-pointer table from the argument, pushes a shared context, and invokes slots 0..5 sequentially (classic hand-rolled vtable call). Used by COM-like interface objects or a per-stage pipeline (parse -> validate -> encrypt -> sign -> compress -> send style sequences).

**Evidence**: 0x43df90 42 insns, 8 calls of which 6 are indirect, 11 pushes, tiny direct calls to 0x461130 and 0x485ca0; mnemonic histogram push(11)/mov(9)/call(8) with only 3 jumps -- flat indirect-call dispatch.

---

### Cluster #41 `0x47e7f0` (0 members) — Guarded indirect-call thunk -- xor/cmp gate then two function-pointer calls [medium] 

**What it does**: Each tiny thunk tests a sentinel/flag (xor + cmp), bails on mismatch, otherwise forwards to one of two indirect callbacks. These are gated dispatch stubs that sit in front of a callback table and reject uninitialized slots before invoking them.

**Evidence**: 0x47e7f0 80 B / 33 insns, prologue push;mov;mov;push;xor;cmp, 2 indirect calls, 0 direct, terminal int3, 7 int3 pad bytes.

---

### Cluster #42 `0x483ab8` (0 members) — Varargs stack marshaller for single indirect call (CRT printf-family / API passthrough) [medium] 

**What it does**: Each member stacks up to 10 scalar arguments (varargs calling convention) and performs exactly one indirect call. Typical of printf/DebugPrintEx/FormatMessage or WDF-style varargs passthroughs where the callee pointer lives in TLS or a config struct.

**Evidence**: 0x483ab8 84 B / 30 insns, prologue of 4 pushes followed by 10 further pushes then call through a function pointer; terminal 'leave; ret'; no int3 pad.

---

### Cluster #43 `0x486b6e` (0 members) — MSVC CRT _output_l / format-engine inner pump (6 helper calls incl __fail_fast 0x495efa) [high] 

**What it does**: Each cluster member implements a stage of the MSVC printf engine: walks a format string with movzx byte-reads, sub-dispatches to %-handlers for different specifiers (the sibling helpers), and on invalid state calls the fast_fail reporter 0x495efa. Together with cluster 44/45/48 this makes up the stream-write + locale-aware formatter.

**Evidence**: 0x486b6e targets: 0x486375 (sibling), 0x49ece0, 0x49f520 x2 (sibling CRT helpers), 0x49ec90, 0x495efa (__fail_fast with int 0x29); 22 pushes, 13 adds, 10 subs, 9 leas -- classic %-directive pump; sits in CRT region 0x486000-0x4a0000.

---

### Cluster #44 `0x4a1dc4` (0 members) — Tiny CRT align/sign helper calling 0x4993ed (bit-walk) -- 29 insns, shr+cmove [medium] 

**What it does**: Each short routine performs an alignment/rounding or a bitfield-extract (shr), checks an early-exit condition, and forwards the value to the common helper at 0x4993ed. Shape matches MSVC CRT 'small adapter' helpers like _align / _setmode / _pctype bridge.

**Evidence**: 0x4a1dc4 62 B / 29 insns: 'mov;push;mov;cmp;je;push'; single direct call to 0x4993ed (locale/pointer lookup); contains shr and je -- bit-scanning helper for CRT internal.

---

### Cluster #45 `0x48d233` (0 members) — CRT mbstring / wide-char decoder helper (variant of cluster 35, also tail-calls 0x48d898) [medium] 

**What it does**: Each member reads a wide-char/mbs byte, probes the ctype table at [ebp+8] with movzx word ptr [table+idx*2], and conditionally selects a transition via cmove before tail-calling 0x48d898. These are per-state inner-switch handlers of the CRT wide-char state machine.

**Evidence**: 0x48d233 146 B / 59 insns; single direct call to 0x48d898 (same target as cluster 35); contains cmove and movzx word ptr -- ctype bitmap probe; cluster neighbours (0x48d67d, 0x48d3d0, 0x4867be) sit interleaved in the CRT.

---

### Cluster #46 `0x488ee9` (0 members) — MSVC CRT _isctype_l / _chvalidchk_l ctype-table probe (word[256] + mask) [high] 

**What it does**: Each member checks whether its integer argument is a valid byte (0..255 after +1 bias), indexes a caller-supplied ctype word[256] table, masks the retrieved flags with the caller's query mask, and returns the ANDed flags (0 on out-of-range). Multiple cluster members exist because the compiler cloned the body per locale/table binding; all seven are the standard inline-inlined MSVC ctype test.

**Evidence**: 0x488ee9: 'mov edi,edi; push ebp; mov ecx,[ebp+C]; lea eax,[ecx+1]; cmp eax,0x100; ja fail; mov eax,[ebp+8]; movzx eax, word ptr [eax+ecx*2]; and eax,[ebp+10]; ret' -- verbatim MSVC _chvalidchk_l pattern; 5 callers using it as leaf.

---

### Cluster #47 `0x4a56d9` (0 members) — TLS/handle-slot accessor -- indirect-call through kernel32 IAT [0x4cc010] with 0x20000001 flag [medium] 

**What it does**: Each member first acquires a context handle via 0x49ef4a (probably __pioinfo / TLS lookup), then performs a win32 API call through IAT slot 0x4cc010 with a magic access mask 0x20000001 ORed with 0x400 -- typical of OpenFileMappingW / OpenEventW / TLS value queries. Used to lazily open shared objects by name.

**Evidence**: 0x4a56d9: 'push 2; lea eax,[ebp-4]; push eax; push 0x20000001; or ecx,0x400; push ecx; call dword ptr [0x4cc010]' -- four-argument win32 call; calls 0x49ef4a first and reads [edi+0x50] as a handle.

---

### Cluster #48 `0x499582` (0 members) — _SEH_prolog4-wrapped CRT body (ScopeTable 0x4d0948, 12-byte frame) [high] 

**What it does**: Each cluster member opens with _SEH_prolog4(cb=0xC, scope=0x4d0948) which establishes a Microsoft _EH4-style exception frame, then performs a small CRT operation (five directs to 0x4961e1-style lock/unlock wrappers), and tail-calls _SEH_epilog4 (0x499622). These are the SEH-wrapped critical-section-protected helper bodies.

**Evidence**: 0x499582: 'push 0xC; push 0x4d0948; call 0x46a620' -- textbook _SEH_prolog4 signature (push EH_frame_size; push ScopeTable; call prolog helper); 0x46a620 installs fs:[0], xors GS cookie into [ebp-4] slot, saves nonvol regs.

---

### Cluster #49 `0x499b71` (0 members) — Larger _SEH_prolog4 body -- SEH-wrapped CRT operation (same prolog as cluster 48, bigger try) [high] 

**What it does**: Each member installs an EH4 frame via 0x46a620, acquires a lock via sibling helpers, performs a protected CRT operation (fopen/locale-switch class), and returns through an inline epilog rather than _SEH_epilog4 -- hence the non-ret terminal. Same scope-table family as cluster 48 but with larger try bodies.

**Evidence**: 0x499b71 300 B / 106 insns; opens with the same 'push imm; push imm; call 0x46a620' SEH_prolog4 sequence; 8 directs including lock helper 0x488ca6 and tail call to 0x49eb20; terminal mnemonic mov because the function falls into a different SEH epilog label (tail-call unwind).

---

### Cluster #50 `0x49fc4d` (0 members) — CRT one-time-init registration thunks -- per-callback _onexit/_initterm slots feeding walker 0x49fb56 [high] 

**What it does**: Each thunk is a one-time-init registrator for a static object: tests its slot in the table at 0x4d6000+index*4, returns immediately if already done (-1), else calls the common walker 0x49fb56 with (dtor_ptr, ctor_ptr, slot_ctx, slot_id). 0x49fb56 iterates the table at 0x4d5528 and performs the atexit-chained init. Classic MSVC __crt_atexit / _onexit_m double-checked-locking array.

**Evidence**: 0x49fc4d: 'mov eax,[0x4d6004]; cmp eax,-1; jne +5; xor eax,eax; ret' (slot-done check), else 'push 0x4b8470; push 0x4b8468; push 0x4bf544; push 1; call 0x49fb56; add esp,0x10; ret'; neighbour 0x49fc78 same pattern with slot 0x4d6008. Seven identical 43-byte thunks.

---

### Cluster #51 `0x424520` (0 members) — SEH-wrapped vtable-dispatching operation (COM-like object method body) [medium] 

**What it does**: Each cluster member calls a chain of indirect vtable methods (5 indirect call sites of the form call [this+N]) inside a /GS-protected frame with an SEH3 try wrapping the whole call group. They are C++ object member functions that re-enter the object's own vtable to compose a higher-level operation (initialize -> populate -> serialize -> finalize).

**Evidence**: 0x424520 464 B / 152 insns; 7 direct calls incl 0x4246f0 (big-struct init, cluster 73) and 0x413e20 (SEH try cluster), 5 indirect calls, GS cookie prologue, terminal int3; 27 pushes = heavy arg setup for vtable methods.

---

### Cluster #52 `0x43a8c0` (0 members) — SEH-epilog-style stack balancer around a two-way indirect dispatch (16 pops, 10 pushes) [medium] 

**What it does**: Each member runs a small cmp/je ladder to pick between two indirect callbacks, performs the dispatch, then unwinds a hand-rolled epilog that restores more registers than it pushed (because the function was entered from an SEH context that stored additional nonvols). Shape of 'exception-safe callback forwarder' finalizers.

**Evidence**: 0x43a8c0 91 insns, 16 pops vs 10 pushes (balanced via epilog), 2 direct (0x45dfd0, 0x45e140 siblings), 2 indirect, 8 cmps + 7 jes selecting the indirect target; terminal int3.

---

### Cluster #53 `0x40d7c0` (0 members) — Short indirect-dispatcher stub (3 indirect calls, heavy int3 pad) [medium] 

**What it does**: Each member saves context, fetches a function-pointer trio from its struct argument (offsets stable within the cluster), invokes all three in sequence (open -> operate -> close callback pattern), and falls into a 15-byte int3 pad. These are RAII-style resource-handle lifecycle stubs.

**Evidence**: 0x40d7c0 128 B / 52 insns, no direct calls, 3 indirect calls, 15 int3s (heavy pad), terminal int3; prologue push;mov;push;push;mov;mov.

---

### Cluster #54 `0x41a670` (0 members) — SSE-wide aggregate initializer (movups x2 zero/const-init + call tail) [medium] 

**What it does**: Each member takes a buffer pointer and length, zero-fills the leading 32 bytes with two SSE movups writes, then invokes the growable-allocator helper 0x404960 and a sibling initializer 0x40f1d0 to populate the remainder. This is a C++ constructor for a fixed-prefix+variable-tail object (e.g. a header-plus-vector).

**Evidence**: 0x41a670 192 B / 46 insns, 2 movups (16-byte wide moves), direct calls to 0x40f1d0 and 0x404960 (0x404960 is the GS-cookie-protected reallocator); terminal int3.

---

### Cluster #55 `0x44d2eb` (0 members) — Numeric parse/validate wrapper with signed overflow guard (cmovs tail) [medium] 

**What it does**: Each short wrapper forwards 2-3 arguments to a strtol-/strtoull-family callee (0x488fce is adjacent to the strto cluster at 0x488f0b), inspects the signed result with cmovs, and returns a saturated value. Used by parsers that must distinguish parsed-overflow from parsed-negative.

**Evidence**: 0x44d2eb 46 B / 17 insns, 'or;add;test;cmovs' reg sequence, calls 0x415cc0 and 0x488fce (CRT strto-family neighbours), 8 pushes marshalling arguments.

---

### Cluster #56 `0x4431b0` (0 members) — Mass function-pointer-table invoker -- 60 indirect calls in 237 insns (dispatch or unpacker) [high] 

**What it does**: Each cluster member walks a packed array of function pointers and invokes every slot in order (60 sequential 'call [reg+disp]' sites, no loops). This is either a resolver that drives every entry in a hand-rolled IAT/dispatch-vector once, or the fan-out call-site of an event broadcaster. Given svc's heavy service-dispatch design, the most likely role is a telemetry/IPC message-handler fan-out (one call per handler).

**Evidence**: 0x4431b0 1104 B / 237 insns, direct=4, indirect_calls_count=60; mnemonic histogram push(38)/mov(91)/call(64) with only 1 jmp -- flat, non-branching sweep over a call table.

---

### Cluster #57 `0x43a9a0` (0 members) — Top-level service / IPC request-handler orchestrator (3.7 KB, 111 direct + 10 indirect calls) [high] 

**What it does**: Each cluster member is a dispatcher-sized orchestrator: establishes a GS-cookied frame, branches on an opcode/command id, and fans out to 100+ direct helpers (parse, validate, allocate, serialize, log) while mixing 10 indirect calls for registered handlers. These are the main service entry bodies -- the top-level IPC-message handlers that implement the service's command verbs.

**Evidence**: 0x43a9a0 3664 B / 1197 insns, prologue 'push ebp;mov;sub esp,0x4c; mov eax,[0x4d2340]; xor eax,ebp; mov [ebp-4],eax' (GS cookie); 271 pushes, 121 calls, direct targets include 0x454040 (saturating int64), 0x447c70 (snprintf), 0x44c771 (fastcall __security_check_cookie); orchestrator role tagged in dossier.

---

### Cluster #58 `0x454040` (0 members) — Saturating 64-bit subtract -- clamps EDX:EAX to 0x7FFFFFFFFFFFFFFF on overflow [high] 

**What it does**: Each cluster member performs a 64-bit subtract of two dword-pair operands, compares the signed result against (0x20C49B:0xA5E353F7) (the overflow threshold used by MSVC chrono/time helpers), and returns INT64_MAX (0x7FFFFFFF:0xFFFFFFFF) when the subtraction would overflow, or the actual value otherwise. Used by time-difference helpers before conversion to a C double.

**Evidence**: 0x454040: 'sub ebx,[ebp+0x18]; sbb eax,[ebp+0x1c]; cmp eax,0x20C49B; jl; jg; cmp ebx,0xA5E353F7; jb; or eax,0xFFFFFFFF; mov edx,0x7FFFFFFF' -- the magic pair (0x20C49B, 0xA5E353F7) is the high/low dwords of a chrono/time overflow threshold; 26 callers.

---

### Cluster #59 `0x446780` (0 members) — Telemetry/report serializer orchestrator -- GS-cookied builder for packed message buffer [high] 

**What it does**: Each cluster member assembles a packed telemetry/IPC payload: opens a GS frame, calls a sequence of field-writer helpers (each writes a typed slot into a growable buffer referenced via its argument), optionally invokes per-element indirect callbacks for arrays, and closes the frame with __security_check_cookie. Cluster is the service-side request/report builder.

**Evidence**: 0x446780 1856 B / 496 insns, GS cookie prologue, 43 direct + 8 indirect calls; direct targets 0x4394c0, 0x4394e0, 0x444590, 0x4449e0, 0x445590 (field-writer family), 0x445940, 0x445c50, 0x443100 -- a contiguous serialize family.

---

### Cluster #60 `0x44e380` (0 members) — _SEH_prolog4_GS-wrapped formatter/orchestrator (28 directs, 0 indirect, heavy lea) [high] 

**What it does**: Each cluster member builds a long human-readable string (lea of literal/stack buffers, then push+call into field-formatters) inside an SEH4_GS frame, with multiple early-exit int3 pads for the GS-failure path. Shape of a log-line or diagnostic-blob assembler.

**Evidence**: 0x44e380 912 B / 295 insns; opens with 'push;mov;call 0x46a7a4' -- the GS-variant of _SEH_prolog4 (sibling to 0x46a620); 48 leas + 47 pushes = heavy sprintf-style argument construction; 29 int3 pad bytes between error returns.

---

### Cluster #61 `0x478a01` (0 members) — Buffer-build-and-copy helper with SEH epilog family (two memmove sites + sibling SEH helpers) [high] 

**What it does**: Each cluster member constructs a composite output buffer by chaining calls to SEH prolog/epilog helpers in the 0x46a000 region (0x46a95c/0x46a996/0x46a97c) and performing two memmove invocations to concatenate two source regions. These are the buffer-aggregation stages used after a SEH-protected serializer.

**Evidence**: 0x478a01 directs: 0x46ad02, 0x46a95c, 0x46a996, 0x485720 x2 (MSVC memmove), 0x4514ef, 0x46a97c, 0x405820; terminal int3; 29 movs + 16 pushes.

---

### Cluster #62 `0x47a6cb` (0 members) — SEH4_GS-wrapped parser/serializer orchestrator (28 direct + 6 indirect) with GS cookie [high] 

**What it does**: Each member opens a GS-protected SEH4 frame via 0x46a73b, walks an input descriptor using lea-heavy pointer arithmetic, dispatches 28 directs across validator/field-copier helpers and 6 indirects for policy callbacks, and tail-calls _SEH_epilog4_GS to close the frame. These are mid-size handler bodies for parse+emit flows.

**Evidence**: 0x47a6cb 788 B / 269 insns; prologue 'push;mov;call 0x46a73b' (SEH4_GS variant); direct targets include 0x44c6f4 (__security_check_cookie wrapper), 0x44daa3, 0x420ea0, 0x421020, 0x44dd6e; 20 int3 pad bytes; mnemonic push(49)/call(34)/lea(22).

---

### Cluster #63 `0x4ab804` (0 members) — CRT-support helper with fast_fail-neighbour tail (locale/mbstring or validation) [medium] 

**What it does**: Each member performs a CRT validation walk -- compares an input against a bound, xors to zero a counter, and on inconsistency tail-calls the GS/fast_fail neighbour. Sits inside the CRT region (0x494000-0x4ac000) and matches the shape of _invalid_parameter reporters that verify an iterator before returning.

**Evidence**: 0x4ab804 188 B / 86 insns, calls 0x49499c (CRT helper neighbour of SEH prolog 0x494918) and 0x495eea (immediately adjacent to __fail_fast 0x495efa); 6 xors, 5 cmps, 3 jbs -- bound-check loop; terminal int3.

---

### Cluster #64 `0x48d9b0` (0 members) — Large int64 / BigInteger state machine using CRT __allmul and __aullrem helpers [high] 

**What it does**: Each cluster member uses the MSVC 64-bit long-math helpers (__allmul for multiply, __aullrem for modulo) to implement a multi-precision arithmetic operation -- most likely a time/epoch conversion, BigInt divide, or rolling hash. The 175-mov body is the hand-unrolled dword-pair shuffle around each helper call.

**Evidence**: 0x48d9b0 1239 B / 461 insns, direct targets include 0x47d100 (__aullrem) and 0x47d2a0 (__allmul) x2, 0x44c8f0, 0x46a070; 175 movs, 19 xors -- heavy register shuffling characteristic of 64-bit arithmetic on 32-bit targets; terminal ret.

---

### Cluster #65 `0x48ba18` (0 members) — CRT wide-char / UTF decoder inner loop (shr-driven bit walk with ctype probe) [medium] 

**What it does**: Each member consumes a byte or short, shifts it to extract leading-bit patterns (UTF-8 lead-byte detection), branches via a jmp table over the extracted class, and tail-calls the appropriate sub-decoder from the cluster-45 family. Shape of _mbrtowc / UTF-8 to UTF-16 decoder state machine.

**Evidence**: 0x48ba18 402 B / 156 insns, 6 shrs + 11 jes + 9 jmps (bit-pattern dispatch), direct calls to 0x489397, 0x48d1b2, 0x48d233 (cluster 45, mbstring helper), 0x48d2c5, 0x496076; adjacent to cluster-45 family.

---

### Cluster #66 `0x4948c9` (0 members) — _SEH_prolog4 + _lock/_unlock-wrapped critical-section-protected CRT body [high] 

**What it does**: Each cluster member takes a lock index via [ebp+0xC], enters the CS at 0x4d5358+idx*0x18 using the IAT-resolved kernel32.EnterCriticalSection, performs a per-FILE critical operation inside the SEH_prolog4 frame, then releases and tail-unwinds. These are the MSVC _lock_file / _unlock_file protected CRT bodies.

**Evidence**: 0x4948c9: 'push 0xC; push 0x4d0948; call 0x46a620' (SEH_prolog4); then 'call 0x4961e1' which itself does 'push eax; call dword ptr [0x4cbf64]' = EnterCriticalSection on a per-FILE lock table slot at [0x4d5358 + idx*0x18]; tail 'call 0x494918' (SEH_epilog4).

---

### Cluster #67 `0x4a6dd7` (0 members) — CRT TLS / _pioinfo accessor -- handle-table lookup + 2 indirect callbacks [medium] 

**What it does**: Each cluster member looks up a per-thread / per-file-descriptor entry via the CRT helpers (0x494a48 is in the _pioinfo / _ioinfo family region), extracts fields with AND masks, and dispatches two indirect callbacks on the retrieved record (likely 'read' and 'write' operation pointers from the ioinfo struct).

**Evidence**: 0x4a6dd7 131 B / 52 insns, direct calls 0x4a7b63 and 0x494a48 (CRT helpers); 2 indirects; 13 pushes + 3 ands = argument masking pattern; terminal ret.

---

### Cluster #68 `0x409040` (0 members) — Top-level orchestrator with SSE-aligned work area -- large data/payload builder (23 direct + 34 indirect) [high] 

**What it does**: Each cluster member constructs a large payload in a 16-byte-aligned 256-byte stack buffer: chains SSE movsd/movups copies from source structs, dispatches 23 direct helpers for field transforms and 34 indirect vtable calls for registered serializers. Shape of a JSON/Protobuf-style message builder for an outgoing network blob.

**Evidence**: 0x409040 2272 B / 590 insns, prologue 'push ebp;mov;push;push;push; and esp,0xFFFFFFF0; sub esp,0x100; mov esi,esp' (SSE-aligned 256-byte work area); 20 movsd + 16 movups (float/SSE heavy); 57 calls total; fs:[0] install at offset 0x40 -- full SEH3 frame; orchestrator role tagged.

---

### Cluster #69 `0x4049e0` (0 members) — Widely-used utility helper (52 callers) -- formatter/memmove bridge with __fail_fast on error [high] 

**What it does**: Each cluster member performs a small shared chore invoked from 52 call sites: zero-init a scratch buffer with xorps, copy data in via two 0x485720 memmove calls, run the security-cookie check, and on any failure tail-call __fail_fast at 0x495efa. Classic 'bounded string/buffer copy with GS and fast_fail' utility.

**Evidence**: 0x4049e0 224 B / 84 insns, 52 callers, directs include 0x485720 (memmove) x2, 0x44c6f4 x2 (__security_check_cookie wrapper variant), 0x405820, 0x495efa (__fail_fast); 3 xorps = SSE-zero of locals.

---

### Cluster #70 `0x47e4a0` (0 members) — GS-protected workflow driver with opaque-movabs preamble, repeated calls to 0x447bb0 family [medium] 

**What it does**: Each cluster member runs the inline-obf movabs opaque prologue (seeded 64-bit constant with arithmetic chain), then repeatedly invokes helper 0x447bb0 (table-driven stage) up to four times and a 0x44af50 postprocess twice, closing with the fastcall security cookie check. One of the standard table-driven workflow bodies that the obfuscator has instrumented.

**Evidence**: 0x47e4a0 416 B / 132 insns, prologue 'push;mov;sub esp,X; movabs ...' (the inline-obf opaque movabs preamble, same family as the driver's 23k sites), directs: 0x447bb0 x4, 0x44af50 x2, 0x44c771 (__security_check_cookie fastcall); 28 pushes + 14 int3 pad.

---

### Cluster #71 `0x406d50` (0 members) — Branching comparator/validator -- many cmps/xors dispatching to sibling validators [medium] 

**What it does**: Each cluster member performs a dense validation of several fields of its argument using cmp/xor/test ladders, delegating per-field verification to sibling validators in 0x406000-0x407000, with the security-cookie check wrappers (0x44c6f4/0x44c724) protecting the stack frame. These are the input-validation gates on parsed records.

**Evidence**: 0x406d50 512 B / 169 insns, directs 0x48434d x2, 0x44c6f4 (cookie wrapper), 0x402b50, 0x406f50 (sibling), 0x407150, 0x44c724 (cookie wrapper); 13 cmps + 7 xors + 5 jmps; terminal int3.

---

### Cluster #72 `0x413d40` (0 members) — Minimal IAT thunk stub -- single indirect call framed by hot-patch pad and int3 fill [high] 

**What it does**: Each thunk forwards a single argument to a resolved import via call dword ptr [IAT_slot] with trivial setup/teardown. Pure IAT glue -- the service's thin wrappers around kernel32/user32 imports arranged as individual 16-byte entries.

**Evidence**: 0x413d40 16 B / 9 insns: 'push ebp; mov ebp,esp; push <arg>; call dword ptr [IAT]; pop ecx; pop ebp; ret; int3 int3 int3'; all 5 cluster VAs are 16-byte contiguous stubs; dossier role 'very short - likely stub/thunk'.

---

### Cluster #73 `0x4246f0` (0 members) — Inline aggregate-copy / constant-struct initializer (24 insns, 15 movs, movabs+movups) [high] 

**What it does**: Each cluster member initializes or copies a fixed-layout aggregate inline -- a movabs loads an 8-byte literal, a movups stores a 16-byte block, and 15 movs fill individual dword slots. Used to construct constant structs (e.g. default config or static key material) at known offsets of an output buffer.

**Evidence**: 0x4246f0 113 B / 24 insns, zero calls, histogram mov(15)/push(4)/sub(1)/lea(1)/movabs(1)/movups(1); terminal mov (falls into caller) -- the function is a field-wise copier.

---

### Cluster #74 `0x445c50` (0 members) — 4-slot callback-table iterator -- invokes four indirect handlers over a descriptor [medium] 

**What it does**: Each cluster member walks a struct holding four function-pointer slots and invokes each in sequence, guarded by test/cmp/jne to skip NULL slots. Shape of an 'open/configure/run/close' stage driver for a sub-component.

**Evidence**: 0x445c50 160 B / 57 insns, 4 indirect calls, 0 direct, 3 jnes selecting slots, 3 int3 pad bytes; 18 movs = struct walks.

---

### Cluster #75 `0x438870` (0 members) — Null-guarded operation sequence on this-pointer -- collection method body [medium] 

**What it does**: Each cluster member checks that its first argument (this-pointer or container) is non-null, then runs a fixed sequence of helper calls on it (acquire-lock, do-work, release-lock pattern). These look like C++ member functions on an internal collection class.

**Evidence**: 0x438870 prologue 'push ebp; mov ebp,esp; push; mov; test eax,eax; je ...' -- early-out on NULL this; directs 0x454140, 0x439ab0, 0x438fd0, 0x4391f0 (siblings in same compilation unit); 9 jes + 8 int3.

---

### Cluster #76 `0x483fbd` (0 members) — Small CRT-helper wrapper around _lock-oriented dispatchers (11 callers) [medium] 

**What it does**: Each cluster member performs a compact test-then-call pattern that routes work to one of three lock/init helpers in the 0x49a000-0x49c000 CRT region, likely implementing _lock(index) wrappers with different initialization paths. Heavy caller count (11) suggests utility status across the service.

**Evidence**: 0x483fbd 99 B / 46 insns, directs 0x49b3e0, 0x49be60, 0x49a370 (0x49a370 is the common lock/init target reached from 0x46a122 via jmp 0x49a370); 11 callers; terminal ret.

---

### Cluster #77 `0x4414c0` (0 members) — Test-then-dispatch wrapper around two indirect callbacks [medium] 

**What it does**: Each cluster member tests an input for a NULL/sentinel, calls one direct initializer (0x434980 family) and then invokes two function pointers pulled from the initialized struct. Shape of 'init then dispatch two side-effects' stage driver.

**Evidence**: 0x4414c0 128 B / 40 insns, prologue 'push;mov;push;mov;mov;test'; 1 direct call to 0x434980 and 2 indirects; 8 int3 pad bytes, terminal int3.

---

### Cluster #78 `0x459850` (0 members) — Sequential field validator -- 10 cmp/jne pairs against a reference record [high] 

**What it does**: Each cluster member performs a 10-step field equality chain between two records, bailing to a shared failure path on any mismatch and tail-calling 0x459ee0 on full match to continue processing. These are exact-match comparators for authentication or configuration records.

**Evidence**: 0x459850 256 B / 98 insns, 11 cmps + 10 jnes = linear field-by-field match ladder; directs 0x459ee0 x2 and 0x44a850 (16-byte jmp thunk); terminal int3.

---

### Cluster #79 `0x44a830` (0 members) — 16-byte tail-call trampoline stub -- push ebp; mov; pop ebp; jmp rel32 [high] 

**What it does**: Each entry is a 16-byte tail-call trampoline that preserves the hot-patch nop pad shape (push/mov ebp for compatibility with Detours-style hooks) and then performs an unconditional jmp to the real callee. Common MSVC /hotpatch compiler output for thunking exported helpers.

**Evidence**: 0x44a830 bytes 55 8b ec 5d e9 <rel32> cc cc cc cc cc cc cc; all 5 cluster VAs sit at 16-byte boundaries and use the identical push/pop/jmp pattern; hot-patch-ready; 0x44a834 jmp target 0x44a850 is code (verified).

---

### Cluster #80 `0x47632a` (0 members) — _SEH_prolog4_GS-protected numeric string parser (strtol family) with sign handling [high] 

**What it does**: Each cluster member opens an SEH4_GS frame with a 92-byte scope, reads an optional +/- sign from the input string, handles base prefixes (0x/0), and parses a numeric literal by delegating to sibling helpers (multiply by base, add digit, overflow-check). Shape of strtol_l / _strtoui64_l with full locale and exception support.

**Evidence**: 0x47632a: 'push 0x5C; mov eax,0x4AEDEF; call 0x46a7a4' (SEH4_GS prolog with 0x5C-byte frame and handler blob at 0x4aedef); then 'mov al,[ebx]; cmp al,0x2B (+); je; cmp al,0x2D (-); jne' -- classic strtol/atoi sign-prefix handling; 25 directs incl 0x44da78 memcpy, 0x4724xx helpers.

---

## Slice: svc clusters 81-150

**70 cluster findings.** Verify coverage: 8 verified.

### Cluster #81 `0x4892cb` (5 members) — branchy byte/field copy helper (MSVC inline, no calls) [medium] [REFUTED]

**What it does**: 5 small (~100 B, ~40 insn) call-free leaves with prologue mov/push/mov/mov and 18 movs + 3 movzx + 3 jne — classic byte-wise field-copy / small-string normaliser: load byte, branch on <=0x7F / class, store, advance. Pure register/ptr manipulation, ret-terminated.

**Evidence**: 0x4892cb 98 B, 0 direct/0 indirect calls, mnemonic profile {mov:18,movzx:3,jne:3,cmp:2,test:2,lea:2}; 2 callers; siblings 0x490426 0x4869cb 0x4a2d59 0x4875a6 all share same branchy-mov shape.

**Adversarial verdict**: `refuted` — Disassembly at 0x4892cb shows cmp byte[rax+rcx],0x65 ('e' exponent) and cmp byte[rax+rcx],0x78 ('x' hex prefix), with `test byte[rbx+rax*2],4` - the MSVC _ctype[] classification test for _DIGIT bit 4, indexed through rdi+0x94 and rdi+0x88 (per-thread locale ctype pointers in a _mbcinfo-like block). 

**Corrected label**: locale-ctype-driven numeric-prefix / scientific-notation scanner (strtod/strtol inner helper)

---

### Cluster #82 `0x48cf9f` (5 members) — wide state-machine walker over local buffer (direct-call chain, no IAT) [medium] [REFUTED]

**What it does**: Medium (~500 B, ~200 insn) workers that walk a buffer/state via 13 jmp + 14 je + 16 cmp + 16 test and fan out through 5 direct calls to sibling parsers (e.g. 0x48c949, 0x496076, 0x48cf76 recursive, 0x48d864) — a tokenizer/state-step inside an in-process parser (JSON or similar) with recursion onto self.

**Evidence**: 0x48cf9f calls 0x48cf76 twice (self-recursion), 0x496076, 0x48c949; 215 insn/531 B; terminal ret; no IAT/strings/constants.

**Adversarial verdict**: `refuted` — Disasm shows cmp esi,2 / cmp esi,0x24 (base guard 2..36), handling '+' (0x2b) and '-' (0x2d) sign chars, 'x'/'X' (0x78/0x58) hex-prefix detection, and digit conversion by three sub-ranges: sub 0x30 then cmp 9 (0..9), sub 0x61 then cmp 0x19 (a..z), sub 0x41 then cmp 0x19 (A..Z) with add -0x57/-0x37 o

**Corrected label**: strtol/strtoul-style base-N numeric string parser (recursive base-selection handler)

---

### Cluster #83 `0x4a87a5` (5 members) — EH funclet / SEH filter stub with scale-by-imul [medium] [REFUTED]

**What it does**: Short (~130 B, ~44 insn) funclets starting push/push/call/and with sar+imul+test — the and-rsp,-16 then call pattern is the x64 __CxxFrameHandler / unwind-filter prologue; the imul/sar does fixed-point frame-pointer adjustment. Fans into 4 sibling SEH/C++EH scopes (0x4a7f51, 0x4a8662, 0x4a882a).

**Evidence**: 0x4a87a5 prologue [push,push,call,and,mov,push]; has single imul + single sar + 'and' x3 (align-to-16); 4 direct calls, no indirect. Single caller.

**Adversarial verdict**: `refuted` — Prologue is the standard MSVC __SEH_prolog4 pattern: `push 0xc; push 0x4d1058 (scope table); call 0x46a620 (__SEH_prolog4)`, terminated by `mov fs:[0], ecx; leave; ret 0xc` and trylevel sentinel `[rbp-4]=0xfffffffe`. The sar edx,6 / and eax,0x3f / imul eax,0x38 triplet is the canonical MSVC CRT __pi

**Corrected label**: SEH-protected CRT lowio file-descriptor operation (_fstat/_isatty/_lseeki64 family) using __pioinfo table

---

### Cluster #84 `0x49a9b9` (5 members) — stdarg/variadic formatter inner-loop (34 pushes, jmp table) [medium] [REFUTED]

**What it does**: Medium (~460 B, 180 insn) routines dominated by 34 pushes + 7 jmp + 8 jne + 11 cmp + 7 ret-chain: a va_list / argument-packing dispatcher that repeatedly pushes staged values then jmps into a switch of 7 sub-handlers (e.g. 0x44c840 called 3x = the shared formatter writer, plus 0x4a6c94 and 0x49a78a).

**Evidence**: 0x49a9b9 calls 0x44c840 three times (same callee repeated = format-chunk writer), 0x4a6c94 twice; 34 pushes is unusually high for 180 insn (argument shuffling).

**Adversarial verdict**: `refuted` — Same __pioinfo table lookup as 0x4a87a5: `and eax,0x3f; sar edx,6; imul eax,0x38; mov ecx,[rdx*4 + 0x4d5660]` then read ioinfo.osfile byte at +0x28/+0x29. The function then performs 64-bit signed arithmetic via paired cdq/adc on 32-bit halves against FILE-struct fields [rax], [rax+4], [rax+8] (buffe

**Corrected label**: CRT stdio buffered-stream helper (fseek/ftell/fflush / position tracking) over __pioinfo and FILE buffer

---

### Cluster #85 `0x43f2a0` (4 members) — __chkstk / stack-probe thunk [high] [REFUTED]

**What it does**: Tiny 32 B stubs: push/mov/push/call/add/neg/sbb/and ending int3 — textbook MSVC __chkstk or __alloca_probe variant that pushes the frame size, probes, SUBs via neg-sbb-and. Called from 2 sites each.

**Evidence**: 0x43f2a0 size=32, insn=19, {neg:1,sbb:1,and:1,add:1,push:2,int3:9}; single direct call to 0x43fd90 (the actual probe helper). Signature neg/sbb/and is the probe arithmetic.

**Adversarial verdict**: `refuted` — Full body is 23 bytes: push rbp; mov ebp,esp; push [rbp+8]; call 0x43fd90; add esp,4; neg eax; sbb eax,eax; and eax,0x41; pop rbp; ret. This is the canonical `eax = (eax!=0) ? 0x41 : 0` boolean-materialization idiom. It is NOT __chkstk / __alloca_probe - __chkstk mutates rsp in a page-probe loop and

**Corrected label**: tristate-to-boolean flag wrapper (neg/sbb/and idiom emitting 0 or 0x41) around a lock/state-probe helper

---

### Cluster #86 `0x4669b0` (4 members) — vtable-dispatch fan-out (24 indirect calls, zero direct) [high] [REFUTED]

**What it does**: ~288 B, 94 insn, 24 indirect calls and 0 direct — this is a C++ vtable walker / virtual-method cascader, iterating a vtable or interface table and invoking every slot (reasons: destructor/finalizer chain, or component-init table).

**Evidence**: 0x4669b0 indirect_calls_count=24, direct=0, mnemonic {mov:26,call:24,push:15}; siblings 0x409920, 0x461130, 0x434980 all share 24-indirect shape.

**Adversarial verdict**: `refuted` — A single fnptr is loaded once into rsi from [rip+0x4d2298] and the same `call [rip+0x4cb9d8]` executes 12 times, each iteration pushing qword [rdi+N] with N = 0, 4, 8, 0xc, 0x10, 0x14, 0x18, 0x1c, 0x20, 0x24, 0x28, 0x2c. Every iteration is: `mov ecx, rsi; push [rdi+N]; call [rip+0x4cb9d8]; call rsi`

**Corrected label**: loop-unrolled per-field CFG-guarded apply over 12 consecutive 32-bit struct fields (two fixed global fnptrs, not vtable fan-out)

---

### Cluster #87 `0x43e9b0` (4 members) — small conditional wrapper with early-out jne + 2 direct + 2 indirect [medium] [REFUTED]

**What it does**: ~176 B, 67 insn, test/jne early-out then 2 direct helpers (0x43feb0, 0x485720) and 2 indirect-via-vtable calls — looks like a 'if (obj->state && obj->vtbl) obj->vtbl->method(...)' guarded virtual dispatch wrapper.

**Evidence**: 0x43e9b0 prologue [push,mov,push,mov,test,jne]; 5 test + 4 jne + 3 lea + 3 ret (multiple return paths = multi-branch guard).

**Adversarial verdict**: `refuted` — After the early-out (eax=0x2b when arg0==0), 0x43e9b0 calls 0x43feb0 (reset/cleanup), then via the CFG-paired idiom allocates (size = rdi+1 passed to the global fnptr at [rip+0x4d2294]), copies `size` bytes with 0x485720 (push size, push src, push dst = memcpy ABI), NUL-terminates at [rax+rdi]=0, se

**Corrected label**: memory-backed stream/file object constructor that allocates a buffer, memcpys payload in, and INSTALLS a 3-slot method table (read/write/seek-style vtable INSTALL, not INVOKE)

---

### Cluster #88 `0x421b20` (4 members) — mid-level orchestrator (direct+indirect dispatch mix) [medium] [VERIFIED]

**What it does**: ~566 B, 178 insn, 7 direct + 12 indirect calls — mid-tier worker that fans into 7 named leafs (incl. 0x44c6f4=hot utility, 0x44d132=hot leaf, 0x44ccb7=cluster-144 helper, 0x4839ac, 0x483ea0) and 12 vtable slots: coordinates per-object init/validate step using mixed static calls + virtual dispatch.

**Evidence**: 0x421b20 calls 0x44c6f4 + 0x44d132 + 0x44ccb7 + 0x4225f0 + 0x4839ac + 0x483ea0 + 0x421e70; 19 total call sites in 178 insn (dense dispatcher).

**Adversarial verdict**: `confirmed` — Full SEH prologue (fs:[rip]/[rbp-0x14]=0x423890 scope table, [rbp-0x10] trylevel). Direct calls to 0x44c6f4 (size=8 allocator) and 0x44d132 (size=1 allocator), stored at [obj+0x30]/[obj+4]; direct call to 0x4225f0 (sibling worker); direct call to 0x44ccb7 (conditional finaliser). The 12 indirect-cal

**Corrected label**: SEH-wrapped mid-level object orchestrator/constructor: allocates, calls C++ virtual methods via CFG-guarded dispatch, conditional finalize through 0x44ccb7

---

### Cluster #89 `0x436d45` (4 members) — stray/mis-disassembled single-insn 'function' (data region) [high] 

**What it does**: Four pseudo-functions each ~2.6 KB in size but only 1 instruction decoded (an 'add') before engine gave up — these are blocks of embedded data (xxHash-style tables, cookie seeds, or VMP handler-rom) that the recoverer tagged as 'functions' because a reference points into them.

**Evidence**: 0x436d45 size=2635 but insn=1 ('add'); 0 callers, 0 calls. Siblings 0x4325cf, 0x437f34, 0x48deca all show size>>insn (data not code).

---

### Cluster #90 `0x461390` (4 members) — vtable iterator wrapping one direct worker (11 indirect) [medium] 

**What it does**: ~400 B, 143 insn, 1 direct (0x461130) + 11 indirect — walks an object-list, invoking each entry's virtual method, then calls 0x461130 as the aggregate/commit helper. Likely a 'foreach plugin do plugin->tick()' pattern.

**Evidence**: 0x461390 prologue [push,mov,sub,push,mov,xor] (stack-cookie xor) + 11 indirect call sites + 6 je branches (per-entry skip). Called by 1.

---

### Cluster #91 `0x438e30` (4 members) — predicate leaf (returns bool from field comparison) [high] 

**What it does**: Tiny ~64 B, 32 insn, no calls, 2 ret + 2 je + 1 cmp + 1 test — classic 'return a->f == b || a->f == 0' two-exit predicate helper. 14 int3 is padding.

**Evidence**: 0x438e30 insn_count=32 but only 5 mov + 1 test + 2 cmp + 2 je + 2 ret + lots of int3 padding; 0 calls.

---

### Cluster #92 `0x482130` (4 members) — locked-region entry wrapper (1 direct worker) [medium] 

**What it does**: ~160 B, 81 insn, 1 direct call + lots of push/pop/xor/lea — a prologue-heavy wrapper (likely: save nonvolatiles, build local, call 0x44afd0, cleanup). Looks like a std::lock_guard / critical-section RAII wrapper.

**Evidence**: 0x482130 mnemonics {push:14,pop:10,mov:10,cmp:7,sub:5,lea:5,xor:3}; single direct call to 0x44afd0; terminal int3 pad.

---

### Cluster #93 `0x43cec0` (4 members) — option/flag-dispatched small wrapper to 0x44a850 [medium] 

**What it does**: ~96 B, 53 insn, 1 direct call (0x44a850) protected by test/jne x3 + cmp x3 + sub x3 — 'parse 2-3 condition codes then call shared worker' adapter. 0x44a850 is the common worker across all 4 members.

**Evidence**: 0x43cec0 direct call target 0x44a850; mnemonics {mov:9,pop:8,push:6,int3:6,test:3,jne:3,sub:3,cmp:3}; 2 callers.

---

### Cluster #94 `0x448170` (4 members) — iterate-and-maybe-apply wrapper (6 je early-outs, 3 indirect) [medium] 

**What it does**: ~224 B, 83 insn, 1 direct (0x45d7a0) + 3 indirect calls behind 6 test/je + 6 add — pattern: 'walk a list, for each entry test flag, call its vfn (3 indirect), then call cleanup 0x45d7a0'.

**Evidence**: 0x448170 top mnemonics {mov:22,push:15,pop:8,add:6,test:6,je:6,int3:5,call:4}; 6 add paired with 6 je = loop step + conditional skip.

---

### Cluster #95 `0x442770` (4 members) — pure vtable fan-out (6 indirect, 0 direct, 3 callers) [high] 

**What it does**: ~192 B, 60 insn, 0 direct + 6 indirect calls — smaller sibling of cluster 86: invoke 6 vtable slots of a passed-in object. 3 callers indicates a shared aggregate-invoker.

**Evidence**: 0x442770 {mov:16,int3:14,push:7,call:6,add:4,pop:4,lea:2,cmp:2}; direct_calls=0, indirect=6, callers=3.

---

### Cluster #96 `0x4437b0` (4 members) — vtable-cascade with single commit (16 indirect + 1 direct) [medium] 

**What it does**: ~320 B, 75 insn, 1 direct (0x465b20) + 16 indirect — the heaviest vtable walker in this range; executes 16 per-slot virtuals (likely component-destroy / shutdown chain) then calls 0x465b20 as the finalizer.

**Evidence**: 0x4437b0 indirect=16, direct=1, mnemonics {mov:27,call:17,push:12,add:8,int3:7}; 17 calls / 75 insn = 22 % call density.

---

### Cluster #97 `0x444590` (4 members) — mixed direct+vtable dispatcher with multiple sibling call-outs [medium] 

**What it does**: ~816 B, 196 insn, 6 direct + 12 indirect — a mid-tier orchestrator calling into sibling cluster leaves 0x4493b0, 0x453f90 (3x = tight loop), 0x454140, 0x454290 then 12 virtual slots. Likely an object's per-field-apply routine.

**Evidence**: 0x444590 calls 0x453f90 three times (same callee repeated = loop body folded), terminal int3.

---

### Cluster #98 `0x45a4e0` (4 members) — GS-cookie-guarded routine with rep-string op (cld prefix) [high] 

**What it does**: ~512 B, 177 insn, prologue [push,mov,sub,movabs,cld,push] — the movabs loads a 64-bit cookie/pattern into a scratch reg, 'cld' clears DF for upcoming rep movs/stos, then the body runs 15 vtable calls + 4 direct to a shared leaf (0x44c771 called 3x) framed by a C++ container copy with stack cookie.

**Evidence**: 0x45a4e0 prologue signature [push,mov,sub,movabs,cld,push] is a strong fingerprint of MSVC rep-movsd/rep-stosd prelude; 46 pushes = heavy nonvolatile save; calls 0x44c771 three times (shared container helper).

---

### Cluster #99 `0x46e1ea` (4 members) — GS-cookie-prolog entry wrapping 7-step init [high] 

**What it does**: ~156 B, 68 insn, prologue [push,mov,call,mov,xor,mov] — the 'call 0x46a73b; mov; xor' pattern is the MSVC __security_init_cookie-style cookie-load helper used across many svc functions. Body then calls 7 named helpers (0x44c6f4, 0x44daa3, 0x420ea0, 0x421020, 0x46a7da, 0x46aa46) — a stack-protected per-record init.

**Evidence**: 0x46e1ea first direct call=0x46a73b (same callee shared by clusters 103, 147, 148 reps — this is a cookie-prolog callee); xor immediately after.

---

### Cluster #100 `0x44d39b` (4 members) — bounds-check thunk (cmp/jbe + tail-call) [high] 

**What it does**: Tiny ~26 B, 12 insn: mov/mov/cmp/jbe/mov/push...call/add/ret — a bounds-check wrapper that compares index to size, if OK call 0x44d3f6 to do the real indexed access. Shared by 6 callers.

**Evidence**: 0x44d39b insn=12, {push:4,mov:3,cmp:1,jbe:1,call:1,add:1,ret:1}; direct=0x44d3f6; callers=6; sibling 0x44d3b5 is adjacent (likely paired sibling bounds-check for another container).

---

### Cluster #101 `0x452b17` (4 members) — 5-call C++ sub-object constructor chain (hot shared ctor-slice) [high] 

**What it does**: ~115 B, 45 insn, prologue [push,mov,push,push,mov,xor], 5 back-to-back direct calls to 0x485ca0 → 0x488a9b → 0x4885e7 → 0x488a74 → 0x488e1f — classic 'this = new T; T::T(this); init subfield1; init subfield2; init subfield3; return this' in-member ctor. 15 callers makes it a widely-reused value-type initializer.

**Evidence**: 0x452b17 insn=45 with 5 calls = 11 % call density, pure linear call chain; callers=15; xor-eax before series looks like return-value zero-init.

---

### Cluster #102 `0x4617d0` (4 members) — preamble + 4-helper worker (register-passed arg marshaller) [medium] 

**What it does**: ~160 B, 58 insn, prologue [push,mov,push,mov,push,push] with 15 pushes total — a thick-register-save wrapper that marshals args and calls 4 cluster-leaf helpers (0x44ae50, 0x454cf0, 0x44aea0, 0x461130). Single caller — looks like inlined-out-of-line cold path.

**Evidence**: 0x4617d0 pushes=15 in 58 insn, 4 direct calls, int3 terminal; shares callee 0x461130 with cluster 90 member → consistent architecture.

---

### Cluster #103 `0x46aeca` (4 members) — top-level orchestrator with GS-cookie prolog (70 direct calls) [high] 

**What it does**: ~1.2 KB, 422 insn, 70 direct calls, 0 indirect, prologue [push,mov,call(0x46a73b),mov,xor,mov] — a flat-sequencer top-level routine that invokes 70 named leaves. Repeatedly calls 0x44dafc, 0x44c6f4, 0x44d6f3, 0x4225f0 — a per-record batch processor (telemetry/manifest build) with stack-cookie guard.

**Evidence**: 0x46aeca first call = 0x46a73b (same cookie-prolog callee as cluster 99/147/148); 70 direct calls in 422 insn = 16.5 % density; callers=1.

---

### Cluster #104 `0x452e0a` (4 members) — 4-call-site small iterator with bounds test [medium] 

**What it does**: ~96 B, 37 insn, 1 direct (0x47d175) + cmp/lea/je/test — walks a small array, lea-indexes an element, test for null, call 0x47d175 on each. 4 callers = inner-loop shared helper.

**Evidence**: 0x452e0a lea=3 + cmp=3 + add=2 + je=2 + 10 movs — classic lea-step + null-check + call loop body.

---

### Cluster #105 `0x46cfde` (4 members) — lazy-init guard (if (!g_flag) init(); — hot shared probe) [high] 

**What it does**: Tiny ~49 B, 17 insn, prologue [push,mov,mov,test,je,call]: reads a global flag, if zero calls 0x478f52 (the actual initializer), then movzx the result and returns. Called by 100 sites — the archetypal Magic Statics / 'once' guard.

**Evidence**: 0x46cfde callers=100 (highest in this range); mnemonics {mov:7,je:2,push:1,test:1,call:1,movzx:1,cmp:1,jmp:1}; one-shot direct to 0x478f52.

---

### Cluster #106 `0x454170` (4 members) — pure-register leaf (no calls, 4 inc + 4 ret, 6 callers) [high] 

**What it does**: ~128 B, 61 insn, 0 calls, 4 inc + 4 ret + 25 mov + 2 je — a multi-exit field-update leaf that increments one of several counters based on branch (e.g. 'update per-category counter and return'). Used by 6 callers.

**Evidence**: 0x454170 insn=61, {mov:25,int3:12,pop:8,inc:4,ret:4,push:2,test:2,je:2}; 4 ret paths each preceded by an inc = per-branch counter update.

---

### Cluster #107 `0x46adbc` (4 members) — tiny adjacent sibling-chain thunk (serial 3-call) [high] 

**What it does**: ~47 B, 19 insn each. The 4 members 0x46adbc, 0x46adeb, 0x46ae1a, 0x46ae49 are consecutive (step 0x2F ≈ 47 bytes each) — literally a strip of near-identical 3-call adapters invoking 0x486418 → 0x44cf0b → 0x49a370 with slightly different args. These are per-slot forwarders for a 4-way dispatch table.

**Evidence**: All 4 VAs are 47 bytes apart (0x46adbc,0x46adeb,0x46ae1a,0x46ae49); rep calls 0x486418/0x44cf0b/0x49a370; test/je/lea/cmp single each.

---

### Cluster #108 `0x46d108` (4 members) — XL orchestrator (2 KB, 773 insn, 55 direct + 4 indirect) [high] 

**What it does**: ~2 KB, 773 insn, 55 direct + 4 indirect calls; prologue [mov,mov,cmp,lea,mov,mov] (no stack save — called in middle of parent frame?) — large sequencer calling sibling leaves 0x46ad5d (twice), 0x46dbfe, 0x46dbc9, 0x439b50, 0x44d36f, 0x44c724, 0x46a7ee, 0x44f494, 0x44d319 — a big state-machine step (likely message handler).

**Evidence**: 0x46d108 size=2051, insn=773, 59 total call sites, callers=0 (possibly tail-called or entry-point); mnemonics {push:204,mov:161,lea:59,call:59,add:43,cmp:41}.

---

### Cluster #109 `0x4976dc` (4 members) — stack-frame wrapper with leave + 3 ret (SEH-unwind-aware) [medium] 

**What it does**: ~211 B, 86 insn, 6 direct + 1 indirect, terminal 'ret' with 3 leave + 3 ret inside (multiple unwind-safe return paths). Calls 0x44c840 (format/write helper), 0x4a85d8 twice (same writer), 0x492484, 0x4867be, 0x49ec90. Represents a scoped routine with EH-cleanup fall-through.

**Evidence**: 0x4976dc {mov:23,push:18,call:7,pop:6,cmp:4,je:3,leave:3,ret:3}; 3 leave instructions across 86 insn = three distinct frame-restore exits.

---

### Cluster #110 `0x4875d9` (4 members) — call-free data-layout massage (string / blob swizzler) [medium] 

**What it does**: ~108 B, 51 insn, 0 calls, 20 movs + 3 cmp + 3 add + 2 sub + 2 jmp + 1 jbe — pure-arith byte/word reorderer, likely a UTF conversion or a struct-field rearrange loop (jbe argues 'while (p<=end) convert').

**Evidence**: 0x4875d9 insn=51, mnemonics {mov:20,push:5,pop:5,cmp:3,add:3,jmp:2,sub:2,jbe:1}; no calls, no IAT.

---

### Cluster #111 `0x488e80` (4 members) — 4-insn setter thunk (mov,mov,mov,ret-equivalent) [high] 

**What it does**: Tiny 16 B, 4 insn stubs — 3 movs + 1 push: a one-shot field initializer or constant-return stub (e.g. 'mov [rcx+off], immediate; mov rax, this; ret'). All 4 called by exactly 1 site each.

**Evidence**: 0x488e80 size=16 insn=4 {mov:3,push:1}; 0 calls; inferred stub by dossier.

---

### Cluster #112 `0x4a972b` (4 members) — mid wrapper around shared sub-object builder 0x496076 [medium] 

**What it does**: ~229 B, 112 insn, 3 direct calls including 0x496076 twice + 0x4a948a — the 2x call to 0x496076 is the 'build subobject then merge' pattern. 24 pushes + 15 int3 padding; test/cmp/je show branch-per-field.

**Evidence**: 0x4a972b calls 0x496076 twice (same as cluster 82 rep) — suggests 0x496076 is a shared small-builder.

---

### Cluster #113 `0x48ac48` (4 members) — movabs-loaded constant with int3 padding (data/code hybrid) [medium] 

**What it does**: ~1.3 KB in size but only 7 insn decoded: 2 movabs + 2 mov + 3 push — a small code head that loads two 64-bit immediates (likely a key/seed pair) then falls through / tail-jumps. The rest of the 1.3 KB is embedded data (constants, lookup table) accessed by movabs.

**Evidence**: 0x48ac48 size=1302, insn=7, 2 movabs + 2 mov, no calls, no refs; sibling 0x489ec8, 0x497e89, 0x4a6500 same profile.

---

### Cluster #114 `0x49ed5b` (4 members) — table-driven switch dispatcher (16 je + 16 sub) [high] 

**What it does**: ~152 B, 58 insn, 0 calls, 16 sub + 16 je + 3 cmp + 3 ja + 3 pop/ret — a classic MSVC switch(uint) implementation: 'if (x==c) return v; sub x,delta; je ...; sub ... je ...' — a contiguous enum→value translator with ~16 cases.

**Evidence**: 0x49ed5b je=16, sub=16 (paired = cascading cmp via sub-subtract-trick); 3 ret (likely three distinct result-groups); call_count=0.

---

### Cluster #115 `0x4910dc` (4 members) — tiny bit-masked field reader (mov/and/and/ret) [high] 

**What it does**: ~49 B, 19 insn, 0 calls, 12 mov + 2 and + 1 test + 1 je + 1 pop + 1 ret — loads a struct field, applies two AND masks (two bitfields), returns via rax. One of each of the 4 members extracts a different bitfield of the same wider record.

**Evidence**: 0x4910dc {mov:12,and:2,push:1,test:1,je:1,pop:1,ret:1}; no calls.

---

### Cluster #116 `0x4a4b40` (4 members) — 8-step composite builder (push-heavy arg marshalling) [medium] 

**What it does**: ~282 B, 122 insn, 8 direct calls to 8 distinct helpers (0x4a4e1e, 0x49f6a2, 0x49ef4a, 0x49f78a, 0x497830, 0x49d8f0, 0x44c771, 0x495efa) — an 8-step sequencer that constructs/serializes a compound record, finishing through 0x44c771 (the hot container helper).

**Evidence**: 0x4a4b40 8 unique direct-call targets (no repeats) + 30 pushes (arg marshalling per step) + 6 lea (local-ptr building).

---

### Cluster #117 `0x4a7a4f` (4 members) — iterator w/ repeated worker calls (0x4a08f0, 0x49ec90 each x2) [medium] 

**What it does**: ~190 B, 85 insn, 7 direct — 0x4a08f0 called twice and 0x49ec90 called twice, interleaved with jne/test — a mini-loop whose unrolled body calls (worker A, worker B) twice then finalizes via 0x495efa.

**Evidence**: 0x4a7a4f calls 0x4a08f0 at 0x4a7a7f and 0x4a7ab3 (same callee twice) and 0x49ec90 at 0x4a7abe and 0x4a7aed; 5 jne + 5 xor (per-step reset).

---

### Cluster #118 `0x4a70ca` (4 members) — SSE copy/pack routine with movsd (double or 8-byte copy) [high] 

**What it does**: ~294 B, 123 insn, 4 direct + 6 movsd — the 6 movsd instructions mark this as an inline 6-slot double-precision or 64-bit field copy (unrolled body of a fixed-size struct copy or double[6] blit). Calls siblings 0x4a71f0, 0x4abda1, 0x4a7431, 0x4abd81 for the rest of the aggregate assembly.

**Evidence**: 0x4a70ca movsd=6 (SSE scalar double or qword move), terminal ret, 10 pops (nonvolatile restore).

---

### Cluster #119 `0x4a3f80` (4 members) — paired-call loop body (0x49499c + 0x495eea repeated 3x) [high] 

**What it does**: ~176 B, 77 insn, 6 direct calls arranged as three (0x49499c, 0x495eea) pairs — classic unrolled loop of 3 iterations each doing 'allocate(0x49499c) + append(0x495eea)'. 5 je branches = per-iter error short-circuits.

**Evidence**: 0x4a3f80 call chain exactly [0x49499c,0x495eea,0x49499c,0x495eea,0x49499c,0x495eea] — perfect 3×2 unroll.

---

### Cluster #120 `0x401180` (3 members) — startup/registration thunk (2-call forwarder to 0x4056b0 + 0x44c724) [medium] 

**What it does**: Tiny 32 B, 15 insn — pushes a few args, calls 0x4056b0 (sibling init helper), then calls 0x44c724 (hot shared leaf used across many clusters, likely __CxxFrameHandler / unhandled-exception glue). A per-subsystem registration forwarder.

**Evidence**: 0x401180 calls 0x4056b0 + 0x44c724 (0x44c724 appears in clusters 108, 120, 121, 150 — shared tail helper).

---

### Cluster #121 `0x406480` (3 members) — SSE struct-copy pipeline (12 movsd + 12 movups) [high] 

**What it does**: ~1.1 KB, 234 insn, 6 direct, 12 movsd + 12 movups + 11 je + 100 movs — massive unrolled SIMD copy/initializer that moves ~192 bytes of double/float + 192 bytes of 128-bit packed data per invocation. Looks like a telemetry-record or crypto-state initializer (matches header-block + lane-vector pattern).

**Evidence**: 0x406480 movsd=12 AND movups=12 (SSE scalar+packed mix); calls 0x44c6f4 twice + 0x402b50 twice + 0x405710 + 0x44c724; terminal movabs (tail embedded data).

---

### Cluster #122 `0x41f030` (3 members) — mid orchestrator chaining 9 subsystem leaves [medium] 

**What it does**: ~432 B, 132 insn, 9 direct — calls 0x431da0, 0x41fc70, 0x40f6c0, 0x41f8d0, 0x44c724 (shared tail), 0x495efa, 0x422130, 0x4839ac, 0x404960. A per-request setup routine assembling 9 distinct services.

**Evidence**: 0x41f030 has 9 unique direct callees spread across different ranges (0x40xxxx, 0x41xxxx, 0x42xxxx, 0x44xxxx, 0x48xxxx, 0x49xxxx) — inter-module coordinator.

---

### Cluster #123 `0x42f100` (3 members) — sparse code-with-data head (15 insn in 494 B, movabs blob) [medium] 

**What it does**: ~494 B span, only 15 insn: 7 mov + 4 push + 1 sub + 1 lea + 1 movabs + 1 add — a small register-shuffle + movabs constant-load before hitting embedded blob/jump-table. Similar to cluster 113 — a prologue over an embedded data table.

**Evidence**: 0x42f100 size=494, insn=15, no calls, terminal 'add'; siblings 0x422cd0, 0x4250a0 same ratio.

---

### Cluster #124 `0x434460` (3 members) — SSE-populated struct initializer via 4 helpers + movups blocks [medium] 

**What it does**: ~288 B, 106 insn, 4 direct calls (0x434730 twice, 0x4345e0, 0x44c771 the container tail) + 8 movups — initializes a struct via 8 packed 128-bit writes then calls validators 0x434730 twice plus the container tail. Classic 'ctor with embedded SIMD field blit'.

**Evidence**: 0x434460 movups=8, calls 0x434730 twice (same callee = per-group init), 0x44c771 tail (shared helper).

---

### Cluster #125 `0x49c0a0` (3 members) — call-free comparator / size-check predicate (20 callers) [high] 

**What it does**: ~128 B, 55 insn, 0 calls, 5 test + 3 cmp + 3 jne + 4 je + 3 sub — a leaf bool-returning validator with many short-circuit exits (ranges/magnitude check). 20 callers shows it as a shared predicate.

**Evidence**: 0x49c0a0 callers=20, direct=0 indirect=0; mnemonics {int3:11,test:5,mov:4,je:4,pop:4,sub:3,cmp:3,jne:3}.

---

### Cluster #126 `0x439af0` (3 members) — noreturn fast-fail / abort wrapper [high] 

**What it does**: ~96 B, 61 insn, 27 int3 padding, prologue [push,mov,cmp,je,push,lea], 1 direct call to 0x4544a0, 4 ret + 3 xor + 2 cmp — a thin 'check condition; if bad, call reporter(0x4544a0) then __fastfail' fast-fail helper (the 27 int3 bytes trail an int3-terminated fail path).

**Evidence**: 0x439af0 int3=27 (unusually high; concentrated in no-return tail), 1 direct, 4 ret + 3 xor; shared with 2 callers; 0x4544a0 is a reporter.

---

### Cluster #127 `0x45b7d0` (3 members) — mid worker with 4 cluster-leaf calls + 9 jne branching [medium] 

**What it does**: ~432 B, 156 insn, 4 direct (0x45c5d0, 0x453f90, 0x438fd0, 0x485720) + 13 cmp + 9 jne + 5 or — a validator/normalizer that cmp-and-or-s input flags then dispatches into one of 4 branches. Not callable from anywhere (callers=0; probably indirectly invoked via vtable).

**Evidence**: 0x45b7d0 cmp=13, jne=9, or=5 (bitmask or), direct_calls_out hits 0x453f90 (shared with cluster 97).

---

### Cluster #128 `0x465440` (3 members) — mixed direct+indirect dispatcher calling tail sibling 0x44a1d0 [medium] 

**What it does**: ~480 B, 215 insn, 4 direct + 11 indirect — calls sibling helper 0x44a1d0 (which is itself the 16 B stub in cluster 141), 0x467a80 twice (same callee = common step), 0x49cc80. Looks like a worker that invokes 11 vtable methods on different members then tails to a shared epilogue stub.

**Evidence**: 0x465440 direct 0x44a1d0 (cluster-141 micro-stub) + 0x467a80 twice (repeat) + 0x49cc80; indirect=11.

---

### Cluster #129 `0x443b90` (3 members) — movups-prefixed 3-call builder (packed arg / struct spray) [medium] 

**What it does**: ~128 B, 62 insn, 3 direct calls (0x454040, 0x44c840, 0x447bb0) + 4 movups — fills a local buffer via 4 128-bit packed writes then invokes 3 helpers (likely 'build request header → format → submit'). 0x44c840 is a hot leaf shared with other clusters.

**Evidence**: 0x443b90 movups=4 (local-struct init), calls 0x44c840 (shared formatter/writer), 0x447bb0, 0x454040.

---

### Cluster #130 `0x45e140` (3 members) — test-then-vtable-call micro-wrapper (2 indirect only) [medium] 

**What it does**: ~112 B, 58 insn, 0 direct + 2 indirect, 24 int3 padding, test/je gating — 'if (obj->vtbl) obj->vtbl->fn1(); obj->vtbl->fn2();' double-method vdispatch guarded by a null check. 5 callers.

**Evidence**: 0x45e140 prologue [push,mov,mov,mov,test,je]; indirect=2 direct=0.

---

### Cluster #131 `0x43a820` (3 members) — null-check then 2-vfn forwarder (sibling of cluster 130) [medium] 

**What it does**: ~80 B, 41 insn, 2 indirect, no direct — near-identical to cluster 130: 'if (p && test) p->vtbl->m1(); p->vtbl->m2()'. Slight prologue difference accounts for separate cluster.

**Evidence**: 0x43a820 prologue [push,mov,mov,test,je,mov] (test-je after 2 movs vs after 3 in cluster 130); indirect=2.

---

### Cluster #132 `0x45e2c0` (3 members) — XXL orchestrator (2.7 KB, 746 insn, 61 direct + 16 indirect) [high] 

**What it does**: ~2.7 KB, 746 insn, 61 direct + 16 indirect — top-tier sequencer over the 0x45xxxx subsystem; calls 0x45e110 (prev leaf), 0x447bb0, 0x4578b0, 0x44afd0 (repeated 3x), 0x459850, 0x485e00, 0x457830 (3x), 0x457920. Heavy repetition of 0x44afd0/0x457830 indicates batched per-record processing within.

**Evidence**: 0x45e2c0 61 direct call sites; 0x44afd0 appears 3 times, 0x457830 3 times → loop bodies unrolled; pushes=171, movs=163.

---

### Cluster #133 `0x440300` (3 members) — GS-cookie + 8-step record builder with cld [high] 

**What it does**: ~256 B, 86 insn, 8 direct, prologue [push,mov,sub,movabs,cld,mov] — stack-cookie load + direction-flag clear + 8 sequential calls to builder leaves 0x440170, 0x4407f0 (cluster 136), 0x440900, 0x440970, 0x440840, 0x440870, 0x44aea0, 0x44c771 tail. Classic MSVC struct-encoder stack-protected routine.

**Evidence**: 0x440300 prologue matches the cld+movabs pattern of cluster 98; terminal int3; direct_calls_out lists 8 adjacent builders in 0x4408xx/0x4409xx range.

---

### Cluster #134 `0x449ef0` (3 members) — two-stage validator-then-committer (2 direct calls, 7 je) [medium] 

**What it does**: ~224 B, 86 insn, 2 direct (0x4495b0 validator, 0x4491e0 committer) with 7 je + 6 cmp + 5 test + 3 jne guarding each step — 'validate(a); if ok commit(a); else bail' two-phase helper. 3 callers.

**Evidence**: 0x449ef0 2 calls (0x4495b0, 0x4491e0 — different functions, non-repeat), 7 je + 5 test (per-field validation).

---

### Cluster #135 `0x43e890` (3 members) — 4-indirect-call vtable iterator (adjacent trio) [high] 

**What it does**: ~96 B, 40 insn, 4 indirect + 0 direct — iterates and calls 4 vtable entries with test/jne/ret guards; 3 ret paths. Sibling VAs 0x43e890, 0x43e8f0, 0x43e950 are 96 bytes apart = consecutive strip of near-identical vdispatchers.

**Evidence**: All 3 VAs at stride 0x60; mnemonic profile identical; indirect=4 direct=0.

---

### Cluster #136 `0x4407f0` (3 members) — small 1-direct + 2-indirect dispatcher (adjacent sibling trio) [medium] 

**What it does**: Tiny ~80 B, 29 insn, 1 direct (0x454140) + 2 indirect — 'call fixed worker then call 2 vfns of passed-in obj'. Siblings 0x44fd3d, 0x440840 similar (0x440840 is also called by cluster 133 member).

**Evidence**: 0x4407f0 1 direct (0x454140 — shared with cluster 97 rep 0x444590), 2 indirect; 3 pop + 2 ret.

---

### Cluster #137 `0x441390` (3 members) — movabs-loaded fnptr indirect-call micro-stub [medium] 

**What it does**: ~48 B, 26 insn, prologue [push,mov,movabs,mov,mov,push], 0 direct + 2 indirect — movabs loads an absolute 64-bit fnptr into a reg (hash-dispatched-import style or anti-tamper indirection), then call reg twice. 14 int3 padding. 0 callers (invoked by data table).

**Evidence**: 0x441390 insn=26, 1 movabs (imm64 → reg) + 2 indirect calls; 3 consecutive siblings at 0x441390, 0x441460, 0x441490.

---

### Cluster #138 `0x4454b0` (3 members) — GS-cookie string helper + 7-step init [high] 

**What it does**: ~224 B, 77 insn, 7 direct, prologue [push,mov,sub,movabs,cld,push] — same GS-cookie+cld pattern as clusters 98/133. Calls 0x485ca0 twice (same callee = per-field setter from cluster 101 chain), 0x49c120 twice, 0x465440 twice (cluster 128), 0x44c771 tail — seven-call stack-protected initializer.

**Evidence**: 0x4454b0 same movabs+cld prolog as 0x45a4e0 (cluster 98) and 0x440300 (cluster 133); calls 0x485ca0 twice (hot init leaf), 0x465440 twice.

---

### Cluster #139 `0x447db0` (3 members) — recursive/chain dispatcher ending via 0x44c771 [medium] 

**What it does**: ~320 B, 113 insn, 6 direct + 4 indirect; calls 0x448250, 0x44c771 three times (shared container-helper), 0x437c80, 0x447c70. Repeated 0x44c771 argues a 3-way fallthrough into the same escape/throw/cleanup leaf. 6 callers = widely reused.

**Evidence**: 0x447db0 0x44c771 called at 0x447e4f, 0x447e9f, 0x447ee6 (3 sites — all error-exit tails).

---

### Cluster #140 `0x45f450` (3 members) — XL GS-cookie+cld orchestrator (3 KB, 905 insn, 83 direct calls) [high] 

**What it does**: ~3.1 KB, 905 insn, 83 direct + 0 indirect, prologue [push,mov,sub,movabs,cld,mov] — the single biggest routine in this range; GS-cookie-guarded top-level processor that calls 0x485ca0, 0x460070 (3x — loop tail), 0x447bb0 (3x — recursion into sibling), 0x4480a0 (2x), 0x447db0 (cluster 139 rep), 0x447c70, 0x44c771 tail. A complete object-state builder with stack cookie + cld-prelude.

**Evidence**: 0x45f450 83 direct, 905 insn; 0x447bb0 appears 3x, 0x460070 appears 3x (loop-bodies). cld-prolog matches clusters 98/133/138.

---

### Cluster #141 `0x44a1c0` (3 members) — empty 16-byte adjacent return stubs (3-entry strip) [high] 

**What it does**: Three consecutive 16-byte stubs at 0x44a1c0, 0x44a1d0, 0x44a1f0: push/mov/mov/pop/ret (12 insn total, 7 int3 pad). These are near-empty 'return constant' thunks (e.g. 'mov rax,0; ret' or 'xchg'-style no-op slot) — likely a 3-entry dispatch strip of trivial cases.

**Evidence**: 3 VAs at consecutive 16/32-byte stride; insn=12, no calls, callers=3. 0x44a1d0 is called by cluster-128 orchestrator.

---

### Cluster #142 `0x457aa0` (3 members) — mid builder / dispatcher using sibling 0x4578d0 twice [medium] 

**What it does**: ~528 B, 177 insn, 8 direct — 0x4578d0 called twice (same callee = iteration body) plus 0x45b750, 0x485720, 0x448030, 0x4480e0 twice, 0x45c690. The repeated 0x4578d0 and 0x4480e0 give two 2-iteration unrolled inner loops.

**Evidence**: 0x457aa0 direct calls hit 0x4578d0 at 0x457b1e+0x457c89 and 0x4480e0 at 0x457b98+0x457bb1 — two separate 2x unrolls.

---

### Cluster #143 `0x44aef0` (3 members) — tiny arg-push + 2-call forwarder (3 consecutive siblings) [high] 

**What it does**: 3 consecutive ~64 B siblings at 0x44aef0, 0x44af30, 0x44af50 (stride 0x40/0x20); each does push/mov/lea/push/push/push → 2 direct calls (0x415cc0, 0x488f8d). Two-step dispatchers over sibling entry points — codegen strip.

**Evidence**: 0x44aef0 push=8 + 2 direct calls; adjacent sibling VAs at 0x44af30/0x44af50 — consecutive layout.

---

### Cluster #144 `0x44ccb7` (3 members) — paired-call branch helper (test, call A; if res, call B) [medium] 

**What it does**: ~76 B, 27 insn, 2 direct (0x44cbde, 0x44cc0f), 2 je + 2 cmp + lea + xor + test — 'call first, test result, if nonzero/zero call second, return'. 2 callers.

**Evidence**: 0x44ccb7 prologue [push,mov,push,push,lea,call]; 2 calls; call 0x44cbde close to call 0x44cc0f (siblings). Cluster 88 also calls this fn.

---

### Cluster #145 `0x46a9d7` (3 members) — bounds-checked single-call forwarder (sister of cluster 100) [high] 

**What it does**: ~79 B, 32 insn, 1 direct (0x439b50 — same callee also used by cluster 108 orchestrator), prologue [push,mov,mov,cmp,jbe,cmp] — double-bounds-check then forward to 0x439b50. Called by 3 callers (incl. cluster-100 rep).

**Evidence**: 0x46a9d7 cmp=4 + jbe=1 + je=1 + lea=3 (two bound-tests then lea-indexed call); direct=0x439b50.

---

### Cluster #146 `0x46ba26` (3 members) — rep-movsd small-buffer copy + call to cluster-101 ctor-chain [high] 

**What it does**: ~55 B, 26 insn, 1 rep-movsd (fixed-count dword-block copy) + 1 direct call to 0x452b17 (cluster 101 = 5-call ctor chain) + leave/ret — copies a struct template then kicks the shared ctor-slice. 0 callers (indirect only).

**Evidence**: 0x46ba26 'rep movsd':1 + leave:1 + call:1→0x452b17 (cluster-101 rep); terminal ret.

---

### Cluster #147 `0x4710c6` (3 members) — GS-cookie-prolog large worker (39 direct, 4 indirect, 56 lea) [high] 

**What it does**: ~1.2 KB, 429 insn, 39 direct + 4 indirect; prologue [push,mov,call(0x46a73b),mov,xor,mov] — same cookie-prolog as clusters 99/103/148. 56 lea instructions = heavy local-ptr construction (struct-field addressing). Shares many callees with cluster 99/148 (0x46a73b, 0x44c6f4, 0x44daa3, 0x420ea0, 0x421020, 0x46a7da, 0x46a7a4, 0x44da78, 0x4729fe, 0x44cc82) = all three are related tree-walkers.

**Evidence**: 0x4710c6 lea=56 (highest in range); first callee 0x46a73b = cookie prolog; callee overlap with 0x471bbb (cluster 148) is near-total.

---

### Cluster #148 `0x471bbb` (3 members) — GS-cookie-prolog mid worker + 4× stosd zero-init (sibling of 147) [high] 

**What it does**: ~253 B, 91 insn, 10 direct + 2 indirect; same cookie prolog as cluster 147 and same 10-callee set (0x46a73b, 0x44c6f4, 0x44daa3, 0x420ea0, 0x421020, 0x46a7da, 0x46a7a4, 0x44da78, 0x4729fe, 0x44cc82) + 4 stosd instructions (zero-init a 16-byte local).

**Evidence**: 0x471bbb stosd=4 (rep-stosd or 4 discrete) = zero-init a 16-byte block; callees identical to cluster-147 rep (exact family match).

---

### Cluster #149 `0x44f8dd` (3 members) — tiny 2-indirect-call shared stub (19 callers) [high] 

**What it does**: ~24 B, 12 insn, 0 direct + 2 indirect; prologue [push,push,mov,mov,mov,mov] — load two fnptrs from passed-in struct, invoke both. 19 callers makes this the second-hottest leaf in the range (after cluster 105).

**Evidence**: 0x44f8dd callers=19, size=24, insn=12, indirect=2; adjacent sibling 0x44f8f5 (24 bytes later) — strip of 2 identical stubs.

---

### Cluster #150 `0x46fde0` (3 members) — self-recursive 4x-call + tail chain to 0x44c724 [high] 

**What it does**: ~94 B, 39 insn, 6 direct — calls 0x49a370 four times (same callee = per-child step), then self-recursively calls 0x46fde0 at 0x46fe1c, then 0x44c724 (shared tail). Classic tree-walker: visit 4 children via helper then recurse + cleanup.

**Evidence**: 0x46fde0 direct_calls_out: 0x49a370 at 0x46fde6/0x46fdee/0x46fdf6/0x46fdfe (4x same), 0x46fde0 at 0x46fe1c (self), 0x44c724 at 0x46fe30 (tail).

---


## Totals

- Total cluster findings: 630
- Verified CONFIRMED: 64
- Verified UNCERTAIN: 13
- Verified REFUTED: 27
- Not verified: 526
