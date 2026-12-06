# EAC driver - VMP opcode classes by normalized body shape

Byte-verified: normalize K1/K2/K3 immediates to zero, group by MD5.

- Total handlers scanned: 13841
- Unique body shapes (= distinct VM opcodes): **336**

## Opcode class distribution

| Normalized-body hash | Handler count | Body size | Sample VA |
|---|---|---|---|
| `8431868b58c78b56` | 8332 | 65 B | `0x14000ad87` |
| `09f7d47a3cf74582` | 1379 | 83 B | `0x14000aedd` |
| `1d7ddf56d612d62d` | 940 | 65 B | `0x140010787` |
| `a3cbbb1ba9bd16ac` | 854 | 65 B | `0x14000ee06` |
| `74f04ab16549dd93` | 444 | 65 B | `0x14000b8dc` |
| `bc4b8cf900340485` | 415 | 119 B | `0x14000af5b` |
| `e4e24630e26bdbcf` | 234 | 83 B | `0x14000b7d7` |
| `9a389ab764a02871` | 200 | 101 B | `0x14000f00e` |
| `7e9fd9eeb07f3317` | 160 | 83 B | `0x140018fe1` |
| `250a482fb10c4384` | 154 | 101 B | `0x14000f788` |
| `7c6324e339848e67` | 98 | 65 B | `0x14001ec48` |
| `cfcf5104311f2a2b` | 76 | 145 B | `0x14000b39a` |
| `1648e95e579f480a` | 61 | 127 B | `0x14003ab06` |
| `a0b8ea2a0cac3c55` | 35 | 106 B | `0x140015ca0` |
| `e232aaecd5a845b5` | 33 | 65 B | `0x140047d57` |
| `bab465fe7b51eef4` | 23 | 124 B | `0x14004372f` |
| `782ca83baefffa9e` | 13 | 65 B | `0x140039c9b` |
| `39fd7a2b667011cc` | 13 | 65 B | `0x1400a7a17` |
| `b197ea1d256d9e5d` | 12 | 124 B | `0x1400101fd` |
| `e3e51184c2e3677f` | 10 | 65 B | `0x14132114f` |
| `d4e6ab3fcf88ab69` | 6 | 94 B | `0x14005faf5` |
| `b0b0d56faa2eafca` | 6 | 127 B | `0x1410e3ad5` |
| `b29a6d06efcd8d9c` | 5 | 65 B | `0x1400bf8d6` |
| `a630e55497f59996` | 5 | 111 B | `0x140f3f695` |
| `be5d109b50812f6d` | 4 | 106 B | `0x141541f14` |
| `33f6200eee03dcba` | 3 | 65 B | `0x1400d469d` |
| `841b0ee8a05beb1e` | 3 | 81 B | `0x141f3e58e` |
| `9c36b2b257f2113f` | 3 | 81 B | `0x1424f77e0` |
| `f6bcfc092b7a7252` | 2 | 119 B | `0x1400becd0` |
| `45a5de6d1ffb2f7e` | 2 | 107 B | `0x1400d56e0` |
| `c25bf95c2c70bfef` | 2 | 65 B | `0x1401ca795` |
| `c1145e50b1cc64e0` | 2 | 65 B | `0x1401dce00` |
| `c69ffd7446207595` | 2 | 124 B | `0x14100f388` |
| `5c6f417d2fed78f8` | 2 | 142 B | `0x141103f48` |
| `2e65fd2c50dc2426` | 2 | 121 B | `0x141623f70` |
| `8c590bec3295e3d4` | 2 | 111 B | `0x14166178a` |
| `65260cfdadee0998` | 2 | 83 B | `0x141c41781` |
| `ae4501b1639ccb17` | 2 | 81 B | `0x142134e16` |
| `c2141dda2cb59462` | 2 | 101 B | `0x142243b96` |
| `78fc2f96dff890a0` | 2 | 81 B | `0x14283925f` |
| `50d75e6a985b14e1` | 1 | 113 B | `0x14000b82a` |
| `e1509ea9756a8c2d` | 1 | 74 B | `0x1400128e4` |
| `f5ddfad5b0c79fdf` | 1 | 110 B | `0x140016386` |
| `3fda06b543811511` | 1 | 81 B | `0x140016bb8` |
| `72ef23eb8437126d` | 1 | 113 B | `0x140018656` |
| `e1611d294e4c8b02` | 1 | 81 B | `0x14001e44f` |
| `047c007341893692` | 1 | 140 B | `0x14003b095` |
| `cbbb4d3ff49df3e6` | 1 | 113 B | `0x14003b14e` |
| `8eea70a11027102c` | 1 | 84 B | `0x14003b6da` |
| `cf5d567751e5e244` | 1 | 450 B | `0x140045bc1` |
| `bc3b8a0c971fc2af` | 1 | 117 B | `0x140047e08` |
| `7fa0614b55494c2b` | 1 | 260 B | `0x1400496b8` |
| `6bb3881fb157e03e` | 1 | 247 B | `0x14004b068` |
| `721e666fc0aa3268` | 1 | 294 B | `0x14005ec7d` |
| `d0f9c573bc36ee4b` | 1 | 65 B | `0x14005f279` |
| `06a81b233d7ae6a0` | 1 | 416 B | `0x1400737c8` |
| `87944a9cb8c217cc` | 1 | 81 B | `0x140075d2e` |
| `2e00b356f03bf688` | 1 | 117 B | `0x140077170` |
| `a3bb985e79a68dcf` | 1 | 216 B | `0x14007728c` |
| `7c45f80c469014e6` | 1 | 84 B | `0x140080b61` |
