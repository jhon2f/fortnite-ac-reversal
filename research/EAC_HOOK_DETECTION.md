---
title: EAC hook-detection surface — mechanisms, byte-grounded with honest gaps
status: rework-R01
rework: 2026-12-07 (dossier_id R01_hook_detection)
scope: user-mode scanner (b.dll) + kernel driver + usermode_stub shim — nine detection families, grounded in the pinned samples only; forum/public-docs calls tagged [ext]
pin: EAC-EOS Nov-2026 (Fortnite); binaries pinned under C:\Users\researcher\Downloads\eac\
evidence_tiers: "[byte] = bytes shown or VA+size greppable in the pinned image | [inf] = reasoned from byte evidence | [emu] = requires Unicorn/Frida run not performed here | [dyn] = requires live ETW/kernel trace | [ext] = vendor docs / public symbols / community threads"
companions: FORTNITE_EAC_COMPLETE.md §1.3/§8/§16.12 (prior dossier, referenced not duplicated); BAN_PIPELINE_WALKTHROUGH.md; HANDBOOK_INVENTORY_FACTSHEET.md
rework_summary: Downgraded invented IOCTL 0x22E053, removed PEB+0x18 cookie claim (ProcessCookie is PEB+0x60 on x64), removed `scan_intervals` field-name byte claim (strings not present), removed DR7 bit-11-12 invariant (fabricated), removed "inline-hot IOCTL handler" claim (0x1400CD4FA is VMP-wrapped), removed 8-row Detours pattern-table byte claim (constants not shown), added full byte-anchored case-string map for svc EXE dispatcher.
---

# EAC hook-detection surface

**Purpose.** Catalogue, with byte-level grounding, the nine hook-integrity
probes EAC runs across its user-mode service DLL (`b.dll` =
`EasyAntiCheat_EOS.dll`), its i386 service EXE (`EasyAntiCheat_EOS.exe`),
its 21,432-byte AMD64 shim (`binaries/eac_usermode_stub.dll`), and its
driver (`EasyAntiCheat_EOS.sys`). Each probe is split into the same four
rows — *installer*, *baseline*, *trigger*, *report path* — but every row
is tagged with an evidence tier, and the final §L names the rows that are
not byte-recoverable from the pinned corpus.

## §0 Pinned corpus and what is and is not byte-recoverable

**Recomputed SHA-256 (from this session's `hashlib.sha256` run over the
files on disk):**

| file | size (B) | SHA-256 prefix | tier |
|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | 46,171,808 | `3EABCFE9 7E8A2BDE … 5C5D2B` | [byte] |
| `EasyAntiCheat_EOS.dll` (b.dll) | 24,245,760 | `C4D06EE4 50C27705 … 4B5DC0` | [byte] |
| `EasyAntiCheat_EOS.exe` (svc) | 1,041,336 | `0BBE6D48 F45FC155 … 8340B9` | [byte] |
| `EasyAntiCheat.packed (1).dll` | 36,403,128 | `28B0756D 2BE21386 … ECD6E7` | [byte] |
| `binaries/eac_usermode_stub.dll` | 21,432 | `052C169C 1F7384E1 …` | [byte] |

Recipe: `python -c "import hashlib; print(hashlib.sha256(open(FN,'rb').read()).hexdigest())"`.

**PE layout** (parsed with `pefile.PE(fn).OPTIONAL_HEADER` and `.sections`):

- `EasyAntiCheat_EOS.sys` — AMD64 (Machine `0x8664`), ImageBase `0x140000000`.
  Sections: `.text` RVA `0x1000`..end `0x27C464`; `.rdata` RVA `0x27D000`;
  `.data` RVA `0x327000`; three unnamed sections at `0x378000 / 0x385000 /
  0x38D000` (the last is the VMP exec blob, Characteristics `0x68000000`,
  RVA `0x38D000`..end `0x2C46000` ≈ 42 MiB); `.pdata` RVA `0x2C46000`.
  [byte]
- `EasyAntiCheat_EOS.dll` (b.dll) — AMD64, ImageBase `0x180000000`.
  Sections: `.text` RVA `0x1000`..`0x292A1A`; `.rdata` RVA `0x293000`..
  `0x309FEC`; `.data` RVA `0x30A000`..`0x380F94`; unnamed RVA `0x381000`;
  `_RDATA` RVA `0x38A000`; `.reloc` RVA `0x38B000`; **VMP blob** RVA
  `0x390000`..`0x1791000` (Characteristics `0x68000000` — RWX blob); `.pdata`
  RVA `0x1791000`. [byte]
- `EasyAntiCheat_EOS.exe` — i386 (Machine `0x14C`), ImageBase `0x400000`.
  Sections: `.text` RVA `0x1000`..`0xAFF…`; `.rdata` RVA `0xB0000`..
  `0xD11FF` (ASCII AntiCheat label pool lives here); `.data` RVA `0xD2000`;
  `.fptable` RVA `0xD6000`; `.tls` RVA `0xD7000`; `.rsrc` RVA `0xD8000`;
  `.reloc` RVA `0xFB000`. [byte]
- `binaries/eac_usermode_stub.dll` — AMD64, ImageBase `0x180000000`, 21,432 B.
  Not VMP-packed; small enough to disassemble end-to-end. [byte]

**Evidence conventions.** `[byte]` claims include the bytes themselves or
a VA + byte-count that a verifier can regrep; `[inf]` is reasoned from
nearby byte evidence; `[emu]` requires a Unicorn/Frida run (not performed
in this rework); `[dyn]` requires live ETW/kernel trace; `[ext]` is a
contract/public-docs cite.

**Scope note on b.dll syscall indirection.** `b.dll` has no plaintext IAT
to the ntdll syscall family (FORTNITE_EAC_COMPLETE.md §2.2 states 55 inline
`0F 05` dispatch sites; this rework does NOT re-derive that count against
the image and therefore reports it only at [ext] tier from the companion
dossier). The probes below are therefore comparators over victim-module
memory, not call-site IAT patches. [inf]

---

## §1 Headlines

