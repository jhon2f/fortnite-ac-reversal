# EAC-EOS RE Session — START HERE

> **AUDIT NOTE (2026-12-03):** Corpus reconciled. Actual: **662 root files / 595 root .md dossiers (~2.6 GB)**; full tree **172,529 files / ~23 GB** (incl. cloned toolchain source under `extract/`, `tools/`). The "596/618 files, 122 MB" figures below are stale session snapshots. **Authoritative current entry points: `EAC_FINAL_DOSSIER.md` + `_MASTER_INDEX_FINAL.md`.** Full reconciliation: `_AUDIT_REPORT.md`.

**595 root .md dossiers (~2.6 GB)** of byte-verified reverse-engineering output covering **14,421 functions across 4 binaries** (counts reconciled 2026-12-03).

## Read in this order

### Tier 0 — current authority (added by the 2026-12-04 documentation audit)
- `EAC_FINAL_DOSSIER.md` — **authoritative synthesis**, all corrections applied, honest confidence tiers
- `_AUDIT_REPORT.md` — verified counts, resolved contradictions, changes made, open gaps
- `_MASTER_INDEX_FINAL.md` — **complete current index** (supersedes all older indexes)

### Tier 1 — the 60-second overview (historical snapshots)
1. `_THE_MASTER_FILE.md` — headline findings (numbers reconciled in place; synthesis superseded by `EAC_FINAL_DOSSIER.md`)
2. `_SESSION_TOTALS.md` — counts snapshot
3. `_FINAL_STATUS.md` — coverage + remaining gaps

### Tier 2 — narrative walkthroughs
4. `THE_NARRATIVE.md` — cold-boot-to-runtime architecture
5. `EAC_MASTER_DOSSIER.md` — 18-section main reference (72 KB)
6. `ARCHITECTURAL_FACTS.md` — rock-solid byte-verified facts only
7. `CORRECTIONS.md` + `CORRECTIONS_V2.md` + `CORRECTIONS_V3.md` — everything we corrected mid-session

### Tier 3 — verified semantic labels
8. `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md` — 104 adversarially-verified cluster labels
9. `CONFIRMED_WITH_DISASM.md` — each with full disasm
10. `CONFIRMED_FULL_BODY_DISASM.md` — complete bodies (1.4 MB)
11. `TOP_CLUSTERS_PATTERN_VERIFIED.md` — pattern propagation proof

### Tier 4 — deep dives
12. `VMP_PRIMARY_HANDLER_SPINE.md` — complete VMP template
13. `K3_IS_VM_OPCODE.md` — K3 = VM opcode identifier (4,877 ops)
14. `ALT_HANDLER_ARCHITECTURE.md` — alt pool is custom-entry not uniform
15. `VM_CONTEXT_FULL_CATALOG.md` — 77 VM state slots
16. `VM_CONTEXT_READ_WRITE.md` — R/W pattern per slot
17. `BDLL_SYSCALLS.md` — 106 direct syscall sites
18. `ADLL_EXPORT_TRAMPOLINES.md` — all 5 exports are VMP trampolines
19. `MANUAL_MAP_FN_DOSSIER.md` — a.dll manual-map fn deep dive
20. `OBF_LAYER_MAP.md` — 5-layer obf accounting (23,315 sites)
21. `HANDLER_EXIT_TAXONOMY.md` + `FULL_73_HANDLER_EXIT_CLASSES.md` — 73 handler-exit classes
22. `CAPA_FINDINGS.md` — capa capability detection results
23. `CROSS_BINARY_CODE_SHARING.md` — 103 byte-identical function matches
24. `CROSS_BINARY_CODE_SHARING.md` + `SHARED_CONSTANTS_CLASSIFIED.md` + `MYSTERY_CONSTANTS_DEEP.md` — cross-TU evidence

