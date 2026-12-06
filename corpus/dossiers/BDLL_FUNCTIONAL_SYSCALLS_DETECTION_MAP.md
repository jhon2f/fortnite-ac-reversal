# BDLL Functional Syscalls -> Detection-Category Map

Stage 53 - For each of the **62 non-SEH functional** bdll `0f 05` syscall sites (236 total - 174 VMP SEH scaffold sites, per Stage 44), link the site's enclosing `.pdata` RUNTIME_FUNCTION to an EAC detection category using three independent signals (string host attribution, EAC_COMPLETE_DETECTION_MAP bdll VA cross-reference, and LEA-rip-rel xref scan of the fn body).

- Image: `EasyAntiCheat_EOS.dll` AMD64 VMP, ImageBase `0x180000000`
- Functional syscall sites: **62**
- Sites linked via **primary** evidence (detection-map VA / plaintext string): **2**
- Sites classified via **syscall-capability fallback**: **49**
- Sites unlinked (no evidence at all): **11**
- Distinct detection categories bound: **4**
- Most common detection category: `exception_scaffold` (22 sites)

## Summary by Detection Category

| detection_category | functional_sites | share |
|---|---:|---:|
| `exception_scaffold` | 22 | 35.5% |
| `memory_inspect` | 16 | 25.8% |
| `handle_op` | 11 | 17.7% |
| `unlinked` | 11 | 17.7% |
| `path_probe` | 2 | 3.2% |

## Summary by Syscall Capability

| syscall_category | functional_sites |
|---|---:|
| `exception` | 23 |
| `memory` | 17 |
| `handle_op` | 11 |
| `unknown` | 11 |

## Per-Site Map

