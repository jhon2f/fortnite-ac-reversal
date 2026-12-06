# EAC-EOS RE Session — Totals & Coverage

## Deliverables

| Metric | Value |
|---|---|
| Total files | 576+ |
| Total size | 122+ MB |
| Root-level .md dossiers | ~90 |
| Workflow runs | 3 (54+ agents, 3.5M+ tokens) |
| Stage scripts | 24 (stage2..stage24) |

## Byte-verified key counts

| Category | Count |
|---|---|
| Functions enumerated (all 4 binaries) | **14,421** |
| Functions with inherited confirmed semantic labels | 6,076 (42.1%) |
| Adversarially-confirmed cluster labels | 104 |
| VMENTER sites in driver (primary+alt) | 12,056 |
| Unique VIP seeds | 9,191 |
| Unique K1/K2 per-handler constants | 18,180 |
| Unique K3 constants (≈ VM opcodes) | 4,877 |
| VM-state field slots (r12+offset) | 77 |
| Handler-exit signature classes | 73 |
| VMENTER pre-call patterns | 368 |
| Direct syscall sites in b.dll | 106 |
| Inline-obf pointer sites (3 PEs) | 23,315 |
| Cross-binary byte-identical function pairs | 103 |
| Mystery 64-bit obf constants (all-binary shared) | 20 |
| xxHash64 primes present in b.dll | 5 |
| MurmurHash3 fmix sites (driver) | 802 |
| SHA-NI instruction sites | 7/33/64 (a/b/driver) |
| IAT symbols used across all 4 binaries | 219 unique |
| Shared IAT between 2+ binaries | 23 |
| Plaintext strings in svc .text | 835 unique |

## Architecture snapshot

| Binary | Machine | Fns | Clusters | IAT used | Covered |
|---|---|---|---|---|---|
| driver.sys | x86-64 | 5,602 | 462 | 1 | 74.9% |
| b.dll | x86-64 | 2,894 | 622 | 0 | 30.4% |
| a.dll | x86-64 | 689 | 300 | 31 | 11.0% |
| svc.exe | **I386** | 5,236 | 2,420 | 245 | 17.6% |

## What stays as static ceiling

- b.dll's custom API hash scheme (not any standard; inside VMP)
- 13/15 IOCTL semantic names (shape-inferred only)
- Full VM op semantics for 4,877 K3-indexed ops (needs symbolic lift)
- Alt dispatcher's full key schedule (62% K3-extractable)
- 34 MB a.dll `.data` is NOT encrypted (corrected finding; mostly BSS)

Full tool chain installed + ready: Dumpulator, Frida, HyperDbg, MemProcFS, pe-sieve, hollows_hunter, mal_unpack, WinDbg CLI (cdb/kd), Volatility 3, pyghidra, flare-capa, hashdb-cli, angr-light (pyvex), miasm, qiling, unicorn, capstone, iced-x86, LIEF.

See `DYNAMIC_TOOLCHAIN_PLAN.md` for dynamic unlock commands.
