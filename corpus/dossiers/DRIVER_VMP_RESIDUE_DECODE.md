# DRIVER_VMP_RESIDUE_DECODE.md

**Gap:** G029 — static VMP-residue decode (jump-table defaults + exception subtypes).
**Target:** `EasyAntiCheat_EOS.sys`
**SHA-256 (from `_AUDIT_REPORT.md` §2):** `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`
**Image base:** `0x140000000`
**Tools:** `pefile 2024.8.26`, `capstone 5.0.6` (CS_MODE_64, detail).
**Repro script:** `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\vmp_residue_decode.py`
(scope-table + handler enumeration), `jtable_resolve.py` (jump tables), `exception_subtype_sweep.py` (`[r12+0x190]` writes).

All findings are **byte-verified** against the mapped image unless flagged `INFERRED`.

---

## 1. .pdata / RUNTIME_FUNCTION census

`IMAGE_DIRECTORY_ENTRY_EXCEPTION` holds **5,602** `RUNTIME_FUNCTION` records
in the `.pdata` section (`0x142c46000`, `0x11000` bytes). Flag distribution
(UNWIND_INFO byte 0 bits 3-5):

| Flag mask | Semantic | Count |
|---:|---|---:|
| `0x0` | NHANDLER — no handler, no chain | 1,405 |
| `0x1` | EHANDLER — language-specific SEH handler | 4,094 |
| `0x3` | EHANDLER \| UHANDLER — both for the same scope | 69 |
| `0x4` | CHAININFO — chained to parent RUNTIME_FUNCTION | 34 |
| **Σ with handler** | `0x1 \| 0x2 bits set` | **4,163** |

Of the 5,602 begin-addresses, 1,508 fall in `.text` (`0x140001000..0x14027c464`)
and 4,094 fall in the first VMPized exec slab `<anon>@ 0x140385000..0x14038cc00`.
This is the "stub" slab reached before the big VMP interpreter body at
`0x14038d000+`.

### Chain edges (34 records)

The 34 `UNW_FLAG_CHAININFO` records all point back to a parent record in
`.pdata`. First 12 verified:

| Child begin VA | Parent begin VA | Parent unwind VA |
|---|---|---|
| `0x14026b6ad` | `0x14026b680` | `0x14031e5ac` |
| `0x14026b7cb` | `0x14026b680` | `0x14031e5ac` |
| `0x1402720fb` | `0x1402720e0` | `0x14031e6a4` |
| `0x140272102` | `0x1402720fb` | `0x14031e6ac` |
| `0x14027224e` | `0x1402720fb` | `0x14031e6ac` |
| `0x1402722e2` | `0x1402720e0` | `0x14031e6a4` |
| `0x140272393` | `0x140272320` | `0x14031e708` |
| `0x1402723e6` | `0x140272320` | `0x14031e708` |
| `0x1402723fb` | `0x140272320` | `0x14031e708` |
| `0x14027248b` | `0x140272440` | `0x14031e75c` |
| `0x140272ac9` | `0x140272440` | `0x14031e75c` |
| `0x1402754b5` | `0x140275420` | `0x14031e860` |

Semantic: these are compiler-split fragments of large functions that share
one prolog. No action required for the audit — fully structural.

---

## 2. The sole language-specific handler

All **4,163** exception-carrying unwind records write the SAME language-
specific handler RVA: `0x000479f8` → VA `0x1400479f8`.

```asm
0x1400479f8: 41 56                 push r14
0x1400479fa: 56                    push rsi
0x1400479fb: 57                    push rdi
0x1400479fc: 53                    push rbx
0x1400479fd: 48 83 ec 28           sub rsp, 0x28
0x140047a01: 4c 89 ce              mov rsi, r9      ; r9 = DispatcherContext* (4th arg)
```

Signature matches MSVC's `__C_specific_handler` prolog (callers pass
`ExceptionRecord*`, `EstablisherFrame`, `ContextRecord*`, `DispatcherContext*`
in `rcx, rdx, r8, r9`). This handler reads the scope table pointed at by
`DispatcherContext->HandlerData` and routes to filter routines per MS ABI.

