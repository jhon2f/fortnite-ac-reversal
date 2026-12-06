# Driver — all store sites that populate `[r12+0xc0]` (VMP dispatcher base)

**Gap:** G007 (HIGH)
**Date:** 2026-12-05
**Target PE:** `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
**SHA256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`
**File size:** 46,171,808 B
**ImageBase:** `0x140000000`
**Tooling:** pefile + capstone (CS_ARCH_X86 / CS_MODE_64, `detail = True`)
**Script:** `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\find_r12_c0_stores.py`

## 0. TL;DR

Two store sites feed `[r12+0xc0]` (the dispatcher-base slot that every
primary/alt VM handler reads via `add rcx, qword ptr [r12+0xc0]`). Each
is byte-verified against the raw PE.

| # | VA | Dispatcher | Instruction (rsp-view) | Resolves to | Value written |
|---|---|---|---|---|---|
| 1 (known, first) | `0x14038D183` | PRIMARY (inner helper `0x14038D171`) | `mov qword ptr [rsp+0xe0], rbx` | `[r12+0xc0]` | `0x140003DC3` (derived: `0x14038d0d7 - 0x389314`) |
| 2 (**new**, second) | `0x14038D321` | ALT (dispatcher body `0x14038D2B0`) | `movups xmmword ptr [rsp+0xc8], xmm14` | `[r12+0xc0]..[r12+0xcf]` | caller-supplied `xmm14` (low 8 bytes become the dispatcher base) |

**There is NO direct `mov [r12+0xc0], <reg>` in the driver.** All 8,633
instructions that reference `[r12+0xc0]` do so as a memory-source operand
(`op_idx != 0`) — they are handler reads, not stores. The two store
sites both write through the rsp view, then the dispatcher pins
`r12 = rsp+8` via `lea` (so `[r12+0xc0]` = `[rsp+0xc8]` in the
dispatcher's own rsp view).

## 1. Scope + method

- Disassembled every executable PE section:
  - `.text`              VA `0x140001000`  size `0x27b464`      17,633 insns
  - unnamed exec head    VA `0x140385000`  size `0x7c00`           141 insns
  - VMP exec region      VA `0x14038D000`  size `0x28b8400`  6,739,774 insns
- **Stage A:** collected every instruction whose destination operand
  (`op_idx == 0`) is a memory operand with `base = R12` and
  `disp = 0xC0`.
- **Stage B:** inside the known PRIMARY / ALT dispatcher ranges,
  collected every destination memory operand with `base = RSP` whose
  displacement satisfies the offset equations that would make it alias
  `[r12+0xc0]` after the dispatcher's final `lea r12, [rsp+8]`.

## 2. Offset-algebra used for Stage B (verified against both dispatchers)

Both dispatchers end with the same instruction:

```
lea r12, [rsp+8]            ; bytes: 4c 8d 64 24 08
                            ; PRIMARY: VA 0x14038D16B   ALT: VA 0x14038D3B5
```

Let `E` = the dispatcher's entry rsp (the rsp value at its first
instruction, i.e. after the `call` that reached it). Both dispatchers
have a **net-zero push/pop delta** at the time of the `lea r12`
(push/pushfq/pop/pop followed by a lone push/pop pair that cancels, then
a call-into-helper-returning), so at the `lea r12` instruction
`rsp == E` and therefore:

```
r12 == E + 8
[r12 + 0xC0] == [rsp(dispatcher_body) + 0xC8] == E + 0xC8
```

Inside each helper (`0x14038D171` or `0x14038D3BB`), the call that
reached the helper plus the helper's own two pushes put
`helper_rsp == E - 24`, so

```
[helper_rsp + 0xE0] == E + 0xC8 == [r12 + 0xC0]   (PRIMARY helper)
[helper_rsp + 0xD8] == E + 0xC0 == [r12 + 0xB8]   (ALT helper — NOT 0xc0)
```

This is the key correction to `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`:
V5 states the ALT helper's `mov [rsp+0xd8], rbx` lands at `[r12+0xc0]`;
by byte-level stack math it actually lands at `[r12+0xb8]`. The ALT
dispatcher's `[r12+0xc0]` is written by the subsequent xmm14 movups in
the dispatcher body — site #2 below.

## 3. STORE #1 — PRIMARY helper (known, re-verified)

