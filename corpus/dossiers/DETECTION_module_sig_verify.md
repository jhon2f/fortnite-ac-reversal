# DETECTION_module_sig_verify.md

Category: `module_sig_verify` — how the Fortnite EAC launcher verifies CDN-downloaded anti-cheat modules and what override mechanism exists.

Target: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`
(5,210,040 bytes · PE32+/x64 · ImageBase `0x140000000`)

Section map (byte-verified from the PE header at `0x2d0`):

| Section  | VA        | VSize     | Raw       | RSize     |
|----------|-----------|-----------|-----------|-----------|
| .text    | 0x1000    | 0x2e3d96  | 0x600     | 0x2e3e00  |
| .rdata   | 0x2e5000  | 0x1b7ef4  | 0x2e4400  | 0x1b8000  |
| .data    | 0x49d000  | 0x11bd8   | 0x49c400  | 0x9c00    |
| .pdata   | 0x4af000  | 0x26124   | 0x4a6000  | 0x26200   |

---

## 1. Hard evidence — the override format string and its code xref

The exact format string from the brief:

```
file 0x41662a | VA 0x14041722a | .rdata | null-terminated UTF-8
"Module signature verification failed but is being overridden by '%s'."
```

Single x86_64 LEA xref (`rip+0x3d1c57`, loads into R9 = 4th Win64 arg), verified by scanning every RIP-relative LEA in `.text`:

```
file 0x44bcc | VA 0x1400455cc | 4C 8D 0D 57 1C 3D 00 | lea r9, [rip+0x3d1c57]
```

Immediately surrounding bytes (also byte-verified):

```
0x1400455c5  4C 8D 05 03 28 3D 00   lea  r8, [rip+0x3d2803]  ; -> VA 0x140417dcf
                                                              ;    (empty string — probably source-file or caller tag)
0x1400455cc  4C 8D 0D 57 1C 3D 00   lea  r9, [rip+0x3d1c57]  ; -> "Module signature verification failed but is being overridden by '%s'"
0x1400455d3  BA 02 00 00 00         mov  edx, 2              ; log level 2 (warn)
0x1400455d8  E8 33 C0 FD FF         call 0x140021610         ; log(logger, 2, tag, fmt, path)
```

The 5th argument (the `%s`) comes from `[rsp+0x20]`, which is set from `[rbp-0x30]` — a 48-byte `std::basic_string` short-SSO buffer filled by the just-returned override check call.

---

## 2. Where the branch sits — the parent function

`FUNCTION_BEGIN = 0x140045470` (from `.pdata`: start=0x45470, end=0x468f7)

Relevant control flow (byte-verified via Capstone):

```
0x140045572   call 0x140042be0          ; <-- runs the actual signature verification
0x140045577   test al, al
0x140045579   jne  0x1400457c5          ; AL != 0  -> signature OK, proceed to module load

                                         ; AL == 0 -> signature FAILED, now check override:
0x14004557f   pxor  xmm0, xmm0
0x140045583   movdqa xmmword [rbp-0x30], xmm0
0x140045588   mov   qword [rbp-0x20], 0
0x140045590   mov   qword [rbp-0x18], 0xf     ; empty SSO string, capacity=15
0x140045598   lea   r14, [rbp-0x30]
0x14004559c   mov   rcx, r14
0x14004559f   call  0x140043660               ; <-- OVERRIDE CHECK (fills string, returns bool in AL)
0x1400455a4   mov   ebx, eax
0x1400455a6   mov   rcx, qword [rip+0x4695bb] ; global logger obj
0x1400455ad   test  al, al
0x1400455af   je    0x140045760               ; no override -> hard fail

                                               ; override granted:
0x1400455b5   cmp   qword [rbp-0x18], 0x10
0x1400455ba   jb    0x1400455c0
0x1400455bc   mov   r14, qword [rbp-0x30]     ; heap-allocated path (long path)
0x1400455c0   mov   [rsp+0x20], r14           ; = %s argument
0x1400455c5   lea   r8,  [rip+0x3d2803]       ; tag
0x1400455cc   lea   r9,  [rip+0x3d1c57]       ; "Module signature verification failed but is being overridden by '%s'"
0x1400455d3   mov   edx, 2                    ; log level WARN
0x1400455d8   call  0x140021610               ; logger

                                               ; and the hard-fail arm:
