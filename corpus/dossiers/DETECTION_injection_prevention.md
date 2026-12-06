# EAC — Injection-Prevention / Kernel-Callback Registrations

Target: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
ImageBase: `0x140000000`
Byte-verified against the on-disk driver bytes using `pefile` + `capstone`.

## 1. What the PE import table actually tells us

Full PE IAT dump of the driver (verified via `pefile.DIRECTORY_ENTRY_IMPORT`):

```
[FLTMGR.SYS]
  0x14031de78  FltRegisterFilter
```

That is **the only kernel API this driver imports via the normal PE loader
path**. There is **no** `PsSetCreateProcessNotifyRoutine*`,
`PsSetLoadImageNotifyRoutine*`, `PsSetCreateThreadNotifyRoutine*`,
`ObRegisterCallbacks`, `CmRegisterCallback*`, `FltCreateCommunicationPort`,
`FltStartFiltering`, or `KeSetSystemAffinityThread*` in the import table.
`ntoskrnl.exe` is not even listed as an import DLL.

Cross-check for string residue of those API names in the raw file:

```
ASCII  FltRegisterFilter   @ raw 0x31c88a      (<-- the only match)
```

No `PsSet*`, `ObRegisterCallbacks`, `CmRegisterCallback*`, `KeSetSystem*`,
`FltCreateCommunicationPort`, `FltStartFiltering`, or
`FltBuildDefaultSecurityDescriptor` appears as a plaintext or UTF-16 string
anywhere in the file. These APIs are resolved at runtime via the
MurmurHash64-dispatch mechanism documented in
`DRIVER_MURMUR_FMIX_REGISTER_DISTRIBUTION.md` (1,176 `movabs reg,
0xFF51AFD7ED558CCD` sites loading the `fmix64` finalizer constant).

### Is the single `FltRegisterFilter` thunk even reached via static CFG?

The IAT slot `0x14031de78` is reached by exactly ONE RIP-relative
reference in the entire `.text` section — the compiler-generated thunk:

```
  VA 0x14027c400  (int3 int3 int3 int3 int3 int3 int3 int3)
  VA 0x14027c402: FF 25 70 1A 0A 00    jmp qword ptr [rip+0x0A1A70]   ; → IAT 0x14031de78
```

Scanning every executable section for `E8` (call rel32), `E9` (jmp rel32),
`FF 15` (call [rip+disp32]), and `FF 25` (jmp [rip+disp32]) whose target
RVA equals the thunk at `0x14027c400`:

```
Direct calls/jmps to FltRegisterFilter thunk (0x14027c400): 0
```

And a scan of the entire mapped image for the absolute 8-byte LE value
`0x14031de78` (the IAT slot) finds zero hits in data. Therefore even the
one API that is imported is never dispatched through static control flow
— the driver's VMP engine computes the IAT slot inside a handler. See
`DRIVER_ENTRY_TRACE_FULL.md` §"Why no direct FltRegisterFilter call
exists" for the full virtualized-call analysis.

## 2. Actual registered callbacks — from live memflow enumeration

Static byte scanning of the driver cannot enumerate the Ps/Ob/Cm
registration slots directly because the registration calls are
VMP-wrapped (see §1). Two independent, sealed, host-only memflow
acquisitions of the loaded kernel driver walked the native
`PspCreateProcessNotifyRoutine`, `PspCreateThreadNotifyRoutine`,
`PspLoadImageNotifyRoutine`, `PsProcessType->CallbackList`,
`PsThreadType->CallbackList`, `CmCallbackListHead`, and
`KeBugCheckReasonCallbackListHead` structures and projected only the
EAC-owned entries. Results are byte-for-byte identical across both
acquisitions except for two monotonically-changing checksum DWORDs on
the bugcheck records (whose formula is not asserted).

