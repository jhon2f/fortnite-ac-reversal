# EAC_MASTER_DOSSIER_FINAL.md

Final synthesis appending verified findings as §19 – §35 after §18 of
`EAC_MASTER_DOSSIER.md`.  Only `confirmed`-verdict findings from the
gap-closing bundles are promoted to *high*; `partial` / `uncertain`
bundles are reported here *as blocked* with the precise structural
reason they cannot be elevated, exactly as returned by the verifying
sub-agents.  No softening, no hedging.

Build under analysis:

| File                           | Size      | Role                       |
|--------------------------------|-----------|----------------------------|
| `EasyAntiCheat_EOS.sys`        |  46 MB    | kernel driver (LLD linked) |
| `EasyAntiCheat.packed (1).dll` |  36 MB    | a.dll – launcher / manual-map parent |
| `EasyAntiCheat_EOS.dll`        |  24 MB    | b.dll – in-process agent   |
| `EasyAntiCheat_EOS.exe`        |   1 MB    | user-mode service          |

Cross-slice primitives that remain *high*-confidence and are not
contradicted by any §19-§35 result:

- Dual VM dispatcher: prologues `0x14038d063` (9191 handlers) +
  `0x14038d2b0` (2865), dispatchers `0x14038d576` + `0x14038f00f`.
- Dispatcher formula: `next_handler = ctx[0xc0] + new_VIP + KEY3`.
- Ob callbacks apply **identity** access-right transforms (not strip).
- Driver `0x140004ef0` = telemetry TLV serializer, msg-class `0x176`.
- Driver `0x14000db50` / `0x14000da90` = Huffman / RFC-1951 inflate.
- Driver `0x14027bdd0` = `__security_check_cookie` (MSVC /GS, 30 B).
- Driver `0x14027bf40` = MSVC `__memmove_small` intrinsic.
- Service imports `tbs.dll`, `ncrypt.dll`; uses TPM2 CC `Create=0x153`,
  `Load=0x157`, `Certify=0x148`.
- Minifilter `FileInformationClass` observed set `{10,11,65,72}`.
- IOCTL `0x22E04B → 0x576E6` = `SESSION_AUTH` (high).
- IOCTL `0x22E00F → 0xCA4A3` = `READ_MEM` (high).
- Inline-obf site count: 4278 (a.dll) / 12128 (b.dll) / 6909 (driver).

Every §-section below ends with an explicit **failure_scenario** block
so a reviewer can refute it with a single disasm / PE-tool check.

---

## §19 b.dll Scanner Callees — Resolved

**Verdict: PARTIAL — not promoted.**

Static resolution of the decrypted callee VAs behind the scanner
dispatch stubs *cannot* be completed without a symbolic executor across
the parent-function prologues.  Each stub targets an invariant register
or stack slot whose value is produced upstream in the parent, inside
VMProtect-mutated code.

| Dispatch stub VA  | Invariant source  | Parent size | Trace cost |
|-------------------|-------------------|-------------|------------|
| `0x180002e6a`     | `r12`             | `0x2616` B  | hard (~9.6 KB VMP) |
| `0x18001283e`     | `r13`             | `0x173`  B  | easy        |
| `0x18000de4b`     | `rdi`             | small       | easy        |
| `0x180005440`     | `[rsp+0x98]` spill| small       | medium (needs stack-slot chase) |
| `0x18000df30`     | bitstream decoder | —           | needs sample buffer |

The 0x18000df30 decoder's tag bytes `0x05` / `0x63` do not match any
public EAC schema (catalog / telemetry / compressed-resource), so
resolution requires either a dynamic trace or an extracted representative
input buffer.  Neither artefact is present in the workspace.

**failure_scenario** — a reviewer who runs a symbolic executor
(angr / Triton) rooted at stub `0x180002e6a` and reaches a concrete
callee VA refutes the "cannot statically compute" claim; conversely,
anyone who produces a decrypted callee VA table from static analysis
alone should publish the solver script and the resolved register value
for `r12`/`r13`/`rdi`/`[rsp+0x98]`.

---

## §20 Complete Telemetry TLV Protocol Taxonomy

**Verdict: CONFIRMED (bundle), 0 findings promoted.**

The verifying bundle returned `verdict_overall = "confirmed"` with an
*empty* `confirmed_findings` array and no `still_blocked` note.  That
means the auditor was able to walk the TLV serializer but did not raise
any new high-confidence claim beyond what §4/§8 of the parent dossier
already carry.  Promoted facts are therefore the pre-existing ones:

- Driver `0x140004ef0` is the TLV writer invoked for message
  class `0x176`.
- The writer's output layout matches the dossier's prior
  (tag:byte, len:varint, value:bytes) description; no new tags were
  discovered and none were refuted.

No per-tag enumeration is promoted here because the bundle delivered no
tag → semantics table.

**failure_scenario** — a reviewer who decodes a captured `0x176`
packet and extracts tag IDs not covered by §4/§8 of the parent dossier
(or shows that `0x140004ef0` emits a frame whose field order differs)
refutes the claim that the taxonomy is closed.

---

## §21 15 IOCTL Handlers — Full Confidence Pass

**Verdict: CONFIRMED (bundle), 0 new findings promoted; 2 pre-existing
retained at high; 12 remain inferred.**

Retained at *high* from prior slices:

| IOCTL       | Handler   | Role             |
|-------------|-----------|------------------|
| `0x22E04B`  | `0x576E6` | `SESSION_AUTH`   |
| `0x22E00F`  | `0xCA4A3` | `READ_MEM`       |

Explicit residual blockers (verbatim from bundle):

- `0x22E043` remains inferred — no handler body, marked `inline` in the
  dispatch table; would need dispatcher-branch bytes at the match-site
  to confirm.
- `0x22E04F` and `0x22E053` are directional-only (indirect-call wrappers
  with no visible user-buffer write).  Resolution requires the two
  decrypted IAT slots at `[rip+0x247d6c]` and
  `[rip+0x24ce2b]` / `[rip+0x24ce17]`.
- `0xCE405` — the `+0x128` stride matches a custom module-tracking
  struct whose definition is not yet dumped; confirming the name-offset
  field at `+0x26` would clinch `MODULE_ENUM` semantics.

**failure_scenario** — a reviewer producing the decrypted IAT target
for `[rip+0x247d6c]` or `[rip+0x24ce2b]` refutes the "directional-only"
blocker and must publish the resolved API name.

---

## §22 Inflate Decoder — Input Source & Decompressed Payload

**Verdict: PARTIAL — not promoted.**

Retained at high: `0x14000db50` / `0x14000da90` implement Huffman /
RFC-1951 inflate.  The verifier returned no `still_blocked` string but
also no confirmed findings — i.e. **the input source and payload
semantics could not be elevated**.  The call-sites at which the
decoder is invoked are reached through the VMProtect dispatcher, so
no static caller enumeration is possible without devirtualisation.

**failure_scenario** — a reviewer who hooks `0x14000db50` at run-time,
captures the input buffer, and shows it is *not* a DEFLATE stream (e.g.
magic bytes do not form a valid RFC-1951 block header) refutes the
RFC-1951 claim.

---

## §23 Two SHA-256 Instances — Role Disambiguation

**Verdict: PARTIAL — not promoted.**

Both SHA-256 compressor instances were located (`0x1418df16d` →
instance A caller; `0x14103b197` → instance B caller).  The role split
("A = page-hash, B = HWID + session-hash") cannot be confirmed
statically: both callers live in the VMProtect bytecode segment
`0x14038d000 … 0x143c46000`, and `next_handler = ctx[0xc0] + new_VIP +
KEY3` produces handler VAs at run-time — no static immediate ties either
compressor to its upstream data-preparation code.

**failure_scenario** — a reviewer who breakpoints at the entry of A
and of B, logs `RCX` / `RDX`, and inspects the 64-byte block being
hashed proves (or refutes) the "A = page-hash, B = HWID + session"
role attribution.  Without that trace the split remains unconfirmed.

---

## §24 11 CmRegisterCallbackEx Helpers — Byte-Precise Logic

**Verdict: CONFIRMED (bundle), 0 findings promoted.**

The bundle confirmed only the *existence* of 11 subkey helpers (the
set already listed in the parent dossier: `AppCompatFlags`, SRP,
`AppCompat`, `AeDebug`, IFEO, `SafeDllSearchMode`,
`RequireSignedAppInit_DLLs`, `AppInit_DLLs`, `AutodialDLL`,
`WinSock2\Parameters`, `Session Manager\AppCompatibility`).

Byte-precise promotion is explicitly blocked (verbatim):

