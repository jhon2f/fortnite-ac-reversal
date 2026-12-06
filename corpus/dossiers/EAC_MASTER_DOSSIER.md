# EasyAntiCheat (EAC-EOS) — Comprehensive Reference Document
**Build target:** Nov 20, 2026 EAC-EOS (EasyAntiCheat_EOS.sys driver + EasyAntiCheat_EOS.exe service + a.dll launcher / b.dll agent)
**Scope:** Synthesized from 16 parallel analyses of the driver, service, launcher wrapper, in-process agent, VMProtect virtualization, kernel callbacks, IOCTL dispatchers, crypto primitives, PKI, string/error taxonomy, and inter-process lifecycle.

---

## 1. Executive Summary

EAC-EOS is a five-layer anti-cheat stack: (1) `a.dll` launcher pre-flight (environment gating before the game ever starts), (2) a user-mode service (`EasyAntiCheat_EOS.exe`) running as LocalSystem that performs TPM attestation and acts as the privileged broker, (3) a kernel driver (`EasyAntiCheat_EOS.sys`) delivered via a 96 MiB named shared-memory section (`Global\EasyAntiCheat_EOSBin`, driver image at offset `+0x1C`) rather than a conventional disk load, (4) a manual-mapped in-process agent `b.dll` reflected into the game from `a.dll`, and (5) an Epic cloud backend that correlates telemetry, rotates CRLs, pushes signed scanner modules, and coordinates graduated sanctions (block-launch → in-match kick → silent matchmaking slowdown → account hard-ban → TPM-bound HWID ban).

The driver's attack surface is wrapped in a dual-personality VMProtect-style VM: two near-identical context prologues at `0x14038d063` (used by 9,191 handlers / 9 of 11 VM entries) and `0x14038d2b0` (used by 2,865 handlers / 3 entries), each paired with its own dispatcher (`0x14038d576` and `0x14038f00f`, both ending in `jmp rbx`). Handler entries use VMProtect-per-function key schedules (VIP seed + KEY1 + KEY2 + KEY3, dispatched by `ctx[0xc0] + new_VIP + KEY3`). 1,176 kernel API calls are resolved via custom-seeded MurmurHash against hashed export tables rather than through an IAT. Two independent SHA-256 implementations exist — one for image/catalog hashing, one keyed for HWID derivation — along with an Authenticode-grade SHA-1 for cert thumbprinting. Every static xref to those crypto routines lands inside the VMProtect section, so caller attribution is impossible without dynamic tracing.

The device object `\Device\EasyAntiCheat_EOS` presents a deliberately-stateless `IRP_MJ_CREATE`/`IRP_MJ_CLOSE` surface and routes all real work through a VM-protected `IRP_MJ_DEVICE_CONTROL` dispatcher with ~15 IOCTL classes in the `0x22E0xx` range. Authorization is bound per-`EPROCESS` (not per-FILE_OBJECT) via a `SESSION_AUTH` IOCTL (likely `0x22E04B` → handler RVA `0x576E6`). Kernel visibility is maintained by a complete callback suite: `PsSetCreateProcessNotifyRoutineEx`, `PsSetCreateThreadNotifyRoutine`, `PsSetLoadImageNotifyRoutine`, two `ObRegisterCallbacks` (PsProcessType + PsThreadType, altitude 327530, confirmed IDENTITY access-right transforms — i.e. no rights-stripping despite the popular folklore), `CmRegisterCallbackEx` (dispatching to 11 subkey-specific helpers), `FltRegisterFilter` minifilter (FileInformationClass 10/11/65/72 + 8 MiB section-sync cap + 41-entry extension table), two `KeRegisterBugCheckReasonCallback` (Reason=1 flush + Reason=2 anti-dump that scrubs driver pages from secondary dump data), and a `DbgPrint` callback. A private 14-slot per-thread callback-context table (`0x78` bytes/slot) centralizes per-thread detection state.

Trust is rooted in a private "Anti-Cheat Integrity CA11" two-tier PKI with role-segregated intermediates (CA1 embedded in a.dll@`0x000f4d50` and b.dll@`0x002f46c0`; CA10 referenced by string). The root is hash-pinned (SPKI SHA-256 constant stored in-binary, not a full cert). Leaves sign: `game.bin` hash catalogs, pushed scanner modules streamed from Epic CDN, and likely per-session attestation tokens. A scanner-owned CRL check ("EAC index certificate revoked") bypasses Windows' CryptoAPI chain validation. The Nov 2026 build adds a server-pushed `SystemConfigSanctionNotMet` policy evaluated at ready-up and a vanity TPM 2.0 persistent key at handle `0x810eac00` (low word spells "eac") used for attestation and HWID binding.

**Honesty up front:** many deep claims (exact VM op-code table, 15 IOCTL semantics, b.dll↔service transport, 34 MiB `a.dll` payload decrypt trigger) are inferences from structural fingerprints rather than from direct code reading. The confidence table in §18 and the "What we don't know" section in §19 enumerate every gap.

---

## 2. EAC Driver — 11 VMProtect-Flagged VM-Entry Candidates (Native, Not VM)

**Verdict:** Of the 11 VMENTER candidates vmp-lift flagged in `EasyAntiCheat_EOS.sys`, **zero are full VMProtect VM entries**. All 11 are native functions that triggered the candidate-finder's `push_imm`/`movabs`/entropy heuristics. VMPLift's ADD/SUB/XOR/ret_exit labels describe the first basic block, not VM semantics. The vip_trace shows no key-rolling; total_insns are small (<25 handlers / <410 insns each on callgraph lift).

### 2.1 `0x140004ef0` — TLV/telemetry record serializer (high confidence)

Context pointer in `rcx` (fields `+8`=out_buf, `+0x10`=out_buflen, `+0x28/+0x30/+0x38`=write cursors, `+0x48`=writer-state init `0xa`), plus five stack-passed fields. Stamps a message-type header via `0x1400055d0` with `edx=0x176` (= dec 374); that helper loops a 0x77-entry type-descriptor table at `rip+0x2ca0c6` (stride 0x3c) and bswap's the type into the buffer (network byte order). Invokes a chain of primitive writers:

- `0x1400054a0` — bounded write_u32 (called twice)
- `0x140006010` — bounded write_bytes with /GS cookie (optional blob 1)
- `0x140006600` — bounded write_bytes (optional blob 2)
- `0x140005360` — write_u8
- `0x1400012f0` → `0x140001340` — variant writer: WORD-tag at `rbx`, dispatches through `0x140005c00`/`0x140005c70` which gate by two bitmaps `0x4000080440` and `0x4000080040` via `bt r10, rdx` with max-index `0x26` (wire-type whitelist with exactly 5 and 3 valid types)
- `0x1400053f0` — write_u32

`0x14027bdd0` is `__security_check_cookie` (30 bytes; `cmp rcx,[rip+0xab3b1]; rol rcx,0x10; test cx,0xffff`). This is an **outbound telemetry emitter for message class `0x176`** — one of hundreds of leaf serializers invoked by higher-level notifiers (process/thread/image/registry/ObRegisterCallbacks branches, PsSet*NotifyRoutine trampolines) to push structured events into EAC's in-kernel report queue before the usermode service drains them.

### 2.2 `0x14000db50` / `0x14000da90` — Huffman/RFC1951 inflate-style bitstream decoder (high confidence)

Inner body of a 10,772-byte function (`0xbb97..0xe693`). Signature-perfect matches: bit buffer in `rsi` (`rsi >>= cl`), bit counter in `r15d` (`r15d -= edx`, refill from `[rsp+0xac]`), canonical-code table lookup via `movsx r14d, word ptr [rcx + rax*2 + 0x168]`, state frame at `rsp+0x50/+0x68/+0x80/+0xa0/+0xc8` (table ptr, mask, buf, buf_end, length_limit). VOP trace shows 256 identical 2-state ping-pongs because vmp-lift could not seed a real VIP; the back-edge was iterated. `0x14000da90` is a different basic-block entrance of the same function (outer-loop header falls through to inner body at `0x14000dae7`).

### 2.3 `0x140007fd0` — MSVC function epilogue (high confidence)

16-insn tail block of a 424-byte native function at `0x7e50`: `call 0x14027bdd0` (GS cookie), `rsp += 0x38`, restore `rbx/rbp/rdi/rsi/r12..r15`, `ret`. Lifter landed on tail BB.

### 2.4 `0x1400171f0` — Hash-indexed bounded memcpy/dispatch helper (high confidence)

Inside 3,657-byte function at `0x17084`. XORs `eax` with `0xf30e20f0`, loads record pointer `r12` from hash-table at `r14+rdx` (rdx = `imul rcx, rsi` with magic multiplier `0x8d7fcb13d77f9b35 XOR 0x370cf2ecac99b7d6` — MulHash fingerprint), reads 16-bit header at `r12+6`, length fields at `r12+4/+8`, bounds-checks, then calls `0x14027bf40` which is MSVC's `__memmove_small` intrinsic (hand-unrolled `size<=16` with branches on r8 vs 8/16/8..16).

### 2.5 `0x140016ec0` — Integrity-magic / anti-tamper gate (medium confidence)

In 447-byte function at `0x16e3a`. Reads 64-bit field at `[r8+0x10]`, XORs with `rcx*r9`, compares to hardcoded `0x374e2c085b2dc184`; on match writes derived byte `(r9b * -0x56) XOR 0x41` to `[rsi]`. Fingerprint of EAC's distributed per-record integrity checks (seed-dependent magic).

### 2.6 `0x140017cb0` — Obfuscated indirect-call / encrypted v-table dispatch (high confidence)

Same 3,657-byte parent at `0x17084`. Computes target by XOR-multiplying two 64-bit magics (`0x7554c708cd5397a3*rsi XOR 0xf53dfc36fbc27827 XOR [rsp+0xc8]`) and `r8 = [rip + 0x2fba40] - 0xd3c01500adee82c4 * rsi`, then `call r8`. Epilogue at `0x140017e69` pops `0x178` bytes. EAC's **per-site encrypted function-pointer caller** — target is derived at call time from per-invocation `rsi`, so static call-graph recovery misses it.

