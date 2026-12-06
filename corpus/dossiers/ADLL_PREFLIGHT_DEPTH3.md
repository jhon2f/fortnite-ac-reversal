# a.dll Preflight 3-Depth Full-Caller-Graph Probe Catalog (Stage 115)

Starting at preflight orchestrator `0x18008f1b6` this script builds a
**strict 3-depth E8 call-graph** (direct `call rel32` only; indirect
/ register / dispatcher targets are not followed) and classifies every
reached function with **stronger evidence rules** than Stage 95.

## 0. Graph shape

| metric | value |
|---|---:|
| depth-0 (orchestrator) | 1 |
| depth-1 direct callees | 69 |
| depth-2 callees        | 21 |
| depth-3 callees        | 6 |
| **total graph nodes**  | **97** |
| VMP-wrapped (`indirect dispatch`) | 0 |
| native (classifiable)             | 97 |

## 1. Stricter category counts (fn-level)

Evidence requirements:
- **vm_detect**  : `CPUID` *and* subsequent `CMP` against VBox / VMware / KVM / Hv# / Xen / TCG / bhyve / HAXM / Parallels / Microsoft Hv vendor literal (4-byte imm or .rdata-pointed vendor string) within 60 insns.
- **timing**     : `RDTSC`/`RDTSCP` *twice* within 80 insns, with `SUB` between them *and* a later `CMP reg, imm` (imm < 2^40) acting on the delta.
- **antidebug**  : IAT call to a debugger-probe API with a cond-branch within 20 insns, or a direct `gs:[0x60]` (PEB) read followed by read of offset `+2` (BeingDebugged) / `+0x68` (NtGlobalFlag).
- **mutex**      : `Create*/Open*` of Event/Mutex/Semaphore with a resolvable `.rdata` / `.data` wide/ANSI name argument.
- **module_presence** : `LoadLibrary*`/`GetModuleHandle*`/`GetProcAddress` with branch on NULL/non-NULL.
- **registry / path / env / cpu_feature** : classic API-family match.

| category | fn count |
|---|---:|
| indirect_dispatch (VMP) | 0 |
| vm_detect (strict)      | 0 |
| timing (strict)         | 0 |
| antidebug (strict)      | 6 |
| mutex                   | 2 |
| module_presence         | 1 |
| registry                | 0 |
| path                    | 1 |
| env                     | 1 |
| cpu_feature             | 0 |

## 2. Full IAT call distribution across the 3-depth graph

- Total IAT call *sites*: **50**
- Unique imported APIs : **23**

| api | # call sites | # distinct callers |
|---|---:|---:|
| `KERNEL32.dll!GetLastError` | 11 | 3 |
| `ADVAPI32.dll!CloseServiceHandle` | 5 | 2 |
| `ADVAPI32.dll!OpenServiceW` | 3 | 2 |
| `KERNEL32.dll!CloseHandle` | 3 | 2 |
| `KERNEL32.dll!LoadLibraryW` | 3 | 3 |
| `KERNEL32.dll!OpenEventW` | 3 | 1 |
| `ADVAPI32.dll!OpenSCManagerW` | 2 | 2 |
| `ADVAPI32.dll!QueryServiceStatus` | 2 | 1 |
| `ADVAPI32.dll!StartServiceW` | 2 | 1 |
| `KERNEL32.dll!GetLocaleInfoW` | 2 | 1 |
| `KERNEL32.dll!WaitForSingleObject` | 2 | 2 |
| `ADVAPI32.dll!QueryServiceConfigW` | 1 | 1 |
| `KERNEL32.dll!CreateEventW` | 1 | 1 |
| `KERNEL32.dll!CreateThread` | 1 | 1 |
| `KERNEL32.dll!DeleteFileW` | 1 | 1 |
| `KERNEL32.dll!GetExitCodeProcess` | 1 | 1 |
| `KERNEL32.dll!GetModuleHandleW` | 1 | 1 |
| `KERNEL32.dll!GetSystemTimeAsFileTime` | 1 | 1 |
| `KERNEL32.dll!GetTempPathW` | 1 | 1 |
| `KERNEL32.dll!MapViewOfFile` | 1 | 1 |
| `KERNEL32.dll!OpenFileMappingW` | 1 | 1 |
| `KERNEL32.dll!SetEnvironmentVariableW` | 1 | 1 |
| `KERNEL32.dll!SetEvent` | 1 | 1 |

