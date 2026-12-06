# a.dll Preflight - 20 Key Probes (Stage 95)

2-depth E8 call-graph from orchestrator `0x18008f1b6`.

## 0. Graph shape

| metric | value |
|---|---:|
| depth-0 (orchestrator) | 1 |
| depth-1 direct callees | 69 |
| depth-2 indirect callees | 21 |
| total graph nodes | 91 |
| functions scanned | 91 |
| probe-like functions (density>0) | 6 |

## 1. Top 20 probe functions ranked by probe-density

| rank | fn_va | depth | size | iat_calls | strings | cpuid/rdtsc/etc | density |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `0x180097740` | 1 | 0x442e | 20 | 31 | - | 11 |
| 2 | `0x18009bb6e` | 1 | 0x500f | 13 | 24 | - | 9 |
| 3 | `0x18008f1b6` | 0 | 0x77fe | 7 | 124 | - | 4 |
| 4 | `0x18001205c` | 1 | 0x689 | 2 | 0 | - | 2 |
| 5 | `0x18007e860` | 1 | 0xf763 | 1 | 30 | cpuid | 2 |
| 6 | `0x1800a3d36` | 1 | 0x1cc1 | 4 | 0 | - | 2 |

## 2. Per-function detail (top 20)

### 1. `0x180097740`  (depth=1, size=0x442e, density=11)

- categories: other
- IAT calls: 20
- string refs: 31
- special insns: 0
- probe patterns (IAT -> test/cmp -> cond-branch): 11

  IAT calls:

  | site | api |
  |---|---|
  | `0x180097816` | `ADVAPI32.dll!OpenSCManagerW` |
  | `0x18009789c` | `ADVAPI32.dll!OpenServiceW` |
  | `0x1800978c6` | `ADVAPI32.dll!QueryServiceStatus` |
  | `0x1800978d8` | `ADVAPI32.dll!CloseServiceHandle` |
  | `0x180097cb7` | `ADVAPI32.dll!StartServiceW` |
  | `0x180097cd9` | `KERNEL32.dll!GetLastError` |
  | `0x180097d60` | `ADVAPI32.dll!QueryServiceConfigW` |
  | `0x180098242` | `KERNEL32.dll!WaitForSingleObject` |
  | `0x180098261` | `KERNEL32.dll!GetExitCodeProcess` |
  | `0x18009826f` | `KERNEL32.dll!CloseHandle` |

  String refs (first 10):

  - `0x180097949` -> `0x1800f7e90` : `"An incompatible Easy Anti-Cheat service is already running. Please exit other running games or r"`
  - `0x18009795a` -> `0x1800fed2e` : `"launcher_error.error_incompatible_service"`
  - `0x180098555` -> `0x1800f7ac0` : `"Easy Anti-Cheat cannot run under Windows Safe Mode"`
  - `0x180098566` -> `0x1800fecfa` : `"launcher_error.error_safe_mode"`
  - `0x180098bfc` -> `0x1800fe540` : `"setup_error.error_service_ex"`
  - `0x180098eca` -> `0x1800f7f00` : `"Easy Anti-Cheat is not installed."`
  - `0x180098edb` -> `0x1800fedca` : `"setup_error.error_not_installed"`
  - `0x180099a8a` -> `0x1800f7e70` : `"Cannot create service {0}"`
  - `0x180099ccf` -> `0x1800fefd9` : `"SERVICE_PAUSED"`
  - `0x18009a41b` -> `0x1800ffbbc` : `"shell32.dll"`

  Probe patterns (first 8):

  - `0x180097816` `ADVAPI32.dll!OpenSCManagerW` -> `test rax, rax`@`0x18009781c` -> `je 0x1800985c0`@`0x180097824`
  - `0x18009789c` `ADVAPI32.dll!OpenServiceW` -> `test rax, rax`@`0x1800978a2` -> `je 0x180097b0e`@`0x1800978a5`
  - `0x1800978d8` `ADVAPI32.dll!CloseServiceHandle` -> `test ebx, ebx`@`0x1800978de` -> `je 0x180097b0e`@`0x1800978e0`
  - `0x180097b3c` `ADVAPI32.dll!OpenServiceW` -> `test rax, rax`@`0x180097b42` -> `je 0x180098e3a`@`0x180097b45`
  - `0x180097b59` `ADVAPI32.dll!QueryServiceStatus` -> `test eax, eax`@`0x180097b5f` -> `je 0x1800990a0`@`0x180097b69`
  - `0x180097cb7` `ADVAPI32.dll!StartServiceW` -> `test eax, eax`@`0x180097cbd` -> `jne 0x18009840e`@`0x180097cd3`
  - `0x180097d60` `ADVAPI32.dll!QueryServiceConfigW` -> `test eax, eax`@`0x180097d66` -> `je 0x1800983b1`@`0x180097d68`
  - `0x18009826f` `KERNEL32.dll!CloseHandle` -> `cmp dword ptr [rdi], 0`@`0x180098275` -> `je 0x18009ba0c`@`0x180098278`

