# `ErrRpt_*` writer-surface audit

`extract/audit_errrpt_writer_surface.py` passes **35/35 checks** over eight
binaries, including the current collected setup binary
`B8F03456397D455A63AC36593ACC5463FE99287B4088A141B3CB59BE54C901F6`.

## Verdict

No direct `ErrRpt_*` writer was recovered from the visible code surface. This
is a bounded negative result—not proof that no writer exists. VMP-computed
pointers, runtime-generated names, and dynamically resolved APIs remain outside
this static xref result.

## Direct name/xref surface

| Binary | `ErrRpt_*` names | Direct xrefs | Result |
|---|---:|---:|---|
| driver | 0 | 0 | no direct name surface |
| bdll | 0 | 0 | no direct name surface |
| adll | 25 | 25 | all in reader block `0x18007EF0C..0x18007F4EE` |
| svc | 25 | 25 | all in reader block `0x407B22..0x408135` |
| EOSSDK | 0 | 0 | no direct name surface |
| launcher | 0 | 0 | no direct name surface |
| usermode stub | 0 | 0 | no direct name surface |
| collected setup | 21 | 21 | all in reader block `0x407B92..0x4080AF` |

Each present name has exactly one direct xref in its binary. The prior claim
that adll's string block itself proves persistence is retracted: the block is a
reader sequence.

## Visible `RegSetValueExW` calls

The visible calls in svc and setup write other values:

- svc `0x425300`: REG_BINARY TPM quote-key path.
- svc `0x42CB65`: REG_SZ `ProductsInstalled`.
- setup `0x41C5A5`: REG_BINARY quote-key path.
- setup `0x42265E`: REG_SZ `ProductsInstalled`.

None has an `ErrRpt_*` value-name operand. adll has no static
`RegSetValueExW` import/name; its registry calls are dynamically resolved.

## Registry-view convergence

adll is x64 and explicitly opens
`Software\Wow6432Node\EasyAntiCheat_EOS`. svc is x86 and opens
`Software\EasyAntiCheat_EOS`; on x64 Windows the WOW64 registry redirector
maps that access to the 32-bit `Wow6432Node` view. Thus the two reader paths
target the same physical 32-bit registry location on the tested architecture.

Source: [Microsoft — 32-bit and 64-bit Application Data in the Registry](https://learn.microsoft.com/en-us/windows/win32/sysinfo/32-bit-and-64-bit-application-data-in-the-registry).

## Consequence

`SVC_ERROR_REPORT_STATE.md` remains authoritative for the 25-value reader and
state ABI. Writer identity, write timing, and provenance of opaque Info fields
remain unresolved and require runtime write tracing or recovery of the
dynamic/VMP writer path.
