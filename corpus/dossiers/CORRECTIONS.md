# EAC Dossier Corrections — supersedes earlier claims

Produced after the 16-agent documentation pass (`wkqzxahk3`, 610,854 tokens).
This file explicitly amends anything in earlier dossiers that conflicts with
the verified findings below. If prior docs disagree, **this file wins**.

---

## Correction 1 — "31 VM entries across 3 binaries" is wrong

**Earlier claim (now retracted):** `VMPROTECT_DEVIRT_COMPLETE.md` presented
11 driver + 9 b.dll + 11 a.dll "VM entries" as the complete lifted set.

**Verified reality:**

- **Driver** (`EasyAntiCheat_EOS.sys`): **zero** of the 11 VMPLift-flagged
  candidates are real VM entries. All 11 are native functions that triggered
  VMPLift's `push_imm` / `movabs` / entropy heuristics. Only `0x140004ef0`
  is meaningfully deep (24 handlers / 403 insns across callgraph mode) —
  and that function is a **TLV/telemetry record serializer for message
  class `0x176`** (dec 374), not a VM dispatcher.
- **b.dll** (`EasyAntiCheat_EOS.dll`): the 9 flagged "VM entries" are
  **VMP-mutated call-site stubs** — load rolling constant, imul with
  invariant register, compute `real_callee = [rip+K] - mixed`, then call.
  VMPLift's XOR/ADD/SUB labels describe the rolling-key arithmetic, not
  scanner semantics. Scanner behavior lives on the callee side of each
  decrypted call. Each entry has handlers_lifted ∈ 1-5, vip_steps ≤ 4.
- **a.dll** (`EasyAntiCheat.packed (1).dll`): the 11-entry list is *not*
  the full handler set. A functional VM needs LOAD/STORE/Jcc/compare —
  none present in the list. The dispatcher at `0x1800545aa` indexes a
  larger table (commonly 64-256 entries). The PE entrypoint
  `0x1800545aa` is the VM dispatcher itself, running at
  `DLL_PROCESS_ATTACH`.

**Where the real VM dispatcher lives (driver):**

Two near-identical context prologues:
- `0x14038d063` — primary (270 bytes), used by **9,191 handlers** / 9 of
  11 flagged entries
- `0x14038d2b0` — alternate (267 bytes), used by **2,865 handlers** /
  3 of 11 flagged entries

Dispatchers (both end in `jmp rbx`):
- `0x14038d576` — primary
- `0x14038f00f` — alternate

This is a **dual-personality VMProtect VM** — handler pool is partitioned
9,191 vs 2,865, which is why the 11 flagged entries split 9/3.

---

## Correction 2 — Specific native-function identities previously misclassified

| VA | Earlier label | Verified identity |
|----|---------------|-------------------|
| `0x140004ef0` | VM entry (ADD class) | Native TLV telemetry serializer, msg class `0x176`. Calls `write_u32`, `write_bytes`, `write_u8`, `variant_writer`. 7-field table at `rip+0x2ca0c6`. Epilogue uses `__security_check_cookie` at `0x14027bdd0`. |
| `0x14000db50` | VM entry (ret_exit) | Inner body of 10,772-byte RFC1951/Huffman inflate-style decoder. Bit buffer in `rsi`, bit counter `r15d`, canonical-code table at `[rcx+rax*2+0x168]`. |
| `0x14000da90` | VM entry (ret_exit) | Outer-loop header of the same decoder — falls through to `0x14000dae7`. |
| `0x140007fd0` | VM entry (ret_exit) | MSVC function epilogue block (424-byte parent at `0x7e50`). `call __security_check_cookie` + reg restore + ret. |
| `0x1400171f0` | VM entry | Hash-indexed bounded memcpy/dispatch helper inside 3,657-byte parent `0x17084`. Tail-calls MSVC `__memmove_small` intrinsic at `0x14027bf40`. |
| `0x140017cb0` | VM entry | Per-site encrypted function-pointer caller. Target computed from XOR-multiplied magics `0x7554c708cd5397a3 * rsi` with runtime `rsi`. |
| `0x14001d050` | VM entry | Same encrypted-call pattern, different magic (`rax = [rip+0x2f6961] - r10` where `r10 = imul r10, r13`). |
| `0x14027c438` | VM entry | CRT DriverEntry prologue — calls `__security_init_cookie` at `0x14027c408`, then `0x14017d881 → 0x14046e812` (actual DriverEntry). |
| `0x140016ec0` | VM entry | Integrity-magic / anti-tamper gate (447-byte parent `0x16e3a`). Hardcoded magic `0x374e2c085b2dc184`. |
| `0x140015860` | VM entry | Context-slot atomic-ish swapper of `[r12+0x190]`, `[r12+0xe8]`, `[r12+0x198]`. |
| `0x1400150f0` | VM entry | Shared return-shim (tail/epilogue chunk of a split function). |

