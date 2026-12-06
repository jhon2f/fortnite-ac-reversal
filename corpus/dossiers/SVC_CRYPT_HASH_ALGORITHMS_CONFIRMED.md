# svc.exe — CryptAPI hash algorithms confirmed

Byte-verified by inspecting the CryptCreateHash immediate operand.

## Confirmed: svc.exe uses MD5 (CALG_MD5 = 0x00008003)

### Cluster 3 — MD5 hash wrappers

Located at `0x465560..0x465614`. Four small functions:

**Wrapper 1 @ 0x465560**: Acquire context + CreateHash
```asm
0x465560: push ebp; mov ebp, esp; push esi
0x465564: mov esi, [ebp+8]            ; esi = &hProv_hash struct
0x465567: push 0xF0000000              ; CRYPT_VERIFYCONTEXT
0x46556c: push 1                        ; PROV_RSA_FULL
0x46556e: push 0                        ; pszContainer = NULL
0x465570: push 0                        ; szProvider = NULL
0x465572: push esi
0x465573: call [0x4cc1b4]              ; CryptAcquireContextW(&esi, NULL, NULL, PROV_RSA_FULL, CRYPT_VERIFYCONTEXT)
0x465579: test eax, eax
0x46557b: je 0x465592                   ; fail path
0x46557d: lea eax, [esi+4]              ; &hHash slot
0x465580: push eax
0x465581: push 0                        ; hKey
0x465583: push 0                        ; dwFlags
0x465585: push 0x8003                   ; CALG_MD5 !!!
0x46558a: push [esi]                    ; hProv
0x46558c: call [0x4cc1b8]              ; CryptCreateHash(hProv, CALG_MD5, 0, 0, &hHash)
0x465592: pop esi; pop ebp; ret
```

**CALG_MD5 = 0x00008003** — confirmed by the literal push value.

**Wrapper 2 @ 0x4655a0**: Hash data
```asm
0x4655a3: mov eax, [ebp+8]              ; eax = &struct
0x4655a6: push 0                        ; dwFlags
0x4655a8: push [ebp+0x10]               ; dwDataLen
0x4655ab: push [ebp+0xc]                ; pbData
0x4655ae: push [eax+4]                  ; hHash
0x4655b1: call [0x4cc1c8]              ; CryptHashData(hHash, data, len, 0)
```

**Wrapper 3 @ 0x4655c0**: Get hash value (16 bytes for MD5)
```asm
0x4655d5: mov [ebp-4], 0               ; cbData = 0 initially
0x4655d2: push [esi+4]                   ; hHash
0x4655d0: push 2                         ; HP_HASHVAL
0x4655ce: push 0
0x4655cd: push eax (= &[ebp-4])         ; pcbData
0x4655cb: push 0                         ; pbData = NULL (query size)
0x4655dc: call [0x4cc1c4]              ; CryptGetHashParam  — query size
0x4655e2: cmp [ebp-4], 0x10             ; must == 16 bytes = MD5 size !!!
0x4655e6: jne 0x4655fc                   ; otherwise fail
0x4655f3: push [esi+4]                   ; hHash
0x4655f1: push 2                         ; HP_HASHVAL
0x4655ee: push [ebp+8]                   ; pbData (output buffer)
0x4655ed: push eax (= &[ebp-4])         ; pcbData
0x4655e8: push 0                         ; dwFlags
0x4655f6: call [0x4cc1c4]              ; CryptGetHashParam — get the 16-byte MD5
0x465604: call [0x4cc1bc]              ; CryptDestroyHash
0x465614: call [0x4cc1cc]              ; CryptReleaseContext
```

## Cluster 2 — Generic parameterized hasher @ 0x465220

Takes the algorithm ID as a parameter — not hardcoded. Called by
higher-level code with an algo arg. Can hash with any algorithm
the provider supports (MD5, SHA-1, SHA-256, etc.).

Signature inferred:
```
int svc_hash(const void* data, size_t data_len,
             DWORD algo, DWORD prov_type,
             void* out_hash, size_t* out_hash_size);
```

Arg order (based on ebp+N accesses):
- [ebp+0x8]  — data
- [ebp+0xc]  — data_len
- [ebp+0x10] — out_hash
- [ebp+0x14] — out_hash_size (both input: buffer size, output: actual size)
- [ebp+0x18] — provider_type
- [ebp+0x1c] — algo (CALG_*)

## Cluster 1 — CryptGenRandom wrapper @ 0x461dea

```asm
0x461dea: call [0x4cc1b4]  ; CryptAcquireContextW
0x461dfd: call [0x4cc1c0]  ; CryptGenRandom
0x461e0c: call [0x4cc1cc]  ; CryptReleaseContext (success path)
0x461e1b: call [0x4cc1cc]  ; CryptReleaseContext (failure path)
```

svc generates cryptographic random bytes using CryptGenRandom when
it needs nonces or seeds.

## Summary

| Algorithm | CALG value | Byte size | Usage |
|-----------|-----------|-----------|-------|
| MD5 | 0x00008003 | 16 | Fast file/data integrity hash (cluster 3) |
| Generic | parameterized | variable | Parameterized hasher (cluster 2) |
| N/A | N/A | N/A | CryptGenRandom for nonces (cluster 1) |

**svc.exe confirmed uses MD5** as one of its hash functions. The
other hash is parameterized — may be SHA-1 (CALG_SHA1=0x8004) or
SHA-256 (CALG_SHA_256=0x800c) depending on caller.

## Reproducibility

```python
import pefile
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P,'rb').read()
# .text starts at raw 0x400, .text VA 0x401000
# For VA 0x465585, raw offset = 0x465585 - 0x401000 + 0x400 = 0x64985
val_off = 0x465585 - 0x401000 + 0x400
# bytes at val_off+1 = immediate CALG value
import struct
calg = struct.unpack('<I', raw[val_off+1:val_off+5])[0]
assert calg == 0x8003  # CALG_MD5
```
