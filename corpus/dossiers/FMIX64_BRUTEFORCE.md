# EAC Driver fmix64 Name-Hash Brute-Force Recovery

Generated: 2026-12-05 23:16:10

For every name exported by `ntoskrnl.exe` / `fltmgr.sys` / `ndis.sys` / `tcpip.sys` / `wdf01000.sys` / `ci.dll` (as available on the host filesystem), compute each of the candidate hash algorithms below and check against the 1059 unique imm64 candidates extracted by `fmix64_name_hashes.py`.

## Export surface

- `ntoskrnl.exe`: 3070 exports
- `fltmgr.sys`: 268 exports
- `ndis.sys`: 551 exports
- `tcpip.sys`: 0 exports
- `wdf01000.sys`: 0 exports
- `ci.dll`: 10 exports
- **Union**: 3899 unique names

## Driver imm64 target set

1059 unique imm64 candidates loaded before fmix64 M1 byte-sites.

## Hash-algorithm recovery results

### xxhash64(seed=0) — 0 matches

_(no matches)_

### xxhash64(seed=PRIME64_1) — 0 matches

_(no matches)_

### fmix64(xxhash64(n)) — 0 matches

_(no matches)_

### fmix64_m1only(xxhash64(n)) — 0 matches

_(no matches)_

### fnv1a_64(n) — 0 matches

_(no matches)_

### fmix64(fnv1a_64(n)) — 0 matches

_(no matches)_

### fmix64_m1only(fnv1a_64(n)) — 0 matches

_(no matches)_

### crc64(n) — 0 matches

_(no matches)_

### fmix64(crc64(n)) — 0 matches

_(no matches)_

### sha256_first8(n) — 0 matches

_(no matches)_

### fmix64(sha256_first8(n)) — 0 matches

_(no matches)_

### xxhash64_lenpref — 0 matches

_(no matches)_

### sum8_name_bytes — 0 matches

_(no matches)_

### xxhash64_upper — 0 matches

_(no matches)_

### xxhash64_lower — 0 matches

_(no matches)_

## Summary

**Total name→hash matches across all algorithms: 0**

Zero matches → EAC's name hash is either: (a) a custom algorithm not in the candidate set, (b) uses a secret session seed XOR'd before hashing, (c) includes additional transformation (UPPER/LOWER, length-prefix, salt). The 1,059 imm64 candidates remain as the authoritative byte-verified list of what the driver resolves, pending future hash-algorithm reverse engineering.
