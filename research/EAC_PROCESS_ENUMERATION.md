---
title: EAC Process / Handle / Thread / Window / Service Enumeration — Full Surface Map
layer: cross-layer (launcher + a.dll + b.dll + driver + svc + EOSSDK)
status: final
last_updated: 2026-12-07
scope: >
  Every path EAC uses to enumerate OR inspect objects outside the
  protected game process: processes, handles, threads, windows, services,
  modules, drivers. Byte-anchored where plaintext survives; pbrules-
  pointed where strings are encrypted. Includes per-call-site VA
  listings, bypass surface analysis, and emulation recipes.
---

# EAC Process Enumeration — Full Surface Map

## Overview

EAC does not run as a single scanner. Process-enumeration behaviour is
smeared across five layers, each with its own API surface, trust model,
and bypass cost:

| Layer | Binary | ImageBase | API style | Bypass cost |
|-|-|-|-|-|
| L0 | launcher (`FortniteClient-Win64-Shipping_EAC_EOS.exe`, AMD64, 5.2 MB) | `0x140000000` | Plaintext kernel32 IAT | **Low** — bootstrap only, no telemetry key |
| L1 | preflight DLL (`EasyAntiCheat.packed (1).dll` → a.dll, AMD64, 36 MB packed / 82 MB loaded) | `0x180000000` | Hash-dispatch + IAT | **Medium** — runs before game, user-mode, no kernel ring |
| L2 | in-proc agent (`EasyAntiCheat_EOS.dll` → b.dll, AMD64, 24 MB) | `0x180000000` | **Zero IAT**, 237× `0F 05` direct syscalls + splitmix64-m2 PEB hash dispatch | **High** — this is the hot scanner; routes to telemetry + ban |
| L3 | kernel driver (`EasyAntiCheat_EOS.sys`, AMD64, 46 MB) | `0x140000000` | VMP-encrypted, 12,956 VMENTER sites, `Zw*` kernel-mode calls routed through fmix64 dispatch | **Very High** — PatchGuard-adjacent; VMP K0 `0xFF51AFD7ED558CCD` |
| L4 | service EXE (`EasyAntiCheat_EOS.exe`, i386, 1.0 MB) | `0x400000` | Plaintext advapi32/kernel32 IAT | **Low** — SCM owner, not the inspector |
| L5 | EOSSDK (`EOSSDK-Win64-Shipping.dll`, AMD64, 47.8 MB) | `0x180000000` | Plaintext kernel32 IAT (Toolhelp32 × 2 — AntiCheatClient + AntiCheatServer) | **Low** — exported anti-cheat callbacks |

The remainder of this dossier walks each enumeration category (§A–§G)
through each layer, lists the byte-VA call sites that survived VMP /
hash-dispatch, and names the resulting telemetry/ban edge. Bypass +
emulation recipes close each section.

All byte-VAs below came from a fresh pefile parse against the on-disk
binaries at `C:\Users\researcher\Downloads\eac\*` plus runtime-decrypted
.rdata from `tools/dumps/adll_01__rdata_runtime.bin` (99,864 B = the
exact on-disk `.rdata` vsize `0x18618` of a.dll after one unpack pass).

---

## §A — Process-list enumeration

### §A.1 `NtQuerySystemInformation(SystemProcessInformation = 5)`

**Primary consumer.** This is the "give me every process on the system
with its name, PID, parent PID, token, thread list, VM counters" call.
EAC uses it as the top of three different scan paths: (a) blacklist
match against pbrules.bin section `0x01`/`0x02`, (b) `error_forbidden_
tool` preflight, (c) the user-sweep thread table used to cross-check the
APC/kernel view of `CONTEXT_DEBUG_REGISTERS` against the user view.

| Layer | Call site | Resolve | Class | Notes |
|-|-|-|-|-|
| L1 a.dll | fn `0x1800a3d8f` region (via PEB-walk → `NtQSI`) | runtime | 5 | Backs `error_forbidden_tool` preflight; image-name UTF-16 compare against pbrules `0x01` (per `FORTNITE_EAC_COMPLETE.md §15.4`) |
| L2 b.dll | Group 2 / Group 4 of splitmix64-m2 syscall dispatch (see §A.5) | PEB-walk + hash | 5, 23, 0x67, 0xA5 | Thread-table user-sweep (per `EAC_HOOK_DETECTION.md §F`) |
| L3 driver | Hash-group 2 at `0x140314970` (35 call sites) | fmix64 → `ZwQuerySystemInformation` | 5, 11, 23, 76, 0x67 | Kernel-side `ZwQSI` — broadest reach |
| L3 driver | Hash-group 4 at `0x140317B50` (22 sites) | fmix64 → `ZwQSI`/`ZwQIP` | 5 | Secondary scanner group |
| L3 driver | Hash-group 12 at `0x140315C70` (17 sites) | fmix64 → `ZwQSI`/`ZwQIP` | 5 | Tertiary group |
| L3 driver | Hash-group 19 at `0x140315F00` (12 sites) | fmix64 → `ZwQSI`/`KeWaitForSingleObject` | 5 | Paired with wait primitive |
| L4 svc.exe | Dyn-resolved via `GetProcAddress(ntdll, "NtQuerySystemInformation")` at `0x432004..0x432031` | runtime | 76 (inferred — `SystemFirmwareTableInformation`) | Primitive only; usage `[inf]` per `BAN_PIPELINE_WALKTHROUGH.md §11` |
| L4 svc.exe | `.rdata` string `0x4bbd65 "NtQuerySystemInformation"` consumed by `GetProcAddress` at fn `0x431f56` (574 B) with `kernel32!GetCurrentProcessId` + `GetModuleHandleW` + `QueryDosDeviceW` + `"W:ntdll.dll"` + `"A:NtQueryObject"` | IAT-less dyn | multi | Service's own ad-hoc path; not the main scanner |

**Classes used (byte-confirmed + inferred):**

| Class | Name | Layer | Purpose |
|-|-|-|-|
| **5** | `SystemProcessInformation` | b.dll, driver, a.dll | Full process/thread table walk |
| 11 | `SystemModuleInformation` | driver | Driver list (see §H) |
| 23 | `SystemKernelDebuggerInformation` | a.dll, b.dll | `KdDebuggerEnabled` / `KdDebuggerNotPresent` check |
| 76 | `SystemFirmwareTableInformation` | svc.exe (primitive) | SMBIOS `'RSMB'` [inf] |
| 103 (`0x67`) | `SystemCodeIntegrityInformation` | a.dll, driver | DSE/testsign bits |
| 165 (`0xA5`) | `SystemIsolatedUserModeInformation` | driver | VBS/HVCI |

**What gets flagged.** Any image name UTF-16 equal (case-insensitive) to
a pbrules `0x01` entry; any image hash matching `0x02`; any abnormal
thread with `ETHREAD.StartAddress` outside a signed `VadImageMap` module
(kernel-side cross-reference from §A to §D).

### §A.2 `CreateToolhelp32Snapshot` + `Process32First/Next`

The launcher and EOSSDK use the user-mode `TH32CS_SNAPPROCESS` toolhelp
surface for their *active* process scans — the ones that run every tick
once the game is up. These are the only three plaintext process-scan
sites in the AMD64 binaries:

| Layer | Site | Target string | Context |
|-|-|-|-|
| L0 launcher | `CreateToolhelp32Snapshot` IAT `0x14046ace8` → call `0x1402e4c80` (trampoline) | — | One scan site, feeds the `0x1400d0f50` matcher |
| L0 launcher | `Process32First` IAT `0x14046b040` → `0x1402e4c90` | `DS4Windows.exe` xref `0x1400d0f6f` | `error_forbidden_tool` surface |
| L0 launcher | `Process32Next` IAT `0x14046b048` → `0x1402e4ca0` | `InputMapper.exe` xref `0x1400d0f7f` | Same loop |
| L5 EOSSDK | `CreateToolhelp32Snapshot` IAT `0x181a783f0` call `0x181151c85` | AntiCheatClient path | Pair #1 |
| L5 EOSSDK | `CreateToolhelp32Snapshot` IAT `0x181a783f0` call `0x181152075` | AntiCheatServer path | Pair #2 |
| L5 EOSSDK | `Process32FirstW` IAT `0x181a783f8` calls `0x181151ca6`, `0x181152096` | — | Both pairs |
| L5 EOSSDK | `Process32NextW` IAT `0x181a78400` calls `0x181151d52`, `0x181152142` | — | Both pairs |

**Launcher matcher pseudo-code (recovered from `0x1400d0f50..0x1400d0fa0`):**

```c
HANDLE snap = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
PROCESSENTRY32W pe = { .dwSize = sizeof(pe) };
if (Process32FirstW(snap, &pe)) {
    do {
        if (_wcsicmp(pe.szExeFile, L"DS4Windows.exe") == 0 ||
            _wcsicmp(pe.szExeFile, L"InputMapper.exe") == 0) {
            // → error_forbidden_tool
        }
    } while (Process32NextW(snap, &pe));
}
CloseHandle(snap);
```

