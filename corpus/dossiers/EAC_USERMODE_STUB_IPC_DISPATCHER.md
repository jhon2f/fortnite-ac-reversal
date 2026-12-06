# EAC usermode stub — IPC dispatcher at VA `0x180002902` (Gap G010)

Byte-verified static reverse of `submit_event_to_driver(record_ptr, record_size)` inside
`C:\Windows\System32\eac_usermode_<rotating>.dll`. This function is the single IOCTL
chokepoint through which all 8 NtVirtualMemory trampolines (slots 0..7 at
`0x1800020e3`, `0x180002207`, `0x1800022ff`, `0x1800023f7`, `0x18000250e`,
`0x1800025ea`, `0x1800026d9`, `0x1800027f6`) report memory events to the kernel driver.

## Binary analyzed

| Attribute | Value |
|---|---|
| Sampled file | `C:\Windows\System32\eac_usermode_167843594496242.dll` |
| Size | 21,432 B |
| SHA256 content-class | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` (per prior analysis, rotating filenames share this hash) |
| ImageBase | `0x180000000` |
| Target VA | `0x180002902` |
| `.pdata` RUNTIME_FUNCTION | `BeginAddress=0x2902` `EndAddress=0x2a38` `UnwindInfoAddress=0x3300` |
| Function size | 310 bytes (`0x180002902..0x180002a38`) |

## Callers

All 8 trampolines reach this function via the identical sequence (byte-pattern-verified
in the prior EAC_USERMODE_STUB_ANALYSIS.md trampoline disasm):

```
lea  r12, [rsp+0x30]                 ; r12 = &record (0x28 bytes on the trampoline stack)
...                                   ; populate record fields
mov  rcx, r12                         ; rcx = record_ptr          (arg1)
mov  edx, 0x28                        ; rdx = record_size = 40    (arg2)
call 0x180002902                      ; submit_event_to_driver()
test al, al
je   .no_override                     ; AL=0 → trampoline forwards to real NT API
; AL=1 → trampoline synthesizes return from overwritten record fields
```

Return value is a single byte in `AL`:
`AL = (DeviceIoControl_succeeded) AND (bytes_returned == 0x28)`.

## Full disassembly (310 B, byte-verified)

```
0x180002902:  41 57                      push   r15
0x180002904:  41 56                      push   r14
0x180002906:  56                         push   rsi
0x180002907:  57                         push   rdi
0x180002908:  55                         push   rbp
0x180002909:  53                         push   rbx
0x18000290a:  48 81 EC A8 00 00 00       sub    rsp, 0xA8
0x180002911:  89 D3                      mov    ebx, edx            ; ebx  := record_size (0x28)
0x180002913:  49 89 CE                   mov    r14, rcx            ; r14  := record_ptr

; ---- stack-build UTF-16LE L"\\\\.\\EasyAntiCheat_EOS" at [rsp+0x70..0x9C] ----
0x180002916:  0F 10 05 9F 08 00 00       movups xmm0, xmmword ptr [rip+0x89F]  ; .rdata 0x1800031BC
0x18000291d:  48 8D 4C 24 70             lea    rcx,  [rsp+0x70]
0x180002922:  0F 11 41 1C                movups xmmword ptr [rcx+0x1C], xmm0   ; -> [rsp+0x8C]
0x180002926:  0F 28 05 83 08 00 00       movaps xmm0, xmmword ptr [rip+0x883]  ; .rdata 0x1800031B0
0x18000292d:  0F 29 41 10                movaps xmmword ptr [rcx+0x10], xmm0   ; -> [rsp+0x80]
0x180002931:  0F 28 05 68 08 00 00       movaps xmm0, xmmword ptr [rip+0x868]  ; .rdata 0x1800031A0
0x180002938:  0F 29 01                   movaps xmmword ptr [rcx],      xmm0   ; -> [rsp+0x70]

