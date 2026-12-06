# EAC Signature DB — Matched Kernel Symbol Map

Kernel SHA256: `563F486F45853248E54B3EE800D6B19289101C6CCA15E0E3FA11A70452B5CE91`
PDB: `C:\symbols\ntkrnlmp.pdb\F57E740B088E5056E8AF0772F1CC5BEB1\ntkrnlmp.pdb`
PDB identity verified against the installed kernel's RSDS GUID and age.
Every candidate is first verified against the DB pattern and mask at its
PE-converted kernel RVA, including the expected section name.

Only distinctive, section-matching hits are included. Generic short
anchors and mismatched-section matches are intentionally excluded.
A public symbol must belong to the hit's RUNTIME_FUNCTION or begin within
0x1000 bytes before that function fragment. Other nearest-symbol results
remain unresolved in the JSON `excluded` list. No row proves a triggering
predicate or live hit.

| Subpattern | Kernel file offset | RVA | Rule section | Size | Public symbol | Offset |
|---:|---:|---:|---|---:|---|---:|
| 1 | `0x23E3AB` | `0x2EA1AB` | `.text` | 14 | `MiDeleteFinalPageTables` | `0xEF` |
| 4 | `0x651AD4` | `0x6FDCD4` | `PAGE` | 23 | `MmCreateProcessAddressSpace` | `0x0` |
| 6 | `0x85EF08` | `0x90B108` | `PAGE` | 15 | `PspProcessRundownWorker` | `0x68` |
| 6 | `0x85EF82` | `0x90B182` | `PAGE` | 15 | `PspProcessRundownWorkerSingle` | `0x32` |
| 13 | `0x6B7CA5` | `0x763EA5` | `PAGE` | 13 | `HalGetAdapterV2` | `0x155` |
| 16 | `0x4E66E8` | `0x5924E8` | `.text` | 18 | `RtlDecompressBufferXpressLzProgress` | `0x0` |
| 22 | `0x465B24` | `0x511924` | `.text` | 32 | `KdpReport` | `0x0` |
| 23 | `0x908428` | `0x9B5228` | `PAGEKD` | 9 | `KdInitSystem` | `0xC8` |
| 26 | `0x8855DE` | `0x9317DE` | `PAGE` | 9 | `WmipFindSMBiosStructure` | `0x76` |
| 27 | `0x6CE08E` | `0x77A28E` | `PAGE` | 9 | `PopUpdateSmbiosData` | `0x1E` |
| 31 | `0x4181F3` | `0x4C3FF3` | `.text` | 10 | `HalpEfiBugCheckAddPagesCallback` | `0xB3` |
| 34 | `0x46B3AA` | `0x5171AA` | `.text` | 10 | `KeBugCheck2` | `0x79A` |
| 35 | `0x2CD0B0` | `0x378EB0` | `.text` | 17 | `KiGetInterruptObjectAddress` | `0x0` |
| 36 | `0x5EF240` | `0x69B440` | `PAGE` | 26 | `PnpGetSystemPdoList` | `0x0` |
| 38 | `0x7F6698` | `0x8A2898` | `PAGE` | 11 | `PpResetProblemDevices` | `0x38` |
| 40 | `0x46BA95` | `0x517895` | `.text` | 9 | `KeDeregisterBugCheckCallback` | `0x75` |
| 41 | `0x456DDB` | `0x502BDB` | `.text` | 13 | `IoWriteCrashDump` | `0x28B` |

Reproduce: `python extract/map_signature_symbols.py`.
Machine-readable output: `extract/signature_symbol_map.json`.