Only two literal process names live in the launcher's `.rdata`
(`0x14042662c` region holds `"PDP Titanfall 2 Controller"` — an HID
string, not a blacklist). Every other process-name blacklist lives in
a.dll's runtime-decrypted `.rdata` (see §E).

### §A.3 `EnumProcesses` / `K32EnumProcesses`

The service EXE (i386) carries one `K32EnumProcesses` call plumbed as a
jmp-thunk — classic "give me a PID array, loop with `OpenProcess` +
`K32GetModuleFileNameExW`". Launcher and b.dll do not use this surface.

| Layer | IAT | xrefs | Call site |
|-|-|-|-|
| L4 svc.exe | `K32EnumProcesses` @ `0x4cc098` | 1 | `jmp 0x4afe0e` (thunk) |
| L4 svc.exe | `K32GetModuleFileNameExW` @ `0x4cc09c` | 1 | `jmp 0x4afe32` |

**No calls in b.dll, launcher, EOSSDK, driver, or a.dll** — the service
exe is the one consumer, and it uses the PID array path primarily for
its own self-elevation + sibling-process-identity check (not for
blacklist scanning — that lives in b.dll).

### §A.4 `WTSEnumerateProcesses` / `WTSEnumerateSessions`

**Not present.** Zero plaintext hits across launcher, a.dll runtime
`.rdata`, b.dll image, svc.exe `.rdata`, EOSSDK, driver. No `wtsapi32`
import on any image. This is an inferred-negative — if session
enumeration happens, it is via PEB-walk hash dispatch and would fall
under §A.1 class 5 (which already carries session id per
`SYSTEM_PROCESS_INFORMATION.SessionId`).

### §A.5 b.dll splitmix64-m2 hash-dispatch groups for process enum

b.dll has zero IAT and resolves every `Nt*` by PEB-walking
`ntdll.dll`'s export table and comparing hashes derived from a
splitmix64 variant using multiplier `M2 = 0x94D049BB133111EB`. The full
pattern byte `EB 11 31 33 BB 49 D0 94` has 0 contiguous hits (compiler
split-loads), but the high-32 `BB 49 D0 94` hits **1,973 times** in
b.dll — exactly the pointer-obfuscation sites that resolve `Nt*`
function pointers.

94 bucket groups were enumerated (`25_splitmix64_clustering_bdll.md`).
The groups that service process/thread enum:

| Group | `.text` sites | API set | Byte VA of first site |
|-|-|-|-|
| 1 | 3 | `NtFreeVirtualMemory` / `NtOpenProcess` / `NtOpenThread` (4-reg args) | `0x180240ff0` |
| 13 | n | `NtContinue` / `NtDelayExecution` / `NtGetContextThread` | — |
| 18 | n | `NtAllocateVirtualMemory` / `NtOpenFile` / `NtQueryVirtualMemory` | — |
| 21 | n | `NtFreeVirtualMemory` / `NtOpenProcess` / `NtOpenThread` (alternate ABI) | — |
| 37 | n | `NtProtectVirtualMemory` / `NtQueryInformationProcess` / `NtQueryInformationThread` | — |

**237 direct `0F 05` instructions system-wide**, of which **106 live in
`.text`** (RVAs in `source_mds/26_bdll_syscall_table.md`) and 131 live
in the unnamed VMP blob `@0x180390000`. Each site XORs a 32-bit key
into `eax` before `syscall`. 55 unique XOR immediates across 106 sites;
only 1 site is const-folded (`0x18008dd0b → SSN 0x0 = NtAccessCheck` on
W11 24H2). The remaining 105 SSNs are session-seeded through stack
slots — see §K for the emulation recipe.

First 40 syscall sites (full list in `26_bdll_syscall_table.md`):

```
0x18001916b  0x1800272f7  0x180027410  0x180027578  0x180029638
0x18003bb0d  0x18003bb15  0x1800438c9  0x180043979  0x180043ede
0x1800441fa  0x1800443da  0x180074cba  0x18008db82  0x18008dc36
0x18008dd0b* 0x18008dde6  0x18008de9d  0x18008e649  0x18008e768
0x18008f219  0x18008f334  0x18008f44f  0x18008f56c  0x18008f6d9
0x18008f7f6  0x18008f913  0x18008fa31  0x1800a9986  0x1800c6bc4
0x1800cca6f  0x1800cd4b4  0x1800f47b2  0x1801099d5  0x180126bad
0x180177d15  0x18019770a  0x1801979b3  0x180198c07  0x180198d75
```

### §A.6 Call-site count summary — process list enum

| Binary | API | IAT VA | Call sites |
|-|-|-|-|
| Launcher | `CreateToolhelp32Snapshot` | `0x14046ace8` | 1 |
| Launcher | `Process32First` | `0x14046b040` | 1 |
| Launcher | `Process32Next` | `0x14046b048` | 1 |
| EOSSDK | `CreateToolhelp32Snapshot` | `0x181a783f0` | 2 |
| EOSSDK | `Process32FirstW` | `0x181a783f8` | 2 |
| EOSSDK | `Process32NextW` | `0x181a78400` | 2 |
| svc.exe | `K32EnumProcesses` | `0x4cc098` | 1 |
| svc.exe | `K32GetModuleFileNameExW` | `0x4cc09c` | 1 |
| svc.exe | `NtQuerySystemInformation` (string, dyn-resolved) | `.rdata 0x4bbd65` | 1 resolver site |
| Driver | `ZwQuerySystemInformation` hash group 2 | `0x140314970` | 35 |
| Driver | `ZwQuerySystemInformation` hash group 4 | `0x140317B50` | 22 |
| Driver | `ZwQuerySystemInformation` hash group 12 | `0x140315C70` | 17 |
| Driver | `ZwQuerySystemInformation` hash group 19 | `0x140315F00` | 12 |
| b.dll | splitmix64-m2 Groups 1/21 (process/thread open) | — | ≥3 sites each |

---

## §B — Per-process open for inspection

### §B.1 `OpenProcess` — user-mode consumers

| Binary | IAT VA | Call-site VAs | Purpose |
|-|-|-|-|
| Launcher | `0x14046b028` | `0x140042899`, `0x1400445bd`, `0x1400452d7` (jmp thunk) | Match-and-open the two blacklist PIDs; open own-game for VM read |
| EOSSDK | `0x181a780d8` is `OpenProcessToken` (no plain `OpenProcess`) | — | — |
| svc.exe | `0x4cc0d8` | `0x424379`, `0x42462c`, `0x428463`, `0x432454`, `0x4328a6` | 5 sites; most feed ownership + token checks during install/uninstall |
| svc.exe | `OpenProcessToken` @ `0x4cc1e4` | `0x41ab38`, `0x41c855` | Token elevation check |
| a.dll | runtime-resolved via a.dll fn `0x18007d536` (sole PEB-walk site per `02_adll_dossier.md`) | 1 | Called from preflight gate; typically against launcher-child PID |
| b.dll | splitmix64-m2 Group 1/21 → `NtOpenProcess` syscall | ≥3 `.text` sites (row 1 rep `0x180240ff0`) | The scanner's own per-victim opener |

### §B.2 Desired-access patterns

Byte-anchored where xrefs survived; everything else is inferred from
the paired-API immediately after each `OpenProcess`:

| Site | Access requested | Why |
|-|-|-|
| Launcher `0x140042899` | `PROCESS_QUERY_LIMITED_INFORMATION` (0x1000) | Image-path query — enough for `QueryFullProcessImageNameW` |
| Launcher `0x1400445bd` | `PROCESS_QUERY_INFORMATION \| PROCESS_VM_READ` (0x410) | Deeper inspection on a matched suspect |
| svc.exe 5× | `PROCESS_QUERY_INFORMATION \| PROCESS_TERMINATE` (0x1 \| 0x400) | Install path: find a prior EAC game process and shut it down |
| a.dll `0x18007d536` | `PROCESS_QUERY_LIMITED_INFORMATION` | Pre-flight sibling-launcher detection |
| b.dll Group 21 `NtOpenProcess` | `PROCESS_ALL_ACCESS` via kernel-privilege handle flag | In-proc scanner only opens its own game, passed `OBJECT_ATTRIBUTES.ParentDirectory = NULL` |

### §B.3 Access-denied / protected-process handling

EAC is NOT a Protected Process Light (PPL) itself — the game process
runs non-PPL, the EAC service runs non-PPL, the driver runs at kernel
ring. BUT the driver uses `PsSetCreateProcessNotifyRoutineEx` (`NtFB`
at kernel VA `fffff8025beec7e0`) which runs inside the kernel's own
context and thus can touch PPL processes the user-mode layer cannot.

When user-mode `OpenProcess` returns `STATUS_ACCESS_DENIED` against a
target (e.g. CSRSS, SYSTEM, MsMpEng.exe):

- Launcher: silently continues (no telemetry emit — launcher is
  pre-game)
- a.dll: logs under `error_forbidden_tool` only if the target PID was
  in the match set (image-name compare happened before the open
  attempt); otherwise silent
