# EAC Driver VMProtect Structure — Devirtualization In Progress

**Target:** `EasyAntiCheat_EOS.sys` (SHA256 `3eabcfe9...5d2b`, 46.17 MB, Nov 17 2026 PE timestamp)
**Approach:** Hybrid static (byte pattern + Ghidra pcode/decompile) + dynamic (Unicorn trace)
**Tools:** Ghidra 12.1.4 headless, Unicorn 2.1.4, Capstone 5.0.7, pefile, Python/C# devirt tooling in progress

---

## Confirmed VM Architecture (byte-level + decompiler verified)

### 1. VM entry sites in `.text`

12 `jmp rel32` sites from the first `0x10400` bytes of `.text` that land in the "monster" exec section. These are the 12 VM-protected functions exposed by the driver:

| # | Source VA (`.text`) | Target VA (monster) |
|---|---|---|
| 1 | `0x14000ad82` | `0x140421634` |
| 2 | `0x14000b70a` | `0x14043d1b8` |
| 3 | `0x14000e5ab` | `0x1403feec1` |
| 4 | `0x14000ed4c` | `0x1403f96c4` |
| 5 | `0x14000ef58` | `0x14040320f` |
| 6 | `0x14000f3a2` | `0x1403c58b7` |
| 7 | `0x14000f726` | `0x14048d793` |
| 8 | `0x14000f7f5` | `0x140420445` |
| 9 | `0x14000ffe0` | `0x14049504d` |
| 10 | `0x14001001c` | `0x140499df5` |
| 11 | `0x1400100ec` | `0x14044c66e` |
| 12 | `0x1400102e8` | `0x14041aa62` |

### 2. Each VM entry point is a C-style VM handler function