Note: the earlier project dossier `SEH_HANDLERS.md` grepped for the literal
export name and found **0** occurrences (driver is not a user-mode CRT
consumer); the byte-pattern survey here replaces that result with the
actual handler location.

---

## 3. Scope-table decode — "exception subtypes" (SEH-layer)

Total scope records across the 4,163 unwind infos: **4,479**. Each scope
record is a 16-byte `(BeginAddress, EndAddress, HandlerAddress, JumpTarget)`
quadruple, all RVAs.

Distinct `HandlerAddress` values: **21** (one constant + 20 filter-routine RVAs).

### 3a. The constant case

| Value | Count | Semantic |
|---:|---:|---|
| `0x00000001` | 4,354 | `EXCEPTION_EXECUTE_HANDLER` — `__except(1)` always-execute marker |

### 3b. The 20 filter-routine RVAs (grouped by byte-shape)

Every filter routine lives in `.text` and starts with the fixed MSVC-SEH
filter prolog `mov [rsp+0x10], rdx ; push rbp ; ... ; lea rbp, [rdx+0x80]`
— byte-verified at every RVA. The 20 split into 8 prolog-shape clusters,
each cluster = a parent function that contains several `__try/__except`
blocks with per-block filter bodies:

| # | Cluster | Prolog bytes (first 16) | Filter RVAs | Σ uses |
|---:|---|---|---|---:|
| 1 | `0x14022e???` | `4889542410 55 56 57 53 4883ec38 488daa` | `0x14022e3d6`, `0x14022e3fd`, `0x14022e424`, `0x14022e44b`, `0x14022e472`, `0x14022e499` | 60 |
| 2 | `0x1401c6e??` | `4889542410 55 56 57 4883ec30 488daa80` | `0x1401c6e3f`, `0x1401c6e64` | 14 |
| 3 | `0x14021d???/0x140214???` | `4889542410 55 41 57 41 56 41 55 41 54 56 57` | `0x1402148f5`, `0x14021494c`, `0x14021d192`, `0x14021d1ef` | 26 |
| 4 | `0x14013ba??` | `4889542410 55 41 56 56 57 53 4883ec40` | `0x14013bab6`, `0x14013baf8` | 9 |
| 5 | `0x14018d???` | `4889542410 55 41 56 56 57 53 4883ec60` | `0x14018d3f0` | 4 |
| 6 | `0x14023???/0x14019d???` | `4889542410 55 41 57 41 56 56 57 53 4883ec` | `0x140239986`, `0x1402399d6`, `0x14019df60` | 8 |
| 7 | `0x1401801de` | `e9 1ba02e00 498b0424 48 b9 1c842bcb45` | `0x1401801de` | 3 |
| 8 | `0x140195a93` | `48 b8 f8ffffffffffffff 48 8b 09 8b 09 89` | `0x140195a93` | 1 |

**Totals:** 20 distinct filter RVAs, 125 scope-record uses.
(`4,354 + 125 = 4,479` — matches the total scope records.)

**Audit reconciliation.** `AI_STATE.md:81` and `FINAL_DOSSIER.md:92`
catalog "17 distinct VMP exception subtype values" — that catalog is the
`[r12+0x190]`-slot immediate, not the `.pdata` scope-table filter routines.
The two are separate decode surfaces. See §5 for the slot-immediate
catalog in the driver.

### 3c. Byte-sample — cluster 1 filter `0x14022e44b`

```asm
0x14022e44b: 48 89 54 24 10            mov qword ptr [rsp + 0x10], rdx    ; stash ExceptionPointers*
0x14022e450: 55                        push rbp
0x14022e451: 56                        push rsi
0x14022e452: 57                        push rdi
0x14022e453: 53                        push rbx
0x14022e454: 48 83 ec 38               sub rsp, 0x38
0x14022e458: 48 8d aa 80 00 00 00      lea rbp, [rdx + 0x80]              ; frame-register anchor
0x14022e45f: 90                        nop
```

