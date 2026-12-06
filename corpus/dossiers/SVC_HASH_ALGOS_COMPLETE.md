# svc.exe — hash algorithm inventory (COMPLETE, byte-verified)

Confirmed via CryptCreateHash algorithm literals.

## Two hash wrapper functions

### MD5 wrapper @ 0x4618e0

```asm
0x4618e0: push ebp
0x4618e1: mov ebp, esp
0x4618e3: push 0x8003        ; CALG_MD5
0x4618e8: push 1              ; PROV_RSA_FULL
0x4618ea: push [ebp+0x14]
0x4618ed: push [ebp+0x10]
0x4618f0: push [ebp+0xc]
0x4618f3: push [ebp+8]
0x4618f6: call 0x465220      ; → generic hasher
0x4618fb: add esp, 0x18
0x4618fe: xor eax, eax
0x461900: pop ebp
0x461901: ret
```

C signature (inferred): `svc_md5(void* data, size_t len, void* out, size_t* out_len)`

### SHA-256 wrapper @ 0x461910

```asm
0x461910: push ebp
0x461911: mov ebp, esp
0x461913: push 0x800c        ; CALG_SHA_256
0x461918: push 0x18          ; PROV_RSA_AES (24)
0x46191a: push [ebp+0x14]
0x46191d: push [ebp+0x10]
0x461920: push [ebp+0xc]
0x461923: push [ebp+8]
0x461926: call 0x465220      ; → generic hasher
0x46192b: add esp, 0x18
0x46192e: xor eax, eax
0x461930: pop ebp
0x461931: ret
```

C signature (inferred): `svc_sha256(void* data, size_t len, void* out, size_t* out_len)`

## Generic hasher @ 0x465220

Parameterized function that takes algo + provider as args. Full CryptoAPI
sequence:

1. `CryptAcquireContextW(&hProv, NULL, NULL, prov_type, CRYPT_VERIFYCONTEXT)`
2. `CryptCreateHash(hProv, algo, 0, 0, &hHash)`
3. `CryptHashData(hHash, data, len, 0)`
4. `CryptGetHashParam(hHash, HP_HASHSIZE=4, &size, &four, 0)` — query
5. `CryptGetHashParam(hHash, HP_HASHVAL=2, buf, &size, 0)` — retrieve
6. `CryptDestroyHash(hHash)`
7. `CryptReleaseContext(hProv, 0)`

Error handling: returns status at each step, cleans up on failure.

## CALG_* values confirmed by byte literal

| CALG | Value | Byte location |
|------|-------|---------------|
| CALG_MD5 | 0x00008003 | Immediate in `push 0x8003` at 0x4618e3 |
| CALG_SHA_256 | 0x0000800c | Immediate in `push 0x800c` at 0x461913 |

Both values match Microsoft's public `wincrypt.h` definitions:
- `CALG_MD5 = (ALG_CLASS_HASH | ALG_TYPE_ANY | ALG_SID_MD5) = 0x8000 | 0 | 3 = 0x8003`
- `CALG_SHA_256 = 0x8000 | 0 | 0xC = 0x800C`

## Provider types

| Provider | Value | Usage |
|----------|-------|-------|
| PROV_RSA_FULL | 1 | MD5 wrapper (legacy provider supports MD5) |
| PROV_RSA_AES | 24 (0x18) | SHA-256 wrapper (AES provider supports SHA-256) |

Microsoft's docs:
- PROV_RSA_FULL = 1 (default CSP, includes legacy algos like MD5, SHA-1)
- PROV_RSA_AES = 24 (modern CSP, includes AES and SHA-2 family)

## Standalone MD5 alternative impl @ 0x465560..0x465614

In addition to the parameterized hasher at 0x465220, svc has a
dedicated hardcoded MD5 implementation at:

| VA | Role |
|----|------|
| 0x465560 | MD5 CryptAcquire + CreateHash (CALG_MD5 literal) |
| 0x4655a0 | MD5 HashData wrapper |
| 0x4655c0 | MD5 GetHashValue wrapper (16-byte check) |

This is an alternative faster code path for MD5 specifically — the
caller doesn't pay the parameterization overhead.

## Random bytes @ 0x461dea

CryptGenRandom-based nonce generator. Standard CryptoAPI sequence
with just these two APIs (plus acquire/release). Used for crypto
nonces, challenge values, salt bytes, etc.

## Summary

svc.exe hash capabilities:
- **MD5** (via generic wrapper + dedicated impl)
- **SHA-256** (via generic wrapper)
- **Cryptographic random** (via CryptGenRandom)

No SHA-1, no MD4, no custom hash (via CryptAPI). svc uses standard
Microsoft CSP providers.

## Reproducibility

```python
import pefile
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P,'rb').read()
# For VA to raw: raw_off = VA - 0x401000 + 0x400
# Check MD5 literal at 0x4618e3 + 1 (after push opcode):
assert int.from_bytes(raw[0x4618e3 - 0x401000 + 0x400 + 1:
                          0x4618e3 - 0x401000 + 0x400 + 5], 'little') == 0x8003
# Check SHA256 literal at 0x461913 + 1:
assert int.from_bytes(raw[0x461913 - 0x401000 + 0x400 + 1:
                          0x461913 - 0x401000 + 0x400 + 5], 'little') == 0x800c
```
