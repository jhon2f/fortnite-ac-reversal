# EAC Call Graph — every `call` instruction in every PE

Generated: 2026-11-23 13:05:29

Capstone linear-sweep over every exec section of every EAC PE.  Every `call` instruction is recorded as direct / IAT (import-table-indirect) / indirect.

| binary | total calls | direct | IAT-indirect | indirect (reg / mem) |
|---|---:|---:|---:|---:|
| driver | 37,461 | 25,893 | 0 | 11,568 |
| bdll | 18,487 | 17,847 | 0 | 640 |
| adll | 8,614 | 4,346 | 0 | 4,268 |
| eossdk | 128 | 99 | 0 | 29 |
| launcher | 6,916 | 5,600 | 0 | 1,316 |
| svc | 3,939 | 3,145 | 0 | 794 |
| **TOTAL** | **75,545** | **56,930** | **0** | **18,615** |

## driver

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x14038d18e` | 9535 |
| 2 | `0x14038d063` | 9191 |
| 3 | `0x14038d3d8` | 3228 |
| 4 | `0x14038d2b0` | 2865 |
| 5 | `0x1403902ad` | 343 |
| 6 | `0x14038e90f` | 275 |
| 7 | `0x14027bdd0` | 76 |
| 8 | `0x1400053f0` | 41 |
| 9 | `0x140005440` | 36 |
| 10 | `0x14027c200` | 29 |
| 11 | `0x1400054a0` | 27 |
| 12 | `0x1400054f0` | 26 |
| 13 | `0x14027bf40` | 17 |
| 14 | `0x140006100` | 16 |
| 15 | `0x1400055d0` | 13 |
| 16 | `0x140005880` | 13 |
| 17 | `0x1400057d0` | 11 |
| 18 | `0x140006010` | 11 |
| 19 | `0x140006300` | 8 |
| 20 | `0x1400053a0` | 7 |

Full edge list: `CALL_GRAPH_driver.txt`  (37,461 total edges)

## bdll

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x180390039` | 5155 |
| 2 | `0x180390136` | 5025 |
| 3 | `0x180390405` | 1107 |
| 4 | `0x1803902dd` | 1093 |
| 5 | `0x180185f38` | 586 |
| 6 | `0x18014a172` | 276 |
| 7 | `0x180291f30` | 268 |
| 8 | `0x180185a90` | 225 |
| 9 | `0x180019c40` | 223 |
| 10 | `0x1802925d0` | 212 |
| 11 | `0x18014a22c` | 137 |
| 12 | `0x1801bc41a` | 113 |
| 13 | `0x18000fc42` | 111 |
| 14 | `0x18000fb76` | 111 |
| 15 | `0x1803920f4` | 111 |
| 16 | `0x1801a12e7` | 89 |
| 17 | `0x18022df30` | 83 |
| 18 | `0x180198958` | 82 |
| 19 | `0x1801987eb` | 76 |
| 20 | `0x18000570b` | 70 |

Full edge list: `CALL_GRAPH_bdll.txt`  (18,487 total edges)

## adll

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x1800e88a0` | 1217 |
| 2 | `0x18221a000` | 629 |
| 3 | `0x18221a20d` | 629 |
| 4 | `0x1800e8c60` | 609 |
| 5 | `0x18005c622` | 276 |
| 6 | `0x18005c6da` | 137 |
| 7 | `0x1800c8129` | 130 |
| 8 | `0x1800e87c0` | 90 |
| 9 | `0x1800c9920` | 45 |
| 10 | `0x18000ff68` | 42 |
| 11 | `0x18221a733` | 41 |
| 12 | `0x18221a60e` | 41 |
| 13 | `0x18000b510` | 37 |
| 14 | `0x1800e9380` | 32 |
| 15 | `0x18001a8b6` | 31 |
| 16 | `0x18007e72c` | 24 |
| 17 | `0x18002e4e2` | 12 |
| 18 | `0x1800970ba` | 10 |
| 19 | `0x180005bfc` | 10 |
| 20 | `0x1800c8155` | 10 |

Full edge list: `CALL_GRAPH_adll.txt`  (8,614 total edges)

## eossdk

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x180be8640` | 12 |
| 2 | `0x181a6e1c0` | 12 |
| 3 | `0x1800ceaa0` | 10 |
| 4 | `0x180be8660` | 9 |
| 5 | `0x181a6d090` | 7 |
| 6 | `0x1809dbf30` | 5 |
| 7 | `0x1806636a0` | 5 |
| 8 | `0x181a6f586` | 5 |
| 9 | `0x1809dbf10` | 4 |
| 10 | `0x180026bb0` | 4 |
| 11 | `0x181a6f660` | 4 |
| 12 | `0x180002040` | 3 |
| 13 | `0x181a6e1ba` | 2 |
| 14 | `0x180001220` | 2 |
| 15 | `0x181a6e1c6` | 2 |
| 16 | `0x180663d20` | 2 |
| 17 | `0x180663bb0` | 2 |
| 18 | `0x18167dcd0` | 1 |
| 19 | `0x18005c7e0` | 1 |
| 20 | `0x18005c820` | 1 |

Full edge list: `CALL_GRAPH_eossdk.txt`  (128 total edges)

## launcher

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x1400a0588` | 839 |
| 2 | `0x1400a054c` | 416 |
| 3 | `0x1402e3450` | 389 |
| 4 | `0x140004e50` | 372 |
| 5 | `0x1402b8894` | 235 |
| 6 | `0x140021610` | 185 |
| 7 | `0x140005dd0` | 141 |
| 8 | `0x14000e000` | 128 |
| 9 | `0x14000ae80` | 96 |
| 10 | `0x140007200` | 89 |
| 11 | `0x140005d50` | 67 |
| 12 | `0x140006fb0` | 66 |
| 13 | `0x140004d70` | 60 |
| 14 | `0x140023320` | 58 |
| 15 | `0x140006fd0` | 57 |
| 16 | `0x1402a4b84` | 54 |
| 17 | `0x1400167a0` | 45 |
| 18 | `0x14006c980` | 44 |
| 19 | `0x140006e00` | 44 |
| 20 | `0x1400081a0` | 44 |

Full edge list: `CALL_GRAPH_launcher.txt`  (6,916 total edges)

## svc

### Top-20 direct call-target hotspots (VAs called by the most distinct sites)

| rank | target VA | callers |
|---:|---|---:|
| 1 | `0x44c724` | 512 |
| 2 | `0x485720` | 195 |
| 3 | `0x495efa` | 174 |
| 4 | `0x44c6f4` | 147 |
| 5 | `0x402c20` | 141 |
| 6 | `0x404960` | 134 |
| 7 | `0x44c771` | 66 |
| 8 | `0x4049e0` | 61 |
| 9 | `0x434e00` | 59 |
| 10 | `0x405a30` | 55 |
| 11 | `0x405940` | 51 |
| 12 | `0x405820` | 45 |
| 13 | `0x49d3e0` | 42 |
| 14 | `0x40cd10` | 37 |
| 15 | `0x42a590` | 36 |
| 16 | `0x414430` | 35 |
| 17 | `0x402b50` | 34 |
| 18 | `0x405540` | 33 |
| 19 | `0x483ea0` | 29 |
| 20 | `0x40b4b0` | 27 |

Full edge list: `CALL_GRAPH_svc.txt`  (3,939 total edges)

