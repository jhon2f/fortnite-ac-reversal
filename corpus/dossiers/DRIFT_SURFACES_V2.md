---
title: Drift Surfaces V2 — DigiCert Leaf Rotation, CA11 Private Chain, svc Anchors, Settings.json Schema
gap_id: META15
layer: pki + binary-anchor + config-schema
status: final
last_updated: 2026-12-05
scope: static-only, byte-verified against pinned corpus + installed Fortnite build
---

# Drift Surfaces V2 (META15)

Byte-verified anchors for the three drift surfaces the master audit flagged
as un-tracked: (1) Epic/DigiCert public code-signing chain used on the
shipped binaries, (2) private "Anti-Cheat Integrity CA" chain used on
operational artifacts, (3) `EasyAntiCheat_EOS.exe` binary identity, (4)
`Settings.json` schema on disk. All findings are static-only; no process
was launched to produce them. Sources: raw PE Authenticode blobs
(`pefile` + `asn1crypto`) and on-disk DER files.

---

## 1. Public code-signing chain — current leaf (DigiCert → Epic Games Inc.) **[byte]**

### 1.1 Leaf cert — `Epic Games Inc.` **[byte]**

Embedded in the Authenticode PKCS#7 blob of every pinned, signed binary
in the corpus plus the installed Fortnite copy.

| field | value |
|---|---|
| Subject CN | `Epic Games Inc.` |
| Subject O  | `Epic Games Inc.` |
| Subject L / S / C | `Cary` / `North Carolina` / `US` |
| Subject `serialNumber` | `D03752763` |
| `businessCategory` | `Private Organization` |
| Jurisdiction (incorporation) | `Maryland, US` |
| Issuer CN | `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` |
| Serial (hex) | `098c9339b51a60b6d52f36b70b5faaa7` |
| notBefore (UTC) | `2026-02-02 00:00:00` |
| notAfter  (UTC) | `2029-02-01 23:59:59` |
| SHA-1 thumbprint   | `3cd980e3bacd8fb6fb3f532aff62753fb7de47a8` |
| SHA-256 thumbprint | `62db4db551211d6be39734365db1735697b995cb663bb48429a69129800673cc` |

Byte anchors for this leaf (DER, 1,992 B):
- `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` file offset
  `0x022b5549`, length `0x7C8` — byte-identical copy inside Authenticode
  blob of the pinned a.dll.
- Standalone DER on disk: `C:\Users\user\Downloads\eac\epic_games_cert.der`
  (size 1992, SHA-256 `62db4db5…73cc` — same bytes).
- Same leaf also present in:
  - `EasyAntiCheat_EOS.sys` Authenticode blob (secVA `0x2c03400`).
  - `EasyAntiCheat_EOS.exe` Authenticode blob (secVA `0x0fba00`).
  - `binaries\eac_usermode_stub.dll` Authenticode blob (secVA `0x2a00`).

### 1.2 Drift note vs dossier 19 — signer identity changed **[byte-drift]**

Dossier `19_driver_signature_and_cert_chain.md` and partner docs
(`31_usermode_hooks.md`, `36_launcher_and_easy_services.md`,
`BINARIES_PIN_MANIFEST.md`, `EAC_USERMODE_STUB_ANALYSIS.md`) record the
signer as **`EasyAntiCheat Oy`**. The *current* pinned corpus (hashes
below) is signed by **`Epic Games Inc.`**. The hand-off from
`EasyAntiCheat Oy` (the legal entity acquired by Epic in Oct 2018) to
`Epic Games Inc.` as the code-signing leaf is the first and loudest
drift in this gap. Dossiers that assert `EasyAntiCheat Oy` are stale
for any binary produced after the `2026-02-02` notBefore above.

### 1.3 Signing CA — DigiCert G4 Code Signing 2021 CA1 **[byte]**

