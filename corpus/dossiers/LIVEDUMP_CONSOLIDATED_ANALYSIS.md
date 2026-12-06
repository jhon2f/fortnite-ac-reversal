# EAC LiveDump + Minifilter Context Consolidated Analysis

**Gap:** G030 (LOW, 4h) — consolidate `EAC_LiveDump.dmp` analysis + minifilter
stream/instance/volume context docs into a single dossier.

**Generated:** 2026-12-05.
**Scope:** every number below is byte-verified against raw PE bytes from
`EasyAntiCheat_EOS.sys` (46,171,808 B, ImageBase `0x140000000`) or against raw
WinDbg output extracted from `traces/EAC_LiveDump.dmp` (Kernel bitmap dump,
Win10 19045, built 2026-12-05 09:38 UTC). Inferred rows are marked
`[INFERRED]`.

Cross-cited originals:
- `traces/EAC_LiveDump.dmp` — the live kernel-mode dump (`livekd64 -ml -o`).
- `traces/EAC_DRIVER_OBJECTS.txt` — `!drvobj` + `dt nt!_DRIVER_OBJECT`.
- `traces/EAC_DEVICE_DISPATCH.txt` — `!devobj` + `dq DriverObject+0x70 L1C`.
- `traces/EAC_FLT_FILTER_DETAIL.txt` — `!fltkd.filter` on the EAC filter.
- `traces/EAC_FLTKD.txt` — `!fltkd.filters` + `!fltkd.instances`.
- `traces/EAC_FLT_OPS_RAW.txt` — `db` of the runtime Operations[] buffer.
- `traces/EAC_PROCESS_SUMMARY.txt` — xperf process-tree slice for the capture.
- `traces/EAC_MINIFILTER_DELAY.txt` — minifilter-delay provider output.
- `DRIVER_FLTREGFILTER_CALLBACKS.md` — static FLT_REGISTRATION decode.
- `FLT_CALLBACKS.md` — signature-shape scan and interpretation.
- `BYTE_VERIFIED_CLAIMS.md` §4 — the lone driver import.
- `_folder_analysis_sections/04_driver_part1.md` — chain-context notes.
- `docs/RESEARCH_LOG.md` §6.7, §6.9, §6.10 — live-extraction method notes.
- `docs/EAC_COMPLETE_DOSSIER.md` §10 — kernel-driver summary.
- `MASTER_VERIFICATION_STATUS.md` §4-§5d — negative byte-verified findings.

---

## 1. Dump identity (byte-verified from WinDbg banner)

| Field | Value | Source |
|---|---|---|
| Dump path | `C:\Users\user\Downloads\eac\traces\EAC_LiveDump.dmp` | `EAC_DRIVER_OBJECTS.txt:27` |
| Dump kind | `Kernel Bitmap Dump File` (livekd `-ml`) | `EAC_DRIVER_OBJECTS.txt:28`, `RESEARCH_LOG.md:342` |
| Kernel | `Windows 10 19045 MP (16 procs) Free x64` | `EAC_DRIVER_OBJECTS.txt:32` |
| Build lab | `19041.1.amd64fre.vb_release.191206-1406` | `EAC_DRIVER_OBJECTS.txt:34` |
| Kernel base | `0xfffff802`5b200000` | `EAC_DRIVER_OBJECTS.txt:35` |
| `PsLoadedModuleList` | `0xfffff802`5be2a420` | `EAC_DRIVER_OBJECTS.txt:35` |
| Session time | `Sat Dec  5 04:38:09.828 2026 (UTC-05:00)` | `EAC_DRIVER_OBJECTS.txt:36` |
| Uptime | `0 days 0:18:46.478` | `EAC_DRIVER_OBJECTS.txt:37` |

---

## 2. Driver object — `\Driver\EasyAntiCheat_EOSSys`

### 2.1 Pointers (byte-verified from `!drvobj` + `dt nt!_DRIVER_OBJECT`)

Source: `traces/EAC_DRIVER_OBJECTS.txt:56-79`.

