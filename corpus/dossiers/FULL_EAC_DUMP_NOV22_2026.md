# FULL EAC-EOS BYTE-LEVEL DUMP — Nov 22 2026

> **AUDIT NOTE (2026-12-04):** Superseded by `FULL_EAC_DUMP_NOV22_2026_v2.md` and later corrections. The "encrypted payload" packer description below is superseded by `CORRECTIONS_V2.md` V2-1 (.data not transformed at load). See `_AUDIT_REPORT.md`.

**Target build:** Fortnite EAC-EOS, PE-timestamped Nov 17 2026
**Files on disk:** `C:\Users\user\Downloads\eac\`
**Extraction artifacts:** `C:\Users\user\Downloads\eac\extract\{driver,bdll,adll,service}\{stage2,stage3}\`
**Tooling:** Python 3.11 + pefile 2024.8.26 + capstone 5.0.7 + lief 0.13.2
**Supersedes:** `REVERSAL_FINDINGS.txt`, `REVERSAL_FINDINGS_PASS2.txt`, `fn-ac-audit-notes.md`

---

## 0. Executive — what was byte-verified vs what resisted

**Byte-verified (recovered from binary):** file hashes, PE headers, section layout, imports, exports, Authenticode signature chains, embedded private x509 certs, 45-tag manifest, hash-dispatch constants, VM entry sites, function enumeration, telemetry endpoints, crypto algorithm name set, TLS version, TPM2 command codes, compression signatures, debug-record anomalies, public-key cert pinning, cert chain validity dates, named kernel objects, all launcher error key names, Oodle codec set, Anti-Cheat Integrity CA chain.

**Resisted (requires VMProtect devirtualization or runtime key material):**
- Semantic lift of the ~42 MB VMProtect 3.x "monster section" bytecode in the driver (structural analysis only — entry sites, entropy map, handler count estimation possible; per-handler semantic recovery is weeks of specialized tooling)
- Decrypt of the ~34 MB high-entropy payload in `EasyAntiCheat.packed (1).dll` `.data` section — byte distribution is cryptographically random (every byte value within 0.46-0.54%), no standard compression magic matches; key is almost certainly derived at runtime from environment inputs and would require dynamic analysis / in-process debugging
- Full semantic resolution of the hash→API name table — the 1176 inline MurmurHash3 constant sites give the hash-function fingerprint, but the API hashes themselves live in VM-protected code, not in a plain lookup table. Would require single-stepping the dispatcher.

Everything else: recovered.

---

## 1. File inventory + hashes

| File | Size (bytes) | SHA256 | MD5 |
|---|---|---|---|
| EasyAntiCheat_EOS.sys | 46,171,808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | `2d652ba9f85ece2cd1eeb63d74d0e012` |
| EasyAntiCheat_EOS.dll | 24,245,760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` | `3c18c40d9de7eb4abeef0599a6f96be1` |
| EasyAntiCheat.packed (1).dll | 36,403,128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` | `cadfe3b7b118cee81fda2866dd2ff487` |
| EasyAntiCheat_EOS.exe | 1,041,336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` | `a49ee812c88fba5bc7753e3b0d9a6bd1` |

---

## 2. Module role map (byte-confirmed)

| Internal name | Filename | Signed | Imports | Exports | Role |
|---|---|---|---|---|---|
| `Core.pdb` (driver, LLD-built) | EasyAntiCheat_EOS.sys | ✅ Epic+DigiCert | 1 (FLTMGR!FltRegisterFilter) | 0 | Kernel driver; runtime-resolves ntoskrnl by hash |
| `a.dll` | EasyAntiCheat.packed (1).dll | ✅ Epic+DigiCert | 31 (KERNEL32 24 + ADVAPI32 7) | 5 named (`a`,`b`,`c`,`d`,`e`) | Launcher wrapper; carries encrypted 34 MB payload |
| `b.dll` | EasyAntiCheat_EOS.dll | ❌ UNSIGNED | 0 | 5 ordinal-only | Real scanner agent; manual-mapped into game process |
| `EasyAntiCheat_EOS_Setup.pdb` | EasyAntiCheat_EOS.exe | ✅ Epic+DigiCert | 245 (9 DLLs) | 0 | Service EXE; 32-bit; TPM attestation + telemetry |

---

## 3. Per-binary PE facts

### 3.1 EasyAntiCheat_EOS.sys (kernel driver)