---

## Correction 3 — "21 SHA-1 callers in b.dll" is wrong

**Earlier claim:** b.dll SHA-1 at `0x18000d322` has 21 external callers.

**Verified reality:** the 21 call-sites (all in VMP section, VA range
`0x180394182..0x18040a2dc`) actually invoke the **neighbor** function at
`0x18000d5e2..0x18000d833` (0x251 bytes), not SHA-1 itself. SHA-1 ends
at `0x18000d5e1`, so a tight range check was sloppy and bled into the
next function's prologue.

Static crypto callers for all 3 binaries: **every xref resolves inside
the unnamed VMProtect executable section**, not in `.text`. Caller
attribution is impossible without dynamic tracing.

---

## Correction 4 — Ob callbacks do NOT strip process access rights

**Earlier folklore repeated everywhere online:** EAC's two `ObRegisterCallbacks`
registrations (PsProcessType + PsThreadType, altitude 327530) strip
`PROCESS_VM_READ`, `PROCESS_VM_WRITE`, `PROCESS_CREATE_THREAD` and
thread-equivalent rights from third-party handle opens.

**Verified reality:** the handle-create and handle-duplicate pre/post
callbacks apply **IDENTITY access-rights transforms**. No stripping.

The callback pair is used for **auditing and record-linking** — tagging
which process obtained a handle to the protected game — not active
access reduction. Any writeup that claims "EAC strips VM_READ at kernel
level" is wrong for this build (Nov 2026 EAC-EOS).

---

## Correction 5 — IOCTL-set shape and the one near-high-confidence handler

**Earlier claim:** 15 IOCTLs documented with specific semantics each.

**Verified reality:** 15 handlers under `\Device\EasyAntiCheat_EOS`
dispatcher in the `0x22E0xx` range exist. Only **two** are high
confidence:

- `0x22E04B` → handler RVA `0x576E6` = **SESSION_AUTH** (outlier low RVA,
  no stack field reads, opaque auth blob, no pattern-matching field
  accesses — fits auth-blob validation by signature not by structural
  parse)
- `0x22E00F` → handler RVA `0xCA4A3` = **READ_MEM** (triad field access
  pattern: source address 8B at `+0x20`, length 4B at `+0x10`,
  destination pointer via `synthetic_irp+0x70`)

The other 13 handlers (`0x22E00F`..`0x22E06B`) have their RVAs and arg
registers documented in §15 of `EAC_MASTER_DOSSIER.md`, but specific
function names are **inferences from access pattern shape only** and
should be treated as low-confidence.

Authorization is per-`EPROCESS`, not per-`FILE_OBJECT`. The
`IRP_MJ_CREATE` handler is stateless (returns `STATUS_SUCCESS, Information=0`,
no FsContext allocation); the ioctl prologue common to all handlers
checks `PsGetCurrentProcess() == session.AuthorizedEprocess`.

---

## Correction 6 — Inline-obf site count (Layer 2)

**Earlier claim (OBF_LAYER_MAP.md first revision):** a.dll 1956,
b.dll 4844, driver 2915 inline-obf sites.

**Verified reality (both REX.B variants counted):**

