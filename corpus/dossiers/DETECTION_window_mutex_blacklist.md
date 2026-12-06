# DETECTION: window_mutex_blacklist

Category key: `window_mutex_blacklist`
Scope: UI window-title / class blacklists, OpenMutex/OpenEvent/OpenFileMapping
probes against known-named synchronization objects used by cheat tools
("open-and-see-if-it-exists" style detection).

Target binaries (byte-verified):

| name     | path                                                                 | size      |
|----------|----------------------------------------------------------------------|-----------|
| driver   | C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys                  | 46,171,808 |
| bdll     | C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll                  | 24,245,760 |
| adll     | C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll           | 36,403,128 |
| svc      | C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe                  | 1,041,336 |
| launcher | ...\FortniteClient-Win64-Shipping_EAC_EOS.exe                       | 5,210,040 |
| eossdk   | ...\EOSSDK-Win64-Shipping.dll                                       | 47,839,632 |
| svc_inst | C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe      | 1,041,336 |

---

## Headline

**Nothing in the plaintext imports, strings, or x86-64 code of these binaries
proves that EAC runs a static blacklist of debugger window classes / named
cheat mutexes.** All candidate hunts enumerated by the task were falsified
against the files (no `FindWindowA/W`, no `OpenMutexA/W`, none of the
canonical `OLLYDBG` / `WinDbgFrameClass` / `ZeekDeviceClass` / `GBDYLLO` /
`FilemonClass` / `RegmonClass` / `RegVerifyClass` / `Qt5QWindowOwnDCIcon` /
`Immunity Debugger` / `Scylla` / `x64dbg` / `WinHex` / `ReClass` strings).

The only real window-API use found is in `launcher`, and it is a "find my
own game's visible top-level window" callback, not a blacklist scan.

The only way this detection family could still be present is through the
runtime-decrypted strings inside `adll`'s VMP-obfuscated unpacker (3x
`OpenEventW` + 1x `OpenFileMappingW` calls with names computed by
`imm64 - imul(imm64, rbx)` at run time) and/or inside the manually-mapped
`bdll` (which has NO imports and NO plaintext strings at all — detection
code would be entirely dynamic there). Those names cannot be recovered
statically from the file without running or emulating the unpacker.

---

## Evidence 1 — launcher: EnumWindows + GetWindowThreadProcessId + IsWindowVisible (NOT a blacklist)

Launcher is the only binary of the seven that statically imports top-level
window-enumeration APIs.

IAT slots (resolved from import directory of the launcher PE):

| API                        | IAT VA           |
|----------------------------|------------------|
| USER32!EnumWindows         | 0x0000000140 46b3f0 |
| USER32!GetWindowTextW      | 0x0000000140 46b500 |
| USER32!GetWindowTextLengthW| 0x0000000140 46b4f8 |
| USER32!GetWindowThreadProcessId | 0x0000000140 46b508 |
| USER32!IsWindowVisible     | 0x0000000140 46b530 |
| USER32!GetWindowRect       | 0x0000000140 46b4f0 |

Every xref (RIP-relative `ff 15` call):

- `EnumWindows`       : 0x14006583e (sole xref)
- `GetWindowTextLengthW`: 0x140197419
- `GetWindowTextW`    : 0x140197471
- `GetWindowThreadProcessId`: 0x14006026d
- `IsWindowVisible`   : 0x140060287, 0x1400b6335

### EnumWindows call-site and its callback

VA 0x140065832..0x140065844:

```
140065832  lea   rcx, [rip - 0x55f9]        ; rcx = callback = 0x140060240
140065839  lea   rdx, [rsp + 0x30]          ; rdx = lparam struct {expected_pid; found_byte}
14006583e  call  qword ptr [rip + 0x405bac] ; -> USER32!EnumWindows
```

The callback at **0x140060240**:

```
140060240  push  rsi
140060241  push  rdi
140060242  sub   rsp, 0x38
140060246  mov   rax, qword ptr [rip + 0x43eab3]   ; __security_cookie
14006024d  xor   rax, rsp
140060250  mov   qword ptr [rsp + 0x30], rax
140060255  test  rdx, rdx
140060258  je    0x14006029c
14006025a  mov   rsi, rdx                           ; rsi = lparam
14006025d  mov   dword ptr [rsp + 0x2c], 0          ; out pid buffer
140060265  lea   rdx, [rsp + 0x2c]
14006026a  mov   rdi, rcx                           ; rdi = hwnd
14006026d  call  qword ptr [rip + 0x40b295]         ; -> USER32!GetWindowThreadProcessId
140060273  mov   ecx, dword ptr [rsp + 0x2c]        ; ecx = retrieved pid
140060277  mov   eax, 1                             ; default return 1 (continue)
14006027c  test  ecx, ecx
14006027e  je    0x14006029e
140060280  cmp   dword ptr [rsi], ecx               ; cmp expected_pid, retrieved_pid
140060282  jne   0x14006029e
140060284  mov   rcx, rdi                           ; rcx = hwnd
140060287  call  qword ptr [rip + 0x40b2a3]         ; -> USER32!IsWindowVisible
14006028d  mov   ecx, eax
14006028f  mov   eax, 1
140060294  test  ecx, ecx
140060296  je    0x14006029e
140060298  mov   byte ptr [rsi + 4], 1              ; mark "found"
14006029c  xor   eax, eax                           ; return 0 => stop enum
```

