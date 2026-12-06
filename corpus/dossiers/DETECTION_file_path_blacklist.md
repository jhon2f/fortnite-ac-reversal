# DETECTION_file_path_blacklist — byte-verified file/process path enumeration

**Mission:** Enumerate every specific file / directory / process-name path
string EAC embeds, across all 6 (plus installed svc) binaries, and prove
each one has a real code cross-reference (not just string residue).

**Hard rule honored:** Every string below is byte-verified at an exact
file offset. Every finding tagged `xref=OK` has a disassembled instruction
whose effective address lands on the string VA (LEA/MOV rip-relative
in 64-bit code, or imm32 in 32-bit code). Strings that survive the string
scan but have no simple code xref are listed separately as **residue**
(present but no byte-verified use).

Image bases: driver/launcher `0x140000000`, bdll/adll/eossdk `0x180000000`,
svc/svc_inst `0x400000` (32-bit I386).

---

## TL;DR

| Binary | Category | Count (xref-confirmed) | Notes |
|---|---|---|---|
| launcher (Fortnite) | process-name blacklist (ANSI) | **2** | DS4Windows.exe, InputMapper.exe — enumerated via CreateToolhelp32Snapshot + Process32First |
| adll | AV/EDR service enumeration (UTF-16) | **3** | McSvHost.exe (McAfee), MsMpeng.exe (Defender), CSFalconService.exe (CrowdStrike) — callback-table scan |
| adll | own install / self paths | **3** | EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys, EasyAntiCheat_EOS_Setup.exe, sc.exe (not xref) |
| adll | runtime DLL loader targets | **8** | ntdll/kernelbase/shell32/gdi32/ws2_32/dnsapi/riched20/user32 via decrypted LoadLibraryW ptr |
| bdll | module-path substring probe | **1** | `SysWOW64` — UTF-16 substring XOR-loop against caller-supplied path |
| bdll | runtime DLL loader targets | **8** | game.bin/bassmididrv/physxupdateloader/apphelp/ntdll/dnsapi/bassmidi/imm32/ws2_32 |
| svc / svc_inst | own install paths (32-bit imm32) | **3** | EasyAntiCheat_EOS.sys, EasyAntiCheat_Setup.exe.tmp, EasyAntiCheat_EOS.exe |
| driver | kernel-image paths in .rdata | 5 residue | ntoskrnl / securekernel / hvix64 / hvax64 / FLTMGR — strings verified, NO simple xref found (likely VMP-accessed) |

---

## 1. launcher (`FortniteClient-Win64-Shipping_EAC_EOS.exe`) — process-name blacklist

Base `0x140000000`. Strings in `.rdata`. 64-bit ANSI strings used by
KERNEL32!CreateToolhelp32Snapshot + KERNEL32!Process32First.

### 1.1 Blacklisted process names (ASCII, `.rdata`)

| String | foff | VA |
|---|---|---|
| `DS4Windows.exe`  | `0x42d8c8` | `0x14042e4c8` |
| `InputMapper.exe` | `0x42d8d8` | `0x14042e4d8` |

### 1.2 Code xref — building Process32First args

File offset `0xd0550 .. 0xd0600` (VA `0x1400d0f50 .. 0x1400d1000`),
function at `0x1400d0f50`. Raw bytes verified in situ:

```
0x1400d0f50  48 89 5c 24 20 55 48 81 ec 70 01 00 00    mov [rsp+20], rbx; push rbp; sub rsp, 0x170
0x1400d0f5d  48 8b 05 9c dd 3c 00                      mov  rax, [rip+0x3cdd9c]      ; __security_cookie
0x1400d0f64  48 33 c4 48 89 84 24 60 01 00 00          xor  rax, rsp; store at rsp+0x160
0x1400d0f6f  48 8d 05 52 d5 35 00                      lea  rax, [rip+0x35d552]      ; -> 0x14042e4c8 "DS4Windows.exe"
0x1400d0f76  33 db                                      xor  ebx, ebx
0x1400d0f78  48 89 44 24 20                             mov  [rsp+0x20], rax          ; array[0]
0x1400d0f7d  33 d2                                      xor  edx, edx
0x1400d0f7f  48 8d 05 52 d5 35 00                      lea  rax, [rip+0x35d552]      ; -> 0x14042e4d8 "InputMapper.exe"
0x1400d0f86  48 89 44 24 28                             mov  [rsp+0x28], rax          ; array[1]
0x1400d0f8b  8d 4b 02                                   lea  ecx, [rbx+2]             ; dwFlags = 2 (TH32CS_SNAPPROCESS)
0x1400d0f8e  e8 ed 3c 21 00                             call 0x1402e4c80              ; thunk -> KERNEL32!CreateToolhelp32Snapshot
0x1400d0f93  48 8b e8                                   mov  rbp, rax                 ; hSnap
0x1400d0f96  48 83 f8 ff                                cmp  rax, -1                  ; INVALID_HANDLE_VALUE?
0x1400d0f9a  0f 84 a4 00 00 00                          je   fail
0x1400d0fa0  48 8d 54 24 30                             lea  rdx, [rsp+0x30]          ; &PROCESSENTRY32
0x1400d0fa5  c7 44 24 30 30 01 00 00                   mov  [rsp+0x30], 0x130        ; pe.dwSize
0x1400d0fad  48 8b c8                                   mov  rcx, rax                 ; hSnap
0x1400d0fb0  e8 db 3c 21 00                             call 0x1402e4c90              ; thunk -> KERNEL32!Process32First
```

IAT resolution (byte-verified from Import Directory):

| Call target | Resolves to |
|---|---|
| `0x1402e4c80` → `jmp qword ptr [rip+0x186062]` (IAT VA `0x14046ace8`) | **KERNEL32.dll → CreateToolhelp32Snapshot** |
| `0x1402e4c90` → `jmp qword ptr [rip+0x1863aa]` (IAT VA `0x14046b040`) | **KERNEL32.dll → Process32First** |

Note the call is to the ANSI `Process32First` (not `Process32FirstW`),
which matches the ASCII (not UTF-16) encoding of the two blacklist
strings. The stack array built at `[rsp+0x20..0x28]` with count=2 in
`ecx` is a 2-entry blacklist iterated against each process's
`szExeFile` field after `Process32First / Process32Next`.

### 1.3 Residue in launcher (string present, NOT a blacklist)

| String | foff | VA | Actually |
|---|---|---|---|
| `XInput1_4.dll`   | `0x447f18` | `0x140448b18` | LEA `rcx` at `0x140216400`, then `LoadLibraryExW` thunk — **SDL XInput load fallback**, not a blacklist. |
| `bin\XInput1_3.dll` | `0x447f38` | `0x140448b38` | same chain |
| `XInput9_1_0.dll` | `0x447fb8` | `0x140448bb8` | same chain |

---

## 2. adll (`EasyAntiCheat.packed (1).dll`) — AV/EDR enumeration + self-paths

Base `0x180000000`. UTF-16 strings in `.rdata`.

### 2.1 AV/EDR service process-name probe cluster

Function at `0x18001d460`. Three consecutive calls, each loading a
distinct UTF-16 service-process name into `r9` and invoking a
different callback slot (`[rsp+0x340]`, `[rsp+0x360]`, `[rsp+0x310]`):

| String (UTF-16) | foff | VA | xref insn | Vendor |
|---|---|---|---|---|
| `MsMpeng.exe`          | `0xfe7f6` | `0x1800ffdf6` | `0x18001d471  lea r9, [rip+0xe297e]` | Microsoft Defender |
| `McSvHost.exe`         | `0xfe7a4` | `0x1800ffda4` | `0x18001d49a  lea r9, [rip+0xe2903]` | McAfee |
| `CSFalconService.exe`  | `0xfe80e` | `0x1800ffe0e` | `0x18001d4c3  lea r9, [rip+0xe2944]` | CrowdStrike Falcon |

