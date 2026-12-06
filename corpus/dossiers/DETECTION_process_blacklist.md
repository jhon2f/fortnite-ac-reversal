# DETECTION_process_blacklist — Byte-verified cheat process / tool name enumeration

**Mission:** Enumerate every cheat tool / process executable name (`.exe`, window-class, and bare tool-name strings) referenced from code by any EAC binary.

**Hard rule honored:** Every entry below is byte-verified at an exact raw file
offset and has at least one confirmed code cross-reference (`lea r64, [rip+disp32]`
in an executable section). Entries without a code xref are reported as **residue**,
not detections. Disassembly verification was performed with Capstone (x86_64).

---

## TL;DR

Two binaries carry a plaintext cheat-tool / process-name blacklist that is
actually consumed by code.

| Binary | Blacklist entries w/ xref | Mechanism |
|---|---|---|
| **adll** (preflight loader) | **17** (tool/process-name class) | Passive string table — strings fed into a VMP-guarded detector cluster at `0x180094000–0x180096400` that emits `launcher_error.error_*` messages with the matched name substituted. |
| **launcher** (`FortniteClient-Win64-Shipping_EAC_EOS.exe`) | **2** (`DS4Windows.exe`, `InputMapper.exe`) | **Active** scan via `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS) → Process32First → Process32Next`. Function at `0x1400d0f50`. |
| driver | 0 | No plaintext cheat process name, no stack-built equivalent. |
| bdll   | 0 | Zero code-xref hits; only AV residue in `.rdata` (no caller). |
| svc / svc_inst | 0 | Only self-reference (`EasyAntiCheat_EOS.exe`). Imports `K32EnumProcesses` but doesn't match a cheat list from plaintext. |
| eossdk | 0 | Only `RUNDLL32.EXE` (Win internal) has an xref; no cheat tool names. |

The cheat-engine / debugger / injector detections that most consumer anti-cheats
hard-code are entirely in **adll**. The Fortnite launcher does its own tiny
side-check for two gamepad-remapping tools that are frequently used by
Fortnite-specific macro/aim scripts.

---

## 1. adll — process / tool name blacklist (17 entries, all code-xrefed)

File: `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`
ImageBase `0x180000000`. All strings live in `.rdata` within the window
`0x1800fe400 – 0x1800ff400`. All xrefs are `lea rdx, [rip+disp32]` in `.text`
(raw `0x400..0xe8a00`) and all target the single VMP detector cluster at
`0x180094000 – 0x180096400`.

The strings are **process/tool names** (not kernel driver filenames). Kernel
driver filenames (`RWDrv`, `WinPmem`, `WinIO`, `TermDD`, `MyhProt2`) from the
same cluster are reported under `DETECTION_driver_blacklist.md` instead.

