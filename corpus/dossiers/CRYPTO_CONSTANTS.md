# EAC Crypto Constants — byte-grep across every PE

Generated: 2026-11-23 13:09:44

Byte-grep of every well-known crypto constant across every EAC PE.  Each row is a raw-byte match of a known pattern in an on-disk binary.  No interpretation, no inference — just needle-matching.

## Summary

| constant | total hits | binaries with hits | note |
|---|---:|---|---|
| `MurmurHash3 fmix64 M1` | 1176 | driver | fmix64 first magic (0xff51afd7ed558ccd) |
| `Curve25519 base point (first 8 bytes)` | 355 | adll, bdll, driver, eossdk, launcher, svc | Curve25519 base scalar 9 — weak needle, high false-positive |
| `xxHash32 PRIME1` | 170 | bdll, eossdk | xxHash32 PRIME1 (0x9e3779b1) |
| `SHA-256 K[0..7]` | 10 | adll, bdll, driver, eossdk, launcher | FIPS 180-4; proves SHA-256 implementation present |
| `SHA-256 initial H[0..7]` | 7 | adll, bdll, driver, eossdk | FIPS 180-4; may appear as a const or built on stack |
| `SHA-512 K[0..3]` | 5 | adll, bdll, driver, eossdk, launcher | SHA-512 round constants |
| `xxHash64 PRIME2` | 5 | bdll | xxHash64 PRIME2 |
| `CRC32 reflected table[0..3]` | 4 | driver, eossdk, launcher | zlib / PNG CRC32 reflected polynomial table |
| `xxHash64 PRIME1` | 4 | bdll | xxHash64 PRIME1 (0x9e3779b185ebca87); most common |
| `SHA-1 initial H[0..4]` | 3 | adll, bdll, driver | SHA-1 — also used by MD4/MD5 variants |
| `NIST P-256 Gx first 16 bytes` | 3 | driver, eossdk, launcher | secp256r1 base point X |
| `Zlib static codes prefix` | 3 | eossdk | zlib fixed Huffman table seed — weak, often data |
| `AES inv S-box (first 16 bytes)` | 2 | eossdk, launcher | AES inverse S-box |
| `xxHash64 PRIME3` | 1 | bdll | xxHash64 PRIME3 |
| `ChaCha20 'expand 32-byte k'` | 1 | eossdk | ChaCha20/Salsa20 state initializer |

## Per-constant hits

### `MurmurHash3 fmix64 M1` (1176 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x9eb3` | `0x14000aab3` | `..text` |
| driver | `0xa9bb` | `0x14000b5bb` | `..text` |
| driver | `0xaa87` | `0x14000b687` | `..text` |
| driver | `0xaebe` | `0x14000babe` | `..text` |
| driver | `0xaf31` | `0x14000bb31` | `..text` |
| driver | `0xafdc` | `0x14000bbdc` | `..text` |
| driver | `0xdef4` | `0x14000eaf4` | `..text` |
| driver | `0xe0b7` | `0x14000ecb7` | `..text` |
| driver | `0xe2d3` | `0x14000eed3` | `..text` |
| driver | `0xe664` | `0x14000f264` | `..text` |
| driver | `0xe71f` | `0x14000f31f` | `..text` |
| driver | `0xe9e8` | `0x14000f5e8` | `..text` |
| driver | `0xeaa3` | `0x14000f6a3` | `..text` |
| driver | `0xede7` | `0x14000f9e7` | `..text` |
| driver | `0xef94` | `0x14000fb94` | `..text` |
| driver | `0xf04f` | `0x14000fc4f` | `..text` |
| driver | `0xf0fe` | `0x14000fcfe` | `..text` |
| driver | `0x11ab8` | `0x1400126b8` | `..text` |
| driver | `0x126ed` | `0x1400132ed` | `..text` |
| driver | `0x12906` | `0x140013506` | `..text` |
| driver | `0x146b8` | `0x1400152b8` | `..text` |
| driver | `0x147ee` | `0x1400153ee` | `..text` |
| driver | `0x152f2` | `0x140015ef2` | `..text` |
| driver | `0x153ad` | `0x140015fad` | `..text` |
| driver | `0x1544b` | `0x14001604b` | `..text` |
| driver | `0x15507` | `0x140016107` | `..text` |
| driver | `0x159ae` | `0x1400165ae` | `..text` |
| driver | `0x16246` | `0x140016e46` | `..text` |
| driver | `0x164a9` | `0x1400170a9` | `..text` |
| driver | `0x172fc` | `0x140017efc` | `..text` |
| driver | `0x175d7` | `0x1400181d7` | `..text` |
| driver | `0x17744` | `0x140018344` | `..text` |
| driver | `0x187cc` | `0x1400193cc` | `..text` |
| driver | `0x19183` | `0x140019d83` | `..text` |
| driver | `0x19792` | `0x14001a392` | `..text` |
| driver | `0x19df1` | `0x14001a9f1` | `..text` |
| driver | `0x1a035` | `0x14001ac35` | `..text` |
| driver | `0x1a3bb` | `0x14001afbb` | `..text` |
| driver | `0x1a5a9` | `0x14001b1a9` | `..text` |
| driver | `0x1ba1b` | `0x14001c61b` | `..text` |
| driver | `0x1bccf` | `0x14001c8cf` | `..text` |
| driver | `0x1bf4c` | `0x14001cb4c` | `..text` |
| driver | `0x1c096` | `0x14001cc96` | `..text` |
| driver | `0x1c355` | `0x14001cf55` | `..text` |
| driver | `0x1ce09` | `0x14001da09` | `..text` |
| driver | `0x1d069` | `0x14001dc69` | `..text` |
| driver | `0x1d8bb` | `0x14001e4bb` | `..text` |
| driver | `0x1e6a4` | `0x14001f2a4` | `..text` |
| driver | `0x1ead9` | `0x14001f6d9` | `..text` |
| driver | `0x1f278` | `0x14001fe78` | `..text` |

