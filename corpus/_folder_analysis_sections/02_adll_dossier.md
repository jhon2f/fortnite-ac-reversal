# Section 02: a.dll (EasyAntiCheat_EOS.dll) — the ADLL

The **ADLL** is `EasyAntiCheat.packed (1).dll`, EAC EOS's user-mode preflight
loader. The service manually maps it into the game process **before** the
kernel driver and bdll come fully online. The dossier below is a consolidated
read-out of every ADLL research artifact.

---

## Binary fingerprint

| field | value |
|---|---|
| on-disk filename | `EasyAntiCheat.packed (1).dll` |
| architecture | x86-64 (AMD64) |
| ImageBase | `0x180000000` |
| packer | VMProtect 3.x |
| runtime size (minidump) | `36,687,872` bytes (≈36.4 MB — note task brief states 24 MB; verified value is 36 MB from `ADLL_MINIDUMP_RESOLVE.md`) |
| total functions | `689` |
| native (non-VMP) functions | `470` |
| orphan functions (0 static callers, >500B) | `242` |
| heavy-indirect fn count (>5 indirect calls) | `130` |
| VMP VMENTER sites | `670` (629 primary + 41 alt) |
| VMP VA footprint | `0x18221a125` .. `0x182225707` (`0xb5e2` bytes, 45.5 KB) |
| Chains fully walked (natural VMEXIT) | `627` of `629` (99.7%) |
| Runtime load base (observed in minidump) | `0x7ffd94a80000` |
| VMP context key constant K0 | `0x94d049bb133111eb` (per-function key-fold base, ubiquitous) |
| Dispatcher base (VM step-walker) | `0x17fffbd3d` |
| Chain-walk formula | `next_VA = K3 + K1 + VIP + 0x17FFFBD3D` |

---

## Export surface (all 5 trampolines)

All 5 exports are 5-byte `jmp rel32` trampolines into VMP-protected code,
except `d` which is a one-byte `c3` decoy. Byte-verified from the shipped
DLL (`ADLL_EXPORT_TRAMPOLINES.md`).

| Ordinal | Name | Trampoline VA | First insn | VMP target |
|---|---|---|---|---|
| 1 | `a` | `0x1800c7837` | `jmp 0x18221ce3b` | `0x18221ce3b` |
| 2 | `b` | `0x1800c7892` | `jmp 0x18221f6ed` | `0x18221f6ed` |
| 3 | `c` | `0x1800c78c1` | `jmp 0x18222083e` | `0x18222083e` |
| 4 | `d` | `0x18002ddb2` | `c3` (ret) | **decoy — immediate return** |
| 5 | `e` | `0x1800c78f3` | `jmp 0x182223386` | `0x182223386` |

VA deltas between VMP entry points:

| pair | delta |
|---|---|
| b − a | `0x28b2` bytes |
| c − b | `0x1151` bytes |
| e − c | `0x2b48` bytes |

Each export is a distinct VMP program entry several KB apart.

## Export trampoline semantics

Export call-sequence probes (`ADLL_EXPORT_SEQ_PROBE.md`) show the exports
return seed-dependent integers; `.data` is **not mutated** across any probe
sequence. The exports are pure stateless VMP-hash primitives when called
cold — real side-effects only materialize when called with a valid
runtime-populated context (filled by manual-map phase + shared-section
handshake):

| Sequence | d() | b() | c() | .data touched? |
|---|---|---|---|---|
| `d-b-c` | `2096776301` | `2` | `243101872` | False |
| `d-d-d` | `2096776301` ×3 | — | — | False |
| `b-b-b` | — | `321982955` → `2` → `2` | — | False |
| `c-c-c` | — | — | `0` → `243101872` → `243101872` | False |

Interpretation: `d` is the decoy (returns constant), `b` and `c` self-prime
on first call; cold-return values all come from executing the per-handler VMP
bytecode starting at the trampoline target.

---

## IAT & dynamic imports

ADLL imports `29` APIs from `KERNEL32.dll` / `ADVAPI32.dll`, across `118`
direct `FF 15 disp32` call sites (`ADLL_IAT_CALL_SITES_CORRECTED.md`,
`ADLL_FF15_IAT_CALL_CATALOG.md`).

| API | caller count | notable sites |
|---|---:|---|
| `KERNEL32.dll!LoadLibraryW` | 52 | `0x18001e275`, `0x18001e5bf`, `0x18008f629` |
| `KERNEL32.dll!GetLastError` | 11 | `0x180092420` (debugger-error path) |
| `KERNEL32.dll!CloseHandle` | 7 | `0x18008eabe`, `0x18008eaf8`, `0x18008eb15` (3-slot cleanup cluster) |
| `ADVAPI32.dll!CloseServiceHandle` | 7 | `0x18008ed40`, `0x1800978d8`, `0x1800a4997` |
| `ADVAPI32.dll!OpenServiceW` | 4 | `0x18008ecf7`, `0x18009789c`, `0x180097b3c`, `0x1800a3dcc` |
| `KERNEL32.dll!SetEvent` | 3 | `0x180079daf`, `0x18008ea47`, `0x18009f0eb` |
| `ADVAPI32.dll!OpenSCManagerW` | 3 | `0x18008ecbc`, `0x180097816`, `0x1800a3d8f` |
| `KERNEL32.dll!OpenEventW` | 3 | `0x18009bd6d`, `0x18009bd89`, `0x18009bdc0` (all in fn `0x18009bb6e`) |
| `KERNEL32.dll!GetLocaleInfoW` | 2 | `0x18001211f`, `0x18001246e` |
| `KERNEL32.dll!GetExitCodeProcess` | 2 | `0x18007d554`, `0x180098261` |
| `ADVAPI32.dll!QueryServiceStatus` | 2 | `0x1800978c6`, `0x180097b59` |
| `ADVAPI32.dll!StartServiceW` | 2 | `0x180097cb7`, `0x18009ba23` |
| `KERNEL32.dll!WaitForSingleObject` | 2 | `0x180098242`, `0x18009f113` |
| `KERNEL32.dll!GetProcessHeap` | 2 | `0x1800cab90`, `0x1800cabe9` |
| `KERNEL32.dll!OutputDebugStringA` | 2 | `0x1800cac59`, `0x1800caca4` |
| `KERNEL32.dll!CreateThread` | 1 | `0x1800473a0` (VMP anti-debug helper) |
| `KERNEL32.dll!OpenProcess` | 1 | `0x18007d536` |
| `KERNEL32.dll!GetSystemTimeAsFileTime` | 1 | `0x18007ef81` |
| `KERNEL32.dll!UnmapViewOfFile` | 1 | `0x18008eadb` |
| `ADVAPI32.dll!ControlService` | 1 | `0x18008ed37` |
| `KERNEL32.dll!GetModuleHandleW` | 1 | `0x180090ca1` |
| `KERNEL32.dll!SetEnvironmentVariableW` | 1 | `0x1800918e5` |
| `KERNEL32.dll!GetTempPathW` | 1 | `0x180091c99` |
| `KERNEL32.dll!CreateEventW` | 1 | `0x180092117` (name=NULL local event) |
| `KERNEL32.dll!DeleteFileW` | 1 | `0x18009667f` |
| `ADVAPI32.dll!QueryServiceConfigW` | 1 | `0x180097d60` |
| `KERNEL32.dll!OpenFileMappingW` | 1 | `0x18009bea2` |
| `KERNEL32.dll!MapViewOfFile` | 1 | `0x18009bed1` |
| `KERNEL32.dll!HeapAlloc` | 1 | `0x1800caba2` |

**Rich fn / IAT nexus table** (`ADLL_STRING_AND_IAT_FNS.md`, 7 fns with both
strings + imports):

| fn VA | size | IAT touched | string samples |
|---|---:|---|---|
| `0x18007e860` | 63,331 B | `GetSystemTimeAsFileTime` | `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_*` |
| `0x18008f1b6` | 30,718 B | `CreateEventW`, `GetLastError`, `GetModuleHandleW`, `GetTempPathW`, `LoadLibraryW` | `gdi32.dll`, `launcher_error.error_unsupported_arm64`, `ARM64 CPU is not supported.`, `Windows 10 version 22H2 or newer…` |
| `0x180077d06` | 26,566 B | `SetEvent` | `launcher_error.error_kernel_modified`, `Forbidden Windows kernel modification`, `error_debugger` |
| `0x18002e840` | 25,683 B | `LoadLibraryW` | `bugreport.lbl_header`, `We're sorry, we had a problem…`, `Send error report` |
| `0x180034dc0` | 25,480 B | `LoadLibraryW` | `bugreport.title`, `Launch Error`, `eac_bugreport` |
| `0x18009bb6e` | 20,495 B | `CloseHandle`, `GetLastError`, `MapViewOfFile`, `OpenEventW`, `OpenFileMappingW` | `launcher_error.error_generic_ex`, `Unexpected error. {0}`, `Initialization timeout.` |
| `0x180097740` | 17,454 B | `CloseServiceHandle`, `OpenSCManagerW`, `OpenServiceW`, `QueryServiceConfigW`, `QueryServiceStatus` | `An incompatible Easy Anti-Cheat service…`, `error_safe_mode`, `setup_error.error_service_ex` |

