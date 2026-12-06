# svc.exe — cryptographic provider function table

Byte-verified via on-disk data section + disassembly.

## Discovery

Function pointer table at VA `0x4b5780..0x4b5880` in `.rdata`. This is
svc's crypto operation vtable, referencing:
- Schannel (Windows SSL/TLS SSPI package)
- MD5 hash functions
- SHA-256 hash functions
- Base64 alphabet string

## Table contents (byte-exact)

| Offset | Value | Meaning |
|--------|-------|---------|
| 0x4b5780 | 0x14e | Header marker (decimal 334) |
| 0x4b5784 | 0x0 | — |
| 0x4b5788 | 0x8 | — |
| 0x4b578c | 0x4c1268 | ptr → ASCII string `"schannel"` |
| 0x4b5790 | 0x6 | — |
| 0x4b5794 | 0x48 | 72 (block size?) |
| 0x4b5798 | 0x461d90 | fn ptr (success-check) |
| 0x4b579c | 0x461da0 | fn ptr (JMP thunk) |
| 0x4b57a0 | 0x461db0 | fn ptr (string formatter) |
| 0x4b57a4 | 0x440cb0 | fn ptr |
| 0x4b57a8 | 0x461a40 | fn ptr |
| 0x4b57ac | 0x461990 | fn ptr (array indexer) |
| 0x4b57b0 | 0x461dd0 | fn ptr |
| 0x4b57b4 | 0x440d40 | fn ptr |
| 0x4b57b8 | 0x461970 | fn ptr |
| 0x4b57bc | 0x461950 | fn ptr |
| 0x4b57c0 | 0x461940 | fn ptr (dereference chain) |
| 0x4b57c4 | 0x4619d0 | fn ptr |
| 0x4b57c8 | 0x439b50 | fn ptr |
| 0x4b57cc | 0x461a00 | fn ptr |
| 0x4b57d0 | 0x440d00 | fn ptr |
| 0x4b57d4 | 0x440d00 | fn ptr (same — maybe pair) |
| 0x4b57d8 | 0x43d9d0 | fn ptr |
| 0x4b57dc | 0x440d40 | fn ptr |
| **0x4b57e0** | **0x4618e0** | **MD5 wrapper** (parameterized hasher with CALG_MD5) |
| **0x4b57e4** | **0x461910** | **SHA-256 wrapper** (parameterized hasher with CALG_SHA_256) |
| 0x4b57e8 | 0x465560 | MD5 acquire (CryptAcquire + CryptCreateHash with CALG_MD5) |
| 0x4b57ec | 0x4655a0 | MD5 HashData wrapper |
| 0x4b57f0 | 0x4655c0 | MD5 GetHashValue wrapper |
| 0x4b57f4 | 0x8 | Block size? |
| 0x4b57f8 | 0x10 | **16 (MD5 output size)** |
| 0x4b57fc | 0x465560 | MD5 acquire (duplicate) |
| 0x4b5800 | 0x4655a0 | MD5 HashData (duplicate) |
| 0x4b5804 | 0x4655c0 | MD5 GetHashValue (duplicate) |
| 0x4b5808 | 0x8 | 8 bytes |
| 0x4b580c | 0x40 | 64 bytes (block size) |
| 0x4b5810 | 0x10 | 16 (MD5 output again) |
| 0x4b5814 | 0x0 | pad |
| **0x4b5818** | ASCII | **Base64 alphabet starts here** |

## Base64 alphabet @ 0x4b5818

```
"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
```

64 characters + null padding. Standard base64 encoding alphabet.
Confirms svc performs base64 encode/decode operations.

Consequence: svc exchanges data that needs to be base64-encoded for
transport — likely credentials, challenge values, encoded blobs
exchanged over the TCP/UDP endpoint.

## "schannel" string @ 0x4c1268

The Windows SSL/TLS Schannel provider name, passed to SSPI APIs like
`AcquireCredentialsHandleW` or `InitializeSecurityContextW`. Confirms
svc performs TLS handshakes.

## Function roles (sampled disasm)

**0x461d90** — Success-check wrapper:
```asm
call 0x4698e0      ; inner function
neg eax
sbb eax, eax       ; eax = 0 if eax was 0, else -1
inc eax            ; eax = 1 if was 0, else 0
ret
```
Converts "non-zero return" to "returned 1", "zero return" to "returned 0"
— i.e. a boolean negation.

**0x461da0** — Pure JMP thunk to 0x469950 (likely aligned-trampoline).

**0x461db0** — String formatter / inline printf:
```asm
push 0x4c1274      ; format string ptr (adjacent to "schannel" at 0x4c1268)
push [ebp+0xc]     ; arg
push [ebp+8]       ; arg
call 0x44af50      ; _snprintf-like
```

**0x461990** — Array of 72-byte structs indexed by [ebp+0xc]:
```asm
mov eax, [ebp+0xc]
add eax, 0x46       ; +70
shl eax, 4          ; *16
add eax, [ebp+8]
cmp byte ptr [eax+0xc], 0   ; check structure byte
```

**0x461940** — 3-level dereference chain:
```asm
mov eax, [ebp+8]
mov eax, [eax+8]
mov eax, [eax+4]     ; return eax[8][4]
ret
```

## Interpretation

This is a complete SSPI / crypto provider abstraction layer. svc.exe
probably has a provider-dispatching architecture where each supported
crypto operation (hash, encrypt, Schannel TLS, random) is routed
through this vtable. Different providers (Schannel, legacy CryptoAPI,
BCrypt) can be plugged in.

The "MD5 duplicate" entries (same pointers appear at 0x4b57fc..0x4b5810)
are probably in a sub-table for a different hash-provider role (e.g.
TLS pre-master calculation vs simple file hashing).

## Reproducibility

```python
import pefile
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P,'rb').read()
# For 0x4b5780 raw offset:
#   .rdata starts at VA 0x4b0000 raw 0xaf400
#   offset = 0x4b5780 - 0x4b0000 + 0xaf400 = 0xb4b80
# Or: find ASCII "schannel" in raw to discover 0x4c1268 pointer
assert b'schannel' in raw
# Base64 alphabet at 0x4b5818:
base64_alpha = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
assert base64_alpha in raw
```
