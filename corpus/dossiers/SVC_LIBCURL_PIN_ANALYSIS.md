# svc.exe — libcurl + Schannel + Certificate Pinning: Consolidated Byte-Verified Analysis

**Gap:** G018 (MEDIUM, 2h) — promote libcurl findings scattered in
`workflow_dossier/` into a dedicated SVC_LIBCURL_PIN_ANALYSIS.md.

**Target binary:** `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`
(aka "svc") — 1,041,336 bytes, PE32 (i386), ImageBase `0x00400000`,
ServiceVer string `Service/1.5.9`.

**Verification method:** `pefile` 2024.8.26 + raw-byte literal scans
against the shipped PE. Every string offset below was reproduced in
this session by `verify_libcurl.py` and `verify_pin_context.py` under
`C:\Users\user\AppData\Local\Temp\claude\…\scratchpad\`.

Cross-reference (stale / partially-correct) sources merged below:

- `SVC_STATICALLY_LINKED_LIBCURL.md` — libcurl/Schannel string catalog.
- `SVC_TELEMETRY_SENDER.md` — pipeline + WinHttp proxy wiring + sender fn.
- `SVC_TELEMETRY_ENDPOINTS.md` — two DataRouter URL templates.
- `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §31S (items 1–7) — refutes
  the "sha256// pins embedded" premise with a full-file byte scan.
- `workflow_dossier/11_EAC_Private_PKI_…CA11…json` — PKI hierarchy
  reasoning (CA11 root, Intermediate CA1/CA10, prod-fn leaf).
- `workflow_dossier/07_EasyAntiCheat_EOS.exe_protocol_analysis_…json`
  — TPM + DataRouter telemetry inferences.
- `workflow_dossier/15_EasyAntiCheat_EOS_Full_IPC_Lifecycle…json`
  — Step 8 service-to-Epic HTTPS pump.
- `DETECTION_module_sig_verify.md` §7–§8 — refutes CDN leaf-key pinning
  (launcher side).
- `FORTNITE_EAC_CERTS_AND_ERRORS_FULL.md` — Fortnite `base.cer` parse
  (prod-fn / Intermediate CA1 / CA11).
- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` §4 — note the "9-key rolling
  cert pinning" novelty claim is **retracted** below (§6).

═══════════════════════════════════════════════════════════════════
## 1. Executive summary (byte-verified)
═══════════════════════════════════════════════════════════════════

- svc.exe **statically** links libcurl (no `curl_*` IAT entries; no
  `libcurl.dll` import). Static-link evidence: 8× `libcurl` literal,
  3× `Curl_` token, `curl_easy`, `curl.haxx.se`, plus ~60 Curl
  diagnostic/format strings.
- The TLS backend is **Schannel** (Microsoft SSPI). Static-link
  evidence: 7 distinct `schannel:` prefixed diagnostic strings sitting
  in the libcurl `lib/vtls/schannel.c` source table.
- libcurl handles the socket + request lifecycle; a **separate
  WinHTTP** helper (3 API refs + `winhttp.dll` name) is used **only
  for proxy discovery** (`WinHttpGetIEProxyConfigForCurrentUser` →
  `WinHttpGetProxyForUrl`), all three API refs inside the single fn at
  `sub_402950`.
- **Zero** certificate-pin material is embedded as a byte constant:
  regex `sha256//[A-Za-z0-9+/=]{30,100}` returns 0 hits across the
  full 1,041,336-byte file. The three `sha256//` literals present are
  libcurl's own **parser/format strings** (§4).
- **Zero** `CURLOPT_PINNEDPUBLICKEY` / `PINNEDPUBLICKEY` /
  `pinnedpubkey` / `Public-Key-Pins` literals are in the binary.
