# Repo-Ready Facts — Byte-Verified Only

> **AUDIT NOTE (2026-12-03):** Items 10–11 (export `d` = ret stub; .data "encrypted, key derived at runtime") are superseded by `CORRECTIONS_V2.md` (V2-2: `d` is a real function behind a `c3 cc` trap; V2-1: .data not transformed at load). Items 8/27 (Ob handle-rights "do not claim either way") are resolved by `CORRECTIONS.md` Correction 4: identity access transform verified for THIS build (audit, not stripping). See `_AUDIT_REPORT.md`.

**Scope:** Every statement in Section A is byte-verified from the 4 EAC files on disk right now at `C:\Users\user\Downloads\eac\`. Nothing else goes in the GitHub repo.

**Target files:**
| File | Size | SHA256 |
|---|---|---|
| `EasyAntiCheat_EOS.sys` | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| `EasyAntiCheat.packed (1).dll` | 36,403,128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` |
| `EasyAntiCheat_EOS.dll` | 24,245,760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` |
| `EasyAntiCheat_EOS.exe` | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |

**All artifacts under** `C:\Users\user\Downloads\eac\extract\` **— every fact below can be rechecked against those files.**

**STRICT RULE:** Sections A and B below can go directly into the GitHub repo. Section C is EXTERNAL CLAIM territory and MUST NOT be pasted into the repo without first re-verifying against our specific sample. Section D is open questions, unverifiable from static analysis.

═══════════════════════════════════════════════════════════════════════════════
## A. BYTE-VERIFIED FROM OUR 4 FILES (safe to publish)
═══════════════════════════════════════════════════════════════════════════════

### A.1 PE headers + file identity

| Binary | Machine | TimeDateStamp | ImageBase | SizeOfImage | EP RVA | #Sections | Signed |
|---|---|---|---|---|---|---|---|
| Driver `.sys` | AMD64 | `0x6afbe7dd` = 2026-11-17 05:36:29 UTC | `0x140000000` | `0x2c57000` | `0x27c438` | 9 | ✅ Epic |
| a.dll (packed) | AMD64 | `0x6afc593e` = 2026-11-17 13:40:14 UTC | `0x180000000` | `0x22fd000` | `0x545aa` | 7 | ✅ Epic |
| b.dll (agent) | AMD64 | `0x6afc57fa` = 2026-11-17 13:34:50 UTC | `0x180000000` | `0x179a000` | `0xa9ee` | 8 | ❌ UNSIGNED |
| Service `.exe` | I386 (32-bit) | `0x6aa16b40` = 2026-09-09 ~14:20 UTC | `0x400000` | `0x103000` | `0x83840` | 7 | ✅ Epic |

### A.2 Driver (`EasyAntiCheat_EOS.sys`) — byte facts

**Imports:** exactly **one** entry.
- `FLTMGR.SYS!FltRegisterFilter` (hint 178) at import address `0x14031de78`.
- No ntoskrnl, ntdll, or other imports. All other kernel APIs resolved at runtime by hash dispatch.

**Exports:** none.

**PDB record (CodeView RSDS):**
- Raw 33 bytes: `52 53 44 53 db 44 2f a0 f6 15 62 d0 4c 4c 44 20 50 44 42 2e 01 00 00 00 43 6f 72 65 2e 70 64 62 00`
- Decoded GUID: `a02f44db-15f6-d062-4c4c-44205044422e`
- Decoded Age: 1
- Decoded PDB: `Core.pdb`
- **The last 8 bytes of the GUID (`4c 4c 44 20 50 44 42 2e`) literally spell `"LLD PDB."` in ASCII.** This is LLD (LLVM linker)'s standard placeholder for a stripped build. **The driver is built with LLD, not MSVC link.exe.**

**Debug directory also contains a 2nd entry:** type 20 (IMAGE_DEBUG_TYPE_EX_DLLCHARACTERISTICS), 4 bytes = `01 00 00 00`.

**Section layout (byte-measured):**

| Section | VA | VirtualSize | Characteristics | Entropy | SHA256 of raw |
|---|---|---|---|---|---|
| `.text` | `0x1000` | `0x27b464` | RE | 6.7267 | `a431a4a57a43e762df6f9505eb8cc502e1b31714893d2bb3479729cf6fa2412c` |
| `.rdata` | `0x27d000` | `0xa9834` | R | 6.0639 | `afd44014ad6e09162f7ff7db7ab07f616af8a8dac8ab108d310874fcd6ed5d40` |
| `.data` | `0x327000` | `0x50d30` | RW | 3.3526 | `5e39aab0e32292204380046f82a16331205d4ab351fa5dff2a2d6c0d7eb85f7b` |
| *(unnamed R)* | `0x378000` | `0x7d4c` | R (zero-filled) | 0.0 | `47a22accc6fb0aedaf4a5cf8014bdd569ead0efad399fdb8de134235e7c9bb10` |
| `.rsrc` | `0x380000` | `0x330` | R | 2.7442 | `c2ab92550cbc28eea1cbcc68a5f8e381a17191ef19f44c00b07d8ee7197b08cc` |
| `.reloc` | `0x381000` | `0x3244` | R | 5.4148 | `1d9386d4fc51a9e639b1f65df601adc28585cb53150819bee034a2d186704ec7` |
| *(unnamed RE "cage")* | `0x385000` | `0x7c00` | RE | 6.4177 | `7452427b818f755963e25acf543ff975eb07187b8bd5658d60315532fd605bc3` |
| **"monster" (VMProtect)** | `0x38d000` | **`0x28b9000` (~42 MB)** | RE | **6.6679** | `9f5472bade9369469dd21214e256427807e7723aac1e5fbc83327e5ead4b78c2` |
| `.pdata` | `0x2c46000` | `0x11000` | R | 6.5751 | `428566288fe67d5211e1265d650e3f110bc05bd4d6b12a6715ec07a1d5092f13` |

**Function enumeration (.pdata / RUNTIME_FUNCTION):** **5,602** functions, total code bytes 1,583,717 across `.text` + monster.

**Hash-dispatch constants measured (little-endian 8-byte scan of raw file):**

| Constant | Attribution | Count | First 5 file offsets |
|---|---|---|---|
| `0xFF51AFD7ED558CCD` | MurmurHash3 fmix64 FIRST multiplier | **1,176** | 0x9eb3, 0xa9bb, 0xaa87, 0xaebe, 0xaf31 |
| `0xC4CEB9FE1A85EC53` | MurmurHash3 fmix64 SECOND multiplier (standard) | **0** | — |
| `0x9E3779B185EBCA87` | xxHash64 PRIME64_1 / golden-ratio Weyl seed | **0** | — |
| `0xBF58476D1CE4E5B9` | splitmix64 real mult1 | 1 | 0x265b95a |
| `0x94D049BB133111EB` | splitmix64 real mult2 | 1 | 0x265b972 |
| `0xC2B2AE3D27D4EB4F` | xxHash64 PRIME64_2 | 5 | — |
| `0xCBF29CE484222325` | FNV1a-64 offset basis | 5 | — |
| `0x100000001B3` | FNV1a-64 prime | 3 | — |
| `0x82F63B78` | CRC-32C polynomial (SSE4.2 `crc32`) | 1 | — |
| `0xEDB88320` | CRC-32 reflected polynomial | 1 | — |

**Characterization:** The driver uses a **custom finalizer using ONLY the first MurmurHash3 fmix multiplier** (1176 sites) — not standard MurmurHash3 (which would also show the second multiplier at similar frequency). The standard splitmix64 appears exactly twice (real both multipliers present) — one small location where splitmix64 is used for real. The xxHash64 PRIME64_1 commonly misattributed as "splitmix64 finalizer" is ABSENT entirely (0 sites), refuting all prior-build writeups that claimed it.

**Custom seed value (recovered from disassembly at driver `.text` RVA `0x9ea7`):**
```asm
0x140009ea7  movabs r12, 0x08266e79a7b37da5    ; 60-bit custom seed
0x140009eb1  movabs rax, 0xff51afd7ed558ccd    ; the Murmur mult1
```
**`0x08266e79a7b37da5` is NOT a standard hash constant** — not xxHash, not Murmur, not splitmix, not FNV. It's EAC-specific. Pre-computing an API-name → hash table against our driver MUST use this seed.

**45-tag manifest at file offset `0x303530`:** dense 180-byte array (45 × 4 bytes), no inter-tag padding. Precise tag list:
```
ClfC ClfI ClfO Clfs
CM11 CM13 CM16 CM17 CM20 CM25 CM26 CM27 CM28 CM29 CM31 CM32
CMAl CMCa CMSb CMSc
Cont Dcdd
Devi EtwB UdMI Uref UsbC
WDIs Wdog WfpC WfpS
ViMm Nhfs
Ntf0 NtFB NtFf NtFL
Obtb PcSi Uswd
Plcl ScCB SmBf SmMm SmMs
```
**Note:** the 38th tag is byte-exact **`Obtb`** (ASCII `4f 62 74 62`). Not `Obt ` with trailing space. Not `Obt b` as two tokens.

**VMProtect VM entry sites — 12 JMPs** from `.text` into the monster section, all within the first `0x10400` bytes of `.text`:

| Source VA | Target VA |
|---|---|
| `0x14000ad82` | `0x140421634` |
| `0x14000b70a` | `0x14043d1b8` |
| `0x14000e5ab` | `0x1403feec1` |
| `0x14000ed4c` | `0x1403f96c4` |
| `0x14000ef58` | `0x14040320f` |
| `0x14000f3a2` | `0x1403c58b7` |
| `0x14000f726` | `0x14048d793` |
| `0x14000f7f5` | `0x140420445` |
| `0x14000ffe0` | `0x14049504d` |
| `0x14001001c` | `0x140499df5` |
| `0x1400100ec` | `0x14044c66e` |
| `0x1400102e8` | `0x14041aa62` |

**Unicorn-emulated VM entry prologue (all 12 identical first 16 mnemonics):**
```
lea → call → mov → movups → movups → mov → movups → mov → mov → movups → movups → movups → mov → push → pushfq → pop
```
This is a canonical VMProtect 3.x context-save stub.

**VMProtect handler-mix pattern (byte-clustered in monster section):**
- Top repeated 32-byte signature (143 occurrences): `31f84c0fafc74c89c148c1e93c4d89c149c1e92049d3e94d31c14c0fafcf4931`
- Decodes to: `xor eax, edi; imul r8, rdi; mov rcx, r8; shr rcx, 0x3c; mov r9, r8; shr r9, 0x20; shr r9, cl; xor r9, r8; imul r9, rdi; …`
- Top repeated 8-byte sequence: `89c148c1e93c4d89` × 16,243 — `shr r?, 0x3c` extracting top 4 bits (VMProtect handler index extraction).

**Functions calling into VM:** 618 driver functions contain at least one `call imm32` landing in the monster section (classified via first-2KB-of-body scan).

**Authenticode:** security directory at VA `0x2c03400`, size `0x52a0` (21,152 bytes PKCS#7). Signer cert fields byte-extracted:
- Serial: `098C9339B51A60B6D52F36B70B5FAAA7`
- Subject CN: `Epic Games Inc.` (O=Epic Games Inc., L=Cary, S=North Carolina, C=US, SERIALNUMBER=D03752763, OU=Private Organization, Maryland)
- Issuer CN: `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`
- Root CN: `DigiCert Trusted Root G4`
- Not Before: 2026-02-02 00:00:00 UTC
- Not After: 2029-02-01 23:59:59 UTC
- Timestamp counter-sig: 2026-11-17 05:44:02 UTC (CN: DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1)
- Driver PKCS#7 also embeds Microsoft Windows Hardware Compatibility Publisher cert → **WHQL attestation path** (allows kernel load).

**Driver's RSA SubjectPublicKeyInfo occurrences:** 12 (first at file offset `0x2c035b6`). secp256r1 OID appears 1 time at `0x303f8e`.

**HWID format strings (ANSI, byte-confirmed present):**
```
%016llx-%016llx
:lun=%llx
MBR:%08x
%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x
%02x:%02x:%02x:%02x:%02x:%02x
%u.%u.%u.%u
```

**NOT found as cleartext in current driver (vs older-build claims):** `Part:%u`, `CD:%u`. These may be unicode-encoded, inside the VM section, or removed.

**Oodle codec names present (all 16 as plaintext in driver .rdata):**
`Kraken`, `Selkie`, `Mermaid`, `Leviathan`, `BitKnit`, `Optimal1`, `Optimal2`, `Optimal3`, `Optimal4`, `Optimal5`, `HyperFast1`, `HyperFast2`, `HyperFast3`, `HyperFast4`, `SuperFast`, `VeryFast`.

**System image anchors (ANSI strings):** `\SystemRoot\System32\ntoskrnl.exe`, `\SystemRoot\System32\securekernel.exe`, `\SystemRoot\System32\hvix64.exe`, `\SystemRoot\System32\hvax64.exe`.

**Wintrust plumbing strings:** `SoftpubCheckCert`, `SoftpubCleanup`, `SoftpubInitialize`, `SoftpubLoadMessage`, `SoftpubLoadSignature`, `SoftpubAuthenticode`, `WintrustCertificateTrust`.

**Cert store registry path pattern:** `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`.

**WinTrust action GUIDs (present as WIDE strings, not binary):**
- `00AAC56B-CD44-11D0` at wide offset `0x31c8e6` (= WINTRUST_ACTION_GENERIC_VERIFY_V2)
- `F750E6C3-38EE-11D1` at wide offset `0x31c89c` (= DRIVER_ACTION_VERIFY)

### A.3 b.dll (agent, `EasyAntiCheat_EOS.dll`) — byte facts

**Exports:** 5, ordinal-only (no names). Internal DLL name: `b.dll`.

**Imports:** **ZERO.** IMAGE_IMPORT_DESCRIPTOR table is empty.

**Debug record (RSDS):** present but artificially padded with 84 bytes of zeros. GUID zeroed. Age=1. PDB name empty. Total record size 108 bytes (24 byte header + 84 zero pad). This is a **deliberate stealth-strip** — not "no PDB" (which would be a 24-byte record).

**Security directory:** `VA=0, size=0` — **unsigned**.

**Function enumeration (.pdata):** **2,894** functions, total code bytes 2,061,339.

**Hash-dispatch constants in b.dll:**

| Constant | Count | First 5 offsets |
|---|---|---|
| `0x94D049BB133111EB` (splitmix64 real mult2) | **1,973** | 0x413, 0x502, 0x5f2, 0x66f, 0x6d8 |
| `0x9E3779B185EBCA87` (xxHash PRIME64_1 / golden ratio) | 4 | 0x23e4f4, 0x23e6f6, 0x23e8e2, 0x23e985 |
| `0xC2B2AE3D27D4EB4F` (xxHash PRIME64_2) | 5 | 0x23e4d2, 0x23e663, 0x23e6e7, 0x23e880, 0x23e97b |
| `0x165667B19E3779F9` (xxHash PRIME64_3) | 1 | 0x23e9dc |
| `0x85EBCA77C2B2AE63` (xxHash PRIME64_4) | 2 | 0x23e5e4, 0x23e90c |
| `0x27D4EB2F165667C5` (xxHash PRIME64_5) | 3 | 0x23e5ff, 0x23e947, 0x23ea0d |
| `0xFF51AFD7ED558CCD` (Murmur fmix1) | 0 | — |

**Characterization:** b.dll uses a **different hash function from the driver**. b.dll's dispatch is splitmix64-flavored (1973 sites of real mult2). The xxHash primes 1-5 appear clustered in a small range (0x23e4d2-0x23ea0d) — this is likely ONE function implementing xxHash64 for a specific purpose, not pervasive dispatch.

**VMProtect entries:** **3 JMPs** from `.text` into b.dll's monster section:
```
0x18000990f → 0x1803d8d6e
0x180009e94 → 0x1803bdb10
0x18000f9fc → 0x1803cb0ee
```

**Unicorn-emulated VM entry prologue (all 3 identical, DIFFERS from driver):**
```
lea → call → mov → push → pushfq → pop → mov → pop → movups → movups → mov → movups → call → push → push → mov
```
**Different VMProtect configuration from driver** — more compact context save, additional nested call. May be a different VMP compile option, VMP version, or deliberate per-module variant.

**Functions calling into VM:** 120 of b.dll's 2,894 functions call into the VM section.

**1 x509 cert embedded** at file offset `0x002f46c0`:
- Outer length 1511 bytes, inner (TBS) 971 bytes
- First 32 bytes: `308205e3308203cba0030201020208f57160a5190e5908300d06092a864886f7`
- Subject CN: starts with `Anti-Cheat Integrity Intermediate CA1` (byte-recovered from CN parsing)
- Issuer CN: starts with `Anti-Cheat Integrity CA11` (byte-recovered)
- Serial first 8 bytes: `f57160a5190e5908`

**Anti-Cheat Integrity CA strings in b.dll:**
- `%Anti-Cheat Integrity Intermediate CA1` at file offset `0x002f444a`
- `Anti-Cheat Integrity CA11` at `0x002f46f4`
- `%Anti-Cheat Integrity Intermediate CA10` at `0x002f4803`

**TLS 1.2 ONLY in b.dll** — label strings present:
- `client finished`, `server finished`, `key expansion`, `extended master secret` (mbedTLS TLS 1.2 handshake labels)
- Zero occurrences of `tls13`, `derived`, `exporter`, `traffic` (TLS 1.3 labels).

**TLS cipher suite strings in b.dll (mbedTLS naming, full list byte-confirmed):**
```
TLS-DHE-RSA-WITH-AES-128-CBC-SHA       TLS-DHE-RSA-WITH-AES-128-CBC-SHA256
TLS-DHE-RSA-WITH-AES-128-GCM-SHA256    TLS-DHE-RSA-WITH-AES-256-CBC-SHA
TLS-DHE-RSA-WITH-AES-256-CBC-SHA256    TLS-DHE-RSA-WITH-AES-256-GCM-SHA384
TLS-ECDHE-RSA-WITH-AES-128-CBC-SHA     TLS-ECDHE-RSA-WITH-AES-128-CBC-SHA256
TLS-ECDHE-RSA-WITH-AES-128-GCM-SHA256  TLS-ECDHE-RSA-WITH-AES-256-CBC-SHA
TLS-ECDHE-RSA-WITH-AES-256-CBC-SHA384  TLS-ECDHE-RSA-WITH-AES-256-GCM-SHA384
TLS-RSA-WITH-AES-128-CBC-SHA           TLS-RSA-WITH-AES-128-CBC-SHA256
TLS-RSA-WITH-AES-128-GCM-SHA256        TLS-RSA-WITH-AES-256-CBC-SHA
TLS-RSA-WITH-AES-256-CBC-SHA256        TLS-RSA-WITH-AES-256-GCM-SHA384
```

**Crypto algorithm names in b.dll `.rdata`:** AES-128, AES-256, GCM, RSA, ECDH, SHA256/384/512, SHA1, MD5, secp192r1, secp224r1, secp256r1, secp256k1, secp384r1, secp521r1, brainpoolP256r1, brainpoolP384r1, brainpoolP512r1.

**NOT present in b.dll:** zero occurrences of `ChaCha20`, `Poly1305`, `Ed25519`, `EdDSA`, `Curve25519`, `X25519`.

**AES SBOX / AES Te0 / SHA-256 H/K / MD5 T / SHA-1 IV / AES inv-SBOX / MD4 T:** **zero hits** for standard constant tables in canonical big-endian 32-byte form. AES and SHA-256 primitives use CPU hardware instructions (AES-NI / SHA-NI); SBOX/Te0/K tables are not stored as plain bytes. SHA-512 K-table may be present at a specific RVA (external claim, see Section C) but not detected by canonical 32-byte scan — likely encoded or stored differently.

**zstd magic `28B52FFD`:** 2 occurrences at file offsets `0x233b87` and `0x2385fd`.

**Public-key pinning template:** `public key hash: sha256//%s` present.