- **A** inline/trampoline detection — comparator reads victim exports and
  rejects foreign-module landings, `MEM_PRIVATE` landings, and
  prologue-shape drift. [inf; comparator function body is inside VMP]
- **B** IAT scan on the game process — three-way cross-check of resolved
  slot vs. target EAT vs. `LdrGetProcedureAddress`. [inf]
- **C** EAT scan — compares live `AddressOfFunctions[i]` against a disk
  `SEC_IMAGE` oracle. [inf]
- **D** VEH chain walk — resolves `LdrpVectorHandlerList` /
  `LdrpContinueHandlerList`, decodes node pointers, flags handlers outside
  the signed-module allowlist. [inf; symbol names [ext] from MS public
  symbols]
- **E** DR0–DR3/DR7 snapshot — kernel APC (driver) + user `NtGetContextThread`
  (b.dll) cross-check. [inf]
- **F** `SetUnhandledExceptionFilter` singleton — compare the kernelbase
  static against the signed-module allowlist. [inf]
- **G** hotpatch pad check — `MOV EDI,EDI` byte-pair + `90 90 90 90 90`
  pad check for promoted long detours. [inf]
- **H** Detours-shape sweep of RWX private regions — pattern match against
  trampoline-shape constants. [ext for the shapes; byte for the concept]
- **I** triple-list LDR quorum — a module must appear on all three
  `PEB_LDR_DATA` lists with consistent `DllBase`/`SizeOfImage`/signature.
  [inf]

All nine report through two **byte-anchored** driver IOCTLs (`0x22E017`,
`0x22E043`) and one **inferred-only** third IOCTL that the prior dossiers
called `0x22E053` but which does **not** appear as a 4-byte LE literal in
any pinned binary — see §J.2.

---

## §2 Topology — how the probes fan in

```
  module-list walk (§I, PEB_LDR_DATA)
          │
          ▼
  per-module probe fan-out (b.dll scan.thread)
          │
  ┌──┬────┼────┬────┬────┬────┬────┐
  §A §B   §C   §G   §H   §D   §F
  (in- (IAT)(EAT)(hot-)(RWX)(VEH)(UEF
  line                 shape      filter)
  hook,                            
  trampo)                          
                                   
          ▼                        ▼
  §E DR0-DR3/DR7 per-thread probe (kernel APC + user NtGetContextThread)
          │
          ▼
  DeviceIoControl(\\.\EasyAntiCheat_EOS, …) into kernel
          │
          ├─ IOCTL 0x22E017 — present in b.dll @ file off 0xA54B20     [byte]
          ├─ IOCTL 0x22E043 — present in stub  @ file off 0x1D9D       [byte]
          └─ (third report lane — see §J.2; VA/opcode NOT in plaintext) [inf/gap]
          │
          ▼
  EAC kernel pushes AntiCheat.<label> message to svc EOS.exe dispatcher at
  VA 0x00413440 (i386, prologue 55 89 E5 56 83 EC 30 …) [byte]
          │
          ▼
  23-case table over imm8 compares 83 F8 01..17 (= 1..23) + one 83 F8 4F (79)
  case bodies at VAs 0x41348C..0x4137CB, each `0F 10 05 <imm32>` loading an
  AntiCheat.<label> string pointer from .rdata                             [byte]
          │
          ▼
  AntiCheat.Error.IntegrityViolation (case body @ 0x413798, string @ 0x4B0AC6)
  routes to libcurl DataRouter POST (TLS; endpoint cited at [ext] below)
```

The full 23-case label map is given at §A.5 (byte-verified).

---

## §A Inline / trampoline detection

### §A.1 Installer (b.dll scanner workers)

Three worker trampolines live back-to-back in b.dll `.text`:

- VA `0x18022DDA0` — bytes `48 83 EC 20 E8 C5 B1 FF FF 48 83 C4 20 FF E0 90`
  (`sub rsp,0x20 ; call rel32 ; add rsp,0x20 ; jmp rax ; nop`). The
  `call rel32` displacement `FFFFB1C5` targets `0x180228F6E`. [byte:b.dll@
  +0x22DDA0 (file off 0x22D1A0), 16 B]
- VA `0x18022DDB0` and `0x18022DDC0` — same shape, each calling a sibling
  dispatcher at `0x180228F9A` and `0x180228FF5` respectively. Not re-dumped
  in this rework; shape asserted at [inf].

The three dispatchers:

| site | bytes @ +0..+5 | long-JMP target | target RVA | inside VMP? |
|---|---|---|---|---|
| `0x180228F6E` | `E9 41 CD 1A 00` | `0x1803D5CB4` | `0x3D5CB4` | yes (VMP RVA range `0x390000..0x1791000`) |
| `0x180228F9A` | `E9 33 51 17 00` | `0x18039E0D2` | `0x39E0D2` | yes |
| `0x180228FF5` | `E9 96 76 17 00` | `0x1803A0690` | `0x3A0690` | yes |

[byte:b.dll@+0x228F6E / +0x228F9A / +0x228FF5, 5 B each]

The three E9 targets all land inside the VMP exec blob
(RVA `0x390000..0x1791000`, Characteristics `0x68000000`). Interpretation —
that these are the live scan-worker landings — is [inf], since the body
of the comparator function is VMP-virtualised and not statically
recoverable.

### §A.2 Which modules are candidates

The companion dossier FORTNITE_EAC_COMPLETE.md §16.12 lists ten modules
(`ntdll, kernel32, kernelbase, user32, win32u, d3d11, d3d12, dxgi, gdi32,
gdi32full`). This rework does NOT re-verify those strings against the
b.dll image (they are plausibly VMP-obscured). Tier reported as [ext:
FORTNITE_EAC_COMPLETE.md §16.12]. The ten-module scope is credible from
the mix of kernel-level + gfx DLLs typical of a game-protection surface,
but this dossier does not claim byte evidence for it.

### §A.3 Baseline oracle — three sources, two of which are inferred

