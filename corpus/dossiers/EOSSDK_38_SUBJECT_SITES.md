# EOSSDK Stage 61 - 38 subject-AddHolder call sites

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- generic AddHolder: `0x180a28920` (slot 0x260 of subject class `0x181bb4930`)
- call-sites `call qword ptr [reg+0x260]` found: **38**
- subject vtables (slot 0x260 == AddHolder): **1**

Note: the stage-56 "E8 callers" characterization was slot-indirect;
every site goes through `call qword ptr [reg+0x260]` not through a
direct `E8 rel32` thunk.  Count still matches (38).

## 1. Subject vtable histogram

| rank | subject vtable | sites | fire slot | fire fn |
|------|-----------------|-------|-----------|---------|
| 1 | `0x181bb4930` | 38 | `0xa0` | `0x180a12200` |

## 2. Fire method per subject vtable

- `0x181bb4930` slot `0xa0` -> `0x180a12200`  (markers: call_holder18=True, backward_branch=True)

## 3. Per-site enumeration

| # | call VA | enclosing fn | vt reg src | rcx src | subject vtable | exports |
|---|---------|--------------|------------|---------|-----------------|---------|
| 1 | `0x1809eeea9` | `0x1809ee720` | `mov rax, [rsi+0x0]` | `mov rcx, rsi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 2 | `0x1809f9d09` | `0x1809f9b59` | `mov rax, [rcx+0x0]` | `mov rcx, [rcx+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 3 | `0x1809fa35b` | `0x1809fa1af` | `mov rax, [rcx+0x0]` | `mov rcx, [r15+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 4 | `0x1809fec20` | `0x1809febe0` | `mov rax, [rcx+0x0]` | `mov rcx, [rdx+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 5 | `0x1809fee56` | `0x1809febe0` | `mov rax, [rcx+0x0]` | `mov rcx, [r13+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 6 | `0x180a74aca` | `0x180a746d3` | `mov rax, [rbx+0x0]` | `mov rcx, rbx` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 7 | `0x180a74b53` | `0x180a746d3` | `mov rax, [rbx+0x0]` | `mov rcx, rbx` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 8 | `0x180a887cd` | `0x180a887b0` | `mov rbx, [rcx+0x0]` | `?` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 9 | `0x180a88955` | `0x180a88810` | `mov rax, [r14+0x0]` | `mov rcx, r14` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 10 | `0x180ac0c2d` | `0x180ac0bb0` | `mov rax, [r15+0x0]` | `mov rcx, r15` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 11 | `0x180adbf68` | `0x180adb877` | `mov rax, [r15+0x0]` | `mov rcx, r15` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 12 | `0x180adbfed` | `0x180adb877` | `mov rax, [r15+0x0]` | `mov rcx, r15` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 13 | `0x180ec7226` | `0x180ec714e` | `mov rax, [r13+0x0]` | `mov rcx, r13` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 14 | `0x180eca6c8` | `0x180eca550` | `mov rax, [rcx+0x0]` | `mov rcx, [rsp+0x70]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 15 | `0x180ecad9a` | `0x180ecabd0` | `mov rax, [rcx+0x0]` | `mov rcx, [rsp+0x50]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 16 | `0x180ecb930` | `0x180ecb780` | `mov rax, [rcx+0x0]` | `mov rcx, [rax+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 17 | `0x180f0f338` | `0x180f0f160` | `mov rax, [rcx+0x0]` | `mov rcx, [rbp+0x-68]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 18 | `0x180f0fb93` | `0x180f0f920` | `mov rax, [rcx+0x0]` | `mov rcx, [rax+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 19 | `0x180f10258` | `0x180f1000f` | `mov rax, [rcx+0x0]` | `mov rcx, [rbp+0x-78]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 20 | `0x180fd8e1e` | `0x180fd8d80` | `mov rax, [r15+0x0]` | `mov rcx, r15` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 21 | `0x180fd92e4` | `0x180fd9230` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 22 | `0x180fdce9c` | `0x180fdce10` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 23 | `0x180fde472` | `0x180fde3d0` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 24 | `0x180fdfcb7` | `0x180fdfc20` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 25 | `0x180fe113f` | `0x180fe10b0` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 26 | `0x180fe959b` | `0x180fe9580` | `mov rax, [rcx+0x0]` | `mov rcx, [rdx+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 27 | `0x181145fff` | `0x1811458d5` | `mov rax, [rbx+0x0]` | `mov rcx, rbx` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 28 | `0x181166e44` | `0x181166e35` | `mov rax, [rcx+0x0]` | `?` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 29 | `0x181285eb4` | `0x181285e84` | `mov rax, [rcx+0x0]` | `mov rcx, [rdx+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 30 | `0x1812c9e55` | `0x1812c954b` | `mov rax, [rdi+0x0]` | `mov rcx, rdi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 31 | `0x181461b6b` | `0x181461b45` | `mov rax, [rcx+0x0]` | `mov rcx, [rcx+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 32 | `0x181463414` | `0x1814633e0` | `mov rax, [rsi+0x0]` | `mov rcx, rsi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 33 | `0x18148177e` | `0x181481364` | `mov rax, [rcx+0x0]` | `mov rcx, [rsp+0x38]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 34 | `0x181484c2b` | `0x181484bfa` | `mov rax, [r14+0x0]` | `mov rcx, r14` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 35 | `0x1814bb59a` | `0x1814bb370` | `mov rax, [r14+0x0]` | `mov rcx, r14` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 36 | `0x1814be7f2` | `0x1814be300` | `mov rax, [rcx+0x0]` | `mov rcx, [rsp+0x58]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 37 | `0x1814c5d44` | `0x1814c551a` | `mov rax, [rcx+0x0]` | `mov rcx, [r15+0x0]` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 38 | `0x18163f82e` | `0x18163ed49` | `mov rax, [rsi+0x0]` | `mov rcx, rsi` | `0x181bb4930` | EOS_AntiCheatServer_AddNotifyClientActionRequired |

## 4. Semantic labels - exports that funnel into each subject vtable

### subject vtable `0x181bb4930`
- AddNotify* exports:
    - `EOS_AntiCheatServer_AddNotifyClientActionRequired`

## 5. Subject-instance flavor histogram (enclosing_fn, rcx-src-offset)

| enclosing fn | rcx kind | rcx base | rcx off | sites |
|---------------|----------|----------|---------|-------|
| `0x180a746d3` | mem_reg | rsp | 0x60 | 2 |
| `0x180adb877` | mem_reg | rsp | 0x60 | 2 |
| `0x1809ee720` | mem_reg | rbp | 0x-9 | 1 |
| `0x1809f9b59` | mem_reg | rcx | 0x0 | 1 |
| `0x1809fa1af` | mem_reg | r15 | 0x0 | 1 |
| `0x1809febe0` | mem_reg | rdx | 0x0 | 1 |
| `0x1809febe0` | mem_reg | r13 | 0x0 | 1 |
| `0x180a887b0` | - | - | - | 1 |
| `0x180a88810` | reg_copy | - | - | 1 |
| `0x180ac0bb0` | mem_reg | rsp | 0x50 | 1 |
| `0x180ec714e` | mem_reg | rsp | 0x40 | 1 |
| `0x180eca550` | mem_reg | rsp | 0x70 | 1 |
| `0x180ecabd0` | mem_reg | rsp | 0x50 | 1 |
| `0x180ecb780` | mem_reg | rax | 0x0 | 1 |
| `0x180f0f160` | mem_reg | rbp | 0x-68 | 1 |
| `0x180f0f920` | mem_reg | rax | 0x0 | 1 |
| `0x180f1000f` | mem_reg | rbp | 0x-78 | 1 |
| `0x180fd8d80` | mem_reg | rsp | 0x60 | 1 |
| `0x180fd9230` | mem_reg | rbp | 0x-10 | 1 |
| `0x180fdce10` | mem_reg | rbp | 0x-10 | 1 |
| `0x180fde3d0` | mem_reg | rbp | 0x-40 | 1 |
| `0x180fdfc20` | mem_reg | rbp | 0x40 | 1 |
| `0x180fe10b0` | mem_reg | rbp | 0x8 | 1 |
| `0x180fe9580` | mem_reg | rdx | 0x0 | 1 |
| `0x1811458d5` | mem_reg | rsp | 0x60 | 1 |
| `0x181166e35` | - | - | - | 1 |
| `0x181285e84` | mem_reg | rdx | 0x0 | 1 |
| `0x1812c954b` | mem_reg | rbp | 0x-8 | 1 |
| `0x181461b45` | mem_reg | rcx | 0x0 | 1 |
| `0x1814633e0` | mem_reg | rsp | 0x48 | 1 |
| `0x181481364` | mem_reg | rsp | 0x38 | 1 |
| `0x181484bfa` | reg_copy | - | - | 1 |
| `0x1814bb370` | mem_reg | rbp | 0x-71 | 1 |
| `0x1814be300` | mem_reg | rsp | 0x58 | 1 |
| `0x1814c551a` | mem_reg | r15 | 0x0 | 1 |
| `0x18163ed49` | mem_reg | rbp | 0x-28 | 1 |

## 6. Summary counts

- sites total: **38**
- sites resolved to subject vtable: **38**
- unique subject vtables: **1**
- labeled subjects (exports linked): **1**
- fire methods pinned: **1**
- distinct subject-instance flavors (enclosing_fn, rcx-off): **36**
- most-registered event-type (export with most sites): `EOS_AntiCheatServer_AddNotifyClientActionRequired`

