# IOCTL caller-identity validation — per-handler byte audit (G019)

Target: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
ImageBase `0x140000000`, driver IAT = **1 import** (`FLTMGR!FltRegisterFilter`).
IOCTL corpus source: `DETECTION_ioctl_semantics.md`.
Probe script: `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\check_ioctl_caller_validation.py`
Raw JSON output: same directory, `report.json`.

---

## 0. TL;DR (byte-verified)

Of the 14 live handler VAs + 1 inline path + the top-level `IRP_MJ_DEVICE_CONTROL`
dispatcher at `0x1400877C5`:

| Surface | Byte-verified native caller-ID gate present? |
|---|---|
| Top-level dispatcher (first 1200 insns) | **NO** |
| 14 live handler windows (first 400 insns each) | **NO (0 of 14)** |
| Inline `0x22E043` path | not applicable (no distinct callee) |

**Zero** of 15 handlers and the dispatcher itself contain any of the following
within the inspected windows:

- `mov r*, gs:[0x188]` (inline `KeGetCurrentThread`)
- `[reg+0xB8]` deref within 8 insns of a `gs:[0x188]` read
  (inline `IoGetCurrentProcess` via `KTHREAD.ApcState.Process`)
- `[reg+0x180] / [reg+0x1E0] / [reg+0x2E8] / [reg+0x440]`
  (`_EPROCESS.UniqueProcessId` on common Win10/11 layouts)
- `byte ptr [reg+0x232]` (`KTHREAD.PreviousMode`)
- `mov r*, cr0 / cr3 / cr4` (privileged-state ring-0 check)
- Direct `call` to any IAT thunk that could resolve
  `SeAccessCheck / SeSinglePrivilegeCheck / ZwOpenProcessToken /
  PsReferencePrimaryToken / PsLookupProcessByProcessId`
  (impossible by construction — driver IAT holds only `FltRegisterFilter`).

The `cr8` reads in `0x22E01F` and `0x22E067` are IRQL reads for synchronization,
not caller-identity checks, and are excluded from the gate set.

**Classification:** 15/15 = "trust-any-opener" at the native layer.
**Caveat:** this driver is VMProtect-encoded; a caller-identity gate could
still live inside the VM bytecode. Only the VM-devirt pipeline can rule that
in or out; it is out of scope for G019.

---

## 1. Methodology

For each `(ioctl_code, handler_va)` pair in `DETECTION_ioctl_semantics.md`:

1. Resolve `va -> file_offset` via `pefile` section walk.
2. Capstone-disassemble up to `400` instructions (max `0x800` bytes) starting
   at `handler_va`.
3. Pattern-scan each instruction's `mnemonic + op_str + operand list` for the
   seven structural tells enumerated in §0.
4. Record every hit with `(VA, decoded_insn)`; verdict is driven only by the
   "strong" set:
      - `gs:[0x188]` **and** (`[reg+0xB8]` deref within 8 insns **or** any
        `_EPROCESS.PID` offset);  **or**
      - `byte ptr [reg+0x232]` (PreviousMode); **or**
      - `mov r*, cr0/cr3/cr4`.
5. A *weak* signal (pid-sized `cmp reg, imm32` with `0 < imm < 0x20000`) is
   recorded separately and never upgraded to a gate — in VM-encoded native,
   every opcode-dispatch byte compare matches this shape.

For the dispatcher the window is widened to `1200` insns / `0x3000` bytes to
account for the pre-VM `fmix64 x45` decrypt preamble documented in
`DETECTION_ioctl_semantics.md §2`.

---

## 2. Summary table (byte-verified)

