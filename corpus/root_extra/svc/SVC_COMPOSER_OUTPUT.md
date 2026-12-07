# svc error-report composer output

Source: `EasyAntiCheat_EOS.exe` SHA-256
`0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`.
`extract/audit_svc_composer_output.py` passes **43/43 checks**.

## Correction

The older `0x24-byte work-item` interpretation is retracted. At `0x4257A0`,
`add eax,0x24` is part of a heap-block cleanup path. The actual outer iterator
is advanced by `add eax,0x50` at `0x4257B6`; the composer also destroys and
appends elements with a `0x50` stride.

## Call boundary

Service event processor `0x425570`:

1. Calls `0x407A00` to populate the local error-report state.
2. Initializes a vector at local `+0xAC` (begin/end/capacity all zero).
3. Calls composer `0x40A9C0` with six stack arguments:
   - arg0: state `+0x00` elapsed value, capped at `0x05265C00`
   - arg1: zero
   - arg2/arg3: state `+0x10`, `ErrRpt_LastInitInfo1` low/high dwords
   - arg4: state `+0x18`, `ErrRpt_LastInitInfo2`
   - arg5: output vector at local `+0xAC`
4. Requires AL nonzero, then iterates output begin to the saved end snapshot.

The complete 25-value `0x407A00` state map and exact handoff are byte-verified
in `SVC_ERROR_REPORT_STATE.md` (100/100 checks).

## Record layout (`0x50` bytes)

| Offset | Size | Byte-proven source / role |
|---:|---:|---|
| `+0x00` | 8 | qword copied from composer local `+0x28` |
| `+0x08` | 4 | dword copied from composer local `+0x30` |
| `+0x0C` | `0x18` | MSVC x86 `std::string` |
| `+0x24` | `0x10` | four-dword scalar block copied from composer local `+0x4C` |
| `+0x34` | `0x18` | MSVC x86 `std::string` containing CPUID-derived `%s:%X:%X` text |
| `+0x4C` | 4 | tail/padding slot; direct append does not initialize it |

The destructor at `0x40CFD0` independently confirms strings beginning at
`+0x0C` and `+0x34`: it frees/resets only those two `std::string` objects.

## CPUID text

The composer executes CPUID leaf 1, then leaf 0, stores vendor registers in
order, derives family/model fields from leaf 1, and formats the second string
with `%s:%X:%X`. This is client CPU identification data, not a detection rule.

## Consumer

The `0x50`-record vector is consumed by `0x425570`. One completed outer
iteration invokes numeric event dispatcher `0x413440` once at `0x4267A8`.
The complete 23-ID-plus-default map remains in `SVC_EVENT_ID_MAP_CURRENT.md`.

## Boundary

This recovers the composer's output ABI and corrects the record stride. It does
not recover every parsed input field, bind a driver/bdll detection to an event,
or prove a server-side sanction. The historical pipe/IOCTL candidate rankings
remain leads only.