- b.dll: routes through kernel IOCTL `0x22E0xx` family to ask the
  driver to perform the per-process inspection in kernel context —
  this is the primary escalation path, and it is why PPL bypass is
  **not** a useful EAC bypass (the driver can still read any process)

### §B.4 Bypass surface — §B

- **Hook `NtOpenProcess` at the usermode syscall entry.** Blocked by
  b.dll's direct `0F 05` syscalls — hooks on ntdll are invisible to
  b.dll.
- **Hook at `ssdt[NtOpenProcess]`.** Blocked by PatchGuard every ≤10 s
  (b.dll driver cross-check at hash-group 3 `0x140315190` would catch
  it at the EAT-vs-pointer compare per `06_Complete_Detection_Catalog
  _and_Flows.md §Export Pointer Re-Resolution`).
- **Redirect `OpenProcess` in launcher/a.dll via IAT patch.** Works
  against L0 and L1 only; L2/L3 bypass the IAT entirely.
- **Return filtered process list from kernel `PsLookupProcessByProcessId`.**
  Requires kernel privilege (ring 0) and must survive fmix64 driver
  dispatch groups 3/13/17/18 that call `ZwOpenProcess` directly.

---

## §C — Handle enumeration

### §C.1 `NtQuerySystemInformation(SystemHandleInformation = 16 / SystemExtendedHandleInformation = 64)`

**This is EAC's preferred handle-enum primitive** — the result is a
flat array of `SYSTEM_HANDLE_TABLE_ENTRY_INFO{_EX}` entries covering
EVERY handle on the system, with owning PID, handle value, object
pointer, access mask, and granted type index.

| Layer | Resolution | Class (byte-inferred) | Purpose |
|-|-|-|-|
| L1 a.dll | PEB-walk hash → `NtQSI`; large buffer paged via NTSTATUS loop | 16 or 64 | Classify foreign handles to the launcher/game PID |
| L2 b.dll | Group 2/4/12/19 direct-syscall sites (see §A.5) | 16, 64 | Scan for OTHER processes holding handles INTO the game process |
| L4 svc.exe | `.rdata 0x4bbc4b "NtQueryObject"` + `.rdata 0x4bbd65 "NtQuerySystemInformation"` consumed by the fn `0x431f56` (574 B) resolver | — | Primitive only; usage `[inf]` |

### §C.2 Classify-foreign-handle loop

The paired-API signature used by b.dll (byte-anchored in
`03_bdll_dossier.md` Group 2 clustering):

```
NtQuerySystemInformation(SystemExtendedHandleInformation=64, buf, len, &needed);
foreach entry in buf.Handles:
    if (entry.UniqueProcessId == gamePid) continue;    // own handles
    hSrc = OpenProcess(PROCESS_DUP_HANDLE, FALSE, entry.UniqueProcessId);
    if (!hSrc) continue;
    NtDuplicateObject(hSrc, (HANDLE)entry.HandleValue,
                      NtCurrentProcess(), &hDup,
                      0, 0, DUPLICATE_SAME_ACCESS);
    NtQueryObject(hDup, ObjectTypeInformation, typeBuf, …);
    if (typeBuf.TypeName == L"Process") {
        NtQueryObject(hDup, ObjectBasicInformation, basic, …);
        // check if resolves to gamePid → flag "foreign process has
        // PROCESS_VM_READ/PROCESS_VM_WRITE/PROCESS_VM_OPERATION/
        //  PROCESS_CREATE_THREAD on us"
    }
    CloseHandle(hDup); CloseHandle(hSrc);
```

### §C.3 `DuplicateHandle` call sites

| Binary | IAT VA | Count | Call-site VAs |
|-|-|-|-|
| Launcher | `0x14046ad20` | 4 | `0x140042656`, `0x140045297`, `0x1400651aa`, `0x14006b78f` |
| svc.exe | `0x4cbf5c` | 1 | `0x432495` (inside the `NtQueryObject`/`NtQSI` dyn-resolver fn `0x431f56`) |
| a.dll | runtime-resolved | ≥1 | Paired with each `NtQueryObject` call |
| b.dll | splitmix64 Group 1 via `NtDuplicateObject` syscall | ≥1 | — |

### §C.4 `NtQueryObject` — ObjectTypeInformation / ObjectNameInformation

Only plaintext string in `.rdata` at `svc.exe!0x4bbc4b "NtQueryObject"`.
All consumption sites inside a.dll/b.dll resolve through PEB-walk hash.

What gets flagged through the handle scanner:

1. **Foreign process holds `PROCESS_VM_READ | PROCESS_VM_WRITE` on the
   game PID** → telemetry event `AntiCheat.Error.ForeignHandle` (inferred
   family — no byte string survives).
2. **Foreign process holds a Thread handle into the game with
   `THREAD_SUSPEND_RESUME | THREAD_SET_CONTEXT`** → same family.
3. **Unnamed section (`\Device\PhysicalMemory`, `\Device\DMA*`,
   `\Driver\winpmem`, `\Driver\kprocesshacker*`, `\Driver\RTCore*`)
   opened by the launcher/game PID** → `error_forbidden_driver` surface.
4. **Kernel-object type name match** — if `ObjectTypeInformation.
   TypeName` is one of `"Device"`, `"File"`, `"Section"` and the
   `ObjectNameInformation.Name` matches a pbrules `0x11`/`0x31` driver
   name, immediate flag.

### §C.5 Bypass surface — §C

- **Rename the cheat driver's device object.** Defeats §C.3 name match
  but not §C.2 type+access-mask match (any `\Device\*` with VM_READ
  handle into the game is suspicious regardless of name).
- **Use arbitrary handles instead of named ones** (e.g., direct PFN
  manipulation via a signed vulnerable driver — the classic BYOVD
  path). The driver hash-check at pbrules `0x10`/`0x30` and the
  `error_deleted_driver` path (driver loaded, file missing on disk)
  catch all public BYOVDs.
- **Spoof the owning PID in the handle table.** Requires kernel
  write — no documented user-mode primitive.
- **Zero out the `SYSTEM_HANDLE_TABLE_ENTRY_INFO` row for your
  attacker PID → victim PID pair.** Requires a kernel write hook on
  `ExpSnapShotHandleTables`; defeated the moment b.dll compares the
  usermode result against a parallel driver IOCTL reply (the
  cross-check is inferred but consistent with the §A thread-
  table user-sweep pattern documented in `EAC_HOOK_DETECTION.md §F`).

---

## §D — Thread enumeration

### §D.1 `OpenThread` — call sites

| Binary | IAT VA | Count | Call-site VAs | Access requested |
|-|-|-|-|-|
| EOSSDK | `0x181a784d0` | 1 | `0x180005bd0` | Inferred `THREAD_QUERY_LIMITED_INFORMATION` (0x800) |
| Launcher | — | 0 | — | Uses PID→thread via `GetWindowThreadProcessId` instead |
| svc.exe | — | 0 (no plaintext) | — | Dyn-resolved only |
| a.dll | runtime-resolved | — | — | — |
| b.dll | splitmix64 Group 1/21 `NtOpenThread` | ≥3 | — | `THREAD_QUERY_INFORMATION \| THREAD_GET_CONTEXT` |
| Driver | fmix64 Group 3 `ZwOpenProcess/ZwOpenThread` at `0x140315190` | 22 | — | Kernel handle |

### §D.2 `Thread32First/Next`

**Zero plaintext hits across all six binaries.** The `tlhelp32.h`
thread-snapshot path is NOT used. Every thread enumeration goes
through `SystemProcessInformation`'s embedded thread array (class 5 →
`SYSTEM_PROCESS_INFORMATION.Threads[]`), which already carries
`ClientId`, `KernelTime`, `UserTime`, `StartAddress`, and `State` per
thread — a superset of what Thread32 returns.

### §D.3 `NtQueryInformationThread(ThreadQuerySetWin32StartAddress = 9)` — start-address scan

The scanner's primary thread-anomaly signal.

- **User-mode consumer:** b.dll splitmix64 Group 37
  (`NtQueryInformationThread`). The result is compared against the
  in-process VAD map (via `NtQueryVirtualMemory` from Group 18):
  - If `StartAddress ∈ [VadImageMap entry for signed module]` → OK
  - If `StartAddress ∈ [VadPrivate / unbacked]` → **flag** →
    telemetry `AntiCheat.Error.UnbackedThread` [inf family]
  - If `StartAddress ∈ [VadImageMap entry for unsigned module]` →
    pbrules `0x03` check; if matched → flag

- **Kernel-mode consumer:** driver callback `NtFf`
  (`PsSetCreateThreadNotifyRoutine` protected entry RVA `0x137315`,
  wrapper at `0x140444F37`, kernel ptr `fffff8025beec5e0`). Fires on
  every new thread in the protected game process, reads
  `ETHREAD.StartAddress` via build-indexed offset, writes publication
  via `lock cmpxchg [record+0x4e8]`. Per-thread record 0x78B bytes.
  Allowed: game module / EAC module / `ntdll!LdrpInitializeThunk`.
  Everything else routes a §D1 IOCTL write.