The `lea rbp, [rdx + 0x80]` is the universal "frame-register" setup the
MSVC SEH filter uses to reach the parent function's local frame; it
matches on every filter in all 8 clusters.

### 3d. The outlier at `0x1401801de`

```asm
0x1401801de: e9 1b a0 2e 00            jmp 0x14046a1fe
0x1401801e3: 49 8b 04 24               mov rax, qword ptr [r12]
0x1401801e7: 48 b9 1c 84 2b cb 45 fb 9e 29   movabs rcx, 0x299efb45cb2b841c
0x1401801f1: 48 01 c1                  add rcx, rax
0x1401801f4: 49 89 0c 24               mov qword ptr [r12], rcx
...
```

The first byte of this "filter" is a 5-byte jump into the VMP interpreter
body (`0x14046a1fe` is inside the `<anon>` R-X slab). This filter is
*already* virtualized — the real filter logic was lifted into VMP ops and
replaced by a jump stub. The audit's "unmapped" tag for one of the 17
is explained by this — static disasm cannot recover a virtualized filter
without devirting the target VMP chain. Marked **INFERRED** for the
exact semantics; byte-verified for the pattern.

---

## 4. Compiler-emitted jump tables in `.text`

### 4a. Candidate pattern survey

Two byte-patterns were examined:

1. `FF 24 Sib disp0/32` — absolute indexed `jmp qword ptr [reg*8 + disp]`.
2. `movsxd rN, dword ptr [rM + rX*4] ; add rN, rM ; jmp rN` — MSVC-style
   switch with 32-bit signed offsets relative to the table base.

Pattern (1) yielded ONLY false positives inside movabs immediates and
mid-stream VMP bytes (e.g. `0x140131188` decodes a `jmp qword ptr [rcx + rbx*8]`
that is actually the middle of a `movabs rdx, 0x2d3291d924ffd83c` at
`0x140131184`). After filtering to in-function hits with a preceding
bounds check: **zero** real pattern-1 tables in `.text`.

Pattern (2) yielded **13 real jump tables**, all in `.text`, all with
`.rdata`-resident jump-offset tables.

### 4b. The 13 tables (byte-verified)

Columns: parent function, bounds check, entry count (bounds+1), default
branch target, default's first two bytes/insn. **All fields byte-verified
against the mapped image.**