---

## Oodle dispatcher & pool

(`ADLL_OODLE_DISPATCHER_DEEP.md`, `ADLL_OODLE_POOL_FULL.md`,
`ADLL_POOL_RESOLVED.md`, `ADLL_POOL_LABELS.md`, `ADLL_STUBS_DECODED.md`)

**Static pool VA:** `0x1821d0500` (`.data+0x20cd500`). Runtime count:
**1626 non-null pool pointers** (`1625` adll-internal + `1` ntdll).

Pool classification:

| class | count |
|---|---:|
| data | 974 |
| sub_pool | 605 |
| string | 39 |
| fn_ptr | 6 |
| unmapped | 1 |
| heap pointer (runtime) | 477 |
| zero (empty slot) | 3898 |

Target sections: `.data` 1580, `.rdata` 39, `.text` 6.

### 24 dispatcher functions

| fn start VA | size | pool reads | role | top signature |
|---|---:|---:|---|---|
| `0x18008f1b6` | 30,718 | 13 | decompress (orchestrator) | buf-size imm `0x4d55` |
| `0x1800dc060` | 7,460 | 11 | decompress | — |
| `0x18005394a` | 2,362 | 6 | decompress | — |
| `0x1800c9ce0` | 2,108 | 6 | decompress | `kraken_chunk_min` |
| `0x180034dc0` | 25,480 | 2 | decompress | — |
| `0x180053865` | 229 | 2 | query | — |
| `0x180054284` | 230 | 2 | query | — |
| `0x18005436a` | 331 | 2 | query | — |
| `0x1800544b5` | 245 | 2 | query | — |
| `0x18002d090` | 3,361 | 1 | decompress | — |
| `0x18003c544` | 305 | 1 | query | — |
| `0x18003d13f` | 333 | 1 | query | — |
| `0x1800465f5` | 167 | 1 | query | — |
| `0x18004669c` | 250 | 1 | query | — |
| `0x180046796` | 164 | 1 | query | — |
| `0x180056cd0` | 826 | 1 | unknown | — |
| `0x180066ce2` | 15,758 | 1 | decompress | — |
| `0x18007e860` | 63,331 | 1 | decompress | — |
| `0x1800c9960` | 869 | 1 | init | — |
| `0x1800ca980` | 220 | 1 | unknown | — |
| `0x1800caa60` | 242 | 1 | unknown | — |
| `0x1800cca80` | 1,991 | 1 | unknown | — |
| `0x1800d3fc0` | 2,610 | 1 | decompress | — |
| `0x1800da1c0` | 1,746 | 1 | unknown | — |

**Role tally:** decompress 9, query 9, unknown 5, init 1.

### Oodle codec vocabulary in image

`Kraken`, `Selkie`, `Hydra`, `LZHLW`, `LZBLW`, `LZH`, `LZNIB`, `LZA`, `LZNA`,
`LZB16`, `BitKnit`, `Leviathan`, `Mermaid`, presets `VeryFast`, `SuperFast`,
`Fast`, `Normal`, `Optimal1`..`Optimal5`, `HyperFast1`..`HyperFast4`, plus
LZ-newlz sub-codec labels (`o1`, `sub`, `suband3`, `subandf`, `lamsub`,
`multiarr`, `n=v_`, `FtH`, `aggressive`, `disable`, `null`, `NaN`, `Inf`,
`Too High`, `identity`, `_kmgt`) and format strings
`newlz chunk type %d = %s [%d->%d`, `newlzf chunk type %d = %`.

**Oodle version inference:** Oodle **2.6.x – 2.8.x (pre-2.9.0)** — co-presence
of Leviathan (>=2.6), BitKnit (<2.9), and legacy LZ codecs (<2.9).

### Pool → API resolution (runtime)

Minidump-based resolver (`ADLL_POOL_RESOLVED.md`):
- 1626 pool pointers resolved: **180** to export names (11 %).
- Module distribution: kernelbase `137`, kernel32 `23`, ntdll `20`.
- Many pool entries are **not** API thunks — they point at EAC-internal
  `.rdata` ASCII labels (per `ADLL_POOL_LABELS.md`): the pool doubles as a
  `(key, string-label)` dispatch table. Example mappings:
  - `0x7ffd94b80718` → `HyperFast4`
  - `0x7ffd94b80738` → `HyperFast3`
  - `0x7ffd94b80780` → `HyperFast1`
  - `0x7ffd94b80600` → `Kraken`
  - `0x7ffd94b80624` → ` identity`
  - `0x7ffd94b806a0` → `aggressive`

A sample of resolved kernelbase RVAs (all `+-0x10` nearest-export fuzz):

| pool slot | runtime ptr | module | nearest export |
|---|---|---|---|
| `0x1821d3ef8` | `0x7ffd96c53f60` | kernelbase | `PathRelativePathToW-0x10` |
| `0x1821d3f58` | `0x7ffd96c534f0` | kernelbase | `WerRegisterCustomMetadata-0x10` |
| `0x1821d4440` | `0x7ffd96c54ac0` | kernelbase | `PcwEnumerateInstances+0x20` |
| `0x1821d4538` | `0x7ffd96c53e30` | kernelbase | `InternetTimeFromSystemTimeA-0x10` |
| `0x1821d4598` | `0x7ffd96c53600` | ntdll | `RtlFlsGetValue` |
| `0x1821d70b8` | `0x7ffd96c53b40` | ntdll | `RtlLoadString` |
| `0x1821d71b8` | `0x7ffd96c53bc0` | kernelbase | `AreAllAccessesGranted` |
| `0x1821d71f8` | `0x7ffd96c53be0` | kernelbase | `StrToIntA` |
| `0x1821d73c8` | `0x7ffd96c53cc0` | kernelbase | `AppPolicyGetLifecycleManagement` |

### Pool-reader call site cluster

81 `.text` instructions read/write the pool — 24 enclose RUNTIME_FUNCTION
dispatchers. Example reader sites:

| site VA | mnemonic | pool slot | slot idx |
|---|---|---|---:|
| `0x180011dd8` | `lea` | `0x1821d09a8` | 149 |
| `0x18002d5bb` | `lea` | `0x1821d0c20` | 228 |
| `0x180046689` | `lea` | `0x1821d0830` | 102 |
| `0x1800c9ca9` | `call_ind` | `0x1821d0670` | 46 |
| `0x1800cab60` | `mov` | `0x1821d0678` | 47 |
| `0x1800cad00` | `mov` | `0x1821d0910` | 130 |
| `0x1800ccaba` | `lea` | `0x1821d0698` | 51 |
| `0x1800dc4ea` | `lea` | `0x1821d07f8` | 95 |

---

## Anti-debug & VM-detect probes

(`ADLL_ANTIDEBUG_PROBE_TRACE.md`, `ADLL_VM_DETECT_PROBE_DEEP.md`,
`ADLL_PREFLIGHT_DEPTH3.md`, `ADLL_PREFLIGHT_PROBES.md`)

### Error-emission site

- `0x180092420` — `call qword ptr [rip + 0x6e6aa]` → `KERNEL32.dll!GetLastError`
  (IAT slot `0x180100ad0`). Parameters loaded immediately before:
  - `rcx = "launcher_error.error_debugger"` @ `0x1800fe872`
  - `rdx = "(CreateThread: {0})"` @ `0x1800ff57b`
  - `r8  = "Debugger has been detected. Please unload it and try again"` @ `0x1800f75e0`
  - `r9d = 0x18`

### Conditional branches landing in the error path

| branch | at | target | flag setter | setter at | last writer of condition reg |
|---|---|---|---|---|---|
| `je 0x1800923e2` | `0x180092127` | error BB | `test rax, rax` | `0x180092124` | `call [rip+0x6e993]` → `CreateEventW` @ `0x180092117` |
| `je 0x1800923e2` | `0x18009213b` | error BB | `test al, al` | `0x180092139` | `call 0x1800472bc` @ `0x180092134` (VMP-wrapped probe) |

### NtQueryInformationProcess class-constant leaks

| site | insn | class | meaning |
|---|---|---|---|
| `0x180091119` | `mov qword ptr [rsp+0x198], 7` | `0x7` | `ProcessDebugPort` |
| `0x180091637` | `mov r8d, 7` | `0x7` | `ProcessDebugPort` |

### PEB / TEB probing

- `gs:[0x30]` read at `0x18009208a` (TEB base load).
- Single `[reg+0x60]` (TEB.PEB) store at `0x1800921d5`.
- Direct `PEB.BeingDebugged` / `PEB.NtGlobalFlag` reads detected in six
  strict-evidence callees of the preflight orchestrator
  (`ADLL_PREFLIGHT_DEPTH3.md`):

