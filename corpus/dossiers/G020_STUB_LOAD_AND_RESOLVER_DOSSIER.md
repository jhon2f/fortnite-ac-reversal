# G020 — `eac_usermode_*.dll` load mechanism + resolver `0x180001659` (dossier)

**Status:** gap requires dynamic capture to close. Static ground-truth is recorded
here; the runnable capture kit lives at
`C:\Users\user\Downloads\eac\dynamic_capture\`.

## 1. What the gap is

Two linked questions:

1. **How does `eac_usermode_*.dll` get mapped into protected processes?**
   The loader channel — `LdrLoadDll` via `AppInit`-style registration,
   driver-side `MmMapViewOfSection` manual map from kernel, user-mode
   section rendezvous via the driver's `\Device\EasyAntiCheat_EOS` IOCTL
   — is not visible statically because the driver side is VMProtect-
   virtualised and the user-mode EP is tiny.
2. **Which caller return-address RIP ranges does the stub treat as
   trusted?** The eight ntdll hook trampolines log, allow, or spoof-success
   based on caller identity; that identity is derived from a
   `GetProcessId(handle)` call via the resolver at `0x180001659` plus the
   caller's return-address module context. The per-caller decision table
   lives only in behaviour, not in a plaintext whitelist.

## 2. Static ground-truth collected today (byte-verified)

### 2.1 Stub binary (`C:\Windows\System32\eac_usermode_*.dll`)

| Fact | Value |
|---|---|
| Live copies in System32 | `eac_usermode_{167843594496242,2969293106727,359545614811,458736112379,485212454814}.dll` |
| SHA256 (every copy, byte-identical) | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| File size | 21,432 bytes |
| ImageBase | `0x180000000` |
| EP (DllMain) | `0x180001b28` |
| Sections | `.text 0x1000/0x1a38`, `.rdata 0x3000/0x314`, `.data 0x4000/0xb8`, `.pdata 0x5000/0x15c`, `.rsrc 0x6000/0x3c0` |

### 2.2 `0x180001659` — the resolver (full disassembly, file off `0xa59`)

```
0x180001659: push     rsi
0x18000165a: sub      rsp, 0x50
0x18000165e: mov      rsi, rcx                       ; save handle arg
0x180001661: mov      rax, qword ptr [rip + 0x29d0]  ; cached GetProcessId fnptr
0x180001668: test     rax, rax
0x18000166b: jne      0x1800016d6                    ; cached -> call tail
0x18000166d: movabs   rax, 0x6449737365636f          ; "ocessId\0"
0x180001677: mov      qword ptr [rsp + 0x25], rax
0x18000167c: movabs   rax, 0x65636f7250746547        ; "GetProce"
0x180001686: mov      qword ptr [rsp + 0x20], rax    ; rsp+0x20 = "GetProcessId\0"
0x18000168b: mov      rcx, qword ptr [rip + 0x29c6]  ; cached ntdll handle
0x180001692: test     rcx, rcx
0x180001695: jne      0x1800016c0
0x180001697..1800016b1: build L"ntdll.dll" + call 0x1800018c4  (LoadLibraryW)
0x1800016b6: mov      rcx, rax
0x1800016b9: mov      qword ptr [rip + 0x2998], rax  ; cache ntdll handle
0x1800016c0: lea      rdx, [rsp + 0x20]              ; name="GetProcessId"
0x1800016c5: call     0x180001953                    ; GetProcAddress
0x1800016ca: mov      qword ptr [rip + 0x2967], rax
0x1800016d1: test     rax, rax
0x1800016d4: je       0x1800016e2
0x1800016d6: mov      rcx, rsi                       ; arg0 = handle
0x1800016d9: call     rax                            ; GetProcessId(handle)
0x1800016e1: ret
```

**Byte-verified conclusion:** `0x180001659` is a lazy `ntdll!GetProcessId`
thunk. `rcx` in = process handle; `eax` out = process id (DWORD).

The "whitelist" semantic the gap description attributes to this address
is **not inside this function**. It is an upstream behaviour of the eight
hook trampolines that compute trust from `(returnedPid, callerReturnAddress
module)`. The resolver is the PID-side of that decision; the module side
comes from the caller return address — which only exists at runtime.

### 2.3 Eight hook trampoline entrypoints (byte-verified today)

Derived by scanning the per-module hooker at `0x180001e19` for its eight
`lea rax, [rip+disp32]` encodings. Targets, in resolution order:

| Slot | API | Trampoline VA | First bytes |
|---|---|---|---|
| 0 | `NtAllocateVirtualMemory` | `0x1800020e3` | `push r15; push r14; push r13; push r12; push rsi` |
| 1 | `NtReadVirtualMemory` | `0x180002207` | `push r15; push r14; push r13; push r12; push rsi` |
| 2 | `NtWriteVirtualMemory` | `0x1800022ff` | `push r15; push r14; push r13; push r12; push rsi` |
| 3 | `NtProtectVirtualMemory` | `0x1800023f7` | `push r15; push r14; push r13; push r12; push rsi` |
| 4 | `NtQueryVirtualMemory` | `0x18000250e` | `push r15; push r14; push r12; push rsi; push rdi` |
| 5 | `NtFreeVirtualMemory` | `0x1800025ea` | `push r15; push r14; push r12; push rsi; push rdi` |
| 6 | `NtFlushVirtualMemory` | `0x1800026d9` | `push r15; push r14; push r13; push r12; push rsi` |
| 7 | `NtSetInformationVirtualMemory` | `0x1800027f6` | `push r15; push r14; push r13; push r12; push rsi` |

The extraction is reproducible via
`dynamic_capture\G020_hook_resolver_frida.py::enumerate_trampoline_rvas`,
which disassembles the hooker body on the fly so it tolerates future stub
rebuilds. Today's run against three different System32 copies produced the
identical 8-RVA set, confirming the stub has not rotated content — only
filenames rotate.

### 2.4 What is NOT byte-verifiable statically

- **Caller-RIP trust classification.** The trampolines have RIP-relative
  indirect calls into the dispatcher at `0x180002902`; the arbitration
  (allow / deny with STATUS_SUCCESS spoof / deny with explicit NTSTATUS)
  happens inside the dispatcher's `DeviceIoControl` round-trip to the
  driver. The driver is VMProtect-virtualised; its decision table is not
  recoverable from the kernel image.
- **The load channel.** DllMain itself has no self-load; the dll is loaded
  *into* a process by someone else. Candidates: AppInit_DLLs (filtered by
  the driver's own `CmRegisterCallback` — see `DETECTION_injection_prevention.md`
  §2.5 — but EAC can whitelist its own entry), SetWindowsHookEx bootstrap,
  `MmMapViewOfSection` from the kernel driver, `KeInsertQueueApc` user-APC
  loader. ETW image-load events at kernel level will fire in every one of
  these paths, which is why the capture script subscribes to
  `Microsoft-Windows-Kernel-Process` rather than attempting a user-mode
  loader hook.

## 3. Dynamic-capture recipe (runnable)

Full documentation in `dynamic_capture\G020_README.md`. One-line summary:

```cmd
cd C:\Users\user\Downloads\eac\dynamic_capture
G020_run_all.bat
```

Admin shell required. Pieces:

- `G020_capture_image_load_etw.ps1` — ETW session on
  `Microsoft-Windows-Kernel-Process` (`{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}`),
  keyword `0x50`, filtered to `eac_usermode_[0-9]+\.dll`.
- `G020_find_stub_processes.ps1` — current stub hosts snapshot.
- `G020_hook_resolver_frida.{py,js}` — Frida hook on the resolver plus
  all eight trampolines, outputs JSONL.
- `G020_parse_resolver_hits.py` — reduces JSONL to caller-histogram,
  per-API NTSTATUS table, and the (api, caller, status) cross-matrix.

## 4. Verification trail

| Claim | Verification |
|---|---|
| Stub SHA256 | `Get-FileHash C:\Windows\System32\eac_usermode_485212454814.dll -Algorithm SHA256` returns `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `0x180001659` disasm | `pefile` + `capstone` against System32 stub copy, file offset `0xa59` |
| Trampoline RVAs | Hooker-body `lea rax,[rip+disp32]` scan — repeatable via `enumerate_trampoline_rvas`, 3/3 stub copies produced identical set |
| Trampoline prologues | capstone on each VA, all 8 land on `push r15` |
| Tool versions on the box | `frida 17.26.4`, `capstone 5.0.6`, `pefile 2024.8.26` |

## 5. Assumptions marked explicitly

- `// ASSUME:` ETW event IDs 5 and 10 both deliver image-load records for
  this provider on the running SKU. Confirm from the raw XML after the
  first run; the CSV filter accepts both without preferring one.
- `// ASSUME:` the per-module hooker at `0x180001e19` emits exactly 8
  `lea rax,[rip+disp32]` encodings for the 8 trampolines in the first
  `0x400` bytes of its body. Verified on three stub copies today; if a
  future rebuild inlines a ninth trampoline or shrinks the hooker, the
  scanner caps at 8 and will warn.
- `// ASSUME:` the Frida `attach` path is viable for the launcher-chain
  helper EXEs before EAC flips them to protected. For the final shipping
  EXE, `--spawn` is the only reliable path; this is documented in the
  README's "Protected-process reality" section.