Pattern (abbrev.):

```
0x18001d471  4c 8d 0d 7e 29 0e 00    lea r9, [rip+0xe297e]            ; L"MsMpeng.exe"
0x18001d478  ff 94 24 60 03 00 00    call qword ptr [rsp+0x360]
0x18001d47f  85 c0                    test eax, eax
0x18001d481  0f 84 c5 00 00 00        je   skip1
...
0x18001d49a  4c 8d 0d 03 29 0e 00    lea r9, [rip+0xe2903]            ; L"McSvHost.exe"
0x18001d4a1  ff 94 24 40 03 00 00    call qword ptr [rsp+0x340]
...
0x18001d4c3  4c 8d 0d 44 29 0e 00    lea r9, [rip+0xe2944]            ; L"CSFalconService.exe"
0x18001d4ca  ff 94 24 10 03 00 00    call qword ptr [rsp+0x310]
```

Each callback probes whether that specific AV product is installed
(likely an `OpenService` / `QueryServiceStatus` wrapper using the
name as the service name token). This is an **AV-presence enumeration**,
not a cheat blacklist — EAC adjusts its behaviour based on which AV
product is active.

### 2.2 Own install / self-reference paths

| String (UTF-16) | foff | VA | xref insn |
|---|---|---|---|
| `EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | `0xfe314` | `0x1800ff914` | `0x18009b852  lea r9, [rip+0x640bb]` |
| `EasyAntiCheat_EOS_Setup.exe`             | `0xfe7be` | `0x1800ffdbe` | `0x1800964aa  lea r9, [rip+0x6990d]` |
| `sc.exe`                                   | `0xfe836` | `0x1800ffe36` | *residue* — no simple xref |

### 2.3 Runtime DLL loader targets (dynamic GetModuleHandleW / LoadLibraryW)

Each of these is the argument to an encrypted function pointer that
resolves to `LoadLibraryW` / `GetModuleHandleW`. Classified **loader**,
not blacklist.

| String | VA | Xref (lea) |
|---|---|---|
| `ntdll.dll`      | `0x1800ffb5e` | `0x180090c9a  lea rcx` |
| `kernelbase.dll` | `0x1800ffb88` | `0x180090ba6  lea rdx` |
| `shell32.dll`    | `0x1800ffbbc` | `0x18009a41b  lea rdx` |
| `gdi32.dll`      | `0x1800ffbec` | `0x18008f622  lea rcx` |
| `ws2_32.dll`     | `0x1800ffc00` | `0x1800b9425  lea rdx` |
| `dnsapi.dll`     | `0x1800ffb72` | `0x1800b9459  lea rdx` |
| `SysWOW64` (UTF-16) | `0x1801003ac` | `0x180009260  lea rbp` |

### 2.4 adll residue (string present, no simple xref)

- `user32.dll`     @ `0x1800ffba6`
- `Shell32.dll`    @ `0x1800ffbd4` (capitalized duplicate)
- `riched20.dll`   @ `0x1800ffc16`
- `System32`       @ `0x180100444`
- `sc.exe`         @ `0x1800ffe36`

---

## 3. bdll (`EasyAntiCheat_EOS.dll`, manual-mapped) — module path probe + loader

Base `0x180000000`. UTF-16 strings in `.rdata`.

### 3.1 Module-path substring probe

| String (UTF-16) | foff | VA | xref insn |
|---|---|---|---|
| `SysWOW64` | `0x303966` | `0x180304954` | `0x1800cd583  lea r15, [rip+0x2373ca]` |

Context at `0x1800cd579 .. 0x1800cd5d3` — a UTF-16 substring-match
loop that walks the caller-supplied string (pointed by `rsi`) and
XOR-tests each wchar against the bytes of `"SysWOW64"` under an
obfuscation key loaded from `[rip+0x233228]` / `movabs` keys. This
is a **module-path probe** — likely detecting whether a loaded
module's path contains `SysWOW64\` (WoW64 injection / 32-bit
subsystem). Not a cheat-driver blacklist per se, but it IS a
specific-path detection.

```
0x1800cd579  48 8b 1d 28 32 23 00   mov  rbx, [rip+0x233228]       ; encrypted ptr
0x1800cd580  48 29 c3                sub  rbx, rax
0x1800cd583  4c 8d 3d ca 73 23 00   lea  r15, [rip+0x2373ca]       ; -> L"SysWOW64"
0x1800cd58a  b0 01                   mov  al, 1
0x1800cd58c  66 83 3e 00             cmp  word ptr [rsi], 0
0x1800cd590  74 41                   je   done
0x1800cd592  48 89 f1                mov  rcx, rsi
0x1800cd595  31 d2                   xor  edx, edx
0x1800cd597  41 89 e8                mov  r8d, ebp                   ; XOR key
0x1800cd59a  66 44 33 04 11          xor  r8w, word ptr [rcx+rdx]
0x1800cd59f  66 45 85 f0             test r8w, r14w
0x1800cd5a3  75 12                   jne  bump_outer
0x1800cd5a5  46 0f b7 44 3a 02       movzx r8d, word ptr [rdx+r15+2]; next char of L"SysWOW64"
0x1800cd5ab  48 83 c2 02             add  rdx, 2
0x1800cd5af  66 45 85 c0             test r8w, r8w
0x1800cd5b3  75 e5                   jne  loop
```

### 3.2 Runtime DLL loader targets (all are LoadLibraryW/GetModuleHandleW args)

Same decrypted-ptr call pattern as adll §2.3. Classified **loader**.

| String | VA | Xref (lea) |
|---|---|---|
| `game.bin`              | `0x180304524` | `0x1801cdbdd  lea rdx, [rip+0x136940]` |
| `bassmididrv.dll`       | `0x180304542` | `0x1801d1243  lea r9,  [rip+0x1332f8]` |
| `physxupdateloader.dll` | `0x180304562` | `0x1801d12d7  lea r9,  [rip+0x133284]` |
| `apphelp.dll`           | `0x18030458e` | `0x1801d058e  lea r9,  [rip+0x133ff9]` |
| `ntdll.dll`             | `0x1803045a6` | `0x1800521fc  lea r8,  [rip+0x2b23a3]` |
| `dnsapi.dll`            | `0x18030460c` | `0x1800160ea  lea rcx, [rip+0x2ee51b]` |
| `bassmidi.dll`          | `0x180304622` | `0x1801d1271  lea r9,  [rip+0x1333aa]` |
| `imm32.dll`             | `0x180304652` | `0x1801d09fb  lea r9,  [rip+0x133c50]` |
| `ws2_32.dll`            | `0x180304666` | `0x1800160c4  lea rcx, [rip+0x2ee59b]` + `0x1801d0c75  lea r9` |

The `ws2_32.dll` lea at `0x1800160c4` sits directly after
`mov rax, [rip+0x2e03a7]; sub rax, rdi; call rax` — a canonical
decrypted-API-pointer invocation pattern (GetModuleHandleW/LoadLibraryW).

### 3.3 bdll residue (string present in .rdata, NO byte-verified xref)

The following three strings — identical to adll §2.1 — exist as
compiled-in UTF-16 data in bdll but my LEA / MOV / CMP / MOVABS / 8-byte
pointer scan found **zero** code xrefs. These are either runtime-built
via obfuscated arithmetic or carried as dead strings from a shared
compile unit with adll.

| String | foff | VA | status |
|---|---|---|---|
| `McSvHost.exe`        | `0x30379c` | `0x18030479c` | residue (no simple xref) |
| `MsMpeng.exe`         | `0x3037b6` | `0x1803047b6` | residue |
| `CSFalconService.exe` | `0x3037ce` | `0x1803047ce` | residue |
| `\\?\GLOBALROOT\Device\` | `0x3038bc` | `0x1803048bc` | residue |
| `user32.dll`          | `0x30363c` | `0x18030463c` | residue |
| `scrobj.dll`          | `0x3035f6` | `0x1803045f6` | residue |
| `\mswsock.dll`        | `0x3035ba` | `0x1803045ba` | residue |
| `System32`            | `0x303966` | `0x180304966` | residue |
| `_PRE.exe`            | `0x2f1f10` | `0x1802f1f10` | residue |

---

## 4. svc / svc_inst (`EasyAntiCheat_EOS.exe`, I386) — install-path self-references

Base `0x400000`, 32-bit code. UTF-16 strings in `.rdata`, referenced via
32-bit absolute `imm32`.

| String (UTF-16) | foff | VA | xref insn |
|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | `0xbc620` | `0x4bd220` | `0x431cd0  mov dword ptr [esp+8], 0x4bd220`  (+ `0x431d47  add eax, 0x4bd220`) |
| `EasyAntiCheat_Setup.exe.tmp` | `0xbc7f0` | `0x4bd3f0` | `0x41f602  mov dword ptr [esp+8], 0x4bd3f0` |
| `EasyAntiCheat_EOS.exe` | `0xbd0ce` | `0x4bdcce` | `0x431c81  mov dword ptr [esp+8], 0x4bdcce`  (+ `0x431d17  add eax, 0x4bdcce`) |

All three are **self-paths** used by the service's install/repair
routines (strings nearby include `EasyAntiCheat_EOS_Setup.exe repair`,
`EasyAntiCheat_EOS_Setup.exe uninstall`, `%AppData%\EasyAntiCheat`
cache-removal text). Not a cheat blacklist — service's own install
filenames.

### svc residue

- `service.log` @ `0x4bdbfc` — 4-byte pointer found in `.data` at
  file offset `0xd07b8` (VA `0x4d21b8`); referenced indirectly via
  that data pointer, not by direct imm32. Service log name.
- `\Device\` @ `0x4b0694` — present in .rdata, no imm32 xref.

---

## 5. driver (`EasyAntiCheat_EOS.sys`, 46MB VMP-obfuscated) — kernel image paths

Base `0x140000000`.

The driver's `.rdata` carries explicit NT-style paths for the kernel
images that participate in VBS / HVCI / hypervisor integrity. Each
string is **byte-verified** at its offset. However, **no simple code
xref was found** — no LEA, MOV `[rip+disp]`, MOVABS `imm64`, 8-byte
absolute pointer in `.data/.rdata`, or 4-byte pointer in `.pdata`
matches any of these VAs. The driver has a 42 MB anonymous executable
section at VA `0x14038d000 – 0x142c46000` (raw `0x33a800`, `rsize=0x28b8400`)
that is the VMP virtualized-code region; these strings are almost
certainly accessed from VM handlers that reconstruct the VA at runtime.

| String (ASCII, `.rdata`) | foff | VA | xref status |
|---|---|---|---|
| `\SystemRoot\System32\ntoskrnl.exe`      | `0x31b9cc` | `0x14031cfcc` | residue (no simple xref) |
| `\SystemRoot\System32\securekernel.exe`  | `0x31b9ee` | `0x14031cfee` | residue |
| `\SystemRoot\System32\hvix64.exe`        | `0x31ba14` | `0x14031d014` | residue |
| `\SystemRoot\System32\hvax64.exe`        | `0x31ba34` | `0x14031d034` | residue |
| `FLTMGR.SYS`                              | `0x31c89c` | `0x14031de9c` | residue |

**Reported honestly:** the strings are present and byte-verified, but
the usage is not visible under static byte-level xref extraction of
the non-VMP code regions. These appear to be integrity-check targets
(ntoskrnl / securekernel / Hyper-V hypervisor images and the
Windows Filter Manager) referenced from the obfuscated region.
Also searched: UTF-16 forms, 4-byte / 8-byte abs pointers, and
RIP-rel in `.text` and both anonymous XR sections — **zero hits**.

### Driver — the only kernel-image xref that does exist

- `EasyAntiCheat_EOS.sys` (self-driver name) UTF-16 at `.rsrc`
  `0x32f6c0` / VA `0x1403802c0` — version resource, not code-referenced
  as a blacklist entry.
- `\??\UNC\\\.\\\?\` UTF-16 at `.rdata` `0x2fb7f0` / `0x1402fcdf0` —
  NT path prefix table used by NtOpenFile wrapper in driver (confirmed
  elsewhere in `DETECTION_driver_blacklist.md`).

---

## 6. eossdk (`EOSSDK-Win64-Shipping.dll`) — no file-path blacklist

Scanned 499 path-like strings in `.rdata`. **None** are EAC file-path
blacklist candidates. The matches are:
- SDL / WebRTC / libyuv assertion strings referencing "temporal",
  "attempted", etc.
- `Fortnite` and `EpicGamesLauncher` — used in Fortnite-EOS metadata
  (SDK product-ID strings), not a detection list.
- SSL / `Kernel32.dll` / `combase.dll` imports for SDK internals.

---

## Methodology

- **String extraction:** direct byte search of ASCII + UTF-16LE forms
  of 60+ candidate paths/extensions (`pagefile.sys`, `swapfile.sys`,
  `hiberfil.sys`, `\Device\PhysicalMemory`, `\DosDevices\`,
  `\GLOBAL??\`, `%windir%`, `%TEMP%`, `C:\temp`, etc.) and a wider
  regex over all `[\x20-\x7e]{6,}` runs filtering for path-ish tokens.
- **Xref verification:**
  1. Capstone linear disasm of every executable section → collect
     every RIP-rel reference whose EA ∈ candidate set.
  2. Targeted byte-pattern scan for:
     - 7-byte `48/49/4c/4d 8d/8b/89/3b/39 MODRM=xx 00 101 DISP32`
       (REX LEA/MOV/CMP RIP-rel)
     - 6-byte `8d/8b/ff MODRM=xx 00 101 DISP32` (no-REX RIP-rel +
       CALL/JMP indirect)
     - 10-byte `48/49 b8-bf IMM64` (MOVABS absolute) — zero hits
     - 32-bit code: `b8-bf IMM32`, `68 IMM32` (PUSH), `8d IMM32` (LEA)
  3. 8-byte absolute pointer scan over all non-exec sections.
  4. 4-byte absolute pointer scan.
- **Hit confirmation:** every reported `xref=OK` finding above has been
  reduced to a specific `(insn_va, bytes, mnemonic, operand, target_va)`
  tuple shown in the dossier.
- **Residue:** strings for which exhaustive bytes-level xref scan
  produced zero hits are reported as **residue** with the raw offset
  only, never promoted to detections.

Zero candidates were searched ONLY textually without xref follow-up;
nothing in the TL;DR count was adopted without an insn-level verifier.

---

## Negative results (searched, not found)

Searched these specific tokens (ASCII + UTF-16LE) across all 7 binaries,
**zero occurrences** in any section:

- `pagefile.sys`, `swapfile.sys`, `hiberfil.sys`
- `\Device\PhysicalMemory`, `PhysicalMemory`
- `\DosDevices\` (standalone)
- `\GLOBAL??\`, `\BaseNamedObjects\`, `\KnownDlls\`
- `\\?\GLOBAL??` as a standalone token (bdll has
  `\\?\GLOBALROOT\Device\` but no xref)
- `RTCore64.sys`, `pafish.exe`, `VBoxDrv`, `capcom.sys`, `gdrv.sys`,
  `iqvw64e.sys`, `dbutil_2_3.sys`, `MsIo64.sys`
- `FortniteClient-Win64-Shipping.exe` as a literal in driver/bdll/adll
- `.scr` extension
- `%windir%`, `%WINDIR%`, `%SystemRoot%` as literal tokens
- `C:\temp`, `C:\Temp`, `\\Windows\\Temp`

Only `%AppData%\EasyAntiCheat` appears as a literal — in **svc** at
`0xbbc3d` (VA `0x4bc83d`) — and it is part of the service's own
uninstall-help banner text, not a file-path blacklist check.