| fn | size | PEB-read site |
|---|---:|---|
| `0x1800065fb` | 0x8b7 | `0x180006e87` |
| `0x180007c08` | 0x33e4 | `0x180008ecd` |
| `0x180041ec2` | 0x295 | `0x180042135` |
| `0x18004248f` | 0x41d | `0x180042885` |
| `0x180042f6e` | 0x5db | `0x180043511` |
| `0x180044691` | 0x313 | `0x180044980` |

### CPUID / VM detect (`ADLL_VM_DETECT_PROBE_DEEP.md`)

In fn `0x18007e860` (63,331 B, `GetSystemTimeAsFileTime` consumer), 12,507
linear insns decoded. Two CPUID instructions:

| CPUID | leaf | setter | subleaf | notes |
|---|---|---|---|---|
| `0x18008975a` | dynamic (`mov eax, [rsp+0xc8]`) | `0x18008974e` | `0x0` | leaf-value from stack slot |
| `0x180089769` | `0x0` (vendor id) | `xor eax, eax` @ `0x180089764` | `0x0` | gets max basic leaf + `GenuineIntel`/`AuthenticAMD`/HV vendor |

Both CPUIDs are wrapped by `xchg rbx, r8/r9` / `xchg rbx, r9` — register
shuffle to preserve VMP context across CPUID clobber.

Downstream branches of the vendor-id CPUID pair:

| branch | at | target |
|---|---|---|
| `jbe 0x180089876` | `0x180089841` | in-fn |
| `jbe 0x18008986f` | `0x18008985e` | in-fn |
| `je  0x180089972` | `0x1800898a1` | in-fn |

**Explicitly NOT present:**

- No `bt ecx, 31` / `test ecx, 0x80000000` on leaf-1 (no HV-bit probe)
- No `sidt / sgdt / sldt / str / smsw` (no Red-Pill-style probes)
- No `in` / `out` (no VMware-backdoor-port 0x5658)
- No `rdtsc / rdtscp` — "timing" category in Stage 95 was a misclassification
  of `GetSystemTimeAsFileTime @ 0x18007ef81` which only records
  `ErrRpt_LastInitTime` / `ErrRpt_LastUnloadDuration` wall-clock deltas.
- No inline `cmp/sub/xor reg, imm32` against hypervisor vendor strings
  (`VBoxVBoxVBox` / `VMwareVMware` / `KVMKVMKVM` / `Hv#1`).

Conclusion: ADLL's CPUID probe records the **vendor id string** and a
dynamically-computed leaf, but does not perform a classical hypervisor-bit
or vendor-name match. Its action is internal-state branching, not an outright
"kill-on-VM" gate.

### Strict-evidence category tally (3-depth graph)

| category | fn count |
|---|---:|
| vm_detect (strict) | 0 |
| timing (strict) | 0 |
| antidebug (strict) | 6 |
| mutex | 2 |
| module_presence | 1 |
| path | 1 |
| env | 1 |
| registry | 0 |
| cpu_feature | 0 |

---

## Preflight probe chain

**Preflight orchestrator:** `0x18008f1b6` (one `RUNTIME_FUNCTION` of 0x77fe
bytes, `0x18008f1b6..0x1800969b4`, 30,718 B total).

Call graph shape (`ADLL_PREFLIGHT_DEPTH3.md`):

| metric | value |
|---|---:|
| depth-0 (orchestrator) | 1 |
| depth-1 direct callees | 69 |
| depth-2 callees | 21 |
| depth-3 callees | 6 |
| total graph nodes | 97 |
| VMP-wrapped nodes | 0 (fully native graph) |
| total IAT call sites across graph | 50 |
| unique APIs touched | 23 |

### Top 20 probe functions (`ADLL_PREFLIGHT_20_KEY_PROBES.md`)

| rank | fn | depth | size | IAT calls | strings | density | category |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | `0x180097740` | 1 | 0x442e | 20 | 31 | 11 | service / mutex |
| 2 | `0x18009bb6e` | 1 | 0x500f | 13 | 24 | 9 | **manual-map handoff** |
| 3 | `0x18008f1b6` | 0 | 0x77fe | 7 | 124 | 4 | orchestrator |
| 4 | `0x18001205c` | 1 | 0x689 | 2 | 0 | 2 | locale (`GetLocaleInfoW`) |
| 5 | `0x18007e860` | 1 | 0xf763 | 1 | 30 | 2 | vm_detect / CPUID |
| 6 | `0x1800a3d36` | 1 | 0x1cc1 | 4 | 0 | 2 | service query |

### Preflight orchestrator IAT probe set

| site | api | compare | branch |
|---|---|---|---|
| `0x180090ca1` | `GetModuleHandleW` (`ntdll.dll`) | `test rax, rax` @ `0x180090ca7` | `je 0x1800910f4` |
| `0x1800918e5` | `SetEnvironmentVariableW` | `test eax, eax` @ `0x1800918eb` | `jne 0x180091aa8` |
| `0x180091c99` | `GetTempPathW` | `cmp eax, ecx` @ `0x180091ca6` | `ja 0x180096479` |
| `0x180092117` | `CreateEventW` (local, name=NULL) | `test rax, rax` @ `0x180092124` | `je 0x1800923e2` |

### Service-probe function `0x180097740`

Signature: full SCM handshake. IAT sites in order:

| site | api |
|---|---|
| `0x180097816` | `OpenSCManagerW` |
| `0x18009789c` | `OpenServiceW` |
| `0x1800978c6` | `QueryServiceStatus` |
| `0x1800978d8` | `CloseServiceHandle` |
| `0x180097b3c` | `OpenServiceW` |
| `0x180097b59` | `QueryServiceStatus` |
| `0x180097cb7` | `StartServiceW` |
| `0x180097cd9` | `GetLastError` |
| `0x180097d60` | `QueryServiceConfigW` |
| `0x180098242` | `WaitForSingleObject` |
| `0x180098261` | `GetExitCodeProcess` |
| `0x18009826f` | `CloseHandle` |

Error strings bound here: `"An incompatible Easy Anti-Cheat service…"`,
`"Easy Anti-Cheat cannot run under Windows Safe Mode"`, `"setup_error.error_service_ex"`,
`"Easy Anti-Cheat is not installed."`, `"Cannot create service {0}"`,
`"SERVICE_PAUSED"`, `"START_PENDING"`, `"Insufficient privileges"`,
`"(StartService failed: {0})"`, `"shell32.dll"`, `"SHGetFolderPathW"`.

### Preflight → bdll handoff (`ADLL_PREFLIGHT_HANDOFF.md`)

**Primary handoff VA:** `0x1800920fd` inside the orchestrator — direct
`call 0x18009bb6e`. That function:

1. `OpenFileMappingW("Global\EasyAntiCheat_EOSBin")` @ `0x18009bea2`
2. `MapViewOfFile` @ `0x18009bed1`
3. **Magic gate**: `*(DWORD*)mapped XOR r15d == 0x9b9bdcd5` @ `0x18009beef` — fail → abort
4. Header parse @ `0x18009bf22`+ (hdr_val_A `0x18009bf35`, hdr_val_B `0x18009bf51`)
5. Offset computation `0x18009c122`, `0x18009c184`
6. `GetLastError` @ `0x18009c1a8`
7. Second-pass seed read @ `0x18009c2a5` (from `[rsp+0x48]`)
8. Returns at `0x1800a0b7d`; orchestrator then dispatches into the bdll
   image via the mapped header's entry table

Oodle dispatcher reachable from preflight by direct `E8`:
- `0x18007e860` (63,331 B, 1 pool-read, 1 invocation at `0x18008f7ba`)

ADLL's `.data` does **not** hold the bdll image — bdll arrives via the
shared section (see V2 audit note in `ADLL_PREFLIGHT_HANDOFF.md`).

Preflight environment probes enumerated (`ADLL_PREFLIGHT_PROBES.md`):

| probe | VA | api | discriminator |
|---|---|---|---|
| mutex | `0x180092117` | `CreateEventW(rcx=1, rdx=1, r8=0x1ca4bc, r9=0x18)` | `test rax, rax` → `je 0x1800923e2` |
| anti-debug | `0x180092420` | `GetLastError` (error-emission) | — |
| path | `0x180091c99` | `GetTempPathW(rcx=0x105…)` | `cmp eax, ecx` → `ja 0x180096479` |
| module | `0x18008f629` | `LoadLibraryW("gdi32.dll")` | — |
| module | `0x180090ca1` | `GetModuleHandleW("ntdll.dll", "kernelbase.dll")` | `test rax, rax` → `je 0x1800910f4` |
| env | `0x1800918e5` | `SetEnvironmentVariableW` | `test eax, eax` → `jne 0x180091aa8` |
| other | `0x18009667f` | `DeleteFileW` | — |

---

## Divtrap & int3 traps

(`ADLL_DIVTRAP_DECODE.md`, `ADLL_COMPLETE_ANALYSIS.md` halt-reason table)

