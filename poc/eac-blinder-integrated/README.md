# `eac-blinder-integrated` — kernel forensic-channel research notes

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Driver `EasyAntiCheat_EOS.sys` TimeDateStamp `0x6AFBE7DD` = 2026-11-20 20:06:21 UTC. `FortniteClient-Win64-Shipping_EAC_EOS.exe` signed 2026-11-26.

**Scope.** This directory holds historical PoC source from an earlier research cycle that modelled kernel-side artifact channels an EAC-adjacent telemetry pipeline inspects (PiDDBCacheTable, MmUnloadedDrivers, CI hash buckets, ETW ring buffers, `PsLoadedModuleList`), plus kernel-callback and ETW-TI surfaces. The notes below describe **what channels exist and what EAC's driver reads from them**, framed for defensive reverse engineering under DMCA §1201(f) / EU Directive 2009/24/EC Art. 5(3)/6 interoperability. The in-tree C source is kept for structural reference only; the directory also contains stale pre-built `.sys` artefacts that must not be committed (see `.gitignore`).

See `LEGAL_INTEROP_FRAMING.md` at repo root for the research purpose and publication boundary.

> **Stale-content review in progress.** The file-by-file narrative below carries forward prior-cycle terminology (orchestrator codenames, "counter-hook" phrasing). Those are being reframed as "channel observations" / "callback-order observations" in the current audit pass; the underlying byte anchors remain accurate per the corpus sections cited.

---

## What EAC's local telemetry reads (byte-anchored)

The four local artefact channels a kernel-resident anti-cheat can mine for driver-load evidence, each cited to the corpus section that byte-verified it:

| Channel | Corpus anchor | Defensive note |
|-|-|-|
| `PiDDBCacheTable` (RTL_AVL + ERESOURCE) | Windows internals; ETW-TI reads indirectly via load-image notify | Records every driver image hash the loader has seen this boot. |
| `MmUnloadedDrivers` (50-slot ring) | Windows internals | Survives driver unload. 50-entry LRU. |
| `ci!g_KernelHashBucketList` (SHA1/SHA256/SHA384) | Windows CI internals | Code-integrity-side mirror of load events. |
| ETW Kernel-Logger / ETW-TI ring buffers | `DETECTION_etwti_surface.md` | EAC subscribes; events persist until ring wraps. |
| `PsLoadedModuleList` | Windows internals | Walkable at any time by a kernel driver. |

EAC's static driver-walker scan (documented via the signature DB — cycle 1 G004, `SIG_DB_RECORD_FORMAT.md`) has **41 sub-patterns across 19 outer parent records**, with **28/41 landing in sections tagged `PAGE`/`PAGEKD` of `ntoskrnl.exe`**. The historical "24-rule" figure in older community notes is refuted — the actual record count is 19 outer / 41 nested sub-patterns.

Driver cert chain, live cycle 3:

- Leaf: `Epic Games Inc.`, THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, NotBefore 2026-02-02, NotAfter 2029-02-01. HSM-backed EV CS key, one key signs all six Epic PEs.
- Chain: leaf → `DigiCert G4 CodeSigning CA1` → `DigiCert Trusted Root G4`. CAB-F OID `2.23.140.1.3`.
- TSA: `DigiCert Timestamp Responder 2026 1`.
- Any older note claiming the current signer is `EasyAntiCheat Oy` is **byte-refuted**; that legacy cert is only still carried (via timestamped countersignature) on `EasyAntiCheat_EOS_Setup.exe`, which expired 2026-10-29. The `CA11` intermediate string previously reported in community dumps is an ASN.1 string-adjacency artifact — the real intermediate CN is `Anti-Cheat Integrity Intermediate CA1`.

---

## Driver minifilter: decoy observation (defensive)

Per cycle 2 G009 (`DECOY_fltmgr_major_ff.md`):

- `FLT_REGISTRATION` at `0x140311e00` (Size `0x70`, Version `0x203`).
- `OperationRegistration` at `0x1403122f0` (4 × `0x20` entries).
- The "custom major = `0xFF`" entry is **index 2** (VA `0x140312330`, file-offset `0x310d30`).
- `0xFF` PreOp VA is **`0x1402480e4`** (not `0x24809A` — the latter is the `CREATE` / `SET_INFO` stub at indices 0/1).
- Verdict: **decoy / honeypot**. A 6,464-line devirtualised trace of the body at `0x14038d940` (VMENTER seed `0xc16b54338d570354`) shows **zero FLT-ABI touches** — no `PCFLT_CALLBACK_DATA` reads, no `FltGet*`, no `IRP_MJ` compare, no string compare. `FltMgr` never dispatches `MJ=0xFF` in V203; the handler is unreachable at runtime and exists to attract analyst attention.

**This is a defensive RE finding:** reviewers should not spend cycles reversing the `0xFF` body — the detection is elsewhere.

---

## Driver load-config / mitigation inventory (cycle 3 live)

