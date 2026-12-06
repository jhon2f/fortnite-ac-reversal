# EAC Signature DB — Listed Securekernel Hits

Securekernel SHA256: `0C40E777DE60F7766AA4688D172BCA9952E476E2024FBD721CA0903638F01095`
Matched PDB: `C:\Users\user\Downloads\eac\symbols\securekernel.pdb\799E002BF9CA575389A5288B27EEF70A1\securekernel.pdb`
Every listed securekernel file offset is PE-converted and masked-byte
verified before symbol lookup. Static location is not a live-trigger proof.

- Listed offsets: **14**
- Mapped distinctive: **13**
- Weak/generic: **0**
- Section mismatches: **1**
- Unresolved symbols: **0**

| Rule | File offset | RVA | Rule/actual section | Symbol+offset | Status |
|---:|---:|---:|---|---|---|
| 14 | `0x85DFB` | `0x867FB` | `PAGE` / `.text` | `SkpgHotpatchPrepare+0x43` | `section_mismatch` |
| 15 | `0x157E4` | `0x161E4` | `.text` / `.text` | `SkmiPrepareImageDynamicRelocations+0x0` | `mapped` |
| 15 | `0x1C4DC` | `0x1CEDC` | `.text` / `.text` | `SkmiCaptureLoadConfig+0x0` | `mapped` |
| 15 | `0x59FE9` | `0x5A9E9` | `.text` / `.text` | `RtlCSparseBitmapBitsClear+0xC1` | `mapped` |
| 15 | `0x6D364` | `0x6DD64` | `.text` / `.text` | `SkhalpPciTraverseDeviceTree+0x0` | `mapped` |
| 15 | `0x767B0` | `0x771B0` | `.text` / `.text` | `HplDispatchSlowHypercall+0x0` | `mapped` |
| 15 | `0x87278` | `0x87C78` | `.text` / `.text` | `SkpgVerifySecureVaTranslation+0x0` | `mapped` |
| 19 | `0x1DB28` | `0x1E528` | `.text` / `.text` | `SkmiRemovePrivatePage+0x0` | `mapped` |
| 19 | `0x1DCB4` | `0x1E6B4` | `.text` / `.text` | `SkmiPrepareFaultChainForUpdate+0x0` | `mapped` |
| 19 | `0x28E90` | `0x29890` | `.text` / `.text` | `SkiInitializeBspRegisters+0x0` | `mapped` |
| 19 | `0x3B2F4` | `0x3BCF4` | `.text` / `.text` | `SkmmCreateEnclave+0x0` | `mapped` |
| 19 | `0x535AC` | `0x53FAC` | `.text` / `.text` | `RtlpHpHeapCreate+0x0` | `mapped` |
| 19 | `0x560C0` | `0x56AC0` | `.text` / `.text` | `RtlpHpSegMgrCommit+0x0` | `mapped` |
| 28 | `0x7FDA6` | `0x807A6` | `.text` / `.text` | `SkmiPrepareNormalDummyPatchContext+0x11E` | `mapped` |

Matching public hvix64/hvax64 PDBs were not available from Microsoft's
symbol server for the installed builds, so those offsets are not named.

Reproduce: `python extract/map_securekernel_signatures.py`.
Machine-readable output: `extract/signature_securekernel_hits.json`.