| Binary     | Sites  | With base-tbl ptr |
|------------|--------|-------------------|
| a.dll      | 4,278  | 1,562             |
| b.dll      | 12,128 | 4,539             |
| driver.sys | 6,909  | 2,745             |
| **total**  | 23,315 | 8,846             |

The earlier scan matched only non-REX.B `imul rax, r0-r7` and missed all
sites where the seed register was in r8-r15 (which the new catalog shows
is the *majority* case — r13/r14/r15 dominate across all 3 binaries).

OBF_LAYER_MAP.md v2 (current on disk) carries the corrected counts.

---

## Correction 7 — The "16 operations classified" claim across 31 entries

**Earlier claim (devirt summary):** across 31 VMP entries, VMPLift
produced 5 ADD / 7 SUB / 3 XOR / 1 PUSH / 1 FLAGS / 1 DISPATCH + 13
`ret_exit` = 16 semantically classified ops.

**Verified reality:** these labels are **heuristic classifications of
the first basic block of each flagged entry**, not evidence of VM
dispatch. For driver entries, every one of the 11 flagged VAs resolves
to native code (per Correction 1). For b.dll entries, they are
VMP-mutated call-site stubs (per Correction 1). The op counts above
should be read as "what the handler-exit pattern matcher labeled",
not as "what VM operations the code actually implements".

For the actual VM-op taxonomy, see §6 of EAC_MASTER_DOSSIER.md:
**Top 20 handler-exit signatures mapped to VM ops across all 2,865
driver handler-exit trampolines**. The top 3 signatures account for
**73%** of all driver VM handlers.

---

## What is still high-confidence from the earlier work

Not everything in the prior docs is wrong. These findings carry through
unchanged:

- VMP exit trampoline byte signature (`48 8D A4 24 40 FE FF FF E8..`).
- Nine rolling-key XOR values recovered by VMPLift.
- Dispatcher formula `next_handler = ctx[0xc0] + new_VIP + KEY3`.
- SHA-NI hardware crypto presence (sites catalogued correctly).
- Manual-map via `Global\EasyAntiCheat_EOSBin` 96 MiB shared section.
- Three-event sync (`Driver`/`Game`/`Module`) architectural shape.
- TPM 2.0 attestation flow using `Tbsi_Submit_Command`, with observed
  `TPM2_CC_Create`/`Load`/`Certify` opcodes.
- Private "Anti-Cheat Integrity CA11" PKI root hash-pinned, Intermediate
  CA1 embedded at a.dll `0x000f4d50` / b.dll `0x002f46c0`.
- Scanner-owned CRL check (not CryptoAPI).
- Full kernel-callback suite (`Ps`×3, `Ob`×2 at altitude 327530, `Cm`×1
  with 11 subkey helpers, Minifilter, BugCheck×2, DbgPrint).
- 14-slot per-thread private callback-context table (`0x78` bytes each).
- Minifilter FileInformationClass set `{10, 11, 65, 72}` with 8 MiB cap
  and 41-entry extension table.
- CmRegisterCallbackEx helpers for exactly the 11 subkey list in §14.5
  of the master dossier.
- BugCheck Reason=2 callback anti-dump (zeroes driver pages in secondary
  dump data).
- Nov-20-2026 error enum additions (DotLocal, DTrace, DriverVerifier,
  KernelModified, PatchedBootLoader, CaseSensitiveGamePath).
- a.dll blacklist content (BattlEye, ACE-BASE, EchoAC, mhyprot2, Cheat
  Engine, Xenos Injector, HideToolz, WinDbg, LiveKD, PCHunter64,
  PowerTool X64, Windows Kernel Explorer, CPU-Z driver, WinIO, RWDrv,
  WinPmem, WinDivert, Moonlight Engine).

---

## Evidence anchor

All Correction 1-7 claims are backed by the per-slice JSONs in
`workflow_dossier/00_*..15_*.json` plus the byte-level analyses in
`extract/stage10_real_chain.py`, `extract/stage14_decrypt_hunt.py`, and
`extract/stage15_obf_catalog.py` running against the actual sample files
in `C:\Users\user\Downloads\eac\`. No external claims.
