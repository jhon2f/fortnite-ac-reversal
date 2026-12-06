# EAC Dossier — Documentation Audit Report

**Audit date:** 2026-12-03 → 2026-12-04 (notes tagged with either date belong to this single audit).
**Scope:** the documentation corpus at `C:\Users\user\Downloads\eac` — inventory, count verification, contradiction resolution, supersession enforcement, and consolidation.
**Companion deliverables:** `EAC_FINAL_DOSSIER.md` (authoritative synthesis) and `_MASTER_INDEX_FINAL.md` (complete current index).

**Boundary:** this audit finished the *documentation*. It performed no new reverse engineering of EAC's protections. The only binary reads were byte-verifications of constants already claimed in existing dossiers (dispatcher seed immediates, call sites, CSV row counts, file hashes). The dynamic-analysis gaps listed in §9 remain open and were deliberately not pursued.

---

## 1. Method

| Step | Tool | Output |
|---|---|---|
| Full-tree inventory (path/size/mtime) | `audit/audit_inventory.py` | `audit/inventory.json` |
| SHA-256 of the 4 sample binaries | same | `audit/binary_hashes.json` |
| CSV row-count verification | same | `audit/csv_counts.json` |
| Key-JSON entry count | same | `audit/json_checks.json` |
| Backtick file-reference existence check (595 root .md) | same | `audit/broken_refs.json` |
| Stale-claim regex scan (13 patterns) | `audit/audit_stale3.py` | `audit/stale_claims.json`, `audit/stale_hits.jsonl` |
| Dispatcher-base byte verification | `audit/verify_dispatcher_base.py` | `audit/dispatcher_base_check.json` |
| Subfolder structure exploration | `audit/explore_subdirs.py` | stdout (captured in §2) |

**Scan methodology note:** files ≤5 MB were scanned line-by-line in full; files >5 MB (per-chain data dumps, up to 1.1 GB) were scanned head-2000 + tail-2000 lines only. Rationale: stale *claims* live in headers/summaries; the dumps are data and were not edited. Two earlier full-scan attempts crashed (0xC0000005) inside the 540 MB `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md`; the tiered strategy completed cleanly. A background regex probe of that file reached ~2.7M lines without incident before being cancelled; root cause of the crash was not isolated (suspected environment/AV interaction, not corpus content).

**False-positive classes excluded from fixes:** chain numbers ("Chain 1956"), instruction indices ("[1956]"), instruction counts ("Length: 2915 instructions"), the corrections files quoting the claims they retract, and docs already carrying the corrected statement (e.g., `THE_NARRATIVE.md`, `EAC_MASTER_DOSSIER.md` §SHA-1 note, `FULL_EAC_DUMP_NOV22_2026_v2.md` Ob-callback section).

---

## 2. Verified corpus inventory

The root `dir` view (662 files, 2.77 GB) badly understates the corpus:

| Region | Files | Bytes | Content |
|---|---:|---:|---|
| **(root)** | 662 | 2,769,844,749 | 595 .md dossiers (2.60 GB), 6 CSV, 4 sample binaries, JSON/txt/logs |
| `extract/` | 158,014 | 15,537,018,873 | analysis scripts + data; **`extract/tools/` alone = 156,253 files / 15.2 GB** (cloned devirt toolchain build trees); `fn_dossier/` 105 files / 96.6 MB; `ghidra_project/` 142 MB |
| `devirt_chains/` | 6,129 | 2,216,084,511 | per-chain devirt output: driver 3,861 / bdll 1,641 / adll 627 |
| `tools/` | 7,418 | 1,838,708,956 | Ghidra 12.2 (909 MB), HyperDbg, MemProcFS, Titan source, capa rules/output, `dumps/` 198 MB |
| `devirt_traces/` | 284 | 701,366,916 | adll register-delta traces |
| `fortnite_side/` | 3 | 5,210,845 | `FortniteClient-Win64-Shipping_EAC_EOS.exe` + DefaultSettings.json + Settings.json |
| `workflow_dossier/` | 19 | 457,533 | 16 workflow JSON slices + `__final_doc.md` (72 KB) + gap findings |
| **Total** | **172,529** | **23,068,692,383** | |

