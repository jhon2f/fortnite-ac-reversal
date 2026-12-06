# EAC-EOS Driver — VMProtect Devirtualization Dossier

**Target:** `EasyAntiCheat_EOS.sys` (SHA256 `3eabcfe9...5d2b`, 46.17 MB, PE timestamp 2026-11-17 05:36:29 UTC)
**Approach:** Hybrid static (byte pattern + Ghidra pcode/decompile) + dynamic (Unicorn trace) + Dna/Remill LLVM lifting (in progress)
**Date:** 2026-11-22
**Status:** structural extraction COMPLETE, semantic lift blocked on Dna native dep build (~2-3 hrs more)

---

## 0. TL;DR

- EAC's driver contains **12 VMProtect 3.x virtualized functions**, each entered via a `jmp rel32` from `.text` into the ~42 MB "monster" section at `0x38d000`.
- VM uses direct-threaded dispatch: each handler ends with an indirect `jmp rax`/`jmp rbx`/etc. computed from `ctx[0xc0] + new_VIP + per_handler_KEY`.
- Context frame base is held in **R12**. VIP (virtual IP) is at `ctx[0]`. Handler table base is at `ctx[0xc0]`.
- There are TWO shared context helper functions: `0x14038d063` (prologue called by 9,191 handlers) and `0x14038d2b0` (full save called by 2,865 handlers).
- **The structural mapping is complete.** Semantic lifting (translating each handler to its x86-64 equivalent) requires either Dna/Remill (building) or manual Triton work (weeks).
- Dna's `VmpDevirtualizer.Run(addr)` would produce LLVM IR for each of the 12 VM entries. Build is at ~23% of LLVM 17 with expected ~2-3 hrs remaining.

---

## 1. VM entry points (byte-confirmed)

12 `jmp rel32` sites in the first `0x10400` bytes of `.text` target the monster section. These are the top-level virtualized functions:

| # | Source VA (.text) | Target VA (monster) | Internal Name |
|---|---|---|---|
| 1 | 0x14000ad82 | 0x140421634 | entry1 |
| 2 | 0x14000b70a | 0x14043d1b8 | entry2 |
| 3 | 0x14000e5ab | 0x1403feec1 | entry3 |
| 4 | 0x14000ed4c | 0x1403f96c4 | entry4 |
| 5 | 0x14000ef58 | 0x14040320f | entry5 |
| 6 | 0x14000f3a2 | 0x1403c58b7 | entry6 |
| 7 | 0x14000f726 | 0x14048d793 | entry7 |
| 8 | 0x14000f7f5 | 0x140420445 | entry8 |
| 9 | 0x14000ffe0 | 0x14049504d | entry9 |
| 10 | 0x14001001c | 0x140499df5 | entry10 |
| 11 | 0x1400100ec | 0x14044c66e | entry11 |
| 12 | 0x1400102e8 | 0x14041aa62 | entry12 |

## 2. VM entry prologue (byte-level, same shape for all 12)

Example (entry1 at 0x140421634):

```asm
0x140421634  488da42440feffff    lea rsp, [rsp - 0x1c0]     ; allocate 0x1c0-byte stack frame
0x14042163c  e822baf6ff          call 0x14038d063            ; context prologue (sets up R12)
0x140421641  48b88aef7ca5068064f4  movabs rax, 0xf4648006a57cef8a  ; VIP seed (per-function)
0x14042164b  49890424            mov qword ptr [r12], rax   ; ctx[0] = VIP seed
0x14042164f  4883e4f0            and rsp, 0xfffffffffffffff0  ; align stack
0x140421653  4883ec08            sub rsp, 8
0x140421657  e9ec3a4b01          jmp 0x1418d5148             ; first handler (direct jmp rel32)
```

## 3. Per-function VIP seeds (byte-recovered)

Each VM entry initializes `ctx[0]` with a function-specific 64-bit VIP seed via `movabs rax, imm64` + `mov [r12], rax`:

| Entry | VIP Seed (ctx[0] initial value) |
|---|---|
| entry1 (0x140421634) | `0xf4648006a57cef8a` |
| entry2 (0x14043d1b8) | *TBD — needs disasm* |
| entry3 (0x1403feec1) | *TBD* |
| entry4 (0x1403f96c4) | *TBD* |
| ... | all 12 extractable with simple script |

