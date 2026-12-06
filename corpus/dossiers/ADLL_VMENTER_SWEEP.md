# adll VMENTER Candidate Sweep

All 26 scanner candidates were run with the corrected adll dispatcher
layout. Each run records non-stack writes, native returns, and emulator
faults. Synthetic inputs are unchanged; this is a coverage probe, not a
claim that every candidate is naturally reachable.

| VMENTER | VIP steps | Non-stack writes | Blob writes | Native returns | Faults |
|---:|---:|---:|---:|---|---:|
| `0x180003850` | 1 | 0 | 0 | 0x1111111111111111 | 0 |
| `0x180004760` | 2 | 1 | 0 | — | 1 |
| `0x180005E30` | 1 | 0 | 0 | — | 1 |
| `0x1800075A0` | 2 | 300 | 0 | — | 0 |
| `0x180008EF0` | 3 | 0 | 0 | — | 0 |
| `0x180013B20` | 3 | 2 | 0 | — | 0 |
| `0x1800168A0` | 6 | 2 | 0 | 0x7ffffe40 | 0 |
| `0x18001BE50` | 1 | 0 | 0 | — | 1 |
| `0x18001BFF0` | 1 | 300 | 0 | — | 0 |
| `0x180020960` | 1 | 300 | 0 | — | 0 |
| `0x1800545AA` | 20 | 1 | 0 | 0x1, 0x0 | 0 |
| `0x18221B400` | 2 | 2 | 0 | — | 0 |
| `0x18221CE3B` | 19 | 0 | 0 | 0x0, 0x0 | 0 |
| `0x18221D850` | 2 | 3 | 0 | — | 0 |
| `0x18221F6ED` | 34 | 7 | 0 | — | 1 |
| `0x18222083E` | 34 | 7 | 0 | — | 1 |
| `0x1822210A0` | 2 | 3 | 0 | — | 0 |
| `0x182221190` | 2 | 3 | 0 | — | 0 |
| `0x182223386` | 34 | 7 | 0 | — | 1 |
| `0x1822237E0` | 2 | 300 | 0 | — | 0 |
| `0x182223930` | 2 | 3 | 0 | — | 0 |
| `0x182224CD0` | 2 | 2 | 0 | — | 0 |
| `0x18226B490` | 2 | 48 | 0 | — | 1 |
| `0x1822992C0` | 1 | 0 | 0 | — | 0 |
| `0x1822B56C0` | 1 | 0 | 0 | — | 0 |
| `0x1822D96A0` | 2 | 4 | 0 | — | 1 |

Machine output: `extract/adll_vmenter_sweep.json`. Logs: `extract/adll_vmenter_sweep/`.
Reproduce: `python extract/sweep_adll_vmenters.py`.
