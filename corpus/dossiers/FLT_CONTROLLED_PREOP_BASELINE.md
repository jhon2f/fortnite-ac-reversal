# Controlled FLT pre-op baseline — CREATE and SET_INFORMATION

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**VMENTER:** `0x1403F55B7`  
**Native body reached by the VMP bridge:** `0x140220000..0x140220A91`

## WDK-verified ABI and layout

`extract/tools/flt_layout_check.cpp` compiled and ran against WDK
`10.0.26100.0`. Results:

```text
FLT_CALLBACK_DATA:       Thread=0x08 Iopb=0x10 IoStatus=0x18 RequestorMode=0x50
FLT_IO_PARAMETER_BLOCK:  MajorFunction=0x04 TargetFileObject=0x08
                         TargetInstance=0x10 Parameters=0x18
FLT_RELATED_OBJECTS:     Filter=0x08 Volume=0x10 Instance=0x18 FileObject=0x20
```

The pre-op ABI is `RCX=Data`, `RDX=FltObjects`, `R8=CompletionContext`.
`FLT_PREOP_SUCCESS_WITH_CALLBACK=0`, `FLT_PREOP_SUCCESS_NO_CALLBACK=1`, and
`RequestorMode=1` is UserMode. Earlier reversed-register probes are superseded.
Intentional WDK C4324 padding warnings remain visible in the build log.

## Controlled inputs

`python extract/make_flt_inputs.py` writes 128 KiB argument images with synthetic
pointers for Data.Thread, Iopb, FltObjects, file/instance/filter/volume, and a
completion-context cell. `Data.RequestorMode=UserMode`.

- `extract/flt_create_args.bin`: MajorFunction 0 (`IRP_MJ_CREATE`).
- `extract/flt_set_information_args.bin`: MajorFunction 6 (`IRP_MJ_SET_INFORMATION`).
- `extract/flt_create_clean_nul_args.bin`: CREATE with `\\DosDevices\\NUL`.
- `extract/flt_create_blacklist_winpmem_args.bin`: CREATE with `\\DosDevices\\WinPmem`.

The named cases use WDK-verified `FILE_OBJECT.FileName +0x58` and UNICODE_STRING
layout. Thread was initially omitted; the current generator supplies
`Data.Thread = 0x60000000B000`. This fixture correction is material to native
execution, as shown below.

## Default VM-level result — native bridge skipped

Under VMPLift's default policy, the bridge at `0x14043FA4D` to native
`0x140220000` is skipped with RAX=0. The corrected NUL and WinPmem fixtures then
complete the VMP path with:

```text
RAX = 0 = FLT_PREOP_SUCCESS_WITH_CALLBACK
21 VIP steps; 20/20 operations classified
```

Their newly captured terminal handler `0x1403A9A40` executes 36 instructions and
each passes **8/8** captured-state Unicorn differentials with zero faults:

- `extract/flt_thread_clean_nul_formula.json`
- `extract/flt_thread_blacklist_winpmem_formula.json`
- Logs: `extract/vmplift_flt_default_clean_nul.log` and
  `extract/vmplift_flt_default_blacklist_winpmem.log`

These are **VM execution results under an explicit skipped-native-call policy**,
not proof of the real native filter verdict. The older zero-Thread captures and
formulas remain scoped to their recorded states and are not native verdicts either.

## Native-body execution evidence

Directly executing `0x140220000` with the historical zero-Thread fixture reaches
`0x14022008C: je 0x140220A7B` because `Data.Thread=0`, returning
`1 = FLT_PREOP_SUCCESS_NO_CALLBACK`. Trace:
`extract/flt_native_clean_bridge9.bin.trace.txt`.

With the corrected nonzero Thread fixture, execution passes that gate and reaches:

```text
0x14022011E: call rax -> 0x14014FF6F
```

This is the same native modular-cube wrapper recovered in
`IOCTL_NATIVE_BRIDGES.md`, with the exact proven zero-input tuple. Applying its
execution-verified terminal state allows the FLT body to continue to:

```text
0x140220160: call r8; R8 = 0xDDEBBF487D80118B
```

That target is outside the driver image. Execution therefore stops at the native
bridge handler with 11 classified operations, not a valid pre-op return. NUL and
WinPmem behave identically through this boundary; logs:
`extract/vmplift_flt_shared_clean_nul.log` and
`extract/vmplift_flt_shared_blacklist_winpmem.log`.