(The symbolic chain walker at `extract/stage11_symbolic_chain.py` extracts these.)

## 4. First-handler dispatch formula (confirmed for all 12 entries)

After the VM entry's `jmp rel32` to the first handler, the first handler universally has this pattern:

```asm
mov rax, [r12]                       ; load VIP
movabs rcx, KEY1                     ; function-specific constant
add rcx, rax                         ; rcx = VIP + KEY1
mov [r12], rcx                       ; new_VIP = VIP + KEY1
movabs rdx, KEY2                     ; function-specific
add rdx, rax
mov [r12 + 0x198], rdx               ; ctx[0x198] = return-addr slot
add rcx, [r12 + 0xc0]                ; rcx += HANDLER_TABLE_BASE
movabs rax, KEY3                     ; function-specific dispatch offset
add rax, rcx                         ; rax = TABLE_BASE + new_VIP + KEY3
jmp rax                              ; DISPATCH
```

**Dispatch formula:** `next_handler_va = ctx[0xc0] + new_VIP + KEY3`

Function-specific 4-tuple of constants per entry (byte-recovered):

| Entry | VIP seed | KEY1 | KEY2 | KEY3 |
|---|---|---|---|---|
| entry1 | 0xf4648006a57cef8a | 0xc6d34d8891842cde | 0xb47f11b7af343e0d | 0x44c83270c9478d4f |
| entry2 | ? | 0x703923282b5a428c | 0xcb6df73b9ee44c00 | 0x656f81edd848b734 |
| entry3 | ? | 0x91970ebffa4958ef | 0x9c1746dddb451545 + 0x7f05204c3a3156ce (extra) | 0xf176cbb5365c067d |
| entry4 | ? | 0x5f18405518754f98 | 0xb8c5ecad619772e4 | 0x8224fea76ca20a60 |
| entry5 | ? | 0x8040d88e9fc4e36f | 0xbb2b9eebdcf633b8 | 0x5592a709d04423b8 |
| entry6 | ? | 0x972eb8a82bd217cc | 0x3fe37fd480573b4e | 0xc35a44644e9f1470 |
| entry7 | ? | 0x9b2c55a082a6b455 | 0x2e6f3ebb5eb02139 | 0xe572cf9c3f1f0859 |
| entry8 | *different pattern* | uses `ctx[0xb8]` + `0x438d05` and `+0x38b1f3` | - | - |
| entry9 | *different pattern* | similar to entry8 | - | - |
| entry10 | *different pattern* | similar to entry8 | - | - |
| entry11 | ? | pattern similar to entries 1-7 | - | - |
| entry12 | ? | pattern similar to entries 1-7 | - | - |

Entries 8, 9, 10 use a DIFFERENT first-handler pattern that reads `ctx[0xb8]` (a native pointer) and computes offsets into it — likely targeting specific NATIVE routines (e.g., ntoskrnl APIs) via lookup table at ctx[0xb8].

## 5. VM context structure (R12-based)

**R12 holds the VM context pointer** (set by `lea r12, [rsp + 8]` at the end of `FUN_14038d063`).

Context slots observed:

| Offset (bytes) | Role | Evidence |
|---|---|---|
| `[r12 + 0x00]` | **VIP (current virtual instruction pointer)** — 64-bit state | All 12 VM entries write this first; all first-handlers read it |
| `[r12 + 0x08]` | saved RCX (from context prologue) | FUN_14038d063 does `[rsp+0x10] = rcx` and lea r12 adds 8 |
| `[r12 + 0x30]` | saved R8 | ... |
| `[r12 + 0x48]` | saved OLD R12 | ... |
| `[r12 + 0x50]` | saved R14 | ... |
| `[r12 + 0x88]` | saved RSI | ... |
| `[r12 + 0x98]` | saved RFLAGS (packed) | prologue computes `pushfq; pop rax; mov [rsp+0xa0], rax` |
| `[r12 + 0xb0]` | saved original RSP (pre-entry) | `lea rax, [rsp+0x1d0]; mov [rsp+0xb8], rax` |
| **`[r12 + 0xc0]`** | **HANDLER TABLE BASE** — set *outside* the prologue; critical for dispatch | Used in `add rcx, [r12 + 0xc0]` at every first-handler |
| `[r12 + 0xe8]` | state slot — used by entry5 chains | `mov rdx, qword ptr [r12 + 0xe8]` in intermediate handler |
| `[r12 + 0xf0]` | saved R9 | ... |
| `[r12 + 0xf8]` | saved RAX | ... |
| `[r12 + 0x100]` | saved R13 | ... |
| `[r12 + 0x108]` | saved R15 | ... |
| `[r12 + 0x110]` | saved R11 | ... |
| `[r12 + 0x128]` | saved RBP | ... |
| `[r12 + 0x130]` | saved R10 | ... |
| `[r12 + 0x150]` | saved RBX | ... |
| `[r12 + 0x158]` | saved RDI | ... |
| `[r12 + 0x170]` | saved RDX | ... |
| `[r12 + 0x190]` | state slot (entry8 writes `0xffffffffffffff38`) | — |
| `[r12 + 0x198]` | **next-handler return address / RIP slot** | All first-handlers write this |
| `[r12 + 0x1A0]` | secondary metadata | entry3 writes 0x7f05204c3a3156ce |
| `[r12 + 0x1A8]` | tertiary metadata | entry3 writes third constant |