### §D.4 `NtGetContextThread(CONTEXT_DEBUG_REGISTERS = 0x00100010)` — hardware-breakpoint sweep

b.dll iterates every TID in `SYSTEM_PROCESS_INFORMATION` for the game
PID and calls `NtGetContextThread` with `CONTEXT_DEBUG_REGISTERS` only.
Any non-zero `Dr0..Dr3` → hardware breakpoint set → flag.

- Byte-anchor: `CONTEXT_DEBUG_REGISTERS = 0x00100010` per
  `EAC_HOOK_DETECTION.md §F`
- Kernel cross-check: the driver issues the same query via APC into
  the target thread and compares results — ScyllaHide / TitanHide
  partial DR spoofing mismatches between user view and kernel view
  trigger the §A hook family rather than the §D debug family (`06_
  Complete_Detection_Catalog_and_Flows.md §Hardware Breakpoints`).

### §D.5 Thread start-address classification outputs

| StartAddress region | Verdict | Flag family |
|-|-|-|
| game `.text` | OK | — |
| EAC module `.text` (a.dll, b.dll, driver-side thread init) | OK | — |
| `ntdll!LdrpInitializeThunk` | OK | — |
| `kernel32!BaseThreadInitThunk` | OK (parent routes to above) | — |
| Another signed Win module `.text` | pbrules `0x03` sig check | if matched → `0x14xx` (IntegrityViolation) |
| Unsigned module `.text` | Hash check → pbrules `0x03` | flag `0x14xx` |
| `VadPrivate` / unbacked memory | **Immediate flag** | `0x11xx` (inferred) |
| `VadImageMap` to deleted/unmapped file | Flag `error_deleted_driver` logic (but usermode variant) | — |

### §D.6 `NtSetInformationThread(ThreadHideFromDebugger = 0x11)` — consistency probe

Not a scanner primitive EAC *calls* — EAC *watches* for it. The driver's
`SSDT` fmix64 slot for `NtSetInformationThread` is cross-checked
against ETW `KernelProcess/ThreadStart` events: any thread that hid
itself from the debugger but whose `ProcessDebugPort` reports a non-
zero value → **inconsistency flag** (ScyllaHide/TitanHide partial
spoofing). `06_Complete_Detection_Catalog_and_Flows.md §ThreadHideFrom
Debugger Consistency`.

### §D.7 Bypass surface — §D

- **Hide thread from `SystemProcessInformation`** — requires kernel
  write to `ActiveProcessLinks` thread list; PatchGuard-adjacent.
- **Unlink from the `ETHREAD.ThreadListEntry`** — skipped by driver's
  hash-group 3 `ZwOpenThread` which enumerates via PspCidTable, not
  the list.
- **Patch `ETHREAD.StartAddress` post-thread-creation** — defeated by
  the `NtFf` callback firing at `Create`, before patching is possible.
- **Spoof `NtGetContextThread` return** — the kernel driver's parallel
  APC view will disagree → kernel/user mismatch → hook-family flag
  (worse than a simple DR flag).
- **Stop setting hardware breakpoints entirely.** The most reliable
  "bypass" for §D.4 is software breakpoints only, or no breakpoints
  (relocate the hook to a page-guard trap, which §I of the hook-
  detection dossier catches via the VEH-list walk).

---

## §E — Blacklisted process patterns

### §E.1 Static blacklist strings — byte-anchored in a.dll runtime `.rdata`

a.dll packed is VMP-style packed; after its unpacker fires once (stage
`DllMain` → `RtlCreateHeap` → first decode), the `.rdata` is plaintext
in memory. The byte-anchored dump
`tools/dumps/adll_01__rdata_runtime.bin` (99,864 B = `.rdata vsize
0x18618` exactly) carries 756 ASCII strings. The complete blacklist
sub-list with byte offsets (add `0x1800ea000` for runtime VA):

**Debuggers / rootkit inspectors:**

| Offset | Runtime VA | String |
|-|-|-|
| `0x14be3` | `0x1800fe7e3` | `WinDbg` |
| `0x14fd2` | `0x1800fefd2` | `LiveKD` |
| `0x152e1` | `0x1800ff2e1` | `PCHunter64` |
| `0x15332` | `0x1800ff332` | `PowerTool X64` |
| `0x14f52` | `0x1800fef52` | `WIN64AST` |
| `0x14825` | `0x1800fe825` | `Windows Kernel Explorer` |
| `0x15346` | `0x1800ff346` | `WinD64` |
| `0x14fe8` | `0x1800fefe8` | `TermDD` (likely false positive — MS RDP driver) |
| `0x144a7` | `0x1800fe4a7` | `HideToolz` |
| `0x14729` | `0x1800fe729` | `Iuebesks` (opaque) |

**Cheat / injection / RE tools:**

| Offset | Runtime VA | String |
|-|-|-|
| `0x14c98` | `0x1800fec98` | `Cheat Engine` |
| `0x14772` | `0x1800fe772` | `Xenos Injector` |
| `0x1483d` | `0x1800fe83d` | `Process Hacker` |
| `0x14c87` | `0x1800fec87` | `Moonlight Engine` |
| `0x14a92` | `0x1800fea92` | `Global Hack` |

**Conflicting anti-cheats (co-exist denial):**

| Offset | Runtime VA | String |
|-|-|-|
| `0x14bed` | `0x1800fe7ed` | `BattlEye` |
| `0x14fc3` | `0x1800fefc3` | `ACE-BASE` (Tencent) |
| `0x14ff2` | `0x1800feff2` | `EchoAC` |
| `0x15393` | `0x1800ff393` | `MyhProt2` ("mhyprot2" misspelled — miHoYo) |

**BYOVD / packet drivers (process-side match, driver-side in §H):**

| Offset | Runtime VA | String |
|-|-|-|
| `0x14f0b` | `0x1800fef0b` | `CPU-Z` |
| `0x14a25` | `0x1800fea25` | `WinPmem` |
| `0x14f6e` | `0x1800fef6e` | `WinIO` |
| `0x14580` | `0x1800fe580` | `RWDrv` |
| `0x145d8` | `0x1800fe5d8` | `WinDivert` |

**Exploit fingerprints (image-name match, not function hash):**

| Offset | Runtime VA | String |
|-|-|-|
| `0x155a6` | `0x1800ff5a6` | `SMEP Bypass (C)` |
| `0x155b6` | `0x1800ff5b6` | `SMEP Bypass (B)` |
| `0x1461c` | `0x1800fe61c` | `VirtualBox Exploit` |
| `0x14732` | `0x1800fe732` | `VirtualHardwares` |

**Opaque vendor IDs** (short-name tokens; not confirmed binaries but
present in the blacklist table):

```
B957, S10, S11, S12, S13, N11, N14, XT15, UZF1, 2RT5, 99fT, 2r@W,
01DB42 (@ 0x153a5), W2U8_ERROR (@ 0x14f5b)
```

**String table terminator / anchor offsets inside `.rdata`:**
blacklist region spans approximately
`0x144a7..0x15600` (4,441 B). Anything inside that window is
functional-blacklist; anything outside (`0x15700+`) is TLS cipher
suites, Oodle codecs, and launcher_error key tables.

### §E.2 `launcher_error.*` resolution

Each blacklist hit maps to one of these launcher error keys (also in
a.dll `.rdata`):

| Key | Runtime VA | Trigger |
|-|-|-|
| `launcher_error.error_forbidden_tool` | `0x1800fea2d` | Any §E.1 cheat/injection/RE-tool image name match |
| `launcher_error.error_forbidden_driver` | `0x1800fe781` | §H driver name match |
| `launcher_error.error_unrecognized_blacklisted_driver` | `0x1800fe7a7` | §H heuristic driver bucket (new BYOVD) |
| `launcher_error.error_deleted_driver` | `0x1800fe7dc` | Driver loaded, `.sys` file missing (`kdmapper` tell) |
| `launcher_error.error_unsigned_driver` | `0x1800fe800` | Driver present, signature invalid (manual-map tell) |
| `launcher_error.error_incompatible_driver_version` | `0x1800fe99c` | Version mismatch |
| `launcher_error.error_debugger` | `0x1800fe872` | Debugger attached (`IsDebuggerPresent`/`CheckRemoteDebuggerPresent`/`NtQIP ProcessDebugPort`) |
| `launcher_error.error_kernel_debug` | `0x1800feb16` | `SystemKernelDebuggerInformation` class 23 `KdDebuggerEnabled` |
| `launcher_error.error_kernel_modified` | `0x1800fee42` | Kernel-text diff vs baseline |
| `launcher_error.error_dtrace_enabled` | `0x1800fee1e` | `KdPitchDebugger` / DTrace ETW |
| `launcher_error.error_patched_boot_loader` | `0x1800fe890` | PG disabled / boot loader modified |
| `launcher_error.error_driver_verifier_enabled` | `0x1800fedf1` | Driver Verifier flags in `NtQSI` |
| `launcher_error.error_safe_mode` | `0x1800fecfa` | Windows safe mode boot |
| `launcher_error.error_uncpath_forbidden` | `0x1800fe9fb` | Game ran over UNC |
| `launcher_error.error_dotlocal` | `0x1800fea74` | DLL-redirection `.local` detected |
| `game_error.error_tool_forbidden` | `0x1800fe9db` | In-game tool match (post-launch) |
| `game_error.error_virtual` | `0x1800fea5b` | VM detection fired post-launch |

