# Section-sync `0x800000` arithmetic disposition

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

`extract/audit_section_sync_cap_arithmetic.py` passes **12/12 checks**.

## Verdict

All three known immediate `0x800000` candidates are rolling-hash/bitfield
operations, not an 8 MiB cumulative-read cap. There are zero direct
`cmp ... 0x800000` instructions.

| Site | Exact arithmetic role |
|---|---|
| `0x1407B67A6` | Shift `0x25`, mask 7, scaled add, `and 0x800000`, OR, comparison-derived carry, shift `0x28`, multiply |
| `0x14136FACA` | Shift `0xB`, `and 0x800000`, OR, comparison-derived carry, shift `0x18`; rolling-key material |
| `0x14173F0F4` | Shift `0x25`, mask 7, scaled add, `and 0x800000`, OR, comparison-derived carry, shift `0x28` |

The comparisons feed carry bits into later arithmetic rather than returning a
read-length verdict. The first and third sites share the same hash sequence;
the second is another bitfield/key-mixing sequence.

Therefore the older cumulative 8 MiB cap claim is **refuted for all known
candidates**, not merely unverified. No alternative cap is inferred. The native
section-sync deny/no-deny behavior remains separately verified in
`SECTION_SYNC_CAP_EVIDENCE.md`.