_(…+1126 more)_

### `Curve25519 base point (first 8 bytes)` (355 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x28d895` | `0x14028ee95` | `..rdata` |
| driver | `0x2b450a` | `0x1402b5b0a` | `..rdata` |
| driver | `0x2b4517` | `0x1402b5b17` | `..rdata` |
| driver | `0x2b4524` | `0x1402b5b24` | `..rdata` |
| driver | `0x2b4531` | `0x1402b5b31` | `..rdata` |
| driver | `0x2b457f` | `0x1402b5b7f` | `..rdata` |
| driver | `0x2b458c` | `0x1402b5b8c` | `..rdata` |
| driver | `0x2b4599` | `0x1402b5b99` | `..rdata` |
| driver | `0x2b48bf` | `0x1402b5ebf` | `..rdata` |
| driver | `0x2b48cc` | `0x1402b5ecc` | `..rdata` |
| driver | `0x2b48d9` | `0x1402b5ed9` | `..rdata` |
| driver | `0x2b4927` | `0x1402b5f27` | `..rdata` |
| driver | `0x2b4934` | `0x1402b5f34` | `..rdata` |
| driver | `0x2b4975` | `0x1402b5f75` | `..rdata` |
| driver | `0x2b4982` | `0x1402b5f82` | `..rdata` |
| driver | `0x2b49d0` | `0x1402b5fd0` | `..rdata` |
| driver | `0x2b4a1e` | `0x1402b601e` | `..rdata` |
| driver | `0x2b4a6c` | `0x1402b606c` | `..rdata` |
| driver | `0x2b4aba` | `0x1402b60ba` | `..rdata` |
| driver | `0x2b4c74` | `0x1402b6274` | `..rdata` |
| driver | `0x2b4c8e` | `0x1402b628e` | `..rdata` |
| driver | `0x2b4d5e` | `0x1402b635e` | `..rdata` |
| driver | `0x2b4d6b` | `0x1402b636b` | `..rdata` |
| driver | `0x2b4d9f` | `0x1402b639f` | `..rdata` |
| driver | `0x2b4dac` | `0x1402b63ac` | `..rdata` |
| driver | `0x2b4de0` | `0x1402b63e0` | `..rdata` |
| driver | `0x2b4ded` | `0x1402b63ed` | `..rdata` |
| driver | `0x2b4e21` | `0x1402b6421` | `..rdata` |
| driver | `0x2b4e2e` | `0x1402b642e` | `..rdata` |
| driver | `0x2b513a` | `0x1402b673a` | `..rdata` |
| driver | `0x2b517b` | `0x1402b677b` | `..rdata` |
| driver | `0x2b51bc` | `0x1402b67bc` | `..rdata` |
| driver | `0x2b51fd` | `0x1402b67fd` | `..rdata` |
| driver | `0x2b5224` | `0x1402b6824` | `..rdata` |
| driver | `0x2b5231` | `0x1402b6831` | `..rdata` |
| driver | `0x2b523e` | `0x1402b683e` | `..rdata` |
| driver | `0x2b864b` | `0x1402b9c4b` | `..rdata` |
| driver | `0x2b867f` | `0x1402b9c7f` | `..rdata` |
| driver | `0x2b86b3` | `0x1402b9cb3` | `..rdata` |
| driver | `0x2b86e7` | `0x1402b9ce7` | `..rdata` |
| driver | `0x2b8701` | `0x1402b9d01` | `..rdata` |
| driver | `0x2b871b` | `0x1402b9d1b` | `..rdata` |
| driver | `0x2b874f` | `0x1402b9d4f` | `..rdata` |
| driver | `0x2b8769` | `0x1402b9d69` | `..rdata` |
| driver | `0x2b8783` | `0x1402b9d83` | `..rdata` |
| driver | `0x2b87b7` | `0x1402b9db7` | `..rdata` |
| driver | `0x2b8bc7` | `0x1402ba1c7` | `..rdata` |
| driver | `0x2b8bfb` | `0x1402ba1fb` | `..rdata` |
| driver | `0x2b8c63` | `0x1402ba263` | `..rdata` |
| driver | `0x2b8cff` | `0x1402ba2ff` | `..rdata` |