| # | Tool / process name    | Category        | foff     | String VA     | Xref VA (lea rdx) | Verified insn           |
|---|------------------------|-----------------|----------|---------------|-------------------|--------------------------|
| 1 | `HideToolz`            | process hider   | `0xfcea7`| `0x1800fe4a7` | `0x180095df8`     | `lea rdx, [rip+0x686a8]` |
| 2 | `VirtualBox Exploit`   | VM-exploit tool | `0xfd01c`| `0x1800fe61c` | `0x180095db7`     | `lea rdx, [rip+0x6885e]` |
| 3 | `Iuebesks`             | tool            | `0xfd129`| `0x1800fe729` | `0x180095aaa`     | `lea rdx, [rip+0x68c78]` |
| 4 | `VirtualHardwares`     | tool            | `0xfd132`| `0x1800fe732` | `0x1800955b8`     | `lea rdx, [rip+0x69173]` |
| 5 | `Xenos Injector`       | DLL injector    | `0xfd172`| `0x1800fe772` | `0x18009545a`     | `lea rdx, [rip+0x69311]` |
| 6 | `Windows Kernel Explorer` | kernel ins. | `0xfd225`| `0x1800fe825` | `0x18009560b`     | `lea rdx, [rip+0x69213]` |
| 7 | `Process Hacker`       | process hacker  | `0xfd23d`| `0x1800fe83d` | `0x180095b2c`     | `lea rdx, [rip+0x68d0a]` |
| 8 | `Global Hack`          | multipurpose    | `0xfd492`| `0x1800fea92` | `0x180094ec8`     | `lea rdx, [rip+0x69bc3]` |
| 9 | `WinDbg`               | kernel debugger | `0xfd5e3`| `0x1800febe3` | `0x180095565`     | `lea rdx, [rip+0x69677]` |
|10 | `Moonlight Engine`     | internal cheat  | `0xfd687`| `0x1800fec87` | `0x180095a69`     | `lea rdx, [rip+0x69217]` |
|11 | `Cheat Engine`         | memory editor   | `0xfd698`| `0x1800fec98` | `0x180095aeb`     | `lea rdx, [rip+0x691a6]` |
|12 | `CPU-Z`                | hardware ID     | `0xfd90b`| `0x1800fef0b` | `0x180095e7a`     | `lea rdx, [rip+0x6908a]` |
|13 | `WIN64AST`             | kernel toolkit  | `0xfd952`| `0x1800fef52` | `0x180095a28`     | `lea rdx, [rip+0x69523]` |
|14 | `LiveKD`               | kernel debugger | `0xfd9d2`| `0x1800fefd2` | `0x180094e63`     | `lea rdx, [rip+0x6a168]` |
|15 | `PCHunter64`           | kernel toolkit  | `0xfdce1`| `0x1800ff2e1` | `0x180094dfe`     | `lea rdx, [rip+0x6a4dc]` |
|16 | `PowerTool X64`        | kernel toolkit  | `0xfdd32`| `0x1800ff332` | `0x180095b6d`     | `lea rdx, [rip+0x697be]` |
|17 | `WinD64`               | debugger family | `0xfdd46`| `0x1800ff346` | `0x180095bef`     | `lea rdx, [rip+0x69750]` |

Each entry has exactly **one** `lea rdx, [rip+disp32]` xref that resolves back
to its string VA (confirmed by `insn_end + disp == target_va`). None of these
strings are referenced via an 8-byte pointer table (verified: `data.count(va.to_bytes(8,"little")) == 0` for each VA).

**Representative call pattern (Cheat Engine):**
```
.text:180095aeb    lea     rdx, [rip + 0x691a6]   ; -> "Cheat Engine" @ 0x1800fec98
```

**Associated localized error template** (xrefed from the same cluster):
```
.rdata:0x1800f7b80   "Please unload {0} before starting the game"
          xref @ .text:0x180095c6c  (lea rdx)
```
This confirms the cluster emits a message with the matched tool name
substituted for `{0}` — user-mode preflight blacklist, not a termination.

---

## 2. launcher — ACTIVE process-list scan (DS4Windows / InputMapper)