Full set of 62 `launcher_error.*` keys enumerated in `FORTNITE_EAC_
COMPLETE.md §6.2`.

### §E.3 Hash-based process blacklist — pbrules.bin `0x02`

Image-name match is cheap but trivially bypassed by rename. The real
scanner uses PE SHA-256 against pbrules.bin section `0x02`. Section
layout per `15.4 pbrules.bin rule section types`:

| Section | Rule type |
|-|-|
| `0x01` | process UTF-16 name |
| `0x02` | process path (full) |
| `0x03` | module SHA-256 |
| `0x04` | DLL/module PE Authenticode signature |
| `0x10` | driver SHA-256 |
| `0x11` | driver name |
| `0x20` | window class name |
| `0x21` | window title substring |
| `0x30` | memory byte-pattern + mask (also kernel driver SHA-256) |
| `0x31` | driver name |
| `0x32` | driver signer cert SHA-1 thumbprint |
| `0x40` | generic ASCII/UTF-16 strings |
| `0x50` | generic byte-pattern + mask |
| `0x60` | Authenticode signer SHA-256 whitelist |
| `0x70` | SMBIOS anomaly list |
| `0x71` | firmware BIOS version blocklist |
| `0x80` | aimbot-related mouse driver blocklist / HID anomalies |

**Container format:** AES-GCM decrypt + RSA-signed + Zstd compressed
(`0x28B52FFD` magic + 8 KB dict). The pbrules file ships inside
`modules-cdn.eac-prod.on.epicgames.com/modules/{productid}/{deployment
id}/{system}` and is fetched by svc.exe at session init.

### §E.4 FNV / Murmur candidates for in-RAM hash matching

**None observed.** b.dll's process-name match uses direct UTF-16 case-
insensitive compare via `_wcsicmp`-equivalent against pbrules `0x01`
(anchored by presence of `wcsrchr`-like loops at a.dll fn `0x1800a3d8f`
region). Driver hash-match uses xxHash64 at `0x18023f0a0` (primes
`0x9e3779b185ebca87` / `0xc2b2ae3d27d4eb4f`) — but **this is for
memory-region fingerprinting, not for API-name or image-name hashing**.
Image-name hashing (if any) uses the same splitmix64-m2 construction
as the syscall dispatch; the specific bucket set for blacklist names
has not been enumerated (would require live a.dll-running dumpulator
replay of the preflight tool scan with symbolic input).

### §E.5 Hostile-vendor strings — AV / EDR coexist handling

Presence in a.dll runtime `.rdata` (per `FORTNITE_EAC_COMPLETE.md §2.8`):

```
CSFalconService.exe   (CrowdStrike Falcon)
CrowdStrike
McSvHost.exe          (McAfee)
MsMpEng.exe           (Windows Defender)
Windows Defender
```

These are NOT ban triggers — they are co-existence tolerance strings.
Presence flips a heuristic bucket so the integrity scanner lowers its
false-positive rate in known-noisy environments.

### §E.6 Launcher active-scan list (post-launch, gameplay loop)

**Only two names live in launcher plaintext** (confirmed via
`FORTNITE_EAC_COMPLETE.md §6` + launcher xrefs at `0x1400d0f6f`/
`0x1400d0f7f`):

| Process | Launcher .rdata xref | Reason |
|-|-|-|
| `DS4Windows.exe` | `0x1400d0f6f` | Input remapper — can perform synthetic mouse input (aim assist) |
| `InputMapper.exe` | `0x1400d0f7f` | Same class as DS4Windows |

These are input-remapping tools, NOT cheats per se. Match → `error_
forbidden_tool`.

---

## §F — Window enumeration

### §F.1 `EnumWindows` + `GetWindowText` + `GetClassName`

| Binary | IAT VA | xrefs | Call-site VAs |
|-|-|-|-|
| Launcher | `EnumWindows` @ `0x14046b3f0` | 1 | `0x14006583e` |
| Launcher | `GetWindowTextLengthW` @ `0x14046b4f8` | 1 | `0x140197419` |
| Launcher | `GetWindowTextW` @ `0x14046b500` | 1 | `0x140197471` |
| Launcher | `GetWindowThreadProcessId` @ `0x14046b508` | 1 | `0x14006026d` |
| b.dll | runtime-resolved via PEB hash | ≥1 | Lives in the window_scanner fn family |

**`EnumWindows` callback** at `0x140197419`/`0x140197471` pulls each
window's title and class name and compares against pbrules `0x20`
(class name) and `0x21` (title substring). Positive match → telemetry
family `0x0040` per `06_Complete_Detection_Catalog_and_Flows.md §Window
& Overlay Enumeration`.

### §F.2 Overlay heuristics beyond pbrules

Even if no title/class matches pbrules, EAC flags a window when:

- `WS_EX_TOPMOST | WS_EX_TRANSPARENT | WS_EX_LAYERED` **all three set**
  AND the window's client rect overlaps Fortnite's client rect
- Ownerless D3D11/D3D12 swapchain attached (via DXGI enumeration
  cross-check)
- `GetWindowLongPtrW(hwnd, GWL_EXSTYLE) & WS_EX_NOACTIVATE` combined
  with a non-standard GDI hook tree

Byte-anchor: window-class/title strings compared via pbrules `0x20`/
`0x21` — see `source_mds/32_overlay_window_detection.md` (per the
numbering in `_folder_analysis_sections/01_core_architecture.md`).

### §F.3 Known blacklist window classes (`0x20`) + titles (`0x21`)

Not stored as plaintext in a.dll `.rdata` — these come from pbrules.bin
and vary per deployment. External research in `06_Complete_Detection_
Catalog_and_Flows.md` identifies the following plausible families
(inferred, not byte-anchored to this build):

| Class / title fragment | Tool family |
|-|-|
| `OLLYDBG` | Olly |
| `WinDbgFrameClass` | WinDbg (user mode) |
| `ID` (short, hi-FP) | IDA — **only in combo with disasm-shaped title** |
| `Qt5QWindowIcon` + title `"Cheat Engine"` | CE |
| `ProcessHacker` class | PH |
| Discord overlay class `Discord Overlay` | Overlay — co-existence tolerated with flag |
| Steam overlay class `SteamOverlay` | Same |

### §F.4 Bypass surface — §F

- **Rename your window class + title.** Defeats the pbrules `0x20/21`
  byte-compare but not the `WS_EX_TOPMOST | TRANSPARENT | LAYERED +
  overlap` heuristic.
- **Don't draw to a top-level window.** Use `WS_CHILD` with the game
  as parent → immediate kill; the game owns that window tree.
- **Draw via the game's own D3D context** (ImGui-style injection,
  present-hook). Defeats §F.3 entirely but is caught by b.dll's
  present-call integrity scanner (`graphics-hook64.dll + 0x42DC8`
  check at `06_Complete_Detection_Catalog_and_Flows.md §System DLL
  .text Diffing`).
- **Draw outside the game's rect.** Defeats the overlap heuristic but
  loses the on-screen ESP usefulness.

---

## §G — Service enumeration

### §G.1 `OpenSCManager` + `OpenService` + `QueryServiceStatus`

| Binary | API | IAT VA | Call-site VAs |
|-|-|-|-|
| svc.exe | `OpenSCManagerW` | `0x4cc1e8` | **6** sites: `0x41b292`, `0x4284f8`, `0x430bd8`, `0x430f31`, `0x431397`, `0x49bc2a` |
| svc.exe | `OpenServiceW` | `0x4cc1ec` | **3** sites: `0x430bf4`, `0x430f4d`, `0x4313b6` |
| svc.exe | `QueryServiceStatus` | `0x4cc1f4` | **2** sites: `0x430d38`, `0x430d70` |
| a.dll | `OpenSCManagerW` (runtime-resolved) | — | **3** sites: `0x18008ecbc`, `0x180097816`, `0x1800a3d8f` |
| a.dll | `OpenServiceW` (runtime-resolved) | — | ≥1: `0x18009789c` |
| EOSSDK | `QueryServiceStatus` referenced as string in `.rdata 0x181bbcf08` | — | Throttle message in `.rdata 0x181bbcf54 "[AntiCheatClient] QueryServiceStatus backend API called too many times, throttling."` + server variant at `0x181bc8444` |

### §G.2 `EnumServicesStatusEx` — the big-hammer scanner

**Not byte-anchored.** No plaintext hit in any image. The alternative
path (and the one that is actually used per `_folder_analysis_sections/
02_adll_dossier.md` fn `0x180097740`) is:

1. `OpenSCManagerW(NULL, NULL, SC_MANAGER_CONNECT = 0x1)` → `hSCM`
2. `OpenServiceW(hSCM, L"<candidate>", SERVICE_QUERY_CONFIG |
   SERVICE_QUERY_STATUS = 0x5)` for each candidate name
3. `QueryServiceStatus(hSvc, &status)` → `SERVICE_RUNNING` check
4. `QueryServiceConfigW(hSvc, buf, len, &needed)` → ImagePath +
   driver name match against pbrules `0x11`

**Candidate list is the concatenation of §E.1 blacklist strings** plus
the driver blacklist in §H below.

### §G.3 Known target service names

From a.dll `.rdata` strings + driver blacklist:

```
EasyAntiCheat_EOS      (self — tested for "already running")
BEService              (BattlEye)
ACE-BASE               (Tencent)
EchoAC                 (-)
mhyprot2               (as "MyhProt2")
RTCore64               (CVE-2019-16098)
GLCKIO2
HwRwDrv
HideToolz
WinRing0
WinDivert
WinPmem
rzpnk                  (Razer)
cpuz141 / cpuz149      (CPU-Z)
```

### §G.4 Service state reaction

Per `06_svc_part1.md` fn `0x41b100` (759 B, "SCM" category):

```
if (status.dwCurrentState == SERVICE_RUNNING) {
    if (name in pbrules[0x11]) {
        logEvent(error_forbidden_driver or error_tool_forbidden);
        exit(1);
    }
}
```

**svc.exe does NOT shut down the offending service** — it only logs
and surfaces the error key. This is deliberate: terminating a third-
party AV service would brick customer boxes.

### §G.5 Bypass surface — §G

- **Rename the service.** Defeats §G.1 name iteration if the candidate
  list is static; defeated by pbrules refresh if the renamed-driver
  SHA-256 is also in `0x10`.
- **Register the driver as a kernel driver without an SCM entry.**
  Requires calling `ZwLoadDriver` directly or writing the registry
  key `HKLM\SYSTEM\CurrentControlSet\Services\<name>` + `ZwLoadDriver`.
  Still catches you at the driver module list (§H).
- **Stop the service before game launch, let EAC scan, then start.**
  Defeats the launcher-time scan but caught by b.dll's periodic rescan
  during gameplay (service table is re-enumerated every ~30 s per `06_
  svc_part1.md` cadence inference).

---

## §H — Module / driver enumeration (BONUS — tightly coupled to §A)

### §H.1 `NtQuerySystemInformation(SystemModuleInformation = 11)`

Primary kernel-driver enumerator. Returns `RTL_PROCESS_MODULES` with
`ImageBase`, `ImageSize`, `LoadCount`, `FullPathName`. Driver-side only.
Call sites live inside `04_driver_part1.md §callback-plumbing`.

### §H.2 Driver blacklist (pbrules `0x10/0x11/0x30/0x31/0x32`)

Byte-anchored from `FORTNITE_EAC_COMPLETE.md §15.1`:

| Driver | CVE | Category |
|-|-|-|
| `RTCore64.sys` | CVE-2019-16098 | MSI Afterburner — classic PT bypass |
| `GPC-U64.sys` | — | GIGABYTE |
| `ATSZIO64.sys` | CVE-2024-33222 | ASUS |
| `GDRV.sys` | CVE-2018-19320 | GIGABYTE |
| `DBUTIL_2_3.sys` | CVE-2021-21551 | Dell BIOS util |
| `WinRing0*.sys` | CVE-2020-14979 | OpenLibSys |
| `AsIO*.sys` | CVE-2021-28685/28686 | ASUS Aura |
| `EneIo.sys` / `eneio64.sys` | CVE-2020-12446 | ENE Tech |
| `NalDrv.sys` (`\Device\Nal`) + `iqvw64e.sys` | CVE-2015-2291 | Intel |
| `AMDRyzenMasterDriver.sys` | CVE-2023-20564 / CVE-2020-12928 | AMD |
| `cpuz141.sys` / `cpuz149.sys` | — | CPUID |
| `GLCKIO2.sys` | — | — |
| `HwRwDrv.sys` | — | — |
| `rzpnk.sys` | CVE-2017-14398 / CVE-2017-9769 | Razer Synapse |
| `piddrv64.sys` | — | — |

### §H.3 `error_deleted_driver` — the `kdmapper` tell

Classic `kdmapper` / manual-map pattern: driver loaded in
`PsLoadedModuleList` but `.sys` file deleted or absent. a.dll walks
each entry's `FullPathName` and tries `GetFileAttributesW` — if
`INVALID_FILE_ATTRIBUTES` and `GetLastError() == ERROR_FILE_NOT_FOUND`,
flag `error_deleted_driver`.

### §H.4 `error_unsigned_driver` — manual-map and SE_SIGNING_TYPE_NONE tell

Driver loaded with `SE_IMAGE_SIGNATURE_LEVEL == SE_SIGNING_LEVEL_UNSIGNED`
(0) or where `ZwQueryVirtualMemory` on the driver's base shows no
`MEM_IMAGE` backing. Flags `error_unsigned_driver`.

### §H.5 EnumProcessModules / K32EnumProcessModules

Not plaintext in any image. The modules-in-game-process enumeration
uses `PEB.Ldr.InLoadOrderModuleList` walk directly (byte-anchored in
a.dll fn `0x18001ae5a` — the "PEB `ntdll.dll` walker" per `_folder_
analysis_sections/02_adll_dossier.md` and `06_Complete_Detection_
Catalog_and_Flows.md`).

### §H.6 Suspicious DLL list (b.dll fn `0x1801cf9c0`)

```
apphelp.dll           (AppCompat shim — redirection vector)
bassmidi.dll          (BASS MIDI — unusual in game context)
bassmididrv.dll       (same family)
dnsapi.dll            (DNS tunnel vector)
imm32.dll             (IME — classic DLL hijack)
ntdll.dll             (duplicate / injected copy)
physxupdateloader.dll (nvidia update loader)
scrobj.dll            (Windows Script Runtime)
user32.dll            (duplicate injected)
ws2_32.dll            (duplicate injected)
```

Presence of any of these loaded from a non-System32 path → flag.

---

## §I — Cross-layer call-graph (which caller → which worker → which event)

```
                     +-------------------------------+
                     | pbrules.bin (AES-GCM / RSA)   |
                     | sections 0x01..0x80           |
                     +--------------+----------------+
                                    |
                                    v
+------------+   +--------+   +-----+-----+    +----------+   +-----------+
| launcher   |-->| a.dll  |-->|  svc.exe  |<-->| EACdrv   |<--| b.dll     |
| Toolhelp32 |   | NtQSI  |   | OpenSCM×6 |    | fmix64   |   | 237×0F05  |
| DS4W, IM   |   | 756str |   | OpenSvc×3 |    | 12 grps  |   | +PEBhash  |
+-----+------+   +---+----+   +-----+-----+    +----+-----+   +-----+-----+
      |              |              |               |               |
      v              v              v               v               v
error_forbidden_tool  error_        AntiCheat.     IOCTL 0x22E0xx   AntiCheat.
     (preflight)      kernel_*      Error.*        ring buffer      Error.*
                                    events         (SHM)            (hot loop)
                                       |                                |
                                       +----------------+---------------+
                                                        v
                                     datarouter.ol.epicgames.com /
                                     api.epicgames.dev/telemetry/
                                           data/.../sdkevents
                                                        |
                                                        v
                                     backend risk → account.ban
```

### §I.1 Primary scanner chain (hot gameplay loop)

```
b.dll Group 2 syscall site --> NtQuerySystemInformation(16/64)
                                --> handle table (every PID)
                                --> OpenProcess (Group 1/21)
                                --> NtQueryObject ObjectTypeInformation
                                --> if type=="Process" AND remote-pid has
                                    PROCESS_VM_READ on game-pid --> FLAG
```

### §I.2 Secondary chain (thread anomaly)

```
b.dll Group 2 --> NtQSI class 5 (SystemProcessInformation)
         --> walk game-pid SYSTEM_THREAD_INFORMATION[] array
         --> for each thread: NtGetContextThread(CONTEXT_DEBUG_REGISTERS)
             --> if Dr0..Dr3 != 0 --> FLAG (hwbp)
         --> for each thread: NtQueryInformationThread
             ThreadQuerySetWin32StartAddress
             --> if StartAddress NOT in VadImageMap signed module --> FLAG
         --> for each thread: NtGetContextThread(CONTEXT_CONTROL) --> 
             check RIP in VadImageMap signed module
```

### §I.3 Kernel-side chain (callback-driven)

```
PsSetCreateProcessNotifyRoutineEx (NtFB) --> on Create
         --> image hash + parent PID classification
         --> veto blacklisted tool launch pre-execution (STATUS_ACCESS_DENIED)
         --> record ErrRpt_GameCrashExitStatus (+7 more) on exit

PsSetCreateThreadNotifyRoutine (NtFf) --> on Create
         --> ETHREAD.StartAddress check (build-indexed offset)
         --> publication via lock cmpxchg [record+0x4e8]
         --> per-thread record 0x78B bytes

PsSetLoadImageNotifyRoutine (NtFL) --> on Load
         --> pid==0 kernel-image path (204 ops)
         --> reject if path contains ':' or NULs
         --> exclude \drivers\ and 5 graphics images
```