0x140045760   lea   r8,  [rip+0x3d2668]
0x140045767   lea   r9,  [rip+0x3d17d5]       ; -> VA 0x140416f43
                                               ;    "Anti-cheat module signature validation failed."
0x14004576e   mov   edx, 1                    ; log level ERROR
0x140045773   call  0x140021610
```

Both log-strings resolve to concrete .rdata bytes:

- `0x140416f43` / file `0x416343`:  `"Anti-cheat module signature validation failed."`
- `0x14041722a` / file `0x41662a`:  `"Module signature verification failed but is being overridden by '%s'."`

---

## 3. The override key — NOT an env var, it's a Wine/Linux marker file

The function at `0x140043660` is the override probe. Byte-verified, it:

### 3.1 Reads HOME from one of three env vars (in order)

Each call is `GetEnvironmentVariableW(lpName, lpBuffer=&rbp-0x40, nSize=0x400)` through
IAT slot `VA 0x14046ae48 = KERNEL32!GetEnvironmentVariableW` (confirmed by walking the
import directory at RVA `0x469db8`).

| Attempt | LEA site VA     | String RVA / VA         | File offset | Wide string          |
|---------|------------------|-------------------------|-------------|----------------------|
| 1st     | 0x1400436d8      | rip+0x3d4b07 → 0x1404181e6 | 0x4175e6  | `WINEHOMEDIR`        |
| 2nd     | 0x140043749      | rip+0x3d4aae → 0x1404181fe | 0x4175fe  | `WINE_HOST_HOME`     |
| 3rd     | 0x14004381e      | rip+0x3d49ed → 0x140418212 | 0x417612  | `HOME`               |

None of these exist in a normal Windows environment, so on native Windows this override
cannot fire. `WINEHOMEDIR` is set by Wine; `WINE_HOST_HOME` by Steam's Proton launcher;
`HOME` by Linux/macOS shells. This is a developer / Wine-tester override.

Each `GetEnvironmentVariableW` returning a length in `(0, 0x3fe]` moves to the next step
(`lea ecx,[rax-1]; cmp ecx,0x3fe; ja …`). An empty-or-too-long value falls through to
the next env-var.

### 3.2 Path construction — `$HOME\.cache\com.epicgames.easyanticheat\allow_unsigned_module`

Rather than one string literal, the launcher splats one wide string into the stack buffer
in seven overlapping 16-byte `movups` chunks (Visual C++ codegen for a long UTF-16 literal):

```
0x140043b18  movups xmm0, [rip+0x3d45b5]   ; -> VA 0x1404180d4 / file 0x4174d4
0x140043b24  movups xmm0, [rip+0x3d4599]   ; -> VA 0x1404180c4 / file 0x4174c4
0x140043b30  movups xmm0, [rip+0x3d457d]   ; -> VA 0x1404180b4 / file 0x4174b4
0x140043b3c  movups xmm0, [rip+0x3d4561]   ; -> VA 0x1404180a4 / file 0x4174a4
0x140043b48  movups xmm0, [rip+0x3d4545]   ; -> VA 0x140418094 / file 0x417494
0x140043b54  movups xmm0, [rip+0x3d4529]   ; -> VA 0x140418084 / file 0x417484
0x140043b60  movups xmm0, [rip+0x3d450d]   ; -> VA 0x140418074 / file 0x417474
```

Reading the wide string at the canonical start `file 0x417474`:

```
.cache\com.epicgames.easyanticheat\allow_unsigned_module
```

The filename substring `allow_unsigned_module` is also directly visible at
`file 0x4174ba` as a standalone wide string.

A `\??\` NT-path prefix is prepended at `0x140045557`/etc. via:

```
0x14004387c  movabs rcx, 0x5c003f003f005c   ; UTF-16 "\??\"  (bytes 5C 00 3F 00 3F 00 5C 00)
```

### 3.3 Existence probe — CreateFileW + ReadFile 1 byte

```
IAT 0x14046acc0 = KERNEL32!CreateFileW          (called at 0x140043bc8)
IAT 0x14046ae68 = KERNEL32!GetFileInformationByHandle (called at 0x140043bf8)
IAT 0x14046ac80 = KERNEL32!ReadFile / CloseHandle   (called at 0x140043c0e / 0x140043c59)
```

CreateFileW args (byte-verified from immediates):
`dwDesiredAccess = 0x80000000` (GENERIC_READ),
`dwShareMode = 7` (READ|WRITE|DELETE),
`dwCreationDisposition = 3` (OPEN_EXISTING),
`dwFlagsAndAttributes = 0x80` (FILE_ATTRIBUTE_NORMAL).

The handle is only treated as "override granted" when:
1. Open succeeds (`cmp rax,-1; je fail`),
2. `GetFileInformationByHandle` reports `dwFileAttributes & 0x10 == 0`
   (`test byte [rbp-0x40], 0x10; jne fail` — rejects directories),
3. `ReadFile` returned exactly one byte (`mov edi, [rbp-0x18]; cmp edi, 1; jne fail`).

When all three hold, `dil = 1` and the constructed full file path is copied into the
caller's SSO string (code at `0x140043d53-0x140043d76`), which then becomes the `%s`
printed by the log line in §2.

### 3.4 Answer to the brief

**Override key name**: it is NOT an environment variable — it is the **existence of a
single-byte-readable file** located at:

```
$HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module
```

where `$HOME` is resolved from `WINEHOMEDIR`, then `WINE_HOST_HOME`, then `HOME`.
This is distinct from `EOS_USE_ANTICHEATCLIENTNULL` (null-client mode) and from the
three `EOS_ANTICHEAT_BOOTSTRAPPER_*` developer env vars.

The `%s` printed into the log is the **full resolved NT path** of the marker file.

---

## 4. The actual CMS/X509 verification path (statically-linked OpenSSL)

The launcher statically links OpenSSL. All of the following error-table symbols are
present in `.rdata` as plain UTF-8 null-terminated strings (each is confirmed to exist
by a direct substring match — these are OpenSSL function-name strings used by its
`ERR_*` machinery and are the usual circumstantial proof that the corresponding function
is reachable in the build):

| String             | File offset | Context                                    |
|--------------------|-------------|--------------------------------------------|
| `CMS_verify`       | 0x41a478    | OpenSSL function-name string               |
| `PKCS7_verify`     | 0x41a489    | adjacent in OpenSSL err table              |
| `CMS_Attributes_Verify` | 0x41a4c7 | adjacent                                 |
| `X509_verify_cert` | 0x41d33a    | adjacent                                   |
| `X509_STORE_add_cert` | 0x41d388 | adjacent                                   |
| `X509_STORE_new`   | 0x41c158    | adjacent                                   |
| `X509_STORE_CTX_new` | 0x41bffc  | adjacent                                   |
| `cms_signerinfo_verify_cert` | 0x41d320 | adjacent                              |
| `OpenSSL`          | 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 | 15 total refs |

The parent function in §2 calls into `0x140042be0` (`.pdata` says VA range
`0x140042be0–0x1400434b0`, 56 call/jmp instructions). That function in turn calls a
network stack (download) followed by a dense cluster of calls that match an
OpenSSL CMS/X509 verify pipeline (parse CMS → build chain → verify). The exact
chain of OpenSSL calls is not individually symbolised because the build is stripped
and the OpenSSL err-table slots are referenced through indirection tables rather than
direct LEAs. So: statically, the presence of those function-name strings is
circumstantial but strong (OpenSSL only emits those strings when the corresponding
`ERR_load_*_strings` function is linked); the call from `0x140045572` into
`0x140042be0`, whose AL return value drives the override branch in §2, is
byte-verified and is the cover function for module-signature verification.

### Windows-specific path — WinVerifyTrust (Authenticode)

Byte-verified strings used by the Windows-side chain-walking:

```
file 0x414170  "WinVerifyTrust"
file 0x414144  "CertFreeCertificateContext"
file 0x4149eb  "CryptMsgClose"
file 0x4149eb+ "CertEnumCertificatesInStore"
               "CertFindCertificateInStore"
               "CertCloseStore"