### 2. `0x18009bb6e`  (depth=1, size=0x500f, density=9)

- categories: mutex, other
- IAT calls: 13
- string refs: 24
- special insns: 0
- probe patterns (IAT -> test/cmp -> cond-branch): 9

  IAT calls:

  | site | api |
  |---|---|
  | `0x18009bd6d` | `KERNEL32.dll!OpenEventW` |
  | `0x18009bea2` | `KERNEL32.dll!OpenFileMappingW` |
  | `0x18009bed1` | `KERNEL32.dll!MapViewOfFile` |
  | `0x18009c1a8` | `KERNEL32.dll!GetLastError` |
  | `0x18009f0eb` | `KERNEL32.dll!SetEvent` |
  | `0x18009f113` | `KERNEL32.dll!WaitForSingleObject` |
  | `0x18009fb63` | `KERNEL32.dll!CloseHandle` |

  String refs (first 10):

  - `0x18009c994` -> `0x1800fe55d` : `"launcher_error.error_generic_ex"`
  - `0x18009c9dd` -> `0x1800f7860` : `"Unexpected error. {0}"`
  - `0x18009e12e` -> `0x180103000` : `"&I........_.....136[.711..^..D..R.P+.~35....E.3`-.T..HHv......v.m!..D.V..L..X...M0.j....0.a....."`
  - `0x18009e1ed` -> `0x1800ff4b0` : `"(Code: {0})"`
  - `0x18009f1ba` -> `0x1800ff48b` : `"Initialization timeout."`
  - `0x18009fd7b` -> `0x1800ff4bc` : `"(SetEvent failed: {0})"`
  - `0x1800a041f` -> `0x1800ff618` : `"WaitForSingleObject failed ("`

  Probe patterns (first 8):

  - `0x18009bd6d` `KERNEL32.dll!OpenEventW` -> `test rax, rax`@`0x18009bd73` -> `je 0x18009bde1`@`0x18009bd76`
  - `0x18009bd89` `KERNEL32.dll!OpenEventW` -> `test r14, r14`@`0x18009bd95` -> `je 0x18009bde5`@`0x18009bd98`
  - `0x18009bdc0` `KERNEL32.dll!OpenEventW` -> `test rax, rax`@`0x18009bdd2` -> `jne 0x18009be34`@`0x18009bdd5`
  - `0x18009bea2` `KERNEL32.dll!OpenFileMappingW` -> `test rax, rax`@`0x18009beb4` -> `je 0x18009c428`@`0x18009beb7`
  - `0x18009bed1` `KERNEL32.dll!MapViewOfFile` -> `test rbp, rbp`@`0x18009bee6` -> `je 0x18009c428`@`0x18009bee9`
  - `0x18009f0eb` `KERNEL32.dll!SetEvent` -> `test eax, eax`@`0x18009f0f1` -> `je 0x18009fd26`@`0x18009f0fd`
  - `0x18009f113` `KERNEL32.dll!WaitForSingleObject` -> `test eax, eax`@`0x18009f119` -> `je 0x1800a02b4`@`0x18009f11b`
  - `0x18009fb63` `KERNEL32.dll!CloseHandle` -> `test r14, r14`@`0x18009fb69` -> `je 0x18009fb77`@`0x18009fb6c`

### 3. `0x18008f1b6`  (depth=0, size=0x77fe, density=4)

