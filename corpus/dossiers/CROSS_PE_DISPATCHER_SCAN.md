# EAC Cross-PE Dispatcher-Shape Scan

Generated: 2026-11-23 16:20:03

Byte-shape scan (`e9 rel32 + 49 8b ..` r12-indexed access) across every executable section of every PE.

## Per-PE totals

| binary | total matches | across sections |
|---|---:|---|
| driver | 5,677 | `.text`=943, `(unnamed)`=4734 |
| bdll | 3,006 | `.text`=624, `(unnamed)`=2382 |
| adll | 268 | `.text`=144, `(unnamed)`=124 |
| eossdk | 1,364 | `.text`=1364, `malloc_h`=0, `.rodata`=0 |
| launcher | 315 | `.text`=315 |
| svc | 90 | `.text`=90 |

## Per-section detail (code sections only)

### driver

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 2,602,496 | 943 | 58 | 38 |
| `(unnamed)` | 42,697,728 | 4734 | 187 | 10 |

### bdll

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 2,694,144 | 624 | 28 | 34 |
| `(unnamed)` | 20,975,104 | 2382 | 109 | 13 |

### adll

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 951,808 | 144 | 13 | 13 |
| `(unnamed)` | 926,208 | 124 | 6 | 3 |

### eossdk

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 27,740,672 | 1364 | 92 | 7 |
| `malloc_h` | 2,048 | 0 | 0 | 0 |
| `.rodata` | 2,560 | 0 | 0 | 0 |

### launcher

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 3,030,528 | 315 | 23 | 20 |

### svc

| section | size | matches | clusters | top cluster size |
|---|---:|---:|---:|---:|
| `.text` | 716,800 | 90 | 5 | 26 |