Root .md count by generation (all stale): 240 → 289 → 300 → 302 claimed; **actual 595**. The Nov-24/25 sessions added ~295 dossiers that no index ever listed.

### Sample anchors (SHA-256, verified 2026-12-03)

| File | Size | SHA-256 |
|---|---:|---|
| `EasyAntiCheat_EOS.sys` | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| `EasyAntiCheat_EOS.dll` | 24,245,760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` |
| `EasyAntiCheat.packed (1).dll` | 36,403,128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` |
| `EasyAntiCheat_EOS.exe` | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |

The svc hash matches `REPO_READY_FACTS_ONLY.md` item 22 (cross-check passed).

---

## 3. Headline numbers verified against data

| Claim | Data source | Result |
|---|---|---|
| 14,421 functions total | `MASTER_ALL_FUNCTIONS.csv` | **14,421 data rows — MATCH** |
| driver 5,602 | `DRIVER_EVERY_FN_LABELED.csv` | **5,602 — MATCH** |
| b.dll 2,894 | `BDLL_EVERY_FN_LABELED.csv` | **2,894 — MATCH** |
| a.dll 689 | `ADLL_EVERY_FN_LABELED.csv` | **689 — MATCH** |
| svc 5,236 | `SVC_EVERY_FN_LABELED.csv` | **5,236 — MATCH** |
| 9,191 primary handler keys | `extract/primary_handler_full_keys.json` | **9,064 entries — SHORTFALL of 127** vs the 9,191 claimed VMENTER sites. `CORRECTION_V4` already flags ≥1 bad K3 in this JSON. The "27,192 key constants / 4,877 unique K3" figures inherit this uncertainty. |
| 77 named clusters | `NAMED_CLUSTERS.csv` | 77 rows (distinct from the 104 confirmed semantic labels; different units) |

### svc dual-census reconciliation (5,236 vs 1,341)

Both numbers are real but measure different things, and "100% svc coverage" claims conflated them:

- **5,236** = broad 32-bit prologue-scan census (`CORRECTIONS_V3`; `SVC_EVERY_FN_LABELED.csv`). Supersedes the wrong 2,730 x64-scan count.
- **1,341** = strict-boundary subset that received full line-by-line disassembly + semantic classification in the Nov-23 session (`SVC_ALL_1341_FUNCTIONS_LINE_BY_LINE.md`).
- "100% of svc functions" is true **only of the 1,341 subset** (25.6% of the census). Fixed in `_MASTER_INDEX.md`, `_SESSION_END_STATE.md`, `_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md` banners.

---

## 4. Contradiction resolved by byte-verification: dispatcher base

**The dispute:** `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md` (Nov 23 01:12) says both dispatcher seed subs derive base `0x140003DC3`, superseding `ALT_DISPATCHER_SEED_SUB.md`'s `0x14004dcc3`. But later docs — `VMP_CHAIN_PROGRAM_GRAPH.md` (Nov 24), `DRIVER_VMP_ALT_DISPATCHER_DEEP.md` and `VMP_ALT_CHAIN_REWALK.md` (Nov 25, the newest files in the corpus) — reverted to `0x14004dcc3` via a claimed immediate of `−0x389565E`.

**Byte-verification against `EasyAntiCheat_EOS.sys`** (`audit/verify_dispatcher_base.py`, results in `audit/dispatcher_base_check.json`):

| Sub | VA | Actual bytes | Immediate | Call site → retaddr | Derived base |
|---|---|---|---|---|---|
| primary | `0x14038d171` | `50 53 48 c7 c0 ec 6c c7 ff …` | `0xFFC76CEC` = **−0x389314** | `0x14038d0d2` → `0x14038d0d7` | **0x140003DC3** |
| alt | `0x14038d3bb` | `50 53 48 c7 c0 a2 6a c7 ff …` | `0xFFC76AA2` = **−0x38955E** | `0x14038d31c` → `0x14038d321` | **0x140003DC3** |

