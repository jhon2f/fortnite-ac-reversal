# EAC-EOS — final deliverable index

**519 files, 114.1 MB**. Every function in every binary metadata + disasm documented.

---

## Root-level dossiers (51)

Start here — these are the synthesized narrative/analysis docs.

- `ADLL_NATIVE_FNS_DEEP.md` (127 KB)
- `ANCHORS_DEEP_PROSE.md` (16 KB)
- `ARCHITECTURAL_FACTS.md` (10 KB)
- `BDLL_NATIVE_FNS_DEEP.md` (131 KB)
- `BDLL_SYSCALLS.md` (9 KB)
- `CAPA_FINDINGS.md` (6 KB)
- `CONFIRMED_SEMANTIC_NAMES.md` (101 KB)
- `CONFIRMED_WITH_DISASM.md` (212 KB)
- `CORRECTIONS.md` (10 KB)
- `CORRECTIONS_V2.md` (6 KB)
- `CORRECTIONS_V3.md` (6 KB)
- `CROSS_BINARY_CODE_SHARING.md` (6 KB)
- `DRIVER_ENTRY_CHAIN.md` (6 KB)
- `DRIVER_NATIVE_FNS_DEEP.md` (126 KB)
- `DYNAMIC_TOOLCHAIN_PLAN.md` (25 KB)
- `EAC_DEVIRT_DOSSIER.md` (17 KB)
- `EAC_FULL_ANALYSIS_FINAL.md` (19 KB)
- `EAC_MASTER_DOSSIER.md` (70 KB)
- `EAC_MASTER_DOSSIER_FINAL.md` (24 KB)
- `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` (168 KB)
- `EVERY_FUNCTION_DOSSIER.md` (444 KB)
- `FINAL_INDEX.md` (9 KB)
- `FINAL_SYNTHESIS.md` (13 KB)
- `FULL_EAC_DUMP_NOV22_2026.md` (53 KB)
- `FULL_EAC_DUMP_NOV22_2026_v2.md` (44 KB)
- `HANDLER_EXIT_TAXONOMY.md` (8 KB)
- `HIGH_VALUE_FNS.md` (44 KB)
- `HOT_HELPERS_DEEP.md` (11 KB)
- `IAT_ANALYSIS.md` (4 KB)
- `LABEL_PROPAGATION.md` (52 KB)
- `MANUAL_MAP_FN_DOSSIER.md` (9 KB)
- `MASTER_INDEX.md` (13 KB)
- `MASTER_PER_FN_ROLES.md` (11 KB)
- `MEGA_INDEX_V2.md` (4 KB)
- `MEGA_INDEX_V3.md` (6 KB)
- `OBF_LAYER_MAP.md` (7 KB)
- `ORCHESTRATORS_DEEP.md` (5 KB)
- `REPO_READY_FACTS_ONLY.md` (48 KB)
- `SEMANTIC_COVERAGE.md` (2 KB)
- `SHARED_CONSTANTS.md` (3 KB)
- `SHARED_CONSTANTS_CLASSIFIED.md` (3 KB)
- `STRING_DRIVEN_FNS.md` (5 KB)
- `THE_NARRATIVE.md` (15 KB)
- `TOP_CLUSTERS_PATTERN_VERIFIED.md` (126 KB)
- `UNIFIED_SEMANTIC_VIEW.md` (50 KB)
- `VMENTER_PRE_PATTERNS.md` (20 KB)
- `VMPROTECT_DEVIRT_COMPLETE.md` (13 KB)
- `VMPROTECT_DEVIRT_FINAL.md` (13 KB)
- `VMPROTECT_STRUCTURE.md` (10 KB)
- `VMP_INTERNALS_DEEP.md` (28 KB)
- `VMP_VMENTER_SITES.md` (17 KB)

## Subdirectories

### `extract` (13 files, 457 KB)

- `adll_syscalls.json` (2 B)
- `bdll_syscalls.json` (112 B)
- `bdll_syscalls_resolved.json` (41 KB)
- `driver_exit_signatures.json` (136 B)
- `driver_exit_signatures_v2.json` (3 KB)
- `driver_exit_sigs_v3.json` (11 KB)
- `driver_exit_sigs_v5.json` (15 KB)
- `driver_exit_sigs_v6.json` (33 KB)
- `driver_exit_sigs_v6_annotated.json` (18 KB)
- `driver_syscalls.json` (2 B)
- `handler_exit_classes.json` (32 KB)
- `svc_syscalls.json` (2 B)
- `vmp_devirt_research.json` (304 KB)