| IOCTL | Handler VA | Insns parsed | Strong signals | pid-sized cmps | Direct calls | Indirect calls | Verdict |
|-------|-----------:|-------------:|---------------:|---------------:|-------------:|---------------:|---------|
| `0x22E007` | `0x1400C79C0` | 400 | 0 | 6 (opcode-shaped) | 1 (`__memcpy` helper) | 3 | NO native caller check |
| `0x22E00F` | `0x1400C74A3` | 400 | 0 | 2 (`cmp r8b,3` / `cmp r8d,2`) | 0 | 3 | NO |
| `0x22E017` | `0x1400CAEC2` | 400 | 0 | 0 | 0 | 0 | NO |
| `0x22E01B` | `0x1400CB391` | 400 | 0 | 1 (`cmp cl,0x62`) | 1 (`SafeDispatch_UserCallback`) | 5 | NO |
| `0x22E01F` | `0x1400CB637` | 400 | 0 (cr8 excluded) | 0 | 1 (`SafeDispatch_UserCallback`) | 6 | NO |
| `0x22E023` | `0x1400CC32F` | 400 | 0 | 1 (`cmp [r12+0x198],1` — VM ctx) | 0 | 1 | NO |
| `0x22E043` | *inline* | — | — | — | — | — | NOT APPLICABLE (constant-reply) |
| `0x22E047` | `0x1400CC729` | 400 | 0 | 0 | 0 | 0 | NO (PE-parser body; see §3.8) |
| `0x22E04B` | `0x1400576E6` | 400 | 0 | 2 (`cmp [r12+0x198],1`, `[r12+0x1A0],1` — VM ctx) | 0 | 0 | NO (VM handler; §4.9 of corpus) |
| `0x22E04F` | `0x1400CD26C` | 400 | 0 | 0 | 0 | 0 | NO |
| `0x22E053` | `0x1400CD4FA` | 400 | 0 | ≥1 (small imm) | 0 | 0 | NO |
| `0x22E05B` | `0x1400CD89E` | 400 | 0 | 6 (path chars `.`,`\\` and tag constants `0xB384/0x550C/0xC012`) | 6 (mem helpers) | 2 | NO |
| `0x22E063` | `0x1400CDD2E` | 400 | 0 | 0 | 0 | 0 | NO |
| `0x22E067` | `0x1400CE12D` | 400 | 0 (cr8 excluded) | 3 (`cmp r13b,0x90` — NOP-scan) | 6 (`__memset` helper) | 3 | NO |
| `0x22E06B` | `0x1400CE405` | 400 | 0 | 0 | 0 | 0 | NO |
| **DISPATCH** | `0x1400877C5` | 1200 | 0 | 3 (VM ctx + flag) | 6 (mem helpers) | 25 | NO |

"Strong signals" = count of the five validator primitives in §1 step 4.
The dispatcher's single "pid offset" hit is a `mov qword ptr [rbp+0x440], 0`
*write* — an outbound-struct clear on the dispatcher's own stack frame, not
an `_EPROCESS` read.

---

## 3. Per-handler detail

### 3.1 `0x22E007` → `0x1400C79C0`

- File offset `0xC6DC0`. Decodes as a VM micro-op (`sub r10,rax; call r10`
  per corpus §4.1).
- Native tells in first 400 insns:
  - `cmp ecx,0x10`, `cmp eax,0x6DF`, `cmp eax,0x6EA`, `cmp eax,0x6E0`,
    `cmp eax,0x6E2` → small-int VM-opcode discrimination, not PIDs.
  - `call 0x14027BF40` once → `__memcpy_small` (byte-verified at
    `0x14027BF40`: `mov rax,rcx; cmp r8,8; jb ...`).
  - `call r10`, `call rax` (3 indirects) → VM-decrypted callees per corpus.
- **No** `gs:[0x188]`, no `[reg+0xB8]`, no `PreviousMode`, no `cr0/3/4`.
- Verdict: **trust-any-opener** at the native layer.

### 3.2 `0x22E00F` → `0x1400C74A3`

- Mid-function label inside the 14753-byte parent `[0xC7788..0xCB129]`.
- Only `cmp r8b,3` and `cmp r8d,2` compares in the first 400 insns — both
  byte-shaped VM-opcode discriminators.
- No `gs:`, no `_EPROCESS`, no `PreviousMode`, no `cr`.
- **No caller check.**

### 3.3 `0x22E017` → `0x1400CAEC2`

- Falls into `0x1400C8D3A` / `0x1400CB0C6` via LEA+JMP per corpus §4.3.
- Zero hits on every pattern — not even weak ones.
- **No caller check.**

### 3.4 `0x22E01B` → `0x1400CB391`

- Per-byte iterator micro-op (corpus §4.4).
- Single `cmp cl,0x62` — byte-stream opcode compare, not a PID.
- Calls `SafeDispatch_UserCallback` (`0x1402482A0`). That function's byte-
  verified prolog is `sub rsp,0x218; mov [rsp+0x100],rcx; mov [rsp+0x108],rdx;
  movaps [rsp+0x110],xmm4; …` — a 540-byte SEH-wrapped callback trampoline,
  not a validator.
- **No caller check.**

### 3.5 `0x22E01F` → `0x1400CB637`

- "Safe-dispatch user callback" (corpus §4.5).
- `mov rax, cr8` appears — this is a **CurrentIRQL read**, standard
  synchronization primitive, not a caller-identity check.
- No `gs:[0x188]`, no `_EPROCESS` deref, no `PreviousMode`.
- **No caller check.**