**Findings:**
1. The instruction is `48 C7 C0` (mov rax, imm32 sign-extended), **not** `48 B8` (movabs imm64) as V5's prose implies.
2. **V5's conclusion is correct; V5's arithmetic display contains a typo** (it prints −0x3895EE; the actual value is −0x38955E).
3. The Nov-25 constant `−0x389565E` / base `0x14004DCC3` **does not exist in the binary**. The Nov-25 session regressed to the pre-V5 error, and `VMP_ALT_CHAIN_REWALK.md`'s re-walk results computed with that base are suspect.
4. **Still open (modeling, not bytes):** V5 itself notes the primary sub stores to `[r12+0xc8]` which is then clobbered by an xmm14 store, while handlers read `[r12+0xc0]`. How primary chains obtain their base value is unresolved in the corpus. This audit did not pursue it (new RE).

**Action:** supersession banners added to all 10 documents carrying `0x14004dcc3` (see §8).

---

## 5. Supersession register (corrections history, enforced)

| Correction | Retracts | Verified replacement |
|---|---|---|
| `CORRECTIONS.md` §1 | "31 VM entries across 3 binaries" (VMPLift heuristic flags) | Driver flags = native fns; b.dll flags = VMP-mutated call stubs; a.dll list incomplete. Real dispatchers: `0x14038d063` (primary, 9,191 sites) / `0x14038d2b0` (alt, 2,865) |
| §2 | 11 misclassified driver VAs | Native identities (TLV serializer `0x140004ef0`, inflate decoder, CRT epilogues, encrypted-call helpers, etc.) |
| §3 | "21 SHA-1 callers in b.dll" | Call sites target neighbor fn `0x18000d5e2`; range check bled across boundary |
| §4 | "EAC Ob callbacks strip PROCESS_VM_READ" folklore | **Identity access transform** — audit/record-linking, no stripping (this build) |
| §5 | 15 IOCTLs with named semantics | 15 handlers exist; only 2 high-confidence (`0x22E04B` SESSION_AUTH, `0x22E00F` READ_MEM); 13 shape-inferred; auth per-EPROCESS |
| §6 | inline-obf counts 1,956/4,844/2,915 | **4,278 / 12,128 / 6,909 = 23,315** (both REX.B variants) |
| §7 | "16 operations classified" | Heuristic first-block labels, not VM semantics |
| `CORRECTIONS_V2` V2-1 | "34 MB encrypted .data payload decrypted at runtime" | .data NOT transformed at load; runtime-vs-disk diff 265,654 B (0.8%), mostly BSS/init |
| V2-2 | "export d = 1-byte ret decoy" | `c3 cc` trap + real function body; unclean-stack call executes it |
| V2-3..6 | implicit "a.dll refuses non-game hosts" | LoadLibraryW succeeds; exports a/e need pointer args; b() inits internal vtable; ASLR relocs clean |
| `CORRECTIONS_V3` | svc x64 assumption; 2,730 fns; 0 strings | svc = I386; **5,236 fns; 835 strings; 215/245 IAT reachable** |
| `CORRECTION_V4` | K3 extraction integrity | ≥1 wrong K3 (`0x141faf5a5`: recorded `0xd0e899d0ba13a537`, actual `0x5c66e913d2f10ada`); 4,877 unique-K3 count approximate |
| `CORRECTION_V5` | alt base `0x14004dcc3` | Both bases `0x140003DC3` — **re-confirmed by this audit's byte check (§4)** |

**Audit finding about the corrections themselves:** `CORRECTIONS.md` §6 claims "OBF_LAYER_MAP.md v2 (current on disk) carries the corrected counts" — **false at audit time**: the on-disk file still had the first-revision table. Fixed in place (table + total now corrected, banner added).

**Nuance preserved — .data entropy:** `REPO_READY_FACTS_ONLY.md` item 11 measured .data entropy 7.9971 (high). V2-1 showed no load-time transformation. Both can hold: high-entropy *stored* content that is not decrypted at load. The superseded claim is specifically "encrypted payload **decrypted at runtime**"; the nature of the high-entropy content remains an open question, not a resolved "plaintext" claim.