Two divide-by-register sites halt **99 of 627** chains with `#DE`:

### `div r8` @ `0x18005c69d` — 85 chains halt here

Raw bytes: `49f7f031ff4989d3eb0231ff4c89d049`. Preceding setup:

```asm
0x18005c635: imul rsi, r11
0x18005c639: mov rax, rsi
0x18005c63c: shr rax, 0x20
0x18005c640: mov rcx, rsi
0x18005c643: shr rcx, 0x3c
0x18005c647: shr rax, cl
0x18005c64a: xor rax, rsi
0x18005c64d: imul rax, r11
0x18005c651: xor rax, rdx
0x18005c654: movabs rdx, 0xf4fa9f918dfc782e
0x18005c65e: imul rdx, rax
0x18005c662: movabs rcx, 0x9b4a8e4bc2b7741b
0x18005c66c: xor rcx, rdx
0x18005c66f: test r9, r9
0x18005c672: je 0x18005c6cf
0x18005c674: movabs rdx, 0xcf8a6cf61653ad36
0x18005c67e: imul rax, rdx
0x18005c682: movabs rsi, 0x6589e9e37fdd6f0
0x18005c68c: xor rsi, rax
0x18005c68f: mov r11, rcx
0x18005c692: test r9, rcx
0x18005c695: je 0x18005c6a7
0x18005c697: mov rax, r11
0x18005c69a: mul r10
0x18005c69d: div r8        ← TRAP
```

### `div r11` @ `0x180006220` — 14 chains halt

Raw bytes: `49f7f331ff4989d2eb0231ff4c89c849`. Setup mirrors the first:

```asm
0x1800061a9: shr r10, 0x20
0x1800061b4: shr r10, cl
0x1800061b7: xor r10, rdx
0x1800061ba: imul r10, rax
0x1800061be: xor r10, r8
0x1800061c1: movabs rax, 0x684e6b858579b8e2
...
0x18000621d: mul r9
0x180006220: div r11       ← TRAP
```

### `xgetbv` @ `0x1800c89ed` — 1 chain CPU-fault

### Halt-reason distribution (all ok chains, `ADLL_COMPLETE_ANALYSIS.md`)

| halt_reason | chains | % |
|---|---:|---:|
| `` (no reason / ok) | 285 | 45.5 % |
| `step_limit` | 178 | 28.4 % |
| `cpu_fault=1 (div r8 va=0x18005c69d)` | 85 | 13.6 % |
| `top_level_ret` | 52 | 8.3 % |
| `cpu_fault=1 (div r11 va=0x180006220)` | 14 | 2.2 % |
| `wall_timeout_60s` | 12 | 1.9 % |
| `cpu_fault=3 (xgetbv va=0x1800c89ed)` | 1 | 0.2 % |

These divide-by-reg sites double as VMP / anti-emulation traps: if the key
schedule yields `r8 == 0` / `r11 == 0`, the host gets `#DE`; a real EAC
runtime arranges context such that the divisor is never zero.

---

## Minidump path

(`ADLL_MINIDUMP_RESOLVE.md`)

Dump: `C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp` (78,524,557
bytes). 31 modules loaded.

| module | base | size |
|---|---|---:|
| `EasyAntiCheat.packed (1).dll` | `0x7ffd94a80000` | 36,687,872 |
| `KERNELBASE.dll` | `0x7ffe9b3a0000` | 3,104,768 |
| `ntdll.dll` | `0x7ffe9dd10000` | 2,064,384 |
| `user32.dll` | `0x7ffe9bfb0000` | 1,708,032 |
| `ole32.dll` | `0x7ffe9ca20000` | 1,224,704 |
| `rpcrt4.dll` | `0x7ffe9be90000` | 1,179,648 |
| `gdi32full.dll` | `0x7ffe9ba80000` | 1,150,976 |
| `ucrtbase.dll` | `0x7ffe9b780000` | 1,048,576 |
| `combase.dll` | `0x7ffe9d770000` | 3,489,792 |
| `oleaut32.dll` | `0x7ffe9dad0000` | 839,680 |
| `kernel32.dll` | `0x7ffe9c950000` | 794,624 |
| `sechost.dll` | `0x7ffe9cca0000` | 651,264 |
| `msvcp_win.dll` | `0x7ffe9b9e0000` | 643,072 |
| `msvcrt.dll` | `0x7ffe9bdf0000` | 647,168 |
| `bcryptprimitives.dll` | `0x7ffe9b6f0000` | 532,480 |
| `ws2_32.dll` | `0x7ffe9c160000` | 438,272 |
| `advapi32.dll` | `0x7ffe9bd30000` | 724,992 |
| `dbghelp.dll` | `0x7ffe9ad80000` | 2,101,248 |
| `dbgcore.dll` | `0x7ffe9ab10000` | 212,992 |
| `imm32.dll` | `0x7ffe9cbb0000` | 192,512 |
| `bcrypt.dll` | `0x7ffe9bd00000` | 159,744 |
| `win32u.dll` | `0x7ffe9bba0000` | 139,264 |
| `gdi32.dll` | `0x7ffe9dc80000` | 176,128 |
| `VCRUNTIME140.dll` | `0x7ffe973a0000` | 110,592 |
| `python311.dll` | `0x7ffdceb90000` | 6,078,464 |
| `psapi.dll` | `0x7ffe9cd40000` | 32,768 |

Pool pointers per module:

| module | pool-pointer count |
|---|---:|
| `EasyAntiCheat.packed (1).dll` | 1625 |
| `ntdll.dll` | 1 |

Inferred module bases (pointer-density votes): `0x7ffd96c00000` (1580),
`0x7ffd96000000` (1580), `0x7ffd96c50000` (1579), `0x7ffd94b00000` (45),
`0x7ffd94000000` (45).

---

## VMP helper 0x472BC deep dive

(`ADLL_VMP_HELPER_472BC_DEEP.md`, `ADLL_VMP_THUNKS_RESOLVE.md`)

Function `0x1800472bc` is 74 insns / 0x140 bytes. Decoded body is pure
native (no `syscall`, no VMP K-chain branch). It is the kernel-event+watcher
bootstrap that guards the preflight anti-debug probe loop.

### Prologue — key fold

```asm
0x1800472bc  push rsi            ; rsi = rdx (caller arg1 = per-site K64)
0x1800472bd  push rdi
0x1800472be  push rbx
0x1800472bf  sub rsp, 0x40
0x1800472c3  mov rsi, rdx
0x1800472c6  mov rdi, rcx
0x1800472c9  movabs rax, 0x94d049bb133111eb    ; K0 base key
0x1800472d3  imul rdx, rax
0x1800472d7  mov rbx, rdx
0x1800472da  shr rbx, 0x20
0x1800472de  mov rcx, rdx
0x1800472e1  shr rcx, 0x3c
0x1800472e5  shr rbx, cl
0x1800472e8  xor rbx, rdx
0x1800472eb  imul rbx, rax
0x1800472ef  xor rbx, rsi        ; final rbx = per-invocation thunk key
```

For caller `0x18008f48a` with K=`0x74b60fc63c364c6e`, static rbx evaluates to
`0x0eaa3c30386a67b7`. Caller `0x180092134` feeds `rdx = r12` (runtime
value) — rbx is not statically computable for that caller.

### 3 VMP-encrypted IAT thunks

| site | insn @ VA | K64 const | slot (RVA .rdata) | slot qword | decrypted @caller1 | resolved API |
|---|---|---|---|---|---|---|
| 1 | `call r9` @ `0x180047331` | `0x64825341ca52e31f` | `0x1800facb8` | `0x0784be414d83f38b` | `0x00000001800c1f62` | **CreateEventW** (conf medium) |
| 2 | `call r8` @ `0x18004737e` | `0xc7492caf88b09b56` | `0x1800facc0` | `0xad8014b66665c2e0` | `0x00000001800b1e66` | **SetEvent** (conf medium) |
| 3 | `call r8` @ `0x1800473ef` | `0x358ed83b41f1221a` | `0x1800facc8` | `0x338af41376e7f77c` | `0x00000001800c20e6` | **CloseHandle** (conf medium) |

Decrypt formula: `API_VA = slot_qword - K64 * rbx`.

### Plaintext IAT

- `CreateThread` IAT thunk at `0x180100ab8`; `call qword ptr [rip+0xb9712]` @
  `0x1800473a0`. The helper spawns a watcher thread as part of the probe.

### Direct callers

| caller | enclosing context |
|---|---|
| `0x18008f48a` | caller #1 — passes K=`0x74b60fc63c364c6e` via `movabs rdx,...` @ `0x18008f479` |
| `0x180092134` | caller #2 — in preflight orchestrator, `rdx = r12` (runtime), result tested by `test al, al` @ `0x180092139` → `je 0x1800923e2` (error path) |

