# ANTIDEBUG_NtQSI_CLASSES.md — G016: Anti-debug probes → NtQuerySystemInformation class values

**Scope:** map every anti-debug probe that could call `NtQuerySystemInformation` / `ZwQuerySystemInformation` in
`adll`, `bdll`, `EasyAntiCheat_EOS.sys` (driver), and `EasyAntiCheat_EOS.exe` (svc) to the `SYSTEM_INFORMATION_CLASS`
value fed into arg1 (ECX for x64, [esp] for x86).

**Method (strict, byte-verified only unless marked INFERRED):**
1. `pefile` → enumerate IAT imports for `NtQuerySystemInformation`, `ZwQuerySystemInformation`,
   `NtQueryInformationProcess`, `NtQueryObject` in each PE.
2. Raw-byte scan for plaintext ASCII strings `NtQuerySystemInformation`, `ZwQuerySystemInformation`.
3. Raw-byte scan for direct syscall stub patterns:
   - `4C 8B D1 B8 <imm32> 0F 05` (`mov r10, rcx; mov eax, imm; syscall`)
   - `B8 <imm32> 4C 8B D1 0F 05` (variant order)
   - 32-bit WOW64 pattern `B8 <imm32> BA ?? ?? ?? ?? FF 12/FF D2` and `B8 <imm32> CD 2E`.
   Match the immediate against the NtQSI syscall number window on Win10/Win11 x64 (`{0x24, 0x33–0x38}`;
   `0x36` is modal across Win10 1507–Win11 24H2).
4. Linear capstone disassembly of every executable section (`IMAGE_SCN_MEM_EXECUTE`).
   For every instruction `mov ecx/cl/rcx, imm` or `mov dword ptr [rsp+disp], imm` (low disp) where imm is a known
   NtQSI class, score 3-of-4 corroborating marks for NtQSI call-site shape:
   - `call`/`syscall` within `[hit..hit+0x80]`
   - `lea r9, [rsp+??]` OR `xor r9d, r9d` OR `mov r9d, 0`
     (ReturnLength ptr NULL or stack-local)
   - `lea rdx, [rsp+??]`  (Buffer ptr)
   - `mov r8d, imm32`     (Length)
5. For svc (32-bit stdcall) also scan for `push imm` of a known class preceding a `call` to a resolved
   NtQSI pointer (via GetProcAddress).
6. Scripts live at
   `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\map_antidebug_probes.py`
   and `inspect_sites.py`, `trace_svc_ntqsi.py`.

**Verdict, up-front:** only `svc` has a byte-verifiable NtQSI touchpoint (plaintext string + GetProcAddress
resolution). The `adll`, `bdll`, and `driver` NtQSI references are VMProtect-virtualized —
no plaintext API names, no IAT imports, no direct syscall stubs with an NtQSI immediate, and every static
immediate load of a known NtQSI class that sits near an indirect call decodes to a non-NtQSI construct
(`memset`, dispatcher switch, vtable). The class values flowing into any VMP'd NtQSI invocation are not
recoverable from PE bytes alone — devirt or dynamic trace is required (gap persists until ETW/kernel-trace
instrumentation of ntdll!NtQuerySystemInformation captures the live arg1).

Community preimages for `.spud` adjacent "unpacked" references
(`more ac/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md:104,105,386,157`) are
listed below as INFERRED findings. They are consistent with the byte-verified error-string catalog
(`launcher_error.error_kernel_dse`, `launcher_error.error_kernel_debug`) and the known telemetry tags, but they
are NOT byte-verified here.

---

## 1  Per-binary byte-verified table

### 1.1 `adll` = `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`
- Image base `0x180000000`, 64-bit, 2 executable sections (`.text` + one unnamed VMP payload section
  with `EXECUTE` flag but `CODE` flag stripped).
- **IAT**: no `NtQuerySystemInformation`, no `ZwQuerySystemInformation`, no `NtQueryInformationProcess`,
  no `NtQueryObject`.  The 21 kernel-API names present in `adll` strings (per `NT_API_NAMES.md:28-50`)
  include obfuscated hash-named `Zw*` symbols (`ZwJ35wk`, `CmAnyJ`, `IoKpSO`, …) which the module
  resolves through its own `fmix64`-hashed dispatcher. Ground-truth class value is never statically visible.
