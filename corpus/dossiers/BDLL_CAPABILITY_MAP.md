# BDLL Capability Map

Stage 44 - For each of the 94 xor-signature groups from Stage 21 (237 syscall sites total) and their top-3 Nt* candidates from Stage 35, assign a Windows-kernel capability category and build a site/group histogram weighted by cluster size. Resolve each site's enclosing function via `.pdata` RUNTIME_FUNCTION and summarise per-fn capability mix.

- Image: `EasyAntiCheat_EOS.dll` (AMD64, VMP, ImageBase `0x180000000`)
- Signature groups: **94** (mapped to a top Nt*: **83**)
- Total syscall sites: **236**
- Enclosing fns with >=1 syscall (resolved via pdata): **67**
- Sites whose enclosing fn did not resolve in `.pdata`: **132**

## Capability Category Histogram

Counts by **top candidate per group**. Site count is the sum of
`sites` across all groups whose top Nt* candidate falls into that
category - the natural weighting since each xor-signature group
represents an obfuscated SSN decoder shared by its member sites.

| category | groups | sites | share of sites |
|---|---:|---:|---:|
| `EXCEPTION_HANDLING` | 58 | 197 | 83.5% |
| `HANDLE_OP` | 11 | 11 | 4.7% |
| `MEMORY_MANIPULATION` | 14 | 17 | 7.2% |
| `UNKNOWN` | 11 | 11 | 4.7% |

### Any-of-top-3 (loose) category coverage

Each group contributes to every category any of its top-3
candidates fall in (groups double-count across categories).

| category | groups | sites |
|---|---:|---:|
| `EXCEPTION_HANDLING` | 69 | 208 |
| `FILE_IO` | 9 | 9 |
| `HANDLE_OP` | 11 | 11 |
| `MEMORY_MANIPULATION` | 18 | 21 |
| `PROCESS_INTROSPECTION` | 26 | 33 |
| `SYNC` | 69 | 208 |
| `UNKNOWN` | 11 | 11 |

## NtRaiseException - VMP SSN-Check Trampoline vs Real Syscall

VMProtect's syscall emitter frequently wraps the real-SSN decoder in a `raise(STATUS_*)` / `__except` scaffold so that a naive debugger break on `syscall` catches an exception dispatch rather than the functional call. Groups whose top candidate is `NtRaiseException` *and* whose scorer ties `NtWaitForSingleObject` / `NtContinue` share the identical fingerprint `r10,rdx,r8` / 3-reg / 0-stack - this is the VMP SEH trampoline signature, not a real `NtRaiseException` call.

- VMP-SEH-trampoline-like groups: **39**
- Sites inside those groups: **174**

The dominant `<none>` group (129 sites, no xor-constant signature) is almost certainly the central VMP SSN dispatcher trampoline; its members cluster densely in `.pdata` ranges corresponding to VMP-injected stubs (RVAs above `0x390000`).

## Per-Group Capability Assignment

