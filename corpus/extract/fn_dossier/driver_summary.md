# driver (C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys) — all functions summary

**Total functions**: 5602

## Size distribution

- small: 4532
- medium: 712
- large: 250
- tiny: 60
- huge: 48

## Inferred semantic distribution

- leaf-worker: 3570
- obf-arithmetic: 1087
- unknown: 885
- msr-op: 25
- orchestrator: 21
- thunk: 11
- tiny-stub: 2
- hash-or-crypto: 1

## Known semantic anchors (26):

- `0x1400012f0` (222B) — variant writer dispatch
- `0x140001340` — variant writer inner  (not in pdata)
- `0x140004ef0` — TLV telemetry serializer, msg class 0x176  (not in pdata)
- `0x140005360` — write_u8  (not in pdata)
- `0x1400053f0` — write_u32  (not in pdata)
- `0x1400054a0` — bounded write_u32  (not in pdata)
- `0x1400055d0` (470B) — TLV message-type stamper (0x77-entry table)
- `0x140006010` (240B) — bounded write_bytes with /GS
- `0x140006600` (251B) — bounded write_bytes
- `0x14000bb97` (10772B) — RFC1951 inflate decoder (10772 bytes)
- `0x14000da90` — inflate outer loop  (not in pdata)
- `0x14000db50` — inflate inner body  (not in pdata)
- `0x14001c5fc` (703B) — SHA-1 impl (0x2bf bytes)
- `0x1401737ce` (2568B) — SHA-256 instance A (0xa08 bytes)
- `0x140243410` (2549B) — SHA-256 instance B (0x9f5 bytes)
- `0x14027bdd0` (30B) — __security_check_cookie (MSVC /GS)
- `0x14027bf40` (682B) — __memmove_small (MSVC intrinsic)
- `0x14027c408` — __security_init_cookie  (not in pdata)
- `0x14027c438` (44B) — CRT DriverEntry prologue
- `0x14038d063` — VMP context prologue primary (9191 handlers)  (not in pdata)
- `0x14038d18e` — VMP saved-RAX accessor  (not in pdata)
- `0x14038d2b0` — VMP context prologue alternate (2865 handlers)  (not in pdata)
- `0x14038d3bb` — VMP pop-return / PC helper  (not in pdata)
- `0x14038d559` — VMP XMM memcpy loop (16-byte stride)  (not in pdata)
- `0x14038d576` — VMP dispatcher primary (jmp rbx)  (not in pdata)
- `0x14038f00f` — VMP dispatcher alternate (jmp rbx)  (not in pdata)

## Top 40 largest functions

- `0x140385000` (31744 B) — msr-op — (unknown)
- `0x1401ef684` (21002 B) — obf-arithmetic — (unknown)
- `0x1402058f2` (19905 B) — obf-arithmetic — (unknown)
- `0x14020065c` (15594 B) — obf-arithmetic — (unknown)
- `0x1400c7788` (14753 B) — obf-arithmetic — (unknown)
- `0x140026f10` (13503 B) — obf-arithmetic — (unknown)
- `0x140033aa0` (13314 B) — obf-arithmetic — (unknown)
- `0x1401288c4` (12897 B) — obf-arithmetic — (unknown)
- `0x1401fa019` (12205 B) — obf-arithmetic — (unknown)
- `0x140030c9e` (11778 B) — obf-arithmetic — (unknown)
- `0x1401e4eea` (10905 B) — obf-arithmetic — (unknown)
- `0x1401eadcf` (10828 B) — obf-arithmetic — (unknown)
- `0x14000bb97` (10772 B) — obf-arithmetic — RFC1951 inflate decoder (10772 bytes)
- `0x1401236a4` (10744 B) — obf-arithmetic — (unknown)
- `0x14011d6a8` (10632 B) — obf-arithmetic — (unknown)
- `0x14012609c` (10280 B) — obf-arithmetic — (unknown)
- `0x1401b2db2` (10125 B) — obf-arithmetic — (unknown)
- `0x140068ad2` (9537 B) — obf-arithmetic — (unknown)
- `0x14022bf08` (9422 B) — obf-arithmetic — (unknown)
- `0x14002acb8` (7800 B) — obf-arithmetic — (unknown)
- `0x140101398` (7106 B) — obf-arithmetic — (unknown)
- `0x1400ee067` (6666 B) — obf-arithmetic — (unknown)
- `0x1401d9c7d` (6394 B) — obf-arithmetic — (unknown)
- `0x14001fe4e` (6096 B) — obf-arithmetic — (unknown)
- `0x140245448` (5962 B) — obf-arithmetic — (unknown)
- `0x140213286` (5743 B) — obf-arithmetic — (unknown)
- `0x140046024` (5717 B) — obf-arithmetic — (unknown)
- `0x1400c26c2` (5713 B) — obf-arithmetic — (unknown)
- `0x1401c8d7c` (5675 B) — obf-arithmetic — (unknown)
- `0x1400903c6` (5648 B) — obf-arithmetic — (unknown)
- `0x140038566` (5549 B) — obf-arithmetic — (unknown)
- `0x140140bf5` (5342 B) — obf-arithmetic — (unknown)
- `0x14026b9c0` (5337 B) — unknown — (unknown)
- `0x14001b184` (5240 B) — obf-arithmetic — (unknown)
- `0x1400e7799` (5081 B) — obf-arithmetic — (unknown)
- `0x14026cea0` (4995 B) — unknown — (unknown)
- `0x14016a2c3` (4893 B) — obf-arithmetic — (unknown)
- `0x140134d16` (4875 B) — obf-arithmetic — (unknown)
- `0x14026e240` (4751 B) — unknown — (unknown)
- `0x14017bf7e` (4638 B) — obf-arithmetic — (unknown)

## Terminal-shape distribution

- jmp: 4424
- ret: 1072
- unknown: 103
- int3: 3
