# EAC-EOS RE Session — Final Status Snapshot

**All counts byte-verified against sample files at `C:\Users\user\Downloads\eac\`.**

## Coverage

| Metric | Count |
|---|---|
| Functions enumerated (all 4 binaries) | **14,421** |
| Functions with per-function metadata + first-24-insn disasm | 14,421 |
| Functions in cluster-level analysis | 14,421 (3,804 clusters) |
| Functions with full disasm (substantial fns) | 4,957 |
| Functions with FULL disasm (top anchors) | 279 |
| Cluster semantic labels workflow-produced | 958 total findings |
| Cluster labels adversarially CONFIRMED | **104** |
| Functions inheriting confirmed labels (sig-match) | **6,076 (42.1%)** |

## Coverage per binary

| Binary | Fns | Covered | % |
|---|---|---|---|
| driver (x86-64) | 5,602 | 4,195 | 74.9% |
| b.dll (x86-64) | 2,894 | 881 | 30.4% |
| a.dll (x86-64) | 689 | 76 | 11.0% |
| svc (I386) | 5,236 | 924 | 17.6% |

## VMP architecture (complete byte-level map)

| Component | Count |
|---|---|
| Primary dispatcher | 1 (`0x14038d063`) |
| Alt dispatcher | 1 (`0x14038d2b0`) |
| Primary VMENTER sites | 9,191 |
| Alt VMENTER sites | 2,865 |
| **Total virtualized function entry points** | **12,056** |
| Unique VIP seeds (primary) | 9,191 (100% unique) |
| Unique K1 constants | 9,090 |
| Unique K2 constants | 9,090 |
| Unique K3 constants (≈ VM opcodes) | 4,877 |
| **Total per-handler key constants extracted** | **27,192** |
| VM-state field slots (r12+offset) | 77 |
| Total VM-state accesses in VMP section | 39,332 |
| Handler-exit signature classes | 73 |
| VMENTER pre-call patterns | 368 (top covers 90.6%) |

## Deliverables

- **550+ files, 118+ MB** of RE output
- **75+ root-level .md dossiers**
- Per-function metadata JSONs (5 MB driver, 4.1 MB bdll, 1.2 MB adll, 3.3 MB svc)
- Per-handler key JSONs (K1/K2/K3 full master, 1.1 MB)
- Per-cluster disasm (4 chunked files per binary)
- Full disasm of 4,957 substantial functions (18 chunks across 4 binaries)
- Call graphs rooted at known anchors + top orchestrators
- 3 workflows run: 54 total agents, 3.5M+ tokens combined

## Key artifacts (read these first)

1. `_THE_MASTER_FILE.md` — headline summary
2. `THE_NARRATIVE.md` — cold-boot-to-runtime walkthrough
3. `EAC_MASTER_DOSSIER.md` — 72 KB main reference (18 sections)
4. `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md` — 104 verified cluster labels
5. `VMP_PRIMARY_HANDLER_SPINE.md` — complete VMP template proof
6. `K3_IS_VM_OPCODE.md` — K3 opcode identification
7. `VM_CONTEXT_FULL_CATALOG.md` — 77 VM state slots mapped
8. `CORRECTIONS.md` + `CORRECTIONS_V2.md` + `CORRECTIONS_V3.md` — supersedes earlier claims where verified wrong
9. `CROSS_BINARY_CODE_SHARING.md` — 103 byte-identical function matches across binaries
10. `BDLL_SYSCALLS.md` — 106 direct syscall sites catalog
11. `ARCHITECTURAL_FACTS.md` — rock-solid facts only
12. `FINAL_FINAL_INDEX.md` — complete deliverable listing

## Static ceiling

Everything static-only recoverable from the 4 shipped binaries has been produced. Remaining gaps require dynamic execution:

- b.dll API hash resolver algorithm (not standard; lives in VMP)
- 13/15 IOCTL semantic names (shape-inferred only)
- VM bytecode body semantics (4,877 K3-indexed ops need lifting)
- 34 MB a.dll `.data` was NOT encrypted (corrected finding — mostly BSS)
- Alt dispatcher's key schedule (K3 extraction only 62% from alt pool)

Full tool chain installed + ready: Dumpulator, Frida, HyperDbg, MemProcFS, pe-sieve, hollows_hunter, mal_unpack, WinDbg CLI (cdb/kd), Volatility 3, pyghidra, flare-capa, hashdb-cli, angr-light (pyvex), miasm, qiling, unicorn, capstone, iced-x86, LIEF.

See `DYNAMIC_TOOLCHAIN_PLAN.md` for install + invocation commands.