Ghidra decompilation of VM entry targets reveals a UNIFORM structure (shown for entry #1 at `0x140421634`):

```c
void vm_140421634(void) {
    longlong lVar1, lVar2;
    longlong *unaff_R12;    // R12 holds the VM context base
    
    FUN_14038d063();        // Common VM prologue (initializes context)
    
    *unaff_R12 = -0xb9b7ff95a831076;   // Initialize VIP (virtual IP)
    lVar1 = *unaff_R12;
    lVar2 = lVar1 + -0x392cb2776e7bd322;
    *unaff_R12 = lVar2;                // Transform VIP and write back
    unaff_R12[0x33] = lVar1 + -0x4b80ee4850cbc1f3;   // Context metadata slot
    
    // Dispatch: next_handler = *(code**)(VIP + handler_table_base + per_fn_key)
    (*(code *)(lVar2 + unaff_R12[0x18] + 0x44c83270c9478d4f))();
}
```

### 3. VM context frame layout (partially recovered)

**R12 = VM context base pointer.** Allocated as part of the `LEA rsp, [rsp-0x1c0]` + helper-call prologue (0x1c0 = 448 bytes initial frame, grows to ~448+320 = 768 bytes total).

Confirmed context slots (in 8-byte units, so `[0x33]` = offset 0x198):

| Context slot (bytes) | Meaning (inferred) | Evidence |
|---|---|---|
| `[r12 + 0x00]` | **VIP (virtual IP)** — 64-bit state used for next-handler indexing | All 12 VM entries write to this first |
| `[r12 + 0x18]` wait no... | Hmm — `unaff_R12[0x18]` in C means `[r12 + 0x18*8] = [r12 + 0xC0]` | — |
| `[r12 + 0xC0]` | **Handler table base pointer** | Read for dispatch computation |
| `[r12 + 0x190]` (`[0x32]`) | State slot (VM entry #10 writes `0xffffffffffffffa8`) | — |
| `[r12 + 0x198]` (`[0x33]`) | **Return address / next-handler RIP slot** | All 12 VM entries write function-specific value |
| `[r12 + 0x1A0]` (`[0x34]`) | Secondary metadata | Entry #3 (`1403feec1`) writes `0x7f05204c3a3156ce` |
| `[r12 + 0x1A8]` (`[0x35]`) | Tertiary metadata | Entry #3 writes `lVar1 + -0xb934984c6183d17` |
| `[r12 + 0xb8]` | Pointer to another structure (entry #10 reads then adds offset) | — |

### 4. Function-specific initialization constants

Each of the 12 VM entries has its own 64-bit init values (recovered by Ghidra):

| Entry VA | Init VIP (`*R12`) | Delta A (VIP transform) | Context[0x33] write | Call key offset |
|---|---|---|---|---|
| `0x140421634` | `-0xb9b7ff95a831076` | `-0x392cb2776e7bd322` | `lVar1 + -0x4b80ee4850cbc1f3` | `+0x44c83270c9478d4f` |
| `0x14043d1b8` | `0x2a575ae9fc9fede9` | `0x703923282b5a428c` | `lVar1 + -0x349208c4611bb400` | `0x656f81edd848b734` |
| `0x1403feec1` | `0x7cf2258acfa16e16` | `-0x6e68f14005b6a711` | `-0x63e8b92224baeabb` | `-0xe89344ac9a3f983` |
| `0x1403c58b7` | `-0x5a88fd0c7a2d3229` | `-0x68d14757d42de834` | `lVar1 + 0x3fe37fd480573b4e` | `-0x3ca5bb9bb160eb90` |

These are the **ROLLING KEY seeds for each virtualized function**. They mix with the handler table base and VIP to produce a unique per-function dispatch sequence.

### 5. Context save / helper functions

| Helper RVA (confirmed byte-verified) | Role |
|---|---|
| `0x14038d063` | Common VM prologue called at start of each VM handler |
| `0x14038d2b0` | **Main context-save function** — called by 2,865 handler exits. Saves all 15 GPRs + 16 XMMs + RFLAGS to context frame. |
| `0x14038d3bb` | Sub-helper of `0x14038d2b0` (invoked mid-save via push/call/pop trick) |
| `0x14038d18e` | Context-restore / helper (called near handler re-entry) |

### 6. Handler count + exit map (byte-measured)

**2,865 unique handler-exit trampolines** match the pattern:
```
LEA rsp, [rsp-0x1c0]
CALL 0x14038d2b0          ; shared context-save
AND rsp, -16              ; align
SUB rsp, 8                ; adjust
JMP target                ; next handler
```

**All 2,865 point to the SAME context-save helper** — confirming single-point VM context management.

**Target distribution:**
- 1,850 handler exits (65%) → target inside **monster section** (next VM handler)
- 1,015 handler exits (35%) → target in **`.text`** (VM-EXIT returning control to native code)

Each of the 12 VM entry-targets receives **ZERO** handler-exit arrivals — confirming they are top-level ENTRY points (native code calls IN, not VM internal transitions).

### 7. VM handler semantic clustering

Clustering by last-6-mnemonic signature at handler exit:
- **103 unique signatures** → ~100 distinct semantic opcode categories
- Top signature (1258 exits = 44%): `jmp → jmp → mov → call → lea → call` (classical handler-body end + exit prologue)
- Second (597 exits): `sub → jmp → mov → call → lea → call`
- Third (232 exits): `mov → jmp → mov → call → lea → call`

The three top signatures account for 2,087 of 2,865 exits = **73%**. Most of the VM is 3 semantic operation classes with per-site polymorphism.

Handler start signatures: **793 unique first-6-mnemonic sequences** — more polymorphism at entry (padding, dummy junk) than at exit.

### 8. VM dispatcher confirmed

Dispatch mechanism (from decompile):
```c
next_handler = *(code**)(VIP + handler_table_base + per_fn_key);
(*next_handler)();  // indirect call
```

**All indirect-jmp statistics (monster section):**
- `jmp rax` × 21,467 — primary dispatch target register
- `jmp rcx` × 4,936
- `jmp rbp` × 4,717
- `jmp rdx` × 1,513
- `jmp rsi` × 487
- `jmp rdi` × 261
- `jmp rbx` × 266 — our directly-observed dispatcher at `0x14038d576` uses this
- Various `jmp r8..r15`

Total: ~33K indirect jmp sites. VMProtect randomizes which register holds the dispatch target per handler, defeating signature-based dispatch detection.

### 9. `movabs rax, imm64` sites

**195,427 occurrences** inside monster section. These are the **encoded VM operands** — rolling-key-encoded bytecode material. Each `movabs` loads a 64-bit encoded value that becomes part of a handler's computation.

### 10. Native resolver encoded-pointer primitive

The driver at RVA `0x16a9a0` (per BishopTopG, approximate in our build at `~0x16a9xx`) is the shared native resolver. **10 direct call sites** from `.text`. 8 resolve to 5 NT exports:
- `IoGetCurrentProcess` / `PsGetCurrentProcess`
- `ExGetPreviousMode` / `PsGetCurrentThreadPreviousMode`
- `__C_specific_handler` (SEH)
- `_vsnwprintf` (4 sites)
- `_vsnprintf`

---

## What devirt would yield for each of the 12 VM entries

**Each `vm_XXX` function represents one virtualized native function.** The native semantic is encoded as:
1. A chain of VM handler calls (`handler_1 → handler_2 → ... → handler_N → vmexit`)
2. Dispatched via `*(code**)(VIP + table + key)` at each handler
3. Context stored/restored on every handler call

**Devirtualizing a VM entry means:**
- Tracing the handler chain (follow each next-handler jmp)
- Identifying each handler's semantic (what it does to `R12[offsets]` = VM registers/stack)
- Reconstructing the original x86-64 operation sequence
- Producing an LLVM IR function that represents the devirtualized behavior

**This is what Dna's `VmpDevirtualizer.Run(addr)` does for each of these 12 addresses.**

---

## Currently running

1. **Dna native dep build** — LLVM 17 at [431/5720], failed once on `rc.exe` for `clang-tidy-confusable-chars-gen`. Retried; expected ~1.5-2 hrs remaining. (Note: this one failure likely requires a cmake flag to disable clang-tools-extra.)
2. **Ghidra ExtractMore** — decompiling helper functions (`FUN_14038d063`, `FUN_14038d3bb`, `FUN_14038d18e`), dumping full function list.
3. **Ghidra ExtractVmInfo** — ✅ COMPLETE. 12 VM entry decompiles + 2 dispatcher decompiles produced at `extract/driver/ghidra/`.

---

## Next steps (automated)

1. **Wait for Dna build** OR work around clang-tidy failure (pass `-DLLVM_TOOL_CLANG_TOOLS_EXTRA_BUILD=OFF` to the LLVM superbuild config)
2. **Run Dna's `VmpDevirtualizer.Run()` against each of the 12 VM entry VAs** → produce `translatedFunction.ll` for each
3. **Hand-lift representative handlers** from the ~103 semantic clusters identified
4. **Decode the function-specific rolling-key sequences** (4 constants per function above) to reproduce the VM instruction stream

---

## Honest boundaries at this stage

**What's structurally proven:**
- VM entry point locations (12 confirmed)
- VM dispatcher mechanism (confirmed: indirect call via computed context pointer)
- Context frame base register (R12)
- Handler count (2,865 exit sites, likely ~100 unique semantic ops)
- Shared helper functions (4 confirmed)
- Dispatch register distribution across all indirect jmps

**What still needs recovery:**
- Semantic meaning of each ~100 handler classes (requires per-handler symbolic execution or Dna/Remill LLVM lift)
- Handler table contents (encoded in the 195,427 `movabs` sites — each is a rolling-key-encoded operand)
- Per-function VM instruction sequence (needs handler-chain traversal — Dna's iterative VMP translator does this)
- Original x86-64 semantics for each of the 12 virtualized functions

**ETA to full devirt:** blocked on Dna build finishing (~1-2 hrs) + first Dna run against one VM entry (~10-30 min first-time to see if it works on EAC-class VMP).
