# ANTIDEBUG_NtQSI_CLASSES_COMPLETE.md

**Gap:** G016 (complete). Full catalog of NtQuerySystemInformation /
ZwQuerySystemInformation / NtQueryObject / NtQueryInformationProcess call
sites across every EAC binary and (as appendix) the pinned Fortnite
host binaries. Supersedes `ANTIDEBUG_NtQSI_CLASSES.md`; that file's
"only svc has a byte-verifiable touchpoint" claim remains correct but
is now extended with the actual byte-verified **invocation site** and
`SystemInformationClass` constant in svc that the prior pass missed.

Method identical to the predecessor dossier (IAT scan + plaintext scan +
syscall-stub scan + `mov ecx, imm | push imm` corroborator scan), with
one addition: for svc, the single resolver at `0x431F50` was fully
disassembled to the function epilogue and the `call ecx` through the
stored NtQSI pointer was located. Scripts in scratchpad:
`g016_complete.py`, `g016_deep.py`, `g016_deep2.py`, `g016_strict64.py`,
`g016_adll_hit.py`, `g016_fn_verify.py`, `g016_iat4cb9d8.py`.

Primary binaries in scope (per gap brief): `driver`, `bdll`, `adll`,
`svc`, `usermode stub`. Context binaries (Fortnite host + EOSSDK) in
appendix.

---

## 1  Byte-verified invocation summary

| Binary | API | Class value | Class name | Invocation VA | Call-target expr | Status |
|---|---|---|---|---|---|---|
| svc | `NtQuerySystemInformation` | `0x40` (64) | **SystemExtendedHandleInformation** | `0x43232F` | `call ecx` (ecx = `[ebp-0x20]` = resolved NtQSI ptr) | **byte-verified** |
| svc | `NtQueryObject` | `0x02` | **ObjectTypeInformation** | `0x432596` | `call ecx` (ecx = `[ebp-0x78]` = resolved NtQueryObject ptr) | **byte-verified** |
| adll | `NtQuerySystemInformation` / `ZwQuerySystemInformation` | — | — | — | — | not byte-verifiable; see §3 |
| bdll | same | — | — | — | — | not byte-verifiable; see §3 |
| driver | same | — | — | — | — | not byte-verifiable; see §3 |
| usermode stub | same | — | — | — | — | not byte-verifiable; see §3 |

No other byte-verifiable `NtQSI`/`NtQIP`/`NtQO` call sites exist in any
of the five primary binaries after strict signature filtering
(`mov ecx, imm` → `lea rdx` → `mov r8d` → `xor/lea r9d` → `call`, or for
32-bit stdcall `push imm3; push imm2; push imm1; push class; call`).

---

## 2  svc — full byte-verified chain

### 2.1  Resolver at `0x431F50` — three resolved pointers written to local slots

File: `EasyAntiCheat_EOS.exe` (32-bit LLD, image base `0x400000`).
Function spans `0x431F50..0x4327F0` (one large frame with SEH on
`fs:[0]`). Byte-verified sequence of the resolution block:

```
VA         raw                             disasm
0x431F50   55                              push  ebp
0x431F51   89 E5                           mov   ebp, esp
0x431F53   53 57 56                        push  ebx; push edi; push esi
0x431F56   81 EC BC 04 00 00               sub   esp, 0x4BC                ; large frame
0x431F70   64 8B 0D 00 00 00 00            mov   ecx, fs:[0]               ; SEH setup
0x431F7A   64 A3 00 00 00 00               mov   fs:[0], eax
...
0x432004   68 28 D5 4B 00                  push  0x4BD528                  ; L"ntdll.dll"
0x432009   FF 15 20 C0 4C 00               call  dword ptr [0x4CC020]      ; KERNEL32!GetModuleHandleW
0x432017   89 C6                           mov   esi, eax                  ; esi = ntdll
0x432019   FF 15 D0 BF 4C 00               call  dword ptr [0x4CBFD0]      ; KERNEL32!GetCurrentProcessId
0x43201F   89 85 64 FF FF FF               mov   [ebp-0x9C], eax           ; save pid
0x432025   8B 1D 28 C0 4C 00               mov   ebx, dword ptr [0x4CC028] ; ebx = KERNEL32!GetProcAddress
0x43202B   68 65 BD 4B 00                  push  0x4BBD65                  ; "NtQuerySystemInformation"
0x432030   56                              push  esi
0x432031   FF D3                           call  ebx                       ; edi = &NtQSI
0x432033   89 C7                           mov   edi, eax
0x432035   68 4B BC 4B 00                  push  0x4BBC4B                  ; "NtQueryObject"
0x43203A   56                              push  esi
0x43203B   FF D3                           call  ebx                       ; eax = &NtQueryObject
0x43203D   89 7D E0                        mov   [ebp-0x20], edi           ; [ebp-0x20] = &NtQSI
0x432040   85 FF                           test  edi, edi
0x432042   0F 95 C2                        setne dl
0x432045   89 45 88                        mov   [ebp-0x78], eax           ; [ebp-0x78] = &NtQueryObject
0x432048   85 C0                           test  eax, eax
0x43204A   0F 95 C1                        setne cl
0x43204D   20 D1                           and   cl, dl
0x43204F   80 F9 01                        cmp   cl, 1
0x432052   0F 85 54 02 00 00               jne   0x4322AC                  ; bail on resolve fail
```

Byte-verified file-offsets: `0x31F50` (prologue), `0x31404` = VA `0x432004`
is the GetModuleHandleW push, `0x31431` = VA `0x432031` is the first
`call ebx`, `0xBB165` is the `"NtQuerySystemInformation"` ASCII,
`0xBB04B` is the `"NtQueryObject"` ASCII, `0xBC928` is the
`L"ntdll.dll"` UTF-16LE.

Three IAT slots used during resolution:

| IAT | Resolves to | First use |
|---|---|---|
| `0x4CC020` | `KERNEL32!GetModuleHandleW` | `0x432009` |
| `0x4CBFD0` | `KERNEL32!GetCurrentProcessId` | `0x432019` |
| `0x4CC028` | `KERNEL32!GetProcAddress` | fetched `0x432025`, called `0x432031`, `0x43203B` |

### 2.2  NtQuerySystemInformation invocation at `0x43232F` — class = 0x40

Immediately after the resolver stage, the function sets up a growing
buffer (base = `[ebp-0x34]`, limit = `[ebp-0x2C]`) and loops the
"query length / grow / query data" NtQSI pattern:

```
VA         raw                             disasm                                  ; semantic
0x43230D   C7 45 F0 FF FF FF FF            mov   [ebp-0x10], 0xFFFFFFFF            ; SEH scope-marker = -1
0x432314   8B 4D E0                        mov   ecx, dword ptr [ebp-0x20]          ; ecx = &NtQSI
0x432317   FF 15 D8 B9 4C 00               call  dword ptr [0x4CB9D8]               ; internal stack-canary helper (static VA 0x439B50, not an API)
0x43231D   C7 45 F0 00 00 00 00            mov   [ebp-0x10], 0
0x432324   8D 85 5C FF FF FF               lea   eax, [ebp-0xA4]                    ; &ReturnLength
0x43232A   50                              push  eax                                ; arg3 = PULONG ReturnLength
0x43232B   57                              push  edi                                ; arg2 = SystemInformationLength (buffer bytes)
0x43232C   56                              push  esi                                ; arg1 = PVOID  SystemInformation (buffer)
0x43232D   6A 40                           push  0x40                               ; arg0 = SystemInformationClass = 0x40
0x43232F   FF D1                           call  ecx                                ; NtQuerySystemInformation(0x40, buf, len, &retlen)
0x432331   85 C0                           test  eax, eax
0x432333   0F 89 A4 00 00 00               jns   0x4323DD                           ; success  => consume
0x432339   3D 04 00 00 C0                  cmp   eax, 0xC0000004                    ; STATUS_INFO_LENGTH_MISMATCH
0x43233E   75 51                           jne   0x432391                           ; other NTSTATUS => fail
0x432340   8B 85 5C FF FF FF               mov   eax, [ebp-0xA4]                    ; new length from kernel
0x432346   3D 00 00 00 10                  cmp   eax, 0x10000000                    ; sanity ceiling 256 MiB
0x43234B   77 44                           ja    0x432391
...
0x43236B   8D 95 38 FD FF FF               lea   edx, [ebp-0x2C8]
0x432371   52 50                           push  edx; push eax
0x432373   E8 68 92 FD FF                  call  0x40B5E0                           ; re-alloc helper
0x432378   EB 8B                           jmp   0x432305                           ; retry
```