### `extract\adll` (6 files, 202 KB)

- `entropy.csv` (923 B)
- `func_classifications.json` (69 KB)
- `pdata_funcs.json` (80 KB)
- `pe.json` (10 KB)
- `strings_cat.json` (44 KB)
- `vm_entries.json` (2 B)

### `extract\adll\decrypt_hunt` (1 files, 4 KB)

- `decrypt_hunt.json` (4 KB)

### `extract\adll\stage2` (2 files, 116 KB)

- `function_classifier.json` (112 KB)
- `vm_entries.json` (4 KB)

### `extract\adll\stage4` (2 files, 4.7 MB)

- `unicorn_summary.json` (8 KB)
- `unicorn_vm_trace.json` (4.7 MB)

### `extract\bdll` (6 files, 648 KB)

- `entropy.csv` (1 KB)
- `func_classifications.json` (287 KB)
- `pdata_funcs.json` (338 KB)
- `pe.json` (6 KB)
- `strings_cat.json` (16 KB)
- `vm_entries.json` (2 B)

### `extract\bdll\stage2` (2 files, 474 KB)

- `function_classifier.json` (473 KB)
- `vm_entries.json` (721 B)

### `extract\bdll\stage4` (2 files, 830 KB)

- `unicorn_summary.json` (2 KB)
- `unicorn_vm_trace.json` (829 KB)

### `extract\bdll\stage6` (2 files, 47 KB)

- `bb_frequency.json` (45 KB)
- `per_entry_summary.json` (2 KB)

### `extract\bdll\stage7` (2 files, 1 KB)

- `dispatcher_candidates.json` (32 B)
- `register_usage_summary.json` (611 B)

### `extract\driver` (8 files, 1.3 MB)

- `entropy.csv` (1 KB)
- `func_classifications.json` (553 KB)
- `pdata_funcs.json` (655 KB)
- `pe.json` (8 KB)
- `strings_cat.json` (14 KB)
- `vm_entries.json` (2 B)
- `vmp_handler_edges.csv` (94 KB)
- `vmp_handler_map.json` (3 KB)

### `extract\driver\ghidra` (1 files, 177 KB)

- `functions_all.csv` (177 KB)

### `extract\driver\stage10` (2 files, 4 KB)

- `chains.json` (3 KB)
- `full_chains.json` (2 KB)

### `extract\driver\stage11` (1 files, 1 KB)

- `first_handlers.json` (1 KB)

### `extract\driver\stage12` (1 files, 11 KB)

- `unicorn_chain_summary.json` (11 KB)

### `extract\driver\stage13` (13 files, 227 KB)

- `entry10_trace.json` (18 KB)
- `entry11_trace.json` (18 KB)
- `entry12_trace.json` (18 KB)
- `entry1_trace.json` (18 KB)
- `entry2_trace.json` (18 KB)
- `entry3_trace.json` (18 KB)
- `entry4_trace.json` (18 KB)
- `entry5_trace.json` (19 KB)
- `entry6_trace.json` (18 KB)
- `entry7_trace.json` (18 KB)
- `entry8_trace.json` (19 KB)
- `entry9_trace.json` (19 KB)
- `summary.json` (8 KB)

### `extract\driver\stage2` (2 files, 916 KB)

- `function_classifier.json` (914 KB)
- `vm_entries.json` (2 KB)

### `extract\driver\stage4` (2 files, 3.3 MB)

- `unicorn_summary.json` (6 KB)
- `unicorn_vm_trace.json` (3.2 MB)

### `extract\driver\stage6` (2 files, 51 KB)

- `bb_frequency.json` (45 KB)
- `per_entry_summary.json` (6 KB)

### `extract\driver\stage7` (2 files, 3 KB)

- `dispatcher_candidates.json` (923 B)
- `register_usage_summary.json` (2 KB)

### `extract\driver\stage8_chains` (1 files, 2 KB)

- `chains.json` (2 KB)

### `extract\driver\stage9` (1 files, 10 KB)