- `DllCharacteristics` = `0x01E0`: `HIGH_ENTROPY_VA` + `DYNAMIC_BASE` + `FORCE_INTEGRITY` + `NX_COMPAT`. `GUARD_CF` not set. `WDM_DRIVER` not set.
- Load-config: `GuardFlags=0x100` (`IMAGE_GUARD_RF_INSTRUMENTED`), `GuardCFFunctionCount=0` — CFG target table absent, CFG not enforced.
- Only static import: `FLTMGR.SYS!FltRegisterFilter`. All other resolution happens through the VMProtect unpack stub.
- `.pdata`: 5,602 `RUNTIME_FUNCTION` records (1,405 no-handler / 4,094 EHANDLER / 69 EHANDLER|UHANDLER / 34 CHAININFO); all 4,163 exception-carrying `UNWIND_INFO` route through one `__C_specific_handler`-shape stub at `0x1400479f8` (cycle 1 G029).

---

## Service / registry observations (cycle 3 live)

- `EasyAntiCheat_EOSSys` kernel service does **not** exist in the registry at rest — the `.sys` is loaded transiently via `NtLoadDriver` at game launch.
- User-mode service `EasyAntiCheat_EOS`: `WIN32_OWN_PROCESS`, 32-bit (`WOW64=0x14C`), `DEMAND_START`, `LocalSystem`. `PROTECTION_LEVEL=NONE` (not PPL), `SERVICE_SID_TYPE=NONE`, `RequiredPrivileges` empty, `FailureActions` empty, default inherited ACL (not hardened).
- SCM SDDL carries a non-default `(A;;RPWPRC;;;WD)` ACE granting `Everyone` `SERVICE_START`+`SERVICE_STOP`+`READ_CONTROL` — this is why the Epic Launcher can start the service without a UAC prompt.
- Persistent anchors at `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS`:
  - `ErrRpt_LastInitInfo1 = 0xFFFFF80674450000` (last driver kernel VA, survives reboot).
  - `ErrRpt_LastInitInfo2 = 0x02C57000` (loaded image size).
  - `Attestation\QuoteKeyStatus = 0x2` (TPM AIK provisioned), `QuoteKeyStatusCode = 0x0` (`TPM_RC_SUCCESS`).
- `AppCompatCache` (Win11 10ts format, 567 entries) is a passive `SYSTEM`-readable cross-reboot evidence surface EAC can mine at next launch.

---

## Historical in-tree file inventory

Source layout, kept for reference while the directory is under publication review:

```
poc/eac-blinder-integrated/
├── blinder.h           shared types, EAC target symbols, scrub-needle list
├── main.c              DriverEntry orchestration + IOCTL dispatch
├── forensic_scrub.c    PiDDB / MmUnloaded / ci-hash / ETW-ring observations
├── dkom_hide.c         PsLoadedModuleList-unlink pattern (public rootkit RE)
├── nt_hooks.c          VM-read inline-hook pattern (callback-order study)
├── ob_callback.c       ObRegisterCallbacks altitude 395000 (callback-order)
├── etwti.c             ETW-TI provider observation
├── vad_filter.c        MiLocateVad surface notes
├── utils.c             kernel API resolution + caller identity
├── loader_example.c    user-mode IOCTL harness
├── build.bat           WDK 10 + VS 2022 build script
└── README.md           this file
```

The `.sys` artefacts and `thread_test.c` / `null_entry.c` / `strip_pdata.py` helpers in this directory are build residue and must not be committed — see root `.gitignore`.

---

## Stale / unverified claims pulled from older community notes

The following items are carried from earlier community research and **have not been re-verified against the cycle-1/2/3 corpus**. They are listed here, not asserted:

- The specific pattern-scan signatures for `PiDDBCacheTable`, `MmUnloadedDrivers`, `ci.dll` internals, and `EtwpDebuggerData` — these rotate across Windows builds and the per-build table in `forensic_scrub.c` has not been re-checked for the current OS cumulative. *[unverified against current corpus — carried over from prior community notes]*
- `MiLocateVad` prologue pattern in `vad_filter.c`. *[unverified against current corpus — carried over from prior community notes]*
- Residual-leak surface list (TPM PCR 7, HVCI-off requirement, Defender cloud telemetry) — these are generic Windows platform facts, not EAC-byte-anchored; they remain plausible but out of scope for this repo's byte-verification cycle.

Section heads referring to "counter-hook subsystems" in the C source are prior-cycle terminology; current audit framing is "callback-order observations" and "artifact-channel enumeration." The source files have not yet been re-captioned.

---

## See also

- [`../../docs/02-kernel-driver.md`](../../docs/02-kernel-driver.md) — EAC driver internals, current cycle.
- `SIG_DB_RECORD_FORMAT.md` (repo root docs) — 41-sub-pattern / 19-record signature DB layout.
- `DECOY_fltmgr_major_ff.md` — the `0xFF` major-function decoy write-up.
- `LIVE_DRIVER_PE_REFINGERPRINT.md` — cycle 3 fingerprint capture.
- `LEGAL_INTEROP_FRAMING.md` — DMCA §1201(f) / EU 2009/24/EC Art. 5(3)/6 scope.

---

**Status:** under re-framing. New entries to this README should be byte-cited to a corpus dossier and must stay within the defensive-RE boundary. No evasion walkthroughs, no "launch and cheat" instructions, no bypass recipes.