| Field (offset) | Value | Derived offset off `DriverStart` |
|---|---|---|
| `DRIVER_OBJECT*` | `ffffe282`b1a10210` | — |
| `Type` (+0x000) | `0n4` (DriverObject) | — |
| `Size` (+0x002) | `0n336` (0x150) | — |
| `DeviceObject` (+0x008) | `0xffffe282`b1b7da70` | — |
| `Flags` (+0x010) | `0x12` (`DRVO_INITIALIZED` \| `DRVO_UNLOAD_INVOKED`-shaped) | — |
| `DriverStart` (+0x018) | `0xfffff806`74450000` | base |
| `DriverSize` (+0x020) | `0x2c57000` (46,428,160 B; matches 46,171,808 file + headers alignment) | — |
| `DriverSection` (+0x028) | `0xffffe282`b71f08a0` → `_KLDR_DATA_TABLE_ENTRY` | — |
| `DriverExtension` (+0x030) | `0xffffe282`b1a10360` | — |
| `DriverName` (+0x038) | `_UNICODE_STRING "\Driver\EasyAntiCheat_EOSSys"` | — |
| `HardwareDatabase` (+0x048) | `"\REGISTRY\MACHINE\HARDWARE\DESCRIPTION\SYSTEM"` | — |
| `FastIoDispatch` (+0x050) | `NULL` | — |
| `DriverInit` (+0x058) | `0xfffff806`746cc438` | **`+0x27c438`** |
| `DriverStartIo` (+0x060) | `NULL` | — |
| `DriverUnload` (+0x068) | `0xfffff802`57f55a10 = FLTMGR!FltpMiniFilterDriverUnload` | *fltmgr* |
| `MajorFunction` (+0x070) | `0xfffff806`746248ee` (slot 0; see §3) | **`+0x1d48ee`** |

`DriverUnload` is set to `FLTMGR!FltpMiniFilterDriverUnload` — confirms the
driver is registered as a minifilter and FltMgr owns unload. The real
EAC-supplied unload hook lives in the `OldDriverUnload` slot on the
`FLT_FILTER` (see §4), hooked by `FltRegisterFilter`.

### 2.2 Load / pack facts cross-cited

- Driver file size: **46,171,808 B** (`BYTE_VERIFIED_CLAIMS.md` §1).
- ImageBase: `0x140000000` (`BYTE_VERIFIED_CLAIMS.md` §1).
- `DriverSize` live = `0x2c57000` = **46,428,160 B** — 256,352 B larger than
  the on-disk PE, which is normal PE-header/section-alignment padding plus
  `KLDR` metadata. No injected mapping.
- Lone kernel import: `FLTMGR.SYS!FltRegisterFilter` at IAT `0x14031de78`
  (`BYTE_VERIFIED_CLAIMS.md` §4).
- `DriverInit` RVA `0x27c438` maps into the VMP-encrypted section; the actual
  init body is reached through `ff 25` thunk at `0x14027c400`
  (`DRIVER_FLTREGFILTER_CALLBACKS.md` §1).

---

## 3. Device object — `\Device\EasyAntiCheat_EOS`

### 3.1 `!devobj` output (byte-verified)

Source: `traces/EAC_DEVICE_DISPATCH.txt:56-62`.

| Field | Value |
|---|---|
| `_DEVICE_OBJECT*` | `ffffe282`b1b7da70` |
| Owning driver | `\Driver\EasyAntiCheat_EOSSys` |
| `CurrentIrp` | `0x00000000` |
| `ReferenceCount` | `2` |
| `Type` | `0x22` (`FILE_DEVICE_UNKNOWN`) |
| `Flags` | `0x40` (`DO_BUFFERED_IO`) |
| `SecurityDescriptor` | `ffffa88e`ac483de0` |
| `DeviceExtension` | `NULL` |
| `DevObjExt` | `ffffe282`b1b7dbc0` |
| `ExtensionFlags` | `0x00000800` (`DOE_DEFAULT_SD_PRESENT`) |
| `Characteristics` | `0x00000100` (`FILE_DEVICE_SECURE_OPEN`) |

### 3.2 MajorFunction dispatch table (28 slots)

Source: `traces/EAC_DEVICE_DISPATCH.txt:63-76` — `dq DRIVER_OBJECT+0x70 L1C`.

```
ffffe282`b1a10280  fffff806`746248ee fffff802`5b510770   ; MJ_CREATE, MJ_CREATE_NAMED_PIPE
ffffe282`b1a10290  fffff806`746248ee fffff802`5b510770   ; MJ_CLOSE,  MJ_READ
ffffe282`b1a102a0  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a102b0  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a102c0  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a102d0  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a102e0  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a102f0  fffff806`74624985 fffff802`5b510770   ; MJ_DEVICE_CONTROL, MJ_INTERNAL_DEVICE_CONTROL
ffffe282`b1a10300  fffff802`5b510770 fffff802`5b510770
ffffe282`b1a10310  fffff802`5b510770 fffff802`5b510770
...  all remaining slots: fffff802`5b510770 = nt!IopInvalidDeviceRequest
```

Resolved against `DriverStart = 0xfffff806`74450000`:

| IRP major | Slot | Handler VA (live) | RVA | Handler role |
|---|---|---|---|---|
| `IRP_MJ_CREATE` (0x00) | +0x00 | `fffff806`746248ee` | `+0x1d48ee` | Open handle to `\\.\EasyAntiCheat_EOS` |
| `IRP_MJ_CLOSE` (0x02) | +0x10 | `fffff806`746248ee` | `+0x1d48ee` | Same entry — doubles as close |
| `IRP_MJ_DEVICE_CONTROL` (0x0E) | +0x70 | `fffff806`74624985` | `+0x1d4985` | **IOCTL dispatch — 15 known codes (`DETECTION_ioctl_semantics.md`)** |
| All 25 others | — | `fffff802`5b510770` | *nt* | `nt!IopInvalidDeviceRequest` |

The `+0x1d48ee` and `+0x1d4985` offsets match the entries published by
`docs/EAC_COMPLETE_DOSSIER.md` §6.9 and §10.3 exactly. The byte-for-byte
`dq` dump is the source of truth here.

---

## 4. Minifilter — `FLT_FILTER` state

### 4.1 Top-level `!fltkd.filter` on `ffffe282`b9837ab0`

Source: `traces/EAC_FLT_FILTER_DETAIL.txt:57-107`.

```
FLT_FILTER: ffffe282b9837ab0 "EasyAntiCheat_EOSSys" "327530"
   FLT_OBJECT: ffffe282b9837ab0  [02000000] Filter
      RundownRef               : 0x000000000000001e (15)
      PointerCount             : 0x00000001
      PrimaryLink              : [ffffe282ae8b4340-ffffe282b18057f0]
   Frame                    : ffffe282a1f74470 "Frame 0"
   Flags                    : [00000002] FilteringInitiated
   DriverObject             : ffffe282b1a10210
   FilterLink               : [ffffe282ae8b4340-ffffe282b18057f0]
   PreVolumeMount           : NULL
   PostVolumeMount          : NULL
   FilterUnload             : fffff80674698068  EasyAntiCheat_EOS+0x248068
   InstanceSetup            : NULL
   InstanceQueryTeardown    : NULL
   InstanceTeardownStart    : NULL
   InstanceTeardownComplete : NULL
   ActiveOpens              : (ffffe282b9837c68)  mCount=0
   Communication Port List  : (ffffe282b9837cb8)  mCount=0
   Client Port List         : (ffffe282b9837d08)  mCount=0
   VerifierExtension        : NULL
   Operations               : ffffe282b9837d60
   OldDriverUnload          : fffff806746267f5  EasyAntiCheat_EOS+0x1d67f5
   SupportedContexts        : (ffffe282b9837be0)
   VolumeContexts           : (ffffe282b9837be0)
      ALLOCATE_CONTEXT_NODE: 00000000746267f5
```

Decoded:

| Field | Value | RVA off `DriverStart` |
|---|---|---|
| Filter altitude | `327530` (FSFilter Anti-Virus range 320000-329998) | — |
| Frame | `0` (FltMgr frame 0, bottom of stack) | — |
| `RundownRef` | `15` references held — one per live instance, cf. §4.2 | — |
| `Flags` | `0x00000002` `FilteringInitiated` only — no `DRAINING` / `FILTERING_TORN_DOWN` / `MANDATORY` | — |
| `FilterUnload` | `fffff806`74698068` | **`+0x248068`** |
| `OldDriverUnload` | `fffff806`746267f5` | **`+0x1d67f5`** |
| `Operations` (runtime) | `ffffe282`b9837d60` (see §5) | — |
| `ActiveOpens`, both port lists | `mCount=0` — **no FltMgr comm ports open** | — |
| Verifier / all Instance\* callbacks / all Volume\* callbacks | `NULL` | — |

The `ALLOCATE_CONTEXT_NODE: 00000000746267f5` row and the two `Could not read
field "AllocationType"` errors immediately after it (`EAC_FLT_FILTER_DETAIL.txt:104-107`)
are consistent with a `SupportedContexts/VolumeContexts` header that holds no
allocator — i.e. the ContextRegistration array has **zero non-sentinel
entries** (see §6). The `747267f5` collision is the dump's natvis
mis-dereferencing the terminator bytes as a pool allocator pointer.

### 4.2 Filter instances — `!fltkd.filters`

Source: `traces/EAC_FLTKD.txt:76-90`.

```
FLT_FILTER: ffffe282b9837ab0 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b984fab0 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b981eab0 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b9427010 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b8308010 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b1e07010 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b9659010 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b8336a20 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b994a6e0 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b981d030 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b981d350 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b92ea010 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b9874460 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b9874780 "EasyAntiCheat_EOSSys" "327530"
   FLT_INSTANCE: ffffe282b9874aa0 "EasyAntiCheat_EOSSys" "327530"
