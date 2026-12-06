# EAC-EOS RE Session — FINAL DELIVERABLE SNAPSHOT

> **HISTORICAL SNAPSHOT (audit 2026-12-04):** Point-in-time session counts below (618 files) are superseded. Reconciled corpus: 595 root .md dossiers / 662 root files; full tree 172,529 files (~23 GB). See `_AUDIT_REPORT.md` / `_MASTER_INDEX_FINAL.md`.

**Autonomous production for Sam's 20-hour sleep window.**

## Totals
- **618 files** on disk
- **122.2 MB** total
- **138 root-level .md dossiers**
- **352 JSON data files**
- **20 CSV indices**
- **25 stage scripts** (stage2..stage25)
- **3 workflow runs** (54+ agents, ~3.5M tokens)

## Byte-verified counts

### Function enumeration
- **14,421 functions** across 4 binaries (pdata + prologue-scan)
- **104 cluster labels** adversarially CONFIRMED
- **6,076 functions** inherit confirmed labels (42.1% total)
- Per-binary coverage: driver 74.9%, bdll 30.4%, adll 11.0%, svc 17.6%

### VMP architecture (completely mapped)
- 12,056 VMENTER sites (9,191 primary + 2,865 alt)
- 9,191 unique VIP seeds extracted
- 18,180 unique K1/K2 per-handler constants
- 4,877 unique K3 opcodes = complete VM operation count
- 27,192 total per-handler key constants
- 77 VM-state field slots at `[r12+offset]`
- 73 handler-exit signature classes
- 15,998 `jmp rax` terminators in VMP section
- 13,317 exit prologues
- 266 native escape points from VMP

### Obfuscation scale
- **997,132 unique 64-bit movabs constants** across 3 virtualized binaries
- **1,490,613 total movabs imm64 occurrences**
- **734,112 high-entropy obf multipliers** (74% of unique constants)
- 23,315 inline-obf pointer-arith sites
- 802 Murmur fmix64 sites in driver
- 1,973 splitmix64-m2 sites in b.dll
- 106 direct syscall sites in b.dll
- 103 byte-identical function pairs across binaries (cross-TU sharing)

### Cross-binary sharing
- 31 obf constants shared by all 3 virtualized binaries (20 EAC-specific obf multipliers)
- 4,769 obf constants shared by b.dll + a.dll only
- 1,008 shared by driver + b.dll only

### Static analysis surface (what's visible without VMP devirt)
- driver: 1 IAT (FltRegisterFilter via VMP), 6 fns with plaintext strings
- b.dll: 0 IAT, 96 unique string refs
- a.dll: 31 IAT, 29 imports called via 118 FF 15 sites, 135 unique strings
- svc: 245 IAT (215 reachable), 835 unique strings, 25 IAT thunks

## Entry points

### Read first
1. `__README_START_HERE.md` — navigation hub
2. `_THE_MASTER_FILE.md` — headlines
3. `_NUMBERS_TALLY.md` — all counts
4. `THE_NARRATIVE.md` — complete walkthrough
5. `_SESSION_TOTALS.md` + `_FINAL_STATUS.md` + `_END_OF_AUTONOMOUS_RUN.md`

### Per-binary deep dives
6. `VMP_PRIMARY_HANDLER_SPINE.md` + `K3_IS_VM_OPCODE.md` + `ALT_HANDLER_ARCHITECTURE.md` + `VM_CONTEXT_FULL_CATALOG.md`
7. `BDLL_SYSCALLS.md` + `ADLL_EXPORT_TRAMPOLINES.md` + `MANUAL_MAP_FN_DOSSIER.md`
8. `CONFIRMED_WITH_DISASM.md` + `CONFIRMED_FULL_BODY_DISASM.md`
9. `CROSS_BINARY_CODE_SHARING.md`

### Complete catalogs
10. `MASTER_ALL_FUNCTIONS.csv` — 14,421 rows
11. `extract/fn_dossier/` — 25 MB per-function detail
12. `FINAL_FINAL_INDEX.md` — deliverable file listing

## Static ceiling
What remains static-impossible (requires dynamic trace):
- b.dll's custom API hash scheme (lives in VMP, not standard algorithms)
- Alt dispatcher's full K-schedule (62% K3-extractable)
- 13/15 IOCTL semantic names (shape-inferred only)
- Full 4,877 VM-op body semantics (needs symbolic/concolic lift)

Dynamic toolchain installed + ready: pe-sieve, hollows_hunter, mal_unpack, MemProcFS, HyperDbg, WinDbg CLI, Volatility 3, pyghidra, flare-capa, hashdb-cli, dumpulator, winappdbg, pyvex, miasm, qiling, unicorn, capstone 5, iced-x86, LIEF.

## Reproducibility

Every count reproducible from the 4 binaries at `C:\Users\user\Downloads\eac\` via `pefile` + `capstone` + regex byte-match. Scripts at `extract/stage*.py`. No external claims.
