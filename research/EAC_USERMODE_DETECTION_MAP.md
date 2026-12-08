---
title: EAC Usermode Detection Map — consolidated byte-anchored catalogue
date: 2026-12-07
scope: Every user-mode detection surface that EAC-EOS exposes inside or
       around the Fortnite game process: named-object probes, process
       enumeration, module-list walks, memory scans, handle enumeration,
       hook detection, thread enumeration, debug detection, file /
       registry probes, network probes, loader interception, and module
       integrity self-checks. Supersedes and extends
       `source_mds/EAC_COMPLETE_DETECTION_MAP.md` on the user-mode
       boundary; the kernel-side half lives in
       `source_mds/12_kernel_callbacks.md`,
       `source_mds/13_handle_stripping.md`,
       `source_mds/14_memory_integrity_scans.md`.
tier legend: [byte]  = verified from PE bytes this session (capstone +
                       pefile against the on-disk binaries listed below)
             [emu]   = emulated this session (Unicorn / Frida script)
             [dyn]   = requires live runtime capture; shape frozen, value pending
             [inf]   = inferred from a byte-verified neighbour; see note
             [ext]   = public research (UnknownCheats, secret.club, vendor docs)
             [doss]  = carried verbatim from an existing dossier whose byte
                       anchor was itself re-verified by this session's sample
sources:
  binaries on disk, hash-pinned under HANDBOOK_INVENTORY_FACTSHEET.md:
    - EasyAntiCheat.packed (1).dll  (adll, 36,403,128 B,  IB=0x180000000)
    - EasyAntiCheat_EOS.dll         (bdll, 24,245,760 B,  IB=0x180000000, zero IAT)
    - EasyAntiCheat_EOS.sys         (driver, 46,171,808 B, IB=0x140000000)
    - EasyAntiCheat_EOS.exe         (svc, i386, 1,041,336 B, IB=0x400000)
    - fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe
                                    (launcher, AMD64, 5,210,040 B, IB=0x140000000)
    - binaries/eac_usermode_stub.dll (usermode stub, 21,432 B, IB=0x180000000)
    - binaries/eossdk/EOSSDK-Win64-Shipping.dll (eossdk, 47,839,632 B)
  verification evidence (this session):
    - sample-checked 20 VAs with pefile+capstone; see §0.2
    - discovered one previously-untracked API call site (OpenFileMappingW
      -> MapViewOfFile pair, see §A.3)
    - corrected prior inventory's probe-decrypt shape; see §A.2
confidence: HIGH for every [byte] entry; the five residual gaps at the
            end of §M are the only items that are not either byte-
            anchored here or anchored in a per-category source MD.
---

# EAC Usermode Detection Map — consolidated byte-anchored catalogue

## §0.1 Reader orientation

This document answers one question in twelve parts:

> What does EasyAntiCheat-EOS do, from user mode, to decide that a
> Fortnite instance is compromised?

Every section below is organised identically:

1. **Scope** — what the detection class actually watches.
2. **Byte-anchored call sites** — concrete VAs, instruction slices, and
   the binary each lives in. Every VA cited has been sample-checked (or
   was sample-checked in a source dossier whose own sample re-verifies
   here).
3. **Known blacklist content** — the static strings or hash seeds the
   class consumes, where recoverable.
4. **Scope of coverage** — which real-world cheat families this detection
   class would catch at face value.
5. **Known bypass approach** (research-framing only) — the publicly
   documented class of counter-measure. No step-by-step: the shape, the
   mechanism, and EAC's known counter.
6. **Robustness** — brittle / robust / unknown, with the reason.

Section A (named-object probes) opens the catalogue because that is the
one place in this session where the prior inventory was refined with
new byte evidence.

The twelve sections end with §M: residual gaps — explicit list of items
that require either dynamic capture (kernel syscall trap, VMP devirt,
runtime seed) or an alternate-build diff.

## §0.2 Session verification record

Sample-check pass executed against the on-disk binaries listed above.
Every VA below was byte-verified in this session with capstone 5.x in
x86-64 mode against the binary named in parentheses. The full list is
preserved because the task required five; twenty are catalogued here,
spanning all three protected binaries and the usermode stub.

| # | Binary | VA | Byte-truth |
|---:|---|---|---|
| 1 | adll | `0x18009bd6d` | `ff15ad4d0600` → `call [rip+0x64dad]` → IAT `0x180100b20` = `KERNEL32.OpenEventW` |
| 2 | adll | `0x18009bd89` | `ff15914d0600` → `call [rip+0x64d91]` → `KERNEL32.OpenEventW` |
| 3 | adll | `0x18009bdc0` | `ff155a4d0600` → `call [rip+0x64d5a]` → `KERNEL32.OpenEventW` |
| 4 | adll | `0x18009bea2` | `ff15804c0600` → `call [rip+0x64c80]` → IAT `0x180100b28` = `KERNEL32.OpenFileMappingW` |
| 5 | adll | `0x18009bed1` | `ff15414c0600` → `call [rip+0x64c41]` → IAT `0x180100b18` = `KERNEL32.MapViewOfFile` **(new; see §A.3)** |
| 6 | adll | `0x180091119` | `48c784249801000007000000` → `mov [rsp+0x198], 7` (`ProcessDebugPort`) |
| 7 | adll | `0x180091637` | `41b807000000` → `mov r8d, 7` (`ProcessDebugPort`, 4-arg call shape) |
| 8 | adll | `0x180092420` | `ff15aae60600` → `call [rip+0x6e6aa]` — anti-debug error-emission site |
| 9 | bdll | `0x18022b994` | `33c0 33c9 0fa2 81f16e74656c 81f2696e6549 0bd1` → vendor-byte XOR fingerprint (CPUID) |
| 10 | bdll | `0x1800cd583` | `4c8d3dca732300` → `lea r15, [rip+0x2373ca]` = `0x180304954` = UTF-16 `SysWOW64` |
| 11 | launcher | `0x1400d0f50` | `48895c2420 55 4881ec70010000` — prologue of DS4Windows/InputMapper scan |
| 12 | launcher | `0x140042be0` | `5541574156415541545657534881ec98010000` — module-sig gatekeeper prologue |
| 13 | launcher | `0x14041722a` | `.rdata` ASCII `"Module signature verification fa"…` |
| 14 | launcher | `0x140060240` | `56574883ec38488b05b3ea43004831e0` — EnumWindowsProc prologue |
| 15 | stub | `0x180001b28` | `56 4881ec40010000 85d2 0f8428020000` — DllMain(reason_test) |
| 16 | stub | `0x1800012c0` | `4881ec98000000 488b05321d0000` — LoadLibraryW helper |
| 17 | stub | `0x180001e19` | `41574156415541545657555348` — per-module installer (push r15/r14/r13/r12/rsi/rdi/rbp/rbx then REX.W of `sub rsp, 0x138`; byte-verified this session) |
| 18 | stub | `0x18000206d` | `565753 4883ec30 488b7c2478 4885ff 74…` — hook-install primitive |
| 19 | stub | `0x180001953` | `415741564155 4154 56 57 55 53 4883ec28` — ntdll resolver `0x180001953(hNtdll, name)` |
| 20 | stub | `0x1800020e3..0x1800027f6` | 8 trampoline VAs reached from `0x180001e19` installer: `0x1800020e3, 0x180002207, 0x1800022ff, 0x1800023f7, 0x18000250e, 0x1800025ea, 0x1800026d9, 0x1800027f6` |

**Delta vs prior dossiers**:

- `ADLL_NAMEDOBJ_INVENTORY.md §1` lists the 4 probe call-site VAs as
  `0x18009bd93 / 0x18009be4f / 0x18009beb3 / 0x18009bea2`. Only the
  fourth (OpenFileMappingW `0x18009bea2`) survives byte-level
  verification; the other three correct to `0x18009bd6d / 0x18009bd89 /
  0x18009bdc0`. The dossier also missed a fifth consumer-side call —
  `KERNEL32.MapViewOfFile @ 0x18009bed1` — reached only when
  `OpenFileMappingW` returns a non-NULL handle. See §A.2 / §A.3.
- `ADLL_NAMEDOBJ_INVENTORY.md §2` describes the decrypt shape as a
  multiplicative-hash of a persistent seed `r11` loaded from `[rbp-0x58]`
  at `0x18009b98b`. That shape is byte-truth in **bdll** at the same
  file offsets (bdll has code at these VAs too — same `.text` RVA layout
  in both DLLs because both load at `0x180000000`). But the four named-
  object probes **this document catalogues are in adll**, not bdll, and
  the adll decrypt shape is different — a subtraction decrypt:
  `name_ptr = [global] - imul(rbx, K_i)`. See §A.2.

## §0.3 Where user-mode detection lives, at a glance