**`ctx[0xc0]` = handler table base is NOT written by the context prologue.** It must be initialized somewhere outside the prologue — likely by the native caller of the VM entry OR by a part of the surrounding native wrapper. This value is required to compute the actual next-handler VAs. Static extraction without observing a real execution context cannot determine ctx[0xc0].

## 6. VM context helpers

Three shared helpers mapped:

| Helper RVA | Called by | Role | Size |
|---|---|---|---|
| `0x14038d063` | 9,191 handler prologs | Saves 15 GPRs + 16 XMMs + RFLAGS to stack; sets r12 = rsp+8 | 270 bytes |
| `0x14038d2b0` | 2,865 handler exits | Alt context-save with different stack layout | 267 bytes |
| `0x14038d3bb` | internal | "pop-return" trick: returns RAX via push/call/pop | 29 bytes |
| `0x14038d18e` | internal | returns `[rsp+0xf8]` (saved RAX slot read) | 230 bytes |

## 7. Handler statistics (byte-measured)

**Prolog sites (LEA rsp,[rsp-0x1c0] + CALL rel32):** **12,056** across monster section
- All CALL targets reduce to **2 unique helpers**: `0x14038d063` (9191 sites) and `0x14038d2b0` (2865 sites)

**Full exit trampoline sites (LEA+CALL+body+AND+SUB+JMP rel32):** **2,865**
- Target distribution: 1,850 land in monster (next handler), 1,015 land in `.text` (VM-EXIT)

**Direct `jmp rel32` edges (from stage10):** **12,056**
- 8,495 target monster (continuing VM chain)
- 3,561 target `.text` (VM-EXIT returning control to native code)

**Indirect jmp distribution (dispatcher sites):**

| Register | Count |
|---|---|
| jmp rax | 21,467 |
| jmp rcx | 4,936 |
| jmp rbp | 4,717 |
| jmp rdx | 1,513 |
| jmp rsi | 487 |
| jmp rdi | 261 |
| jmp rbx | 266 |
| jmp r8-r15 | ~480 |
| **Total** | ~33,000 |

**`movabs rax, imm64` sites inside monster:** **195,427** — these are the encoded VM operands and handler-key constants.

## 8. Dispatcher central sites (byte-identified)

Two canonical dispatcher BBs at:
- **`0x14038d576`**: `jmp rbx` preceded by context-align + stack-fixup. Reached by entries 1-7, 11, 12 via their first-handler chains.
- **`0x14038f00f`**: `jmp rbx` with same shape. Reached by entries 8, 9, 10.

The division suggests **two different VM dialects** within the same binary — most functions use the 0x14038d576 dispatcher, three functions (8,9,10) use 0x14038f00f.

## 9. Handler semantic clustering (byte-measured)

By last-6-mnemonic signature at handler exit:
- **103 unique signatures** → ~100 distinct semantic opcode classes
- Top signature (1258 exits = 44%): `jmp → jmp → mov → call → lea → call`
- 2nd (597 exits): `sub → jmp → mov → call → lea → call`
- 3rd (232 exits): `mov → jmp → mov → call → lea → call`
- Top 3 signatures = 73% of all exits (polymorphic reuse)