| field | value |
|---|---|
| Subject CN | `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` |
| Subject O / C | `DigiCert, Inc.` / `US` |
| Issuer CN | `DigiCert Trusted Root G4` |
| Serial (hex) | `08ad40b260d29c4c9f5ecda9bd93aed9` |
| notBefore (UTC) | `2021-04-29 00:00:00` |
| notAfter  (UTC) | `2036-04-28 23:59:59` |
| SHA-1 thumbprint | `7b0f360b775f76c94a12ca48445aa2d2a875701c` |
| SHA-256 thumbprint | `46011ede1c147eb2bc731a539b7c047b7ee93e48b9d3c3ba710ce132bbdfac6b` |
| DER length | 1,716 B |
| a.dll file offset | `0x022b4e95` |

### 1.4 RFC3161 timestamp countersignature chain **[byte]**

Carried as `microsoft_time_stamp_token` unsigned attribute on the primary
SignerInfo in every signed corpus binary. TSTInfo `genTime`:
`2026-09-09 14:20:59 UTC` (matches `EasyAntiCheat_EOS.exe`
`TimeDateStamp=0x6aa16b40`).

| role | Subject CN | Serial (hex) | notBefore / notAfter | SHA-1 |
|---|---|---|---|---|
| TSA responder | `DigiCert SHA256 RSA4096 Timestamp Responder 2026 1` | `084fdc334f7e454edbc30f8ff9921835` | 2026-08-05 / 2037-11-04 | `51d9abda034973d84f4266aca48248e6b369c439` |
| TSA CA | `DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1` | `0dc7ac5705ff21992e4043220c3a4986` | 2025-05-07 / 2038-01-14 | `07894d00fc194a17db273aeb5cf8facef14423a4` |
| Root (cross-signed) | `DigiCert Trusted Root G4` | `0e9b188ef9d02de7efdb50e20840185a` | 2022-08-01 / 2031-11-09 | `a99d5b79e9f1cda59cdab6373169d5353f5874c6` |

The Trusted Root G4 cross-cert's issuer is `DigiCert Assured ID Root CA`
— that is the "Legacy root ref" dossier 19 §1 refers to.

### 1.5 Kernel nested WHQL signature on the driver **[byte]**

`EasyAntiCheat_EOS.sys` carries an *additional* `microsoft_nested_signature`
unsigned attribute. The nested chain is Microsoft's attestation chain
(required for Win11 kernel load), not DigiCert/Epic:

| role | Subject CN | Serial (hex) | notBefore / notAfter | SHA-1 |
|---|---|---|---|---|
| WHQL attestation leaf | `Microsoft Windows Hardware Compatibility Publisher` | `33000000849686aedfb4b66376000000000084` | 2026-05-13 18:17:34 / 2027-05-11 18:17:34 | `6022340c9f4cb00307df8db036d392adac766212` |
| WHQL issuing CA | `Microsoft Windows Third Party Component CA 2014` | `330000000d690d5d7893d076df00000000000d` | 2014-10-15 20:31:27 / 2029-10-15 20:41:27 | `1906dcf62629b563252c826fdd874efceb6856c6` |

The driver's primary SignerInfo is the same Epic/DigiCert chain above; the
nested MS blob is what lets CI/HVCI accept the image at `NtLoadDriver`
time without the OEM having to re-sign through an EV cert.

### 1.6 Private chain — "Anti-Cheat Integrity CA1" (project label "CA11") **[byte]**

The label `CA11` in prior dossiers (`ARCHITECTURAL_FACTS.md` §9, audit
master report) is an **ASN.1 string-adjacency artifact**: the issuer CN
`Anti-Cheat Integrity CA1` is followed in DER by a `0x31` tag byte
(`SET OF`), which a flat-bytes grep reads as trailing `"1"`. Verified by
pulling the actual `IA5String` value out of the parsed cert — see hex
dump in §5 at the end of this file.

The *real* chain, static-verified end to end:

**Root — `Anti-Cheat Integrity CA1`** — not present as a standalone
embedded cert in the corpus; identity reconstructed from the Issuer DN of
the intermediate below. Issuer DN fields:

