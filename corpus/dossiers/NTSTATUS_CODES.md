# EAC NTSTATUS Code References

Generated: 2026-11-23 14:47:56

4-byte little-endian scan of every PE for NTSTATUS codes in the 0xC0000000–0xC0010000 range (common error codes).  Counted at aligned offsets only; some hits will be coincidental 4-byte data.

## Totals

| binary | total NTSTATUS hits | distinct codes |
|---|---:|---:|
| driver | 869 | 318 |
| bdll | 374 | 166 |
| adll | 277 | 231 |
| eossdk | 196 | 86 |
| launcher | 92 | 38 |
| svc | 24 | 17 |

## Top-30 most-referenced NTSTATUS codes across EAC (with annotation)

| code | total hits | known name |
|---|---:|---|
| `0xc0000000` | 194 |  |
| `0xc000d980` | 147 |  |
| `0xc000da80` | 55 |  |
| `0xc000fde3` | 48 |  |
| `0xc000d180` | 35 |  |
| `0xc000db80` | 35 |  |
| `0xc00044d0` | 23 |  |
| `0xc0000001` | 21 | STATUS_UNSUCCESSFUL |
| `0xc00044c8` | 21 |  |
| `0xc00041ff` | 20 |  |
| `0xc0000124` | 16 |  |
| `0xc00044f0` | 16 |  |
| `0xc00044ff` | 16 |  |
| `0xc000ffff` | 16 |  |
| `0xc00041d8` | 15 |  |
| `0xc00044d8` | 13 |  |
| `0xc00041c8` | 13 |  |
| `0xc0000005` | 12 | STATUS_ACCESS_VIOLATION |
| `0xc000c000` | 12 |  |
| `0xc000b941` | 11 |  |
| `0xc0001cd1` | 11 |  |
| `0xc000d020` | 10 |  |
| `0xc0004406` | 10 |  |
| `0xc00041f0` | 10 |  |
| `0xc00041d0` | 9 |  |
| `0xc00044f8` | 9 |  |
| `0xc000e281` | 9 |  |
| `0xc0002484` | 9 |  |
| `0xc000b841` | 8 |  |
| `0xc000c820` | 8 |  |

## Integrity / signature / hash NTSTATUS hits

| binary | STATUS_INVALID_IMAGE_HASH (0xC000028A) | STATUS_SIGNATURE_MISMATCH (0xC000028D) | STATUS_INVALID_SIGNATURE (0xC00002BF) | STATUS_HASH_NOT_PRESENT (0xC0000602) | STATUS_INTEGRITY_FAILED (0xC0000A3C) | STATUS_INVALID_IMAGE_HASH (0xC0000428) |
|---|---:|---:|---:|---:|---:|---:|
| driver | 0 | 0 | 0 | 0 | 0 | 0 |
| bdll | 0 | 0 | 0 | 0 | 0 | 0 |
| adll | 0 | 0 | 0 | 0 | 0 | 0 |
| eossdk | 0 | 0 | 0 | 0 | 0 | 0 |
| launcher | 0 | 0 | 0 | 0 | 0 | 0 |
| svc | 0 | 0 | 0 | 0 | 0 | 0 |