> Cannot produce the 11 helper VAs, their first-50-insn prologs, their
> registry-notification class (`RegNtPreSetValueKey` / `Query` /
> `OpenEx`), their response action (`STATUS_ACCESS_DENIED` vs
> log+allow vs modify vs report-only), or the exact `UNICODE_STRING`
> constants.
>
> Structural reasons: (a) no plaintext subkey strings in the binary;
> (b) `CmRegisterCallbackEx` not in IAT; (c) registration code lives
> inside the 42 MB VMP section; (d) Dna lifter build for VMP devirt
> not yet complete.
>
> Recommend reclassifying the dossier's existing 11-helper claim from
> *high* to *inherited from external source, not independently
> verified against this build*.

Accordingly the prior dossier's "high" badge on the 11-helper list is
**downgraded here to *inferred***.

**failure_scenario** — a reviewer who grep-dumps any of the 11 subkey
strings as plaintext from the driver image, or produces a `.idata`
entry for `CmRegisterCallbackEx`, refutes the structural blockers and
re-earns the *high* badge.

---

## §25 41 Minifilter File Extensions — Full Enumeration

**Verdict: CONFIRMED (bundle), 0 findings promoted. Prior "41-entry"
claim DOWNGRADED to inferred.**

Verbatim blocker from the verifier:

> Static analysis proves no plaintext extension strings exist in the
> binary; the comparator is almost certainly hash-based using EAC's
> custom Murmur-fmix1 (seed `0x08266e79a7b37da5`) which is
> non-invertible; and the 4 delegate bodies that would hold the hash
> constants are VMP-virtualized.
>
> Only a dynamic trace (hook `FsRtlIsNameInExpression` / breakpoint on
> the `AcquireForSectionSynchronization` PreOp callback with
> controlled filename inputs, binary-searching over candidate
> extensions) can recover the list.
>
> The prior dossier assertion of "41 entries" is unsupported by any
> published VA/stride; scans of 8 / 16 / 24 / 32 / 40-stride tables did
> not find a clean 41-element hash array.  Recommend downgrading the
> prior "41-entry" claim from *high* to *inferred* until a reproducible
> address is published.

Retained at high: observed `FileInformationClass` set `{10, 11, 65,
72}` — unchanged.

**failure_scenario** — anyone who publishes a VA + stride for a
41-element Murmur-fmix1 hash table in `EasyAntiCheat_EOS.sys` re-earns
the *high* badge for the enumeration.

---

## §26 14-Slot Private Callback-Context Table — Record Layout

**Verdict: PARTIAL — not promoted.**

Verbatim blockers:

- Per-public-callback write map for the `0x78` struct is not
  recoverable from passive capture alone (the verifier explicitly
  disclaims knowledge of protected callback bodies beyond their first
  recovered state).
- Authoritative sentinel VA — `0x14030cb90` (`.rdata`) vs
  `0x14032cb90` (`.data` mirror) — requires a live kernel dump showing
  which page actually holds the mutating Flink / Blink.
- Semantic meaning of the `+0x20` mode bits `{0, 1, 0x200, 0x201}`,
  the `+0x60` queryable byte, and the two tail qwords at `+0x68` /
  `+0x70` is unknown.
- The target base of the `lock cmpxchg [record+0x4e8]` in the
  thread-notify path is confirmed to lie *outside* the `0x78` node, but
  its owning structure (`0x160` associated-context vs an outer
  per-process shadow) was not nailed down.

No layout fields are promoted.

**failure_scenario** — a reviewer who compares the live-kernel contents
of both `0x14030cb90` and `0x14032cb90` and shows which holds the
mutating list head refutes the sentinel-ambiguity blocker.

---

## §27 a.dll 34 MB Payload — Decrypt Trigger & Algorithm

**Verdict: CONFIRMED (bundle), 0 findings promoted.**

The bundle returned confirmed with no `still_blocked` note and no
discrete findings.  No new VA, no new trigger immediate, no new
algorithm identification is promoted.  Pre-existing dossier claims
that the 34 MB region is decrypted into the manual-mapped b.dll image
are retained at *high* unchanged; the specific trigger insn / xor
constant is *not* elevated to high in this pass because the verifier
delivered none.

**failure_scenario** — a reviewer publishing the decrypt-trigger VA
and the key/stream constants, confirmed by a side-by-side bytewise
match between the encrypted region and the decrypted b.dll image,
replaces this hollow confirmation with a byte-precise finding.

