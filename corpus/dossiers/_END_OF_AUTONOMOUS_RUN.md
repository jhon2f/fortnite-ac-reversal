# EAC-EOS RE Session — autonomous run summary

> **HISTORICAL SNAPSHOT (audit 2026-12-04):** Point-in-time counts below (604+ files, 100+ root dossiers) are superseded. Reconciled corpus: 595 root .md dossiers / 662 root files; full tree 172,529 files (~23 GB). See `_AUDIT_REPORT.md` / `_MASTER_INDEX_FINAL.md`.

Sam left for 20h sleep. Autonomous production continued through the window. Final snapshot:

## Deliverable totals
- **604+ files** on disk
- **122+ MB** total
- **100+ root-level .md dossiers**
- **352+ JSON data files**
- **20 CSV indices**
- **25 stage scripts** (stage2..stage25)
- **3 workflow runs** (54+ agents, ~3.5M tokens)

## Coverage achieved
- **14,421 functions** enumerated across all 4 binaries (byte-verified via pdata or 32-bit prologue-scan)
- **104 cluster semantic labels** adversarially confirmed by workflows v1+v2+v3
- **6,076 functions** inherit confirmed labels via signature matching (42.1% total coverage)
- Per-binary: driver 74.9%, bdll 30.4%, adll 11.0%, svc 17.6%

## VMP architecture (completely mapped)
- 12,056 VMENTER entry points (9,191 primary + 2,865 alt)
- 9,191 unique VIP seeds extracted
- 18,180 unique K1+K2 constants extracted
- 4,877 unique K3 constants = VM opcode count
- 27,192 total per-handler key constants
- 77 VM-state field slots mapped
- 73 handler-exit signature classes
- 73 → 4,877 semantic granularity revealed (K3 is the opcode id)
- 100% uniform `mov->movabs->add` entry template proven
- 100% `jmp rax` terminator proven
- Dispatcher formula `next_handler = new_VIP + K3 + ctx[0xc0]` confirmed byte-for-byte

## Obfuscation layers
- 23,315 inline-obf pointer-arith sites (all 3 virtualized binaries)
- 1,780 hash-dispatch constant sites
- 103 byte-identical function pairs across binaries (cross-TU sharing)
- 31 all-binary shared mystery obf constants (20 EAC-specific multipliers)

## Dynamic probe results
- a.dll LoadLibrary successful in Python host (no crash)
- 5 exports resolved — a/b/c/e are VMP trampolines, d is 1-byte ret decoy
- a()+e() take `void*` arg and return 0 on success
- b()+c() return state-dependent values
- a.dll `.data` NOT encrypted (corrected finding — mostly BSS tail)

## Dynamic toolchain installed
pe-sieve, hollows_hunter, mal_unpack, MemProcFS, HyperDbg, WinDbg CLI (cdb/kd/windbg), Volatility 3, pyghidra, flare-capa, hashdb-cli, dumpulator, winappdbg, pyvex, miasm, qiling, unicorn, capstone 5, iced-x86, LIEF.

## Static ceiling honestly reached
Remaining gaps require dynamic execution (installed tool chain is ready):
1. b.dll's custom API hash scheme (not any standard; lives in VMP)
2. 13/15 IOCTL semantic names (shape-inferred only)
3. Full VM op semantics for 4,877 K3 opcodes (needs symbolic lift via Titan/NoVmp)
4. Alt dispatcher's full key schedule (62% K3-extractable)
5. Driver's `__security_check_cookie` real body reached from DriverEntry (VMP-dispatched)

## Where everything is
All deliverables at `C:\Users\user\Downloads\eac\`:
- `__README_START_HERE.md` — the navigation hub
- `_NUMBERS_TALLY.md` — all byte-verified counts
- `_FINAL_STATUS.md` — coverage + gaps summary
- `_SESSION_TOTALS.md` — metric snapshot
- Tier 1-7 reading list in `__README_START_HERE.md`

## Reproducibility
Every finding reproducible from the 4 binaries at `C:\Users\user\Downloads\eac\` using pefile + capstone + regex byte-match. Scripts in `extract/stage*.py`. No external claims — all data derives from Sam's own sample files.
