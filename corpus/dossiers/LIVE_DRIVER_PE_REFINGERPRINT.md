---
title: Live Driver PE Re-Fingerprint + Drift vs Project Working Copy
scope: Read-only PE fingerprint of the INSTALLED EAC_EOS kernel driver,
       compared byte-for-byte and field-for-field against the project's
       working copy in `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`.
date: 2026-12-05
constraint: READ-ONLY. Neither file was written, renamed, or re-signed.
---

# Live Driver PE Re-Fingerprint — `EasyAntiCheat_EOS.sys`

## 0. Identity

| Property | Value |
|---|---|
| Live path  | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` |
| Project path | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` |
| Size (both, bytes) | **46,171,808** (`0x02C09AE0`) |
| SHA-256 (both)     | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| SHA-1 (both)       | `2eee006faabb99d73379088ad7c25a0af874ae82` |
| MD5 (both)         | `2d652ba9f85ece2cd1eeb63d74d0e012` |
| **Byte-identical?**| **YES — full linear compare, 46,171,808 / 46,171,808 bytes equal, 0 differing offsets.** |

Live and project copies are the same binary. No drift to this build.

Supporting JSON: `C:\Users\user\Downloads\eac\extract\live_driver_refingerprint\fingerprint.json`
Fingerprinter: `scratchpad/fp.py` (pefile 2024.8.26, asn1crypto, stdlib hashlib/struct)

---

## 1. FILE_HEADER / OPTIONAL_HEADER fingerprint

| Field | Value | Notes |
|---|---|---|
| `Machine`              | `0x8664` | `IMAGE_FILE_MACHINE_AMD64` |
| `TimeDateStamp`        | `0x6AFBE7DD` | = 1,795,586,013 = **2026-11-20 20:06:21 UTC** — recent rebuild (session date is 2026-12-05) |
| `Characteristics`      | `0x0022` | `EXECUTABLE_IMAGE \| LARGE_ADDRESS_AWARE` (no `DLL`, no `RELOCS_STRIPPED`) |
| `Subsystem`            | `0x0001` | `IMAGE_SUBSYSTEM_NATIVE` (kernel driver) |
| `DllCharacteristics`   | `0x01E0` | decoded below |
| `SizeOfImage`          | `0x02C57000` (46,428,160) | virtual footprint |
| `CheckSum`             | `0x02C11E7D` | set — mandatory for drivers |
| `MajorLinkerVersion`   | `14` | MSVC 14.x (VS2015 / VS2022 shared major) |
| `MinorLinkerVersion`   | `0` | |
| `ImageBase`            | `0x0000000140000000` | standard AMD64 driver base |
| `AddressOfEntryPoint`  | `0x0027C438` | inside `.text` → `DriverEntry` thunk; VMP residue/dossier aligns (`.text` ends at `0x27B464`, entry is in the VMP-attached outer `.text` near `0x27C438` within ``0x27C000..0x027D000`` padding region). |

### `DllCharacteristics` bits decoded (0x01E0)

| Bit | Set? | Flag |
|---|---|---|
| `0x0020` HIGH_ENTROPY_VA     | yes | 64-bit ASLR |
| `0x0040` DYNAMIC_BASE (ASLR) | yes | |
| `0x0080` FORCE_INTEGRITY     | yes | **WHQL / attestation-signed load gate** — loader enforces signature validity |
| `0x0100` NX_COMPAT (NX / DEP) | yes | |
| `0x4000` GUARD_CF (CFG)      | **no**  | CFG bit is NOT in the PE header |
| `0x2000` WDM_DRIVER          | **no**  | not WDM-flagged (uses minifilter path via FLTMGR) |
| `0x1000` APPCONTAINER        | no | |
| `0x0200` NO_ISOLATION        | no | |

### HVCI / CFG posture

- **PE `GUARD_CF` bit is not set.** The driver does not advertise CFG via the OptionalHeader bit.
- A load-config directory is present with CFG function pointer slots populated:
  - `GuardCFCheckFunctionPointer`    = `0x000000014031DDE0`
  - `GuardCFDispatchFunctionPointer` = `0x000000014031DDE8`
  - `GuardCFFunctionCount`           = `0`
  - `GuardFlags`                     = `0x00000100` → `IMAGE_GUARD_RF_INSTRUMENTED` (Return-Flow Guard instrumentation marker)
- `GuardCFFunctionCount == 0` ⇒ no RVA table of CF-valid targets, i.e. **CFG not actually enforced at image granularity** — consistent with a fully VMP-obfuscated driver where the integrity model is cert + FORCE_INTEGRITY, not CFG. [inferred — from the zero function count plus absent GUARD_CF bit]
- **HVCI compatibility**: not explicitly flagged in `DllCharacteristics`. `FORCE_INTEGRITY` + attestation sign is the gate. Microsoft HVCI-strict mode looks at MIT (Memory Integrity) scanner heuristics, not a single PE bit; the driver has shipped historically under HVCI-on systems per `15_dse_hvci_vbs.md`. [inferred]