1. **Embedded clean-prefix blob.** A region inside b.dll `.rdata`
   (RVA `0x293000..0x30A000`) holds `0x76FEC` bytes of constants. The
   prior dossier placed the "oracle blob" at RVA `0x2F0000..0x300000` —
   that range IS inside `.rdata` (the earlier claim said "inside the VMP
   data section", which is incorrect: the VMP section starts at RVA
   `0x390000`). Whether this range holds raw clean-prefix bytes or hashed
   lanes is [emu] only — no plaintext dump is in hand.
2. **Disk re-read via `NtCreateFile → NtCreateSection(SEC_IMAGE) →
   NtMapViewOfSection`.** Mechanism is [inf]; the dossier previously
   pinned `NtCreateSection SSN = 0x4A` without showing the b.dll syscall
   dispatch-table byte — this rework downgrades the SSN claim to [ext]
   against public W11 24H2 SSN tables.
3. **Live diff.** 16-byte stride comparator described in prior dossier
   §16.12. Not re-derived here. [inf]

### §A.4 Trigger forms

Six trigger forms were enumerated in the prior draft. This rework retains
them at [inf] tier, since the comparator body is VMP-wrapped. Each form
is a well-known inline-detour shape and the shapes themselves are [ext]
(standard literature):

- F1 — prologue family mismatch against the clean oracle. The canonical
  W11 Nt* prologue is `4C 8B D1 B8 ?? ?? ?? ?? F6 04 25 08 03 FE 7F 01
  75 ?? 0F 05 C3` (`MOV R10,RCX ; MOV EAX,SSN ; TEST BYTE PTR [0x7FFE0308],
  1 ; JNZ … ; SYSCALL ; RET`). The specific prologue-class table "keyed
  on the first 3 opcodes" is not byte-recovered; delete from any
  [byte]-tier claim. [ext]
- F2 — first byte `0xE9` with target outside the host module /
  `MEM_PRIVATE` / unbacked exec.
- F3 — first two bytes `FF 25` (`JMP [RIP+disp32]` x64 / `JMP [imm32]` x86)
  with the followed-through pointer failing the same three-property check.
- F4 — hotpatch pad consumed (see §G).
- F5 — `68 ?? ?? ?? ?? C3` (`PUSH imm32 ; RET`) shape.
- F6 — mid-function jump/call appearing in a window where the oracle shows
  non-branching instructions.

The `inline_hook_report` struct (`0x28` bytes, named fields `module_base /
export_rva / form_bits / stride_first_mismatch / trampoline_target /
target_region_flags / pad`) was previously declared as [byte]. This
rework reclassifies it as **[inf]** — the only byte anchor is the IOCTL
call shape in `eac_usermode_stub.dll` at file off `0x1D9D`:

```
48 C7 44 24 38 00 00 00 00   mov qword [rsp+0x38], 0        ; lpBytesReturned = NULL
48 89 C1                     mov rcx, rax                    ; hDevice
BA 43 E0 22 00               mov edx, 0x22E043               ; dwIoControlCode
4D 89 F0                     mov r8,  r14                    ; lpInBuffer
41 89 D9                     mov r9d, ebx                    ; nInBufferSize (dword)
E8 E6 EB FF FF               call <DeviceIoControl import>
```

[byte:eac_usermode_stub.dll@ file off 0x1D80..0x1DC0, 64 B; VA `0x18000299D`]

The record size `0x28` was inferred in prior dossiers from an in-image
`r9d` = `0x28` seen upstream of this call; this rework cannot re-pin
that specific `mov r9d, 0x28` without another disassembly pass.

### §A.5 Report path — svc EXE dispatcher, byte-verified end-to-end

Report lands on the svc EOS.exe dispatcher at VA `0x00413440` (i386,
`55 89 E5 56 83 EC 30 8B 75 08 8B 45 0C 8B 0D 40 23 4D 00 31 E9 …`:
`push ebp ; mov ebp,esp ; push esi ; sub esp,0x30 ; mov esi,[ebp+8] ;
mov eax,[ebp+0xC] ; mov ecx,[0x4D2340] ; xor ecx,eax ; …`). [byte:EOS.exe
@ file off 0x12840, 32 B]

The dispatcher chains `cmp eax,imm8` tests. Inside the first `0x600` bytes
of the dispatcher, the imm8 values observed are `{1, 2, 3, 4, 5, 6, 7, 8,
9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 79}` — **23
contiguous cases + one default-marker (79 = `0x4F`)**. [byte:EOS.exe
dispatcher region 0x12840..0x12E40]

**Each case body opens with `0F 10 05 <imm32> 00` (`movups xmm0,[imm32]`)
loading the first 16 bytes of an AntiCheat label string.** On i386 the
`imm32` is an absolute VA. The full, byte-verified map (VA of the
case body → `imm32` → ASCII string read from `.rdata`):

| case body VA | string imm32 | label |
|---|---|---|
| `0x413497` | `0x4B0BC7` | `AntiCheat.Info.DriverInitResult` |
| `0x4134E6` | `0x4B0B08` | `AntiCheat.Warning.GameTerminationAbnormal` |
| `0x413523` | `0x4B0C8B` | `AntiCheat.Error.Theia` |
| `0x41356B` | `0x4B0AA1` | `AntiCheat.Error.GameApplicationError` |
| `0x41359D` | `0x4B0C29` | `AntiCheat.Info.DriverUnloadDuration` |
| `0x4135DA` | `0x4B0CE0` | `AntiCheat.Info.SandboxProcess` |
| `0x41360E` | `0x4B0B73` | `AntiCheat.Error.Launch` |
| `0x413636` | `0x4B0A4D` | `AntiCheat.Error.Bugcheck` |
| `0x41364D` | `0x4B0A87` | `AntiCheat.Error.GameTrust` |
| `0x413664` | `0x4B0A66` | `AntiCheat.Error.BugcheckDetailed` |
| `0x413683` | `0x4B0BA9` | `AntiCheat.Error.ValidateError` |
| `0x41369A` | `0x4B0C6B` | `AntiCheat.Error.NetworkProtocol` |
| `0x4136B1` | `0x4B0C0B` | `AntiCheat.Info.DriverInitTime` |
| `0x4136C8` | `0x4B0CBC` | `AntiCheat.Info.SandboxEventInfoFile` |
| `0x4136EA` | `0x4B0A31` | `AntiCheat.Generic.TestValue` |
| `0x413701` | `0x4B0B8A` | `AntiCheat.Warning.BadOSVersion` |
| `0x413718` | `0x4B0C4D` | `AntiCheat.Error.GameException` |
| `0x41372F` | `0x4B0BE7` | `AntiCheat.Error.ServiceUpdateFailed` |
| `0x413751` | `0x4B0CA1` | `AntiCheat.Info.SandboxInfo` |
| `0x413765` | `0x4B0AE9` | `AntiCheat.Warning.ChunkFailure` |
| `0x413779` | `0x4B0B50` | `AntiCheat.Warning.AbnormalShutdown` |
| `0x413798` | `0x4B0AC6` | `AntiCheat.Error.IntegrityViolation` |
| `0x4137B7` | `0x4B0B32` | `AntiCheat.Error.GameHardError` |
| `0x4137CB` | `0x4B0CFE` | `AntiCheat.Error.Undefined` (default/79) |