- **VA:** `0x14038D183`
- **File offset:** `0x33A983`
- **Bytes (8):** `48 89 9c 24 e0 00 00 00`
- **Disassembly:** `mov qword ptr [rsp + 0xe0], rbx`
- **Semantics:** `rbx = return_addr(0x14038D0D7) + imm32_sx(0xFFC76CEC)`
  `= 0x14038D0D7 - 0x389314 = 0x140003DC3` (the shared VMP dispatcher
  base — invariant under ASLR because both operands relocate in step).
- **Lands at:** `[r12 + 0xc0]` after the PRIMARY dispatcher's
  `lea r12, [rsp+8]`.
- **Clobbering check:** the subsequent `movups [rsp+0xd0], xmm14` at
  `0x14038D0D7` (bytes `44 0f 11 b4 24 d0 00 00 00`) writes
  `E+0xd0 .. E+0xdf`. The helper write occupies `E+0xc8 .. E+0xcf`. No
  overlap. V5's "primary sub value is clobbered by xmm14" claim is
  byte-refuted.

Primary dispatcher context (`DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md`
already carved it; this gap only confirms the first store survives):

```
0x14038D0D2  call    0x14038D171      ; e8 9a 00 00 00
0x14038D0D7  movups  [rsp+0xd0], xmm14 ; 44 0f 11 b4 24 d0 00 00 00
0x14038D0E0  movups  [rsp+0xe0], xmm6  ; 0f 11 b4 24 e0 00 00 00
...
0x14038D16B  lea     r12, [rsp+8]      ; 4c 8d 64 24 08
0x14038D170  ret

helper:
0x14038D171  push rax; push rbx
0x14038D173  mov rax, 0xffffffffffc76cec    ; 48 c7 c0 ec 6c c7 ff
0x14038D17A  mov rbx, [rsp+0x10]            ; = 0x14038d0d7 (retaddr)
0x14038D17F  lea rbx, [rbx+rax]             ; = 0x140003DC3
0x14038D183  mov [rsp+0xe0], rbx            ; <-- STORE #1
0x14038D18B  pop rbx; pop rax; ret
```

## 4. STORE #2 — ALT dispatcher body (new, byte-verified)

- **VA:** `0x14038D321`
- **File offset:** `0x33AB21`
- **Bytes (9):** `44 0f 11 b4 24 c8 00 00 00`
- **Disassembly:** `movups xmmword ptr [rsp + 0xc8], xmm14`
- **Operand size:** 16 bytes (writes `[rsp+0xc8] .. [rsp+0xd7]`).
- **Lands at:** `[r12+0xc0] .. [r12+0xcf]` after the ALT dispatcher's
  `lea r12, [rsp+8]` at `0x14038D3B5`.
- **Value written:** caller's saved `xmm14` register (whatever the
  caller placed there before `call 0x14038D2B0`). The ALT dispatcher
  does **not** derive the base itself; it pass-throughs the caller's
  `xmm14`.
- **Low-qword significance:** every ALT handler reads
  `qword ptr [r12+0xc0]` (the 8-byte low half of the xmmword written
  here) as `add rcx, [r12+0xc0]`.

Alt dispatcher context (`DRIVER_VMP_ALT_DISPATCHER_DEEP.md` already
carved it; this gap identifies the actual dispatcher-base store):

```
0x14038D31C  call    0x14038D3BB      ; alt helper (writes [r12+0xb8], NOT 0xc0)
0x14038D321  movups  [rsp+0xc8], xmm14 ; <-- STORE #2  (bytes 44 0f 11 b4 24 c8 00 00 00)
0x14038D32A  movups  [rsp+0xd8], xmm6  ; 0f 11 b4 24 d8 00 00 00
...
0x14038D3B5  lea     r12, [rsp+8]      ; 4c 8d 64 24 08
0x14038D3BA  ret

helper (writes the derived 0x140003DC3 at the WRONG slot vs [r12+0xc0]):
0x14038D3BB  push rax; push rbx
0x14038D3BD  mov rax, 0xffffffffffc76aa2    ; 48 c7 c0 a2 6a c7 ff   = -0x38955E
0x14038D3C4  mov rbx, [rsp+0x10]            ; = 0x14038d321 (retaddr)
0x14038D3C9  lea rbx, [rbx+rax]             ; = 0x140003DC3
0x14038D3CD  mov [rsp+0xd8], rbx            ; <-- writes [r12+0xB8], NOT [r12+0xc0]
0x14038D3D5  pop rbx; pop rax; ret
```

### 4.a Secondary artefact — the ALT helper writes a sibling slot