| group# | sites | top_api | category | repr_site | vmp_seh_likely |
|---:|---:|---|---|---|:---:|
| 0 | 129 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18001916b` | Y |
| 78 | 5 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x180212b90` | Y |
| 13 | 4 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18008e768` |  |
| 82 | 3 | `NtFreeVirtualMemory` | `MEMORY_MANIPULATION` | `0x180240ff0` |  |
| 6 | 2 | `NtContinue` | `EXCEPTION_HANDLING` | `0x1800438c9` |  |
| 11 | 2 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18008dde6` | Y |
| 14 | 2 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18008f219` | Y |
| 36 | 2 | `NtFreeVirtualMemory` | `MEMORY_MANIPULATION` | `0x18019ab61` |  |
| 80 | 2 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x180217932` | Y |
| 1 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1800272f7` | Y |
| 2 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x180027410` |  |
| 3 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x180027578` |  |
| 4 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18003bb0d` |  |
| 5 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18003bb15` |  |
| 7 | 1 | `NtClose` | `HANDLE_OP` | `0x180043ede` |  |
| 8 | 1 | `NtClose` | `HANDLE_OP` | `0x1800441fa` |  |
| 9 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1800443da` | Y |
| 10 | 1 | `NtClose` | `HANDLE_OP` | `0x180074cba` |  |
| 12 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18008e649` | Y |
| 15 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18008f334` |  |
| 16 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18008f44f` |  |
| 17 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18008fa31` |  |
| 18 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x1800cca6f` |  |
| 19 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x1800cd4b4` |  |
| 20 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x1800f47b2` |  |
| 21 | 1 | `NtFreeVirtualMemory` | `MEMORY_MANIPULATION` | `0x180126bad` |  |
| 22 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x180177d15` | Y |
| 23 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18019770a` |  |
| 24 | 1 | `NtFreeVirtualMemory` | `MEMORY_MANIPULATION` | `0x1801979b3` |  |
| 25 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x180198c07` | Y |
| 26 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x180198d75` |  |
| 27 | 1 | `NtClose` | `HANDLE_OP` | `0x180199367` |  |
| 28 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019941f` | Y |
| 29 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801999a1` | Y |
| 30 | 1 | `NtClose` | `HANDLE_OP` | `0x180199c61` |  |
| 31 | 1 | `NtClose` | `HANDLE_OP` | `0x180199f86` |  |
| 32 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019a4e0` | Y |
| 33 | 1 | `NtClose` | `HANDLE_OP` | `0x18019a5ab` |  |
| 34 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019a653` | Y |
| 35 | 1 | `NtFreeVirtualMemory` | `MEMORY_MANIPULATION` | `0x18019a9f7` |  |
| 37 | 1 | `NtProtectVirtualMemory` | `MEMORY_MANIPULATION` | `0x18019adde` |  |
| 38 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18019b031` |  |
| 39 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18019b620` |  |
| 40 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019b959` | Y |
| 41 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019bca8` | Y |
| 42 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019bedb` | Y |
| 43 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019c106` | Y |
| 44 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019c1af` | Y |
| 45 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019c4fd` | Y |
| 46 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019c6cc` | Y |
| 47 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019ccaa` | Y |
| 48 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x18019d01d` |  |
| 49 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18019d2bd` |  |
| 50 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x18019d441` |  |
| 51 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019d5e3` | Y |
| 52 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019d81d` | Y |
| 53 | 1 | `NtClose` | `HANDLE_OP` | `0x18019d98d` |  |
| 54 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18019db10` | Y |
| 55 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x18019e488` |  |
| 56 | 1 | `NtClose` | `HANDLE_OP` | `0x18019ed4f` |  |
| 57 | 1 | `NtClose` | `HANDLE_OP` | `0x18019f321` |  |
| 58 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801a1fad` | Y |
| 59 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801a216c` | Y |
| 60 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x1801a24c1` |  |
| 61 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801a27f5` | Y |
| 62 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x1801a2c3f` |  |
| 63 | 1 | `NtProtectVirtualMemory` | `MEMORY_MANIPULATION` | `0x1801a2e36` |  |
| 64 | 1 | `NtAllocateVirtualMemory` | `MEMORY_MANIPULATION` | `0x1801a31b3` |  |
| 65 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801a34db` | Y |
| 66 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x1801a362f` |  |
| 67 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801ab3fe` | Y |
| 68 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x1801ab8e3` |  |
| 69 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801ab98c` | Y |
| 70 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801aba20` | Y |
| 71 | 1 | `NtContinue` | `EXCEPTION_HANDLING` | `0x1801abb5a` |  |
| 72 | 1 | `NtClose` | `HANDLE_OP` | `0x1801ac06d` |  |
| 73 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801bb42b` | Y |
| 74 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801bce06` | Y |
| 75 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801cf3df` | Y |
| 76 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801dbf3d` | Y |
| 77 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x1801f7187` | Y |
| 79 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x18021338d` | Y |
| 81 | 1 | `NtRaiseException` | `EXCEPTION_HANDLING` | `0x180223651` | Y |
| 83 | 1 | `-` | `UNKNOWN` | `-` |  |
| 84 | 1 | `-` | `UNKNOWN` | `-` |  |
| 85 | 1 | `-` | `UNKNOWN` | `-` |  |
| 86 | 1 | `-` | `UNKNOWN` | `-` |  |
| 87 | 1 | `-` | `UNKNOWN` | `-` |  |
| 88 | 1 | `-` | `UNKNOWN` | `-` |  |
| 89 | 1 | `-` | `UNKNOWN` | `-` |  |
| 90 | 1 | `-` | `UNKNOWN` | `-` |  |
| 91 | 1 | `-` | `UNKNOWN` | `-` |  |
| 92 | 1 | `-` | `UNKNOWN` | `-` |  |
| 93 | 1 | `-` | `UNKNOWN` | `-` |  |

## Per-Enclosing-Fn Capability Summary

67 distinct `.pdata` functions host >=1 syscall site. Each row lists the fn's syscall-site count and the mix of capability categories inferred from each site's group top-candidate.

| fn (VA) | sites | distinct caps | capability mix | top APIs |
|---|---:|---:|---|---|
| `0x18008ccd2` | 14 | 1 | EXCEPTION_HANDLING:14 | NtRaiseException:7, NtContinue:7 |
| `0x180211396` | 5 | 1 | EXCEPTION_HANDLING:5 | NtRaiseException:5 |
| `0x180199dad` | 4 | 2 | HANDLE_OP:2, EXCEPTION_HANDLING:2 | NtClose:2, NtRaiseException:2 |
| `0x18019dc0c` | 3 | 3 | EXCEPTION_HANDLING:1, MEMORY_MANIPULATION:1, HANDLE_OP:1 | NtRaiseException:1, NtAllocateVirtualMemory:1, NtClose:1 |
| `0x18002701c` | 3 | 1 | EXCEPTION_HANDLING:3 | NtContinue:2, NtRaiseException:1 |
| `0x18019a83b` | 3 | 1 | MEMORY_MANIPULATION:3 | NtFreeVirtualMemory:3 |
| `0x1801ab64e` | 3 | 1 | EXCEPTION_HANDLING:3 | NtRaiseException:2, NtContinue:1 |
| `0x18003b9d6` | 2 | 1 | EXCEPTION_HANDLING:2 | NtContinue:2 |
| `0x180043702` | 2 | 1 | EXCEPTION_HANDLING:2 | NtContinue:2 |
| `0x18019919f` | 2 | 2 | HANDLE_OP:1, EXCEPTION_HANDLING:1 | NtClose:1, NtRaiseException:1 |
| `0x18019bb0d` | 2 | 1 | EXCEPTION_HANDLING:2 | NtRaiseException:2 |
| `0x18019bf47` | 2 | 1 | EXCEPTION_HANDLING:2 | NtRaiseException:2 |
| `0x18019c303` | 2 | 1 | EXCEPTION_HANDLING:2 | NtRaiseException:2 |
| `0x18019d2ed` | 2 | 1 | EXCEPTION_HANDLING:2 | NtContinue:1, NtRaiseException:1 |
| `0x1801a2aac` | 2 | 1 | MEMORY_MANIPULATION:2 | NtAllocateVirtualMemory:1, NtProtectVirtualMemory:1 |
| `0x1802168be` | 2 | 1 | EXCEPTION_HANDLING:2 | NtRaiseException:2 |
| `0x180019110` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1800a7792` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1800c6a2a` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801090e0` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801f59b2` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801fbe32` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180220568` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180043c9c` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x180043fb2` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x1800442a8` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180074be2` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x1800cc5a1` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory:1 |
| `0x1800cd334` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x1800f446a` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory:1 |
| `0x180126771` | 1 | 1 | MEMORY_MANIPULATION:1 | NtFreeVirtualMemory:1 |
| `0x1801778ac` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801975be` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x18019780c` | 1 | 1 | MEMORY_MANIPULATION:1 | NtFreeVirtualMemory:1 |
| `0x180198ab6` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180198c33` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x180199822` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180199a9b` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x18019ac2f` | 1 | 1 | MEMORY_MANIPULATION:1 | NtProtectVirtualMemory:1 |
| `0x18019aedc` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x18019b4aa` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x18019b7da` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x18019c835` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x18019ce17` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory:1 |
| `0x18019d050` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x18019d6f3` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x18019d82a` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x18019d9b9` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x18019f1f9` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x1801a1e2c` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801a1fba` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801a232e` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory:1 |
| `0x1801a2674` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801a301a` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory:1 |
| `0x1801a3369` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801a34ea` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x1801ab1c0` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801aba36` | 1 | 1 | EXCEPTION_HANDLING:1 | NtContinue:1 |
| `0x1801abb68` | 1 | 1 | HANDLE_OP:1 | NtClose:1 |
| `0x1801bb210` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801bcbb0` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801ce236` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801dbad0` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1801f6e94` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1802131b9` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x1802233fc` | 1 | 1 | EXCEPTION_HANDLING:1 | NtRaiseException:1 |
| `0x180240c90` | 1 | 1 | MEMORY_MANIPULATION:1 | NtFreeVirtualMemory:1 |

