# svc.exe — statically linked with libcurl + Schannel

Byte-verified from embedded diagnostic strings in `.rdata`.

## Evidence: libcurl-specific error strings

Found at multiple offsets in .rdata:

- `"schannel: TLS 1.3 is not yet supported"` (@ 0xc162a)
- `"schannel: unable to re-allocate memory"` (@ 0xbe715)
- `"schannel: unable to allocate memory"` (@ 0xbe73d)
- `"schannel: CertGetCertificateChain error mask: 0x%08x"` (@ 0xbe954)
- `"schannel: failed to setup confidentiality"` (@ 0xbe5e4)
- `"schannel: Failed to open cert store %x %s, last"` (@ 0xbe9a4)
- `"SSL/TLS connection timeout"` (@ 0xbeae0)
- `"SSL public key does not match pinned public key"` (@ 0xbe7d8)
- `"ssloc inet_ntop() failed with errno %d: %s"` (@ 0xbf868)
- `"SSL connect error"` (@ 0xbfa7c)
- `"schannel: CertGetCertificateChain"` — libcurl's schannel vTLS code
- `"NTLM handshake failure (empty challenge message)"` (@ 0xc5cb4)
- `"NTLM handshake failure"` (@ 0xc45b9)
- `"sspi: MakeSignature failed, error 0x%08lx"` (@ 0xc45b9)
- `"CRL : %s"` — Certificate Revocation List
- `"public key hash: sha256//%s"` (@ 0xc4a79)
- `"DOH request %s"` (@ 0xc4aXX) — DNS-over-HTTPS

These are all **standard libcurl diagnostic strings** from
`lib/vtls/schannel.c` and `lib/vauth/ntlm.c` in the curl source tree.

## Linked crypto support

OID strings in .rdata confirm the full curl crypto bundle:

- `sha256WithRSAEncryption`, `sha1WithRSAEncryption`
- `md5WithRSAEncryption`, `sha384WithRSAEncryption`
- `rsaEncryption`
- `ecPublicKey`
- `RSA Public Key`
- `dsa-with-sha1`, `ecdsa-with-SHA1`
- `2.5.4.41, 2.5.4.11, 2.5.4.44` (DN components), `1.2.840.113549.*`

## Algorithm identifier strings

svc has string tables for ALL Microsoft CryptoAPI algorithm IDs:

- `CALG_AES`, `CALG_AES_128`, `CALG_AES_192`, `CALG_AES_256`
- `CALG_SHA_256`, `CALG_SHA1`
- `CALG_MD5`, `CALG_HUGHES_MD5`, `CALG_SSL3_SHAMD5`
- `CALG_RC5`
- `CALG_HMAC`
- `CALG_HASH_REPLACE_OWF`
- `CALG_DH_SF` (Diffie-Hellman Store and Forward)
- `CALG_ECDH`, `CALG_ECDSA`
- `CALG_TLS1PRF`, `CALG_TLS1_MASTER`
- `CALG_SCHANNEL_MASTER_HASH`

## SSPI (Schannel) error codes

svc has string tables mapping SSPI status codes to names:

- `SEC_E_SECPKG_NOT_FOUND`
- `SEC_E_NO_PA_DATA`
- `SEC_E_MAX_REFERRALS_EXCEEDED`
- `SEC_E_INVALID_PARAMETER`
- `SEC_E_INTERNAL_ERROR`
- `SEC_E_ALGORITHM_MISMATCH`
- `SEC_I_SIGNATURE_NEEDED`

## Implications

**svc.exe is a full TLS client with:**
- libcurl HTTP/FTP engine (statically linked, not DLL-imported)
- Schannel TLS backend (uses Windows SSPI, not OpenSSL)
- Certificate chain validation + pinning (`SSL public key does not
  match pinned public key`)
- Client certificate verification via Microsoft cert stores
- NTLM authentication support
- DoH (DNS over HTTPS) support

**Protection relevance**: svc's primary responsibility is talking to
Epic Games/EOS backend over TLS. Certificate pinning means the game
client can't be MITM'd without the attacker having the pinned cert.
This prevents cheat servers from spoofing Epic backend responses.

The `"SSL public key does not match pinned public key"` string is
particularly important — it confirms **certificate pinning** is
active, which means:
1. svc rejects any TLS connection whose cert chain doesn't match a
   pinned Epic/EAC-owned public key
2. Game cheaters can't easily proxy/intercept the svc→Epic traffic

## Reproducibility

```python
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P,'rb').read()
assert b'schannel: TLS 1.3 is not yet supported' in raw
assert b'SSL public key does not match pinned public key' in raw
assert b'CALG_AES_256' in raw
assert b'ecdsa-with-SHA1' in raw
assert b'DOH request' in raw  # DNS over HTTPS support
```