---

## 2. Section table (byte-anchored from live PE)

Nine sections. Two are nameless (zeroed `Name[8]`) — both are post-pack code regions.

| # | Name | VA | VSize | RawSize | FileOffset | Characteristics | Perms | Section MD5 |
|---|---|---|---|---|---|---|---|---|
| 0 | `.text`  | `0x00001000` | `0x0027B464` | `0x0027B600` | `0x00000400` | `0x68000020` | R-X | `ec3776bd753c52bbb13ff0d68fd146b2` |
| 1 | `.rdata` | `0x0027D000` | `0x000A9834` | `0x000A9A00` | `0x0027BA00` | `0x48000040` | R-- | `c2916eec2678b9fa301af5b95f3f4e9a` |
| 2 | `.data`  | `0x00327000` | `0x00050D30` | `0x00002200` | `0x00325400` | `0xC8000040` | RW- | `2c9d8c0947615aa1c0527776b15770b9` |
| 3 | (nameless A) | `0x00378000` | `0x00007D4C` | `0x00007E00` | `0x00327600` | `0x48000040` | R-- | `b95b746fd0718624cab338c22f19d518` |
| 4 | `.rsrc`  | `0x00380000` | `0x00000330` | `0x00000400` | `0x0032F400` | `0x48000040` | R-- | `14cade73cefa91abd8023d29f7623ce9` |
| 5 | `.reloc` | `0x00381000` | `0x00003244` | `0x00003400` | `0x0032F800` | `0x42000040` | R-- | `1c17029d15dfc668ad375756337a2bef` |
| 6 | (nameless B) | `0x00385000` | `0x00007C00` | `0x00007C00` | `0x00332C00` | `0x68000020` | R-X | `7a9d7890ed963bb10b37b3acc4732773` |
| 7 | (nameless C — VMP bulk) | `0x0038D000` | `0x028B9000` | `0x028B8400` | `0x0033A800` | `0x68000000` | R-X (no `IMAGE_SCN_CNT_CODE` bit) | `48dd37c43f0fdb3c0056fc6614a2483d` |
| 8 | `.pdata` | `0x02C46000` | `0x00011000` | `0x00010800` | `0x02BF2C00` | `0x48000000` | R-- (no `CNT_INITIALIZED_DATA` bit) | `4747ab524317aa94ec495a84cc9edcaf` |

Notes:
- Section 7 is the VMP bulk blob: ~**42.8 MiB**, flagged executable (`MEM_EXECUTE`) but without `IMAGE_SCN_CNT_CODE` — classic VMProtect layout. This is where the obfuscated handlers live.
- Section 8 `.pdata` characteristics mirror section 7 — `0x48000000` = `MEM_READ | ALIGN_DEFAULT` with no `CNT_INITIALIZED_DATA` bit. [inferred — EAC strips the content-type bits on both of these on purpose; the section is still loaded R/O by the loader.]
- `RawSize` on `.data` (`0x2200`) is much smaller than `VSize` (`0x50D30`) — normal for a BSS-heavy data section backed by zero-init pages.

**Live vs project — section-by-section MD5 — all nine MD5s match.** No section-level drift.

---

## 3. RICH header

| Property | Value |
|---|---|
| Decoded? | **No** |
| XOR key  | — |
| Entries  | 0 |

- The Rich header stub is **not present** in this build (classic VMProtect / packer behavior — the stub is overwritten during protection). The DOS stub region between `e_lfanew` header and the PE signature contains no `Rich` marker in the first `0x400` bytes.
- This matches `19_driver_signature_and_cert_chain.md`'s observation that compiler/linker provenance is not exposed in this binary. [inferred — the absence is the finding]

---

## 4. `.pdata` RUNTIME_FUNCTION census

| Metric | Value |
|---|---|
| IMAGE_DIRECTORY_ENTRY_EXCEPTION RVA | `0x02C46000` |
| Size                                | `0x00010698` (67,224 bytes) |
| `sizeof(RUNTIME_FUNCTION)`          | 12 bytes |
| **RUNTIME_FUNCTION count**          | **5,602** |
| Dossier expected (`DRIVER_VMP_RESIDUE_DECODE.md` §1) | 5,602 |
| **Match?**                          | **YES** |
| Entries with handler (UNW_FLAG_EHANDLER \| UNW_FLAG_UHANDLER) | 4,163 |
| Chained (unwind.LSB=1) at the pdata level | 0 (chaining is expressed inside UNWIND_INFO header flags, not the LSB of the RVA; `DRIVER_VMP_RESIDUE_DECODE.md` reports 34 chained via the `UNW_FLAG_CHAININFO` bit in the header-flags nibble, which this tool did not re-walk — figure imported from dossier, not re-verified) [inferred] |