- `entry_chains.json` (10 KB)

### `extract\fn_dossier` (26 files, 25.6 MB)

- `ALL_CLUSTERS.md` (789 B)
- `EVERY_FUNCTION_DOSSIER.md` (82 KB)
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
- `cross_binary_matches.md` (17 KB)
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

### `extract\fn_dossier\all_substantial_fns_full_disasm` (18 files, 25.2 MB)

- `adll_chunk000_disasm.md` (1.7 MB)
- `adll_chunk001_disasm.md` (1.6 MB)
- `bdll_chunk000_disasm.md` (1.5 MB)
- `bdll_chunk001_disasm.md` (1.6 MB)
- `bdll_chunk002_disasm.md` (1.6 MB)
- `bdll_chunk003_disasm.md` (1.7 MB)
- `bdll_chunk004_disasm.md` (1.7 MB)
- `bdll_chunk005_disasm.md` (1.6 MB)
- `driver_chunk000_disasm.md` (1.5 MB)
- `driver_chunk001_disasm.md` (1.6 MB)
- `driver_chunk002_disasm.md` (1.6 MB)
- `driver_chunk003_disasm.md` (1.7 MB)
- `driver_chunk004_disasm.md` (159 KB)
- `svc_chunk000_disasm.md` (1.1 MB)
- `svc_chunk001_disasm.md` (1.2 MB)
- `svc_chunk002_disasm.md` (1.3 MB)
- `svc_chunk003_disasm.md` (1.3 MB)
- `svc_chunk004_disasm.md` (740 KB)

### `extract\fn_dossier\auto_labels` (5 files, 1.6 MB)

- `_ALL_AUTO_LABELS.md` (2 KB)
- `adll_auto_labels.json` (78 KB)
- `bdll_auto_labels.json` (329 KB)
- `driver_auto_labels.json` (650 KB)
- `svc_auto_labels.json` (572 KB)

### `extract\fn_dossier\by_label` (4 files, 200 KB)

- `adll_by_label.md` (11 KB)
- `bdll_by_label.md` (43 KB)
- `driver_by_label.md` (83 KB)
- `svc_by_label.md` (63 KB)

### `extract\fn_dossier\call_graphs` (4 files, 90 KB)

- `adll_call_graph.md` (16 KB)
- `bdll_call_graph.md` (20 KB)
- `driver_call_graph.md` (9 KB)
- `svc_call_graph.md` (45 KB)

### `extract\fn_dossier\confirmed_cluster_members` (10 files, 163 KB)

- `bdll_0x18001e4ca_Inline-obf_hash-resolved_API_wrapper_M,_.md` (8 KB)
- `bdll_0x180073be0_Inline-obf_hash-resolved_API_wrapper_M,_.md` (9 KB)
- `bdll_0x180161a10_Inline-obf_hash-resolved_API_orchestrato.md` (31 KB)
- `bdll_0x18021e49c_Inline-obf_hash-resolved_API_orchestrato.md` (3 KB)
- `bdll_0x180390a33_VMP_continuation-pop_tail_trampoline_3-c.md` (14 KB)
- `bdll_0x18039221f_VMP_handler_shell_wrapping_an_inline-obf.md` (19 KB)
- `driver_0x1400193c1_Inline-obf_concurrent_hash-slot_CAS_lock.md` (30 KB)
- `driver_0x140220000_Inline-obf_large_function-pointer_dispat.md` (19 KB)
- `driver_0x14038f750_VMP_handler_body_—_pop_operand,_write_re.md` (13 KB)
- `driver_0x1403914b5_VMP_handler_with_sub-dispatcher_call_pai.md` (17 KB)

### `extract\fn_dossier\cross_ref` (4 files, 90 KB)

- `adll_confirmed_inheritance.md` (4 KB)
- `bdll_confirmed_inheritance.md` (20 KB)
- `driver_confirmed_inheritance.md` (61 KB)
- `svc_confirmed_inheritance.md` (5 KB)

### `extract\fn_dossier\every_fn_one_liners` (4 files, 603 KB)

- `adll_one_liners.csv` (32 KB)
- `bdll_one_liners.csv` (131 KB)
- `driver_one_liners.csv` (243 KB)
- `svc_one_liners.csv` (198 KB)

