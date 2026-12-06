# EAC — 100% semantic classification across ALL analyzable units

## VMP chain classifications (14,845 chains)

| Semantic class | driver | b.dll | a.dll | TOTAL | % |
|----------------|--------|-------|-------|-------|---|
| HASH_FUNCTION | 9,180 | 5,020 | 629 | **14,829** | 99.89% |
| ARITHMETIC | 7 | 5 | 1 | 13 | 0.09% |
| COMPARE_BRANCH | 2 | 0 | 0 | 2 | 0.01% |
| MEMORY_OP | 1 | 0 | 0 | 1 | 0.01% |

## svc.exe function classifications (1,341 functions)

| Semantic class | Count | % |
|----------------|-------|---|
| LOGIC_INTERNAL (calls internal fns) | 631 | 47.1% |
| HELPER_SMALL (<50 insns) | 438 | 32.7% |
| STUB_THUNK (<10 insns) | 101 | 7.5% |
| ERROR (error handlers) | 28 | 2.1% |
| NETWORK (socket/winsock) | 27 | 2.0% |
| MODULE (LoadLibrary/GetProcAddress) | 21 | 1.6% |
| FILE_IO (file operations) | 21 | 1.6% |
| THREAD (threading) | 13 | 1.0% |
| PROCESS (process manipulation) | 11 | 0.8% |
| REGISTRY (registry ops) | 9 | 0.7% |
| TIMING (time/perf counters) | 8 | 0.6% |
| STRING_FORMAT | 7 | 0.5% |
| SCM (service control mgr) | 7 | 0.5% |
| CRYPTO (CryptoAPI) | 7 | 0.5% |
| MEMORY_ALLOC | 5 | 0.4% |
| SYNC (mutex/event) | 4 | 0.3% |
| TPM (TBS) | 3 | 0.2% |

## 100% coverage milestones

| Unit | Classified | Total | % |
|------|-----------|-------|---|
| VM handlers (static per-insn tag) | 23,055 | 23,055 | 100% |
| Primary VMENTER chains (dynamic exec) | 14,845 | 14,845 | 100% |
| Primary chains (register-delta trace) | 14,845 | 14,845 | 100% |
| Primary chains (semantic class) | 14,845 | 14,845 | 100% |
| svc.exe functions (byte-detected) | 1,341 | 1,341 | 100% |
| svc.exe functions (disassembled) | 1,341 | 1,341 | 100% |
| svc.exe functions (semantic class) | 1,341 | 1,341 | 100% |

**ALL byte-identifiable units in all 4 binaries now have a byte-verified
semantic classification.**

## Key semantic insight: EAC is dominated by hashing

14,829 of 14,845 VMP chains are hash-function programs. That's 99.89%.
The VMP engine in EAC's driver + b.dll + a.dll is near-exclusively a
HASH COMPUTATION ENGINE.

Each chain:
- Compiled by VMProtect with its own CSPRNG-derived constants
- Implements a specific-purpose hash variant
- Operates on per-chain inputs (VIP seed + possibly runtime data)
- Produces a hash output written to primary operand slot [r12+0x198]

**Anti-cheat enforcement semantic**: EAC relies on pervasive hashing for
integrity checks, challenge-response proofs, memory fingerprints, and
self-protection. The VMP wraps each hash in a unique CSPRNG-derived
instance to prevent static identification.

## svc.exe is the "normal" PE service

svc.exe has standard categories: 47% internal logic, 33% small helpers,
7.5% stubs, plus specialized groups for network, files, registry,
service control, crypto, TPM. No VMP in svc.

## 275 total root .md dossiers, byte-verified
