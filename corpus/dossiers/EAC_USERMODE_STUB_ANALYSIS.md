# EAC user-mode stub — full static reverse

Byte-verified reverse of `C:\Windows\System32\eac_usermode_<13-digit-random>.dll`.

## Binary fingerprint (byte-verified)

| Attribute | Value |
|---|---|
| Example path | `C:\Windows\System32\eac_usermode_1038365159631.dll` |
| Historical copies on disk | 8 (all byte-identical) |
| SHA256 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| Size | 21,432 B |
| Timestamp | `2026-11-17 05:32:41 UTC` |
| ImageBase | `0x180000000` |
| EntryPoint | `0x180001b28` (DllMain) |
| Imports | 0 (static), all resolved runtime |
| Exports | 0 |
| Pdata functions | 29 |
| `.text` size | 6,712 B |
| Insn counts | 99 `call`, 39 `jmp` |
| Signer | EasyAntiCheat Oy via DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1 |

## Section layout

| Section | RVA | Size | Role |
|---|---|---|---|
| `.text` | `0x1000` | 7168 | 29 pdata-tracked funcs |
| `.rdata` | `0x3000` | 788 | UTF-16LE module names + 16-byte xmmword API-name prefixes |
| `.data` | `0x4000` | 184 | 8 ntdll fnptr globals + cleanup flags |
| `.pdata` | `0x5000` | 348 | 29 RUNTIME_FUNCTION entries |
| `.rsrc` | `0x6000` | 960 | Code-signing resource |

## What it does (decoded from static disasm)

The stub is an **inline-hook installer for the 8 Nt* virtual-memory APIs**. On `DLL_PROCESS_ATTACH` it:

1. Resolves `LoadLibraryW("ntdll.dll")` via its own `GetProcAddress`-like helper at `0x1800012c0`.
2. Resolves 8 ntdll exports via `0x180001953(hNtdll, name)` and caches them into globals in `.data`.
3. Walks `PEB_LDR_DATA.InMemoryOrderModuleList` via `gs:[0x30]→Peb→Ldr→+0x18→+0x30`.
4. For each loaded module, calls the per-module hook installer `0x180001e19(module, flag=1)` which rebuilds the 8 API name strings on its own stack and dispatches to `0x18000206d` (the actual hook-install primitive) with (module, install_flag, "ntdll.dll" (UTF-16LE), api_name, &hook_target_trampoline, original_fnptr).

On `DLL_PROCESS_DETACH`, DllMain checks 7 global flags, re-walks the module list with `flag=0`, and uninstalls all hooks via the same path.

## The 8 hooked APIs — byte-verified from .rdata

| Slot | fnptr global | Name string .rdata origin | API |
|---|---|---|---|
| 0 | `[rip+0x2428]` (from DllMain store) | `0x1800030c0` | `NtAllocateVirtualMemory` |
| 1 | `[rip+0x2413]` | `0x1800030e0` | `NtReadVirtualMemory` |
| 2 | `[rip+0x23fb]` | `0x180003100` | `NtWriteVirtualMemory` |
| 3 | `[rip+0x23e3]` | `0x180003060` | `NtProtectVirtualMemory` |
| 4 | `[rip+0x23ce]` | `0x180003120` | `NtQueryVirtualMemory` |
| 5 | `[rip+0x23b9]` | `0x180003140` | `NtFreeVirtualMemory` |
| 6 | `[rip+0x23a1]` | `0x180003160` | `NtFlushVirtualMemory` |
| 7 | `[rip+0x2389]` | `0x180003180` | `NtSetInformationVirtualMemory` |

Each `.rdata` xmmword holds 16 bytes of the API name; the tail is OR-ed in via `movabs rax, 0x79726f6d654d6c` ("lMemory\0") or `mov edx, 0x79726f` ("ory\0") into a trailing stack slot. Classic stack-built-string anti-static-analysis.

## The 8 local hook-target trampolines