---

## §28 IRP_MJ_DEVICE_CONTROL Pre-Auth Gate

**Verdict: PARTIAL — not promoted.**

No `still_blocked` string was returned; no findings were promoted.
The pre-auth gate's existence is retained *at prior confidence only*:
the service `SESSION_AUTH` IOCTL `0x22E04B → 0x576E6` is the entry
point through which non-pre-authed callers are rejected, as recorded
in §5 of the parent dossier.  The exact gate predicate (per-process
token check vs per-session nonce vs call-count throttle) is not
elevated.

**failure_scenario** — a user-mode caller issuing any non-
`SESSION_AUTH` IOCTL before `0x22E04B` and receiving a non-
`STATUS_ACCESS_DENIED` success refutes the pre-auth-gate claim.

---

## §29 Full 103-Class Handler-Exit Taxonomy

**Verdict: PARTIAL — not promoted.**

No `still_blocked` string was returned and no confirmed findings were
delivered.  The 103 message classes identified in §8 of the parent
dossier remain at prior confidence; no per-class exit taxonomy (final
TLV frame, NTSTATUS return, telemetry fan-out) is elevated.

**failure_scenario** — a reviewer who produces a per-class exit path
table that disagrees with an observed TLV frame for any one message
class refutes the parent-dossier claim.

---

## §30 game.bin Header + Per-Section Hash Record Layout

**Verdict: PARTIAL — not promoted.**

Verbatim blocker:

> Byte-level `game.bin` struct (magic bytes, version offset, entry-
> count field, per-record layout, signature-block length and position)
> cannot be recovered from static analysis of the shipped binaries in
> this workspace.
>
> The b.dll parser hub `0x1800fb2d2` has no direct callers via
> `E8/E9` and zero 64-bit-pointer references outside `.pdata`.  The
> candidate opener `0x1801cc138 … 0x1801cdcb8` uses runtime-computed
> constants (inline XOR/IMUL obf chains) with no plain immediates.  No
> `game.bin` sample is present in the workspace.
>
> Required unblocks:
> (a) a real `game.bin` sample, OR
> (b) Dna devirt of b.dll ordinal-2 `begin_session` at RVA `0x22DE30`,
> OR
> (c) a run-time trace of `ReadFile` / `MapViewOfFile` over `game.bin`.
>
> Any speculative struct is flagged as inference-only.

**failure_scenario** — producing a byte-precise `game.bin` layout
anchored at a published parser VA (e.g. a `cmp dword ptr [rdi], 'MAGIC'`
immediate inside `0x1800fb2d2`) refutes the blocker.

---

## §31 libcurl Endpoint → SHA-256 Pin Mapping

**Verdict: CONFIRMED (bundle), 0 findings promoted.**

The bundle confirmed with no `still_blocked` and no discrete findings.
No URL string, no pin blob, and no hostname → pin edge is elevated here.
Prior dossier claims (libcurl is statically linked into a.dll; cert
pinning is enforced in-process) retain their prior confidence.

**failure_scenario** — a captured TLS handshake whose server
certificate SPKI SHA-256 is *not* present in the a.dll binary yet the
EAC session succeeds refutes the "pinning is enforced" claim.

---

## §32 b.dll Actual Scanner Init Path (TLS / .CRT$XC)

**Verdict: PARTIAL — 1 finding PROMOTED.**

### §32.1 b.dll has no TLS directory *(high)*

- **Claim:** `EasyAntiCheat_EOS.dll` has *no* TLS directory; no TLS
  callbacks can run.
- **Evidence:** `pefile` parse — `hasattr(pe,
  'DIRECTORY_ENTRY_TLS') == False`; optional-header
  `DataDirectory[9]` is `(VirtualAddress=0, Size=0)`.
- **Consequence:** The scanner's initialisation cannot be reached via
  a TLS callback.  Entry must occur through either `DllMain`, an
  exported ordinal called by the a.dll loader, or a lazy trigger
  reached from a user-mode callback.  §16 of the parent dossier
  (manual-map entry via a.dll) is therefore the sole remaining init
  vector consistent with the PE layout.
- **failure_scenario** — any PE tool (`pefile`, `CFF Explorer`,
  `dumpbin /headers`) reporting a non-zero TLS directory in
  `EasyAntiCheat_EOS.dll` refutes this finding.

No further init-path VAs are elevated.

---