| site_va | syscall_category | enclosing_fn | detection_category_link | tier | detection_vas_matched | strings_in_fn |
|---|---|---|---|---|---|---|
| `0x180027410` | `exception` (NtContinue) | `0x18002701c` | `exception_scaffold` | fallback | - | - |
| `0x180027578` | `exception` (NtContinue) | `0x18002701c` | `exception_scaffold` | fallback | - | - |
| `0x18003bb0d` | `exception` (NtContinue) | `0x18003b9d6` | `exception_scaffold` | fallback | - | - |
| `0x18003bb15` | `exception` (NtContinue) | `0x18003b9d6` | `exception_scaffold` | fallback | - | - |
| `0x1800438c9` | `exception` (NtContinue) | `0x180043702` | `exception_scaffold` | fallback | - | - |
| `0x180043979` | `exception` (NtContinue) | `0x180043702` | `exception_scaffold` | fallback | - | - |
| `0x180043ede` | `handle_op` (NtClose) | `0x180043c9c` | `handle_op` | fallback | - | - |
| `0x1800441fa` | `handle_op` (NtClose) | `0x180043fb2` | `handle_op` | fallback | - | - |
| `0x180074cba` | `handle_op` (NtClose) | `0x180074be2` | `handle_op` | fallback | - | - |
| `0x18008e768` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008f334` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008f44f` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008f56c` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008f7f6` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008f913` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x18008fa31` | `exception` (NtContinue) | `0x18008ccd2` | `exception_scaffold` | fallback | - | - |
| `0x1800cca6f` | `memory` (NtAllocateVirtualMemory) | `0x1800cc5a1` | `memory_inspect` | fallback | - | - |
| `0x1800cd4b4` | `exception` (NtContinue) | `0x1800cd334` | `path_probe` | primary | `0x1800cd583` | `SysWOW64` |
| `0x1800f47b2` | `memory` (NtAllocateVirtualMemory) | `0x1800f446a` | `memory_inspect` | fallback | - | - |
| `0x180126bad` | `memory` (NtFreeVirtualMemory) | `0x180126771` | `path_probe` | primary | - | `\\?\` |
| `0x18019770a` | `exception` (NtContinue) | `0x1801975be` | `exception_scaffold` | fallback | - | - |
| `0x1801979b3` | `memory` (NtFreeVirtualMemory) | `0x18019780c` | `memory_inspect` | fallback | - | - |
| `0x180198d75` | `exception` (NtContinue) | `0x180198c33` | `exception_scaffold` | fallback | - | - |
| `0x180199367` | `handle_op` (NtClose) | `0x18019919f` | `handle_op` | fallback | - | - |
| `0x180199c61` | `handle_op` (NtClose) | `0x180199a9b` | `handle_op` | fallback | - | - |
| `0x180199f86` | `handle_op` (NtClose) | `0x180199dad` | `handle_op` | fallback | - | - |
| `0x18019a5ab` | `handle_op` (NtClose) | `0x180199dad` | `handle_op` | fallback | - | - |
| `0x18019a9f7` | `memory` (NtFreeVirtualMemory) | `0x18019a83b` | `memory_inspect` | fallback | - | - |
| `0x18019ab61` | `memory` (NtFreeVirtualMemory) | `0x18019a83b` | `memory_inspect` | fallback | - | - |
| `0x18019ac0e` | `memory` (NtFreeVirtualMemory) | `0x18019a83b` | `memory_inspect` | fallback | - | - |
| `0x18019adde` | `memory` (NtProtectVirtualMemory) | `0x18019ac2f` | `memory_inspect` | fallback | - | - |
| `0x18019b031` | `exception` (NtContinue) | `0x18019aedc` | `exception_scaffold` | fallback | - | - |
| `0x18019b620` | `exception` (NtContinue) | `0x18019b4aa` | `exception_scaffold` | fallback | - | - |
| `0x18019d01d` | `memory` (NtAllocateVirtualMemory) | `0x18019ce17` | `memory_inspect` | fallback | - | - |
| `0x18019d2bd` | `exception` (NtContinue) | `0x18019d050` | `exception_scaffold` | fallback | - | - |
| `0x18019d441` | `exception` (NtContinue) | `0x18019d2ed` | `exception_scaffold` | fallback | - | - |
| `0x18019d98d` | `handle_op` (NtClose) | `0x18019d82a` | `handle_op` | fallback | - | - |
| `0x18019e488` | `memory` (NtAllocateVirtualMemory) | `0x18019dc0c` | `memory_inspect` | fallback | - | - |
| `0x18019ed4f` | `handle_op` (NtClose) | `0x18019dc0c` | `handle_op` | fallback | - | - |
| `0x18019f321` | `handle_op` (NtClose) | `0x18019f1f9` | `handle_op` | fallback | - | - |
| `0x1801a24c1` | `memory` (NtAllocateVirtualMemory) | `0x1801a232e` | `memory_inspect` | fallback | - | - |
| `0x1801a2c3f` | `memory` (NtAllocateVirtualMemory) | `0x1801a2aac` | `memory_inspect` | fallback | - | - |
| `0x1801a2e36` | `memory` (NtProtectVirtualMemory) | `0x1801a2aac` | `memory_inspect` | fallback | - | - |
| `0x1801a31b3` | `memory` (NtAllocateVirtualMemory) | `0x1801a301a` | `memory_inspect` | fallback | - | - |
| `0x1801a362f` | `exception` (NtContinue) | `0x1801a34ea` | `exception_scaffold` | fallback | - | - |
| `0x1801ab8e3` | `exception` (NtContinue) | `0x1801ab64e` | `exception_scaffold` | fallback | - | - |
| `0x1801abb5a` | `exception` (NtContinue) | `0x1801aba36` | `exception_scaffold` | fallback | - | - |
| `0x1801ac06d` | `handle_op` (NtClose) | `0x1801abb68` | `handle_op` | fallback | - | - |
| `0x180240ff0` | `memory` (NtFreeVirtualMemory) | `0x180240c90` | `memory_inspect` | fallback | - | - |
| `0x1803b8a87` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x18040b5ca` | `memory` (NtFreeVirtualMemory) | unresolved | `memory_inspect` | fallback | - | - |
| `0x18040b91d` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x18043eb9a` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x1805b0658` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x1806a2418` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x18070c2f2` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x180897159` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x180b120ea` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x1811cb4c3` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x1813261af` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x18160d68a` | `unknown` (-) | unresolved | `unlinked` | unlinked | - | - |
| `0x1816757c7` | `memory` (NtFreeVirtualMemory) | unresolved | `memory_inspect` | fallback | - | - |

## Per-Enclosing-Fn Detection Binding

Enclosing fns that host >=1 functional syscall, summarised with the detection categories their sites link to.

| enclosing_fn | sites | detection_categories | detection_vas_matched |
|---|---:|---|---|
| `0x18008ccd2` | 7 | exception_scaffold:7 | - |
| `0x18019a83b` | 3 | memory_inspect:3 | - |
| `0x18002701c` | 2 | exception_scaffold:2 | - |
| `0x18003b9d6` | 2 | exception_scaffold:2 | - |
| `0x180043702` | 2 | exception_scaffold:2 | - |
| `0x180199dad` | 2 | handle_op:2 | - |
| `0x18019dc0c` | 2 | memory_inspect:1, handle_op:1 | - |
| `0x1801a2aac` | 2 | memory_inspect:2 | - |
| `0x180043c9c` | 1 | handle_op:1 | - |
| `0x180043fb2` | 1 | handle_op:1 | - |
| `0x180074be2` | 1 | handle_op:1 | - |
| `0x1800cc5a1` | 1 | memory_inspect:1 | - |
| `0x1800cd334` | 1 | path_probe:1 | `0x1800cd583` |
| `0x1800f446a` | 1 | memory_inspect:1 | - |
| `0x180126771` | 1 | path_probe:1 | - |
| `0x1801975be` | 1 | exception_scaffold:1 | - |
| `0x18019780c` | 1 | memory_inspect:1 | - |
| `0x180198c33` | 1 | exception_scaffold:1 | - |
| `0x18019919f` | 1 | handle_op:1 | - |
| `0x180199a9b` | 1 | handle_op:1 | - |
| `0x18019ac2f` | 1 | memory_inspect:1 | - |
| `0x18019aedc` | 1 | exception_scaffold:1 | - |
| `0x18019b4aa` | 1 | exception_scaffold:1 | - |
| `0x18019ce17` | 1 | memory_inspect:1 | - |
| `0x18019d050` | 1 | exception_scaffold:1 | - |
| `0x18019d2ed` | 1 | exception_scaffold:1 | - |
| `0x18019d82a` | 1 | handle_op:1 | - |
| `0x18019f1f9` | 1 | handle_op:1 | - |
| `0x1801a232e` | 1 | memory_inspect:1 | - |
| `0x1801a301a` | 1 | memory_inspect:1 | - |
| `0x1801a34ea` | 1 | exception_scaffold:1 | - |
| `0x1801ab64e` | 1 | exception_scaffold:1 | - |
| `0x1801aba36` | 1 | exception_scaffold:1 | - |
| `0x1801abb68` | 1 | handle_op:1 | - |
| `0x180240c90` | 1 | memory_inspect:1 | - |

## Methodology Notes

- **Functional** here means: the site's xor-signature group was *not* flagged `vmp_seh_likely` in Stage 44.  Those 39 groups / 174 sites share the `NtRaiseException` + 3-reg (r10,rdx,r8) fingerprint that marks VMP's raise-and-catch SSN-scaffold.  Removing them leaves a clean set of real-work syscalls.
- **Detection-category binding** is a best-effort heuristic.  Because bdll has ~96 unique referenced strings for the entire DLL and no import table, many functions carry no plaintext evidence at all - those appear as `unlinked`.
- The three known bdll detection VAs from `EAC_COMPLETE_DETECTION_MAP.md` (`0x18022b994` CPUID fingerprint, `0x18009fe53` sidt+rdtscp VM probe, `0x1800cd583` SysWOW64 probe) are the hardest evidence; any functional syscall site whose enclosing fn contains one of these VAs is classified by that VA's category.
- The LEA-rip-rel scan uses the naive `48 8D <modrm> disp32` pattern with mod=00/rm=101.  It is approximate under VMProtect (some LEAs are emitted from overlapping opcodes) but recovers additional xrefs that the per-fn string-host attribution misses.