# EAC — session continuation findings index (Nov 22-23 window)

> **AUDIT NOTE (2026-12-04):** The alt-dispatcher base `0x14004dcc3` cited below is byte-refuted: BOTH seed subs derive **0x140003DC3** (alt imm = −0x38955E). See `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`, `audit/dispatcher_base_check.json`, `_AUDIT_REPORT.md`.

Added these concrete byte-verified documents since the last batch:

## VMP architecture

- `VMP_ARCHITECTURE_COMPLETE.md` — unified model of both dispatchers, context layout, all numbers
- `DRIVER_ENTRY_TRACE_FULL.md` — exact 6-layer trace from PE EntryPoint to VMP first handler
- `ALT_DISPATCHER_FULL_ANALYSIS.md` — alt dispatcher body, context slots, handler template
- `ALT_DISPATCHER_SEED_SUB.md` — cracked the seed subroutine, derived value 0x14004dcc3
- `DRIVER_VMENTER_FINAL_CATALOG.md` — all 12,056 VMENTER call sites with dispatchers + seeds
- `VMP_K3_OPCODE_FREQUENCY.md` — full K3 reuse distribution across 9,064 handlers
- `VMP_ACROSS_ALL_BINARIES.md` — same VMP architecture confirmed in b.dll + a.dll
- `BDLL_VMENTER_CATALOG.md` — 6,118 VMENTER sites in b.dll
- `ADLL_VMENTER_CATALOG.md` — 670 VMENTER sites in a.dll
- `VM_CONTEXT_LAYOUT_ACROSS_BINARIES.md` — per-binary register save order comparison

## Import / module analysis

- `IMPORT_ANALYSIS_KEY_FINDINGS.md` — driver imports 1 (FltRegisterFilter), b.dll 0, a.dll 31, svc 245
- `SVC_FULL_IMPORT_TABLE.md` — all 245 svc imports with IAT slots
- `CROSS_BINARY_IMPORT_OVERLAP.md` — no shared imports across binaries
- `SVC_IMPORTS_BY_CATEGORY.md` — 13 functional buckets (network, crypto, service_mgmt, tpm)
- `SVC_RESOURCES_FULL.md` — .rsrc inventory

## TPM / attestation

- `SVC_TPM_ATTESTATION_FN_DISASM.md` — disasm of TPM function at 0x433a8e with 5 TBS calls

## String inventories

- `DRIVER_ALL_PLAINTEXT_STRINGS.md` — 13,401 ASCII + 45 wide
- `BDLL_ALL_PLAINTEXT_STRINGS.md` — 7,467 ASCII + 40 wide
- `ADLL_ALL_PLAINTEXT_STRINGS.md` — 60,548 ASCII + 89 wide
- `ADLL_ALL_WIDE_STRINGS_FULL.md` — all 89 a.dll wide strings
- `SVC_ALL_PLAINTEXT_STRINGS.md` — 2,645 ASCII + 367 wide
- `SVC_ALL_WIDE_STRINGS_FULL.md` — all 367 svc wide strings

## Instruction-level distributions

- `BDLL_NATIVE_INSN_DIST.md` — mnemonic breakdown for 1,597 non-VMP b.dll fns

## CRT startup

- `SVC_CRT_STARTUP_DISASM.md` — svc entry point trace

## Status

- 684+ files total in dossier
- 9,064 primary handlers byte-verified (K1/K2/K3 extracted)
- 2,865 alt-dispatcher sites catalogued per binary
- VM context layout per-binary enumerated
- Alt dispatcher base derived value proven: `0x14004dcc3`
- DriverEntry → VMP seed: `0x43dfaad29144ae98` (first byte-verified semantic→VMENTER link)

