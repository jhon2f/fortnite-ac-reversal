# adll (C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll) — all functions summary

**Total functions**: 689

## Size distribution

- medium: 351
- small: 146
- large: 129
- huge: 39
- tiny: 24

## Inferred semantic distribution

- obf-arithmetic: 503
- unknown: 127
- leaf-worker: 32
- orchestrator: 17
- hash-or-crypto: 5
- thunk: 3
- tiny-stub: 2

## Known semantic anchors (3):

- `0x1800473a0` — CreateThread call site  (not in pdata)
- `0x18009bcae` — manual-map fn (OpenEventW x3 + OpenFileMappingW + MapViewOfFile)  (not in pdata)
- `0x1800a22aa` (6175B) — SHA-1 impl w/ X.509 chain (6175B)

## Top 40 largest functions

- `0x18007e860` (63331 B) — obf-arithmetic — (unknown)
- `0x18008f1b6` (30718 B) — hash-or-crypto — (unknown)
- `0x180077d06` (26566 B) — obf-arithmetic — (unknown)
- `0x18002e840` (25683 B) — obf-arithmetic — (unknown)
- `0x180034dc0` (25480 B) — obf-arithmetic — (unknown)
- `0x1800126e6` (25017 B) — obf-arithmetic — (unknown)
- `0x1800258d4` (21810 B) — obf-arithmetic — (unknown)
- `0x18009bb6e` (20495 B) — obf-arithmetic — (unknown)
- `0x180097740` (17454 B) — obf-arithmetic — (unknown)
- `0x180066ce2` (15758 B) — obf-arithmetic — (unknown)
- `0x180007c08` (13284 B) — obf-arithmetic — (unknown)
- `0x18001ad28` (12258 B) — obf-arithmetic — (unknown)
- `0x18005d513` (9938 B) — obf-arithmetic — (unknown)
- `0x18000d566` (9187 B) — obf-arithmetic — (unknown)
- `0x1800bdc44` (8391 B) — obf-arithmetic — (unknown)
- `0x18006cbf8` (7785 B) — obf-arithmetic — (unknown)
- `0x1800dc060` (7460 B) — hash-or-crypto — (unknown)
- `0x1800a3d36` (7361 B) — obf-arithmetic — (unknown)
- `0x180060f5a` (6179 B) — obf-arithmetic — (unknown)
- `0x1800a22aa` (6175 B) — obf-arithmetic — SHA-1 impl w/ X.509 chain (6175B)
- `0x18004dd10` (6171 B) — obf-arithmetic — (unknown)
- `0x18006ea61` (5964 B) — obf-arithmetic — (unknown)
- `0x180054f29` (5963 B) — obf-arithmetic — (unknown)
- `0x180063312` (5767 B) — obf-arithmetic — (unknown)
- `0x1800d5580` (5337 B) — unknown — (unknown)
- `0x1800b934e` (5090 B) — obf-arithmetic — (unknown)
- `0x180023676` (5021 B) — obf-arithmetic — (unknown)
- `0x1800d6a60` (4995 B) — unknown — (unknown)
- `0x18006ac00` (4962 B) — obf-arithmetic — (unknown)
- `0x18004a0d7` (4944 B) — hash-or-crypto — (unknown)
- `0x18004511c` (4783 B) — obf-arithmetic — (unknown)
- `0x1800d7e00` (4751 B) — unknown — (unknown)
- `0x180074b3a` (4704 B) — obf-arithmetic — (unknown)
- `0x180048d03` (4580 B) — hash-or-crypto — (unknown)
- `0x1800e2300` (4567 B) — orchestrator — (unknown)
- `0x1800734f8` (4563 B) — obf-arithmetic — (unknown)
- `0x1800d90a0` (4369 B) — unknown — (unknown)
- `0x1800dab20` (4264 B) — orchestrator — (unknown)
- `0x1800c55fe` (4258 B) — obf-arithmetic — (unknown)
- `0x1800afc01` (4053 B) — obf-arithmetic — (unknown)

## Terminal-shape distribution

- ret: 470
- jmp: 141
- unknown: 78
