# EAC-EOS — MEGA_INDEX_V3

**115 documented artifacts, 65.0 MB total**

Covers every function in all 4 EAC binaries (11,915 + 5,236 svc x86 corrected = ~14,500 unique fn entries) with:
- Per-function metadata (size, insns, prologue, calls, strings, constants)
- Per-cluster disassembly representatives
- Call graphs 2 levels deep from known anchors
- Rule-based auto-labels per function
- Deep prose semantic analysis of 20+ confirmed anchors
- Cross-references: strings-to-functions, IAT-to-functions, callers-of-callee
- Multiple correction dossiers as earlier claims were refined

---

## Directory listing

### `(root)`

- `ANCHORS_DEEP_PROSE.md` (16 KB)
- `ARCHITECTURAL_FACTS.md` (10 KB)
- `BDLL_SYSCALLS.md` (9 KB)
- `CAPA_FINDINGS.md` (6 KB)
- `CORRECTIONS.md` (10 KB)
- `CORRECTIONS_V2.md` (6 KB)
- `CORRECTIONS_V3.md` (6 KB)
- `DYNAMIC_TOOLCHAIN_PLAN.md` (25 KB)
- `EAC_DEVIRT_DOSSIER.md` (17 KB)
- `EAC_FULL_ANALYSIS_FINAL.md` (19 KB)
- `EAC_MASTER_DOSSIER.md` (70 KB)
- `EAC_MASTER_DOSSIER_FINAL.md` (24 KB)
- `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` (168 KB)
- `FULL_EAC_DUMP_NOV22_2026.md` (53 KB)
- `FULL_EAC_DUMP_NOV22_2026_v2.md` (44 KB)
- `HANDLER_EXIT_TAXONOMY.md` (8 KB)
- `IAT_ANALYSIS.md` (4 KB)
- `MANUAL_MAP_FN_DOSSIER.md` (9 KB)
- `MASTER_INDEX.md` (13 KB)
- `MEGA_INDEX_V2.md` (4 KB)
- `OBF_LAYER_MAP.md` (7 KB)
- `ORCHESTRATORS_DEEP.md` (5 KB)
- `REPO_READY_FACTS_ONLY.md` (48 KB)
- `VMPROTECT_DEVIRT_COMPLETE.md` (13 KB)
- `VMPROTECT_DEVIRT_FINAL.md` (13 KB)
- `VMPROTECT_STRUCTURE.md` (10 KB)

### `extract\adll`

- `entropy.csv` (923 B)

### `extract\bdll`

- `entropy.csv` (1 KB)

### `extract\driver`

- `entropy.csv` (1 KB)
- `vmp_handler_edges.csv` (94 KB)

### `extract\driver\ghidra`

- `functions_all.csv` (177 KB)

### `extract\fn_dossier`

- `ALL_CLUSTERS.md` (789 B)
- `adll_18008f1b6_full.asm` (29 KB)
- `adll_clusters.md` (196 KB)
- `adll_deep.json` (1.2 MB)
- `adll_functions.json` (500 KB)
- `adll_index.csv` (68 KB)
- `adll_summary.md` (3 KB)
- `bdll_clusters.md` (397 KB)
- `bdll_deep.json` (4.0 MB)
- `bdll_functions.json` (2.0 MB)
- `bdll_index.csv` (274 KB)
- `bdll_summary.md` (4 KB)
- `driver_clusters.md` (300 KB)
- `driver_deep.json` (4.8 MB)
- `driver_functions.json` (3.9 MB)
- `driver_index.csv` (486 KB)
- `driver_summary.md` (4 KB)
- `fn_groups.json` (200 KB)
- `svc_clusters.md` (825 KB)
- `svc_clusters_x86.md` (418 KB)
- `svc_deep.json` (2.7 MB)
- `svc_deep_x86.json` (3.1 MB)
- `svc_iat_usage_x86.md` (17 KB)
- `svc_index.csv` (236 KB)

### `extract\fn_dossier\auto_labels`

- `_ALL_AUTO_LABELS.md` (2 KB)
- `adll_auto_labels.json` (78 KB)
- `bdll_auto_labels.json` (329 KB)
- `driver_auto_labels.json` (650 KB)
- `svc_auto_labels.json` (572 KB)