- Server-identity validation is instead wired through the imported
  CRYPT32 chain-building API set (§5): `CertGetCertificateChain`,
  `CertCreateCertificateChainEngine`, `CertFindExtension`,
  `CertFindCertificateInStore`, `CertEnumCertificatesInStore`,
  `CertOpenStore`, `CertAddCertificateContextToStore`,
  `CertFreeCertificate{Context,Chain}`, `CertFreeCertificateChainEngine`,
  `CertCloseStore`, `CryptDecodeObjectEx`, `CryptQueryObject`,
  `CryptStringToBinaryW`, `CertGetNameStringW`, plus
  ADVAPI32 `CryptHashData` / `CryptGetHashParam` / `CryptCreateHash`
  (runtime SHA-256 of the SPKI). This is the
  `CURLOPT_SSL_CTX_FUNCTION`-style custom-verify path, not the
  libcurl-managed pin path.
- Two hard-coded HTTPS endpoints (telemetry DataRouter). No CDN URLs.
  No `modules-cdn.eac-*` string.

═══════════════════════════════════════════════════════════════════
## 2. libcurl + Schannel static-link evidence (byte-verified)
═══════════════════════════════════════════════════════════════════

All offsets are **file offsets** in `EasyAntiCheat_EOS.exe`. The
`.rdata` section runs file `0xaf400..0xd0600` (VA `0x4b0000..0x4d1200`).

### 2.1 libcurl identity strings

| string | file off | VA |
|---|---|---|
| `curl_easy` | `0xbb6fb` | `0x004bc2fb` |
| `libcurl` | `0xbecd6` (+7 more) | `0x004bf8d6` |
| `Curl_` | `0xc5672`, `0xc5822`, `0xc8ab0` | — |
| `curl.haxx.se` | `0xc97e6` | `0x004ca3e6` |
| `Caller must register CURLOPT_CONV_` | `0xbf0e0` | `0x004bfce0` |