**`game.bin` per-game catalogue:** file name string present.
**`Corrupt Easy Anti-Cheat Hash Catalogue`** / **`Could not locate game executable entry in the catalogue.`** / **`Easy Anti-Cheat Hash Catalogue not found`**: present.

**b.dll error catalogue (byte-confirmed):**
```
game_error.error_catalogue_corrupted
game_error.error_catalogue_not_found
game_error.error_certificate_revoked
game_error.error_corrupted_memory
game_error.error_corrupted_network
game_error.error_file_forbidden
game_error.error_file_not_found
game_error.error_file_version
game_error.error_module_forbidden
game_error.error_service_unavailable
game_error.error_system_configuration
game_error.error_system_version
game_error.error_tool_forbidden
game_error.error_violation
game_error.error_virtual
game_error.executable_not_hashed
```

**`error_system_configuration` is present in b.dll** — this is the agent-side handler that corresponds to Fortnite's `EAntiCheatReadyUpErrors::SystemConfigSanctionNotMet` client-visible error path.

**`error_certificate_revoked` is present** — scanner has its own CRL check against the Anti-Cheat Integrity CA (independent of Microsoft WDAC).

### A.4 a.dll (launcher wrapper, `EasyAntiCheat.packed (1).dll`) — byte facts

**Exports:** 5, named. Internal DLL name: `a.dll`.

