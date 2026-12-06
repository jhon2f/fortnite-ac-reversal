# EAC Driver — FltRegisterFilter Callback Registration (Stage 55)

Generated: 2026-11-24 23:49:35


## 1. Context — the driver's single static kernel import

`EasyAntiCheat_EOS.sys` imports exactly **one** function from the kernel: `FLTMGR.SYS!FltRegisterFilter`. The static import is a loader-anchor — it forces `fltmgr.sys` to be present when the driver loads and gives EAC an FLT_FILTER handle to call `FltStartFiltering`, `FltSetCallbackDataDirty` and the other FltMgr entry points **through the returned pointer**, not through fresh import entries.


| | VA |
|---|---|
| FltRegisterFilter IAT thunk | `0x14031de78` |
| Compiler-emitted jump stub (`ff 25 ...`) | `0x14027c400` |

## 2. Caller discovery pass

Scanned every section for four patterns that could reach the thunk.

| Pattern | Hits |
|---|---:|
| `call qword ptr [rip+disp]` -> IAT | 0 |
| `jmp  qword ptr [rip+disp]` -> IAT (compiler stub) | 1 |
| `call rel32` -> stub | 0 |
| `jmp  rel32` -> stub | 0 |
| 8-byte imm == IAT thunk VA | 0 |
| 8-byte imm == stub VA | 0 |

### Caller detail

| kind | VA | target | rdx resolved? |
|---|---|---|---|
| jmp_mem | `0x14027c400` | `0x14031de78` | — |

### Interpretation

No direct static call path to the thunk exists. The only static reference is the compiler-emitted jump stub itself. EAC is VMProtect-virtualised — the actual `call FltRegisterFilter` is assembled inside a VM handler from a decrypted immediate (`movabs rax, imm64 ; call rax`). The rdx trace therefore cannot run; the FLT_REGISTRATION struct is located via signature-shape scan of `.rdata` / `.data` instead.


## 3. Signature-shape scan for FLT_REGISTRATION

Criteria: USHORT Size ∈ {0x40..0x80}; USHORT Version ∈ {0x0100..0x0220}; ULONG Flags ≤ 0xff; ContextRegistration / OperationRegistration pointers inside image; every callback slot NULL or inside `.text`; OperationRegistration pointer inside `.rdata` / `.data`.

Candidates passing all filters: **2**


## 4. FLT_REGISTRATION @ `0x1402ceaa8` (.rdata)

| Field | Value | Section |
|---|---|---|
| Size | 0x40 (64) | — |
| Version | 0x0202 V202 (Win 8) | — |
| Flags | 0 (none) | — |
| ContextRegistration (data ptr) | **NULL** | — |
| OperationRegistration (array ptr) | **NULL** | — |
| FilterUnloadCallback | **NULL** | — |
| InstanceSetupCallback | **NULL** | — |
| InstanceQueryTeardownCallback | **NULL** | — |
| InstanceTeardownStartCallback | **NULL** | — |
| InstanceTeardownCompleteCallback | **NULL** | — |
| GenerateFileNameCallback | **NULL** | — |
| NormalizeNameComponentCallback | **NULL** | — |
| NormalizeContextCleanupCallback | **NULL** | — |
| TransactionNotificationCallback | **NULL** | — |
| NormalizeNameComponentExCallback | **NULL** | — |
| SectionNotificationCallback | **NULL** | — |

### Per-callback disassembly (first 6 insns)

_No non-NULL FLT_REGISTRATION-level callbacks (only OperationRegistration pre-ops)._


### OperationRegistration @ `0x0` (0 entries incl. terminator)

| # | MajorFunction | Entry flags | PreOp VA | PostOp VA | Reserved1 | Semantic |
|---:|---|---|---|---|---|---|

#### Per-operation callback disassembly (first 6 insns)


### Unique IRP major codes filtered: 0


## 4. FLT_REGISTRATION @ `0x140311e00` (.rdata)