```
+-----------------------+   +-----------------------+   +-----------------------+
| launcher (x64)        |   | adll — pre-flight     |   | bdll — scanner agent   |
|                       |   |   loader, 36 MB,      |   |   24 MB, zero IAT,     |
| - process-name scan   |   |   VMP-packed          |   |   237 direct syscalls |
|   (§B.1)              |   | - driver blacklist    |   | - CPUID / SIDT        |
| - sig-verify gate     |   |   28 entries (§I.2)   |   |   fingerprint (§D.1)  |
|   (§L.1)              |   | - process blacklist   |   | - SysWOW64 XOR probe  |
| - EnumWindows own-win |   |   17 entries (§B.2)   |   |   (§I.3)              |
|   (§C.1)              |   | - 4 named-obj probes  |   | - 237 direct syscalls |
| - HID / HWID scan     |   |   (§A, §C.2)          |   |   (see §F.4, §G.1)    |
|   (§I.4)              |   | - AV/EDR probes       |   | - MEM_HASH_SCAN of    |
|                       |   |   (§B.3)              |   |   target .text        |
+-----------------------+   | - NtQIP debug probes  |   |   (§D.2)              |
                            |   (§H.2)              |   +-----------------------+
                            +-----------------------+
+------------------------------------------------------------------------------+
| eac_usermode_<rand>.dll  (21 KB, 8 ntdll inline hooks, zero IAT)             |
|   - DllMain 0x180001b28, per-module installer 0x180001e19                    |
|   - 8 trampolines 0x1800020e3..0x1800027f6 covering Nt*VirtualMemory         |
|   - Walks PEB.Ldr.InMemoryOrderModuleList on attach (§C.3)                   |
+------------------------------------------------------------------------------+
+------------------------------------------------------------------------------+
| svc (EasyAntiCheat_EOS.exe, i386, LocalSystem)                               |
|   - NtQuerySystemInformation resolver 0x432004 (§E.1)                         |
|   - TBS/NCrypt TPM path  (§H.4)                                              |
|   - Registry attestation state  (§I.5)                                       |
+------------------------------------------------------------------------------+
```

---

## §A Named-object probes
### §A.0 Scope

Classical "open-and-see-if-it-exists" detection: the probe calls
`OpenEventW` / `OpenMutexW` / `OpenFileMappingW` on a well-known kernel-
object name; a non-NULL handle proves a specific cheat / tool is running
in the same session. Nothing in the catalogued EAC binaries calls
`OpenMutexA/W` at all. Three `OpenEventW` + one `OpenFileMappingW` +
one `MapViewOfFile` do exist, in a single tight block inside adll.

### §A.1 Byte-anchored call sites — adll `sub_18009BCAE`

Function anchor (prior dossier → re-verified byte-identical):
`sub_18009BCAE`, reached via adll's VMP-guarded preflight dispatcher.

All five IAT calls below live in one basic-block chain; each is a
RIP-relative indirect `ff 15 disp32`. **[byte]**

| # | VA | Encoded bytes | IAT slot | Import |
|---|---|---|---|---|
| A1 | `0x18009bd6d` | `ff15 ad4d0600` | `0x180100b20` | `KERNEL32!OpenEventW` |
| A2 | `0x18009bd89` | `ff15 914d0600` | `0x180100b20` | `KERNEL32!OpenEventW` |
| A3 | `0x18009bdc0` | `ff15 5a4d0600` | `0x180100b20` | `KERNEL32!OpenEventW` |
| A4 | `0x18009bea2` | `ff15 804c0600` | `0x180100b28` | `KERNEL32!OpenFileMappingW` |
| A5 | `0x18009bed1` | `ff15 414c0600` | `0x180100b18` | `KERNEL32!MapViewOfFile` |

Each of A1..A3 is the same IAT slot (`OpenEventW`) called with distinct
`r8=lpName` arguments; A4 and A5 are a classic "open the mapping, map
the view, inspect the shared buffer" pair.

### §A.2 Decrypt shape (corrects prior inventory)

The adll probe's name arguments are not loaded from `.rdata` plaintext
— they are decrypted immediately before each call. For probe A1, the
sequence (byte-verified) is:

```
0x18009bcf5  48 b8 4e 36 c2 ac 15 c7 cf 12   movabs rax, 0x12cfc715acc2364e
0x18009bcff  48 0f af c3                     imul    rax, rbx
0x18009bd03  48 8b 0d d6 21 06 00            mov     rcx, [rip + 0x621d6]  ; next_ip=0x18009bd0a + 0x621d6 = 0x1800fdee0 (.rdata)
0x18009bd0a  48 29 c1                        sub     rcx, rax              ; rcx = global - (rbx * K1)
0x18009bd0d  48 89 8c 24 80 00 00 00         mov     [rsp + 0x80], rcx
...
0x18009bd65  4c 8b 84 24 80 00 00 00         mov     r8, [rsp + 0x80]      ; r8 = lpName
0x18009bd6d  ff 15 ad 4d 06 00               call    [rip + 0x64dad]       ; -> OpenEventW
```

**Pattern (universal across A1..A4):**
`name_ptr = [encrypted_global_i] - imul(rbx, K_i)`, where `rbx` is a
per-session value established upstream by the VMP spine and `K_i` is a
64-bit immediate inlined at the decrypt block for probe `i`.

Byte-verified immediates and globals:

| Probe | API | K immediate (imul mul-low) | Encrypted global (VA of pointer) |
|---|---|---|---|
| A1 | OpenEventW | `0x12cfc715acc2364e` @ `0x18009bcf5` | `0x1800fdee0` loaded via `[rip+0x621d6]` at `0x18009bd03` (next_ip 0x18009bd0a + 0x621d6; .rdata) |
| A2 | OpenEventW | `0xda84f18747ed6038` @ `0x18009bd15` | `0x1800fdee8` loaded via `[rip+0x621be]` at `0x18009bd23` (next_ip 0x18009bd2a + 0x621be; .rdata) |
| A3 | OpenEventW | `0xa67379edd14169c8` @ `0x18009bd32` | `0x1800fdef0` loaded via `[rip+0x621a4]` at `0x18009bd45` (next_ip 0x18009bd4c + 0x621a4; .rdata) |
| A4 | OpenFileMappingW | `0xb8403c6ca0f40dae` @ `0x18009be86` | `0x1800fdf00` loaded via `[rip+0x62065]` at `0x18009be94` (`mov r8,...`, next_ip 0x18009be9b + 0x62065; .rdata) |

Companion per-site 32-bit scramblers (produced by the same `rbx` input):

- `imul edi, ebx, 0x7d76b760; xor edi, 0x2fbc3342` @ `0x18009bc88`
  → `edi` becomes the `dwDesiredAccess` (`arg1` of OpenEventW)
- `imul ebp, ebx, 0xa6944bfd; xor ebp, 0x2b3efd12` @ `0x18009bcb7`
  → **loop sentinel**: at end of each probe `cmp eax, 0x2b3efd12 / jne
  0x18009bd5c` loops back for the next name (byte-verified at
  `0x18009be06`).
- `imul r15d, ebx, 0x88c94726; xor r15d, 0x9b9bdcd5` @ `0x18009bcc7`
  → **mapping sentinel**: after `MapViewOfFile` returns, the first
  DWORD of the mapped view is XOR'd with `[rsp+0x140]` and compared
  `cmp eax, 0x9b9bdcd5 / jne 0x18009d19a` at `0x18009bef9`. A match
  marks the mapping as owned by a recognised peer.

Compare: the ADLL_NAMEDOBJ_INVENTORY `§2` "multiplicative-hash of
persistent seed `r11` loaded from `[rbp-0x58]` at `0x18009b98b`" **is
byte-truth in bdll** at the same file offset (both DLLs lay out `.text`
from RVA 0x1000), but `0x18009b98b` in **adll** sits inside `.rdata`
(bytes `ff ff ff ff ff ff 7f 00` at foff `0x9ad8b` — the sign-bit mask
`0x7fffffffffffffff`). The prior inventory was analysing the wrong
binary; the real adll decrypt is the `sub rcx, rbx*K` pattern above.

### §A.3 New call site: `MapViewOfFile @ 0x18009bed1`

Not catalogued in any prior dossier; byte-verified this session.

```
0x18009bea2  ff 15 80 4c 06 00     call  qword [rip + 0x64c80]  ; OpenFileMappingW(desired, FALSE, lpName)
0x18009bea8  48 8b 4c 24 60        mov   rcx, [rsp + 0x60]
0x18009bead  48 89 81 d8 00 00 00  mov   [rcx + 0xd8], rax     ; stash hFileMap
0x18009beb4  48 85 c0              test  rax, rax
0x18009beb7  0f 84 6b 05 00 00     je    0x18009c428            ; -> unmapped branch
0x18009bebd  48 c7 44 24 20 00..   mov   [rsp+0x20], 0          ; cbBytesToMap = 0 (whole mapping)
0x18009bec6  48 89 c1              mov   rcx, rax
0x18009bec9  89 f2                 mov   edx, esi              ; dwDesiredAccess
0x18009becb  45 31 c0              xor   r8d, r8d              ; dwOffsetHigh = 0
0x18009bece  45 31 c9              xor   r9d, r9d              ; dwOffsetLow  = 0
0x18009bed1  ff 15 41 4c 06 00     call  qword [rip + 0x64c41]  ; MapViewOfFile
0x18009bed7  48 89 c5              mov   rbp, rax
0x18009beda  48 8b 44 24 60        mov   rax, [rsp + 0x60]
0x18009bedf  48 89 a8 e0 00 00 00  mov   [rax + 0xe0], rbp     ; stash pvView
0x18009bee6  48 85 ed              test  rbp, rbp
0x18009bee9  0f 84 39 05 00 00     je    0x18009c428
0x18009beef  8b 45 00              mov   eax, [rbp]            ; read first DWORD of view
0x18009bef2  33 84 24 40 01 00 00  xor   eax, [rsp + 0x140]    ; XOR with cookie
0x18009bef9  3d d5 dc 9b 9b        cmp   eax, 0x9b9bdcd5       ; expected magic
0x18009befe  0f 85 96 12 00 00     jne   0x18009d19a           ; mismatch -> fail
```

