# EAC — 31 all-binary shared 64-bit constants (classified)

**10 known standard CRT/math constants, 20 mystery EAC-specific constants.**

Standard constants are present in all 3 virtualized binaries because MSVC CRT division helpers + hash primitives are inlined into every binary.

The 20 mystery constants are EAC-specific obfuscation multipliers that appear in all 3 virtualized binaries — strong evidence of shared TU compilation (already confirmed by 103 byte-identical cross-binary function matches in `CROSS_BINARY_CODE_SHARING.md`).

---

## Known standard constants

- `0x0101010101010101` — byte-replicate (strcmp vectorization)
- `0x01ffffffffffffff` — low-57-bit mask
- `0x03ffffffffffffff` — low-58-bit mask
- `0x07ffffffffffffff` — low-59-bit mask
- `0x0fffffffffffffff` — low-60-bit mask
- `0x3fffffffffffffff` — IEEE-754 significand mask
- `0x6666666666666667` — MSVC division magic for /10
- `0x7fffffffffffffff` — IEEE-754 positive-infinity mask
- `0x8000000000000000` — sign bit mask
- `0xaaaaaaaaaaaaaaab` — MSVC division magic for /3

## Mystery EAC-specific constants (candidates for obf multipliers)

- `0x15ae6a6d1916ad31`
- `0x1909b722f2c34f59`
- `0x2b6aba2ac6d2b331`
- `0x32b76491ad5511c9`
- `0x34e76e8da4bab51d`
- `0x395924527749c8d1`
- `0x495aacb71d65c65d`
- `0x497369529ddb2ccb`
- `0x5132995b16464a29`
- `0x5ced52e3989d3637`
- `0x6733b15155b65195`
- `0x688e32e3b466dd19`
- `0x68925ba35569c99d`
- `0x8e652a65aad6e6dd`
- `0x918bb94e725a55b5`
- `0x91a3a568eb46891d`
- `0x9c599d5a2d9ac9db`
- `0xb92d24e9c45cad45`
- `0xc95c52ea5cdb5ceb`
- `0xe2571c958eba5523`

## Single-binary characteristic constants

- `0xff51afd7ed558ccd` (MurmurHash3 fmix64 m1) — driver + a.dll (hash-dispatch API resolver)
- `0x94d049bb133111eb` (splitmix64 m2) — b.dll only (pointer-obf multiplier)
- `0xcbf29ce484222325` (FNV-1a offset) — b.dll only (single-site)
- `0x9e3779b185ebca87` (xxHash64 PRIME1) — b.dll only (xxHash64 module)

## b.dll + a.dll SHARED — 4,769 constants

The strongest cross-binary code-sharing evidence. b.dll and a.dll share 4,769 obf-constant occurrences that the driver does NOT have. Combined with the 103 byte-identical function matches in `CROSS_BINARY_CODE_SHARING.md`, this proves b.dll and a.dll share a massive amount of compiled code (likely the in-process scanner library TU).

## Confidence

- Byte-match counts: **high** (regex on `movabs` opcodes with fixed byte-suffix)
- Standard-constant identification: **high** (well-documented math constants)
- Mystery-constant interpretation: **medium** (most are likely obf multipliers)
