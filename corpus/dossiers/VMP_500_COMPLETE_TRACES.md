# EAC driver - 500 VMENTER chains fully traced

Each chain dynamically executed via unicorn until natural VMEXIT or 50K limit.

## Aggregate results

- Chains run: 500
- Reached RET (natural VMEXIT): 475 (95.0%)
- Hit MAX_STEPS: 25
- Total instructions: 2,671,186
- Total handler transitions: 1,325
- Total VM slot writes: 16,814

## Natural-exit chain length statistics

- Min: 310 insns
- Max: 46,884 insns
- Median: 1,988 insns
- Mean: 3,394 insns

## Per-chain results (first 100)

| VMENTER | Seed | Insns | Trans | Exit | SlotW | Final VIP | Final primary |
|---|---|---|---|---|---|---|---|
| `0x1403fd6de` | `0xe1bb1da95be7` | 2,731 | 1 | YES | 19 | `0x2c4482559f4f` | `0xa1b173810648` |
| `0x140466eea` | `0xd1f192604e7a` | 1,002 | 1 | YES | 6 | `0xcd94ae5f1d97` | `0xae761fe474c3` |
| `0x140466ce1` | `0xcbdc03f5829f` | 2,798 | 5 | YES | 62 | `0x0` | `0x10000000` |
| `0x1404409cb` | `0xc48b2563a40e` | 1,390 | 2 | YES | 10 | `0x9bfb38c6c0bc` | `0x2a289b789221` |
| `0x14041106b` | `0x5038e210793c` | 1,061 | 1 | YES | 3 | `0xb7d88c127ebc` | `0xea6436128a8d` |
| `0x140431797` | `0xe845d9bd7918` | 1,541 | 1 | YES | 23 | `0xcfd4459cb444` | `0x82fcc8b7c00e` |
| `0x140493f64` | `0x5e2d6cf604f6` | 1,978 | 2 | YES | 49 | `0xc3c3c3c3c3c3` | `0x10000000` |
| `0x1403a2187` | `0x1dfc61098ab0` | 1,770 | 4 | YES | 44 | `0x10000000` | `0xffffffffffff` |
| `0x140466e45` | `0x2f88a9c22198` | 2,531 | 2 | YES | 65 | `0x10000000` | `0xffffffffffff` |
| `0x140498c06` | `0x2a1c7af06771` | 751 | 1 | YES | 26 | `0x590c5ba2e4e8` | `0xc3c3c3c3c3c3` |
| `0x14044b7be` | `0x87564383582c` | 2,325 | 3 | YES | 49 | `0x10000000` | `0xffffffffffff` |
| `0x14041a285` | `0xc550d9538f74` | 1,637 | 2 | YES | 12 | `0x54f457263d70` | `0x92b4bf9ab41e` |
| `0x1403c8b96` | `0x81ed70d0da68` | 2,028 | 3 | YES | 45 | `0x10000000` | `0xffffffffffff` |
| `0x1403c5812` | `0x29785579705e` | 1,430 | 2 | YES | 47 | `0x10000000` | `0xffffffffffff` |
| `0x1403b4124` | `0x30165be7ce10` | 1,178 | 1 | YES | 22 | `0xa5cf0909de6c` | `0x0` |
| `0x14042fecf` | `0x19de447f6aa9` | 1,074 | 1 | YES | 2 | `0xfc49d0077bce` | `0xbfacd6692f47` |
| `0x1403c0ce7` | `0x6a8590f1a3f5` | 7,696 | 3 | YES | 121 | `0x7c8e291cd87d` | `0x2c802ca03fcc` |
| `0x14038de9a` | `0xf239bda45db8` | 3,297 | 3 | YES | 63 | `0x0` | `0x0` |
| `0x14043265c` | `0x7adb6a566222` | 50,000 | 4 | NO | 59 | `0x8068e4b5fb2e` | `0xc8d34167f48e` |
| `0x14041929c` | `0x3f3f4a067d4b` | 50,000 | 3 | NO | 444 | `0x10000000` | `0xffffffffffff` |
| `0x14040ff97` | `0xe4211e20824f` | 3,820 | 2 | YES | 21 | `0xcb083d2aa102` | `0xd4ca49986370` |
| `0x1403c25d9` | `0x6557c2bcc541` | 2,091 | 5 | YES | 25 | `0xae77c0fc1509` | `0xc3c3c3c3c3c3` |
| `0x1403f42da` | `0xda0a95f0a67e` | 1,138 | 2 | YES | 55 | `0x10000000` | `0xffffffffffff` |
| `0x140425eb2` | `0xfbc14881ffb7` | 1,326 | 1 | YES | 16 | `0xd3af068dc7f8` | `0x5d610c0e6add` |
| `0x140482f2f` | `0xa0d9fa18c1e9` | 18,535 | 13 | YES | 171 | `0x9aaf8d07fd3d` | `0x6b248e435102` |
| `0x1403cac6c` | `0x8c10b3d340ab` | 5,933 | 4 | YES | 83 | `0xc3c3c3c3c3c3` | `0x140003dc3` |
| `0x140457ab8` | `0xaa3dd2ad7aef` | 1,145 | 1 | YES | 15 | `0x31671956c426` | `0xdea5f75155e5` |
| `0x14039f5ed` | `0xc0c6dfb98855` | 944 | 2 | YES | 12 | `0x8cb8fc75d942` | `0xd782c4601747` |
| `0x140436bca` | `0xc2d19980efb7` | 2,549 | 3 | YES | 17 | `0x5efbd2f36fae` | `0x64342d70519b` |
| `0x1403d53cc` | `0x2947ff89f875` | 3,271 | 2 | YES | 18 | `0x6b2450061b85` | `0x0` |
| `0x14048ec25` | `0x172535c9147a` | 1,985 | 1 | YES | 11 | `0xc3c2d138137c` | `0xf451d056e87d` |
| `0x1403b343b` | `0x19d3f5d7754b` | 2,461 | 2 | YES | 19 | `0xceedf3390d44` | `0xf2e4e9c91d0b` |
| `0x140498792` | `0x70815fe98066` | 3,616 | 3 | YES | 60 | `0x8eb4e85f6253` | `0x10000000` |
| `0x140498635` | `0xef0c28e04df1` | 1,787 | 2 | YES | 7 | `0xb1dc6536fabe` | `0x905301779fcf` |
| `0x1404138e8` | `0x5f9e3bbc5132` | 833 | 1 | YES | 2 | `0x251774d14ae5` | `0x188ba474fcc6` |
| `0x14048040c` | `0x5dfad0f21d05` | 50,000 | 6 | NO | 142 | `0x7b87a9e343ef` | `0x15e3460226db` |
| `0x1403bc216` | `0xf6edff8584e8` | 2,414 | 1 | YES | 16 | `0xc07692be6a9b` | `0xb4f209415d94` |
| `0x140499309` | `0x583f421f9c32` | 775 | 2 | YES | 2 | `0x75cd26adc9ee` | `0x6d5bbabaab15` |
| `0x1404694dd` | `0x67e61864eb78` | 1,070 | 2 | YES | 2 | `0xf968f0cd74fd` | `0x4b1bfe3cbad5` |
| `0x1403df255` | `0x9444797b8bcd` | 5,567 | 2 | YES | 50 | `0xd6f6ee7d22f0` | `0xe54e7436ca50` |
| `0x140392b74` | `0x590915323c92` | 1,601 | 3 | YES | 108 | `0x16cb34caf67a` | `0xd4c876ca4eff` |
| `0x1404638df` | `0x9dfd947c5688` | 50,000 | 6 | NO | 305 | `0x45f6b18a105a` | `0xe617cabefd4d` |
| `0x14040af64` | `0x2035d47b42f5` | 1,730 | 1 | YES | 2 | `0x164e0008b652` | `0xe65cc7eae589` |
| `0x1403f866d` | `0x8e1a55691b51` | 4,541 | 4 | YES | 23 | `0x9c253d4986b8` | `0xd508a0071fd2` |
| `0x140448591` | `0x9ae1318d24b1` | 3,469 | 3 | YES | 11 | `0x203f4673c189` | `0x68d5d02bcf71` |
| `0x1403b941d` | `0xf35edd17f82b` | 1,692 | 3 | YES | 20 | `0x133803546c2e` | `0xa46882a10215` |
| `0x140444851` | `0x7ea88275c306` | 1,048 | 2 | YES | 5 | `0xf458f2d2b26e` | `0x1403e8984` |
| `0x1403e4675` | `0x8b58b226d8b4` | 50,000 | 1 | NO | 11 | `0x4284bf32bdb8` | `0x25c6de41b888` |
| `0x140478971` | `0x3dec93e40a98` | 1,257 | 2 | YES | 4 | `0xb1d70580b04b` | `0xc1a1c0c05a2b` |
| `0x1403ad6c2` | `0x9e4128a23820` | 2,476 | 2 | YES | 15 | `0x67e61864eb78` | `0x756fc7d64f05` |
| `0x1404935a0` | `0x40ff4bb73155` | 1,242 | 1 | YES | 7 | `0x36c959ab0123` | `0x1ac54241c64b` |
| `0x14044d45e` | `0x3416f4c88c0f` | 1,226 | 1 | YES | 5 | `0x3678d624fab1` | `0x72449724d86e` |
| `0x14049fba2` | `0x2a9548ea2918` | 865 | 1 | YES | 4 | `0x394c95eda8a2` | `0xd25b6522acc1` |
| `0x140429a01` | `0xda337d8f81f8` | 1,295 | 2 | YES | 4 | `0xfc91e213d904` | `0x6dc1b0aab159` |
| `0x140423092` | `0x7614f03baeab` | 2,207 | 2 | YES | 14 | `0x6b90584ff0bb` | `0x49172b3d7cb5` |
| `0x1403e95a6` | `0x7302f04caa63` | 2,577 | 1 | YES | 26 | `0x37ba051cc966` | `0x4ee74b533f8b` |
| `0x1403bc55a` | `0xb9f4ce11a82f` | 2,710 | 3 | YES | 64 | `0xe547fbf0cef3` | `0x10000000` |
| `0x1403e1afc` | `0xfcd21b97da34` | 1,030 | 2 | YES | 12 | `0x5597fe0b7dce` | `0xd03203df9527` |
| `0x1403ca146` | `0xd9d922ab52b1` | 1,656 | 1 | YES | 15 | `0xb9ee5f3ac733` | `0xafb58ef55558` |
| `0x14049c84c` | `0xfd437daddc3b` | 1,348 | 1 | YES | 2 | `0xeb489149fd47` | `0x371c7eb3acc2` |
| `0x14039f470` | `0xd5f867dcd33e` | 2,336 | 2 | YES | 4 | `0x106be256ceab` | `0x60713dc14732` |
| `0x1403907a2` | `0x43965398c9bd` | 4,229 | 2 | YES | 17 | `0xa80f15313780` | `0xb6136cd36445` |
| `0x140473af6` | `0x44fa47aac830` | 905 | 1 | YES | 5 | `0x141795c980de` | `0xa4ac57811943` |
| `0x14040e90d` | `0x59b404898d02` | 5,675 | 2 | YES | 55 | `0xb5e607dc9999` | `0x7fff08000260` |
| `0x14040fd5f` | `0x49c72a3f4f08` | 2,305 | 5 | YES | 36 | `0x5d8e09d267b0` | `0x10000000` |
| `0x1403929d4` | `0xaddcce469226` | 1,029 | 1 | YES | 16 | `0xfb36482f6f92` | `0x665ec5f48db9` |
| `0x1403df719` | `0xbc90559540be` | 4,863 | 1 | YES | 18 | `0xd401b6d936a2` | `0xfa7c81d9a749` |
| `0x1403c83c6` | `0xa2da0b1f3cf4` | 10,278 | 1 | YES | 36 | `0x68691272dd2d` | `0x2718a1425a26` |
| `0x1404810c5` | `0xbee0247adb9f` | 6,603 | 1 | YES | 9 | `0x24d4d4068360` | `0xd2bf69e4bb6d` |
| `0x1404498bc` | `0x49262a7845e8` | 1,347 | 1 | YES | 4 | `0x996bcd588160` | `0x304b374bfdbf` |
| `0x1403ca716` | `0xfe4ea06f666f` | 1,071 | 1 | YES | 17 | `0x829b135fed2b` | `0xc10b02d4d99b` |
| `0x14048127e` | `0xaf1b8597c200` | 50,000 | 15 | NO | 108 | `0x323ba2f18ebf` | `0x2dedbecb1851` |
| `0x14045345b` | `0x6db86fe62a0d` | 1,894 | 2 | YES | 9 | `0x613605e53232` | `0x65bb978fa1a2` |
| `0x14045b699` | `0x1b95ad19169e` | 2,234 | 2 | YES | 5 | `0x61eea1aec477` | `0x44bcdf8d51d1` |
| `0x14044ffae` | `0xe6b58c4e7288` | 2,216 | 4 | YES | 6 | `0xa5952c530ff9` | `0xffffffffffff` |
| `0x14046651b` | `0x9acb14c7e451` | 1,060 | 1 | YES | 8 | `0xf4ae91e9d008` | `0xc23748e24822` |
| `0x140434956` | `0xa5cf0909de6c` | 1,178 | 1 | YES | 22 | `0xb2974116c58a` | `0xc3c3c3c3c3c3` |
| `0x14049a0c2` | `0x976951fe1f4d` | 698 | 2 | YES | 2 | `0x72df9b7c1a0b` | `0x4d16637553a1` |
| `0x14043abd7` | `0xa2e9c8ac4944` | 6,473 | 2 | YES | 59 | `0xa242fd2ba111` | `0x7434d8085e80` |
| `0x140495e55` | `0x30c2f41b976b` | 1,655 | 2 | YES | 14 | `0x9ef7976f7eed` | `0xf7faf97ccb00` |
| `0x1404857d6` | `0x303d19c79854` | 18,246 | 2 | YES | 159 | `0x10000000` | `0xffffffffffff` |
| `0x1403a8236` | `0xe4b721cd859f` | 966 | 2 | YES | 11 | `0x20b80ccdbd35` | `0x525fddc63382` |
| `0x1403a882f` | `0xa80a09def696` | 3,559 | 4 | YES | 63 | `0xfae1c8b88e7a` | `0xc3c3c3c3c3c3` |
| `0x1404431ea` | `0x9760e5f96166` | 3,532 | 2 | YES | 53 | `0x9760e5f96166` | `0x27a5ae7788ba` |
| `0x140418ef4` | `0x19f172592c3e` | 4,421 | 1 | YES | 26 | `0xc4d4497a990a` | `0xb36c24f0b2e0` |
| `0x1404876b8` | `0x9143ececb8be` | 2,207 | 1 | YES | 28 | `0x2b87d40b3347` | `0x7d01a9c4c34b` |
| `0x140461159` | `0x63a78dc15c3f` | 50,000 | 3 | NO | 408 | `0x4fbd50894aea` | `0x2d2c19d714fe` |
| `0x1403d6dfe` | `0x14a054bf75d2` | 1,270 | 1 | YES | 27 | `0x2da606cc0fc3` | `0x10000000` |
| `0x14041949c` | `0xb498247505f6` | 1,357 | 2 | YES | 16 | `0xa54240a751ad` | `0x118786af5b9f` |
| `0x14047d649` | `0xe5e38fda06fe` | 22,021 | 6 | YES | 59 | `0x589491792cdd` | `0x6a4944c8abdc` |
| `0x14044e29a` | `0x6c55fb33b5be` | 2,849 | 4 | YES | 57 | `0x10000000` | `0xffffffffffff` |
| `0x140393d51` | `0x8b3c031b4e3f` | 4,285 | 4 | YES | 38 | `0x4630c7b4b8fc` | `0xffffffffffff` |
| `0x14041671f` | `0x68bcd708cee1` | 3,682 | 3 | YES | 43 | `0xc7bbf01fd37c` | `0xebc980064db7` |
| `0x14047cbcf` | `0xe31a399da364` | 3,328 | 4 | YES | 4 | `0x3e8bce0fde33` | `0xffffffffffff` |
| `0x14043b881` | `0x894c5efe3cb4` | 1,802 | 1 | YES | 5 | `0xac5db28b1287` | `0xc4064ecd836d` |
| `0x14048a644` | `0xc60b0f06dfd1` | 4,111 | 2 | YES | 6 | `0xb25972bfb9eb` | `0x19562a62a6e1` |
| `0x140477426` | `0x4c994ce261f9` | 1,571 | 1 | YES | 14 | `0x916db7fa1d13` | `0x194200f2a096` |
| `0x1403da985` | `0x3a0406ffae74` | 1,251 | 1 | YES | 5 | `0xd850b0415f1a` | `0x4e049c1fc2b0` |
| `0x1403d10e0` | `0x29101635fe4c` | 1,777 | 2 | YES | 19 | `0x229ed5e1a88c` | `0x4a83aeeabc20` |
| `0x14042bd7a` | `0x5df0905f3ad6` | 7,561 | 4 | YES | 44 | `0x10000000` | `0xffffffffffff` |