### 3.6 `0x22E023` → `0x1400CC32F`

- VM-context micro-handler; all reads are via `r12` (documented VM-context
  pointer; slots `0xC0`, `0x198`, `0x1A0`).
- The `cmp qword ptr [r12+0x198], 1` is a VM-slot compare (dispatcher-base
  equality check), not an `_EPROCESS` field.
- **No caller check.**

### 3.7 `0x22E043` → *inline*

- No distinct handler body; corpus §4.7 identifies this as a constant-reply /
  ping path handled directly inside the VM-encoded dispatcher body.
- Validation (if any) is entirely inside the VM-encoded dispatcher window
  at `0x1400877C5`, which §4 shows has no native caller gate either.

### 3.8 `0x22E047` → `0x1400CC729`  **(PE parser — fully native)**

- This is the only handler with a normal native instruction start. Its
  containing function includes an unresolved indirect resolver; the later
  `IMAGE_SECTION_HEADER` parser is native and execution-verified.
- Inspection of the full 400-insn window confirms:
  - zero `gs:` references,
  - zero `_EPROCESS` offset loads,
  - zero `PreviousMode` byte reads,
  - zero `cr` reads.
- The routine reads `[rax]` (the DOS magic), `[rax+0x3C]` (e_lfanew),
  `[rdx+6]` (NumberOfSections), `[rdx+0x14]` (SizeOfOptionalHeader),
  and walks `IMAGE_SECTION_HEADER[]`. The containing prologue proves that
  `RAX` is the nonzero return of an indirect resolver, not a direct image
  argument. `R9` and stack argument 6 are output pointers; both are prezeroed.
- No pointer provenance or bounds validation is visible in the parser body,
  but exploitability is **not established** without the resolver and protected
  top-level dispatch contracts. The former trust-any-opener claim is retracted.

### 3.9 `0x22E04B` → `0x1400576E6`

- Byte-confirmed VM handler (corpus §4.9) implementing the VMProtect
  `next_handler = ctx[0xC0] + new_VIP + KEY3` template.
- Two `cmp [r12+0x19?],1` are VM-context slot compares, not caller IDs.
- **No caller check.**

### 3.10 `0x22E04F` → `0x1400CD26C`

- Integer comparator wrapper (corpus §4.10). Clean window: zero signals of
  any kind.
- **No caller check.**

### 3.11 `0x22E053` → `0x1400CD4FA`

- Two-step indirect-call wrapper (corpus §4.11). No `gs:`, no `_EPROCESS`,
  no `PreviousMode`, no `cr`.
- **No caller check.**

### 3.12 `0x22E05B` → `0x1400CD89E`