### `extract\fn_dossier\full_disasm_big` (4 files, 18.4 MB)

- `adll_targeted_full_disasm.md` (5.6 MB)
- `bdll_targeted_full_disasm.md` (6.1 MB)
- `driver_targeted_full_disasm.md` (4.7 MB)
- `svc_targeted_full_disasm.md` (2.0 MB)

### `extract\fn_dossier\hotspots` (4 files, 24 KB)

- `adll_hotspots.md` (7 KB)
- `bdll_hotspots.md` (6 KB)
- `driver_hotspots.md` (6 KB)
- `svc_hotspots.md` (5 KB)

### `extract\fn_dossier\orchestrators_deep` (4 files, 98 KB)

- `adll_top10_orchestrators.md` (30 KB)
- `bdll_top10_orchestrators.md` (24 KB)
- `driver_top10_orchestrators.md` (22 KB)
- `svc_top10_orchestrators.md` (22 KB)

### `extract\fn_dossier\orchestrators_full_disasm` (4 files, 1.9 MB)

- `adll_all_orchestrators_disasm.md` (311 KB)
- `bdll_all_orchestrators_disasm.md` (624 KB)
- `driver_all_orchestrators_disasm.md` (444 KB)
- `svc_all_orchestrators_disasm.md` (580 KB)

### `extract\fn_dossier\per_cluster_disasm` (4 files, 5.8 MB)

- `adll_all_clusters_disasm.md` (705 KB)
- `bdll_all_clusters_disasm.md` (1.3 MB)
- `driver_all_clusters_disasm.md` (1.1 MB)
- `svc_all_clusters_disasm.md` (2.7 MB)

### `extract\fn_dossier\per_fn_dossier` (4 files, 12.2 MB)

- `adll_every_function.md` (928 KB)
- `bdll_every_function.md` (3.4 MB)
- `driver_every_function.md` (5.0 MB)
- `svc_every_function.md` (2.9 MB)

### `extract\fn_dossier\strings_xref` (6 files, 72 KB)

- `adll_strings.md` (16 KB)
- `bdll_strings.md` (10 KB)
- `driver_strings.md` (2 KB)
- `svc_strings.md` (104 B)
- `svc_strings_full.md` (110 B)
- `svc_strings_x86.md` (44 KB)

### `extract\obf_catalog` (3 files, 3.8 MB)

- `adll_obf_sites.json` (716 KB)
- `bdll_obf_sites.json` (2.0 MB)
- `driver_obf_sites.json` (1.2 MB)

### `extract\obf_resolved` (2 files, 1.3 MB)

- `adll_resolved.json` (349 KB)
- `bdll_resolved.json` (998 KB)

### `extract\public_refs` (24 files, 291 KB)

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

### `extract\service` (6 files, 64 KB)

- `entropy.csv` (898 B)
- `func_classifications.json` (2 B)
- `pdata_funcs.json` (175 B)
- `pe.json` (36 KB)
- `strings_cat.json` (27 KB)
- `vm_entries.json` (2 B)

### `extract\service\stage2` (2 files, 0 KB)

- `function_classifier.json` (2 B)
- `vm_entries.json` (63 B)

### `extract\strings_dump` (1 files, 7 KB)

- `plaintext_hits.json` (7 KB)

### `extract\vmplift_adll\180003850` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (639 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_adll\180004760` (3 files, 2 KB)

- `devirt.json` (664 B)
- `summary.json` (639 B)
- `vip_trace.json` (423 B)

### `extract\vmplift_adll\180005e30` (3 files, 1 KB)