file 0x41460d  "WTHelperGetProvCertFromChain"
               "WTHelperGetProvSignerFromChain"
file 0x414170+ "CryptQueryObject"
               "CryptDecodeObject"
file 0x46bcd6  "CertCreateCertificateChainEngine"  (IAT name hint)
               "CertFindExtension"
               "CertFreeCertificateChain"
               "CertFreeCertificateChainEngine"
               "CertGetCertificateChain"
```

This is a stock WinTrust/Crypt32 Authenticode chain verification — used to vouch for
the game-side EAC binaries (service EXE, driver SYS) before loading them via Windows.

---

## 5. base.cer — not pinned as a byte constant in the launcher

The brief asked whether base.cer's fingerprint is embedded as a constant in launcher
`.rdata`. Byte-verified **negative**:

- SHA-256 of base.cer (full-cert) `b67db25da454d789c441e397fc82a6d838de0461b05b1ec34667ba1dc7382349` — **0 hits** in the launcher.
- SHA-1 of base.cer (full-cert)  `3bb1d6afc35f2e62bd4b4b5ecc9c8b3b34388ed1` — **0 hits**.
- SHA-256 of base.cer **public key** DER `0d73c91a96e6e06c06ae269a1cadc23cf0272299ee6b62419b7392bc37309f2a` — **0 hits**.
- Serial `59FDA3F4FA49DC82` (both endian) — **0 hits**.
- The 1,140-byte base.cer DER itself (middle-32-byte probe and 16-byte probes) — **0 hits** apart from a single 16-byte collision at launcher offset `0x4f5e7f`, which is inside `.reloc` and almost certainly a coincidence.
- The literal strings `"base.cer"` / `"runtime.conf"` / `"Certificates/base.cer"` — **0 hits** (ascii or UTF-16).

So the launcher does not pin the Fortnite leaf signing cert as a byte constant.
Instead, the trust anchor is loaded at runtime from the on-disk directory:

```
C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\base.cer      (1,140 B, DER X.509)
C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\runtime.conf  (1,108 B, encrypted blob)
```

(The filenames themselves are likely built by the EAC loader DLL — not by this
launcher — or the launcher reaches into the Certificates directory by enumerating it;
they are present in the installed bundle.)

base.cer parsed via OpenSSL:

```
Subject   : CN=prod-fn
Issuer    : CN=Anti-Cheat Integrity Intermediate CA1, OU=Online Services,
            O=Epic Games, L=Cary, ST=North Carolina, C=US