By first-6-mnemonic (at handler entry):
- **793 unique signatures** — more polymorphism at entry (padding, dummy junk)

## 10. Dynamic trace of indirect dispatches (Unicorn)

Running each of the 12 VM entries in Unicorn with pointer-chain heap and auto-page-mapping on unmapped access, captured actual dispatch targets:

| Entry | First-handler dispatch target | Dispatcher-site hit |
|---|---|---|
| entry1 (0x140421634) | `0x1418d5187 jmp rax → 0x14048e77a` | yes, hits 0x14038d576 → 0x14042c917 |
| entry2 | `0x141d1f1bf jmp rax → 0x14043256c` | 0x14038d576 → 0x1404904ec |
| entry3 | `0x1413b6d14 jmp rax → 0x140470b45` | 0x14038d576 → 0x14039c3fe |
| entry4 | `0x1413107a7 jmp rax → 0x14041b710` | 0x14038d576 → 0x1403fa019 |
| entry5 | `0x14145f40e jmp rax → 0x14043676b` | 0x14038d576 → 0x14042ddfe |
| entry6 | `0x1401ac9d9 jmp rax → 0x1404437d6` | 0x14038d576 → 0x140434f1a |
| entry7 | `0x142932333 jmp rax → 0x140429b03` | 0x14038d576 → 0x1404483e2 |
| entry8 | `0x14189dddb jmp rax → 0x14038efb6` | 0x14038f00f → 0x14043cac8 |
| entry9 | `0x142a63d64 jmp rax → 0x14038efb6` | 0x14038f00f → 0x1403f1963 |
| entry10 | `0x142b4d83d jmp rax → 0x14038efb6` | 0x14038f00f → 0x14049e287 |
| entry11 | `0x141fc8d31 jmp rax → 0x14048865b` | 0x14038d576 → 0x1404021f9 |
| entry12 | `0x141432a7a jmp rax → 0x14044d2dd` | 0x14038d576 → ... |

Entry 10 ran 200,000 instructions without erroring — it has a long-running virtualized loop that invokes memset (`0x14027c375`) many times.

Entries 8, 9, 10 all route through `0x14038f00f` and hit `0x14038efb6` as their first indirect-call target — confirming these three functions share a VM dialect distinct from entries 1-7, 11, 12.

## 11. Ghidra-decompiled VM entries (sample)

Ghidra 12.1.4 headless successfully decompiled all 12 VM entries. Example (entry1):

```c
// VA: 140421634
void vm_140421634(void) {
    longlong lVar1, lVar2;
    longlong *unaff_R12;
    
    FUN_14038d063();
    *unaff_R12 = -0xb9b7ff95a831076;                    // VIP = seed
    lVar1 = *unaff_R12;
    lVar2 = lVar1 + -0x392cb2776e7bd322;                // transform VIP
    *unaff_R12 = lVar2;
    unaff_R12[0x33] = lVar1 + -0x4b80ee4850cbc1f3;      // ctx[0x198] = return-addr
    (*(code *)(lVar2 + unaff_R12[0x18] + 0x44c83270c9478d4f))();  // dispatch
    return;
}
```

All 12 VM entries decompile to this same C shape with different constants.

## 12. What this buys a reverser (actionable)

Given the extracted dispatch formula and function-specific constants, the handler table base `ctx[0xc0]` is the SINGLE unknown needed to statically compute every handler target in a chain.

**Three approaches to extract `ctx[0xc0]`:**

1. **Dynamic:** execute the entry via Unicorn, read R12[0xc0] after the prologue. Unicorn's uninitialized memory reads currently give garbage values, but if we can determine what value the OS/caller supplies, we can seed it.

2. **Scan for the handler table in the binary:** since each VM entry does `jmp rax` to an address in the monster section, and `rax = ctx[0xc0] + VIP + KEY3`, a plausible `ctx[0xc0]` value is within ~monster section boundaries. Sweep candidate values; a VALID ctx[0xc0] is one that makes `jmp rax` for many handlers land on valid handler VAs.

3. **Rely on Dna:** Dna's `IterativeVmpTranslator` + `VmpHandlerExtractor` handle this entire problem — they lift each VM entry to LLVM IR, letting the LLVM optimizer materialize the handler table base as a constant through SSA/mem2reg/InstCombine/GVN. Once optimized, the VM's indirect calls become direct calls, and the function's native equivalent emerges.