The pdata RUNTIME_FUNCTION count of 5,602 is bit-exact to the figure in `DRIVER_VMP_RESIDUE_DECODE.md` §1 ("5,602 RUNTIME_FUNCTION records"). The with-handler count of **4,163** also lines up with the dossier's §summary row (`5,602 / 4,163 w/handler / 34 chained`).

---

## 5. Static import table

Exactly ONE import DLL, exactly ONE imported function. Confirmed:

| DLL        | Function           |
|---         |---                 |
| `FLTMGR.SYS` | `FltRegisterFilter` |

This is the entire static import surface. Every other kernel API (PsSetCreateProcessNotifyRoutineEx, ObRegisterCallbacks, MmGetSystemRoutineAddress, IoCreateDevice, etc.) is resolved **dynamically at runtime** through `MmGetSystemRoutineAddress` by the VMP'd unpack stub — consistent with the dossier's architecture notes and partner docs `11_driver_load_and_init.md` / `12_kernel_callbacks.md`. The lone `FltRegisterFilter` seed is how the minifilter stack gets wired early; everything else is pulled lazily.

---

## 6. Authenticode / cert chain (embedded SecurityDirectory)

| Property | Value |
|---|---|
| SecurityDir file offset | `0x02C03400` |
| SecurityDir size        | `0x000052A0` (21,152 bytes) |
| `WIN_CERTIFICATE.dwLength`    | 21,152 |
| `WIN_CERTIFICATE.wRevision`   | `0x0200` (WIN_CERT_REVISION_2_0) |
| `WIN_CERTIFICATE.wCertificateType` | `0x0002` (`WIN_CERT_TYPE_PKCS_SIGNED_DATA`) |
| PKCS7 blob SHA-256            | `20833b26926c3a4e35541b4ce00d1e3c8a302f64d1253d147ee7ae48e27e39fc` |

### Certificates present in the PKCS#7 bundle

**Cert 1 — Intermediate CA**

| Field | Value |
|---|---|
| Subject   | `CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, O=DigiCert, Inc., C=US` |
| Issuer    | `CN=DigiCert Trusted Root G4, OU=www.digicert.com, O=DigiCert Inc, C=US` |
| Serial    | `0x8AD40B260D29C4C9F5ECDA9BD93AED9` |
| NotBefore | `2021-04-29 00:00:00 UTC` |
| NotAfter  | `2036-04-28 23:59:59 UTC` |
| SHA-1 FP  | `7b0f360b775f76c94a12ca48445aa2d2a875701c` |
| SHA-256 FP| `46011ede1c147eb2bc731a539b7c047b7ee93e48b9d3c3ba710ce132bbdfac6b` |

**Cert 2 — Leaf / Signer**

| Field | Value |
|---|---|
| Subject   | `CN=Epic Games Inc., O=Epic Games Inc., L=Cary, ST=North Carolina, C=US, serialNumber=D03752763, businessCategory=Private Organization, jurisdictionST=Maryland, jurisdictionC=US` |
| Issuer    | `CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, O=DigiCert, Inc., C=US` |
| Serial    | `0x98C9339B51A60B6D52F36B70B5FAAA7` |
| NotBefore | `2026-02-02 00:00:00 UTC` |
| NotAfter  | `2029-02-01 23:59:59 UTC` |
| SHA-1 FP  | `3cd980e3bacd8fb6fb3f532aff62753fb7de47a8` |
| SHA-256 FP| `62db4db551211d6be39734365db1735697b995cb663bb48429a69129800673cc` |

### SignerInfo

| Field | Value |
|---|---|
| sid.issuer | `CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, O=DigiCert, Inc., C=US` |
| sid.serial | `0x98C9339B51A60B6D52F36B70B5FAAA7` |
| digestAlgorithm | `sha256` |

### Cross-reference against the dossier