; ---- CreateFileW stack arguments ----
0x18000293b:  48 C7 44 24 30 00 00 00 00 mov    qword ptr [rsp+0x30], 0        ; hTemplateFile  = NULL
0x180002944:  C7 44 24 28 00 00 00 00    mov    dword ptr [rsp+0x28], 0        ; dwFlagsAndAttr = 0
0x18000294c:  C7 44 24 20 03 00 00 00    mov    dword ptr [rsp+0x20], 3        ; dwCreationDisp = OPEN_EXISTING
0x180002954:  31 F6                      xor    esi, esi                       ; esi = 0 (saved copy of sil)
0x180002956:  BA 00 00 00 C0             mov    edx, 0xC0000000                ; dwDesiredAccess = GENERIC_READ|GENERIC_WRITE
0x18000295b:  41 B8 03 00 00 00          mov    r8d, 3                         ; dwShareMode    = FILE_SHARE_READ|WRITE
0x180002961:  45 31 C9                   xor    r9d, r9d                       ; lpSecurityAttributes = NULL
                                                                                ; rcx = [rsp+0x70] from above = lpFileName
0x180002964:  E8 61 EB FF FF             call   0x1800014CA                    ; CreateFileW_lazy_resolver()
0x180002969:  48 83 F8 FF                cmp    rax, -1                        ; INVALID_HANDLE_VALUE?
0x18000296d:  0F 84 B3 00 00 00          je     0x180002A26                    ; → return AL=0 (sil still 0)
0x180002973:  48 89 C7                   mov    rdi, rax                       ; rdi := hDriver (surviving register)

; ---- DeviceIoControl stack arguments (output buffer == input buffer) ----
0x180002976:  4C 8D 7C 24 44             lea    r15, [rsp+0x44]                ; r15 := &lpBytesReturned slot
0x18000297b:  41 C7 07 00 00 00 00       mov    dword ptr [r15], 0             ; *lpBytesReturned = 0
0x180002982:  4C 89 7C 24 30             mov    qword ptr [rsp+0x30], r15      ; arg7: lpBytesReturned
0x180002987:  89 5C 24 28                mov    dword ptr [rsp+0x28], ebx      ; arg6: nOutBufferSize = 0x28
0x18000298b:  4C 89 74 24 20             mov    qword ptr [rsp+0x20], r14      ; arg5: lpOutBuffer  = record_ptr  ← SAME AS INPUT
0x180002990:  48 C7 44 24 38 00 00 00 00 mov    qword ptr [rsp+0x38], 0        ; arg8: lpOverlapped = NULL
0x180002999:  48 89 C1                   mov    rcx, rax                       ; arg1: hDevice     = hDriver
0x18000299c:  BA 43 E0 22 00             mov    edx, 0x22E043                  ; arg2: dwIoControlCode = 0x22E043
0x1800029a1:  4D 89 F0                   mov    r8,  r14                       ; arg3: lpInBuffer  = record_ptr
0x1800029a4:  41 89 D9                   mov    r9d, ebx                       ; arg4: nInBufferSize = 0x28
0x1800029a7:  E8 E6 EB FF FF             call   0x180001592                    ; DeviceIoControl_lazy_resolver()

; ---- compute "override valid" flag ----
0x1800029ac:  85 C0                      test   eax, eax                       ; BOOL return from DeviceIoControl
0x1800029ae:  40 0F 95 C6                setne  sil                            ; sil = (DIOC succeeded)
0x1800029b2:  41 39 1F                   cmp    dword ptr [r15], ebx           ; cmp lpBytesReturned, 0x28
0x1800029b5:  40 0F 94 C5                sete   bpl                            ; bpl = (bytes_returned == 0x28)

; ---- resolve NtClose once, then QueueUserWorkItem(NtClose, hDriver, 0) ----
0x1800029b9:  48 8B 0D F0 16 00 00       mov    rcx, qword ptr [rip+0x16F0]    ; .data 0x1800040B0 — cached NtClose fnptr
0x1800029c0:  48 85 C9                   test   rcx, rcx
0x1800029c3:  75 47                      jne    0x180002A0C                    ; if cached, go call it via QUWI

                                                                                ; stack-build L"ntdll.dll" at [rsp+0x50..0x63]