**Nuance preserved — Ob rights:** `REPO_READY_FACTS_ONLY.md` (Nov 22 12:27) said "do not claim either way for our build"; `CORRECTIONS.md` §4 (Nov 22 16:33, later, workflow byte-verified) asserts identity transform for this build. The later verified claim wins; banner added to REPO_READY cross-referencing it.

---

## 6. Confidence downgrades surfaced by the audit

1. **Stage 116 negative result** (`DRIVER_DETECTION_CALLBACKS.md`, Nov 25): the LEA→fmix64-hash-pool attribution scan matched **0 of 8** documented callback VAs (254 resolved indirect-call sites, none landing on the §8 table). The doc's "Interpretation" spins this as design confirmation; the honest reading is that **static registration-site attribution failed**, and the callback suite rests on strings + architecture inference + a *different build's* public analysis (BishopTopG). The final dossier presents it accordingly.
2. **"100%" semantic claims are statistical.** `_ALL_7_GAPS_CLOSED_FINAL.md` Gap 5 admits handler "semantics" = operation-mix tagging from disasm, not manual per-handler verification. Manual chain interpretation covers **500 / 14,845 (3.4%)**. The 99.86% MEM_HASH_SCAN classification is execution-profile + instruction-mix inference (99.2% passed hash determinism/avalanche tests) — strong evidence, but not per-chain manual proof.
3. **IOCTL codes:** `REPO_READY_FACTS_ONLY.md` item 25 notes `0x22e007..0x22e06b` were NOT found as plain immediates in this sample (they come from a different build); `CORRECTIONS.md` §5 documents 15 handlers via dispatch analysis. These reconcile only if the codes were recovered at VM/dispatch level, not plain byte scan. Confidence: 2 high / 13 low, codes' byte-presence unconfirmed.
4. **K3/keys shortfall:** 9,064 extracted primary keys vs 9,191 claimed sites (§3), plus V4's known extraction error → treat 4,877 unique opcodes as approximate.
5. **Cross-build contamination risk:** several docs mix BishopTopG/goldzik1 public-repo findings (different builds) with this sample's bytes. `REPO_READY_FACTS_ONLY.md` §C is the discipline model; the final dossier keeps the separation.

---

## 7. Broken internal references (real ones)

Missing files referenced by root dossiers (the rest of `audit/broken_refs.json` is false positives: Windows DLL names, binary nicknames `a.dll`/`b.dll`/`game.bin`, extracted strings, external tools):

| Referenced by | Missing |
|---|---|
| `DETECTION_process_blacklist.md` | `scratchpad/find_caller_context.py`, `find_callers.py`, `scan_exes.py`, `scan_fragments2.py`, `scan_procs.py` |
| `DETECTION_registry_watchlist.md` | `scratchpad/adll_xref_ctx.py`, `driver_check.py`, `eossdk_targeted.py`, `reg_results.json`, `reg_scan.py` |
| `MANUAL_MAP_FN_DOSSIER.md` | `extract/stage15_manualmap_dossier.py` |
| `OBF_LAYER_MAP.md` | `obf_layer_scan.py` |
| `VMP_ALT_K_WALK_SIMULATION.md` | `PRIMARY_K_FORMULA_SOLVED.md` |
| `VMP_CHAIN_WALK_VERIFIED.md` | `VMP_EXIT_HELPER.md` |
| `FULL_EAC_DUMP_NOV22_2026.md` | `fn-ac-audit-notes.md` |
| `MASTER_INDEX.md` | workflow JSONs cited with abbreviated `...` names (actual files exist in `workflow_dossier/`; full names in `_MASTER_INDEX_FINAL.md`) |

The missing scripts cannot be regenerated by this audit (they were analysis tooling); the findings they produced remain documented in the dossiers themselves. References left as-is; this table is the record.

---

## 8. Changes made (in-place fixes)