## Top 20 Enclosing Fns With Mixed Syscall Usage

Functions that invoke >=2 **distinct capability categories** across their resolved syscall sites - strong signal of functional code (vs a VMP trampoline whose sites all share one top candidate).

| fn (VA) | sites | #caps | capability mix | top APIs |
|---|---:|---:|---|---|
| `0x180199dad` | 4 | 2 | HANDLE_OP:2, EXCEPTION_HANDLING:2 | NtClose:2, NtRaiseException:2 |
| `0x18019dc0c` | 3 | 3 | EXCEPTION_HANDLING:1, MEMORY_MANIPULATION:1, HANDLE_OP:1 | NtRaiseException:1, NtAllocateVirtualMemory:1, NtClose:1 |
| `0x18019919f` | 2 | 2 | HANDLE_OP:1, EXCEPTION_HANDLING:1 | NtClose:1, NtRaiseException:1 |

## Methodology Notes

- Top-candidate category is a **lower bound**: VMP scorer ties across APIs with identical calling-convention fingerprints are common (see Stage 35). The any-of-top-3 table gives the upper bound.
- `NtContinue` / `NtDelayExecution` / `NtGetContextThread` share a 2-reg fingerprint (`r10,rdx`); groups tied across these three could belong to either SYNC (`NtDelayExecution`), PROCESS_INTROSPECTION (`NtGetContextThread`), or EXCEPTION_HANDLING (`NtContinue`). The category assigned is purely by scorer rank order.
- `.pdata` lookup resolves each syscall VA to its enclosing RUNTIME_FUNCTION. Sites inside VMP-injected stubs sometimes land outside the original `.pdata` and show as unresolved.
- Mixed-fn table rows are sorted by site count then by distinct-capability count. Large counts with >=3 categories typically correspond to central EAC runtime dispatchers (reporting, driver-IPC, process-scan loops).