### `extract\fn_dossier\call_graphs`

- `adll_call_graph.md` (16 KB)
- `bdll_call_graph.md` (20 KB)
- `driver_call_graph.md` (9 KB)
- `svc_call_graph.md` (45 KB)

### `extract\fn_dossier\full_disasm_big`

- `adll_targeted_full_disasm.md` (5.6 MB)
- `bdll_targeted_full_disasm.md` (6.1 MB)
- `driver_targeted_full_disasm.md` (4.7 MB)
- `svc_targeted_full_disasm.md` (2.0 MB)

### `extract\fn_dossier\hotspots`

- `adll_hotspots.md` (7 KB)
- `bdll_hotspots.md` (6 KB)
- `driver_hotspots.md` (6 KB)
- `svc_hotspots.md` (5 KB)

### `extract\fn_dossier\orchestrators_deep`

- `adll_top10_orchestrators.md` (30 KB)
- `bdll_top10_orchestrators.md` (24 KB)
- `driver_top10_orchestrators.md` (22 KB)
- `svc_top10_orchestrators.md` (22 KB)

### `extract\fn_dossier\per_cluster_disasm`

- `adll_all_clusters_disasm.md` (705 KB)
- `bdll_all_clusters_disasm.md` (1.3 MB)
- `driver_all_clusters_disasm.md` (1.1 MB)
- `svc_all_clusters_disasm.md` (2.7 MB)

### `extract\fn_dossier\per_fn_dossier`

- `adll_every_function.md` (928 KB)
- `bdll_every_function.md` (3.4 MB)
- `driver_every_function.md` (5.0 MB)
- `svc_every_function.md` (2.9 MB)

### `extract\fn_dossier\strings_xref`

- `adll_strings.md` (16 KB)
- `bdll_strings.md` (10 KB)
- `driver_strings.md` (2 KB)
- `svc_strings.md` (104 B)
- `svc_strings_full.md` (110 B)
- `svc_strings_x86.md` (44 KB)

### `extract\public_refs`

- `bishop_README.md` (27 KB)
- `bishop_appendices_callback-family.md` (8 KB)
- `bishop_appendices_context-resolvers.md` (5 KB)
- `bishop_appendices_crypto.md` (2 KB)
- `bishop_appendices_device-control.md` (6 KB)
- `bishop_appendices_device-namespace-auth.md` (16 KB)
- `bishop_appendices_function-census.md` (9 KB)
- `bishop_appendices_interface-dataflow.md` (28 KB)
- `bishop_appendices_kernel-callbacks.md` (6 KB)
- `bishop_appendices_kernel-runtime.md` (34 KB)
- `bishop_appendices_kraken.md` (13 KB)
- `bishop_appendices_minifilter-pdb-layout.md` (5 KB)
- `bishop_appendices_name-policy.md` (19 KB)
- `bishop_appendices_native-resolver-census.md` (5 KB)
- `bishop_appendices_native-resolver-lifecycle.md` (3 KB)
- `bishop_appendices_object-access-policy.md` (21 KB)
- `bishop_appendices_privileged-sites.md` (5 KB)
- `bishop_appendices_process-timeline.md` (30 KB)
- `bishop_appendices_tpm.md` (5 KB)
- `bishop_docs_detection-surfaces.md` (12 KB)
- `bishop_docs_device-and-ipc.md` (7 KB)
- `bishop_docs_kernel-architecture.md` (10 KB)
- `goldzik_EVIDENCE.md` (5 KB)
- `goldzik_README.md` (8 KB)

### `extract\service`

- `entropy.csv` (898 B)


---

## Architecture summary

| Binary | Machine | Fns | Clusters | IAT | Scheme |
|---|---|---|---|---|---|
| driver.sys | x86-64 | 5,602 | 462 | 1 (FltRegisterFilter only) | Hash-dispatched + VMP |
| b.dll | x86-64 | 2,894 | 622 | 0 | Direct syscalls (106 sites) + hash-dispatched |
| a.dll | x86-64 | 689 | 300 | 31 | Standard IAT + VMP |
| svc.exe | **I386 32-bit** | 5,236 | 2,420 | 245 (215 used) | Standard IAT + runtime linking |

**Total: ~14,421 unique function entries across all 4 binaries.**