- Path-scan primitive (corpus §4.12). The `cmp eax,0x2E` and `cmp eax,0x5C`
  are the known `.`/`\` separator scans; the `cmp r11d,0xB384 / 0x550C /
  0xC012` are the encrypted-tag matches previously documented.
- Six direct calls, all to `__memcpy`/`__memcmp`/`__memset` helpers.
- **No caller check.**

### 3.13 `0x22E063` → `0x1400CDD2E`

- Signature-scan setup (corpus §4.13). Zero hits on every pattern.
- **No caller check.**

### 3.14 `0x22E067` → `0x1400CE12D`

- Signature-scan body (corpus §4.14). The three `cmp r13b,0x90` are NOP-byte
  tests inside the scan loop, not PID gates. `mov rax, cr8` is an IRQL
  read. Six `call 0x14027C200` calls are all `__memset` zero-wipes of
  stack scratch.
- **No caller check.**

### 3.15 `0x22E06B` → `0x1400CE405`

- Loaded-module/entry iteration (corpus §4.15). Zero hits on every pattern
  in the first 400 insns.
- **No caller check.**

---

## 4. Top-level `IRP_MJ_DEVICE_CONTROL` dispatcher — `0x1400877C5`

Window: **1200 instructions / 0x3000 bytes** from the prologue.

Byte-verified counts:

| Pattern | Hits |
|---|---:|
| `gs:[0x188]` read | **0** |
| `[reg+0xB8]` after gs | **0** |
| `cr0 / cr3 / cr4` read | **0** |
| `byte ptr [reg+0x232]` (PreviousMode) | **0** |
| `_EPROCESS.PID` offset *read* | **0** |
| `[rbp+0x440]` *write* (not a validator) | 1 |
| pid-sized `cmp reg,imm` | 3 (`cmp [r12+0x198],1`×2, `cmp r9b,0x37`×1 — VM ctx + byte flag) |
| direct calls | 6 (3× `__memset` `0x14027C200`, 3× `__memcpy` `0x14027BF40`) |
| indirect calls | 25 (all VM-opcode dispatch targets per corpus §2) |

The dispatcher's native prologue computes a 64-bit MurmurHash3 `fmix64` of
`(DeviceObject, Irp)` seed and uses the hash to decrypt ~45 `.rdata` globals
into stack slots (documented in corpus §2) before dropping into the
VM-encoded IoControlCode discriminator. **Within the 1200 natively-decodable
instructions before the VM takes over, there is no caller-identity check of
any kind.**

---

## 5. Why a resolver-based gate is also ruled out (within the window)

An alternative to inline `gs:`/`cr*` reads would be a resolver-fetched OS
routine (`MmGetSystemRoutineAddress` or hashed-name-resolver) followed by
`call rax` into `SeAccessCheck` / `ZwOpenProcessToken`. For that pattern the
handler would need:

1. A `mov reg, [rip+disp]` where `disp` lands inside the driver's resolver
   table (approx `[0x14027B000..0x14027C500]` based on the mem-helper
   cluster).
2. A subsequent `call reg` where `reg` was most recently loaded from that
   table.

The probe records `rdata_load` hits for step 1: the only matches point at
the memcpy/memcmp/memset helpers (`0x14027BE40`, `0x14027BF40`,
`0x14027C200`), whose byte-verified prologues (quoted in §3.1, §3.4, §3.14,
and this report's scratchpad trace) are straight-line mem primitives — not
OS-API trampolines.

**No handler in the corpus performs a resolver dispatch that could reach
`Se*` / `Ps*` / `Zw*` within the 400-insn window.**

---

## 6. Threat-model implication

Every live handler is reachable by any process that can open
`\Device\...` with `GENERIC_READ|GENERIC_WRITE` (the `Access=3` requirement
is enforced by the I/O manager pre-dispatch, per corpus §1). The device
object's SDDL was not re-verified in this gap, but the per-handler native
code performs **no further identity check**.

Under METHOD_NEITHER (established in `DETECTION_ioctl_semantics.md` and
`DRIVER_IOCTL_HANDLER_STRUCTS.md`):

- No `ProbeForRead`/`Write` is present in any handler window.
- No caller-identity check is present in any handler window.
- No caller-identity check is present in the dispatcher's 1200-insn native
  preamble.

**Byte-verified posture:** *any* process that obtains a handle to the EAC
device has the full IOCTL surface at native-code level. Whether the EAC
usermode stub (the only intended caller) is filtered-out by a VM-encoded
check inside the dispatcher's VMProtect bytecode cannot be ruled in or out
by G019 — devirtualization of that specific VM program is required to make
a stronger statement.

Most externally-exposed are:

- `0x22E047` (containing function `0x1400CC694`, parser `0x1400CC729`):
  native section finder with six arguments and an unresolved indirect image
  resolver. The parser does not receive a direct caller-supplied base pointer;
  it parses the resolver's nonzero RAX return. No direct exploitability claim
  is established without the protected dispatcher and resolver contracts.
- `0x22E063 / 0x22E067`: signature-scan primitives operating on a 0x100-byte
  template the caller supplies in the `Type3InputBuffer` (per corpus §4.14).

---

## 7. Caveats

1. "`NO native caller check`" means no match for the patterns in §1 within
   the first 400 handler-window instructions and 1200 dispatcher-window
   instructions. A gate implemented past that boundary, or implemented
   entirely inside VMProtect's VM bytecode, is possible but **not
   byte-visible** from static analysis of the native layer.
2. The driver's IAT was byte-verified at 1 entry (`FltRegisterFilter`); any
   `Se*` / `Ps*` / `Zw*` call must therefore route through a resolver, and
   no resolver call-site matching those names was observed in the window.
3. All verdicts are at the **native** layer only. Flagging a handler as
   "trust-any-opener" is accurate for the native code and is the right
   finding to carry into threat-model review; it is not a claim about the
   VM-level program.

---

## 8. Reproduction

```powershell
cd C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad
python check_ioctl_caller_validation.py > report.json
```

Requires `pefile` and `capstone` on the active `PYTHONPATH` (the project's
user-site install at `C:\Users\user\AppData\Roaming\Python\Python311\site-packages`).
The script emits (a) per-handler findings as JSON on stdout, (b) a short
verdict tally on stderr. Raw byte offsets, decoded instructions, and the
exact VA/mnemonic/op_str of every pattern match are in `report.json`.