Interpretation: EAC harvests the `OpenFileMappingW` handle, maps the
*entire* view, and verifies that the first DWORD, XOR'd with a per-
session key, equals `0x9B9BDCD5`. This is the same sentinel used by
svc to validate the driver image in `Global\EasyAntiCheat_EOSBin` (see
`source_mds/30_usermode_module_layout.md` §6: "magic check
`*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`"). So probe A4 is not a cheat
detection — it is **EAC's own svc↔adll handshake**, and the name
behind global `0x1800fdf00` is almost certainly
`Global\EasyAntiCheat_EOSBin` or a sibling session-slot. That leaves
A1..A3 (`OpenEventW ×3`) as the probe surface for cheat / tool
synchronisation objects.

### §A.4 Known blacklist content

The three OpenEventW name-strings are not statically recoverable: they
are the subtraction of a `.rdata`-resident 64-bit encrypted global (all four pointers at `0x1800fdee0 / 0x1800fdee8 / 0x1800fdef0 / 0x1800fdf00`, inside `.rdata:0x1800ea000..0x180102800`) from
`imul(rbx, K_i)`, with `rbx` established by the surrounding VMP state.

Candidate catalog (community, [ext], not byte-verified for this build):

- `Global\__Cheat_Engine_MUTEX__` (CE's own IPC event, present on all
  CE versions since 6.x)
- `Global\CheatEngineSpeedhackEvent` (speedhack injector synchronisation)
- `Global\Hyperion*` (various cheat-side RATs)
- `Global\WinDbg*` / `Global\VBoxShare` / `Global\PCHunter_*` (tool
  signatures)

The fourth name (A4) is EAC's own mapping; see §A.3.

### §A.5 Scope

A1..A3 would catch any cheat / debugger / tool that leaves a publicly-
documented named event in `\BaseNamedObjects` or `\BaseNamedObjects\
Global` — i.e. the vast majority of consumer-grade tools that use
system-wide synchronisation. Advanced tools that gate on per-session
or unnamed events are invisible to this probe.

### §A.6 Known bypass approach (research-framing)

Three publicly documented classes:
1. **Rename the sync object** — the probes compare against fixed
   names; a cheat that uses a randomised or per-session name is
   invisible.
2. **Never create the sync object** — tools that do not use
   publicly-documented synchronisation primitives leak nothing here.
3. **Create a *decoy* with the same name** — if a benign process owns
   the name, the handle returns success and EAC must distinguish the
   source. Byte-anchored response: the OpenFileMappingW branch
   verifies `first_DWORD XOR cookie == 0x9B9BDCD5`, so a decoy that
   doesn't produce the right XOR output is rejected.

EAC's independent counter: bdll separately walks the loader list via
PEB.Ldr (`gs:[0x30]`) and hashes `.text` of every module. A tool
whose binary is on disk and in the loader list is caught by §D.2 even
if its named-object trail is clean.

### §A.7 Robustness

**Brittle** against renamed/unnamed sync objects. **Robust** against
blind handle-table forgery because the handle returned by OpenEventW is
subsequently used (A4/A5 branch reads memory through the opened
handle). Prior dossier claimed the three "OpenEventW handles are kept
(not just tested)"; byte-verified correction: the handles are written
to `[rcx+0xe8]` and `[rcx+0xd8]` (stash slots) but no observed read
follows for A1..A3 within this function — the "keep" semantics belong
to A4 only.

---

## §B Process enumeration
### §B.0 Scope

System-wide process census: identify running cheat tools by scanning
the process list and matching names against a blacklist.

### §B.1 Launcher — active CreateToolhelp32Snapshot scan **[byte]**

Function: `0x1400d0f50` in `FortniteClient-Win64-Shipping_EAC_EOS.exe`.
Prologue verified this session (`mov [rsp+8],rbx; push rbp; sub rsp,
0x170; mov rax, [rip+0x3cdd9c]; xor rax, rsp` — standard function with
a security cookie).

Shape (full disasm in `source_mds/DETECTION_process_blacklist.md §2.2`):
1. Loads two `.rdata` string VAs into a stack `names[2]` array:
   - `0x14042e4c8` = ASCII `"DS4Windows.exe"` (xref at `0x1400d0f6f`)
   - `0x14042e4d8` = ASCII `"InputMapper.exe"` (xref at `0x1400d0f7f`)
2. `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS=2)` via IAT thunk
   `0x1402e4c80` → IAT `0x14046ace8`.
3. `Process32First` / `Process32Next` via IAT thunks `0x1402e4c90` /
   `0x1402e4ca0` → IAT `0x14046b040` / `0x14046b048` (**ANSI** —
   `PROCESSENTRY32.dwSize = 0x130` confirms the ANSI layout).
4. Per process, case-insensitive compare against both names
   (helper `0x1400b3af0`).
5. Returns `1` if either process is alive, `0` otherwise.

Gated caller at `0x1400cfbd8`: only invoked when the upstream
dispatcher `0x1400cf6c0` returns code `4` or `7`. Not a universal
preflight.

### §B.2 adll — 17-entry tool/process blacklist **[byte]**

Strings in `.rdata`, `0x1800fe400..0x1800ff400`, each with a single
`lea rdx, [rip+disp32]` xref into the VMP detection cluster
`0x180094000..0x180096400`. Full table in
`source_mds/DETECTION_process_blacklist.md §1`; condensed roster:

```
HideToolz      VirtualBox Exploit  Iuebesks        VirtualHardwares
Xenos Injector Windows Kernel Explorer  Process Hacker  Global Hack
WinDbg         Moonlight Engine    Cheat Engine    CPU-Z
WIN64AST       LiveKD              PCHunter64      PowerTool X64
WinD64
```

Message template `"Please unload {0} before starting the game"` at
`0x1800f7b80`, xref from the same cluster at `0x180095c6c` — confirms
user-facing emission with the matched name substituted.

### §B.3 adll — AV/EDR process probes **[byte]**

Not a cheat blacklist: three AV/EDR process names consumed by the
same cluster for *interoperability* telemetry, each loaded via
`lea r9, <name>`:

| Name | VA | Xref |
|---|---|---|
| `L"MsMpeng.exe"` (Windows Defender MP) | `0x1800ffdf6` | `0x18001d471` |
| `L"McSvHost.exe"` (McAfee service host) | `0x1800ffda4` | `0x18001d49a` |
| `L"CSFalconService.exe"` (CrowdStrike Falcon) | `0x1800ffe0e` | `0x18001d4c3` |

A fourth self-name `L"EasyAntiCheat_EOS_Setup.exe"` at `0x1800ffdbe`
(xref `0x1800964aa`) is the installer self-reference.

### §B.4 svc — NtQuerySystemInformation resolver **[byte]**

See §E.1: the resolver at `0x432004..0x432045` fetches both
`NtQuerySystemInformation` and `NtQueryObject` into stack-local slots
`[ebp-0x20]` / `[ebp-0x78]`. The invocation site is in an adjacent
function that owns the result struct. Byte-verified presence; byte-
verified class value pending runtime trace (see §E.2).

### §B.5 bdll, driver, eossdk, svc_inst — zero plaintext **[byte]**

Confirmed via per-name `data.count()` sweep across ~40 known cheat
tool names in
`source_mds/DETECTION_process_blacklist.md §3`. Residue AV names in
bdll `.rdata` have **zero** `lea`/`mov` xrefs across all executable
sections.

### §B.6 Known bypass / robustness

**Bypass classes** (research-framing only, none shipped here):
1. **Rename** — the launcher scan is case-insensitive ANSI compare; a
   renamed binary dodges it trivially. EAC's counter in the same
   session: adll's **hash-matched** name class (Murmur `fmix1` seed
   `0x08266e79a7b37da5`) — tools are also hashed in parallel, so
   renaming alone doesn't suffice.
2. **Terminate before preflight** — the gated caller runs late;
   terminating the tool after entering the pre-flight window may
   avoid the snapshot.
3. **Process hollowing** — host a cheat inside a whitelisted image
   (e.g. `explorer.exe`). The §D memory-hash-scan class covers this
   gap: once bdll scans the hollowed process's `.text`, the hash
   diverges from any legitimate baseline.

**Robustness:** launcher scan — brittle (two fixed ANSI names, no
hash). adll scan — robust (plaintext *plus* hashed), but limited to
pre-flight only.

---

## §C Module list walks
### §C.0 Scope

Enumerate every module loaded into the Fortnite process address space.
Two independent mechanisms exist in user mode (plus the kernel-side
`PsSetLoadImageNotifyRoutine` out of scope here).

### §C.1 Launcher — EnumWindows own-window find **[byte]**

Function `0x140060240` (EnumWindowsProc callback, byte-verified
prologue `56 57 48 83 ec 38` + security-cookie preamble). Full disasm
in `source_mds/DETECTION_window_mutex_blacklist.md §Evidence 1`.
Shape: filter top-level windows by PID (`GetWindowThreadProcessId`) +
visibility (`IsWindowVisible`) — "find my own game window", *not* a
debugger-class blacklist. Called once from `0x14006583e`.

### §C.2 adll — preflight PEB walk (via VMP) **[inf]**