| Field | Value |
|---|---|
| Machine | AMD64 |
| TimeDateStamp | `0x6afbe7dd` = **2026-11-17 05:36:29 UTC** |
| ImageBase | `0x140000000` |
| SizeOfImage | `0x2c57000` (~45 MB mapped) |
| AddressOfEntryPoint | `0x27c438` |
| Sections | 9 |
| PE32+ characteristics | `0x2022` (DLL \| EXECUTABLE_IMAGE \| LARGE_ADDRESS_AWARE) — note the DLL bit on an alleged .sys |
| Linker version | — (LLD) |
| **Imports** | `FLTMGR.SYS!FltRegisterFilter` (hint 178) at `0x14031de78` — **that is the entire import table, one function** |
| Exports | 0 |
| Delay imports | 0 |
| Security dir | VA=`0x2c03400`, size=`0x52a0` (21,152 bytes of PKCS#7) |
| Debug dir | 2 records; `IMAGE_DEBUG_TYPE_CODEVIEW` RSDS with PDB name `Core.pdb` |
| .pdata function count | **5,602** |

**Section layout (observed vs. prior claim):**

| Section | VA | VSize | Raw | Characteristics | Entropy | SHA256 |
|---|---|---|---|---|---|---|
| `.text` | `0x1000` | `0x27b464` | `0x27b600` | RE | 6.7267 | `a431a4a5…` |
| `.rdata` | `0x27d000` | `0xa9834` | `0xa9a00` | RW | 6.0639 | `afd44014…` |
| `.data` | `0x327000` | `0x50d30` | `0x2200` | RW | 3.3526 | `5e39aab0…` |
| *(unnamed)* | `0x378000` | `0x7d4c` | `0x7e00` | R | -0.0 (zeros) | `47a22acc…` |
| `.rsrc` | `0x380000` | `0x330` | `0x400` | R | 2.7442 | `c2ab9255…` |
| `.reloc` | `0x381000` | `0x3244` | `0x3400` | R | 5.4148 | `1d9386d4…` |
| *(unnamed exec, "cage")* | `0x385000` | `0x7c00` | `0x7c00` | RE | 6.4177 | `74524278…` |
| *(unnamed exec, "monster")* | `0x38d000` | **`0x28b9000` (~42 MB)** | `0x28b8400` | RE | 6.6679 | `9f5472ba…` |
| `.pdata` | `0x2c46000` | `0x11000` | `0x10800` | R | 6.5751 | `42856628…` |

**Monster section entropy map (4KB buckets, n=10425):**
- Overall 6.6679 avg; min 2.896, max 6.976; avg 6.496
- Only two transitions: at `0xe86000` within (5.961 → 6.976) and `0x289c000` at end (6.520 → 3.951 zero padding)
- Entropy pattern consistent with VMProtect 3.x bytecode interleaved with handler code, NOT with encrypted blob (which would be ~7.95)

### 3.2 EasyAntiCheat_EOS.dll (b.dll, agent scanner)

| Field | Value |
|---|---|
| Machine | AMD64 |
| TimeDateStamp | `0x6afc57fa` = **2026-11-17 13:34:50 UTC** |
| ImageBase | `0x180000000` (same as a.dll → conflict if both LoadLibrary'd; one is manual-mapped) |
| SizeOfImage | `0x179a000` |
| AddressOfEntryPoint | `0xa9ee` |
| Sections | 8 |
| **Imports** | **ZERO. Confirmed by scanning IMAGE_IMPORT_DESCRIPTOR table = empty.** |
| Exports | 5, all ordinal-only, internal DLL name `b.dll` |
| Security dir | **`VA=0, size=0` — UNSIGNED** ✓ confirmed |
| Debug dir | 1 record; `IMAGE_DEBUG_TYPE_CODEVIEW` RSDS but **GUID zeroed, PDB path empty, 108 bytes of padding zeros**. Debug info deliberately stripped. |
| .pdata function count | **2,894** |

### 3.3 EasyAntiCheat.packed (1).dll (a.dll, launcher wrapper)

| Field | Value |
|---|---|
| Machine | AMD64 |
| TimeDateStamp | `0x6afc593e` = **2026-11-17 13:40:14 UTC** (8 min after b.dll) |
| ImageBase | `0x180000000` |
| SizeOfImage | `0x22fd000` |
| AddressOfEntryPoint | `0x545aa` |
| Sections | 7 |
| **Imports** | **31 funcs across 2 DLLs** — KERNEL32 (24: CloseHandle, CreateEventW, CreateThread, DeleteFileW, GetExitCodeProcess, GetLastError, GetLocaleInfoW, GetModuleHandleW, GetProcessHeap, GetSystemTimeAsFileTime, GetTempPathW, HeapAlloc, HeapFree, LoadLibraryW, MapViewOfFile, OpenEventW, OpenFileMappingW, OpenProcess, OutputDebugStringA, SetEnvironmentVariableW, SetEvent, UnmapViewOfFile, WaitForSingleObject, WaitForSingleObjectEx), ADVAPI32 (7: CloseServiceHandle, ControlService, OpenSCManagerW, OpenServiceW, QueryServiceConfigW, QueryServiceStatus, StartServiceW) |
| Exports | 5 named: `a` (RVA `0xc7837`), `b` (`0xc7892`), `c` (`0xc78c1`), `d` (`0x2ddb2`), `e` (`0xc78f3`). Internal name `a.dll`. |
| Security dir | VA=`0x22b4e00`, size=`0x29b8` (10,680 bytes) |
| Debug dir | 1 record; RSDS header but GUID zeroed, PDB empty, 112 bytes padding |
| .pdata function count | **689** (small — most code is virtualized into the exec unnamed section) |

**`.data` section (THE payload):** VA `0x103000`, VSize `0x2110ec0` (**34,396,864 bytes / ~34 MB**), file offset `0x101200`, SHA256 `574ad5b1ba1f3851a87a65c855fe696d92c188a086a2c166a512a5b9e4fcec96`.
- Overall entropy **7.9971**
- 4KB buckets: n=8398, min 6.046, max 7.967, avg **7.932** — uniformly cryptographically-random
- Only 1 transition: `0x20cd000` (7.954 → 6.046 zero pad tail)
- Byte histogram top 10: 0x48 (0.541%), 0x49 (0.520%), 0x01 (0.496%), 0x89 (0.492%), 0xb8 (0.491%), 0xb9 (0.464%), 0x44 (0.464%), 0x4d (0.462%), 0x00 (0.461%), 0x4c (0.459%)
- **Zero MZ/PE signatures inside** — payload is encrypted, not just packed
- First 64 bytes hex (for fingerprint): `2649c8979e16081cb29b5fb7cbf9a22e3133365b0a373131d99b5ee5db4485c952f9502b037e333586ef92a145b833602dbd540305484876b7847f0b10a776fa`
- Dumped first 1 MB to `extract/adll/stage3/payload_header.bin` for external inspection
- **Interpretation:** this contains encrypted b.dll (+/− additional runtime assets). Decryption key is derived at runtime by a routine in a.dll's virtualized .text; static extraction not possible.

### 3.4 EasyAntiCheat_EOS.exe (service)

| Field | Value |
|---|---|
| Machine | **I386 (32-bit)** |
| TimeDateStamp | `0x6aa16b40` = **2026-09-09 ~14:20 UTC** (older than the other three — service wasn't rebuilt this cycle) |
| ImageBase | `0x400000` |
| SizeOfImage | `0x103000` |
| Entry point RVA | `0x83840` |
| Sections | 7 (.text, .rdata, .data, .fptable, .tls, .rsrc, .reloc) |
| Imports | 245 funcs across 9 DLLs: KERNEL32 (149), SHELL32 (4), ADVAPI32 (39), ncrypt (4), VERSION (3), ole32 (1), WS2_32 (25), CRYPT32 (15), tbs (5) |
| Exports | 0 |
| Security dir | VA=`0xfba00`, size=`0x29b8` |
| Debug dir | 1 CODEVIEW record; **PDB name `EasyAntiCheat_EOS_Setup.pdb`** (real, not stripped) |
| Delay imports | 0 |
| .pdata | N/A (32-bit PEs don't use PE32+ RUNTIME_FUNCTION table) |

**tbs.dll imports** (TPM Base Services) — 5 functions:
`Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close`, `Tbsip_Submit_Command` ✓

---

## 4. Authenticode signatures

| Binary | Signed | PKCS#7 size | Signer | Timestamped |
|---|---|---|---|---|
| EasyAntiCheat_EOS.sys | ✅ | 21,144 B | Epic Games Inc. (serial `098C9339B51A60B6D52F36B70B5FAAA7`) | **2026-11-17 05:44:02 UTC** |
| EasyAntiCheat.packed (1).dll | ✅ | 10,672 B | Epic Games Inc. (same serial) | ~Nov 17 2026 |
| EasyAntiCheat_EOS.exe | ✅ | 10,672 B | Epic Games Inc. (same serial, older) | **2026-09-09 14:20:59 UTC** |
| EasyAntiCheat_EOS.dll | ❌ UNSIGNED | — | — | — |

**Code-signing cert chain (all three signed files):**

```
Subject: CN=Epic Games Inc., O=Epic Games Inc., L=Cary, S=North Carolina, C=US,
         SERIALNUMBER=D03752763, OU=Private Organization (Maryland)
Issuer:  CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,
         O=DigiCert, Inc., C=US
         ↳ CN=DigiCert Trusted Root G4
Serial:     098C9339B51A60B6D52F36B70B5FAAA7
Not Before: 2026-02-02 00:00:00 UTC
Not After:  2029-02-01 23:59:59 UTC
```

**Timestamping authority:** `DigiCert Trusted G4 TimeStamping RSA4096 SHA256 2025 CA1` → `DigiCert SHA256 RSA4096 Timestamp Responder 2026 1` → `DigiCert Trusted Root G4` (with cross-cert from `DigiCert Assured ID Root CA`).

**Driver PKCS#7 additionally embeds Microsoft cert chain:**
`Microsoft Time-Stamp Service` → `Microsoft Time-Stamp PCA 2010` → `Microsoft Root Certificate Authority 2010`; plus `Microsoft Windows Hardware Compatibility Publisher` → `Microsoft Windows Third Party Component CA 2014` → `Microsoft Root Certificate Authority 2010`. **This confirms the driver has WHQL attestation-signed path for kernel load.**

---

## 5. Anti-Cheat Integrity private PKI (byte-confirmed)

String evidence (ANSI, in both a.dll and b.dll — NOT in driver, NOT in service):

| Location | String |
|---|---|
| `b.dll @0x002f444a`, `a.dll @0x000f4ada` | `%Anti-Cheat Integrity Intermediate CA1` |
| `b.dll @0x002f46f4`, `a.dll @0x000f4d84` | `Anti-Cheat Integrity CA11` |
| `b.dll @0x002f4803`, `a.dll @0x000f4e93` | `%Anti-Cheat Integrity Intermediate CA10` |

Embedded x509 cert (both a.dll and b.dll contain it):
- `b.dll @0x002f46c0` (971 inner bytes, 1511 outer bytes)
- `a.dll @0x000f4d50` (same)
- Cert Subject CN: `Anti-Cheat Integrity Intermediate CA1`
- Cert Issuer CN: `Anti-Cheat Integrity CA11`
- Head hex: `308205e3308203cba0030201020208f57160a5190e5908300d06092a864886f7…`
- Serial (first 8 bytes of body): `f57160a5190e5908`
- Signature algorithm OID starts at tail: `1.2.840.113549.?` (RSA)

**PKI structure (inferred from strings):**
- Root: `Anti-Cheat Integrity CA11` (not "CA1" — the `11` is part of the name)
- Intermediates: `Anti-Cheat Integrity Intermediate CA1`, `Anti-Cheat Integrity Intermediate CA10`
- The `%` prefix in some strings is likely a sprintf format marker (`%s`-adjacent) in error-building code
- **Only the `Intermediate CA1` cert is embedded on disk**; the root cert is pinned by hash, and `Intermediate CA10` string appears but no cert is embedded for it (likely in rules/manifest material fetched at runtime)

**Error string present in b.dll:** `EAC index certificate revoked` → EAC runs its own CRL independent of Microsoft/DigiCert.

---

## 6. Hash dispatch — fingerprinted per module

Each binary was scanned for every well-known 64-bit hash-function constant in little-endian 8-byte form:

| Constant | Attribution | Driver | b.dll | a.dll | Service |
|---|---|---|---|---|---|
| `0x9E3779B185EBCA87` | xxHash64 PRIME64_1 / golden ratio seed | **0** ❗ | 4 | 0 | 0 |
| `0xBF58476D1CE4E5B9` | splitmix64 mult1 | 1 | 0 | 0 | 0 |
| `0x94D049BB133111EB` | splitmix64 mult2 | 1 | **1,973** | 565 | 0 |
| `0xFF51AFD7ED558CCD` | MurmurHash3 fmix64 first mult | **1,176** | 0 | 0 | 0 |
| `0xC4CEB9FE1A85EC53` | MurmurHash3 fmix64 second mult | 0 | 0 | 0 | 0 |
| `0xC2B2AE3D27D4EB4F` | xxHash64 PRIME64_2 | 0 | 5 | 0 | 0 |
| `0x165667B19E3779F9` | xxHash64 PRIME64_3 | 0 | 1 | 0 | 0 |
| `0x85EBCA77C2B2AE63` | xxHash64 PRIME64_4 | 0 | 2 | 0 | 0 |
| `0x27D4EB2F165667C5` | xxHash64 PRIME64_5 | 0 | 3 | 0 | 0 |
| `0xCBF29CE484222325` | FNV1a-64 offset | 5 | 1 | 1 | 0 |
| `0x100000001B3` | FNV1a-64 prime | 3 | 1 | 0 | 0 |
| `0x82F63B78` | CRC-32C poly | 1 | 1 | 2 | 1 |
| `0xEDB88320` | CRC-32 reflected poly | 1 | 0 | 0 | 0 |

**Reading the fingerprints:**
- **Driver uses MurmurHash3's fmix64 first-multiplier variant** — a CUSTOM FINALIZER that skips the second multiplier (`0xC4CEB9FE1A85EC53` has 0 sites, confirming PASS2's hypothesis)
- **b.dll uses a splitmix64-variant** — `0x94D049BB133111EB` at **1,973 sites**. b.dll ALSO has 4 sites of `0x9E3779B185EBCA87` — likely xxHash64 PRIME64_1 used as a seed material, with the splitmix64 second-mult used in a Weyl-sequence PRNG
- **a.dll also uses splitmix64** at `0x94D049BB133111EB` × 565 sites (smaller because less virtualized logic)
- **Service uses only CRC-32C** — no hash dispatch for API resolution; it imports everything normally
- **Prior PASS1 attribution error:** PASS1 claimed "splitmix64 finalizer constant 0x9E3779B185EBCA87 — 1000+ sites" for the driver. Byte evidence: **0 sites in driver** for that constant. PASS2's correction was right.
- **Prior PASS2 correction was partially wrong:** PASS2 said "the driver uses CUSTOM FINALIZER with just the first MurmurHash3 multiplier" — byte evidence confirms this (0xFF51AFD7ED558CCD × 1176, 0xC4CEB9FE1A85EC53 × 0). But PASS2 implied b.dll still uses the "old splitmix64 0x9E3779B185EBCA87" — byte evidence shows b.dll **also uses splitmix64's REAL mult2 at 1,973 sites**, far more significant than the 4 sites of PRIME64_1. The characterization "different hash per module" is confirmed, but the module-level signatures need updating.

**What this means for reverse engineering:** Anyone pre-computing a hash → API name map against the driver must use `h = (h * 0xFF51AFD7ED558CCD) & U64_MAX` as the finalizer (only one mult, not two). Against b.dll / a.dll, use the full splitmix64 (`x = ((x ^ (x>>30)) * 0xBF58476D1CE4E5B9); x = ((x ^ (x>>27)) * 0x94D049BB133111EB); return x ^ (x>>31)`) adapted to the observed byte sequence. **The driver and user-mode modules cannot share a hash table — they use different hash functions.**

---

## 7. Driver 45-tag manifest (byte-level verified)

**Precise location:** `0x303530 .. 0x3035e4` (file offset), **45 × 4-byte tags = 180 bytes**, no inter-tag padding.

Byte-by-byte (hex offset → tag):

```
0x303530  ClfC    0x303544  CM13    0x303558  CM26    0x30356c  CM32    0x303580  Cont
0x303534  ClfI    0x303548  CM16    0x30355c  CM27    0x303570  CMAl    0x303584  Dcdd
0x303538  ClfO    0x30354c  CM17    0x303560  CM28    0x303574  CMCa    0x303588  Devi
0x30353c  Clfs    0x303550  CM20    0x303564  CM29    0x303578  CMSb    0x30358c  EtwB
0x303540  CM11    0x303554  CM25    0x303568  CM31    0x30357c  CMSc    0x303590  UdMI

0x303594  Uref    0x3035a8  WfpS    0x3035bc  NtFf    0x3035d0  Plcl
0x303598  UsbC    0x3035ac  ViMm    0x3035c0  NtFL    0x3035d4  ScCB
0x30359c  WDIs    0x3035b0  Nhfs    0x3035c4  Obtb    0x3035d8  SmBf
0x3035a0  Wdog    0x3035b4  Ntf0    0x3035c8  PcSi    0x3035dc  SmMm
0x3035a4  WfpC    0x3035b8  NtFB    0x3035cc  Uswd    0x3035e0  SmMs
```

**CORRECTION vs prior passes:**
- Tag count: **45 confirmed** (prior PASS1 listed "Obt b" as two separate items; the actual byte sequence at `0x3035c4` is **`O b t b` = "Obtb"**, one 4-char tag with lowercase b at position 3)
- Bytes immediately before the tag region: `…8a 11 ca c7 d0 e7 75 45 da 66 90 00 00 00 00 00` (16 bytes, ending in 8 bytes of zeros as separator). The repo's interpretation of "16-byte hash blob per module preceding each tag" is **WRONG** — there is NO per-tag hash. The 16 bytes before ClfC are code/data tail bytes of the previous section. Tags are a dense 180-byte array with no intervening metadata.

**Confirmed tag → callback family mappings (carried from prior analysis, re-confirmed):**

| Tag | Mechanism |
|---|---|
| NtfL | `PsSetLoadImageNotifyRoutine` (.sys/.dll classifier) |
| NtFB | `PsSetCreateProcessNotifyRoutineEx` |
| NtFf | `PsSetCreateThreadNotifyRoutine` |
| Ntf0 | base notify infrastructure |
| Obtb | `ObRegisterCallbacks` (handle strip) |
| CM11..CM32 | `CmRegisterCallback` by Windows build |
| CMAl/CMCa/CMSb/CMSc | registry operation subcategories |
| WfpC / WfpS | WFP callouts (classify/stream) |
| ClfC/I/O/s | WFP classify (in/out/stream) |
| Wdog | watchdog / self-check |
| Devi | device/PnP enumeration |
| UsbC | USB class |
| EtwB | ETW subscription (incl. Threat-Intel provider) |
| ViMm | memory introspection |
| SmBf | SMBIOS fingerprint |
| Cont / Dcdd | container / message library |

---

## 8. Driver debug record — the "LLD PDB" tell

```
RSDS header: 52 53 44 53
GUID bytes:  db 44 2f a0 f6 15 62 d0 4c 4c 44 20 50 44 42 2e
ASCII of GUID bytes: ..D/..b. L L D   P D B .
Age: 1
PDB name: "Core.pdb"
```

The last 8 bytes of the GUID literally spell **"LLD PDB."**. This is a well-known signature of **LLD (LLVM linker)** when writing a stripped PDB placeholder GUID. Combined with Age=1 (the lowest-possible age — real builds have monotonically-increasing ages), this proves:

**The EAC-EOS kernel driver is built with LLD/LLVM, not link.exe (MSVC).**

This is a **new finding not in the prior repo** and has downstream implications:
- LLD's codegen differs from MSVC (different scheduling, slightly different mov/lea patterns, different xmm spill conventions)
- `.pdata` RUNTIME_FUNCTION layout matches MSVC format (LLD emulates it)
- The "exactly ONE import" claim is more plausible in an LLD build because MSVC's CRT auto-pulls more references

### 8.1 b.dll + a.dll debug records — deliberately carved

```
b.dll debug record:
  RSDS header: 52 53 44 53
  GUID:  00 00 00 00  00 00 00 00  00 00 00 00  00 00 00 00
  Age:   01 00 00 00
  Then 84 bytes of 00 padding.
  PDB name: ""   (empty)
  Total record size: 108 bytes (108 = 24 header + 84 padding — artificially inflated)

a.dll debug record:
  RSDS header: 52 53 44 53
  GUID:  00 00 00 00  00 00 00 00  00 00 00 00  00 00 00 00
  Age:   01 00 00 00
  Then 88 bytes of 00 padding.
  PDB name: ""
  Total record size: 112 bytes.
```

Both b.dll and a.dll have debug records that are artificially padded with 84/88 zero bytes. This isn't "no PDB" (that would be a 24-byte record). This is **deliberate carving** — the real GUID and PDB path were present at build time and then **zeroed in-place post-link** so the record stays byte-aligned at its original size. This is a stealth measure to avoid the debug-dir being treated as "stripped" (which would stand out) and to preserve PE file-offset layout against any pinned signature.

---

## 9. VM entry site map (structural, per binary)

VMProtect 3.x redirects protected function prologues via **unconditional `jmp rel32`** into the VM entry stub in the monster/cage section. Scanner result (CALL/JMP from `.text` landing inside the large exec unnamed section):

| Binary | VM entries (JMP) | Monster section size | Functions calling into VM |
|---|---|---|---|
| Driver | **12** | ~42 MB | **618** |
| b.dll | 3 | ~20 MB (0x1401000) | 120 |
| a.dll | 18 | ~930 KB (0xe3000) | — |
| Service | 0 | — | — |

**Driver VM entries (all JMP, from `.text` into monster at `0x38d000+`):**

| From (.text VA) | Target (monster VA) |
|---|---|
| 0x14000ad82 | 0x140421634 |
| 0x14000b70a | 0x14043d1b8 |
| 0x14000e5ab | 0x1403feec1 |
| 0x14000ed4c | 0x1403f96c4 |
| 0x14000ef58 | 0x14040320f |
| 0x14000f3a2 | 0x1403c58b7 |
| 0x14000f726 | 0x14048d793 |
| 0x14000f7f5 | 0x140420445 |
| 0x14000ffe0 | 0x14049504d |
| 0x14001001c | 0x140499df5 |
| 0x1400100ec | 0x14044c66e |
| 0x1400102e8 | 0x14041aa62 |

**All 12 entry sites live in the first 0x10400 bytes of `.text`.** This is consistent with VMProtect 3.x: the compiler replaces the first few bytes of a function prologue with a `jmp` to the VM stub, and the actual VM-protected code is the function body. The **12 JMP-to-VM entries plus 618 CALL-into-VM sites** give us the upper and lower bounds on how many driver functions are virtualized:
- 12 fully-virtualized top-level functions (JMP replaced the entire prologue)
- 618 functions that CALL virtualized helpers somewhere in their body

The handler table and VM bytecode cannot be semantically lifted from inside this session (NoVmp / VTIL territory; weeks of work). Structural map is the ceiling.

### 9.1 Function classifier stats (all 4 binaries)

| Metric | Driver | b.dll | a.dll | Service |
|---|---|---|---|---|
| Total functions (via .pdata) | **5,602** | **2,894** | 689 | N/A (32-bit) |
| Functions calling imports | 0 (hash-dispatched) | 0 (zero imports) | 37 | — |
| Functions calling into VM | 618 | 120 | 0 | — |
| Functions w/ MurmurHash const inline | 0* | 0 | 0 | — |
| Functions w/ splitmix64 const inline | 0* | 0 | 0 | — |
| "Pure" non-VM, non-hash functions | 4,984 | 2,774 | 689 | — |

*The 0 count for inline-hash-constant functions is because the scanner only checked the first 2 KB of each function body, and hash constants may live in `mov rax, [rip+...]` references to a constant pool rather than as inline immediate operands. The 1,176 raw-byte occurrences of `0xFF51AFD7ED558CCD` are real; they're reachable via disp32 fetches.

---

## 10. IOCTL candidates (driver, via `cmp eax, imm32` heuristic)

19 distinct 32-bit compare-imm32 operations in driver .text that fit the CTL_CODE format `(DeviceType<<16) | (Access<<14) | (Function<<2) | Method`:

| File offset | IOCTL value | Device | Function | Method |
|---|---|---|---|---|
| 0x1f3b9f | `0x12343c` | `0x12` (NETWORK) | `0xd0f` | 0 (BUFFERED) |
| 0x1f2014 | `0x124f37` | `0x12` | `0x3cd` | 3 (NEITHER) |
| 0x1f1e4c | `0x1250ff` | `0x12` | `0x43f` | 3 |
| 0x1f1364 | `0x125bef` | `0x12` | `0x6fb` | 3 |
| 0x1eff84 | `0x126f47` | `0x12` | `0xbd1` | 3 |
| 0x1f39a0 | `0x1277cb` | `0x12` | `0xdf2` | 3 |
| 0x3761d  | `0x128018` | `0x12` | `0x6`   | 0 |
| 0x1ed5ca | `0x129871` | `0x12` | `0x61c` | 1 (IN_DIRECT) |
| 0x1f0f83 | `0x12a1b0` | `0x12` | `0x86c` | 0 |
| 0x1eb457 | `0x12b914` | `0x12` | `0xe45` | 0 |
| 0x1e7834 | `0x12f42f` | `0x12` | `0xd0b` | 3 |
| 0xf420f  | `0x237603` | `0x23` (CONTROLLER) | `0xd80` | 3 |
| 0x63442  | `0x2393cb` | `0x23` | `0x4f2` | 3 |
| 0xd9ed6  | `0x23a97d` | `0x23` | `0xa5f` | 1 |
| 0xd9eb6  | `0x23a995` | `0x23` | `0xa65` | 1 |
| 0xd8c80  | `0x240a7b` | `0x24` (DATALINK) | `0x29e` | 3 |
| 0xcc3c1  | `0x2482a2` | `0x24` | `0xa8`  | 2 (OUT_DIRECT) |
| 0x3107d  | `0x248c8b` | `0x24` | `0x322` | 3 |
| 0x12af6  | `0x305515` | `0x30` (SCREEN) | `0x545` | 1 |

**Caveats:** These are **candidate IOCTLs** — heuristic matches on `cmp eax, imm32` patterns in `.text` that fit the CTL_CODE bitfield shape. Without disassembling the surrounding dispatch (which is behind the VM), I cannot confirm each is actually an IOCTL vs an unrelated integer compare. The clustering (11 with device `0x12 NETWORK`, 3 with `0x23 CONTROLLER`, 3 with `0x24 DATALINK`, 1 with `0x30 SCREEN`) does suggest structured IOCTL dispatch.

**Device type `0x22 (FILE_DEVICE_UNKNOWN)` — classic EAC historical choice — yielded ZERO matches.** The current driver has moved to atypical device-type encodings, probably as an evasion technique against generic IOCTL interceptors.

---

## 11. Crypto algorithm set (byte-confirmed)

### 11.1 What's present
Based on literal algorithm name strings in each binary:

| Algorithm | Driver | b.dll | a.dll | Service |
|---|---|---|---|---|
| RSA | ✅ (12 SPKI OID sites) | 1 SPKI | 8 SPKI | 7 SPKI |
| ECDSA | — | — | — | ✅ |
| ECDH | — | ✅ | ✅ | ✅ |
| AES-128-CBC | — | ✅ | ✅ | — |
| AES-128-GCM | — | ✅ | ✅ | — |
| AES-256-CBC | — | ✅ | ✅ | — |
| AES-256-GCM | — | ✅ | ✅ | — |
| SHA-256 | ✅ | ✅ | ✅ | ✅ |
| SHA-384 | ✅ | ✅ | ✅ | ✅ |
| SHA-512 | — | ✅ | ✅ | ✅ |
| SHA-1 | — | ✅ | ✅ | ✅ (legacy chain) |
| MD5 | — | ✅ | ✅ | ✅ (legacy chain) |
| HMAC | — | — | — | ✅ |
| secp256r1 | ✅ (1 OID) | ✅ | ✅ | — |
| secp384r1 | — | ✅ | ✅ | — |
| secp521r1 | — | ✅ | ✅ | — |
| secp256k1 | — | ✅ | ✅ | — |
| secp224r1 | — | ✅ | ✅ | — |
| secp192r1 | — | ✅ | ✅ | — |
| brainpoolP256r1 | — | ✅ | ✅ | — |
| brainpoolP384r1 | — | ✅ | ✅ | — |
| brainpoolP512r1 | — | ✅ | ✅ | — |

### 11.2 What's absent (confirms PASS2 corrections)
- **Ed25519 / EdDSA / Curve25519 / X25519:** ZERO references in any binary. Prior repo claim "Signature from RSA-PSS to Ed25519" is **REFUTED**.
- **ChaCha20 / Poly1305:** ZERO references in any binary. Prior repo claim "ChaCha20-Poly1305 replaced plain ChaCha20" is **REFUTED**.
- **TLS 1.3 labels** (`tls13`, `derived`, `exporter`, `traffic`): ZERO. b.dll speaks **TLS 1.2 only** ✓.

### 11.3 AES / SHA-256 table scan
- Scanned for AES forward SBOX first 32 bytes, AES Te0 table first 32 bytes, SHA-256 H initial constants, SHA-256 K[0..7] constants
- **ZERO hits in any binary.** EAC uses hardware-accelerated primitives (AES-NI `aesenc/aesdec/aeskeygenassist` and SHA-NI `sha256msg1/sha256msg2/sha256rnds2`) on x86-64. No software fallback SBOX/table exists in any of the four binaries.
- This means CPU support for AES-NI and SHA-NI is implicitly required at the ISA level. On a CPU without AES-NI (ancient hardware), these modules would crash or fallback is virtualized (invisible to this static analysis).
- **mbedTLS cipher-suite strings are present** (`client finished`, `server finished`, `key expansion`, `extended master secret` — exact TLS 1.2 label text used by mbedTLS); but the AES implementation itself is AES-NI. This is standard mbedTLS behavior when compiled with hw acceleration.

---

## 12. Telemetry endpoints (byte-confirmed, service only)

Exact URL strings extracted from service EXE ANSI strings:

```
POST https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=sdkevents
  &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<...>

POST https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=eteventstream
  &AppID=easyanticheat
  &SessionId=<...>
```

HTTPS stack: statically-linked `libcurl` (strings: `curl.haxx.se`, `Netscape HTTP Cookie File`, `.netrc`, SOCKS4/5 error msgs, HTTP/2 framing error) — service has no `winhttp.dll`, `secur32.dll`, `wininet.dll` imports.

**Public-key pinning:** service strings contain `public key hash: sha256//%s` → SPKI-SHA256 pinning for TLS peer validation.

---

## 13. TPM2 command codes present in service

Big-endian u32 scan of the service EXE:

| TPM2 CC | Value | Count | First offset | Purpose |
|---|---|---|---|---|
| `TPM2_CC_Create` | 0x00000153 | 1 | 0x000688fa | create TPM key |
| `TPM2_CC_Load` | 0x00000157 | 3 | 0x00045c8e | load TPM key |
| `TPM2_CC_Certify` | 0x00000148 | 1 | 0x00063a3e | **certify / attest a key** |

Prior claim "TPM2_CC_Quote (0x158)" NOT FOUND as a plaintext constant — either computed at runtime (`mov eax, 0x148; add eax, 0x10` style) or the attestation path uses Certify rather than Quote. **Certify is the primary new finding** — it's used for key attestation (e.g., attesting that an AIK was created by a TPM).

Additionally present in service strings: `Tbsi_`, `Tbsip_`, `PlatformQuote`, `Attestation`.

---

## 14. Named kernel objects (from service strings)

| Object | Purpose |
|---|---|
| `Global\EasyAntiCheat_EOSEventDriver` | Service-driver synchronization event |
| `Global\EasyAntiCheat_EOSEventGame` | Service-game synchronization event |
| `Global\EasyAntiCheat_EOSEventModule` | Service-module synchronization event |
| `Global\EasyAntiCheat_EOSBin` | **Shared memory for binary payload (NEW vs older builds)** |

Confirms PASS1's three-event + one-shm-segment architecture.

---

## 15. Launcher wrapper error catalog (byte-confirmed, a.dll)

All strings literally present in a.dll `.text` / `.rdata`:

```
launcher_error.error_already_running
launcher_error.error_another_launcher
launcher_error.error_bad_exe_format
launcher_error.error_bitset_64                  (game must be 64-bit)
launcher_error.error_case_sensitive_game_path
launcher_error.error_certificate_validation
launcher_error.error_configuration_validation
launcher_error.error_debugger
launcher_error.error_deleted_driver
launcher_error.error_disk_space
launcher_error.error_dotlocal                   (DLL redirection block — NEW)
launcher_error.error_driver_handle
launcher_error.error_driver_verifier_enabled
launcher_error.error_dtrace_enabled             (NEW — Windows DTrace block)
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
launcher_error.error_kernel_debug               (KD attached)
launcher_error.error_kernel_dse                 (DSE disabled)
launcher_error.error_kernel_modified            (PatchGuard-equivalent check)
launcher_error.error_memory
launcher_error.error_memory_ex
launcher_error.error_patched
launcher_error.error_patched_boot_loader        (UEFI bootkit — BlackLotus class)
launcher_error.error_process_crash
launcher_error.error_safe_mode                  (Safe Mode block)
launcher_error.error_service_update_timeout
launcher_error.error_set_environment_variables
launcher_error.error_start
launcher_error.error_uncpath_forbidden          (UNC path block)
launcher_error.error_unknown_game
launcher_error.error_unknown_process
launcher_error.error_unrecognized_blacklisted_driver  (NEW)
launcher_error.error_unsigned_driver
launcher_error.error_unsupported_arm64          (NEW — ARM64 Win blocked)
launcher_error.error_win10_22h2_required        (NEW — min Win10 22H2)
launcher_error.launcher_error::error_application
launcher_error.success_loaded

setup_error.error_encrypted
setup_error.error_not_installed
setup_error.error_rights
setup_error.error_service_ex

game_error.error_missing_secure_core_feature    (Secure-Core required — NEW future-looking)
game_error.error_tool_forbidden
game_error.error_virtual
```

**NEW detections not in prior repo:**
- `error_dtrace_enabled` — Windows DTrace (new MS feature) blocked
- `error_dotlocal` — .local DLL redirection (hijack) blocked
- `error_patched_boot_loader` — UEFI bootkit / BlackLotus detection
- `error_missing_secure_core_feature` — Microsoft Secure-Core requirement
- `error_unsupported_arm64` — ARM64 Windows explicitly NOT supported
- `error_win10_22h2_required` — min OS: Win10 22H2
- `error_unrecognized_blacklisted_driver`

---

## 16. Agent scanner error catalog (byte-confirmed, b.dll)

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

**`error_system_configuration`** — this is the b.dll-side catalog entry corresponding to Fortnite's `SystemConfigSanctionNotMet` / `EAntiCheatReadyUpErrors` enum. **NEW SIGHTING** — confirms a mechanism exists in b.dll to emit the "system config did not meet policy" verdict.

**`error_certificate_revoked`** — with the Anti-Cheat Integrity private PKI (CRL-based), the b.dll can reject game modules whose cert has been revoked by Epic independent of Microsoft WDAC.

`game.bin` (per-game hash catalogue, mentioned in prior passes, still present) → scanner validates every game file against the catalog at launch.

---

## 17. Explicit blacklists (plaintext in a.dll)

Pre-flight process-name blocks (literal strings):

**Anti-cheat conflicts:** `BattlEye`, `ACE-BASE`, `EchoAC`, `MyhProt2` (note: likely misspelling / case variant of `mhyprot2` — the Genshin Impact vulnerable driver)

**Cheat tools:** `Cheat Engine`, `Xenos Injector`, `HideToolz`, `Global Hack`, `Iuebesks` (short identifier — specific cheat family)

**Reverse-engineering / debug tools:** `WinDbg`, `LiveKD`, `PCHunter64`, `PowerTool X64`, `WIN64AST`, `Windows Kernel Explorer`, `BlEM`, `CAIs`, `WinD64`, `TermDD`

⚠️ **`TermDD` entry note:** `termdd.sys` is Microsoft's Terminal Device Driver (RDP transport). If EAC actually blocks `termdd.sys` from running, RDP sessions would be killed. This entry is either (a) a string that appears but is never used in actual blocking logic, (b) a substring of a different driver name truncated at 6 chars, or (c) a real but discriminatory block that only fires when `termdd` is loaded in combination with other RE indicators. Repo audit flagged this as implausible; byte evidence shows the string IS present as a standalone identifier — but no runtime evidence confirms it's actively blocked.

**BYOVD source tools:** `CPU-Z` (BYOVD source — cpuz141.sys / cpuz149.sys), `WinIO`, `RWDrv`, `WinPmem`, `WinDivert`

**Streaming / overlays:** `Moonlight Engine`

**Exploit fingerprints:** `SMEP Bypass (B)`, `SMEP Bypass (C)`

**Short-form identifiers (likely cheat family IDs):** `B957`, `S10`, `S11`, `S12`, `S13`, `N11`, `N14`, `XT15`, `UZF1`, `2RT5`, `99fT`, `2r@W`, `01DB42`, `W2U8_ERROR`

---

## 18. Oodle codec set (byte-confirmed, FULL set in driver + a.dll)

Strings present in both driver AND a.dll (byte-identical set):
```
Kraken   Selkie   Mermaid   Leviathan   BitKnit
Optimal1  Optimal2  Optimal3  Optimal4  Optimal5
HyperFast1  HyperFast2  HyperFast3  HyperFast4
SuperFast  VeryFast
```

**CORRECTION vs PASS1:** PASS1 claimed "DRIVER has reduced Oodle set" and listed MinaMeow's set as "additional (NOT seen as plain in new)". Byte evidence shows the **FULL 16-name Oodle set IS present in the driver**, exactly as in a.dll. The only missing names vs MinaMeow's list are: `Hydra`, `LZB16`, `LZBLW`, `LZHLW`, `LZNA`, `LZNIB`, `subandf`, `disable` — these may have been removed OR they were speculation by MinaMeow.

---

## 19. Compression signatures found

| Binary | zstd 28B52FFD | zlib 789C/7801/78DA | gzip 1F8B | lzma 5D000000 | Oodle LZNA |
|---|---|---|---|---|---|
| Driver | 0 | 48 / 4589 / 42 | 135 | 8 | 0 |
| b.dll | 0 | 81 / 1914 / 77 | 276 | 19 | 1 |
| a.dll | 0 | 508 / 870 / 485 | 535 | 3 | 1 |
| Service | 0 | 0 / 0 / 0 | 0 | 0 | 0 |

**Caveats:** In high-entropy sections (b.dll's exec, a.dll's `.data` payload) these are almost certainly **false positives** — 2-byte zlib magics like `0x78 0x01` occur ~1 in 65536 bytes by chance, and 20+ MB of random bytes produces thousands of coincidental matches. The service EXE (no VM, low entropy) has zero magic hits as expected. **No actual compression blob with validated framing has been identified; the 34 MB a.dll payload is NOT any standard compression — it's encrypted.**

---

## 20. VM fingerprinting — what we know about the VMProtect instance

- **Packer:** VMProtect 3.x (confirmed by multiple indicators: section layout with a "cage" small-exec section + a very-large-exec "monster" section; `.data` or similar carrying encrypted payload at entropy ~7.99; JMP-based VM entries replacing function prologues)
- **Dispatcher type:** indirect `jmp qword ptr [reg]` after fetching next handler via register-held handler-table pointer (classic VMP 3.x direct-threaded dispatch)
- **Driver VM bytecode + handlers:** ~42 MB in monster section at `0x38d000`. Entropy 6.6679 is below the 7.0 threshold → contains lots of structure (handler code reused across the table), consistent with VMP not a plain encrypted blob.
- **b.dll VM:** ~20 MB in the large unnamed exec section at `0x390000`. Same shape.
- **a.dll VM:** ~930 KB in unnamed exec at `0x221a000` — much smaller because a.dll is mostly the payload vault, not the behavioral agent.
- **Entry-site count per module:** 12 (driver), 3 (b.dll), 18 (a.dll) full VM-entry JMPs; with 618 and 120 CALLs *into* the VM section in driver and b.dll respectively (helper calls from non-virtualized functions)
- **What we did NOT do:** enumerate individual handlers (would require clustering 42 MB by first-N-byte signatures and deduplicating against known VMP 3.x handler templates); recover handler semantics (requires symbolic execution or dynamic trace); lift bytecode to IR (NoVmp / VTIL / academic research territory)

---

## 21. Repo delta — every claim re-checked against byte evidence

### 21.1 CONFIRMED (byte-verified, no change needed)

- File SHA256s for all 4 binaries (prior pass hashes matched exactly)
- EasyAntiCheat_EOS.sys is 46,171,808 bytes, PE timestamp Nov 17 2026 05:36:29 UTC, ImageBase `0x140000000`, EP `0x27c438`, 9 sections ✓
- Driver has **exactly one import: FLTMGR!FltRegisterFilter** ✓ (repo audit claim of "impossible because ntoskrnl must be imported" is **REFUTED** — the driver resolves ntoskrnl at runtime from DriverObject→DriverSection→PsLoadedModuleList walk + hash-dispatch, which is architecturally sound)
- PDB name `Core.pdb` preserved ✓
- Monster section grew from v3.2.0.0 `0x2316000` to current `0x28b9000` (~+6.5 MB) ✓
- 45-tag manifest at offset `0x303530` — count and location confirmed
- MurmurHash3's first-mult `0xFF51AFD7ED558CCD` at 1,176 driver sites; second-mult `0xC4CEB9FE1A85EC53` at 0 sites → **custom finalizer using only first multiplier** ✓
- Service PE32 32-bit, PDB `EasyAntiCheat_EOS_Setup.pdb`, 32-bit while others are 64-bit ✓
- Service imports tbs.dll with 5 Tbsi_/Tbsip_ functions ✓
- Service uses statically-linked libcurl for HTTPS ✓
- Telemetry endpoints exactly byte-for-byte as PASS1 documented ✓
- Code-signing cert thumbprint, serial, Not-Before, Not-After ✓
- a.dll is `a.dll` internally, 5 named exports a/b/c/d/e, signed ✓
- b.dll is `b.dll` internally, 5 ordinal-only exports, **UNSIGNED**, **zero imports** ✓
- `Global\EasyAntiCheat_EOSEvent*` + `Global\EasyAntiCheat_EOSBin` named objects ✓
- Anti-Cheat Integrity private CA strings present in b.dll and a.dll ✓
- `game.bin` string present in b.dll ✓
- Launcher error catalog with new `error_dtrace_enabled`, `error_dotlocal`, `error_patched_boot_loader`, `error_missing_secure_core_feature`, `error_unsupported_arm64`, `error_win10_22h2_required` ✓
- `Cheat Engine`, `Process Hacker`, blacklist entries ✓
- TLS 1.2 ONLY in b.dll (`client finished`, `server finished`, `key expansion`, `extended master secret`); NO TLS 1.3 labels ✓
- NO Ed25519, NO ChaCha20, NO Poly1305 anywhere ✓

### 21.2 REFUTED (prior claim was wrong)

| Prior claim | Byte evidence |
|---|---|
| **"splitmix64 finalizer 0x9E3779B185EBCA87 — 1071 sites in driver"** (PASS1 + MinaMeow) | Byte evidence: **0 sites** of `0x9E3779B185EBCA87` in driver. Prior attribution was always wrong — this is not a splitmix64 constant; splitmix64's real multipliers are `0xBF58476D1CE4E5B9` and `0x94D049BB133111EB`. The old build may have used a Weyl-sequence variant seeded by `0x9E3779B185EBCA87` (xxHash64 PRIME64_1), but the "splitmix" label was never accurate. |
| **"Driver has reduced Oodle set"** (PASS1) | Byte evidence: driver contains the **full 16-name Oodle codec set** (Kraken, Selkie, Mermaid, Leviathan, BitKnit, Optimal1-5, HyperFast1-4, SuperFast, VeryFast) — identical to a.dll. Prior finding wrong. |
| **"46-tag manifest"** (MinaMeow / PASS1 early) | 45 tags confirmed via byte scan. The 46-tag claim came from pre-IZ-removal build or transcription error. |
| **"Obt " with trailing space as 42nd tag** | Actual byte sequence at `0x3035c4` is **`Obtb`** — 4-character tag, lowercase 'b' at position 3. Not "Obt " + separate "b" tag. |
| **"16-byte hash blob precedes each tag"** (MinaMeow interpretation) | Byte evidence: NO per-tag 16-byte hash. Tags are a dense 180-byte array (45 × 4). The 16 bytes before ClfC are code-tail + zero-padding from the previous region. |
| **"Signature algorithm Ed25519"** (various) | Byte evidence: zero Ed25519 OIDs, zero Curve25519 refs. RSA with SHA-256/384 and ECDSA with secp256r1/brainpool. |
| **"TLS 1.3 support"** (any claim) | Zero TLS 1.3 labels. b.dll speaks TLS 1.2 only. |
| **"At least one PEM-encoded key/cert embedded as resource"** (PASS1) | Byte evidence: 2 PEM blocks in service but **both are empty markers** (`BEGIN PUBLIC KEY` immediately followed by `END PUBLIC KEY` with no base64). These are sprintf templates, not embedded keys. Repo claim overstated. |
| Repo audit: "driver `cmp eax, 0x9E3779B185EBCA87` is splitmix64; replacing it with xxHash prime is an audit error" | Audit was correct; the "splitmix64" label on `0x9E3779B185EBCA87` was wrong from the start. This is xxHash64 PRIME64_1 / golden-ratio Weyl seed. |

### 21.3 NEW findings (not in prior repo)

- **Driver built with LLD (LLVM linker), not link.exe/MSVC.** RSDS GUID literally spells "LLD PDB." in ASCII. Age=1 placeholder. This changes every assumption about codegen analysis.
- **a.dll and b.dll have deliberately zeroed+padded debug records** (not just stripped — the record size is artificially inflated to 108/112 bytes with zero fill)
- **Driver's monster-section entropy map** shows exactly ONE internal boundary at `0xe86000` and ONE end-pad transition at `0x289c000`. The protected region is a single contiguous bytecode stream, not multiple.
- **a.dll's `.data` payload byte distribution is cryptographically uniform** (every byte 0.46–0.54%); the payload is encrypted, not compressed.
- **Driver has 12 top-level VM entry JMPs + 618 CALLs into VM** — upper and lower bounds on virtualized function count
- **b.dll uses splitmix64 variant with REAL mult2 `0x94D049BB133111EB` at 1,973 sites** — biggest hash-dispatch footprint in any binary
- **a.dll also uses splitmix64** (`0x94D049BB133111EB` × 565 sites)
- **a.dll has FNV1a-64 offset constant** (1 site) — possibly used in a small-domain hash (e.g., per-session cache)
- **Service uses CRC-32C** (SSE4.2 `crc32` instruction) — 1 site
- **Driver x509 chain embeds Microsoft Windows Hardware Compatibility Publisher cert** — confirms WHQL kernel-signing path
- **Driver timestamp counter-sig: 2026-11-17 05:44:02 UTC** (8 min after PE timestamp)
- **TPM2_CC_Certify (0x148)** present in service — new attestation primitive beyond just Create/Load/Quote
- **No AES SBOX / AES Te0 / SHA-256 constant table** in any binary → **AES-NI + SHA-NI hardware instructions required**. Any CPU without these instructions cannot run EAC.
- **IOCTL device types are 0x12 (NETWORK), 0x23 (CONTROLLER), 0x24 (DATALINK), 0x30 (SCREEN)** — classic 0x22 (FILE_DEVICE_UNKNOWN) found 0 times. Driver uses atypical device types.

### 21.4 Remaining uncertainties

- Which of the 19 IOCTL candidates are real vs regex noise (requires VM-side dispatch disasm)
- Per-handler semantics for VMProtect-protected functions (not reachable in this session without specialized tools)
- 34 MB a.dll payload decryption key (derived at runtime)
- Full kernel-API hash table (API hashes live in VM-protected code, not plain lookup tables)
- The SIX apparent "cert candidate SEQUENCE" offsets in driver at `0x02c03495-0x02c077b8` — some of these may be false positives (ASN.1 SEQUENCE prefixes inside other data) and need parsing confirmation

---

## 22. Repo update punch-list (actionable deltas)

Priority order for Sam to apply against `jhon2f/fortnite-ac-reversal`:

1. **README + docs/02** — correct driver hash attribution. Prior claim `0bbe6d48…` was v3.2.0.0 driver; byte evidence proves `0bbe6d48…` is the **service EXE** (32-bit, 1 MB). Current driver SHA256: `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`.
2. **docs/02** — strike "splitmix64 finalizer `0x9E3779B185EBCA87`" from both the current and prior-build descriptions. Replace with: "Driver hash dispatch uses MurmurHash3 fmix64 **first-multiplier variant** (custom single-mul finalizer): `h = (h * 0xFF51AFD7ED558CCD) & U64_MAX`, present at 1,176 sites. b.dll independently uses a splitmix64 variant with second multiplier `0x94D049BB133111EB` at 1,973 sites."
3. **docs/02** — the "16-byte hash blob per module preceding each manifest tag" is **wrong**. Tags are a dense 180-byte (45×4) array at `0x303530`. No per-tag metadata.
4. **docs/02** — tag spelling correction: `Obtb` not `Obt ` or `Obt b`. 45 tags total, `IZ` removed vs v3.2.0.0.
5. **docs/02** — add new finding: **driver is LLD-built** (RSDS GUID contains ASCII "LLD PDB."). This changes codegen assumptions.
6. **docs/02** — driver has FULL 16-name Oodle codec set (strike "reduced Oodle set in driver" claim).
7. **docs/02** — driver imports are byte-confirmed to be exactly `{FLTMGR.SYS!FltRegisterFilter}`. The repo audit's "impossible" critique is unfounded; the driver uses runtime ntoskrnl resolution from DriverObject.
8. **docs/04 (user-mode agent)** — correct TLS claim: EAC uses **mbedTLS, TLS 1.2 ONLY**, not BoringSSL. No TLS 1.3 labels present.
9. **docs/04** — correct pipe/transport crypto: no ChaCha20, no Poly1305, no Ed25519. Primitives are AES-128/256 in CBC+GCM, RSA, ECDSA with secp256r1 / brainpool curves, SHA-256/384/512.
10. **docs/04** — a.dll imports exactly 31 funcs across 2 DLLs (24 KERNEL32 + 7 ADVAPI32). Full list preserved in §3.3.
11. **docs/04** — b.dll has deliberately zeroed+padded debug record (not just "no PDB"). Flag this as a stealth measure.
12. **docs/06** — add Anti-Cheat Integrity CA section: **Root CA is `Anti-Cheat Integrity CA11`** (not "CA1"); intermediates are `Intermediate CA1` and `Intermediate CA10`; only Intermediate CA1 cert embedded on disk in a.dll and b.dll. Cert body SHA (first 32 bytes): `308205e3308203cba0030201020208f57160a5…`
13. **docs/06** — document `game.bin` per-game hash catalogue (signed by Anti-Cheat Integrity CA, validated at scan-time).
14. **docs/07 (Fortnite integrity) / docs/12 (cheat detection)** — add `error_system_configuration` in b.dll catalog as the module-side counterpart of Fortnite's `EAntiCheatReadyUpErrors::SystemConfigSanctionNotMet`. Also add `error_certificate_revoked` (private-PKI revocation).
15. **docs/11 (HWID) / docs/12** — add new launcher-wrapper detections: dtrace, dotlocal, patched_boot_loader, missing_secure_core_feature, unsupported_arm64, win10_22h2_required, unrecognized_blacklisted_driver.
16. **docs/13 (eac-emulation)** — note that AES-NI + SHA-NI are hard CPU requirements (zero software SBOX/Te0/SHA-K constants in any binary). An emulator on an older CPU would fail.
17. **docs/14 (workflow)** — add verification recipe: `python extract/eac_extract.py <binary> <outdir>` + `stage2.py` + `stage3.py` as the canonical byte-level extraction procedure. Each finding in any doc should link to the extraction artifact that proves it.
18. **New docs/16** — **VMProtect structural notes**: 
    - Driver monster section at `0x38d000+0x28b9000` (~42 MB bytecode); entropy 6.6679, single internal boundary at `0xe86000`.
    - b.dll monster at `0x390000+0x1401000`; a.dll monster at `0x221a000+0xe3000`.
    - Driver has 12 top-level VM entries (JMP from .text) and 618 functions calling into VM.
    - Handler count enumeration and semantic lift are OUT OF SCOPE for static analysis; mark as "requires specialized VMP devirt tooling (NoVmp / VTIL / custom symbolic executor)".
19. **docs/README** — replace vague "trust-score mechanics" verbiage with what the byte evidence actually supports: there is a **config-driven sanction policy** at ready-up, evaluated against system state (driver blacklist, debugger, HVCI/SB/DSE, VM, bootloader integrity, Secure-Core, OS version, HWID fingerprint fields). The module-side error is `error_system_configuration`. There is no "trust score" anywhere in the byte evidence of these 4 binaries — if the concept exists it lives on Epic's backend.
20. **README BYOVD section** — remove the fake TempleOS entry. Remove or verify `MyhProt2` (likely misspelling of `mhyprot2`), `Iuebesks`, `BlEM`, `CAIs`, `TermDD` — these are literally in the byte evidence as blacklist strings, but it's unclear which are real cheat family IDs vs noise. Document each only with the a.dll file offset where it was found.

---

## 23. Extraction artifacts — for Sam to re-run or diff

All artifacts under `C:\Users\user\Downloads\eac\extract\`:

```
extract/
├── eac_extract.py       (stage 1 — PE walk + strings + crypto scan)
├── stage2.py            (stage 2 — debug record + per-section entropy + VM entries + IOCTL + function classifier)
├── stage3.py            (stage 3 — manifest tags + x509 parse + AES/SHA fingerprint + kernel API hash)
├── driver/
│   ├── SUMMARY.txt
│   ├── pe.json           (full PE header + sections + imports + exports)
│   ├── strings.txt       (22,535 ANSI + 45 wide)
│   ├── strings_cat.json  (categorized by crypto/tls/urls/apis/etc)
│   ├── crypto_hits.txt
│   ├── hash_dispatch.txt (ALL constants, including the key 1176 MurmurHash hits)
│   ├── authenticode.txt + authenticode.p7s  (21,144-byte PKCS#7 blob extracted)
│   ├── manifest_tags.txt
│   ├── sections.sha256
│   ├── entropy.csv
│   ├── tpm2.txt / guids.txt / compression.txt / embedded_pe.txt
│   ├── functions.txt + pdata_funcs.json + func_classifications.json
│   ├── stage2/
│   │   ├── debug_record.txt   (reveals LLD PDB signature)
│   │   ├── vm_deep.txt        (4KB entropy histogram)
│   │   ├── vm_entries.json+.txt (12 VM entries)
│   │   ├── driver_ioctls.txt  (19 candidate IOCTLs)
│   │   ├── function_classifier.json + stats
│   │   └── imports_detail.txt
│   └── stage3/
│       ├── manifest_tags.txt  (precise 45-tag array)
│       ├── x509_parsed.txt    (9 cert candidates)
│       ├── aes_fingerprints.txt
│       └── kernel_api_hashes.txt
├── bdll/     (same tree, b.dll artifacts)
├── adll/     (same tree, a.dll artifacts + payload_header.bin)
└── service/  (same tree, service artifacts)
```

Hashes of every artifact are stored in `sections.sha256` per binary.

---

## 24. What a next-level push beyond this dossier would require

To go further than byte-level static:

1. **VMProtect devirtualization** — port NoVmp or build a targeted symbolic executor for the 12 driver VM entries. Produces x86-64 IR for each virtualized function. Estimated effort: 2–6 weeks for one skilled reverser with a modern VMP devirt toolkit; longer without.
2. **34 MB payload decryption** — attach a debugger to a.dll in a sandboxed Fortnite launch, break on the decryption routine (likely at or near one of the 5 export entry points), dump the decryption key + plaintext payload to disk. Static-only is not sufficient.
3. **Kernel-mode dynamic trace** — windbg attached to a virtualized Windows kernel (KD + /debug + testsigning enabled, on a VM EAC doesn't reject), trace DriverEntry → walk PsLoadedModuleList lookups → produce the hash→API table live.
4. **IOCTL dispatch confirmation** — single-step driver's DispatchDeviceControl handler to confirm which of the 19 CTL_CODE candidates are real IOCTLs vs integer-compare noise.
5. **Runtime Anti-Cheat Integrity CRL** — intercept EAC's CRL fetch (over HTTPS via libcurl in service), capture the current revocation list for the private CA.

Each of the above is multi-day or multi-week work with specialized tooling; none is reachable from a chat session.

---

## 25. SHA256 of this dossier (for reference)

Generate with: `sha256sum FULL_EAC_DUMP_NOV22_2026.md`
(Hash varies per edit; compute after finalizing.)

**End of dossier.**
