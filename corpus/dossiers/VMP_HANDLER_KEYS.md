# EAC Driver — VMP per-handler key constants

Every primary VMP handler has 2 unique 64-bit key constants loaded via `movabs rcx, K1` + `movabs rdx, K2` in its entry template.

- Handlers with resolvable (K1, K2) pair: **9090**
- Unique K1 values: **9090**
- Unique K2 values: **9090**
- Unique (K1, K2) pairs: **9090**

Both K1 and K2 are individually unique across handlers — no two handlers share either key.

**Semantic role**:
- K1 (loaded into rcx): added to previous VIP → produces new VIP, stored at `[r12]`
- K2 (loaded into rdx): added to previous VIP → stored at `[r12+0x198]` (vector result slot)

**Combined with dispatcher formula** `next_handler_rcx = new_VIP + ctx[0xc0]`, every handler has its OWN encryption of the VIP sequence. Devirtualization requires: (a) running VIP state, (b) per-handler K1/K2, (c) dispatcher offset at ctx[0xc0].

---

## Sample 20 handlers with keys

| Handler VA | K1 | K2 |
|---|---|---|
| `0x14000ad87` | `0x7fe59f46f8a41126` | `0x89df036df5766867` |
| `0x14000aedd` | `0xbbfccf601fe94949` | `0x524ce45482016158` |
| `0x14000af5b` | `0xc6b9839ebe4495e0` | `0x6de35bcb76a2db78` |
| `0x14000b044` | `0x05ca88ff559c91b4` | `0xf9175198c84de3ac` |
| `0x14000b085` | `0x8114403fb0be54b6` | `0xb8d110cf7d8b4291` |
| `0x14000b107` | `0xf885aac937f872a7` | `0x6539fe99d5a178af` |
| `0x14000b15a` | `0xefff746448f17cd1` | `0xd7ceb5b84e9fc4c8` |
| `0x14000b19b` | `0xafe1448c0961f905` | `0x75a06360b10f0cb9` |
| `0x14000b359` | `0xd1b37852a0b279cb` | `0x6846f8998706e8a5` |
| `0x14000b4d9` | `0x7b752a05ed15697e` | `0xf5bc9a72a0a025ba` |
| `0x14000b51a` | `0x58423556622e06e6` | `0x4ff8a7233e5eeebb` |
| `0x14000b55b` | `0x343ffb45761e5c82` | `0x5577c5699174d19f` |
| `0x14000b796` | `0x26daf7bfa0095869` | `0xff21647cd272f61e` |
| `0x14000b89b` | `0xc8a8fd79e6cb1e36` | `0x552c2def805fa8ff` |
| `0x14000b91d` | `0x480795ab4a015a44` | `0x75aa991371f72319` |
| `0x14000b9d5` | `0xafb6ce5d7d3eb479` | `0x2a648a610b969767` |
| `0x14000ba69` | `0xfc1657a726460b34` | `0xfbffb8c8ccf6eb8f` |
| `0x14000e5db` | `0x486220975dd8ad6c` | `0x54ad06b227c57ae9` |
| `0x14000e7c0` | `0x6870afa8a9b3df93` | `0x2b3641d800c17d5a` |
| `0x14000e854` | `0x82a8ad5edd9bb40b` | `0x387fda643b543483` |

**... +9070 more in `extract/primary_handler_keys.json`**