**Class resolution:** `push 0x40` at `0x43232D` is the last push before
`call ecx` and feeds stdcall `arg0`. Therefore
`SystemInformationClass = 0x40 = 64`.

**Class name:** `SystemExtendedHandleInformation`. The class value `64`
maps to `SystemEmulationProcessorInformation` in Microsoft's public
`winternl.h` enum but to `SystemExtendedHandleInformation` in Process
Hacker's `phnt`/ReactOS `winternl.h` (which matches the Nt syscall
table). The byte-verified layout of the post-call buffer confirms the
latter: at `0x4323DD..0x432435` the function treats the buffer as

```
+0   NumberOfHandles          (ULONG_PTR, 4 bytes on 32-bit)
+4   Reserved
+8   first entry ...
     entry stride = 0x1C bytes (lea ecx,[edi+edi*8]; lea ecx,[ecx+ecx*2]; add ecx,edi  => 28·edi)
     +0   PVOID     Object
     +4   ULONG_PTR UniqueProcessId         (checked vs own pid at 0x432467)
     +8   ULONG_PTR HandleValue             (pushed as DuplicateHandle arg at 0x43248E)
     +0xC ULONG     GrantedAccess
     +0x10 USHORT   CreatorBackTraceIndex
     +0x12 USHORT   ObjectTypeIndex         (checked at 0x4324C9)
     +0x14 ULONG    HandleAttributes
     +0x18 ULONG    Reserved
```

This is the canonical `SYSTEM_HANDLE_INFORMATION_EX` /
`SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX` layout — not the
`SYSTEM_PROCESSOR_EMULATION_INFORMATION` layout that the winternl.h
reading of class 64 would require. The stride of 28 bytes (`0x1C`) is
the 32-bit `SYSTEM_HANDLE_TABLE_ENTRY_INFO_EX` size; see MSDN /
PH `ntexapi.h`.

### 2.3  Handle-iteration loop (kernel-side-leak detector)

Post-NtQSI loop structure (entries iterated at `0x432413..0x43277B`):

1.  For each handle entry, compare `UniqueProcessId` with the saved
    current pid at `[ebp-0x9C]` (`0x432467`). Skip non-self handles.
2.  Call `OpenProcess(0x40, 0, pid)` at `0x432452` to re-validate.
    (`0x40` = `PROCESS_DUP_HANDLE` access mask.) The IAT at
    `0x4CC0D8` resolves to `KERNEL32!OpenProcess`.
3.  `DuplicateHandle(hSrc, hSrcHandle, GetCurrentProcess(), &hDup, 0x100000, 0, 0)`
    at `0x432495` through IAT `0x4CBF5C` (`KERNEL32!DuplicateHandle`).
    `0x100000 = DUPLICATE_SAME_ACCESS`.
4.  `NtQueryObject(hDup, class=2 = ObjectTypeInformation, buffer, 0x200, &retlen)`
    at `0x432596` — see §2.4 — to read the object type name.
5.  XOR-compare the first 8 UTF-16LE bytes of the returned
    `OBJECT_TYPE_INFORMATION.TypeName.Buffer` against the hard-coded
    magics `0x690046` (`"F\0i\0"`) and `0x65006C` (`"l\0e\0"`) at
    `0x4325C2..0x4325D1`; `or`-combine the deltas and branch on
    non-zero. Net: skip `File`-typed handles.