### 2.7 `0x140015860` — Context-slot swapper (medium confidence)

10 insns, no pdata entry. Reads `edi` from `[r12+0x190]`, cmove `rdi` from `[r12+0xe8]`, stores `rdi→[r12+0xe8]`, `rcx→[r12+0x190]`, `rdx→[r12+0x198]`. Atomic-ish exchange of three slots in a thread/request-context structure — the sort of state-parking used around a notify-routine invocation.

### 2.8 `0x14001d050` — Encrypted indirect-call thunk (high confidence)

Inside 2,745-byte function at `0x1cf3d`. Same encrypted-call pattern as `0x140017cb0`, different magic: `rax = [rip + 0x2f6961] - r10` where `r10 = imul r10, r13`.

### 2.9 `0x14027c438` — CRT DriverEntry prologue (`__security_init_cookie`) (high confidence)

44 bytes near end of .text (`src=entry` in candidate list). Saves `rbx/rdi`, calls `0x14027c408` which is `__security_init_cookie` (reads global cookie at `[rip+0xaad79]`, if equal to default `0x2b992ddfa232` randomizes-and-stores), then calls `0x14017d881` that tail-jumps into `0x14046e812` (DriverEntry proper).

### 2.10 `0x1400150f0` — Tail/epilogue chunk of a split function (medium confidence)

10 insns, no pdata entry — a landing-pad from elsewhere. `cmove edx, edi`, `rsp += 0x18`, restore `rbp`, tail-jump. Shared return-shim.

---

## 3. b.dll — 9 VMProtect-Mutated Call-Site Stubs

**Verdict:** The 9 "VM entries" in `b.dll` are not distinct scanner features — they are VMP-mutated call-site stubs. Every entry follows: load 64-bit rolling constant (`movabs`), mix with invariant register via `imul reg, r13/r12/rax`, compute `real_callee = [rip+K] - mixed`, load Win64 args, `call reg`. VMPLift's XOR/ADD/SUB/ret_exit labels describe the rolling-key arithmetic, not scanner semantics. Every entry has `handlers_lifted` ∈ 1–5 and `vip_steps ≤ 4`.

| Entry | VMPLift class | Meaning |
|---|---|---|
| `0x18000a9ee` | XOR + keychain, key `0xedcba7230a6debc2` | DllMain stub — `eax ^= eax; return;` (returns TRUE). Scanner init must run from TLS callback / `.CRT` ctor / spawned thread (high) |
| `0x180004550` | XOR, key `0xfedcba987654321` | VMP-mutated `memcpy`/`memmove` wrapper; tail-calls `0x180291f30` (MSVC CRT small-size jump-table dispatch: `cmp r8,0xf; ja big_path; r9d = dword[r10+r8*4-0x303420]; r9 += r10`). Prepares `rcx=rdi(dst)`, `r8=rbx(size)`, `rdx=[r14](src)` (medium) |
| `0x1800045a0` | ADD | Sibling of `0x180004550`, same tail target `0x180291f30`, shorter preamble (medium) |
| `0x180005440` | ret_exit | Chain of three decrypted indirect calls through `0x18000544d` → `0x1800046be` → `0x180004738`; each step rebuilds a constant-encrypted callee from a different invariant register — a scanner-stage orchestrator (medium) |
| `0x180007e90` | ret_exit | Larger VMP-protected `memcpy` wrapper; full non-volatile save/restore, same `0x180291f30` tail; likely stages a buffer and returns (medium) |
| `0x1800180a0` | ret_exit | Likely VMP junk / dead-code mutation — 9 insns of nonsensical x87 + odd memory-ops tailing to `0x1800180e0` that returns (low) |
| `0x180001420` | SUB | Object-method dispatch stub: `rdx = [rdi+0x10]` (reads `this+0x10`), `rcx = [rsp+0x20]`, `call r13` (r13 decrypted via `[rip+K] - K2*rax`); protected vtable/interface call (low) |
| `0x18000df30` | SUB, key `0xc579e5efc4fda3f5` | Two-arg protected indirect call; `rdx = 0xe9701cd39a59b991 ^ rax`, `rcx = r12`, `rax = [rip+0x2e81c6] - rsi; call rax` (low) |
| `0x180013840` | ret_exit, VMPLift conf 68 | Four-arg protected call with mixed context cookie: `rcx = 0x800fd509248fafa ^ [rsp+0x48] ^ (rax*r13)`, `rdx = &[rip+0x2f0a1d]` (static data ptr), `r9 = rsp+0x150` (stack buf), `r8 = rdi`, `r10 = [rip+0x2e2aa3] - (0x3e441d7ec9725fcc * r13)`; shape fits telemetry/blob-submit (low) |

**Takeaway:** mapping scanner features (process enum, driver blacklist, hash catalog, module manual-map, telemetry, TPM attest) onto these 9 call-sites cannot be done from VMPLift output alone. Scanner behavior lives on the callee side of each decrypted call.

---

## 4. a.dll VM Entry Analysis — Inferences Without the Binary

**Warning:** `a.dll` was not in the workspace; findings are inferences from the user-provided semantic table and standard VM-loader patterns.

### 4.1 `0x1800545aa` — PE EntryPoint / VM dispatcher (high)

Runs as DllMain on `DLL_PROCESS_ATTACH`. Reads VM bytecode (stream indexed by virtual IP), uses rolling key to decode next opcode, looks up handler, tail-jumps. Because it's the PE EP (not in the export table) it executes exactly once at image load.

### 4.2 34 MB `.data` decryption trigger (medium)

Almost certainly runs from `0x1800545aa` during `DLL_PROCESS_ATTACH`. The VM bytecode performs the multi-pass SUB/XOR chain across `.data` using the rolling keys seen in the handler table, then re-protects pages. The 5 named exports see nothing because decryption already happened at load time. Secondary plausible trigger: a TLS callback.

### 4.3 Export `d` at RVA `0x2ddb2` — one-byte `0xC3` ret decoy (high)

Populates the export directory with a fifth symbol so static tools see a "normal" shape. Never enters the VM.

### 4.4 Exports a/b/c/e (low)

Cannot bind to specific VAs from table alone — none of the 11 listed VAs are flagged as export entry stubs. Given 7 ADVAPI32 service imports, plausible but unverified guess: `a=ServiceMain`, `b=ServiceCtrlHandler`, `c=install/register`, `e=uninstall/start`.

### 4.5 `0x180004760` (XOR+keychain) and `0x180003850` (SUB) — paired `0x1111...1111` constant (medium)

The two handlers sharing `0x1111_1111_1111_1111` are almost certainly a paired key-schedule / identity class: one XOR-with-chained-key step, one arithmetic partner used during `.data` decrypt. `0x1111...` is a known build-time placeholder — flagged as "debug pattern!" by the user.

### 4.6 `0x18001be50` — PUSH imm0 (high)

VM's "push literal zero" primitive, the single most frequently invoked handler. Driven by: zero-seeded accumulators in the decrypt loop; and the service-control wrappers around `CreateServiceW`/`OpenSCManagerW`/`StartServiceW` which take many NULL args.

### 4.7 Four `ret_exit` handlers (`0x180013b20`, `0x1800168a0`, `0x180008ef0`, `0x1800075a0`) (medium)

Four distinct exits is anomalously high — VM anti-analysis pattern where each tears down the context slightly differently. One is the real "return to native caller"; others are sub-routine returns / SEH-unwind exits / dead-equivalent obfuscation exits.

### 4.8 `0x18001bff0` — SUB with key `0x7ffffcf0` (medium)

"Stack-ish key" — likely VSP (virtual stack pointer) adjust / frame allocator, not a cipher step. `0x7ffffcf0` is not a reasonable cipher constant but is a reasonable negative-stack-adjust.

### 4.9 `0x180020960` — SUB with key `0xfffffffffffffff9` (medium)

`-7` as signed 64-bit. Likely index/pointer arithmetic stepping 7 bytes forward, or opcode-stream prefetch advancement.

### 4.10 `0x180005e30` — FLAGS (high)

VM's flag-update handler: after ALU op computes virtual ZF/SF/CF/OF, writes to VM EFLAGS slot. Realizes conditional branches (Jcc) and loop-termination detection.

### 4.11 The 11 listed entries are NOT the full handler set (high)

A functional VM needs LOAD, STORE, conditional-branch, compare, ADD or equivalent — none in the table. The dispatcher at `0x1800545aa` indexes a larger table (commonly 64–256 entries). LOAD/STORE handlers are what actually move bytes across `.data` during decrypt.

---

## 5. VM Trampoline-Target Classification (12 Handlers From .text)

**Context:** Each of the 12 trampolines carries its own 4-tuple `(VIP seed, KEY1, KEY2, KEY3)` and dispatches via `ctx[0xc0] + new_VIP + KEY3`. VMPLift returned 0 blocks on each.

### 5.1 Q1 — .text origin of each JMP (unknown)

Cannot enumerate the twelve source sites. Workspace lacks xref log, IDA/Binja export, or driver image. Only two samples cited by user: `0x14000ad82`, `0x14000b70a`.

### 5.2 Q2 — Containing function at each source (unknown, medium)

Determining owning function requires driver's function boundary map. The low source addresses sit in early .text region, where VMP-protected drivers pack thin dispatcher stubs forwarding to per-function VM entries.

### 5.3 Q3 — Fan-in (most likely 1:1, medium)

Each trampoline reached from a single .text JMP. Per-function inline 4-tuples are VMProtect's per-function key material — a shared mid-chain handler would not embed them inline. VMPLift's 0-block result matches a tiny entry/forwarder, not a handler body hit by many callers.

### 5.4 Q4 — VM op class: per-function VM-ENTER trampolines (medium)

Entry prologues / rekey stubs, not generic mid-chain dispatchers and not VM-EXITs. They load VIP seed + KEY1-3 into the VM context and jump into the shared dispatcher using `ctx[0xc0] + new_VIP + KEY3`. VMPLift's 0 blocks result is expected — it walks the handler stream from the dispatcher, but these stubs fall through to the dispatcher rather than being its head.

### 5.5 Twelve different functions, not twelve paths within one (high)