| Field | Value | Section |
|---|---|---|
| Size | 0x70 (112) | — |
| Version | 0x0203 V203 (Win 8.1+, current SDK) | — |
| Flags | 0 (none) | — |
| ContextRegistration (data ptr) | `0x1403122b0` | .rdata |
| OperationRegistration (array ptr) | `0x1403122f0` | .rdata |
| FilterUnloadCallback | `0x140248068` | .text |
| InstanceSetupCallback | **NULL** | — |
| InstanceQueryTeardownCallback | **NULL** | — |
| InstanceTeardownStartCallback | **NULL** | — |
| InstanceTeardownCompleteCallback | **NULL** | — |
| GenerateFileNameCallback | **NULL** | — |
| NormalizeNameComponentCallback | **NULL** | — |
| NormalizeContextCleanupCallback | **NULL** | — |
| TransactionNotificationCallback | **NULL** | — |
| NormalizeNameComponentExCallback | **NULL** | — |
| SectionNotificationCallback | **NULL** | — |

### Per-callback disassembly (first 6 insns)

**FilterUnloadCallback** @ `0x140248068`
```
0000000140248068  jmp     0x1404995f6
000000014024806d  mov     rax, qword ptr [r12 + 0xb8]
0000000140248075  mov     qword ptr [r12], 3
000000014024807d  lea     rcx, [rax + 0x42e768]
```

### OperationRegistration @ `0x1403122f0` (4 entries incl. terminator)

| # | MajorFunction | Entry flags | PreOp VA | PostOp VA | Reserved1 | Semantic |
|---:|---|---|---|---|---|---|
| 0 | `0x00` IRP_MJ_CREATE | — | `0x14024809a` | NULL | 0 | File open / create; intercepts every open against this volume. Core access-mediation hook. |
| 1 | `0x06` IRP_MJ_SET_INFORMATION | — | `0x14024809a` | NULL | 0 | Set file metadata (rename, delete-on-close, set size). Common hook for rename / delete prevention. |
| 2 | `0xff` IRP_MJ_OPERATION_END (0xFF sentinel) | — | `0x1402480e4` | NULL | 0 | — |
| 3 | `0x80` IRP_MJ_OPERATION_END / ACQUIRE_FOR_SECTION_SYNCHRONIZATION | — | NULL | NULL | 0 | — |

#### Per-operation callback disassembly (first 6 insns)

**pre-op for IRP_MJ_CREATE** @ `0x14024809a`
```
000000014024809a  jmp     0x1403f55b7
000000014024809f  mov     rax, qword ptr [r12]
00000001402480a3  movabs  rcx, 0x3d3d0f6b58975be
00000001402480ad  add     rcx, rax
00000001402480b0  mov     qword ptr [r12], rcx
```
**pre-op for IRP_MJ_OPERATION_END (0xFF sentinel)** @ `0x1402480e4`
```
00000001402480e4  jmp     0x14038d940
00000001402480e9  mov     rax, qword ptr [r12 + 0x80]
00000001402480f1  mov     rcx, qword ptr [r12 + 0xa0]
00000001402480f9  mov     edx, 0x47b585
```

### Unique IRP major codes filtered: 2

| Code | Name | What it means EAC is watching |
|---|---|---|
| `0x00` | IRP_MJ_CREATE | File open / create; intercepts every open against this volume. Core access-mediation hook. |
| `0x06` | IRP_MJ_SET_INFORMATION | Set file metadata (rename, delete-on-close, set size). Common hook for rename / delete prevention. |

## 5. Filter altitude

`FLT_REGISTRATION` **does not** carry the minifilter's altitude value — altitude is supplied by the driver's INF installation metadata and lives in the registry at `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Instances\<instance>\Altitude`. No altitude string was embedded in the binary. EAC historically registers with the ‘FSFilter Anti-Virus’ group (altitude range 320000-329998) — the actual configured value must be read from the live registry.
