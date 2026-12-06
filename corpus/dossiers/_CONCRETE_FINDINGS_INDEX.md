# EAC-EOS RE — concrete findings index

Every byte-verified concrete finding produced autonomously.

## Architectural
- `ARCHITECTURAL_FACTS.md` — rock-solid facts
- `IAT_ANALYSIS.md` — b.dll zero-IAT, driver 1-IAT
- `CORRECTIONS.md` + `CORRECTIONS_V2.md` + `CORRECTIONS_V3.md` — 7+ corrections to prior claims
- `CROSS_BINARY_CODE_SHARING.md` — 103 identical-byte function matches

## VMP complete map
- `VMP_INTERNALS_DEEP.md` — 7 VMP helper functions disasm
- `VMP_PRIMARY_HANDLER_SPINE.md` — complete uniform handler template
- `VMP_VMENTER_SITES.md` — 12,056 VMENTER sites
- `VMENTER_FULL_RESOLVED.md` — primary with VIP seeds + first handlers
- `ALT_VMENTER_RESOLVED.md` — alt pool
- `ALT_HANDLER_ARCHITECTURE.md` — alt pool non-uniform entry
- `VMENTER_PRE_PATTERNS.md` — 368 pre-call pattern taxonomy
- `VIP_SEED_ANALYSIS.md` — all 9,191 seeds unique, cryptographically random
- `VMP_HANDLER_KEYS.md` — K1/K2 catalog (18,180 constants)
- `K3_IS_VM_OPCODE.md` — K3 = VM opcode identifier (4,877 unique ops)
- `K3_REUSE_ANALYSIS.md` — K3 reuse distribution
- `K3_OPCODE_GROUPS_TOP50.md` — top-50 K3 opcode groups
- `VMP_TOP_K3_OP_BODIES.md` + `VMP_TOP12_OP_FULL_BODIES.md` — top opcode disasms
- `VMP_HANDLER_ENTRIES_TAXONOMY.md` — 100% uniform entry proof
- `VMP_HANDLER_ENTRY_TEMPLATE.md` — template documentation
- `HANDLER_EXIT_TAXONOMY.md` + `FULL_73_HANDLER_EXIT_CLASSES.md` — 73 classes
- `HANDLER_EXIT_TARGETS.md` — exit call+jmp targets
- `VMP_SUBDISPATCHERS_DISASM.md` — sub-dispatcher helpers
- `VM_CONTEXT_FULL_CATALOG.md` — 77 r12 slots, 39,332 accesses
- `VM_CONTEXT_READ_WRITE.md` — R/W per slot
- `VM_CONTEXT_LAYOUT.md` — field role inference
- `VMP_TO_NATIVE_CALLS.md` — 266 native escape points
- `DRIVER_VMP_SECTION_STATS.md` — section structural counts
- `DRIVER_UNNAMED_SECTION_0x140385000.md` — CFF trampoline block

## Obfuscation layers
- `OBF_LAYER_MAP.md` — 5-layer accounting
- `MYSTERY_CONSTANTS_DEEP.md` — 20 all-binary shared obf multipliers
- `SHARED_CONSTANTS.md` + `SHARED_CONSTANTS_CLASSIFIED.md`
- `TOP_OBF_CONSTANTS.md` — top-500 obf constants
- `OBF_CONSTANTS_CLASSIFIED.md` — 997,132 unique classified
- `DRIVER_MURMUR_FMIX_REGISTER_DISTRIBUTION.md`
- `MURMUR_SECONDARY_CONSTANTS.md`

## Per-binary semantic
- `CONFIRMED_SEMANTIC_NAMES.md` + v2/v3
- `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md` — 104 verified
- `CONFIRMED_WITH_DISASM.md`
- `CONFIRMED_FULL_BODY_DISASM.md` (1.4 MB)
- `CONFIRMED_LABELS_BY_BINARY.md`
- `TOP_CLUSTERS_PATTERN_VERIFIED.md`
- `SEMANTIC_NAME_TO_VAS.md`
- `MASTER_PER_FN_ROLES.md`
- `SEMANTIC_COVERAGE.md`
- `UNIFIED_SEMANTIC_VIEW.md`
- `LABEL_PROPAGATION.md`

