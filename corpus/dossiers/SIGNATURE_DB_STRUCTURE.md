# Signature DB Structure Analysis

**Location:** `.rdata 0x1402DD020..0x140312850` (219,184 bytes)

## Structure

The DB contains fixed-size 64-byte records with the following layout:

```
Offset  Size  Description
0x00    4     Flag/count (01 00 00 00 or 02 00 00 00)
0x04    8     Hash-like value (unique per record)
0x0C    4     Size/length field (0x2C, 0x3F, 0x28, etc.)
0x10    16    Zeros
0x20    4     Repeated marker (CE 8E BF 31 or B0 8E 5D 1F)
0x24    4     Flag (01 00 00 00)
0x28    4     Flag (01 00 00 00)
0x2C    4     Another hash/value
0x30    16    Zeros
```

## Observations

- Records are 64 bytes aligned.
- Two marker types observed: `CE 8E BF 31` (earlier records) and `B0 8E 5D 1F` (later records).
- Hash values are unique per record — likely fmix64 or similar signature hashes, not raw signature bytes.
- Size fields vary (0x2C, 0x3F, 0x28, 0x4D, 0x26, 0x16, 0x11, 0x10, 0x0F, 0x13).
- No obvious length-prefixed signature blobs.

## Next Steps for Attribution

1. Compute candidate hash algorithm (fmix64?) on known signature patterns.
2. Match computed hashes against DB entries.
3. Identify which marker type corresponds to which detection category.

**Status:** Structure documented. Attribution requires hash algorithm identification and pattern matching.