```
CN = Anti-Cheat Integrity CA1
OU = Online Services
O  = Epic Games
L  = Cary
S  = North Carolina
C  = US
```

`ASSUME:` the root private key lives in Epic's backend HSM, never on a
player machine. No DER of the root ships with the client — only the
intermediate and the per-tenant leaf do.

**Intermediate — `Anti-Cheat Integrity Intermediate CA1`** — **byte-embedded** in two
in-process images, bit-for-bit identical:

| field | value |
|---|---|
| Subject CN | `Anti-Cheat Integrity Intermediate CA1` |
| Subject OU / O / L / S / C | `Online Services` / `Epic Games` / `Cary` / `North Carolina` / `US` |
| Issuer CN | `Anti-Cheat Integrity CA1` |
| Serial (hex, DER unsigned) | `f57160a5190e5908` |
| notBefore (UTC) | `2020-07-02 12:17:17` |
| notAfter  (UTC) | `2100-07-02 12:17:17` (80-year validity) |
| SHA-1  | `8a2c450bb7cafb5532d5129593a05dab7f945ded` |
| SHA-256 | `7b542639508020b157d65aae399699ee4242a1e03f95c5fed89133666bf6c7ed` |
| DER length | 1,511 B |
| Extensions | `keyIdentifier`, `keyUsage` (critical), `basicConstraints` (critical) |
| Public-key alg | RSA |

Byte anchors (byte-identical copies):
- `EasyAntiCheat.packed (1).dll` @ file offset `0x000f4d50`
- `EasyAntiCheat_EOS.dll`       @ file offset `0x002f46c0`

Scanner header around the a.dll offset (verifying placement):

```
0x0f4d50: 30 82 05 e3 30 82 03 cb a0 03 02 01 02 02 08 f5
0x0f4d60: 71 60 a5 19 0e 59 08 30 0d 06 09 2a 86 48 86 f7
```
`30 82 05 e3` = DER SEQUENCE, length `0x05e3 = 1507` payload + 4 header.
Serial (`f57160a5190e5908`) is byte-visible at offset `0x0f4d60..0x0f4d67`.

**Leaf — `prod-fn` (per-tenant, on disk at install)** — carried as
`base.cer` in the Fortnite EAC subdirectory:

- Path: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\base.cer`
- Size: 1,140 B
- SHA-256: `b67db25da454d789c441e397fc82a6d838de0461b05b1ec34667ba1dc7382349`

| field | value |
|---|---|
| Subject CN | `prod-fn` |
| Issuer CN | `Anti-Cheat Integrity Intermediate CA1` (ties back to §1.6 intermediate above) |
| Serial (hex) | `59fda3f4fa49dc82` |
| notBefore (UTC) | `2023-04-17 12:39:36` |
| notAfter  (UTC) | `2083-04-17 12:39:36` (60-year validity) |
| SHA-1 | `3bb1d6afc35f2e62bd4b4b5ecc9c8b3b34388ed1` |
| Extensions | `keyIdentifier`, `keyUsage` (critical), `basicConstraints` (critical) |
| Pubkey alg | RSA |

This is the chain that signs operational artifacts — `base.bin`,
`runtime.conf`, `easyanticheat_x64.eac` module blob, CDN-pushed scanner
modules. It is **not** the DigiCert chain, confirming the "two trust
roots" claim in dossier 19 §2 — but relabels the private chain correctly
as `Anti-Cheat Integrity CA1` (root) / `Anti-Cheat Integrity Intermediate CA1`
(issuing intermediate), not `CA11` / `CA10`.

### 1.7 "CA11" vs "CA1" string-adjacency proof **[byte]**

a.dll string table, offsets `0x0f4ada` and `0x0f4d84`:

```
0x0f4ad7: 1F 13 25 41 6e 74 69 2d 43 68 65 61 74 20 49 6e   ..%Anti-Cheat In
0x0f4ae7: 74 65 67 72 69 74 79 20 49 6e 74 65 72 6d 65 64   tegrity Intermed
0x0f4af7: 69 61 74 65 20 43 41 31 30 1e 17 0d 32 30 30 37   iate CA10...2007
                                     ^^ 0x30 '0' = ASN.1 UTCTime tag