- **Plaintext scan** (`NtQuerySystemInformation` / `ZwQuerySystemInformation`): 0 hits in `adll`.
- **Direct syscall-stub scan**: 0 hits matching `{0x24, 0x33-0x38}` immediates.
- **Class-write + call-shape scan (3-of-4 corroborators, `mov ecx/[rsp+..], imm`):** 4 static candidates,
  all shown by manual disasm to be non-NtQSI (details in §2 Appendix A):
  - `0x18008FCE6 mov ecx, 0xB; mov r8, r14; call 0x18006CBF8` — callee is a switch-dispatcher
    (`cmp eax,9/0xe/0xb/0xc/0xd/...`); `ecx` is an opcode selector, not a SystemInformationClass.
  - `0x1800BB32E mov dword ptr [rsp+0x3C], 0; ... call qword ptr [rsi+0x120]` — object vtable
    dispatch; the preceding `lea r8,[rsp+0x3C]` is a pointer passed by reference, not an NtQSI buffer.
  - `0x1800BF504 mov qword ptr [rsp+0x20], 0; xor r8d,r8d; xor r9d,r9d; call rax` — four-NULL-args
    callback, pointer-obfuscated `rax = [rip+0x3cfe0] - rsi`. Does not match NtQSI calling convention.
  - `0x1800BB32E` neighbor at `0x1800bb305` — vtable call `[rsi+0x120]`.
- **Conclusion:** adll NtQSI probes, if they exist, are inside VMProtect-virtualized bytecode.
  Class values are not statically recoverable.
- **Cross-ref (existing dossier):** per `ADLL_ANTIDEBUG_PROBE_TRACE.md:125-131`, the two static
  `NtQueryInformationProcess`-class constants reachable from the error-emission site at `0x180092420`
  are both `0x7 = ProcessDebugPort` (loaded at `0x180091119` and `0x180091637`) — **these are NtQIP, not
  NtQSI**. No NtQSI class constant was found backward-reachable from the error emission in that trace.

### 1.2 `bdll` = `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll`
- Image base `0x180000000`, 64-bit, 2 executable sections (`.text` + VMP payload section).
- **IAT**: no NtQSI/ZwQSI/NtQIP/NtQO. (`NT_API_NAMES.md:23-25` — bdll's only kernel-named strings are the
  hash-obfuscated `ExH3EpH9` and `KeUgAi`.)
- **Plaintext scan**: 0 hits.
- **Direct syscall-stub scan**: 0 hits matching NtQSI syscall immediates.
- **Class-write + call-shape scan**: 0 candidates reach the 3-of-4 corroborator threshold with
  strict linear-disasm alignment.
- **Conclusion:** bdll NtQSI probes are VMP-virtualized. No byte-verifiable class value.

### 1.3 `driver` = `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
- Image base `0x140000000`, 64-bit, 3 executable sections (`.text` ~`0x400`-byte legit code + 46 MB VMP
  payload section at VA `0x38D000`, per `AI_STATE.md:16`).
- **IAT**: the driver's _only_ static import is `FLTMGR.SYS!FltRegisterFilter`
  (`AI_STATE.md`: "Only static import = `FltRegisterFilter` from `FLTMGR.SYS`").
  No `NtQSI` / `ZwQSI` / `NtQIP` / `NtQO`.
- **Plaintext scan**: 0 hits.
- **Direct syscall-stub scan**: 0 hits matching NtQSI syscall immediates; the driver would use the
  `ZwQuerySystemInformation` (kernel-exported same-ServiceTable-index) path and that too has no byte
  evidence in `.text`.
- **Class-write + call-shape scan**: 7 candidates at `0x140002DE7`, `0x140003407`, `0x140003597`,
  `0x140003667`, `0x1400039E7`, `0x140003DAB`, `0x140003F6D`, all `mov dword ptr [rsp+0x28], 0` →
  `call 0x14027C200`. Callee `0x14027C200` is a **compiler-generated `memset`** intrinsic
  (prologue `mov rax, rcx; movzx edx, dl; movabs r9, 0x0101010101010101; imul rdx, r9; movq xmm0, rdx; movlhps xmm0, xmm0; ...` — 16-byte broadcast memset with SIMD fill). **False positive.**
- **Previous unaligned-regex pass** flagged `mov cl, 0x67` near `0x1401EB03A`, `0x1401EB548`, `0x1401EB71A`,
  `0x1401EC883`, `0x1401ECBDF`, `0x1401ECDEE`, `0x1401ED0EE`, `0x1401ED42C`. Manual decoding shows each
  byte sequence `b1 67` sits inside the operand of `cmp eax, 0x8267b16a` (opcode `3d 6a b1 67 82`), i.e.,
  the `0x67` is the 3rd byte of an XOR-magic literal, **not** an aligned `mov cl, 0x67` instruction.
  **False positive.**