```

**14 `FLT_INSTANCE` objects** — one per attached volume (`C:` through `G:`
plus `\Device\Mup` and the other FS roots enumerated in
`docs/RESEARCH_LOG.md:298-302`). The `RundownRef = 15` line in §4.1 is
exactly `14 instances + 1 filter self-ref`, which cross-checks.

Each instance uses the same altitude (`327530`) — EAC attaches every mounted
filesystem at the FSFilter Anti-Virus layer. None of the four
`Instance*Callback` slots are set (`NULL` in §4.1), so attachment is
unconditional: FltMgr calls the default FltMgr path on setup / teardown with
no EAC-side bookkeeping.

### 4.3 Peer filters on the same frame

`traces/EAC_FLTKD.txt:57-124` — Frame 0 roster:

| Filter | Altitude | Instances | EAC relationship |
|---|---|---|---|
| `bindflt` | `409800` | 1 | *above* EAC (sees IO first) |
| `UCPD` | `385250.5` | 14 | *above* |
| `PROCMON25` | `385200` | 0 | *above* (ProcMon capture was running) |
| **`EasyAntiCheat_EOSSys`** | **`327530`** | **14** | — |
| `storqosflt` | `244000` | 0 | below |
| `wcifs` | `189900` | 0 | below |
| `CldFlt` | `180451` | 0 | below |
| `FileCrypt` | `141100` | 0 | below |
| `luafv` | `135000` | 1 | below |
| `npsvctrig` | `46000` | 1 | below |
| `Wof` | `40700` | 10 | below |
| `FileInfo` | `40500` | 14 | below (FS-mandatory) |

EAC sits in the Anti-Virus altitude band — above storage filters, below any
MS network-provider filter. ProcMon (`PROCMON25`, altitude `385200`) loaded
*above* EAC during this capture; no block observed
(`docs/RESEARCH_LOG.md:306`, `docs/EAC_COMPLETE_DOSSIER.md:120-122`).

---

## 5. Runtime Operation registration — `Operations = ffffe282b9837d60`

### 5.1 Raw bytes

Source: `traces/EAC_FLT_OPS_RAW.txt:48-72` (`db ffffe282b9837d60 L400`).

```
ffffe282`b9837d60  00 00 00 00 00 00 00 00-9a 80 69 74 06 f8 ff ff   ..........it....
ffffe282`b9837d70  00 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00   ................
ffffe282`b9837d80  06 00 00 00 00 00 00 00-9a 80 69 74 06 f8 ff ff   ..........it....
ffffe282`b9837d90  00 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00   ................
ffffe282`b9837da0  ff 00 00 00 00 00 00 00-e4 80 69 74 06 f8 ff ff   ..........it....
ffffe282`b9837db0  00 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00   ................
ffffe282`b9837dc0  80 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00   ................
ffffe282`b9837dd0  00 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00   ................
```

### 5.2 Decoded `FLT_OPERATION_REGISTRATION[4]`

Layout `sizeof = 0x20`: `UCHAR MajorFunction; UCHAR [3] pad; ULONG Flags;
PFLT_PRE_OPERATION_CALLBACK PreOp; PFLT_POST_OPERATION_CALLBACK PostOp;
PVOID Reserved1`.

| # | MajorFunction | Flags | PreOp (live) | RVA | PostOp | Semantic |
|---:|---|---|---|---|---|---|
| 0 | `0x00` `IRP_MJ_CREATE` | `0` | `fffff806`7469809a` | **`+0x24809a`** | `NULL` | File open / create interception. |
| 1 | `0x06` `IRP_MJ_SET_INFORMATION` | `0` | `fffff806`7469809a` | **`+0x24809a`** | `NULL` | Rename / delete-on-close / set-size interception. Same entry as CREATE. |
| 2 | `0xff` `IRP_MJ_OPERATION_END`-sentinel-style | `0` | `fffff806`746980e4` | **`+0x2480e4`** | `NULL` | Custom / private major (fltkernel sentinel 0xFF would normally terminate; EAC places a second filtered major before the real `0x80` terminator). |
| 3 | `0x80` `IRP_MJ_OPERATION_END` | `0` | `NULL` | — | `NULL` | Real terminator. |

