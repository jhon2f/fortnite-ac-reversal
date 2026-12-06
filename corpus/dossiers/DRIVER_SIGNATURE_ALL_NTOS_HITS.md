# EAC Signature DB — All Listed Ntoskrnl Hits

Kernel SHA256: `563F486F45853248E54B3EE800D6B19289101C6CCA15E0E3FA11A70452B5CE91`
The 41-rule dossier explicitly lists 33 ntoskrnl file offsets. Every one
is converted to RVA and revalidated against the rule's pattern and mask.
Offsets belonging to securekernel/hypervisor images are not misattributed.

- Rules: **41**
- Listed ntoskrnl offsets: **33**
- Mapped distinctive: **23**
- Weak/generic anchors: **1**
- Section mismatches: **9**
- Unresolved symbols: **0**

A mapped name is a function-validated static location, not proof of a live
hit or detection decision. Generic anchors remain labeled weak even when
their nearest symbol is function-consistent.

| Rule | File offset | RVA | Rule/actual section | Symbol+offset | Status |
|---:|---:|---:|---|---|---|
| 1 | `0x23E3AB` | `0x2EA1AB` | `.text` / `.text` | `MiDeleteFinalPageTables+0xEF` | `mapped` |
| 4 | `0x651AD4` | `0x6FDCD4` | `PAGE` / `PAGE` | `MmCreateProcessAddressSpace+0x0` | `mapped` |
| 6 | `0x85EF08` | `0x90B108` | `PAGE` / `PAGE` | `PspProcessRundownWorker+0x68` | `mapped` |
| 6 | `0x85EF82` | `0x90B182` | `PAGE` / `PAGE` | `PspProcessRundownWorkerSingle+0x32` | `mapped` |
| 7 | `0x35A090` | `0x405E90` | `.text` / `.text` | `SwapContext+0x0` | `weak_generic` |
| 8 | `0x4268ED` | `0x4D26ED` | `.text` / `.text` | `HalpPciHandleSecureAccess+0x91` | `mapped` |
| 10 | `0x25D432` | `0x309232` | `.text` / `.text` | `HaliPciInterfaceReadConfig+0x32` | `mapped` |
| 10 | `0x2A889C` | `0x35469C` | `.text` / `.text` | `MiCreateUltraThreadContext+0x40` | `mapped` |
| 10 | `0x5CA08C` | `0x67628C` | `.text` / `PAGE` | `MmSetMinimumAgeRate+0x4C` | `section_mismatch` |
| 10 | `0x6C83C9` | `0x7745C9` | `.text` / `PAGE` | `MiUpdateMirrorBitmaps+0x25` | `section_mismatch` |
| 10 | `0x909BAF` | `0x9B69AF` | `.text` / `PAGEKD` | `KdpCloseRemoteFile+0x3F` | `section_mismatch` |
| 10 | `0x90A044` | `0x9B6E44` | `.text` / `PAGEKD` | `KdpReadRemoteFile+0x48` | `section_mismatch` |
| 11 | `0x63D931` | `0x6E9B31` | `PAGE` / `PAGE` | `CmpGetNextHive+0x1D` | `mapped` |
| 11 | `0x63F04D` | `0x6EB24D` | `PAGE` / `PAGE` | `CmpGetNextActiveHive+0x1D` | `mapped` |
| 12 | `0x9A9079` | `0xA5AE79` | `PAGE` / `INIT` | `CmpInitializePreloadedHive+0x2D1` | `section_mismatch` |
| 13 | `0x6B7CA5` | `0x763EA5` | `PAGE` / `PAGE` | `HalGetAdapterV2+0x155` | `mapped` |
| 16 | `0x4E66E8` | `0x5924E8` | `.text` / `.text` | `RtlDecompressBufferXpressLzProgress+0x0` | `mapped` |
| 16 | `0x6572A0` | `0x7034A0` | `.text` / `PAGE` | `MiScanRelocationPage+0x0` | `section_mismatch` |
| 22 | `0x465B24` | `0x511924` | `.text` / `.text` | `KdpReport+0x0` | `mapped` |
| 23 | `0x908428` | `0x9B5228` | `PAGEKD` / `PAGEKD` | `KdInitSystem+0xC8` | `mapped` |
| 26 | `0x8855DE` | `0x9317DE` | `PAGE` / `PAGE` | `WmipFindSMBiosStructure+0x76` | `mapped` |
| 27 | `0x6CE08E` | `0x77A28E` | `PAGE` / `PAGE` | `PopUpdateSmbiosData+0x1E` | `mapped` |
| 31 | `0x4181F3` | `0x4C3FF3` | `.text` / `.text` | `HalpEfiBugCheckAddPagesCallback+0xB3` | `mapped` |
| 33 | `0x8B2683` | `0x95E883` | `.text` / `PAGE` | `ApiSetLoadSchemaEx+0x5F` | `section_mismatch` |
| 34 | `0x46B3AA` | `0x5171AA` | `.text` / `.text` | `KeBugCheck2+0x79A` | `mapped` |
| 35 | `0x2CD0B0` | `0x378EB0` | `.text` / `.text` | `KiGetInterruptObjectAddress+0x0` | `mapped` |
| 36 | `0x5EF240` | `0x69B440` | `PAGE` / `PAGE` | `PnpGetSystemPdoList+0x0` | `mapped` |
| 38 | `0x7F6698` | `0x8A2898` | `PAGE` / `PAGE` | `PpResetProblemDevices+0x38` | `mapped` |
| 38 | `0x9A1B25` | `0xA53925` | `PAGE` / `INIT` | `PnpQueryWatchdogTimeoutConfiguration+0x31` | `section_mismatch` |
| 39 | `0x8083C4` | `0x8B45C4` | `PAGE` / `PAGE` | `IopWarmEjectDevice+0x44` | `mapped` |
| 40 | `0x46BA95` | `0x517895` | `.text` / `.text` | `KeDeregisterBugCheckCallback+0x75` | `mapped` |
| 41 | `0x456DDB` | `0x502BDB` | `.text` / `.text` | `IoWriteCrashDump+0x28B` | `mapped` |
| 41 | `0x904EC8` | `0x9B10C8` | `.text` / `PAGELK` | `PopGracefulShutdown+0x28` | `section_mismatch` |

Rules without explicitly listed ntoskrnl offsets: 2, 3, 5, 9, 14, 15, 17, 18, 19, 20, 21, 24, 25, 28, 29, 30, 32, 37.
These may have no hit or may omit offsets in the source dossier; neither
condition is silently treated as resolved.

Reproduce: `python extract/map_all_signature_symbols.py`.
Machine-readable output: `extract/signature_all_ntos_hits.json`.