- `devirt.json` (391 B)
- `summary.json` (640 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_adll\1800075a0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (639 B)
- `vip_trace.json` (380 B)

### `extract\vmplift_adll\180008ef0` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (639 B)
- `vip_trace.json` (530 B)

### `extract\vmplift_adll\180013b20` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (639 B)
- `vip_trace.json` (564 B)

### `extract\vmplift_adll\1800168a0` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (641 B)
- `vip_trace.json` (970 B)

### `extract\vmplift_adll\18001be50` (3 files, 1 KB)

- `devirt.json` (389 B)
- `summary.json` (640 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_adll\18001bff0` (3 files, 1 KB)

- `devirt.json` (419 B)
- `summary.json` (639 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_adll\180020960` (3 files, 1 KB)

- `devirt.json` (428 B)
- `summary.json` (640 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_adll\1800545aa` (3 files, 2 KB)

- `devirt.json` (868 B)
- `summary.json` (638 B)
- `vip_trace.json` (519 B)

### `extract\vmplift_bdll\180001420` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (629 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_bdll\180004550` (3 files, 1 KB)

- `devirt.json` (400 B)
- `summary.json` (629 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_bdll\1800045a0` (3 files, 1 KB)

- `devirt.json` (412 B)
- `summary.json` (629 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_bdll\180005440` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (629 B)
- `vip_trace.json` (680 B)

### `extract\vmplift_bdll\180007e90` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (630 B)
- `vip_trace.json` (661 B)

### `extract\vmplift_bdll\18000a9ee` (3 files, 2 KB)

- `devirt.json` (638 B)
- `summary.json` (628 B)
- `vip_trace.json` (380 B)

### `extract\vmplift_bdll\18000df30` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (628 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_bdll\180013840` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (629 B)
- `vip_trace.json` (421 B)

### `extract\vmplift_bdll\1800180a0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (629 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_chain_mode\adll_180003850` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (635 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_chain_mode\adll_180004760` (3 files, 2 KB)

- `devirt.json` (664 B)
- `summary.json` (635 B)
- `vip_trace.json` (423 B)

### `extract\vmplift_chain_mode\adll_180005e30` (3 files, 1 KB)

- `devirt.json` (391 B)
- `summary.json` (636 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_chain_mode\adll_1800075a0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (635 B)
- `vip_trace.json` (380 B)

### `extract\vmplift_chain_mode\adll_180008ef0` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (635 B)
- `vip_trace.json` (530 B)

### `extract\vmplift_chain_mode\adll_180013b20` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (635 B)
- `vip_trace.json` (564 B)

### `extract\vmplift_chain_mode\adll_1800168a0` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (637 B)
- `vip_trace.json` (970 B)

### `extract\vmplift_chain_mode\adll_18001be50` (3 files, 1 KB)

- `devirt.json` (389 B)
- `summary.json` (636 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_chain_mode\adll_18001bff0` (3 files, 1 KB)

- `devirt.json` (419 B)
- `summary.json` (635 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_chain_mode\adll_180020960` (3 files, 1 KB)

- `devirt.json` (428 B)
- `summary.json` (636 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_chain_mode\bdll_180001420` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (625 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_chain_mode\bdll_180004550` (3 files, 1 KB)

- `devirt.json` (400 B)
- `summary.json` (625 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_chain_mode\bdll_1800045a0` (3 files, 1 KB)

- `devirt.json` (412 B)
- `summary.json` (625 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_chain_mode\bdll_180005440` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (625 B)
- `vip_trace.json` (680 B)

### `extract\vmplift_chain_mode\bdll_180007e90` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (626 B)
- `vip_trace.json` (661 B)

### `extract\vmplift_chain_mode\bdll_18000a9ee` (3 files, 2 KB)

- `devirt.json` (638 B)
- `summary.json` (624 B)
- `vip_trace.json` (380 B)

### `extract\vmplift_chain_mode\bdll_18000df30` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (624 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_chain_mode\bdll_180013840` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (625 B)
- `vip_trace.json` (421 B)

### `extract\vmplift_chain_mode\bdll_1800180a0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (625 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_chain_mode\driver_140004ef0` (3 files, 2 KB)

- `devirt.json` (655 B)
- `summary.json` (628 B)
- `vip_trace.json` (1 KB)

### `extract\vmplift_chain_mode\driver_140007fd0` (3 files, 1 KB)

- `devirt.json` (435 B)
- `summary.json` (628 B)
- `vip_trace.json` (413 B)

### `extract\vmplift_chain_mode\driver_14000da90` (3 files, 36 KB)

- `devirt.json` (394 B)
- `summary.json` (630 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_chain_mode\driver_14000db50` (3 files, 36 KB)

- `devirt.json` (395 B)
- `summary.json` (631 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_chain_mode\driver_1400150f0` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (628 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_chain_mode\driver_140015860` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (628 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_chain_mode\driver_140016ec0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (628 B)
- `vip_trace.json` (237 B)

### `extract\vmplift_chain_mode\driver_1400171f0` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (628 B)
- `vip_trace.json` (851 B)

### `extract\vmplift_chain_mode\driver_140017cb0` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (629 B)
- `vip_trace.json` (668 B)

### `extract\vmplift_chain_mode\driver_14001d050` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (628 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_chain_mode\driver_14027c438` (3 files, 1 KB)

- `devirt.json` (387 B)
- `summary.json` (629 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_devirt\140004ef0` (3 files, 2 KB)

- `devirt.json` (655 B)
- `summary.json` (635 B)
- `vip_trace.json` (1 KB)

### `extract\vmplift_devirt\140007fd0` (3 files, 1 KB)

- `devirt.json` (435 B)
- `summary.json` (632 B)
- `vip_trace.json` (413 B)

### `extract\vmplift_devirt\14000da90` (3 files, 36 KB)

- `devirt.json` (394 B)
- `summary.json` (634 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_devirt\14000db50` (3 files, 36 KB)

- `devirt.json` (395 B)
- `summary.json` (635 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_devirt\1400150f0` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (632 B)
- `vip_trace.json` (280 B)

### `extract\vmplift_devirt\140015860` (3 files, 1 KB)

- `devirt.json` (386 B)
- `summary.json` (632 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_devirt\140016ec0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (632 B)
- `vip_trace.json` (237 B)

### `extract\vmplift_devirt\1400171f0` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (632 B)
- `vip_trace.json` (851 B)

### `extract\vmplift_devirt\140017cb0` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (633 B)
- `vip_trace.json` (668 B)

### `extract\vmplift_devirt\14001d050` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (632 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_devirt\14027c438` (3 files, 1 KB)

- `devirt.json` (387 B)
- `summary.json` (633 B)
- `vip_trace.json` (238 B)

### `extract\vmplift_output` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (660 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\1403c58b7` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\1403f96c4` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\1403feec1` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14040320f` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14041aa62` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\140420445` (3 files, 2 KB)

- `devirt.json` (632 B)
- `summary.json` (632 B)
- `vip_trace.json` (377 B)

### `extract\vmplift_trampolines\140421634` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14043d1b8` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14044c66e` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14048d793` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_trampolines\14049504d` (3 files, 2 KB)

- `devirt.json` (632 B)
- `summary.json` (632 B)
- `vip_trace.json` (377 B)

### `extract\vmplift_trampolines\140499df5` (3 files, 2 KB)

- `devirt.json` (631 B)
- `summary.json` (631 B)
- `vip_trace.json` (378 B)

### `extract\vmplift_true_entries\14000150f0` (3 files, 1 KB)

- `devirt.json` (388 B)
- `summary.json` (633 B)
- `vip_trace.json` (239 B)

### `extract\vmplift_true_entries\140004ef0` (3 files, 2 KB)

- `devirt.json` (655 B)
- `summary.json` (635 B)
- `vip_trace.json` (1 KB)

### `extract\vmplift_true_entries\140007fd0` (3 files, 1 KB)

- `devirt.json` (435 B)
- `summary.json` (632 B)
- `vip_trace.json` (413 B)

### `extract\vmplift_true_entries\14000da90` (3 files, 36 KB)

- `devirt.json` (394 B)
- `summary.json` (634 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_true_entries\14000db50` (3 files, 36 KB)

- `devirt.json` (395 B)
- `summary.json` (635 B)
- `vip_trace.json` (35 KB)

### `extract\vmplift_true_entries\140016ec0` (3 files, 1 KB)

- `devirt.json` (394 B)
- `summary.json` (632 B)
- `vip_trace.json` (237 B)

### `extract\vmplift_true_entries\1400171f0` (3 files, 2 KB)

- `devirt.json` (394 B)
- `summary.json` (632 B)
- `vip_trace.json` (851 B)

### `extract\vmplift_true_entries\140017cb0` (3 files, 2 KB)

- `devirt.json` (395 B)
- `summary.json` (633 B)
- `vip_trace.json` (668 B)

### `extract\vmplift_true_entries\14001d050` (3 files, 1 KB)

- `devirt.json` (401 B)
- `summary.json` (632 B)
- `vip_trace.json` (239 B)