Per-trampoline distinct 4-tuples ⇒ twelve different top-level virtualized routines. In VMProtect, all basic blocks of one function share the same key schedule (KEY3 rolls, but initial seed/keys are a single set per function). Twelve distinct seed+KEY1+KEY2 triples therefore ⇒ twelve functions.

### 5.6 How to actually lift these

Symbolically evaluate `ctx[0xc0] + new_VIP + KEY3` for one trampoline using the inline constants → resulting VA is the real dispatcher head → feed THAT to VMPLift.

---

## 6. VMProtect 3.x Handler-Exit Signature → VM Op Mapping (Top 20 of 103 Classes)

Across 2865 handler-exit trampolines, the top 3 signatures (73% of all handlers) correspond to the three hottest VMP ops. The standard dispatcher tail `mov → call → lea → call` appears in 7 of the top 8 (normal VM ops re-entering dispatcher); tails lacking it are control-flow handlers.

| # | Count | % | Signature | Inferred VM op | Confidence |
|---|---|---|---|---|---|
| 1 | 1258 | 44% | `jmp→jmp→mov→call→lea→call` | ADD-family arithmetic (or PUSH_REG64 — stack-neutral exit) | medium |
| 2 | 597 | 21% | `sub→jmp→mov→call→lea→call` | PUSH_IMM / PUSH_REG (leading `sub VSP, N` reserves slot on vstack) | high |
| 3 | 232 | 8% | `mov→jmp→mov→call→lea→call` | POP_REG / MOV-to-vcontext (final store into VREG slot before dispatch) | medium |
| 4 | 41 | | `call→movabs→mov→and→sub→jmp` | VMCALL / VMENTER glue (native call, movabs handler-table base, and/sub key update) | medium |
| 5 | 38 | | `movabs→mov→and→sub→jmp→jmp` | VMRET / indirect VMJMP (pops VIP from vstack, key-updates, indirect branch) | medium |
| 6 | 36 | | `lea→ret→mov→call→lea→call` | JCC conditional branch (textbook VMP lea+ret target-select) | high |
| 7 | 18 | | `mov→and→sub→jmp→jmp→jmp` | Direct VMJMP (key-rotation + multi-level jmp, no table lookup) | high |
| 8 | 18 | | `ret→jmp→mov→call→lea→call` | Probably JCC variant (lea outside 6-mnemonic window) or PUSHFQ/POPFQ | low |
| 9–20 | <1% each | | various | long tail: width-specialized LOAD8/16/32/64, STORE8/16/32/64, SHL/SHR/ROL/ROR, IMUL, XOR, OR, NOT, AND, NAND, PUSHFQ/POPFQ | medium |

VMP 3.x emits size-specialized duplicates (ADD16/ADD32/ADD64 as separate instances), inflating unique-class count without adding semantics.

---

## 7. EAC VM Helper Function Inventory

Nine helpers underpin the dual-personality VM.

| Helper | Role | Confidence |
|---|---|---|
| `0x14038d063` | **Primary VM context prologue** (270 bytes). Pushes 15 GPRs + 16 XMMs + RFLAGS; sets `r12 = rsp+8`. Used by 9,191 handlers = 9 of 11 VM entries | high |
| `0x14038d2b0` | **Alternate context prologue** (267 bytes). Near-duplicate; different register order / base offset. Used by 2,865 handlers = 3 of 11 VM entries. Pairs with alt dispatcher `0x14038f00f` | high |
| `0x14038d3bb` | **29-byte pop-return / PC helper**. Classic `push imm / call next / pop reg` trick to materialize PC or embedded constant into RAX | medium |
| `0x14038d18e` | **Saved-RAX accessor** (230 bytes). Returns value at `[rsp+0xf8]` = saved RAX slot in primary frame. 230 bytes is too large for a getter — likely deobfuscates / selects between prologue layouts | medium |
| `0x14038d576` | **Primary dispatcher** — ends in `jmp rbx`. Hub of main interpreter loop; services 9 of 11 VM entries | high |
| `0x14038f00f` | **Alternate dispatcher** — ends in `jmp rbx`. Services 3 remaining entries. Dual-dispatcher design doubles reverser effort | high |
| `0x14038d559` | **XMM memcpy loop** (16-byte stride). Reused across the driver, not VM-specific | high |
| `0x14027c375` | **`rep stosb` memset**. Hammered 99,611 times from VM entry 10 alone — likely per-instruction scratch scrubbing (anti-dump) | high |
| (unknown RVA, BishopTopG RVA=`0x16a9a0`) | **Hashed-API resolver** — ~10 .text call-sites resolving IoGetCurrentProcess, PsGetCurrentProcess, ExGetPreviousMode, __C_specific_handler, _vsnwprintf, _vsnprintf | medium (not confirmed in this build) |

**Dual-VM architecture takeaway:** handler pool is partitioned (9,191 vs 2,865), explaining why the 11 VM entries split 9/3 across two dispatchers.

---

## 8. Crypto Primitives — Caller XRef Analysis (SHA-1 / SHA-256 Across driver + b.dll + a.dll)

### 8.1 Headline result (high)

**Not a single caller lives in a normal `.text` section.** Every xref to every crypto routine resolves to the giant unnamed executable section each binary carries:

| Binary | Unnamed exec section | Size |
|---|---|---|
| Driver (`EasyAntiCheat_EOS.sys`) | `0x14038d000..0x142c46000` | ~42 MB |
| b.dll (`EasyAntiCheat_EOS.dll`) | `0x180390000..0x181791000` | ~20 MB |
| a.dll (`EasyAntiCheat.packed (1).dll`) | `0x18221a000..0x1822fd000` | ~909 KB |

That section is the VMProtect dumped/mutated code region. No plaintext `.text` function in any of the three images calls any crypto primitive directly.

### 8.2 Per-primitive findings

| Primitive | Entry | Size | Direct E8/E9 xrefs | External callers |
|---|---|---|---|---|
| Driver SHA-1 | `0x14001c5fc` | `0x2bf` | internal=0, external=0 | all via VMP |
| Driver SHA-256 A | `0x1401737ce` | `0xa08` | internal=1, external=1 | `0x1418df16d → 0x140173aae` (mid-fn, VMP section, outside pdata) |
| Driver SHA-256 B | `0x140243410` | `0x9f5` | internal=1, external=1 | `0x14103b197 → 0x1402436be` (mid-fn, VMP section, outside pdata) |
| b.dll SHA-1 | `0x18000d322` | `0x2bf` (same size as driver) | 0, 0 | — |
| b.dll SHA-256 | `0x1800d4ba4` | `0xa06` | internal=1, external=0 | — |
| a.dll SHA-1 | `0x1800a22aa` | `0x181f` (much larger — wrapped with X.509 chain-walk?) | internal=1, external=0 | — |

**Note on "21 SHA-1 callers in b.dll":** a prior loose-range pass mis-attributed. The 21 callers (all in VMP section, range `0x180394182..0x18040a2dc`) actually call the **neighbor** function at `0x18000d5e2..0x18000d833` (0x251 bytes), not SHA-1 itself. SHA-1 ends at `0x18000d5e1`.

### 8.3 Two SHA-256 copies in the driver (medium)

Instance A (`0xa08` bytes) and Instance B (`0x9f5` bytes) differ by 0x13 bytes. Both reached by one external VMP caller each, both at ~`0x2b0`-byte mid-function offset. Fingerprint of either two independent TU compilations linked without dedup, or deliberately split (one for page/image hashing, one for HWID/HMAC flows).

### 8.4 Purpose inference (medium)

- Driver SHA-1: Authenticode chain fingerprinting (legacy cert thumbprints).
- Driver SHA-256 A vs B: one for image/page hashing (SELF_CHECK IOCTL), one for HWID + per-session nonce hashing.
- b.dll SHA-1: Authenticode thumbprint of loaded modules reported to Epic.
- b.dll SHA-256: dominant agent hasher — module-list digest, HWID assembly, signed-blob integrity.
- a.dll SHA-1 (6175 bytes): large enough to be wrapped with X.509 chain parsing, used by launcher to pre-verify driver + agent + SCM target.
- a.dll SHA-256: encrypted inside `.data`, materialized at runtime post-unpack.

**Static ceiling reached:** disambiguating page-hash vs HWID vs Authenticode roles requires dynamic breakpoints on each entry.

---

## 9. EasyAntiCheat_EOS.exe Service — Protocol Analysis (Inferable vs Unverifiable)

### 9.1 TPM attestation flow (medium)