File: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`
ImageBase `0x140000000`.

### 2.1 Blacklist strings

| # | Process name       | foff       | String VA      | Xref VA (lea rax)  | Verified insn           |
|---|--------------------|------------|----------------|--------------------|--------------------------|
| 1 | `DS4Windows.exe`   | `0x42d8c8` | `0x14042e4c8`  | `0x1400d0f6f`      | `lea rax, [rip+0x35d552]` |
| 2 | `InputMapper.exe`  | `0x42d8d8` | `0x14042e4d8`  | `0x1400d0f7f`      | `lea rax, [rip+0x35d552]` |

Strings live in `.rdata` back-to-back (16 bytes apart).

### 2.2 Detection function @ `0x1400d0f50` (full disasm, Capstone-verified)

```
1400d0f50  mov    [rsp+8], rbx
1400d0f55  push   rbp
1400d0f56  sub    rsp, 0x170
1400d0f5d  mov    rax, [rip+0x3cdd9c]        ; __security_cookie
1400d0f64  xor    rax, rsp
1400d0f67  mov    [rsp+0x160], rax
1400d0f6f  lea    rax, [rip+0x35d552]        ; "DS4Windows.exe"
1400d0f76  xor    ebx, ebx
1400d0f78  mov    [rsp+0x20], rax            ; names[0] = "DS4Windows.exe"
1400d0f7d  xor    edx, edx
1400d0f7f  lea    rax, [rip+0x35d552]        ; "InputMapper.exe"
1400d0f86  mov    [rsp+0x28], rax            ; names[1] = "InputMapper.exe"
1400d0f8b  lea    ecx, [rbx+2]               ; ecx = TH32CS_SNAPPROCESS
1400d0f8e  call   thunk 0x1402e4c80          ; -> KERNEL32!CreateToolhelp32Snapshot
1400d0f93  mov    rbp, rax
1400d0f96  cmp    rax, -1                    ; INVALID_HANDLE_VALUE?
1400d0f9a  je     0x1400d1044                ; -> ret
1400d0fa0  lea    rdx, [rsp+0x30]
1400d0fa5  mov    dword [rsp+0x30], 0x130    ; PROCESSENTRY32.dwSize = 304 (ANSI, x64)
1400d0fad  mov    rcx, rax
1400d0fb0  call   thunk 0x1402e4c90          ; -> KERNEL32!Process32First
1400d0fb5  test   eax, eax
1400d0fb7  je     0x1400d103b                ; empty snapshot -> cleanup
1400d0fd5  lea    r14d, [rbx+1]              ; r14 = 1 (match flag)
1400d0fe0:                                   ; loop_entry (per-process)
1400d0fe0  xor    edi, edi
1400d0fe2  lea    rsi, [rsp+0x20]            ; rsi = &names[0]
1400d0ff0:                                   ; loop_body (per-name)
1400d0ff0  mov    rdx, [rsi]                 ; current name ptr
1400d0ff3  lea    rcx, [rsp+0x5c]            ; &PROCESSENTRY32.szExeFile
1400d0ff8  call   0x1400b3af0                ; case-insensitive string compare
1400d0ffd  test   eax, eax
1400d0fff  lea    rsi, [rsi+8]               ; next name
1400d1003  cmove  ebx, r14d                  ; if match: ebx = 1
1400d1007  inc    edi
1400d1009  cmp    edi, 2                     ; 2 names
1400d100c  jb     0x1400d0ff0
1400d100e  lea    rdx, [rsp+0x30]
1400d1013  mov    rcx, rbp
1400d1016  call   thunk 0x1402e4ca0          ; -> KERNEL32!Process32Next
1400d101b  test   eax, eax
1400d101d  je     0x1400d1023
1400d101f  test   ebx, ebx
1400d1021  je     0x1400d0fe0                ; continue if not yet matched
1400d1023  ...  (cleanup)
1400d103e  call   qword [rip+0x399c3c]       ; -> KERNEL32!CloseHandle
1400d1044  mov    eax, ebx                   ; return ebx (1 if either process found)
1400d1066  ret
```

### 2.3 Resolved IAT thunks (byte-verified)

| Thunk VA    | Jumps to                 | IAT VA      | KERNEL32 import            |
|-------------|--------------------------|-------------|----------------------------|
| `0x1402e4c80` | `jmp qword [rip+0x186062]` | `0x14046ace8` | `CreateToolhelp32Snapshot` |
| `0x1402e4c90` | `jmp qword [rip+0x1863aa]` | `0x14046b040` | `Process32First`           |
| `0x1402e4ca0` | `jmp qword [rip+0x1863a2]` | `0x14046b048` | `Process32Next`            |

Resolved via import directory parse of launcher PE (`pefile` confirms the same
names). The **ANSI** variants (not `*W`) are used — consistent with
`PROCESSENTRY32.dwSize = 0x130` = 304 bytes (x64 sizeof `PROCESSENTRY32`, ANSI).

### 2.4 Caller — gating logic

The detection function is called from exactly one site:

```
1400cfbd8  call   0x1400d0f50       ; the detector
1400cfbdd  test   eax, eax
1400cfbdf  jne    0x1400cfc20       ; return "blacklisted" if either process found
```

The surrounding function at `0x1400cfb50`:
1. Inspects a `(u16 major, u16 minor)` pair against a 52-entry (`0x34`) static
   lookup table at `[rip+0x3d0105]` (each entry 4 bytes).
2. Calls another dispatcher `0x1400cf6c0`. If its return code is `4` or `7`
   (byte-verified `cmp eax, 4` + `je`; `cmp eax, 7` + `jne`), the DS4Windows /
   InputMapper scan is triggered.
3. Otherwise falls through to two additional detectors (`0x1400c9e70`,
   `0x1400c9ea0`) with the same OR-return-1 shape.

This is a **category-specific post-check** — the DS4Windows / InputMapper scan
runs only for certain gated category codes, not universally on every launch.

---

## 3. Negative results (binaries with NO cheat-process plaintext)

### 3.1 driver (`EasyAntiCheat_EOS.sys`, 46 MB)

ASCII `.exe` strings in file: **4** — all Windows system binaries used in driver
error/log paths, none with code xrefs to cheat detection:

```
\SystemRoot\System32\ntoskrnl.exe       @ foff 0x31b9cc (residue, no xref)
\SystemRoot\System32\securekernel.exe   @ foff 0x31b9ee (residue, no xref)
\SystemRoot\System32\hvix64.exe         @ foff 0x31ba14 (residue, no xref)
\SystemRoot\System32\hvax64.exe         @ foff 0x31ba34 (residue, no xref)
```

Byte-exact `data.count` sweep for every cheat tool name in `NAMES` list
(see methodology) yields **0** for each. Stack-built-string scan (`C6 45 ?? ??`
= `mov byte [rbp+disp8], imm8` and `C6 85 ???????? ??` = `mov byte [rbp+disp32], imm8`)
across the whole driver produces no contiguous ASCII group ≥ 4 chars spelling
any cheat name. Any kernel-side name check is either hashed or inside a VMP
decryption window.

### 3.2 bdll (`EasyAntiCheat_EOS.dll`, 24 MB)

ASCII `.exe` strings: **0**. UTF-16 `.exe` strings: **4**, all residue:
```
L"_PRE.exe"              foff 0x2f0f10  (no xref)
L"McSvHost.exe"          foff 0x30379c  (no xref)   — McAfee service
L"MsMpeng.exe"           foff 0x3037b6  (no xref)   — Windows Defender
L"CSFalconService.exe"   foff 0x3037ce  (no xref)   — CrowdStrike Falcon EDR
```
Identical AV/EDR names also appear in **adll** (see §4) but **in bdll none of
them has a code xref** — confirmed by indexing every `lea r64, [rip+disp32]`
and `mov r64, [rip+disp32]` in all executable sections. Likely compile-time
residue carried over from the shared build system; the bdll uses different
detection logic (hashed / VMP-decrypted).

### 3.3 svc (`EasyAntiCheat_EOS.exe`, 1 MB, I386)

ASCII `.exe`: 0. UTF-16 `.exe`: 1 (`L"EasyAntiCheat_EOS.exe"` — self reference,
no xref).

Fragment scan (`Cheat`, `Trainer`, `Injector`, `ReClass`, `x64dbg`, `x32dbg`,
`WinDbg`, `OllyDbg`, `LiveKD`, `Ghidra`, `HideToolz`, `PCHunter`, `PowerTool`,
`WIN64AST`, `Process Hacker`, `procexp`, `procmon`, `Xenos`, `Moonlight`,
`Global Hack`, `Immunity`, `SpeedHack`, `ArtMoney`, `DS4Windows`, `InputMapper`)
produces **zero** code-xrefed hits.

The service does import `K32EnumProcesses`, `K32GetProcessImageFileNameW`,
`OpenProcess`, and `IsWow64Process`/`IsWow64Process2` — it enumerates
processes, but not against a plaintext name list in this file. Comparison
names (if any) are either hashed or arrive over its RPC/pipe from
`EasyAntiCheat_EOS.dll`.

### 3.4 svc_inst (`C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe`)

Byte-identical result set with `svc`: only `L"EasyAntiCheat_EOS.exe"` (self),
no xref, zero cheat-process hits.

### 3.5 eossdk (`EOSSDK-Win64-Shipping.dll`, 45.6 MB)

ASCII `.exe`: 0. UTF-16 `.exe`: 1 — `L"RUNDLL32.EXE"` at foff `0x1d29470`,
VA `0x181d2b470`, **xref @ `0x18175cc33`**. This is a Windows OS binary used by
the SDK's own launcher helpers, not a cheat entry.

The SDK imports `CreateToolhelp32Snapshot` (2 call sites: `0x181151c85`,
`0x181152075`), `Process32FirstW` (`0x181151ca6`, `0x181152096`),
`Process32NextW` (`0x181151d52`, `0x181152142`), but **no cheat-tool strings
are xrefed from either call site context** (fragment scan across the whole
image returns 0 code-xrefed cheat names). These scans are for EOS SDK's own
telemetry / parent-process discovery, not a cheat blacklist.

---

## 4. AV / EDR awareness in adll (NOT a cheat blacklist — contextual only)

Three antivirus / EDR process names in adll have real code xrefs forming a
tight cluster:

| Name                    | foff      | String VA      | Xref VA (lea r9) | Vendor                 |
|-------------------------|-----------|----------------|------------------|------------------------|
| `L"MsMpeng.exe"`        | `0xfe7f6` | `0x1800ffdf6`  | `0x18001d471`    | Windows Defender MP    |
| `L"McSvHost.exe"`       | `0xfe7a4` | `0x1800ffda4`  | `0x18001d49a`    | McAfee Service Host    |
| `L"CSFalconService.exe"`| `0xfe80e` | `0x1800ffe0e`  | `0x18001d4c3`    | CrowdStrike Falcon EDR |
| `L"EasyAntiCheat_EOS_Setup.exe"` | `0xfe7be` | `0x1800ffdbe` | `0x1800964aa` | self (installer) |

Disasm at the cluster shows three consecutive patterns, each loading an
`lea r9, <AV_name>` and then dispatching via a different indirect call pointer
on the stack — looks like a "query / wait-for-AV-ready" style probe (not
"terminate on find"). The third string, `L"CSFalconService.exe"`, is used
immediately before an `0x1800e88a0` call (common cleanup helper). This is
**AV-interoperability code**, not a cheat blacklist, and is listed here only
to pre-empt misclassification.

---

## 5. Methodology (reproducible)

1. **PE parse.** For each binary extract image base and section map. All
   byte offsets below are raw file offsets; VAs computed as
   `section.virtual_address + (foff - section.pointer_to_raw_data)`.
2. **String enumeration.**
   - ASCII `.exe` strings: regex `[\x20-\x7e]{1,255}\.[eE][xX][eE]\x00`.
   - UTF-16LE `.exe`: `(?:[\x20-\x7e]\x00){1,255}\x2e\x00[eE]\x00[xX]\x00[eE]\x00\x00\x00`.
   - Full-string known-name scan for 40+ cheat tool names (byte-exact,
     ASCII and UTF-16LE).
   - Word-fragment scan: `Cheat`, `Trainer`, `Injector`, `ReClass`, `x64dbg`,
     `x32dbg`, `WinDbg`, `OllyDbg`, `LiveKD`, `Ghidra`, `binaryninja`, `IDA64`,
     `HideToolz`, `PCHunter`, `PowerTool`, `WIN64AST`, `Process Hacker`,
     `ProcessHacker`, `procexp`, `procmon`, `Xenos`, `Moonlight`, `Global Hack`,
     `Immunity`, `WPESPY`, `SpeedHack`, `ArtMoney`, `MHS6`, `DS4Windows`,
     `InputMapper`.
3. **Xref verification.** For each candidate string VA, walk every executable
   section byte-by-byte, matching 7-byte sequences of shape
   `[48/4C/49/4D] [8D/8B] [05/0D/15/1D/25/2D/35/3D] disp32` (REX-prefixed
   `lea r64, [rip+disp32]` or `mov r64, [rip+disp32]`), and accepting only
   those where `insn_va + 7 + disp == target_va`. A pre-built reverse index
   `{target_va: [insn_va,…]}` of **all** such instructions in `.text` was
   used to make the scan O(1) per string.
4. **IAT resolution.** PE32+ import directory parsed; thunks at
   `0x1402e4c80 / 0x1402e4c90 / 0x1402e4ca0` were walked to their indirect
   `jmp qword [rip+disp]` targets inside the launcher's IAT, matched against
   the imported-name table. `pefile` corroborated every name/address pair.
5. **Negative-result closure.** For each binary with zero xrefed hits,
   `data.count(name)` was additionally run to confirm genuine absence (not
   merely a missed xref).
6. **Stack-built-string sweep (driver).** Scanned for
   `C6 45 ?? ??` and `C6 85 ???????? ??` (mov byte to stack frame slot)
   sequences spelling ASCII; required ≥ 4 consecutive printable bytes to
   adjacent slots (±1). No cheat-name spelling emerged.

All byte offsets are raw file offsets. All VAs are canonical PE image VAs
(ImageBase: adll `0x180000000`, launcher `0x140000000`). Disassembly done
with Capstone 5.0.7, x86-64 mode, `detail=True`. Reproduction scripts live in
`scratchpad/scan_procs.py`, `scratchpad/scan_exes.py`,
`scratchpad/scan_fragments2.py`, `scratchpad/find_callers.py`,
`scratchpad/find_caller_context.py`.