---

## §J — Bypass surface analysis (consolidated)

### §J.1 Layer-by-layer bypass cost

| Layer | Bypass technique | Cost | Longevity |
|-|-|-|-|
| L0 launcher | Patch 3 blacklist strings or IAT-hook `Process32FirstW` | trivial | hours (launcher-only; no signature) |
| L1 a.dll (preflight) | Skip a.dll entirely by invoking the launcher-wrapper replacement (`pocs/eac-launcher-wrapper`) | medium | days (a.dll signature + session TLS pin) |
| L2 b.dll | Blind the scanner via kernel driver (e.g. Sam's `pocs/eac-blinder-integrated`) that filters the IOCTL ring or spoofs the `SystemHandle/ProcessInformation` reply | high | weeks (behavioral fingerprint — missing events get noticed server-side) |
| L3 driver | Disable the driver's `MajorFunction[0xE]` DEVICE_CONTROL handler (rage-drv NULL variant in `pocs/eac-blinder-integrated/rage_drv_NULL.sys`) | high | weeks (same) |
| L4 svc.exe | Replace svc.exe with the emulator skeleton in `pocs/eac-service-emu/` | medium | days (SCM state is observable from the launcher side) |
| L5 EOSSDK | Hook `EOS_AntiCheatClient_*` exports pre-session | low | hours (session-init integrity check catches this) |

### §J.2 What survives every bypass we have

Even with L0+L1+L4 fully bypassed, the following signals still fire:

1. **Telemetry gap** — svc.exe is expected to post to `datarouter.ol.
   epicgames.com/datarouter/api/v1/public/data` (AppID
   `easyanticheat`, UploadType `eteventstream`) with heartbeats on a
   ~30 s cadence. Zero events for N minutes → server-side suspicion.
2. **Driver `MajorFunction[0xE]` must respond** — the launcher issues
   a session-init IOCTL that expects a specific VMP-seeded reply.
   NULL handler = instant fail. The POC in `rage_drv.sys` responds
   with a structured but invalid reply; this works short-term because
   the server-side verification of the reply is `[inf]` (we have not
   byte-anchored the server-side check).
3. **Gossip-protocol presence check** — `gossip.easyanticheat.net`
   peer-to-peer announces client fingerprints; missing announcements
   from a known-registered account raise `AntiCheat.Error.NoGossip`
   flag [inf].
4. **Hydra multi-head detection** — `hydra.easyanticheat.net` runs ML
   on behavior patterns (reaction time, snap-to-head, aim-shake
   distribution). No usermode bypass helps.

### §J.3 The blinder pattern (Sam's POCs — recap)

`pocs/eac-blinder-integrated/`:

- `rage_drv.sys` — kernel blinder; hooks the chain
  `IoCreateDevice`/`IoDeviceControl` for EAC's major-function table
  and filters §A/§C/§D results before they return to b.dll
- `rage_drv_NULL.sys` — same, but zero-filled reply (faster, noisier)
- `usermode/response_faker` — client-side half; intercepts b.dll's
  IOCTL request and synthesizes a clean reply without the driver
  being touched at all

`pocs/eac-emu-stub/` — b.dll emulator skeleton (recovers the hash-
dispatch tables by replaying each syscall site with Unicorn + a shim
ntdll export table).

---

## §K — Emulation recipes

### §K.1 Dumpulator recipe for b.dll syscall SSNs

Problem: 105 of 106 `.text` syscall sites XOR their SSN against a
stack-slot key that is only populated by live runtime initialization.
Static disasm alone cannot recover the SSN.

Recipe (per `26_bdll_syscall_table.md` methodology):

```python
# scratchpad/recover_bdll_ssns.py
from dumpulator import Dumpulator
import struct, re

dp = Dumpulator(r'C:\Users\researcher\Downloads\eac\tools\dumps\adll_loaded_v2.dmp',
                quiet=True)

# 106 .text syscall sites from 26_bdll_syscall_table.md
sites = [
    0x18001916b, 0x1800272f7, 0x180027410, 0x180027578, 0x180029638,
    # ... full 106 ...
]

# Walk back up to 0x100 bytes to find the XOR-imm32 and the
# syscall prologue, then execute from the prologue with a seeded
# PEB/TEB and read eax immediately before 0F 05.

ssn_map = {}
for site in sites:
    # find backward `xor eax, imm32` or stack-slot variants
    prologue = find_syscall_prologue(dp, site, window=0x100)
    dp.rip = prologue
    # stub replace 0F 05 with hlt to break out
    dp.mem.write(site, b'\xf4')     # hlt
    dp.start(prologue)
    ssn_map[site] = dp.eax
    dp.mem.restore(site, b'\x0f\x05')

# Cross-reference with the j00ru W11 24H2 table to get Nt* names.
```

Output: `ssn_map[site]` → SSN; then look up `Nt*` name in a current
`j00ru/windows-syscalls` table for the live W11 build.

### §K.2 svc.exe stand-in for L4 bypass

`pocs/eac-service-emu/` skeleton:

- Register with SCM under name `EasyAntiCheat_EOS`
- Respond to `SERVICE_CONTROL_STOP/START/INTERROGATE`
- Open a named pipe `\\.\pipe\EasyAntiCheat_EOS_<pid>`
- Reply to launcher's version-request IPC with the exact bytes svc.exe
  emits at fn `0x41b100` (byte-anchor: send the 32-byte header +
  "version=X.Y.Z;build=NNNN;" payload format)

Byte-anchor for the version string format lives at svc.exe `.rdata
0x4bd918 "GetModuleFileName failed with %i"` region — the surrounding
32 bytes carry the format template.

### §K.3 pbrules.bin decrypt + replay

```python
# scratchpad/pbrules_decode.py
import zstandard, struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Fetch raw blob from modules-cdn or extract from a live
# EACserver session. Byte format per 15.4:
#   [16B magic] [12B IV] [16B GCM tag] [raw ciphertext]
# Key derived from session seed; for static analysis use the
# shipped default key byte-anchored at a.dll runtime .rdata (gap:
# key extraction not performed in this session).

blob = open('pbrules.bin', 'rb').read()
iv, tag, ct = blob[16:28], blob[28:44], blob[44:]
aes = AESGCM(SESSION_KEY)     # [inf — not byte-anchored]
pt = aes.decrypt(iv, ct + tag, associated_data=b'')

# Decompress zstd
dctx = zstandard.ZstdDecompressor()
decompressed = dctx.decompress(pt)

# RSA signature verify (CA11-signed per master doc §14)
# ... (unimplemented — requires embedded CA11 pubkey; byte-anchored at
# a.dll 0x000f4d50 + b.dll 0x002f46c0)

# Then walk the section table
pos = 0
while pos < len(decompressed):
    section_type = decompressed[pos]
    section_len = struct.unpack_from('<I', decompressed, pos+1)[0]
    body = decompressed[pos+5:pos+5+section_len]
    if section_type == 0x01:   # process names
        for name in body.split(b'\x00\x00'):
            print('process:', name.decode('utf-16-le', errors='replace'))
    elif section_type == 0x11:
        for name in body.split(b'\x00\x00'):
            print('driver:', name.decode('utf-16-le', errors='replace'))
    elif section_type == 0x20:
        # window classes
        pass
    # ...
    pos += 5 + section_len
```

### §K.4 Driver IOCTL emulator (session-handshake only)

Per `BAN_PIPELINE_WALKTHROUGH.md` 25-row IOCTL table, 13 of 15 IOCTLs
are VMP-locked. The 2 known IOCTLs (SESSION_AUTH 0x812, CALLBACK_DUMP
0x814) have enough byte-anchoring to emulate:

```c
// pocs/eac-service-emu/driver_stub.c
NTSTATUS DeviceControl(DEVICE_OBJECT* dev, IRP* irp) {
    IO_STACK_LOCATION* isl = IoGetCurrentIrpStackLocation(irp);
    ULONG code = isl->Parameters.DeviceIoControl.IoControlCode;
    
    switch (code) {
    case 0x812:  // SESSION_AUTH
        // Reply with KEY3 = 0x7D138C06E585A82F in the expected slot.
        // Site-const 0x16FB9E5B96244A86 is the challenge nonce.
        // Write 64 bytes starting with the KEY3 at offset 0, then
        // 56 bytes of session-derived AES-GCM tag (inferred; not
        // byte-anchored).
        break;
    case 0x814:  // CALLBACK_DUMP
        // PspCreateProcessNotifyRoutine array walk — reply with
        // ONLY the entries that correspond to kernel modules that
        // are in pbrules 0x60 whitelist.
        break;
    // 13 more VMP-locked — fail until byte-anchored.
    }
    IoCompleteRequest(irp, IO_NO_INCREMENT);
    return STATUS_SUCCESS;
}
```

### §K.5 Full L0+L1+L4 bypass harness order

1. Replace `FortniteClient-Win64-Shipping_EAC_EOS.exe` with
   `pocs/eac-launcher-wrapper` (skips a.dll preflight entirely)
2. Replace `EasyAntiCheat_EOS.exe` with the service emu from
   `pocs/eac-service-emu` + signed cert pair
   (`embedded_launcher_cert.der` byte-anchor)
3. Install a benign driver that responds to the `\\.\EasyAntiCheat
   _EOS` device create but NULL-handles `MajorFunction[0xE]` — this
   is `pocs/eac-blinder-integrated/rage_drv_NULL.sys`
4. Leave b.dll untouched inside the game process; instead run
   `pocs/eac-emu-stub` alongside to intercept its IOCTLs via
   `response_faker` before they reach the driver
5. Boot. Expect:
   - Launcher succeeds (step 1 + step 3 handshake)
   - Service reports running (step 2)
   - b.dll loads and starts scanning (step 4 filters the output)
   - Telemetry endpoints receive non-zero events (step 2 emits a
     plausible heartbeat template)

**Known server-side detection you WILL still hit:**

- Behavioral ML (hydra) — not bypassable usermode-side
- Replay-nonce reuse — the driver's session-init nonce includes a
  server-provided seed; replaying the same nonce twice = flagged
- CRL freshness — `base.cer` + `base.bin` CA11 chain; if the client
  reports a stale CRL window → `error_certificate_validation`

---

## §L — Verification / telemetry byte-anchors

### §L.1 String VAs feeding each event family

| Event / error | Byte VA | Source |
|-|-|-|
| `launcher_error.error_forbidden_tool` | a.dll runtime `0x1800fea2d` | §E.2 |
| `launcher_error.error_forbidden_driver` | a.dll runtime `0x1800fe781` | §E.2 |
| `launcher_error.error_deleted_driver` | a.dll runtime `0x1800fe7dc` | §E.2 |
| `launcher_error.error_unsigned_driver` | a.dll runtime `0x1800fe800` | §E.2 |
| `AntiCheat.Error.IntegrityViolation` | svc.exe case 5 at `0x00413798` | `BAN_PIPELINE_WALKTHROUGH.md` 23-row svc event table |
| `[AntiCheatClient] QueryServiceStatus … throttling` | EOSSDK `.rdata 0x181bbcf54` | §G.1 |
| `[AntiCheatServer] QueryServiceStatus … throttling` | EOSSDK `.rdata 0x181bc8444` | §G.1 |
| `Anti-cheat service disabled on backend.` | EOSSDK `.rdata` (byte-anchor in `_folder_analysis_sections/08_eossdk.md`) | Backend kill switch |

### §L.2 Telemetry endpoints (byte-anchored, from master factsheet)

```
https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
    AppID=EOSSDK.AntiCheatExt.Service
    UploadType=sdkevents
    
https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
    AppID=easyanticheat
    UploadType=eteventstream
    
https://api.epicgames.dev/telemetry/data/api/v1/public/data/clients
    (client-registration endpoint)
```

### §L.3 Pre-emptive scanner endpoints

```
scout.easyanticheat.net  /  scout-ags.easyanticheat.net
    — pre-emptive scanner tier; polled by svc.exe
    — [inf] RPC protocol; not byte-anchored
```

---

## §M — Known gaps and inferred-vs-byte-anchored map

### §M.1 Byte-anchored facts (confirmed via pefile parse against on-disk binaries)

- Every API name + IAT VA + call-site VA table in §A–§G is a fresh
  parse of the on-disk binaries (date of fact: 2026-12-07).
- a.dll runtime `.rdata` strings in §E.1 and §E.2 are byte-identical
  to `tools/dumps/adll_01__rdata_runtime.bin` offsets listed.
- Driver hash-group VAs in §A.1 come from `_folder_analysis_sections/
  05_driver_part2.md` fmix64 clustering (byte-anchored previously).
- b.dll splitmix64-m2 hits + syscall-site RVAs in §A.5 come from
  `source_mds/25_splitmix64_clustering_bdll.md` and `26_bdll_syscall_
  table.md`.

### §M.2 Inferred facts (consistent with evidence, not byte-proved)

- Specific `OpenProcess` desired-access flags per call site in §B.2
  (inferred from paired next-call; needs IDA xref confirmation).
- The specific SSN → `Nt*` mapping for the 105 non-const-folded
  b.dll syscall sites (requires live dumpulator replay — see §K.1).
- Full pbrules.bin section contents for a given deployment
  (encrypted; requires AES-GCM key extraction, which is `[gap]`).
- Sibling checks for `OpenProcess` vs `NtQueryObject` time-delta
  (inferred from the handle-classify loop skeleton in §C.2).

### §M.3 Open gaps (would-be byte-anchors not yet obtained)

1. **b.dll process-name hash function.** Image-name blacklist must
   hash before compare, else the `.rdata` plaintext would list them.
   Hash algorithm not yet identified; candidates are splitmix64-m2
   (used elsewhere), FNV-1a (not byte-anchored), xxHash64 at
   `0x18023f0a0` (used for memory not names).
2. **IOCTL `0x22E04B` SESSION_AUTH reply format past byte 0..31.**
   KEY3 byte-anchored; nonce challenge byte-anchored; AES-GCM tag
   format `[inf]`.
3. **pbrules.bin AES-GCM key.** Required for live pbrules decode;
   present in a.dll runtime `.data` but not located.
4. **Driver `MajorFunction[0xE]` per-IOCTL reply schema for 13 of 15
   IOCTLs** (per `BAN_PIPELINE_WALKTHROUGH.md`).
5. **Scout.easyanticheat.net wire protocol.** Pre-emptive scanner tier
   endpoint is known; request/response schema is `[inf]`.
6. **Gossip protocol byte format** (`gossip.easyanticheat.net`).
7. **Full window_scanner implementation in b.dll** — fn VA not
   isolated; inferred from `06_Complete_Detection_Catalog_and_Flows.
   md §Window & Overlay Enumeration` behaviour.

### §M.4 Reproducibility bundle

Every byte-anchor in §A–§H is reproducible with:

```powershell
cd C:\Users\researcher\Downloads\eac
python -I scripts\scan_pe.py EasyAntiCheat_EOS.exe   > svc.scan.txt
python -I scripts\scan_pe.py FortniteClient-Win64-Shipping_EAC_EOS.exe > launcher.scan.txt
python -I scripts\scan_pe.py binaries\EOSSDK-Win64-Shipping.dll        > eossdk.scan.txt
python -I scripts\extract_strings.py tools\dumps\adll_01__rdata_runtime.bin
python -I scripts\iat_xref_va.py EasyAntiCheat_EOS.exe FortniteClient-Win64-Shipping_EAC_EOS.exe binaries\EOSSDK-Win64-Shipping.dll
```

Scripts live in the scratchpad at:
```
C:\Users\researcher\AppData\Local\Temp\claude\34185b9c8e11551f\
    ba2ec1fb-1275-4491-a9c1-62192582ec58\scratchpad\
    { scan_pe.py , raw_scan.py , extract_strings.py , iat_xref.py ,
      iat_xref_va.py , adll_sections.py }
```

---

## §N — Cross-references

| Section here | Deeper source |
|-|-|
| §A.5 syscall sites | `source_mds/26_bdll_syscall_table.md` (all 106 enumerated) |
| §A.5 hash clustering | `source_mds/25_splitmix64_clustering_bdll.md` (1,973 sites) |
| §A kernel groups | `_folder_analysis_sections/05_driver_part2.md` (Groups 2/3/4/12/13/17/18/19) |
| §E.1 blacklist strings | `tools/dumps/adll_01__rdata_runtime.bin.strings.txt` (756 strings) |
| §F window scanner | `06_Complete_Detection_Catalog_and_Flows.md §Window & Overlay` + `source_mds/32_overlay_window_detection.md` |
| §H driver blacklist | `FORTNITE_EAC_COMPLETE.md §15.1` + `source_mds/*driver_blacklist*.md` |
| §I kernel callbacks | `external_research/eac-eos-fortnite-analysis-UC/docs/03_Kernel_Callbacks_and_Enforcement.md` |
| §K.1 dumpulator recipe | `source_mds/26_bdll_syscall_table.md §SSN resolution scheme` |
| §K.4 IOCTL table | `BAN_PIPELINE_WALKTHROUGH.md` (25-row IOCTL semantic table) |
| §K.5 bypass harness | `pocs/eac-blinder-integrated/`, `pocs/eac-emu-stub/`, `pocs/eac-service-emu/`, `pocs/eac-launcher-wrapper/` |
| §L telemetry | `HANDBOOK_INVENTORY_FACTSHEET.md` (endpoints block) |

---

*End of EAC_PROCESS_ENUMERATION.md — 2026-12-07.
Byte-anchored where plaintext survives; `[inf]` where the source is
encrypted, VMP'd, or runtime-seeded. Reproducibility bundle in §M.4.*