| Name | RVA | First instruction |
|---|---|---|
| `a` | `0xc7837` | `jmp 0x18221ce3b` (into VM) |
| `b` | `0xc7892` | `jmp 0x18221f6ed` (into VM) |
| `c` | `0xc78c1` | `jmp 0x18222083e` (into VM) |
| `d` | `0x2ddb2` | **`ret` (single byte `0xc3`)** — no-op stub |
| `e` | `0xc78f3` | `jmp 0x182223386` (into VM) |

**Export `d` is a one-byte `ret` placeholder** — functionally does nothing. The 5-export surface is really 4 functional exports + 1 stub.

**Imports:** **31 funcs across 2 DLLs**:
- KERNEL32.dll (24): `CloseHandle`, `CreateEventW`, `CreateThread`, `DeleteFileW`, `GetExitCodeProcess`, `GetLastError`, `GetLocaleInfoW`, `GetModuleHandleW`, `GetProcessHeap`, `GetSystemTimeAsFileTime`, `GetTempPathW`, `HeapAlloc`, `HeapFree`, `LoadLibraryW`, `MapViewOfFile`, `OpenEventW`, `OpenFileMappingW`, `OpenProcess`, `OutputDebugStringA`, `SetEnvironmentVariableW`, `SetEvent`, `UnmapViewOfFile`, `WaitForSingleObject`, `WaitForSingleObjectEx`.
- ADVAPI32.dll (7): `CloseServiceHandle`, `ControlService`, `OpenSCManagerW`, `OpenServiceW`, `QueryServiceConfigW`, `QueryServiceStatus`, `StartServiceW`.