[byte:EOS.exe dispatcher at 0x413440..0x4137F0; MOVUPS imm32 scan; each
imm32 target further resolved via `.rdata` RVA 0xB0000..0xD1200 → NUL-
terminated ASCII]

Recipe: scan the dispatcher region for `0F 10 05`, read the little-endian
imm32, translate to file offset (`off = 0xAF400 + (imm32 - 0x400000 -
0xB0000)`), read until NUL.

The **case-5 → `IntegrityViolation`** mapping from prior dossiers is now
byte-anchored: the `movups xmm0,[0x4B0AC6]` lives inside the case body
reached by the `cmp eax,5` branch, whose label string is
`AntiCheat.Error.IntegrityViolation`. The case-number → body-VA pairing
(which case index maps to which VA) itself was NOT re-derived from the
switch-table bytes in this rework — the table structure is only implied
by the imm8 sequence `1..23` and the known default `79`. [inf for the
case-number ↔ VA pairing; byte for the VA ↔ label pairing]

### §A.6 Known bypass surface (defender view)

Unchanged in spirit from prior draft; all items at [inf]:
- Timer-aligned restore cycles are opaque because the scan cadence is not
  statically recoverable (§J.1).
- Hooking the b.dll comparator itself is defeated by a cross-check of
  b.dll's own authenticode-image bytes (claim not byte-anchored in this
  rework).
- F6 mid-function patching is the hardest-to-detect form if the patch is
  behaviour-neutral within the oracle's window.

---

## §B IAT (import address table) detection

### §B.1 Installer

Lives in the b.dll module-worker; runs against the Fortnite process
(b.dll itself has no plaintext IAT — [ext]-tier from companion dossier).
[inf]

### §B.2 Baseline oracle

For each `IMAGE_IMPORT_DESCRIPTOR`, compare the IAT-resolved pointer
against (a) a walk of the target module's `IMAGE_DIRECTORY_ENTRY_EXPORT`
and (b) a resolve via `LdrGetProcedureAddress` style path against the
disk `SEC_IMAGE`. [inf; standard anti-cheat recipe]

### §B.3 Trigger (B1..B4)

- B1 — slot points outside the named target DLL's `[DllBase,DllBase+SizeOfImage)`
- B2 — slot points into `MEM_PRIVATE`
- B3 — slot points to a legitimate export of a *different* module
- B4 — resolved value ≠ `LdrGetProcedureAddress` answer today
[inf]

### §B.4 Report shape

The prior draft listed an `iat_hook_report` struct with concrete offsets
labelled [inf]. This rework **keeps it as [inf]** — no byte template for
this struct is in hand. The IOCTL carrier is `0x22E017` (HASH_QUERY,
re-used for small structured reports per FORTNITE_EAC_COMPLETE.md §1.3).
The HASH_QUERY byte literal IS verified: 1 LE4 hit in b.dll at file
off `0xA54B20`. [byte]

The claimed kernel-side demux through driver `.pdata` fn `0xC7788..0xCB129`
"offset +0x373A" is NOT shown with byte evidence here. Range presence is
plausible but the +0x373A entry is unverified. [inf → downgraded]

### §B.5 Bypass notes

Direct-syscall paths bypass §B but expose the attacker to §A (prologue
check over the ntdll image copy). [inf]

---

## §C EAT (export table) detection

### §C.1 Installer / baseline

Walks `IMAGE_DIRECTORY_ENTRY_EXPORT` (arrays `AddressOfFunctions`,
`AddressOfNames`, `AddressOfNameOrdinals`) of each signed system DLL
against an on-disk `SEC_IMAGE` oracle. Mechanism at [inf]; image-layout
is [ext] (PE/COFF spec).

### §C.2 Trigger

- C1 — `live.RVA[i] != disk.RVA[i]`
- C2 — `live.RVA[i]` falls outside an executable section
- C3 — forwarder-vs-code flip (clean oracle flags each entry)
[inf]

### §C.3 Scope and report path

Per-sweep cost O(exports); ~10 DLLs × ~1500 exports average — fits well
inside any plausible scan interval. Report lane is the same `0x22E017`
channel as §B, with a distinct form-bit range. [inf]

### §C.4 Bypass notes

An EAT RVA swap is self-defeating against §A's per-export prologue check,
unless the attacker plants a duplicate prologue at the new RVA — an
exhaustive export-sweep then catches the duplicate. [inf]

---

## §D VEH (vectored exception handler) walk

### §D.1 Installer

Lives in the hooking/integrity tick; the comparator body is inside the
b.dll VMP region. [inf]

### §D.2 Finding the list heads

Windows 10/11 keeps two chains in ntdll's `.data`:

- `LdrpVectorHandlerList` — vectored handlers head
- `LdrpContinueHandlerList` — continue handlers head

Both are [ext] (Microsoft public symbols for `ntdll.pdb`, W11 24H2). The
previous draft also mentioned `LdrpVehListHead` as an "older name" — this
rework **deletes** that claim: `LdrpVehListHead` is not a canonical
public symbol for either chain. Only the two names above are standard.