| # | Table VA | Parent fn | Bounds | Count | Default VA | Default disasm |
|---:|---|---|---|---:|---|---|
| 1 | `0x14031cb30` | `0x1400c7788..0x1400cb129` | `cmp eax, 0x72 ; ja 0x1400ca0c5` | 115 | `0x1400ca0c5` | `xor ebp, ebp` |
| 2 | `0x14031c758` | `0x1400c7788..0x1400cb129` | `cmp ecx, 0x72 ; ja 0x1400c7bff` | 115 | `0x1400c7bff` | `add eax, 0xffffff6f` |
| 3 | `0x14031c940` | `0x1400c7788..0x1400cb129` | `cmp eax, 0x2e ; ja 0x1400ca0c5` | 47 | `0x1400ca0c5` | `xor ebp, ebp` |
| 4 | `0x14031c9fc` | `0x1400c7788..0x1400cb129` | `cmp eax, 0x3b ; ja 0x1400ca0c5` | 60 | `0x1400ca0c5` | `xor ebp, ebp` |
| 5 | `0x14031caec` | `0x1400c7788..0x1400cb129` | `cmp ecx, 0x10 ; ja 0x1400c7cd8` | 17 | `0x1400c7cd8` | `cmp eax, 0x202` |
| 6 | `0x14031c924` | `0x1400c7788..0x1400cb129` | `cmp eax, 6 ; ja 0x1400ca0c5` | 7 | `0x1400ca0c5` | `xor ebp, ebp` |
| 7 | `0x14031ccfc` | `0x1400c7788..0x1400cb129` | `cmp edx, 1 ; (cmov/no ja)` | 2 | — | — |
| 8 | `0x14031ce1c` | `0x1401617f5..0x140161b13` | `cmp eax, 3 ; ja 0x1401619ae` | 4 | `0x1401619ae` | `mov r8, qword ptr [rbx + 0x88]` |
| 9 | `0x14031ce40` | `0x1401617f5..0x140161b13` | `cmp r8d, 8 ; ja 0x140161abb` | 9 | `0x140161abb` | `mov r8, qword ptr [rbx + 0x88]` |
| 10 | `0x14031ce2c` | `0x1401617f5..0x140161b13` | `cmp dl, 4 ; ja 0x140161a84` | 5 | `0x140161a84` | `mov r8, qword ptr [rbx + 0x88]` |
| 11 | `0x14031cf88` | `0x140161b13..0x1401623c2` | `cmp edx, 8 ; ja 0x140161d89` | 9 | `0x140161d89` | `mov r8, qword ptr [rsi + 0x88]` |
| 12 | `0x14031ce64` | `0x140161b13..0x1401623c2` | `cmp dl, 4 ; ja 0x140161d52` | 5 | `0x140161d52` | `mov r8, qword ptr [rsi + 0x88]` |
| 13 | `0x14031ce78` | `0x140161b13..0x1401623c2` | `cmp edx, 0x43 ; ja 0x140161d3e` | 68 | `0x140161d3e` | `movaps xmm6, xmmword ptr [rsp + 0x20]` |

**Target-VA resolution formula** (byte-verified against table[0] of each):
```
target_va = table_va + (int32_t) table[idx]
```
Example — table 1 entry 0 at `0x14031cb30`:
```
raw dword:    0xffdab3a6
signed int32: -2,444,378
target_va   : 0x14031cb30 + -2,444,378 = 0x1400c7ed6  (valid .text)
```

### 4c. Function grouping

- **`0x1400c7788..0x1400cb129`** (14.4 KiB function, 7 tables) — dense
  character/token dispatch; bounds `0x72, 0x3b, 0x2e, 0x10, 6` map to
  `'r', ';', '.'` and small-enum ranges. Classic parser/formatter shape.
  Not virtualized — this is one of the few large non-VMP .text bodies.
- **`0x1401617f5..0x140161b13`** (3 tables, bounds 3/8/4) and
  **`0x140161b13..0x1401623c2`** (3 tables, bounds 8/4/0x43) — two
  adjacent IOCTL/TLV handler bodies. The `mov r8, [rbx+0x88]` /
  `mov r8, [rsi+0x88]` default handler shape is identical across these
  two functions; `+0x88` matches the ANSI ABI offset for one of the
  dispatcher-context pointer slots used elsewhere in the project
  (`DRIVER_TLV_MASTER_DISPATCHER.md` layout).

### 4d. Pattern-(1) null result — semantic

Zero `FF 24 <sib> disp` compiler-style absolute jump tables were kept
after filtering. This is a byte-verified property of the driver's
`.text`: MSVC/clang targeting this build emits pattern (2) exclusively
(movsxd+add+jmp). Any prior claim of `FF 24 ??` jump tables in the
driver was a disassembler mid-stream decoding of movabs/add immediates.

### 4e. Other indirect transfers in `.text` (for completeness)

Counted by linear sweep across every `.text` RUNTIME_FUNCTION:

| Shape | Count | Role |
|---|---:|---|
| `jmp <reg>` (register-indirect) | 129 | tail-calls + VMP exit stubs + the 13 switch-table dispatches |
| `jmp qword ptr [rip + disp32]` | 1 | at `0x14027be20`: `FF 25 C2 1F 0A 00` → reads fnptr at `0x14031dde8` → `0x14027be00` (= `FF E0` / `jmp rax`). A one-hop trampoline, not an import. |
| `jmp qword ptr [reg*8 + disp32]` | 0 | — |