Combined behavior: create a sync event, latch it under `xchg byte [rdi+0x20], 0`,
spawn a watcher thread, close the returned thread handle. fmix64 name-hash
scheme used by the driver does **not** apply here — thunks are decrypted
by pointer subtract, not hash-indexed.

---

## VMP thunks

(`ADLL_VMP_THUNKS_RESOLVE.md`, full detail folded into above section — this
is the ADLL-wide pattern used wherever a VMP-wrapped call does
`movabs K; imul rbx; mov r,[rip+disp]; sub r,rax; call r`.) Slot readers
for each of the three encrypted thunks are singleton:

| slot | reader | insn |
|---|---|---|
| `0x1800facb8` | `0x180047322` | `mov r9, qword ptr [rip + 0xb398f]` |
| `0x1800facc0` | `0x180047374` | `mov r8, qword ptr [rip + 0xb3945]` |
| `0x1800facc8` | `0x1800473e2` | `mov r8, qword ptr [rip + 0xb38df]` |

No candidate API name hashed to any fmix64 entry from the driver's hash set
— ADLL does not share the driver's fmix64 import-hash scheme.

---

## VMENTER catalog

(`ADLL_VMENTER_CATALOG.md`)

**670 VMENTER sites** across two dispatchers:

| dispatcher | VMENTER count |
|---|---:|
| `0x18221a000` | 629 |
| `0x18221a60e` | 41 |

Seeds for the 629 primary sites span a dense per-site 64-bit key space,
e.g.:

| Caller VA | Seed |
|---|---|
| `0x18221a125` | `0x71fff8efb6f67dfe` |
| `0x18221a313` | `0x1be0ec439e2cc53e` |
| `0x18221a355` | `0xb704653227466b95` |
| `0x18221a392` | `0xbc678a3a473667c9` |
| `0x18221a3ba` | `0xcb25a2c591891bd8` |
| `0x18221b2ae` | `0x4ad8b37d29320d58` |
| `0x18221ce3b` (export `a`) | `0xbceec027aa7e1714` |
| `0x18221f6ed` (export `b`) | — (listed with others) |
| `0x18222083e` (export `c`) | — |
| `0x182223386` (export `e`) | — |

Primary chain statistics (`ADLL_ALL_CHAINS_EXECUTED.md`):

| metric | value |
|---|---:|
| chains run | 629 |
| natural VMEXIT | 627 (99.7 %) |
| hit step limit | 2 |
| total instructions executed | 777,467 |
| total transitions | 1,174 |
| wall time | 24.6 s |
| min chain length (insn) | 457 |
| max | 8,166 |
| median | 937 |
| mean | 1,176 |

---

## Internal VM / ISA notes

(`ADLL_VM_INSTRUCTION_SET.md`, `ADLL_VM_STEP2_ISA.md`,
`ADLL_VM_FINAL_CLASSIFICATION.md`, `ADLL_PER_INSN_ALL.md`)

### Dispatcher math

Chain-walk formula: **`next_VA = K3 + K1 + VIP + 0x17FFFBD3D`**
Dispatcher base: `0x17fffbd3d`.

### Handler counts

- **Step-0 template handlers:** 629 (one per primary VMENTER)
- **Step-1 unique handlers:** 233
- **Step-2 unique handlers:** 406 ← **real VM opcodes**
- **Total unique handlers:** 639
- **Classification coverage:** 100 %

### Step-1 opcode frequency

| op | count |
|---|---:|
| SUB | 233 |
| AND | 232 |
| ADD | 4 |
| MEM_DEREF | 4 |
| MUL | 1 |
| XOR | 1 |

### Step-2 opcode frequency (the real VM ISA)

| op | count |
|---|---:|
| ADD | 299 |
| SUB | 282 |
| MUL | 276 |
| XOR | 275 |
| CMP | 199 |
| SHIFT | 154 |
| MEM_DEREF | 30 |
| AND | 25 |
| OR | 7 |
| XCHG | 3 |

### Final classification (639 handlers, operation tags)

| tag | count |
|---|---:|
| SUB | 535 |
| ADD | 310 |
| XOR | 304 |
| MUL | 301 |
| AND | 277 |
| COMPARE | 221 |
| SHIFT | 202 |
| MEM_DEREF | 40 |
| NEG | 26 |
| OR | 17 |
| CAS128 | 15 |
| CMOV | 14 |
| PUSHFQ | 5 |
| XCHG | 4 |
| IN | 1 |
| ROTATE | 1 |

### Per-instruction raw tag mix (146,409 insns across 639 handlers)

| tag | count | % |
|---|---:|---:|
| MOV | 30,087 | 20.55 |
| LOAD_IMM64 | 17,093 | 11.67 |
| XOR | 15,391 | 10.51 |
| SHIFT | 11,403 | 7.79 |
| IMUL | 10,918 | 7.46 |
| ADD | 8,868 | 6.06 |
| CALL | 8,644 | 5.90 |
| JMP | 8,160 | 5.57 |
| SUB | 7,946 | 5.43 |
| LEA | 6,960 | 4.75 |
| AND | 5,446 | 3.72 |
| STORE_SLOT | 3,649 | 2.49 |
| LOAD_SLOT | 3,001 | 2.05 |
| CMP | 1,988 | 1.36 |
| OR | 1,667 | 1.14 |
| SETE | 1,425 | 0.97 |
| MOVZX | 816 | 0.56 |
| SETA | 723 | 0.49 |
| SETB | 339 | 0.23 |
| ADC | 294 | 0.20 |
| PUSH | 270 | 0.18 |
| JMP_REG_EXIT | 251 | 0.17 |
| SETNE | 192 | 0.13 |
| RET | 161 | 0.11 |
| TEST | 144 | 0.10 |
| NEG | 121 | 0.08 |
| POP | 94 | 0.06 |
| CMOV | 75 | 0.05 |
| MOVUPS | 43 | 0.03 |
| LOCK CMPXCHG16B | 29 | 0.02 |
| PUSHFQ | 28 | 0.02 |
| NOT | 28 | 0.02 |
| MOVDQU / MOVQ | 52 | 0.04 |
| SBB | 25 | 0.02 |
| BTR | 16 | 0.01 |
| INC/DEC | 12 | 0.01 |
| PAUSE | 5 | 0.00 |
| PSHUFD / PUNPCKLQDQ / XORPS / MOVSD / MOVSXD / MUL | 18 | tiny |

### Rare-mnemonic chains

Only one rare-mnemonic occurrence:

| mnemonic | chains using it | sample VMENTER |
|---|---:|---|
| `cpuid` | 1 | `0x1822203c8` |

---

## Strings (plaintext, wide, UI phrases)

(`ADLL_ALL_PLAINTEXT_STRINGS.md`, `ADLL_ALL_UNIQUE_STRINGS.md`,
`ADLL_ALL_WIDE_STRINGS_FULL.md`, `ADLL_UI_PHRASES.md`,
`ADLL_STRING_CATEGORIZED.md`)

- **ASCII strings (6+ chars):** 60,548
- **Wide UTF-16LE strings (6+ chars):** 89
- **Unique strings referenced from functions:** 135 across 25 fns
- **Categorized strings:** 176 total (other 132, error_enum 36, blacklist 7,
  eac_identifier 1)
- **Short wide UI labels:** 8 (ends-in-`.!?` full sentences = 0)
- **Technical wide identifiers (len > 20, no spaces):** 18

### EAC-identifier & named-kernel-object strings