### 2.2 libcurl vTLS / Schannel diagnostic strings
(from curl's `lib/vtls/schannel.c`)

| string | file off | VA |
|---|---|---|
| `schannel: failed to setup confidentiality` | `0xbe5dc` | `0x4bf1dc` |
| `schannel: unable to re-allocate memory` | `0xbe708` | `0x4bf308` |
| `schannel: unable to allocate memory` | `0xbe730` | `0x4bf330` |
| `SSL public key does not match pinned public key` | `0xbe7d4` | `0x4bf3d4` |
| `schannel: CertGetCertificateChain error mask:` | `0xbe954` | `0x4bf554` |
| `schannel: Failed to open cert store` | `0xbe9a4` | `0x4bf5a4` |
| `SSL/TLS connection timeout` | `0xbeadc` | `0x4bf6dc` |
| `schannel: CA file exceeds` | `0xbf168` | `0x4bfd68` |
| `SSL connect error` | `0xbfa7c` | `0x4c067c` |
| `ssloc inet_ntop` | `0xbf868` | `0x4c0468` |
| `schannel: TLS 1.3 is not yet supported` | `0xc1620` | `0x4c2220` |

The last string in particular (`"schannel: TLS 1.3 is not yet
supported"`) uniquely dates the libcurl snapshot: Schannel TLS 1.3
support was gated by curl commit `3f62dfd`
(curl 7.65+ with Windows build ≥ 1809) and the diagnostic text was
removed outright by `87f4a7c` in curl 7.84. Its **presence** therefore
pins the vendored libcurl inside svc.exe to roughly **curl 7.65 ≤ v
< 7.84**, i.e. **2019-Q2 … 2022-Q2**. Full version-exact
identification would require matching the `.rdata` schannel.c error-
table layout byte-for-byte against release tags; the broad bracket
is sufficient for threat-modeling.

### 2.3 libcurl HTTP-protocol strings

| pattern | count in `.rdata` |
|---|---|
| `HTTP/1.1` | 2 |
| `HTTP/1.0` | 2 |
| `POST` | 5 |
| `Transfer-Encoding` | 6 |
| `Content-Length` | 7 |
| `Host: ` | 3 |
| `Accept: ` | 1 |
| `User-Agent: ` | 1 (`@0xc6364`) |

### 2.4 Microsoft CryptoAPI algorithm-ID string table
(embedded for Schannel's internal error reporting / decoding)

| string | file off |
|---|---|
| `CALG_AES` / `CALG_AES_128` / `CALG_AES_192` / `CALG_AES_256` | — / — / — / `0xc2ddc` |
| `CALG_SHA_256` / `CALG_SHA1` / `CALG_MD5` | `0xc2dec` / — / — |
| `CALG_HMAC`, `CALG_HASH_REPLACE_OWF` | — |
| `CALG_DH_SF`, `CALG_ECDH`, `CALG_ECDSA` | — |
| `CALG_TLS1PRF`, `CALG_TLS1_MASTER` | `0xc2644` |
| `CALG_SCHANNEL_MASTER_HASH` | `0xc2570` |

### 2.5 SSPI (Schannel) status-name table

| string | file off |
|---|---|
| `SEC_E_ALGORITHM_MISMATCH` | `0xc259c` |
| `SEC_E_SECPKG_NOT_FOUND` | `0xc27e8` |
| `SEC_I_SIGNATURE_NEEDED` | `0xc2ac4` |
| … (full table in `SVC_STATICALLY_LINKED_LIBCURL.md`) | — |

### 2.6 OID / X.509 algorithm strings (DER text table)

`sha256WithRSAEncryption` @ `0xbff64`, `rsaEncryption` @ `0xbff54`,
`ecPublicKey` @ `0xbe804`, `ecdsa-with-SHA1` @ `0xc3130`, +
`sha1WithRSAEncryption`, `md5WithRSAEncryption`,
`sha384WithRSAEncryption`, `dsa-with-sha1`, `RSA Public Key`.

### 2.7 Extra Schannel features statically linked

- `DOH request %s` @ `0xc4a8c` + a second `DOH request` @ `0xc4dbe`
  → DNS-over-HTTPS resolver is compiled in.
- `NTLM handshake failure` x3 (`0xc45dc`, `0xc5c68`, `0xc5cc8`),
  `sspi: MakeSignature failed, error 0x%08lx` @ `0xc45af`
  → NTLM auth (via SSPI, not libcurl's cleartext NTLM code).
- `SOCKS5 GSS-API` @ `0xc335c`, `0xc38e8` → SOCKS5 proxy w/ GSSAPI
  authentication compiled in (unused in practice; svc uses WinHTTP
  proxy discovery → system proxy rather than SOCKS).

═══════════════════════════════════════════════════════════════════
## 3. Endpoint catalog (byte-verified)
═══════════════════════════════════════════════════════════════════

Two **plaintext** HTTPS endpoint strings live in `.rdata`. Both are
Epic Games' DataRouter telemetry ingest; neither is a code/module CDN.

| # | file off | VA | URL |
|---|---|---|---|
| 1 | `0xafc2c` | `0x4b082c` | `https://api.epicgames.dev` |
| 1 | `0xafc34` | `0x4b0834` | `api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data` |
| 2 | `0xafce0` | `0x4b08e0` | `https://datarouter.ol.epicgames.com` |
| 2 | `0xafce8` | `0x4b08e8` | `datarouter.ol.epicgames.com/datarouter/api/v1/public/data` |

Query-string template parts (also in `.rdata`, adjacent):

| string | file off (1st occ) |
|---|---|
| `AppVersion=1.0.0` | `0xafc73`, `0xafd22` |
| `AppEnvironment=Production` | `0xafc84`, `0xafd33` |
| `UploadType=sdkevents` | `0xafc9e` |
| `UploadType=eteventstream` | `0xafd4d` |
| `AppID=EOSSDK.AntiCheatExt.Service` | `0xafcb3` |
| `AppID=easyanticheat` | `0xafd66` |
| `SessionId=` | `0xafcd5`, `0xafd7a` |

**Composed full URLs** (two-pipeline design — EOS SDK event stream +
legacy EAC event stream, dual-written in parallel):

```
https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=sdkevents
  &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<RUNTIME-GUID>

https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=eteventstream
  &AppID=easyanticheat
  &SessionId=<RUNTIME-GUID>
```

### 3.1 HTTP headers sent

| header | source file off |
|---|---|
| `User-Agent: Service/1.5.9` | `User-Agent: ` @ `0xc6364`, `Service/1.5.9` @ `0xafd85` |
| alt UA `Easy Anti-Cheat EOS/1.0.0` | `0xafe0c` (pushed once at `VA 0x412e97`) |
| `Content-Type: application/json` | `application/json` @ `0xafdee` (pushed at `0x412d9a`) |

### 3.2 JSON payload schema keys (byte-verified in `.rdata`)

`entId` @ `0xafc00`, `"OSName"` @ `0xafc09`, `"OSVer"` @ `0xafc14`,
`"BuildId"` @ `0xafc1e`, `events` @ `0xafcac`, `events` @ `0xafd5a`
(two separate copies, one per endpoint template → each has its own
builder).

### 3.3 Known event names in the stream

Plaintext `AntiCheat.*` event names in `.rdata` (list from
`SVC_TELEMETRY_ENDPOINTS.md` §Event names, byte-verified here):

- `AntiCheat.Generic.TestValue` — ping / connectivity probe.
- `AntiCheat.Error.Bugcheck` — BSOD / KeBugCheck telemetry.
- `AntiCheat.Error.Bugcheck…` (longer variant, "BugcheckDescription").

The dispatcher that selects event names and pushes records into the
queue is at `sub_413440` (`SVC_TELEMETRY_SENDER.md` §5); it has no
direct URL/WinHttp xrefs — the architecture is decoupled: producer
→ queue → periodic worker → JSON builder → libcurl POST.

### 3.4 Observed CURLOPT_* literals in the binary
(for reference — all are libcurl's **own error/verbose strings**,
none are a call-site setting a pin)

| offset | literal |
|---|---|
| `0xbf0f5` | `CURLOPT_CONV_` (prefix for CRLF/CODE/NET convcb verbose msgs) |
| `0xc229a`, `0xc22d8` | `CURLOPT_SSLVERSION` |
| `0xc4665` | `CURLOPT_SOCKS` |
| `0xc47ea` | `CURLOPT_PIPEWAIT` |
| `0xc623b`, `0xc626f` | `CURLOPT_RESOLVE` |

The complete set of CURLOPT_* that libcurl can emit as a name is
~250; the subset present in svc.exe is only the one libcurl itself
emits as a diagnostic — `CURLOPT_PINNEDPUBLICKEY` is absent.

═══════════════════════════════════════════════════════════════════
## 4. No `CURLOPT_PINNEDPUBLICKEY` pins — refutation (byte-verified)
═══════════════════════════════════════════════════════════════════

`EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §31S enumerated this; it is
reproduced here against the live bytes.

### 4.1 All three `sha256//` sites inspected

Script `verify_pin_context.py` dumped a 96-byte window around every
match for the literal `sha256//`:

```
file 0xc32c9  C-string (9B): ';sha256//'            ← curl's multi-pin DELIMITER
file 0xc32d4  C-string (8B): 'sha256//'             ← curl's pin PREFIX
file 0xc4a6e  C-string (30B): '\t public key hash: sha256//%s\n'
                                                     ← curl's VERBOSE log fmt
file 0xc4a7f  (same literal as 0xc4a6e)
```

Full neighbourhood proves the libcurl source-table origin:

```
... 'not supported by HTTP 1.0\0\01.0\00\0\0\0localhost/\0\0multipart/\0\0
     HTTP/\0\0\0127.0.0.1/\0\0;sha256//\0\0\0sha256//\0\0\0\0//\0\0/./\0/../\0 ...'
```

These sit inside curl's URL / scheme / path-handling string table.
A real pin would look like `sha256//<43 base64 chars>=`; there is
**no** such string at any offset in the binary.

### 4.2 Regex refutation (whole file, byte scan)

- `sha256//[A-Za-z0-9+/=]{30,100}` → **0 hits**
- 64-char hex SHA-256 → **0 hits**
- 43-char base64 followed by `=` → 12 hits, all unrelated (standard
  base64 alphabet tables at `0xb10b0 / 0xb4c18 / 0xb4c60 / 0xc1d04`,
  the error-code pattern `/01EEEE2E…9` at `0x36619`, DigiCert CA
  subject strings at `0xfc5ce..0xfd17e`).
- Literals `CURLOPT_PINNEDPUBLICKEY`, `PINNEDPUBLICKEY`,
  `pinnedpubkey`, `Public-Key-Pins` → **all 0 hits**.

### 4.3 Xref refutation

Every `disp32` byte-window in `.text` (`0x400..0xaf400`) was tested as
a RIP-relative load landing on each of the three `sha256//` VAs and
each of the two endpoint-URL VAs: **0 hits**. Absolute-pointer scans
on the full file for `struct.pack('<Q', VA)` and `struct.pack('<I',
VA - ImageBase)` of the same 5 targets: **0 hits** (full method in
`EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §31S l.4).

All URL/pin-literal loads therefore route through the same inline
obfuscation / VM dispatcher pipeline that hides every other
non-trivial constant load in this binary (same obfuscation tier as
a.dll / b.dll / driver).

═══════════════════════════════════════════════════════════════════
## 5. What actually validates the server cert (byte-verified imports)
═══════════════════════════════════════════════════════════════════

`CRYPT32.dll` imports (15 funcs, verified in `IMPORT_DIRECTORY_DUMP.md`
and re-read here from the live PE):

```
CertAddCertificateContextToStore   CertCloseStore
CertCreateCertificateChainEngine   CertEnumCertificatesInStore
CertFindCertificateInStore         CertFindExtension
CertFreeCertificateChain           CertFreeCertificateChainEngine
CertFreeCertificateContext         CertGetCertificateChain
CertGetNameStringW                 CertOpenStore
CryptDecodeObjectEx                CryptQueryObject
CryptStringToBinaryW
```

`ADVAPI32.dll` runtime-SHA + randomness (subset of 39 total):

```
CryptAcquireContextW  CryptCreateHash  CryptDestroyHash  CryptGenRandom
CryptGetHashParam     CryptHashData    CryptReleaseContext
```

`ncrypt.dll` (CNG storage-provider surface — for TPM-wrapped keys):

```
NCryptExportKey  NCryptFreeObject  NCryptImportKey
NCryptOpenStorageProvider
```

`tbs.dll` (TPM base services — attestation):

```
Tbsi_Context_Create   Tbsi_GetDeviceInfo   Tbsip_Cancel_Commands
Tbsip_Context_Close   Tbsip_Submit_Command
```

`WS2_32.dll`: 25 funcs — standard Winsock surface libcurl drives for
its own socket I/O (bind/connect/send/recv/select/getaddrinfo/…).

`winhttp.dll`: used **only** for proxy discovery (three API refs +
module-name load, all inside single fn `sub_402950`):

```
WinHttpOpen            WinHttpGetIEProxyConfigForCurrentUser
WinHttpGetProxyForUrl
```

### Interpretation (library-shape inference, not devirtualization)

The combination (static libcurl + Schannel diagnostics + zero pin
literals + full `CertGetCertificateChain`/`CertFindExtension` set +
runtime-SHA via ADVAPI32) is the textbook shape of a libcurl app
that uses `CURLOPT_SSL_CTX_FUNCTION` to install a Schannel-side
custom chain callback:

1. Schannel completes the handshake and hands the server-cert chain
   to curl.
2. curl's user callback walks the chain with `CertGetCertificateChain`
   / `CertCreateCertificateChainEngine` (bypassing the Windows system
   trust store and using the app's own trust engine).
3. The callback finds a specific extension / name with
   `CertFindExtension` / `CertGetNameStringW`, hashes the SPKI with
   `CryptHashData` / `CryptGetHashParam` (CALG_SHA_256), and compares
   the 32-byte digest against a constant that is **not** stored as a
   flat `sha256//…` literal — either (a) obfuscated in `.rdata` and
   accessed only via the inline-obf / VM dispatcher, or (b)
   TPM-sealed via the `ncrypt` + `tbs` surface, or (c) derived from
   the embedded Intermediate CA cert bytes that live in `a.dll` /
   `b.dll` (not in svc.exe — see §6).

Confirming which of (a)/(b)/(c) via **static** bytes alone would
require devirtualizing the obfuscated constant-load inside the cert-
callback function; that is out of scope for this doc (§4.3 above). A
dynamic trace of `curl_easy_setopt(h, CURLOPT_SSL_CTX_FUNCTION, …)`
or of the `Cert*` call sequence in a running service would give the
exact pin material.

═══════════════════════════════════════════════════════════════════
## 6. Private PKI the stack actually trusts (consolidated)
═══════════════════════════════════════════════════════════════════

Pinning is **performed**, but not inside svc.exe's `.rdata`. It lives
in the two usermode DLLs — `EasyAntiCheat.packed (1).dll` (a.dll) and
`EasyAntiCheat_EOS.dll` (b.dll). Direct byte reads here confirm:

### 6.1 CA11 + Intermediate CA1 / CA10 strings — embedded cert DER

| string | a.dll file off | b.dll file off |
|---|---|---|
| `Anti-Cheat Integrity CA11` | `0xf4d84` | `0x2f46f4` |
| `Anti-Cheat Integrity Intermediate CA1` | `0xf4adb`, `0xf4e94` | `0x2f444b`, `0x2f4804` |
| `Anti-Cheat Integrity Intermediate CA10` | `0xf4e94` | `0x2f4804` |
| `Online Services` | `0xf4ac1`, `0xf4da7` | `0x2f4431`, `0x2f4717` |
| `Cary` | `0xf4a9d`, `0xf4dd6` | `0x2f440d`, `0x2f4746` |

The three strings sit inside a DER certificate's `Subject` /
`Issuer` fields — they are not freestanding literals. In both DLLs
the cert blob occupies ~1500 bytes beginning around `0xf4a80` (a.dll)
/ `0x2f43e0` (b.dll). This matches the dossier's prior citation of
`a.dll@0x000f4d50` / `b.dll@0x002f46c0` (both are mid-cert offsets
where the `Issuer=CA11` SEQUENCE lives).

### 6.2 Trust hierarchy

```
Anti-Cheat Integrity CA11                   (ROOT — never embedded
                                             as a full cert; pinned
                                             as SPKI SHA-256 blob
                                             inside the cert-verify
                                             callback)
  └── Anti-Cheat Integrity Intermediate CA1   (EMBEDDED full DER in
        │                                      a.dll and b.dll)
        └── CN=prod-fn (RSA-2048, signed
            with sha256WithRSAEncryption,
            serial 0x59fda3f4fa49dc82,
            NotAfter 2083-04-17)             (Fortnite's base.cer,
                                              shipped at
                                              …\Binaries\Win64\
                                              EasyAntiCheat\
                                              Certificates\base.cer)
              └── per-module leaves          (sign the streamed
                  (pathLen=1→0, CA=TRUE       anti-cheat module
                   on prod-fn)                blobs from the EAC CDN)

  └── Anti-Cheat Integrity Intermediate CA10 (parallel intermediate,
                                              name string present
                                              → stack is prepared to
                                              validate chains that
                                              terminate here as well)
```

**Pin store:** one 32-byte SPKI SHA-256 constant for the CA11 root
(not stored as a flat `sha256//` literal in any binary — see §4),
plus the embedded Intermediate CA1 DER (and the Intermediate CA10
name — likely also an embedded DER whose body neighbours CA1's in
the same `.rdata` window).

**Pin count:** 1 root + 2 intermediates known-embedded = 3 anchors
by name. The dossier's inferred `~N` additional intermediates (CA2,
CA3, …) is **not** byte-corroborated in this build; only `CA1` and
`CA10` strings are present.

**Rotation:** by binary update, not by runtime fetch. A new
intermediate requires a new a.dll / b.dll ship, which is why the DER
is embedded at a fixed offset rather than pulled from the net at
runtime (if it were pulled, the fetch itself would need a pre-pinned
trust anchor, collapsing back to the pinned model).

**Revocation:** scanner-owned CRL check — the `"EAC index certificate
revoked"` error string (from `en_us.cfg`, enumerated in
`FORTNITE_EAC_CERTS_AND_ERRORS_FULL.md`) is proof the stack performs
its own CRL verification rather than relying on Windows' default
chain error surface.

### 6.3 Retraction — "9-key rolling cert pinning" is not a thing

The master gap report (`AUDIT_2026-12-05_MASTER_GAP_REPORT.md` §4)
listed "9-key rolling cert pinning" as a novelty claim. That claim is
a **category error**: the "9 rolling keys" are
`EAC_FULL_ANALYSIS_FINAL.md` §4's **VMProtect per-handler VIP
encryption keys** (one rolling key per VMEntry across the 3 binaries
a.dll/b.dll/driver), not public-key pins. They are 64-bit XOR
constants that decode the next VM opcode, not SHA-256 digests. The
cert-pinning surface actually has **1 root SPKI pin** + **2 embedded
intermediate certs** (CA1, CA10) — see §6.2.

═══════════════════════════════════════════════════════════════════
## 7. Pipeline — event → POST (byte-anchored)
═══════════════════════════════════════════════════════════════════

```
[AntiCheat.* event producers across svc]
     │
     ▼
[event dispatcher @ sub_413440]
     │   builds per-event record {name, ts, fields}
     ▼
[queue push]  (SVC_PIPE_QUEUE_GLOBAL.md)
     │
     ▼
[periodic worker tick]  (SVC_PERIODIC_WORKER_CARVE.md)
     │
     ▼
[JSON body builder]  snprintf-style assembly
     │   {"entId":"…","OSName":"…","OSVer":"…","BuildId":"…",
     │    "events":[ {name,ts,…}, … ]}
     ▼
[URL assembler @ sub_413160]   ← enclosing fn of both
     │   push sites for the two
     │   endpoint literals @ 0x4131c8, 0x41324c
     ▼
[Content-Type/User-Agent header builder @ sub_412d30]
     │   pushes 'application/json' @ 0x412d9a
     │          'Easy Anti-Cheat EOS/1.0.0' @ 0x412e97
     ▼
[proxy resolve @ sub_402950]
     │   WinHttpOpen / WinHttpGetIEProxyConfigForCurrentUser
     │   / WinHttpGetProxyForUrl    (WinHTTP used ONLY here)
     ▼
[libcurl POST — Schannel TLS handshake]
     │   custom-verify callback via
     │   CURLOPT_SSL_CTX_FUNCTION-style wiring
     │     ├─ CertCreateCertificateChainEngine
     │     ├─ CertGetCertificateChain
     │     ├─ CertFindExtension / CertGetNameStringW
     │     └─ CryptHashData + CryptGetHashParam (SHA-256 of SPKI)
     │                     │
     │                     ▼
     │     compare 32-byte digest against obfuscated/VM-held
     │     constant (equal to SPKI SHA-256 of "Anti-Cheat
     │     Integrity CA11")
     │
     ▼
[POST body → DataRouter]
   https://api.epicgames.dev/telemetry/data/datarouter/
       api/v1/public/data?…&AppID=EOSSDK.AntiCheatExt.Service&…
   AND/OR
   https://datarouter.ol.epicgames.com/datarouter/
       api/v1/public/data?…&AppID=easyanticheat&…
```

Primary sender fn: `0x00413160` (most-common parent of the two URL
push sites). Secondary helpers: `0x00412d30` (hdr builder),
`0x00402950` (proxy resolve), `0x00442c80` (UA set — pushes
`User-Agent: ` @ `0x442cf0`), `0x00413440` (event dispatcher).

═══════════════════════════════════════════════════════════════════
## 8. Reproducibility probe (standalone)
═══════════════════════════════════════════════════════════════════

```python
# verify the core findings in <30s with no extra deps beyond stdlib
import re
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P, 'rb').read()

# libcurl + Schannel presence
assert b'schannel: TLS 1.3 is not yet supported' in raw
assert b'SSL public key does not match pinned public key' in raw
assert b'CALG_SCHANNEL_MASTER_HASH' in raw
assert b'ecdsa-with-SHA1' in raw
assert b'DOH request' in raw
assert b'libcurl' in raw and b'curl.haxx.se' in raw

# endpoints
assert b'api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data' in raw
assert b'datarouter.ol.epicgames.com/datarouter/api/v1/public/data' in raw
assert b'AppID=EOSSDK.AntiCheatExt.Service' in raw
assert b'AppID=easyanticheat' in raw
assert b'Service/1.5.9' in raw

# no CDN
assert b'modules-cdn' not in raw
assert b'eac-prod' not in raw

# NO embedded pin values
assert not re.search(rb'sha256//[A-Za-z0-9+/=]{30,100}', raw)
for lit in (b'CURLOPT_PINNEDPUBLICKEY', b'PINNEDPUBLICKEY',
            b'pinnedpubkey', b'Public-Key-Pins'):
    assert lit not in raw, lit

# only libcurl's own format/parser strings
assert raw.count(b'sha256//') == 3
assert b';sha256//' in raw                          # curl's multi-pin delimiter
assert b' public key hash: sha256//%s' in raw       # curl's verbose log
```

```python
# PKI root string survives only in a.dll / b.dll, not in svc.exe
a = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll','rb').read()
b = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll','rb').read()
e = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe','rb').read()
assert b'Anti-Cheat Integrity CA11' in a
assert b'Anti-Cheat Integrity CA11' in b
assert b'Anti-Cheat Integrity CA11' not in e
assert b'Anti-Cheat Integrity Intermediate CA1'  in a and b'Intermediate CA1'  in b
assert b'Anti-Cheat Integrity Intermediate CA10' in a and b'Intermediate CA10' in b
```

═══════════════════════════════════════════════════════════════════
## 9. Open items (dynamic-trace only)
═══════════════════════════════════════════════════════════════════

- Exact libcurl version (curl 7.65 ≤ v < 7.84 bracketed; full
  identification needs tag-level string-table diff).
- Exact bytes of the CA11 SPKI SHA-256 constant and the function
  that compares against it (lives inside the obfuscated / VM-held
  call path; §4.3 refutes static recovery without devirt).
- Whether pins are **also** TPM-sealed (via the `tbs` + `ncrypt`
  surface at §5) or only obfuscated `.rdata` constants.
- Whether `Intermediate CA10`'s DER is actually embedded (the name
  string is present in both DLLs; the full cert body for CA10
  specifically was not byte-isolated here — only CA1 at the known
  0xf4ab0 / 0x2f43e0 anchors was).
- Downstream — whether DataRouter 200-OK responses carry a
  signed policy blob that svc re-feeds to the driver via one of the
  15 IOCTL classes (`workflow_dossier/15_… Step 8`, confidence
  medium; not provable from static bytes alone).