- **VA:** `0x14038D3CD`
- **Bytes (8):** `48 89 9c 24 d8 00 00 00` → `mov [rsp+0xd8], rbx`
- **Stack math (two pushes inside helper):**
  `rsp = E_alt - 24` → write at `E_alt - 24 + 0xd8 = E_alt + 0xc0`
  = `[r12 + 0xb8]` after `lea r12, [rsp+8]`.
- **Value:** same derived `0x140003DC3` as the primary helper.
- **Consumer:** none of the 8,633 `[r12+0xc0]` reads see this value;
  handlers that read `[r12+0xb8]` would (search those separately if
  needed). It is **not** a store to `[r12+0xc0]`; prior corpus (V5)
  mis-mapped the offset. Flagged as pre-existing modeling error, not a
  new one introduced here.

## 5. STAGE A result — no literal r12-base stores exist

The driver contains 8,633 instructions with a memory operand
`[r12 + 0xc0]`. Classifying by operand position:

- `op_idx == 0` (destination = store candidate): **0 instructions**.
- `op_idx != 0` (source   = load / read):         **8,633 instructions**.

Representative read (handler prologue, `add rcx, [r12+0xc0]`,
encoding `49 03 8c 24 c0 00 00 00`):

```
0x14000adb1  add rcx, qword ptr [r12 + 0xc0]   ; 49 03 8c 24 c0 00 00 00
0x14000aec6  add rcx, qword ptr [r12 + 0xc0]
0x14000af19  add rcx, qword ptr [r12 + 0xc0]
...
```

Conclusion: every write to `[r12+0xc0]` happens through the rsp view
*before* the dispatcher binds `r12 = rsp + 8`. That constrains the
search space to a 0x320-byte window at
`0x14038D063 .. 0x14038D3D7`, which Stage B exhausts.

## 6. What this changes

1. `_AUDIT_REPORT.md` §4/§9 items 6 and item 4 of §4's findings
   (the "primary chains' base derivation is unclear" question) are now
   resolved:
   - **Primary** `[r12+0xc0]` = derived `0x140003DC3` from the primary
     helper's return-address arithmetic. Not clobbered by xmm14.
   - **Alt** `[r12+0xc0]` = low 8 bytes of caller-supplied `xmm14`.
     The alt helper's derived value lives at `[r12+0xb8]`, not
     `[r12+0xc0]`, so it is NOT consumed by the standard
     `add rcx, [r12+0xc0]` handler prologue.
2. `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md` line 30 ("`mov [rsp+0xd8],
   rbx` ; → context slot `[r12+0xc0]`") is byte-refuted: the alt
   helper's write is `[r12+0xb8]`, as verified by push-count stack
   math.

## 7. Next investigations (out of scope for G007 but worth noting)

- Identify the alt-dispatcher caller(s) that set `xmm14 = 0x140003DC3`
  before `call 0x14038D2B0`. The ALT chain's correctness hinges on
  this caller contract.
- Locate any handler that reads `[r12+0xb8]` — that is where the
  ALT helper's derived `0x140003DC3` would be consumed, if anywhere.
  Based on the handler-prologue uniformity documented in
  `VMP_PRIMARY_HANDLER_SPINE.md` (`add rcx, [r12+0xc0]`), no standard
  handler reads `[r12+0xb8]`; the ALT helper's write may be dead or
  reserved for a specialized micro-op.

## 8. Reproducibility

Re-run with:

```
python C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\find_r12_c0_stores.py
```

Expected tail output (byte-exact):

```
STAGE A — literal [r12+0xc0] stores (op_idx == 0)
  (no instruction in the driver writes directly to [r12+0xc0] via r12 base ...)
  (total [r12+0xc0] READS across driver: 8633)

STAGE B — rsp-relative writes inside dispatcher ranges that resolve to [r12+0xc0]
  [KNOWN] [PRIMARY:helper] 0x000000014038d183 mov      qword ptr [rsp + 0xe0], rbx   bytes=48899c24e0000000 (op_size=8)
  [NEW]   [ALT:body]       0x000000014038d321 movups   xmmword ptr [rsp + 0xc8], xmm14 bytes=440f11b424c8000000 (op_size=16)

VERDICT
  first store (known, byte-verified): 0x14038d183  mov qword ptr [rsp + 0xe0], rbx     [PRIMARY:helper]
  second store (new, byte-verified):  0x14038d321  movups xmmword ptr [rsp + 0xc8], xmm14  [ALT:body]
```
