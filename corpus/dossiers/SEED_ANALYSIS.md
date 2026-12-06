# EAC VMP Chain Seeds — Every Seed Byte-Extracted and Analyzed

Generated: 2026-11-23 13:29:47

For every devirtualized chain, extracted the imm64 loaded by the `movabs rax, <seed>` instruction at VMENTER+16.  This is the per-chain VMP seed — a 64-bit value unique to each chain that drives its handler keystream.

## driver — 1,703 seeds extracted

- **Total seeds**: 1,703
- **Unique seeds**: 1,703
- **Collision rate**: 0.00%
- **Mean Hamming weight**: 31.97 / 64 (uniform random → 32.0; EAC → 31.97)
- **Byte-level Shannon entropy**: 7.9863 bits/byte (uniform random → 8.0)

**Top-8 high-byte prefix distribution** (uniform random → ~6.7/256 each):

| high-byte | count | % |
|---:|---:|---:|
| 0x38 | 15 | 0.9% |
| 0xf7 | 15 | 0.9% |
| 0x04 | 14 | 0.8% |
| 0x8b | 13 | 0.8% |
| 0x17 | 13 | 0.8% |
| 0x9f | 12 | 0.7% |
| 0xe4 | 12 | 0.7% |
| 0x01 | 12 | 0.7% |

**First 10 seeds** (byte-verified from PE):

- `0x0cb588fdc8c7fd61`
- `0x56024adbd274fa1d`
- `0xebc299430c0dd9b3`
- `0xdc0a78f5b6d5e845`
- `0xd968554d0c6ff34a`
- `0xdee1dbbfbf14c351`
- `0x245c18d9e8190804`
- `0xc16b54338d570354`
- `0x931337eab004355a`
- `0x9e8f572935e3110f`

## bdll — 620 seeds extracted

- **Total seeds**: 620
- **Unique seeds**: 620
- **Collision rate**: 0.00%
- **Mean Hamming weight**: 32.03 / 64 (uniform random → 32.0; EAC → 32.03)
- **Byte-level Shannon entropy**: 7.9618 bits/byte (uniform random → 8.0)

**Top-8 high-byte prefix distribution** (uniform random → ~2.4/256 each):

| high-byte | count | % |
|---:|---:|---:|
| 0x88 | 7 | 1.1% |
| 0x44 | 6 | 1.0% |
| 0x34 | 6 | 1.0% |
| 0x93 | 6 | 1.0% |
| 0xb4 | 6 | 1.0% |
| 0x05 | 6 | 1.0% |
| 0xb0 | 6 | 1.0% |
| 0xdf | 5 | 0.8% |

**First 10 seeds** (byte-verified from PE):

- `0xcde4d5eaba48beb3`
- `0x25821d3629f511eb`
- `0x6bf2e028ff00bbcc`
- `0xdc4e4934960a88f6`
- `0x0ce180bf9093de06`
- `0x482f125bbfe08919`
- `0x8851b7d04565fc1b`
- `0xb8d4479f15fa513a`
- `0x03505598417e027d`
- `0xc75e9dd534c002bb`

## adll — 488 seeds extracted

- **Total seeds**: 488
- **Unique seeds**: 488
- **Collision rate**: 0.00%
- **Mean Hamming weight**: 32.16 / 64 (uniform random → 32.0; EAC → 32.16)
- **Byte-level Shannon entropy**: 7.9604 bits/byte (uniform random → 8.0)

**Top-8 high-byte prefix distribution** (uniform random → ~1.9/256 each):

| high-byte | count | % |
|---:|---:|---:|
| 0x7b | 5 | 1.0% |
| 0x37 | 5 | 1.0% |
| 0xe9 | 5 | 1.0% |
| 0xbd | 5 | 1.0% |
| 0xfe | 5 | 1.0% |
| 0x2f | 5 | 1.0% |
| 0x6c | 5 | 1.0% |
| 0x71 | 4 | 0.8% |

**First 10 seeds** (byte-verified from PE):

- `0x71fff8efb6f67dfe`
- `0x1be0ec439e2cc53e`
- `0xb704653227466b95`
- `0xbc678a3a473667c9`
- `0xcb25a2c591891bd8`
- `0xe41372cd57c505e2`
- `0xa816d8a8fcf668c0`
- `0xa6169e3b9d69b885`
- `0xdcb88609631136ad`
- `0x65d2125ae72e23a0`