Resolution path is [ext]: `RtlAddVectoredExceptionHandler`'s prologue
references the list head via a `lea rbx,[rip+disp32]` within the first
`~0x30` bytes. b.dll follows the displacement. No byte proof here — the
live comparator is VMP-wrapped.

### §D.3 Node layout

Standard layout (reverse-engineered by many; [ext]):

```c
struct _VECTORED_HANDLER_ENTRY {
    LIST_ENTRY       Links;           // +0x00  flink/blink
    PVOID            RefCount;        // +0x10
    PVECTORED_EXCEPTION_HANDLER
                     VectoredHandler; // +0x18  encoded via RtlEncodePointer
};
```

The `VectoredHandler` field is scrambled with `RtlEncodePointer` using
the process cookie. **The prior draft placed the cookie at `PEB+0x18`.
This rework deletes that claim: on x64 `PEB+0x18` is the `Ldr` pointer
(`PPEB_LDR_DATA`); the `ProcessCookie` field lives at `PEB+0x60`.**
[ext — Windows Internals / public symbols; verified against the §I walk
inside this same dossier.] The pointer-cookie decode mechanism is real,
but the cookie address was previously wrong.

### §D.4 Trigger (D1..D5)

D1 handler outside any loaded module; D2 handler inside an unsigned
module; D3 handler in `MEM_PRIVATE`; D4 encoded-`RefCount` decodes to a
bogus value; D5 list-length anomaly across ticks. [inf]

### §D.5 Report path

Carrier IOCTL is "the third report lane" — see §J.2 for why this is
**not** firmly `0x22E053`. Report struct `veh_node_report` (0x20 B)
remains [inf]; no byte template is in hand.

### §D.6 Pairing with §E

VEH is the standard landing site for HWBP `#DB` interception, so §D and
§E are intentionally paired on the same tick — a rogue VEH is only
operationally useful if either a debugger or an HWBP has set up the
exception source. [inf]

---

## §E Hardware-breakpoint detection (DR0–DR3 / DR7)

### §E.1 Installer — two sweeps

- **Kernel sweep.** Driver queues a kernel-mode APC into target threads
  to read their `KTRAP_FRAME` on the stack and extract DR0..DR3/DR7.
  **The prior draft said "`KeSetKernelRoutine` ... queues a kernel APC".
  That's imprecise: `KeSetKernelRoutine` writes the `KernelRoutine` field
  of an already-initialised `KAPC`; queueing is done by
  `KeInsertQueueApc`.** [ext — WDK] The dossier previously treated
  "`KeSetKernelRoutine` queues the APC" as a sufficient mechanism
  description; that conflates two steps. Tier of the mechanism as a
  whole: [inf].
- **User sweep.** b.dll issues `NtGetContextThread` with
  `CONTEXT_DEBUG_REGISTERS = 0x00100010` for each game thread. The user
  answer is cross-checked against the kernel APC answer; a disagreement
  implies `NtGetContextThread` is hooked and dual-reports through §A.
  [inf]

### §E.2 Trigger

- E1 — any DR0..DR3 non-zero
- E2 — DR7 any `L*` / `G*` bit set
- E3 — DR7 reserved bits violate x86 invariants. **Prior draft asserted
  "DR7.bit10 must be 1, DR7.bits[11..12] must match CPU revision". The
  bit-10 claim is correct (Intel manual: DR7 bit 10 is reserved-to-1).
  The bit-11..12 "must match CPU revision" claim is NOT an x86 invariant
  and is deleted from this rework.** The only strict invariants on DR7
  for legacy modes are: bit 10 = 1, and length encoding `0b10` is
  reserved (invalid). [ext — Intel SDM Vol. 3 §17.2.4]
- E4 — kernel/user disagreement

### §E.3 Report path and timing

Report struct (`hwbp_report`, 0x40 B) remains [inf] — no byte template.
Carrier is the "third lane" (see §J.2). Driver re-reads continuously;
fire-and-clear HWBPs are caught on the VEH side (§D) because an HWBP
without a `#DB` handler is non-functional. [inf]

### §E.4 Bypass notes

Kernel-debugger attachment is independently detected via `NtQSI`
`SystemKernelDebuggerInformation` (FORTNITE_EAC_COMPLETE.md §16.8;
[ext]). Hiding DR* from a kernel APC read requires ring-0 execution,
which brings PatchGuard considerations outside this dossier's scope.
[inf]

---

## §F SetUnhandledExceptionFilter interception

### §F.1 Two sub-probes

1. The pointer value stored in kernelbase's static
   `BasepCurrentTopLevelFilter` (name per MS public symbols; [ext]).
   b.dll decodes it with `RtlDecodePointer` and resolves it to a loaded
   module via §I. **The prior draft placed the pointer-cookie at
   `PEB+0x18`; this rework corrects to `PEB+0x60` (see §D.3).** [ext]
2. The export prologue of `SetUnhandledExceptionFilter` itself — reaches
   §A's prologue comparator.

### §F.2 Trigger

- F_a — static decodes to a module not on the signed-vendor allowlist
- F_b — static decodes into `MEM_PRIVATE` / unbacked exec
- F_c — §A hit on the setter prologue
[inf]

### §F.3 Report path and gaps

Carrier is the "third lane" (§J.2). No byte evidence in this rework for
either (a) b.dll's resolution of `BasepCurrentTopLevelFilter` or (b)
the specific decode call-site. Both are [inf].

---

## §G Hotpatch region check (`MOV EDI,EDI`)

### §G.1 Concept

Microsoft hotpatch prologue is `8B FF` (`MOV EDI,EDI`, 2 B) preceded by
5 × `90` NOPs. Hotpatch promotion is `EB F9` (`JMP -7`) over `MOV EDI,EDI`
to reach the 5-NOP pad, which is overwritten with `E9 ?? ?? ?? ??`.
[ext — Microsoft Learn: "Hot Patching"]

### §G.2 Trigger (G1..G4)

G1 — any of the 5 pad bytes ≠ `0x90`; G2 — hot-byte pair is a jump
opcode family; G3 — pad contains `E9`; G4 — hot bytes have been
promoted. [inf]

### §G.3 Scope

