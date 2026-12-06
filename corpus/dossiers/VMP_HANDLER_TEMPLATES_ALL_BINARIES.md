# EAC - VMP handler template variants across all 3 binaries

Byte-verified strict template matching. 4 variants identified:

- **A**: 65-byte single-write, long-base (4-byte base slot)
- **B**: 62-byte single-write, short-base (1-byte signed base slot)
- **C**: 80-byte double-write, long-base (not observed)
- **D**: 80-byte double-write, short-base (1-byte signed base slot)

## Handler counts per binary

| Binary | A (65B, long-base) | B (62B, short-base) | D (80B, double) | Total |
|---|---|---|---|---|
| driver | 10752 | 0 | 0 | 10752 |
| bdll | 0 | 6018 | 772 | 6790 |
| adll | 782 | 0 | 0 | 782 |

## Observations

- **driver**: exclusively variant A (long-base, slot 0x0c0)
- **b.dll**: variants B + D (short-base, slot 0x50)
- **a.dll**: variant A (long-base)

The binary-specific encoding is driven by the fit of the base slot into a signed byte:
- driver base 0x0c0 = 192 (requires 32-bit encoding)
- b.dll base 0x50 = 80 (fits in signed byte, uses 1-byte encoding)
- a.dll base 0x190 = 400 (requires 32-bit)

MSVC instruction selection chooses the smallest encoding.

### driver / variant A: 10752 handlers, 6077 unique K3

### bdll / variant B: 6018 handlers, 3239 unique K3

### bdll / variant D: 772 handlers, 465 unique K3

### adll / variant A: 782 handlers, 238 unique K3