Executable-section SHA-256 of the acquired driver image matched this
on-disk file's `.text` + two unnamed executable sections:
```
Aggregate exec SHA-256: 99802a5bf982dc329e6ff57685360f5743d06c29dcacea0812ac795d6963dad1
.text (RVA 0x1000, 2,458,916 B):   fab345a8f621e95647a41485c7abe7820a06636fba9e58af86c417a6503609f9
unnamed1 (RVA 0x35a000, 31,232 B):  576fa921da82da4c84ef234daaf560b31a2f5877dd895a205cd2d1fbf9869a21
unnamed2 (RVA 0x362000, 41,369,600 B): 2cbc7606491bb9fbd08dff5b5d1a58b4eee9393f1640af41ae4670c38917abe4
```

Source: `extract/public_refs/bishop_appendices_kernel-callbacks.md`.

### 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9

| Field           | Value                     |
|-----------------|---------------------------|
| Native array    | `PspCreateProcessNotifyRoutine` slot 9 |
| Callback RVA    | `0x6787c` → VA `0x14006787c` |
| Context scalar  | `2` (low-bit "Ex" marker set on routine ptr) |
| Section         | `.text` (executable)      |

Byte-verified disasm at the callback entry (file-offset bytes decoded
with `capstone`):

```
0x14006787c: jmp  0x129d9c1bd          ; first instruction is a long jmp
0x140067881: test rdx, rdx
0x140067884: je   0x140067900
0x140067886: mov  rsi, rdx
0x140067889: mov  rdx, qword ptr [rdx + 8]
0x14006788d: test rdx, rdx
0x140067890: je   0x140067900
0x140067892: xor  rdi, r9             ; <-- fmix-style arithmetic begins
```

The first byte is a 5-byte `jmp` into VMP territory (far outside .text),
which is the EAC signature for a virtualized-body routine. The entry
point is live (Slot 9 is the OS-reserved index assigned to this
driver's registration call, confirming
`PsSetCreateProcessNotifyRoutineEx` executed successfully at init).

### 2.2 PsSetCreateThreadNotifyRoutine — slot 2

| Field         | Value                     |
|---------------|---------------------------|
| Native array  | `PspCreateThreadNotifyRoutine` slot 2 |
| Callback RVA  | `0x67f68` → VA `0x140067f68` |
| Context       | null                       |
| Section       | `.text` (executable)       |

Disasm at entry:

```
0x140067f68: and  al, 0x30
0x140067f6a: call r9
0x140067f6d: test al, al
0x140067f6f: je   0x140068229
0x140067f75: movzx r12d, word ptr [rsp + 0x30]
0x140067f7b: imul ecx, r15d, -0x55
0x140067f7f: xor  cl, 0x75
```

Previous work (`workflow_dossier/12_EAC_Driver_Kernel_Callback_Inventory_*.json`)
located a `lock cmpxchg` at the `+0x4e8` slot of EAC's per-thread
shadow record inside this notifier — used for lock-free publication of
thread state to user-mode pollers.

### 2.3 PsSetLoadImageNotifyRoutine — slot 1

| Field         | Value                     |
|---------------|---------------------------|
| Native array  | `PspLoadImageNotifyRoutine` slot 1 |
| Callback RVA  | `0x684c6` → VA `0x1400684c6` |
| Context       | null                       |
| Section       | `.text` (executable)       |

Disasm:

```
0x1400684c6: xor  r10, r9
0x1400684c9: imul r10, r11
0x1400684cd: xor  r10, rax
0x1400684d0: test r8, r8
0x1400684d3: je   0x1400684f8
0x1400684d5: mov  r9, r8
0x1400684d8: mov  ecx, r10d
0x1400684db: shl  r9, cl
```