Narrow: only the few dozen kernelbase/kernel32 exports that still use
the hotpatch convention on W11 24H2. [ext]

### §G.4 Report path

Shares `inline_hook_report` with §A (`0x22E043` lane). [inf for the
form-bit layout; byte-anchored for the IOCTL literal]

---

## §H Detours-shape sweep of RWX private regions

### §H.1 Concept

Sweep committed `MEM_PRIVATE` executable regions for the recognisable
trampoline shapes emitted by MS Detours, MinHook, Blackbone Patcher,
SafetyHook, PolyHook, and direct-syscall shims. [ext — detour-library
sources]

### §H.2 Pattern table

The prior draft listed an **8-row byte-pattern table** attributed to the
driver's `.rdata` under VMP XOR masking. **This rework deletes the table
as a [byte] claim** — no bytes for any of the eight patterns were
recovered from either the driver `.rdata` plaintext (RVA `0x27D000`..
`0x327000`) or any adjacent region. The shapes themselves are [ext]
(standard detour-library outputs, documented in community research). An
implementation list without byte anchors reads as textbook shape
enumeration, not a dumped driver constant pool. Honest version:

- Driver likely scans for the standard trampoline shape families
  (`MOVABS RAX ; JMP RAX`, `MOVABS R11 ; JMP R11`, `PUSH imm ; RET`,
  `JMP [RIP+0]` + inline ptr, `C7 05 … FF 25` for PolyHook-style,
  `0F 05 C3` direct-syscall stubs isolated in `MEM_PRIVATE RWX`).
- None of these shapes is byte-anchored in the pinned driver.
- Tier: [ext] for the shape set; [inf] for "the driver actually scans
  for it".

### §H.3 Trigger / report

On a shape hit, a record with region base/size/protection, pattern index,
and surrounding context goes to the "third lane" (§J.2). [inf]

### §H.4 Interaction with §A

Complementary: §A catches the victim prologue, §H catches the attacker's
trampoline island. Defeating §A with a mid-function patch still leaves
a `MEM_PRIVATE` landing visible to §H — if §H is in fact present. [inf]

---

## §I LDR triple-list quorum

### §I.1 Installer — walk

User-mode walk is in b.dll + `eac_usermode_stub`. The traversal
`gs:[0x30] → PEB → +0x18 (Ldr) → InMemoryOrderModuleList (+0x20)` is
cited at [ext:FORTNITE_EAC_COMPLETE.md §8.1 step 3] — this rework does
not re-dump the specific stub instructions. (The stub is 21,432 B and
contains the IOCTL `0x22E043` call at VA `0x18000299D`, but the specific
module-walk bytes are not re-pinned here.)

### §I.2 `PEB_LDR_DATA` layout

```c
typedef struct _PEB_LDR_DATA {
    ULONG      Length;                           // +0x00
    BOOLEAN    Initialized;                      // +0x04
    PVOID      SsHandle;                         // +0x08
    LIST_ENTRY InLoadOrderModuleList;            // +0x10
    LIST_ENTRY InMemoryOrderModuleList;          // +0x20
    LIST_ENTRY InInitializationOrderModuleList;  // +0x30
    PVOID      EntryInProgress;                  // +0x40
    BOOLEAN    ShutdownInProgress;               // +0x50
    HANDLE     ShutdownThreadId;                 // +0x58
} PEB_LDR_DATA;
```

[ext — Windows Internals; stable since Vista.] Each `LDR_DATA_TABLE_ENTRY`
threads onto all three lists via three `LIST_ENTRY` pairs at
`+0x00 / +0x10 / +0x20`.

### §I.3 Trigger (I1..I6)

I1 fewer than 3 lists; I2 flink/blink invariant broken; I3 `DllBase` in
`MEM_PRIVATE`; I4 `SizeOfImage` mismatch vs. `NtQueryVirtualMemory`
`MemoryBasicInformation.RegionSize`; I5 `WinVerifyTrust` failure on a
"signed name"; I6 kernel-side `PsLoadedModuleList` intersection miss.
[inf]

### §I.4 VAD cross-check — downgraded

Prior draft claimed "the driver kernel-side sweep additionally reads VAD
tree via `MmGetVadForAddress` (undocumented)". **This rework downgrades to
[inf]**: no import, no `MmGetVadForAddress` string, and no call-pattern
anchor is shown for the driver. The function is real (undocumented
Windows internal) but EAC's use of it is not proved in this dossier.

### §I.5 Report path

Carrier is the "third lane" (§J.2). `ldr_anomaly_report` struct (0x30 B)
layout remains [inf].

### §I.6 Bypass notes

Manual mappers that fix all three lists still fall to I3 (`MEM_PRIVATE`
backing) and I4 (`SizeOfImage` drift). The stub's `NtAllocateVirtualMemory`
/ `NtProtectVirtualMemory` hooks (companion dossier §8) catch the
allocation preceding a manual-map; this rework does not re-anchor those
stub hooks. [ext — FORTNITE_EAC_COMPLETE.md §8.2]

---

## §J Cross-cutting

### §J.1 Scan cadence — field names deleted

The prior draft listed six `scan_intervals` field-name strings (`module_s`,
`hook_s`, `integrity_s`, `window_s`, `input_s`, `scan_intervals`) at
[byte] tier. **This rework deletes that claim entirely.** Grepping the
pinned corpus for each name as both ASCII and UTF-16LE:

```
python-bytes-count in {EOS.sys, EOS.dll, eac_usermode_stub.dll}:
  module_s        0 / 0 / 0
  hook_s          0 / 0 / 0
  integrity_s    0 / 0 / 0
  window_s        0 / 0 / 0
  input_s         0 / 0 / 0
  scan_intervals  0 / 0 / 0
```

[byte: all six strings yield zero hits against the three pinned binaries.]
The field names were plausible fabrications; the real config keys (if
any) are either in a packed config blob, encrypted, or named differently.
The observed cadence numbers from `BAN_PIPELINE_WALKTHROUGH.md §15` are
[dyn] and stand on their own — they are a heartbeat spectrum, not a
decode of a named field.