## 3. Top-10 most-likely real probes (ranked by strict evidence)

Score = 5×vm_strict + 4×timing_strict + 4×antidebug_strict + 2×mutex + 1×module + 1×registry + 1×cpu_feature.

| rank | fn_va | depth | size | score | vm | timing | adbg | mutex | module | APIs touched |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `0x18009bb6e` | 1 | 0x500f | 6 | 0 | 0 | 0 | 3 | 0 | CloseHandle, GetLastError, MapViewOfFile, OpenEventW… |
| 2 | `0x1800065fb` | 1 | 0x8b7 | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 3 | `0x180007c08` | 1 | 0x33e4 | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 4 | `0x180041ec2` | 1 | 0x295 | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 5 | `0x18004248f` | 1 | 0x41d | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 6 | `0x180042f6e` | 1 | 0x5db | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 7 | `0x180044691` | 1 | 0x313 | 4 | 0 | 0 | 1 | 0 | 0 |  |
| 8 | `0x18008f1b6` | 0 | 0x77fe | 3 | 0 | 0 | 0 | 1 | 1 | CreateEventW, DeleteFileW, GetLastError, GetModuleHandleW… |

## 4. Top-10 probe evidence detail

### 1. `0x18009bb6e` (depth=1, size=0x500f, score=6)

- category tags : ['mutex']
- Mutex / event names:
  - `KERNEL32.dll!OpenEventW`@`0x18009bd6d` name=`-`
  - `KERNEL32.dll!OpenEventW`@`0x18009bd89` name=`-`
  - `KERNEL32.dll!OpenEventW`@`0x18009bdc0` name=`-`

### 2. `0x1800065fb` (depth=1, size=0x8b7, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180006e87` cmp=`-` act=`direct PEB read`

### 3. `0x180007c08` (depth=1, size=0x33e4, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180008ecd` cmp=`-` act=`direct PEB read`

### 4. `0x180041ec2` (depth=1, size=0x295, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180042135` cmp=`-` act=`direct PEB read`

### 5. `0x18004248f` (depth=1, size=0x41d, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180042885` cmp=`-` act=`direct PEB read`

### 6. `0x180042f6e` (depth=1, size=0x5db, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180043511` cmp=`-` act=`direct PEB read`

### 7. `0x180044691` (depth=1, size=0x313, score=4)

- category tags : ['antidebug']
- Antidebug evidence:
  - `peb.BeingDebugged/NtGlobalFlag`@`0x180044980` cmp=`-` act=`direct PEB read`

### 8. `0x18008f1b6` (depth=0, size=0x77fe, score=3)

- category tags : ['env', 'module_presence', 'mutex', 'path']
- Mutex / event names:
  - `KERNEL32.dll!CreateEventW`@`0x180092117` name=`-`
- Module-presence hits:
  - `KERNEL32.dll!GetModuleHandleW`@`0x180090ca1`  rcx=`ntdll.dll`

## 5. Notes on strictness

- Stage 95 ranked the orchestrator's top "probe" by density of `IAT_CALL -> TEST/CMP -> cond-branch`, which Stage 102 later flagged as counting telemetry call sites.  This stage therefore **requires API-family match** on top of the cmp/branch pattern, and reserves `vm_detect` / `timing` for primitives that pair the probe insn with a real discriminator (vendor-string compare / bounded delta cmp).
- VMP-wrapped functions (0) are flagged `indirect_dispatch` and NOT further categorised: their visible IAT list is still extracted (for the surface IAT distribution in section 2), but the register/op meaning is determined only after VM-enter.
- Call-graph is strict 3-depth: depth-1 are direct `E8` callees of the orchestrator at `0x18008f1b6`; depth-2 are their direct `E8` callees; depth-3 are the callees' callees.  Call-site targets are normalised to the enclosing `RUNTIME_FUNCTION` entry to avoid double-counting mid-fn landing pads.