**Interpretation:** this is the standard "find a top-level window belonging
to a known process ID, and only consider it if it is visible". No
`GetClassNameW` call, no string comparison against debugger class names, no
text check. The caller supplies the expected PID (likely the Fortnite
game's PID). This is launcher UX, not a cheat-window blacklist.

The two other window-text calls (`GetWindowTextLengthW` @0x140197419,
`GetWindowTextW` @0x140197471, back-to-back) read a window's title into a
buffer (`lea r12d, [rax+1]`, alloca, call `GetWindowTextW`), then pass the
buffer to a formatter (lea rdx, [rip + 0x2a62e3]; lea rcx, [rip + 0x2823d0];
call 0x1400e59e0) — again standard string handling of its own window
titles, not a comparison against a blacklist.

---

## Evidence 2 — Zero plaintext hits for the canonical debugger/cheat classes

The following debugger / cheat-tool window-class or title strings were
searched both ASCII and UTF-16LE across all seven binaries:

`OLLYDBG`, `WinDbgFrameClass`, `ZeekDeviceClass`, `GBDYLLO`,
`FilemonClass`, `RegmonClass`, `RegVerifyClass`, `Qt5QWindowOwnDCIcon`,
`Immunity Debugger`, `Scylla`, `x64dbg`, `x32dbg`, `WinHex`, `HxD`,
`ReClass`, `ProcessHacker`, `Cheat Engine`, `Hyperion`, `ProcessExplorer`,
`PROCMON_WINDOW_CLASS`, `OllyICE`, `PETools`.

Hits:

| needle          | binary | offset   | real? |
|-----------------|--------|----------|-------|
| `Cheat Engine`  | adll   | 0xfd698  | **yes** — but a user-facing error label, not a scan target (see Evidence 4) |
| `HxD` (3 bytes) | driver, adll, eossdk | multiple | **no** — all land inside unrelated binary data, no code xref uses them as a c-string |
| `ProcessH*`     | adll, svc, launcher | — | **no** — matches inside the import name `GetProcessHeap` |

Every other class/title listed by the task — no hit, ASCII or wide, in any
binary. If EAC's packed layers compare top-level window class names they
either build those class-name strings on the stack byte-by-byte at runtime
or decrypt them from data at runtime (see Evidence 3).

---

## Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMappingW against runtime-decrypted names

adll import directory (verified):

```
kernel32!CreateEventW       IAT=0x180100ab0
kernel32!OpenEventW         IAT=0x180100b20
kernel32!OpenFileMappingW   IAT=0x180100b28
```

RIP-relative `ff 15` xrefs:

| API                | call-site VA |
|--------------------|--------------|
| CreateEventW       | 0x180092117  |
| OpenEventW         | 0x18009bd6d, 0x18009bd89, 0x18009bdc0 |
| OpenFileMappingW   | 0x18009bea2  |

All four `Open*` call-sites live in one closely-packed block of
VMP-style obfuscated code. The name pointers (arg3 = `LPCWSTR`) are
produced by this idiom (excerpt from 0x18009bceb..0x18009bd0a):

```
18009bceb  mov    rsi, qword ptr [rip + 0x5fe96]   ; load encrypted ptr G1
18009bcf2  sub    rsi, rax                         ; rax = imul(rbx, 0x65fb0408952b89f9)
18009bcff  movabs rax, 0x12cfc715acc2364e
18009bd03  mov    rcx, qword ptr [rip + 0x621d6]   ; load encrypted ptr G2
18009bd0a  sub    rcx, rax                         ; rax = imul(rbx, 0x12cfc715acc2364e)
...
18009bd65  mov    r8, qword ptr [rsp + 0x80]       ; r8 = first decrypted LPCWSTR
18009bd6d  call   qword ptr [rip + 0x64dad]        ; -> OpenEventW
```

That is: the three candidate event names (and the one file-mapping name)
are formed at run time by subtracting `rbx * K_i` (various 64-bit magic
constants) from encrypted globals in `.rdata`. `rbx` itself is obtained
earlier from the VMP state and is not knowable without emulating the
surrounding VM. Reporting the four names from this static snapshot is
not possible with the rules in effect.

What IS statically certain:

- Exactly **three** `OpenEventW` names are probed in sequence (fallback
  chain: 0x18009bd6d → on failure to 0x18009bd89 → on failure to
  0x18009bdc0), then **one** `OpenFileMappingW` at 0x18009bea2. The
  retry-on-NULL structure is consistent with "probe a list of known
  object names and record which one exists".
- Flag dword `[rsp+0x58]` is XOR'd with magic `0x2b3efd12` after each
  attempt (`180095df fc / 180095e00 xor eax, r12d / cmp eax, 0x2b3efd12`),
  classic obfuscated loop-counter: the number of probes is fixed and
  compiled in.
- The results are written into `qword ptr [rcx+0xe8]` and
  `qword ptr [rcx+0xd8]` (0x18009bdcb, 0x18009bead) — two slots on the
  caller's context struct, meaning the handles are **kept** (not just
  tested), so later code reads them.