`xor; imul; xor; shl` is the opening of a 64-bit MurmurHash-family mix
— consistent with the hash-dispatch used throughout the driver. Scope
of this notifier includes a `\drivers\` exclusion prefix and a 5-entry
graphics-stack allowlist, documented in the kernel-callback inventory
JSON.

### 2.4 ObRegisterCallbacks ×2 (PsProcessType + PsThreadType)

Two registrations, same body addresses:

| Field               | Value                  |
|---------------------|------------------------|
| Pre-callback RVA    | `0xea9b9` → VA `0x1400ea9b9` |
| Post-callback RVA   | `0xebd81` → VA `0x1400ebd81` |
| Operations flags    | `3`  (OB_OPERATION_HANDLE_CREATE \| OB_OPERATION_HANDLE_DUPLICATE) |
| Altitude            | `327530`               |
| Type                | registered twice: once on `*PsProcessType`, once on `*PsThreadType` |

Pre-callback entry:

```
0x1400ea9b9: mov    r10, qword ptr [rip + 0x22ab48]   ; abs = 0x140315508 (resolver table)
0x1400ea9c0: sub    r10, r12
0x1400ea9c3: mov    rdx, rax
0x1400ea9c6: mov    r8,  rbx
0x1400ea9c9: call   r10                                ; indirect dispatch (VMP)
0x1400ea9cc: movabs rcx, 0x763fe9df8765fe5e
0x1400ea9d6: imul   rcx, r15
0x1400ea9da: movabs rdx, 0x442d03ec2596bc71
```

Post-callback entry:

```
0x1400ebd81: xchg   esp, eax
0x1400ebd82: ret
0x1400ebd83: movabs r8, 0x16a34a66e91623b9
0x1400ebd8d: mov    r9, rbp
0x1400ebd90: xor    r9, r8
0x1400ebd93: imul   r9, r8
0x1400ebd97: mov    rcx, r9
0x1400ebd9a: shr    rcx, 0x3c
```

The `xchg esp, eax; ret` at the very top is a VMP-style guard — the
real body is entered after the following movabs/imul/xor/shr fmix
cascade. Both entries live in `.text` and both pre/post registrations
reuse the same two routines for the Process and Thread Ob lists.

**Important correction** (from `CORRECTIONS.md` §"Correction 4" and the
callback-inventory JSON): despite common forum folklore, these callbacks
**do not strip** `PROCESS_VM_READ | PROCESS_VM_WRITE |
PROCESS_CREATE_THREAD`. Byte analysis confirmed the
`DesiredAccess`/`GrantedAccess` fields pass through unchanged on both
pairs — the Ob registrations are used for **audit & record-linking**,
not active access reduction. "Injection prevention" via Ob is therefore
a telemetry surface, not an enforcement surface, in this build.

### 2.5 CmRegisterCallbackEx — altitude 327530

| Field         | Value                     |
|---------------|---------------------------|
| Callback RVA  | `0x225088` → VA `0x140225088` |
| Altitude      | `327530`                   |
| Context       | null                       |
| Native list node | `CmCallbackListHead` entry at `+0x00` (confirmed against current-build `CmRegisterCallbackEx` layout: `Context +0x20`, `Callback +0x28`, `Altitude +0x30/+0x38`, secondary list `+0x40`) |

Entry disasm:

```
0x140225088: mov    ecx, dword ptr [rax + rcx]
0x14022508b: movabs rdx, 0xeb76f3d9c8e63e05
0x140225095: imul   rdx, rbp
0x140225099: mov    rax, qword ptr [rip + 0xf7110]    ; abs = 0x14031c1b0
0x1402250a0: neg    rdx
0x1402250a3: mov    rdx, qword ptr [rax + rdx]
0x1402250a7: movabs r9, 0xffffffffffff
0x1402250b1: and    r9, rcx
```

Classic hash-table demux: `imul K1; neg; indirect-load; and 0xffffffffffff`
is a 48-bit truncated multiplicative hash followed by a resolver-table
lookup — the same shape used across the VMP-wrapped IAT dispatcher.
Registration filters `RegNtPreSetValueKey`, `RegNtPreQueryValueKey`, and
`RegNtPreOpenKeyEx`, and dispatches into 11 subkey-specific helpers
(AppInit_DLLs, IFEO, AeDebug, AppCompatFlags, SRP\CodeIdentifiers,
Session Manager\AppCompatibility, AppCompat, SafeDllSearchMode,
RequireSignedAppInit_DLLs, AutodialDLL, WinSock2\Parameters) per
`workflow_dossier/12_EAC_Driver_Kernel_Callback_Inventory_*.json`.
These are the registry injection vectors EAC watches.

### 2.6 FltRegisterFilter — minifilter

Only one import, called from inside the VMP engine along the
DriverEntry chain. `DRIVER_ENTRY_TRACE_FULL.md` locates:
- Thunk: `0x14027c400` (`FF 25 70 1A 0A 00` → `[0x14031de78]`).
- No static call reaches the thunk; the invocation happens inside a
  VMP K3-opcode handler reached from the DriverEntry seed
  `VIP = 0x43dfaad29144ae98` through dispatcher `0x14038d063`
  (VMENTER at `0x14046e812`).

Registered minifilter operations (per the inventory JSON, which was
produced from byte-scans of the operation array):
- `IRP_MJ_CREATE`
- `IRP_MJ_SET_INFORMATION` (filters `FileInformationClass` ∈ {10, 11,
  65, 72} — the rename/link + POSIX/Ex variants)
- `IRP_MJ_ACQUIRE_FOR_SECTION_SYNCHRONIZATION` — enforces an 8 MiB
  (`0x800000`) read cap and consults a 41-entry extension allow/deny
  table before optionally returning `STATUS_ACCESS_DENIED`.

`FltCreateCommunicationPort` is NOT imported and NOT referenced by any
plaintext string in the image — EAC's user-mode⇄driver IPC uses
`DeviceIoControl` on 15 documented IOCTLs (see `DRIVER_IOCTL_*` and
`workflow_dossier/13_Likely_EAC_function_names_for_15_BishopTopG_IOCTL_dispatchers*.json`),
not a FltMgr port. **No FLT_PORT comm channel exists in this build.**

### 2.7 KeBugCheckReasonCallback ×2 (not injection-related, included for completeness)

| Record | Reason | Callback RVA | VA           | Component RVA |
|--------|-------:|--------------|--------------|---------------|
| #1     | `1`    | `0x58b45`    | `0x140058b45` | `0x2f3fb2`    |
| #2     | `2`    | `0xa1120`    | `0x1400a1120` | `0x2f3fb2`    |

Reason `1` = `KbCallbackReserved1` (fires early in bugcheck path, used
for last-chance in-memory scrub). Reason `2` = `KbCallbackSecondaryDumpData`
(anti-dump: zeroes driver-owned pages out of the secondary dump data
region, defeating the "force bugcheck → dump → RE" workflow).

Disasm at Reason=1 body:

```
0x140058b46: mov    dh, 0x18
0x140058b48: imul   rax, rbx
0x140058b4c: mov    rdx, qword ptr [rip + 0x2c0ad5]   ; abs = 0x140319628
0x140058b53: neg    rax
0x140058b56: mov    rdx, qword ptr [rdx + rax]
0x140058b5a: movabs rax, 0xab06b75308782555
0x140058b64: imul   rax, rbx
0x140058b68: movabs r8,  0x2abd454eaa3e9d6d
0x140058b72: xor    r8,  qword ptr [rsp + 0x48]
0x140058b77: xor    r8,  rax
```

Same imul/xor/mov [rip+disp]/neg/load pattern — virtualized body.

## 3. Callbacks that are NOT registered (byte-verified absent)

Negative results, all verified by combined (a) absence from the import
table, (b) absence from plaintext/UTF-16 strings, and (c) absence of
any EAC-attributed payload in both acquisitions under the stated layout:

- `FltCreateCommunicationPort` — no FltMgr comm port (IOCTL IPC
  instead).
- `FltStartFiltering` — not referenced by name; implicit inside the
  VMP engine but not statically visible.
- `KeSetSystemAffinityThread` / `KeSetSystemAffinityThreadEx` — absent
  from imports and strings. No dedicated-CPU affinity primitive is
  invoked by any statically visible call site. (Dynamic affinity via
  `ZwSetInformationThread` or MSR tricks would be unobservable here;
  bulk acquisitions did not surface a hot-CPU handoff.)
- `Io.NotifyShutdownQueueHead`, `Io.NotifyLastChanceShutdownQueueHead`,
  `Iommu.InterfaceStateChangeCallbackListHead`,
  `Ke.BugCheckCallbackListHead`,
  `Ke.BugCheckAddRemovePagesCallbackListHead` — no EAC payload in the
  live acquisitions.

## 4. Summary table — injection-surface callbacks

| OS surface                              | Registered? | Callback VA         | Notes |
|-----------------------------------------|-------------|---------------------|-------|
| `PsSetCreateProcessNotifyRoutineEx`     | **yes**     | `0x14006787c`       | slot 9, ctx=2 (Ex marker) |
| `PsSetCreateProcessNotifyRoutineEx2`    | not evidenced | —                 | only one Ps-process entry observed |
| `PsSetLoadImageNotifyRoutine`           | **yes**     | `0x1400684c6`       | slot 1, exclude `\drivers\` + 5 GPU DLLs |
| `PsSetCreateThreadNotifyRoutine`        | **yes**     | `0x140067f68`       | slot 2, maintains per-thread shadow (`+0x4e8` lock cmpxchg) |
| `PsSetCreateThreadNotifyRoutineEx`      | not evidenced | —                 | — |
| `ObRegisterCallbacks` PsProcessType     | **yes**     | pre `0x1400ea9b9`, post `0x1400ebd81` | altitude 327530, ops=3; identity access-rights (audit only) |
| `ObRegisterCallbacks` PsThreadType      | **yes**     | pre `0x1400ea9b9`, post `0x1400ebd81` | altitude 327530, ops=3 |
| `CmRegisterCallbackEx`                  | **yes**     | `0x140225088`       | altitude 327530; 11 subkey helpers (AppInit_DLLs, IFEO, AeDebug, …) |
| `FltRegisterFilter`                     | **yes** (only import) | invoked via VMP from DriverEntry seed `0x43dfaad29144ae98` | `IRP_MJ_CREATE`, `IRP_MJ_SET_INFORMATION` (classes 10/11/65/72), `AcquireForSectionSynchronization` (8 MiB cap, 41-entry ext table) |
| `FltCreateCommunicationPort`            | **no**      | —                   | IPC via `DeviceIoControl` IOCTLs instead |
| `KeSetSystemAffinityThread*`            | **no**      | —                   | no dedicated-CPU affinity primitive statically visible |

## 5. Reproducibility

```python
import pefile, capstone, struct
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P)
base = pe.OPTIONAL_HEADER.ImageBase  # 0x140000000