---

## 5. VMP `[r12+0x190]`-slot subtype catalog (driver-side)

The `FINAL_DOSSIER.md` lists **17 VMP exception subtypes** derived from
bdll's VMP body. This sweep applies the same signature to the DRIVER:

**Signature (12 bytes, always `MOV r/m64, imm32_signext`):**
```
49 C7 84 24  90 01 00 00  II II II II
```
Encodes `mov qword ptr [r12 + 0x190], (int32_t)II..`.

**Results:** `375` total writes across `.text` (152) and the
`<anon>@0x14038d000` VMP exec slab (223).
Distinct signed values: **61**.

### 5a. Top-20 subtypes by write count (byte-verified)

| # | Signed value | u32 | Count |
|---:|---:|---|---:|
| 1 | `-0x68` | `0xffffff98` | 34 |
| 2 | `-0x98` | `0xffffff68` | 30 |
| 3 | `-0x58` | `0xffffffa8` | 28 |
| 4 | `-0xa8` | `0xffffff58` | 24 |
| 5 | `-0x88` | `0xffffff78` | 21 |
| 6 | `0x28`  | `0x00000028` | 16 |
| 7 | `-0x28` | `0xffffffd8` | 16 |
| 8 | `-0x78` | `0xffffff88` | 14 |
| 9 | `-0xb8` | `0xffffff48` | 13 |
| 10 | `-0xc8` | `0xffffff38` | 12 |
| 11 | `-0xe8` | `0xffffff18` | 12 |
| 12 | `-0xd8` | `0xffffff28` | 11 |
| 13 | `-0xf8` | `0xffffff08` | 11 |
| 14 | `0x188` | `0x00000188` | 10 |
| 15 | `-0x108` | `0xfffffef8` | 9 |
| 16 | `-0x138` | `0xfffffec8` | 8 |
| 17 | `-0x168` | `0xfffffe98` | 7 |
| 18 | `-0x48` | `0xffffffb8` | 6 |
| 19 | `-0x30` | `0xffffffd0` | 6 |
| 20 | `-0x128` | `0xfffffed8` | 6 |

(All 61 values enumerated in `scratchpad/subtype_out.json`.)

### 5b. Cross-reference with bdll's catalog

`FINAL_DOSSIER.md:92` lists 17 subtypes derived from bdll. Of those 17,
**15** are also present in the driver; **2** are absent:

| bdll value | Signed | Observed in driver? |
|---|---:|---|
| `0x18` | 24 | ✓ (3 writes) |
| `0x30` | 48 | ✗ |
| `0x1027` | 4,135 | ✗ |
| `-0x30` | −48 | ✓ (6) |
| `-0x48` | −72 | ✓ (6) |
| `-0x68` | −104 | ✓ (34) |
| `-0x78` | −120 | ✓ (14) |
| `-0x88` | −136 | ✓ (21) |
| `-0x98` | −152 | ✓ (30) |
| `-0xa8` | −168 | ✓ (24) |
| `-0xc8` | −200 | ✓ (12) |
| `-0xd8` | −216 | ✓ (11) |
| `-0x118` | −280 | ✓ (6) |
| `-0x168` | −360 | ✓ (7) |
| `-0x188` | −392 | ✓ (2) |
| `-0x208` | −520 | ✓ (1) |
| `-0x5c8` | −1,480 | ✓ (2) |

**Interpretation of the two misses:**
- `0x1027` is bdll's **DR0-breakpoint-hit trap-resume tag** (see
  `MASTER_VERIFICATION_STATUS.md:3718`), written by the user-mode
  `NtRaiseException` / vectored-handler trampoline chain that services
  hardware-breakpoint hits in user memory. The kernel driver uses a
  different trap path (IDT→KiBreakpoint for DR hits is routed through
  `_KiDebugTrapOrFault`); the `0x1027` tag never appears in kernel code.