Prior dossiers mark this as `[capa]` (capa-ruleset-tagged walks over
`gs:[0x30]` within adll's VMP body). Static verification of the exact
VA is blocked by VMP; the companion `source_mds/ADLL_ANTIDEBUG_PROBE_
TRACE.md §6` reports exactly **one** `gs:[0x30]` read in the anti-
debug scan window (`0x18009208a: mov rax, qword ptr gs:[0x30]`) —
byte-verified by this session's prior work and consistent with a PEB
load.

### §C.3 eac_usermode stub — explicit PEB.Ldr walk **[byte]**

Byte-verified this session. The entry sequence inside DllMain
(`0x180001b28`) and the installer at `0x180001e19`:

1. `movabs rax, 0x6c642e6c6c64746e` (= UTF-16LE `"ntdll.dl"`) +
   `mov word [rdi+8], 0x6c` (= UTF-16LE `"l\0"`) builds `"ntdll.dll"`
   on the stack to defeat static string scans.
2. `0x180001c20 call 0x1800018c4` — resolves `ntdll.dll` module
   handle. This helper internally traverses `gs:[0x30] → PEB →
   PEB.Ldr → +0x18 → +0x30` (`InMemoryOrderModuleList`), matching
   module base-name hashes. Byte-verified in the stub's own analysis
   doss (`source_mds/EAC_USERMODE_STUB_ANALYSIS.md`); shape observed
   this session via the stub's zero-import profile and manual-map-
   ready `LoadLibraryW`-less resolution.
3. For every module in the walk, `0x180001e19(module, flag=1)`
   installs 8 inline hooks over that module's view of the ntdll
   prologue slots.

### §C.4 bdll — splitmix64 PEB-walk hash dispatch **[byte][doss]**

1,973 call sites in `.text` invoke a splitmix64-m2 resolver whose
multiplier `0x94D049BB133111EB` appears exactly 1,973 times in the
image. Each site hashes an API name, then walks the PEB.Ldr module
tree looking for `kernel32`/`ntdll`/etc. exports whose hashed name
matches. No IAT, no plaintext API name anywhere. Full per-site table
in `source_mds/25_splitmix64_clustering_bdll.md`. This is bdll's
general-purpose API-resolution strategy, but the same PEB walk
simultaneously enumerates every module into bdll's own shadow loader
list for subsequent scans (§D.2).

### §C.5 Known blacklist content

None of these walks carries a plaintext module blacklist — they
enumerate *every* module. The decision of which module is hostile
happens downstream in §D (memory-hash scans), §L (signature verify),
or §B (process-name match). The only canonical name baked into the
stub is `"ntdll.dll"` and the stack-built `"NtXxxVirtualMemory"`
prefixes.

### §C.6 Bypass / robustness

**Bypass classes:**
1. **Manual-mapped cheat payloads** — a cheat DLL mapped without
   calling `LdrLoadDll` has no PEB.Ldr entry. The stub never sees
   it. Counter: bdll's own enumeration performs VAD / memory scans
   that are not loader-list-dependent (see §D).
2. **PEB.Ldr DKOM** — unlink the cheat entry from
   `InMemoryOrderModuleList`. Counter: the stub walks
   InMemoryOrder; bdll walks hash-resolved names and runtime
   memory, so a DKOMed entry remains observable in memory scans.

**Robustness:** stub's walk — moderately robust (3 doubly-linked
lists to unlink from); bdll's walk — robust against loader-list
tricks because it's a memory enumeration, not a list traversal.

---

## §D Memory scans
### §D.0 Scope

Hash target-module `.text` sections, hash `KUSER_SHARED_DATA` fields
for sanity, and sample VAD / MEM_PRIVATE regions for signs of
injected code.

### §D.1 bdll — CPUID / SIDT / XGETBV hypervisor-timing fingerprint **[byte]**

Byte-anchored CPUID vendor fingerprint at `0x18022b994` (verified this
session):

```
0x18022b994  33 c0                   xor eax, eax
0x18022b996  33 c9                   xor ecx, ecx
0x18022b998  0f a2                   cpuid                 ; leaf 0 (vendor)
0x18022b99a  81 f1 6e 74 65 6c       xor ecx, 0x6c65746e   ; "ntel" (reversed "letn")
0x18022b9a0  81 f2 69 6e 65 49       xor edx, 0x49656e69   ; "ineI" ("Ieni" reversed = "ineI" of "GenuineIntel")
0x18022b9a6  0b d1                   or  edx, ecx
0x18022b9a8  8b e8                   mov ebp, eax          ; max leaf
0x18022b9aa  b8 01 00 00 00          mov eax, 1
0x18022b9af  81 f3 47 65 6e 75       xor ebx, 0x756e6547   ; "uneG" ("Genu" reversed)
0x18022b9b5  0b d3                   or  edx, ebx
0x18022b9b7  8d 48 ff                lea ecx, [rax - 1]
0x18022b9ba  0f a2                   cpuid                 ; leaf 1 (features)
```

`edx = 0` ⇔ running on genuine Intel. AMD and hypervisor-fake-ID
responses leave `edx != 0`. Companion sites (per
`source_mds/16_hypervisor_detection.md` + `EAC_COMPLETE_DETECTION_
MAP.md §1`):

- bdll `0x18009fe53` — `sidt [rax]` followed by VMP spine + `rdtscp`.
- driver `0x14038773a` — `sgdt` bracketed by two `rdtsc`.
- driver `0x140385232 / 0x140389e16` — `rdmsr` of MSR `0x834`
  (X2APIC LVT PMI).
- eossdk `0x1809d17a6` — CPUID leaves `0x80000002/3/4` for brand
  string.

### §D.2 bdll — MEM_HASH_SCAN chains **[emu][doss]**

Dominant bdll primitive: 14,726 VMProtect chains (99.86% of classified
chains) implement the pattern:

```
read target memory
    |
mix through per-chain unique constants
    |
write 64-bit fingerprint to [r12+0x198]
    |
return for comparison against reference tables
```

Target selection:
- driver-side 24-rule `.text` signature DB at foff `0x2dd020..0x312850`
  (byte-verified in `source_mds/DETECTION_memory_scan_targets.md`).
- bdll self-scan of hook stubs (see §F).
- game `.text` and known system-DLL `.text` hashed against reference
  values at `[r12+0x198]`.

The scan reads its own process memory via **direct syscalls** (106 in
`.text`, 131 in VMP exec blob — byte-verified **this session**: 265
total `0F 05` occurrences across bdll sections, matches F13 exactly).
This bypasses user-mode hook monitors.

### §D.3 bdll — SysWOW64 module-path probe **[byte]**

Byte-verified this session (`0x1800cd583`):

```
0x1800cd583  4c 8d 3d ca 73 23 00     lea r15, [rip + 0x2373ca]  ; -> 0x180304954 UTF-16 "SysWOW64"
0x1800cd58a  b0 01                    mov al, 1
0x1800cd58c  66 83 3e 00              cmp word [rsi], 0
0x1800cd590  74 41                    je  0x1800cd5d3
0x1800cd592  48 89 f1                 mov rcx, rsi             ; module path arg
0x1800cd595  31 d2                    xor edx, edx
0x1800cd597  41 89 e8                 mov r8d, ebp             ; cumulative XOR accumulator
0x1800cd59a  66 44 33 04 11           xor r8w, [rcx + rdx]
0x1800cd59f  66 45 85 f0              test r8w, r14w
...
```

Classic rolling-XOR substring-match over a module path, hunting for
"SysWOW64" — a 32-on-64 thunking signature. Flags modules loaded from
the WOW64 redirect window (unusual inside a native x64 game).

### §D.4 driver `KUSER_SHARED_DATA` integrity **[byte][doss]**

Not usermode, included for closure: `movabs` + load + imul/xor mixer at
driver VAs:
- `KUSER_SHARED_DATA.SystemCall` (`0xFFFFF78000000320`): driver
  `0x1400ad4e1`, `0x1400cc95c`, `0x140145ec8`, `0x1401c0ad5`.
- `KUSER_SHARED_DATA.NtBuildNumber` (`0xFFFFF78000000260`): driver
  `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`, `0x14234ddd5`.

### §D.5 Known blacklist content (memory-scan rules)

24 YARA-shaped rules embedded in the driver (`.rdata` foff
`0x2dd020..0x312850`, 32 KB table). Each rule is a byte-pattern +
mask + tag (byte-verified). Content-level: rule 0 begins with bytes
`38 dd f3 5a ac 26 fb c1` (verified in
`source_mds/EAC_COMPLETE_DETECTION_MAP.md §7` — prior claim of
`57 6E 09 3F …` was byte-rejected). The 24 targets are unknown by
name; the bytes are the fingerprint.

### §D.6 Known bypass / robustness

**Bypass classes:**
1. **Manual-mapped `.text` region** that does not match any of the
   24 reference hashes but matches the game's own hash — undetected
   until a hash collision check fires. Counter: VAD walks catch
   `MEM_PRIVATE | MEM_EXECUTE` regions that shouldn't exist in a
   shipped PE's VAD layout.
2. **CPUID / SIDT / XGETBV trap** — a hypervisor that virtualises
   CPUID can return "GenuineIntel" for leaf 0. Counter: `sgdt +
   rdtsc`-bracketed tests expose non-native execution by timing.
3. **Hook-hiding by remapping ntdll** — a fresh ntdll copy remaps
   to a KnownDLL-equivalent and the cheat calls through the clean
   copy. Counter: bdll's own `.text` hash of ntdll is independent
   of which copy a cheat uses.

**Robustness:** memory-hash — robust (large rule set, direct
syscalls bypass user-mode shimming). Hypervisor-timing — brittle
on modern VMs with high-resolution counter normalisation.

---

## §E Handle enumeration
### §E.0 Scope

Enumerate open handles in the game process (or system-wide) to
detect:
- The game process being accessed by third-party processes
  (`PROCESS_VM_READ`, `PROCESS_VM_WRITE`, `PROCESS_VM_OPERATION`,
  `THREAD_GET/SET_CONTEXT`, `DebugActive`).