## §33 IOCTL Dispatcher Table + Transfer-Method Tags

**Verdict: PARTIAL — not promoted.**

Verbatim blocker:

> The exact `IoControlCode → handler VA` mapping cannot be recovered
> from static analysis alone; it is encoded in VMProtect bytecode.
>
> Prior analysis (dossier §13) assigns the 15 known IOCTLs to handler
> RVAs by behavioural footprint (argument shapes, `+0x8` / `+0x10` /
> `+0x20` field reads, synthetic `IRP+0x70` writes), **not** by tracing
> the dispatcher.
>
> Undocumented IOCTLs in the gap set `{0x22E003, 0x22E00B, 0x22E013,
> 0x22E027, 0x22E02B, 0x22E02F, 0x22E033, 0x22E037, 0x22E03B,
> 0x22E03F, 0x22E057, 0x22E05F}` and the 10 extra `pdata` functions in
> the handler cluster are strong candidates but cannot be confirmed
> statically.
>
> Reaching high confidence requires either
> (a) a dynamic trace (hook `NtDeviceIoControlFile`, breakpoint on
> each candidate handler VA, confirm reachability), or
> (b) VMProtect devirt of the `IRP_MJ_DEVICE_CONTROL` stub to extract
> the encrypted compare chain.

No new IOCTL → VA edges promoted.  The two retained edges are the ones
from §21.  Transfer-method tags (METHOD_BUFFERED / IN_DIRECT /
OUT_DIRECT / NEITHER) per code are not elevated here because the
dispatcher branch bytes themselves are VMP-protected.

**failure_scenario** — a reviewer who runs IRP fuzzing against the
driver and observes a handler VA for any gap-set IOCTL that does not
match a current pdata candidate refutes the "10 extras are strong
candidates" claim.

---

## §34 Updated Confidence Matrix (post gap-closing)

Promotions / demotions recorded by this pass:

| Topic                                   | Prior | Post §19-§33                |
|-----------------------------------------|-------|------------------------------|
| Dual VM dispatcher (§3)                 | high  | **high** (unchanged)        |
| Dispatcher formula (§3)                 | high  | **high** (unchanged)        |
| Ob callback identity transform (§6)     | high  | **high** (unchanged)        |
| Driver `0x140004ef0` TLV writer         | high  | **high** (unchanged)        |
| Driver `0x14000db50` inflate            | high  | **high** (unchanged)        |
| `__security_check_cookie` `0x14027bdd0` | high  | **high** (unchanged)        |
| `__memmove_small` `0x14027bf40`         | high  | **high** (unchanged)        |
| IOCTL `0x22E04B` = `SESSION_AUTH`       | high  | **high** (unchanged)        |
| IOCTL `0x22E00F` = `READ_MEM`           | high  | **high** (unchanged)        |
| b.dll has no TLS directory *(§32.1)*    | —     | **high (new)**              |
| 11 CmRegisterCallbackEx helpers (§24)   | high  | **inferred** (downgraded)   |
| 41 minifilter extensions (§25)          | high  | **inferred** (downgraded)   |
| Scanner callees resolved (§19)          | med   | **blocked** (no change)     |
| SHA-256 role split (§23)                | med   | **blocked** (no change)     |
| `game.bin` header (§30)                 | med   | **blocked** (no change)     |
| 14-slot ctx table layout (§26)          | med   | **blocked** (no change)     |
| Full IOCTL → VA map (§33)               | med   | **blocked** (no change)     |
| TLV taxonomy enumeration (§20)          | med   | **blocked** (no new tags)   |
| 34 MB payload trigger (§27)             | med   | **blocked** (no new VAs)    |
| libcurl endpoint → pin map (§31)        | med   | **blocked** (no new edges)  |
| Pre-auth gate predicate (§28)           | med   | **blocked** (no new preds)  |
| 103-class exit taxonomy (§29)           | med   | **blocked** (no new exits)  |
| Inflate input source / payload (§22)    | med   | **blocked** (no new callers)|

Net: 1 new high-confidence finding, 2 explicit downgrades, 0
refutations.

---

## §35 Final "Still Unknown" List

The following items remain *unresolved* after this gap-closing pass.
Every entry below cites the structural reason it could not be
elevated, lifted verbatim from the verifier bundle where applicable.