0x1800029c5:  0F 28 05 34 06 00 00       movaps xmm0, xmmword ptr [rip+0x634]  ; .rdata 0x180003000 = L"ntdll.dl"
0x1800029cc:  48 8D 4C 24 50             lea    rcx, [rsp+0x50]
0x1800029d1:  0F 29 01                   movaps xmmword ptr [rcx], xmm0
0x1800029d4:  C7 41 10 6C 00 00 00       mov    dword ptr [rcx+0x10], 0x6C     ; wchar 'l' + wchar '\0' at [rsp+0x60]
                                                                                ; stack-build "NtClose\0" at [rsp+0x48..0x4F]
0x1800029db:  48 B8 4E 74 43 6C 6F 73 65 00
                                           movabs rax, 0x0065736F6C43744E       ; "NtClose\0"
0x1800029e5:  48 8D 5C 24 48             lea    rbx, [rsp+0x48]
0x1800029ea:  48 89 03                   mov    qword ptr [rbx], rax

0x1800029ed:  E8 D2 EE FF FF             call   0x1800018C4                    ; FindModuleByNameWide(L"ntdll.dll") via PEB.Ldr walk
0x1800029f2:  48 89 C1                   mov    rcx, rax                       ; rcx = hNtdll
0x1800029f5:  48 89 DA                   mov    rdx, rbx                       ; rdx = &"NtClose"
0x1800029f8:  E8 56 EF FF FF             call   0x180001953                    ; FindExportByName(hNtdll, "NtClose")
0x1800029fd:  48 89 05 AC 16 00 00       mov    qword ptr [rip+0x16AC], rax    ; cache -> .data 0x1800040B0
0x180002a04:  48 85 C0                   test   rax, rax
0x180002a07:  74 12                      je     0x180002A1B                    ; NtClose unresolved → fallback CloseHandle(hDriver)
0x180002a09:  48 89 C1                   mov    rcx, rax                       ; rcx = NtClose fnptr (work-item routine)

0x180002a0c:  48 89 FA                   mov    rdx, rdi                       ; rdx = Context = hDriver
0x180002a0f:  45 31 C0                   xor    r8d, r8d                       ; r8d = Flags = 0 (WT_EXECUTEDEFAULT)
0x180002a12:  E8 1B EE FF FF             call   0x180001832                    ; QueueUserWorkItem_lazy_resolver(NtClose, hDriver, 0)
0x180002a17:  85 C0                      test   eax, eax
0x180002a19:  75 08                      jne    0x180002A23                    ; QUWI succeeded → done with handle

                                                                                ; fallback path: synchronous CloseHandle(hDriver)
0x180002a1b:  48 89 F9                   mov    rcx, rdi                       ; rcx = hDriver
0x180002a1e:  E8 21 EA FF FF             call   0x180001444                    ; CloseHandle_lazy_resolver(hDriver)