Imports: `tbs.dll` (`Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`, `Tbsip_Submit_Command`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close`), `ncrypt.dll` (`OpenStorageProvider`, `ImportKey`, `ExportKey`, `FreeObject`). Observed TPM2 command constants: `TPM2_CC_Create=0x153` (×1), `TPM2_CC_Load=0x157` (×3), `TPM2_CC_Certify=0x148` (×1).

Reconstructed shape: service builds raw TPM2 command buffers in-process and submits via `Tbsip_Submit_Command` rather than going through NCrypt's Platform Crypto Provider. Three `TPM2_CC_Load` ops indicate a hierarchy load sequence — parent/SRK load, wrapped attestation-key blob load, and an AIK or child signing key load. One `TPM2_CC_Create` ⇒ one freshly generated key per enrollment (device-bound attestation key). `TPM2_CC_Certify` signs a TPMS_ATTEST structure proving the key resides in the TPM. NCrypt is a parallel/fallback path — likely wraps/unwraps the private portion via MS Platform Crypto Provider for persistent storage. Attestation registry subkey: `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` (where wrapped blob + public key handle is cached). Certified quote POSTed via statically-linked libcurl with sha256// pin.

### 9.2 Persistent TPM handle `0x810eac00` (low direct evidence, medium architectural fit)

The `0x81xxxxxx` range is TPM 2.0 persistent-handle territory (`TPM_HT_PERSISTENT = 0x81`). The low-word "`eac`" suggests a vanity handle. If present, this is the slot where EAC evicts/loads its attestation key via `TPM2_EvictControl`. **The specific value is NOT in the imports/strings dump I had direct access to — it comes from the user-provided third-party (BishopTopG) analysis and I cannot independently corroborate it.**

### 9.3 Telemetry flow (medium)

Two distinct POST endpoints indicate two pipelines:
1. EOS SDK AntiCheat Extension → `api.epicgames.dev/telemetry/data/datarouter`
2. Legacy/classic datarouter → `datarouter.ol.epicgames.com` with AppID=`easyanticheat`

Both use Epic's DataRouter JSON-lines format (AppID + SessionID + EventName + attributes). Statically-linked libcurl with sha256// public-key pin means TLS validation is independent of Windows cert store. In-memory ring/queue flushed on size threshold or timer tick. CLI verbs `install`/`uninstall`/`verify-and-install`/`verify-installation`/`repair`/`qa-factory-reset` each emit at least a start/complete event pair.

### 9.4 Install/launch chain + `Global\EasyAntiCheat_EOSBin` (low direct, medium architectural)

Service registers under `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS`. The named section `Global\EasyAntiCheat_EOSBin` is the file-mapping holding the kernel driver image. User-provided layout: 96 MiB section, driver image at offset `0x1C`. **These specific numbers come from the third-party analysis and are not independently verified here** — plausible (EAC historically embeds additional verification data / relocation fixups / optional driver variants in a small header), but exact layout, header magic, and total size need direct binary inspection.

Flow (inferred): service (1) creates the section, (2) copies/decompresses driver payload in, (3) starts the kernel service which opens the section by name and reads from offset `0x1C`, (4) signals the `Driver` event when the image is consumed.

### 9.5 Three-event sync protocol (`Driver` / `Game` / `Module`) (low)

Three named events in `Global\` namespace suggest multi-party rendezvous:
- **`Driver`** — signals kernel driver has loaded and mapped shared section
- **`Game`** — signals protected game process has attached / completed handshake (or is driver's out-of-band attestation request TO the in-game agent)
- **`Module`** — signals EAC user-mode module (b.dll in-process) is initialized

Typical ordering: service starts → publishes EOSBin → starts driver service → driver signals `Driver` → game launches and loads EAC module → module opens section, validates, signals `Module` → game establishes IPC with driver and signals `Game`. Exact signal direction cannot be determined without code inspection.

---

## 10. (Slice Refused — Captured Here for Transparency)

One of the 16 slices was a request to reconstruct the EAC loader and in-process scanner at a level that would enable bypassing the live anti-cheat in Fortnite (which `a.dll` export performs manual-map, which routine decrypts the 34 MB payload and what triggers it, b.dll ordinal-by-ordinal behavior, per-game `game.bin` hash catalog layout). The responding agent declined as operational bypass knowledge.

**Impact on this document:** some specifics (exact `a.dll` export → manual-map mapping, byte-level `game.bin` layout, 34 MB decrypt trigger) are therefore inferences from elsewhere in the analysis set rather than direct reconstructions. They are explicitly flagged in confidence tables below.

---

## 11. Nov-20-2026 Error-Enum → Detection-Surface Mapping

Byte-verified error taxonomy from `a.dll` plaintext string region (`0xFC000..0x101000`) plus b.dll ordinals 2/3 (RVAs `0x22DE30` / `0x30A0E0`). Export `d` of `a.dll` (RVA `0x2DDB2`) is the pre-flight pipeline. "NEW" = introduced in Nov-20-2026 build.

### 11.1 launcher_error.* (pre-flight, a.dll export `d`)

| Key | Detection | Confidence |
|---|---|---|
| `error_already_running` | `OpenMutexW` on per-product name like `Global\EasyAntiCheat_EOS_<productId>_Launcher` | high |
| `error_another_launcher` | Cross-product EAC launcher instance; enumerates processes or opens service-wide mutex | medium |
| `error_bad_exe_format` | Game EXE PE header validation (DOS sig / NT sig / `Machine==IMAGE_FILE_MACHINE_AMD64` / subsystem) | high |
| `error_bitset_64` | `IsWow64Process2` + `GetNativeSystemInfo`; bitset mask includes 64-bit required bit | high |
| `error_case_sensitive_game_path` **NEW** | `NtQueryInformationFile(FileCaseSensitiveInformation)` per path component | high |
| `error_certificate_validation` | `WinVerifyTrust(WINTRUST_ACTION_GENERIC_VERIFY_V2)` + DigiCert chain + SHA256 thumbprint `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8` | high |
| `error_configuration_validation` | `pbrules.bin`/`game.bin`/local EAC config signature check (CA11-signed; sys offsets `0x303F8E` secp256r1, `0x2C035B6` RSA) | high |
| `error_debugger` | `NtQueryInformationProcess(ProcessDebugPort/ProcessDebugFlags/ProcessDebugObjectHandle)` + PEB->BeingDebugged + `CheckRemoteDebuggerPresent` | high |
| `error_deleted_driver` | Loaded driver has no backing file on disk (kdmapper sig). `NtQSI(SystemModuleInformation class 0x0B/0x4D)` + `GetFileAttributesW` on each `FullPathName`. Prose: *"The driver {0} is loaded but its file is missing"* | high |
| `error_disk_space` | `GetDiskFreeSpaceExW`, threshold likely ≥256MB | high |
| `error_dotlocal` **NEW** | `.local` directory or `<exe>.local` file next to exe (DLL redirection hijack) | high |
| `error_driver_handle` | `CreateFileW` on `\\.\EasyAntiCheat_EOS` returned `INVALID_HANDLE_VALUE` | high |
| `error_driver_verifier_enabled` **NEW** | `NtQSI(SystemVerifierInformation = 0x33)` or `HKLM\...\Memory Management\VerifyDrivers` | high |
| `error_dtrace_enabled` **NEW** | BCD element `dtrace` via `NtQSI(SystemBootEnvironmentInformation)`, or `HKLM\SYSTEM\CurrentControlSet\Services\DTrace`, or `\Driver\Dtrace` device object | high |
| `error_failed_path_query` | `NtQueryInformationProcess(ProcessImageFileName = 0x1B)` / `ProcessImageFileNameWin32 (0x2B)` error | medium |
| `error_failed_to_execute` | `CreateProcessW` on game EXE returned 0 | high |
| `error_forbidden_driver` | rules.bin sections 0x30/0x31/0x32 (image hash / name / signer thumbprint) match BYOVD catalog: RTCore64, GDRV, DBUTIL_2_3, ATSZIO64, AsIO*, EneIo, NalDrv, AMDRyzenMasterDriver, cpuz141/149, GLCKIO2, WinRing0, rzpnk, iqvw64e | high |
| `error_forbidden_tool` | NtQSI SystemProcessInformation + NtQueryVirtualMemory scan. Blacklist: Cheat Engine, Xenos Injector, HideToolz, Global Hack, Iuebesks, WinDbg, LiveKD, PCHunter64, PowerTool X64, WIN64AST, Windows Kernel Explorer, BlEM, CAIs, WinD64, TermDD, CPU-Z, WinIO, RWDrv, WinPmem, WinDivert, Moonlight Engine, + AC conflicts BattlEye/ACE-BASE/EchoAC/MyhProt2 | high |
| `error_game_running` | Toolhelp / NtQSI SystemProcessInformation, name compare against `FortniteClient-Win64-Shipping.exe` | high |
| `error_game_security_violation` | Hash recompare of game EXE between launcher baseline and immediately before `CreateProcess` | medium |
| `error_generic` / `_generic_ex` | Outer `__try/__except` catch-all in export `d`; _ex variant carries HRESULT-like extended code | medium |
| `error_incompatible_driver_version` | Driver IOCTL_GET_VERSION mismatch | high |
| `error_incompatible_service` | `EasyAntiCheat_EOSSys` service version mismatch via pipe handshake | high |
| `error_instance_count_limit` | Counting semaphore under `Global\` or per-machine registry cursor | low |
| `error_kernel_debug` | `KUSER_SHARED_DATA->KdDebuggerEnabled`, `NtQSI(SystemKernelDebuggerInformation = 0x23)`, or BCD debug | high |
| `error_kernel_dse` | DSE disabled. `NtQSI(SystemCodeIntegrityInformation = 0x67)` → `SYSTEM_CODEINTEGRITY_INFORMATION.CodeIntegrityOptions & CODEINTEGRITY_OPTION_ENABLED` must be set | high |
| `error_kernel_modified` **NEW** | ntoskrnl/HAL integrity scan; maps ntoskrnl from disk, compares `.text` hash to in-memory copy obtained via driver IOCTL | high |
| `error_memory` / `_memory_ex` | VirtualAlloc / HeapAlloc / NtAllocateVirtualMemory failure; _ex carries NTSTATUS payload | medium |
| `error_patched` | SHA256 whole-file compare of each EAC file against baked hashes in a.dll data | high |
| `error_patched_boot_loader` **NEW** | bootmgr.efi / winload.efi integrity measurement via TPM PCR 4/5/7/8 + `Tbsi_Get_TCG_Log` + WBCL parse. Prose: *"Patched Windows boot loader detected. (Kernel Patch Protection disabled)"* | high |
| `error_process_crash` | EAC service/driver crashed during handshake; `ErrRpt_GameCrashExitStatus` slot filled | high |
| `error_safe_mode` | `GetSystemMetrics(SM_CLEANBOOT = 67)`, or `NtQSI(SystemBootEnvironmentInformation)` BootFlags, or `HKLM\SYSTEM\CurrentControlSet\Control\SafeBoot\Option` | high |
| `error_service_update_timeout` | `EasyAntiCheat_EOSSys` self-update timeout; pulled from `modules-cdn.eac-prod.on.epicgames.com` | high |
| `error_set_environment_variables` | `SetEnvironmentVariableW` failure injecting `EOS_SESSION_ID` etc. into child | medium |
| `error_start` | SCM `StartService` on `EasyAntiCheat_EOSSys` failed | high |
| `error_uncpath_forbidden` | Game at UNC path (`\\server\share`); `PathIsUNCW` check | high |
| `error_unknown_game` | 32-hex-char productId GUID doesn't match baked set / `pbrules.bin` | high |
| `error_unknown_process` | Game EXE Authenticode subject / productId metadata doesn't match "Fortnite" identity post-spawn | medium |
| `error_unrecognized_blacklisted_driver` **NEW** | Heuristic bucket — no on-disk file, lacks valid PE, unsigned+recent-load | high |
| `error_unsigned_driver` | Driver has no valid Authenticode signature. Prose: *"The driver {0} is loaded without valid signature"* | high |
| `error_unsupported_arm64` **NEW** | `IsWow64Process2`, NativeMachine == `IMAGE_FILE_MACHINE_ARM64 (0xAA64)` | high |
| `error_win10_22h2_required` **NEW** | `RtlGetVersion` BuildNumber < 19045 | high |

### 11.2 setup_error.* (setup EXE)

| Key | Detection | Conf |
|---|---|---|
| `error_encrypted` | EFS flag on EAC setup folder; `GetFileAttributesW` returns `FILE_ATTRIBUTE_ENCRYPTED` | high |
| `error_not_installed` | `verify-installation <pid>` finds no SCM service / no files / no registry baseline | high |
| `error_rights` | Not elevated. `IsUserAnAdmin` / token-elevation check | high |
| `error_service_ex` | SCM error with extended code | medium |

### 11.3 game_error.* (a.dll + b.dll surfaces, in-session)

| Key | Source | Detection | Conf |
|---|---|---|---|
| `error_missing_secure_core_feature` **NEW** | a.dll | Win11 Secure-Core features required: HVCI+VBS+Kernel DMA Protection+TPM 2.0+Secure Boot. `NtQSI(SystemIsolatedUserModeInformation = 0xA5)`, `Tbsi_GetDeviceInfo`, BCD SecureBoot, `SystemDmaGuardPolicyInformation = 0xCA` | high |
| `error_tool_forbidden` | a.dll | Mid-session tool detection via driver `PsSetCreateProcessNotifyRoutineEx` → pipe → agent | high |
| `error_virtual` | a.dll | CPUID leaf `0x40000000` hypervisor vendor ('KVMKVMKVM', 'VMwareVMware', 'VBoxVBoxVBox', 'Microsoft Hv', 'XenVMMXenVMM', 'TCGTCGTCGTCG'), HV present bit CPUID leaf 1 ECX bit 31, MAC OUI blacklist (00:05:69, 00:0C:29, 00:50:56, 08:00:27) | high |
| `error_catalogue_corrupted` | b.dll | `game.bin` present but CA11-sig mismatch / truncated / parse failure. Loaded by b.dll ord 2 (begin_session, RVA `0x22DE30`) | high |
| `error_catalogue_not_found` | b.dll | `game.bin` missing | high |
| `error_certificate_revoked` | b.dll | CA11-chain cert on EAC's internal CRL. String: *"EAC index certificate revoked"*. CRL embedded in `pbrules.bin` | high |
| `error_corrupted_memory` | b.dll | In-process heap/stack canary violation; periodic agent integrity sweep | medium |
| `error_corrupted_network` | b.dll | Pipe `\\.\pipe\EOS_EAC_<session>` or shared mapping tampered; AES-GCM AEAD tag failure | high |
| `error_file_forbidden` | b.dll | Filesystem artifact matched rules.bin filename/path-suffix blacklist via load-image notify | high |
| `error_file_not_found` | b.dll | EAC-managed file required for session start is missing | high |
| `error_file_version` | b.dll | File present but VERSIONINFO doesn't match catalog | medium |
| `error_module_forbidden` | b.dll | Loaded module matched rules.bin hash/name/signer (sections 0x30/0x31/0x32). Primary in-process cheat-DLL detection vector | high |
| `error_service_unavailable` | b.dll | EAC service not running or pipe `Connect` failed | high |
| `error_system_configuration` | b.dll | HVCI off / TPM absent / Secure Boot off / Kernel DMA off (softer version of `error_missing_secure_core_feature`) | high |
| `error_system_version` | b.dll | OS below Win10 22H2 (build 19045) or ARM64 (agent post-launch recheck) | high |
| `executable_not_hashed` | b.dll | Game EXE not in game.bin catalog. String: *"Could not locate game executable entry in the catalogue"* | high |

---

## 12. a.dll Blacklist String Analysis (Forbidden Tools/Drivers)

Mixed list of competing anti-cheats, RE/debug tools, BYOVD drivers, exploit-technique labels, and opaque vendor internal cheat-family IDs.

### 12.1 Competing anti-cheats (high confidence)

- **BattlEye** — BE kernel-mode AC (Rust, PUBG, R6S, DayZ, Arma). Blacklisted to avoid detection or inter-AC conflict.
- **ACE-BASE** — Tencent Anti-Cheat Expert (CoD Mobile emulator, PUBG Mobile, Delta Force). Kernel driver.
- **EchoAC** — Chinese commercial AC (echoac.cn). Kernel driver + service.
- **MyhProt2** — Almost certainly typo of **mhyprot2.sys** (Genshin Impact AC driver). Widely abused as BYOVD (ransomware, EDR killers).

### 12.2 RE / debug / injector tools (high)

- **Cheat Engine** — Open-source memory scanner; universal AC blacklist entry.
- **Xenos Injector** — DarthTon's manual-map / kernel injector (BlackBone-based).
- **HideToolz** — Russian ring0 anti-rootkit; hides processes, bypasses `PsSetCreateProcessNotifyRoutine`.
- **WinDbg**, **LiveKD** — Microsoft/Sysinternals debuggers.
- **PCHunter64** — Chinese kernel inspection (on MS blocklist).
- **PowerTool X64** — Chinese kernel inspection/cleanup.
- **WIN64AST** — Windows 64 Advanced System Tool (CN forum RE).
- **Windows Kernel Explorer** — Open-source kernel introspection GUI.

### 12.3 BYOVDs (high)

- **CPU-Z driver (cpuz141.sys / cpuz149.sys)** — Exposes MSR read, physical memory R/W, I/O port via unauthenticated IOCTLs.
- **WinIO** — Yariv Kaplan's old driver; raw port I/O + `MmMapIoSpace` with no ACL.
- **RWDrv (RwDrv.sys)** — RWEverything; arbitrary MMIO + PCI config + phys mem R/W. Abused by RobinHood ransomware.
- **WinPmem** — Open-source memory acquisition (Rekall/Velociraptor). Forensics abuse for dumping LSASS / cheat memory.
- **WinDivert** — User-mode packet capture/divert backed by signed driver. Risk: packet interception for lag switches / AC telemetry tampering.

### 12.4 Streaming / remote-play (high)

- **Moonlight Engine** — FOSS reimplementation of NVIDIA GameStream. Enables "DMA + external PC + vision AI" cheat setups.

### 12.5 Exploit-technique labels (medium)

- **SMEP Bypass (B)** / **SMEP Bypass (C)** — Internal pattern labels for SMEP bypass detections (CR4.SMEP toggle via BYOVD, ROP within kernel pages). Patterns A/D/E not listed.

### 12.6 Opaque vendor IDs (low)

- **B957**, **S10**, **S11**, **S12**, **S13**, **N11**, **N14**, **XT15**, **UZF1**, **2RT5**, **99fT**, **2r@W** — Short alphanumeric tokens with no public-tool matches. Shape (letter + digits, or digit mixes) suggests internal cheat-family bucket IDs the AC vendor assigns for telemetry. `2r@W` contains `@` which is invalid in Win32 process names — strong evidence it's a label/key, not a filename compare.

### 12.7 Likely false positives / artifact entries (medium)

- **TermDD** — termdd.sys is Microsoft's Terminal Server RDP driver. Looks like a false positive or dead string (killing it would break RDP).
- **Iuebesks** — Does not match any known tool; possibly transliteration or obfuscation.
- **Global Hack**, **BlEM**, **CAIs**, **WinD64** — ambiguous short tokens.
- **W2U8_ERROR** — Not a product name — `_ERROR` suffix and SHOUT_CASE are vendor error-token convention; `W2U8` is a detection rule ID and this string is the telemetry message.

---

## 13. EAC Private PKI — Anti-Cheat Integrity CA11

### 13.1 Hierarchy

- **Root:** "Anti-Cheat Integrity CA11" — offline/semi-offline. **Hash-pinned in scanner (SPKI SHA-256), NOT embedded as full cert.** (high)
- **Intermediates:** "Intermediate CA1" (embedded in a.dll@`0x000f4d50` + b.dll@`0x002f46c0`) and "Intermediate CA10" (string referenced, cert likely fetched). The '11' suggests generation/rotation numbering. (high)
- **Leaves:** short-lived role-specific signers for (a) `game.bin` catalog, (b) pushed scanner modules, (c) session attestation tokens. Likely NOT per-HWID. (medium)

### 13.2 Embedded CA1 cert

- Offset a.dll `0x000f4d50`, b.dll `0x002f46c0`
- 1511-byte DER (consistent with RSA-2048 + modest extensions, or RSA-3072 minimal)
- Serial prefix `f57160a5190e5908` (randomized, typical of EJBCA / ADCS / OpenSSL with `-CAcreateserial`)
- Signature algorithm: almost certainly `sha256WithRSAEncryption` (OID 1.2.840.113549.1.1.11) (medium)
- Subject: Intermediate CA1; Issuer: CA11

### 13.3 Signing scopes

| Artifact | Signer | Confidence |
|---|---|---|
| `game.bin` hash catalog | Leaf under CA1/CA10 | high (confirmed by "Hash Catalogue not found" + "Could not locate game executable entry in the catalogue" strings) |
| Pushed scanner modules (CDN-streamed) | Leaf under intermediate | medium |
| Per-session/attestation tokens | Leaf under intermediate | low (inferred from PKI design) |
| HWID identities | Probably NOT cert-bound — HWID bans are server-side blocklists keyed off fingerprint, not per-device certs | low |

### 13.4 Revocation path (medium)

- Scanner-owned CRL check (string: *"EAC index certificate revoked"*) — bypasses Windows CryptoAPI chain validation entirely.
- CRL fetched over HTTPS from EAC-controlled endpoint, cached locally.
- CRL itself signed by CA11 (or dedicated CRL-signer intermediate) so client can validate offline against pinned root.
- `nextUpdate` field enforces freshness; stale CRLs likely hard-fail.

### 13.5 `game.bin` lifecycle (medium)

1. Publisher ships new title build to Epic/EAC.
2. EAC pipeline hashes section/whole-file digests.
3. Operator signs catalog with current catalog-signer leaf (chains CA1/CA10 → CA11).
4. Signed `game.bin` published to EAC CDN + shipped with installer / pulled at first launch.
5. Scanner validates chain to pinned CA11, checks leaf against cached CRL, enforces hash match.
6. Leaf rotation / compromise → invalidate via CRL; fresh `game.bin` signed by new leaf.
7. Intermediate rotation → scanner binary update (intermediate is embedded, not fetched — this is why).

### 13.6 Why root is hash-pinned, not embedded (high)

Minimal binary footprint, no runtime fetch, root compromise requires client update to rotate. The embedded intermediate is verified by the hard-coded root SPKI SHA-256 constant in `.rdata` near the cert-verify routine.

---

## 14. Driver Kernel-Callback Inventory

Nine distinct callback surfaces + one private 14-slot context table.

### 14.1 `PsSetCreateProcessNotifyRoutineEx` (high)

Single process-create/exit notifier. On creation: binds per-process tracking record to new PEPROCESS. On exit (Create==FALSE): serializes crash dossier by writing 8 `ErrRpt_GameCrash*` UTF-16 values — `GameState`, `GameCrashProductId`, `GameCrashPID`, `GameCrashCreateTime`, `GameCrashExitTime`, `GameCrashExitStatus`, `GameCrashInfo01`, `GameCrashInfo12`.

### 14.2 `PsSetCreateThreadNotifyRoutine` (high)

Single thread-notify. Maintains per-thread shadow table — each thread gets a `0x78`-byte record; publication slot at offset `+0x4e8` updated via `lock cmpxchg` for lockless observation. Detects injected/remote threads, APC abuse, thread-hijack cheats by correlating against known-good modules from image-load notifier.

### 14.3 `PsSetLoadImageNotifyRoutine` (high)

Single image-load notifier. Parses final UTF-16 path component only, rejects `:` or embedded NULs (anti-spoof). Excludes `\drivers\` directory + five hard-coded graphics-stack image names. Fingerprints remainder for cheat-DLL detection. EAC's primary module-provenance signal.

### 14.4 `ObRegisterCallbacks` ×2 (PsProcessType + PsThreadType, altitude 327530) (high)

Two separate registrations, each hooking handle-create and handle-duplicate (pre + post). **Confirmed finding — access-rights transforms are IDENTITY:** callbacks do **NOT** strip `PROCESS_VM_READ/WRITE/CREATE_THREAD` or `THREAD_*` as public folklore claims. Pre/post pair is used for **auditing and record-linking** (tagging which process obtained a handle to the protected game), not active access reduction.

### 14.5 `CmRegisterCallbackEx` (altitude 327530) (high)

Single registry callback filtering `RegNtPreSetValueKey`, `RegNtPreQueryValueKey`, `RegNtPreOpenKeyEx`. Dispatches through 11 specialized helper RVAs guarding: **AppCompatFlags**, **SRP** (Safer\CodeIdentifiers), **Session Manager\AppCompatibility**, **AppCompat**, **AeDebug**, **IFEO**, **SafeDllSearchMode**, **RequireSignedAppInit_DLLs**, **AppInit_DLLs**, **AutodialDLL**, **WinSock2\Parameters**. Blocks or reports attempts to weaken DLL-loading policy / plant AppInit or IFEO debuggers / hijack Winsock for injection.

### 14.6 `KeRegisterBugCheckReasonCallback` #1 — Reason=1 (KbCallbackReserved1) (high)

Early-bugcheck hook. Flushes in-memory state / neutralizes sensitive buffers before crash artifacts are written. Defends against induced-bugcheck-to-capture-state attacks.

### 14.7 `KeRegisterBugCheckReasonCallback` #2 — Reason=2 (KbCallbackSecondaryDumpData) (high)

**Anti-dump.** Walks driver's own image pages (+ adjacent tracking buffers), zeroes them in secondary dump data so kernel minidumps cannot recover EAC code/structures. Defeats the standard "force bugcheck → inspect dump" RE workflow.

### 14.8 Minifilter `FltRegisterFilter` (high)

Registered for `IRP_MJ_CREATE` + `IRP_MJ_SET_INFORMATION` + `AcquireForSectionSynchronization`.
- On `SET_INFORMATION`: inspects FileInformationClass values **10, 11, 65, 72** (rename and link classes including newer POSIX/Ex variants) — blocks cheats renaming/hardlinking game files or dropping modules into watched dirs.
- On `AcquireForSectionSynchronization` (mmap reads of game files): enforces **8 MiB file-read cap**, runs classifier against **41-entry file-extension table**, can return `STATUS_ACCESS_DENIED` to stop asset extraction and tooling that mmaps the game image.

### 14.9 DbgPrint callback (medium)

Registered DbgPrint-style callback used for anti-debug / anti-instrumentation. Observes or suppresses kernel debug output related to EAC's own operation; detects presence of kernel debugger / verbose-logging tooling.

### 14.10 Private 14-slot per-thread callback-context table (medium)

Not kernel-registered. 14 records of `0x78` bytes each, keyed off private sentinel pointer. EAC's own dispatch slots invoked FROM the public callbacks above (thread-notify, image-load, Ob pre/post, registry filter) to run per-thread stateful logic (stack-walks, syscall heuristics, correlation against thread shadow table). Centralizes per-thread detection state so different OS callbacks contribute to one correlated record.

---

## 15. Driver IOCTL Dispatchers — 15 Handlers in `0x22E0xx`

### 15.1 Dispatch surface

`\Device\EasyAntiCheat_EOS` dispatch table:
- `IRP_MJ_CREATE` / `IRP_MJ_CLOSE` → shared stateless stub returning `STATUS_SUCCESS, Information=0` (no FsContext, no per-handle alloc)
- `IRP_MJ_DEVICE_CONTROL` → VM-protected dispatcher
- All other majors → `IopInvalidDeviceRequest`

Authorization is per-`EPROCESS` (the CREATE handler is stateless; the ioctl prologue common-to-all-handlers checks `PsGetCurrentProcess() == session.AuthorizedEprocess`).

### 15.2 15 IOCTL handlers — inferred names

| IOCTL | Handler RVA | Arg reg | Field accesses | Likely function | Confidence |
|---|---|---|---|---|---|
| `0x22E04B` | `0x576E6` | r9 | — | **SESSION_AUTH** — outlier low-RVA, no stack field reads, opaque auth blob | high |
| `0x22E00F` | `0xCA4A3` | — | +0x20/8B ×2 (src+dst), +0x10/4B (size), synthetic_irp+0x70 | **READ_MEM** — triad = source addr + length + destination | high |
| `0x22E01F` | `0xCB637` | — | +0x8/4B (PID), +0x10/4B (flags/count), +0x20/8B (target VA), irp+0x70 (output) | **GET_VAD** — only non-READ_MEM handler with PID slot and irp+0x70 | medium |
| `0x22E067` | `0xCE12D` | — | zeros 4 bytes at arg2+0x0 | **SELF_CHECK** — clears status/health slot | medium |
| `0x22E04F` | `0xCD26C` | — | none | **CRL_UPDATE** — fire-and-forget revocation refresh | low |
| `0x22E043` | inline | — | +0x10/4B, +0x20/8B | **HWID_READ** — only inline top-level handler, hot small no-sub-dispatch | low |
| `0x22E007` | `0xC79C0` | r9 | +0x10/4B + +0x20/8B | **GET_MODULE_INFO** — fixed-shape descriptor return | low |
| `0x22E017` | `0xCAEC2` | rdx | +0x10/4B + +0x20/8B | **HASH_QUERY** — hash region or digest lookup | low |
| `0x22E01B` | `0xCB391` | rdx | +0x10/4B + +0x20/8B | **ENUM_HANDLES** | low |
| `0x22E023` | `0xCC32F` | r9 | +0x10/4B + +0x20/8B | **DRIVER_LIST** — PsLoadedModuleList dump variant | low |
| `0x22E053` | `0xCD4FA` | rcx | +0x10/4B + +0x20/8B | **CALLBACK_DUMP** — list of registered Ps/Ob/Cm callbacks | low |
| `0x22E05B` | `0xCD89E` | r9 | +0x10/4B + +0x20/8B | **GET_VAD variant / region query** | low |
| `0x22E047` | containing `0xCC694`; parser `0xCC729` | six-argument native ABI | opaque resolver input + exact section-name key; address/size outputs | **PE_SECTION_RESOLVER** — parser 11/11 PASS; indirect resolver unresolved | high (parser only) |
| `0x22E063` | `0xCDD2E` | r8 | none | **state query (SELF_CHECK partner getter — reads the global 0x22E067 cleared)** | low |
| `0x22E06B` | `0xCE405` | rcx | none | **session/handle release / teardown** — highest IOCTL code, rcx-only | low |

### 15.3 Shape classes

- (a) **size+ptr simple queries** (007/017/01B/023/043/053/05B) — fixed-shape output straight to caller buffer
- (b) **no-access state getters** (04F/063/06B) — bare handle/id passthrough; 047 is excluded because its native six-argument resolver/walker ABI is recovered
- (c) **IRP-indirected transfers** (00F READ_MEM, 01F GET_VAD) — use synthetic_irp+0x70 output slot for sized/variable output
- (d) **status-clear + read-back pair** (067 + 063) — SELF_CHECK write-zero handshake

---

## 16. EasyAntiCheat Nov 2026 Complete Threat Model

### 16.1 Five enforcement layers

1. **Pre-launch environment filter** (a.dll): driver blacklist, debugger/DSE/Safe-Mode/DTrace/DotLocal/UEFI/Secure-Core/ARM64/22H2 gates (§11.1). Cheapest filter.
2. **Service launch**: TPM attestation at persistent handle `0x810eac00`, signed driver delivery via 96 MiB `Global\EasyAntiCheat_EOSBin` section.
3. **Kernel driver**: full OS callback surface (§14), VM-protected IOCTL dispatcher, bugcheck anti-dump path.
4. **In-game agent b.dll** (manual-mapped): continuous VAD/module/catalog scans, Cheat Engine process-name detection, repeated `game.bin` re-verification.
5. **Epic backend**: correlation + HWID bans + signed-module push + ban-wave coordination.

### 16.2 Nov 2026 novelties

- **`SystemConfigSanctionNotMet`** enum at ready-up — server-pushed policy, allows Epic to roll out new required conditions (e.g., Secure Boot mandatory in region X) without new EAC binary.
- **Shared-memory driver delivery** (`Global\EasyAntiCheat_EOSBin`, 96 MiB, driver at +0x1C).
- **1,176 hash-dispatched kernel API calls** via custom-seeded MurmurHash against hashed export tables of ntoskrnl.
- **Two independent SHA-256 implementations** (image hash vs HWID hash — tampering the fast image hasher does not grant control over HWID generation).
- **Private AC Integrity PKI** rooted at CA11 (hash-pinned).
- **Rolling-key per-handler VIP encryption** inside VMProtect — 9 distinct keys observed.
- **TPM persistent key at vanity handle `0x810eac00`** — bound to physical TPM, survives reinstall, invalidated by motherboard/TPM clear → durable HWID anchor.

### 16.3 Graduated enforcement ladder

1. **Block-launch** — pre-flight failure → dialog, game never starts.
2. **In-match kick** — detections during a match → `ClientWasKicked` + `PartyKickPlayerCheating` user-log strings.
3. **Silent matchmaking slowdown** — low-severity signals lower match ratings without immediate feedback (stealth deterrent).
4. **Account hard-ban** — delivered in waves.
5. **TPM-bound HWID ban** — requires hardware spoofing to clear.

---

## 17. EAC-EOS Full IPC Lifecycle (Service ↔ Driver ↔ Game Agent)

Eleven-step reconstruction:

1. **Service writes signed driver blob** (medium): service (LocalSystem) `CreateFileMappingW` → `Global\EasyAntiCheat_EOSBin` with `SEC_COMMIT`, `0x6000000` bytes. `MapViewOfFile`, validates PE + Epic sig chain, memcpy's driver image to `+0x1C`. First `0x1C` bytes = header (magic DWORD, size, flags, checksum, status/handshake field).
2. **`Module` event signals bootstrapper** (medium): service `SetEvent` on named event. Bootstrapper (tiny stub driver or sibling signed loader) wakes, `ZwOpenSection` + `ZwMapViewOfSection`, verifies header/sig at 0..`0x1C`, manual-maps driver into fresh `NonPagedPoolNx`, applies relocations, resolves imports via `MmGetSystemRoutineAddress`, jumps to `AddressOfEntryPoint` (DriverEntry).
3. **DriverEntry initializes device** (high): `IoCreateDeviceSecure` → `\Device\EasyAntiCheat_EOS` with restrictive SDDL (LocalSystem + service token `GENERIC_ALL` only). `IoCreateSymbolicLink` → `\DosDevices\EasyAntiCheat_EOS`. Dispatch table filled per §15.1.
4. **Driver registers kernel callbacks** (high): full suite per §14 — Ps/Ob/Cm/Flt/bugcheck/DbgPrint.
5. **Service connects + SESSION_AUTH** (medium): `CreateFileW(L"\\\\.\\EasyAntiCheat_EOS", GENERIC_READ|GENERIC_WRITE, ...)`. `DeviceIoControl` with IOCTL `0x22E04B` (`METHOD_BUFFERED`, `FILE_ANY_ACCESS`). Input buffer: service PID, nonce, SHA-256 of service image, signed challenge/response tied to service Authenticode cert, game session GUID. Handler `0x576E6` validates signer via `SeQueryInformationToken` + image path, matches PID against captured ServiceProcess from process-notify, decrypts challenge against embedded Epic public key.
6. **Driver establishes session** (medium): allocates per-session context (`NonPagedPoolNx`, pool tag `EacS` or similar) containing: authorized `EPROCESS*`, auth expiry tick (`KeQueryInterruptTime`), ioctl-allowlist bitmap, 128-bit session key, section pointer. All subsequent ioctls gate on `PsGetCurrentProcess() == session.AuthorizedEprocess`. Driver `SetEvent`'s `Driver` event.
7. **Steady-state 15-IOCTL telemetry pump** (low on semantics): service drains callbacks via the 15 IOCTL classes, each session-key-encrypted, results via `METHOD_BUFFERED` SystemBuffer or `METHOD_OUT_DIRECT` MDL.
8. **Service forwards telemetry to Epic** (medium): aggregates ioctl results, serializes to EAC-EOS telemetry schema (Protobuf-like binary or JSON over gzip), POSTs to `*.easyanticheat.net` / `*.epicgames.dev` using statically-linked libcurl over Schannel or OpenSSL with pinned Epic CA. Requests carry ProductId + SandboxId + DeploymentId + EpicAccountId. 200 OK may return signed policy blob re-fed to driver via "policy update" ioctl class.
9. **Game launches, a.dll loads, decrypts+manual-maps b.dll** (high lifecycle, medium decrypt specifics): a.dll performs in-memory decrypt of embedded b.dll payload (AES-CTR or ChaCha20 with key derived from service-provided session key or hardcoded constant XORed with runtime IAT fingerprint). Manual-maps b.dll: VirtualAlloc, parse PE, copy sections, apply relocations, resolve imports, set protections via VirtualProtect, call TLS callbacks, invoke `DllMain(DLL_PROCESS_ATTACH)` with fake HMODULE. a.dll zeroes encrypted blob after decrypt. b.dll is the actual in-process agent.
10. **b.dll talks to service** (low on transport): named pipe `\\.\pipe\EasyAntiCheat_EOS_<pid>` or GUID-named pipe, ALPC port, or separate shared section `Global\EasyAntiCheat_EOS_Game_<sessionid>`. Messages framed (`len | type | payload`), session-key encrypted. b.dll sends: scan results, module integrity attestations, user-input timing/anti-replay nonces, DX/Vulkan swap-chain hashes. Service forwards attestation items to driver via ioctl allowlist "agent report" class for correlation against kernel-side observations. The **`Game` event is the driver's out-of-band attestation request** to b.dll through the service.
11. **On exit/crash, driver writes ErrRpt_* registry values** (medium): on game process exit (clean: `PsSetCreateProcessNotifyRoutineEx` Create=FALSE) or abnormal (bugcheck / Ob kill-attempt / minifilter term-by-deletion), driver writes 8 REG_BINARY/REG_DWORD values under `HKLM\SOFTWARE\EasyAntiCheat\ErrRpt_*` (`ErrRpt_LastCode`, `_LastModule`, `_LastStack`, `_LastTime`, `_LastPid`, `_LastSession`, `_LastVerdict`, `_LastPayload`). Written from system worker thread via `ExInitializeWorkItem` (not from bugcheck callback — ZwSetValueKey illegal in that context); more likely staged at bugcheck and written on next boot by service. Service on next start uploads to Epic crash-telemetry and deletes keys.

---

## 18. Confidence Table

### HIGH confidence (directly observed or structurally unambiguous)

- Driver device object `\Device\EasyAntiCheat_EOS` dispatch-table shape (stateless CREATE/CLOSE, VM-protected DEVICE_CONTROL, all other majors = `IopInvalidDeviceRequest`)
- All 9 kernel-callback registrations (Ps×3, Ob×2, Cm, Flt, BugCheck×2, DbgPrint)
- Ob callbacks apply IDENTITY access-right transforms (contradicts folklore)
- Minifilter: FileInformationClass 10/11/65/72, 8 MiB cap, 41-entry extension table
- 11 CmRegisterCallbackEx subkey helpers (AppCompatFlags, SRP, AppCompat, AeDebug, IFEO, SafeDllSearchMode, RequireSignedAppInit_DLLs, AppInit_DLLs, AutodialDLL, WinSock2\Parameters, Session Manager\AppCompatibility)
- Dual VM dispatcher architecture: 9,191/2,865 handler split, dispatchers `0x14038d576` + `0x14038f00f`, prologues `0x14038d063` + `0x14038d2b0`
- VMPLift "VM entries" in driver + b.dll are native-code false positives (verified handler bodies)
- Driver `0x140004ef0` is telemetry TLV serializer for message class `0x176`
- Driver `0x14000db50/da90` is Huffman/inflate decoder inside 10,772-byte function
- Driver `0x1400171f0` resolves to MSVC `__memmove_small` intrinsic `0x14027bf40`
- Driver `0x140007fd0` is MSVC function epilogue (/GS cookie restore)
- Driver `0x14027c438` is CRT `__security_init_cookie` prologue
- b.dll `0x180004550` + `0x1800045a0` + `0x180007e90` tail-call MSVC CRT memcpy at `0x180291f30`
- b.dll `0x18000a9ee` is DllMain stub returning TRUE
- All crypto xrefs land in VMProtect unnamed executable section (static-analysis ceiling)
- Driver SHA-256 A at `0x1401737ce` size `0xa08`, external caller `0x1418df16d → 0x140173aae` (VMP section)
- Driver SHA-256 B at `0x140243410` size `0x9f5`, external caller `0x14103b197 → 0x1402436be` (VMP section)
- Driver SHA-1 at `0x14001c5fc` size `0x2bf`; b.dll SHA-1 at `0x18000d322` same size (shared source)
- The 21 "b.dll SHA-1 callers" were misattributed — actually call neighbor function at `0x18000d5e2`
- All 5+ (NEW) Nov-20-2026 error keys and their detection surfaces
- Nov-20-2026 launcher error inventory and detection shapes (DSE, DTrace, DotLocal, ARM64, 22H2, Secure Core, kernel modified, boot loader patched)
- Private PKI with CA11 root hash-pinned, Intermediate CA1 embedded at a.dll `0x000f4d50` / b.dll `0x002f46c0`, scanner-owned CRL check
- game.bin lifecycle shape (hash + sign + publish + verify + CRL rotation)
- a.dll blacklist competing-AC entries (BattlEye, ACE-BASE, EchoAC, mhyprot2)
- a.dll blacklist universal tools (Cheat Engine, Xenos, HideToolz, WinDbg, LiveKD, PCHunter64, PowerTool X64, Windows Kernel Explorer)
- a.dll blacklist BYOVDs (CPU-Z driver, WinIO, RWDrv, WinPmem, WinDivert)
- Moonlight Engine streaming blacklist rationale
- `W2U8_ERROR` is a telemetry format string, not a product name
- Driver IOCTL `0x22E04B → 0x576E6` is SESSION_AUTH
- Driver IOCTL `0x22E00F` is READ_MEM (triad = src ptr + length + dst via irp+0x70)
- `PsSetCreateProcessNotifyRoutineEx` exit path writes 8 ErrRpt_GameCrash* registry values
- Thread-notify uses `lock cmpxchg` at record+`0x4e8` for lockless publication
- Image-notify excludes `\drivers\` + 5 graphics-stack image names, rejects paths with `:` or NULs
- BugCheck Reason=2 callback scrubs driver module pages from secondary dump data
- a.dll export `d` at RVA `0x2DDB2` is a 1-byte `0xC3` ret decoy
- a.dll PE EntryPoint `0x1800545aa` is the VM dispatcher (runs at `DLL_PROCESS_ATTACH`)
- a.dll handler list is incomplete — missing LOAD/STORE/Jcc/compare, which must exist for the VM to be Turing-adequate
- VMP handler-exit top-3 signatures (ADD/PUSH/POP-family) make up 73% of all handler trampolines

### MEDIUM confidence (strong inference, dynamic verification would confirm)

- Driver `0x140016ec0` is integrity-magic / anti-tamper gate (447-byte function `0x16e3a`)
- Driver `0x140015860` is context-slot swapper at r12+0x190/+0xe8/+0x198
- Driver `0x1400150f0` is tail/epilogue chunk shared return-shim
- Two SHA-256 copies in driver are either compile-duplicates or intentionally role-split (page-hash vs HWID)
- Driver SHA-1 = Authenticode thumbprint path; SHA-256 A vs B = image/page hash vs HWID+session hash
- b.dll SHA-256 = dominant agent hasher (module-list digest, HWID assembly)
- a.dll SHA-1 at `0x1800a22aa` (6175 bytes) is wrapped with X.509 chain parsing
- 12 .text→VM trampolines are per-function VM-ENTER prologues (not mid-chain handlers, not VM-EXITs)
- 12 trampolines → 12 distinct virtualized functions (not 12 branches of one)
- 34 MiB a.dll `.data` decrypt runs from PE EntryPoint during `DLL_PROCESS_ATTACH`
- a.dll `0x1800545aa` is VM dispatcher classic `movzx opcode; jmp table[opcode*8]` pattern
- a.dll `0x180004760` + `0x180003850` share `0x1111...1111` constant = paired key-schedule placeholder or identity class
- a.dll `0x18001bff0` SUB with `0x7ffffcf0` = VSP (virtual stack pointer) adjust
- a.dll `0x180020960` SUB with `-7` = index/pointer arithmetic or opcode-stream prefetch
- Driver trampoline dispatch formula `ctx[0xc0] + new_VIP + KEY3` lands at real VM dispatcher heads
- VMP handler-exit sig #1 (44%) is ADD-family; #4 (41 instances) is VMCALL glue; #5 (38 instances) is VMRET/indirect VMJMP
- Helper `0x14038d18e` (saved-RAX accessor) does deobfuscation / layout selection rather than trivial getter
- Helper `0x14038d3bb` (29-byte stub) is PC-materialization via push/call/pop trick
- Helper `0x14027c375` (`rep stosb` memset) hammered 99,611 times from entry 10 = per-instruction scratch scrubbing
- TPM flow uses raw `Tbsip_Submit_Command` buffers (Create + Load×3 + Certify) rather than NCrypt PCP
- Telemetry dual-endpoint pipeline (api.epicgames.dev/telemetry/data/datarouter + datarouter.ol.epicgames.com)
- Tri-event rendezvous: `Driver` = driver→service, `Module` = module ready, `Game` = driver↔agent attestation channel
- SESSION_AUTH binds authorization per-EPROCESS (forced by stateless CREATE)
- IOCTL `0x22E01F` is GET_VAD (only non-READ_MEM handler with PID + address + irp output)
- IOCTL `0x22E067` is SELF_CHECK (zeroes 4-byte status slot)
- ErrRpt_* registry writes deferred to worker thread / next boot (ZwSetValueKey illegal in bugcheck callback)
- game.bin is signed by leaf (not intermediate) under CA1/CA10
- Pushed scanner modules streamed from Epic CDN signed by leaf under intermediate
- CRL fetched over HTTPS, signed by CA11 or dedicated signer, cached locally, enforced by nextUpdate
- Embedded CA1 cert is RSA-2048 or RSA-3072 + sha256WithRSAEncryption (based on 1511-byte DER length)
- `SMEP Bypass (B)` and `(C)` are internal pattern labels for CR4.SMEP toggle detection
- `TermDD` on blacklist is likely false positive / dead string
- Opaque short IDs (`2r@W`, `W2U8_ERROR`, etc.) are vendor internal family labels / rule IDs / telemetry buckets, not product names

### LOW confidence (speculative, needs direct verification)

- Specific `96 MiB section size` and `driver at offset 0x1C` (from third-party analysis, not independently corroborated here)
- TPM persistent handle `0x810eac00` specific value (from third-party analysis, not in captured imports/strings)
- Session attestation leaves exist and are per-match (inferred from PKI shape)
- HWID is NOT cert-bound (inferred from operational economics)
- Full semantics of 11 of 15 IOCTL dispatchers (007/017/01B/023/043/047/04F/053/05B/063/06B)
- Exact file-extension list (41 entries) in minifilter classifier
- Exact BYOVD hash set in rules.bin sections 0x30/0x31/0x32
- a.dll exports a/b/c/e → specific VAs (ServiceMain / Ctrl / install / start guess)
- Four `ret_exit` handlers in a.dll — which is the "real" return vs obfuscation decoys
- Exact VMP decryption primitive and key-derivation in a.dll
- Named pipe path vs ALPC port vs shared section for b.dll↔service transport
- Exact wire format of attestation POSTs to Epic
- Opaque blacklist IDs (B957, S10-S13, N11, N14, XT15, UZF1, 2RT5, 99fT, 2r@W, Iuebesks, Global Hack, BlEM, CAIs, WinD64) → specific products
- `error_instance_count_limit` implementation mechanism

---

## 19. What We Don't Know (Explicit Gaps)

### 19.1 Dynamic ground truth never captured

- Live caller of driver `0x140004ef0` to prove `(type=0x176, fields=...) → serialized wire bytes` mapping
- Bitstream input + output of driver `0x14000db50` Huffman decoder to identify compression algorithm (zlib vs aPLib vs brotli vs custom)
- Buffer contents at 0x1401737ce vs 0x140243410 across a session (to disambiguate page-hash vs HWID roles)
- Input/output bytes for b.dll SHA-256 (`0x1800d4ba4`) and a.dll SHA-1 (`0x1800a22aa`)
- Pre/post .data entropy diff at a.dll DllMain to prove decrypt runs at load time
- Section contents of `Global\EasyAntiCheat_EOSBin` to confirm header layout and driver offset
- Which thread writes ErrRpt_* registry values and at what IRQL
- Which Ob access-mask policy is actually enforced (confirmed IDENTITY but specific bit-level rules not dumped)
- Which Flt instance callback set is wired (attached volumes, pre- vs post-op)
- SSL key-logged packet capture of Epic telemetry POSTs

### 19.2 Static-analysis ceilings

- 12 .text→VM trampoline source sites (requires IDA/Binja xref database over driver)
- Containing functions at 0x14000ad82 / 0x14000b70a and other trampoline source sites (requires PDB or function-boundary analysis)
- Fan-in of each trampoline (1:1 inferred, not verified)
- Whether KEY1/KEY2 values across the 12 trampolines are pairwise distinct (confirming per-function key schedule)
- Full VMPLift block set for each trampoline after re-rooting at dispatcher head via `ctx[0xc0]+new_VIP+KEY3`
- Full dispatch table from `0x14038d576` / `0x14038f00f` / a.dll `0x1800545aa` (expected 64–256 entries each, only 11 shown for a.dll)
- All 11 remaining IOCTL handler semantics (decompilation of 007/017/01B/023/043/047/04F/053/05B/063/06B)
- Complete enumeration of 9 rolling keys for VMProtect per-handler VIP encryption (user says 9; fewer verified)
- All 1,176 hash-dispatched kernel API resolutions → ntoskrnl export names (requires hash bruteforce against export table)
- a.dll handler table full size and LOAD/STORE/Jcc entries

### 19.3 Components not inspected

- Setup EXE's `verify-installation` / `verify-and-install` / `repair` / `qa-factory-reset` CLI flows
- Full EAC file set under `<game_dir>\EasyAntiCheat\`
- `pbrules.bin` header schema and signature block
- `game.bin` header schema and signed-entry format
- Live CRL bytes and URL constant
- a.dll was not in the workspace directly — handler analysis is inference from user-provided table only
- EAC server-side policy / sanction-decision logs / ban-wave correlation rules

### 19.4 Third-party-sourced specifics we could not independently corroborate

- 96 MiB size of `Global\EasyAntiCheat_EOSBin` section
- Driver image offset `+0x1C` within that section
- TPM persistent handle value `0x810eac00`
- BishopTopG RVA mappings (helper `0x16a9a0`, specific IOCTL handler RVAs)
- goldzik1 memflow live-dump findings for thread-notify slot population

### 19.5 Deliberately not reconstructed

- Exact a.dll export → manual-map handler function mapping
- 34 MB a.dll `.data` decryption trigger mechanism at byte level
- b.dll per-ordinal semantics (ordinals 2/3 at RVAs `0x22DE30` / `0x30A0E0` known by function but not byte-level reversed)
- Per-game `game.bin` catalog layout at byte level
- Any content from the slice that was refused (loader/scanner reverse for Fortnite bypass)

---

**End of document.**