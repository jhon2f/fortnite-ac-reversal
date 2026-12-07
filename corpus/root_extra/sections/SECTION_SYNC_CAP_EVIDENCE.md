# Section-sync native verdicts and 8 MiB cap boundary

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Native operation verified

`run_flt(..., major_function=0x80)` executes the current native policy for
`IRP_MJ_ACQUIRE_FOR_SECTION_SYNCHRONIZATION` with controlled Data/NameInfo and
explicit handle/gate/OS models:

- Protected `dll`: `FLT_PREOP_COMPLETE (4)` and `STATUS_ACCESS_DENIED (0xC0000022)`,
  counters `[0,1]`.
- Unknown non-Startup: `FLT_PREOP_SUCCESS_NO_CALLBACK (1)` and status 0,
  counters `[0,0]`.

This confirms section-sync deny/no-deny behavior, not a read-size cap.

## 8 MiB claim remains unverified

A complete Capstone scan of executable sections found exactly three instructions
with immediate `0x800000`:

| Address | Instruction | PDATA parent |
|---|---|---|
| `0x1407B67A6` | `and eax, 0x800000` | unnamed VMP handler |
| `0x14136FACA` | `and r12d, 0x800000` | unnamed VMP handler |
| `0x14173F0F4` | `and ebx, 0x800000` | unnamed VMP handler |

There are **zero direct `cmp ... 0x800000` instructions** in executable code.
These are bit tests, not proof of an 8 MiB cumulative-read comparison. The older
"byte-sourced 8 MiB cap" wording therefore overstates the current evidence.

Reproduce with `python extract/audit_section_sync_cap.py` (6/6 PASS). Machine
evidence: `extract/section_sync_cap_audit.json`.

**Arithmetic update:** `extract/audit_section_sync_cap_arithmetic.py` passes
12/12 checks and refutes all three known candidates as rolling-hash/bitfield
operations. Comparisons feed carry bits into later key arithmetic, not a read-
length verdict. The older cumulative cap claim is therefore refuted for all
known candidates; no alternative cap is inferred. See
`SECTION_SYNC_CAP_ARITHMETIC.md`.