The direct native-body experiment is not left enabled as the default policy.
Rebuilt default runs still complete 21 VIP steps / 20 classified operations and
return zero under the documented skip. The generic register-form model for the
proven modular-cube wrapper is retained.

## Native deny surface — static byte/arithmetic proof

The 542-instruction native body contains two direct writes to
`Data.IoStatus.Status` at `0x1402207B4` and `0x140220977`. For the captured native
salt `0xF8E94F06A52290BC`, the EAC mixer produces key `0x73C74E3961200D24`, and
both sites compute:

```text
(low32(key) * 0xE42A71A3) XOR 0xF51D41CE = 0xC0000022
```

Installed WDK `shared/ntstatus.h:2391` defines that value as
`STATUS_ACCESS_DENIED`. Each write is guarded by a preceding native-helper result
comparison equivalent to `helper_eax == 1`:

```text
0x140220799 / 0x14022079D: (eax ^ saved_dword) == 0x129D5F25
0x140220961 / 0x140220963: (helper_eax ^ saved_dword) == 0x129D5F25
```

The saved dword is `0x129D5F24`, so the comparison is true exactly for helper
result 1. On the first examined branch, `0x14022042F..0x140220436` computes 4;
`0x14022044C` saves it, or the zero-cell branch reaches `0x140220565: mov ebp,eax`
with the same value. WDK `km/fltKernel.h:1812-1820` defines ordinal 4 as
`FLT_PREOP_COMPLETE`. The common tail returns EBP at `0x140220A7B`.

This proves a native **ACCESS_DENIED write plus COMPLETE path**, not the helper's
internal trigger or that a live operation reached it. The second write has the
same helper-result predicate and reloads the saved pre-op status; no broader
path equivalence is assumed.

`python extract/probe_flt_native_deny.py` verifies the exact instructions,
offsets, constants, and arithmetic: **30/30 checks PASS**. Machine evidence:
`extract/flt_native_deny_probe.json`.

## Closed static linkage to protected name policy

Both deny-helper calls resolve to the current name-policy outer body
`0x1400AC77B`. Its concrete second argument from this FLT caller is
`0xD12725A2E287F656`, producing outer key `0xD30CB2405AF28BC7` and scaled gate
value `0x0F599196`. Therefore:

- protected callback result **1** satisfies the keyed gate;
- result 2 does not;
- the gated path calls native helper `0x1400AD108` and produces outer result **1**;
- outer result 1 satisfies the FLT deny predicate, leading to the documented
  ACCESS_DENIED/COMPLETE surface.

This resolves the previously runtime-keyed helper for this caller and closes the
static callback→outer→FLT-deny chain. `extract/probe_flt_name_policy_chain.py`
verifies **29/29** byte/formula checks. It remains static/captured-key evidence,
not a live ban or file-deny event. See `NAME_POLICY_OUTER_CURRENT.md`.

## Scope and next requirement

The deny status and pre-op completion constants are now statically recovered, but
no live deny trigger or blacklist-name predicate has been established. The
identical synthetic NUL/WinPmem results are a bounded negative only. Dynamic
activation requires same-epoch native arguments and valid resolver/table state,
or a live FltMgr trace. Do not repeat the exact name pair as new coverage or call
either VM-level zero result a native allow decision.

## Reproduction

Set the MinGW runtime directory on `PATH`, then for either named fixture:

```powershell
$env:VMP_ARG0 = "0x600000002000"  # Data at the original pre-op ABI
$env:VMP_ARG1 = "0x600000001000"  # FltObjects
$env:VMP_ARG2 = "0x600000009000"  # CompletionContext cell
$env:VMP_INIT_IMAGE = "extract/flt_create_clean_nul_args.bin"
$env:VMP_CAPTURE_INDEX = "18"
$env:VMP_CAPTURE_PATH = "extract/flt_thread_clean_nul_terminal.bin"
vmp-lift.exe devirt EasyAntiCheat_EOS.sys --vmenter 0x1403F55B7 --max-handlers 100
python extract/lift_captured_handler.py `
  --entry 0x1403A9A40 --final-jmp 0x140001000 --next-reg rax `
  --state extract/flt_thread_clean_nul_terminal.bin --input-offset 0 `
  --expected-next 0 --output extract/flt_thread_clean_nul_formula.json
```

Use the WinPmem fixture and corresponding capture/output paths for the second case.