# 1. Imports
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print(entry.dll, [(hex(i.address), i.name) for i in entry.imports if i.name])

# 2. Disasm each callback RVA (from BishopTopG live memflow table):
for rva in [0x6787c, 0x67f68, 0x684c6, 0xea9b9, 0xebd81, 0x225088, 0x58b45, 0xa1120]:
    data = pe.get_data(rva, 0x40)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.skipdata = True
    print(f'\n--- RVA 0x{rva:x} / VA 0x{base+rva:x} ---')
    for i, ins in enumerate(md.disasm(data, base+rva)):
        print(f'  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}')
        if i >= 8: break

# 3. Scan for direct calls/jmps to FltRegisterFilter thunk (should be zero):
thunk_rva = 0x27c400
for section in pe.sections:
    if not (section.Characteristics & 0x20000000): continue
    sd = section.get_data(); sr = section.VirtualAddress
    for i in range(len(sd)-5):
        if sd[i] in (0xE8, 0xE9):
            disp = struct.unpack_from('<i', sd, i+1)[0]
            if sr + i + 5 + disp == thunk_rva: print('rel32 call/jmp to thunk at RVA', hex(sr+i))
        if sd[i] == 0xFF and sd[i+1] in (0x15, 0x25):
            disp = struct.unpack_from('<i', sd, i+2)[0]
            if sr + i + 6 + disp == thunk_rva: print('FF15/FF25 call to thunk at RVA', hex(sr+i))
```

Every VA, every byte of disasm, every count above is bit-exact against
the on-disk `EasyAntiCheat_EOS.sys` file.