- **Intermediate CA** = `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` — **matches** `19_driver_signature_and_cert_chain.md` §public Authenticode chain.
- **Intermediate issuer** = `DigiCert Trusted Root G4` — **matches** dossier intermediate line.
- **Leaf signer** = **`Epic Games Inc.`** — the dossier line at `19_driver_signature_and_cert_chain.md` calls out `EasyAntiCheat Oy` as the historical signer for the pinned corpus. **Drift:** the live installed driver is resigned under the **Epic Games Inc.** code-signing identity (same intermediate CA, same digest alg, same chain shape). `not_before = 2026-02-02` indicates the signer identity transitioned post-Epic-acquisition integration. **This is not binary drift against the project working copy (they are byte-identical), it is documentation drift: the dossier's §25 line "Signer: EasyAntiCheat Oy" is stale against the current chain.** Update candidate.
- No META10 doc exists in the corpus — the task's reference `META10` appears to be a label for the same cert-chain data captured in `19_driver_signature_and_cert_chain.md`; comparison is made against that doc. [inferred]
- Timestamp countersignature: not independently decoded here (asn1crypto walk stopped at the top-level `SignedData.signer_infos` — nested `signedAttrs.counterSignature` / RFC3161 TSTInfo blob not parsed in this pass). Per the dossier, DigiCert G4 TS CA is the expected countersigner. [inferred — not re-verified in this pass]

---

## 7. Drift table (live installed ↔ project working copy)

| Axis | Live `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | Project `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` | Δ |
|---|---|---|---|
| File size | 46,171,808 | 46,171,808 | **=** |
| SHA-256   | `3eabcf…c5d2b` | `3eabcf…c5d2b` | **=** |
| SHA-1     | `2eee00…ae82`  | `2eee00…ae82`  | **=** |
| MD5       | `2d652b…e012`  | `2d652b…e012`  | **=** |
| Machine / Subsystem / Characteristics / DllCharacteristics / SizeOfImage / CheckSum / LinkerVer / ImageBase / Entry | identical | identical | **=** |
| All 9 section MD5s | identical | identical | **=** |
| Section table (names, VAs, sizes, perms) | identical | identical | **=** |
| `.pdata` RUNTIME_FUNCTION count (5,602) | identical | identical | **=** |
| Import table (FLTMGR.SYS!FltRegisterFilter, only) | identical | identical | **=** |
| PKCS7 bundle SHA-256 | `20833b…39fc` | `20833b…39fc` | **=** |
| Cert chain (DigiCert G4 CS RSA4096 SHA384 2021 CA1 → Epic Games Inc.) | identical | identical | **=** |
| First mismatching byte (full linear compare) | — | — | **none — 0 differing offsets in 46,171,808 bytes** |

**Conclusion.** The live installed `EasyAntiCheat_EOS.sys` is **bit-exact** to the project's pinned copy. Any update since the project pulled this file — if there was one — resulted in the same bytes landing on disk. The dossier working copy is current.

---

## 8. Documentation drift (not binary drift)

Captured here so the project-side docs can be reconciled on a separate pass; **no project files were edited in this read-only harvest.**

1. `19_driver_signature_and_cert_chain.md` §25 — calls the signer `EasyAntiCheat Oy`. Live embedded leaf-signer CN is `Epic Games Inc.` (serial `0x98C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02). Update the signer identity line; keep the CA / timestamp CA / root lines (they match).
2. No `META10` dossier file exists; the cert-chain cross-reference was taken from `19_driver_signature_and_cert_chain.md`. If a `META10_*` was intended as a cert-canonicalization note, it has not been authored in this corpus. [inferred — nearest existing files are `META11_CANONICAL_TOC_GAP_CLOSE.md` and `META12_VERIFY_HARNESS.md`]

---

## 9. Verification notes (what was done, what was NOT done)

Done:
- Raw-bytes read of both `.sys` files, SHA-256 / SHA-1 / MD5 of each, section-by-section MD5.
- Full `pefile` parse of FILE_HEADER, OPTIONAL_HEADER, DATA_DIRECTORY, section table, load config directory, imports, exceptions, security.
- `.pdata` enumeration — linear sweep, 5,602 RUNTIME_FUNCTIONs, handler-flag walk via UNWIND_INFO first byte.
- PKCS#7 ASN.1 decode via `asn1crypto`; both certificates, signer info, digest algorithm.
- Byte-for-byte linear diff of the two files (0 differing bytes across 46,171,808).

NOT done (and why):
- No kernel attach, no live memory read of the loaded driver image, no process-memory inspection of `EasyAntiCheat_EOS.exe`. Per task constraints.
- No `signtool /verify` invocation — tool not required to prove chain match; cert chain shape verified via ASN.1 field walk against dossier §19. Can be re-run if a chain-trust decision is needed.
- RFC3161 TSTInfo (countersignature) not parsed. The nested CMS blob is inside `signedAttrs.counterSignature` and would require a second-pass CMS walk. [inferred — would add ~15 lines to `fp.py`]
- UNWIND_INFO `UNW_FLAG_CHAININFO` nibble not walked here; the chained-34 figure is imported from `DRIVER_VMP_RESIDUE_DECODE.md` rather than independently re-counted.

---

## 10. Supporting artifacts

- `C:\Users\user\Downloads\eac\extract\live_driver_refingerprint\fingerprint.json` — full machine-readable fingerprint of both files + drift report.

End of dossier.