```
The `0` after `CA1` at offset `0x0f4aff` is the ASN.1 `UTCTime` tag
(`0x30`) that begins the Validity SEQUENCE — not part of the common
name. Same mechanism at `0x0f4d84` where a `0x31` byte (`SET OF`)
follows `CA1` and reads as `"1"` in flat-string search, producing the
historical `CA11` label.

---

## 2. `EasyAntiCheat_EOS.exe` — drift anchors **[byte]**

### 2.1 Current binary identity

| field | value |
|---|---|
| Path (corpus) | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe` |
| Path (installed) | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` |
| Size | 1,041,336 B |
| SHA-256 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |
| SHA-1   | `9c0db18e3d4a22d48954c703ee337d2d4dfd2dcd` |
| MD5     | `a49ee812c88fba5bc7753e3b0d9a6bd1` |
| PE `TimeDateStamp` | `0x6aa16b40` → `2026-09-09T14:20:48 UTC` |
| RFC3161 signing time | `2026-09-09T14:20:59 UTC` (11 s after link) |
| MajorLinkerVersion | 14 (MSVC) |
| ImageBase | `0x00400000` |
| `AddressOfEntryPoint` | RVA `0x00083840` |
| Subsystem | 3 (console) |
| DllCharacteristics | `0xc140` (HIGH_ENTROPY_VA, DYNAMIC_BASE, NX_COMPAT, GUARD_CF, TERMINAL_SERVER_AWARE) |
| CheckSum | `0x00101010` |
| Sections | 7 (`.text` `.rdata` `.data` `.fptable` `.tls` `.rsrc` `.reloc`) |

Byte-identical between corpus drop and installed copy — confirmed by
full-file SHA-256 match.

### 2.2 `VERSIONINFO` (`.rsrc`) **[byte]**

Parsed from the `VS_VERSIONINFO` resource:

| key | value |
|---|---|
| `CompanyName` | `Epic Games, Inc.` |
| `LegalCopyright` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `ProductName` | `Easy Anti-Cheat Service (EOS)` |
| `FileDescription` | `Easy Anti-Cheat Service (EOS)` |
| `InternalName` | `Easy Anti-Cheat Service (EOS)` |
| `ProductVersion` | `1.5.9` |
| `Translation` | `0x0409 0x04b0` (en-US / Unicode CP1200) |

`CompanyName` is now `Epic Games, Inc.` — matches the Authenticode
leaf. Any observation of `EasyAntiCheat Oy` in that field indicates a
pre-2026 build.

### 2.3 Section map

| name | VA | VirtualSize | RawSize |
|---|---|---|---|
| `.text` | `0x00001000` | `0x000aee5c` | `0x000af000` |
| `.rdata` | `0x000b0000` | `0x000210f4` | `0x00021200` |
| `.data` | `0x000d2000` | `0x000038e8` | `0x00001c00` |
| `.fptable` | `0x000d6000` | `0x00000080` | `0x00000200` |
| `.tls` | `0x000d7000` | `0x00000009` | `0x00000200` |
| `.rsrc` | `0x000d8000` | `0x000221d8` | `0x00022200` |
| `.reloc` | `0x000fb000` | `0x000070d4` | `0x00007200` |

PE Security directory is at file offset `0x000fba00`, length `0x29b8` —
that is the PKCS#7 blob parsed in §1.

### 2.4 Companion binary hashes (for drift cross-ref)

| binary | size | SHA-256 | `TimeDateStamp` |
|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | `0x6afbe7dd` (2026-12-04 18:34:37 UTC) |
| `EasyAntiCheat_EOS.dll` (b.dll) | 24,245,760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` | `0x6afc57fa` (2026-12-05 02:33:30 UTC) |
| `EasyAntiCheat.packed (1).dll` (a.dll) | 36,403,128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` | `0x6afc593e` (2026-12-05 02:39:26 UTC) |
| `binaries\eac_usermode_stub.dll` | 21,432 | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` | `0x6afbe6f9` (2026-12-04 18:30:17 UTC) |