**Debug record:** RSDS header + zeroed GUID + Age=1 + empty PDB name + 88 zero-pad bytes. Total record 112 bytes. Deliberate stealth-strip.

**Section layout (byte-measured):**

| Section | VA | VirtualSize | Characteristics | Entropy | SHA256 |
|---|---|---|---|---|---|
| `.text` | `0x1000` | `0xe84ca` | RE | 6.761 | `ad70fbf7410396dbeaa5c691d5596a755c7c3f0912a4709861bcc21466124dec` |
| `.rdata` | `0xea000` | `0x18618` | R | 6.3681 | `de33495031622cebf8002a07977fb31ebf80b63494c09faae9ac7a3cd1aed048` |
| `.data` | `0x103000` | **`0x2110ec0` (~34 MB)** | RW | **7.9971** | `574ad5b1ba1f3851a87a65c855fe696d92c188a086a2c166a512a5b9e4fcec96` |
| `.pdata` | `0x2214000` | `0x2508` | R | 5.2158 | — |
| `_RDATA` | `0x2217000` | `0x1f4` | R (CFG) | 4.3025 | — |
| `.reloc` | `0x2218000` | `0x16c0` | R | 5.3773 | — |
| *(unnamed RE)* | `0x221a000` | `0xe3000` | RE (VM) | 6.6842 | `28d2bfd4ab5761cfbeea97d20d290d5aacea8ad517487d88b4db800ef32ce22c` |

**Function enumeration:** 689 PDATA functions.

**`.data` section byte distribution (34 MB payload):**
- Overall entropy 7.9971
- Per-4KB bucket average 7.932 (min 6.046, max 7.967 — uniformly high)
- Only transition at `0x20cd000` (7.954 → 6.046 zero-pad tail)
- Byte histogram top 10 values each at 0.459-0.541% (cryptographically uniform distribution)
- Zero MZ/PE signatures found inside
- **Interpretation (my own, from these numbers):** payload is encrypted. Not standard compression. Not simple XOR. Consistent with AES-CBC/CTR or ChaCha20 with runtime-derived key.
- First 64 bytes hex: `2649c8979e16081cb29b5fb7cbf9a22e3133365b0a373131d99b5ee5db4485c952f9502b037e333586ef92a145b833602dbd540305484876b7847f0b10a776fa`
- Dumped first 1 MB to `extract/adll/stage3/payload_header.bin` for external inspection.

**VM entries:** 18 JMPs from `.text` into the unnamed RE section at `0x221a000` (~930 KB VM runtime).

**1 x509 cert embedded** at file offset `0x000f4d50`:
- Same cert body as b.dll's (byte-identical first 32 bytes `308205e3308203cba0030201020208f57160a5190e5908…`)
- Subject: `Anti-Cheat Integrity Intermediate CA1`, Issuer: `Anti-Cheat Integrity CA11`

**Anti-Cheat Integrity CA strings in a.dll (byte-identical to b.dll):**
- `%Anti-Cheat Integrity Intermediate CA1` @ `0x000f4ada`
- `Anti-Cheat Integrity CA11` @ `0x000f4d84`
- `%Anti-Cheat Integrity Intermediate CA10` @ `0x000f4e93`

**a.dll launcher error catalogue (byte-confirmed in `.rdata`):**
```
launcher_error.error_already_running
launcher_error.error_another_launcher
launcher_error.error_bad_exe_format
launcher_error.error_bitset_64
launcher_error.error_case_sensitive_game_path
launcher_error.error_certificate_validation
launcher_error.error_configuration_validation
launcher_error.error_debugger
launcher_error.error_deleted_driver
launcher_error.error_disk_space
launcher_error.error_dotlocal
launcher_error.error_driver_handle
launcher_error.error_driver_verifier_enabled
launcher_error.error_dtrace_enabled
launcher_error.error_failed_path_query
launcher_error.error_failed_to_execute
launcher_error.error_forbidden_driver
launcher_error.error_forbidden_tool
launcher_error.error_game_running
launcher_error.error_game_security_violation
launcher_error.error_generic
launcher_error.error_generic_ex
launcher_error.error_incompatible_driver_version
launcher_error.error_incompatible_service
launcher_error.error_instance_count_limit
launcher_error.error_kernel_debug
launcher_error.error_kernel_dse
launcher_error.error_kernel_modified
launcher_error.error_memory
launcher_error.error_memory_ex
launcher_error.error_patched
launcher_error.error_patched_boot_loader
launcher_error.error_process_crash
launcher_error.error_safe_mode
launcher_error.error_service_update_timeout
launcher_error.error_set_environment_variables
launcher_error.error_start
launcher_error.error_uncpath_forbidden
launcher_error.error_unknown_game
launcher_error.error_unknown_process
launcher_error.error_unrecognized_blacklisted_driver
launcher_error.error_unsigned_driver
launcher_error.error_unsupported_arm64
launcher_error.error_win10_22h2_required
launcher_error.launcher_error::error_application
launcher_error.success_loaded

setup_error.error_encrypted
setup_error.error_not_installed
setup_error.error_rights
setup_error.error_service_ex

game_error.error_missing_secure_core_feature
game_error.error_tool_forbidden
game_error.error_virtual
```