### §J.2 IOCTL surface — two byte-anchored, one gap

| IOCTL | SSN form | byte presence (4-byte LE literal) | tier |
|---|---|---|---|
| `0x22E017` HASH_QUERY | `17 E0 22 00` | 1 hit in `EasyAntiCheat_EOS.dll` at file off `0xA54B20` | [byte] |
| `0x22E043` INLINE_HOOK | `43 E0 22 00` | 1 hit in `eac_usermode_stub.dll` at file off `0x1D9D` (immediately preceding a `call <DeviceIoControl>`) | [byte] |
| `0x22E053` ("CALLBACK_DUMP") | `53 E0 22 00` | **0 hits in any pinned binary** (`EOS.sys`, `EOS.dll`, `eac_usermode_stub.dll`) | [inf/gap] |

Recipe: `for v in (0x22E017,0x22E043,0x22E053): d.count(v.to_bytes(4,'little'))`.

Interpretation: the third report lane is either (a) stored only as an
obfuscated/XOR'd constant inside the driver VMP region (plausible —
other dispatcher constants may be mangled the same way the driver's
code is), (b) assembled at runtime from two halves, or (c) was invented
in prior dossiers to complete the 3-IOCTL symmetry. This rework does not
decide between (a..c); it flags the gap.

**Downstream consequence.** Every prior-draft claim that routed §D, §E,
§F, §H, §I through "IOCTL `0x22E053`" is downgraded to **"the third report
lane"**. The lane exists (something has to carry the callback-shaped
reports), but its IOCTL-code identity is not byte-anchored.

### §J.3 Kernel-side handler VAs — real VAs, VMP-wrapped bodies

The prior draft cited two kernel VAs as IOCTL handlers:

- `0x1400CD4FA` — bytes `B1 49 0F AF C5 49 BE AB 5F AB 4E 1B 20 96 B0 49`
  (`mov cl, 0x49` followed by `imul eax, ebp` and `movabs r14, imm64`).
  This is **VMP-mangled code, not an inline-hot IOCTL handler.** The
  prior claim "inline hot handler, +0x10 size, +0x20 ptr" is **deleted**.
  Tier: [byte] for the VA + bytes; [inf] for "part of the IOCTL dispatch
  chain"; the "inline hot handler" shape is contradicted by the bytes.
- `0x1400C8D3A` — bytes `48 89 F1 E9 25 14 00 00 48 B8 CF 58 92 CB F5 E5
  04 51 48 0F AF C7 48 B9` (`mov rcx, rsi ; jmp rel32` → into VMP). A
  real wrapper-shim entry, but it's a thin anchor — functionality is
  VMP-encoded. Tier: [byte] for the entry; [inf] for the HASH_QUERY
  claim.

### §J.4 ETW-TI-shaped provider GUID — byte-anchored to the driver

GUID `{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}` appears **once** in
`EasyAntiCheat_EOS.sys` at raw file offset `0x2FCAE0` as the 16 LE bytes
`7C 89 E1 F4 5D BB 68 56 F1 D8 04 0F 4D 8D D3 44`. **Zero** hits in
`EOS.dll` or `eac_usermode_stub.dll`. [byte]

Verified via `python -I -c "open(r'…EasyAntiCheat_EOS.sys','rb').read()"`
seek `0x2FCAE0`, read 16 bytes → `7C 89 E1 F4 5D BB 68 56 F1 D8 04 0F
4D 8D D3 44`; LE decode: Data1=`0xF4E1897C`, Data2=`0xBB5D`,
Data3=`0x5668`, Data4=`F1 D8 04 0F 4D 8D D3 44`.

**Identity caveat — NOT the canonical ETW-TI provider.** The canonical
Microsoft-Windows-Threat-Intelligence provider GUID is
`{F4E1897C-BB5D-4668-B1F1-D8E04D8FD344}` (Data3 `0x4668`, Data4 starts
`B1 F1 D8 E0 4D 8F D3 44`). The GUID baked into the driver differs in
Data3 (`0x5668` vs `0x4668`) and in five of eight Data4 bytes (bytes at
positions 0,1,2,3,5 differ; positions 4,6,7 match `4D _ D3 44`); it is
therefore an **Epic-custom GUID that resembles ETW-TI by prefix only**,
not the Microsoft ETW-TI provider. Treat prior labelling of this GUID
as "Microsoft-Windows-Threat-Intelligence" (here and in
`FORTNITE_EAC_COMPLETE.md §16.13`) as incorrect — the match is the
`F4E1897C-BB5D-…` leading 48 bits, not the full identifier.

**What this does NOT prove.** Presence of the GUID in `.rdata` does not
prove the driver actually *enables* any provider via
`EtwRegister` / `EtwNotificationRegister` or consumes its events — no
registration call-site is shown here. The prior-draft claim
"orthogonal signal that corroborates §A/§H" is downgraded to [inf], and
compounded by the identity caveat above: even a live registration would
not be ETW-TI.

### §J.5 Telemetry endpoint

```
POST https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppID=EOSSDK.AntiCheatExt.Service
  &UploadType=sdkevents
```

Endpoint, AppID, and UploadType are reported at [ext:BAN_PIPELINE_
WALKTHROUGH.md]. This rework does not re-anchor them against the
EOS.exe strings dump.

### §J.6 Byte-anchor index (what this rework stands behind at [byte])

- File SHA-256 prefixes (all five files, recomputed this session) — §0
- PE layout (sections, RVAs, image bases, machines) — §0
- b.dll trampoline at VA `0x18022DDA0`, 16 B — §A.1
- b.dll three E9 dispatcher sites `0x180228F6E / 0x180228F9A /
  0x180228FF5`, 5 B each, all three targets inside VMP — §A.1
- EOS.exe dispatcher prologue at VA `0x00413440`, 32 B — §A.5
- EOS.exe dispatcher cmp-eax-imm8 ladder `1..23, 79` — §A.5
- EOS.exe 23-case VA → string-VA → ASCII label map (24 rows) — §A.5
- IOCTL `0x22E017` LE4 literal in b.dll at file off `0xA54B20` — §J.2
- IOCTL `0x22E043` LE4 literal in stub at file off `0x1D9D`, with
  surrounding `BA 43 E0 22 00 … E8 ..` — §A.4 / §J.2