_(…+305 more)_

### `xxHash32 PRIME1` (170 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| bdll | `0x23e4f8` | `0x18023f0f8` | `..text` |
| bdll | `0x23e6fa` | `0x18023f2fa` | `..text` |
| bdll | `0x23e8e6` | `0x18023f4e6` | `..text` |
| bdll | `0x23e989` | `0x18023f589` | `..text` |
| bdll | `0x2405d4` | `0x1802411d4` | `..text` |
| bdll | `0x24065d` | `0x18024125d` | `..text` |
| bdll | `0x240929` | `0x180241529` | `..text` |
| bdll | `0x2409dd` | `0x1802415dd` | `..text` |
| bdll | `0x240c6c` | `0x18024186c` | `..text` |
| bdll | `0x240c75` | `0x180241875` | `..text` |
| bdll | `0x240d04` | `0x180241904` | `..text` |
| bdll | `0x240d41` | `0x180241941` | `..text` |
| bdll | `0x241073` | `0x180241c73` | `..text` |
| bdll | `0x24109a` | `0x180241c9a` | `..text` |
| bdll | `0x241161` | `0x180241d61` | `..text` |
| bdll | `0x242cfc` | `0x1802438fc` | `..text` |
| bdll | `0x242d05` | `0x180243905` | `..text` |
| bdll | `0x242d94` | `0x180243994` | `..text` |
| bdll | `0x242dd1` | `0x1802439d1` | `..text` |
| bdll | `0x243103` | `0x180243d03` | `..text` |
| bdll | `0x24312a` | `0x180243d2a` | `..text` |
| bdll | `0x2431f1` | `0x180243df1` | `..text` |
| bdll | `0x244d52` | `0x180245952` | `..text` |
| bdll | `0x244de2` | `0x1802459e2` | `..text` |
| bdll | `0x2453ef` | `0x180245fef` | `..text` |
| bdll | `0x2453fd` | `0x180245ffd` | `..text` |
| bdll | `0x245557` | `0x180246157` | `..text` |
| bdll | `0x247824` | `0x180248424` | `..text` |
| bdll | `0x247876` | `0x180248476` | `..text` |
| bdll | `0x2479cb` | `0x1802485cb` | `..text` |
| bdll | `0x247a93` | `0x180248693` | `..text` |
| bdll | `0x247e52` | `0x180248a52` | `..text` |
| bdll | `0x247f0b` | `0x180248b0b` | `..text` |
| bdll | `0x248110` | `0x180248d10` | `..text` |
| bdll | `0x24833e` | `0x180248f3e` | `..text` |
| bdll | `0x2484df` | `0x1802490df` | `..text` |
| bdll | `0x248848` | `0x180249448` | `..text` |
| bdll | `0x248978` | `0x180249578` | `..text` |
| bdll | `0x248f68` | `0x180249b68` | `..text` |
| bdll | `0x248f79` | `0x180249b79` | `..text` |
| bdll | `0x249046` | `0x180249c46` | `..text` |
| bdll | `0x24b520` | `0x18024c120` | `..text` |
| bdll | `0x24bff4` | `0x18024cbf4` | `..text` |
| bdll | `0x24c010` | `0x18024cc10` | `..text` |
| bdll | `0x24c149` | `0x18024cd49` | `..text` |
| bdll | `0x24efb0` | `0x18024fbb0` | `..text` |
| bdll | `0x24f831` | `0x180250431` | `..text` |
| bdll | `0x24f885` | `0x180250485` | `..text` |
| bdll | `0x24fa79` | `0x180250679` | `..text` |
| bdll | `0x24fc9f` | `0x18025089f` | `..text` |