Interpretation: this is the classic "probe-for-known-named-kernel-objects"
pattern. The names are opaque but the SHAPE is a blacklist probe. The
observed shape fits `window_mutex_blacklist` as a category.

---

## Evidence 4 — adll "Cheat Engine" string is a user-visible error label, not a scan target

Found at raw 0xfd698 = VA 0x1800fec98 in adll `.rdata`:

```
..."launcher_error.error_kernel_debug" 00 ...
   "Moonlight Engine" 00
   "Cheat Engine" 00
   "launcher_error.error_unknown_game" 00
   "BattlEye" 00
   "WinDbg" 00 ...
```

One RIP-relative LEA xref: **VA 0x180095aeb** `lea rdx, [rip + 0x691a6]`.
That LEA is one of a tight sequence of error-dispatch arms:

```
180095aeb  lea rdx, [rip + 0x691a6]  ; -> "Cheat Engine"
180095af2  lea rdi, [rsp + 0xa0]
180095afa  mov r9d, 0x18
180095b00  mov rcx, rdi
180095b03  mov r8, r14
180095b06  call 0x18000ff68         ; formatter (GUID/UUID-style, uses magic 0x94d049bb133111eb)
...
180095b2c  lea rdx, [rip + 0x68d0a]  ; other label
180095b6d  lea rdx, [rip + 0x697be]  ; other label
180095bae  lea rdx, [rip + 0x68e70]  ; other label
```

The surrounding block is a switch-on-category that writes human-readable
category tokens (sibling entries include `BattlEye`, `WinDbg`,
`Moonlight Engine`) into a user-facing error buffer. So "Cheat Engine" is
used as **the display label** EAC shows when a cheat-engine-class
detection fires — confirming EAC has such a category — but the plaintext
string itself is not a FindWindow / OpenMutex needle. The matching logic
that assigns that category sits elsewhere, in the parts of adll/bdll that
are encrypted at rest.

---

## Evidence 5 — `Global\EasyAntiCheat_EOSEventDriver` is EAC's OWN IPC event

Plain UTF-16LE string:

| binary | offset  | string                                   |
|--------|---------|------------------------------------------|
| adll   | 0xfe402 | `Global\EasyAntiCheat_EOSEventDriver`    |
| svc    | 0xbc762 | `Global\EasyAntiCheat_EOSEventDriver`    |

This is the named kernel event through which the EAC service (svc) and
the EAC kernel driver signal each other. It is NOT a detection probe —
it's EAC's own synchronization object. Noted here only to prevent it
from being mistaken for a cheat-mutex-blacklist hit in future passes.

---

## Evidence 6 — Driver, bdll, eossdk, svc_inst: nothing to find at this layer

- **driver** (46 MB): only one named import, `FLTMGR.SYS!FltRegisterFilter`.
  No `NtUserBuildHwndList`, no `ObReferenceObjectByName`, no clean strings
  for any debugger class. Driver obviously resolves everything else
  dynamically; nothing about window/mutex blacklists is visible statically.
- **bdll** (24 MB, manual-mapped user DLL): no imports table entries at
  all; no plaintext strings matching the hunts. If window/mutex scans
  live in the user-mode detection core, they live here, encrypted.
- **eossdk**: imports only `GetWindowRect` (+ the generic
  `CreateEventW`/`CreateFileMappingW`), one `WindowStation` string that
  sits in imported type-info noise — no detection-shaped code path.
- **svc_inst** / **svc**: service binaries — only `CreateEventW` /
  `CreateFileMappingW` imports, no window-enumeration APIs.

---

## Summary

- NO static evidence of a window-title / window-class blacklist in any of
  the seven binaries.
- NO `FindWindow*` or `OpenMutex*` import anywhere.
- launcher's EnumWindows path (callback @ 0x140060240) filters by PID +
  visibility — not a blacklist.
- The only probe-shaped site anywhere is adll @ 0x18009bd6d..0x18009bea2:
  three `OpenEventW` + one `OpenFileMappingW` against names decrypted by
  `imm64 - imul(rbx, imm64)` at run time. Names are opaque to static
  analysis; shape is consistent with a named-object blacklist probe.
- EAC does ship an error-category token `"Cheat Engine"` (adll
  @ 0x1800fec98, xref 0x180095aeb) as a display string — the category
  exists, the match logic is not statically visible.
- `Global\EasyAntiCheat_EOSEventDriver` is EAC's own IPC event, not a
  detection target.
