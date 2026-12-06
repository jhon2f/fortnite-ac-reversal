# EAC — crypto constant locations across all binaries (byte-verified)

## Constants found

| Constant | Hex (LE) | driver | b.dll | a.dll | svc |
|----------|----------|--------|-------|-------|-----|
| SHA-256 K[0] (0x428a2f98) | `98 2f 8a 42` | 3 | 3 | 3 | 0 |
| FNV-1a prime64 (0x100000001b3) | `b3 01 00 00 00 01 00 00` | 3 | 1 | 0 | 0 |
| xxHash64 PRIME64_1 (0x9e3779b185ebca87) | `87 ca eb 85 b1 79 37 9e` | 0 | 4 | 0 | 0 |
| xxHash64 PRIME64_2 (0xc2b2ae3d27d4eb4f) | `4f eb d4 27 3d ae b2 c2` | 0 | 5 | 0 | 0 |
| AES Rcon (0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80) | — | 2 | 0 | 2 | 0 |
| CRC32 poly (0xEDB88320) | `20 83 b8 ed` | 1 | 0 | 0 | 0 |

**svc has NONE of these** because it uses Microsoft CryptoAPI (which
hides the constants inside advapi32/bcrypt system DLLs).

## Driver SHA-256 locations

```
0x1402daaa0: K-table (data section) — preceded by SubBytes identity 03020100...
0x140313300: K-table instance #2
0x140313404: INTERLEAVED K-table (K[0], K[2], K[1], K[3], ...) for SHA-NI
```

The driver has TWO SHA-256 implementations:
1. Standard K-table for software SHA-256
2. Interleaved K-table for SHA-NI hardware instructions (sha256rnds2)

## b.dll SHA-256 locations

```
0x1802e8120: Standard K-table + SubBytes identity
0x1802ec3f4: K-table instance #2
0x1802f3b40: K-table instance #3
```

b.dll has 3 SHA-256 K-tables — likely software + SHA-NI + a third
variant for a different context.

## b.dll xxHash64 implementation

**9 constant literals clustered in `0x18023f000..0x18023f600`:**

PRIME64_1 instances:
- `0x18023f0f4` — likely `movabs r12, 0x9e3779b185ebca87`
- `0x18023f2f6`
- `0x18023f4e2`
- `0x18023f585`

PRIME64_2 instances:
- `0x18023f0d2`
- `0x18023f263`
- `0x18023f2e7`
- `0x18023f480`
- `0x18023f57b`

This is a COMPLETE xxHash64 implementation in b.dll. The constants are
embedded directly as `movabs rN, imm64` instructions inside the hash
function body.

Confirms b.dll uses xxHash64 as one of its hash algorithms (likely for
fast file/buffer fingerprinting).

## Driver FNV-1a

Found at 3 sites. Combined with earlier hashdb analysis showing
MurmurHash3 fmix64 being used, the driver has BOTH:
- MurmurHash3 fmix64 (for API hash dispatch, 1,176 call sites)
- FNV-1a (for another purpose — possibly string hashing)

## AES Rcon (driver + a.dll)

2 sites in each. Suggests AES key schedule is present. Driver likely
uses AES for some kernel-side crypto (perhaps IOCTL payload crypto,
or TPM command encryption). a.dll has it for its pre-flight data
exchange with b.dll.

## Observations

- **No overlap between binaries**: the crypto implementations are
  independent per binary (consistent with the separately-compiled
  model we already proved)
- **driver is the most crypto-rich**: SHA-256, FNV-1a, AES, CRC32
- **b.dll specializes**: SHA-256, FNV-1a, **xxHash64**
- **a.dll is minimal**: SHA-256, AES (likely just key derivation)
- **svc defers to the OS**: all crypto goes through CryptoAPI

## Reproducibility

```python
import re
raw_driver = open('EasyAntiCheat_EOS.sys','rb').read()
# SHA-256 K[0] locations
for m in re.finditer(b'\x98\x2f\x8a\x42', raw_driver):
    print(hex(m.start()))
# -> three offsets corresponding to VAs 0x1402daaa0, 0x140313300, 0x140313404
```
