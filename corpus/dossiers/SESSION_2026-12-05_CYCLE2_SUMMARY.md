# EAC gap-close session summary — 2026-12-05 cycle 2 (second pass)

**Audience:** Sam.
**Scope:** everything the second-pass cycle executed against the 9 gaps
cycle 1 left open plus `META4` (cross-vendor re-verify) and `META8`
(side-channel surface). Authoritative per-gap record lives in
`AUDIT_2026-12-05_MASTER_GAP_REPORT.md` (new section appended at bottom)
and `AI_STATE.md`. This file is the readable version of **this cycle
only**; cycle 1 is covered by `SESSION_2026-12-05_SUMMARY.md`.

---

## TL;DR

- **12 gaps touched, 8 closed cleanly, 4 partial** (3 technical + META14
  deferred as non-reverse-engineering).
- **12 new dossier markdowns** written under
  `C:\Users\user\Downloads\eac\` — all byte-anchored against raw PE at
  on-disk offsets or VAs with disassembly windows.
- **232 byte-verified anchor claims** across the 12 dossiers.
- **No live-game execution.** Only pefile + capstone + struct + stdlib +
  asn1crypto. No powershell probing live processes. No dynamic captures
  fired.
- **Shortfall killers:**
  - K3 extractor universe 9,064 → 9,191 (0 unmatched).
  - fmix64 preimage hunt reclassified as salt pool, 0-hit result now
    coherent.
  - Prior "AES Rcon in a.dll" claim byte-refuted.
  - Prior "EasyAntiCheat Oy" leaf cert claim byte-refuted (current leaf
    is `Epic Games Inc.`).
  - 254/254 driver reg-sites now fully classified.

---

## What closed cleanly (8)

Dossier paths relative to `C:\Users\user\Downloads\eac\`.

### Driver / VMP

- **G008** `K3_EXTRACTION_FIXED.md` — universal byte-anchor K3 extractor.
  Prior extractor hardcoded `K3 at body+52`, missing 127 primary handlers
  (1.4% shortfall) and silently mis-extracting 164 others when the handler
  emits 1-3 extra `movabs rdx; mov [r12+0x1a0+8n], rdx` blocks that shift
  K3 to `body+70`, `+88`, or `+106`. The fix walks the tail anchor
  `49 03 8C 24 C0 00 00 00 48 B8 <K3:8> 48 01 C8 FF E0`. Universe is now
  9,191/9,191 primary handlers, unique K3 jumped 4,877 → 5,007. Also
  caught 101 null-K1 orphans (K2 store blocked the old regex).
  CORRECTION_V4 handler `0x141faf5a5` re-extracted to correct
  K3=`0x5c66e913d2f10ada` (prior `0xd0e899d0ba13a537` was garbage).
  Drop-in: `extract/primary_handler_full_keys_FIXED.json`.

- **G011** `DRIVER_254_REG_SITES_CLASSIFIED.md` (Rev B) — final 254/254
  classified. The one deferred site is LEA at `0x1400f3f32` pointing to
  `0x1400042f0` — byte-verified as a 16-byte orphan (`c3 cc*15`) sitting
  between two real functions, not in `.pdata`. Role: cmp-comparand
  resolver-failure sentinel in a `cmp rax, rdx; cmovne rcx, rax` pattern,
  not a callback target. Bucket `b_devirt_stub` = 207. Pairing with the
  `call rax` at `0x1400f3fa9` was a linear-scanner artifact — the two
  sit on sibling branches of a `jb`.

- **G022** `FMIX64_CRACKED_ROUND2.md` — the gap's premise was wrong.
  After 51M hash evaluations (307K word variants × 11 schemes × 3
  transforms + VA-based + integer + self-reference + custom) hit zero
  preimages, disassembly of 8 call sites — then 1,132/1,176 image-wide —
  proved the routine is **not standard MurmurHash3** but a custom variant
  (M1 reused twice, variable right-shift from top-4 bits of the first
  multiply, XOR-with-input terminator). The 1,059 imm64s are **per-site
  salts** that get `imul`'d with the hash **output** of a runtime
  register input, producing a composite table index. They have no
  preimage — they're multipliers, not hashes. Prior 0-hit rounds and
  the structural filter now cohere.

### Minifilter / driver (partial) → see §Partial below

- **G009** PARTIAL.

### svc / anti-debug

- **G016** `ANTIDEBUG_NtQSI_CLASSES_COMPLETE.md` — svc (`EasyAntiCheat_EOS.exe`)
  VA `0x43232F` calls `NtQuerySystemInformation` with
  `SystemInformationClass = 0x40 = SystemExtendedHandleInformation`
  (phnt name, not winternl's `SystemEmulationProcessorInformation`).
  Confirmed by the 0x1C post-call struct stride and the full downstream
  chain decoded from raw bytes: `NtQSI(0x40)` → `OpenProcess(0x40)` →
  `DuplicateHandle(0x100000)` → `NtQueryObject(2=ObjectTypeInformation)`
  at VA `0x432596` → `File\0` UTF-16LE XOR filter. Resolver fn
  `0x431F50` has exactly one caller (`0x424D5E`). a.dll / b.dll / driver
  / usermode-stub: all strict NtQSI-signature candidates dismissed as
  byte-verified false positives (`bt`-register-use, memset SIMD
  intrinsic, vtable dispatch, internal state-machine opcode). Fortnite
  host has 9 strict NtQSI-shaped calls routed through internal thunks
  (inferred — target indirection not statically resolvable).

### Cross-cutting

- **META8** `SIDE_CHANNEL_SURFACE.md` — 7 byte-anchored side-channel sites
  across all 7 EAC PEs:
  1. CPUID-sandwiched RDTSC burst loop at driver `0x1400780f4..0x14007815a`
     (Rutkowska HV-exit timing).
  2. LFENCE/RDMSR/LFENCE sandwich at `0x1401ae48e..0x1401ae4a4`
     (serialised MSR timing probe, MSR# obfuscated).
  3. CPU-primitive dispatcher at `0x1400c76xx..0x1400cb108` routing
     SIDT / SGDT / SMSW / RDTSCP / MFENCE / LFENCE / SFENCE / WBINVD via
     a common exit at `0x1400cb108` (bdll parallel at
     `0x18009ecxx..0x1800a207b`).
  4. RDPMC primitive handler at `0x14045efd9` (cpu_fault-reachable, 69
     chains).
  5. RTM debugger-abort cluster at `0x1402481c0..0x140248204`
     (XBEGIN/XEND/XABORT + INT 2D + SLDT + SMSW) using `_XABORT_DEBUG`
     EAX bit[4] to silently detect hardware breakpoints without raising
     SEH.
  6. CET Shadow-Stack code at `0x140249a66..0x140249aad` (`rdsspq` /
     `incsspq`, CET-feature discriminator + HWID input).
  7. WRMSR→RDMSR verify shell inside CLI/STI at
     `0x140080919..0x1400809f3` (bit-mask readback of IA32_DEBUGCTL-shaped
     MSR to catch HV MSR filtering of LBR/BTS/TR).
  Byte-verified absences: no PAGE_GUARD / VEH surface, no plaintext
  LBR/BTS/PT MSR constants, no SGX/PKRU probe. 4 new detection nodes
  flagged for `ATTACK_TREE_DETECTION_MODEL.md` (D-NEW-META8-1..4).
  (Verifier flagged 6 minor byte-string prefix / file-offset listing
  errors — `66`-prefix / `0f`-byte omissions on SLDT / SMSW / RDSSPQ /
  INCSSPQ, and two file-offset digits — substantive VAs and disasm
  windows all correct; headline findings unaffected.)

### Supply chain / provenance

- **META10** `BUILD_PROVENANCE_SURFACE.md` — Epic signs all 6 signed PEs
  with one HSM-backed EV CS key under CAB-F policy OID `2.23.140.1.3`:
  leaf serial `098C9339...AAA7`, valid `2026-02-02..2029-02-01`, SHA-256
  `62db4db5...73cc`, chained via DigiCert G4 CodeSigning CA → DigiCert
  Trusted Root G4, TSA = DigiCert G4 TimeStamping. Launcher shows a
  20 d 18 h signing delay vs its TDS; everyone else signs within 8 min.
  Toolchains split 3 ways: eossdk is MSVC `link.exe` (only Rich header,
  leaks Perforce changelist `59613098@Fortnite` in VERSIONINFO);
  driver / svc / launcher are `lld-link` (byte-proven by ASCII
  `"LLD PDB."` = `4C4C 4420 5044 422E` in their RSDS-GUID tail);
  bdll / adll are post-stripped (null-GUID, no VERSIONINFO). VMProtect
  section names stripped everywhere — three unnamed R+X trailing sections
  (driver 41.7 MiB, bdll 20.5 MiB, adll 910 KiB) carry the virt payload.
  **Zero** hits for `VMProtect` / `.vmp0-2` / `{ULTRA}` / `{EXTREME}` /
  `{DEMO}` / `Themida` / `vmp_` / `.enigma` / `.aspack` across all 7
  binaries. No absolute build paths leak anywhere. bdll is unsigned
  (loaded from svc ciphertext at runtime).

### Harness / OPSEC

- **META12** `META12_VERIFY_HARNESS.md` — 23-claim YAML re-verification
  harness. Files: `extract/verify_harness.py` (812 LOC, stdlib +
  PyYAML), `extract/verify_harness_claims.yaml` (7 pinned binaries +
  23 claims across 4 engines: hash / byte / entropy / script, backing
  gaps G001/G003/G004/G010/G014/G019/G029/G031), and the operator
  doc. Flags: `--lint` / `--no-run` / `--only` / `--run`. 5-state
  vocab (PASS / FAIL / STALE / INDETERMINATE / ERROR). 4 exit codes.
  Lint-clean (0 problems). `py_compile`-clean. 15/15 static
  claims PASS live under `--no-run` against the on-disk binaries.
  8 script-exec claims are runnable but deliberately not spawned
  (task bar on dynamic execution).

- **META13** `OPSEC_AUDIT.md` — per-file leak matrix for everything
  under `traces/` and representative files in `extract/`, byte-verified
  where text/JSON, inferred-tagged for binary formats. Confirmed P1
  leaks: `AUTH_PASSWORD` Epic exchange code
  `[REDACTED]`, `epicuserid`
  `[REDACTED]`, 5 API keys (CVC / OpenRouter /
  Modelhub / Dropbase / Clickhouse), `COMPUTERNAME=[REDACTED]`,
  `EOS_SESSION_GUID`, local IP `[REDACTED]`, email
  `[REDACTED]`. P2: `EAC_FILENAMES.txt` carries Telegram
  `tdata` paths (1,012 hits), `leak azure` dir (618 hits), OneDrive.
  P3: 463 project-root `.md` files reference `user`. Shipped: full
  per-file matrix, severity rubric, redaction methodology per file
  type, and a copy-only Python redactor (`opsec_redact.py`) embedded
  in the dossier — refuses overlapping input/output paths and
  hard-skips `.pml` / `.etl` / `.dmp` / `.pcapng`.

- **META15** `DRIFT_SURFACES_V2.md` — three drift surfaces byte-anchored.
  (1) Public Authenticode chain: current leaf is `Epic Games Inc.`
  serial `098c9339b51a60b6d52f36b70b5faaa7`, valid
  `2026-02-02..2029-02-01`, issued by DigiCert G4 CodeSigning →
  Trusted Root G4 — prior dossier claim "EasyAntiCheat Oy" is **stale**
  (byte-refuted). Driver carries nested WHQL chain (MS Hardware Compat
  Publisher). (2) Private "CA11" chain: intermediate CN
  `Anti-Cheat Integrity Intermediate CA1` is byte-identical at
  `a.dll:0xf4d50` and `b.dll:0x2f46c0` (SHA-256 `7b542639...c7ed`,
  serial `f57160a5190e5908`, valid `2020-07-02..2100-07-02`); leaf is
  `base.cer` CN `prod-fn` (serial `59fda3f4fa49dc82`). The **"CA11"**
  label is proven to be an ASN.1 string-adjacency artifact (the byte
  after `"CA1"` is `0x31` = SET-OF tag = ASCII `"1"`). (3) svc anchors:
  SHA-256 `0bbe6d48...40b9`, size 1,041,336, TimeDateStamp
  `0x6aa16b40`, ProductVersion `1.5.9`, CompanyName `"Epic Games, Inc."`
  — byte-identical between corpus and installed copy. (4) `Settings.json`
  schema: 10 string-typed keys (four are boolean-as-string), all
  policy-controlled, lives in Fortnite install dir, not `%AppData%`.

---

## What stayed partial (3)

### G009 — custom 0xFF minifilter major (partial)

`DRIVER_FLT_0xFF_MAJOR_DEVIRT.md`. Byte-verified the full structural
chain: `FLT_REGISTRATION @ 0x140311e00` (Size `0x70`, Version `0x203`),
`OperationRegistration @ 0x1403122f0` (4 × `0x20` entries) — the
`0xFF` entry is **index 2** (VA `0x140312330` / file off `0x310d30`),
PreOp = `0x1402480e4` (**not** `0x24809A`, which is the
CREATE/SET_INFO stub at index 0/1 — task-stated offset was wrong),
body = `0x14038d940` (VMENTER seed `0xc16b54338d570354`). Devirt-chain
audit on the 6,464-line concretised path: body is end-to-end VMP
arithmetic plus one `memset` to a stack-local buffer, **zero** FLT-ABI
touches — no `PCFLT_CALLBACK_DATA` reads, no `FltGet*` import, no
`IRP_MJ_*` compare, no string compare. Image-wide 8-byte xref census
shows `0x1402480e4` referenced from exactly one slot (the
`FLT_OPERATION_REGISTRATION` field itself). **Verdict:** decoy /
anti-analyst honeypot. FltMgr never dispatches `MJ=0xFF` in V203.
What's still partial: full static VMP devirtualization past the third
K-hop is blocked without a dedicated VMP-opcode lifter. The decoy
classification holds across three independent lines of evidence and
does not depend on the full devirt.

### G014 — a.dll `.data` ciphertext primitive (partial)

`ADLL_DATA_CRYPTO_PRIMITIVE.md`. Primary blob at VA `0x180103000`
(length `0x153db2b` = 22,272,811 B, H=8.0000, chi² = 210.9) **could
not** be positively attributed to any standard primitive via static
bytes. **Byte-verified negatives:** no AES S-box / T-tables / Rcon
anywhere, 0 AES-NI opcodes in `.text`, no ChaCha/Salsa
`"expand 32/16-byte k"` constants, no Oodle / LZMA / zlib / gz / bz2 /
xz / zstd / LZ4 magic in the blob, no PEM / ASN.1 / BCrypt key
material, no Blowfish / Twofish / Camellia / Keccak / RC5 constants.
Prior "AES Rcon in a.dll" claim **refuted** — sites `0x1800f3ee0` /
`0x1800f3f38` are power-of-2 / saturating bitmask tables, not Rcon.
**Byte-verified positives (used elsewhere in the binary):** SHA-256
K-table @ VA `0x1800f69c0`, SHA-512 K-table @ VA `0x1800f9110`, SHA-1
NI code @ VA `0x1800a2400`, CRC32C table @ VA `0x1800f6d00`, TLS 1.2
PRF labels, RFC 3526 DH-2048 prime. Entry point `0x1800545aa` jumps
directly into the VMProtect monster section @ VA `0x18221a000` —
**the decryptor is behind VMP**. Three surviving hypotheses: (A)
VMP-custom stream cipher, (B) HKDF-SHA, (C) bit-sliced AES-CTR.
Decidable only via Unicorn/qiling emulation of the VMP body or a
corpus hit on the ciphertext signature.

### META4 — cross-vendor baseline (partial)

`CROSS_VENDOR_BASELINE_V2.md`. Shipped a full re-label: every
BattlEye / Vanguard / VAC / GameGuard / FACEIT claim re-tagged
`[primary-public, no-local]` / `[community, no-local]` /
`[inf, no-local]`. Re-verified 14 EAC-side claims against raw PE
bytes (1-import driver, Murmur3 fmix64 × 1176, FLT_REGISTRATION
byte layout, 2 byte-confirmed IOCTL handlers, b.dll zero-import /
no-TLS, a.dll 31 imports / no-TLS, svc tbs.dll (5) + ncrypt.dll (4)
imports, plaintext Epic URLs, `KPTM` marker, 24 `AntiCheat.*`
strings). Downgraded 4 V1 claims to `[inf]`: pinned thumbprint
`3CD980...47A8` (0 byte hits), driver QEMU string, a.dll
VBox / QEMU strings, `EacQuoteKey` registry string. What's still
partial: `TPM handle 0x810EAC00`, 9-key rolling cert pinning, and
Hyperion / Denuvo AC rows — either need retraction-with-citation or
new byte evidence; not covered this cycle.

---

## What didn't move (1)

- **META14** — Legal / ToS / interop-exception framing. Not a
  reverse-engineering task. Deferred.

---

## Numbers

| Metric | Value |
|---|---|
| New dossiers this cycle | 12 |
| Gaps closed cleanly | 8 |
| Gaps partial | 3 |
| Gaps deferred (non-RE) | 1 |
| Byte-verified anchor claims total | 232 |
| Inferred claims flagged in-text | 53 |
| New runnable harness scripts | 2 (`verify_harness.py`, `opsec_redact.py`) + 1 YAML + 1 JSON drop-in |
| Live-game executions | 0 |

---

## Downstream work flagged (cycle 3)

- **K3 propagation sweep.** The G008 universe shift (9,064 → 9,191,
  unique 4,877 → 5,007) still needs to propagate into 4 dependent
  dossiers that carry the stale counts: `K3_IS_VM_OPCODE.md`,
  `VMP_K3_OPCODE_FREQUENCY.md`, `K3_REUSE_ANALYSIS.md`,
  `K3_OPCODE_GROUPS_TOP50.md`. Re-emit their frequency tables from
  `extract/primary_handler_full_keys_FIXED.json`.
- **G009 / G014** — both still blocked on a dedicated VMP-opcode lifter
  (or Unicorn/qiling emulation for G014). Static ceiling genuinely hit.
- **META4** — TPM handle and 9-key pinning claim audit.
- **META8** — patch the 6 byte-string prefix / file-offset listing
  errors verifier flagged (non-load-bearing; headline findings stand).
- **META10 bonus** — pin VMProtect minor version (3.0 vs 3.5 vs 3.8)
  from dispatcher opcode-frequency profile.

---

## Invariant checks (end of cycle 2)

- Every new dossier is byte-anchored. Where a claim could not be
  reproduced from raw bytes it is explicitly labelled `[inferred]` or
  `ASSUME:` inline.
- No file touched outside `C:\Users\user\Downloads\eac\`.
- No live game / driver / service / untrusted binary executed. Only
  `pefile` + `capstone` + `struct` + stdlib hashing + `asn1crypto`.
- `BYTE_VERIFIED_CLAIMS.md` unchanged this cycle. Publication-safety
  audit is covered by `OPSEC_AUDIT.md`, which inventories the P1 / P2
  / P3 leak surface and ships an embedded redactor — the leak set
  **must** be scrubbed before any `traces/` publication.