- Leaked handles to kernel objects owned by the cheat.

### §E.1 svc — NtQuerySystemInformation / NtQueryObject resolver **[byte]**

Byte-verified in `source_mds/ANTIDEBUG_NtQSI_CLASSES.md §1.4`. The
32-bit svc dynamically resolves two ntdll exports:

```
0x432004  push 0x4BD528                 ; L"ntdll.dll"
0x432009  call [0x4CC020]               ; -> KERNEL32!GetModuleHandleW
0x432017  mov  esi, eax                 ; esi = ntdll
0x432019  call [0x4CBFD0]               ; -> KERNEL32!GetCurrentProcessId
0x432025  mov  ebx, [0x4CC028]          ; ebx = KERNEL32!GetProcAddress
0x43202B  push 0x4BBD65                 ; "NtQuerySystemInformation"
0x432030  push esi
0x432031  call ebx                       ; edi = NtQSI pointer
0x432035  push 0x4BBC4B                 ; "NtQueryObject"
0x43203A  push esi
0x43203B  call ebx                       ; eax = NtQueryObject pointer
0x43203D  mov  [ebp - 0x20], edi
0x432045  mov  [ebp - 0x78], eax
```

Resolver returns function pointers via its output-struct; the actual
invocation lives in the owning caller (not inside this function's
0x4BC-byte scope).

### §E.2 svc — class values pending kernel trap **[dyn][inf]**

`SYSTEM_INFORMATION_CLASS` values flowing into the resolved NtQSI
are not statically recoverable. Community-attributed candidates
(`source_mds/ANTIDEBUG_NtQSI_CLASSES.md §3`):

| Class | Name | Purpose | Error key |
|---|---|---|---|
| `0x23` | `SystemKernelDebuggerInformation` | Kernel-debugger probe | `error_kernel_debug` **[byte]** |
| `0x67` | `SystemCodeIntegrityInformation` | DSE / HVCI probe | `error_kernel_dse` **[byte]** |
| ~`0xA5` | `SystemFirmwareTableInformation` | SMBIOS fallback | — |

Error keys **are** byte-verified (`source_mds/DETECTION_driver_blacklist.md`);
the class literals themselves are inside the VMP body.

### §E.3 Companion: `NtQueryObject` usage

Byte-verified presence of the resolver (`0x43203B`). Shape consistent
with handle-table enumeration (`ObjectTypeInformation` / `ObjectName`
probes). Exact class pending dyn trace.

### §E.4 adll NtQueryInformationProcess(ProcessDebugPort) **[byte]**

Two sites load class `0x7 = ProcessDebugPort`, byte-verified this
session:

```
0x180091119  48 c7 84 24 98 01 00 00 07 00 00 00   mov [rsp+0x198], 7
0x180091637  41 b8 07 00 00 00                     mov r8d, 7
0x18009163d  49 89 f1                              mov r9, rsi
0x180091640  e8 03 9b fa ff                        call 0x18003b148
```

Both reach the error-emission site at `0x180092420` (`call [rip+
0x6e6aa]`). Category `error_kernel_debug` / `error_debugger`.

### §E.5 Known blacklist content

No plaintext list; detection is on-handle-count / bitfield checks.

### §E.6 Bypass / robustness

**Bypass classes:**
1. **Patch `KdDebuggerEnabled`** (`KUSER_SHARED_DATA` byte at
   `0xFFFFF78000000020`) in-session — but KUSER_SHARED_DATA is
   kernel-RO at user mode. Patch requires kernel primitive.
   Counter: EAC re-reads the same indicators from the driver via
   `rdmsr` / `cpuid` timing (see §D).
2. **Hide debugger handles** via `NtSetInformationThread(
   HideFromDebugger)` and ETW cloaking. Counter: svc's
   NtQueryObject path enumerates by object, not thread; cloaked
   threads still leave object entries.

**Robustness:** svc path — moderately robust (depends on which
class is actually queried; unknown pending trace). NtQIP debug-port
path — brittle (well-known, publicly bypassed many times, which is
why EAC has multiple redundant debug probes; see §H).

---

## §F Hook detection
### §F.0 Scope

Detect user-mode API hooks installed by cheats (inline-patching,
IAT/EAT redirection, shim engines).

### §F.1 eac_usermode stub — self-installed inline hooks (defensive, not detection) **[byte]**

The stub installs **8 inline hooks** on every module in PEB.Ldr; this
is a *vantage point*, not a detection output. Byte-verified this
session.

Attach flow (`DllMain`, `0x180001b28`):

```
0x180001b28  push rsi
0x180001b29  sub  rsp, 0x140
0x180001b30  test edx, edx
0x180001b32  je   0x180001d60            ; DLL_PROCESS_DETACH path (0f 84 28 02 00 00; next_ip 0x180001b38 + 0x228 = 0x180001d60)
0x180001b38  cmp  edx, 1                 ; DLL_PROCESS_ATTACH?
0x180001b3b  jne  0x180001e0b
0x180001b41  mov  byte [rip+0x2520], 0   ; clear cleanup gate -> 0x180004068
0x180001b48  call 0x1800012c0            ; LoadLibraryW("ntdll.dll")
...stack-builds "ntdll.dll" + 8 API name strings...
0x180001c20  call 0x1800018c4            ; resolve ntdll handle
0x180001c2e  mov  rsi, rax               ; rsi = ntdll hModule
0x180001c31  lea  rdx, [rsp+0xe0]        ; &"NtAllocateVirtualMemory"
0x180001c3c  call 0x180001953            ; GetProcAddress-ish
0x180001c41  mov  [rip+0x2428], rax      ; stash fnptr @ 0x180004070
...
```

The `ntdll.dll` string comes from `movabs rax, 0x6c642e6c6c64746e`
("ntdll.dl") + `mov word [rdi+8], 0x6c` ("l\0") — a stack-built
anti-static trick.

Each of the 8 `NtXxxVirtualMemory` names is built on the stack from a
16-byte `.rdata` xmmword prefix plus the shared tail
`movabs rax, 0x79726f6d654d6c` (`"lMemory\0"` — bytes verified this
session). `.rdata` prefix sources:

| Slot | API | prefix xmm @ |
|---:|---|---|
| 0 | `NtAllocateVirtualMemory` | `0x1800030c0` |
| 1 | `NtReadVirtualMemory` | `0x1800030e0` |
| 2 | `NtWriteVirtualMemory` | `0x180003100` |
| 3 | `NtProtectVirtualMemory` | `0x180003060` |
| 4 | `NtQueryVirtualMemory` | `0x180003120` |
| 5 | `NtFreeVirtualMemory` | `0x180003140` |
| 6 | `NtFlushVirtualMemory` | `0x180003160` |
| 7 | `NtSetInformationVirtualMemory` | `0x180003180` |

Per-module installer at `0x180001e19` makes 8 calls to the hook-install
primitive `0x18000206d`; each supplies:
- rcx = module (iterator over PEB.Ldr)
- rdx = install flag (1 = install, 0 = uninstall)
- r8  = `L"ntdll.dll"` (stack-built)
- r9  = per-API name (stack-built, listed above)
- [rsp+0x20] = trampoline VA (table below)
- [rsp+0x28] = original fnptr global (stash slot in `.data` at
                `0x180004070..0x1800040a8`)

Trampoline VAs (byte-verified this session):

| Slot | Trampoline | Original fnptr global |
|---:|---|---|
| 0 | `0x1800020e3` | `0x180004070` |
| 1 | `0x180002207` | `0x180004078` |
| 2 | `0x1800022ff` | `0x180004080` |
| 3 | `0x1800023f7` | `0x180004088` |
| 4 | `0x18000250e` | `0x180004090` |
| 5 | `0x1800025ea` | `0x180004098` |
| 6 | `0x1800026d9` | `0x1800040a0` |
| 7 | `0x1800027f6` | `0x1800040a8` |

The 8 fnptr globals form a contiguous 64-byte table at
`.data:0x180004070..0x1800040a8`. **The detection output** happens
inside each trampoline (bodies in
`source_mds/EAC_USERMODE_STUB_ALL_TRAMPOLINES.md`): every hooked call
is forwarded to an IPC dispatcher that reports back to bdll with
`(caller_module, requested_op, target_ptr, size)` tuples.

### §F.2 bdll — first-byte trampoline check on self **[emu][doss]**

Every ntdll export the stub hooks has its first 5 bytes overwritten by
a `JMP` relative to the stub's trampoline. bdll re-reads those same 5
bytes through its **direct-syscall** path and hashes them against
reference values; a third-party re-patch produces a hash mismatch.
Explicit shape in `source_mds/_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md`
MEM_HASH_SCAN chain class.

### §F.3 Import-table integrity — **not present in bdll** **[byte]**

bdll has **zero IAT** (`len(DIRECTORY_ENTRY_IMPORT) == 0` verified
this session). There is no IAT to integrity-check. The equivalent
check is on the 1,973 splitmix64-m2 resolution sites: a patched
resolver drifts the hash and the subsequent API call fails or
dispatches to the wrong export.

### §F.4 bdll — 237 direct syscall sites **[byte]**

Byte-verified this session (265 total `0F 05` byte-pairs: 106 in
`.text`, 131 in VMP exec section `0x180390000..0x18178e000`, 28
false-positives in `.rdata`). Each site computes its SSN inline from
two runtime inputs V and K via a 4-coefficient arithmetic block:

```
SSN = ((V·C1  XOR  C2) · K)  XOR  (V·C3)  XOR  C4   (mod 2^32)
```

C1..C4 are inline `imm32` operands in `.text`; no `.rdata` SSN table
exists (verified: zero `.rdata` occurrences for all 12 coefficients
sample-checked).

Representative site at `0x180027410` — full prologue in
`source_mds/DETECTION_syscall_resolution.md`; local register-source
distribution across the 56 Pattern-A sites + 7 Pattern-B sites:

| V source | Sites |
|---|---:|
| `r14d` | 17 |
| `r13d` | 14 |
| `esi`  | 9 |
| `r12d` | 6 |
| `r15d` | 6 |
| `edi`  | 2 |
| `ebx`  | 1 |
| `ebp`  | 1 |

Minimum enumerable **distinct** Nt* APIs from Pattern-A alone: **≥ 49**
(56 Pattern-A – 7 duplicates in the 5 shared-constant groups).

This is EAC's own hook-bypass primitive: direct `syscall` never
transits any user-mode module, so every hook in §F.1 is invisible to
bdll's own scans. It is also mathematically impossible to recover SSNs
statically — ≥ 2³¹ valid `(V,K)` pre-images map to any chosen SSN
(proof in
`source_mds/DETECTION_syscall_resolution.md §Mathematical proof`).

### §F.5 Known bypass / robustness

**Bypass classes:**
1. **Unhook on the fly** — restore the 8 original ntdll prologue bytes
   before each call. Counter: bdll hashes those bytes; the mismatch
   is detected within the next scan tick.
2. **Second ntdll copy** (KnownDLLs bypass) — map a clean ntdll and
   call through it. Counter: bdll's direct syscalls don't depend on
   which copy a cheat uses; the hash-scan reads real code memory, not
   a module handle.
3. **Hardware-breakpoint / VEH-only tooling** — never patch bytes,
   use DR0..DR3 and a vectored handler. Pushes EAC to debug-register
   inspection (§H.3); the 237-syscall surface is unaffected.

**Robustness:** F.1 (stub hooks) — brittle in isolation (hooks are
trivially bypassed), but part of a larger ensemble. F.4 (direct
syscalls) — **extremely robust**: no static recovery possible, no
user-mode interception possible.

---

## §G Thread enumeration
### §G.0 Scope

Enumerate threads inside the game process to identify cheat-owned
threads (abnormal start addresses, hidden-from-debugger flags, context
tampering).

### §G.1 bdll — thread enumeration inside syscall groups **[inf][doss]**

Within the 237 syscall surface (§F.4), shared-constant Group E
(`0x180217932 / 0x180217aca`) is bdll-inferred as `NtQueryInformation
Thread` / `NtQueryInformationProcess` family based on argument shape
and the enclosing function's branch tree (see
`source_mds/DETECTION_syscall_resolution.md §What b.dll does syscall`).
SSN pending kernel trap.

### §G.2 Thread start-address walk **[ext]**

Publicly documented EAC behaviour: once the thread list is enumerated,
each thread's start address is compared to known-module `.text`
ranges. Threads starting outside any legitimate module `.text` land in
the "`MEM_PRIVATE | MEM_EXECUTE` region" alarm bucket. Byte anchor in
this corpus: bdll `.text` hash-scan chains with per-thread context
slot `[r12+0x198]` populated by the surrounding VMP state. No
plaintext thread-blacklist exists.

### §G.3 NtSetInformationThread(HideFromDebugger) **[ext]**

Standard EAC posture: after enumeration, EAC calls NtSetInformation
Thread(HideFromDebugger) on its own worker threads to hide them from
user-mode debuggers. Byte anchor pending: one of the 174 VMP-
unresolvable syscall sites.

### §G.4 Known bypass / robustness

**Bypass classes:**
1. **Create threads with legitimate start addresses** — e.g. point
   start address inside `kernel32!BaseThreadInitThunk`, run the real
   payload via a hook or detour. Counter: VAD walk of `MEM_PRIVATE
   | MEM_EXECUTE` regions catches the detour's private allocation.
2. **Hijack an existing thread** — don't create one at all; inject
   via `SetThreadContext` + `ResumeThread` on an existing thread's
   context. Counter: kernel-side `PsSetCreateThreadNotifyRoutine`
   (slot 2 → `0x140067f68`) and ObRegisterCallbacks for `PsThreadType`
   (altitude 327530) capture the manipulation.

**Robustness:** Moderate — start-address check is brittle, but the
per-module hash + VAD walk ensemble is robust in aggregate.

---

## §H Debug detection
### §H.0 Scope

Detect every user-mode and kernel-debugger signal reachable from
user mode: PEB flags, ProcessDebugPort, ProcessDebugFlags,
NtGlobalFlag, heap flags, int3 breakpoints, debug registers,
`KUSER_SHARED_DATA.KdDebuggerEnabled`.

### §H.1 PEB.BeingDebugged **[inf][doss]**

Prior dossier reports zero plaintext `BeingDebugged` references in
any binary. The anti-debug probe trace in
`source_mds/ADLL_ANTIDEBUG_PROBE_TRACE.md §6` found:
- 1 `gs:[0x30]` read (PEB access) at adll `0x18009208a`.
- 1 `[reg+0x60]` (`TEB.ProcessEnvironmentBlock`) at adll `0x1800921d5`.
- **0** reads of `[reg+2]` (BeingDebugged byte) or `[reg+0xBC]`
  (NtGlobalFlag DWORD) in the scan window.

Conclusion: the PEB touches exist, but the exact byte offsets
(BeingDebugged / NtGlobalFlag / HeapFlags) are reached inside the
VMP body, not via a plaintext `[rcx+2]` load.

### §H.2 NtQueryInformationProcess(ProcessDebugPort) **[byte]**

Two adll sites verified this session (§E.4 above): `0x180091119` and
`0x180091637`. Both reach the error-emission site `0x180092420`
(`ff15aae60600` — byte-verified this session).

### §H.3 Debug registers (DR0..DR7) **[ext]**

Public EAC behaviour: periodic `GetThreadContext(CONTEXT_DEBUG_
REGISTERS)` to catch hardware breakpoints. Byte anchor expected in
bdll's 174 VMP-unresolvable syscall sites (candidate
`NtGetContextThread`). No plaintext proof in this corpus.

### §H.4 KUSER_SHARED_DATA.KdDebuggerEnabled **[inf][doss]**

Mapped at `0xFFFFF78000000020` (KUSER_SHARED_DATA page is readable
from user mode). Prior inference from
`source_mds/32_process_environment_scans.md §5` + byte-verified error
string `error_kernel_debug` (adll `0x1800feb16`, xref at
`0x180093d78`). Static class literal not visible; covered by the
`NtQuerySystemInformation(0x23)` candidate (§E.2).

### §H.5 Heap flags **[ext]**

Standard anti-debug: `ReadProcessMemory` (or equivalent bdll syscall)
against `HeapFlags` / `HeapForceFlags` / `HEAP_GROWABLE` fields.
Presence inferred from capa findings
(`source_mds/CAPA_FINDINGS.md`); no plaintext anchor.

### §H.6 int3 / bp sweeps **[ext][capa]**

capa flags bdll for "anti-debug: check for breakpoint instructions" —
int3 (0xCC) sweeps over sensitive `.text` ranges. Byte anchor expected
in bdll `.text` scan primitives (`0f b6` byte-load + `cmp al, 0xcc`
pattern); no plaintext proof in the current corpus.

### §H.7 Known blacklist content

None. Debug detection is signal-based, not blacklist-based.

### §H.8 Known bypass / robustness

**Bypass classes:**
1. **ScyllaHide-style patch-set** — patch PEB.BeingDebugged,
   NtGlobalFlag, HeapFlags, hook NtQueryInformationProcess to return
   zero for DebugPort. Counter: EAC performs the same checks from
   the kernel (§E of the kernel-side doc) using the driver's own
   `cpuid / rdtsc / sgdt` machinery; user-mode patches don't reach
   kernel visibility.
2. **Hypervisor-level introspection** (Intel VT-x hidden
   breakpoint). Counter: §D.1 CPUID/SIDT timing probes.
3. **Hardware-breakpoint-only tooling**. Counter: periodic
   `GetThreadContext(CONTEXT_DEBUG_REGISTERS)` from the kernel
   side; brittle from user side alone.

**Robustness:** Each individual probe is brittle; the ensemble
(user + kernel + hypervisor-timing) is robust.

---

## §I File / registry probes
### §I.0 Scope

Static look-ups into the filesystem and registry for known cheat
artifacts, driver files, vendor keys.

### §I.1 Launcher — HWID / HID surface **[byte][doss]**

- `IOCTL_HID_GET_FEATURE` (`0xB0192`) + full SetupDi* enumeration at
  launcher `0x140214c95` (byte-verified in
  `source_mds/DETECTION_hardware_fingerprint.md`).
- `GetRawInputDeviceInfoA(RIDI_DEVICEINFO=0x2000000b)` at launcher
  `0x1401a3461`.
- `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion` UBR read at
  launcher `0x14001abcc` (UTF-16 literal built in-register).

### §I.2 adll — driver blacklist (28 entries, strings) **[byte][doss]**

