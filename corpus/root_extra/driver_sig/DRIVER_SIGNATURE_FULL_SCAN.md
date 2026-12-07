# EAC Signature DB — Full Installed-Kernel Scan

Kernel SHA256: `563F486F45853248E54B3EE800D6B19289101C6CCA15E0E3FA11A70452B5CE91`
All 41 patterns are scanned across every executable section. Every
previously listed ntoskrnl offset is rediscovered and mask-revalidated.
The first current hit per rule is function/PDB-validated; additional hits
are counted. This is not live-trigger or detection-purpose evidence.

- Rules with hits but no previously listed offset: **8** (15, 17, 18, 19, 25, 28, 29, 30)
- Rules with no current match: **10** (2, 3, 5, 9, 14, 20, 21, 24, 32, 37)
- Status counts: `{'mapped': 22, 'no_match': 10, 'weak_generic': 6, 'section_mismatch': 3}`

| Rule | Hits | First RVA | Rule/actual section | Symbol+offset | Status |
|---:|---:|---:|---|---|---|
| 1 | 1 | `0x2EA1AB` | `.text` / `.text` | `MiDeleteFinalPageTables+0xEF` | `mapped` |
| 2 | 0 | — | `.text` / — | — | `no_match` |
| 3 | 0 | — | `PAGE` / — | — | `no_match` |
| 4 | 1 | `0x6FDCD4` | `PAGE` / `PAGE` | `MmCreateProcessAddressSpace+0x0` | `mapped` |
| 5 | 0 | — | `PAGE` / — | — | `no_match` |
| 6 | 2 | `0x90B108` | `PAGE` / `PAGE` | `PspProcessRundownWorker+0x68` | `mapped` |
| 7 | 1 | `0x405E90` | `.text` / `.text` | `SwapContext+0x0` | `weak_generic` |
| 8 | 1 | `0x4D26ED` | `.text` / `.text` | `HalpPciHandleSecureAccess+0x91` | `mapped` |
| 9 | 0 | — | `.text` / — | — | `no_match` |
| 10 | 6 | `0x309232` | `.text` / `.text` | `HaliPciInterfaceReadConfig+0x32` | `mapped` |
| 11 | 2 | `0x6E9B31` | `PAGE` / `PAGE` | `CmpGetNextHive+0x1D` | `mapped` |
| 12 | 1 | `0xA5AE79` | `PAGE` / `INIT` | `CmpInitializePreloadedHive+0x2D1` | `section_mismatch` |
| 13 | 1 | `0x763EA5` | `PAGE` / `PAGE` | `HalGetAdapterV2+0x155` | `mapped` |
| 14 | 0 | — | `PAGE` / — | — | `no_match` |
| 15 | 77 | `0x2185B0` | `.text` / `.text` | `MiMigratePfn+0x0` | `weak_generic` |
| 16 | 2 | `0x5924E8` | `.text` / `.text` | `RtlDecompressBufferXpressLzProgress+0x0` | `mapped` |
| 17 | 7 | `0x2FEBC4` | `.text` / `.text` | `RtlpFreeHeapInternal+0x0` | `mapped` |
| 18 | 9 | `0x27B465` | `.text` / `.text` | `MiInsertInSystemSpace+0x5` | `mapped` |
| 19 | 173 | `0x227F90` | `.text` / `.text` | `KiForwardTick+0x0` | `weak_generic` |
| 20 | 0 | — | `.text` / — | — | `no_match` |
| 21 | 0 | — | `.text` / — | — | `no_match` |
| 22 | 1 | `0x511924` | `.text` / `.text` | `KdpReport+0x0` | `mapped` |
| 23 | 1 | `0x9B5228` | `PAGEKD` / `PAGEKD` | `KdInitSystem+0xC8` | `mapped` |
| 24 | 0 | — | `PAGE` / — | — | `no_match` |
| 25 | 17 | `0x21AEDB` | `PAGE` / `.text` | `PspChargeQuota+0x13B` | `section_mismatch` |
| 26 | 1 | `0x9317DE` | `PAGE` / `PAGE` | `WmipFindSMBiosStructure+0x76` | `mapped` |
| 27 | 1 | `0x77A28E` | `PAGE` / `PAGE` | `PopUpdateSmbiosData+0x1E` | `mapped` |
| 28 | 42 | `0x20FCE3` | `.text` / `.text` | `MiResolveDemandZeroFault+0x1D3` | `weak_generic` |
| 29 | 415 | `0x20C13B` | `.text` / `.text` | `MiWalkPageTablesRecursively+0x3DB` | `weak_generic` |
| 30 | 48 | `0x2152E0` | `.text` / `.text` | `MiCompleteProtoPteFault+0x1590` | `weak_generic` |
| 31 | 1 | `0x4C3FF3` | `.text` / `.text` | `HalpEfiBugCheckAddPagesCallback+0xB3` | `mapped` |
| 32 | 0 | — | `.text` / — | — | `no_match` |
| 33 | 1 | `0x95E883` | `.text` / `PAGE` | `ApiSetLoadSchemaEx+0x5F` | `section_mismatch` |
| 34 | 1 | `0x5171AA` | `.text` / `.text` | `KeBugCheck2+0x79A` | `mapped` |
| 35 | 1 | `0x378EB0` | `.text` / `.text` | `KiGetInterruptObjectAddress+0x0` | `mapped` |
| 36 | 1 | `0x69B440` | `PAGE` / `PAGE` | `PnpGetSystemPdoList+0x0` | `mapped` |
| 37 | 0 | — | `PAGE` / — | — | `no_match` |
| 38 | 2 | `0x8A2898` | `PAGE` / `PAGE` | `PpResetProblemDevices+0x38` | `mapped` |
| 39 | 1 | `0x8B45C4` | `PAGE` / `PAGE` | `IopWarmEjectDevice+0x44` | `mapped` |
| 40 | 1 | `0x517895` | `.text` / `.text` | `KeDeregisterBugCheckCallback+0x75` | `mapped` |
| 41 | 2 | `0x502BDB` | `.text` / `.text` | `IoWriteCrashDump+0x28B` | `mapped` |

Reproduce: `python extract/scan_all_signature_rules.py`.
Machine output: `extract/signature_full_scan.json`.