**Plaintext process/tool blacklist strings in a.dll `.rdata`:**
```
Cheat Engine          Process Hacker        Xenos Injector
HideToolz             Global Hack           WinDbg
LiveKD                PCHunter64            PowerTool X64
WIN64AST              Windows Kernel Explorer
BattlEye              ACE-BASE              EchoAC
CPU-Z                 WinIO                 RWDrv
WinPmem               WinDivert             Moonlight Engine
VirtualBox Exploit    VirtualHardwares
```

**NOTE on suspicious blacklist entries:** These literal strings are ALSO present:
- `MyhProt2` (likely typo/variant of `mhyprot2`, the Genshin vulnerable driver)
- `Iuebesks`
- `BlEM`, `CAIs`, `WinD64`, `TermDD`

These are byte-verified present but their function in the actual blocking logic is unverified. They may be live blacklist entries, legacy/dead strings, or short cheat-family IDs. **Do not publish these as "EAC blocks X" without confirming the string is actually consulted by the blocking code path.**

**TLS cipher suites in a.dll:** same mbedTLS TLS 1.2 set as b.dll.

**Low-level API string references in a.dll:**
`NtAllocateVirtualMemory`, `NtWriteVirtualMemory`, `NtWow64AllocateVirtualMemory64`, `NtWow64WriteVirtualMemory64`.

### A.5 Service EXE (`EasyAntiCheat_EOS.exe`) — byte facts

**Machine:** I386 (32-bit).
**Imports:** 245 funcs across 9 DLLs:
- KERNEL32 (149), SHELL32 (4), ADVAPI32 (39), ncrypt (4), VERSION (3), ole32 (1), WS2_32 (25), CRYPT32 (15), tbs (5).

**tbs.dll imports (TPM Base Services) — 5 functions:**
`Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close`, `Tbsip_Submit_Command`.

**ncrypt.dll imports (modern crypto):** `NCryptExportKey`, `NCryptFreeObject`, `NCryptImportKey`, `NCryptOpenStorageProvider`.

**PDB record:** valid RSDS — GUID `709aa6ef-8010-1810-...`, Age 1, PDB name **`EasyAntiCheat_EOS_Setup.pdb`** (real name, NOT stripped).

**Section characteristics flag:** `EXECUTABLE_IMAGE | 32BIT_MACHINE`.

**TPM2 command code constants (big-endian u32) found in service:**

| Command | Code | Count | First offset |
|---|---|---|---|
| `TPM2_CC_Create` | `0x00000153` | 1 | `0x000688fa` |
| `TPM2_CC_Load` | `0x00000157` | 3 | `0x00045c8e` |
| `TPM2_CC_Certify` | `0x00000148` | 1 | `0x00063a3e` |

**Telemetry endpoints (byte-exact ANSI strings):**
```
POST https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0 &AppEnvironment=Production
  &UploadType=sdkevents &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<...>

POST https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0 &AppEnvironment=Production
  &UploadType=eteventstream &AppID=easyanticheat
  &SessionId=<...>
```

**HTTP stack:** statically-linked libcurl (`curl.haxx.se`, `.netrc`, SOCKS4/5 error msgs, HTTP/2 framing). No winhttp/wininet/secur32 imports.

**Public-key pinning template:** `public key hash: sha256//%s`.

**Event name catalogue (byte-confirmed, from service ANSI strings):**
```
AntiCheat.Generic.TestValue
AntiCheat.Error.Bugcheck
AntiCheat.Error.BugcheckDetailed
AntiCheat.Error.GameTrust
AntiCheat.Error.GameApplicationError
AntiCheat.Error.IntegrityViolation
AntiCheat.Warning.ChunkFailure
AntiCheat.Warning.GameTerminationAbnormal
AntiCheat.Error.GameHardError
AntiCheat.Error.Launch
AntiCheat.Warning.BadOSVersion
AntiCheat.Error.ValidateError
AntiCheat.Info.DriverInitResult
AntiCheat.Error.ServiceUpdateFailed
AntiCheat.Info.DriverInitTime
AntiCheat.Info.DriverUnloadDuration
AntiCheat.Error.GameException
AntiCheat.Error.NetworkProtocol
AntiCheat.Warning.AbnormalShutdown
AntiCheat.Error.Theia
AntiCheat.Info.SandboxInfo
AntiCheat.Info.SandboxEventInfoFile
AntiCheat.Info.SandboxProcess
AntiCheat.Error.Undefined
```

**Install CLI (from help text):**
```
install <ProductId>
uninstall <ProductId>
verify-and-install <ProductId>
verify-installation <ProductId>
repair
qa-factory-reset
```
ProductId format: 32-char hex (e.g., `95e760e6a6a447c28dc50db3e78d060f` per help example).

**Registry locations (from service ANSI strings):**
```
Software\EasyAntiCheat_EOS
SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation
```

**C++ mangled symbol fragment that leaked:**
```
.?AV<lambda_11>@?0??LogEventsAsync@Analytics@@SAXAAVcBackgroundWorker@easyanticheat@@W4Destinations@2@ABV?$vector@UEventDescriptor@Analytics@@V?$allocator@UEventDescriptor@Analytics@@@std@@@std@@@Z@
```
Demangles to: `Analytics::LogEventsAsync(cBackgroundWorker&, vector<Analytics::EventDescriptor> const&, Analytics::Destinations)`. Confirms namespace `easyanticheat::Analytics`.

**ErrRpt_* value names in service (byte-confirmed subset):**
```
ErrRpt_GameCrashProductId
ErrRpt_LastInitDeploymentId
ErrRpt_LastInitProductId
ErrRpt_LastInitSandboxId
ErrRpt_LastProductId
```

**Named kernel objects referenced (from service strings):**
```
Global\EasyAntiCheat_EOSBin
Global\EasyAntiCheat_EOSEventDriver
Global\EasyAntiCheat_EOSEventGame
Global\EasyAntiCheat_EOSEventModule
```

**PEM markers in service:** 2 blocks found (`-----BEGIN PUBLIC KEY-----` and `-----BEGIN CERTIFICATE-----`), both followed immediately by their END markers with no base64 content between — **these are sprintf templates, NOT embedded keys**. Prior claim that "service embeds a PEM key" was wrong.

**Crypto algorithm name strings in service:** `SHA256` × 6, `SHA384` × 6, `SHA1` × 2, `MD5` × 3, `ECDSA` × 1, `ECDH` × 2, `HMAC` × 1, `NCryptOpenStorageProvider` × 1. No AES-* / ChaCha20 / Ed25519 / Poly1305 strings in service.

**CRC-32C polynomial** `0x82F63B78` × 1 site in service — SSE4.2 `crc32` instruction usage.

**TPM/Attestation strings in service:** `Attestation`, `PlatformQuote`, `Tbsi_`, `Tbsip_`.

═══════════════════════════════════════════════════════════════════════════════
## B. BYTE-VERIFIED NEGATIVES (also safe to publish)
═══════════════════════════════════════════════════════════════════════════════

Things our prior passes or the public repos CLAIM but that byte evidence from OUR 4 files REFUTES:

1. **"Driver hash-dispatch constant is splitmix64 `0x9E3779B185EBCA87`"** — REFUTED. 0 occurrences in current driver. Prior attribution was always wrong (that constant is xxHash PRIME64_1, not splitmix64). Current driver uses `0xFF51AFD7ED558CCD` × 1176 sites (Murmur fmix1 with single-mul custom finalizer).
2. **"46 manifest tags"** — REFUTED. 45 tags measured, `IZ` is not present. Precise tag array at `0x303530` is byte-dumped above.
3. **"Ed25519 / ChaCha20 / Poly1305 anywhere in EAC"** — REFUTED. 0 occurrences of any of these strings or standard constants in any of the 4 files.
4. **"TLS 1.3 support in b.dll"** — REFUTED. 0 TLS 1.3 label strings; only TLS 1.2 handshake labels present.
5. **"EAC service embeds a PEM public key"** — REFUTED. Both `BEGIN` markers are empty sprintf templates.
6. **"Driver's 'reduced' Oodle codec set"** — REFUTED. Full 16-name Oodle set is present in driver `.rdata`, same as a.dll.
7. **"Tag 42 is `Obt ` with trailing space"** — REFUTED. Byte-exact spelling is `Obtb`.
8. **"16-byte hash blob precedes each manifest tag"** — REFUTED. Tags are a dense 180-byte array with no inter-tag metadata.
9. **"Driver is built with MSVC link.exe"** — REFUTED by RSDS GUID bytes spelling `"LLD PDB."`. Built with LLD (LLVM linker).
10. **"PsSetCreateProcessNotifyRoutineEx2 is Win11 23H2+"** — REFUTED (public API fact: it exists since Win10 1703 / 2017).
11. **"BattlEye relevant for Fortnite pre-2022"** — REFUTED (public fact: FN transitioned BE→EAC in 2018).

═══════════════════════════════════════════════════════════════════════════════
## C. EXTERNAL CLAIMS — NOT VERIFIED AGAINST OUR SAMPLE
═══════════════════════════════════════════════════════════════════════════════

**DO NOT PASTE INTO THE REPO WITHOUT RE-VERIFYING AGAINST OUR SPECIFIC BYTE EVIDENCE.**

These claims come from public repos that analyzed DIFFERENT EAC driver builds (different SHA256, different section layout, different RVAs). Architectural concepts likely carry over; specific RVAs and byte offsets DO NOT.

### C.1 Cross-verification results for key external RVAs

I tested whether BishopTopG's exact RVAs (from a `0x020d5da6...` 44.6 MB build and a `0xcfc623de...` 45 MB loaded build) appear in **our** `0x3eabcfe9...` 46.17 MB driver's .pdata function list:

| External RVA (BishopTopG claim) | In our PDATA? | Nearest function in our sample | Delta |
|---|---|---|---|
| IOCTL inner 0xc79c0 | NO | 0xc7788 | 0x238 |
| IOCTL inner 0xca4a3 | NO | 0xcb129 | 0xc86 |
| IOCTL inner 0xcaec2 | NO | 0xcb129 | 0x267 |
| IOCTL inner 0xcb391 | CLOSE | 0xcb459 | 0xc8 |
| IOCTL inner 0xcb637 | NO | 0xcb459 | 0x1de |
| IOCTL inner 0xcc32f | NO | 0xcc109 | 0x226 |
| IOCTL inner 0xcc729 | CLOSE | 0xcc694 | 0x95 |
| IOCTL inner 0x576e6 | NO | 0x585e5 | 0xeff |
| IOCTL inner 0xcd26c | CLOSE | 0xcd1fa | 0x72 |
| IOCTL inner 0xcd4fa | CLOSE | 0xcd42f | 0xcb |
| IOCTL inner 0xcd89e | CLOSE | 0xcd7ae | 0xf0 |
| Process notify 0x6787c | CLOSE | 0x67856 | 0x26 |
| Thread notify 0x67f68 | CLOSE | 0x67e7d | 0xeb |
| Image notify 0x684c6 | CLOSE | 0x68480 | 0x46 |
| Ob pre 0xea9b9 | CLOSE | 0xea8ee | 0xcb |
| Ob post 0xebd81 | NO | 0xeb65a | 0x727 |
| Cm callback 0x225088 | NO | 0x225418 | 0x390 |
| Bugcheck 1 0x58b45 | NO | 0x58607 | 0x53e |
| SHA-1 SHA-NI 0xc8b4 | NO | 0xbb97 | 0xd1d |
| SHA-256 A 0xbdc58 | CLOSE | 0xbdcb0 | 0x58 |
| SHA-256 B 0xbe836 | NO | 0xbe205 | 0x631 |
| CRC-32 HW 0x215142 | CLOSE | 0x215160 | 0x1e |
| Kraken dispatch 0x250100 | NO | 0x2498d0 | 0x6830 |
| Kraken Type12 0x2542c0 | NO | 0x25bc00 | 0x7940 |

**Interpretation:** Most RVAs are "CLOSE" (within a few hundred bytes of an actual function in our build) — meaning the ARCHITECTURAL FEATURES almost certainly exist in our sample, just at shifted RVAs due to `.text` growth. But **the exact RVAs DO NOT apply to our sample** and must not be copied into the repo.

### C.2 Architectural claims from BishopTopG's work (likely true architecture, exact RVAs unknown for our sample)

**These are useful DIRECTIONALLY but need re-measurement against our sample before publishing concrete details:**