| string | kind | notes |
|---|---|---|
| `Software\Wow6432Node\EasyAntiCheat_EOS` | registry (W) | referenced by fn `0x18007e860` |
| `Global\EasyAntiCheat_EOSBin` | named section | mapped by `0x18009bb6e` |
| `Global\EasyAntiCheat_EOSEventDriver` | named event (W) | at `0x1800ffa02` |
| `Global\EasyAntiCheat_EOSEventGame`   | named event (W) | at `0x1800fff1e` |
| `Global\EasyAntiCheat_EOSEventModule` | named event (W) | at `0x1800fff62` |
| `EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | driver path | |
| `EasyAntiCheat_EOS_Setup.exe` | installer | |
| `EasyAntiCheat\Certificates\` | cert dir | |
| `EasyAntiCheat\Localization\` | loc dir | |
| `EasyAntiCheat/Localization` | loc (fwd-slash) | |
| `config "EasyAntiCheat_EOS" start= demand` | sc.exe arg | |
| `base.cer` | base cert blob | |
| `runtime.conf` | runtime config | |
| `eac_bugreport` | window class | |
| `EAC_CLICKABLESTATIC` | custom control | |

### Launcher / game error enum strings (36 categorized)

- `launcher_error.error_kernel_modified`, `launcher_error.error_debugger`,
  `launcher_error.error_instance_count_limit`, `launcher_error.error_patched`,
  `launcher_error.error_generic`, `launcher_error.error_failed_to_execute`,
  `launcher_error.error_unknown_game`, `launcher_error.error_unsupported_arm64`,
  `launcher_error.error_win10_22h2_required`, `launcher_error.error_uncpath_forbidden`,
  `launcher_error.error_case_sensitive_game_path`, `launcher_error.error_failed_path_query`,
  `launcher_error.error_configuration_validation`, `launcher_error.error_disk_space`,
  `launcher_error.error_bad_exe_format`, `launcher_error.error_certificate_validation`,
  `launcher_error.error_incompatible_service`, `launcher_error.error_safe_mode`,
  `launcher_error.error_generic_ex`, `launcher_error.success_loaded`,
  `launcher_error.error_set_environment_variables`
- `setup_error.error_service_ex`, `setup_error.error_not_installed`,
  `setup_error.error_rights`
- `game_error.error_tool_forbidden`
- `bugreport.title`, `bugreport.lbl_header`, `bugreport.lbl_body1`,
  `bugreport.lbl_body2`, `bugreport.lbl_body3`, `bugreport.error_code`,
  `bugreport.btn_continue`, `bugreport.chk_sendreport`

### Operational prose (7 blacklist / canonical strings)

- `Easy Anti-Cheat successfully loaded in-game` (fn `0x180077d06`)
- `Forbidden Windows kernel modification detected` (fn `0x180077d06`)
- `Forbidden tool` (fn `0x180077d06`)
- `Debugger has been detected. Please unload it and try again` (fn `0x180077d06`)
- `Maximum simultaneous game instances reached!` (fn `0x180077d06`)
- `Patched Windows boot loader detected` (fn `0x180077d06`)
- `Easy Anti-Cheat successfully loaded in-game`
- `Error validating Easy Anti-Cheat code signing certificate` (fn `0x1800970ba`)
- `An incompatible Easy Anti-Cheat service is already running. Please exit other running games or reboot.` (fn `0x180097740`)
- `Easy Anti-Cheat cannot run under Windows Safe Mode`
- `Easy Anti-Cheat is not installed.`
- `Easy Anti-Cheat can check online for a solution for the problem and try to help in resolving it.`
- `Insufficient disk space.`
- `Bad EXE file.`
- `Insufficient privileges`
- `Initialization timeout.`
- `Unexpected error. {0}` / `Unexpected error.` / `(Code: {0})`
- `(StartService failed: {0})` / `(SetEvent failed: {0})` / `(CreateThread: {0})`
- `WaitForSingleObject failed (` 
- `Windows 10 version 22H2 or newer is required. Please upgrade your OS.`
- `ARM64 CPU is not supported.`
- `The game is installed under a case-sensitive directory in path.`
- `Failed to get the process' path`
- `Failed to execute the game process.`
- `Unconfigured game. Cannot continue.`
- `Couldn't start the game` / `We're sorry, we had a problem starting your game`
- `Please help us by reporting this issue.`
- `Go online for a solution and close the game.`
- `Send error report`

### AV / vendor / hostile-process strings

- `MsMpeng.exe` (Microsoft Defender)
- `McSvHost.exe`, `McAfee`
- `CSFalconService.exe`, `CrowdStrike`
- `Windows Defender`
- Collectively referenced by fn `0x18001ad28`.

### URLs / external endpoints

- `https://www.easy.ac/r/gameissues`
- `%s/?error_id=%i&source=client` (bugreport URL fmt)

### Format / lookup tables (interesting)

- `%04d-%02d-%02dT%02d:%02d:%02d.%03dZ` (ISO-8601 ms, fn `0x18002b81e`)
- `%u.%u %s (Build %u.%u)` (OS version, fn `0x180066ce2`)
- `%i.%i.%i` (version triple)
- `x86-32`, `x86-64`, `ARM64`, `Unknown` (arch strings fn `0x180066ce2`)
- `0123456789`, `0123456789ABCDEFXP`, `0123456789abcdefxp`, `null`
  (hex/int parsing ladder in fn `0x1800dc060` — 10 ref copies across the body)
- `\u%04X` (unicode escape emit)
- `{%u}` / `W:{%u}` (brace placeholder)
- `No localization directory specified` (W)
- `File not found '`, `Section not found '`, `Key not found '`,
  `Identifier syntax error: expected "<section>.<key>"`,
  `Expected '=' at position %i`, `Expected '{' at position %i`,
  `Expected an expression at position %i` (config parser)
- `*.cfg`, `.cfg`, `en_us.cfg`, `es_es.cfg`, `zh_tw.cfg`
- `HTTP/`, `content-length`, `GET `, `POST `, ` identity` (HTTP client)
- `_PRE.e`, `bassmididrv.d`, `\?\GLOBALROOT\`
- `U82W_E`, `U82W_ERROR`
- Fonts / UI classes: `Static`, `Button`, `Arial`, `Verdana`, `Application`,
  `Application Error`, `RichEdit20W`
- Probe DLL names: `gdi32.dll`, `ntdll.dll`, `kernelbase.dll`, `shell32.dll`,
  `Shell32.dll`, `user32.dll`, `ws2_32.dll`, `dnsapi.dll`, `riched20.dll`,
  `SysWOW64`, `System`, `System32`

### Short UI labels extracted at raw VAs

| VA | label |
|---|---|
| `0xfe3de` | `Application Erro` |
| `0xfef4c` | `Error getting current executable` |
| `0xfe44a` | `Windows Defender` |
| `0xfea42` | `directory specifie` |
| `0xfefca` | `ile not found ` |
| `0xfe650` | `n expression` |
| `0xfea24` | `o localization` |
| `0xfe3b6` | `onfig parsing erro` |

---

## Crypto candidate functions

(`ADLL_CRYPTO_CANDIDATE_FNS.md`) — **180** functions with heavy
`xor + imul` density (candidate hash/cipher cores). Top by combined metric:

| fn VA | size | xor | imul | movabs |
|---|---:|---:|---:|---:|
| `0x180097740` | 17,454 | 358 | 344 | 527 |
| `0x180077d06` | 26,566 | 323 | 333 | 520 |
| `0x18009bb6e` | 20,495 | 330 | 325 | 532 |
| `0x18007e860` | 63,331 | 341 | 305 | 451 |
| `0x18002e840` | 25,683 | 293 | 319 | 416 |
| `0x1800126e6` | 25,017 | 307 | 302 | 403 |
| `0x180034dc0` | 25,480 | 314 | 287 | 412 |
| `0x18006cbf8` | 7,785 | 322 | 223 | 201 |
| `0x180007c08` | 13,284 | 274 | 230 | 285 |
| `0x18001ad28` | 12,258 | 304 | 195 | 256 |
| `0x180066ce2` | 15,758 | 272 | 178 | 191 |
| `0x1800258d4` | 21,810 | 248 | 188 | 203 |
| `0x1800a3d36` | 7,361 | 190 | 186 | 254 |
| `0x18004dd10` | 6,171 | 189 | 150 | 200 |
| `0x18000d566` | 9,187 | 196 | 140 | 203 |
| `0x1800bdc44` | 8,391 | 192 | 142 | 169 |
| `0x1800c2dbe` | 3,818 | 210 | 68 | 0 |
| `0x18006ac00` | 4,962 | 145 | 107 | 114 |
| `0x1800b934e` | 5,090 | 141 | 81 | 62 |

(80+ more follow; full list in file.)

All exhibit the ubiquitous `movabs rax, 0x94d049bb133111eb; imul <arg>, rax;
shr; xor; imul; xor` key-fold pattern — ADLL's single-primitive hash
construction that unifies the VMP thunk resolver, VM dispatch, and
in-chain state mixing.

---

## Function labels & semantic clusters

### Mnemonic-set clustering (`ADLL_COMPLETE_ANALYSIS.md`)

- Unique mnemonic-set signatures across 627 chains: **208**
- Compression: **3.01×**

| signature | # chains | sample VMENTERs |
|---|---:|---|
| `e3b0c44298fc` | 285 | `0x18221b0d3`, `0x18221b1de`, `0x18221b26c`, `0x18221b2db`, `0x18221b355` |
| `52885dd8a89a` | 12 | `0x18221a4ff`, `0x18221a5e1`, `0x18221b11f`, `0x18221ebfb`, `0x18221f85f` |
| `667c28dadd9e` | 12 | `0x18221aa29`, `0x18221ac7c`, `0x18221ae31`, `0x18221af7f`, `0x18221b8c8` |
| `69855170532d` | 10 | `0x18221ad5c`, `0x18221c50a`, `0x18221cca7`, `0x182220060`, `0x182220bfc` |
| `bce044114c6a` | 9 | `0x18221afbc`, `0x18221bab4`, `0x18221d8f5`, `0x18221f0a3`, `0x18221f7e5` |
| `8f87a93420d9` | 6 | `0x18221a561`, `0x18221d649`, `0x18221d741`, `0x18221fc54`, `0x18221ffe1` |
| `dc81f84cc456` | 6 | `0x18221aac2`, `0x18221d9f2`, `0x18221dbb4`, `0x18222063c`, `0x182223083` |
| `315fd7b3494f` | 5 | `0x1822202a9`, `0x182220922`, `0x182221a61`, `0x18222219a`, `0x182222a60` |
| `7f70ab775b0d` | 4 | `0x18221abe7`, `0x18221c208`, `0x18221c83e`, `0x1822214e3` |
| `2b9167133e04` | 4 | `0x18221b073`, `0x18221ce13`, `0x18221f31b`, `0x18222053e` |

### Heavy-indirect function list (top-20 by indirect call count,
`ADLL_HEAVY_INDIRECT_FNS.md`)

| fn VA | size | indirect | direct |
|---|---:|---:|---:|
| `0x18007e860` | 63,331 | 122 | 77 |
| `0x180097740` | 17,454 | 121 | 59 |
| `0x18009bb6e` | 20,495 | 113 | 45 |
| `0x180034dc0` | 25,480 | 101 | 64 |
| `0x18005d513` | 9,938 | 100 | 16 |
| `0x1800126e6` | 25,017 | 93 | 47 |
| `0x180077d06` | 26,566 | 93 | 74 |
| `0x180066ce2` | 15,758 | 91 | 82 |
| `0x18002e840` | 25,683 | 89 | 26 |
| `0x180007c08` | 13,284 | 80 | 47 |
| `0x18000d566` | 9,187 | 72 | 29 |
| `0x180060f5a` | 6,179 | 71 | 7 |
| `0x1800a3d36` | 7,361 | 71 | 23 |
| `0x1800258d4` | 21,810 | 66 | 11 |
| `0x180063312` | 5,767 | 60 | 13 |
| `0x1800bdc44` | 8,391 | 49 | 31 |
| `0x18001ad28` | 12,258 | 43 | 65 |
| `0x180076893` | 4,044 | 43 | 17 |
| `0x1800734f8` | 4,563 | 38 | 11 |
| `0x1800afc01` | 4,053 | 36 | 25 |

### Reachability from anchors (`ADLL_FULL_REACHABILITY.md`)

- Total functions: **689**. Reachable from at least one known anchor via
  direct-call edges: **38**. Unreachable (VMP-dispatch-only): **651**.

| anchor | reached fns |
|---|---:|
| `0x18008f1b6` (preflight orchestrator) | 37 |
| `0x1800a22aa` | 1 |
| `0x1800e88a0` | 1 |
| `0x1800e8c60` | 1 |
| `0x1800e87c0` | 1 |

---

## Chains executed + interpretations

(`ADLL_ALL_CHAINS_EXECUTED.md`, `ADLL_ALL_CHAINS_SEMANTIC.md`,
`ADLL_ALL_WALKTHROUGHS.md`, `ADLL_ALL_HASH_VERIFIED.md`,
`ADLL_ALL_CHAINS_MANUAL_INTERPRETATIONS.md`)

### Semantic classification

- All **629 chains → `HASH_FUNCTION`** (100 %).
- **Hash hypothesis verified** per chain by determinism + seed-sensitivity:
  - 629 deterministic (`A == A2`)
  - 623 sensitive (`A != B` when seed `S ^ 1`)
  - **623 (99 %) BOTH ⇒ hash-like**

### Example chain walkthroughs (segment-tagged)

| Chain | VMENTER | Seed | Final primary | Segments |
|---|---|---|---|---|
| 1 | `0x18221a125` | `0x71fff8efb6f67dfe` | `0xffffffffffffffb8` | DISPATCH(11) HASH(611) ARITH(155) HASH(223) |
| 2 | `0x18221a313` | `0x1be0ec439e2cc53e` | `0xf36aa6facbb37aa7` | DISPATCH(11) HASH(910) EXIT(34) |
| 3 | `0x18221a355` | `0xb704653227466b95` | `0x2b897b69188fa131` | DISPATCH(11) HASH(930) |
| 8 | `0x18221a466` | `0xa6169e3b9d69b885` | `0x10` | DISPATCH(11) HASH(397) ARITH(155) HASH(397) MIXED(40) |
| 12 | `0x18221a589` | `0x19ba4ca5d0546655` | `0xffffffffffffffc8` | DISPATCH(11) HASH(555) ARITH(155) HASH(279) |
| 50 | `0x18221b2ae` (shortest) | `0x4ad8b37d29320d58` | — | MEM_HASH_SCAN 71 bytes ext, hash `0x4e0426504960196d` |

### Manual-interpretation examples (`ADLL_ALL_CHAINS_MANUAL_INTERPRETATIONS.md`)

| chain | VMENTER | insns | imul / xor / shr | ext mem R/W | verdict |
|---|---|---:|---|---|---|
| 1 | `0x18221b2ae` | 457 | 48/47/32 | 71R/26W | MEM_HASH_SCAN → `0x4e0426504960196d` |
| 2 | `0x1822201c0` | 457 | 48/47/32 | 73R/26W | MEM_HASH_SCAN → `0x4e0426504960196d` |
| 3 | `0x1822218c8` | 495 | 53/59/46 | 70R/30W | MEM_HASH_SCAN → `0xba9926426f5b55cd` |
| 14 | `0x18221bd21` | 675 | 76/79/60 | 108R/51W | MEM_HASH_SCAN → `0xa7610e86cd008297` |
| 20 | `0x18221b4d8` | 690 | 80/80/60 | 84R/42W | MEM_HASH_SCAN → `0xe5469702b5034db2` |
| 50 | `0x18221f9d6` | 770 | 91/82/60 | 99R/50W | MEM_HASH_SCAN → `0xe6f02cdd195c1684` |

Multiple VMENTERs **collide to the same hash output** (observed with
`0xe5469702b5034db2`, `0x22ad96c0c1c8d253`, `0xa7610e86cd008297`,
`0x4e0426504960196d` etc.) → the chains implement the *same* hash primitive
under different per-entry seeds, confirming the ISA-level classification:
ADLL's VMP body is a bank of ~200 unique **memory-scanning hash kernels**
specialized by seed.

### Per-chain mixing stats (first 20 of 629, sample)

| VMENTER | insns | exit? | imul | xor | shr | ext_mem |
|---|---:|---|---:|---:|---:|---:|
| `0x18221a125` | 1422 | YES | 128 | 161 | 122 | 205 |
| `0x18221a313` | 955  | YES |  99 |  99 |  64 | 184 |
| `0x18221a355` | 941  | YES | 110 | 110 |  92 | 186 |
| `0x18221a392` | 972  | YES | 108 |  95 |  64 | 186 |
| `0x18221a3ba` | 1469 | YES | 141 | 175 | 135 | 156 |
| `0x18221a3f7` | 887  | YES |  99 |  87 |  61 | 186 |
| `0x18221a466` | 1520 | YES | 138 | 181 | 135 | 180 |
| `0x18221a4bd` | 984  | YES | 104 |  94 |  63 | 185 |
| `0x18221a589` | 1310 | YES | 124 | 151 | 122 | 177 |
| `0x18221a876` | 875  | YES |  92 |  86 |  62 | 174 |
| `0x18221a93d` | 1469 | YES | 132 | 175 | 135 | 144 |
| `0x18221a9ec` | 1475 | YES | 120 | 133 |  95 | 249 |
| `0x18221ada3` | 2000 | NO  | 170 | 221 | 171 | 406 |
| `0x18221b0d3` | 1617 | YES | 132 | 118 | 101 | 300 |
| `0x18221b741` | 2000 | NO  | 226 | 220 | 171 | 300 |
| `0x18221b920` | 2000 | NO  | 161 | 226 | 200 | 299 |

---

## Open-event consumers

(`ADLL_OPENEVENT_CONSUMERS.md`)

ADLL consumes 3 cross-process named kernel events created by the EOS service.
All 3 `OpenEventW` calls live inside fn `0x18009bb6e` (the manual-map
helper, RUNTIME_FUNCTION `0x18009bb6e..0x1800a0b7d`, size `0x500f`).

### Name strings in .rdata

| event | adll VA | svc VA |
|---|---|---|
| `Global\EasyAntiCheat_EOSEventModule` | `0x1800fff62` | `0x004bde7a` |
| `Global\EasyAntiCheat_EOSEventDriver` | `0x1800ffa02` | `0x004bd362` |
| `Global\EasyAntiCheat_EOSEventGame`   | `0x1800fff1e` | `0x004bde36` |

### IAT bindings

| API | caller count | IAT VA |
|---|---:|---|
| `OpenEventW` | 3 | `0x180100b20` |
| `CreateEventW` | 1 (local name=NULL) | `0x180100ab0` |
| `SetEvent` | 3 | `0x180100b48` |
| `WaitForSingleObject` | 2 | `0x180100b58` |
| `CloseHandle` | 7 | `0x180100aa8` |
| `ResetEvent` | 0 (not imported) | — |
| `WaitForMultipleObjects` | 0 (not imported) | — |

### Three OpenEventW call sites

| # | call VA | r8 (lpName) source | obfuscated-ptr load |
|---|---|---|---|
| 1 | `0x18009bd6d` | `r8, [rsp + 0x80]` @ `0x18009bd65` | `mov REG,[rip]` @ `0x18009bd45` → `0x1800fdef0` (.rdata obfuscated qword) |
| 2 | `0x18009bd89` | `r8, [rsp + 0x78]` @ `0x18009bd84` | same `0x1800fdef0` seed → different slot |
| 3 | `0x18009bdc0` | not seen | obfuscated chain |

Decrypt pattern: `movabs rax, CONST; imul rax, rbx; mov rcx, [rip+ptr_disp]; sub rcx, rax; mov [rsp+slot], rcx`
(`rbx` derived from magic at fn prologue `0x18009bba1..0x18009bbc3`).

### Signal / wait wiring (full handshake)

| action | VA | event |
|---|---|---|
| `SetEvent` (preflight path) | `0x180079daf` | `EOSEventGame` (one of) |
| `SetEvent` (post-dispatch) | `0x18008ea47` | `EOSEventModule` |
| `SetEvent` (post-wait) | `0x18009f0eb` | `EOSEventGame` (round-trip) |
| `WaitForSingleObject` | `0x180098242` | `EOSEventDriver` (shared-section ready) |
| `WaitForSingleObject` | `0x18009f113` | `EOSEventDriver` |
| `CloseHandle` cluster | `0x18008eabe` / `0x18008eaf8` / `0x18008eb15` | all 3 on error path |
| `CloseHandle` cleanup | `0x18009fb63`, `0x18009fb71` | shutdown |

### Cross-process handshake sequence

1. **svc** creates the 3 named events (`CreateEventW` @ `0x00424490`,
   `0x004244a7`, `0x004244be`).
2. svc populates shared section descriptor (`Global\EasyAntiCheat_EOSBin`).
3. svc fires `SetEvent([esi+0x14])` @ `0x00424eff` on `EOSEventDriver`
   (shared-section-ready).
4. **adll** inside the game process `OpenEventW`s all 3 names in fn
   `0x18009bb6e`.
5. adll `WaitForSingleObject` on `EOSEventDriver` → blocks until svc signals.
6. adll `SetEvent(Module)` → tells svc the module mapped.
7. adll `SetEvent(Game)` → tells svc the game-entry attach is complete.
8. On error/shutdown → 3-slot `CloseHandle` cluster.

---

## Orphan big functions

(`ADLL_ORPHAN_BIG_FNS.md`) — 242 orphan functions (0 static callers,
size > 500 B). These are reached only via VMP indirect dispatch, or are
import/export entry points. Top-50 by size:

| fn VA | size | out | IAT | strs |
|---|---:|---:|---:|---:|
| `0x18008f1b6` | 30,718 | 211 | 6 | 42 |
| `0x180077d06` | 26,566 | 74 | 1 | 38 |
| `0x18002e840` | 25,683 | 26 | 1 | 34 |
| `0x180034dc0` | 25,480 | 64 | 1 | 8 |
| `0x1800126e6` | 25,017 | 47 | — | 6 |
| `0x1800258d4` | 21,810 | 11 | — | — |
| `0x18009bb6e` | 20,495 | 45 | 7 | 17 |
| `0x180097740` | 17,454 | 59 | 10 | 27 |
| `0x180007c08` | 13,284 | 47 | — | 1 |
| `0x18001ad28` | 12,258 | 65 | — | 3 |
| `0x18005d513` | 9,938 | 16 | — | — |
| `0x18000d566` | 9,187 | 29 | — | 4 |
| `0x1800bdc44` | 8,391 | 31 | — | — |
| `0x1800a3d36` | 7,361 | 23 | 3 | — |
| `0x180060f5a` | 6,179 | 7 | — | — |
| `0x1800a22aa` | 6,175 | 0 | — | — |
| `0x18004dd10` | 6,171 | 7 | — | — |
| `0x18006ea61` | 5,964 | 0 | — | — |
| `0x180054f29` | 5,963 | 1 | — | — |
| `0x180063312` | 5,767 | 13 | — | — |
| `0x1800b934e` | 5,090 | 31 | — | 2 |
| `0x180023676` | 5,021 | 4 | — | — |
| `0x18006ac00` | 4,962 | 34 | — | — |
| `0x18004a0d7` | 4,944 | 24 | — | — |
| `0x18004511c` | 4,783 | 2 | — | — |
| `0x180074b3a` | 4,704 | 8 | — | — |
| `0x1800734f8` | 4,563 | 11 | — | — |
| `0x1800dab20` | 4,264 | 21 | — | — |
| `0x1800c55fe` | 4,258 | 19 | — | 1 |
| `0x1800afc01` | 4,053 | 25 | — | — |
| `0x180076893` | 4,044 | 17 | — | — |
| `0x1800c2dbe` | 3,818 | 0 | — | — |
| `0x1800b4580` | 3,384 | 7 | — | — |
| `0x1800b5838` | 3,367 | 4 | — | — |
| `0x18000c512` | 3,366 | 16 | — | — |
| `0x18002d090` | 3,361 | 14 | — | — |
| `0x1800478e3` | 3,063 | 5 | — | — |
| `0x180052c93` | 3,026 | 0 | — | — |
| `0x1800bbd14` | 2,989 | 0 | — | — |
| `0x1800520fc` | 2,967 | 0 | — | — |
| `0x18006277d` | 2,965 | 6 | — | — |
| `0x1800515c3` | 2,873 | 0 | — | — |
| `0x18007203d` | 2,862 | 0 | — | — |
| `0x180064b40` | 2,832 | 9 | — | — |
| `0x1800c4b00` | 2,813 | 11 | — | 1 |
| `0x180021357` | 2,798 | 7 | — | — |
| `0x180019dfc` | 2,745 | 14 | — | 1 |
| `0x18001937e` | 2,686 | 9 | — | 3 |
| `0x180022c8e` | 2,536 | 2 | — | — |
| `0x1800ae549` | 2,499 | 7 | — | — |

(A very long tail follows, down to `0x1800df4c9` 895 B and `0x18004d8e0` 641 B
in the full file.) Hundreds of these functions are tied into ADLL's
indirect-dispatch VM body — the most likely "live" orphans are the
per-chain hash kernels and the large data/string-processing orphans such
as `0x1800258d4` (21,810 B, no direct callers, no IAT, no strings — a pure
VMP-dispatched compute body).

---

## Cross-reference index (one-line map)

| component | VA / file |
|---|---|
| orchestrator (depth-0) | `0x18008f1b6` |
| manual-map handoff / `EOSBin` opener | `0x18009bb6e` |
| handoff direct-call site | `0x1800920fd` |
| shared-section magic gate | `0x18009beef` (`XOR == 0x9b9bdcd5`) |
| 3× `OpenEventW` | `0x18009bd6d`, `0x18009bd89`, `0x18009bdc0` |
| VM detect / CPUID probe fn | `0x18007e860` (CPUIDs at `0x18008975a`, `0x180089769`) |
| Service / SCM probe fn | `0x180097740` |
| Service query fn (secondary) | `0x1800a3d36` |
| Locale probe fn | `0x18001205c` |
| VMP anti-debug helper | `0x1800472bc` |
| Error-emission to user | `0x180092420` (`GetLastError`, launcher_error.error_debugger) |
| `div r8` divtrap | `0x18005c69d` |
| `div r11` divtrap | `0x180006220` |
| `xgetbv` CPU fault | `0x1800c89ed` |
| Oodle pool | `0x1821d0500` (`.data+0x20cd500`) |
| Oodle top-dispatcher | `0x18008f1b6` (13 pool reads, buf imm `0x4d55`) |
| Oodle giant decompress | `0x18007e860` (63,331 B) |
| VMP dispatcher A | `0x18221a000` (629 VMENTERs) |
| VMP dispatcher B | `0x18221a60e` (41 VMENTERs) |
| VM step-walker base | `0x17fffbd3d` |
| key fold base K0 | `0x94d049bb133111eb` |
| export `a` VMP target | `0x18221ce3b` |
| export `b` VMP target | `0x18221f6ed` |
| export `c` VMP target | `0x18222083e` |
| export `e` VMP target | `0x182223386` |
| export `d` decoy | `0x18002ddb2` (`c3`) |

**Bottom line:** ADLL is a ~36 MB VMP-wrapped preflight loader with a tiny
5-export surface, a vast VM body implementing ~200 unique memory-scanning
hash kernels dispatched from 670 VMENTER sites through two dispatchers, a
hardened manual-map handoff to bdll via `Global\EasyAntiCheat_EOSBin`, and a
small but real anti-debug/VM probe cluster (CPUID vendor, PEB BeingDebugged,
ProcessDebugPort constant 0x7, 3 VMP-encrypted IAT thunks in fn `0x1800472bc`
decoded to `CreateEventW` / `SetEvent` / `CloseHandle`, two `div` traps
halting 99 chains, one `xgetbv` CPU-fault chain).
