# EasyAntiCheat_EOS.sys function census

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

This package enumerates every exact PDATA boundary in the captured resident image and keeps byte coverage, control-flow closure, naming, and semantic closure separate.

## Exact identity and census totals

- Resident SHA-256: `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`
- Raw SHA-256: `020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74`
- PDATA functions: **5,476** (`.text` 1,462; `unnamed_6` 1; `unnamed_7` 4,013)
- Fully decoded: **1,380**; at least 90% decoded: **1,455**; zero decoded: **1**
- Fully decoded with no Phase-1 unresolved record: **538**; of these, **255** have no direct call and **283** have at least one
- Named PDATA functions: **64**; unnamed PDATA functions: **5,412**; named no-PDATA sites: **54**
- Phase-1 unresolved records: **18,125** total; **17,738** inside PDATA; **387** outside
- Deduplicated direct edges from PDATA: **25,548**; direct calls: **4,424**; cross-PDATA edges: **2,870**

## Mutually exclusive function gap categories

| Category | Functions |
|---|---:|
| `exact_semantic_family_member` | 18 |
| `named_semantic_gap` | 9 |
| `named_structure_or_bounded_semantics` | 37 |
| `unnamed_full_decode_no_unresolved_no_calls` | 239 |
| `unnamed_full_decode_no_unresolved_with_calls` | 270 |
| `unnamed_full_decode_with_unresolved` | 816 |
| `unnamed_partial_decode_no_unresolved` | 20 |
| `unnamed_partial_decode_with_unresolved` | 4,066 |
| `unnamed_zero_decode` | 1 |

`function-census.json` contains all 5,476 records, including exact boundaries, unwind RVAs, clipped unique-byte coverage, instruction/block counts, unique incoming/outgoing edge metrics, direct-call targets/callers, unresolved raw/unique-site counts, names, surfaces, family membership, and one gap category.
`function-census.schema.json` is the Draft 2020-12 machine-readable record contract; it fixes the function population at 5,476 and defines every per-function field and gap-category value.

## Low-level semantic families and bounded matches

| Family | Extent | PDATA members | Semantic status | Fingerprint |
|---|---:|---:|---|---|
| SHA-1 hardware transform | `0xc8b4..0xcb7f` | 1 | `exact_instruction_family` | sha1msg1=16, sha1msg2=16, sha1nexte=20, sha1rnds4=20 |
| SHA-256 hardware transform A | `0xbdc58..0xbe643` | 1 | `exact_instruction_family` | sha256msg1=12, sha256msg2=12, sha256rnds2=32 |
| SHA-256 hardware transform B | `0xbe836..0xbf24b` | 1 | `exact_instruction_family` | sha256msg1=12, sha256msg2=12, sha256rnds2=32 |
| CRC32 multi-width update routine | `0x215142..0x21525e` | 1 | `exact_instruction_family` | crc32=4 |
| SHA-512 compression transform (caller workspace ABI) | `0xbcd22..0xbd23b` | 1 | `derived_exact_bounded_static_model` | bswap=1, rol=16 |
| SHA-512 compression transform (packed-context ABI) | `0xbd526..0xbda66` | 1 | `derived_exact_bounded_static_model` | bswap=1, rol=16 |
| MD5 compression transform for recovered decoder-key class | `0x14b22c..0x14c2ee` | 1 | `derived_exact_bounded_static_model` | and=32, imul=68, or=16, rol=64 |
| MD4 48-round conditional decoder-key family | `0xbf24c..0xbf9a0` | 1 | `bounded_partial` | and=48, or=33, rol=48 |
| CRT memcmp-like byte comparison | `0x258f00..0x258fc7` | 1 | `derived_exact_bounded_static_model` | bounded instruction/data-flow model |
| CRT memmove implementation | `0x259000..0x2592aa` | 1 | `derived_exact_bounded_static_model` | bounded instruction/data-flow model |
| CRT memset implementation | `0x2592c0..0x2593c7` | 1 | `derived_exact_bounded_static_model` | bounded instruction/data-flow model |
| CRT large-fill implementation | `0x259400..0x259443` | 1 | `derived_exact_bounded_static_model` | bounded instruction/data-flow model |
| CRT CPU-feature initialization thunk | `0x259480..0x2594a6` | 1 | `derived_exact_bounded_static_model` | bounded instruction/data-flow model |
| CPUID/XGETBV CRT byte-feature detector | `0x24f0d0..0x24f184` | 1 | `derived_exact_bounded_static_model` | cpuid=3, xgetbv=1 |
| CPUID/XGETBV vendor and ISA feature detector | `0x24f1a0..0x24f3c6` | 5 | `derived_exact_bounded_static_model` | cpuid=3, xgetbv=1 |

The two CPUID/XGETBV clusters are CPU/CRT dispatch plumbing, not generic anti-analysis sites. The first writes feature byte `0x2fd240`, consumed by the recovered memset/large-fill implementations; the second checks the `GenuineIntel`/`AuthenticAMD` vendor constants, writes feature DWORD `0x2ff290`, and has exact downstream readers. Their instruction presence remains static evidence, not live execution evidence.

## Eleven registry RVA mappings missing from the prose dossier