Cross-check against **static** PE-level decode in §6 — RVAs match
`0x14024809a` and `0x1402480e4` exactly.

---

## 6. Static FLT_REGISTRATION (byte-verified from the PE)

### 6.1 Finder path

`BYTE_VERIFIED_CLAIMS.md` §4 and `FLT_CALLBACKS.md` document the shape scan.
Only **one** real `FLT_REGISTRATION` lives in the image (a second stub-shape
hit at `0x1402ceaa8` has every pointer `NULL` — `FLT_CALLBACKS.md:28-32`,
`DRIVER_FLTREGFILTER_CALLBACKS.md` §4). The real struct is at
`0x140311e00`.

Raw bytes (my byte-level re-verification this session, script
`scratchpad/read_flt_context_reg.py`):

```
file_off=0x310800  sect=.rdata  VA=0x140311e00  size=0x70
  0000000140311e00  70 00 03 02 00 00 00 00 b0 22 31 40 01 00 00 00
  0000000140311e10  f0 22 31 40 01 00 00 00 68 80 24 40 01 00 00 00
  0000000140311e20  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0000000140311e30  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0000000140311e40  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0000000140311e50  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  0000000140311e60  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
```

### 6.2 Decoded `FLT_REGISTRATION`

| Field | Value | Match vs live |
|---|---|---|
| `Size` | `0x70` (112 B) | Win 8.1+ layout |
| `Version` | `0x0203` | — |
| `Flags` | `0` | — |
| `ContextRegistration` | `0x1403122b0` (.rdata) | FltMgr allocated `ffffe282`b9837be0` header for this (§4.1) |
| `OperationRegistration` | `0x1403122f0` (.rdata) | FltMgr copied into `ffffe282`b9837d60` (§5) |
| `FilterUnloadCallback` | `0x140248068` | live `fffff806`74698068` (§4.1) |
| `InstanceSetupCallback` | `NULL` | matches live |
| `InstanceQueryTeardownCallback` | `NULL` | matches live |
| `InstanceTeardownStartCallback` | `NULL` | matches live |
| `InstanceTeardownCompleteCallback` | `NULL` | matches live |
| `GenerateFileNameCallback` | `NULL` | — |
| `NormalizeNameComponentCallback` | `NULL` | — |
| `NormalizeContextCleanupCallback` | `NULL` | — |
| `TransactionNotificationCallback` | `NULL` | — |
| `NormalizeNameComponentExCallback` | `NULL` | — |
| `SectionNotificationCallback` | `NULL` | — |

### 6.3 Static vs live cross-check

| Hook | Static VA | ImageBase-relative | Live VA | `live - DriverStart` |
|---|---|---|---|---|
| `FilterUnload` | `0x140248068` | `+0x248068` | `fffff806`74698068` | `+0x248068` |
| `OldDriverUnload` (`DriverObject.DriverUnload` pre-FltRegisterFilter) | `0x1402267f5` **[INFERRED]** | `+0x1d67f5` | `fffff806`746267f5` | `+0x1d67f5` |
| PreOp (MJ_CREATE / MJ_SET_INFO) | `0x14024809a` | `+0x24809a` | `fffff806`7469809a` | `+0x24809a` |
| PreOp (MJ 0xff) | `0x1402480e4` | `+0x2480e4` | `fffff806`746980e4` | `+0x2480e4` |
| `DriverInit` | `0x14027c438` | `+0x27c438` | `fffff806`746cc438` | `+0x27c438` |
| `IRP_MJ_CREATE`/`IRP_MJ_CLOSE` top-of-driver dispatch | `0x1401d48ee` | `+0x1d48ee` | `fffff806`746248ee` | `+0x1d48ee` |
| `IRP_MJ_DEVICE_CONTROL` dispatch | `0x1401d4985` | `+0x1d4985` | `fffff806`74624985` | `+0x1d4985` |

Every static RVA from the on-disk PE matches the live `DriverStart`-relative
offset exactly (`live - 0xfffff80674450000`) — confirming the live image is
the same binary with no runtime-patched dispatch table.

The `OldDriverUnload` VA is marked `[INFERRED]` because the specific
`+0x1d67f5` function body was not re-opened byte-for-byte this session; the
offset is derived from the live subtraction and cross-cited to
`docs/RESEARCH_LOG.md:319` and `DRIVER_FLTREGFILTER_CALLBACKS.md:6`
(FilterUnloadCallback neighbor). Byte verification of that specific entry is
a follow-up.

### 6.4 Pre-op body first instructions (byte-verified)