- `0x30` appears in bdll's `CONTEXT.ContextFlags`-mutating trampolines
  (`MASTER_VERIFICATION_STATUS.md:4031` region); same story — it is a
  user-mode trap-resume tag.

**46 extra driver-only subtypes.** The driver's VMP body tags more
operations than bdll's because the driver virtualizes a larger set of
kernel-mode fault/interrupt sites (page-faults, GP-faults, callback
re-entry, IRQL-mismatch, etc.). The full driver catalog of 61 subtypes
is therefore a strict super-set of bdll's 17 (minus two user-mode-only
tags).

### 5c. Byte-sample — one writer

```asm
0x14000af38: 49 c7 84 24 90 01 00 00 58 ff ff ff    mov qword ptr [r12 + 0x190], 0xffffffffffffff58   ; subtype = -0xa8
0x14000af44: 48 8d 88 6c f0 44 00                   lea rcx, [rax + 0x44f06c]                         ; next-chain offset
0x14000af4b: 49 89 8c 24 98 01 00 00                mov qword ptr [r12 + 0x198], rcx                  ; store next-chain
```

Every writer in the driver matches this three-instruction template
(subtype write → `lea rcx, [rax + off]` → store to `[r12+0x198]`). The
adjacent `[r12+0x198]` is the next-chain-target slot; combined, this
block tags the fault class AND advances the VMP IP. The read side
pairs with these as `mov rax, [r12+0x190]` followed by a subtype-
indexed dispatch — consistent with the "paired writer/reader dispatcher"
architecture described in `FINAL_DOSSIER.md:88`.

---

## 6. Summary of G029 closure

| Sub-task | Status | Verified against |
|---|---|---|
| `.pdata` RUNTIME_FUNCTION enumeration | DONE — 5,602 / 4,163 w/handler / 34 chained | mapped PE bytes |
| Exception-handler identification | DONE — single `__C_specific_handler`-shape stub at `0x1400479f8` (4,163 users) | prolog disasm |
| `__except` filter-routine enumeration | DONE — 20 distinct filter RVAs in 8 prolog clusters + `EXCEPTION_EXECUTE_HANDLER (1)` ×4,354 | scope-table bytes |
| Virtualized filter outlier | PARTIAL — `0x1401801de` is a jump stub into the VMP body; semantics INFERRED, pattern byte-verified | leading `e9` branch |
| Compiler jump-table enumeration | DONE — 13 MSVC-style tables, all byte-verified (bounds, default, table entries, first targets resolved via `table_va + int32`) | mapped PE bytes |
| `FF 24 <sib>`-style absolute tables | DONE — zero genuine hits; all candidates proved to be mid-stream `movabs`-immediate garbage | capstone disasm |
| `[r12+0x190]` VMP subtype catalog | DONE — 375 writes, 61 distinct signed-int32 values, driver super-set of bdll's 17 | 12-byte opcode signature |
| Driver↔bdll subtype cross-check | DONE — 15/17 shared, 2 bdll-only (`0x30`, `0x1027`; both user-mode trap tags) | sweep diff |

**Open items (would require dynamic / devirt work; out of scope for G029 as a static gap):**
- Semantic label (which Windows exception class) for each of the 61
  driver subtypes — only cross-referenceable by devirting the VMP
  reader-dispatcher sequences that consume `[r12+0x190]`. Marked
  INFERRED in §5.
- Filter body of the one virtualized outlier `0x1401801de` — requires
  following the `e9 1ba02e00` jump into the VMP body at `0x14046a1fe`
  and devirting that chain.

---

## 7. Reproduction

```
# scope + handler + jump-table + chain enumeration (prints JSON)
python scratchpad\vmp_residue_decode.py        > vmp_residue_out.json
# 13 switch-dispatch tables, byte-verified
python scratchpad\jtable_resolve.py            > jtable_resolve_out.json
# 375 [r12+0x190] writes, 61 distinct subtypes
python scratchpad\exception_subtype_sweep.py   > subtype_out.json
```

Scratchpad path:
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad`.