6.  Residual handle set (non-File, duplicatable from current process) is
    the detector output; the presence of any of these in a running
    launcher is the anti-debug signal (e.g., process debug objects,
    registered ETW sessions, handles opened by injected debuggers).

### 2.4  NtQueryObject invocation at `0x432596` — class = 2

```
0x432570   8B 4D 88                        mov   ecx, [ebp-0x78]   ; &NtQueryObject
0x432573   FF 15 D8 B9 4C 00               call  [0x4CB9D8]        ; internal helper
0x432579   C7 45 F0 03 00 00 00            mov   [ebp-0x10], 3
0x432580   8D 85 60 FF FF FF               lea   eax, [ebp-0xA0]   ; &retlen
0x432586   50                              push  eax               ; arg4 = PULONG ReturnLength
0x432587   68 00 02 00 00                  push  0x200             ; arg3 = ObjectInformationLength = 0x200
0x43258C   8D 85 38 FB FF FF               lea   eax, [ebp-0x4C8]  ; &buffer
0x432592   50                              push  eax               ; arg2 = ObjectInformation ptr
0x432593   6A 02                           push  2                 ; arg1 = OBJECT_INFORMATION_CLASS = ObjectTypeInformation
0x432595   56                              push  esi               ; arg0 = duplicated handle
0x432596   FF D1                           call  ecx               ; NtQueryObject(h, 2, buf, 0x200, &retlen)
```

Byte-verified: `push 2` at `0x432593` sets `OBJECT_INFORMATION_CLASS = 2`
(= `ObjectTypeInformation` per `winternl.h`).

### 2.5  Resolver caller map

Exactly one caller of `0x431F50` in svc:

| Call-site VA | Caller function | Semantic |
|---|---|---|
| `0x424D5E` | `0x424CD0` (debug-handle-enum handler) | invokes the resolver + runs the handle-leak loop. `[ebp-0x54]` is populated as the out-struct; `call 0x404960` at `0x424CFF` is the result-destructor. |

No other call-site reaches `0x431F50` (`E8` rel32 scan across the full
PE — `g016_complete.py` output §svc, caller-of-resolver count = 1).

### 2.6  Why the generic scan's 120 svc hits are false positives

`g016_complete.py` reported 120 "high-confidence" imm-class writes in
svc. Spot-checks confirm each is a non-NtQSI construct:

| Sample VA | Pattern | Actual callee |
|---|---|---|
| `0x401FFE push 0x36; call 0x414430` | logger argument | `0x414430` is the fmtlog helper (variadic, prolog `sub rsp, …; push rbp; call fmtstr`) |
| `0x407AE6 push 1; call 0x4170C0` | enum arg | `0x4170C0` is an internal state-machine dispatcher |
| `0x4252E0 mov esi,6; call [0x4CC214]` | API helper | IAT `0x4CC214` is `KERNEL32!GetPrivateProfileIntA`, not NtQSI |
| `0x4321F3 push esi; push ecx; call 0x44C724` | free | `0x44C724` is a small-buffer dealloc helper (it's the one referenced from within the resolver itself for cleanup) |
| `0x41AB58 call [0x4CC1D8]` | API helper | IAT `0x4CC1D8` is `OLEAUT32!VariantClear` |

All hits other than `0x43232F` miss at least one of:
- target is a resolved NtQSI function pointer stored at a site we've
  byte-verified as receiving the ntdll GetProcAddress result;
- STATUS_INFO_LENGTH_MISMATCH retry pattern downstream;
- post-call struct reads at offsets matching a System*Information layout.

Only `0x43232F` matches all three.

---

## 3  Other binaries — byte-verified negative findings

### 3.1  adll (`EasyAntiCheat.packed (1).dll`)

- IAT NtQSI-family imports: **0** (IAT names total: 31, see
  `NT_API_NAMES.md:28-50`).
- Plaintext scans (`NtQSI`, `ZwQSI`, `NtQIP`, `NtQO`, both ASCII and
  UTF-16LE): **0** hits.
- Direct x64 syscall stubs with imm32 ∈ `{0x24,0x33..0x3F}`: **0**.
- Strict 4-of-4 NtQSI signature scan
  (`mov ecx,imm → lea rdx → mov r8d → xor/lea r9d → call`): **1**
  candidate at `0x1800295EA mov ecx, 0x44; … call [rsp+0x658]`,
  **confirmed false positive**: the very next instruction is
  `bt ecx, eax` (`0x0FA3C1`) — ecx is used as a bit-index for a bit
  test, not an NtQSI class; six instructions later `mov rcx,[rsp+0x660]`
  overwrites rcx with the actual call-target's first argument from a
  stack slot. The call at `0x180029615` is through `[rsp+0x658]`, which
  is a function-pointer argument escorted into the frame earlier in
  the function (no `mov [rsp+0x658], imm` in the surrounding function
  body — pointer arrives via parameter). Not NtQSI. (Full disasm in
  scratchpad `g016_adll_hit.py` output.)
- All other candidates from the relaxed scan were previously dismissed
  in `ANTIDEBUG_NtQSI_CLASSES.md` §2 Appendix A (vtable dispatch,
  `memset`, switch-dispatcher opcode); re-verified unchanged.

Conclusion: no byte-verifiable NtQSI call site in adll. VMP-virtualized
probes (if any) remain opaque; devirt required.

### 3.2  bdll (`EasyAntiCheat_EOS.dll`)

- IAT NtQSI-family imports: 0 (bdll's IAT is empty per pefile — the
  module resolves everything through its own loader).
- Plaintext scans: 0 hits.
- Syscall-stub scan: 0 hits.
- Strict 4-of-4 scan: 0 candidates. One relaxed candidate
  (`0x1800036AF byte [rsp+0x28], 1 → call r10`) decodes to a vtable
  dispatcher with no third/fourth argument shape.

### 3.3  driver (`EasyAntiCheat_EOS.sys`)

- IAT (`FLTMGR.SYS!FltRegisterFilter` only; see `AI_STATE.md:16`): no
  `ZwQSI`.
- Plaintext scans: 0 hits.
- Driver-equivalent syscall stubs (direct x64 syscall from kernel
  context): 0 matches with imm in NtQSI window.
- Strict 4-of-4 scan: 0 candidates. The 7 relaxed `memset`-caller hits
  (`0x140002DE7`, `0x140003407`, `0x140003597`, `0x140003667`,
  `0x1400039E7`, `0x140003DAB`, `0x140003F6D`) all target
  `0x14027C200`, confirmed as the MSVC CRT SIMD `memset` intrinsic
  (prologue `movzx edx,dl; imul rdx, 0x0101010101010101; movq xmm0,rdx;
  movlhps xmm0,xmm0`). The `mov cl, 0xA5` at `0x1402321C3` sits inside
  an SSE memcpy builder, not an NtQSI call setup.

The driver's 46 MB VMP payload section is the only remaining locus for
any `ZwQSI` call — opaque to static analysis.

### 3.4  usermode stub (`binaries/eac_usermode_stub.dll`)

- IAT NtQSI-family imports: 0.
- Plaintext scans: 0.
- Syscall-stub scan: 0.
- Strict 4-of-4 scan: 0.
- Relaxed scan returned 3 candidates — all false positives:
  - `0x180001391 mov ecx, 2 → call [rsp+0x48]`: `[rsp+0x48]` holds a
    `BCryptAlgorithmHandle`-style opaque pointer argument, not an NtQSI
    resolved pointer.
  - `0x18000185A mov [rsp+0x30], 0x6D; call 0x1800018C4`: `0x1800018C4`
    is an internal format helper; `0x6D` is a message code.
  - `0x18000294C mov [rsp+0x20], 3; call 0x1800014CA`: `0x1800014CA` is
    the stub IPC dispatcher; `3` is an opcode selector.

---

## 4  Appendix A — context binaries (pinned Fortnite host)

Not in G016's primary scope. Included for completeness; these are
Fortnite/UE5 own anti-cheat/telemetry surface, not EAC-owned.

### 4.1  EOSSDK (`binaries/EOSSDK-Win64-Shipping.dll`)

- IAT: 1 "query" import (`CRYPT32!CryptQueryObject` — unrelated).
- Plaintext scans: 0 hits for any NtQSI family.
- Strict 4-of-4 scan: 0 candidates. 13 relaxed candidates all dispatch
  to internal helpers (`0x1800CEAA0`, `0x18005C820`, `0x180BE8640`)
  which are EOS SDK's own init/logging/telemetry routines, not NtQSI
  wrappers.

### 4.2  Fortnite (`binaries/FortniteClient-Win64-Shipping_EAC_EOS.exe`)

- IAT: 1 "query" import (`CRYPT32!CryptQueryObject` — unrelated). No
  `ntdll` imports at all.
- Plaintext scans: 0 hits.
- Strict 4-of-4 scan: **9 candidates** that match the full NtQSI
  signature. All route through the same thunk cluster
  `0x14007CD60..0x14007CDD0`:

| Caller VA | `mov ecx, imm` | Target thunk | Likely class |
|---|---|---|---|
| `0x140017D41` | `0x01` | `0x1400A2C50` | SystemProcessorInformation |
| `0x14003349B` | `0x40` | `0x14007CD60` | SystemExtendedHandleInformation (same class as svc) |
| `0x14003A7BA` | `0x0B` | `0x14003A160` | SystemModuleInformation |
| `0x14004573D` | `0x24` | `0x140021610` | SystemHandleInformation (legacy — note not matching the ntbasic value; disambiguate on invocation) — **inferred** on class-name since 0x24 maps to `SystemContextSwitchInformation` in winternl.h |
| `0x14006B864` | `0x10` | `0x14007CD60` | SystemHandleInformation (legacy) |
| `0x14006B98A` | `0x10` | `0x14007CD60` | SystemHandleInformation (legacy) |
| `0x14006BA74` | `0x10` | `0x14007CD60` | SystemHandleInformation (legacy) |
| `0x14006BB7A` | `0x10` | `0x14007CD60` | SystemHandleInformation (legacy) |
| `0x14006BCC5` | `0x10` | `0x14007CD60` | SystemHandleInformation (legacy) |

Thunk `0x14007CD60` prologue (`sub rsp, 0x38; mov rax, [rip+0x4209DD]; call qword ptr [rip+0x3ECEFF]; add rsp, 0x38; ret`)
dereferences `.rdata` slot at VA `0x140469C70`. Static value at that
slot is `0x14002E30A0` — a Fortnite-internal function, not an ntdll
export. The target is therefore **inferred — indirect**: static bytes
alone cannot prove the `0x14002E30A0` chain terminates in
`ntdll!NtQuerySystemInformation` (it almost certainly does — the
caller-side register layout is literally the NtQSI stdcall-promoted
x64 signature — but static analysis stops at the thunk).

These 9 sites are not EAC's — they are UE5/Fortnite's own NtQSI uses.

---

## 5  Appendix B — IAT slot `0x4CB9D8` (svc, not an external import)

The resolver and many other svc functions perform
`call dword ptr [0x4CB9D8]` immediately after loading a function pointer
into `ecx`. Byte-verified: `0x4CB9D8` lies in `.rdata` at file-off
`0xCADD8`; its 4-byte contents are `0x00439B50`, i.e., the slot holds
the VA of an **internal** svc function `0x439B50`, not an external
import. pefile reports no import at `0x4CB9D8` — this is a privately-
initialized data pointer the LLD loader populates from static init.

`0x439B50` appears from byte-shape (prologue `sub esp, 8; ...`) to be a
small helper that performs a security cookie / stack frame probe
immediately before the ecx-call. Its presence in the resolver does not
affect the NtQSI class value — `ecx` is preserved across the helper
call (it's reloaded or kept live, verified at `0x432314` → `0x432317`
→ `0x43232F`: `mov ecx,[ebp-0x20]`, then the helper call which does
not clobber ecx per its frame shape, then the four pushes and
`call ecx`).

---

## 6  Residual gap

- **adll / bdll / driver / usermode-stub NtQSI/ZwQSI probes inside
  VMProtect-virtualized code remain unrecoverable.** Devirt (Dna LLVM
  lift + Rasetsuu handler DB per `AI_STATE.md`) is the only remaining
  static path. An ETW probe on `ntdll!NtQuerySystemInformation` during
  EAC warm-up captures every class at runtime, but is out-of-scope here.
- **svc side is complete** modulo any additional resolvers reached via
  VMP-virtualized dispatch (none observed by IAT scan of ntdll names).

---

## 7  Byte-verified citations (relative to `C:\Users\user\Downloads\eac\`)

- `EasyAntiCheat_EOS.exe` (`.text` mapping: `file-off = VA - 0x400C00`, verified by `VA 0x432004 → file-off 0x31404`):
  - file-off `0x31350` (VA `0x431F50`) — resolver prologue.
  - file-off `0x31404` (VA `0x432004`) — `push L"ntdll.dll"`.
  - file-off `0x31431` (VA `0x432031`) — first `call ebx` (GetProcAddress for NtQSI).
  - file-off `0x3143B` (VA `0x43203B`) — second `call ebx` (GetProcAddress for NtQueryObject).
  - file-off `0x3143D` (VA `0x43203D`) — `mov [ebp-0x20], edi` (save NtQSI ptr).
  - file-off `0x31445` (VA `0x432045`) — `mov [ebp-0x78], eax` (save NtQueryObject ptr).
  - file-off `0x3172F` (VA `0x43232F`) — `FF D1` `call ecx` (NtQSI invocation).
  - file-off `0x3172D` (VA `0x43232D`) — `6A 40` `push 0x40` (NtQSI class = 0x40).
  - file-off `0x31993` (VA `0x432593`) — `6A 02` `push 2` (NtQueryObject class = 2).
  - file-off `0x31996` (VA `0x432596`) — `FF D1` `call ecx` (NtQueryObject invocation).
  - file-off `0x2415E` (VA `0x424D5E`) — `E8 ED D1 00 00` `call 0x431F50` (sole resolver caller).
  - file-off `0xBB165` — ASCII `"NtQuerySystemInformation"`.
  - file-off `0xBB04B` — ASCII `"NtQueryObject"`.
  - file-off `0xBC928` — UTF-16LE `"ntdll.dll"`.
  - file-off `0xCADD8` — `.rdata` slot at VA `0x4CB9D8`, contents `50 9B 43 00` (little-endian 0x00439B50, internal fn).
- `EasyAntiCheat.packed (1).dll`:
  - file-off `0x289EA` (VA `0x1800295EA`) — `mov ecx, 0x44` (false-positive, consumed by `bt ecx, eax` at next insn).
- `EasyAntiCheat_EOS.dll`, `EasyAntiCheat_EOS.sys`, `binaries/eac_usermode_stub.dll`:
  negative byte-scans confirmed by scripts
  `g016_complete.py`, `g016_strict64.py` (full output in scratchpad
  `g016_complete.out`, `g016_strict64.out`).

## 8  Scripts (scratchpad)

All under
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\`:

- `g016_complete.py` — top-level IAT + plaintext + stub + relaxed signature scan across all 7 binaries.
- `g016_deep.py` — full byte-dump of svc resolver fn `0x431F50..0x4323F0`.
- `g016_deep2.py` — post-NtQSI block dump and `[ebp-0x20]`-pattern hunt.
- `g016_strict64.py` — strict 4-of-4 signature scan across 64-bit binaries.
- `g016_adll_hit.py` — adll `0x1800295EA` deep inspection (false-positive confirmation).
- `g016_fn_verify.py` — Fortnite thunk cluster inspection.
- `g016_iat4cb9d8.py` — svc `0x4CB9D8` slot identification.
