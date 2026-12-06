# EAC-EOS — all discovered numbers tally (byte-verified)

## Function counts

| Binary | Functions | Via | Clusters |
|---|---|---|---|
| driver | 5,602 | pdata | 462 |
| b.dll | 2,894 | pdata | 622 |
| a.dll | 689 | pdata | 300 |
| svc | 5,236 | prologue-scan (I386 32-bit) | 2,420 |
| **Total** | **14,421** | — | **3,804** |

## Native vs VMP vs obf (classified by heuristic)

| Binary | Native | Obf | VMP | Total |
|---|---|---|---|---|
| driver | 1,059 | 450 | 4,093 | 5,602 |
| b.dll | 1,597 | 632 | 665 | 2,894 |
| a.dll | 470 | 219 | 0* | 689 |
| svc | 4,872 | 0 | 0 | 4,872** |

*a.dll has no distinct VMP section — its 11 VM entries live in the main .text at ~VA 0x18221a000  
**svc uses IAT-wrapped calls — 364 "with IAT", 4,872 without

## VMP architecture (driver)

| Component | Count |
|---|---|
| Primary context prologue | 1 (`0x14038d063`) |
| Alt context prologue | 1 (`0x14038d2b0`) |
| Primary dispatcher | 1 (`0x14038d576`) |
| Alt dispatcher | 1 (`0x14038f00f`) |
| VMENTER sites (primary) | 9,191 |
| VMENTER sites (alt) | 2,865 |
| Total VMENTER entry points | 12,056 |
| Unique VIP seeds (primary) | 9,191 (100% unique) |
| Unique K1 constants | 9,090 |
| Unique K2 constants | 9,090 |
| Unique K3 constants (≈ VM opcodes) | 4,877 |
| Total per-handler key constants | 27,192 |
| `jmp rax` terminators in VMP | 15,998 |
| `lea rsp,-0x1c0` exit prologues | 13,317 |
| Calls to primary dispatcher | 9,191 |
| VMP → native escape calls | 266 (266 unique targets) |
| VM state field slots (`r12+offset`) | 77 |
| Total r12-relative accesses | 39,332 |
| Handler-exit signature classes | 73 |
| VMENTER pre-call patterns | 368 (top-1 covers 90.6%) |

## Obfuscation layers

| Layer | driver | b.dll | a.dll | svc |
|---|---|---|---|---|
| VMP exit trampolines | 2,865 | 1,093 | 41 | — |
| Inline-obf pointer sites | 6,909 | 12,128 | 4,278 | — |
| SHA-NI sha256rnds2 | 64 | 32 | 0 | — |
| SHA-NI sha1rnds4 | 20 | 20 | 20 | — |
| Murmur fmix64 const | 1,176 | 0 | 439 | 0 |
| splitmix64 m2 const | 0 | 1,973 | 0 | 0 |
| FNV-1a 64 const | 0 | 1 | 0 | 0 |
| xxHash64 PRIME1 | 0 | 4 | 0 | 0 |
| Direct syscall insns | 0 | 106 | 0 | 0 |

## Semantic coverage

| Metric | Value |
|---|---|
| Workflow findings total | 958 |
| Adversarially CONFIRMED labels | 104 |
| Functions inheriting confirmed labels | 6,076 (42.1%) |
| driver inheritance coverage | 74.9% |
| b.dll inheritance coverage | 30.4% |
| a.dll inheritance coverage | 11.0% |
| svc inheritance coverage | 17.6% |

## IAT surface

| Binary | Import entries | Resolved | Used |
|---|---|---|---|
| driver | 1 (FLTMGR!FltRegisterFilter) | 1 | 0 (via plain-text; all via VMP) |
| b.dll | 0 (zero IAT) | 0 | — |
| a.dll | 31 | 31 | 31 (via manual-map scaffolding) |
| svc | 245 | 245 | 215 (reachable via plain disasm) |

## Cross-binary code sharing

| Metric | Value |
|---|---|
| Identical 64-byte function-body hashes | 103 pairs |
| Shared constants between b.dll+a.dll only | 4,769 |
| Shared constants driver+b.dll only | 1,008 |
| Shared constants driver+a.dll only | 49 |
| Shared constants across all 3 virtualized binaries | 31 |
| Known-standard constants among the 31 | 10 |
| Mystery EAC-specific obf multipliers among the 31 | 20 |

## Strings + IAT cross-reference

| Binary | Unique strings referenced | IAT symbols used |
|---|---|---|
| driver | 6 (plaintext; rest in VMP) | 0 (all hash-dispatched) |
| b.dll | 96 | 0 |
| a.dll | 135 | 31 |
| svc | 835 | 215 |

## Deliverable footprint

| Metric | Value |
|---|---|
| Total files | 599+ |
| Total size | 122+ MB |
| Root-level `.md` dossiers | 100+ |
| CSV indices | 20 |
| JSON data files | 352+ |
| ASM dumps | 1 (sampling) |
| Stage scripts | 24 (stage2..stage25) |
| Workflow runs | 3 |
| Workflow agents | 54+ (~3.5M tokens combined) |

Every number above is reproducible from the 4 binaries at `C:\Users\user\Downloads\eac\` via `pefile` + `capstone` + regex byte-match. No external claims.