- categories: module, mutex, other
- IAT calls: 7
- string refs: 124
- special insns: 0
- probe patterns (IAT -> test/cmp -> cond-branch): 4

  IAT calls:

  | site | api |
  |---|---|
  | `0x18008f629` | `KERNEL32.dll!LoadLibraryW` |
  | `0x180090ca1` | `KERNEL32.dll!GetModuleHandleW` |
  | `0x1800918e5` | `KERNEL32.dll!SetEnvironmentVariableW` |
  | `0x180091c99` | `KERNEL32.dll!GetTempPathW` |
  | `0x180092117` | `KERNEL32.dll!CreateEventW` |
  | `0x180092420` | `KERNEL32.dll!GetLastError` |
  | `0x18009667f` | `KERNEL32.dll!DeleteFileW` |

  String refs (first 10):

  - `0x18008f589` -> `0x1800f55c5` : `"8.@....1...S...`.\..UF..pX.\"....5#./6.>.`..........8....$.w..I.........y...~..h.Q..V...pj.Osi.r"`
  - `0x18008f622` -> `0x1800ffbec` : `"gdi32.dll"`
  - `0x18008f7fb` -> `0x1800ff2ec` : `"launcher_error.error_unsupported_arm64"`
  - `0x18008f824` -> `0x1800f7940` : `"ARM64 CPU is not supported."`
  - `0x18008fa5b` -> `0x1800feda1` : `"launcher_error.error_win10_22h2_required"`
  - `0x18008fa70` -> `0x1800f8070` : `"Windows 10 version 22H2 or newer is required. Please upgrade your OS."`
  - `0x18008fb7c` -> `0x1800fea9e` : `"%i.%i.%i"`
  - `0x180090219` -> `0x1800fe9fb` : `"launcher_error.error_uncpath_forbidden"`
  - `0x180090248` -> `0x1800f80c0` : `"Failed to get the process' path"`
  - `0x18009066c` -> `0x1800feac5` : `"launcher_error.error_case_sensitive_game_path"`

  Probe patterns (first 8):

  - `0x180090ca1` `KERNEL32.dll!GetModuleHandleW` -> `test rax, rax`@`0x180090ca7` -> `je 0x1800910f4`@`0x180090cb4`
  - `0x1800918e5` `KERNEL32.dll!SetEnvironmentVariableW` -> `test eax, eax`@`0x1800918eb` -> `jne 0x180091aa8`@`0x1800918fb`
  - `0x180091c99` `KERNEL32.dll!GetTempPathW` -> `cmp eax, ecx`@`0x180091ca6` -> `ja 0x180096479`@`0x180091ca8`
  - `0x180092117` `KERNEL32.dll!CreateEventW` -> `test rax, rax`@`0x180092124` -> `je 0x1800923e2`@`0x180092127`

### 4. `0x18001205c`  (depth=1, size=0x689, density=2)

- categories: other
- IAT calls: 2
- string refs: 0
- special insns: 0
- probe patterns (IAT -> test/cmp -> cond-branch): 2

  IAT calls:

  | site | api |
  |---|---|
  | `0x18001211f` | `KERNEL32.dll!GetLocaleInfoW` |

  Probe patterns (first 8):

  - `0x18001211f` `KERNEL32.dll!GetLocaleInfoW` -> `test eax, eax`@`0x180012125` -> `jle 0x1800126ce`@`0x180012127`
  - `0x18001246e` `KERNEL32.dll!GetLocaleInfoW` -> `test eax, eax`@`0x180012474` -> `jle 0x18001255b`@`0x180012476`

### 5. `0x18007e860`  (depth=1, size=0xf763, density=2)

- categories: timing, vm_detect
- IAT calls: 1
- string refs: 30
- special insns: 2
- probe patterns (IAT -> test/cmp -> cond-branch): 0

  IAT calls:

  | site | api |
  |---|---|
  | `0x18007ef81` | `KERNEL32.dll!GetSystemTimeAsFileTime` |

  Special instructions:

  - `0x18008975a` `cpuid`
  - `0x180089769` `cpuid`

  String refs (first 10):

  - `0x18007ee81` -> `0x180100258` : `"Software\Wow6432Node\EasyAntiCheat_EOS"`
  - `0x18007ef0c` -> `0x1800ffe66` : `"ErrRpt_ServiceState"`
  - `0x18007efe6` -> `0x1800ffec0` : `"ErrRpt_LastInitTime"`
  - `0x18007f05b` -> `0x180100484` : `"ErrRpt_LastInitInfo1"`
  - `0x18007f086` -> `0x18010041a` : `"ErrRpt_LastInitInfo2"`
  - `0x18007f0cc` -> `0x1801000fe` : `"ErrRpt_LastInitProductId"`
  - `0x18007f0f2` -> `0x18010006a` : `"ErrRpt_LastInitSandboxId"`
  - `0x18007f118` -> `0x18010009c` : `"ErrRpt_LastInitDeploymentId"`
  - `0x18007f14b` -> `0x180100164` : `"ErrRpt_LastInitBuildId"`
  - `0x18007f17f` -> `0x1800ffac2` : `"ErrRpt_LastUnloadDuration"`

### 6. `0x1800a3d36`  (depth=1, size=0x1cc1, density=2)

- categories: other
- IAT calls: 4
- string refs: 0
- special insns: 0
- probe patterns (IAT -> test/cmp -> cond-branch): 2

  IAT calls:

  | site | api |
  |---|---|
  | `0x1800a3d8f` | `ADVAPI32.dll!OpenSCManagerW` |
  | `0x1800a3dcc` | `ADVAPI32.dll!OpenServiceW` |
  | `0x1800a4997` | `ADVAPI32.dll!CloseServiceHandle` |

  Probe patterns (first 8):

  - `0x1800a3d8f` `ADVAPI32.dll!OpenSCManagerW` -> `test rax, rax`@`0x1800a3d95` -> `je 0x1800a3f57`@`0x1800a3d98`
  - `0x1800a3dcc` `ADVAPI32.dll!OpenServiceW` -> `test rax, rax`@`0x1800a3dda` -> `je 0x1800a49a2`@`0x1800a3ddd`

## 3. Full capability map

API-call surface across the 2-depth graph (unique base API -> callers).

| api | # callers |
|---|---:|
| `KERNEL32.dll!GetLastError` | 3 |
| `KERNEL32.dll!LoadLibraryW` | 3 |
| `ADVAPI32.dll!CloseServiceHandle` | 2 |
| `ADVAPI32.dll!OpenSCManagerW` | 2 |
| `ADVAPI32.dll!OpenServiceW` | 2 |
| `KERNEL32.dll!CloseHandle` | 2 |
| `KERNEL32.dll!WaitForSingleObject` | 2 |
| `ADVAPI32.dll!QueryServiceConfigW` | 1 |
| `ADVAPI32.dll!QueryServiceStatus` | 1 |
| `ADVAPI32.dll!StartServiceW` | 1 |
| `KERNEL32.dll!CreateEventW` | 1 |
| `KERNEL32.dll!CreateThread` | 1 |
| `KERNEL32.dll!DeleteFileW` | 1 |
| `KERNEL32.dll!GetExitCodeProcess` | 1 |
| `KERNEL32.dll!GetLocaleInfoW` | 1 |
| `KERNEL32.dll!GetModuleHandleW` | 1 |
| `KERNEL32.dll!GetSystemTimeAsFileTime` | 1 |
| `KERNEL32.dll!GetTempPathW` | 1 |
| `KERNEL32.dll!MapViewOfFile` | 1 |
| `KERNEL32.dll!OpenEventW` | 1 |
| `KERNEL32.dll!OpenFileMappingW` | 1 |
| `KERNEL32.dll!SetEnvironmentVariableW` | 1 |
| `KERNEL32.dll!SetEvent` | 1 |

## 4. Category counts (probe-like fns)

| category | fn count |
|---|---:|
| antidebug | 0 |
| vm_detect | 1 |
| mutex | 2 |
| timing | 1 |
| module | 1 |
| cpu_feature | 0 |
| other | 5 |

## 5. Notes

- Most suspicious probe fn: `0x18007e860` (depth=1, density=2, category=vm_detect).  APIs touched: KERNEL32.dll!GetSystemTimeAsFileTime
- Call-graph is strict 2-depth: depth-1 are the direct `E8` callees of the orchestrator at `0x18008f1b6`; depth-2 are their direct `E8` callees.  Indirect / register-target calls are not followed.
- Probe-like = at least one `IAT_CALL -> TEST/CMP -> cond-branch` pattern in a 16-insn window, or any VM-detect primitive (CPUID/RDTSC/RDTSCP/RDMSR/SIDT/SGDT/SLDT/STR/SMSW/IN).
- Function bodies are bounded by RUNTIME_FUNCTION entries from `RUNTIME_FUNCTIONS_adll.txt`.  The orchestrator itself is one 0x77fe-byte RUNTIME_FUNCTION.