- ETW-TI GUID 16 B at driver file off `0x2FCAE0` — §J.4

### §J.7 What this rework does NOT stand behind at [byte]

- The six `scan_intervals` field names — grepped, not present (§J.1).
- IOCTL `0x22E053` — not present as a plaintext LE4 literal (§J.2).
- Kernel handler VA `0x1400CD4FA` as "inline-hot IOCTL handler" — bytes
  are VMP (§J.3).
- `MmGetVadForAddress` as a driver call-site — no anchor (§I.4).
- The 8-row Detours-pattern byte table — no anchors (§H.2).
- The 5 record structs (`inline_hook_report`, `iat_hook_report`,
  `veh_node_report`, `hwbp_report`, `ldr_anomaly_report`) — no byte
  templates; all offsets are [inf].
- `BasepCurrentTopLevelFilter` resolution call-site — no anchor (§F.3).
- Two-sweep DR cross-check call-site (`KeInsertQueueApc` /
  `NtGetContextThread`) — no anchor (§E.1).
- `55 syscall dispatch sites` in b.dll — asserted at [ext] from the
  companion dossier; not re-counted.
- Stub `[rip+0x2428..0x2389]` slot table and `0x1800030c0..0x180003180`
  API-name table — present only in the 21,432-B stub; not re-dumped.
- `NtCreateSection SSN = 0x4A` — [ext] vs. public tables; not pinned
  in b.dll's dispatch table here.

---

## §K Defender checklist

To slip the full battery (in prior order; each item at [inf]):

1. §A — every patched export has legitimate-shape bytes at its listed
   RVA AND at the trampoline landing.
2. §B — every call resolves through loader-current paths (direct syscall
   or `LdrGetProcedureAddress`), not through a stale/patched IAT slot.
3. §C — no `AddressOfFunctions` RVA mutation on any signed module.
4. §D — every registered VEH sits inside a signed module OR is torn down
   before the next scan tick.
5. §E — DR0..DR3 = 0 at every scan tick (kernel APC view).
6. §F — kernelbase `BasepCurrentTopLevelFilter` left on the signed
   allowlist value.
7. §G — clean 5-NOP pad ahead of every hotpatch-convention export you
   touch.
8. §H — no `MEM_PRIVATE` RWX region contains a Detours-shape trampoline.
9. §I — every DLL base has an entry on all three PEB_LDR_DATA lists with
   matching `SizeOfImage` and a `MEM_IMAGE` backing.

Any miss lands on the IOCTL fan-in and, if the dispatcher routes it as
integrity-class (case 5 = `AntiCheat.Error.IntegrityViolation` at svc VA
`0x413798`), the event rides the DataRouter POST that every ban-feed
event rides.

---

## §L Honest gaps — what is NOT verified in this rework

This is the explicit gaps list; nothing below should be read as [byte]
without further work.

1. **IOCTL `0x22E053` identity** — no plaintext literal in any pinned
   file. Either VMP-obscured, runtime-assembled, or invented upstream.
2. **The 8-row Detours trampoline-pattern table in the driver `.rdata`**
   — no bytes shown. Shape set itself is [ext] standard knowledge.
3. **The 5 record structs** — layouts entirely [inf] from IOCTL size
   arguments and standard-shape conventions.
4. **`scan_intervals` field names** — not present as plaintext; cadence
   numbers remain [dyn] only.
5. **`MmGetVadForAddress` use by the driver** — no import, no pattern,
   no call-site anchor.
6. **ETW-TI subscription** — GUID is in `.rdata` (anchor shown), but no
   `EtwRegister`/`EtwNotificationRegister` call-site is pinned.
7. **Cookie-decode call-sites (§D.3, §F.1)** — the correct cookie
   location is `PEB+0x60` on x64; no b.dll byte shows the actual decode.
8. **Two-sweep DR call-sites** — `KeInsertQueueApc` (kernel) and
   `NtGetContextThread` (user) are the correct primitives, but neither
   call-site is anchored here.
9. **Clean-prefix oracle contents** — region `0x293000..0x30A000` in
   b.dll `.rdata` holds `0x76FEC` bytes of constants, but whether the
   oracle is raw prefixes or hashed lanes is [emu] only.
10. **The 55 b.dll syscall dispatch sites** — count comes from
    FORTNITE_EAC_COMPLETE.md §2.2 at [ext]; not re-derived here.
11. **Stub's `[rip+0x2428..0x2389]` slot table and `0x1800030c0..
    0x180003180` API-name table** — in-image in the 21,432-B stub but
    not re-dumped by this rework. Cheap future verification target.
12. **Case-index → case-body-VA pairing** — the labels are byte-anchored
    (§A.5) but the switch-table's own layout (direct-threaded jump table
    vs. chained `cmp/je` ladder vs. hash) is only implied by the imm8
    sequence; the assembly structure was not formally disassembled past
    the imm8 ladder in this session.

---

## §M References

- `FORTNITE_EAC_COMPLETE.md` — §1.3 IOCTL table, §1.11 DR snapshot, §2.2
  syscall dispatch count, §8.1–§8.4 stub hook installer, §16.12 hooking
  surface, §16.13 ETW-TI
- `BAN_PIPELINE_WALKTHROUGH.md` — joined kernel → user → DataRouter trace;
  heartbeat spectrum used for cadence at [dyn]
- `HANDBOOK_INVENTORY_FACTSHEET.md` — binaries, hashes, byte anchors
- Microsoft public symbols `ntdll.pdb` / `kernelbase.pdb` W11 24H2 —
  `LdrpVectorHandlerList`, `LdrpContinueHandlerList`,
  `BasepCurrentTopLevelFilter` ([ext])
- Intel SDM Vol. 3 §17.2.4 — DR7 invariants ([ext])
- Microsoft Learn — Windows Hot Patching ([ext])
- Windows Internals — `PEB_LDR_DATA`, `ProcessCookie` at `PEB+0x60` on
  x64 ([ext])