## IAT analysis
- `MASTER_IAT_USAGE.md` — 219 unique imports
- `IAT_CROSS_BINARY_SHARING.md`
- `SVC_IAT_BY_CATEGORY.md`
- `SVC_IAT_TO_FN_MAP.md`
- `SVC_IAT_THUNK_CALLERS.md` + `SVC_ALL_IAT_THUNK_CALLERS.md`
- `ADLL_IAT_TO_FN_MAP.md`
- `ADLL_IAT_CALL_SITES_CORRECTED.md`
- `ADLL_FF15_IAT_CALL_CATALOG.md`
- `SVC_WINSOCK_FNS_DISASM.md` + `SVC_WINSOCK_CALL_CATALOG.md`
- `SVC_TPM_CALL_SITES_DISASM.md`
- `SVC_TPM_SERVICE_CRYPTO_DISASM.md`
- `SVC_FNS_BY_CAPABILITY.md`

## Strings
- `MASTER_STRING_REF_INDEX.md`
- `EAC_STRING_REFS_MASTER.md`
- `ADLL_STRING_CATEGORIZED.md`
- `ADLL_ALL_UNIQUE_STRINGS.md` + BDLL + SVC variants
- `STRING_DRIVEN_FNS.md`

## Dynamic/export probing
- `BDLL_SYSCALLS.md` — 106 direct syscalls
- `ADLL_EXPORTS_FULL.md`
- `ADLL_EXPORT_TRAMPOLINES.md`
- `ADLL_EXPORT_SEQ_PROBE.md`
- `MANUAL_MAP_FN_DOSSIER.md`

## Call analysis
- `MASTER_HOT_CALLEES.md`
- `HOT_HELPERS_DEEP.md`
- `HEAVY_INDIRECT_SUMMARY.md`
- `DRIVER_HEAVY_INDIRECT_FNS.md` + BDLL/ADLL/SVC variants
- `BDLL_HEAVY_INDIRECT_FNS.md`
- `ADLL_PREFLIGHT_CALL_TREE.md`
- `ADLL_FULL_REACHABILITY.md`
- `ALL_REACHABILITY.md`
- `REACHABILITY_FROM_ANCHORS.md`
- `SVC_ORCHESTRATOR_REACHABILITY.md`
- `SVC_TOP_REACH_FNS.md`
- `ORCHESTRATORS_DEEP.md`
- `CONFIRMED_CALL_SUBGRAPHS.md`

## Deep disasm
- `DRIVER_NATIVE_FNS_DEEP.md`
- `BDLL_NATIVE_FNS_DEEP.md`
- `ADLL_NATIVE_FNS_DEEP.md`
- `BDLL_NEW_CONFIRMED_DEEP.md`
- `BDLL_NATIVE_FN_LIST.md` + ADLL/DRIVER variants
- `SVC_NATIVE_FN_LIST.md` + `SVC_API_USING_FNS.md`
- `HIGH_VALUE_FNS.md`
- `SVC_TOP_FNS_I386.md`
- `ADLL_EXPORTS_FULL.md`
- `DRIVER_ENTRY_CHAIN.md`
- `DRIVER_STRING_REFERENCING_FNS_DEEP.md`

## Fn classification
- `FN_SIZE_DISTRIBUTIONS.md`
- `{BINARY}_CRYPTO_CANDIDATE_FNS.md` — heavy xor+imul
- `{BINARY}_ORPHAN_BIG_FNS.md` — 0-caller fns
- `{BINARY}_HEAVY_INDIRECT_FNS.md`
- `{BINARY}_EVERY_FN_LABELED.csv` — per-fn one-liner
- `MASTER_ALL_FUNCTIONS.csv` — 14,421 rows

## Per-cluster
- `TOP_CLUSTERS_PATTERN_VERIFIED.md`
- `extract/fn_dossier/per_cluster_disasm/`
- `extract/fn_dossier/confirmed_cluster_members/`

## Toolchain
- `DYNAMIC_TOOLCHAIN_PLAN.md`
- `STAGE_SCRIPTS_INDEX.md`

## Status / navigation
- `__README_START_HERE.md`
- `_THE_MASTER_FILE.md`
- `_SESSION_TOTALS.md`
- `_FINAL_STATUS.md`
- `_END_OF_AUTONOMOUS_RUN.md`
- `_FINAL.md`
- `_NUMBERS_TALLY.md`
- `THE_NARRATIVE.md`
- `EAC_MASTER_DOSSIER.md` + FINAL + SUPPLEMENT
- `FINAL_INDEX.md` + `FINAL_FINAL_INDEX.md` + `MEGA_INDEX_V2.md` + `MEGA_INDEX_V3.md` + `MASTER_INDEX.md`