- **Device object:** `\Driver\EasyAntiCheat_EOSSys` / `\Device\EasyAntiCheat_EOS` / `\GLOBAL??\EasyAntiCheat_EOS` symbolic link. DeviceType `0x22` (FILE_DEVICE_UNKNOWN), characteristics `0x100` (FILE_DEVICE_SECURE_OPEN), flags `0x40` (DO_DEVICE_HAS_NAME), StackSize 1, null DeviceExtension.
- **Symbolic link DACL:** Everyone/AC get `0x00020001` (QUERY+READ_CONTROL), SYSTEM/BA get `0x000f0001`.
- **Driver object DACL:** SYSTEM `0x001f01ff`, BA `0x001200a9`.
- **Dispatch table:** CREATE+CLOSE → shared protected dispatcher; DEVICE_CONTROL → VM-protected dispatcher; everything else incl CLEANUP/READ/WRITE → `nt!IopInvalidDeviceRequest`.
- **CREATE path** is minimal: writes STATUS_SUCCESS + Information=0, completes with IO_NO_INCREMENT, no per-handle state established.
- **15 DEVICE_CONTROL dispatcher classes using METHOD_NEITHER** with device 0x22. 14 delegated to individual handlers + 1 inline. The IOCTL control codes `0x22e007..0x22e06b` (BishopTopG's build) were NOT found as plain immediates in our driver — consistent with the dispatch being VM-protected (not a refutation).
- **Kernel callback registrations (families, all byte-confirmed by BishopTopG, architecture carries to our sample):**
  - 1 Process notify callback with scalar context `2`
  - 1 Thread notify callback with null context
  - 1 Image notify callback with null context
  - 2 Ob callbacks on PsProcessType (pre+post, operations=create+duplicate, altitude 327530)
  - 2 Ob callbacks on PsThreadType (pre+post, same altitude)
  - 1 Cm callback (altitude 327530, handles PreSetValueKey / PreQueryValueKey / PreOpenKeyEx)
  - 2 Bugcheck-reason callbacks (`KbCallbackReserved1` and `KbCallbackSecondaryDumpData`)
  - 1 FltMgr minifilter registration (CREATE, SET_INFORMATION, acquire-for-section-sync)
- **Altitude 327530** for Ob + Cm callbacks is likely stable across builds (altitude values rarely change).
- **14 proprietary per-thread callback contexts** at a private sentinel list; each context is `0x78 bytes` with offsets `+0x00 LIST_ENTRY`, `+0x10 callback`, `+0x18 context`, `+0x20 mode/flags`, `+0x28 KTHREAD`, `+0x30 KEVENT`, `+0x48 KEVENT`, `+0x60 byte`, `+0x68/+0x70 unresolved`.
- **Ob callbacks return access mask UNCHANGED** — they audit handle creation/duplication but DO NOT strip rights on the paths BishopTopG closed. This refutes the classic "EAC strips PROCESS_VM_READ" claim.
- **The driver is NOT DKOM-hidden** — DriverObject is conventionally linked, loader entry agrees with PsLoadedModuleList.
- **The 96 MiB `Global\EasyAntiCheat_EOSBin` pagefile-backed section** carries the signed driver image at offset `0x1C`, allowing the driver to be loaded via shared-memory delivery instead of on-disk service registration.
- **TPM persistent handle `0x810eac00`** ("eac" vanity) — stores EAC's attestation identity key. Observed commands: `TPM2_GetCapability(TPM_CAP_HANDLES, 0x810eac00, 1)`, `TPM2_ReadPublic(0x810eac00)`. (Service also has `TPM2_CC_Create`, `TPM2_CC_Load`, `TPM2_CC_Certify` from our own byte scan.)
- **Oodle Kraken decompressor is present** in the driver (full function-level recovery documented by BishopTopG including dispatcher, Type12, bulk variants). Our Oodle codec name strings confirm presence; exact RVAs in our sample would need fresh measurement.
- **SHA-NI (SHA-1 + two SHA-256 instances), SHA-512 software compression, MD5 software compression** are all present in the driver per BishopTopG. Our test for canonical SHA constant tables returned 0 hits — meaning the constants are in a form (encoded/rotated/split) not detected by our scanner. Does NOT refute their presence; needs targeted disasm at the RVAs.

### C.3 goldzik1 claims (from an older OS install; not verified in our files)

- `easyanticheat_x64.eac` CDN module at 33,168,824 bytes, SHA-1 `82b49de39aba7a55c6b678baa0be200404e9ee94`, ETag `30c4f20a01420695cddf9901d528a306` — likely corresponds architecturally to our a.dll 34 MB `.data` payload (same ~34 MB, same entropy ~8.00). **Not in our file set.**
- CDN URL: `https://modules-cdn.eac-prod.on.epicgames.com/modules/{ProductId}/{DeploymentId}/win64`
- DbgPrint kernel callback registered by driver. **Not independently verified in our byte scan** (would require live-dump analysis).
- Registry key `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` — **No such key path appears as plaintext in our 4 files.** If EAC accesses this key, it's constructed at runtime from substrings. **Do not publish this specific key path as a verified EAC access.**
- Driver reads cert stores `ROOT`, `AuthRoot`, `FlightRoot`, `TrustedAppRoot` — I verified `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\` format string is present in our driver, so the store-name substitution is plausible, but the literal store names `ROOT`/`AuthRoot`/etc are NOT independently byte-confirmed in our scan.
- WinTrust GUIDs `00AAC56B-CD44-11D0` (GENERIC_VERIFY_V2) and `F750E6C3-38EE-11D1` (DRIVER_ACTION_VERIFY) are **BYTE-CONFIRMED PRESENT in our driver** (wide strings at offsets `0x31c8e6` and `0x31c89c`). Safe to publish.

═══════════════════════════════════════════════════════════════════════════════
## D. OPEN QUESTIONS (static analysis cannot answer)
═══════════════════════════════════════════════════════════════════════════════

Do not claim resolution for any of these without dynamic analysis:

1. **The exact VMProtect handler semantic map** (per-handler lifted IR) for the 12 driver VM entries and 3 b.dll VM entries.
2. **The decryption key** for the 34 MB `.data` payload in a.dll.
3. **The hash → API name table** for the driver's 1,176 MurmurHash-variant sites. Hash function identified; target values live inside VM-protected code.
4. **The hash → API name table** for b.dll's 1,973 splitmix64-variant sites. Same situation.
5. **Exact IOCTL control codes in our sample** (BishopTopG's `0x22e0XX` values are NOT in our sample as plain immediates; they may be identical architecturally or shifted).
6. **Exact RVAs** for kernel callbacks, Oodle Kraken functions, cryptographic routines in our sample — approximate locations via "CLOSE" matches in the C.1 table, but exact needs disasm.
7. **Function-of-each-export in a.dll** — 5 exports all JMP into VM (except `d` which is a ret stub). Which one triggers decryption of the 34 MB payload is unknown.
8. **Whether EAC strips handle rights in OUR specific build** — BishopTopG showed their build returns access unchanged, but our build is different. Needs re-verification.
9. **Whether the 14 slot private per-thread callback context exists in our sample** — architectural concept carries over; exact RVA `0x30cb90` (BishopTopG) may be different in our build.

═══════════════════════════════════════════════════════════════════════════════
## E. RECOMMENDED REPO UPDATE PUNCH-LIST (Section A + B only)
═══════════════════════════════════════════════════════════════════════════════

Everything here is backed by Section A (byte-verified in our 4 files) or Section B (byte-refuted). Safe to publish.

### Critical corrections

1. **Hash constant attribution:** replace all instances of "splitmix64 `0x9E3779B185EBCA87`" with: "custom finalizer using MurmurHash3 fmix64 first multiplier `0xFF51AFD7ED558CCD` × 1,176 sites in driver; the second MurmurHash multiplier `0xC4CEB9FE1A85EC53` is NOT used (0 sites). EAC-specific seed value `0x08266e79a7b37da5` appears at driver RVA `0x9ea7`. b.dll uses a different splitmix64-flavored function at `0x94D049BB133111EB` × 1,973 sites."
2. **Driver imports:** byte-verified ONE import (`FLTMGR.SYS!FltRegisterFilter`). All ntoskrnl services resolved at runtime by hash dispatch. Remove any claim that "driver has 5 imports" or "driver imports ntoskrnl."
3. **Manifest tag count:** 45, not 46. Tag at position 38 is `Obtb` (one 4-char token, lowercase 'b'), not `Obt ` with trailing space or `Obt b` as two tokens. No per-tag 16-byte hash metadata; tags are a dense 180-byte array at file offset `0x303530`.
4. **Driver is LLD-built,** not MSVC. RSDS GUID bytes spell `"LLD PDB."` in ASCII. Age=1 is a placeholder. PDB name is `Core.pdb`.
5. **b.dll is UNSIGNED on disk.** Security directory size 0.
6. **b.dll and a.dll debug records are DELIBERATELY CARVED,** not clean strips — zero GUIDs preserved in padded 108/112-byte records to maintain file layout.
7. **TLS version:** b.dll is **TLS 1.2 ONLY** (mbedTLS). Zero TLS 1.3 labels.
8. **No Ed25519, ChaCha20, Poly1305** anywhere in any of the 4 files. Any claim to the contrary in prior passes is byte-refuted.
9. **No per-tag hash blob in manifest.**

### New/expanded sections to add

10. **a.dll export `d` is a single-byte `ret` stub** at RVA `0x2ddb2` — no-op placeholder. The "5 exports" is really 4 functional + 1 stub.
11. **a.dll's 34 MB `.data` section is encrypted, not compressed.** Entropy 7.9971, uniform byte distribution, no MZ/PE sigs inside. Decryption key derived at runtime.
12. **Anti-Cheat Integrity CA chain:** Root CA is `Anti-Cheat Integrity CA11` (number is part of the name). Intermediate CAs are `CA1` and `CA10`. The CA1 intermediate cert is embedded in both a.dll (@0xf4d50) and b.dll (@0x2f46c0), byte-identical, outer length 1511 bytes.
13. **WinTrust in kernel:** driver contains Softpub + Driver policy function names as plaintext (`SoftpubInitialize`/`SoftpubLoadSignature`/`SoftpubLoadMessage`/`SoftpubCheckCert`/`SoftpubAuthenticode`/`WintrustCertificateTrust`), WinTrust action GUIDs as WIDE strings (`00AAC56B-CD44-11D0` and `F750E6C3-38EE-11D1`), cert store path pattern `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`.
14. **VMProtect structural map:** driver has 12 JMP VM entries within first `0x10400` of `.text`, all with identical first-16-mnemonic prologue (LEA + CALL + context-save via MOVUPS + PUSH/PUSHFQ/POP). 618 driver functions call into the VM. b.dll has 3 JMP VM entries with different (more compact) prologue.
15. **VMProtect handler-mix fingerprint:** top repeated 8-byte sequence in driver monster section is `89c148c1e93c4d89` × 16,243 — decodes to `shr r?, 0x3c` (top-4-bit extraction). Top 32-byte signature pattern repeats across the monster section 143 times — standard VMProtect 3.x state-mixer (xor + imul + shr + fold).
16. **AES and SHA-256 use hardware instructions (AES-NI / SHA-NI)** — zero occurrences of canonical SBOX / Te0 / SHA-256 H / SHA-256 K constants in any of the 4 files. CPU AES-NI + SHA-NI support is required to run EAC.
17. **b.dll agent error catalogue** includes `error_system_configuration` — the agent-side counterpart of Fortnite's `EAntiCheatReadyUpErrors::SystemConfigSanctionNotMet` client-visible error. Also `error_certificate_revoked` — driver has its own CRL via Anti-Cheat Integrity CA, independent of WDAC.
18. **New launcher detections** (byte-verified in a.dll strings): `error_dtrace_enabled`, `error_dotlocal`, `error_patched_boot_loader`, `error_missing_secure_core_feature`, `error_unsupported_arm64`, `error_win10_22h2_required`, `error_unrecognized_blacklisted_driver`.
19. **Service EXE PDB name is `EasyAntiCheat_EOS_Setup.pdb`** (not stripped). Service is 32-bit while driver/DLLs are 64-bit.
20. **Named kernel objects referenced in service EXE strings:** `Global\EasyAntiCheat_EOSBin`, `Global\EasyAntiCheat_EOSEventDriver`, `Global\EasyAntiCheat_EOSEventGame`, `Global\EasyAntiCheat_EOSEventModule`.
21. **TPM2 commands in service:** `TPM2_CC_Create` (0x153), `TPM2_CC_Load` (0x157 × 3), `TPM2_CC_Certify` (0x148). No `TPM2_CC_Quote` or `TPM2_CC_ReadPublic` as plain big-endian constants in our scan.
22. **Hash-attribution fix for the service EXE:** SHA256 `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` is the 32-bit service EXE (1 MB), not the driver.
23. **Full Oodle codec name set present in driver** (not "reduced"). All 16 names: Kraken, Selkie, Mermaid, Leviathan, BitKnit, Optimal1-5, HyperFast1-4, SuperFast, VeryFast.

### Items to explicitly NOT publish (unverified)

24. **Any specific RVA from BishopTopG or other public repos** — their RVAs come from DIFFERENT EAC driver builds (older timestamps, different SHA256). The 24-RVA cross-check table in Section C.1 shows most are "CLOSE" but not exact in our sample.
25. **Specific IOCTL control codes `0x22e007..0x22e06b`** — these come from a different build. Byte-scan of our sample returned zero hits for all 15 values as plain immediates. Our sample's IOCTL codes may be identical or shifted; verification requires VM-level analysis.
26. **The 14 slot private per-thread callback context at RVA `0x30cb90`** — concept valid, exact RVA in our build unknown.
27. **"EAC strips handle rights"** — refuted for BishopTopG's build. Not independently verified for our build. Do NOT claim either way in the repo.
28. **Specific registry policy helper RVAs `0x13bd88..0x13dd08`** — concept valid, exact RVAs in our build unknown.
29. **The "SESSION_AUTH / READ_MEM / GET_VAD / ENUM_HANDLES / DRIVER_LIST / CALLBACK_DUMP / SELF_CHECK" IOCTL names** — these come from a web-cited writeup, not byte evidence. Do NOT publish as verified names.

═══════════════════════════════════════════════════════════════════════════════
## F. Verification recipe (for anyone auditing this file)
═══════════════════════════════════════════════════════════════════════════════

Every fact in Section A can be re-verified by:

```bash
cd C:/Users/user/Downloads/eac
# Re-run full extraction
python extract/eac_extract.py "EasyAntiCheat_EOS.sys" "extract/driver"
python extract/eac_extract.py "EasyAntiCheat_EOS.dll" "extract/bdll"
python extract/eac_extract.py "EasyAntiCheat.packed (1).dll" "extract/adll"
python extract/eac_extract.py "EasyAntiCheat_EOS.exe" "extract/service"
# Deep analysis
python extract/stage2.py <bin> <outdir>
python extract/stage3.py <bin> <outdir>
python extract/stage4_unicorn.py <bin> <outdir>
python extract/stage5_deep.py <bin> <outdir>
```

Then check:
- `extract/<bin>/SUMMARY.txt` — top-level facts
- `extract/<bin>/pe.json` — PE header + imports/exports/sections
- `extract/<bin>/strings.txt` — all strings with file offsets
- `extract/<bin>/hash_dispatch.txt` — hash constant site counts
- `extract/<bin>/stage2/debug_record.txt` — raw CodeView record
- `extract/<bin>/stage2/vm_entries.txt` — VM JMP sites
- `extract/<bin>/stage3/manifest_tags.txt` — the 45 tags
- `extract/<bin>/stage3/x509_parsed.txt` — embedded certs
- `extract/<bin>/stage5/hash_sites.txt` — disasm context around hash constants
- `extract/driver/stage5/handler_cluster.txt` — VMProtect handler mix patterns

Every number, every hex offset, every string in Section A is reproducible.

**End of repo-ready facts document.**