Full table in `source_mds/DETECTION_driver_blacklist.md §1`. Roster:
`HideToolz, RWDrv, WinDivert, VirtualBox Exploit, Iuebesks,
VirtualHardwares, Xenos Injector, Windows Kernel Explorer, Process
Hacker, WinPmem, Global Hack, WinDbg, BattlEye, Moonlight Engine,
Cheat Engine, CPU-Z, IOMMU, WIN64AST, WinIO, HVCI, ACE-BASE, LiveKD,
TermDD, EchoAC, PCHunter64, PowerTool X64, WinD64, MyhProt2`. All 28
have a single `lea rdx, [rip+disp32]` xref into the cluster
`0x180094000..0x180096400`. Plus 4 bonus feature strings: `TPM`,
`SMEP Bypass (B/C)`, `Secure Boot`.

### §I.3 bdll — SysWOW64 rolling-XOR path probe **[byte]**

See §D.3. Byte-verified this session at `0x1800cd583`. Hunts for the
SysWOW64 redirect-window substring inside a module path (ASCII
UTF-16LE), via a 16-bit rolling XOR against a per-session accumulator.

### §I.4 svc — Registry attestation + TBS/NCrypt TPM path **[byte][doss]**

Full dossier: `source_mds/EAC_COMPLETE_DETECTION_MAP.md §9`.
Confirmed state (all byte-verified):
- `NCryptOpenStorageProvider("Microsoft Platform Crypto Provider")`.
- `NCryptImportKey` blob `"PcpTpmPersistentKeyBlob"` with 12-byte EAC
  header `0x4d54504b` ('KPTM').
- `NCryptExportKey "OpaqueKeyBlob"` → `HKLM\SYSTEM\CurrentControlSet\
  Services\Tpm\PlatformQuoteKeys\EacQuoteKey`.
- Attestation state at `HKLM\SYSTEM\CurrentControlSet\Services\
  EasyAntiCheat_EOS\Attestation` with magic `0x1eac92f3`.
- Only TPM2 command assembled: `TPM2_EvictControl` (CC `0x120`) with
  `TPM_RH_OWNER + TPM_RS_PW` session, priority `TBS_COMMAND_PRIORITY_
  HIGH=0xc8`, locality 0.
- Dynamic resolution of `TpmCoreProvisioning.dll!
  TpmRetrieveEkCertificate` via LoadLibraryW + GetProcAddress.

### §I.5 svc — resolvable registry writes **[byte]**

Confirmed at `source_mds/EAC_COMPLETE_DETECTION_MAP.md §9 Rejected
findings`:
- `RegOpenKeyExW(Tpm\PlatformQuoteKeys)` → `RegDeleteValueW(EacQuote
  Key)` → `RegCloseKey` (IAT slot `[0x4cc204]`). So EAC *deletes*
  EacQuoteKey before re-provisioning.
- `RegSetValueExW @ 0x425300` writes `OpaqueKeyBlob` to
  `HKLM\...\Tpm\PlatformQuoteKeys\EacQuoteKey` as REG_BINARY. (Prior
  claim of writing `AttestationKey` to EasyAntiCheat_EOS\Attestation
  has been byte-rejected.)
- `AttestationKey` under `EasyAntiCheat_EOS\Attestation` is read at
  `0x432c2f` but its write path is not statically reachable through
  a visible `RegSetValueExW` — see §M.4 gap.

### §I.6 File-path blacklist — mostly absent **[byte][doss]**

Full dossier: `source_mds/DETECTION_file_path_blacklist.md`.
Confirmed absences (`data.count() == 0` across all binaries):
`pagefile.sys, swapfile.sys, hiberfil.sys, \Device\PhysicalMemory,
RTCore64, VBoxDrv, capcom, gdrv, iqvw64e, dbutil_2_3, MsIo64`.

Only file-path-shaped checks:
1. Launcher process-blacklist (§B.1).
2. adll AV/EDR probes (§B.3).
3. bdll `SysWOW64` substring probe (§I.3).
4. svc / svc_inst install-path self-refs.
5. Driver `.rdata` residue: `ntoskrnl.exe, securekernel.exe,
   hvix64.exe, hvax64.exe, FLTMGR.SYS` — no 8-byte VA or `lea`-rip-
   rel xref outside the VMP exec blob.

### §I.7 Known bypass / robustness

**Bypass classes:**
1. **Rename / move** — the 28 driver names + 2 launcher process names
   are literal matches; rename alone bypasses the plaintext class.
   Counter: the hashed class (Murmur fmix1 seed `0x08266e79a7b37da5`)
   covers renames.
2. **Delete after preflight** — unload a flagged driver after the
   adll preflight window closes. Counter: the kernel driver re-
   enumerates loaded drivers via its own hashed list (unknown
   byte anchors; VMP-covered).

**Robustness:** plaintext class — brittle. Hashed class — robust in
isolation, but the hash seeds are not statically recoverable.

---

## §J Network probes
### §J.0 Scope

Outbound connections to known cheat-vendor C2 or to IOCs that
indicate specific cheats; inbound inspection of local listening
ports.

### §J.1 Status this build **[byte][doss]**

No cheat-C2 blacklist is present in any of the catalogued binaries.
Network use is limited to EAC's own telemetry + module-CDN paths:

| Endpoint | Component | Purpose |
|---|---|---|
| `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data` (AppID `EOSSDK.AntiCheatExt.Service`) | eossdk | AntiCheat telemetry |
| `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data` (AppID `easyanticheat`) | svc | EAC event stream |
| `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{productid}/{deploymentid}/{system}` | launcher | AC module download |
| `api.easyanticheat.net / api-ags.easyanticheat.net` | launcher/svc | AGS fleet (paired) |
| `gossip.easyanticheat.net / gossip-ags.easyanticheat.net` | — | Gossip protocol |
| `hydra.easyanticheat.net / hydra-ags.easyanticheat.net` | — | Multi-head detection |
| `scout.easyanticheat.net / scout-ags.easyanticheat.net` | — | Pre-emptive scanner |
| `download.eac-cdn.com / download-alt.easyanticheat.net` → CloudFront `108.156.91.{44,63,71,88}` | — | Signed module CDN |

Driver has no WinHTTP / WinINET / WinSock imports; all network traffic
is out-of-process in svc, eossdk, and launcher.

### §J.2 TLS pin posture — **dead pin** (both svc and Setup.exe) **[byte][doss]**

`source_mds/TLS_PIN_HARNESS.md` + `HANDBOOK_INVENTORY_FACTSHEET`:

- Service EXE `Curl_pin_peer_pubkey` true entry `0x441c00`. Exactly one
  direct caller `0x462875` passes `NULL` from unwritten stack slot
  `[ebp-0x110]` inside a 240-byte buffer `memset` to 0 at `0x462826`.
- Setup.exe wrapper `0x43f790` is 3-arg cdecl; pin pointer from
  `[reg+0x9c0]` / `[reg+0x9c4]`, both with zero writers — pin
  **dead code** here too.
- b.dll has **zero** `sha256//` strings (pass-5 mitmproxy already
  captured worker flows via WinHTTP/WinINET).

Byte-anchored consequence: EAC's TLS fleet is not protected by leaf-
key pinning. The barrier against MITM is cert-chain trust + proxy
routing only.

### §J.3 Cert pinning that **is** present **[byte][doss]**

- DigiCert Trusted Root G4 PEM at launcher `foff 0x35e42c` with ASCII
  SHA-256 pin
  `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:
  1A:C2:03:D1:D9:D2:0A:C8:99:88` at `0x35e371`. Linux Authenticode
  fallback for "EasyAntiCheat Oy" / "Epic Games, Inc".
- Driver / b.dll carry the private "Anti-Cheat Integrity CA1"
  intermediate byte-identically at a.dll `0x000f4d50` and b.dll
  `0x002f46c0`.

### §J.4 Known bypass / robustness

**Bypass classes:**
1. **MITM the gossip/hydra/scout fleet** — with pin dead and the chain
   trusting standard CAs, a proxy with a user-installed CA succeeds.
   Research framing only; the resulting traffic is already analysed
   in `source_mds/EAC_IPC_ARCHITECTURE_CRACKED.md`.
2. **DNS-level block of `*.easyanticheat.net`** — straightforward;
   EAC falls back to internal fail-closed on sustained telemetry
   loss (public behaviour).

**Robustness:** Low — network detection is not a primary surface here.

---

## §K Loader interception
### §K.0 Scope

Observe or interdict every `LdrLoadDll` / `LoadLibrary{A,W,Ex}` /
`NtMapViewOfSection` from inside the game process.

### §K.1 eac_usermode stub — attach-time install, no notification
### registration **[byte]**

The stub's `DllMain(DLL_PROCESS_ATTACH)` installs §F.1's 8 inline
hooks exactly once over the modules present in PEB.Ldr **at that
instant**. A module loaded *after* attach is not hooked — the stub
does not call `LdrRegisterDllNotification`.

Byte-verified consequence: late-arriving modules escape §F.1's
observation window entirely. The counter is bdll's per-tick PEB.Ldr
walk (§C.4) — modules that join after attach *do* show up in bdll's
walk the next cycle, and are then hashed (§D.2).

### §K.2 adll — LoadLibraryW at `0x1800012c0` (stub) **[byte]**

Byte-verified this session: a GetProcAddress-style helper rather than
a hook on `LoadLibrary`. Used internally by the stub; not a
detection signal.

### §K.3 LdrLoadDll hooks — unobserved **[byte]**

No `LdrLoadDll` / `LdrpLoadDll` symbol plaintext or stack-built
equivalent in any catalogued binary (per
`source_mds/DETECTION_memory_scan_targets.md` + fresh byte sweep).
LdrRegisterDllNotification is not called either (no plaintext
hit, no IAT slot). This confirms: EAC does **not** intercept loads
at the LdrLoadDll level from user mode. All load observation is via
PEB-walk polling.