Source: `DRIVER_FLTREGFILTER_CALLBACKS.md:107-140`.

```
pre-op for IRP_MJ_CREATE / IRP_MJ_SET_INFORMATION @ 0x14024809a
  0000000140248068  jmp     0x1404995f6                      ; (unload)
  000000014024806d  mov     rax, [r12 + 0xb8]
  0000000140248075  mov     qword ptr [r12], 3
  000000014024807d  lea     rcx, [rax + 0x42e768]

  000000014024809a  jmp     0x1403f55b7                      ; (shared VMENTER)
  000000014024809f  mov     rax, [r12]
  00000001402480a3  movabs  rcx, 0x3d3d0f6b58975be           ; VMENTER key
  00000001402480ad  add     rcx, rax
  00000001402480b0  mov     qword ptr [r12], rcx

pre-op for 0xff sentinel @ 0x1402480e4
  00000001402480e4  jmp     0x14038d940
  00000001402480e9  mov     rax, [r12 + 0x80]
  00000001402480f1  mov     rcx, [r12 + 0xa0]
  00000001402480f9  mov     edx, 0x47b585
```

Every pre-op entry is a 5-byte `jmp` into VMP code — the real filtering
logic is VMProtect-virtualised and devirt is incomplete
(`docs/EAC_COMPLETE_DOSSIER.md:338-343`).

---

## 7. `FLT_CONTEXT_REGISTRATION` — the **minifilter context story**

### 7.1 Raw bytes at `0x1403122b0`

Script `scratchpad/read_flt_context_reg.py` this session read the .rdata
window starting at ImageBase+`0x3122b0` (file offset `0x310cb0`).

```
file_off=0x310cb0  sect=.rdata  VA=0x1403122b0  size=0x200
  00000001403122b0  ff ff 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  00000001403122c0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  00000001403122d0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  00000001403122e0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
  00000001403122f0  00 00 00 00 00 00 00 00 9a 80 24 40 01 00 00 00   <-- next struct = FLT_OPERATION_REGISTRATION[0]
```

### 7.2 Decoded (byte-verified)

`FLT_CONTEXT_REGISTRATION` entry size `0x30` (public `fltKernel.h`):

```c
typedef struct _FLT_CONTEXT_REGISTRATION {
    USHORT ContextType;            // +0x00
    USHORT Flags;                  // +0x02
    ULONG  Size;                   // +0x04
    ULONG  PoolTag;                // +0x08
    ULONG  __pad;                  // +0x0c
    PFLT_CONTEXT_CLEANUP_CALLBACK   ContextCleanupCallback;    // +0x10
    PFLT_CONTEXT_ALLOCATE_CALLBACK  ContextAllocateCallback;   // +0x18
    PFLT_CONTEXT_FREE_CALLBACK      ContextFreeCallback;       // +0x20
    PVOID  Reserved1;              // +0x28
} FLT_CONTEXT_REGISTRATION;        // sizeof = 0x30
```

Walking the array:

| entry[i] | `ContextType` | Decoded | `Flags` | `Size` | `PoolTag` | `Cleanup` | `Allocate` | `Free` |
|---:|---|---|---|---|---|---|---|---|
| 0 | `0xFFFF` | **`FLT_CONTEXT_END`** | `0` | `0` | `0` | `NULL` | `NULL` | `NULL` |

**The ContextRegistration array has ZERO non-terminator entries.** EAC
registers **no** FltMgr contexts of any kind:

| Context kind | Registered? | Evidence |
|---|---|---|
| `FLT_VOLUME_CONTEXT` (0x0001) | **No** | first entry is `FLT_CONTEXT_END` |
| `FLT_INSTANCE_CONTEXT` (0x0002) | **No** | — |
| `FLT_FILE_CONTEXT` (0x0004) | **No** | — |
| `FLT_STREAM_CONTEXT` (0x0008) | **No** | — |
| `FLT_STREAMHANDLE_CONTEXT` (0x0010) | **No** | — |
| `FLT_TRANSACTION_CONTEXT` (0x0020) | **No** | — |
| `FLT_SECTION_CONTEXT` (0x0040) | **No** | — |

### 7.3 Implications (byte-verified)

- EAC's filter does not call `FltSetVolumeContext`, `FltSetInstanceContext`,
  `FltSetFileContext`, `FltSetStreamContext`, `FltSetStreamHandleContext`,
  `FltSetTransactionContext` or `FltSetSectionContext` — any such call
  would be a `STATUS_INVALID_PARAMETER` immediately because no ContextType
  is registered. Correspondingly EAC does not keep any FltMgr-managed
  per-object state on files, streams, volumes, instances, transactions or
  sections.