_(…+120 more)_

### `SHA-256 K[0..7]` (10 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x2d94a0` | `0x1402daaa0` | `..rdata` |
| driver | `0x311d00` | `0x140313300` | `..rdata` |
| bdll | `0x2e7120` | `0x1802e8120` | `..rdata` |
| bdll | `0x2f2b40` | `0x1802f3b40` | `..rdata` |
| adll | `0xf53c0` | `0x1800f69c0` | `..rdata` |
| adll | `0x17eab62` | `0x1817ec962` | `..data` |
| eossdk | `0x66e5d0` | `0x18066f1d0` | `..text` |
| eossdk | `0x684cd0` | `0x1806858d0` | `..text` |
| eossdk | `0x691720` | `0x180692320` | `..text` |
| launcher | `0x3245c0` | `0x1403251c0` | `..rdata` |

### `SHA-256 initial H[0..7]` (7 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x311bb8` | `0x1403131b8` | `..rdata` |
| bdll | `0x293240` | `0x180294240` | `..rdata` |
| bdll | `0x2e55f0` | `0x1802e65f0` | `..rdata` |
| bdll | `0x2e67a0` | `0x1802e77a0` | `..rdata` |
| bdll | `0x2f09c0` | `0x1802f19c0` | `..rdata` |
| adll | `0xf2950` | `0x1800f3f50` | `..rdata` |
| eossdk | `0x1b71290` | `0x181b73290` | `..rdata` |

### `SHA-512 K[0..3]` (5 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x311e00` | `0x140313400` | `..rdata` |
| bdll | `0x2eb3f0` | `0x1802ec3f0` | `..rdata` |
| adll | `0xf7b10` | `0x1800f9110` | `..rdata` |
| eossdk | `0x69d110` | `0x18069dd10` | `..text` |
| launcher | `0x3246c0` | `0x1403252c0` | `..rdata` |

### `xxHash64 PRIME2` (5 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| bdll | `0x23e4d2` | `0x18023f0d2` | `..text` |
| bdll | `0x23e663` | `0x18023f263` | `..text` |
| bdll | `0x23e6e7` | `0x18023f2e7` | `..text` |
| bdll | `0x23e880` | `0x18023f480` | `..text` |
| bdll | `0x23e97b` | `0x18023f57b` | `..text` |

### `CRC32 reflected table[0..3]` (4 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x2fcc90` | `0x1402fe290` | `..rdata` |
| eossdk | `0x1b79940` | `0x181b7b940` | `..rdata` |
| eossdk | `0x1d1ec10` | `0x181d20c10` | `..rdata` |
| launcher | `0x331a70` | `0x140332670` | `..rdata` |

### `xxHash64 PRIME1` (4 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| bdll | `0x23e4f4` | `0x18023f0f4` | `..text` |
| bdll | `0x23e6f6` | `0x18023f2f6` | `..text` |
| bdll | `0x23e8e2` | `0x18023f4e2` | `..text` |
| bdll | `0x23e985` | `0x18023f585` | `..text` |

### `SHA-1 initial H[0..4]` (3 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x311b84` | `0x140313184` | `..rdata` |
| bdll | `0x2f4194` | `0x1802f5194` | `..rdata` |
| adll | `0xf7140` | `0x1800f8740` | `..rdata` |

### `NIST P-256 Gx first 16 bytes` (3 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| driver | `0x2ff5c1` | `0x140300bc1` | `..rdata` |
| eossdk | `0x1b33574` | `0x181b35574` | `..rdata` |
| launcher | `0x327424` | `0x140328024` | `..rdata` |

### `Zlib static codes prefix` (3 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| eossdk | `0x1a96af4` | `0x181a98af4` | `..rdata` |
| eossdk | `0x1aa7814` | `0x181aa9814` | `..rdata` |
| eossdk | `0x1aa7f14` | `0x181aa9f14` | `..rdata` |

### `AES inv S-box (first 16 bytes)` (2 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| eossdk | `0x1b3ab30` | `0x181b3cb30` | `..rdata` |
| launcher | `0x3241d0` | `0x140324dd0` | `..rdata` |

### `xxHash64 PRIME3` (1 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| bdll | `0x23e9dc` | `0x18023f5dc` | `..text` |

### `ChaCha20 'expand 32-byte k'` (1 hits)

| binary | file offset | VA | section |
|---|---|---|---|
| eossdk | `0x694080` | `0x180694c80` | `..text` |