b.dll has **no Authenticode blob** (Security directory VA/Size both
`0`). `ASSUME:` because b.dll is produced by the service decrypting the
ciphertext out of `EasyAntiCheat.packed (1).dll` / `easyanticheat_x64.eac`
at runtime; the decrypted image is validated via the private-chain
signature carried alongside the blob (per
`SVC_BDLL_DECRYPT_POPULATE.md`), not via a standalone Authenticode cert.

---

## 3. `Settings.json` schema **[byte]**

### 3.1 On-disk location reality

The task's suggested path
`%AppData%\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`
does **not** contain a `Settings.json` on this machine. That directory
holds only the service's runtime state:

```
anticheatlauncher.log
anticheatlauncher-backup-<timestamp>.log (rotations)
easyanticheat_x64.eac           (36,403,128 B, == a.dll ciphertext)
easyanticheat_x64.eac.metadata  (sha1 + ETag; from CDN fetch)
```

`easyanticheat_x64.eac.metadata` content, byte-verified:
```
sha1=c3a7405ae8ca5d05d17b0a1f81a0626fd4adfc7a
etag="9e51f0644912b57e926ffaad292092fb"
```
That SHA-1 is the hash the launcher uses to decide whether the local a.dll
copy is current vs the CDN. ETag is the HTTP strong-validator header the
CDN returns, stored so the launcher can send `If-None-Match` on the next
poll.

The actual `Settings.json` ships with the game under its EAC
sub-directory:

- `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json` (current active file)
- Same directory also has `DefaultSettings.json` (Epic-authored
  reference copy; whitespace-normalised, but byte-equivalent fields).

### 3.2 Current `Settings.json` contents (byte-verified)

```json
{
	"title": "Fortnite",
	"executable": "FortniteClient-Win64-Shipping.exe",
	"productid": "prod-fn",
	"sandboxid": "fn",
	"deploymentid": "62a9473a2dca46b29ccf17577fcf42d7",
	"requested_splash": "EasyAntiCheat/SplashScreen.png",
	"wait_for_game_process_exit": "true",
	"hide_bootstrapper": "false",
	"hide_gui": "false",
	"allow_null_client": "false"
}
```

### 3.3 Field schema and classification