### Tier 5 — per-binary everything
25. `MASTER_ALL_FUNCTIONS.csv` — 14,421 rows (every fn in every binary)
26. `{DRIVER,BDLL,ADLL,SVC}_EVERY_FN_LABELED.csv` — per-binary one-liners
27. `extract/fn_dossier/per_fn_dossier/*` — per-function metadata entries
28. `extract/fn_dossier/per_cluster_disasm/*` — representative disasm per cluster
29. `extract/fn_dossier/all_substantial_fns_full_disasm/*` — 4,957 full disasms in 18 chunks
30. `extract/fn_dossier/orchestrators_full_disasm/*` — 195 orchestrator bodies
31. `extract/fn_dossier/hotspots/*` — hot callees per binary
32. `extract/fn_dossier/call_graphs/*` — 2-level call graphs
33. `extract/fn_dossier/auto_labels/*` — rule-based labels for every fn
34. `extract/fn_dossier/strings_xref/*` — strings → calling functions
35. `extract/fn_dossier/cross_ref/*` — confirmed-inheritance map

### Tier 6 — special topics
36. `VMENTER_FULL_RESOLVED.md` — 9,191 primary VMENTER sites with VIP seeds + first handlers
37. `ALT_VMENTER_RESOLVED.md` — 2,865 alt VMENTER sites
38. `VMP_HANDLER_KEYS.md` — per-handler K1/K2 pairs
39. `VMP_TO_NATIVE_CALLS.md` — 266 native escape points from VMP
40. `IAT_ANALYSIS.md` — b.dll has ZERO IAT
41. `MASTER_IAT_USAGE.md` — all 219 IAT symbols cross-binary
42. `SVC_IAT_BY_CATEGORY.md` — svc IAT grouped by capability
43. `SVC_IAT_TO_FN_MAP.md` — which svc fns use which import
44. `SVC_WINSOCK_FNS_DISASM.md` — 35 Winsock fns in svc
45. `SVC_FNS_BY_CAPABILITY.md` — fns grouped by Winsock/TLS/Registry/etc.

### Tier 7 — static ceiling + next steps
46. `DYNAMIC_TOOLCHAIN_PLAN.md` — install + run commands for Frida/HyperDbg/Dumpulator/etc.
47. All tools installed: pe-sieve, hollows_hunter, mal_unpack, MemProcFS, HyperDbg, WinDbg CLI, Volatility 3, pyghidra, flare-capa, hashdb-cli, pyvex, miasm, qiling, unicorn, capstone 5, iced-x86, LIEF

## Headline numbers

- **14,421 functions** documented
- **104 cluster semantic labels** adversarially confirmed
- **6,076 functions** inherit confirmed labels (42.1%)
- **12,056 VMENTER sites** in driver (9,191 primary + 2,865 alt)
- **27,192 per-handler key constants** extracted (K1/K2/K3)
- **4,877 unique K3 opcode identifiers** (VM operation count)
- **23,315 inline-obf sites** quantified
- **103 byte-identical function pairs** across binaries (code sharing)
- **106 direct syscall sites** in b.dll
- **73 handler-exit signature classes**
- **77 VM state field slots** mapped
- **3 workflows** (54+ agents, 3.5M+ tokens)


---

## Latest session counts

- **662 root files / 595 root .md dossiers (~2.6 GB); full tree 172,529 files (~23 GB)** — reconciled 2026-12-04 (was "618 files, 122.2 MB")
- **595 root-level dossiers** (was "138" — stale snapshot)
- **997,132 unique 64-bit obf constants** (734k high-entropy obf multipliers, 989k total uses)
- **1,490,613 total movabs imm64 occurrences** across 3 virtualized binaries
- **14,421 functions** documented
- **104 adversarially confirmed** cluster semantic labels
- **6,076 functions inherit** confirmed labels (42.1%)
- **12,056 VMENTER entry points** fully mapped (9,191+2,865)
- **27,192 per-handler key constants** extracted (K1+K2+K3)
- **4,877 unique K3 opcodes** = VM operation count
- **106 direct syscall sites** in b.dll
- **73 handler-exit signature classes**
- **77 VM-state field slots**
- **23,315 inline-obf pointer-arith sites**
- **103 byte-identical function pairs** across binaries (cross-TU sharing)
- **3 workflow runs** (54+ agents, ~3.5M+ tokens)