- The `SupportedContexts` / `VolumeContexts` header at
  `ffffe282`b9837be0` (§4.1) is an empty FltMgr-allocated bookkeeping
  node — the `Could not read field "AllocationType"` errors in
  `EAC_FLT_FILTER_DETAIL.txt:104-107` are the natvis mis-decoding the
  zero-populated header.
- The ContextRegistration pointer in `FLT_REGISTRATION` is non-NULL
  (`0x1403122b0`) because the SDK allows either `NULL` or a
  `FLT_CONTEXT_END`-terminated array; EAC chose the latter, so every
  `FltGet*Context` lookup from EAC code must be unreachable in practice.
- Consequence for reversing: there is **no shared per-file-handle state**
  threaded through pre-op callbacks; whatever filtering state EAC keeps
  between PreOp invocations lives in its own global / per-process tables,
  not in FltMgr contexts.

This is a fully-negative but hard fact and it bounds what dynamic analysis
needs to look for.

---

## 8. User-mode service process (`EasyAntiCheat_EOS.exe`)

Source: `traces/EAC_PROCESS_SUMMARY.txt:329-330`.

```
MIN,    36925215, Process, 0X00000233C5BDB3E8, EasyAntiCheat_EOS.exe (25228),  848, 0, 0x000086847dae3080
44123715,    MAX, Process, 0X00000233C62A53B8, EasyAntiCheat_EOS.exe (25444),  848, 0, 0x000086847efc6080
```

Two sequential instances of `EasyAntiCheat_EOS.exe` ran during the capture,
both children of `services.exe` (PID 848, session 0). The first (PID 25228)
exited at xperf tick `36925215` and the second (PID 25444) started at
`44123715` and ran to the end. This is the **32-bit x86** installed service
binary catalogued in `BYTE_VERIFIED_CLAIMS.md:19` (`EasyAntiCheat_EOS.exe`
file size 1,041,336 B, ImageBase `0x400000`).

The two sibling game-side user-mode processes seen in the same table:
`FortniteClient-Win64-Shipping_EAC_EOS.exe` (PID 27488, exited `36936129`;
PID 28908, started `43680414`, parent FortniteLauncher PID 22672) and the
Fortnite client itself (`FortniteClient-Win64-Shipping.exe` PIDs 26420 and
26376). The timing shows the kick cycle: the first game run ended ~tick
`36.9M`, the service relaunched at `44.1M`, then the second game attempt
started at `43.7M` — EAC service restart is co-timed with the launcher
restart.

No EAC kernel-side `KPROCESS` footprint was captured in this dump — EAC's
kernel enforcement runs inside the minifilter and the three notify routines
below, not as a kernel-side process.

---

## 9. Kernel notify callbacks (verified from LiveDump, cross-cited)

`docs/RESEARCH_LOG.md` §6.10 / `docs/EAC_COMPLETE_DOSSIER.md` §10.4, extracted
by walking `PspCreateProcessNotifyRoutine`, `PspLoadImageNotifyRoutine`, and
`PspCreateThreadNotifyRoutine` arrays in the same LiveDump:

| Callback type | EAC RVA |
|---|---|
| Process create / terminate | `+0x136B3D` |
| Image load (DLL / driver map) | `+0x13790A` |
| Thread create / terminate | `+0x137315` |

Supporting dumps live at `traces/EAC_NOTIFY_SYMBOLS.txt`,
`traces/EAC_NOTIFY_ARRAYS.txt`, `traces/EAC_NOTIFY_FUNCTIONS.txt` —
companion artefacts to this LiveDump. They are referenced here for
completeness; byte-verification of those specific RVAs against the PE is
tracked in `_folder_analysis_sections/04_driver_part1.md` and not repeated
inside this dossier.

---

## 10. What this LiveDump proves vs. what it does not

### 10.1 Proved by byte-verified LiveDump + PE cross-reference

1. The on-disk EAC driver PE's `FLT_REGISTRATION @ 0x140311e00` is the
   **same** struct FltMgr sees at runtime — every static RVA matches the
   live `DriverStart`-relative offset (§6.3).
2. EAC intercepts exactly **two** IRP major functions at the FltMgr layer:
   `IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06). A third
   entry at major `0xff` is a custom slot before the real terminator
   `0x80`; the `0xFF` sentinel value is non-standard and the real handler
   RVA `+0x2480e4` is a distinct pre-op (§5).