| key | JSON type | value class | policy-controlled? | drift surface |
|---|---|---|---|---|
| `title` | string | display name | **policy** (shipped per-game) | changes with each EAC-protected title |
| `executable` | string | PE basename the service monitors as "the game" | **policy** | changes per game |
| `productid` | string | tenant slug | **policy** | `"prod-<n>"` convention; `"prod-fn"` for Fortnite |
| `sandboxid` | string | sandbox slug | **policy** | smaller granularity under tenant (`"fn"`) |
| `deploymentid` | string hex32 | GUID without hyphens, binds to leaf `base.cer` Subject CN | **policy** | `62a9473a2dca46b29ccf17577fcf42d7` — identical to the per-tenant leaf chain root path in `%AppData%\Roaming\EasyAntiCheat\prod-fn\<deploymentid>\` |
| `requested_splash` | string | relative path, launcher-side asset | **policy** | `"EasyAntiCheat/SplashScreen.png"` |
| `wait_for_game_process_exit` | **string** `"true"`/`"false"` | boolean-as-string | **policy** | custom parser — NOT real JSON boolean |
| `hide_bootstrapper` | string `"true"`/`"false"` | boolean-as-string | **policy** | same |
| `hide_gui` | string `"true"`/`"false"` | boolean-as-string | **policy** | same |
| `allow_null_client` | string `"true"`/`"false"` | boolean-as-string | **policy** | same |

**Zero locally-generated fields.** Every key in the current Fortnite
`Settings.json` is authored by the game shipper (Epic). The on-disk
`Settings.json` is byte-equivalent to the shipped `DefaultSettings.json`
after whitespace normalisation — i.e. the launcher has not rewritten it
in place. All *per-install* state lives under
`%AppData%\Roaming\EasyAntiCheat\<productid>\<deploymentid>\` and the
Fortnite installer directory's `Certificates\` sub-folder.

### 3.4 Idiosyncrasy — boolean-as-string **[byte]**

Four fields (`wait_for_game_process_exit`, `hide_bootstrapper`,
`hide_gui`, `allow_null_client`) are the string `"true"` / `"false"`,
not JSON booleans. The launcher's parser (per
`36_launcher_and_easy_services.md` §strings and `SVC_ALL_PLAINTEXT_STRINGS.md`
hits on `true`/`false` constants near `Settings`) does string-compare,
not `strcmp` after boolean-parse. Means: typos silently false-default;
numeric `1`/`0` do nothing. Drift risk: any future schema migration
that changes these to real booleans would require launcher-side parser
rev — flag any build where `Settings.json` contains
`"wait_for_game_process_exit": true` (no quotes) as a schema break.

### 3.5 Fortnite-side mirror of `Settings.json`

`C:\Users\user\Downloads\eac\fortnite_side\Settings.json` is a
pre-pinned copy of the same JSON (byte-equivalent content). Keep in
mind when diffing: the Fortnite mirror is a *snapshot*, not a live
source — compare to the installed `Program Files` copy for drift
detection.

### 3.6 Operational artifacts next to `Settings.json`

`C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\` contains:

| file | size | SHA-256 | head bytes | role |
|---|---|---|---|---|
| `base.cer` | 1,140 | `b67db25da454d789c441e397fc82a6d838de0461b05b1ec34667ba1dc7382349` | `30 82 04 70 30 82 02 58 …` | §1.6 leaf — `prod-fn` cert |
| `base.bin` | 46,982 | `62a00213bb178b055c1aa09a7743f56960c57edeae082af1f019e2ce9fb7cf87` | `45 41 43 00 05 00 00 00 …` | serialized module blob; magic `"EAC\0"` + version `5` |
| `runtime.conf` | 1,108 | `23355cbed29a1b5fe44f09786f0ecb94d8e235552c0f5bc7e7c4763113c1d72e` | `86 87 49 30 a2 6e …` | opaque; entropy `7.955` → encrypted/compressed |

`runtime.conf` tail is a 16-byte arithmetic progression
`cc cf d2 d5 d8 db de e1 e4 e7 ea ed f0 f3 f6 f9` (constant step `+3`) —
likely a known-magic footer or MAC-pad the loader uses as a sanity
check. `ASSUME:` decryption key for `runtime.conf` is derived from
either the `prod-fn` leaf public key hash or a hard-coded value in
b.dll's `.rdata` (no plaintext decrypt attempted — static-only).

---

## 4. Detection / drift vectors added by this gap close

- **Signer-identity drift.** A pinned binary whose Authenticode leaf CN
  is still `EasyAntiCheat Oy` is a pre-2026 build. Build-age bucket
  immediately bisects corpus into "old chain" vs "Epic chain" eras.
- **Leaf serial pin.** Serial `098c9339b51a60b6d52f36b70b5faaa7`
  (Epic Games Inc. leaf) can be pinned by cheats that want to
  detect "is this today's EAC or a rolled one?" — any new serial
  observed is fresh cert issuance by Epic.
- **Intermediate SHA-256 pin.**
  `7b542639508020b157d65aae399699ee4242a1e03f95c5fed89133666bf6c7ed`
  is the exact byte-signature of the embedded Anti-Cheat Integrity
  Intermediate CA1. Any a.dll build where the bytes at `0x000f4d50`
  change signature == private chain rolled. On an 80-year validity
  window (expires 2100-07-02) that should be rare; a mid-term rotation
  would be a hard tell.
- **`deploymentid` ↔ leaf CN coupling.** `Settings.json`'s
  `deploymentid` field doubles as the on-disk directory name for the
  per-deployment `base.cer` leaf. Mismatch (e.g. `Settings.json` says
  one GUID but the live cert is under a different path) means the
  launcher has been redirected to a non-shipping tenant — a cheat using
  a side-loaded `Settings.json` would show this.
- **`Settings.json` schema break.** Booleans becoming real JSON
  booleans or new keys appearing is a schema rev; flag and record.
- **`CheckSum` field.** `0x00101010` is a visually-striking value — not
  a natural `imagehlp!CheckSumMappedFile` output. `ASSUME:` the linker
  filled this with the placeholder and nobody corrected it; irrelevant
  because loaders don't validate `OptionalHeader.CheckSum` for anything
  but drivers in boot start.

---

## 5. Byte-verification appendix

Script used (static-only; no process started, no live memory read):

- `/tmp/claude/.../scratchpad/verify_ca11_pin.py` — needle hits in all
  four PE images (run 2026-12-05).
- `asn1crypto.cms.ContentInfo.load(pkcs7)` on each Security directory
  blob extracted from pefile — yielded all cert fields in §1.
- `asn1crypto.x509.Certificate.load(…)` on `base.cer`, extracted DER
  slices at `0x0f4d50` / `0x2f46c0`, and standalone
  `embedded_launcher_cert.der` / `epic_games_cert.der`.
- All SHA-256/SHA-1/MD5 produced by `hashlib` over the exact byte
  slice of the certificate (not over the cert's TBS block).

### 5.1 `embedded_launcher_cert.der` — identity **[byte]**

| field | value |
|---|---|
| File | `C:\Users\user\Downloads\eac\embedded_launcher_cert.der` |
| Size | 1,428 B |
| SHA-256 | `552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988` |
| SHA-1 | `ddfb16cd4931c973a2037d3fc83a4d7d775d05e4` |
| Subject CN | `DigiCert Trusted Root G4` (self-signed root) |
| Issuer CN | `DigiCert Trusted Root G4` (self) |
| Serial (hex) | `059b1b579e8e2132e23907bda777755c` |
| notBefore / notAfter (UTC) | 2013-08-01 12:00:00 / 2038-01-15 12:00:00 |

This is the self-signed DigiCert Trusted Root G4 the Fortnite launcher
pins — not the cross-signed-by-Assured-ID copy that appears in the
Authenticode timestamp chain (§1.4). Same subject, different serial.
The pinning is explicit — a rotation of the root would require a
Fortnite update, not just a DigiCert-side change.

### 5.2 `epic_games_cert.der` — identity **[byte]**

Byte-identical to the leaf cert in §1.1 (SHA-256
`62db4db5…73cc`, serial `098c9339b51a60b6d52f36b70b5faaa7`). Confirms
the pinned DER on disk is the same leaf embedded in every corpus PE —
no fork between "what the binary is signed with" and "what we believe
the leaf is."

---

## References

- `19_driver_signature_and_cert_chain.md` — prior narrative; now stale
  on signer identity (claimed `EasyAntiCheat Oy`, current is
  `Epic Games Inc.`).
- `36_launcher_and_easy_services.md` — `Settings.json` key semantics;
  referenced for `deploymentid` ↔ cert dir coupling.
- `ARCHITECTURAL_FACTS.md` §9 — two-trust-roots claim; corrected label
  `CA1`/`Intermediate CA1` (not `CA11`/`CA10`).
- `SVC_BDLL_DECRYPT_POPULATE.md` — why b.dll has no Authenticode blob.
- Microsoft Docs — Authenticode PE signature format; RFC 3161 TSP.