`0x180001e19` loads each via `lea rax, [rip+OFFSET]`:

| Slot | rip+disp | resolved VA |
|---|---|---|
| 0 | `+0x1ba` from `0x180001f29` | `0x1800020e3` |
| 1 | `+0x2b9` from `0x180001f4e` | `0x180002207` |
| 2 | `+0x389` from `0x180001f76` | `0x1800022ff` |
| 3 | `+0x459` from `0x180001f9e` | `0x1800023f7` |
| 4 | `+0x548` from `0x180001fc6` | `0x18000250e` |
| 5 | `+0x5fc` from `0x180001fee` | `0x1800025ea` |
| 6 | `+0x6c3` from `0x180002016` | `0x1800026d9` |
| 7 | `+0x7b6` from `0x180002040` | `0x1800027f6` |

These line up 1:1 with 8 of the 29 pdata entries — each hook has its own dedicated stub in the binary.

## IPC to driver

`\\.\EasyAntiCheat_EOS` and `DeviceIoControl` are plaintext in the DLL (NOT stack-built). Suggests the hooks report back to the kernel driver when a monitored memory op fires with a suspicious caller RIP (e.g., caller not in a trusted EAC-signed module's VA range).

## Deployment

`eac_usermode_<random>.dll` sits in `System32`. Loading mechanism unconfirmed statically — possible candidates:
- Driver injects via `KeInsertQueueApc(KernelApc, UserApcPending)` into target process
- `AppInit_DLLs` is BLOCKED by the driver's own `CmRegisterCallbackEx` filter, so it can't be that.
- `SetWindowsHookEx` into target process is plausible.
- The `<random>` filename suggests the driver generates it at runtime (rename-on-load pattern).

Per the project handoff, the stub is injected into `lsass.exe`; it likely also injects into the Fortnite game/launcher processes (needs dynamic confirmation).

## Trampoline internals — byte-verified disasm (NtAllocateVirtualMemory `0x1800020e3`)

All 8 trampolines follow the same shape (confirmed on slots 0 and 1; shape is uniform):

```
push r15/r14/r13/r12/rsi/rdi/rbp/rbx       ; save callee-saved
sub  rsp, 0x58                             ; shadow + record space
mov  <callee_regs>, <argN>                 ; preserve all 4+ args
lock inc dword ptr [rip + X]               ; in-flight counter (per-API)
mov  al, byte ptr [rip + Y]                ; per-API bypass flag
; validate args
test rcx, rcx / je .fallthrough
test al,  1   / jne .fallthrough           ; bypass bit set → skip report
; resolve caller context
mov  rcx, <ProcessHandle>
call 0x180001659                           ; handle→pid / caller-rip resolver
test <arg_regs>, <arg_regs>
je   .fallthrough (any NULL → skip)
; build 0x28-byte event record
lea  r12, [rsp+0x30]
xor  edx, edx
mov  r8d, 0x28
call 0x180001000                           ; memset(record, 0, 0x28)
; populate record: event_type=1, resolved_pid, arg0/1/2/3 copies
mov  dword ptr [r12+0x00], 1
mov  dword ptr [r12+0x04], r15d            ; from resolver
mov  qword ptr [r12+0x08], *rdi            ; BaseAddress
mov  qword ptr [r12+0x10], rbx             ; ZeroBits / RegionSize
mov  qword ptr [r12+0x18], *rsi            ; RegionSize / Protect
mov  dword ptr [r12+0x20], r13d            ; AllocationType / Protect
mov  dword ptr [r12+0x24], flags
mov  rcx, r12
mov  edx, 0x28
call 0x180002902                           ; EVENT SUBMIT -> driver via IOCTL
test al, al
je   .no_override
; DRIVER RETURNED AN OVERRIDE
mov  rax, qword ptr [rsp+0x38]             ; synthesized BaseAddr return
mov  qword ptr [rdi], rax                  ; write into caller's out-param
mov  rax, qword ptr [rsp+0x48]             ; synthesized RegionSize return
mov  qword ptr [rsi], rax
lock dec dword ptr [rip + X]
jmp  .return_success
.no_override:
mov  ebp, r15d                             ; store NTSTATUS from report
.fallthrough:
lock dec dword ptr [rip + X]
mov  [rsp+0x28], ebp                       ; stacked arg #7 for real call
mov  [rsp+0x20], r13d                      ; stacked arg #6 for real call
mov  rcx, <orig arg1>
mov  rdx, <orig arg2>
mov  r8,  <orig arg3>
mov  r9,  <orig arg4>
call qword ptr [rip + 0x1e7e]              ; → cached ntdll fnptr (real Nt* API)
mov  ebp, eax                              ; capture real NTSTATUS
.return_success:
mov  eax, ebp
add  rsp, 0x58
pop  rbx/rbp/rdi/rsi/r12/r13/r14/r15
ret
```

**Semantic:** the trampoline is a **log-and-arbitrate hook**, not a pure logger.

1. Builds a 40-byte event record `{type=1, pid, arg0, arg1, arg2, arg3, flags}`.
2. Submits to `0x180002902`, which hands the record to the driver via `DeviceIoControl(\\.\EasyAntiCheat_EOS, ...)`.
3. If driver returns `al != 0` → the driver has supplied override return values at `[rsp+0x38]` and `[rsp+0x48]`. The trampoline **synthesizes the call's return** — the real ntdll syscall is *never executed*.
4. If driver returns `al == 0` → trampoline **forwards** to the real cached ntdll function pointer stored at `[rip+0x1e7e]` (etc.).

This gives the kernel driver full policy control over every user-mode `NtRead/Write/Alloc/Protect/Query/Free/Flush/SetInformationVirtualMemory` call in the hooked process: observe, allow, deny with faked success, or deny with explicit NTSTATUS.

## Dynamic rotation on disk

Observed live during analysis (2026-12-05):
- `C:\Windows\System32\eac_usermode_<13-random-digits>.dll` filenames rotate across sessions/processes while the binary content stays byte-identical (SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` held across `_1038365159631`, `_167843594496242`, `_485212454814`, `_358545614811`, `_458736112379`, `_2969293106727`, `_487617582429`, `_5382141413745`).
- Between back-to-back directory listings, one filename vanished and a new one appeared → the rotation happens **mid-session** at a frequency on the order of minutes.
- Mechanism (hypothesis): the driver writes a fresh-named copy per-protected-process and deletes stale copies after unload; the random digits are the entropy anchor. Needs sysmon/file-create ETW trace to confirm.

## Scripts producing this analysis

Stored in session scratchpad (not in repo):
- `decode_eac_usermode_full.py` — initial imm64 scan over `.text`
- `dump_eac_stub_dllmain.py` — full per-insn disasm of DllMain + per-module hook dispatcher
- `extract_stub_rdata_apis.py` — concat `.rdata` xmm payload with movabs tails → full API names
- `disasm_8_trampolines.py` — disasm of 8 hook-target trampolines → arbitrate-and-forward pattern

## What's NOT yet traced (ETA back of envelope)

| Question | Blocker | Approach |
|---|---|---|
| Event record format at `0x180002902` | static disasm needed | ~30 min — follow call, reverse the IPC/IOCTL wrapper |
| Which processes the stub loads into | needs sysmon or ETW trace | ~45 min — run game with image-load ETW on, grep for stub name |
| Exact rotation trigger (unload? time?) | needs file-create ETW + driver dynamic trace | ~1 hr — ETW + livekd of driver's file write path |
| Caller-RIP whitelist at `0x180001659` | static — disasm that helper | ~20 min — reverse the resolver |
| Does driver actually use the override path? | needs cheat PoC that triggers detect + livekd to see override response | ~2 hrs — write a benign mem-read test target, snapshot override response |