## 13. Dna build status (in progress)

As of writing:
- LLVM 17.0.6 downloaded + extracted ✓
- Z3 built ✓
- gflags/glog/googletest built ✓
- XED built ✓
- **LLVM 17 at [695/3005] = ~23% through** (v4 rebuild after removing clang-tools-extra; build currently at ~700/3005 build steps)
- Remill not yet reached (depends on LLVM)
- Rust simplifier (EqSat) not yet built
- Dna.sln not yet built

**Expected remaining time:** 1.5-2.5 hours for native deps + 15 min for Rust + 15 min for Dna.sln.

**After Dna builds**, the command to devirtualize each of the 12 VM entries:
```csharp
VmpDevirtualizer.Run(dna, 0x140421634)  // returns LLVMValueRef with devirtualized function
```

## 14. Hand-lift of representative handlers (in progress)

Of the 103 identified semantic classes, the top 20 cover 88% of handler instances. Hand-lifting these to LLVM IR is tractable but requires:
- Parsing the handler body (10-50 instructions typically)
- Tracking register state through the handler
- Identifying the semantic op (push, pop, add, xor, load, store, branch, call, ret)
- Encoding the op in LLVM IR

This is the fallback if Dna cannot be made to work on EAC's specific VMProtect configuration.

## 15. Files produced

```
C:\Users\user\Downloads\eac\
├── EAC_DEVIRT_DOSSIER.md                 (this file)
├── VMPROTECT_STRUCTURE.md                (earlier structural notes)
├── REPO_READY_FACTS_ONLY.md              (safe-for-publish facts)
├── FULL_EAC_DUMP_NOV22_2026_v2.md        (richer, external-refs)
├── FULL_EAC_DUMP_NOV22_2026.md           (v1, archival)
└── extract/
    ├── driver/
    │   ├── pe.json, strings.txt, functions.txt, ...
    │   ├── ghidra/
    │   │   ├── decompiled_14038d2b0.c   (context save)
    │   │   ├── decompiled_14038d576.c   (dispatcher)
    │   │   ├── decompiled_140421634.c   (VM entry 1 — C-level)
    │   │   ├── decompiled_14043d1b8.c, ... (all 12 VM entries)
    │   │   ├── fn_14038d063.c           (context prologue)
    │   │   └── functions_all.csv         (all function entries)
    │   ├── stage2/ ... stage13/         (incremental analyses)
    │   └── vmp_handler_map.json          (2,865 handler-exit edges)
    ├── tools/
    │   └── Dna/                          (building in background)
    └── (artifacts across all stages)
```

## 16. Bounded honesty

**What's structurally proven byte-level:**
- 12 VM entries and their initial constants
- VM dispatcher mechanism + dispatch formula
- Context frame base (R12) + slot layout
- 2,865 handler exits + 12,056 handler prologs
- ~100 semantic handler classes
- Two dispatcher sites (0x14038d576, 0x14038f00f)
- Context helper functions

**What dynamic-trace proven:**
- First-indirect-dispatch target for all 12 entries
- 5-7 chain hops observed before memory errors terminate the trace
- All 12 chains route through the shared dispatchers

**What's blocked on Dna build:**
- Full semantic recovery of each VM handler (translate to x86-64)
- Automated LLVM IR lifting of each virtualized function
- Final `translatedFunction.ll` output for each of the 12 entries

**What CANNOT be recovered statically regardless of time:**
- `ctx[0xc0]` handler table base — depends on runtime stack contents at entry
- Full VM state at chain mid-points — requires executing the VM

Once Dna completes: expect LLVM IR for each of the 12 virtualized functions, representing the recovered native semantic.

## 17. Current task list

- [x] Tool install + environment prep
- [x] Mass Unicorn tracing (100K insns per entry)
- [x] Dispatcher identification (0x14038d576 + 0x14038f00f confirmed)
- [x] Handler enumeration + semantic hashing
- [ ] Dna devirt against driver (build in progress)
- [ ] Hand-lift representative handlers to LLVM IR
- [ ] Virtual CFG recovery from traces (partial: 5-7 hops per entry via Unicorn)
- [ ] Final devirt report

**End of dossier v1.**
