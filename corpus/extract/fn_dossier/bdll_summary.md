# bdll (C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll) — all functions summary

**Total functions**: 2894

## Size distribution

- small: 1234
- medium: 1075
- large: 439
- tiny: 88
- huge: 58

## Inferred semantic distribution

- obf-arithmetic: 1682
- leaf-worker: 679
- unknown: 383
- hash-or-crypto: 64
- orchestrator: 56
- thunk: 16
- tiny-stub: 14

## Known semantic anchors (14):

- `0x180004550` — VMP-mutated memcpy wrapper -> 0x180291f30  (not in pdata)
- `0x1800045a0` — VMP memcpy wrapper variant  (not in pdata)
- `0x180007e90` — VMP memcpy wrapper (larger)  (not in pdata)
- `0x18000a9ee` — DllMain stub (returns TRUE)  (not in pdata)
- `0x18000d322` (703B) — SHA-1 impl (0x2bf bytes)
- `0x1800d4ba4` (2566B) — SHA-256 impl (0xa06 bytes)
- `0x18012ecfa` (100B) — bounded memcpy w/ obf preamble -> 0x180291f30
- `0x18023f0b3` (330B) — xxHash64 main (330B)
- `0x18023f2e0` (343B) — xxHash64 variant (343B)
- `0x18023f460` (59B) — xxHash64 short-input (59B)
- `0x18023f49b` (170B) — xxHash64 per-lane (170B)
- `0x18023f545` (42B) — xxHash64 finalize (42B)
- `0x18023f570` (248B) — xxHash64 secondary (248B)
- `0x180291f30` (1645B) — MSVC CRT small memcpy jump table

## Top 40 largest functions

- `0x1800ac576` (105038 B) — obf-arithmetic — (unknown)
- `0x1800f4d14` (21850 B) — obf-arithmetic — (unknown)
- `0x1801ede68` (19151 B) — obf-arithmetic — (unknown)
- `0x18006093e` (17264 B) — obf-arithmetic — (unknown)
- `0x18017cb02` (16819 B) — obf-arithmetic — (unknown)
- `0x18009e832` (14441 B) — obf-arithmetic — (unknown)
- `0x1801119a4` (14274 B) — obf-arithmetic — (unknown)
- `0x1800508bf` (13808 B) — obf-arithmetic — (unknown)
- `0x1800a25a2` (13322 B) — obf-arithmetic — (unknown)
- `0x1800a7792` (13100 B) — obf-arithmetic — (unknown)
- `0x18003d106` (11972 B) — obf-arithmetic — (unknown)
- `0x18008ccd2` (11632 B) — obf-arithmetic — (unknown)
- `0x1801fbe32` (11171 B) — obf-arithmetic — (unknown)
- `0x1801090e0` (10660 B) — obf-arithmetic — (unknown)
- `0x180002e6a` (9750 B) — obf-arithmetic — (unknown)
- `0x18013206c` (9645 B) — obf-arithmetic — (unknown)
- `0x180089f19` (8354 B) — obf-arithmetic — (unknown)
- `0x180126f55` (8008 B) — obf-arithmetic — (unknown)
- `0x180211396` (7715 B) — obf-arithmetic — (unknown)
- `0x180067050` (7184 B) — obf-arithmetic — (unknown)
- `0x1801cc138` (7040 B) — obf-arithmetic — (unknown)
- `0x1801cf9c0` (6463 B) — obf-arithmetic — (unknown)
- `0x1801d461e` (6292 B) — obf-arithmetic — (unknown)
- `0x180135891` (6085 B) — obf-arithmetic — (unknown)
- `0x180032cab` (5934 B) — obf-arithmetic — (unknown)
- `0x18023d2dd` (5830 B) — unknown — (unknown)
- `0x180182e93` (5769 B) — obf-arithmetic — (unknown)
- `0x18000bcfa` (5672 B) — obf-arithmetic — (unknown)
- `0x180077131` (5669 B) — obf-arithmetic — (unknown)
- `0x18005b28a` (5616 B) — obf-arithmetic — (unknown)
- `0x18019dc0c` (5613 B) — obf-arithmetic — (unknown)
- `0x180137c3f` (5542 B) — obf-arithmetic — (unknown)
- `0x18020b772` (5527 B) — obf-arithmetic — (unknown)
- `0x180188356` (5359 B) — obf-arithmetic — (unknown)
- `0x18006500c` (5341 B) — obf-arithmetic — (unknown)
- `0x180283a80` (5341 B) — unknown — (unknown)
- `0x18014097a` (5325 B) — obf-arithmetic — (unknown)
- `0x180195a6d` (5310 B) — obf-arithmetic — (unknown)
- `0x18021e49c` (5138 B) — obf-arithmetic — (unknown)
- `0x18004d8f2` (5097 B) — obf-arithmetic — (unknown)

## Terminal-shape distribution

- ret: 1635
- jmp: 1081
- unknown: 176
- int3: 2