0x180002a23:  40 20 EE                   and    sil, bpl                       ; final = DIOC_ok & (bytes_returned == 0x28)
0x180002a26:  89 F0                      mov    eax, esi                       ; return AL
0x180002a28:  48 81 C4 A8 00 00 00       add    rsp, 0xA8
0x180002a2f:  5B                         pop    rbx
0x180002a30:  5D                         pop    rbp
0x180002a31:  5F                         pop    rdi
0x180002a32:  5E                         pop    rsi
0x180002a33:  41 5E                      pop    r14
0x180002a35:  41 5F                      pop    r15
0x180002a37:  C3                         ret
```

## .rdata chunks decoded (byte-verified)

### Device path (three overlapping xmmword chunks)

| VA | File off | Bytes (16) | UTF-16LE |
|---|---|---|---|
| `0x1800031A0` | `0x21A0` | `5C 00 5C 00 2E 00 5C 00 45 00 61 00 73 00 79 00` | `\\.\Easy` |
| `0x1800031B0` | `0x21B0` | `41 00 6E 00 74 00 69 00 43 00 68 00 65 00 61 00` | `AntiChea` |
| `0x1800031BC` | `0x21BC` | `65 00 61 00 74 00 5F 00 45 00 4F 00 53 00 00 00` | `eat_EOS\0` |

Reassembled on stack: **`L"\\\\.\\EasyAntiCheat_EOS"`** (21 wchars + NUL = 44 B at `[rsp+0x70..0x9B]`).

### Module name for NtClose resolve

| Source | Bytes | Meaning |
|---|---|---|
| `movaps xmm0, [rip+0x634]` → `.rdata 0x180003000` (`0x2000`) | `6E 00 74 00 64 00 6C 00 6C 00 2E 00 64 00 6C 00` | `L"ntdll.dl"` |
| `mov dword [rcx+0x10], 0x6C` | `6C 00 00 00` | wide `l` + wide `\0` |
| Combined at `[rsp+0x50..0x63]` | — | **`L"ntdll.dll"`** |

### API name for export lookup

| Source | Bytes | ASCII |
|---|---|---|
| `movabs rax, 0x0065736F6C43744E` → `[rsp+0x48]` | `4E 74 43 6C 6F 73 65 00` | **`"NtClose"`** |

### DeviceIoControl name (inside callee `0x180001592`)

| VA | File off | Bytes | ASCII |
|---|---|---|---|
| `0x180003050` | `0x2050` | `44 65 76 69 63 65 49 6F 43 6F 6E 74 72 6F 6C 00` | **`"DeviceIoControl"`** |

### QueueUserWorkItem name (inside callee `0x180001832`)

| Source | Bytes | ASCII |
|---|---|---|
| `movaps xmm0, [rip+0x182B]` → `.rdata 0x180003080` (`0x2080`) | `51 75 65 75 65 55 73 65 72 57 6F 72 6B 49 74 65` | `"QueueUserWorkIte"` |
| `mov word [rsp+0x30], 0x6D` | `6D 00` | `"m\0"` |
| Combined | — | **`"QueueUserWorkItem"`** |

Module for QUWI resolve = `L"kernel32.dll"` (two overlapping chunks at `.rdata 0x1800030A0` + `0x1800030AA`, byte-verified).

## Driver handle lifecycle (by design, NOT cached)

Every call to `0x180002902`:

1. `CreateFileW(L"\\\\.\\EasyAntiCheat_EOS", GENERIC_READ|GENERIC_WRITE, FILE_SHARE_READ|FILE_SHARE_WRITE, NULL, OPEN_EXISTING, 0, NULL)` opens a fresh handle.
2. `DeviceIoControl(hDriver, 0x22E043, record, 0x28, record, 0x28, &bytes_returned, NULL)` performs the single IOCTL round-trip.
3. Handle is released **asynchronously** via `QueueUserWorkItem(NtClose_fnptr, hDriver, 0)` — the NT thread-pool worker runs `NtClose(hDriver)` off the caller's stack.
4. Synchronous `CloseHandle(hDriver)` is used only as a fallback when `NtClose` cannot be resolved (effectively never on a healthy ntdll).

Design implication: a scanner that enumerates open handles on hooked processes cannot rely on finding a long-lived handle to `EasyAntiCheat_EOS` — the handle exists only for the duration of one IOCTL submission (microseconds), and close is deferred to a thread-pool worker so the hook returns before the handle disappears. Also means the driver cannot rely on an RAII close in the UM process for lifetime tracking; it must handle close-after-use per-IOCTL.

## IOCTL code `0x22E043` — correlation with the 15 known driver IOCTLs

### CTL_CODE decode (arithmetic, no byte references)

| Field | Value | Meaning |
|---|---|---|
| DeviceType | `0x0022` | `FILE_DEVICE_UNKNOWN` |
| Access | `3` | `FILE_READ_ACCESS \| FILE_WRITE_ACCESS` |
| Function | `0x810` | — |
| Method | `3` | `METHOD_NEITHER` |

### Match in `DETECTION_ioctl_semantics.md`

`0x22E043` is **IOCTL #7 of 15** (verified against the enumerated set in §1 of
`DETECTION_ioctl_semantics.md`). In §3 of that file it is flagged as **inline** /
**no distinct dispatch target** — "constant-reply path handled directly in the
IRP_MJ_DEVICE_CONTROL dispatcher body without a callee." The driver-side analysis
could not recover a dedicated handler because the handler is inside VMProtect-ed
code reached through a VM re-entry label, not via a conventional pdata function.

### What this IPC dispatcher's byte evidence adds to §4.7

The driver side was marked "constant-reply / ping path" based on absence of a
distinct handler. From the user side we now know the actual semantic contract:

- Input buffer = output buffer (same `record` pointer passed to `lpInBuffer` and `lpOutBuffer`), both sized `0x28` bytes.
- `METHOD_NEITHER` means the driver receives raw user pointers directly (no probe/copy by the IO manager) — consistent with the driver mutating the record in-place.
- Successful "override" response requires `bytes_returned == 0x28`, i.e. the handler zeroes/writes the entire 40-byte record on return.
- The non-zero return path from `DeviceIoControl` + full-record reply flips the trampoline to **synthesize** the NtVirtualMemory call's return (BaseAddress at record+0x8, RegionSize at record+0x18) — the real ntdll syscall is never executed.

The IOCTL is therefore NOT a ping — it is the **arbitrate-and-override channel for
all 8 hooked NtVirtualMemory operations**. The driver's handler returns a decision
AND optionally writes synthetic output parameters into the shared 40-byte record.

## Input/Output buffer layout (0x28 bytes, shared in/out)

Fields in the record (re-stated from EAC_USERMODE_STUB_ANALYSIS.md and re-verified
against the trampoline disasm — populated by trampoline before the call, optionally
rewritten by the driver on return):

| Offset | Size | Field (set by caller) | Field (on override return) |
|---|---|---|---|
| `+0x00` | dword | `event_type` = `1` | — |
| `+0x04` | dword | `pid` (resolved from caller RIP via `0x180001659`) | — |
| `+0x08` | qword | NT-API arg0 (e.g. `*BaseAddress`) | **synthesized `*BaseAddress` return value** |
| `+0x10` | qword | NT-API arg1 (e.g. `ZeroBits` / `RegionSize`) | — |
| `+0x18` | qword | NT-API arg2 (e.g. `*RegionSize` / `NewProtect`) | **synthesized `*RegionSize` return value** |
| `+0x20` | dword | NT-API arg3 (e.g. `AllocationType` / `Protect`) | — |
| `+0x24` | dword | `flags` (per-API context) | — |

Width: `0x28` = 40 bytes = 5 × qword. Driver must write all 40 bytes on reply to
satisfy the `bytes_returned == 0x28` check on the UM side — a short write silently
degrades to "pass-through" (trampoline forwards to real ntdll with original args).

## DeviceIoControl call signature (observed)

```c
BOOL DeviceIoControl(
    hDevice            = hDriver,                           // fresh CreateFileW handle
    dwIoControlCode    = 0x22E043,
    lpInBuffer         = record_ptr,                        // UM allocation on trampoline stack
    nInBufferSize      = 0x28,
    lpOutBuffer        = record_ptr,                        // ALIASED with lpInBuffer
    nOutBufferSize     = 0x28,
    lpBytesReturned    = &stack_u32_slot,                   // &[rsp+0x44] in this frame
    lpOverlapped       = NULL                               // synchronous
);
```

`METHOD_NEITHER` × same-pointer aliasing means the driver sees one buffer and may
`memcpy` outputs over inputs byte-for-byte without IRP MDL fiddling.

## ntdll and kernel32 APIs resolved (dynamic, all lazy-cached)

Every API used by this dispatcher path is resolved on first use via custom
helpers (byte-verified from callee prologues):

| API | Module | Lazy-cache slot (.data VA) | Resolver callee |
|---|---|---|---|
| `CreateFileW` | kernel32.dll | `0x180004028` | `0x1800014CA` |
| `DeviceIoControl` | kernel32.dll | `0x180004030` | `0x180001592` |
| `QueueUserWorkItem` | kernel32.dll | `0x180004050` | `0x180001832` |
| `CloseHandle` | kernel32.dll | `0x180004020` | `0x180001444` |
| `NtClose` | ntdll.dll | `0x1800040B0` | *inline in* `0x180002902` |
| `FindModuleByNameWide` (via PEB.Ldr `InLoadOrderModuleList`) | — | — | `0x1800018C4` |
| `FindExportByName` (GetProcAddress-equivalent) | — | — | `0x180001953` |

Observed pattern in each "lazy resolver" callee:
1. Load cached fnptr from a `.data` slot.
2. If NULL: stack-build the module name (UTF-16LE) and the API name (ASCII) from `.rdata` xmmword chunks + `movabs` tail bytes.
3. Call `0x1800018C4` to resolve the module base (PEB.Ldr walk).
4. Call `0x180001953` to resolve the export (hashed name lookup over the EAT).
5. Store back into the `.data` cache slot.
6. Jump to the common "call cached fnptr" tail.

The eight NtVirtualMemory ntdll-fnptr globals used by the trampolines themselves
(`[rip+0x1E7E]`, `[rip+0x23A1]`, etc. — byte-verified in EAC_USERMODE_STUB_ANALYSIS.md)
live in the same `.data` region, between offsets `0x4080..0x40B0`.

## Why driver-side couldn't find a handler at `0x22E043`

The absence of a byte-hit for `0x22E043` anywhere in `EasyAntiCheat_EOS.sys` (verified
in `DETECTION_ioctl_semantics.md` §5) and the absence of a `.pdata` handler at the
expected RVA both confirm the dispatch is reconstructed arithmetically inside the
VMProtect-ed IRP_MJ_DEVICE_CONTROL dispatcher. From the UM side, the dispatcher is
unambiguous — the IOCTL code literal `0xBA 43 E0 22 00` is in the clear at file
offset `0x210D` of the DLL (verified: `data.count(struct.pack('<I', 0x22E043)) == 1`
inside the function body, zero everywhere else in the DLL).

## Verification artifacts

Scripts in session scratchpad:

- `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\disasm_stub_ipc_dispatcher.py` — locates `.pdata` extent, disassembles the 310-byte function, enumerates direct calls, indirect calls, `[rip+disp]` reads, large immediates.
- `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\disasm_stub_ipc_dispatcher_rdata.py` — decodes the `.rdata` chunks, reassembles the stack-built strings, prints the CTL_CODE breakdown, and resolves lazy-cache `.data` slot addresses for each API.

Both scripts run against any current `C:\Windows\System32\eac_usermode_*.dll`
(content is byte-identical across rotating filenames per the prior analysis).

## Summary — Gap G010 closed

| Question | Answer |
|---|---|
| How is `\\.\EasyAntiCheat_EOS` opened? | `CreateFileW` (kernel32, lazily resolved). Path stack-built from 3 overlapping `.rdata` xmmword chunks. No path obfuscation. |
| Is the handle cached? | **No.** Opened per-IOCTL, closed per-IOCTL. |
| How is the handle closed? | **Asynchronously** via `QueueUserWorkItem(NtClose, hDriver, 0)`. Falls back to synchronous `CloseHandle(hDriver)` only if `NtClose` fails to resolve. |
| IOCTL code? | **`0x22E043`** — `FILE_DEVICE_UNKNOWN`, R/W, Function `0x810`, `METHOD_NEITHER`. |
| Maps to one of the 15 known? | Yes — IOCTL #7 of 15. Previously labeled "inline / constant-reply" from driver-side (`DETECTION_ioctl_semantics.md` §4.7); UM side proves it is the **memory-op arbitrate channel**. |
| Input / output buffer? | 40-byte record aliased as both `lpInBuffer` and `lpOutBuffer`. Driver may rewrite `record[+0x08]` (BaseAddress override) and `record[+0x18]` (RegionSize override) in place. |
| Success criterion? | `DeviceIoControl` returns non-zero **AND** `*lpBytesReturned == 0x28`. Both required → `AL=1` → trampoline synthesizes return. Either missing → `AL=0` → trampoline forwards to real ntdll. |
| ntdll / kernel32 APIs touched | `CreateFileW`, `DeviceIoControl`, `QueueUserWorkItem`, `CloseHandle`, `NtClose` — all resolved dynamically via PEB.Ldr walk + custom export hash lookup; cached in `.data`. |