- **Conclusion:** no byte-verifiable NtQSI probe class value in the driver. The 46 MB VMP payload
  section is the only remaining locus; devirt is required.

### 1.4 `svc` = `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe` (32-bit, LLD)
- Image base `0x400000`, 32-bit, 1 executable section.
- **IAT**: no direct `NtQuerySystemInformation` import. The RESOLVED pointers are obtained via
  `KERNEL32!GetProcAddress`.
- **Plaintext scan**: `NtQuerySystemInformation` at VA `0x4BBD65` (file-off `0xBB165`),
  `NtQueryObject` at VA `0x4BBC4B` (file-off `0xBB04B`), `L"ntdll.dll"` at VA `0x4BD528`.
- **Dynamic resolver** at `0x431F50..~0x4322FE` (574 B, cross-ref `_folder_analysis_sections/07_svc_part2.md:882`
  "`GetCurrentProcessId`, `GetModuleHandleW`, `QueryDosDeviceW`; `"W:ntdll.dll"`, `"A:NtQuerySystemInformation"`,
  `"A:NtQueryObject"`"). Byte-verified sequence:
  ```
  0x432004  push 0x4BD528                 ; L"ntdll.dll"
  0x432009  call dword ptr [0x4CC020]     ; KERNEL32!GetModuleHandleW
  0x432017  mov esi, eax                  ; esi = ntdll
  0x432019  call dword ptr [0x4CBFD0]     ; KERNEL32!GetCurrentProcessId
  0x432025  mov ebx, dword ptr [0x4CC028] ; ebx = KERNEL32!GetProcAddress
  0x43202B  push 0x4BBD65                 ; "NtQuerySystemInformation"
  0x432030  push esi                      ; ntdll
  0x432031  call ebx                      ; -> edi = NtQSI pointer
  0x432035  push 0x4BBC4B                 ; "NtQueryObject"
  0x43203A  push esi
  0x43203B  call ebx                      ; -> eax = NtQueryObject pointer
  0x43203D  mov dword ptr [ebp - 0x20], edi
  0x432045  mov dword ptr [ebp - 0x78], eax
  ```
- **Direct invocation of the resolved NtQSI pointer inside this function**: *none* observed in a
  byte-scan for `FF 55 E0` (`call [ebp-0x20]`), `FF D7` (`call edi`), or `FF D0` (`call eax`)
  within the function range [`0x431F50..0x432500`]. Only the `call ebx` sites at `0x432031` and
  `0x43203B` (both `GetProcAddress` invocations) appear.
- `0x4320CD call dword ptr [0x4CC0E0]` is `KERNEL32!QueryDosDeviceW(nullptr, buf, 260)`
  (byte-verified against the IAT table at `0x4CC0E0`), used to enumerate DosDevice name mappings
  into the local `[ebp-0x2C8]` stack buffer.
- The resolved NtQSI/NtQO pointers are stored to function-local stack slots `[ebp-0x20]` / `[ebp-0x78]`
  and never invoked in this function. Either (a) this routine is the one-shot resolver that signals
  resolution success/failure to a caller via a result struct (`[ebp+8]` is dereferenced as `edi+0x10`
  and `edi+0x14` at `0x432086..`) or (b) the invocation lives in an adjacent function sharing the same
  `edi` captured through an output struct. Static analysis of this function alone does not expose a
  class value fed into the NtQSI pointer.
- **Conclusion:** byte-verified that `svc` _resolves_ `NtQuerySystemInformation`.  Class values are
  not statically recoverable from the resolver function; they will be visible in the call site(s)
  owning the output struct (not identified within the 0x4BC-byte scope of this function).

---

## 2  Aggregated NtQSI class → call-site table

| Class value | Class name | Byte-verified? | Site(s) |
|---|---|---|---|
| 0x0B (11) | SystemModuleInformation | NO | No corroborated NtQSI call shape in `.text` of any binary |
| 0x10 (16) | SystemHandleInformation (legacy) | NO | Same |
| 0x17 (23) | SystemInterruptInformation | NO | Same |
| 0x23 (35) | SystemKernelDebuggerInformation | **INFERRED** | adll — see §3 INFERRED ① |
| 0x37 (55) | SystemModuleInformationEx | NO | No corroborated NtQSI call shape |
| 0x4C (76) | SystemHandleInformation | NO | No corroborated NtQSI call shape |
| 0x67 (103) | SystemCodeIntegrityInformation | **INFERRED** | adll / driver — see §3 INFERRED ② |
| 0x6C (108) | SystemVhdBootInformation | NO | No byte-level or inferred reference found in catalogued docs |
| 0xA1 (161) | SystemExtendedHandleInformation | NO | No byte-level or inferred reference found in catalogued docs |
| 0xA5 (165) | SystemFirmwareTableInformation | **INFERRED** | adll/svc SMBIOS path — see §3 INFERRED ③ |

## 3  INFERRED findings (community-attributed, not byte-verified here)

### ① NtQSI(0x23 = SystemKernelDebuggerInformation) — Kernel-Debugger probe
- **Attribution:** `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md:105` and `:141, :157`:
  > "`NtQuerySystemInformation(0x23)`  Live kernel debugging (`KdDebuggerEnabled`)."
- **Error string trigger (byte-verified elsewhere):** `launcher_error.error_kernel_debug` (string listed in adll/launcher error-code catalog — see `STRING_CORPUS.md`).
- **Status:** INFERRED — the community doc aligns with the known class value and the plaintext error-code; the probe body is inside VMP virtualization.

### ② NtQSI(0x67 = SystemCodeIntegrityInformation) — DSE / HVCI probe
- **Attribution:** `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md:104`:
  > "`NtQuerySystemInformation(SystemCodeIntegrityInformation)` (`0x67`); flags `CODEINTEGRITY_OPTION_TESTSIGN` (`0x02`) or disabled DSE (`g_CiOptions` patched)."
- **Error string trigger:** `launcher_error.error_kernel_dse`.
- **Status:** INFERRED — consistent with VMP-protected DSE probe; class literal is not visible in any `.text` of adll/bdll/driver/svc.

### ③ NtQSI(SystemFirmwareTableInformation, numeric class varies by Windows build) — SMBIOS probe
- **Attribution:** `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md:386`:
  > "`GetSystemFirmwareTable('RSMB')` + `NtQuerySystemInformation(SystemFirmwareTableInformation)` + physical memory scan"
- **Class value:** `SystemFirmwareTableInformation` numeric id drifts across Windows versions (0x4C on Vista, variants
  ~0x4C/0x76/0xA5 later). Community doc does not pin a byte.
- **Status:** INFERRED — the SMBIOS path is byte-verified in other binaries (`GetSystemFirmwareTable` IAT in `svc`/`launcher`
  per existing DMA/HWID analyses); the NtQSI leg is the fallback path.

### ④ NtQSI(0x10 = SystemHandleInformation legacy) — handle-leak probe
- Not attributed in the community doc; EAC's handle-enumeration path uses the kernel `ObReferenceObjectByHandle`
  callback (ETW-TI/`EtwB`) per `06_Complete_Detection_Catalog_and_Flows.md:198-215`, not NtQSI. No byte evidence.
- **Status:** NO — no evidence byte-verified or community-attributed.

---

## 4  Appendix A — dismissed static candidates (why each was rejected)

| Binary | Candidate VA | Reason it is NOT NtQSI |
|---|---|---|
| adll | `0x18008FCE6` (`mov ecx, 0xB`) | callee `0x18006CBF8` begins with `push r15/r14/…/sub rsp,0x98` then a dispatch cascade `cmp eax,9; jle 0x18006cd89 / cmp eax,0xe; jg 0x18006cf0b / cmp eax,0xb; jle 0x18006d213 / …`. `ecx` is a case-opcode, not a `SystemInformationClass`. |
| adll | `0x1800BB32E` (`mov [rsp+0x3C], 0`) | immediately followed by `lea r8, [rsp+0x3C]` + `call qword ptr [rsi+0x120]`. Object-member vtable call with 3 args via r8 pointer. Does not match NtQSI (`ecx`/`rdx`/`r8d`/`r9`) signature. |
| adll | `0x1800BF504` (`mov qword ptr [rsp+0x20], 0`) | `xor r8d, r8d; xor r9d, r9d; call rax` — 4 zero args. `rax` is computed via pointer-deobf `[rip+0x3cfe0] - rsi`; there is no non-zero class in ECX. Also mismatched: NtQSI never gets called with class=0 AND buffer=0 AND size=0 AND retlen=0. |
| driver | `0x140002DE7` + 6 siblings (`mov [rsp+0x28], 0`) | all call `0x14027C200`, whose prologue at `0x14027C200..0x14027C2A0` is the canonical **MSVC CRT `memset` SIMD intrinsic**: `movzx edx,dl; imul rdx, 0x0101010101010101; movq xmm0,rdx; movlhps xmm0,xmm0; cmp r8, 0x40; …`. False positive from the regex pass. |
| driver | `0x1401EB03A`, `0x1401EB548`, `0x1401EB71A`, `0x1401EC883`, `0x1401ECBDF`, `0x1401ECDEE`, `0x1401ED0EE`, `0x1401ED42C` | not an aligned `mov cl, 0x67`; at each site the bytes `b1 67` occur inside operand `0x8267B16A` of `cmp eax, 0x8267B16A` (opcode `3D 6A B1 67 82`). The `0x67` byte is a decoy inside an XOR magic. |
| driver | `0x1402321C3` (`mov cl, 0xA5`) | aligned decode is `mov cl, 0xA5` followed by SSE memcpy + ret; no `lea r9/lea rdx/mov r8d` NtQSI corroborators within 0x80. More likely a status/error byte setter. |
| bdll | `0x1800FA1DC` (`mov cl, 0x4C`) | preceding block executes `lea rcx, [rsp+0x78]; call r9` first (5-byte test harness); the subsequent `call 0x1802925D0` takes `rcx=rsp+0x78`, `edx=0`, `r8=[rsp+0x58]` — not NtQSI's `(class, buf, size, retlen)`. |

## 5  Appendix B — recovered svc IAT slots feeding the resolution (byte-verified)

| IAT slot | Resolves to | Used at |
|---|---|---|
| `0x4CC020` | `KERNEL32.dll!GetModuleHandleW` | `0x432009` |
| `0x4CBFD0` | `KERNEL32.dll!GetCurrentProcessId` | `0x432019` |
| `0x4CC028` | `KERNEL32.dll!GetProcAddress` | fetched at `0x432025`, called at `0x432031` and `0x43203B` |
| `0x4CC0E0` | `KERNEL32.dll!QueryDosDeviceW` | `0x4320CD` |

## 6  Appendix C — NtQSI syscall-number search negative result

Regex-scanned each binary for:
- `4C 8B D1 B8 <imm32> 0F 05`
- `B8 <imm32> 4C 8B D1 0F 05`

In no binary does a match occur with imm32 ∈ `{0x24, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38}`. This is
consistent with EAC using ntdll-resolved function pointers rather than an inlined syscall stub for NtQSI.
Driver side: no `ZwQuerySystemInformation` inlined wrapper is byte-visible in `.text`; the kernel
ServiceTable-index equivalent would still require VMP devirt.

---

## 7  Residual gap

- Devirting the VMP payload sections (`AI_STATE.md` tooling pipeline: Dna LLVM-lift + Rasetsuu handler DB) is
  the only remaining static path to recover these class literals.
- A dynamic ETW probe on `ntdll!NtQuerySystemInformation` during EAC's warm-up window would enumerate every
  class value at runtime; this is the shortest path to full-fidelity answer. Blocked here by the strict
  byte-verified-only rule for this gap.

---

**Byte-verified citations (relative to `C:\Users\user\Downloads\eac\`):**
- `NT_API_NAMES.md:23-50, 73-77`
- `ADLL_ANTIDEBUG_PROBE_TRACE.md:125-131`
- `AI_STATE.md:16-21, 80`
- `_folder_analysis_sections/07_svc_part2.md:882`
- `EAC_COMPLETE_DETECTION_MAP.md:49-50`
- `EAC_DETECTION_TO_CHAIN_XREF.md:41`
- Raw PE: `EasyAntiCheat_EOS.exe` at file-offset `0x31431` (`call ebx` = GetProcAddress at VA `0x432031`),
  `0xBB165` ("NtQuerySystemInformation"), `0xBB04B` ("NtQueryObject"), `0xBC928` (`"ntdll.dll"` UTF-16LE).
- Raw PE: `EasyAntiCheat.packed (1).dll` at `.text` `0x18008FCE6`, `0x1800BB32E`, `0x1800BF504` — all shown
  non-NtQSI by linear disasm inside §2 Appendix A.
- Raw PE: `EasyAntiCheat_EOS.sys` at `.text` `0x14027C200` (memset prologue), `0x1401EB038` (XOR-magic op),
  `0x140002DE7..0x140003F6D` (memset callers).

**INFERRED citations (community, not byte-verified here):**
- `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md:104` (DSE 0x67)
- same doc `:105, :141, :157` (KD 0x23)
- same doc `:386` (SMBIOS NtQSI leg)