All edits are additive banners or flagged inline corrections; no original analysis text was deleted. 26 files touched:

**Inline number corrections + banners:** `__README_START_HERE.md` (headline + latest-session counts), `_THE_MASTER_FILE.md` (83→104, 5,481→6,076, 38.0%→42.1%, 2→3 workflows), `_MASTER_INDEX.md` (300→595 dossiers; svc coverage clarified; handler-classification caveat), `OBF_LAYER_MAP.md` (corrected table 6,909/12,128/4,278; total 23,315), `ANCHORS_DEEP_PROSE.md` (svc 2,730→5,236), `_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md` (289→595 note).

**Dispatcher-base supersession banners (byte-refuted 0x14004dcc3):** `ALT_DISPATCHER_SEED_SUB.md`, `DRIVER_VMP_ALT_DISPATCHER_DEEP.md`, `VMP_ALT_CHAIN_REWALK.md`, `VMP_ARCHITECTURE_COMPLETE.md`, `VMP_CHAIN_PROGRAM_GRAPH.md`, `SESSION_FINAL_ARCHITECTURE_SUMMARY.md`, `FINAL_SESSION_TALLY_V3.md`, `NEW_FINDINGS_INDEX.md`, `_CONSOLIDATED_FINDINGS_NOV23.md`.

**Encrypted-payload / 31-entries supersession banners:** `EAC_FULL_ANALYSIS_FINAL.md`, `FULL_EAC_DUMP_NOV22_2026.md`, `FULL_EAC_DUMP_NOV22_2026_v2.md`, `VMPROTECT_DEVIRT_COMPLETE.md`, `ADLL_PREFLIGHT_HANDOFF.md`, `REPO_READY_FACTS_ONLY.md` (items 10/11 + Ob-rights cross-ref), `MASTER_VERIFICATION_STATUS.md`.

**Label-list supersession:** `ALL_CONFIRMED_SEMANTIC_NAMES.md` (→ V3).

**Historical-snapshot banners:** `_END_OF_AUTONOMOUS_RUN.md`, `_SESSION_END_STATE.md`, `_ALL_7_GAPS_CLOSED_FINAL.md`, `_FINAL.md`.

**New files:** `_AUDIT_REPORT.md`, `EAC_FINAL_DOSSIER.md`, `_MASTER_INDEX_FINAL.md`, `audit/` (scripts + JSON reports).

---

## 9. What remains open (documented, NOT pursued)

These are the corpus's own static-ceiling items. Closing them requires new dynamic RE of EAC's protections, which this audit deliberately did not perform:

1. b.dll custom API-hash scheme (lives in VMP; not any standard hash tested).
2. Runtime syscall IDs at the 106 direct-syscall sites (55 XOR constants; needs runtime context).
3. 13/15 IOCTL semantics (shape-inferred only).
4. Full VM-opcode semantics for the ~4,877 K3-indexed operations (needs symbolic lift).
5. b.dll scanner init path (DllMain stub, no TLS; CreateThread candidate untraced).
6. Primary dispatcher's `[r12+0xc0]` base-consumption mechanism (V5's open question; §4).
7. Static attribution of kernel-callback registration sites (Stage 116 got 0/8; §6).
8. Nature of a.dll .data high-entropy content (§5 nuance).
9. K3 extraction re-run to fix the 127-key shortfall + V4 error (§3).

`DYNAMIC_TOOLCHAIN_PLAN.md` documents the installed tooling for whoever does that work; it is out of scope for this documentation audit.

---

## 10. Reproduction

```
python audit\audit_inventory.py        # inventory + hashes + CSV/JSON checks + broken refs
python audit\audit_stale3.py           # stale-claim scan (resumable; tiered by size)
python audit\verify_dispatcher_base.py # dispatcher-base byte verification + chronology
python audit\explore_subdirs.py        # subfolder structure
python audit\summary.py                # inventory summary tables
```

All outputs land in `audit/`. The corpus's own analysis infrastructure (`extract/`, 3,000+ scripts) is untouched.
