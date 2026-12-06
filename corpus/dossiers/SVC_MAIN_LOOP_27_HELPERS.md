# svc.exe main-loop body - 27 helper enumeration (Stage 104)

Service body span: `0x425570..0x428150` (0x2be0 bytes)
- Direct `E8 rel32` call sites: **179**
- Distinct callee targets: **27**
- Pipeline-stage handlers (Stage 82): **13**
- Non-pipeline helpers (this stage): **14** (CRT=10, telemetry=0, SCM=0, custom=4)
- Largest helper: `0x40a9c0` (ID_COMPOSER_SEH, size=1965 bytes)

## 27 helpers - class / call-count / size

| fn_va | label | class | role | calls-in-body | size (bytes) | insns | last insn |
|-------|-------|-------|------|---------------|--------------|-------|-----------|
| `0x0044c724` | CRT_FREE | pipeline_stage | CLEANUP | 40 | 14 | 7 | `ret` |
| `0x0044c6f4` | CRT_NEW | pipeline_stage | ALLOCATE | 22 | 5 | 3 | `jmp 0x44c706` |
| `0x004049e0` | STR_ASSIGN | pipeline_stage | COPY | 17 | 218 | 78 | `call 0x495efa` |
| `0x00402b50` | STR_COPY | pipeline_stage | COPY | 12 | 201 | 72 | `call 0x495efa` |
| `0x00485720` | MEMCPY | pipeline_stage | COPY | 11 | 1101 | 333 | `jmp 0x485b70` |
| `0x00414430` | VSNPRINTF | pipeline_stage | FORMAT | 4 | 110 | 44 | `call 0x44c771` |
| `0x004139f0` | VEC34 | pipeline_stage | VECTOR_INSERT | 3 | 372 | 121 | `ret ` |
| `0x00416d10` | HMAP_INS | pipeline_stage | MAP_INSERT | 2 | 436 | 137 | `ret ` |
| `0x00428150` | COMPOSITE | pipeline_stage | COMPOSITE | 2 | 348 | 112 | `ret ` |
| `0x00428c30` | LIST34_INS | pipeline_stage | VECTOR_INSERT | 2 | 905 | 250 | `call 0x495efa` |
| `0x0040a2a0` | LOGGER | pipeline_stage | LOG | 1 | 1815 | 507 | `ret ` |
| `0x00413440` | DISPATCHER_24 | pipeline_stage | DISPATCH | 1 | 962 | 199 | `call 0x44c771` |
| `0x00428fc0` | LIST38_INS | pipeline_stage | VECTOR_INSERT | 1 | 1092 | 297 | `ret ` |
| `0x00402c20` | STR_DTOR | crt_helper | DESTROY | 32 | 107 | 36 | `call 0x495efa` |
| `0x00405820` | STR_TOO_LONG | crt_helper | THROW | 11 | 13 | 4 | `call 0x45160f` |
| `0x00404fa0` | TWO_STR_DTOR | crt_helper | DESTROY | 3 | 179 | 57 | `call 0x495efa` |
| `0x00495efa` | FAST_FAIL | crt_helper | FAIL_FAST | 3 | 52 | 20 | `ret` |
| `0x00408580` | REC4_DTOR | crt_helper | DESTROY | 2 | 520 | 139 | `call 0x495efa` |
| `0x00412bc0` | VEC34_DTOR_A | crt_helper | DESTROY | 2 | 211 | 68 | `call 0x495efa` |
| `0x0040cfd0` | REC_DTOR | crt_helper | DESTROY | 1 | 182 | 57 | `call 0x495efa` |
| `0x00412ca0` | VEC_DTOR_C | crt_helper | DESTROY | 1 | 138 | 47 | `call 0x495efa` |
| `0x004282b0` | VEC34_DTOR_B | crt_helper | DESTROY | 1 | 139 | 47 | `call 0x495efa` |
| `0x00428340` | VEC50_DTOR | crt_helper | DESTROY | 1 | 139 | 47 | `call 0x495efa` |
| `0x00407a00` | RECORD_BUILDER | custom_service | CUSTOM | 1 | 1884 | 488 | `ret ` |
| `0x0040a9c0` | ID_COMPOSER_SEH | custom_service | CUSTOM | 1 | 1965 | 555 | `ret ` |
| `0x0040ffd0` | MAP_PROBE_SEH | custom_service | CUSTOM | 1 | 489 | 150 | `call 0x44c771` |
| `0x004128b0` | TLV_PARSER_SEH | custom_service | CUSTOM | 1 | 772 | 239 | `ret ` |