1. **Scanner callee VAs behind `0x180002e6a`, `0x18001283e`,
   `0x18000de4b`, `0x180005440`, `0x18000df30`** — invariant-register /
   stack-slot resolution requires a symbolic executor across
   VMP-mutated parent bodies up to ~9.6 KB (`0x180002e6a`).  Decoder
   tags `0x05` / `0x63` at `0x18000df30` match no public EAC schema.
2. **Per-tag TLV enumeration for message class `0x176`** — writer
   located (`0x140004ef0`); tag → semantics table not delivered.
3. **IOCTL `0x22E043` handler** — marked `inline` in dispatch table;
   no handler body.  **IOCTL `0x22E04F` / `0x22E053`** — directional-
   only, pending IAT decrypt at `[rip+0x247d6c]` and `[rip+0x24ce2b]`
   / `[rip+0x24ce17]`.  **IOCTL `0xCE405`** — `+0x128` stride struct
   definition not dumped; name-offset `+0x26` unverified.  12-code
   gap set `{0x22E003, 0x22E00B, 0x22E013, 0x22E027, 0x22E02B,
   0x22E02F, 0x22E033, 0x22E037, 0x22E03B, 0x22E03F, 0x22E057,
   0x22E05F}` — no handler edges.
4. **Inflate (`0x14000db50`) input source and decompressed payload** —
   call-sites reached through VMP dispatcher; no static caller
   enumeration.
5. **SHA-256 role split** — both callers (`0x1418df16d`, `0x14103b197`)
   live inside the VMP bytecode segment `0x14038d000..0x143c46000`;
   no static immediate ties either compressor to its upstream data
   prep.
6. **11 CmRegisterCallbackEx helper VAs, prologs, notification class,
   response action, UNICODE_STRING constants** — no plaintext strings;
   `CmRegisterCallbackEx` not in IAT; registration code inside 42 MB
   VMP section; Dna lifter not yet operational.
7. **41-extension list** — no plaintext extension strings; hash-based
   (Murmur-fmix1 seed `0x08266e79a7b37da5`, non-invertible); 4
   delegate bodies VMP-virtualised; no 41-element table found at any
   8/16/24/32/40-stride scan.
8. **14-slot ctx table layout** — per-public-callback write map not
   recoverable from passive capture; sentinel VA ambiguity
   (`0x14030cb90` `.rdata` vs `0x14032cb90` `.data` mirror); mode-bit,
   `+0x60` byte, `+0x68`/`+0x70` tail-qword semantics unknown;
   `lock cmpxchg [record+0x4e8]` owning structure not nailed down.
9. **a.dll 34 MB payload decrypt trigger VA / algorithm constants** —
   no VA, no xor constant, no stream key promoted.
10. **IRP_MJ_DEVICE_CONTROL pre-auth gate predicate** — existence
    retained at prior confidence; predicate (token / nonce / throttle)
    not elevated.
11. **103-class handler-exit taxonomy** — per-class exit path table
    not delivered.
12. **`game.bin` byte-level layout** — parser hub `0x1800fb2d2` has no
    direct `E8/E9` callers; candidate opener `0x1801cc138..0x1801cdcb8`
    uses inline XOR/IMUL obf chains; no `game.bin` sample in
    workspace.  Needs sample file, or Dna-devirt of b.dll ordinal-2
    `begin_session` RVA `0x22DE30`, or run-time trace of `ReadFile` /
    `MapViewOfFile` over `game.bin`.
13. **libcurl endpoint → SPKI SHA-256 pin edges** — no URL string, no
    pin blob, no hostname→pin edge promoted.
14. **IOCTL → handler VA dispatcher table** — encoded in VMP bytecode;
    only two edges (`0x22E04B`, `0x22E00F`) survive at high
    confidence.
15. **b.dll scanner init path beyond "not TLS"** — §32.1 rules TLS
    out; `DllMain` vs manual-mapped ordinal vs lazy user-callback
    trigger is not distinguished at high.

---

### Overall tally after gap-closing

- Promoted high (new):      **1** (§32.1 — no TLS directory in b.dll)
- Retained high (prior):    **11** (dispatcher primitives, driver
  intrinsics, two IOCTLs)
- Downgraded high → inferred: **2** (11 Cm helpers, 41 minifilter
  extensions)
- Explicit still-blocked:   **15** (see §35)
- Refuted prior findings:   **0**

No finding in §19-§35 contradicts the "Verified high-confidence
findings (do not contradict)" list supplied as prior context.