| Helper RVA | Constructed path/name group | PDATA relation |
|---:|---|---|
| `0x13bd88` | `\Microsoft\Windows NT\CurrentVersion\AppCompatFlags` | `pdata_begin` |
| `0x13ccdc` | `\Policies\Microsoft\Windows\Safer\CodeIdentifiers` | `pdata_begin` |
| `0x13ce24` | `\Control\Session Manager\AppCompatibility` | `pdata_begin` |
| `0x13cf2c` | `\Policies\Microsoft\Windows\AppCompat` | `pdata_begin` |
| `0x13d076` | `\Microsoft\Windows NT\CurrentVersion\AeDebug` | `pdata_begin` |
| `0x13d1fc` | `\Microsoft\Windows NT\CurrentVersion\Image File Execution Options` | `pdata_begin` |
| `0x13d4f2` | `SafeDllSearchMode` | `pdata_begin` |
| `0x13d874` | `RequireSignedAppInit_DLLs` | `pdata_begin` |
| `0x13da16` | `AppInit_DLLs` | `pdata_begin` |
| `0x13dc00` | `AutodialDLL` | `pdata_begin` |
| `0x13dd08` | `\Services\WinSock2\Parameters` | `pdata_begin` |

## Highest unresolved PDATA functions

| Begin..end | Size | Coverage | Unresolved records |
|---:|---:|---:|---:|
| `0x511a5..0x55c38` | 19,091 | 100.00% | 533 |
| `0x1c51ca..0x1ca44d` | 21,123 | 100.00% | 496 |
| `0x4bc28..0x4f7d5` | 15,277 | 100.00% | 406 |
| `0x1222bb..0x12587b` | 13,760 | 100.00% | 308 |
| `0x12a626..0x12da42` | 13,340 | 100.00% | 307 |
| `0x12772a..0x12a626` | 12,028 | 100.00% | 306 |
| `0x18970c..0x18ca2c` | 13,088 | 100.00% | 288 |
| `0x1539b2..0x155fda` | 9,768 | 100.00% | 276 |
| `0x1fbb79..0x1fe0cf` | 9,558 | 100.00% | 276 |
| `0x1bae6a..0x1bd98f` | 11,045 | 100.00% | 266 |
| `0x1c0bb3..0x1c36c3` | 11,024 | 100.00% | 266 |
| `0x8c32e..0x92089` | 23,899 | 99.71% | 254 |
| `0xfa2ba..0xfd207` | 12,109 | 100.00% | 254 |
| `0xe0314..0xe0c53` | 2,367 | 100.00% | 230 |
| `0x1843c8..0x186e7e` | 10,934 | 100.00% | 226 |

## Largest clean unnamed semantic-lift candidates

These ranges are completely covered by the conservative decode, have no Phase-1 unresolved record, and have no direct call. They are the lowest-dependency unnamed candidates for manual semantic lifting.

| Begin..end | Size | Section |
|---:|---:|---|
| `0x21411c..0x214c8e` | 2,930 | `.text` |
| `0x1b451..0x1be8c` | 2,619 | `.text` |
| `0x2137b1..0x21411c` | 2,411 | `.text` |
| `0x2550a0..0x255962` | 2,242 | `.text` |
| `0x16b0e0..0x16b782` | 1,698 | `.text` |
| `0x23ae10..0x23b48d` | 1,661 | `.text` |
| `0x24f54b..0x24fb89` | 1,598 | `.text` |
| `0x9de0..0xa357` | 1,399 | `.text` |
| `0x9300..0x984d` | 1,357 | `.text` |
| `0x23a9b0..0x23ae10` | 1,120 | `.text` |
| `0x179772..0x179b84` | 1,042 | `.text` |
| `0x102188..0x10256c` | 996 | `.text` |
| `0x9000..0x92e9` | 745 | `.text` |
| `0x1364df..0x1367c8` | 745 | `.text` |
| `0x8d20..0x8ffc` | 732 | `.text` |

## Address-audit closure

- The modeled call at `0x137e5e` resolves to target RVA `0xdfce7`; `0xcfce7` is instruction interior.
- The signed rel32 jump bytes `e9 c2 55 28 00` at `0x179585` resolve to the no-PDATA gap fragment `0x3feb4c`; `0x41eb4c` is instruction interior.
- Public/canonical stale carriers for both old RVAs are zero after regeneration. Legacy values remain only in explicit correction-history prose/data and negative validator assertions where rejection is intentional.

## Demonstrated boundaries

- EAC private Core.pdb was not captured; PDATA boundaries are exact but private source names are unavailable.
- The maximum PDATA end is 0x446f3f; executable bytes after it lack exception-directory function boundaries.
- The Phase-1 unresolved inventory contains runtime-context-dependent indirect transfers and two decode failures; a fully decoded PDATA range is not automatically semantically named.
- No strictly validated live EAC-device IRP or FLT_CALLBACK_DATA survived the passive samples, so static device/minifilter path meanings remain bounded models.

## Reproduction

```bash
PYTHONDONTWRITEBYTECODE=1 python3 analysis/function-census/build_function_census.py
PYTHONDONTWRITEBYTECODE=1 python3 analysis/function-census/validate_function_census.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest analysis/function-census/test_function_census.py
PYTHONDONTWRITEBYTECODE=1 python3 analysis/function-census/hash_function_census.py
PYTHONDONTWRITEBYTECODE=1 python3 analysis/function-census/validate_function_census.py --check-manifest
```