Serial    : 0x59fda3f4fa49dc82
NotBefore : 2023-04-17 12:39:36 UTC
NotAfter  : 2083-04-17 12:39:36 UTC
PubKey    : RSA-2048
BasicConstraints : critical, CA=TRUE, pathLenConstraint=1
KeyUsage         : critical, digital_signature + key_cert_sign + crl_sign
```

`pathLenConstraint=1` means prod-fn is itself an intermediate: it can issue one more
tier of certs (per-module leaf certs that sign the actual CDN-downloaded modules).

---

## 6. One trust anchor IS embedded as a byte constant — DigiCert G4

Byte-verified. At `file 0x35e292` / VA `0x14035ee92` the launcher embeds a full PEM
PKCS blob (the only such blob in the binary, confirmed by scanning for
`-----BEGIN CERTIFICATE-----`):

```
# DigiCert Trusted Root G4
# For Linux code signing verification and embedding as a backup if the system
# store happens to be broken.
#
# SHA-256 fingerprint (verify against DigiCert's published value before any update):
#   55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88
#
# Subject/Issuer: C=US, O=DigiCert Inc, OU=www.digicert.com,
#                 CN=DigiCert Trusted Root G4
-----BEGIN CERTIFICATE-----
MIIFkDCCA3igAwIBAgIQBZsbV56OITLiOQe9p3d1XD...
...
-----END CERTIFICATE-----
```

(Full PEM body at `file 0x35e2fe..0x35e82e`, ~2.0 KB.)

Nearby strings at `file 0x35e261..0x35e280` confirm the intended usage:

```
"Code signature EasyAntiCheat Oy"      ; CN the Authenticode chain is asked to carry
"Epic Games, Inc"                      ; alt CN permitted
```

So the full non-Windows trust story is:

- CDN **module** signatures ← verified via OpenSSL CMS against the on-disk
  `Certificates/base.cer` chain (not embedded).
- EAC **binary** Authenticode signatures ← on Linux/macOS/Wine, verified via OpenSSL
  against **DigiCert Trusted Root G4**, whose cert body AND SHA-256 pin
  `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88`
  are compiled into `.rdata`, with "EasyAntiCheat Oy" and "Epic Games, Inc" as the
  acceptable code-signing common names. On Windows the launcher goes through
  `WinVerifyTrust` instead (§4).

---

## 7. CDN HTTPS pinning — none found as byte constants

Byte-verified from the launcher:

- `"sha256//"` appears at 3 offsets (`file 0x441be9`, `0x441bf8`, `0x444e3b`), but all
  three are **inside libcurl's own string table** (verbose/log format strings like
  `" public key hash: sha256//%s"`, and the `";sha256//"` / `"sha256//"` delimiters
  curl uses to parse a user-supplied `CURLOPT_PINNEDPUBLICKEY` string). They are
  format/parser strings, not pin values.
- No "sha256//*<base64>*" literal appears in the binary.
- No standalone 32-byte run of printable base64 that looks like a sha256 digest exists
  near a `"https://modules-cdn..."` string.
- The CDN URL templates are in `.rdata` at `file 0x413fbc..` and `file 0x41401f..`:

```
"https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}"
"https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}"
```

So HTTPS to the CDN is **not statically pinned to a specific leaf public key** in the
launcher itself. CDN trust comes from standard CA validation via schannel (Windows)
or OpenSSL (Linux/macOS) plus the DigiCert G4 fallback above; integrity of the module
payload comes from the CMS signature over the module body (base.cer chain).

---

## 8. Summary table

| Fact                                                           | Where in file          | Verification                         |
|----------------------------------------------------------------|------------------------|--------------------------------------|
| Override-granted log string                                    | file 0x41662a          | wide text, LEA xref at VA 0x1400455cc |
| Hard-fail log string                                           | file 0x416343          | LEA at VA 0x14004576e                 |
| Override-check function                                        | VA 0x140043660         | sole caller at VA 0x1400455a4         |
| Signature-verify wrapper                                       | VA 0x140042be0         | caller VA 0x140045572 (parent 0x140045470) |
| HOME env vars tried                                            | file 0x4175e6/0x4175fe/0x417612 | WINEHOMEDIR / WINE_HOST_HOME / HOME |
| Override-marker filename                                       | file 0x4174ba (`allow_unsigned_module`), full template at 0x417474 | `$HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module` |
| CreateFileW IAT slot                                           | VA 0x14046acc0         | KERNEL32!CreateFileW                   |
| GetEnvironmentVariableW IAT slot                               | VA 0x14046ae48         | KERNEL32!GetEnvironmentVariableW       |
| Base.cer fingerprint / serial embedded                         | –                      | **0 hits**: not pinned statically      |
| DigiCert Trusted Root G4 cert (PEM) embedded                   | file 0x35e292          | full `-----BEGIN CERTIFICATE-----` blob + SHA-256 pin |
| CDN HTTPS pinned leaf keys                                     | –                      | not present as byte constants          |
| OpenSSL `CMS_verify` / `X509_verify_cert` present              | file 0x41a478 / 0x41d33a | err-table name strings (static link)  |
| Windows chain: WinVerifyTrust + CertGetCertificateChain + WTHelper* | file 0x414170, 0x46bcd6 | IAT hint names and in-code strings    |

---

## Conclusions for the hunts in the brief

1. **X509 chain validation**: Yes, present. Statically-linked OpenSSL
   (`CMS_verify`, `X509_verify_cert`, `X509_STORE_*` err-strings all present); on
   Windows it uses `WinVerifyTrust` + `CertGetCertificateChain` + WTHelper. The
   gatekeeper function is **`0x140042be0`**; its BOOL return at `AL` drives the
   override branch at VA `0x140045577`.
2. **Override key**: **Not an environment variable.** It is the existence of the
   file `$HOME/.cache/com.epicgames.easyanticheat/allow_unsigned_module` (readable,
   non-directory, at least 1 byte). `$HOME` is pulled from `WINEHOMEDIR`, then
   `WINE_HOST_HOME`, then `HOME`. The `%s` printed is the resolved NT path. On
   native Windows none of those env vars are set, so this override cannot fire.
   Distinct from `EOS_USE_ANTICHEATCLIENTNULL` (null-client developer flag) —
   that one is checked elsewhere in the launcher startup, not in the module
   signature path.
3. **Base cert (prod-fn, serial 0x59fda3f4fa49dc82) pinning**: **Not pinned as a
   byte constant in the launcher.** `base.cer` is loaded from the on-disk
   `EasyAntiCheat\Certificates\` folder at runtime. The only cert pinned by bytes
   is **DigiCert Trusted Root G4** (SHA-256 `55:2F:7B:…:99:88`), embedded as PEM
   at file 0x35e292 as a fallback trust anchor for Linux Authenticode verification.
4. **CDN HTTPS pinned fingerprints**: **None found as byte constants.** The three
   `"sha256//"` substrings are libcurl's own format/parser strings for
   `CURLOPT_PINNEDPUBLICKEY`; no pin value is embedded. CDN trust is standard
   CA validation; payload integrity comes from the CMS signature on the module
   itself, chained to `base.cer`.
