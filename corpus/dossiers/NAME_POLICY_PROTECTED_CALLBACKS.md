# Current Name-Policy Protected Callbacks

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Current-build table and targets

The older public delegate RVAs do not apply to this build. The current
41-record table is reacquired at RVA `0x3276F0`, stride `0x90`; every
record's SHA1(UTF-16LE extension) is recomputed and matched.

| Delegate class | Current stub | Current VMENTER | Native helper | Extensions |
|---|---:|---:|---:|---|
| common | `0x140247665` | `0x1403FAC0C` | `0x1400AA3DD` | png, zip, jpg, jpeg, mp4, avi, gz |
| db | `0x1402476A0` | `0x1404764B2` | `0x1400AA488` | `db` |
| txt | `0x1402476D8` | `0x14039F2CF` | `0x1400AA816` | `txt` |
| empty | `0x140247713` | `0x1403C7ADA` | `0x1400AB5CC` | no extension |

Native classes verified directly in the current table:

- `0x1400AA3CE` — `bmp`, `dll`, `exe`, `lnk`; returns 1 iff mapped access
  intersects `0x10116`, otherwise 2.
- `0x1400AA482` — 27 rows return 1 unconditionally: `7z`, `pptx`, `doc`,
  `docx`, `mpg`, `ppt`, `xlsx`, `xls`, `py`, `pyc`, `c`, `cpp`, `h`, `hpp`,
  `js`, `html`, `htm`, `bat`, `cmd`, `hta`, `vbe`, `vbs`, `wsf`, `wsc`,
  `wsh`, `scr`, `msi`.

## Recovered return predicates

All runs use mapped native objects for all four argument positions and
mapped access `0x10116`. The native helpers execute; no skipped helper
return is used as evidence.

| Callback | Result 1 | Result 2 |
|---|---|---|
| common, db, txt | `NameInfo.NamesParsed & 0x8` | bit clear |
| empty | not observed | every tested input |

Outer dataflow proves arg0 is the original NameInfo pointer: R15=R8 at entry,
saved at `[rsp+0x38]`, then passed via RSI/RCX at `0x1400ACD21`. Therefore
`word(arg0+2)` is the WDK `NamesParsed` field, not an unknown flags word.
Arg1 is normalized access, arg2 is record+0x20; arg3 is the outer sixth
native argument and its higher-level type is not assumed.

Tested flag values: `0,1,2,4,8,0xA,0x10,0x18,0x20,0xFFFF`.
Adjacent bits `4/0x10/0x20` return 2; `0x18` returns 1, proving the `0x8`
mask rather than a loose nonzero test. Changing mapped access `0` vs
`0x10116` did not alter these callback returns.

The dword at `arg3+0x10` is read and incremented, but initial values
`0,1,0x80000000,0xFFFFFFFF` do not change the callback result.

## Resolved outer consumer and current record layout

For the recovered FLT caller, callback 1 passes the concrete keyed gate and
produces outer result 1; result 2 does not. The helper is `0x1400AD108`, and
outer result 1 satisfies the native FLT ACCESS_DENIED predicate. See
`NAME_POLICY_OUTER_CURRENT.md` and `FLT_CONTROLLED_PREOP_BASELINE.md`. This
is static/captured-key proof, not a live activation claim.

`extract/verify_name_policy_records.py` verifies all 41 current callback
assignments and helper-relative record mutations (61/61 checks). Current
record fields include callback +0x18, read/mutation counters +0x28/+0x2C,
deny-helper count +0x34, retained name fields +0x38/+0x3A/+0x40, snapshot
area +0x48, process-age field +0x88, and original access +0x8C. Outer R14
is the record base; helper RDI=record+0x20. Counter increments are exactly 1
for the recovered FLT key. Machine results: `extract/name_policy_records_current.json`.

## Reproduce

`python extract/probe_name_callbacks.py` runs all 56 cases and asserts the
predicate for every result. Logs: `extract/name_callback_matrix/`; machine
results: `extract/name_callback_field_results.json`. Run
`python extract/verify_name_policy_records.py` for the current record/layout proof.