## Beyond-pipeline helpers - role / purpose

The following 14 helpers are called from the service body but are not part of the 13-stage per-record pipeline identified in Stage 82. They fall into two groups:

### CRT / runtime helpers (10)

MSVC-emitted leaf-ish stubs: all describe object lifecycle (construction / destruction / error throw) rather than anti-cheat policy. They dominate the 14 extras numerically because every pipeline stage composes and tears down SSO strings, aggregate records, and element vectors.

| fn_va | label | calls | size | detail |
|-------|-------|-------|------|--------|
| `0x00402c20` | STR_DTOR | 32 | 107 | std::string::~string (SSO-aware), frees heap buffer when cap>=0x10 |
| `0x00405820` | STR_TOO_LONG | 11 | 13 | std::length_error throw stub ("string too long") |
| `0x00404fa0` | TWO_STR_DTOR | 3 | 179 | aggregate dtor: clears two SSO std::string fields at [+0x14] and [+0x2c] |
| `0x00495efa` | FAST_FAIL | 3 | 52 | __fastfail stub (IsProcessorFeaturePresent #23 + int 0x29) |
| `0x00408580` | REC4_DTOR | 2 | 520 | aggregate dtor: tears down 4 SSO strings at offsets 0xE4..0xF8 of a bigger record |
| `0x00412bc0` | VEC34_DTOR_A | 2 | 211 | std::vector<T34>::~vector - stride-0x34 loop calling element dtor at 0x405710 |
| `0x0040cfd0` | REC_DTOR | 1 | 182 | aggregate dtor: clears string fields at [+0x20] and [+0x34] of a record |
| `0x00412ca0` | VEC_DTOR_C | 1 | 138 | std::vector<T>::~vector third stride variant |
| `0x004282b0` | VEC34_DTOR_B | 1 | 139 | std::vector<T34>::~vector variant - stride-0x34 loop calling element dtor at 0x405710 |
| `0x00428340` | VEC50_DTOR | 1 | 139 | std::vector<T50>::~vector - stride-0x50 loop calling element dtor at 0x40cfd0 |

### Custom svc helpers (4)

These are svc business-logic helpers (large, SEH-wrapped, or IAT-touching) that implement actual anti-cheat work-item plumbing. They are called a handful of times each (unlike the CRT helpers which fire dozens of times per iteration).

| fn_va | label | calls | size | detail |
|-------|-------|-------|------|--------|
| `0x00407a00` | RECORD_BUILDER | 1 | 1884 | large record-build routine: allocates ~0x130 stack frame, zeros multiple SSO strings, calls GetSystemTimeAsFileTime for timestamp, then invokes cleanup helper 0x408580 - prepares a work-item record |
| `0x0040a9c0` | ID_COMPOSER_SEH | 1 | 1965 | SEH-wrapped (fs:[0] = 0x40d5b0) composite builder - walks a stride-0x50 vector dtor-ing elements, then formats "%s:%X:%X" via 0x417ff0 to compose a case/event identifier string under __try/__except |
| `0x0040ffd0` | MAP_PROBE_SEH | 1 | 489 | cookie-protected hashmap probe (xor ebp with [0x4d2340]) on buckets at 0x4d2070/0x4d2084/0x4d2088 - resolves a key via 0x405830 under SEH |
| `0x004128b0` | TLV_PARSER_SEH | 1 | 772 | SEH-wrapped (fs:[0] = 0x413cd0) parser helper - decodes an SSO buffer via 0x4101c0, branches on result flag, then performs record stitching work |

No SCM / registry / file-I/O wrapper or dedicated telemetry helper appears outside the pipeline: all SCM dispatch happens in the outer service harness (see SVC_SCM_*.md), and the single telemetry sink `LOGGER @ 0x40a2a0` is included inside the pipeline.

## Full fan-out matrix - every call site in `0x425570..0x428150`

| # | site VA | callee VA | label | class |
|---|---------|-----------|-------|-------|
| 1 | `0x004256a2` | `0x00407a00` | RECORD_BUILDER | custom_service |
| 2 | `0x004256e5` | `0x0040ffd0` | MAP_PROBE_SEH | custom_service |
| 3 | `0x00425714` | `0x00416d10` | HMAP_INS | pipeline_stage |
| 4 | `0x00425777` | `0x0040a9c0` | ID_COMPOSER_SEH | custom_service |
| 5 | `0x004257ae` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 6 | `0x004257ea` | `0x00416d10` | HMAP_INS | pipeline_stage |
| 7 | `0x00425813` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 8 | `0x004258bd` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 9 | `0x004258fd` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 10 | `0x00425929` | `0x00485720` | MEMCPY | pipeline_stage |
| 11 | `0x00425947` | `0x00402b50` | STR_COPY | pipeline_stage |
| 12 | `0x0042597d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 13 | `0x00425a2d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 14 | `0x00425a6d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 15 | `0x00425a99` | `0x00485720` | MEMCPY | pipeline_stage |
| 16 | `0x00425ab7` | `0x00402b50` | STR_COPY | pipeline_stage |
| 17 | `0x00425aed` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 18 | `0x00425b22` | `0x00428150` | COMPOSITE | pipeline_stage |
| 19 | `0x00425b49` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 20 | `0x00425bed` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 21 | `0x00425c2d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 22 | `0x00425c59` | `0x00485720` | MEMCPY | pipeline_stage |
| 23 | `0x00425c77` | `0x00402b50` | STR_COPY | pipeline_stage |
| 24 | `0x00425cad` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 25 | `0x00425d5d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 26 | `0x00425d9d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 27 | `0x00425dc9` | `0x00485720` | MEMCPY | pipeline_stage |
| 28 | `0x00425de7` | `0x00402b50` | STR_COPY | pipeline_stage |
| 29 | `0x00425e1d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 30 | `0x00425ecd` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 31 | `0x00425f0d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 32 | `0x00425f39` | `0x00485720` | MEMCPY | pipeline_stage |
| 33 | `0x00425f57` | `0x00402b50` | STR_COPY | pipeline_stage |
| 34 | `0x00425f8d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 35 | `0x00425fdc` | `0x00414430` | VSNPRINTF | pipeline_stage |
| 36 | `0x00426000` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 37 | `0x0042609d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 38 | `0x004260dd` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 39 | `0x00426109` | `0x00485720` | MEMCPY | pipeline_stage |
| 40 | `0x00426127` | `0x00402b50` | STR_COPY | pipeline_stage |
| 41 | `0x0042615d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 42 | `0x004261a2` | `0x00414430` | VSNPRINTF | pipeline_stage |
| 43 | `0x004261c6` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 44 | `0x0042626d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 45 | `0x004262ad` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 46 | `0x004262d9` | `0x00485720` | MEMCPY | pipeline_stage |
| 47 | `0x004262f7` | `0x00402b50` | STR_COPY | pipeline_stage |
| 48 | `0x0042632d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 49 | `0x00426372` | `0x00414430` | VSNPRINTF | pipeline_stage |
| 50 | `0x00426396` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 51 | `0x0042643d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 52 | `0x0042647d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 53 | `0x004264a9` | `0x00485720` | MEMCPY | pipeline_stage |
| 54 | `0x004264c7` | `0x00402b50` | STR_COPY | pipeline_stage |
| 55 | `0x004264fd` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 56 | `0x00426542` | `0x00414430` | VSNPRINTF | pipeline_stage |
| 57 | `0x00426566` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 58 | `0x0042660d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 59 | `0x0042664d` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 60 | `0x00426679` | `0x00485720` | MEMCPY | pipeline_stage |
| 61 | `0x00426697` | `0x00402b50` | STR_COPY | pipeline_stage |
| 62 | `0x004266ed` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 63 | `0x0042671c` | `0x00428150` | COMPOSITE | pipeline_stage |
| 64 | `0x00426779` | `0x004139f0` | VEC34 | pipeline_stage |
| 65 | `0x004267a8` | `0x00413440` | DISPATCHER_24 | pipeline_stage |
| 66 | `0x004267fb` | `0x004139f0` | VEC34 | pipeline_stage |
| 67 | `0x00426831` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 68 | `0x0042688a` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 69 | `0x004268fc` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 70 | `0x00426927` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 71 | `0x00426993` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 72 | `0x00426a3b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 73 | `0x00426a7b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 74 | `0x00426abb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 75 | `0x00426afb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 76 | `0x00426b3b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 77 | `0x00426b7b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 78 | `0x00426bbb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 79 | `0x00426bfb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 80 | `0x00426c3b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 81 | `0x00426c7b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 82 | `0x00426cbb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 83 | `0x00426cfb` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 84 | `0x00426d3b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 85 | `0x00426d7b` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 86 | `0x00426db8` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 87 | `0x00426e19` | `0x0040a2a0` | LOGGER | pipeline_stage |
| 88 | `0x00426e3d` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 89 | `0x00426ed1` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 90 | `0x00426efd` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 91 | `0x00426f29` | `0x00485720` | MEMCPY | pipeline_stage |
| 92 | `0x00426f47` | `0x00402b50` | STR_COPY | pipeline_stage |
| 93 | `0x00426ff6` | `0x00428c30` | LIST34_INS | pipeline_stage |
| 94 | `0x00427039` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 95 | `0x00427096` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 96 | `0x004270ee` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 97 | `0x00427114` | `0x004049e0` | STR_ASSIGN | pipeline_stage |
| 98 | `0x004271a2` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 99 | `0x004271ce` | `0x0044c6f4` | CRT_NEW | pipeline_stage |
| 100 | `0x004271fa` | `0x00485720` | MEMCPY | pipeline_stage |
| 101 | `0x00427218` | `0x00402b50` | STR_COPY | pipeline_stage |
| 102 | `0x004272c7` | `0x00428c30` | LIST34_INS | pipeline_stage |
| 103 | `0x0042730a` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 104 | `0x00427366` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 105 | `0x004273be` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 106 | `0x004273ee` | `0x00402b50` | STR_COPY | pipeline_stage |
| 107 | `0x00427447` | `0x004139f0` | VEC34 | pipeline_stage |
| 108 | `0x00427470` | `0x00428fc0` | LIST38_INS | pipeline_stage |
| 109 | `0x004274b3` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 110 | `0x0042750e` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 111 | `0x00427547` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 112 | `0x004275a0` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 113 | `0x00427622` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 114 | `0x0042767c` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 115 | `0x004276c5` | `0x00495efa` | FAST_FAIL | crt_helper |
| 116 | `0x004276e3` | `0x0040cfd0` | REC_DTOR | crt_helper |
| 117 | `0x0042771d` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 118 | `0x0042775d` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 119 | `0x00427782` | `0x004128b0` | TLV_PARSER_SEH | custom_service |
| 120 | `0x004277a2` | `0x00412bc0` | VEC34_DTOR_A | crt_helper |
| 121 | `0x004277da` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 122 | `0x004277e5` | `0x00408580` | REC4_DTOR | crt_helper |
| 123 | `0x0042780f` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 124 | `0x0042782b` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 125 | `0x00427847` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 126 | `0x00427863` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 127 | `0x00427879` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 128 | `0x0042788f` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 129 | `0x004278a5` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 130 | `0x004278bb` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 131 | `0x004278d7` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 132 | `0x004278e6` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 133 | `0x004278f5` | `0x00405820` | STR_TOO_LONG | crt_helper |
| 134 | `0x00427913` | `0x004282b0` | VEC34_DTOR_B | crt_helper |
| 135 | `0x00427947` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 136 | `0x004279af` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 137 | `0x00427a29` | `0x00495efa` | FAST_FAIL | crt_helper |
| 138 | `0x00427a49` | `0x00402c20` | STR_DTOR | crt_helper |
| 139 | `0x00427a7c` | `0x00402c20` | STR_DTOR | crt_helper |
| 140 | `0x00427aaf` | `0x00402c20` | STR_DTOR | crt_helper |
| 141 | `0x00427adc` | `0x00402c20` | STR_DTOR | crt_helper |
| 142 | `0x00427b0f` | `0x00402c20` | STR_DTOR | crt_helper |
| 143 | `0x00427b3c` | `0x00402c20` | STR_DTOR | crt_helper |
| 144 | `0x00427b6f` | `0x00402c20` | STR_DTOR | crt_helper |
| 145 | `0x00427b9c` | `0x00402c20` | STR_DTOR | crt_helper |
| 146 | `0x00427bcf` | `0x00402c20` | STR_DTOR | crt_helper |
| 147 | `0x00427bfc` | `0x00402c20` | STR_DTOR | crt_helper |
| 148 | `0x00427c2c` | `0x00402c20` | STR_DTOR | crt_helper |
| 149 | `0x00427c5c` | `0x00402c20` | STR_DTOR | crt_helper |
| 150 | `0x00427c8f` | `0x00402c20` | STR_DTOR | crt_helper |
| 151 | `0x00427cbc` | `0x00402c20` | STR_DTOR | crt_helper |
| 152 | `0x00427ce9` | `0x00402c20` | STR_DTOR | crt_helper |
| 153 | `0x00427d3f` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 154 | `0x00427d93` | `0x0044c724` | CRT_FREE | pipeline_stage |
| 155 | `0x00427de9` | `0x00495efa` | FAST_FAIL | crt_helper |
| 156 | `0x00427e06` | `0x00404fa0` | TWO_STR_DTOR | crt_helper |
| 157 | `0x00427e23` | `0x00402c20` | STR_DTOR | crt_helper |
| 158 | `0x00427e46` | `0x00404fa0` | TWO_STR_DTOR | crt_helper |
| 159 | `0x00427e63` | `0x00402c20` | STR_DTOR | crt_helper |
| 160 | `0x00427e83` | `0x00402c20` | STR_DTOR | crt_helper |
| 161 | `0x00427ea6` | `0x00404fa0` | TWO_STR_DTOR | crt_helper |
| 162 | `0x00427eb1` | `0x00412bc0` | VEC34_DTOR_A | crt_helper |
| 163 | `0x00427ed6` | `0x00402c20` | STR_DTOR | crt_helper |
| 164 | `0x00427ef3` | `0x00412ca0` | VEC_DTOR_C | crt_helper |
| 165 | `0x00427efe` | `0x00408580` | REC4_DTOR | crt_helper |
| 166 | `0x00427f28` | `0x00402c20` | STR_DTOR | crt_helper |
| 167 | `0x00427f58` | `0x00402c20` | STR_DTOR | crt_helper |
| 168 | `0x00427f88` | `0x00402c20` | STR_DTOR | crt_helper |
| 169 | `0x00427fb8` | `0x00402c20` | STR_DTOR | crt_helper |
| 170 | `0x00427fe8` | `0x00402c20` | STR_DTOR | crt_helper |
| 171 | `0x00428018` | `0x00402c20` | STR_DTOR | crt_helper |
| 172 | `0x00428048` | `0x00402c20` | STR_DTOR | crt_helper |
| 173 | `0x00428078` | `0x00402c20` | STR_DTOR | crt_helper |
| 174 | `0x004280a8` | `0x00402c20` | STR_DTOR | crt_helper |
| 175 | `0x004280d6` | `0x00402c20` | STR_DTOR | crt_helper |
| 176 | `0x004280f6` | `0x00402c20` | STR_DTOR | crt_helper |
| 177 | `0x00428116` | `0x00402c20` | STR_DTOR | crt_helper |
| 178 | `0x00428136` | `0x00428340` | VEC50_DTOR | crt_helper |
| 179 | `0x00428141` | `0x00402c20` | STR_DTOR | crt_helper |

## Per-helper call-site list

### `0x0044c724` CRT_FREE (pipeline_stage, 40 calls)

Call sites in body: `0x004257ae`, `0x00426831`, `0x0042688a`, `0x004268fc`, `0x00426927`, `0x00426993`, `0x00426a3b`, `0x00426a7b`, `0x00426abb`, `0x00426afb`, `0x00426b3b`, `0x00426b7b`, `0x00426bbb`, `0x00426bfb`, `0x00426c3b`, `0x00426c7b`, `0x00426cbb`, `0x00426cfb`, `0x00426d3b`, `0x00426d7b`, `0x00426db8`, `0x00427039`, `0x00427096`, `0x004270ee`, `0x0042730a`, `0x00427366`, `0x004273be`, `0x004274b3`, `0x0042750e`, `0x00427547`, `0x004275a0`, `0x00427622`, `0x0042767c`, `0x0042771d`, `0x0042775d`, `0x004277da`, `0x00427947`, `0x004279af`, `0x00427d3f`, `0x00427d93`

### `0x0044c6f4` CRT_NEW (pipeline_stage, 22 calls)

Call sites in body: `0x004258bd`, `0x004258fd`, `0x00425a2d`, `0x00425a6d`, `0x00425bed`, `0x00425c2d`, `0x00425d5d`, `0x00425d9d`, `0x00425ecd`, `0x00425f0d`, `0x0042609d`, `0x004260dd`, `0x0042626d`, `0x004262ad`, `0x0042643d`, `0x0042647d`, `0x0042660d`, `0x0042664d`, `0x00426ed1`, `0x00426efd`, `0x004271a2`, `0x004271ce`

### `0x004049e0` STR_ASSIGN (pipeline_stage, 17 calls)

Call sites in body: `0x00425813`, `0x0042597d`, `0x00425aed`, `0x00425b49`, `0x00425cad`, `0x00425e1d`, `0x00425f8d`, `0x00426000`, `0x0042615d`, `0x004261c6`, `0x0042632d`, `0x00426396`, `0x004264fd`, `0x00426566`, `0x004266ed`, `0x00426e3d`, `0x00427114`

### `0x00402b50` STR_COPY (pipeline_stage, 12 calls)

Call sites in body: `0x00425947`, `0x00425ab7`, `0x00425c77`, `0x00425de7`, `0x00425f57`, `0x00426127`, `0x004262f7`, `0x004264c7`, `0x00426697`, `0x00426f47`, `0x00427218`, `0x004273ee`

### `0x00485720` MEMCPY (pipeline_stage, 11 calls)

Call sites in body: `0x00425929`, `0x00425a99`, `0x00425c59`, `0x00425dc9`, `0x00425f39`, `0x00426109`, `0x004262d9`, `0x004264a9`, `0x00426679`, `0x00426f29`, `0x004271fa`

### `0x00414430` VSNPRINTF (pipeline_stage, 4 calls)

Call sites in body: `0x00425fdc`, `0x004261a2`, `0x00426372`, `0x00426542`

### `0x004139f0` VEC34 (pipeline_stage, 3 calls)

Call sites in body: `0x00426779`, `0x004267fb`, `0x00427447`

### `0x00416d10` HMAP_INS (pipeline_stage, 2 calls)

Call sites in body: `0x00425714`, `0x004257ea`

### `0x00428150` COMPOSITE (pipeline_stage, 2 calls)

Call sites in body: `0x00425b22`, `0x0042671c`

### `0x00428c30` LIST34_INS (pipeline_stage, 2 calls)

Call sites in body: `0x00426ff6`, `0x004272c7`

### `0x0040a2a0` LOGGER (pipeline_stage, 1 calls)

Call sites in body: `0x00426e19`

### `0x00413440` DISPATCHER_24 (pipeline_stage, 1 calls)

Call sites in body: `0x004267a8`

### `0x00428fc0` LIST38_INS (pipeline_stage, 1 calls)

Call sites in body: `0x00427470`

### `0x00402c20` STR_DTOR (crt_helper, 32 calls)

Call sites in body: `0x00427a49`, `0x00427a7c`, `0x00427aaf`, `0x00427adc`, `0x00427b0f`, `0x00427b3c`, `0x00427b6f`, `0x00427b9c`, `0x00427bcf`, `0x00427bfc`, `0x00427c2c`, `0x00427c5c`, `0x00427c8f`, `0x00427cbc`, `0x00427ce9`, `0x00427e23`, `0x00427e63`, `0x00427e83`, `0x00427ed6`, `0x00427f28`, `0x00427f58`, `0x00427f88`, `0x00427fb8`, `0x00427fe8`, `0x00428018`, `0x00428048`, `0x00428078`, `0x004280a8`, `0x004280d6`, `0x004280f6`, `0x00428116`, `0x00428141`

### `0x00405820` STR_TOO_LONG (crt_helper, 11 calls)

Call sites in body: `0x0042780f`, `0x0042782b`, `0x00427847`, `0x00427863`, `0x00427879`, `0x0042788f`, `0x004278a5`, `0x004278bb`, `0x004278d7`, `0x004278e6`, `0x004278f5`

### `0x00404fa0` TWO_STR_DTOR (crt_helper, 3 calls)

Call sites in body: `0x00427e06`, `0x00427e46`, `0x00427ea6`

### `0x00495efa` FAST_FAIL (crt_helper, 3 calls)

Call sites in body: `0x004276c5`, `0x00427a29`, `0x00427de9`

### `0x00408580` REC4_DTOR (crt_helper, 2 calls)

Call sites in body: `0x004277e5`, `0x00427efe`

### `0x00412bc0` VEC34_DTOR_A (crt_helper, 2 calls)

Call sites in body: `0x004277a2`, `0x00427eb1`

### `0x0040cfd0` REC_DTOR (crt_helper, 1 calls)

Call sites in body: `0x004276e3`

### `0x00412ca0` VEC_DTOR_C (crt_helper, 1 calls)

Call sites in body: `0x00427ef3`

### `0x004282b0` VEC34_DTOR_B (crt_helper, 1 calls)

Call sites in body: `0x00427913`

### `0x00428340` VEC50_DTOR (crt_helper, 1 calls)

Call sites in body: `0x00428136`

### `0x00407a00` RECORD_BUILDER (custom_service, 1 calls)

Call sites in body: `0x004256a2`

### `0x0040a9c0` ID_COMPOSER_SEH (custom_service, 1 calls)

Call sites in body: `0x00425777`

### `0x0040ffd0` MAP_PROBE_SEH (custom_service, 1 calls)

Call sites in body: `0x004256e5`

### `0x004128b0` TLV_PARSER_SEH (custom_service, 1 calls)

Call sites in body: `0x00427782`

## Counts

- helpers_total: 27
- crt_helpers: 10
- pipeline_helpers: 13
- telemetry_helpers: 0
- scm_helpers: 0
- custom_service_helpers: 4
- total_call_sites: 179
- largest_helper_fn: 0x40a9c0 (ID_COMPOSER_SEH, 1965 bytes)
