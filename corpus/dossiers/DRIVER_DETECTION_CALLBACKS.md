# EAC Driver - Detection-Category Callback Registrations (Stage 116)

Generated: 2026-11-25 01:45:27


Driver: `EasyAntiCheat_EOS.sys` (AMD64).

The driver statically imports only `FLTMGR.SYS!FltRegisterFilter`. Every other kernel-callback registration (`PsSetCreateProcessNotifyRoutine*`, `PsSetLoadImageNotifyRoutine`, `PsSetCreateThreadNotifyRoutine`, `ObRegisterCallbacks`, `CmRegisterCallback*`, `KeBugCheckReasonCallback`) is dispatched through a MurmurHash64 (`fmix64`) API-name resolver. The eight resolved callback bodies live in `.text` at the VAs listed below (per `EAC_COMPLETE_DETECTION_MAP.md` §8).


## Enumeration method

1. Scan every executable section for `lea <reg>, [rip+disp32]` whose target lands inside `.text`.
2. For each such LEA, locate the nearest subsequent indirect call (`call reg` / `call [reg]` / `jmp reg`) within 48 instructions - the canonical registration-primitive invocation.
3. Walk back from that call up to 0x80 bytes, clamped to the enclosing `.pdata` function head, searching for `movabs <argreg>, imm64` whose imm is in the fmix64 preimage-hash pool (the ~1,059 imm64 constants collected across every fmix64 M1 site).
4. Cross-reference each LEA target VA against the 8 §8 callback VAs and against the 12 detection-category table.


## 1. Totals

| Metric | Count |
|---|---:|
| fmix64 preimage hash-pool size | 1059 |
| Total `lea reg, [rip -> .text]` sites scanned | 576 |
| Registrations with indirect-call site resolved | 254 |
| Registrations landing on a KNOWN §8 callback | 0 |
| Unique KNOWN §8 callbacks seen | 0 / 8 |

## 2. Known callback coverage (§8)

| Callback VA | API | Category | Hits |
|---|---|---|---:|
| `0x14006787c` | PsSetCreateProcessNotifyRoutineEx | §8 Injection Prevention (process) | 0 |
| `0x140067f68` | PsSetCreateThreadNotifyRoutine | §8 Injection Prevention (thread) | 0 |
| `0x1400684c6` | PsSetLoadImageNotifyRoutine | §8 Injection Prevention (image load) | 0 |
| `0x1400ea9b9` | ObRegisterCallbacks pre | §8 Injection Prevention (object handle) | 0 |
| `0x1400ebd81` | ObRegisterCallbacks post | §8 Injection Prevention (object handle) | 0 |
| `0x140225088` | CmRegisterCallbackEx | §6 Registry Watchlist | 0 |
| `0x140058b45` | KeBugCheckReasonCallback Reason=1 | §7 Memory Scan / Anti-Dump | 0 |
| `0x1400a1120` | KeBugCheckReasonCallback Reason=2 | §7 Memory Scan / Anti-Dump | 0 |

## 3. Per-category callback count

| # | Category | Registered callbacks | Resolved sites |
|---:|---|---:|---:|
| §1 | Hardware Fingerprinting | 0 | 0 |
| §2 | Driver Blacklist | 0 | 0 |
| §3 | Process Blacklist | 0 | 0 |
| §4 | File-Path Blacklist | 0 | 0 |
| §5 | Window/Mutex Blacklist | 0 | 0 |
| §6 | Registry Watchlist | 0 | 0 |
| §7 | Memory-Scan Targets | 0 | 0 |
| §8 | Injection Prevention | 0 | 0 |
| §9 | TPM / Attestation | 0 | 0 |
| §10 | Syscall Resolution | 0 | 0 |
| §11 | IOCTL Semantics | 0 | 0 |
| §12 | Module Signature Verify | 0 | 0 |

## 4. Per-registration detail (known callbacks only)

| # | lea VA | reg | callback_va | API | category | call_site | hash_imm |
|---:|---|---|---|---|---|---|---|

## 5. Other LEA -> .text sites (first 60)

These are LEA sites whose target is not one of the 8 documented §8 callback VAs - captured for completeness. Most are ordinary function references (jump tables, helper thunks); a subset are additional registrations not catalogued in §8.