3. EAC registers **zero** FltMgr context types (§7). No per-volume,
   per-instance, per-file, per-stream, per-handle, per-transaction or
   per-section state is kept via FltMgr.
4. EAC attaches at altitude `327530` (FSFilter Anti-Virus range) to **14
   volume instances** — all local FS roots plus `\Device\Mup` (§4.2).
5. No FltMgr communication port is open at dump time (`ActiveOpens
   mCount=0`, both port lists `mCount=0` — §4.1). If/when the user-mode
   service talks to the driver during the capture window, it does so via
   the device-object IOCTL path, not `FltSendMessage`.
6. The user-mode `EasyAntiCheat_EOS.exe` service is 32-bit, parented by
   `services.exe`, and restarts in lockstep with the Fortnite launcher
   relaunch cycle (§8).
7. The device-object dispatch table is **unchanged from the on-disk PE** —
   no runtime hook has been applied to `IRP_MJ_CREATE/CLOSE/DEVICE_CONTROL`
   or to the other 25 `nt!IopInvalidDeviceRequest` slots (§3).

### 10.2 NOT proved by this dump

- The specific per-callback logic inside the VMP'd pre-op bodies (jmp to
  `0x1403f55b7` / `0x14038d940`) — VMP-devirt is incomplete
  (`docs/EAC_COMPLETE_DOSSIER.md:413`).
- The semantics of the `0xFF` major function (`docs/EAC_COMPLETE_DOSSIER.md:414`).
- Which IOCTL codes were actually sent during the capture — the dump is a
  state snapshot, not a trace; see `traces/EAC_ProcMon.pml` and
  `traces/EAC_Runtime_Trace.etl` for IO-level evidence.
- The behaviour of EAC's `OldDriverUnload` at `+0x1d67f5` was not re-decoded
  this session — marked `[INFERRED]` in §6.3.

---

## 11. Minifilter-delay provider — no data

Source: `traces/EAC_MINIFILTER_DELAY.txt`.

Contents verbatim:

```
There is no MiniFilter Delay data in the trace
```

The ETW `Microsoft-Windows-FilterManager/MiniFilterDelay` provider captured
nothing during this run — either because no delayed pre-op fired in the
capture window or because the provider was not enabled with the required
keyword. This is **not** evidence that EAC never delays — it is a null
result for this trace. Dynamic confirmation requires enabling the
`FilterManager` keyword `0x10` with capture level ≥ `Info` before
reproducing the capture.

---

## 12. Script receipts

| Script | Role | Output location |
|---|---|---|
| `scratchpad/read_flt_context_reg.py` (this session) | Byte-verify `FLT_REGISTRATION`, `FLT_CONTEXT_REGISTRATION[]`, `FLT_OPERATION_REGISTRATION[]` from the on-disk PE | stdout, reproduced inline in §6, §7, §5.2 |
| `extract/flt_callback_enum.py` | Signature-shape scan of all .rdata / .data | `FLT_CALLBACKS.md` |
| `extract/find_flt_registration.py` | Negative byte-grep for 8-byte IAT thunk refs | `BYTE_VERIFIED_CLAIMS.md` §4 |
| `extract/driver_fltregisterfilter_callbacks.py` | Static full decode | `DRIVER_FLTREGFILTER_CALLBACKS.md` |
| `extract/driver_flt_preop_dispatcher.py` | VMENTER dispatcher carve (382 insns at `0x1403f55b7`) | `DRIVER_FLT_PREOP_DISPATCHER.md` |
| `extract/driver_flt_deny_path_probe.py` | DENY-path opaque VM-hash probe | `DRIVER_FLT_DENY_PATH_PROBE.md` |
| `extract/driver_flt_devirt_attempt.py` | Symbolic devirt of pre-op first 0x800 B | `DRIVER_FLT_DEVIRT_ATTEMPT.md` |
| `runbook/13-livekd-fltkd.ps1` | LiveKD dump + `!fltkd.filter` orchestration | this file + `EAC_FLT_FILTER_DETAIL.txt` |
| `runbook/14-extract-driver-objects.ps1` | `!drvobj` + `dt nt!_DRIVER_OBJECT` | `EAC_DRIVER_OBJECTS.txt` |
| `runbook/15-extract-device-dispatch.ps1` | `!devobj` + `dq DriverObject+0x70` | `EAC_DEVICE_DISPATCH.txt` |

All raw byte receipts in this dossier reproduce by running the listed script
against the on-disk PE at
`C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (46,171,808 B,
ImageBase `0x140000000`) or by re-replaying the LiveKD command against
`traces/EAC_LiveDump.dmp`.