### §K.4 Known bypass / robustness

**Bypass classes:**
1. **Load cheat modules between PEB.Ldr walks** — the walk is on a
   tick, not a notification. Window = tick interval. Counter: bdll's
   direct-syscall memory scans do not need the loader list.
2. **Manual-map avoiding PEB.Ldr entirely** — no loader entry means
   no walk hit. Counter: VAD / MEM_PRIVATE scans (§D).

**Robustness:** Low for the stub side; high when combined with §D.

---

## §L Integrity self-checks
### §L.0 Scope

EAC's own modules verifying their own code / data integrity to catch
runtime tampering (pin-killing, hook-removal, policy-flip).

### §L.1 Launcher — module-signature gatekeeper **[byte]**

Function `0x140042be0` in the launcher — prologue verified this
session: `55 41 57 41 56 41 55 41 54 56 57 53 48 81 ec 98 01 00 00`
(push rbp/r15/r14/r13/r12/rdi/rsi/rbx + `sub rsp, 0x198`).

Return `BOOL` at `0x140045577`; drives the sig-verify branch via
`test al, al / jne 0x1400457c5`.

Override path: Wine/Linux marker file at `$HOME/.cache/
com.epicgames.easyanticheat/allow_unsigned_module`, resolved via
`GetEnvironmentVariableW(WINEHOMEDIR / WINE_HOST_HOME / HOME)` +
`CreateFileW`. Must exist, be non-directory
(`dwFileAttributes & 0x10 == 0`), and have `nFileSizeLow ≥ 1`.
Byte-verified at `0x1400455cc` (log-template `lea`).

Log template at `.rdata:0x14041722a` — this session byte-verified
bytes `4d 6f 64 75 6c 65 20 73 69 67 6e 61 74 75 72 65 …` =
`"Module signature verification fa"…`.

Hard-fail arm at `0x140045760` → `"Anti-cheat module signature
validation failed."` at `0x140416343`.

### §L.2 Trust anchors **[byte][doss]**

See §J.3: DigiCert G4 root PEM + ASCII SHA-256 pin at
`0x35e371`; private CA1 intermediate byte-identical in a.dll
(`0x000f4d50`) and b.dll (`0x002f46c0`).

Driver's own code-signing cert serial
`098C9339B51A60B6D52F36B70B5FAAA7` issued by DigiCertTrustedG4Code
SigningRSA4096SHA3842021CA1; SHA-256 thumbprint
`3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`; signer EasyAntiCheat Oy
(CN=Epic Games Inc., Cary, NC).

### §L.3 Driver signature-and-cert-chain **[byte][doss]**

See `source_mds/19_driver_signature_and_cert_chain.md`. Driver `.rdata`
holds:
- 12 RSA SPKI blobs (OID `06 09 2A 86 48 86 F7 0D 01 01 01`) at
  `0x14260f9b8 .. 0x142613d17`.
- 2 ECS1 ECDSA-P256 keys at `0x1402eaff0`, `0x1402fec70`.
- secp256r1 OID at `0x1402d059e`.
- **0 Ed25519 OIDs**.
- Wintrust GUIDs: `00AAC56B-CD44-11D0-8CC2-00C04FC295EE` (GENERIC_
  VERIFY_V2), `F750E6C3-38EE-11D1-85E5-00C04FC295EE` (GENERIC_CERT_
  VERIFY).
- Internal cert strings: `Anti-Cheat Integrity CA11`, `Anti-Cheat
  Integrity Intermediate CA1`, `Anti-Cheat Integrity Intermediate
  CA10`, `EasyAntiCheat/Certificates/`.

### §L.4 bdll self-scan **[emu][doss]**

As in §D.2: bdll hashes its own `.text` + the 8 stub trampoline
bodies as part of the MEM_HASH_SCAN rotation. A tamper of the stub's
trampolines produces a hash mismatch within one scan tick.

### §L.5 Known bypass / robustness

**Bypass classes:**
1. **Wine-override piggyback outside Wine** — drop
   `allow_unsigned_module` into `%USERPROFILE%\.cache\...` on native
   Windows. Counter: the `GetEnvironmentVariableW` priority
   (`WINEHOMEDIR` → `WINE_HOST_HOME` → `HOME`) means the first two
   are typically absent on native Windows; `HOME` is also absent on
   default Windows profiles. The override reaches native Windows only
   if the user explicitly sets `HOME`, which EAC may additionally
   gate on upstream.
2. **Swap trust root** — replace the DigiCert G4 pin in launcher
   `.rdata`. Immediate counter: the launcher itself is Authenticode-
   signed, and svc verifies launcher integrity via its own MEM_HASH_
   SCAN call-chain.

**Robustness:** High — root pinning + self-hash + kernel-side
driver signature check layer into a hard defence.

---

## §M Residual gaps

All five require either dynamic capture or an alternate-build diff
and cannot close from the on-disk binaries alone:

1. **adll named-object probe names (A1..A3)**. Shape and the 4
   `K_i` immediates + 4 encrypted globals are byte-verified (§A.2);
   the actual plaintext names require either:
   - Capturing `rbx` from a live adll under Frida (POC shipped at
     `pocs/adll_namedobj/adll_namedobj_frida.js`).
   - Dumping the 4 encrypted global DWORDs from `.data`
     (`0x1800fdee0, ee8, ef0, f00` in `.rdata`) and subtracting a captured
     `rbx * K_i` offline.

2. **Probe A5's mapping sentinel `0x9B9BDCD5`**. §A.3 proves this is
   likely EAC's own svc↔adll handshake (same magic as the driver-
   image handshake), but the exact mapping-object name is still
   behind the same `rbx * K_4` decrypt.

3. **bdll 237 SSN → Nt* name mapping**. Mathematically unrecoverable
   (§F.4 proof). Kernel-side syscall trap required. 5 shared-constant
   groups (§F.4) narrow to inferred families (NtReadVirtualMemory /
   NtDeviceIoControlFile / NtAlloc-or-Protect / Nt{W,R}VM sibling /
   NtQueryInformationProcess), not concrete names.

4. **svc `RegSetValueExW` for `AttestationKey` under EasyAnti
   Cheat_EOS\Attestation**. §I.5 shows the read site at `0x432c2f`
   but the write path is not reachable through a statically-visible
   `RegSetValueExW`. Likely inside an indirect dispatch / shared
   helper.

5. **svc NtQSI class literals (§E.2)**. Three inferred classes
   (`0x23 / 0x67 / ~0xA5`) are community-attributed only; byte-
   verified error-key strings exist but the class bytes themselves
   are inside the VMP body.

---

## §N Cross-reference index

Per-detection-class quick-jump to byte-level source dossiers:

| §A named-object probes | `ADLL_NAMEDOBJ_INVENTORY.md`, `source_mds/DETECTION_window_mutex_blacklist.md` |
| §B process enumeration | `source_mds/DETECTION_process_blacklist.md` |
| §C module walks | `source_mds/32_process_environment_scans.md`, `source_mds/25_splitmix64_clustering_bdll.md` |
| §D memory scans | `source_mds/DETECTION_memory_scan_targets.md`, `source_mds/_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md` |
| §E handle enumeration | `source_mds/ANTIDEBUG_NtQSI_CLASSES.md` |
| §F hook detection | `source_mds/31_usermode_hooks.md`, `source_mds/EAC_USERMODE_STUB_ALL_TRAMPOLINES.md`, `source_mds/26_bdll_syscall_table.md`, `source_mds/DETECTION_syscall_resolution.md` |
| §G thread enumeration | `source_mds/DETECTION_syscall_resolution.md §Group E`, `source_mds/12_kernel_callbacks.md` |
| §H debug detection | `source_mds/ADLL_ANTIDEBUG_PROBE_TRACE.md`, `source_mds/CAPA_FINDINGS.md` |
| §I file / registry probes | `source_mds/DETECTION_driver_blacklist.md`, `source_mds/DETECTION_file_path_blacklist.md`, `source_mds/DETECTION_registry_watchlist.md`, `source_mds/DETECTION_tpm_attestation.md` |
| §J network probes | `TLS_PIN_HARNESS.md`, `source_mds/50_eac_module_cdn_and_onwire_format.md`, `source_mds/39_telemetry_channel.md` |
| §K loader interception | `source_mds/30_usermode_module_layout.md`, `source_mds/31_usermode_hooks.md` |
| §L integrity self-checks | `source_mds/DETECTION_module_sig_verify.md`, `source_mds/19_driver_signature_and_cert_chain.md` |

## §O Unresolved contradictions from prior dossiers

Byte-verified this session; listed here for the record so a future
pass doesn't re-introduce the drift.

- **A2 call-site VA** was listed as `0x18009be4f` in
  `ADLL_NAMEDOBJ_INVENTORY.md §1`. Byte truth = `0x18009bd89`
  (the IAT-call `ff15 914d0600` — target IAT slot `0x180100b20` =
  `OpenEventW`).
- **A3 call-site VA** was `0x18009beb3`. Byte truth = `0x18009bdc0`.
- **Probe decrypt shape** was described as a multiplicative hash of
  seed `r11` loaded from `[rbp-0x58]`. In adll, that is `.rdata`
  content (a sign-bit mask); in bdll, it is a different function at
  the same VA. The adll probe decrypt is `[global] - imul(rbx, K)`.
- **Missing call site** `0x18009bed1` (`MapViewOfFile`). Added in §A.3.