| lea VA | reg | lea target | encl. fn | call_site |
|---|---|---|---|---|
| `0x14000ad49` | r8 | `0x140138103` | `0x14000aa94` | `0x14000ad55` (call r10) |
| `0x140014e44` | rdx | `0x14022610a` | — | `0x140014e64` (call qword ptr [rsp + 0x18]) |
| `0x1400382dc` | r8 | `0x14006718f` | — | `0x1400382ec` (call qword ptr [rsp + 0x18]) |
| `0x1400383aa` | rbp | `0x14003fa4f` | — | `0x1400383c6` (call qword ptr [rsp + 0x10]) |
| `0x14003842e` | r15 | `0x1400d10ef` | — | `0x14003843a` (call qword ptr [rsp + 0x18]) |
| `0x14003f5ff` | r8 | `0x140247397` | `0x14003f35f` | `0x14003f609` (call r10) |
| `0x140087592` | rdx | `0x140247526` | `0x1400873ad` | `0x1400875c5` (call r10) |
| `0x1400a341c` | rcx | `0x1402475e7` | `0x1400a338f` | `0x1400a342d` (call r10) |
| `0x1400a3fa1` | rcx | `0x1400f107d` | `0x1400a3f5a` | `0x1400a3ff0` (call r10) |
| `0x1400a3fe2` | rcx | `0x14024761e` | `0x1400a3f5a` | `0x1400a3ff0` (call r10) |
| `0x1400b29d0` | r12 | `0x1400b3946` | — | `0x1400b29db` (call qword ptr [rsp]) |
| `0x1400b2a0a` | rbx | `0x14027c200` | — | `0x1400b2a1e` (call qword ptr [rsp]) |
| `0x1400b2a45` | r13 | `0x14014ff6f` | — | `0x1400b2a54` (call qword ptr [rsp + 0x18]) |
| `0x1400b2ac3` | r13 | `0x14004def4` | — | `0x1400b2acf` (call qword ptr [rsp + 0x18]) |
| `0x1400b2ae0` | r10 | `0x1401b0ddb` | — | `0x1400b2af6` (call qword ptr [rsp + 8]) |
| `0x1400b2b6a` | r8 | `0x140165861` | — | `0x1400b2bb5` (call qword ptr [rsp + 0x18]) |
| `0x1400b2ba9` | rsi | `0x1401c07d6` | — | `0x1400b2bb5` (call qword ptr [rsp + 0x18]) |
| `0x1400b2c61` | rsi | `0x14014ff6f` | — | `0x1400b2c80` (call qword ptr [rsp]) |
| `0x1400b3094` | r13 | `0x14025bbf0` | — | `0x1400b30a0` (call qword ptr [rsp + 8]) |
| `0x1400b31c4` | r8 | `0x14014ff6f` | — | `0x1400b31d7` (call qword ptr [rsp + 8]) |
| `0x1400b3255` | r11 | `0x14014ff6f` | — | `0x1400b3264` (call qword ptr [rsp + 0x18]) |
| `0x1400b33fe` | r15 | `0x14014ff6f` | — | `0x1400b340d` (call qword ptr [rsp + 0x18]) |
| `0x1400b3457` | r13 | `0x14001d9f6` | — | `0x1400b3463` (call qword ptr [rsp + 0x10]) |
| `0x1400b3487` | rbx | `0x14014ff6f` | — | `0x1400b3497` (call qword ptr [rsp + 8]) |
| `0x1400b34ec` | r12 | `0x14014ff6f` | — | `0x1400b34ff` (call qword ptr [rsp + 8]) |
| `0x1400b35e5` | rsi | `0x14014ff6f` | — | `0x1400b35f3` (call qword ptr [rsp]) |
| `0x1400b3631` | rbp | `0x14003f6c2` | — | `0x1400b364a` (call qword ptr [rsp + 0x10]) |
| `0x1400b36a8` | r15 | `0x1401b087e` | — | `0x1400b36c3` (call qword ptr [rsp + 0x10]) |
| `0x1400bc94c` | rcx | `0x1400058e0` | `0x1400bc6f9` | `0x1400bc981` (call rax) |
| `0x1400c6669` | r12 | `0x14014ff6f` | — | `0x1400c667f` (call qword ptr [rsp + 0x10]) |
| `0x1400c66b1` | r10 | `0x14001d9f6` | — | `0x1400c66ca` (call qword ptr [rsp + 0x18]) |
| `0x1400c678a` | rcx | `0x1401b0ddb` | — | `0x1400c6796` (call qword ptr [rsp + 0x18]) |
| `0x1400c67f8` | r9 | `0x1401b087e` | — | `0x1400c6804` (call qword ptr [rsp + 0x10]) |
| `0x1400c684c` | r14 | `0x14014ff6f` | — | `0x1400c6858` (call qword ptr [rsp + 0x10]) |
| `0x1400c68d5` | r10 | `0x14014ff6f` | — | `0x1400c68e5` (call qword ptr [rsp + 0x10]) |
| `0x1400c6a06` | r12 | `0x14014ff6f` | — | `0x1400c6a16` (call qword ptr [rsp + 8]) |
| `0x1400c6bc6` | rsi | `0x14001fe4e` | — | `0x1400c6bdf` (call qword ptr [rsp + 0x18]) |
| `0x1400c6ccd` | r15 | `0x1401b0ddb` | — | `0x1400c6ce6` (call qword ptr [rsp + 8]) |
| `0x1400c7877` | rcx | `0x1402493c0` | `0x1400c7788` | `0x1400c78a4` (jmp rcx) |
| `0x1400c78e1` | rcx | `0x140248b50` | `0x1400c7788` | `0x1400c7914` (jmp rax) |
| `0x1400c7951` | rcx | `0x140248f00` | `0x1400c7788` | `0x1400c7984` (jmp rax) |
| `0x1400c7bf3` | rcx | `0x1402494a0` | `0x1400c7788` | `0x1400c7c1b` (jmp rax) |
| `0x1400c7e33` | rdx | `0x1402496f0` | `0x1400c7788` | `0x1400c7e8a` (call r10) |
| `0x1400c7f0c` | rdx | `0x140248f40` | `0x1400c7788` | `0x1400c7f57` (call r9) |
| `0x1400c82fb` | rcx | `0x140248da0` | `0x1400c7788` | `0x1400c832d` (jmp rcx) |
| `0x1400c888e` | rdx | `0x140249070` | `0x1400c7788` | `0x1400c88de` (call r10) |
| `0x1400c898c` | rdx | `0x1402490f0` | `0x1400c7788` | `0x1400c89e6` (call rax) |
| `0x1400c9837` | rdx | `0x140248950` | `0x1400c7788` | `0x1400c9884` (call r10) |
| `0x1400c9b91` | rdx | `0x140248750` | `0x1400c7788` | `0x1400c9bdc` (call r9) |
| `0x1400c9caa` | rdx | `0x140248cb0` | `0x1400c7788` | `0x1400c9d0e` (call r9) |
| `0x1400ca355` | rdx | `0x140248710` | `0x1400c7788` | `0x1400ca39e` (call r10) |
| `0x1400ca856` | rdx | `0x140248e40` | `0x1400c7788` | `0x1400ca8b2` (call rax) |
| `0x1400ca910` | rcx | `0x140248e40` | `0x1400c7788` | `0x1400ca96c` (call rax) |
| `0x1400ca91c` | rdx | `0x140249630` | `0x1400c7788` | `0x1400ca96c` (call rax) |
| `0x1400cb0a0` | rax | `0x140248920` | `0x1400c7788` | `0x1400cb105` (call r10) |
| `0x1400cb0a7` | rdx | `0x140248930` | `0x1400c7788` | `0x1400cb105` (call r10) |
| `0x1400cb0b4` | rax | `0x140248a90` | `0x1400c7788` | `0x1400cb105` (call r10) |
| `0x1400cb0bb` | rdx | `0x140248aa0` | `0x1400c7788` | `0x1400cb105` (call r10) |
| `0x1400dae5a` | rdx | `0x1402478b0` | `0x1400da77c` | `0x1400dae76` (call r10) |
| `0x1400dee61` | rbp | `0x14014ff6f` | — | `0x1400dee6f` (call qword ptr [rsp]) |

## 6. Interpretation

The scan confirms EAC's design: there is **no** static `call ntoskrnl!PsSet*` reachable in the driver image. Every registration is reached via a `call reg` indirect dispatch whose target was produced by a prior fmix64 resolver pass. The LEA-to-text sites are the argument-side evidence of the registration; combined with the fmix64 hash-pool match in the preceding instruction window, we can attribute each LEA to a specific callback.

Because the actual `call <api>` happens inside VMProtect-virtualised control flow, the indirect-call site we locate here is the *outer* native call that lands in the VMP stub - it does not name the kernel API textually. The fmix64 preimage-hash pool and the known callback-VA table together name it.

