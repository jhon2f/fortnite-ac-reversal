# bdll — function cluster dossier

**2894 functions analyzed, grouped into 622 behavioral clusters.**

Clustering key = (size bucket, first-4-mnemonic prologue, top-3 non-trivial mnemonics, call-pattern bucket, terminal).

---

## Cluster #1: 531 functions (18.35%, cumul 18.35%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `jmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180390a33` (72 B)

- End VA: `0x180390a7b`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'jmp': 3, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 531 VAs in cluster:

`0x180390a33, 0x180394890, 0x18039acd2, 0x18039b4fb, 0x18039bad1, 0x1803b9217, 0x1803bbaef, 0x1803be683, 0x1803c32a1, 0x1803cbb76, 0x1803d4357, 0x1803d51bc, 0x1803db510, 0x1803fbc34, 0x180400644, 0x1804038ed, 0x18039519a, 0x180398774, 0x1803a4a61, 0x1803ab20a, 0x1803c8939, 0x1803c9a12, 0x1803d2fdb, 0x1803f36d9, 0x1804017ac, 0x1804045e2, 0x180404cf3, 0x1803902a1, 0x180390b43, 0x180391c2e, 0x1803923bf, 0x18039255a, 0x1803926b2, 0x180392853, 0x180392de5, 0x180393449, 0x18039380c, 0x180393b14, 0x180393c4e, 0x180394716, 0x180394b3f, 0x180394ebc, 0x180395415, 0x180395a29, 0x180395b2c, 0x180395ed3, 0x18039603f, 0x1803960db, 0x1803963d4, 0x180396536, 0x180396b51, 0x180396ed5, 0x180396f30, 0x180396f90, 0x1803974d6, 0x1803977cb, 0x180398222, 0x1803987b1, 0x180398eed, 0x18039a092` ... **+471 more**

---

## Cluster #2: 119 functions (4.11%, cumul 22.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> lea -> call`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18039221f` (123 B)

- End VA: `0x18039229a`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'lea': 4, 'call': 3, 'jmp': 3, 'movabs': 1, 'and': 1, 'sub': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x75fdc677cb3c44d5`
- Callers: 0

### All 119 VAs in cluster:

`0x18039221f, 0x18039d6e4, 0x1803a00cd, 0x1803ac402, 0x1803bb471, 0x1803bd946, 0x1803d1ce0, 0x1803d2ac8, 0x1803e55a2, 0x1803f2df7, 0x1803fdd72, 0x18039329b, 0x1803939cc, 0x180393b55, 0x18039431d, 0x18039481a, 0x180395beb, 0x1803986bc, 0x18039ab1f, 0x18039b419, 0x18039cb01, 0x18039e1de, 0x18039f9c1, 0x1803a050c, 0x1803a0957, 0x1803a0e44, 0x1803a3e9f, 0x1803a89b7, 0x1803a9270, 0x1803a9c1f, 0x1803ab01d, 0x1803ab39a, 0x1803ac036, 0x1803ae08d, 0x1803af8ec, 0x1803b1fa1, 0x1803b38e8, 0x1803b6062, 0x1803b61a5, 0x1803b70da, 0x1803bdb80, 0x1803bdc38, 0x1803be024, 0x1803bfc90, 0x1803c1871, 0x1803c239c, 0x1803c273f, 0x1803c581f, 0x1803c8340, 0x1803cb12a, 0x1803cc39e, 0x1803cc4ce, 0x1803cc962, 0x1803cd8c6, 0x1803cee79, 0x1803d0568, 0x1803d087f, 0x1803d0a98, 0x1803d0ff1, 0x1803d29d2` ... **+59 more**

---

## Cluster #3: 99 functions (3.42%, cumul 25.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18021e49c` (5138 B)

- End VA: `0x18021f8ae`
- Instructions: 1022
- Top mnemonics: `{'mov': 380, 'movabs': 136, 'xor': 93, 'imul': 92, 'sub': 45, 'cmp': 43, 'call': 42, 'je': 38}`
- Direct calls: 2
- Indirect calls: 40
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x658d254cd823c6ea, 0x6fb386d04a7b4f2d, 0x96bae7fae459ef5c, 0xd2fba1e45bb68cc9`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 99 VAs in cluster:

`0x18021e49c, 0x1801eb340, 0x18002d848, 0x1800e6f2e, 0x180037860, 0x180074e30, 0x180037250, 0x1801a156a, 0x180173ec9, 0x180220568, 0x1800f154a, 0x18005d0be, 0x18005dc62, 0x18005d606, 0x1802018dc, 0x1801bfe84, 0x1800f0820, 0x180031968, 0x18011f4ec, 0x18020ef54, 0x18020e73a, 0x1801dc07c, 0x1801dd57b, 0x1801c04aa, 0x1800e53d7, 0x1801dadf0, 0x1801c201c, 0x180002b02, 0x180103a7f, 0x1801dc668, 0x1801d1340, 0x18020f6d1, 0x18020f380, 0x18005a30c, 0x18016c8b0, 0x180005ede, 0x18016d202, 0x180090270, 0x18001c6a6, 0x1800221b2, 0x1801a37db, 0x180097704, 0x1801066d5, 0x180097f80, 0x18000621a, 0x180177590, 0x18003bf9c, 0x180084420, 0x1800a6392, 0x180036fa0, 0x18018b502, 0x1801b8814, 0x1801ba9c7, 0x1800606da, 0x1801db170, 0x180139ed2, 0x180032812, 0x1801c2a24, 0x18020ec48, 0x18001121c` ... **+39 more**

---

## Cluster #4: 87 functions (3.01%, cumul 28.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18001e4ca` (1514 B)

- End VA: `0x18001eab4`
- Instructions: 372
- Top mnemonics: `{'mov': 145, 'xor': 30, 'movabs': 27, 'cmp': 24, 'imul': 20, 'je': 12, 'jmp': 12, 'push': 8}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd46eebf815ba57e5, 0x3221c48d99b2659, 0xe69efded1bad9a8e, 0x793bac63bdaaa49e`
- Callers: 0

### All 87 VAs in cluster:

`0x18001e4ca, 0x18004129e, 0x1800d1df7, 0x1800d2dca, 0x1800d29c6, 0x1800d2239, 0x1800d1a45, 0x1800d16a9, 0x180151f26, 0x18008285a, 0x1800d0b16, 0x180097a10, 0x18006db84, 0x18005c87a, 0x1800a750a, 0x18000ea50, 0x1801ba5cd, 0x180100e5a, 0x18012f6e1, 0x180024dce, 0x180100850, 0x180002780, 0x18000bae8, 0x1800d45e4, 0x18000f058, 0x18004909a, 0x180220f3c, 0x18014adf6, 0x18000e774, 0x18014afd8, 0x18000e5ba, 0x180100a6c, 0x180079df4, 0x1801ba815, 0x1800ce2c4, 0x18014f2d4, 0x18003a8a8, 0x1800348b7, 0x18002b0b3, 0x18007a1fc, 0x1800995c0, 0x18001c0c4, 0x180081ba4, 0x180024c40, 0x18009abc2, 0x18002ef9c, 0x18004101e, 0x1800effd4, 0x180119d54, 0x18005a190, 0x18012fc06, 0x18020cd7d, 0x18003c98c, 0x180040995, 0x1800fe5fe, 0x18020734d, 0x180078b8e, 0x1801b955b, 0x1801770f6, 0x18001a700` ... **+27 more**

---

## Cluster #5: 77 functions (2.66%, cumul 31.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180073be0` (1768 B)

- End VA: `0x1800742c8`
- Instructions: 375
- Top mnemonics: `{'mov': 90, 'movabs': 45, 'imul': 42, 'xor': 34, 'sub': 17, 'neg': 17, 'cmp': 15, 'movzx': 11}`
- Direct calls: 0
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3a5ff2c09d3ace4b, 0xaf4ddadebc58b021, 0xdbfa8a5d9067a81e, 0x8eef46dce5402f33`
- Callers: 0

### All 77 VAs in cluster:

`0x180073be0, 0x1801bac4b, 0x1801a2aac, 0x180215231, 0x180121422, 0x18019d2ed, 0x18021858f, 0x1802181e3, 0x180175725, 0x1801a301a, 0x1801a232e, 0x18019b7da, 0x18019b4aa, 0x1801b5531, 0x180214de1, 0x18019f344, 0x18016f144, 0x180199558, 0x1802233fc, 0x18002f122, 0x18019d9b9, 0x1801975be, 0x1800a614a, 0x1801112ea, 0x18003b9d6, 0x180198c33, 0x18018c5c8, 0x1801e0768, 0x180059a06, 0x1800fb0d6, 0x180206fa8, 0x1801c08ac, 0x180059c02, 0x18003bdd8, 0x180198e68, 0x1801f7714, 0x18001f468, 0x18004c1fa, 0x18007fc18, 0x180071154, 0x180059ee0, 0x1801e0b24, 0x1801872a8, 0x18021895c, 0x180218c58, 0x1800ff523, 0x18006cc68, 0x180001342, 0x18006d870, 0x1800e5fce, 0x1801fb4b6, 0x18004bf04, 0x180068f6c, 0x1801fbcc8, 0x18003b77e, 0x18005436e, 0x1801ed6bd, 0x1801fbb70, 0x180068e16, 0x1800e9e3e` ... **+17 more**

---

## Cluster #6: 76 functions (2.63%, cumul 34.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180161a10` (2364 B)

- End VA: `0x18016234c`
- Instructions: 475
- Top mnemonics: `{'mov': 106, 'movabs': 84, 'xor': 64, 'imul': 54, 'sub': 25, 'call': 22, 'lea': 20, 'je': 14}`
- Direct calls: 0
- Indirect calls: 22
- IAT refs: []
- Hot constants: `0xe83eba3f6adcff0c, 0xd8bbc13ec6a340e1, 0xc0071ef79d7038fc, 0xbdc933238fb0b148, 0x41497cb83e6f89e2`
- Callers: 0

### All 76 VAs in cluster:

`0x180161a10, 0x18016a3be, 0x180169150, 0x18016acfa, 0x180157e6a, 0x180157534, 0x180153e46, 0x180163588, 0x1801647ec, 0x180167ef6, 0x180169a8a, 0x18015f562, 0x1801610de, 0x18015d0d0, 0x180166c9a, 0x180163ebc, 0x180165120, 0x180156c08, 0x1801587a2, 0x1801675ca, 0x18015351c, 0x1801590ce, 0x18015be86, 0x1801559c0, 0x18015a318, 0x18015ac3e, 0x18015ec3c, 0x1801607b8, 0x180165a4e, 0x180166374, 0x18016882a, 0x18015fe94, 0x18015477c, 0x18015509e, 0x1801562e6, 0x1801599f6, 0x18015b564, 0x18015da00, 0x180162c66, 0x18016b634, 0x18015c7ae, 0x18015e322, 0x18016234c, 0x180039820, 0x180037f00, 0x18015246c, 0x18002e194, 0x180222f7e, 0x1801b8aa8, 0x1801b4b68, 0x1801f79d6, 0x180043fb2, 0x180192fc1, 0x18000a63c, 0x18020d52e, 0x18013192c, 0x1800a59ac, 0x18000a230, 0x18000afac, 0x1801f7d1a` ... **+16 more**

---

## Cluster #7: 73 functions (2.52%, cumul 36.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801ebd17` (4936 B)

- End VA: `0x1801ed05f`
- Instructions: 948
- Top mnemonics: `{'mov': 406, 'xor': 70, 'movabs': 59, 'cmp': 57, 'imul': 53, 'add': 40, 'je': 31, 'test': 28}`
- Direct calls: 4
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8b22e08c9cf32f69, 0xfe233dfa674d6dc7, 0x9fdeb4d56df63335, 0xf76ef48c5449f777`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 73 VAs in cluster:

`0x1801ebd17, 0x18013c706, 0x180083750, 0x1801b3354, 0x18018a066, 0x1800ce8de, 0x18006663a, 0x18011bb28, 0x180046790, 0x180200c04, 0x18021092b, 0x180180cb5, 0x18004471c, 0x1802223ea, 0x1801863d3, 0x1801ca6a2, 0x180049b74, 0x180191968, 0x1801ba012, 0x1800da5d6, 0x18011abf4, 0x18000fd26, 0x18011b29a, 0x180124a51, 0x180215fc1, 0x180119812, 0x1801516ae, 0x18013ef1e, 0x180117258, 0x18013a131, 0x1801eac17, 0x1800cce6c, 0x180115f82, 0x1801168ee, 0x18011561c, 0x180115166, 0x18011643e, 0x180116da8, 0x180115ad4, 0x180085336, 0x18017ae3c, 0x1801a864c, 0x180125590, 0x1800cd5e3, 0x1801dcd18, 0x1800abc7c, 0x1800e4a57, 0x18020df08, 0x1800600a8, 0x180019682, 0x1800f1106, 0x180216507, 0x1800dcd0c, 0x180019110, 0x1801d7a10, 0x180218f46, 0x180125096, 0x180205ef0, 0x1800a209b, 0x1801a8010` ... **+13 more**

---

## Cluster #8: 72 functions (2.49%, cumul 39.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180022706` (440 B)

- End VA: `0x1800228be`
- Instructions: 100
- Top mnemonics: `{'mov': 21, 'movabs': 16, 'imul': 13, 'xor': 12, 'push': 6, 'pop': 6, 'shr': 5, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc9f2ccb9788f034e, 0x46c2192f4655a5b2, 0xf2167a30f7c2ef2a, 0xdcc8227319911f5c`
- Callers: 0

### All 72 VAs in cluster:

`0x180022706, 0x1800e44e4, 0x1801a3aec, 0x180174f02, 0x180089d78, 0x1800082a1, 0x1801253fe, 0x1801a1e2c, 0x180014908, 0x1801a3369, 0x1800cb35e, 0x1800cb4cf, 0x180026592, 0x18009d6c8, 0x18013e3e2, 0x180152332, 0x18019d6f3, 0x1801aba36, 0x180074d04, 0x1801dc45c, 0x180192dde, 0x1800caee4, 0x1801a4568, 0x18006ebc3, 0x180210381, 0x1802104a3, 0x1802105c5, 0x1802106e7, 0x1802211ba, 0x1802212dc, 0x1800186da, 0x180074be2, 0x1800d7c4c, 0x1801cb0d4, 0x1800262c8, 0x1800975f2, 0x18000e940, 0x1800d8a26, 0x18010e9d2, 0x18010fec8, 0x180111896, 0x180129198, 0x180094884, 0x1800d7fe0, 0x1801f78ca, 0x1801850de, 0x18003c884, 0x18009d9de, 0x1800c6708, 0x18005f2bc, 0x180073ada, 0x18006ad76, 0x1800a6eba, 0x180095bb6, 0x1800da4d6, 0x1801cae32, 0x18002d668, 0x180034a7a, 0x180187510, 0x1801f7388` ... **+12 more**

---

## Cluster #9: 70 functions (2.42%, cumul 41.60%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180038620` (301 B)

- End VA: `0x18003874d`
- Instructions: 63
- Top mnemonics: `{'mov': 19, 'xor': 10, 'movabs': 9, 'imul': 8, 'shr': 6, 'sub': 2, 'lea': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0xbc273d474e656393`
- Callers: 0

### All 70 VAs in cluster:

`0x180038620, 0x18004fb58, 0x180066f98, 0x18007cd72, 0x18007cef0, 0x18007d06e, 0x18007d1ec, 0x18007d308, 0x18007d486, 0x18007d604, 0x18007d782, 0x18007d900, 0x18007da7e, 0x18007dbfc, 0x18007dd7a, 0x18007def8, 0x18007e06e, 0x18007e1ec, 0x18007e362, 0x18007e4e0, 0x18007e65e, 0x18007e88a, 0x18007ea08, 0x18007eb86, 0x18007ed04, 0x18007ee20, 0x18007ef9e, 0x18007f11c, 0x18007f29a, 0x18007f418, 0x18007f596, 0x18007f730, 0x18007fe8e, 0x180080004, 0x180080182, 0x180080300, 0x18008047e, 0x1800805fc, 0x180080830, 0x1800809ae, 0x180080b2c, 0x180080caa, 0x180080e28, 0x180080fa6, 0x180081124, 0x1800812a2, 0x180081420, 0x180081672, 0x1800817f0, 0x18008196e, 0x180081aec, 0x1800908ec, 0x180093d08, 0x1800cace0, 0x1800cb2a6, 0x1800cb902, 0x1800cbafc, 0x1800dddce, 0x1800ddfa4, 0x1800de1de` ... **+10 more**

---

## Cluster #10: 38 functions (1.31%, cumul 42.92%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18001252c` (786 B)

- End VA: `0x18001283e`
- Instructions: 186
- Top mnemonics: `{'mov': 54, 'movabs': 23, 'imul': 17, 'xor': 17, 'add': 10, 'push': 8, 'cmp': 8, 'pop': 8}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb655e3ed5bb25b88, 0xb2ec0bd0315921ef, 0xf82f884b6b79e769, 0x491ff6fd054bf856`
- Callers: 0

### All 38 VAs in cluster:

`0x18001252c, 0x180008cee, 0x1800796df, 0x180078e14, 0x180008fb6, 0x180015b94, 0x1800e47da, 0x1800c64b6, 0x18000d5e2, 0x1800ac1e0, 0x180011463, 0x18001ba02, 0x18012bd82, 0x18006d2c0, 0x180206348, 0x1801eaa3d, 0x1800c6252, 0x180095cb6, 0x1801ea88b, 0x1800117e0, 0x1801ac250, 0x18020e326, 0x1800fe2b1, 0x180002994, 0x1800316ca, 0x1800ca912, 0x1800cad98, 0x18003cc62, 0x1800c5fc4, 0x1800a6fbc, 0x1801ea790, 0x18005ffbc, 0x18002f69b, 0x1800fd419, 0x1801ea6aa, 0x1800a6dd6, 0x18003c7a4, 0x18003cda4`

---

## Cluster #11: 33 functions (1.14%, cumul 44.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18000dd14` (311 B)

- End VA: `0x18000de4b`
- Instructions: 68
- Top mnemonics: `{'mov': 15, 'movabs': 12, 'xor': 9, 'imul': 8, 'shr': 4, 'add': 3, 'push': 2, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x342ec855fb9ee777, 0xcb8e4cea768b5a5a, 0x541795a5c9b61d42, 0xf48a28014a554554`
- Callers: 0

### All 33 VAs in cluster:

`0x18000dd14, 0x18001beb0, 0x18006d0a4, 0x180142400, 0x180001816, 0x180010f72, 0x180018ef4, 0x18013d862, 0x18007e716, 0x180013eca, 0x180018c14, 0x180019006, 0x18001bda6, 0x18001d782, 0x18003c3d2, 0x1800431ca, 0x1800544d4, 0x18005a086, 0x18006cdf2, 0x18007a0f2, 0x180082650, 0x180093dc0, 0x180094990, 0x1800a68fa, 0x1800a6b64, 0x1800d80ec, 0x1800de296, 0x1801422f6, 0x18018d1d2, 0x1801aa054, 0x180205de6, 0x180218b4e, 0x1800fe1b5`

---

## Cluster #12: 32 functions (1.11%, cumul 45.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18001dc50` (1852 B)

- End VA: `0x18001e38c`
- Instructions: 355
- Top mnemonics: `{'mov': 108, 'movabs': 55, 'xor': 48, 'imul': 41, 'add': 21, 'shr': 10, 'push': 8, 'sub': 8}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x88f42bf85330c998, 0x7fc82635da0a3580, 0xda0e36c9a1fa49ee, 0xc085dce6fccc57c9`
- Callers: 2

### All 32 VAs in cluster:

`0x18001dc50, 0x18005a8ec, 0x18008fb5e, 0x18009ad4e, 0x18000b6fa, 0x180007862, 0x180012010, 0x180015820, 0x1801fa61d, 0x180015542, 0x180005480, 0x180006dee, 0x180125b2a, 0x180010c1e, 0x18005ec12, 0x1801b7b58, 0x18000581a, 0x18021e1b9, 0x180073704, 0x180011d70, 0x180006c2d, 0x1800151f6, 0x18006e104, 0x1800153a8, 0x180014a8b, 0x18006a2dd, 0x18004c06d, 0x18014fe5e, 0x1801f49ba, 0x1800d4468, 0x1800fd0b6, 0x1801b7f04`

---

## Cluster #13: 31 functions (1.07%, cumul 46.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18019c835` (1506 B)

- End VA: `0x18019ce17`
- Instructions: 331
- Top mnemonics: `{'mov': 93, 'imul': 51, 'xor': 49, 'movabs': 32, 'or': 14, 'sub': 12, 'shr': 10, 'and': 10}`
- Direct calls: 1
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcf33f9fb56559535, 0x1753ef4c7904901b, 0xc82b26e9c38ea9c, 0x9a66c63422dc2e74`
- Callers: 0

### All 31 VAs in cluster:

`0x18019c835, 0x180017be0, 0x1801b9c36, 0x18019919f, 0x1801e392c, 0x1800cd334, 0x18019ac2f, 0x18019780c, 0x180199822, 0x18000f258, 0x18003bc0c, 0x18006fbac, 0x180076238, 0x180099a1a, 0x1800e6d62, 0x1800f0654, 0x180106e30, 0x180110042, 0x18013be32, 0x18016ef78, 0x1801a8ac4, 0x1801dffce, 0x180226116, 0x1801ac086, 0x1801aa352, 0x1801e300e, 0x18004c5a4, 0x1800e9c76, 0x1800f23ee, 0x180129312, 0x1801e957e`

---

## Cluster #14: 31 functions (1.07%, cumul 47.30%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1801d461e` (6292 B)

- End VA: `0x1801d5eb2`
- Instructions: 1278
- Top mnemonics: `{'mov': 440, 'movabs': 174, 'xor': 108, 'sub': 105, 'imul': 104, 'call': 103, 'lea': 61, 'shr': 40}`
- Direct calls: 7
- Indirect calls: 96
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1264cbea92546e44, 0x8303d8b896d17412, 0xab3fe383c79c245d, 0x7c675c8c596893e`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 31 VAs in cluster:

`0x1801d461e, 0x18010282f, 0x180137056, 0x180173172, 0x18010851e, 0x1801e99f1, 0x18014d714, 0x1801ddacc, 0x18014f486, 0x18001cf04, 0x180103ddd, 0x180087ba5, 0x180186a62, 0x1801b80ea, 0x18021a448, 0x1800d55aa, 0x1801aef70, 0x18016e888, 0x1800419d8, 0x1800fc078, 0x1800fef14, 0x1801b41aa, 0x1801069d6, 0x1801f4b40, 0x180094332, 0x180227f3c, 0x1801b0774, 0x1800fcbaa, 0x1800cdf8c, 0x1800e3d1b, 0x180131c52`

---

## Cluster #15: 29 functions (1.00%, cumul 48.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801fbe32` (11171 B)

- End VA: `0x1801fe9d5`
- Instructions: 2207
- Top mnemonics: `{'mov': 843, 'movabs': 242, 'xor': 214, 'imul': 165, 'cmp': 108, 'call': 99, 'je': 71, 'sub': 63}`
- Direct calls: 30
- Indirect calls: 69
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x618ebbe4e0e0aaa9, 0xef5e8628265a81a, 0x89663ba537203df9, 0xeb0e691f1001dda5`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 29 VAs in cluster:

`0x1801fbe32, 0x180182e93, 0x18006500c, 0x18014097a, 0x180195a6d, 0x1801a6d24, 0x18014b9d2, 0x1801c8eea, 0x180001928, 0x180193412, 0x18019f9c1, 0x1801a608a, 0x1800e3095, 0x180139385, 0x1801cb686, 0x1800d9a84, 0x18012d67a, 0x1800dd0b3, 0x1800e276e, 0x180142c96, 0x180007074, 0x1801d3e8a, 0x1801f676a, 0x1801c42a2, 0x1801e019a, 0x18012f144, 0x18004b6f4, 0x1801c150a, 0x1801ed81a`

---

## Cluster #16: 29 functions (1.00%, cumul 49.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801824b8` (818 B)

- End VA: `0x1801827ea`
- Instructions: 189
- Top mnemonics: `{'mov': 73, 'movabs': 16, 'xor': 12, 'shr': 11, 'imul': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xd8d02ca030e1491d, 0x94d049bb133111eb, 0xa1d8308ebd1c4bf0, 0xc9295518ee1b71, 0xdb49f68e9399a147`
- Callers: 0

### All 29 VAs in cluster:

`0x1801824b8, 0x1801b600e, 0x18001c3f4, 0x18002580a, 0x18016d746, 0x180206620, 0x180100c23, 0x1801950b8, 0x18017c904, 0x18017c75e, 0x180032268, 0x180011084, 0x180048f09, 0x18000d833, 0x1801c665c, 0x18009073c, 0x180005d96, 0x180032a70, 0x1800fe763, 0x1800256de, 0x1800450d6, 0x1801880dc, 0x18018cd87, 0x18018c93e, 0x1801febbc, 0x18001cdfa, 0x1801b9b40, 0x1800c85cd, 0x18004356e`

---

## Cluster #17: 29 functions (1.00%, cumul 50.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18006df56` (430 B)

- End VA: `0x18006e104`
- Instructions: 104
- Top mnemonics: `{'mov': 26, 'movabs': 13, 'xor': 10, 'imul': 9, 'push': 6, 'pop': 6, 'sub': 5, 'add': 5}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8125e94a143f6e28, 0xe00b3f9f05fe7adb, 0x4458e4ef6422d1c0, 0x2be986aa332306fb`
- Callers: 0

### All 29 VAs in cluster:

`0x18006df56, 0x18007a398, 0x18001c254, 0x18001fdb4, 0x180025aa4, 0x18004457c, 0x18006d9e4, 0x18009059c, 0x1801426a6, 0x1801fab9e, 0x180081d32, 0x1800443e8, 0x18001eab4, 0x180041844, 0x18005cc52, 0x18006ae78, 0x180097dec, 0x18009c7b4, 0x1800e6bce, 0x1800f0424, 0x180142512, 0x18017b52a, 0x1801b7d70, 0x1801cac9e, 0x180201596, 0x1800a5e04, 0x1800e0ad4, 0x1801a3ca6, 0x18018ca52`

---

## Cluster #18: 28 functions (0.97%, cumul 51.28%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800d3e10` (516 B)

- End VA: `0x1800d4014`
- Instructions: 120
- Top mnemonics: `{'mov': 31, 'movabs': 16, 'imul': 12, 'xor': 10, 'push': 8, 'pop': 8, 'sub': 5, 'add': 5}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x5b7b86ffb5f6a593, 0x4bd50a95a0c1b47, 0x94d049bb133111eb, 0xcd429866d56e1614, 0xbd8dfbcd7a58d33b`
- Callers: 0

### All 28 VAs in cluster:

`0x1800d3e10, 0x180079bf6, 0x1800d4014, 0x18004c3aa, 0x18007ab3e, 0x1801861c8, 0x18000b55c, 0x180185a90, 0x18019901e, 0x1801dd950, 0x18001f2ea, 0x1801987eb, 0x18003b612, 0x1800e6142, 0x1800e62ae, 0x1801a0a47, 0x180006a24, 0x18019b1dd, 0x1801a0bb2, 0x1800e641a, 0x18019b347, 0x1800e657e, 0x180198958, 0x1801a41f8, 0x180070ad4, 0x1800847fc, 0x1801edd77, 0x1800177ae`

---

## Cluster #19: 28 functions (0.97%, cumul 52.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18010e0ce` (2308 B)

- End VA: `0x18010e9d2`
- Instructions: 445
- Top mnemonics: `{'mov': 120, 'movabs': 84, 'imul': 63, 'xor': 49, 'neg': 22, 'sub': 16, 'lea': 14, 'call': 14}`
- Direct calls: 2
- Indirect calls: 12
- IAT refs: []
- Hot constants: `0x59b351df187c30da, 0x94d049bb133111eb, 0xdf751cd8b44ffe14, 0x8ceb77150933e64d, 0xd3edff750e65469d`
- Callers: 0

### All 28 VAs in cluster:

`0x18010e0ce, 0x18010eae0, 0x18020fa27, 0x18006e2b9, 0x1802131b9, 0x18007145a, 0x18004055a, 0x18001a9f0, 0x180107d29, 0x18010dce0, 0x18000ec9a, 0x18019f608, 0x1801856ea, 0x1801a1fba, 0x180044d92, 0x1801dfc8a, 0x1801a831c, 0x1801a1b49, 0x180201d90, 0x18019708f, 0x1801bcbb0, 0x180099be6, 0x18017bbaa, 0x1801a068a, 0x180084d5a, 0x1801a0883, 0x18003b488, 0x1801b6fd5`

---

## Cluster #20: 26 functions (0.90%, cumul 53.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18000b1c0` (472 B)

- End VA: `0x18000b398`
- Instructions: 121
- Top mnemonics: `{'mov': 27, 'pop': 16, 'movabs': 14, 'xor': 12, 'imul': 11, 'push': 8, 'cmp': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x806e1147979b50d5, 0x835fa6672a15aa0a, 0x5db235d74d968143, 0x1a6cc3cfd89502ec`
- Callers: 0

### All 26 VAs in cluster:

`0x18000b1c0, 0x18001cc24, 0x180093a04, 0x180014c24, 0x180207196, 0x18003cf76, 0x180042a7e, 0x1801c1e12, 0x1800102ba, 0x18001bc22, 0x180018a94, 0x18004304c, 0x18010f3fa, 0x18011116c, 0x180006508, 0x1800123b0, 0x180205b60, 0x18011b9b4, 0x18012fa92, 0x180084b14, 0x180117736, 0x18003c272, 0x18003c4dc, 0x1800a679a, 0x1800a6a04, 0x1800ac420`

---

## Cluster #21: 26 functions (0.90%, cumul 54.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180126771` (1822 B)

- End VA: `0x180126e8f`
- Instructions: 371
- Top mnemonics: `{'mov': 108, 'movabs': 66, 'imul': 46, 'xor': 46, 'call': 19, 'sub': 11, 'shr': 9, 'push': 8}`
- Direct calls: 7
- Indirect calls: 12
- IAT refs: []
- String refs (1):
  - `0x180126b7d` -> `0x1803048ea`: `W:\\?\`
- Hot constants: `0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1, 0x94d049bb133111eb`
- Callers: 0

### All 26 VAs in cluster:

`0x180126771, 0x1800d755e, 0x180152e3a, 0x1800fc530, 0x1800d31ec, 0x1801952b6, 0x1801192cc, 0x180117dce, 0x18011884c, 0x180118d8c, 0x18011830e, 0x18019c303, 0x18011789c, 0x18001b532, 0x1800362be, 0x18000a9f2, 0x1800857ca, 0x1801f6e94, 0x18000f54c, 0x18004c88a, 0x18005f846, 0x1800e3f76, 0x180093eca, 0x180227ada, 0x180040be2, 0x180070e94`

---

## Cluster #22: 26 functions (0.90%, cumul 54.94%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180011f44` (203 B)

- End VA: `0x18001200f`
- Instructions: 53
- Top mnemonics: `{'mov': 14, 'movabs': 6, 'xor': 6, 'imul': 5, 'shr': 3, 'cmp': 3, 'sub': 2, 'jbe': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb835fb347c4cf383, 0x8d98883c08b9e43b, 0x12b355e08b315320, 0xefd504d79e4f50fc`
- Callers: 0

### All 26 VAs in cluster:

`0x180011f44, 0x18000f424, 0x18004c76c, 0x180076404, 0x1800806b4, 0x1800962b4, 0x1800c7cfa, 0x1800c884e, 0x1800de6c6, 0x1800e9196, 0x1800f25b6, 0x180107038, 0x18013aa1c, 0x18013bffe, 0x18013ee68, 0x1801503ee, 0x180171aee, 0x18018d48e, 0x180191f4c, 0x1801aa51c, 0x1801b6f20, 0x1801e31d8, 0x18021c30c, 0x1802262e2, 0x180015e1c, 0x1801b329d`

---

## Cluster #23: 26 functions (0.90%, cumul 55.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800263e2` (431 B)

- End VA: `0x180026591`
- Instructions: 104
- Top mnemonics: `{'mov': 30, 'movabs': 11, 'push': 8, 'imul': 8, 'xor': 8, 'pop': 8, 'add': 5, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc`
- Callers: 0

### All 26 VAs in cluster:

`0x1800263e2, 0x18012f908, 0x180111712, 0x18011b830, 0x180084992, 0x18003caf2, 0x18003c63c, 0x1800a6c6e, 0x1800a70ea, 0x1800224ce, 0x1801cafa4, 0x1801d5fb8, 0x18021080a, 0x1801dfb7a, 0x180032ba6, 0x180059dda, 0x18005f6fe, 0x1800e9f94, 0x1800faeca, 0x1800fafd0, 0x180130b4c, 0x18016f3ea, 0x1801871a2, 0x1801d5eb2, 0x1801d60da, 0x180031870`

---

## Cluster #24: 22 functions (0.76%, cumul 56.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18006ece6` (1955 B)

- End VA: `0x18006f489`
- Instructions: 415
- Top mnemonics: `{'mov': 103, 'imul': 49, 'xor': 42, 'movabs': 38, 'cmp': 22, 'sub': 17, 'neg': 15, 'lea': 11}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68`
- Callers: 0

### All 22 VAs in cluster:

`0x18006ece6, 0x18000de4b, 0x1800f1bdd, 0x18019bb0d, 0x18019a83b, 0x1801ab64e, 0x180181360, 0x180199a9b, 0x180043702, 0x18017bdb2, 0x1801a0d1a, 0x1801ab1c0, 0x1800cb008, 0x1801a0f77, 0x180086bfe, 0x1801eb0e7, 0x1800187fc, 0x1800442a8, 0x18001787a, 0x1800179b6, 0x1801aaca7, 0x18018cea2`

---

## Cluster #25: 20 functions (0.69%, cumul 57.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180219721` (2983 B)

- End VA: `0x18021a2c8`
- Instructions: 590
- Top mnemonics: `{'mov': 187, 'movabs': 86, 'xor': 60, 'imul': 59, 'sub': 30, 'call': 30, 'lea': 28, 'test': 23}`
- Direct calls: 1
- Indirect calls: 29
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x50a31f5b56be6f94, 0x8757808495f5bf3f, 0x2171a170311d6abf, 0x9a9ee1623cb16200`
- Callers: 0

### All 20 VAs in cluster:

`0x180219721, 0x180134619, 0x1801e42dc, 0x1801c6bd8, 0x1801ae88a, 0x1800f446a, 0x1801dbad0, 0x180207b7a, 0x180134eba, 0x1801c7376, 0x180220b1c, 0x1800fd9fe, 0x180181d63, 0x1801b5851, 0x1800dc906, 0x1801e2ade, 0x180172e48, 0x1801e5966, 0x1800ff7a5, 0x1801356b2`

---

## Cluster #26: 19 functions (0.66%, cumul 57.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180197ab6` (2249 B)

- End VA: `0x18019837f`
- Instructions: 466
- Top mnemonics: `{'mov': 198, 'movabs': 58, 'imul': 53, 'xor': 43, 'call': 24, 'sub': 21, 'neg': 16, 'push': 8}`
- Direct calls: 0
- Indirect calls: 24
- IAT refs: []
- Hot constants: `0xe874dc8897b2ab23, 0x6c26ae14814e8fc3, 0x94d049bb133111eb, 0x454dad06712d9b25, 0xeb666205a194a8c7`
- Callers: 0

### All 19 VAs in cluster:

`0x180197ab6, 0x180088f6b, 0x18010c132, 0x1802192bf, 0x180175a99, 0x180198451, 0x180043c9c, 0x18019aedc, 0x1801a34ea, 0x18007f7e8, 0x18002ed54, 0x1800015dc, 0x1801bb210, 0x1800ff3ae, 0x1800439d4, 0x1801b0b6b, 0x180018954, 0x1800814d8, 0x18006fa7e`

---

## Cluster #27: 18 functions (0.62%, cumul 58.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800a25a2` (13322 B)

- End VA: `0x1800a59ac`
- Instructions: 2457
- Top mnemonics: `{'mov': 1081, 'movabs': 202, 'xor': 189, 'imul': 148, 'cmp': 103, 'sub': 98, 'call': 85, 'lea': 83}`
- Direct calls: 29
- Indirect calls: 56
- IAT refs: []
- Hot constants: `0xf5e45916a7daa0dc, 0xf244f3edfddd0441, 0xf0fca9280e57569e, 0xc431ecb869967587, 0x78ab53e3f1490ae4`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 18 VAs in cluster:

`0x1800a25a2, 0x1800a7792, 0x18003d106, 0x180002e6a, 0x1801cc138, 0x1801cf9c0, 0x180188356, 0x1801011a9, 0x18010c9b2, 0x1801ff69a, 0x1801af57d, 0x18001283e, 0x1801f59b2, 0x1800fb2d2, 0x1800fa276, 0x1801e4a6c, 0x18021da22, 0x180206890`

---

## Cluster #28: 18 functions (0.62%, cumul 59.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801f8097` (2916 B)

- End VA: `0x1801f8bfb`
- Instructions: 689
- Top mnemonics: `{'mov': 278, 'xor': 90, 'imul': 49, 'movabs': 36, 'sub': 35, 'shl': 28, 'add': 21, 'shr': 20}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfc4e0cd1b8a2bbf9, 0xf9b84cddd7b0a757, 0x7a4303aa7f293314, 0x76420da774ab79d3, 0x5fdf0e8f239f6708`
- Callers: 0

### All 18 VAs in cluster:

`0x1801f8097, 0x180149acc, 0x180025ea6, 0x180225688, 0x180224ef2, 0x180225bee, 0x180225961, 0x18022518d, 0x180225e89, 0x180225417, 0x180224c89, 0x18000925c, 0x18000db2e, 0x1801264e3, 0x18012467e, 0x1801247b3, 0x1800ff6a9, 0x18001465e`

---

## Cluster #29: 18 functions (0.62%, cumul 59.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180270a80` (2365 B)

- End VA: `0x1802713bd`
- Instructions: 604
- Top mnemonics: `{'mov': 227, 'cmp': 42, 'add': 40, 'lea': 33, 'sub': 26, 'prefetcht0': 21, 'shr': 17, 'and': 17}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 6

### All 18 VAs in cluster:

`0x180270a80, 0x1802725e0, 0x180270160, 0x180271cc0, 0x18026f860, 0x1802713c0, 0x18026ef70, 0x18026e6b0, 0x18026de10, 0x18026bce0, 0x18026d580, 0x18026a480, 0x18026b4d0, 0x18026cd70, 0x18026acd0, 0x18026c570, 0x180269ca0, 0x1802694e0`

---

## Cluster #30: 17 functions (0.59%, cumul 60.40%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800084c1` (322 B)

- End VA: `0x180008603`
- Instructions: 71
- Top mnemonics: `{'mov': 14, 'movabs': 12, 'imul': 9, 'xor': 8, 'sub': 4, 'shr': 4, 'pop': 4, 'add': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x8fcf286fde7b0050, 0x94d049bb133111eb, 0xe2eda797f9886b7b, 0x9353ea71ea3a5cf7, 0x90e1c57ba9447026`
- Callers: 0

### All 17 VAs in cluster:

`0x1800084c1, 0x18006e8e6, 0x1801750a6, 0x180099754, 0x18001a83b, 0x180078ceb, 0x180079112, 0x18007923b, 0x180079364, 0x18007948d, 0x1800795b6, 0x18008506c, 0x1800014b6, 0x180106503, 0x1801b9a56, 0x1801211f2, 0x18014f24e`

---

## Cluster #31: 16 functions (0.55%, cumul 60.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180190cc1` (1801 B)

- End VA: `0x1801913ca`
- Instructions: 460
- Top mnemonics: `{'mov': 123, 'xor': 64, 'imul': 48, 'add': 44, 'cmp': 22, 'movabs': 20, 'lea': 18, 'movzx': 15}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9d2b2aa4a668b902, 0xb3bc05657e3b703, 0xd5c3ca0021f0e717, 0xb4118820718efb2`
- Callers: 0

### All 16 VAs in cluster:

`0x180190cc1, 0x1800cf265, 0x18019d050, 0x18019ce17, 0x180190411, 0x1801916f7, 0x18014e85d, 0x18019d82a, 0x180198ab6, 0x18014d0ec, 0x18019f1f9, 0x1801b30e5, 0x18000b466, 0x180191500, 0x1801addca, 0x1801eb258`

---

## Cluster #32: 16 functions (0.55%, cumul 61.51%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180079fa9` (328 B)

- End VA: `0x18007a0f1`
- Instructions: 69
- Top mnemonics: `{'mov': 13, 'movabs': 13, 'imul': 10, 'xor': 9, 'sub': 6, 'shr': 5, 'push': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd945e5167d126e78, 0xcede280595297e50, 0x6d69ddce9480c96b, 0xf6e654aa11ebb108`
- Callers: 0

### All 16 VAs in cluster:

`0x180079fa9, 0x18007a543, 0x1800ddc3c, 0x18018c49a, 0x1800de05c, 0x1802100ef, 0x180022612, 0x1801f2937, 0x1801e1366, 0x180093bca, 0x1802282dc, 0x1800f4b36, 0x18013dcf6, 0x1800dde86, 0x1801901da, 0x1801b066c`

---

## Cluster #33: 15 functions (0.52%, cumul 62.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180011a72` (765 B)

- End VA: `0x180011d6f`
- Instructions: 184
- Top mnemonics: `{'mov': 66, 'movabs': 19, 'imul': 14, 'xor': 14, 'push': 8, 'shl': 8, 'pop': 8, 'cmp': 7}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xf32e2634254e151d, 0xcd73077be34d7424, 0xcd4419f4915f21d5, 0x94d049bb133111eb, 0x936f68a554ca8b8e`
- Callers: 2

### All 15 VAs in cluster:

`0x180011a72, 0x180221f80, 0x1800935c0, 0x1800e0c64, 0x1802074ae, 0x18016cbee, 0x18014b27e, 0x1801ab418, 0x1800738e6, 0x1800971ec, 0x1800215d4, 0x18009d80a, 0x1800d8852, 0x180184f0a, 0x1800c6a2a`

---

## Cluster #34: 14 functions (0.48%, cumul 62.51%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180181ad2` (657 B)

- End VA: `0x180181d63`
- Instructions: 159
- Top mnemonics: `{'mov': 62, 'pop': 16, 'movabs': 15, 'imul': 11, 'xor': 10, 'push': 8, 'sub': 8, 'shr': 8}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9f94789890338230, 0x554ffbf1a39c4b1, 0x44851ecda74fc3da, 0xdb98431907e479d3`
- Callers: 0

### All 14 VAs in cluster:

`0x180181ad2, 0x18001b003, 0x1801b3f35, 0x1800dd9f8, 0x18001b283, 0x180036782, 0x18007cac6, 0x1801fe9d6, 0x18007a6fa, 0x180064cae, 0x180205994, 0x18004a288, 0x180064e7a, 0x1800f0154`

---

## Cluster #35: 14 functions (0.48%, cumul 62.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d1e0` (19 B)

- End VA: `0x18022d1f3`
- Instructions: 10
- Top mnemonics: `{'mov': 4, 'push': 2, 'pop': 2, 'cmpsw': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 14 VAs in cluster:

`0x18022d1e0, 0x18022d220, 0x18022d600, 0x18022d640, 0x1801f2dd9, 0x1801f3063, 0x1801f33b4, 0x18022d1c0, 0x18022d200, 0x18022d5e0, 0x18022d620, 0x18022c400, 0x18022c420, 0x180291f20`

---

## Cluster #36: 14 functions (0.48%, cumul 63.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> movups -> movups`
- **Top mnemonics**: `jmp, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180394a93` (61 B)

- End VA: `0x180394ad0`
- Instructions: 10
- Top mnemonics: `{'mov': 5, 'movups': 2, 'jmp': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 14 VAs in cluster:

`0x180394a93, 0x1803aa6bb, 0x1803afca3, 0x1803e9449, 0x1803eefb7, 0x1803f508b, 0x180392a5a, 0x18039a058, 0x1803afe03, 0x1803b1cb7, 0x1803d55f8, 0x1803da5ed, 0x1803e69d0, 0x180409dc7`

---

## Cluster #37: 13 functions (0.45%, cumul 63.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800919d9` (3542 B)

- End VA: `0x1800927af`
- Instructions: 736
- Top mnemonics: `{'mov': 279, 'movabs': 88, 'xor': 65, 'imul': 63, 'cmp': 36, 'nop': 30, 'sub': 22, 'je': 17}`
- Direct calls: 0
- Indirect calls: 16
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2a957ad47aa85285, 0xc7a42eb05a270177, 0x1d5af454275da437, 0xd4a256303d6a9dcc`
- Callers: 0

### All 13 VAs in cluster:

`0x1800919d9, 0x180119fc2, 0x18012e3a2, 0x180014ddc, 0x180135362, 0x1801c67b0, 0x1801025bf, 0x1800d4211, 0x1801f5526, 0x1800ffa62, 0x1800ce476, 0x18020dc20, 0x180188208`

---

## Cluster #38: 13 functions (0.45%, cumul 64.37%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180249db0` (2853 B)

- End VA: `0x18024a8d5`
- Instructions: 762
- Top mnemonics: `{'mov': 250, 'cmp': 85, 'add': 61, 'lea': 56, 'sub': 38, 'jne': 25, 'jae': 21, 'shr': 18}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463`
- Callers: 1

### All 13 VAs in cluster:

`0x180249db0, 0x18024a8e0, 0x18024b410, 0x1802492a0, 0x1802679a0, 0x180268dd0, 0x1802665b0, 0x180267300, 0x180268730, 0x180265f30, 0x180266c80, 0x1802680b0, 0x1802658e0`

---

## Cluster #39: 12 functions (0.41%, cumul 64.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800846f2` (266 B)

- End VA: `0x1800847fc`
- Instructions: 71
- Top mnemonics: `{'mov': 21, 'push': 7, 'pop': 7, 'movabs': 6, 'imul': 6, 'shr': 5, 'xor': 5, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x8ea69548e4d16323, 0x94d049bb133111eb, 0x612d24ea52b9589, 0xa802282fbfea101c, 0x829ec7fcb5354fa9`
- Callers: 0

### All 12 VAs in cluster:

`0x1800846f2, 0x18006d1b8, 0x18001bfc4, 0x18004119e, 0x18005a7ec, 0x18006d770, 0x18008275a, 0x18009c506, 0x1800e5ece, 0x1801420f6, 0x1801421f6, 0x180131b83`

---

## Cluster #40: 11 functions (0.38%, cumul 65.17%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180106442` (193 B)

- End VA: `0x180106503`
- Instructions: 40
- Top mnemonics: `{'mov': 9, 'movabs': 7, 'xor': 7, 'imul': 5, 'shr': 4, 'sub': 2, 'and': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x625dd297848bbc74, 0xe648d015d90de1b1, 0x8830474b11631d6c, 0x168a32f5e69cf907`
- Callers: 0

### All 11 VAs in cluster:

`0x180106442, 0x1801869d0, 0x1800c7db0, 0x1801da420, 0x1800c8904, 0x1800d81f6, 0x1801c31fa, 0x1801da3aa, 0x18018d544, 0x180192002, 0x18021c3c2`

---

## Cluster #41: 9 functions (0.31%, cumul 65.48%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180177d4e` (181 B)

- End VA: `0x180177e03`
- Instructions: 38
- Top mnemonics: `{'mov': 8, 'movabs': 7, 'imul': 5, 'xor': 5, 'shr': 4, 'sub': 2, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xabf83f3bd1713886, 0x2a46978e7eeb1e2f, 0xf4c3aa1358a1f9a, 0x88f11ac5a27fa01e`
- Callers: 0

### All 9 VAs in cluster:

`0x180177d4e, 0x1800dad12, 0x1800690d6, 0x180189846, 0x180202028, 0x18007580e, 0x18000f4da, 0x1801504a4, 0x180222e04`

---

## Cluster #42: 9 functions (0.31%, cumul 65.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180048740` (1150 B)

- End VA: `0x180048bbe`
- Instructions: 264
- Top mnemonics: `{'mov': 60, 'xor': 41, 'imul': 32, 'movabs': 22, 'cmp': 20, 'je': 11, 'jne': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x80ed6a117d4cd8fd, 0xa0ddabdabd513ff4, 0xd4e9f62e47021f75, 0xcd1e0ecaa86c4476`
- Callers: 0

### All 9 VAs in cluster:

`0x180048740, 0x18014e3ef, 0x180190929, 0x180048bbe, 0x180070be2, 0x1800174ba, 0x1801df7b4, 0x1800182c2, 0x18014d4ee`

---

## Cluster #43: 9 functions (0.31%, cumul 66.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18018bbbc` (438 B)

- End VA: `0x18018bd72`
- Instructions: 117
- Top mnemonics: `{'mov': 36, 'imul': 15, 'shr': 15, 'xor': 15, 'movabs': 11, 'push': 8, 'pop': 8, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4a09eff1b3e68378, 0x705d68873b34d687, 0x8a43afc7a6a32ba, 0x9423f44c92ce400d`
- Callers: 0

### All 9 VAs in cluster:

`0x18018bbbc, 0x1802269b6, 0x180069fee, 0x18009c606, 0x18004bd5a, 0x18004d474, 0x180076f88, 0x18012bbd8, 0x1801bc758`

---

## Cluster #44: 9 functions (0.31%, cumul 66.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18004f2c4` (2096 B)

- End VA: `0x18004faf4`
- Instructions: 432
- Top mnemonics: `{'mov': 117, 'movabs': 74, 'imul': 56, 'xor': 54, 'sub': 19, 'pop': 16, 'call': 12, 'cmp': 9}`
- Direct calls: 2
- Indirect calls: 10
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf0568850d52720dd, 0xc8eaeb6235407f9f, 0x9e08127f6b492626, 0x4ded588af2faaa93`
- Callers: 0

### All 9 VAs in cluster:

`0x18004f2c4, 0x18010bab5, 0x1801778ac, 0x18014ea14, 0x180185c19, 0x1801a3f26, 0x1800d37ff, 0x18007a8c6, 0x1800d3b18`

---

## Cluster #45: 9 functions (0.31%, cumul 66.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180223bf1` (758 B)

- End VA: `0x180223ee7`
- Instructions: 184
- Top mnemonics: `{'mov': 47, 'xor': 23, 'imul': 18, 'movabs': 13, 'add': 12, 'cmp': 12, 'push': 8, 'pop': 8}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7e645a74a68e0ebe, 0xf8802a0964b1dfd0, 0xc52f698c13ea9694, 0x5dc3089d561a9f7d`
- Callers: 4

### All 9 VAs in cluster:

`0x180223bf1, 0x1802249b0, 0x18022365e, 0x180223ee7, 0x18022392f, 0x1802241ae, 0x180224728, 0x18021b04e, 0x18008836d`

---

## Cluster #46: 9 functions (0.31%, cumul 67.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800d0e58` (1066 B)

- End VA: `0x1800d1282`
- Instructions: 227
- Top mnemonics: `{'mov': 67, 'xor': 36, 'movabs': 29, 'imul': 27, 'pop': 16, 'push': 8, 'jne': 6, 'sub': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xdf3ed23fc487a9fe, 0xcd62bf6390225d89, 0xb1fe7ec953a2cab3, 0x52d4a998b1643a73, 0x94d049bb133111eb`
- Callers: 0

### All 9 VAs in cluster:

`0x1800d0e58, 0x1800d1282, 0x1800cf7fd, 0x1800d260c, 0x1800d07a1, 0x1800d0148, 0x1800cfe16, 0x1800d0482, 0x180170f3a`

---

## Cluster #47: 9 functions (0.31%, cumul 67.35%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> mov`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023c5f0` (107 B)

- End VA: `0x18023c65b`
- Instructions: 19
- Top mnemonics: `{'mov': 15, 'sub': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 9 VAs in cluster:

`0x18023c5f0, 0x18023cb00, 0x1802765f0, 0x180276610, 0x180276630, 0x180276650, 0x180276670, 0x180276690, 0x18022b5b4`

---

## Cluster #48: 9 functions (0.31%, cumul 67.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180264070` (1599 B)

- End VA: `0x1802646af`
- Instructions: 426
- Top mnemonics: `{'mov': 157, 'cmp': 26, 'add': 24, 'and': 17, 'prefetcht0': 17, 'sub': 16, 'lea': 16, 'shr': 14}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 6

### All 9 VAs in cluster:

`0x180264070, 0x1802652a0, 0x180263a60, 0x180264c90, 0x180262e80, 0x180263480, 0x1802646b0, 0x1802628d0, 0x180262330`

---

## Cluster #49: 8 functions (0.28%, cumul 67.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180199dad` (2702 B)

- End VA: `0x18019a83b`
- Instructions: 548
- Top mnemonics: `{'mov': 168, 'imul': 79, 'xor': 74, 'movabs': 70, 'sub': 22, 'call': 21, 'je': 13, 'cmp': 11}`
- Direct calls: 2
- Indirect calls: 19
- IAT refs: []
- Hot constants: `0xf91d630980f7e12d, 0xd1a6315b72acea8f, 0xab2d8c806e815e78, 0x94d049bb133111eb, 0xfe6ab35fa0f06ee6`
- Callers: 0

### All 8 VAs in cluster:

`0x180199dad, 0x180174484, 0x1801e3ca8, 0x18008978c, 0x18001ec48, 0x1801df2d0, 0x180009466, 0x18019bf47`

---

## Cluster #50: 8 functions (0.28%, cumul 68.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800e6886` (578 B)

- End VA: `0x1800e6ac8`
- Instructions: 117
- Top mnemonics: `{'movabs': 26, 'mov': 21, 'imul': 18, 'xor': 16, 'shr': 4, 'push': 3, 'test': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe489fc3f715c28f, 0x4e5eca92ce103299, 0xb93af3dad1a18664, 0x2f221810862e67de`
- Callers: 0

### All 8 VAs in cluster:

`0x1800e6886, 0x1801b11b0, 0x18021acb8, 0x1801ed262, 0x1800ca812, 0x1800ca71d, 0x180011980, 0x180049ad4`

---

## Cluster #51: 8 functions (0.28%, cumul 68.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18014cb8c` (647 B)

- End VA: `0x18014ce13`
- Instructions: 153
- Top mnemonics: `{'mov': 22, 'movabs': 19, 'xor': 18, 'imul': 15, 'movzx': 13, 'cmp': 12, 'shl': 7, 'or': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xdd050de91140df6d, 0x94d049bb133111eb, 0xdd99f93c4022726d, 0x7efab3304c3405f1, 0x5cf14cf302a0a7df`
- Callers: 0

### All 8 VAs in cluster:

`0x18014cb8c, 0x1801023fc, 0x1800fea8f, 0x18008fa42, 0x1800a5ce8, 0x18001f1da, 0x18001e3c0, 0x1800e168e`

---

## Cluster #52: 8 functions (0.28%, cumul 68.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801f8bfb` (912 B)

- End VA: `0x1801f8f8b`
- Instructions: 210
- Top mnemonics: `{'mov': 89, 'imul': 19, 'xor': 18, 'movabs': 14, 'sub': 10, 'add': 9, 'push': 8, 'pop': 8}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3f685461d8ba291c, 0x68837c0c8f52248c, 0xbacb68346fc8683, 0x5968af66e51af74f`
- Callers: 0

### All 8 VAs in cluster:

`0x1801f8bfb, 0x1800febc9, 0x1801b92f4, 0x1800cfbd5, 0x18020d194, 0x18020cf5e, 0x1801f2a1c, 0x18019326a`

---

## Cluster #53: 8 functions (0.28%, cumul 69.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180241ec0` (2087 B)

- End VA: `0x1802426e7`
- Instructions: 546
- Top mnemonics: `{'mov': 204, 'cmp': 47, 'lea': 39, 'add': 39, 'sub': 35, 'test': 14, 'jne': 14, 'jae': 12}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 1

### All 8 VAs in cluster:

`0x180241ec0, 0x1802426f0, 0x180242f20, 0x180243f50, 0x180244780, 0x180244fb0, 0x1802363c0, 0x18023c0b0`

---

## Cluster #54: 7 functions (0.24%, cumul 69.28%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800909a4` (3696 B)

- End VA: `0x180091814`
- Instructions: 719
- Top mnemonics: `{'mov': 164, 'movabs': 132, 'imul': 102, 'xor': 87, 'sub': 32, 'cmp': 26, 'neg': 20, 'jne': 19}`
- Direct calls: 4
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0x492faf039c530782, 0x94d049bb133111eb, 0x47c938014b557513, 0x83ee84b8e7586777, 0x88acb4733e977e60`
- Callers: 0

### All 7 VAs in cluster:

`0x1800909a4, 0x18008bfbb, 0x180187604, 0x1800cc5a1, 0x1800105ba, 0x1801cdcb8, 0x1801f4194`

---

## Cluster #55: 7 functions (0.24%, cumul 69.52%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cf62d` (181 B)

- End VA: `0x1800cf6e2`
- Instructions: 42
- Top mnemonics: `{'mov': 11, 'imul': 6, 'xor': 6, 'movabs': 5, 'shr': 4, 'sub': 2, 'push': 1, 'neg': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xcf8b081564ee946b, 0x94d049bb133111eb, 0x96337b191989b63e, 0xca4268dfc37651a3, 0xf5843d7fff714d80`
- Callers: 0

### All 7 VAs in cluster:

`0x1800cf62d, 0x1800f2232, 0x18018cc8c, 0x1801c13dc, 0x1801f3620, 0x180039796, 0x1801ca61e`

---

## Cluster #56: 7 functions (0.24%, cumul 69.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18018bf5e` (928 B)

- End VA: `0x18018c2fe`
- Instructions: 233
- Top mnemonics: `{'mov': 100, 'movabs': 17, 'cmp': 15, 'xor': 14, 'imul': 13, 'shr': 10, 'push': 8, 'je': 8}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x88db50ea7fdf8a9b, 0x229787209699d34c, 0xa912224a79097e3d, 0xdfd4e55652373f79`
- Callers: 0

### All 7 VAs in cluster:

`0x18018bf5e, 0x1800fde08, 0x18009dd2e, 0x1800efc94, 0x18009e100, 0x18005f3c2, 0x1800fd502`

---

## Cluster #57: 7 functions (0.24%, cumul 70.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18014cf43` (425 B)

- End VA: `0x18014d0ec`
- Instructions: 102
- Top mnemonics: `{'mov': 23, 'xor': 15, 'imul': 13, 'movabs': 12, 'cmp': 4, 'push': 3, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3f3bba641268a0d7, 0x25f2a744ea8fda31, 0x1c7854249f5d13e9, 0xb4b02f3720320612`
- Callers: 0

### All 7 VAs in cluster:

`0x18014cf43, 0x1801083ae, 0x18014d3a6, 0x18019080c, 0x180218e49, 0x18014b19c, 0x180200b58`

---

## Cluster #58: 7 functions (0.24%, cumul 70.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18025ea60` (3715 B)

- End VA: `0x18025f8e3`
- Instructions: 1055
- Top mnemonics: `{'mov': 409, 'cmp': 98, 'sub': 80, 'lea': 67, 'jmp': 51, 'add': 47, 'je': 42, 'call': 37}`
- Direct calls: 37
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463`
- Callers: 0
- **Inferred role**: orchestrator

### All 7 VAs in cluster:

`0x18025ea60, 0x180248060, 0x180258ea0, 0x1802514e0, 0x1802542b0, 0x180252470, 0x180253370`

---

## Cluster #59: 7 functions (0.24%, cumul 70.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802797e0` (2429 B)

- End VA: `0x18027a15d`
- Instructions: 628
- Top mnemonics: `{'mov': 226, 'cmp': 69, 'add': 54, 'lea': 45, 'sub': 28, 'xor': 24, 'jae': 23, 'jne': 18}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 7 VAs in cluster:

`0x1802797e0, 0x18027a8e0, 0x18027b070, 0x18027a160, 0x180250ec0, 0x180261d60, 0x180281780`

---

## Cluster #60: 6 functions (0.21%, cumul 70.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801906a3` (130 B)

- End VA: `0x180190725`
- Instructions: 31
- Top mnemonics: `{'mov': 10, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 1, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa0d8c96b9fd891e0, 0x406fe5c0429bbc3e, 0x2d191aab816d3a82`
- Callers: 0

### All 6 VAs in cluster:

`0x1801906a3, 0x1801f3527, 0x18003a712, 0x1800011e6, 0x1801ed14f, 0x180190135`

---

## Cluster #61: 6 functions (0.21%, cumul 70.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18021569e` (2130 B)

- End VA: `0x180215ef0`
- Instructions: 478
- Top mnemonics: `{'mov': 210, 'cmp': 45, 'movabs': 35, 'xor': 30, 'imul': 26, 'jne': 22, 'sub': 21, 'je': 19}`
- Direct calls: 0
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa1e495568e8b9539, 0xa4549e7363d76b6b, 0x8df5d6452f25d34b, 0xb2a4cc679616742b`
- Callers: 0

### All 6 VAs in cluster:

`0x18021569e, 0x180006726, 0x180130c52, 0x180171108, 0x1801fecc6, 0x180171378`

---

## Cluster #62: 6 functions (0.21%, cumul 71.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18013a602` (541 B)

- End VA: `0x18013a81f`
- Instructions: 133
- Top mnemonics: `{'mov': 37, 'pop': 16, 'xor': 11, 'movabs': 10, 'imul': 9, 'push': 8, 'shr': 8, 'lea': 6}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xaeb3bbd7724cc86b, 0xc73f03ea828127f9, 0x5689c7c34ad82e23, 0x2e5e02dc27118bf5`
- Callers: 0

### All 6 VAs in cluster:

`0x18013a602, 0x180142b3b, 0x1801b8eeb, 0x1800cb7d0, 0x18000b398, 0x18001d88c`

---

## Cluster #63: 6 functions (0.21%, cumul 71.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000bcfa` (5672 B)

- End VA: `0x18000d322`
- Instructions: 1771
- Top mnemonics: `{'mov': 701, 'xor': 329, 'add': 323, 'rol': 224, 'and': 62, 'or': 40, 'pop': 16, 'bswap': 16}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xedda79941a18f147, 0x94d049bb133111eb, 0x540285370fd99714, 0xed6025995e3c334e, 0x3fbd985c18c20823`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 6 VAs in cluster:

`0x18000bcfa, 0x180077131, 0x18005b28a, 0x18004d8f2, 0x180175e39, 0x180098277`

---

## Cluster #64: 6 functions (0.21%, cumul 71.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180084320` (255 B)

- End VA: `0x18008441f`
- Instructions: 65
- Top mnemonics: `{'mov': 12, 'xor': 10, 'movabs': 9, 'imul': 7, 'cmp': 5, 'push': 3, 'shr': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x426e076a7fc0755f, 0x4cbc1ac7f53998a0, 0x4a687c263084b205, 0x3fd618062cd48025`
- Callers: 0

### All 6 VAs in cluster:

`0x180084320, 0x180025da8, 0x18016e5ee, 0x18000fc42, 0x18000fb76, 0x18014a172`

---

## Cluster #65: 6 functions (0.21%, cumul 71.73%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18013d760` (97 B)

- End VA: `0x18013d7c1`
- Instructions: 32
- Top mnemonics: `{'push': 8, 'pop': 8, 'mov': 4, 'lea': 2, 'movaps': 2, 'sub': 1, 'xor': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 6 VAs in cluster:

`0x18013d760, 0x18011a906, 0x18013d7c2, 0x18013d812, 0x18011a962, 0x1800151b1`

---

## Cluster #66: 6 functions (0.21%, cumul 71.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801bfc50` (192 B)

- End VA: `0x1801bfd10`
- Instructions: 49
- Top mnemonics: `{'push': 8, 'pop': 8, 'mov': 7, 'movaps': 4, 'lea': 3, 'movdqa': 2, 'cmp': 2, 'jb': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x2e4bef43d1101fb7, 0x54ad74d252d146ad`
- Callers: 0

### All 6 VAs in cluster:

`0x1801bfc50, 0x1801bfb92, 0x180096f8c, 0x1801308f6, 0x1800463f6, 0x1801d1300`

---

## Cluster #67: 6 functions (0.21%, cumul 72.15%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801abb68` (1309 B)

- End VA: `0x1801ac085`
- Instructions: 281
- Top mnemonics: `{'mov': 72, 'xor': 56, 'imul': 43, 'movabs': 35, 'call': 11, 'sub': 9, 'push': 8, 'pop': 8}`
- Direct calls: 5
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0xa1ffb29dc2121253, 0x94d049bb133111eb, 0x693f59b773ab2bee, 0xf08cb5887f44510a, 0xd408346176222774`
- Callers: 0

### All 6 VAs in cluster:

`0x1801abb68, 0x1801b0ceb, 0x180175268, 0x1801f5091, 0x180050496, 0x180082ff4`

---

## Cluster #68: 6 functions (0.21%, cumul 72.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180110e48` (442 B)

- End VA: `0x180111002`
- Instructions: 111
- Top mnemonics: `{'mov': 40, 'movabs': 9, 'push': 8, 'xor': 8, 'pop': 8, 'imul': 7, 'cmp': 6, 'je': 4}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc9b8fed98c0eef99, 0xbe3fc6e1fbf7a205, 0x7caea7184b656831, 0x708c01f39548adbc`
- Callers: 0

### All 6 VAs in cluster:

`0x180110e48, 0x18010fadc, 0x1801ff33e, 0x18010fd8c, 0x180076e7a, 0x180084c7c`

---

## Cluster #69: 6 functions (0.21%, cumul 72.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180272f20` (113 B)

- End VA: `0x180272f91`
- Instructions: 30
- Top mnemonics: `{'mov': 18, 'add': 2, 'call': 2, 'push': 1, 'sub': 1, 'cmp': 1, 'jae': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 6 VAs in cluster:

`0x180272f20, 0x180272fa0, 0x180273130, 0x1802731b0, 0x180273340, 0x1802733c0`

---

## Cluster #70: 5 functions (0.17%, cumul 72.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18018cb4a` (322 B)

- End VA: `0x18018cc8c`
- Instructions: 94
- Top mnemonics: `{'mov': 25, 'push': 8, 'xor': 8, 'pop': 8, 'cmp': 5, 'je': 5, 'add': 5, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x653dbd1f241bc938, 0x1a4eb2fe823055ca, 0x93af5e5a30ac607c`
- Callers: 0

### All 5 VAs in cluster:

`0x18018cb4a, 0x1800010f2, 0x1801dc588, 0x18012efbe, 0x18004bc90`

---

## Cluster #71: 5 functions (0.17%, cumul 72.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801dfa5e` (284 B)

- End VA: `0x1801dfb7a`
- Instructions: 83
- Top mnemonics: `{'mov': 15, 'pop': 14, 'push': 7, 'imul': 7, 'xor': 7, 'movabs': 4, 'cmp': 4, 'jne': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf7ffa0f23aef68bf, 0x24de97faa7ae62ad, 0xeac97d1266cd86d4`
- Callers: 0

### All 5 VAs in cluster:

`0x1801dfa5e, 0x180005a30, 0x180107c74, 0x180084900, 0x1801b54a0`

---

## Cluster #72: 5 functions (0.17%, cumul 73.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, sub`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18005ee7a` (753 B)

- End VA: `0x18005f16b`
- Instructions: 200
- Top mnemonics: `{'mov': 79, 'pop': 16, 'sub': 13, 'movabs': 13, 'xor': 11, 'imul': 9, 'push': 8, 'shl': 8}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x53f665780d4df3ec, 0x957319fe821d3b21, 0x336e71f886a96bea, 0x901b846efa4bc30f`
- Callers: 0

### All 5 VAs in cluster:

`0x18005ee7a, 0x18006d4d4, 0x18005cde6, 0x180095920, 0x180019c40`

---

## Cluster #73: 5 functions (0.17%, cumul 73.26%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800493c9` (767 B)

- End VA: `0x1800496c8`
- Instructions: 187
- Top mnemonics: `{'mov': 38, 'xor': 25, 'imul': 19, 'add': 15, 'cmp': 14, 'movabs': 11, 'push': 8, 'ja': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcee6f28ed3549ea1, 0xd8ce4976af0c68ed, 0xd0d2c698f072b0a9, 0xa9626f36b81f26bb`
- Callers: 0

### All 5 VAs in cluster:

`0x1800493c9, 0x180049805, 0x18014d239, 0x18014ce13, 0x1800cb9ba`

---

## Cluster #74: 5 functions (0.17%, cumul 73.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18017acaa` (402 B)

- End VA: `0x18017ae3c`
- Instructions: 98
- Top mnemonics: `{'mov': 26, 'movabs': 12, 'xor': 10, 'imul': 9, 'cmp': 8, 'shr': 4, 'je': 4, 'jne': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7a36b0ad187f76da, 0xc292127df08a88f3, 0x917a21c6b69f252f, 0xa445e276d072fc2a`
- Callers: 0

### All 5 VAs in cluster:

`0x18017acaa, 0x1801c0322, 0x1801f4fa0, 0x180082f36, 0x180177e04`

---

## Cluster #75: 5 functions (0.17%, cumul 73.60%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801f2bd3` (159 B)

- End VA: `0x1801f2c72`
- Instructions: 38
- Top mnemonics: `{'mov': 10, 'movabs': 5, 'imul': 4, 'shr': 4, 'xor': 4, 'sub': 2, 'push': 1, 'shl': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc9a02890235f6fe3, 0xd615e7e7657a63b6, 0x7ffffffffff, 0x18593336c6bb25c7`
- Callers: 0

### All 5 VAs in cluster:

`0x1801f2bd3, 0x180190609, 0x1801ed1cb, 0x18013dc24, 0x18012ec1a`

---

## Cluster #76: 5 functions (0.17%, cumul 73.77%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180207a4a` (136 B)

- End VA: `0x180207ad2`
- Instructions: 32
- Top mnemonics: `{'mov': 11, 'imul': 5, 'xor': 5, 'shr': 3, 'sub': 2, 'movabs': 2, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa3842dfa42d73171`
- Callers: 1

### All 5 VAs in cluster:

`0x180207a4a, 0x180207818, 0x18012edc8, 0x1802076ea, 0x1802079ca`

---

## Cluster #77: 5 functions (0.17%, cumul 73.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> add -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802384b0` (23 B)

- End VA: `0x1802384c7`
- Instructions: 9
- Top mnemonics: `{'pop': 5, 'mov': 2, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 5 VAs in cluster:

`0x1802384b0, 0x180238954, 0x180238b16, 0x180239ea9, 0x18023483d`

---

## Cluster #78: 5 functions (0.17%, cumul 74.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802616b0` (880 B)

- End VA: `0x180261a20`
- Instructions: 234
- Top mnemonics: `{'mov': 87, 'cmp': 24, 'add': 23, 'lea': 20, 'push': 7, 'jmp': 7, 'jae': 7, 'pop': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x1802616b0, 0x180274070, 0x1802743d0, 0x180273d50, 0x180234c50`

---

## Cluster #79: 5 functions (0.17%, cumul 74.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18024f950` (3654 B)

- End VA: `0x180250796`
- Instructions: 896
- Top mnemonics: `{'mov': 350, 'cmp': 80, 'lea': 61, 'sub': 54, 'add': 51, 'jmp': 28, 'imul': 26, 'movdqu': 26}`
- Direct calls: 18
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbfa56300, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463`
- Callers: 4

### All 5 VAs in cluster:

`0x18024f950, 0x180253ca0, 0x180235eb0, 0x18023ec10, 0x180238cc0`

---

## Cluster #80: 5 functions (0.17%, cumul 74.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18025b420` (2260 B)

- End VA: `0x18025bcf4`
- Instructions: 609
- Top mnemonics: `{'mov': 238, 'cmp': 61, 'add': 46, 'sub': 45, 'lea': 45, 'jmp': 22, 'call': 19, 'cmovb': 10}`
- Direct calls: 19
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 5 VAs in cluster:

`0x18025b420, 0x18025ca70, 0x1802602e0, 0x1802560c0, 0x1802573a0`

---

## Cluster #81: 5 functions (0.17%, cumul 74.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18025a590` (3713 B)

- End VA: `0x18025b411`
- Instructions: 1065
- Top mnemonics: `{'mov': 343, 'cmp': 105, 'lea': 80, 'sub': 67, 'jmp': 51, 'add': 49, 'je': 48, 'jne': 34}`
- Direct calls: 29
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbfa56300`
- Callers: 0
- **Inferred role**: orchestrator

### All 5 VAs in cluster:

`0x18025a590, 0x180259ba0, 0x18025f8f0, 0x18025e0c0, 0x180260bc0`

---

## Cluster #82: 4 functions (0.14%, cumul 74.78%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801391e5` (416 B)

- End VA: `0x180139385`
- Instructions: 121
- Top mnemonics: `{'mov': 32, 'xor': 16, 'push': 8, 'imul': 8, 'pop': 8, 'movabs': 7, 'add': 6, 'shr': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x952cb58fc522e410, 0x3a2f0af6e8e14551, 0x8f7a8012cf41647c, 0x2e0917bc74259a2a`
- Callers: 0

### All 4 VAs in cluster:

`0x1801391e5, 0x180005bb8, 0x180206eb2, 0x1801aca7c`

---

## Cluster #83: 4 functions (0.14%, cumul 74.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180200836` (288 B)

- End VA: `0x180200956`
- Instructions: 77
- Top mnemonics: `{'mov': 16, 'push': 8, 'pop': 8, 'movabs': 7, 'imul': 7, 'xor': 7, 'shr': 4, 'cmp': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4296cf599d4751df, 0x9ac67d9fb94f2fc7, 0x1ee09be2b416fe18, 0x4296cf599d4751df`
- Callers: 0

### All 4 VAs in cluster:

`0x180200836, 0x18010fc70, 0x18000a8d6, 0x18000a52b`

---

## Cluster #84: 4 functions (0.14%, cumul 75.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180067050` (7184 B)

- End VA: `0x180068c60`
- Instructions: 1497
- Top mnemonics: `{'mov': 452, 'xor': 306, 'imul': 205, 'movabs': 187, 'lea': 50, 'cmp': 48, 'add': 41, 'jne': 39}`
- Direct calls: 31
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8701aae495b4fd65, 0x5628b40b5abf39d5, 0x3f9fa6033effd074, 0x1fc0607d70017151`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 4 VAs in cluster:

`0x180067050, 0x180015fea, 0x1801b7103, 0x1801b6722`

---

## Cluster #85: 4 functions (0.14%, cumul 75.19%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180290e90` (129 B)

- End VA: `0x180290f11`
- Instructions: 40
- Top mnemonics: `{'mov': 13, 'push': 6, 'pop': 6, 'lea': 4, 'cmp': 3, 'add': 2, 'shl': 2, 'ja': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x180290e90, 0x18001fd7c, 0x18001dc1c, 0x1800d752c`

---

## Cluster #86: 4 functions (0.14%, cumul 75.33%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801c1c70` (417 B)

- End VA: `0x1801c1e11`
- Instructions: 103
- Top mnemonics: `{'mov': 30, 'movabs': 11, 'push': 8, 'imul': 8, 'xor': 8, 'pop': 8, 'sub': 5, 'lea': 5}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x10b01861adde6140, 0x938d42ebbf2ad341, 0x1534ec6f42e0facd, 0xb6fe29e787cc08ad`
- Callers: 0

### All 4 VAs in cluster:

`0x1801c1c70, 0x1801f7f26, 0x18002f784, 0x1800f02e6`

---

## Cluster #87: 4 functions (0.14%, cumul 75.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801ad714` (366 B)

- End VA: `0x1801ad882`
- Instructions: 99
- Top mnemonics: `{'mov': 29, 'xor': 10, 'push': 8, 'movabs': 8, 'pop': 8, 'imul': 7, 'shr': 6, 'call': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xdda3c0d8a06a1420, 0xb02c4adb6364d9e0, 0x1b8ccd438b37e98d, 0x9a2bcebeceb1abb9`
- Callers: 0

### All 4 VAs in cluster:

`0x1801ad714, 0x180209344, 0x18004ef86, 0x18003a79a`

---

## Cluster #88: 4 functions (0.14%, cumul 75.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18004f09c` (196 B)

- End VA: `0x18004f160`
- Instructions: 50
- Top mnemonics: `{'mov': 16, 'imul': 6, 'movabs': 4, 'xor': 4, 'cmp': 4, 'shr': 3, 'neg': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xfbd0a58d90a75ce9, 0x62144d58ebfb7e45, 0x377a7864413007b1`
- Callers: 0

### All 4 VAs in cluster:

`0x18004f09c, 0x18013e51c, 0x18016bf56, 0x1800d7d6c`

---

## Cluster #89: 4 functions (0.14%, cumul 75.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801c6386` (726 B)

- End VA: `0x1801c665c`
- Instructions: 179
- Top mnemonics: `{'mov': 48, 'movabs': 22, 'pop': 16, 'imul': 15, 'xor': 15, 'sub': 10, 'push': 8, 'add': 7}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2a767bac123fa076, 0x13f47f9ee175edcf, 0xb0569bec21c6546d, 0x1e62d5b944e3aa5e`
- Callers: 0

### All 4 VAs in cluster:

`0x1801c6386, 0x180098df0, 0x180078756, 0x1800fe42e`

---

## Cluster #90: 4 functions (0.14%, cumul 75.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180082ba4` (163 B)

- End VA: `0x180082c47`
- Instructions: 45
- Top mnemonics: `{'mov': 15, 'imul': 4, 'xor': 4, 'movabs': 3, 'shr': 3, 'cmp': 3, 'je': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x701049f59da993f6, 0xf85b643ca8c1e541`
- Callers: 0

### All 4 VAs in cluster:

`0x180082ba4, 0x180097d48, 0x1801dc9c6, 0x18011a9ac`

---

## Cluster #91: 4 functions (0.14%, cumul 76.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18013f40b` (322 B)

- End VA: `0x18013f54d`
- Instructions: 85
- Top mnemonics: `{'mov': 23, 'push': 8, 'pop': 8, 'movabs': 7, 'xor': 7, 'imul': 5, 'shr': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe80638796e584c87, 0x86437006f0ee6838, 0x84789cd511bd2fe2, 0x977bae9e7605fe10`
- Callers: 0

### All 4 VAs in cluster:

`0x18013f40b, 0x180281670, 0x1801f747c, 0x1800cf1b4`

---

## Cluster #92: 4 functions (0.14%, cumul 76.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800d8b34` (812 B)

- End VA: `0x1800d8e60`
- Instructions: 180
- Top mnemonics: `{'mov': 49, 'xor': 29, 'imul': 21, 'movabs': 19, 'push': 8, 'movaps': 8, 'pop': 8, 'sub': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x865633027227975b, 0x69fa6bb061a0b94, 0x94d049bb133111eb, 0x1af378dbb647f788, 0xf5cb7523b9b44f79`
- Callers: 0

### All 4 VAs in cluster:

`0x1800d8b34, 0x1800d9183, 0x1800d94ac, 0x1800d8e60`

---

## Cluster #93: 4 functions (0.14%, cumul 76.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801c146e` (155 B)

- End VA: `0x1801c1509`
- Instructions: 35
- Top mnemonics: `{'mov': 10, 'movabs': 6, 'imul': 5, 'xor': 5, 'shr': 3, 'push': 1, 'cmp': 1, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9046ceff6dac302f, 0xe3a7cc1a2293b25, 0xbfc25f7e04c485e6, 0xd889559784663709`
- Callers: 1

### All 4 VAs in cluster:

`0x1801c146e, 0x1801f35a9, 0x1801f33c6, 0x1800f371e`

---

## Cluster #94: 4 functions (0.14%, cumul 76.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180131dd6` (662 B)

- End VA: `0x18013206c`
- Instructions: 165
- Top mnemonics: `{'mov': 33, 'pop': 24, 'movabs': 19, 'xor': 17, 'imul': 16, 'push': 8, 'add': 8, 'sub': 6}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf3ce17b9b0953317, 0x1224dda3dffd39a3, 0x3d155e9fa41b684, 0xd1e527b19ab88387`
- Callers: 0

### All 4 VAs in cluster:

`0x180131dd6, 0x18011152c, 0x18011d3a3, 0x1801e57b2`

---

## Cluster #95: 4 functions (0.14%, cumul 76.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237a80` (849 B)

- End VA: `0x180237dd1`
- Instructions: 188
- Top mnemonics: `{'mov': 85, 'cmp': 15, 'lea': 14, 'push': 7, 'add': 7, 'pop': 7, 'sub': 6, 'jmp': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 4 VAs in cluster:

`0x180237a80, 0x180234260, 0x18023a880, 0x1802380f0`

---

## Cluster #96: 4 functions (0.14%, cumul 76.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> pop -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180261d3b` (22 B)

- End VA: `0x180261d51`
- Instructions: 7
- Top mnemonics: `{'pop': 4, 'mov': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 4 VAs in cluster:

`0x180261d3b, 0x180237178, 0x180281c20, 0x18023afbf`

---

## Cluster #97: 4 functions (0.14%, cumul 76.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180246200` (2589 B)

- End VA: `0x180246c1d`
- Instructions: 670
- Top mnemonics: `{'mov': 247, 'cmp': 65, 'add': 60, 'lea': 51, 'sub': 33, 'movdqu': 26, 'jmp': 13, 'jne': 13}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 0

### All 4 VAs in cluster:

`0x180246200, 0x180246c20, 0x180247640, 0x1802457e0`

---

## Cluster #98: 4 functions (0.14%, cumul 76.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18024cda0` (3725 B)

- End VA: `0x18024dc2d`
- Instructions: 967
- Top mnemonics: `{'mov': 320, 'cmp': 111, 'add': 86, 'lea': 69, 'sub': 47, 'jne': 39, 'shr': 24, 'seta': 20}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463`
- Callers: 0

### All 4 VAs in cluster:

`0x18024cda0, 0x18024dc30, 0x18024eac0, 0x18024bf40`

---

## Cluster #99: 4 functions (0.14%, cumul 77.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18025bd00` (3435 B)

- End VA: `0x18025ca6b`
- Instructions: 979
- Top mnemonics: `{'mov': 378, 'cmp': 85, 'sub': 78, 'lea': 66, 'jmp': 53, 'add': 48, 'call': 37, 'je': 36}`
- Direct calls: 37
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbfa56300, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbfa56300`
- Callers: 0
- **Inferred role**: orchestrator

### All 4 VAs in cluster:

`0x18025bd00, 0x18025d350, 0x180257ad0, 0x1802567f0`

---

## Cluster #100: 4 functions (0.14%, cumul 77.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180278034` (1754 B)

- End VA: `0x18027870e`
- Instructions: 470
- Top mnemonics: `{'mov': 166, 'cmp': 59, 'add': 41, 'lea': 30, 'sub': 23, 'jae': 21, 'jne': 15, 'jmp': 10}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 4 VAs in cluster:

`0x180278034, 0x18027876e, 0x180278d10, 0x1802792a0`

---

## Cluster #101: 4 functions (0.14%, cumul 77.40%)

- **Size bucket**: ?
- **Prologue**: `lea -> jmp`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18027870e` (10 B)

- End VA: `0x180278718`
- Instructions: 2
- Top mnemonics: `{'lea': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 4 VAs in cluster:

`0x18027870e, 0x180278ca9, 0x18027923a, 0x1802797ca`

---

## Cluster #102: 3 functions (0.10%, cumul 77.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801f2e92` (118 B)

- End VA: `0x1801f2f08`
- Instructions: 28
- Top mnemonics: `{'mov': 9, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 1, 'sub': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x902a613b2b8bc3e, 0x357b1a651c97cb5c, 0xfbfa190f38eeea76`
- Callers: 0

### All 3 VAs in cluster:

`0x1801f2e92, 0x180001264, 0x18012ed64`

---

## Cluster #103: 3 functions (0.10%, cumul 77.61%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180007f60` (797 B)

- End VA: `0x18000827d`
- Instructions: 171
- Top mnemonics: `{'mov': 59, 'movabs': 25, 'imul': 18, 'xor': 17, 'jmp': 8, 'sub': 7, 'shr': 7, 'add': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x872f77c3d4fddb2c`
- Callers: 0

### All 3 VAs in cluster:

`0x180007f60, 0x18017ba8d, 0x1801b8022`

---

## Cluster #104: 3 functions (0.10%, cumul 77.71%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18001445f` (511 B)

- End VA: `0x18001465e`
- Instructions: 128
- Top mnemonics: `{'mov': 37, 'pop': 16, 'movabs': 15, 'xor': 12, 'imul': 10, 'push': 8, 'sub': 5, 'shr': 5}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7ef3766fcb23bf9f, 0x8ac23a1197b3d0e4, 0x9e69278fc5c25961, 0xd186c11ef31cef73`
- Callers: 0

### All 3 VAs in cluster:

`0x18001445f, 0x1801e8816, 0x18006a4b8`

---

## Cluster #105: 3 functions (0.10%, cumul 77.82%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801db744` (908 B)

- End VA: `0x1801dbad0`
- Instructions: 203
- Top mnemonics: `{'mov': 53, 'xor': 40, 'imul': 27, 'movabs': 24, 'push': 8, 'lea': 8, 'pop': 8, 'sub': 6}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x4a6b6162898543d7, 0x94d049bb133111eb, 0x19659318c6ceb7ab, 0xdac8dacbef6558bc, 0xc2f2a6da5ab8be43`
- Callers: 0

### All 3 VAs in cluster:

`0x1801db744, 0x180083404, 0x180014731`

---

## Cluster #106: 3 functions (0.10%, cumul 77.92%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180019a62` (478 B)

- End VA: `0x180019c40`
- Instructions: 121
- Top mnemonics: `{'mov': 51, 'xor': 9, 'call': 9, 'lea': 8, 'push': 7, 'pop': 7, 'movups': 6, 'movabs': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb923d7f8a9b34890, 0xc24a502f8bb0b3e0, 0xbb72fdee1399b42e, 0x85ab3fa3f69cec8f`
- Callers: 0

### All 3 VAs in cluster:

`0x180019a62, 0x180042e73, 0x1800c797e`

---

## Cluster #107: 3 functions (0.10%, cumul 78.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18001adfb` (520 B)

- End VA: `0x18001b003`
- Instructions: 120
- Top mnemonics: `{'mov': 34, 'movabs': 15, 'imul': 14, 'xor': 11, 'push': 7, 'pop': 7, 'sub': 6, 'shr': 6}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xdf334c259f447797, 0x73f18cd82bbafa2c, 0x4f042f079cba5869, 0x2ffa52297314050b, 0x94d049bb133111eb`
- Callers: 0

### All 3 VAs in cluster:

`0x18001adfb, 0x1800799ee, 0x180185f38`

---

## Cluster #108: 3 functions (0.10%, cumul 78.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801adbd3` (476 B)

- End VA: `0x1801addaf`
- Instructions: 119
- Top mnemonics: `{'mov': 23, 'xor': 20, 'imul': 12, 'movabs': 9, 'cmp': 7, 'jne': 7, 'add': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xf71aaa0709509731, 0x9ae84446c24118c8, 0x94d049bb133111eb, 0x9a41be6189185c54, 0x66615b68e92e5e3a`
- Callers: 0

### All 3 VAs in cluster:

`0x1801adbd3, 0x1801b91a9, 0x18002d7a8`

---

## Cluster #109: 3 functions (0.10%, cumul 78.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800345a8` (783 B)

- End VA: `0x1800348b7`
- Instructions: 238
- Top mnemonics: `{'mov': 132, 'shr': 35, 'xor': 13, 'imul': 11, 'push': 8, 'pop': 8, 'movabs': 7, 'sub': 5}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x580c33c4108cc9e5, 0x1d3a35b24a0d24f1, 0x7fffffffffffff, 0xd351ac6d31ff38f7`
- Callers: 0

### All 3 VAs in cluster:

`0x1800345a8, 0x180176e98, 0x180078943`

---

## Cluster #110: 3 functions (0.10%, cumul 78.33%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801f3116` (153 B)

- End VA: `0x1801f31af`
- Instructions: 36
- Top mnemonics: `{'mov': 8, 'movabs': 5, 'imul': 4, 'shr': 4, 'xor': 4, 'sub': 2, 'push': 1, 'shl': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4e41e314984ec61a, 0x30aa16f639b4af1b, 0x7fffffffffffff, 0x8a7456ca1ff1a012`
- Callers: 0

### All 3 VAs in cluster:

`0x1801f3116, 0x18012ef2a, 0x18003b8e6`

---

## Cluster #111: 3 functions (0.10%, cumul 78.44%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180041e9f` (3038 B)

- End VA: `0x180042a7d`
- Instructions: 679
- Top mnemonics: `{'mov': 301, 'call': 54, 'lea': 45, 'movabs': 42, 'xor': 39, 'cmp': 31, 'add': 27, 'sub': 22}`
- Direct calls: 45
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc4f316dace5b0c8c, 0x3b1671639779c6cd, 0x93a8cf80a658de99, 0xb50cd83f7c945048`
- Callers: 0
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x180041e9f, 0x1800c6c46, 0x18018452b`

---

## Cluster #112: 3 functions (0.10%, cumul 78.54%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180194197` (3873 B)

- End VA: `0x1801950b8`
- Instructions: 837
- Top mnemonics: `{'mov': 427, 'movabs': 53, 'call': 53, 'sub': 36, 'cmp': 33, 'lea': 33, 'imul': 30, 'xor': 29}`
- Direct calls: 28
- Indirect calls: 25
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x717bcd7e32cad3e4, 0x6f5ae52a2f5a7ec5, 0xa563f66bee53abd2, 0x37bcd06fafc4c043`
- Callers: 0
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x180194197, 0x180055e52, 0x18019584a`

---

## Cluster #113: 3 functions (0.10%, cumul 78.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801816ca` (372 B)

- End VA: `0x18018183e`
- Instructions: 109
- Top mnemonics: `{'mov': 21, 'cmp': 10, 'push': 8, 'imul': 8, 'pop': 8, 'xor': 7, 'add': 7, 'jmp': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xee93d71bcf4e37b0, 0x4ea8b55a20a0f5a1`
- Callers: 0

### All 3 VAs in cluster:

`0x1801816ca, 0x18006aad6, 0x1801ff276`

---

## Cluster #114: 3 functions (0.10%, cumul 78.75%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180085c7c` (3293 B)

- End VA: `0x180086959`
- Instructions: 691
- Top mnemonics: `{'mov': 178, 'xor': 79, 'imul': 73, 'movabs': 72, 'lea': 47, 'sub': 33, 'test': 31, 'call': 31}`
- Direct calls: 7
- Indirect calls: 24
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x69ba08b64954a96, 0x6a511b1c7278c2f5, 0xbf88ecb34be35b4e, 0x7772f65c720cf62c`
- Callers: 0

### All 3 VAs in cluster:

`0x180085c7c, 0x1801adeb5, 0x180088761`

---

## Cluster #115: 3 functions (0.10%, cumul 78.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movaps, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801bfe08` (123 B)

- End VA: `0x1801bfe83`
- Instructions: 36
- Top mnemonics: `{'push': 8, 'pop': 8, 'movaps': 4, 'mov': 3, 'lea': 2, 'movdqa': 2, 'sub': 1, 'movabs': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfc2dd6e0a7befa42`
- Callers: 0

### All 3 VAs in cluster:

`0x1801bfe08, 0x180205924, 0x180097024`

---

## Cluster #116: 3 functions (0.10%, cumul 78.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c6810` (138 B)

- End VA: `0x1800c689a`
- Instructions: 36
- Top mnemonics: `{'mov': 10, 'cmp': 5, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'jne': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5f2bb456786865b8, 0xf5a54b1a4bc9b340`
- Callers: 0

### All 3 VAs in cluster:

`0x1800c6810, 0x1800dc87c, 0x1801f4930`

---

## Cluster #117: 3 functions (0.10%, cumul 79.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18016e6eb` (413 B)

- End VA: `0x18016e888`
- Instructions: 79
- Top mnemonics: `{'mov': 17, 'xor': 11, 'movabs': 9, 'imul': 9, 'lea': 6, 'movaps': 4, 'movups': 4, 'shr': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7698a3969cd59a33, 0xd2775ea18b78271c, 0x15d0edbca11b0520, 0xe813c98e472fd290`
- Callers: 0

### All 3 VAs in cluster:

`0x18016e6eb, 0x180119ed4, 0x18011ab66`

---

## Cluster #118: 3 functions (0.10%, cumul 79.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801b5f29` (229 B)

- End VA: `0x1801b600e`
- Instructions: 76
- Top mnemonics: `{'mov': 23, 'pop': 12, 'push': 6, 'sub': 6, 'dec': 6, 'add': 5, 'cmp': 3, 'jmp': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1801b5f29, 0x1801b665b, 0x180121d1c`

---

## Cluster #119: 3 functions (0.10%, cumul 79.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801c2396` (183 B)

- End VA: `0x1801c244d`
- Instructions: 40
- Top mnemonics: `{'mov': 8, 'movabs': 5, 'xor': 5, 'imul': 4, 'shr': 3, 'movdqa': 2, 'packuswb': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x820093bf06573a4d, 0x1da62c1e51c7670e, 0xd74a58c5758d6bef, 0x1576cafe661dc0a6`
- Callers: 1

### All 3 VAs in cluster:

`0x1801c2396, 0x1801dd27c, 0x18015228a`

---

## Cluster #120: 3 functions (0.10%, cumul 79.37%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801901a8` (50 B)

- End VA: `0x1801901da`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'add': 2, 'sub': 1, 'call': 1, 'test': 1, 'je': 1, 'xor': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1801901a8, 0x180190725, 0x1801f36ad`

---

## Cluster #121: 3 functions (0.10%, cumul 79.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801a11aa` (317 B)

- End VA: `0x1801a12e7`
- Instructions: 74
- Top mnemonics: `{'mov': 15, 'movabs': 10, 'xor': 10, 'imul': 7, 'test': 4, 'je': 4, 'push': 3, 'shr': 3}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x99b615a478155f37, 0xcca030548bd9df9d, 0xd33719855274b267, 0x299281bffc1233ff`
- Callers: 0

### All 3 VAs in cluster:

`0x1801a11aa, 0x18020db12, 0x1801c12f4`

---

## Cluster #122: 3 functions (0.10%, cumul 79.58%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `movups, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801f2ce9` (59 B)

- End VA: `0x1801f2d24`
- Instructions: 15
- Top mnemonics: `{'movups': 5, 'mov': 3, 'sub': 1, 'call': 1, 'test': 1, 'je': 1, 'xorps': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1801f2ce9, 0x1801f32c1, 0x1801f2f77`

---

## Cluster #123: 3 functions (0.10%, cumul 79.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> add`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180239437` (26 B)

- End VA: `0x180239451`
- Instructions: 8
- Top mnemonics: `{'mov': 3, 'pop': 3, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 3 VAs in cluster:

`0x180239437, 0x18023fd51, 0x180238c9b`

---

## Cluster #124: 3 functions (0.10%, cumul 79.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `add, movzx`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180239ec0` (425 B)

- End VA: `0x18023a069`
- Instructions: 86
- Top mnemonics: `{'mov': 41, 'movzx': 16, 'add': 5, 'pop': 5, 'call': 3, 'jmp': 3, 'test': 3, 'je': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x180239ec0, 0x180239d40, 0x180239c90`

---

## Cluster #125: 3 functions (0.10%, cumul 79.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023c082` (36 B)

- End VA: `0x18023c0a6`
- Instructions: 9
- Top mnemonics: `{'mov': 4, 'pop': 3, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 3 VAs in cluster:

`0x18023c082, 0x1802765cd, 0x1802412c2`

---

## Cluster #126: 3 functions (0.10%, cumul 79.99%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180241663` (15 B)

- End VA: `0x180241672`
- Instructions: 8
- Top mnemonics: `{'pop': 6, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 3 VAs in cluster:

`0x180241663, 0x1802804a1, 0x18023cf3b`

---

## Cluster #127: 3 functions (0.10%, cumul 80.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023f9e0` (130 B)

- End VA: `0x18023fa62`
- Instructions: 32
- Top mnemonics: `{'mov': 9, 'add': 3, 'sub': 2, 'xor': 2, 'nop': 2, 'shr': 2, 'push': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcccccccccccccccd`
- Callers: 0

### All 3 VAs in cluster:

`0x18023f9e0, 0x18023fa70, 0x18023fb00`

---

## Cluster #128: 3 functions (0.10%, cumul 80.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x180273020` (103 B)

- End VA: `0x180273087`
- Instructions: 34
- Top mnemonics: `{'mov': 13, 'push': 4, 'pop': 4, 'sub': 2, 'cmp': 2, 'jae': 2, 'dec': 2, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x180273020, 0x180273230, 0x180273440`

---

## Cluster #129: 3 functions (0.10%, cumul 80.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> sub -> mov`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180273087` (107 B)

- End VA: `0x1802730f2`
- Instructions: 24
- Top mnemonics: `{'mov': 12, 'lea': 2, 'sub': 1, 'movabs': 1, 'nop': 1, 'imul': 1, 'shr': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbf9b0000`
- Callers: 0

### All 3 VAs in cluster:

`0x180273087, 0x180273297, 0x1802734a7`

---

## Cluster #130: 3 functions (0.10%, cumul 80.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802730f2` (57 B)

- End VA: `0x18027312b`
- Instructions: 16
- Top mnemonics: `{'mov': 9, 'pop': 4, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1802730f2, 0x180273302, 0x180273512`

---

## Cluster #131: 3 functions (0.10%, cumul 80.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180274b60` (1115 B)

- End VA: `0x180274fbb`
- Instructions: 303
- Top mnemonics: `{'mov': 124, 'cmp': 29, 'add': 20, 'sub': 17, 'lea': 12, 'jne': 10, 'push': 8, 'pop': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 6

### All 3 VAs in cluster:

`0x180274b60, 0x180274fc0, 0x180274730`

---

## Cluster #132: 3 functions (0.10%, cumul 80.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1802759b0` (1427 B)

- End VA: `0x180275f43`
- Instructions: 373
- Top mnemonics: `{'mov': 149, 'cmp': 35, 'add': 27, 'lea': 21, 'sub': 20, 'jne': 12, 'push': 8, 'je': 8}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 6

### All 3 VAs in cluster:

`0x1802759b0, 0x180275f50, 0x180275420`

---

## Cluster #133: 3 functions (0.10%, cumul 80.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180278cc0` (80 B)

- End VA: `0x180278d10`
- Instructions: 26
- Top mnemonics: `{'mov': 9, 'push': 5, 'pop': 5, 'sub': 1, 'xor': 1, 'lea': 1, 'cmp': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x180278cc0, 0x180279250, 0x180278720`

---

## Cluster #134: 3 functions (0.10%, cumul 80.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027cc30` (2345 B)

- End VA: `0x18027d559`
- Instructions: 589
- Top mnemonics: `{'mov': 247, 'cmp': 60, 'lea': 44, 'add': 44, 'sub': 31, 'jae': 16, 'jne': 16, 'jmp': 14}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 0

### All 3 VAs in cluster:

`0x18027cc30, 0x18027d560, 0x18027c310`

---

## Cluster #135: 2 functions (0.07%, cumul 80.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180049299` (304 B)

- End VA: `0x1800493c9`
- Instructions: 74
- Top mnemonics: `{'mov': 17, 'movabs': 8, 'xor': 8, 'imul': 7, 'add': 6, 'shr': 3, 'test': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4ec68d820a461b0, 0xdea582704f0c4922, 0x3f3b5b434e12d45e, 0xb4ced3c740cb85ae`
- Callers: 0

### All 2 VAs in cluster:

`0x180049299, 0x18000570b`

---

## Cluster #136: 2 functions (0.07%, cumul 80.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int`

### Representative function: `0x180089f19` (8354 B)

- End VA: `0x18008bfbb`
- Instructions: 1593
- Top mnemonics: `{'movabs': 298, 'xor': 246, 'mov': 241, 'imul': 217, 'cmp': 108, 'je': 60, 'jmp': 57, 'sub': 47}`
- Direct calls: 2
- Indirect calls: 39
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1389a82efbe7b71e, 0x81baee495da717ae, 0x418ce1c9c5540e1b, 0xb5a4b9caca71cfa9`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x180089f19, 0x180008604`

---

## Cluster #137: 2 functions (0.07%, cumul 81.03%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18001043e` (380 B)

- End VA: `0x1800105ba`
- Instructions: 90
- Top mnemonics: `{'xor': 17, 'imul': 15, 'mov': 13, 'movabs': 8, 'cmp': 8, 'add': 7, 'push': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc2fdbcd9d03ca810, 0x793189b7018e5109, 0x592618256f292a68, 0xc5ebb4aca7e067b7`
- Callers: 0

### All 2 VAs in cluster:

`0x18001043e, 0x18012ce27`

---

## Cluster #138: 2 functions (0.07%, cumul 81.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180025c43` (293 B)

- End VA: `0x180025d68`
- Instructions: 83
- Top mnemonics: `{'mov': 24, 'movabs': 7, 'cmp': 7, 'push': 6, 'pop': 6, 'imul': 5, 'xor': 5, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3f879d6f5114657d, 0xeff76d3bd592982c, 0x73ddbfdb8999a5ab, 0x7715f8c9b3be4b84`
- Callers: 0

### All 2 VAs in cluster:

`0x180025c43, 0x18001a5eb`

---

## Cluster #139: 2 functions (0.07%, cumul 81.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801ed36c` (849 B)

- End VA: `0x1801ed6bd`
- Instructions: 189
- Top mnemonics: `{'mov': 48, 'movabs': 21, 'sub': 20, 'lea': 19, 'call': 19, 'imul': 14, 'xor': 14, 'push': 7}`
- Direct calls: 0
- Indirect calls: 19
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9fdfc6b87f8a2d6, 0x10d3e5760692fde4, 0x3cdf7fa523095e98, 0xef9ca196dc4412df`
- Callers: 0

### All 2 VAs in cluster:

`0x1801ed36c, 0x180032540`

---

## Cluster #140: 2 functions (0.07%, cumul 81.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180032cab` (5934 B)

- End VA: `0x1800343d9`
- Instructions: 1391
- Top mnemonics: `{'mov': 645, 'xor': 176, 'add': 144, 'rol': 128, 'movabs': 56, 'and': 48, 'or': 42, 'lea': 41}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x78a8ec5eac8263cc, 0x94d049bb133111eb, 0xf734dae8bb68f9df, 0xfaefd2b34586940e, 0x5092ac302a40c151`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x180032cab, 0x180224457`

---

## Cluster #141: 2 functions (0.07%, cumul 81.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180176cb8` (480 B)

- End VA: `0x180176e98`
- Instructions: 127
- Top mnemonics: `{'mov': 26, 'pop': 14, 'xor': 12, 'movabs': 11, 'imul': 11, 'add': 9, 'push': 7, 'sub': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x15957d2b0e2929df, 0x901f418ed76af754, 0x9f5c29ed279df468, 0x1862cf671d7f089d`
- Callers: 0

### All 2 VAs in cluster:

`0x180176cb8, 0x1800343d9`

---

## Cluster #142: 2 functions (0.07%, cumul 81.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> test -> sete`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180040b00` (140 B)

- End VA: `0x180040b8c`
- Instructions: 41
- Top mnemonics: `{'mov': 6, 'xor': 5, 'imul': 4, 'movabs': 3, 'shr': 3, 'sete': 2, 'sub': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2297c85baee64a3d, 0x4a365598da762ec`
- Callers: 0

### All 2 VAs in cluster:

`0x180040b00, 0x1800c689a`

---

## Cluster #143: 2 functions (0.07%, cumul 81.44%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, shl`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180042c0e` (613 B)

- End VA: `0x180042e73`
- Instructions: 149
- Top mnemonics: `{'mov': 38, 'movabs': 14, 'shl': 12, 'lea': 11, 'imul': 9, 'xor': 9, 'add': 9, 'push': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe03c6f4e4c18358c, 0xcfdce7ee046a4d13, 0xde6bbedbf88afd39, 0xc3042c48cf3e6fc0`
- Callers: 0

### All 2 VAs in cluster:

`0x180042c0e, 0x18005e258`

---

## Cluster #144: 2 functions (0.07%, cumul 81.51%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180043b2e` (365 B)

- End VA: `0x180043c9b`
- Instructions: 79
- Top mnemonics: `{'mov': 15, 'movabs': 15, 'imul': 11, 'xor': 11, 'sub': 6, 'shr': 4, 'push': 3, 'call': 3}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa2a2fa858f28fbf4, 0xf6e1f5e18644bb6, 0x6a231590d115b36e, 0xc64ecbca838caf81`
- Callers: 0

### All 2 VAs in cluster:

`0x180043b2e, 0x18021f97c`

---

## Cluster #145: 2 functions (0.07%, cumul 81.58%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18004d61e` (200 B)

- End VA: `0x18004d6e6`
- Instructions: 51
- Top mnemonics: `{'mov': 19, 'xor': 6, 'imul': 5, 'shr': 5, 'movabs': 4, 'sub': 2, 'add': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3cb10c033e34c66d, 0x267c07eec02832fd, 0xc1537df49e49bd5c`
- Callers: 0

### All 2 VAs in cluster:

`0x18004d61e, 0x1801f3231`

---

## Cluster #146: 2 functions (0.07%, cumul 81.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1800508bf` (13808 B)

- End VA: `0x180053eaf`
- Instructions: 2741
- Top mnemonics: `{'mov': 1035, 'xor': 334, 'movabs': 295, 'imul': 231, 'call': 193, 'lea': 149, 'sub': 129, 'cmp': 47}`
- Direct calls: 88
- Indirect calls: 105
- IAT refs: []
- String refs (1):
  - `0x1800521fc` -> `0x1803045a6`: `W:ntdll.dll`
- Hot constants: `0x94d049bb133111eb, 0xeb171798286a3263, 0x1e732cf9542a7f64, 0xe79c4b06a61aebaa, 0x61bf17acf5408c6c`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1800508bf, 0x1802168be`

---

## Cluster #147: 2 functions (0.07%, cumul 81.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x1801ede68` (19151 B)

- End VA: `0x1801f2937`
- Instructions: 2993
- Top mnemonics: `{'mov': 1287, 'xor': 238, 'movabs': 187, 'imul': 173, 'cmp': 155, 'test': 104, 'je': 102, 'add': 100}`
- Direct calls: 16
- Indirect calls: 63
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1391d831ca8b7c77, 0x75044a39dbbe6bf1, 0xe66188ee948c407f, 0x7933adf7b19e16ca`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1801ede68, 0x18006093e`

---

## Cluster #148: 2 functions (0.07%, cumul 81.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18006a8f7` (328 B)

- End VA: `0x18006aa3f`
- Instructions: 90
- Top mnemonics: `{'mov': 26, 'xor': 10, 'push': 8, 'pop': 8, 'movabs': 6, 'imul': 6, 'je': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5576ef86ef20c45, 0xcf9ca0f081ae9ca5, 0x3309338ae92b115, 0xd7fcb799583dc67c`
- Callers: 0

### All 2 VAs in cluster:

`0x18006a8f7, 0x180205cdc`

---

## Cluster #149: 2 functions (0.07%, cumul 81.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801b96ac` (207 B)

- End VA: `0x1801b977b`
- Instructions: 55
- Top mnemonics: `{'mov': 11, 'imul': 9, 'xor': 9, 'test': 4, 'shr': 3, 'je': 2, 'cdq': 2, 'idiv': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 2 VAs in cluster:

`0x1801b96ac, 0x18006deb2`

---

## Cluster #150: 2 functions (0.07%, cumul 81.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180071cde` (867 B)

- End VA: `0x180072041`
- Instructions: 217
- Top mnemonics: `{'mov': 69, 'movabs': 18, 'pop': 16, 'imul': 15, 'sub': 13, 'xor': 12, 'add': 12, 'push': 8}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x28271688c6f5f6e3, 0xfaf170814d6929d3, 0xe850e2bdd7fd91dd, 0x892707414bfbaca7`
- Callers: 0

### All 2 VAs in cluster:

`0x180071cde, 0x18007197c`

---

## Cluster #151: 2 functions (0.07%, cumul 82.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180130942` (522 B)

- End VA: `0x180130b4c`
- Instructions: 134
- Top mnemonics: `{'mov': 40, 'pop': 16, 'movabs': 14, 'xor': 14, 'imul': 11, 'push': 8, 'cmp': 6, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x604009674f1d21dd, 0xa3ede17edf27d2a4, 0xf687cc310f4006ca, 0x927f86d901a1f26c`
- Callers: 0

### All 2 VAs in cluster:

`0x180130942, 0x180082d3a`

---

## Cluster #152: 2 functions (0.07%, cumul 82.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, test`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180086959` (677 B)

- End VA: `0x180086bfe`
- Instructions: 178
- Top mnemonics: `{'mov': 61, 'movabs': 14, 'test': 13, 'jne': 13, 'imul': 9, 'xor': 9, 'push': 8, 'je': 8}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Hot constants: `0x4bfd2edf9794fe96, 0x94d049bb133111eb, 0xd0153f7db7be5c97, 0x90f1a26cf708359e, 0xe150669bfadb153b`
- Callers: 2

### All 2 VAs in cluster:

`0x180086959, 0x18014e1ff`

---

## Cluster #153: 2 functions (0.07%, cumul 82.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180086d8b` (277 B)

- End VA: `0x180086ea0`
- Instructions: 71
- Top mnemonics: `{'mov': 17, 'xor': 9, 'imul': 8, 'movabs': 6, 'cmp': 4, 'sub': 3, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3c136aa4d51b4188, 0xdfb0a961eee3d221, 0x99d4cfab58e59b05, 0xa4e057a83f6437e`
- Callers: 0

### All 2 VAs in cluster:

`0x180086d8b, 0x1800cbc20`

---

## Cluster #154: 2 functions (0.07%, cumul 82.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int`

### Representative function: `0x18008ccd2` (11632 B)

- End VA: `0x18008fa42`
- Instructions: 2253
- Top mnemonics: `{'mov': 686, 'xor': 334, 'imul': 314, 'movabs': 311, 'sub': 113, 'call': 93, 'add': 43, 'cmp': 42}`
- Direct calls: 18
- Indirect calls: 75
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe998fba4aec3ca62, 0xa1b508f7718c21e0, 0x71dd30bcd79456eb, 0xb06fdc334408d23f`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x18008ccd2, 0x180211396`

---

## Cluster #155: 2 functions (0.07%, cumul 82.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180226ca2` (3640 B)

- End VA: `0x180227ada`
- Instructions: 790
- Top mnemonics: `{'mov': 301, 'cmp': 59, 'lea': 47, 'call': 45, 'je': 42, 'add': 38, 'movabs': 36, 'test': 26}`
- Direct calls: 38
- Indirect calls: 7
- IAT refs: []
- String refs (1):
  - `0x180226efa` -> `0x18030451a`: `W:.cer`
- Hot constants: `0x81af6dbf49214690, 0xf07c69c256ba7497, 0x4d0ec43b8c86ef57, 0x7ffffffffffffffe, 0x80764bb602e98d3c`
- Callers: 0
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x180226ca2, 0x1800927ba`

---

## Cluster #156: 2 functions (0.07%, cumul 82.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, shr`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180098fe3` (1501 B)

- End VA: `0x1800995c0`
- Instructions: 416
- Top mnemonics: `{'mov': 252, 'shr': 73, 'movabs': 24, 'xor': 16, 'imul': 15, 'push': 8, 'pop': 8, 'sub': 6}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x349a504352c3cb20, 0xc7ccc6937449b58, 0xd95b96a3dbe876e3, 0xc2bb5949dad9c5e6`
- Callers: 0

### All 2 VAs in cluster:

`0x180098fe3, 0x180106261`

---

## Cluster #157: 2 functions (0.07%, cumul 82.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18012ccd2` (341 B)

- End VA: `0x18012ce27`
- Instructions: 84
- Top mnemonics: `{'mov': 28, 'xor': 9, 'movabs': 8, 'imul': 7, 'nop': 7, 'lea': 3, 'shr': 3, 'call': 3}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1dbfe114ac809bdb, 0x9bd9f3749d6837dd, 0xa1be3b4baba24e2d, 0x11b571382ee94f09`
- Callers: 2

### All 2 VAs in cluster:

`0x18012ccd2, 0x1800ac0be`

---

## Cluster #158: 2 functions (0.07%, cumul 82.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18019dc0c` (5613 B)

- End VA: `0x18019f1f9`
- Instructions: 1136
- Top mnemonics: `{'mov': 381, 'imul': 141, 'movabs': 135, 'xor': 131, 'call': 56, 'sub': 52, 'neg': 29, 'lea': 26}`
- Direct calls: 11
- Indirect calls: 45
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc64e0c257eafa73e, 0x15fb7dd801553314, 0x40e57428200f4ce9, 0x8f231e231d52ff4e`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x18019dc0c, 0x1800c9cec`

---

## Cluster #159: 2 functions (0.07%, cumul 82.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800e594b` (347 B)

- End VA: `0x1800e5aa6`
- Instructions: 91
- Top mnemonics: `{'mov': 34, 'movabs': 9, 'xor': 9, 'imul': 7, 'nop': 5, 'sub': 4, 'push': 3, 'shr': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf698e7484ac5889, 0xd2c2db467748afd7, 0x6b44e4a3b5e896e5, 0x31786a6b62e473a7`
- Callers: 0

### All 2 VAs in cluster:

`0x1800e594b, 0x1800e576d`

---

## Cluster #160: 2 functions (0.07%, cumul 82.62%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, shr`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800f1afc` (225 B)

- End VA: `0x1800f1bdd`
- Instructions: 62
- Top mnemonics: `{'mov': 13, 'push': 6, 'shr': 6, 'xor': 6, 'pop': 6, 'movabs': 5, 'imul': 5, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x15e3539b19b4d155, 0x2ef9ba7fa7638641, 0xab9670f555a9097d, 0x7fffffffff`
- Callers: 0

### All 2 VAs in cluster:

`0x1800f1afc, 0x18019034b`

---

## Cluster #161: 2 functions (0.07%, cumul 82.69%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800ffd11` (2879 B)

- End VA: `0x180100850`
- Instructions: 845
- Top mnemonics: `{'mov': 191, 'add': 161, 'imul': 114, 'shr': 81, 'xor': 66, 'shl': 50, 'setb': 50, 'adc': 50}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xb76ee3921c7ddfdb, 0x744ba6c916352f30, 0x5399765b9ab61a81, 0x3a2472e795f06fbd, 0x94d049bb133111eb`
- Callers: 0

### All 2 VAs in cluster:

`0x1800ffd11, 0x18018183e`

---

## Cluster #162: 2 functions (0.07%, cumul 82.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180174b19` (380 B)

- End VA: `0x180174c95`
- Instructions: 93
- Top mnemonics: `{'mov': 31, 'sub': 14, 'lea': 12, 'call': 12, 'movabs': 4, 'imul': 4, 'xor': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 12
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x57cc9473286286c4, 0x119395f997f5700d, 0x58c0fa54750e883e`
- Callers: 0

### All 2 VAs in cluster:

`0x180174b19, 0x18010dbfc`

---

## Cluster #163: 2 functions (0.07%, cumul 82.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18011c2cd` (3910 B)

- End VA: `0x18011d213`
- Instructions: 829
- Top mnemonics: `{'mov': 370, 'movabs': 61, 'lea': 52, 'sub': 41, 'xor': 39, 'call': 39, 'imul': 38, 'cmp': 31}`
- Direct calls: 7
- Indirect calls: 32
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xed1ffa2497bb2884, 0x27ecaaaf1260b12c, 0xd96fe94be3292d5c, 0x680d8a80ac5a05dd`
- Callers: 0

### All 2 VAs in cluster:

`0x18011c2cd, 0x18011d55d`

---

## Cluster #164: 2 functions (0.07%, cumul 82.90%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18011db78` (3122 B)

- End VA: `0x18011e7aa`
- Instructions: 829
- Top mnemonics: `{'mov': 221, 'xor': 104, 'imul': 71, 'cmp': 60, 'je': 47, 'jmp': 42, 'movzx': 31, 'test': 28}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xec98dc5bf5dc8dc, 0x204b7e71ae7b58b9, 0xc0000000010101, 0xc93b40074d62ffbc`
- Callers: 0

### All 2 VAs in cluster:

`0x18011db78, 0x1801b977b`

---

## Cluster #165: 2 functions (0.07%, cumul 82.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18021f8ae` (206 B)

- End VA: `0x18021f97c`
- Instructions: 52
- Top mnemonics: `{'mov': 8, 'movabs': 7, 'xor': 7, 'pop': 6, 'imul': 5, 'shr': 4, 'push': 3, 'add': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x87457f00a91e2fe9, 0xc73c7452ba60d7ac, 0xb983dc1284683424, 0x90aa986d9a2fee1d`
- Callers: 0

### All 2 VAs in cluster:

`0x18021f8ae, 0x180121c5f`

---

## Cluster #166: 2 functions (0.07%, cumul 83.03%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802150fc` (309 B)

- End VA: `0x180215231`
- Instructions: 79
- Top mnemonics: `{'mov': 13, 'xor': 10, 'imul': 8, 'movabs': 5, 'je': 5, 'shr': 4, 'test': 4, 'cmp': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc8b50e99a47f56b0, 0xbff3fef41d1b2f6c, 0xaaad3e61ed9a284e, 0xe5adc5e5c6ebcd60`
- Callers: 0

### All 2 VAs in cluster:

`0x1802150fc, 0x1801248e4`

---

## Cluster #167: 2 functions (0.07%, cumul 83.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180125fd5` (1294 B)

- End VA: `0x1801264e3`
- Instructions: 328
- Top mnemonics: `{'mov': 112, 'movabs': 26, 'pop': 24, 'lea': 24, 'xor': 18, 'imul': 17, 'shl': 15, 'sub': 14}`
- Direct calls: 10
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x270b958768b92f3e, 0xde9ecf10046fe46d, 0x4e8eb68d2a450ac3, 0x9b7d377879187668`
- Callers: 0

### All 2 VAs in cluster:

`0x180125fd5, 0x1801b4641`

---

## Cluster #168: 2 functions (0.07%, cumul 83.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18012d22f` (1099 B)

- End VA: `0x18012d67a`
- Instructions: 263
- Top mnemonics: `{'mov': 72, 'xor': 24, 'cmp': 21, 'movabs': 20, 'imul': 16, 'add': 15, 'je': 13, 'sub': 9}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf2f1c8d1472a4fe8, 0x1bbbf9a1367237af, 0x824d62a5f6c7e02, 0x6e039683e1e122c6`
- Callers: 0

### All 2 VAs in cluster:

`0x18012d22f, 0x1801cf75a`

---

## Cluster #169: 2 functions (0.07%, cumul 83.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> shl -> or`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801f2c72` (119 B)

- End VA: `0x1801f2ce9`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 1, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6fd4a584d1c000ab, 0x3b590c7b1a1034c9, 0xc20aa5a2ccd64d1a`
- Callers: 0

### All 2 VAs in cluster:

`0x1801f2c72, 0x18012ecfa`

---

## Cluster #170: 2 functions (0.07%, cumul 83.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movaps, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180140808` (186 B)

- End VA: `0x1801408c2`
- Instructions: 45
- Top mnemonics: `{'push': 8, 'pop': 8, 'movaps': 6, 'lea': 4, 'movabs': 4, 'call': 4, 'mov': 3, 'movdqa': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x9103907232c0bbb5, 0x971634e44842d817, 0x16b52df4515bd9ae, 0xf7018761ede1b09e`
- Callers: 0

### All 2 VAs in cluster:

`0x180140808, 0x1801408c2`

---

## Cluster #171: 2 functions (0.07%, cumul 83.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801b5c20` (777 B)

- End VA: `0x1801b5f29`
- Instructions: 203
- Top mnemonics: `{'mov': 63, 'pop': 16, 'cmp': 13, 'movabs': 12, 'sub': 10, 'push': 8, 'imul': 8, 'xor': 8}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xad76d51a4d99cbef, 0x7a491a4a0787d86f, 0x9090268fc454051f, 0x939c9c8cff9a5c91`
- Callers: 0

### All 2 VAs in cluster:

`0x1801b5c20, 0x180182132`

---

## Cluster #172: 2 functions (0.07%, cumul 83.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movdqa, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801bfd10` (126 B)

- End VA: `0x1801bfd8e`
- Instructions: 34
- Top mnemonics: `{'push': 8, 'pop': 8, 'movdqa': 4, 'mov': 3, 'movaps': 2, 'sub': 1, 'lea': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x7c5eea7ab4795754`
- Callers: 0

### All 2 VAs in cluster:

`0x1801bfd10, 0x1801bfd8e`

---

## Cluster #173: 2 functions (0.07%, cumul 83.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801ea5dc` (206 B)

- End VA: `0x1801ea6aa`
- Instructions: 50
- Top mnemonics: `{'mov': 17, 'push': 5, 'imul': 5, 'xor': 5, 'pop': 5, 'movabs': 4, 'shr': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xfc85c094f64f6cab, 0x9e77ebc6df88f067, 0x37e6400417175988`
- Callers: 0

### All 2 VAs in cluster:

`0x1801ea5dc, 0x1801ea50f`

---

## Cluster #174: 2 functions (0.07%, cumul 83.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movdqa, pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18020586c` (91 B)

- End VA: `0x1802058c7`
- Instructions: 30
- Top mnemonics: `{'push': 8, 'pop': 8, 'movdqa': 4, 'movaps': 2, 'mov': 1, 'sub': 1, 'lea': 1, 'nop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18020586c, 0x1802058c8`

---

## Cluster #175: 2 functions (0.07%, cumul 83.66%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18020dda0` (75 B)

- End VA: `0x18020ddeb`
- Instructions: 22
- Top mnemonics: `{'mov': 8, 'xor': 4, 'call': 2, 'push': 1, 'sub': 1, 'movabs': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x67d364e45eea0b1e`
- Callers: 0

### All 2 VAs in cluster:

`0x18020dda0, 0x18020ee98`

---

## Cluster #176: 2 functions (0.07%, cumul 83.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022b5f0` (663 B)

- End VA: `0x18022b887`
- Instructions: 164
- Top mnemonics: `{'mov': 53, 'movdqu': 30, 'ret': 18, 'movzx': 16, 'cmp': 8, 'movdqa': 8, 'nop': 6, 'add': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18022b5f0, 0x18022bc30`

---

## Cluster #177: 2 functions (0.07%, cumul 83.79%)

- **Size bucket**: ?
- **Prologue**: `movups -> sub -> add -> movups`
- **Top mnemonics**: `movaps, movups, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022b8a0` (221 B)

- End VA: `0x18022b97d`
- Instructions: 57
- Top mnemonics: `{'movups': 17, 'movaps': 11, 'sub': 6, 'je': 4, 'mov': 4, 'and': 3, 'shr': 2, 'nop': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18022b8a0, 0x18022c310`

---

## Cluster #178: 2 functions (0.07%, cumul 83.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `vmovdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022bee0` (1041 B)

- End VA: `0x18022c2f1`
- Instructions: 217
- Top mnemonics: `{'mov': 55, 'vmovdqu': 43, 'ret': 19, 'movzx': 16, 'vmovntdq': 15, 'cmp': 11, 'add': 8, 'vmovdqa': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18022bee0, 0x18022c440`

---

## Cluster #179: 2 functions (0.07%, cumul 83.93%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> add -> jmp`
- **Top mnemonics**: `add, call, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18022dda0` (15 B)

- End VA: `0x18022ddaf`
- Instructions: 4
- Top mnemonics: `{'sub': 1, 'call': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x18022dda0, 0x18022ddb0`

---

## Cluster #180: 2 functions (0.07%, cumul 84.00%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> mov`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18022ddd0` (45 B)

- End VA: `0x18022ddfd`
- Instructions: 10
- Top mnemonics: `{'mov': 6, 'sub': 1, 'call': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18022ddd0, 0x18022de00`

---

## Cluster #181: 2 functions (0.07%, cumul 84.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022e504` (501 B)

- End VA: `0x18022e6f9`
- Instructions: 129
- Top mnemonics: `{'mov': 61, 'and': 18, 'shr': 12, 'jne': 8, 'cmp': 7, 'not': 6, 'jmp': 4, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x18022e504, 0x18022e39c`

---

## Cluster #182: 2 functions (0.07%, cumul 84.14%)

- **Size bucket**: ?
- **Prologue**: `ret`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180232e11` (1 B)

- End VA: `0x180232e12`
- Instructions: 1
- Top mnemonics: `{'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x180232e11, 0x1802333da`

---

## Cluster #183: 2 functions (0.07%, cumul 84.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18028023d` (612 B)

- End VA: `0x1802804a1`
- Instructions: 152
- Top mnemonics: `{'mov': 65, 'lea': 11, 'cmp': 11, 'inc': 11, 'movzx': 6, 'test': 6, 'jne': 6, 'je': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18028023d, 0x18023471a`

---

## Cluster #184: 2 functions (0.07%, cumul 84.28%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> pop -> pop`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180250b13` (18 B)

- End VA: `0x180250b25`
- Instructions: 8
- Top mnemonics: `{'pop': 5, 'mov': 2, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x180250b13, 0x1802380d8`

---

## Cluster #185: 2 functions (0.07%, cumul 84.35%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ja`

### Representative function: `0x1802819a0` (136 B)

- End VA: `0x180281a28`
- Instructions: 30
- Top mnemonics: `{'mov': 18, 'push': 5, 'sub': 2, 'add': 1, 'lea': 1, 'call': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x1802819a0, 0x180238970`

---

## Cluster #186: 2 functions (0.07%, cumul 84.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023b500` (574 B)

- End VA: `0x18023b73e`
- Instructions: 180
- Top mnemonics: `{'mov': 39, 'cmp': 21, 'add': 18, 'lea': 15, 'shr': 7, 'sub': 7, 'test': 6, 'push': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x18023b500, 0x180239100`

---

## Cluster #187: 2 functions (0.07%, cumul 84.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023b140` (810 B)

- End VA: `0x18023b46a`
- Instructions: 237
- Top mnemonics: `{'mov': 73, 'lea': 25, 'add': 14, 'cmp': 13, 'inc': 10, 'sub': 9, 'push': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 6

### All 2 VAs in cluster:

`0x18023b140, 0x18023c410`

---

## Cluster #188: 2 functions (0.07%, cumul 84.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> call -> add`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18024007d` (31 B)

- End VA: `0x18024009c`
- Instructions: 10
- Top mnemonics: `{'pop': 5, 'mov': 1, 'xor': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18024007d, 0x18023cdd2`

---

## Cluster #189: 2 functions (0.07%, cumul 84.62%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> sub -> je`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180241380` (179 B)

- End VA: `0x180241433`
- Instructions: 38
- Top mnemonics: `{'mov': 17, 'sub': 4, 'call': 4, 'add': 4, 'ret': 4, 'je': 3, 'cmp': 1, 'jne': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x180241380, 0x180249200`

---

## Cluster #190: 2 functions (0.07%, cumul 84.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> sub -> mov`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18024148c` (471 B)

- End VA: `0x180241663`
- Instructions: 118
- Top mnemonics: `{'mov': 35, 'sub': 12, 'movabs': 11, 'imul': 10, 'je': 9, 'jmp': 8, 'lea': 6, 'cmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbb000000, 0xcf1bbcdcbf9b0000`
- Callers: 0

### All 2 VAs in cluster:

`0x18024148c, 0x1802615ac`

---

## Cluster #191: 2 functions (0.07%, cumul 84.76%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802416c0` (2035 B)

- End VA: `0x180241eb3`
- Instructions: 534
- Top mnemonics: `{'mov': 197, 'cmp': 47, 'add': 39, 'lea': 37, 'sub': 35, 'test': 14, 'jne': 14, 'jae': 12}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1802416c0, 0x180243750`

---

## Cluster #192: 2 functions (0.07%, cumul 84.83%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180251ea0` (1481 B)

- End VA: `0x180252469`
- Instructions: 383
- Top mnemonics: `{'mov': 164, 'cmp': 36, 'add': 30, 'sub': 25, 'lea': 25, 'jmp': 12, 'movdqu': 10, 'call': 9}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x180251ea0, 0x180252da0`

---

## Cluster #193: 2 functions (0.07%, cumul 84.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180254c50` (2050 B)

- End VA: `0x180255452`
- Instructions: 573
- Top mnemonics: `{'mov': 169, 'cmp': 65, 'lea': 47, 'add': 44, 'sub': 27, 'xor': 20, 'jmp': 19, 'jae': 18}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x180254c50, 0x180280e96`

---

## Cluster #194: 2 functions (0.07%, cumul 84.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180255460` (3157 B)

- End VA: `0x1802560b5`
- Instructions: 863
- Top mnemonics: `{'mov': 276, 'cmp': 86, 'lea': 61, 'sub': 55, 'add': 42, 'jmp': 41, 'je': 36, 'jne': 27}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcbfa56300`
- Callers: 0

### All 2 VAs in cluster:

`0x180255460, 0x1802586a0`

---

## Cluster #195: 2 functions (0.07%, cumul 85.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> pop -> pop -> pop`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180291102` (18 B)

- End VA: `0x180291114`
- Instructions: 8
- Top mnemonics: `{'pop': 6, 'mov': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x180291102, 0x18026169d`

---

## Cluster #196: 2 functions (0.07%, cumul 85.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1802737d0` (691 B)

- End VA: `0x180273a83`
- Instructions: 199
- Top mnemonics: `{'mov': 73, 'cmp': 20, 'add': 12, 'sub': 10, 'push': 8, 'pop': 8, 'lea': 7, 'jne': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbb000000`
- Callers: 6

### All 2 VAs in cluster:

`0x1802737d0, 0x180273a90`

---

## Cluster #197: 2 functions (0.07%, cumul 85.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x1802801a0` (157 B)

- End VA: `0x18028023d`
- Instructions: 43
- Top mnemonics: `{'mov': 19, 'push': 5, 'sub': 3, 'cmp': 3, 'shl': 3, 'dec': 2, 'lea': 1, 'cmovb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1802801a0, 0x180276560`

---

## Cluster #198: 2 functions (0.07%, cumul 85.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027b800` (2831 B)

- End VA: `0x18027c30f`
- Instructions: 722
- Top mnemonics: `{'mov': 296, 'cmp': 75, 'add': 55, 'lea': 50, 'sub': 37, 'jae': 24, 'jne': 20, 'jmp': 18}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18027b800, 0x180281fa0`

---

## Cluster #199: 2 functions (0.07%, cumul 85.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18027e0a0` (311 B)

- End VA: `0x18027e1d7`
- Instructions: 78
- Top mnemonics: `{'mov': 34, 'push': 8, 'lea': 6, 'movups': 5, 'cmp': 4, 'xor': 4, 'add': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x18027e0a0, 0x18027eea0`

---

## Cluster #200: 2 functions (0.07%, cumul 85.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> sub -> add -> pop`
- **Top mnemonics**: `pop, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027ee7d` (28 B)

- End VA: `0x18027ee99`
- Instructions: 12
- Top mnemonics: `{'pop': 8, 'mov': 1, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x18027ee7d, 0x180280183`

---

## Cluster #201: 2 functions (0.07%, cumul 85.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180283a80` (5341 B)

- End VA: `0x180284f5d`
- Instructions: 1571
- Top mnemonics: `{'mov': 517, 'xor': 240, 'add': 225, 'ror': 224, 'lea': 112, 'movzx': 66, 'shr': 49, 'shl': 48}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x180283a80, 0x1802827b0`

---

## Cluster #202: 1 functions (0.03%, cumul 85.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180005b1a` (157 B)

- End VA: `0x180005bb7`
- Instructions: 48
- Top mnemonics: `{'mov': 12, 'xor': 4, 'push': 3, 'movabs': 3, 'imul': 3, 'shr': 3, 'pop': 3, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x37228dea111eb9e, 0xef0a866ab50c6ec9`
- Callers: 0

### All 1 VAs in cluster:

`0x180005b1a`

---

## Cluster #203: 1 functions (0.03%, cumul 85.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180006684` (161 B)

- End VA: `0x180006725`
- Instructions: 46
- Top mnemonics: `{'mov': 12, 'cmp': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'push': 2, 'jbe': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xfcaf3cea01a83c52, 0xc7f6fbecf60480ef`
- Callers: 0

### All 1 VAs in cluster:

`0x180006684`

---

## Cluster #204: 1 functions (0.03%, cumul 85.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180006b8e` (159 B)

- End VA: `0x180006c2d`
- Instructions: 41
- Top mnemonics: `{'mov': 9, 'movabs': 5, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 2, 'sub': 2, 'test': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4819c49b654d13a6, 0x7df42187538d4e1f, 0xa74035f92a95bc4d, 0xa666844234f2311f`
- Callers: 0

### All 1 VAs in cluster:

`0x180006b8e`

---

## Cluster #205: 1 functions (0.03%, cumul 85.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180007c1e` (824 B)

- End VA: `0x180007f56`
- Instructions: 206
- Top mnemonics: `{'mov': 71, 'movabs': 17, 'xor': 16, 'add': 16, 'imul': 13, 'call': 11, 'sub': 9, 'push': 8}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xa73c0c0894d4357d, 0x644c3a6309bfc6b4, 0x4e7904a6fdc0b2b0, 0xe9bd37913d95b3f, 0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x180007c1e`

---

## Cluster #206: 1 functions (0.03%, cumul 85.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180009b8a` (778 B)

- End VA: `0x180009e94`
- Instructions: 203
- Top mnemonics: `{'mov': 88, 'xor': 22, 'shr': 20, 'movabs': 11, 'imul': 11, 'push': 8, 'pop': 8, 'lea': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5a8ee4b91056530b, 0x94d049bb133111eb, 0x296dacddd8a29474, 0xc77d5c2c7cad58fc, 0x8f85f925f792e928`
- Callers: 0

### All 1 VAs in cluster:

`0x180009b8a`

---

## Cluster #207: 1 functions (0.03%, cumul 85.66%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> movaps -> movaps`
- **Top mnemonics**: `movaps, sha1nexte, sha1rnds4`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000d322` (703 B)

- End VA: `0x18000d5e1`
- Instructions: 162
- Top mnemonics: `{'movaps': 29, 'sha1rnds4': 20, 'sha1nexte': 20, 'sha1msg1': 16, 'sha1msg2': 16, 'xorps': 15, 'mov': 8, 'movdqu': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x792d47bb68040c6b, 0xd9bd63339c510f04`
- Callers: 0

### All 1 VAs in cluster:

`0x18000d322`

---

## Cluster #208: 1 functions (0.03%, cumul 85.69%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000d9c2` (364 B)

- End VA: `0x18000db2e`
- Instructions: 98
- Top mnemonics: `{'xor': 13, 'movabs': 9, 'imul': 9, 'mov': 8, 'cmp': 6, 'lea': 6, 'jmp': 6, 'shr': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x85629de0001833d, 0x839909e56304e4d7, 0x697e39387463a3b0, 0x413a7958aeaf60c8`
- Callers: 0

### All 1 VAs in cluster:

`0x18000d9c2`

---

## Cluster #209: 1 functions (0.03%, cumul 85.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800140f6` (656 B)

- End VA: `0x180014386`
- Instructions: 161
- Top mnemonics: `{'mov': 46, 'imul': 18, 'movabs': 12, 'xor': 12, 'sub': 9, 'add': 8, 'push': 7, 'pop': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xf51442013e9a9823, 0x82740f3b7c68e2b1, 0x71a032595720c60d, 0x39d3e50e16be4d82, 0x12be3c2925b8bf53`
- Callers: 0

### All 1 VAs in cluster:

`0x1800140f6`

---

## Cluster #210: 1 functions (0.03%, cumul 85.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180014386` (217 B)

- End VA: `0x18001445f`
- Instructions: 58
- Top mnemonics: `{'mov': 22, 'sub': 7, 'call': 6, 'movabs': 4, 'imul': 4, 'xor': 4, 'push': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb95e4d072b3cf6e9, 0xa8d0f5cb9d111d08, 0xd465b95c67639a5a`
- Callers: 0

### All 1 VAs in cluster:

`0x180014386`

---

## Cluster #211: 1 functions (0.03%, cumul 85.80%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800184f6` (483 B)

- End VA: `0x1800186d9`
- Instructions: 118
- Top mnemonics: `{'mov': 23, 'pop': 16, 'movabs': 15, 'xor': 14, 'imul': 12, 'push': 8, 'sub': 5, 'shr': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc4063f1b44394dce, 0x6e42ff311868448a, 0xbd7ff83ef39878d, 0x2579cbee1aeafce2`
- Callers: 0

### All 1 VAs in cluster:

`0x1800184f6`

---

## Cluster #212: 1 functions (0.03%, cumul 85.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180018d1e` (470 B)

- End VA: `0x180018ef4`
- Instructions: 109
- Top mnemonics: `{'mov': 26, 'movabs': 14, 'sub': 10, 'imul': 10, 'xor': 10, 'push': 8, 'lea': 8, 'call': 8}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xdc03ab64aa79af51, 0x77321e1d30c158a6, 0x3ffffffffffff, 0x28cafda74a9ee6ee`
- Callers: 0

### All 1 VAs in cluster:

`0x180018d1e`

---

## Cluster #213: 1 functions (0.03%, cumul 85.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180019ed2` (142 B)

- End VA: `0x180019f60`
- Instructions: 34
- Top mnemonics: `{'mov': 9, 'movabs': 5, 'xor': 5, 'imul': 4, 'shr': 3, 'push': 2, 'pop': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe61c427e752c2992, 0x17671b5d8beeaf9e, 0xe163c7af7fe1a06b, 0x261bcb613d06ac02`
- Callers: 0

### All 1 VAs in cluster:

`0x180019ed2`

---

## Cluster #214: 1 functions (0.03%, cumul 85.90%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, jae`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180019fd4` (1559 B)

- End VA: `0x18001a5eb`
- Instructions: 430
- Top mnemonics: `{'mov': 188, 'cmp': 45, 'jae': 22, 'movabs': 20, 'add': 19, 'sub': 14, 'imul': 14, 'xor': 14}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe13f1d5afcec4a3e, 0x107f0fca3a4f41bb, 0x7599a7512b083732, 0xd4dd7d41d5f1f717`
- Callers: 0

### All 1 VAs in cluster:

`0x180019fd4`

---

## Cluster #215: 1 functions (0.03%, cumul 85.94%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18001c9c4` (335 B)

- End VA: `0x18001cb13`
- Instructions: 81
- Top mnemonics: `{'mov': 14, 'movabs': 10, 'imul': 8, 'xor': 8, 'push': 4, 'shr': 4, 'cmp': 4, 'pop': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x64ca64a0d407e92a, 0x723148037c625ecb, 0xab97990581969d7d, 0xf5912432111ed2c5`
- Callers: 0

### All 1 VAs in cluster:

`0x18001c9c4`

---

## Cluster #216: 1 functions (0.03%, cumul 85.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18001cb14` (166 B)

- End VA: `0x18001cbba`
- Instructions: 46
- Top mnemonics: `{'mov': 16, 'imul': 4, 'xor': 4, 'movabs': 3, 'shr': 3, 'cmp': 3, 'je': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x928915205053cdcb, 0xd97feb368a346448`
- Callers: 0

### All 1 VAs in cluster:

`0x18001cb14`

---

## Cluster #217: 1 functions (0.03%, cumul 86.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180024ff4` (1769 B)

- End VA: `0x1800256dd`
- Instructions: 433
- Top mnemonics: `{'mov': 193, 'cmp': 30, 'movabs': 24, 'sub': 21, 'add': 21, 'lea': 17, 'shr': 16, 'imul': 15}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x51b788751f1a48ae, 0x56ce2d0a7f46ac53, 0xc1b2d78d05289dee, 0x9bc4510a46589813`
- Callers: 0

### All 1 VAs in cluster:

`0x180024ff4`

---

## Cluster #218: 1 functions (0.03%, cumul 86.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int`

### Representative function: `0x18002701c` (1388 B)

- End VA: `0x180027588`
- Instructions: 291
- Top mnemonics: `{'mov': 82, 'imul': 48, 'xor': 47, 'movabs': 37, 'sub': 15, 'call': 12, 'push': 8, 'pop': 8}`
- Direct calls: 3
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xe0211ee3e2069580, 0x94d049bb133111eb, 0x2b808c10eecdf3e, 0x9ffe2226aac0454a, 0x9a0102dd34d57634`
- Callers: 0

### All 1 VAs in cluster:

`0x18002701c`

---

## Cluster #219: 1 functions (0.03%, cumul 86.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18002d75c` (75 B)

- End VA: `0x18002d7a7`
- Instructions: 19
- Top mnemonics: `{'mov': 7, 'push': 2, 'movabs': 2, 'call': 2, 'pop': 2, 'sub': 1, 'xchg': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xe0de1b10858233ce, 0xf72f5f413f372894`
- Callers: 0

### All 1 VAs in cluster:

`0x18002d75c`

---

## Cluster #220: 1 functions (0.03%, cumul 86.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18002e7e4` (1325 B)

- End VA: `0x18002ed11`
- Instructions: 333
- Top mnemonics: `{'mov': 143, 'cmp': 33, 'xor': 24, 'jne': 22, 'movabs': 21, 'imul': 16, 'je': 13, 'sub': 10}`
- Direct calls: 0
- Indirect calls: 10
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3de5315b4ceba77c, 0x7f88f36b9ff54234, 0xd9bc8d3201784317, 0x71730f893f7dfe63`
- Callers: 0

### All 1 VAs in cluster:

`0x18002e7e4`

---

## Cluster #221: 1 functions (0.03%, cumul 86.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800311bc` (1049 B)

- End VA: `0x1800315d5`
- Instructions: 276
- Top mnemonics: `{'mov': 92, 'add': 25, 'pop': 24, 'movabs': 21, 'xor': 18, 'imul': 15, 'cmp': 12, 'call': 12}`
- Direct calls: 10
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4d49d02c280993c9, 0x24269a243f59fe2e, 0x436f9017867479f1, 0xfff6021fc6f67bc6`
- Callers: 0

### All 1 VAs in cluster:

`0x1800311bc`

---

## Cluster #222: 1 functions (0.03%, cumul 86.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180031dfc` (1131 B)

- End VA: `0x180032267`
- Instructions: 275
- Top mnemonics: `{'mov': 121, 'movabs': 28, 'xor': 25, 'imul': 20, 'nop': 18, 'call': 10, 'sub': 9, 'cmp': 8}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xec3be73d5a3aa5b9, 0xe2f6b92006a96e0e, 0x3f2dedf042da422e, 0x317888cfb959b48f`
- Callers: 0

### All 1 VAs in cluster:

`0x180031dfc`

---

## Cluster #223: 1 functions (0.03%, cumul 86.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180034f62` (535 B)

- End VA: `0x180035179`
- Instructions: 106
- Top mnemonics: `{'movabs': 25, 'imul': 18, 'xor': 18, 'mov': 16, 'sub': 7, 'call': 5, 'shr': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1c586ac4b5d5d775, 0xc904433be833681c, 0x1ffffffffff, 0x9e3d5db3130b5872`
- Callers: 0

### All 1 VAs in cluster:

`0x180034f62`

---

## Cluster #224: 1 functions (0.03%, cumul 86.25%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> mov`
- **Top mnemonics**: `sub, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180043636` (35 B)

- End VA: `0x180043659`
- Instructions: 10
- Top mnemonics: `{'mov': 2, 'sub': 1, 'test': 1, 'je': 1, 'movabs': 1, 'call': 1, 'xor': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x9ebfe5a00434ff05`
- Callers: 0

### All 1 VAs in cluster:

`0x180043636`

---

## Cluster #225: 1 functions (0.03%, cumul 86.28%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18004365a` (50 B)

- End VA: `0x18004368c`
- Instructions: 12
- Top mnemonics: `{'mov': 4, 'movabs': 2, 'push': 1, 'sub': 1, 'call': 1, 'add': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xf0f4f500d2d9d7c9, 0xf72f5f413f372894`
- Callers: 0

### All 1 VAs in cluster:

`0x18004365a`

---

## Cluster #226: 1 functions (0.03%, cumul 86.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800464c4` (165 B)

- End VA: `0x180046569`
- Instructions: 45
- Top mnemonics: `{'mov': 7, 'movabs': 5, 'imul': 5, 'xor': 5, 'shr': 3, 'je': 3, 'add': 3, 'cmp': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x87d27fbd75163635, 0x2cd3df6aa3507c9b, 0x56d6f1b3b95b5c46, 0x35ec659e09eb32f9`
- Callers: 1

### All 1 VAs in cluster:

`0x1800464c4`

---

## Cluster #227: 1 functions (0.03%, cumul 86.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180046f8c` (1639 B)

- End VA: `0x1800475f3`
- Instructions: 403
- Top mnemonics: `{'mov': 153, 'xor': 34, 'cmp': 31, 'movabs': 29, 'imul': 22, 'je': 14, 'jmp': 14, 'jne': 12}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe1ec5122d760cf7b, 0x725582d7fea1b047, 0xf0b81430982ab000, 0x95d657015811c5`
- Callers: 1

### All 1 VAs in cluster:

`0x180046f8c`

---

## Cluster #228: 1 functions (0.03%, cumul 86.39%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800496d0` (309 B)

- End VA: `0x180049805`
- Instructions: 67
- Top mnemonics: `{'mov': 28, 'movabs': 7, 'imul': 7, 'xor': 7, 'jmp': 4, 'shr': 3, 'movzx': 3, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x507f57b0b5bed131, 0x7e7f76099a0e353b, 0x7e7f76099a0e353b`
- Callers: 0

### All 1 VAs in cluster:

`0x1800496d0`

---

## Cluster #229: 1 functions (0.03%, cumul 86.42%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18004d73d` (437 B)

- End VA: `0x18004d8f2`
- Instructions: 112
- Top mnemonics: `{'mov': 27, 'xor': 12, 'imul': 11, 'movabs': 9, 'push': 8, 'pop': 8, 'sub': 5, 'lea': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x70fc089106b03387, 0xaa3ecdb5aa76e1b7, 0x734c2f126533fea8, 0x12d4f175217dcc2f`
- Callers: 0

### All 1 VAs in cluster:

`0x18004d73d`

---

## Cluster #230: 1 functions (0.03%, cumul 86.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18004ecdb` (682 B)

- End VA: `0x18004ef85`
- Instructions: 202
- Top mnemonics: `{'mov': 96, 'xor': 22, 'shr': 21, 'imul': 16, 'push': 8, 'movabs': 8, 'pop': 8, 'add': 6}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xaa1535dd0cfda015, 0x9e3e4c32e348088f, 0x94d049bb133111eb, 0xaa1535dd0cfda015, 0x3f22eb82a5f9f9f3`
- Callers: 0

### All 1 VAs in cluster:

`0x18004ecdb`

---

## Cluster #231: 1 functions (0.03%, cumul 86.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18004f160` (356 B)

- End VA: `0x18004f2c4`
- Instructions: 75
- Top mnemonics: `{'movabs': 17, 'xor': 13, 'imul': 12, 'mov': 10, 'push': 5, 'pop': 5, 'sub': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x46c48d7dd9b4c5cd, 0x148a4c33353f3b13, 0x949bc38d77e2cdfb, 0x7fb58d6f788d7523`
- Callers: 0

### All 1 VAs in cluster:

`0x18004f160`

---

## Cluster #232: 1 functions (0.03%, cumul 86.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180056a5a` (718 B)

- End VA: `0x180056d28`
- Instructions: 188
- Top mnemonics: `{'mov': 82, 'sub': 13, 'xor': 12, 'movabs': 11, 'call': 10, 'push': 8, 'imul': 8, 'add': 8}`
- Direct calls: 8
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xde83c0d79bcd392f, 0x94d049bb133111eb, 0xbf27e084af2cfbcd, 0x1e9a253973a14da9, 0x8af31af374228729`
- Callers: 0

### All 1 VAs in cluster:

`0x180056a5a`

---

## Cluster #233: 1 functions (0.03%, cumul 86.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18005a658` (404 B)

- End VA: `0x18005a7ec`
- Instructions: 96
- Top mnemonics: `{'mov': 34, 'movabs': 12, 'imul': 9, 'xor': 9, 'nop': 6, 'sub': 4, 'shr': 4, 'push': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xff003b16b14654f, 0xcd874406e8cb3635, 0x9b08c5565a9ba894, 0x6aec660eca12484f`
- Callers: 0

### All 1 VAs in cluster:

`0x18005a658`

---

## Cluster #234: 1 functions (0.03%, cumul 86.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18005afd6` (692 B)

- End VA: `0x18005b28a`
- Instructions: 172
- Top mnemonics: `{'mov': 52, 'xor': 25, 'add': 14, 'movabs': 13, 'imul': 13, 'push': 8, 'pop': 8, 'cmp': 6}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xe04603e01ca89871, 0xd164e34a374e0060, 0x39b16205e0d1248f, 0x94d049bb133111eb, 0xea897013cbaa45ad`
- Callers: 0

### All 1 VAs in cluster:

`0x18005afd6`

---

## Cluster #235: 1 functions (0.03%, cumul 86.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18005cb98` (185 B)

- End VA: `0x18005cc51`
- Instructions: 49
- Top mnemonics: `{'mov': 17, 'imul': 4, 'xor': 4, 'shl': 3, 'movabs': 3, 'shr': 3, 'cmp': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7e0f79150f3be944, 0x4463af079a2d0375`
- Callers: 0

### All 1 VAs in cluster:

`0x18005cb98`

---

## Cluster #236: 1 functions (0.03%, cumul 86.66%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18005dbc6` (155 B)

- End VA: `0x18005dc61`
- Instructions: 45
- Top mnemonics: `{'mov': 12, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'cmp': 3, 'jbe': 2, 'test': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5e63b1ccc55a1da2, 0x4434e416708b8ef5`
- Callers: 0

### All 1 VAs in cluster:

`0x18005dbc6`

---

## Cluster #237: 1 functions (0.03%, cumul 86.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18005e49e` (307 B)

- End VA: `0x18005e5d1`
- Instructions: 91
- Top mnemonics: `{'mov': 37, 'call': 9, 'push': 8, 'pop': 8, 'imul': 4, 'xor': 4, 'movabs': 3, 'shr': 3}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcefca7e7a994aaf8, 0x3f36c5bd5af6c754`
- Callers: 0

### All 1 VAs in cluster:

`0x18005e49e`

---

## Cluster #238: 1 functions (0.03%, cumul 86.73%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> movaps -> mov`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18006a5c7` (816 B)

- End VA: `0x18006a8f7`
- Instructions: 166
- Top mnemonics: `{'movabs': 17, 'imul': 17, 'xor': 17, 'addsd': 12, 'mulsd': 11, 'mov': 10, 'movapd': 10, 'movsd': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd7c1c52f13c829f8, 0x2cb340f66a0f8298, 0x917397cfca2927bd, 0x50431826752656fa`
- Callers: 0

### All 1 VAs in cluster:

`0x18006a5c7`

---

## Cluster #239: 1 functions (0.03%, cumul 86.77%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18006aa3f` (151 B)

- End VA: `0x18006aad6`
- Instructions: 35
- Top mnemonics: `{'mov': 9, 'xor': 6, 'movabs': 5, 'imul': 4, 'shr': 4, 'sub': 2, 'and': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6d1ac72017242453, 0x6d6cc920706acb23, 0x7fffffffffff, 0xd775fc4f1af85a8f`
- Callers: 0

### All 1 VAs in cluster:

`0x18006aa3f`

---

## Cluster #240: 1 functions (0.03%, cumul 86.80%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18006abba` (444 B)

- End VA: `0x18006ad76`
- Instructions: 120
- Top mnemonics: `{'mov': 38, 'movabs': 11, 'sub': 9, 'xor': 9, 'push': 8, 'imul': 8, 'pop': 8, 'add': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb9a5a2fc6a3890d3, 0x24c0116e0384aef0, 0x34678edfa675a8c2, 0x71928c716bd9ba69`
- Callers: 0

### All 1 VAs in cluster:

`0x18006abba`

---

## Cluster #241: 1 functions (0.03%, cumul 86.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> movaps`
- **Top mnemonics**: `movaps, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180084f4c` (288 B)

- End VA: `0x18008506c`
- Instructions: 71
- Top mnemonics: `{'mov': 26, 'xor': 7, 'movaps': 6, 'lea': 3, 'movups': 3, 'shr': 3, 'push': 2, 'xorps': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfffffffffffff, 0xdb727bea875356e6`
- Callers: 0

### All 1 VAs in cluster:

`0x180084f4c`

---

## Cluster #242: 1 functions (0.03%, cumul 86.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180086ea0` (3333 B)

- End VA: `0x180087ba5`
- Instructions: 713
- Top mnemonics: `{'mov': 284, 'cmp': 53, 'xor': 49, 'imul': 37, 'jne': 35, 'jmp': 30, 'sub': 27, 'movabs': 26}`
- Direct calls: 4
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x87a91316c1998cb6, 0xc7935014c40b6268, 0x8151ef2baae0d531, 0xf38f4bf4f875b900`
- Callers: 0

### All 1 VAs in cluster:

`0x180086ea0`

---

## Cluster #243: 1 functions (0.03%, cumul 86.90%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180088508` (184 B)

- End VA: `0x1800885c0`
- Instructions: 56
- Top mnemonics: `{'mov': 10, 'xor': 9, 'imul': 6, 'cmp': 5, 'je': 3, 'add': 3, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x180088508`

---

## Cluster #244: 1 functions (0.03%, cumul 86.94%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800885c0` (417 B)

- End VA: `0x180088761`
- Instructions: 124
- Top mnemonics: `{'mov': 28, 'cmp': 14, 'jne': 12, 'xor': 11, 'push': 8, 'je': 8, 'pop': 8, 'lea': 6}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf45a4dcf1ed5fd30, 0x35f3aad54874b441`
- Callers: 0

### All 1 VAs in cluster:

`0x1800885c0`

---

## Cluster #245: 1 functions (0.03%, cumul 86.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18009017a` (246 B)

- End VA: `0x180090270`
- Instructions: 61
- Top mnemonics: `{'mov': 10, 'xor': 10, 'movabs': 9, 'imul': 7, 'cmp': 5, 'shr': 3, 'je': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2a6aad6299a9c7fc, 0x1085a444c1d63a3b, 0xf107b6a2da920c59, 0x2778c06cfbe8f488`
- Callers: 0

### All 1 VAs in cluster:

`0x18009017a`

---

## Cluster #246: 1 functions (0.03%, cumul 87.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x180091814` (453 B)

- End VA: `0x1800919d9`
- Instructions: 99
- Top mnemonics: `{'mov': 24, 'movabs': 15, 'imul': 12, 'xor': 8, 'push': 6, 'pop': 6, 'sub': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xaf00de046015e522, 0xa0b5a7ce95ed9504, 0x6ccba6203411ceab, 0x7fd9f230bd54bc05`
- Callers: 0

### All 1 VAs in cluster:

`0x180091814`

---

## Cluster #247: 1 functions (0.03%, cumul 87.04%)

- **Size bucket**: ?
- **Prologue**: `sub -> movabs -> mov -> imul`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18009636a` (111 B)

- End VA: `0x1800963d9`
- Instructions: 25
- Top mnemonics: `{'xor': 5, 'movabs': 4, 'mov': 4, 'imul': 4, 'shr': 3, 'sub': 2, 'call': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1e3abd928146bcb2, 0x4bc21c0810e79d8f, 0x967d9456825df4b`
- Callers: 0

### All 1 VAs in cluster:

`0x18009636a`

---

## Cluster #248: 1 functions (0.03%, cumul 87.08%)

- **Size bucket**: ?
- **Prologue**: `push -> shl -> or -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18009e076` (138 B)

- End VA: `0x18009e100`
- Instructions: 37
- Top mnemonics: `{'mov': 6, 'cmp': 5, 'xor': 5, 'movabs': 3, 'imul': 3, 'shr': 3, 'je': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6297b8e82889d3cb, 0xa8770230778e74d0`
- Callers: 0

### All 1 VAs in cluster:

`0x18009e076`

---

## Cluster #249: 1 functions (0.03%, cumul 87.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movzx`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18009e50e` (804 B)

- End VA: `0x18009e832`
- Instructions: 232
- Top mnemonics: `{'mov': 57, 'nop': 24, 'movzx': 19, 'xor': 14, 'je': 12, 'test': 12, 'imul': 11, 'shr': 10}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc64b3e0c587dccf0, 0x2a2d673a65146f56, 0xdcb5b9c4404c5e3, 0x2f0815de17760eaa`
- Callers: 0

### All 1 VAs in cluster:

`0x18009e50e`

---

## Cluster #250: 1 functions (0.03%, cumul 87.15%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18009e832` (14441 B)

- End VA: `0x1800a209b`
- Instructions: 3188
- Top mnemonics: `{'mov': 475, 'xor': 444, 'lea': 313, 'imul': 305, 'jmp': 297, 'movabs': 287, 'cmp': 187, 'movzx': 119}`
- Direct calls: 11
- Indirect calls: 35
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xaf9d7266b876e01c, 0x1db5c0dc02af0fef, 0xfb6f30ab9c21e428, 0xf2ee8b08e9b77703`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18009e832`

---

## Cluster #251: 1 functions (0.03%, cumul 87.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1800a23d4` (461 B)

- End VA: `0x1800a25a1`
- Instructions: 122
- Top mnemonics: `{'mov': 41, 'movabs': 8, 'imul': 8, 'xor': 8, 'test': 7, 'shr': 6, 'nop': 6, 'lea': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4daa523955712456, 0x9340247364a9b9f8, 0x5638633db1dc318a, 0x4d84190622ecfca1`
- Callers: 0

### All 1 VAs in cluster:

`0x1800a23d4`

---

## Cluster #252: 1 functions (0.03%, cumul 87.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x1800ac576` (105038 B)

- End VA: `0x1800c5fc4`
- Instructions: 2353
- Top mnemonics: `{'mov': 1301, 'sub': 547, 'movabs': 231, 'imul': 192, 'xor': 52, 'push': 8, 'shr': 4, 'cmp': 4}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xce415dcdae875a47, 0x166c012b35f1894f, 0x8d5c1f873f484c24, 0xed1c6044052c45fd`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1800ac576`

---

## Cluster #253: 1 functions (0.03%, cumul 87.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> shl`
- **Top mnemonics**: `imul, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c610a` (73 B)

- End VA: `0x1800c6153`
- Instructions: 22
- Top mnemonics: `{'mov': 5, 'imul': 3, 'shr': 3, 'xor': 3, 'push': 1, 'shl': 1, 'movabs': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800c610a`

---

## Cluster #254: 1 functions (0.03%, cumul 87.28%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800c6154` (216 B)

- End VA: `0x1800c622c`
- Instructions: 60
- Top mnemonics: `{'mov': 13, 'cmp': 7, 'je': 6, 'xor': 5, 'movabs': 4, 'imul': 4, 'shr': 3, 'add': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb8854b3bccc092de, 0xf605bd1314a75ff8, 0x1106530fdeb68d80`
- Callers: 0

### All 1 VAs in cluster:

`0x1800c6154`

---

## Cluster #255: 1 functions (0.03%, cumul 87.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800c7731` (589 B)

- End VA: `0x1800c797e`
- Instructions: 145
- Top mnemonics: `{'mov': 38, 'movabs': 14, 'lea': 11, 'shl': 10, 'imul': 9, 'xor': 9, 'add': 9, 'push': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x306970fb3d468826, 0x212a590e4080c665, 0x1b93b043c5472c3c, 0xa0478ddef2aa5d45`
- Callers: 0

### All 1 VAs in cluster:

`0x1800c7731`

---

## Cluster #256: 1 functions (0.03%, cumul 87.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800caa64` (536 B)

- End VA: `0x1800cac7c`
- Instructions: 112
- Top mnemonics: `{'movabs': 23, 'xor': 17, 'mov': 16, 'imul': 15, 'pop': 6, 'sub': 5, 'je': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8b4ef12ab6cf8277, 0x4c2feab2db91ec50, 0x37226e3ee45c7b7e, 0x3bbde37977cd730b`
- Callers: 0

### All 1 VAs in cluster:

`0x1800caa64`

---

## Cluster #257: 1 functions (0.03%, cumul 87.39%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `jmp`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cf762` (99 B)

- End VA: `0x1800cf7c5`
- Instructions: 26
- Top mnemonics: `{'mov': 6, 'nop': 4, 'jmp': 3, 'inc': 3, 'lea': 2, 'call': 2, 'push': 1, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xa16b17671160ae50`
- Callers: 0

### All 1 VAs in cluster:

`0x1800cf762`

---

## Cluster #258: 1 functions (0.03%, cumul 87.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> lea`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cf7c5` (27 B)

- End VA: `0x1800cf7e0`
- Instructions: 8
- Top mnemonics: `{'mov': 1, 'push': 1, 'sub': 1, 'lea': 1, 'inc': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800cf7c5`

---

## Cluster #259: 1 functions (0.03%, cumul 87.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, movdqa, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800d47ea` (954 B)

- End VA: `0x1800d4ba4`
- Instructions: 191
- Top mnemonics: `{'movabs': 25, 'xor': 20, 'movdqa': 19, 'mov': 18, 'imul': 16, 'push': 7, 'psrlq': 7, 'pop': 7}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xae9e7544c4b35fa9, 0xb96a9bff8ae19e32, 0xfc655331e7326f9e, 0x331ad228268398d6`
- Callers: 0

### All 1 VAs in cluster:

`0x1800d47ea`

---

## Cluster #260: 1 functions (0.03%, cumul 87.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movdqa, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d4ba4` (2566 B)

- End VA: `0x1800d55aa`
- Instructions: 550
- Top mnemonics: `{'mov': 147, 'xor': 47, 'movdqa': 45, 'paddd': 32, 'sha256rnds2': 32, 'add': 24, 'pshufd': 21, 'movabs': 20}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x64bd4cbd7f894cdf, 0x94d049bb133111eb, 0x3bd6edb2ade0c733, 0xc7d9ada4b7fb05b3, 0x6646b4c37e8a301a`
- Callers: 0

### All 1 VAs in cluster:

`0x1800d4ba4`

---

## Cluster #261: 1 functions (0.03%, cumul 87.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800d5c10` (271 B)

- End VA: `0x1800d5d1f`
- Instructions: 61
- Top mnemonics: `{'movabs': 12, 'xor': 11, 'imul': 9, 'mov': 8, 'push': 3, 'shr': 3, 'pop': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcf726cdb2ab378ba, 0x549da3dcbdbfc6b9, 0xe9791de5a118de35, 0x4e4c1f5aaba2d16d`
- Callers: 0

### All 1 VAs in cluster:

`0x1800d5c10`

---

## Cluster #262: 1 functions (0.03%, cumul 87.56%)

- **Size bucket**: ?
- **Prologue**: `push -> movd -> mov -> shr`
- **Top mnemonics**: `movss, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d983a` (131 B)

- End VA: `0x1800d98bd`
- Instructions: 38
- Top mnemonics: `{'mov': 5, 'movss': 5, 'test': 3, 'movd': 2, 'shr': 2, 'cmp': 2, 'add': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800d983a`

---

## Cluster #263: 1 functions (0.03%, cumul 87.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800e4692` (328 B)

- End VA: `0x1800e47da`
- Instructions: 90
- Top mnemonics: `{'mov': 21, 'movabs': 8, 'push': 7, 'cmp': 7, 'xor': 7, 'pop': 7, 'imul': 6, 'add': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa9eec4532027da7a, 0xf062e6136713ef1e, 0x5ad4d7a225bcccf, 0x604f6a338d591702`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e4692`

---

## Cluster #264: 1 functions (0.03%, cumul 87.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e58ae` (152 B)

- End VA: `0x1800e5946`
- Instructions: 42
- Top mnemonics: `{'mov': 11, 'xor': 6, 'imul': 5, 'movabs': 4, 'shr': 4, 'pop': 4, 'push': 2, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x61666b132f09e75d, 0xa5d4fa551da17c29, 0xa4d239001c19425f`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e58ae`

---

## Cluster #265: 1 functions (0.03%, cumul 87.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> movabs -> movabs`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e6ac8` (261 B)

- End VA: `0x1800e6bcd`
- Instructions: 57
- Top mnemonics: `{'mov': 18, 'add': 4, 'xor': 4, 'cmp': 4, 'movabs': 3, 'je': 3, 'jne': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xd9325ffb2e02fdf7, 0x64b87de9d07842bf, 0x480741052ce03a9`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e6ac8`

---

## Cluster #266: 1 functions (0.03%, cumul 87.70%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> test -> je`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800f22e7` (124 B)

- End VA: `0x1800f2363`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'sub': 1, 'test': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x71f4f318d03e2ff9, 0xb1d797ea68daf829`
- Callers: 0

### All 1 VAs in cluster:

`0x1800f22e7`

---

## Cluster #267: 1 functions (0.03%, cumul 87.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `imul`

### Representative function: `0x1800f4d14` (21850 B)

- End VA: `0x1800fa26e`
- Instructions: 3088
- Top mnemonics: `{'mov': 1172, 'movabs': 388, 'xor': 319, 'imul': 257, 'lea': 146, 'call': 143, 'cmp': 130, 'sub': 110}`
- Direct calls: 47
- Indirect calls: 96
- IAT refs: []
- String refs (14):
  - `0x1800f598d` -> `0x180304884`: `W:EasyAntiCheat\Localization\`
  - `0x1800f62a1` -> `0x1802e8df0`: `W:*.cfg`
  - `0x1800f6346` -> `0x180304818`: `W:No localization directory specified`
  - `0x1800f66c8` -> `0x1802e8e30`: `A:en_us`
  - `0x1800f678d` -> `0x1802e8dd0`: `W:.cfg`
  - `0x1800f690d` -> `0x1802e8e30`: `A:en_us`
  - `0x1800f6b0f` -> `0x1803049b8`: `W:File not found '`
  - `0x1800f7824` -> `0x1803046d2`: `W:Expected '{' at position %i`
- Hot constants: `0x94d049bb133111eb, 0x9cfc010599fd7537, 0xd86d5815cfbdbec, 0x5151bdee9ea7d6bc, 0x89186976bdeae6d`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1800f4d14`

---

## Cluster #268: 1 functions (0.03%, cumul 87.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800fe890` (291 B)

- End VA: `0x1800fe9b3`
- Instructions: 87
- Top mnemonics: `{'mov': 26, 'xor': 8, 'push': 7, 'pop': 7, 'movabs': 6, 'imul': 5, 'test': 4, 'cmove': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd2453c483a56df04, 0xcc78a8d8759523a3, 0x8a6ef9599e799fe, 0x1ec26ed75f486e67`
- Callers: 0

### All 1 VAs in cluster:

`0x1800fe890`

---

## Cluster #269: 1 functions (0.03%, cumul 87.80%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> shl -> or`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800ffc6f` (162 B)

- End VA: `0x1800ffd11`
- Instructions: 45
- Top mnemonics: `{'mov': 11, 'xor': 5, 'sub': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'je': 2, 'add': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xfa5d6356b22dcb9e, 0x5a24c1577d5d3353`
- Callers: 0

### All 1 VAs in cluster:

`0x1800ffc6f`

---

## Cluster #270: 1 functions (0.03%, cumul 87.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18010108a` (287 B)

- End VA: `0x1801011a9`
- Instructions: 91
- Top mnemonics: `{'mov': 19, 'xor': 11, 'imul': 7, 'test': 7, 'je': 5, 'cmp': 4, 'jne': 4, 'jmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x9d44ea3705af1767, 0x8faad5cacba184e8, 0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x18010108a`

---

## Cluster #271: 1 functions (0.03%, cumul 87.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1801045e1` (4023 B)

- End VA: `0x180105598`
- Instructions: 829
- Top mnemonics: `{'mov': 290, 'xor': 70, 'lea': 69, 'call': 60, 'movabs': 59, 'test': 53, 'imul': 51, 'sub': 44}`
- Direct calls: 17
- Indirect calls: 43
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x13063fcccdc0f38f, 0xc0ece178b1fd2b21, 0x78e65a2de95d96e9, 0xab47153bdbc99374`
- Callers: 0

### All 1 VAs in cluster:

`0x1801045e1`

---

## Cluster #272: 1 functions (0.03%, cumul 87.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180105598` (3273 B)

- End VA: `0x180106261`
- Instructions: 601
- Top mnemonics: `{'mov': 181, 'movabs': 98, 'lea': 74, 'xor': 66, 'imul': 61, 'sub': 24, 'cmp': 15, 'call': 14}`
- Direct calls: 1
- Indirect calls: 13
- IAT refs: []
- String refs (1):
  - `0x180105767` -> `0x18030416f`: `A:01DB42`
- Hot constants: `0x94d049bb133111eb, 0xa65b59f6ae8b2107, 0xb9821b3b3a9f290f, 0xffac85626560fc1a, 0x208c3f5d913d85d6`
- Callers: 0

### All 1 VAs in cluster:

`0x180105598`

---

## Cluster #273: 1 functions (0.03%, cumul 87.94%)

- **Size bucket**: ?
- **Prologue**: `sub -> shl -> or -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180106610` (197 B)

- End VA: `0x1801066d5`
- Instructions: 41
- Top mnemonics: `{'mov': 8, 'movabs': 7, 'xor': 7, 'imul': 5, 'shr': 4, 'sub': 2, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf2ef60397b2f5fa2, 0x7475289d3fb098ea, 0xe03f772c941b4c92, 0xd3fa6706f86a2614`
- Callers: 0

### All 1 VAs in cluster:

`0x180106610`

---

## Cluster #274: 1 functions (0.03%, cumul 87.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801090e0` (10660 B)

- End VA: `0x18010ba84`
- Instructions: 1960
- Top mnemonics: `{'mov': 942, 'xor': 147, 'cmp': 107, 'movabs': 106, 'imul': 92, 'call': 89, 'sub': 78, 'je': 62}`
- Direct calls: 27
- Indirect calls: 62
- IAT refs: []
- String refs (6):
  - `0x18010a04a` -> `0x180303d1e`: `A:MessageTooSmallA`
  - `0x18010a111` -> `0x180303983`: `A:MMCorruptedData`
  - `0x18010a145` -> `0x180303890`: `A:MessageTooLarge`
  - `0x18010a175` -> `0x180303ccb`: `A:MessageTooSmallB`
  - `0x18010a4de` -> `0x180303985`: `A:CorruptedData`
  - `0x18010a5ff` -> `0x180303c78`: `A:MessageTooSmallC`
- Hot constants: `0x94d049bb133111eb, 0xb74a0e7a2033d9ce, 0x92ed778af5b01c4b, 0xa37722758a835002, 0x466d6514e3ca2a47`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1801090e0`

---

## Cluster #275: 1 functions (0.03%, cumul 88.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801119a4` (14274 B)

- End VA: `0x180115166`
- Instructions: 2881
- Top mnemonics: `{'mov': 1369, 'movabs': 248, 'lea': 226, 'sub': 201, 'call': 184, 'imul': 156, 'xor': 150, 'shr': 72}`
- Direct calls: 16
- Indirect calls: 168
- IAT refs: []
- String refs (18):
  - `0x180111d97` -> `0x1802ef158`: `A::??28/>?83>:/([`
  - `0x1801126c7` -> `0x1802ef2f8`: `A:30$?%829Q`
  - `0x18011278a` -> `0x1802ef358`: `A:YROLRH^HBH;`
  - `0x18011283a` -> `0x1802ef3b8`: `A:FDQDI\VQWPVQ%`
  - `0x18011291d` -> `0x1802ef438`: `A:>295<>6.]`
  - `0x1801129ea` -> `0x1802ef498`: `A:$5.47>g$/"&34G`
  - `0x180112bf2` -> `0x1802ef5c8`: `A:6+<7& ;208S`
  - `0x180112c8c` -> `0x1802ef620`: `A:[RE^UX\IN=`
- Hot constants: `0xb4f2a501c0bc0184, 0x8c2b867fdc0bfbc8, 0x680951707f1113a4, 0x445849dace614e33, 0x94d049bb133111eb`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1801119a4`

---

## Cluster #276: 1 functions (0.03%, cumul 88.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18011b1fc` (157 B)

- End VA: `0x18011b299`
- Instructions: 42
- Top mnemonics: `{'xor': 8, 'mov': 6, 'imul': 5, 'movabs': 4, 'shr': 4, 'test': 2, 'je': 2, 'movzx': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xde746cf7b130f7b2, 0xd993728fe5bf8cdb, 0xcb029f74e7ebce4f`
- Callers: 0

### All 1 VAs in cluster:

`0x18011b1fc`

---

## Cluster #277: 1 functions (0.03%, cumul 88.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18011d213` (400 B)

- End VA: `0x18011d3a3`
- Instructions: 101
- Top mnemonics: `{'mov': 31, 'movabs': 9, 'push': 8, 'imul': 8, 'xor': 8, 'pop': 8, 'lea': 6, 'call': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x45490e496e01cd5d, 0x94d049bb133111eb, 0x444517893720356b, 0x57c5f5c197e56f0, 0xfcb53b00203fa14f`
- Callers: 0

### All 1 VAs in cluster:

`0x18011d213`

---

## Cluster #278: 1 functions (0.03%, cumul 88.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18011eb76` (267 B)

- End VA: `0x18011ec81`
- Instructions: 71
- Top mnemonics: `{'mov': 17, 'push': 8, 'movabs': 8, 'pop': 8, 'imul': 6, 'xor': 6, 'shr': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2b6eb574b1a4b01e, 0x5de92cd6b61d58bd, 0xf02b8180b9c0f3d0, 0x567eb7b3330dad5d`
- Callers: 0

### All 1 VAs in cluster:

`0x18011eb76`

---

## Cluster #279: 1 functions (0.03%, cumul 88.15%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, movups`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18012187d` (809 B)

- End VA: `0x180121ba6`
- Instructions: 163
- Top mnemonics: `{'mov': 65, 'movups': 18, 'movabs': 13, 'xor': 12, 'call': 9, 'lea': 9, 'push': 8, 'imul': 8}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xbb204403b21b8aa5, 0xfd146c537cf4f287, 0x8d25f0db5081efad, 0x1c69e1a83293ec70`
- Callers: 0

### All 1 VAs in cluster:

`0x18012187d`

---

## Cluster #280: 1 functions (0.03%, cumul 88.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180121ba6` (48 B)

- End VA: `0x180121bd6`
- Instructions: 18
- Top mnemonics: `{'mov': 6, 'push': 2, 'sub': 2, 'pop': 2, 'xor': 1, 'call': 1, 'test': 1, 'cmove': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180121ba6`

---

## Cluster #281: 1 functions (0.03%, cumul 88.22%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> test -> je`
- **Top mnemonics**: `je, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180121bd6` (137 B)

- End VA: `0x180121c5f`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'je': 3, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'add': 3, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xfccab4e0483ee80c, 0x3cf0be0f2a948773`
- Callers: 0

### All 1 VAs in cluster:

`0x180121bd6`

---

## Cluster #282: 1 functions (0.03%, cumul 88.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180121dd1` (4739 B)

- End VA: `0x180123054`
- Instructions: 1220
- Top mnemonics: `{'mov': 433, 'cmp': 124, 'add': 62, 'je': 49, 'jmp': 48, 'test': 45, 'xor': 41, 'lea': 37}`
- Direct calls: 26
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5f80d093cf5c1307, 0xdfe961529ef8f8f, 0x722e886f1c64ed70, 0x722e886f1c64ed70, 0x5a9128d1fa9c8115`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180121dd1`

---

## Cluster #283: 1 functions (0.03%, cumul 88.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180123054` (168 B)

- End VA: `0x1801230fc`
- Instructions: 49
- Top mnemonics: `{'mov': 11, 'add': 6, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'je': 3, 'push': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xbe1cb23ecfc39763, 0x5c892f28e0c63db7`
- Callers: 0

### All 1 VAs in cluster:

`0x180123054`

---

## Cluster #284: 1 functions (0.03%, cumul 88.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801231ef` (5019 B)

- End VA: `0x18012458a`
- Instructions: 1222
- Top mnemonics: `{'mov': 375, 'cmp': 125, 'add': 96, 'movzx': 71, 'je': 48, 'jmp': 41, 'test': 38, 'jne': 37}`
- Direct calls: 24
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5f80d093cf5c1307, 0xbd3af056e1df87ef, 0xdd634e98f59ee0fd, 0xdd634e98f59ee0fd, 0x30433fa05be71cce`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1801231ef`

---

## Cluster #285: 1 functions (0.03%, cumul 88.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `or, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18012458a` (244 B)

- End VA: `0x18012467e`
- Instructions: 79
- Top mnemonics: `{'mov': 11, 'xor': 9, 'or': 7, 'cmp': 7, 'push': 4, 'imul': 4, 'lea': 4, 'movzx': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x18012458a`

---

## Cluster #286: 1 functions (0.03%, cumul 88.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180124998` (185 B)

- End VA: `0x180124a51`
- Instructions: 47
- Top mnemonics: `{'mov': 8, 'xor': 7, 'imul': 6, 'movabs': 3, 'shr': 3, 'push': 2, 'cmp': 2, 'add': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8f1ae42aeb7bb2b, 0x1fde60f3db6eec28`
- Callers: 0

### All 1 VAs in cluster:

`0x180124998`

---

## Cluster #287: 1 functions (0.03%, cumul 88.42%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180124fc8` (206 B)

- End VA: `0x180125096`
- Instructions: 61
- Top mnemonics: `{'mov': 11, 'push': 5, 'movabs': 5, 'xor': 5, 'pop': 5, 'imul': 4, 'shr': 3, 'test': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x769eefff1f529d8e, 0x9c720db7f65bf99f, 0x1de9f7a2e5ac5814, 0xc4c0235337b2e58b`
- Callers: 0

### All 1 VAs in cluster:

`0x180124fc8`

---

## Cluster #288: 1 functions (0.03%, cumul 88.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> shl`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180126e8f` (198 B)

- End VA: `0x180126f55`
- Instructions: 58
- Top mnemonics: `{'mov': 7, 'xor': 7, 'je': 6, 'movzx': 5, 'imul': 4, 'shr': 4, 'test': 4, 'cmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x60974d9e9a3bf308, 0x6a89990f22bb972f`
- Callers: 0

### All 1 VAs in cluster:

`0x180126e8f`

---

## Cluster #289: 1 functions (0.03%, cumul 88.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180126f55` (8008 B)

- End VA: `0x180128e9d`
- Instructions: 1554
- Top mnemonics: `{'mov': 657, 'xor': 137, 'nop': 133, 'movabs': 120, 'imul': 90, 'cmp': 77, 'call': 69, 'sub': 34}`
- Direct calls: 8
- Indirect calls: 61
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x24d2253a95cd50d3, 0x6c50603c550fbbcb, 0x12cbb89e0238fa3, 0xcb33ebd5edd0c512`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180126f55`

---

## Cluster #290: 1 functions (0.03%, cumul 88.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18012bfac` (168 B)

- End VA: `0x18012c054`
- Instructions: 46
- Top mnemonics: `{'mov': 15, 'push': 4, 'sub': 4, 'movabs': 4, 'imul': 4, 'xor': 4, 'pop': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x40f3b3cc80128d2f, 0x802dba14d52b5b72, 0xfbad876eb4426167`
- Callers: 3

### All 1 VAs in cluster:

`0x18012bfac`

---

## Cluster #291: 1 functions (0.03%, cumul 88.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> movzx -> test`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18012cf3b` (190 B)

- End VA: `0x18012cff9`
- Instructions: 53
- Top mnemonics: `{'mov': 9, 'xor': 6, 'movabs': 5, 'add': 5, 'imul': 4, 'shr': 3, 'sub': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x718c467e53db75d1, 0x63f450b60861bff6, 0x48524cb22cd11591, 0x616b28d58f7edc6f`
- Callers: 0

### All 1 VAs in cluster:

`0x18012cf3b`

---

## Cluster #292: 1 functions (0.03%, cumul 88.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18012cff9` (566 B)

- End VA: `0x18012d22f`
- Instructions: 144
- Top mnemonics: `{'mov': 35, 'test': 11, 'xor': 11, 'add': 10, 'movabs': 9, 'push': 8, 'imul': 8, 'shr': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7fdf148d1cca435a, 0xc2459f913376fb2a, 0x51cadc02267fc2d9, 0x7ffffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x18012cff9`

---

## Cluster #293: 1 functions (0.03%, cumul 88.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18012ee48` (142 B)

- End VA: `0x18012eed6`
- Instructions: 38
- Top mnemonics: `{'mov': 10, 'push': 4, 'movabs': 4, 'imul': 4, 'xor': 4, 'pop': 4, 'shr': 3, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb403ca0a9eab62d2, 0xc73a9ed7095e60af, 0x24158f31ebf8e3b2`
- Callers: 0

### All 1 VAs in cluster:

`0x18012ee48`

---

## Cluster #294: 1 functions (0.03%, cumul 88.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> test`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18012f098` (171 B)

- End VA: `0x18012f143`
- Instructions: 47
- Top mnemonics: `{'mov': 7, 'xor': 6, 'movabs': 5, 'imul': 4, 'cmp': 4, 'push': 3, 'shr': 3, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x106089b8ff621b57, 0x33276daf63555d92, 0x451140f8f2645edb, 0xd43f7532edc6088e`
- Callers: 1

### All 1 VAs in cluster:

`0x18012f098`

---

## Cluster #295: 1 functions (0.03%, cumul 88.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180131480` (233 B)

- End VA: `0x180131569`
- Instructions: 67
- Top mnemonics: `{'mov': 22, 'xor': 7, 'nop': 5, 'movabs': 4, 'imul': 4, 'lea': 3, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa6778381ce75b322, 0x73a03cbb6f74bc48, 0xed4fe42fc7994ba5`
- Callers: 0

### All 1 VAs in cluster:

`0x180131480`

---

## Cluster #296: 1 functions (0.03%, cumul 88.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180131862` (202 B)

- End VA: `0x18013192c`
- Instructions: 57
- Top mnemonics: `{'mov': 14, 'xor': 6, 'pop': 6, 'imul': 5, 'sub': 4, 'movabs': 4, 'shr': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5afdf2495ac0df7b, 0x5eae06e0fc92c75d, 0x728e4cd1b7fed2ab`
- Callers: 0

### All 1 VAs in cluster:

`0x180131862`

---

## Cluster #297: 1 functions (0.03%, cumul 88.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18013206c` (9645 B)

- End VA: `0x180134619`
- Instructions: 1811
- Top mnemonics: `{'mov': 721, 'movabs': 149, 'lea': 139, 'xor': 124, 'call': 117, 'sub': 103, 'imul': 97, 'test': 81}`
- Direct calls: 17
- Indirect calls: 100
- IAT refs: []
- Hot constants: `0x184833fc96d7292a, 0x94d049bb133111eb, 0x9c44f47b22d6aa96, 0x86e1bea1cf55c1d9, 0x50190d3303a201a2`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18013206c`

---

## Cluster #298: 1 functions (0.03%, cumul 88.80%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180135891` (6085 B)

- End VA: `0x180137056`
- Instructions: 1194
- Top mnemonics: `{'mov': 462, 'lea': 101, 'movabs': 94, 'call': 78, 'sub': 72, 'xor': 67, 'test': 66, 'imul': 61}`
- Direct calls: 7
- Indirect calls: 71
- IAT refs: []
- Hot constants: `0xd4b41a0f12181f74, 0x3dc9caeb25c1eef3, 0x94d049bb133111eb, 0x9cde7529df0c1e98, 0xf118d67deb1d7fe8`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180135891`

---

## Cluster #299: 1 functions (0.03%, cumul 88.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180137c3f` (5542 B)

- End VA: `0x1801391e5`
- Instructions: 1128
- Top mnemonics: `{'mov': 466, 'lea': 94, 'call': 73, 'movabs': 67, 'xor': 64, 'sub': 63, 'test': 63, 'imul': 51}`
- Direct calls: 13
- Indirect calls: 60
- IAT refs: []
- Hot constants: `0x4564703c78883fe1, 0x94d049bb133111eb, 0x896ab3f3d1fced89, 0xe3fb68e79eed9171, 0x789a3df09e0a3582`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180137c3f`

---

## Cluster #300: 1 functions (0.03%, cumul 88.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x18014a22c` (1397 B)

- End VA: `0x18014a7a1`
- Instructions: 351
- Top mnemonics: `{'mov': 133, 'xor': 28, 'cmp': 25, 'movabs': 24, 'imul': 18, 'jmp': 13, 'je': 12, 'add': 9}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb7baae7c7b3e17f5, 0x47c485aef2aa7fa0, 0x463b038ed835bcc5, 0x99a57e221c7dffbb`
- Callers: 0

### All 1 VAs in cluster:

`0x18014a22c`

---

## Cluster #301: 1 functions (0.03%, cumul 88.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int`

### Representative function: `0x18014a7a2` (188 B)

- End VA: `0x18014a85e`
- Instructions: 53
- Top mnemonics: `{'mov': 15, 'xor': 5, 'imul': 4, 'cmp': 4, 'movabs': 3, 'shr': 3, 'add': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x68cfde09e6e25e4, 0x71a7229cd59d2173`
- Callers: 0

### All 1 VAs in cluster:

`0x18014a7a2`

---

## Cluster #302: 1 functions (0.03%, cumul 88.94%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> cmp -> jae`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18014b898` (205 B)

- End VA: `0x18014b965`
- Instructions: 47
- Top mnemonics: `{'mov': 8, 'xor': 6, 'movabs': 5, 'imul': 4, 'cmp': 3, 'shr': 3, 'movdqa': 2, 'packuswb': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x47a4834af91db593, 0xb8625d9231c4d6ed, 0xa4b437e574a23610, 0x4db2bd129c38f338`
- Callers: 1

### All 1 VAs in cluster:

`0x18014b898`

---

## Cluster #303: 1 functions (0.03%, cumul 88.98%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> not -> shr`
- **Top mnemonics**: `call, not, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18014d700` (20 B)

- End VA: `0x18014d714`
- Instructions: 6
- Top mnemonics: `{'sub': 1, 'call': 1, 'not': 1, 'shr': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18014d700`

---

## Cluster #304: 1 functions (0.03%, cumul 89.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18014ee36` (209 B)

- End VA: `0x18014ef07`
- Instructions: 59
- Top mnemonics: `{'mov': 15, 'xor': 10, 'call': 8, 'test': 6, 'je': 5, 'lea': 4, 'push': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18014ee36`

---

## Cluster #305: 1 functions (0.03%, cumul 89.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18016d53e` (347 B)

- End VA: `0x18016d699`
- Instructions: 85
- Top mnemonics: `{'mov': 15, 'movabs': 10, 'xor': 8, 'imul': 7, 'push': 4, 'shr': 4, 'cmp': 4, 'pop': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x37bdcbc563243fa2, 0x9eba99dafff60f25, 0x6546c42474eb93a4, 0x320d2bc52a28e100`
- Callers: 0

### All 1 VAs in cluster:

`0x18016d53e`

---

## Cluster #306: 1 functions (0.03%, cumul 89.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> shl`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18016d69a` (172 B)

- End VA: `0x18016d746`
- Instructions: 47
- Top mnemonics: `{'mov': 15, 'imul': 4, 'xor': 4, 'movabs': 3, 'shr': 3, 'cmp': 3, 'je': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2a5f9609f94d59cd, 0xa17203e9a78787a4`
- Callers: 0

### All 1 VAs in cluster:

`0x18016d69a`

---

## Cluster #307: 1 functions (0.03%, cumul 89.12%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801715da` (578 B)

- End VA: `0x18017181c`
- Instructions: 154
- Top mnemonics: `{'mov': 57, 'xor': 16, 'nop': 14, 'imul': 13, 'cmp': 9, 'movabs': 8, 'add': 5, 'je': 4}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x92fc5c1119fbd717, 0x1324a702ba090328, 0x583243b5ca6d048, 0xc2cadfc1b5353e63`
- Callers: 0

### All 1 VAs in cluster:

`0x1801715da`

---

## Cluster #308: 1 functions (0.03%, cumul 89.15%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180172172` (188 B)

- End VA: `0x18017222e`
- Instructions: 45
- Top mnemonics: `{'mov': 16, 'movabs': 5, 'imul': 5, 'xor': 4, 'sub': 3, 'shr': 3, 'call': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd42cffb571393a6d, 0xf63d1c0213443816, 0x2f35676a595bf8a2, 0x7b7e1c131c1c7762`
- Callers: 0

### All 1 VAs in cluster:

`0x180172172`

---

## Cluster #309: 1 functions (0.03%, cumul 89.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180172344` (219 B)

- End VA: `0x18017241f`
- Instructions: 57
- Top mnemonics: `{'mov': 13, 'imul': 6, 'xor': 6, 'movabs': 5, 'je': 5, 'pop': 4, 'shr': 3, 'test': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7ba2a4315b97f74, 0x3aad39b979f1fab4, 0x99a34164f67a8cf, 0xfc560d036d6a7bcf`
- Callers: 0

### All 1 VAs in cluster:

`0x180172344`

---

## Cluster #310: 1 functions (0.03%, cumul 89.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1801726f6` (764 B)

- End VA: `0x1801729f2`
- Instructions: 202
- Top mnemonics: `{'mov': 68, 'xor': 15, 'test': 14, 'cmp': 12, 'jne': 11, 'imul': 10, 'je': 10, 'jmp': 10}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe0de6c6cf782a325, 0x6dbdd1a1e11adb1c, 0x465104ca6437ade2, 0x4fde319861d701d1`
- Callers: 0

### All 1 VAs in cluster:

`0x1801726f6`

---

## Cluster #311: 1 functions (0.03%, cumul 89.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180173d5b` (366 B)

- End VA: `0x180173ec9`
- Instructions: 101
- Top mnemonics: `{'mov': 23, 'xor': 10, 'push': 8, 'pop': 8, 'movabs': 7, 'test': 7, 'je': 7, 'imul': 6}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xca1f5d62df52cace, 0x8608be0663b8f168, 0xebc188fd048ecffe, 0x811845747ca1db6c`
- Callers: 0

### All 1 VAs in cluster:

`0x180173d5b`

---

## Cluster #312: 1 functions (0.03%, cumul 89.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180174c95` (257 B)

- End VA: `0x180174d96`
- Instructions: 63
- Top mnemonics: `{'mov': 20, 'je': 5, 'xor': 5, 'movabs': 4, 'imul': 4, 'test': 4, 'cmp': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6924c3ac30614f63, 0xf442c33dce3352d6, 0x962b7d7f94da391`
- Callers: 0

### All 1 VAs in cluster:

`0x180174c95`

---

## Cluster #313: 1 functions (0.03%, cumul 89.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180177245` (251 B)

- End VA: `0x180177340`
- Instructions: 71
- Top mnemonics: `{'mov': 12, 'xor': 8, 'je': 7, 'cmp': 7, 'add': 7, 'imul': 4, 'push': 3, 'movabs': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x936175079d4b6529, 0xf0b3c6d855fae707`
- Callers: 0

### All 1 VAs in cluster:

`0x180177245`

---

## Cluster #314: 1 functions (0.03%, cumul 89.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180177ec2` (336 B)

- End VA: `0x180178012`
- Instructions: 89
- Top mnemonics: `{'mov': 20, 'movabs': 9, 'push': 8, 'imul': 8, 'pop': 8, 'xor': 7, 'sub': 4, 'call': 4}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- String refs (2):
  - `0x180177fc5` -> `0x18030467c`: `W:.pak`
  - `0x180177fe5` -> `0x180304756`: `W:.sig`
- Hot constants: `0x94d049bb133111eb, 0x25110e40e80c42f1, 0x1e6b6c6af9e27051, 0x91781c976814ee8b, 0xf71693a2d042dcda`
- Callers: 0

### All 1 VAs in cluster:

`0x180177ec2`

---

## Cluster #315: 1 functions (0.03%, cumul 89.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, movapd`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18017c012` (1867 B)

- End VA: `0x18017c75d`
- Instructions: 382
- Top mnemonics: `{'mov': 111, 'movapd': 24, 'add': 23, 'imul': 19, 'xor': 19, 'cmp': 13, 'movabs': 12, 'movaps': 10}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xbf3f6b882099739b, 0x16cc5ec6fd7748e3, 0x57568ca8b52375e3, 0x4d64f271f5fb6392`
- Callers: 0

### All 1 VAs in cluster:

`0x18017c012`

---

## Cluster #316: 1 functions (0.03%, cumul 89.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x18017cb02` (16819 B)

- End VA: `0x180180cb5`
- Instructions: 3307
- Top mnemonics: `{'mov': 1367, 'xor': 226, 'add': 199, 'cmp': 175, 'imul': 155, 'movabs': 138, 'lea': 111, 'sub': 76}`
- Direct calls: 17
- Indirect calls: 44
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8b12fc01cc7000ac, 0x505735e15e1caa6c, 0xad5390e6d20f9a5, 0x8c7097e877066385`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18017cb02`

---

## Cluster #317: 1 functions (0.03%, cumul 89.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180181a57` (123 B)

- End VA: `0x180181ad2`
- Instructions: 47
- Top mnemonics: `{'mov': 17, 'push': 5, 'cmp': 5, 'pop': 5, 'add': 3, 'sub': 2, 'je': 2, 'jge': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180181a57`

---

## Cluster #318: 1 functions (0.03%, cumul 89.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801823eb` (205 B)

- End VA: `0x1801824b8`
- Instructions: 70
- Top mnemonics: `{'mov': 24, 'add': 11, 'pop': 10, 'sub': 6, 'push': 5, 'cmp': 3, 'jmp': 3, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1801823eb`

---

## Cluster #319: 1 functions (0.03%, cumul 89.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801827ea` (769 B)

- End VA: `0x180182aeb`
- Instructions: 190
- Top mnemonics: `{'mov': 85, 'cmp': 12, 'sub': 9, 'je': 9, 'push': 8, 'call': 8, 'pop': 8, 'lea': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2ebb8028dfe1e1ac, 0xd3649f665592b8d, 0x1fffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x1801827ea`

---

## Cluster #320: 1 functions (0.03%, cumul 89.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180182aeb` (198 B)

- End VA: `0x180182bb1`
- Instructions: 65
- Top mnemonics: `{'mov': 23, 'push': 6, 'cmp': 6, 'pop': 6, 'sub': 5, 'add': 4, 'lea': 3, 'jmp': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180182aeb`

---

## Cluster #321: 1 functions (0.03%, cumul 89.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180182bb1` (738 B)

- End VA: `0x180182e93`
- Instructions: 189
- Top mnemonics: `{'mov': 69, 'imul': 13, 'add': 12, 'xor': 11, 'cmp': 10, 'push': 8, 'pop': 8, 'sub': 6}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x751886ec54bdd4dc, 0x67646dfb0f48a7b9, 0x9dd8177e814a88f6, 0x3f39f8421f8b09be`
- Callers: 0

### All 1 VAs in cluster:

`0x180182bb1`

---

## Cluster #322: 1 functions (0.03%, cumul 89.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801851e8` (331 B)

- End VA: `0x180185333`
- Instructions: 100
- Top mnemonics: `{'mov': 44, 'call': 12, 'push': 8, 'pop': 8, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3}`
- Direct calls: 9
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xf8127d5bd9a90814, 0x94d049bb133111eb, 0x2d92d6b6afb2f8ec, 0x2d92d6b6afb2f8ec`
- Callers: 0

### All 1 VAs in cluster:

`0x1801851e8`

---

## Cluster #323: 1 functions (0.03%, cumul 89.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180185333` (667 B)

- End VA: `0x1801855ce`
- Instructions: 154
- Top mnemonics: `{'mov': 41, 'lea': 22, 'movabs': 13, 'add': 10, 'push': 8, 'imul': 8, 'xor': 8, 'pop': 8}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc1531f842baa3c3e, 0x21e222e2abdb5de3, 0xa530b6bbf48d1268, 0x50485fedfbaf8051`
- Callers: 0

### All 1 VAs in cluster:

`0x180185333`

---

## Cluster #324: 1 functions (0.03%, cumul 89.70%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `movss, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801855ce` (283 B)

- End VA: `0x1801856e9`
- Instructions: 64
- Top mnemonics: `{'movss': 7, 'mov': 6, 'mulss': 4, 'movaps': 4, 'shr': 3, 'xor': 3, 'lea': 3, 'imul': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1801855ce`

---

## Cluster #325: 1 functions (0.03%, cumul 89.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18018d10a` (127 B)

- End VA: `0x18018d189`
- Instructions: 45
- Top mnemonics: `{'mov': 17, 'call': 5, 'push': 4, 'pop': 4, 'test': 3, 'je': 3, 'movsxd': 3, 'add': 2}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18018d10a`

---

## Cluster #326: 1 functions (0.03%, cumul 89.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> test`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18018d189` (73 B)

- End VA: `0x18018d1d2`
- Instructions: 28
- Top mnemonics: `{'mov': 8, 'pop': 4, 'test': 3, 'je': 3, 'push': 2, 'add': 2, 'sub': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18018d189`

---

## Cluster #327: 1 functions (0.03%, cumul 89.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180190292` (185 B)

- End VA: `0x18019034b`
- Instructions: 46
- Top mnemonics: `{'mov': 13, 'shr': 5, 'xor': 5, 'movabs': 4, 'imul': 4, 'push': 3, 'pop': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x529ed204f6f1eccd, 0x773dff86d7bea3a4, 0x9f8c1f681cebad27`
- Callers: 0

### All 1 VAs in cluster:

`0x180190292`

---

## Cluster #328: 1 functions (0.03%, cumul 89.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801915f1` (262 B)

- End VA: `0x1801916f7`
- Instructions: 75
- Top mnemonics: `{'mov': 16, 'push': 7, 'xor': 7, 'pop': 7, 'imul': 6, 'cmp': 5, 'je': 5, 'test': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1801915f1`

---

## Cluster #329: 1 functions (0.03%, cumul 89.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> nop`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180192dc0` (29 B)

- End VA: `0x180192ddd`
- Instructions: 14
- Top mnemonics: `{'mov': 5, 'push': 2, 'nop': 2, 'add': 1, 'pop': 1, 'ret': 1, 'xor': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180192dc0`

---

## Cluster #330: 1 functions (0.03%, cumul 89.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> cmp`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18019335c` (182 B)

- End VA: `0x180193412`
- Instructions: 57
- Top mnemonics: `{'mov': 13, 'xor': 6, 'cmp': 5, 'imul': 4, 'jne': 4, 'push': 3, 'movabs': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x337ac8771c51e230, 0xd58d9dd4b7a9c42f`
- Callers: 0

### All 1 VAs in cluster:

`0x18019335c`

---

## Cluster #331: 1 functions (0.03%, cumul 89.94%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180196f2b` (356 B)

- End VA: `0x18019708f`
- Instructions: 99
- Top mnemonics: `{'mov': 22, 'test': 10, 'xor': 9, 'push': 8, 'imul': 8, 'je': 8, 'pop': 8, 'movabs': 6}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe624f927c84af245, 0xd9df8171d8125483, 0x29df93bf9c847305, 0xaf57d47d5a0fc205`
- Callers: 0

### All 1 VAs in cluster:

`0x180196f2b`

---

## Cluster #332: 1 functions (0.03%, cumul 89.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801a12e7` (643 B)

- End VA: `0x1801a156a`
- Instructions: 163
- Top mnemonics: `{'mov': 42, 'pop': 16, 'xor': 14, 'add': 11, 'movabs': 10, 'imul': 10, 'cmp': 10, 'push': 8}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x901ca13c948bbf12, 0xf83b8a503bf7e1c2, 0x7ffffffffff, 0x87b55a71e91538c8`
- Callers: 2

### All 1 VAs in cluster:

`0x1801a12e7`

---

## Cluster #333: 1 functions (0.03%, cumul 90.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801a2674` (1080 B)

- End VA: `0x1801a2aac`
- Instructions: 242
- Top mnemonics: `{'mov': 95, 'imul': 28, 'sub': 23, 'movabs': 22, 'xor': 21, 'call': 14, 'push': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0xee6310122808d3d5, 0x94d049bb133111eb, 0x64c19d38cffd1875, 0xea7f9dba1b587db, 0xed71a9464775f848`
- Callers: 0

### All 1 VAs in cluster:

`0x1801a2674`

---

## Cluster #334: 1 functions (0.03%, cumul 90.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801aa244` (270 B)

- End VA: `0x1801aa352`
- Instructions: 66
- Top mnemonics: `{'mov': 16, 'movabs': 9, 'xor': 9, 'imul': 6, 'push': 4, 'pop': 4, 'shr': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1e53a72c6c99195d, 0xe1987b9b1d2b697b, 0x89787b6389361f29, 0x8afd547aceee6a8`
- Callers: 0

### All 1 VAs in cluster:

`0x1801aa244`

---

## Cluster #335: 1 functions (0.03%, cumul 90.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801aada5` (258 B)

- End VA: `0x1801aaea7`
- Instructions: 49
- Top mnemonics: `{'movabs': 11, 'imul': 10, 'xor': 10, 'mov': 6, 'shr': 3, 'cmp': 2, 'push': 1, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x390985cd6ce9dd11, 0x6356d8fc3a4b3b5, 0x87becdd562915484, 0x16ab62af52a2d1b4`
- Callers: 1

### All 1 VAs in cluster:

`0x1801aada5`

---

## Cluster #336: 1 functions (0.03%, cumul 90.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `cmp, imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801ac678` (724 B)

- End VA: `0x1801ac94c`
- Instructions: 157
- Top mnemonics: `{'xor': 20, 'cmp': 20, 'imul': 15, 'mov': 14, 'movabs': 13, 'add': 9, 'jmp': 8, 'je': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x27b1f7b422ff261f, 0x2df16020715889d1, 0x101010100000, 0x202020200000`
- Callers: 0

### All 1 VAs in cluster:

`0x1801ac678`

---

## Cluster #337: 1 functions (0.03%, cumul 90.15%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801ac94c` (176 B)

- End VA: `0x1801ac9fc`
- Instructions: 44
- Top mnemonics: `{'mov': 17, 'xor': 5, 'movabs': 4, 'imul': 4, 'shr': 3, 'sub': 2, 'nop': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xbf61136d32ee2dd4, 0x4f0568d7a5b1849b, 0x9815c0272f533207`
- Callers: 0

### All 1 VAs in cluster:

`0x1801ac94c`

---

## Cluster #338: 1 functions (0.03%, cumul 90.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801ada63` (368 B)

- End VA: `0x1801adbd3`
- Instructions: 101
- Top mnemonics: `{'mov': 20, 'xor': 14, 'cmp': 12, 'imul': 10, 'je': 8, 'jne': 6, 'jmp': 6, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1801ada63`

---

## Cluster #339: 1 functions (0.03%, cumul 90.22%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801b0637` (53 B)

- End VA: `0x1801b066c`
- Instructions: 16
- Top mnemonics: `{'mov': 6, 'call': 2, 'push': 1, 'sub': 1, 'test': 1, 'je': 1, 'xor': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1801b0637`

---

## Cluster #340: 1 functions (0.03%, cumul 90.26%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801b0afa` (113 B)

- End VA: `0x1801b0b6b`
- Instructions: 26
- Top mnemonics: `{'mov': 11, 'movups': 4, 'call': 2, 'push': 1, 'sub': 1, 'test': 1, 'je': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1801b0afa`

---

## Cluster #341: 1 functions (0.03%, cumul 90.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801b1d24` (1779 B)

- End VA: `0x1801b2417`
- Instructions: 431
- Top mnemonics: `{'mov': 102, 'xor': 57, 'cmp': 35, 'imul': 32, 'or': 20, 'movabs': 19, 'lea': 18, 'je': 18}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc896c57586bef9a1, 0xbef26428c2acf59a, 0xe8881afe70fb089e, 0x76b363ebfb25522e`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b1d24`

---

## Cluster #342: 1 functions (0.03%, cumul 90.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x1801b25f9` (299 B)

- End VA: `0x1801b2724`
- Instructions: 88
- Top mnemonics: `{'mov': 17, 'xor': 9, 'push': 8, 'pop': 8, 'imul': 7, 'shr': 5, 'movabs': 4, 'movzx': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa501ec0766605fc0, 0xabb98ee661c7f46f, 0x7c4cdf415773b5e2`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b25f9`

---

## Cluster #343: 1 functions (0.03%, cumul 90.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1801b2724` (611 B)

- End VA: `0x1801b2987`
- Instructions: 153
- Top mnemonics: `{'mov': 21, 'xor': 17, 'imul': 16, 'jmp': 16, 'movabs': 10, 'movzx': 9, 'add': 8, 'cmp': 6}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa2b46853c5ba9239, 0xee1e37eb6cacac5, 0x6b73023fcaacfa1f, 0xa2b46853c5ba9239`
- Callers: 1

### All 1 VAs in cluster:

`0x1801b2724`

---

## Cluster #344: 1 functions (0.03%, cumul 90.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, jmp`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x1801b2987` (1886 B)

- End VA: `0x1801b30e5`
- Instructions: 422
- Top mnemonics: `{'mov': 77, 'jmp': 68, 'imul': 48, 'xor': 48, 'movabs': 38, 'and': 36, 'shl': 18, 'or': 17}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1245b60f90d992f, 0xd24b74776951f791, 0x809765a1535f7cc9, 0x2cf00b77a21faee1`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b2987`

---

## Cluster #345: 1 functions (0.03%, cumul 90.43%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> test -> je`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801b321d` (128 B)

- End VA: `0x1801b329d`
- Instructions: 33
- Top mnemonics: `{'mov': 8, 'xor': 5, 'movabs': 3, 'imul': 3, 'shr': 3, 'push': 1, 'sub': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3d890f8f6b52632, 0x913c2dafe0ce8bb`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b321d`

---

## Cluster #346: 1 functions (0.03%, cumul 90.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801b3e1d` (280 B)

- End VA: `0x1801b3f35`
- Instructions: 87
- Top mnemonics: `{'mov': 30, 'push': 8, 'pop': 8, 'call': 7, 'je': 4, 'lea': 4, 'movabs': 3, 'imul': 3}`
- Direct calls: 4
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe2c9a66a341c58a7, 0x9d3b774bc5e969ac`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b3e1d`

---

## Cluster #347: 1 functions (0.03%, cumul 90.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801b4a04` (356 B)

- End VA: `0x1801b4b68`
- Instructions: 110
- Top mnemonics: `{'mov': 36, 'pop': 16, 'add': 12, 'push': 8, 'call': 8, 'sub': 6, 'jmp': 4, 'movabs': 3}`
- Direct calls: 7
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7d28ec9c2087b452, 0x38d3fd436383f74e`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b4a04`

---

## Cluster #348: 1 functions (0.03%, cumul 90.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801b4f56` (985 B)

- End VA: `0x1801b532f`
- Instructions: 246
- Top mnemonics: `{'mov': 124, 'call': 17, 'cmp': 12, 'sub': 11, 'push': 8, 'je': 8, 'add': 8, 'lea': 8}`
- Direct calls: 15
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x83de463f0585fdb, 0x346dc2b1d4ac10ac, 0xaa1a073e0b003e27, 0x33fa34c120994789`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b4f56`

---

## Cluster #349: 1 functions (0.03%, cumul 90.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801b532f` (369 B)

- End VA: `0x1801b54a0`
- Instructions: 102
- Top mnemonics: `{'mov': 37, 'push': 8, 'pop': 8, 'sub': 5, 'cmp': 5, 'lea': 5, 'call': 4, 'add': 4}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf461b71cfd1e637a, 0xf244a68a3ebcee4c`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b532f`

---

## Cluster #350: 1 functions (0.03%, cumul 90.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801b62d0` (907 B)

- End VA: `0x1801b665b`
- Instructions: 212
- Top mnemonics: `{'mov': 105, 'cmp': 12, 'sub': 11, 'je': 9, 'push': 8, 'call': 8, 'pop': 8, 'movabs': 7}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x3eff4780b67bb52d`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b62d0`

---

## Cluster #351: 1 functions (0.03%, cumul 90.64%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801b8fd6` (351 B)

- End VA: `0x1801b9135`
- Instructions: 99
- Top mnemonics: `{'mov': 33, 'xor': 10, 'push': 8, 'pop': 8, 'imul': 7, 'movabs': 6, 'test': 6, 'je': 5}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd22075829d1653ed, 0x69fdd85101e8e861, 0x65ba393f35771fe4, 0xf67ba6585fe83a37`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b8fd6`

---

## Cluster #352: 1 functions (0.03%, cumul 90.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801b989d` (367 B)

- End VA: `0x1801b9a0c`
- Instructions: 115
- Top mnemonics: `{'mov': 39, 'add': 10, 'imul': 8, 'cmp': 8, 'movsxd': 6, 'sub': 6, 'xor': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1801b989d`

---

## Cluster #353: 1 functions (0.03%, cumul 90.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1801c0fcb` (809 B)

- End VA: `0x1801c12f4`
- Instructions: 186
- Top mnemonics: `{'mov': 72, 'movabs': 21, 'nop': 15, 'xor': 15, 'imul': 14, 'call': 8, 'sub': 7, 'shr': 5}`
- Direct calls: 2
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf574d0a1c03645fc, 0x89b531ac996b6278, 0x92d387107a41d15c, 0xd6fb551f1fccabe9`
- Callers: 0

### All 1 VAs in cluster:

`0x1801c0fcb`

---

## Cluster #354: 1 functions (0.03%, cumul 90.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801c7928` (276 B)

- End VA: `0x1801c7a3c`
- Instructions: 63
- Top mnemonics: `{'mov': 13, 'movabs': 9, 'imul': 7, 'xor': 7, 'cmp': 4, 'push': 3, 'shr': 3, 'jne': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3c35ef47e5a55e20, 0x445f444c56af16c8, 0xbbb777bbdaa12560, 0xc2db06ec08608021`
- Callers: 0

### All 1 VAs in cluster:

`0x1801c7928`

---

## Cluster #355: 1 functions (0.03%, cumul 90.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1801c7a3c` (277 B)

- End VA: `0x1801c7b51`
- Instructions: 68
- Top mnemonics: `{'mov': 18, 'movabs': 9, 'imul': 6, 'xor': 6, 'shr': 5, 'call': 4, 'push': 3, 'and': 3}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe84b75e160fc86c1, 0x3fe076feee061879, 0x75ad03b7b103e647, 0x43d5afa8659941c0`
- Callers: 0

### All 1 VAs in cluster:

`0x1801c7a3c`

---

## Cluster #356: 1 functions (0.03%, cumul 90.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1801ce236` (4528 B)

- End VA: `0x1801cf3e6`
- Instructions: 938
- Top mnemonics: `{'mov': 274, 'xor': 169, 'imul': 119, 'movabs': 118, 'call': 38, 'sub': 31, 'lea': 28, 'je': 24}`
- Direct calls: 17
- Indirect calls: 21
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc2fdbcd9d03ca810, 0x2c8c7c8b57837a15, 0x1344ea699d2fd8a, 0xa5883e3590d578cc`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1801ce236`

---

## Cluster #357: 1 functions (0.03%, cumul 90.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> shl`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801f2deb` (135 B)

- End VA: `0x1801f2e72`
- Instructions: 32
- Top mnemonics: `{'mov': 7, 'movabs': 4, 'imul': 4, 'shr': 4, 'xor': 4, 'shl': 2, 'or': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x12d60208e8863bd8, 0x7eb7ae97cb07eeed, 0xf42dd73199ecbea0`
- Callers: 0

### All 1 VAs in cluster:

`0x1801f2deb`

---

## Cluster #358: 1 functions (0.03%, cumul 90.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `lea, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801f4122` (113 B)

- End VA: `0x1801f4193`
- Instructions: 33
- Top mnemonics: `{'push': 8, 'pop': 8, 'lea': 3, 'mov': 2, 'movaps': 2, 'movabs': 2, 'xor': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xeb1951c7a576546c, 0xc44d0ecf19b6901a`
- Callers: 0

### All 1 VAs in cluster:

`0x1801f4122`

---

## Cluster #359: 1 functions (0.03%, cumul 90.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1801f4678` (167 B)

- End VA: `0x1801f471f`
- Instructions: 48
- Top mnemonics: `{'mov': 12, 'pop': 6, 'xor': 6, 'imul': 5, 'movabs': 4, 'shr': 4, 'push': 3, 'shl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x636ca0cdc1f916ed, 0xd06bd27db4bdc7b3, 0xd87193393583fbb0`
- Callers: 1

### All 1 VAs in cluster:

`0x1801f4678`

---

## Cluster #360: 1 functions (0.03%, cumul 90.95%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `inc, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801f7346` (65 B)

- End VA: `0x1801f7387`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'xor': 2, 'inc': 2, 'cmp': 2, 'jne': 2, 'push': 1, 'sub': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1801f7346`

---

## Cluster #361: 1 functions (0.03%, cumul 90.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1801f7532` (282 B)

- End VA: `0x1801f764c`
- Instructions: 66
- Top mnemonics: `{'mov': 9, 'movabs': 9, 'xor': 9, 'imul': 8, 'pop': 6, 'sub': 4, 'shr': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4a81b62ceffe22a7, 0xc2df9217feaa42ad, 0x8da669db7f97f2fb, 0x24280dd9f0915958`
- Callers: 0

### All 1 VAs in cluster:

`0x1801f7532`

---

## Cluster #362: 1 functions (0.03%, cumul 91.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1801f8f8b` (2824 B)

- End VA: `0x1801f9a93`
- Instructions: 685
- Top mnemonics: `{'mov': 338, 'xor': 74, 'sub': 66, 'shr': 63, 'and': 48, 'imul': 23, 'movzx': 16, 'shl': 12}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x2c40a0ee01e176af, 0x94d049bb133111eb, 0xed6c82c0b4ac2f06, 0x60ea187314cb40b5, 0xe272c379d12bb6e7`
- Callers: 0

### All 1 VAs in cluster:

`0x1801f8f8b`

---

## Cluster #363: 1 functions (0.03%, cumul 91.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1801f9a93` (2954 B)

- End VA: `0x1801fa61d`
- Instructions: 702
- Top mnemonics: `{'mov': 339, 'xor': 76, 'sub': 67, 'shr': 63, 'and': 48, 'imul': 24, 'movzx': 16, 'movabs': 14}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x767e9fbbb3a2d3fe, 0x3034c5e3e75ed7ef, 0x55327eefeac6beab, 0xe7049ef21e5004e5`
- Callers: 0

### All 1 VAs in cluster:

`0x1801f9a93`

---

## Cluster #364: 1 functions (0.03%, cumul 91.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180206253` (244 B)

- End VA: `0x180206347`
- Instructions: 67
- Top mnemonics: `{'mov': 18, 'movups': 9, 'push': 5, 'pop': 5, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7fb6f689c04af19e, 0x6cac30f80b227210`
- Callers: 0

### All 1 VAs in cluster:

`0x180206253`

---

## Cluster #365: 1 functions (0.03%, cumul 91.12%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> shl -> or`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18020789a` (135 B)

- End VA: `0x180207921`
- Instructions: 32
- Top mnemonics: `{'mov': 11, 'imul': 5, 'xor': 5, 'shr': 3, 'sub': 2, 'movabs': 2, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x80e013f25a3713a3`
- Callers: 1

### All 1 VAs in cluster:

`0x18020789a`

---

## Cluster #366: 1 functions (0.03%, cumul 91.15%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18020b6b4` (190 B)

- End VA: `0x18020b772`
- Instructions: 55
- Top mnemonics: `{'mov': 9, 'xor': 6, 'add': 5, 'imul': 4, 'movabs': 3, 'shr': 3, 'test': 3, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x476b65a70bdaeec8, 0x4ec9e59f2c685050`
- Callers: 0

### All 1 VAs in cluster:

`0x18020b6b4`

---

## Cluster #367: 1 functions (0.03%, cumul 91.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18020b772` (5527 B)

- End VA: `0x18020cd09`
- Instructions: 1115
- Top mnemonics: `{'mov': 458, 'nop': 128, 'xor': 83, 'movabs': 82, 'imul': 58, 'call': 49, 'cmp': 43, 'je': 32}`
- Direct calls: 10
- Indirect calls: 39
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xab400562a119f953, 0xce1f2c6471c9c87, 0x935a34129bb8bb16, 0x1e89b4f96f529962`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18020b772`

---

## Cluster #368: 1 functions (0.03%, cumul 91.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> cmp -> je`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18021371f` (229 B)

- End VA: `0x180213804`
- Instructions: 53
- Top mnemonics: `{'mov': 13, 'cmp': 4, 'je': 4, 'xor': 3, 'add': 3, 'test': 3, 'push': 2, 'movdqa': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x920a6d071b0a14ae, 0xf535b89391203d0e`
- Callers: 0

### All 1 VAs in cluster:

`0x18021371f`

---

## Cluster #369: 1 functions (0.03%, cumul 91.26%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18021a2c8` (383 B)

- End VA: `0x18021a447`
- Instructions: 93
- Top mnemonics: `{'mov': 26, 'sub': 11, 'lea': 10, 'call': 10, 'movabs': 8, 'imul': 6, 'xor': 6, 'push': 4}`
- Direct calls: 0
- Indirect calls: 10
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf0a2d775aec7f46f, 0x340fa4bab00ce5b, 0xa8a3ff843be2b2b7, 0x9b68a1a467daa13f`
- Callers: 0

### All 1 VAs in cluster:

`0x18021a2c8`

---

## Cluster #370: 1 functions (0.03%, cumul 91.29%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18021b028` (38 B)

- End VA: `0x18021b04e`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'sub': 1, 'movabs': 1, 'call': 1, 'movzx': 1, 'and': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xc4891508e3776d96`
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18021b028`

---

## Cluster #371: 1 functions (0.03%, cumul 91.33%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18021bd3e` (383 B)

- End VA: `0x18021bebd`
- Instructions: 96
- Top mnemonics: `{'mov': 30, 'movabs': 9, 'je': 8, 'call': 8, 'imul': 7, 'test': 7, 'xor': 7, 'push': 6}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd71bc56c77941455, 0xa90abc0c9b1d139f, 0xc26d51d069419ce7, 0xda82bd59fc45ed16`
- Callers: 0

### All 1 VAs in cluster:

`0x18021bd3e`

---

## Cluster #372: 1 functions (0.03%, cumul 91.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180222a56` (191 B)

- End VA: `0x180222b15`
- Instructions: 54
- Top mnemonics: `{'mov': 15, 'push': 5, 'cmp': 5, 'pop': 5, 'add': 4, 'xor': 3, 'je': 3, 'movabs': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xbb9714381cf24942, 0x78bb7aeabba68be2`
- Callers: 0

### All 1 VAs in cluster:

`0x180222a56`

---

## Cluster #373: 1 functions (0.03%, cumul 91.40%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> xor`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022b500` (78 B)

- End VA: `0x18022b54e`
- Instructions: 19
- Top mnemonics: `{'mov': 6, 'sub': 2, 'lea': 2, 'cmp': 2, 'xor': 1, 'cmovb': 1, 'jae': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x18022b500`

---

## Cluster #374: 1 functions (0.03%, cumul 91.43%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `add, and`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18022b550` (99 B)

- End VA: `0x18022b5b3`
- Instructions: 31
- Top mnemonics: `{'mov': 9, 'add': 4, 'and': 3, 'movsxd': 3, 'test': 2, 'je': 2, 'push': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18022b550`

---

## Cluster #375: 1 functions (0.03%, cumul 91.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `and, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022b980` (661 B)

- End VA: `0x18022bc15`
- Instructions: 155
- Top mnemonics: `{'mov': 55, 'and': 13, 'cmp': 12, 'xor': 10, 'or': 9, 'bt': 9, 'jae': 9, 'cpuid': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x100010001`
- Callers: 1

### All 1 VAs in cluster:

`0x18022b980`

---

## Cluster #376: 1 functions (0.03%, cumul 91.50%)

- **Size bucket**: ?
- **Prologue**: `int1 -> ret`
- **Top mnemonics**: `int1`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022c860` (2 B)

- End VA: `0x18022c862`
- Instructions: 2
- Top mnemonics: `{'int1': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022c860`

---

## Cluster #377: 1 functions (0.03%, cumul 91.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> int -> nop -> ret`
- **Top mnemonics**: `int`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022c862` (6 B)

- End VA: `0x18022c868`
- Instructions: 4
- Top mnemonics: `{'mov': 1, 'int': 1, 'nop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022c862`

---

## Cluster #378: 1 functions (0.03%, cumul 91.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18022c8b0` (25 B)

- End VA: `0x18022c8c9`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'push': 2, 'pop': 2, 'popfq': 1, 'call': 1, 'pushfq': 1, 'cld': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x18022c8b0`

---

## Cluster #379: 1 functions (0.03%, cumul 91.60%)

- **Size bucket**: ?
- **Prologue**: `pushfq -> pop -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022c8d0` (93 B)

- End VA: `0x18022c92d`
- Instructions: 27
- Top mnemonics: `{'mov': 13, 'lea': 2, 'cmp': 2, 'je': 2, 'jmp': 2, 'pushfq': 1, 'pop': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18022c8d0`

---

## Cluster #380: 1 functions (0.03%, cumul 91.64%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movaps`
- **Top mnemonics**: `movaps, movups`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18022c930` (794 B)

- End VA: `0x18022cc4a`
- Instructions: 118
- Top mnemonics: `{'mov': 55, 'movups': 32, 'movaps': 24, 'sub': 2, 'call': 2, 'add': 2, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18022c930`

---

## Cluster #381: 1 functions (0.03%, cumul 91.67%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmpxchg16b, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d2d0` (37 B)

- End VA: `0x18022d2f5`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'push': 1, 'cmpxchg16b': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18022d2d0`

---

## Cluster #382: 1 functions (0.03%, cumul 91.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `lock cmpxchg16b, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d300` (38 B)

- End VA: `0x18022d326`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'push': 1, 'lock cmpxchg16b': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18022d300`

---

## Cluster #383: 1 functions (0.03%, cumul 91.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insb`
- **Top mnemonics**: `insb, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d580` (16 B)

- End VA: `0x18022d590`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d580`

---

## Cluster #384: 1 functions (0.03%, cumul 91.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insw`
- **Top mnemonics**: `insw, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d590` (17 B)

- End VA: `0x18022d5a1`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d590`

---

## Cluster #385: 1 functions (0.03%, cumul 91.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insd`
- **Top mnemonics**: `insd, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d5b0` (16 B)

- End VA: `0x18022d5c0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d5b0`

---

## Cluster #386: 1 functions (0.03%, cumul 91.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsb`
- **Top mnemonics**: `outsb, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d830` (16 B)

- End VA: `0x18022d840`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d830`

---

## Cluster #387: 1 functions (0.03%, cumul 91.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsw`
- **Top mnemonics**: `outsw, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d840` (17 B)

- End VA: `0x18022d851`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d840`

---

## Cluster #388: 1 functions (0.03%, cumul 91.91%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsd`
- **Top mnemonics**: `outsd, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022d860` (16 B)

- End VA: `0x18022d870`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022d860`

---

## Cluster #389: 1 functions (0.03%, cumul 91.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasb`
- **Top mnemonics**: `push, scasb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022da40` (16 B)

- End VA: `0x18022da50`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022da40`

---

## Cluster #390: 1 functions (0.03%, cumul 91.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasw`
- **Top mnemonics**: `push, scasw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022da50` (17 B)

- End VA: `0x18022da61`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022da50`

---

## Cluster #391: 1 functions (0.03%, cumul 92.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasd`
- **Top mnemonics**: `push, scasd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022da70` (16 B)

- End VA: `0x18022da80`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022da70`

---

## Cluster #392: 1 functions (0.03%, cumul 92.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasq`
- **Top mnemonics**: `push, scasq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022da80` (17 B)

- End VA: `0x18022da91`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasq': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022da80`

---

## Cluster #393: 1 functions (0.03%, cumul 92.09%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosb`
- **Top mnemonics**: `push, stosb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022db20` (16 B)

- End VA: `0x18022db30`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022db20`

---

## Cluster #394: 1 functions (0.03%, cumul 92.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosw`
- **Top mnemonics**: `push, stosw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022db30` (17 B)

- End VA: `0x18022db41`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022db30`

---

## Cluster #395: 1 functions (0.03%, cumul 92.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosd`
- **Top mnemonics**: `push, stosd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022db50` (16 B)

- End VA: `0x18022db60`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022db50`

---

## Cluster #396: 1 functions (0.03%, cumul 92.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosq`
- **Top mnemonics**: `push, stosq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022db60` (17 B)

- End VA: `0x18022db71`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosq': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022db60`

---

## Cluster #397: 1 functions (0.03%, cumul 92.23%)

- **Size bucket**: ?
- **Prologue**: `cld -> call -> jmp`
- **Top mnemonics**: `call, cld, jmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18022ddc0` (8 B)

- End VA: `0x18022ddc8`
- Instructions: 3
- Top mnemonics: `{'cld': 1, 'call': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18022ddc0`

---

## Cluster #398: 1 functions (0.03%, cumul 92.26%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> mov`
- **Top mnemonics**: `movups, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022de30` (250 B)

- End VA: `0x18022df2a`
- Instructions: 49
- Top mnemonics: `{'mov': 27, 'movups': 12, 'sub': 2, 'add': 2, 'and': 1, 'call': 1, 'test': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18022de30`

---

## Cluster #399: 1 functions (0.03%, cumul 92.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022dfc8` (215 B)

- End VA: `0x18022e09f`
- Instructions: 56
- Top mnemonics: `{'mov': 18, 'test': 7, 'je': 6, 'jmp': 3, 'lea': 3, 'add': 3, 'sub': 2, 'jne': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18022dfc8`

---

## Cluster #400: 1 functions (0.03%, cumul 92.33%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `sub, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022e0a0` (241 B)

- End VA: `0x18022e191`
- Instructions: 65
- Top mnemonics: `{'mov': 28, 'test': 7, 'sub': 4, 'jne': 4, 'lea': 4, 'je': 3, 'inc': 3, 'jmp': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x18022e0a0`

---

## Cluster #401: 1 functions (0.03%, cumul 92.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> movzx -> movzx`
- **Top mnemonics**: `add, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022e23c` (109 B)

- End VA: `0x18022e2a9`
- Instructions: 32
- Top mnemonics: `{'mov': 12, 'movzx': 3, 'add': 3, 'cmp': 2, 'jmp': 2, 'inc': 2, 'sub': 2, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x18022e23c`

---

## Cluster #402: 1 functions (0.03%, cumul 92.40%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022e840` (160 B)

- End VA: `0x18022e8e0`
- Instructions: 44
- Top mnemonics: `{'mov': 11, 'lea': 4, 'call': 4, 'test': 4, 'js': 4, 'cmp': 3, 'je': 3, 'jmp': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18022e840`

---

## Cluster #403: 1 functions (0.03%, cumul 92.43%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022e8e0` (273 B)

- End VA: `0x18022e9f1`
- Instructions: 68
- Top mnemonics: `{'mov': 20, 'lea': 9, 'test': 7, 'je': 4, 'call': 4, 'js': 4, 'jmp': 4, 'movzx': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18022e8e0`

---

## Cluster #404: 1 functions (0.03%, cumul 92.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022eab4` (705 B)

- End VA: `0x18022ed75`
- Instructions: 200
- Top mnemonics: `{'mov': 51, 'je': 36, 'sub': 24, 'movzx': 19, 'jmp': 18, 'cmp': 14, 'jne': 9, 'test': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18022eab4`

---

## Cluster #405: 1 functions (0.03%, cumul 92.50%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `cmp, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022ed78` (89 B)

- End VA: `0x18022edd1`
- Instructions: 27
- Top mnemonics: `{'mov': 9, 'cmp': 2, 'movzx': 2, 'add': 2, 'jmp': 2, 'push': 1, 'sub': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18022ed78`

---

## Cluster #406: 1 functions (0.03%, cumul 92.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022edd4` (596 B)

- End VA: `0x18022f028`
- Instructions: 166
- Top mnemonics: `{'mov': 68, 'cmp': 18, 'jne': 14, 'test': 7, 'je': 6, 'neg': 6, 'movzx': 5, 'lea': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x18022edd4`

---

## Cluster #407: 1 functions (0.03%, cumul 92.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022f028` (2015 B)

- End VA: `0x18022f807`
- Instructions: 531
- Top mnemonics: `{'mov': 148, 'jmp': 58, 'je': 55, 'sub': 43, 'cmp': 35, 'movzx': 28, 'jne': 23, 'add': 17}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x400060006000000`
- Callers: 0

### All 1 VAs in cluster:

`0x18022f028`

---

## Cluster #408: 1 functions (0.03%, cumul 92.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> movzx`
- **Top mnemonics**: `je, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022f808` (1120 B)

- End VA: `0x18022fc68`
- Instructions: 292
- Top mnemonics: `{'mov': 77, 'je': 38, 'jmp': 27, 'test': 26, 'movabs': 20, 'bts': 16, 'lea': 14, 'movzx': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x40004000000, 0x20004000000, 0x8004000000, 0x4004000000, 0x2004000000`
- Callers: 1

### All 1 VAs in cluster:

`0x18022f808`

---

## Cluster #409: 1 functions (0.03%, cumul 92.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18022fc68` (1661 B)

- End VA: `0x1802302e5`
- Instructions: 414
- Top mnemonics: `{'mov': 92, 'je': 73, 'sub': 57, 'movzx': 46, 'jmp': 41, 'lea': 24, 'cmp': 22, 'and': 14}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18022fc68`

---

## Cluster #410: 1 functions (0.03%, cumul 92.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> xor -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802302e8` (554 B)

- End VA: `0x180230512`
- Instructions: 144
- Top mnemonics: `{'mov': 58, 'cmp': 15, 'je': 15, 'jmp': 9, 'jne': 7, 'movzx': 5, 'test': 5, 'and': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x80000000000, 0x100000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x1802302e8`

---

## Cluster #411: 1 functions (0.03%, cumul 92.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230514` (570 B)

- End VA: `0x18023074e`
- Instructions: 165
- Top mnemonics: `{'mov': 60, 'test': 16, 'je': 14, 'cmp': 13, 'jne': 9, 'jmp': 7, 'call': 6, 'js': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180230514`

---

## Cluster #412: 1 functions (0.03%, cumul 92.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230750` (773 B)

- End VA: `0x180230a55`
- Instructions: 205
- Top mnemonics: `{'mov': 70, 'cmp': 21, 'jmp': 17, 'je': 16, 'test': 11, 'lea': 9, 'call': 9, 'sub': 8}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180230750`

---

## Cluster #413: 1 functions (0.03%, cumul 92.78%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> mov -> jne`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230a58` (102 B)

- End VA: `0x180230abe`
- Instructions: 26
- Top mnemonics: `{'mov': 11, 'shr': 2, 'and': 2, 'sub': 1, 'cmp': 1, 'jne': 1, 'lea': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180230a58`

---

## Cluster #414: 1 functions (0.03%, cumul 92.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movzx, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230ac0` (561 B)

- End VA: `0x180230cf1`
- Instructions: 163
- Top mnemonics: `{'mov': 43, 'test': 16, 'movzx': 12, 'cmp': 12, 'je': 10, 'jne': 9, 'or': 8, 'jmp': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180230ac0`

---

## Cluster #415: 1 functions (0.03%, cumul 92.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230cf4` (712 B)

- End VA: `0x180230fbc`
- Instructions: 210
- Top mnemonics: `{'mov': 53, 'je': 32, 'cmp': 27, 'and': 17, 'test': 14, 'jmp': 10, 'shr': 9, 'jne': 8}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180230cf4`

---

## Cluster #416: 1 functions (0.03%, cumul 92.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `je, movzx`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180230fbc` (1990 B)

- End VA: `0x180231782`
- Instructions: 554
- Top mnemonics: `{'mov': 157, 'je': 56, 'movzx': 47, 'jmp': 43, 'sub': 35, 'cmp': 34, 'shr': 26, 'call': 20}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x80000000000, 0x100000000000, 0xfffff7ffffffffff`
- Callers: 1

### All 1 VAs in cluster:

`0x180230fbc`

---

## Cluster #417: 1 functions (0.03%, cumul 92.92%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180231a30` (48 B)

- End VA: `0x180231a60`
- Instructions: 12
- Top mnemonics: `{'push': 4, 'mov': 3, 'test': 1, 'je': 1, 'lea': 1, 'sub': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x180231a30`

---

## Cluster #418: 1 functions (0.03%, cumul 92.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `movups, shr`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `pop`

### Representative function: `0x180231a60` (5041 B)

- End VA: `0x180232e11`
- Instructions: 1314
- Top mnemonics: `{'mov': 548, 'shr': 174, 'movups': 163, 'movaps': 57, 'movzx': 47, 'lea': 42, 'add': 37, 'cmp': 32}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180231a60`

---

## Cluster #419: 1 functions (0.03%, cumul 92.99%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180232e30` (57 B)

- End VA: `0x180232e69`
- Instructions: 14
- Top mnemonics: `{'push': 5, 'mov': 3, 'test': 1, 'je': 1, 'lea': 1, 'sub': 1, 'xor': 1, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180232e30`

---

## Cluster #420: 1 functions (0.03%, cumul 93.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180232e69` (367 B)

- End VA: `0x180232fd8`
- Instructions: 91
- Top mnemonics: `{'mov': 25, 'movups': 15, 'lea': 9, 'movzx': 7, 'movaps': 7, 'add': 3, 'or': 3, 'je': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180232e69`

---

## Cluster #421: 1 functions (0.03%, cumul 93.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> shl -> xor -> add`
- **Top mnemonics**: `movaps, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180232fd8` (221 B)

- End VA: `0x1802330b5`
- Instructions: 53
- Top mnemonics: `{'movups': 23, 'mov': 8, 'movaps': 7, 'shl': 2, 'add': 2, 'je': 2, 'test': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180232fd8`

---

## Cluster #422: 1 functions (0.03%, cumul 93.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> shl -> add`
- **Top mnemonics**: `movups, shr`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802330b5` (545 B)

- End VA: `0x1802332d6`
- Instructions: 130
- Top mnemonics: `{'mov': 64, 'shr': 24, 'movups': 19, 'movaps': 9, 'movzx': 3, 'lea': 3, 'add': 2, 'shl': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802330b5`

---

## Cluster #423: 1 functions (0.03%, cumul 93.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> shr -> and`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x1802332d6` (21 B)

- End VA: `0x1802332eb`
- Instructions: 5
- Top mnemonics: `{'mov': 2, 'shr': 1, 'and': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1802332d6`

---

## Cluster #424: 1 functions (0.03%, cumul 93.16%)

- **Size bucket**: ?
- **Prologue**: `movzx -> lea -> mov -> lea`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `pop`

### Representative function: `0x1802332eb` (239 B)

- End VA: `0x1802333da`
- Instructions: 64
- Top mnemonics: `{'mov': 18, 'lea': 12, 'call': 6, 'movzx': 5, 'pop': 5, 'or': 3, 'sub': 3, 'add': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802332eb`

---

## Cluster #425: 1 functions (0.03%, cumul 93.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movups, shr`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180233420` (1330 B)

- End VA: `0x180233952`
- Instructions: 343
- Top mnemonics: `{'mov': 138, 'movups': 29, 'shr': 27, 'lea': 16, 'movaps': 15, 'cmp': 13, 'add': 13, 'call': 10}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x180233420`

---

## Cluster #426: 1 functions (0.03%, cumul 93.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, movups`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180233960` (774 B)

- End VA: `0x180233c66`
- Instructions: 183
- Top mnemonics: `{'mov': 67, 'movups': 16, 'call': 15, 'xor': 15, 'lea': 9, 'push': 8, 'movsd': 8, 'pop': 8}`
- Direct calls: 13
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180233960`

---

## Cluster #427: 1 functions (0.03%, cumul 93.26%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> test`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movups`

### Representative function: `0x180233cc0` (25 B)

- End VA: `0x180233cd9`
- Instructions: 6
- Top mnemonics: `{'push': 1, 'sub': 1, 'mov': 1, 'test': 1, 'je': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180233cc0`

---

## Cluster #428: 1 functions (0.03%, cumul 93.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> movsd -> mov -> movsd`
- **Top mnemonics**: `movsd, movups`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jne`

### Representative function: `0x180233cd9` (139 B)

- End VA: `0x180233d64`
- Instructions: 36
- Top mnemonics: `{'mov': 7, 'movups': 7, 'movsd': 3, 'test': 3, 'cmp': 2, 'jmp': 2, 'xor': 2, 'je': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180233cd9`

---

## Cluster #429: 1 functions (0.03%, cumul 93.33%)

- **Size bucket**: ?
- **Prologue**: `psrldq -> movq -> test -> je`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180233d64` (49 B)

- End VA: `0x180233d95`
- Instructions: 17
- Top mnemonics: `{'mov': 3, 'call': 2, 'xor': 2, 'add': 2, 'pop': 2, 'ret': 2, 'psrldq': 1, 'movq': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180233d64`

---

## Cluster #430: 1 functions (0.03%, cumul 93.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180233ea0` (468 B)

- End VA: `0x180234074`
- Instructions: 110
- Top mnemonics: `{'mov': 51, 'lea': 9, 'cmp': 8, 'push': 5, 'pop': 5, 'sub': 4, 'je': 3, 'movq': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180233ea0`

---

## Cluster #431: 1 functions (0.03%, cumul 93.40%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802340d0` (76 B)

- End VA: `0x18023411c`
- Instructions: 23
- Top mnemonics: `{'mov': 7, 'add': 4, 'lea': 2, 'pop': 2, 'ret': 2, 'push': 1, 'sub': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1802340d0`

---

## Cluster #432: 1 functions (0.03%, cumul 93.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1802341b0` (32 B)

- End VA: `0x1802341d0`
- Instructions: 9
- Top mnemonics: `{'mov': 5, 'push': 1, 'test': 1, 'je': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1802341b0`

---

## Cluster #433: 1 functions (0.03%, cumul 93.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jne -> test`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802341d0` (128 B)

- End VA: `0x180234250`
- Instructions: 39
- Top mnemonics: `{'mov': 18, 'cmp': 5, 'sub': 4, 'test': 2, 'je': 2, 'lea': 2, 'jne': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802341d0`

---

## Cluster #434: 1 functions (0.03%, cumul 93.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> pop -> ret`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180234250` (5 B)

- End VA: `0x180234255`
- Instructions: 3
- Top mnemonics: `{'mov': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180234250`

---

## Cluster #435: 1 functions (0.03%, cumul 93.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802345c0` (262 B)

- End VA: `0x1802346c6`
- Instructions: 58
- Top mnemonics: `{'mov': 37, 'lea': 5, 'push': 3, 'call': 3, 'pop': 3, 'cmp': 2, 'ja': 2, 'sub': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802345c0`

---

## Cluster #436: 1 functions (0.03%, cumul 93.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `sub`

### Representative function: `0x1802346d0` (74 B)

- End VA: `0x18023471a`
- Instructions: 19
- Top mnemonics: `{'mov': 11, 'push': 3, 'sub': 2, 'call': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802346d0`

---

## Cluster #437: 1 functions (0.03%, cumul 93.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180234850` (293 B)

- End VA: `0x180234975`
- Instructions: 82
- Top mnemonics: `{'mov': 36, 'cmp': 7, 'test': 5, 'movsd': 4, 'jne': 3, 'sub': 2, 'xor': 2, 'movups': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180234850`

---

## Cluster #438: 1 functions (0.03%, cumul 93.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180234980` (382 B)

- End VA: `0x180234afe`
- Instructions: 112
- Top mnemonics: `{'mov': 33, 'cmp': 24, 'lea': 6, 'jbe': 6, 'je': 5, 'jne': 5, 'jmp': 4, 'jae': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180234980`

---

## Cluster #439: 1 functions (0.03%, cumul 93.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180234b00` (334 B)

- End VA: `0x180234c4e`
- Instructions: 90
- Top mnemonics: `{'mov': 29, 'cmp': 8, 'xor': 6, 'movsd': 6, 'jne': 5, 'lea': 5, 'test': 4, 'add': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180234b00`

---

## Cluster #440: 1 functions (0.03%, cumul 93.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x180234e70` (24 B)

- End VA: `0x180234e88`
- Instructions: 9
- Top mnemonics: `{'push': 5, 'mov': 2, 'sub': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180234e70`

---

## Cluster #441: 1 functions (0.03%, cumul 93.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x180234e88` (655 B)

- End VA: `0x180235117`
- Instructions: 182
- Top mnemonics: `{'mov': 84, 'lea': 26, 'cmp': 21, 'jmp': 9, 'and': 6, 'je': 4, 'add': 4, 'ja': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180234e88`

---

## Cluster #442: 1 functions (0.03%, cumul 93.78%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> mov -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180235117` (620 B)

- End VA: `0x180235383`
- Instructions: 166
- Top mnemonics: `{'mov': 62, 'cmp': 17, 'xor': 12, 'call': 10, 'jae': 7, 'sub': 5, 'pop': 5, 'and': 4}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x9fb21c651e98df25`
- Callers: 0

### All 1 VAs in cluster:

`0x180235117`

---

## Cluster #443: 1 functions (0.03%, cumul 93.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, movups`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180235390` (2029 B)

- End VA: `0x180235b7d`
- Instructions: 425
- Top mnemonics: `{'mov': 179, 'movups': 37, 'cmp': 36, 'lea': 24, 'call': 22, 'jne': 14, 'je': 10, 'push': 8}`
- Direct calls: 20
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff00ff00ff00ff00, 0xaaaaaaaaaaaaaaab`
- Callers: 1

### All 1 VAs in cluster:

`0x180235390`

---

## Cluster #444: 1 functions (0.03%, cumul 93.85%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180236710` (201 B)

- End VA: `0x1802367d9`
- Instructions: 53
- Top mnemonics: `{'mov': 23, 'cmp': 5, 'sub': 4, 'test': 2, 'jne': 2, 'add': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180236710`

---

## Cluster #445: 1 functions (0.03%, cumul 93.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802367e0` (1145 B)

- End VA: `0x180236c59`
- Instructions: 286
- Top mnemonics: `{'mov': 119, 'cmp': 31, 'add': 22, 'lea': 21, 'je': 12, 'jmp': 10, 'jne': 10, 'movdqu': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802367e0`

---

## Cluster #446: 1 functions (0.03%, cumul 93.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180236c60` (94 B)

- End VA: `0x180236cbe`
- Instructions: 22
- Top mnemonics: `{'mov': 8, 'push': 3, 'cmp': 2, 'call': 2, 'jmp': 2, 'sub': 1, 'lea': 1, 'jae': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x180236c60`

---

## Cluster #447: 1 functions (0.03%, cumul 93.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> mov -> lea`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x180236cbe` (1210 B)

- End VA: `0x180237178`
- Instructions: 264
- Top mnemonics: `{'mov': 127, 'lea': 19, 'cmp': 19, 'add': 18, 'jmp': 9, 'call': 9, 'movups': 7, 'test': 6}`
- Direct calls: 6
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180236cbe`

---

## Cluster #448: 1 functions (0.03%, cumul 93.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x180237190` (172 B)

- End VA: `0x18023723c`
- Instructions: 52
- Top mnemonics: `{'mov': 18, 'push': 6, 'pop': 6, 'sub': 4, 'add': 3, 'test': 2, 'je': 2, 'lea': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180237190`

---

## Cluster #449: 1 functions (0.03%, cumul 94.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> movzx -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023723c` (244 B)

- End VA: `0x180237330`
- Instructions: 76
- Top mnemonics: `{'mov': 30, 'cmp': 10, 'add': 6, 'lea': 6, 'jmp': 6, 'jne': 5, 'movzx': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023723c`

---

## Cluster #450: 1 functions (0.03%, cumul 94.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> mov -> sub`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237330` (59 B)

- End VA: `0x18023736b`
- Instructions: 17
- Top mnemonics: `{'pop': 6, 'mov': 5, 'add': 3, 'sub': 1, 'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237330`

---

## Cluster #451: 1 functions (0.03%, cumul 94.09%)

- **Size bucket**: ?
- **Prologue**: `push -> movzx -> movabs -> mov`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180237370` (52 B)

- End VA: `0x1802373a4`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'je': 2, 'push': 1, 'movzx': 1, 'movabs': 1, 'imul': 1, 'and': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 3

### All 1 VAs in cluster:

`0x180237370`

---

## Cluster #452: 1 functions (0.03%, cumul 94.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x1802373a4` (176 B)

- End VA: `0x180237454`
- Instructions: 55
- Top mnemonics: `{'mov': 10, 'cmp': 10, 'add': 7, 'lea': 6, 'jae': 5, 'jne': 5, 'inc': 2, 'xor': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802373a4`

---

## Cluster #453: 1 functions (0.03%, cumul 94.16%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> nop -> xor`
- **Top mnemonics**: `add, cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237454` (50 B)

- End VA: `0x180237486`
- Instructions: 16
- Top mnemonics: `{'cmp': 4, 'jne': 2, 'add': 2, 'je': 1, 'nop': 1, 'xor': 1, 'lea': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237454`

---

## Cluster #454: 1 functions (0.03%, cumul 94.19%)

- **Size bucket**: ?
- **Prologue**: `bsf -> shr -> sub -> add`
- **Top mnemonics**: `bsf, shr, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180237486` (16 B)

- End VA: `0x180237496`
- Instructions: 5
- Top mnemonics: `{'bsf': 1, 'shr': 1, 'sub': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180237486`

---

## Cluster #455: 1 functions (0.03%, cumul 94.23%)

- **Size bucket**: ?
- **Prologue**: `xor -> pop -> ret`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237496` (4 B)

- End VA: `0x18023749a`
- Instructions: 3
- Top mnemonics: `{'xor': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180237496`

---

## Cluster #456: 1 functions (0.03%, cumul 94.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802374a0` (682 B)

- End VA: `0x18023774a`
- Instructions: 152
- Top mnemonics: `{'mov': 82, 'cmp': 12, 'call': 11, 'lea': 8, 'push': 5, 'pop': 5, 'jmp': 4, 'xor': 4}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1802374a0`

---

## Cluster #457: 1 functions (0.03%, cumul 94.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237750` (810 B)

- End VA: `0x180237a7a`
- Instructions: 200
- Top mnemonics: `{'mov': 70, 'cmp': 20, 'lea': 19, 'add': 18, 'call': 9, 'push': 7, 'movzx': 7, 'pop': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180237750`

---

## Cluster #458: 1 functions (0.03%, cumul 94.33%)

- **Size bucket**: ?
- **Prologue**: `push -> movups`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movups`

### Representative function: `0x180237de0` (5 B)

- End VA: `0x180237de5`
- Instructions: 2
- Top mnemonics: `{'push': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180237de0`

---

## Cluster #459: 1 functions (0.03%, cumul 94.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180237de5` (81 B)

- End VA: `0x180237e36`
- Instructions: 23
- Top mnemonics: `{'mov': 10, 'movups': 9, 'lea': 1, 'xor': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237de5`

---

## Cluster #460: 1 functions (0.03%, cumul 94.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180237e36` (99 B)

- End VA: `0x180237e99`
- Instructions: 26
- Top mnemonics: `{'mov': 6, 'add': 4, 'cmp': 3, 'lea': 2, 'jne': 2, 'sub': 1, 'sar': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237e36`

---

## Cluster #461: 1 functions (0.03%, cumul 94.44%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> mov -> cmp`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180237e99` (79 B)

- End VA: `0x180237ee8`
- Instructions: 24
- Top mnemonics: `{'mov': 10, 'cmp': 4, 'je': 2, 'sub': 2, 'lea': 2, 'jb': 1, 'ja': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237e99`

---

## Cluster #462: 1 functions (0.03%, cumul 94.47%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> sar -> test`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180237ee8` (90 B)

- End VA: `0x180237f42`
- Instructions: 27
- Top mnemonics: `{'add': 6, 'mov': 5, 'cmp': 3, 'jne': 2, 'sub': 1, 'sar': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237ee8`

---

## Cluster #463: 1 functions (0.03%, cumul 94.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180237f50` (49 B)

- End VA: `0x180237f81`
- Instructions: 15
- Top mnemonics: `{'mov': 7, 'push': 2, 'xor': 1, 'cmp': 1, 'jne': 1, 'jmp': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180237f50`

---

## Cluster #464: 1 functions (0.03%, cumul 94.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> mov -> nop`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180237f81` (343 B)

- End VA: `0x1802380d8`
- Instructions: 110
- Top mnemonics: `{'mov': 44, 'lea': 18, 'cmp': 13, 'jmp': 8, 'jne': 4, 'je': 4, 'jb': 4, 'add': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180237f81`

---

## Cluster #465: 1 functions (0.03%, cumul 94.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x180238370` (73 B)

- End VA: `0x1802383b9`
- Instructions: 20
- Top mnemonics: `{'mov': 7, 'push': 5, 'lea': 3, 'sub': 2, 'shr': 1, 'cmp': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180238370`

---

## Cluster #466: 1 functions (0.03%, cumul 94.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> nop -> cmp`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802383b9` (247 B)

- End VA: `0x1802384b0`
- Instructions: 60
- Top mnemonics: `{'mov': 30, 'call': 7, 'cmp': 6, 'lea': 5, 'jae': 3, 'ja': 3, 'add': 2, 'nop': 1}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802383b9`

---

## Cluster #467: 1 functions (0.03%, cumul 94.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802384d0` (779 B)

- End VA: `0x1802387db`
- Instructions: 184
- Top mnemonics: `{'mov': 68, 'movups': 15, 'lea': 12, 'add': 12, 'xor': 10, 'cmp': 10, 'push': 7, 'pop': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802384d0`

---

## Cluster #468: 1 functions (0.03%, cumul 94.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802387e0` (66 B)

- End VA: `0x180238822`
- Instructions: 17
- Top mnemonics: `{'mov': 10, 'push': 3, 'sub': 1, 'call': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1802387e0`

---

## Cluster #469: 1 functions (0.03%, cumul 94.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jne -> test`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180238822` (306 B)

- End VA: `0x180238954`
- Instructions: 72
- Top mnemonics: `{'mov': 33, 'cmp': 8, 'lea': 6, 'je': 4, 'jmp': 4, 'jne': 3, 'test': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180238822`

---

## Cluster #470: 1 functions (0.03%, cumul 94.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> test`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802389aa` (364 B)

- End VA: `0x180238b16`
- Instructions: 88
- Top mnemonics: `{'mov': 37, 'cmp': 11, 'lea': 5, 'jae': 4, 'jmp': 4, 'test': 3, 'jne': 3, 'sub': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802389aa`

---

## Cluster #471: 1 functions (0.03%, cumul 94.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180238b30` (82 B)

- End VA: `0x180238b82`
- Instructions: 20
- Top mnemonics: `{'mov': 12, 'sub': 2, 'cmp': 2, 'push': 1, 'shl': 1, 'jbe': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x180238b30`

---

## Cluster #472: 1 functions (0.03%, cumul 94.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> setae -> sub -> sub`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180238b82` (281 B)

- End VA: `0x180238c9b`
- Instructions: 84
- Top mnemonics: `{'mov': 30, 'cmp': 12, 'sub': 8, 'shl': 4, 'call': 4, 'lea': 3, 'je': 3, 'jae': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180238b82`

---

## Cluster #473: 1 functions (0.03%, cumul 94.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x1802392a0` (138 B)

- End VA: `0x18023932a`
- Instructions: 36
- Top mnemonics: `{'mov': 16, 'push': 3, 'cmp': 3, 'sub': 2, 'lea': 2, 'jne': 2, 'xor': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802392a0`

---

## Cluster #474: 1 functions (0.03%, cumul 94.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> test -> jne`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023932a` (269 B)

- End VA: `0x180239437`
- Instructions: 65
- Top mnemonics: `{'mov': 33, 'lea': 7, 'call': 5, 'jne': 4, 'cmp': 4, 'test': 3, 'jmp': 3, 'add': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023932a`

---

## Cluster #475: 1 functions (0.03%, cumul 94.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `and`

### Representative function: `0x180239460` (648 B)

- End VA: `0x1802396e8`
- Instructions: 175
- Top mnemonics: `{'mov': 68, 'cmp': 16, 'lea': 13, 'call': 11, 'jmp': 9, 'push': 7, 'sub': 7, 'pop': 7}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180239460`

---

## Cluster #476: 1 functions (0.03%, cumul 94.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802396f0` (244 B)

- End VA: `0x1802397e4`
- Instructions: 53
- Top mnemonics: `{'mov': 26, 'pop': 6, 'cmp': 4, 'push': 3, 'je': 3, 'test': 2, 'jne': 2, 'add': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802396f0`

---

## Cluster #477: 1 functions (0.03%, cumul 94.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802397e4` (140 B)

- End VA: `0x180239870`
- Instructions: 36
- Top mnemonics: `{'mov': 19, 'cmp': 3, 'pop': 3, 'lea': 2, 'call': 2, 'ja': 2, 'jne': 1, 'sub': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802397e4`

---

## Cluster #478: 1 functions (0.03%, cumul 95.02%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> cmp -> cmove`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180239870` (35 B)

- End VA: `0x180239893`
- Instructions: 11
- Top mnemonics: `{'mov': 3, 'pop': 3, 'xor': 1, 'cmp': 1, 'cmove': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180239870`

---

## Cluster #479: 1 functions (0.03%, cumul 95.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `je`

### Representative function: `0x180239e00` (56 B)

- End VA: `0x180239e38`
- Instructions: 16
- Top mnemonics: `{'mov': 6, 'push': 3, 'test': 2, 'je': 2, 'sub': 1, 'movzx': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180239e00`

---

## Cluster #480: 1 functions (0.03%, cumul 95.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> movzx`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180239e38` (113 B)

- End VA: `0x180239ea9`
- Instructions: 31
- Top mnemonics: `{'mov': 10, 'call': 5, 'test': 3, 'je': 3, 'jmp': 3, 'movzx': 2, 'nop': 1, 'add': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180239e38`

---

## Cluster #481: 1 functions (0.03%, cumul 95.13%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> mov -> and`
- **Top mnemonics**: `add`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a070` (77 B)

- End VA: `0x18023a0bd`
- Instructions: 25
- Top mnemonics: `{'mov': 6, 'add': 4, 'ret': 4, 'test': 3, 'jne': 2, 'sub': 1, 'call': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18023a070`

---

## Cluster #482: 1 functions (0.03%, cumul 95.16%)

- **Size bucket**: ?
- **Prologue**: `sub -> prefetchw -> mov -> mov`
- **Top mnemonics**: `jne, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x18023a0c0` (42 B)

- End VA: `0x18023a0ea`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'jne': 2, 'sub': 1, 'prefetchw': 1, 'lock cmpxchg': 1, 'cmp': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023a0c0`

---

## Cluster #483: 1 functions (0.03%, cumul 95.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> cpuid -> xor`
- **Top mnemonics**: `bt, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023a0ea` (172 B)

- End VA: `0x18023a196`
- Instructions: 56
- Top mnemonics: `{'mov': 17, 'or': 6, 'bt': 4, 'xor': 3, 'cpuid': 3, 'and': 3, 'cmp': 3, 'cmovae': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023a0ea`

---

## Cluster #484: 1 functions (0.03%, cumul 95.23%)

- **Size bucket**: ?
- **Prologue**: `add -> ret`
- **Top mnemonics**: `add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a196` (5 B)

- End VA: `0x18023a19b`
- Instructions: 2
- Top mnemonics: `{'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023a196`

---

## Cluster #485: 1 functions (0.03%, cumul 95.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18023a200` (45 B)

- End VA: `0x18023a22d`
- Instructions: 12
- Top mnemonics: `{'mov': 6, 'push': 3, 'sub': 1, 'cmp': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x18023a200`

---

## Cluster #486: 1 functions (0.03%, cumul 95.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> lea -> mov`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023a22d` (59 B)

- End VA: `0x18023a268`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'xor': 2, 'lea': 2, 'shl': 1, 'call': 1, 'test': 1, 'jne': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023a22d`

---

## Cluster #487: 1 functions (0.03%, cumul 95.34%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jae -> nop -> movzx`
- **Top mnemonics**: `cmp, pmaxud`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023a268` (201 B)

- End VA: `0x18023a331`
- Instructions: 59
- Top mnemonics: `{'cmp': 10, 'mov': 10, 'pmaxud': 5, 'nop': 4, 'inc': 3, 'jb': 2, 'lea': 2, 'xorps': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023a268`

---

## Cluster #488: 1 functions (0.03%, cumul 95.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> mov`
- **Top mnemonics**: `jmp, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a331` (75 B)

- End VA: `0x18023a37c`
- Instructions: 20
- Top mnemonics: `{'mov': 7, 'pop': 3, 'jmp': 2, 'test': 1, 'je': 1, 'cmp': 1, 'jae': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023a331`

---

## Cluster #489: 1 functions (0.03%, cumul 95.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, pmaxud`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a380` (308 B)

- End VA: `0x18023a4b4`
- Instructions: 89
- Top mnemonics: `{'mov': 22, 'cmp': 10, 'pmaxud': 5, 'lea': 4, 'nop': 4, 'push': 3, 'xor': 3, 'inc': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x18023a380`

---

## Cluster #490: 1 functions (0.03%, cumul 95.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, inc`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a4e0` (787 B)

- End VA: `0x18023a7f3`
- Instructions: 203
- Top mnemonics: `{'mov': 45, 'inc': 19, 'cmp': 16, 'lea': 13, 'movzx': 13, 'shr': 12, 'movdqu': 10, 'add': 6}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023a4e0`

---

## Cluster #491: 1 functions (0.03%, cumul 95.47%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> xor -> mov`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023a810` (112 B)

- End VA: `0x18023a880`
- Instructions: 19
- Top mnemonics: `{'mov': 11, 'xor': 2, 'call': 2, 'sub': 1, 'lea': 1, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023a810`

---

## Cluster #492: 1 functions (0.03%, cumul 95.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023ab60` (468 B)

- End VA: `0x18023ad34`
- Instructions: 131
- Top mnemonics: `{'mov': 44, 'cmp': 11, 'lea': 9, 'inc': 6, 'test': 5, 'movzx': 5, 'add': 4, 'jb': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023ab60`

---

## Cluster #493: 1 functions (0.03%, cumul 95.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023ada0` (92 B)

- End VA: `0x18023adfc`
- Instructions: 25
- Top mnemonics: `{'mov': 9, 'push': 4, 'cmp': 3, 'bsr': 2, 'sub': 1, 'test': 1, 'jne': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x18023ada0`

---

## Cluster #494: 1 functions (0.03%, cumul 95.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `movzx, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023adfc` (163 B)

- End VA: `0x18023ae9f`
- Instructions: 41
- Top mnemonics: `{'mov': 20, 'xor': 3, 'movzx': 3, 'cmp': 2, 'je': 2, 'cmovne': 1, 'movabs': 1, 'div': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x4000000000000000`
- Callers: 0

### All 1 VAs in cluster:

`0x18023adfc`

---

## Cluster #495: 1 functions (0.03%, cumul 95.61%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jb -> cmp -> jbe`
- **Top mnemonics**: `cmp, jb, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023ae9f` (36 B)

- End VA: `0x18023aec3`
- Instructions: 11
- Top mnemonics: `{'pop': 4, 'cmp': 2, 'jb': 1, 'jbe': 1, 'mov': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023ae9f`

---

## Cluster #496: 1 functions (0.03%, cumul 95.65%)

- **Size bucket**: ?
- **Prologue**: `imul -> mov -> mov -> shr`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023aec3` (236 B)

- End VA: `0x18023afaf`
- Instructions: 65
- Top mnemonics: `{'mov': 26, 'cmp': 6, 'add': 4, 'pop': 4, 'movsx': 3, 'shl': 2, 'lea': 2, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023aec3`

---

## Cluster #497: 1 functions (0.03%, cumul 95.68%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> mov -> jmp`
- **Top mnemonics**: `add, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023afaf` (16 B)

- End VA: `0x18023afbf`
- Instructions: 6
- Top mnemonics: `{'mov': 2, 'jmp': 2, 'add': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023afaf`

---

## Cluster #498: 1 functions (0.03%, cumul 95.72%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> cmp`
- **Top mnemonics**: `add`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023afe0` (130 B)

- End VA: `0x18023b062`
- Instructions: 34
- Top mnemonics: `{'mov': 10, 'add': 6, 'ret': 4, 'cmp': 3, 'jae': 2, 'call': 2, 'sub': 1, 'jbe': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x18023afe0`

---

## Cluster #499: 1 functions (0.03%, cumul 95.75%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> shr -> add`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023b070` (74 B)

- End VA: `0x18023b0ba`
- Instructions: 18
- Top mnemonics: `{'mov': 6, 'add': 4, 'call': 2, 'ret': 2, 'sub': 1, 'shr': 1, 'cmp': 1, 'jb': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023b070`

---

## Cluster #500: 1 functions (0.03%, cumul 95.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> movzx -> lea -> mov`
- **Top mnemonics**: `lea, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023b470` (131 B)

- End VA: `0x18023b4f3`
- Instructions: 38
- Top mnemonics: `{'mov': 17, 'lea': 6, 'shl': 3, 'movzx': 2, 'movsxd': 2, 'shr': 2, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x18023b470`

---

## Cluster #501: 1 functions (0.03%, cumul 95.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023b740` (536 B)

- End VA: `0x18023b958`
- Instructions: 172
- Top mnemonics: `{'mov': 60, 'cmp': 12, 'lea': 10, 'sub': 9, 'jne': 8, 'inc': 7, 'add': 7, 'xor': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023b740`

---

## Cluster #502: 1 functions (0.03%, cumul 95.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023b960` (86 B)

- End VA: `0x18023b9b6`
- Instructions: 25
- Top mnemonics: `{'mov': 10, 'push': 7, 'cmp': 2, 'jbe': 2, 'sub': 1, 'xor': 1, 'lea': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18023b960`

---

## Cluster #503: 1 functions (0.03%, cumul 95.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> add -> movzx`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18023b9b6` (1174 B)

- End VA: `0x18023be4c`
- Instructions: 294
- Top mnemonics: `{'mov': 116, 'add': 23, 'lea': 22, 'shr': 20, 'movzx': 18, 'and': 15, 'shl': 13, 'sar': 12}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023b9b6`

---

## Cluster #504: 1 functions (0.03%, cumul 95.92%)

- **Size bucket**: ?
- **Prologue**: `test -> mov -> setne -> sub`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023be4c` (49 B)

- End VA: `0x18023be7d`
- Instructions: 17
- Top mnemonics: `{'pop': 7, 'mov': 2, 'add': 2, 'test': 1, 'setne': 1, 'sub': 1, 'jmp': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023be4c`

---

## Cluster #505: 1 functions (0.03%, cumul 95.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, paddd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ja`

### Representative function: `0x18023be80` (318 B)

- End VA: `0x18023bfbe`
- Instructions: 80
- Top mnemonics: `{'mov': 22, 'cmp': 5, 'paddd': 5, 'lea': 4, 'push': 3, 'sub': 3, 'pop': 3, 'movdqa': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18023be80`

---

## Cluster #506: 1 functions (0.03%, cumul 95.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> nop -> mov`
- **Top mnemonics**: `cmp, ja`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023bfbe` (196 B)

- End VA: `0x18023c082`
- Instructions: 48
- Top mnemonics: `{'mov': 24, 'cmp': 7, 'ja': 4, 'lea': 4, 'call': 3, 'jae': 2, 'nop': 1, 'jmp': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023bfbe`

---

## Cluster #507: 1 functions (0.03%, cumul 96.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> shr`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023c580` (100 B)

- End VA: `0x18023c5e4`
- Instructions: 33
- Top mnemonics: `{'mov': 9, 'lea': 3, 'cmp': 3, 'xor': 2, 'ret': 2, 'test': 2, 'sete': 2, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023c580`

---

## Cluster #508: 1 functions (0.03%, cumul 96.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023c660` (509 B)

- End VA: `0x18023c85d`
- Instructions: 141
- Top mnemonics: `{'mov': 45, 'lea': 9, 'push': 7, 'pop': 7, 'cmp': 6, 'test': 6, 'movzx': 6, 'sub': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x18023c660`

---

## Cluster #509: 1 functions (0.03%, cumul 96.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x18023c860` (618 B)

- End VA: `0x18023caca`
- Instructions: 157
- Top mnemonics: `{'mov': 51, 'lea': 16, 'cmp': 7, 'add': 7, 'nop': 7, 'push': 6, 'sub': 6, 'pop': 6}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023c860`

---

## Cluster #510: 1 functions (0.03%, cumul 96.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023cb70` (53 B)

- End VA: `0x18023cba5`
- Instructions: 15
- Top mnemonics: `{'mov': 6, 'push': 2, 'sub': 1, 'xor': 1, 'movsxd': 1, 'movzx': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023cb70`

---

## Cluster #511: 1 functions (0.03%, cumul 96.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> lea`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `nop`

### Representative function: `0x18023cba5` (139 B)

- End VA: `0x18023cc30`
- Instructions: 41
- Top mnemonics: `{'mov': 11, 'lea': 5, 'movzx': 5, 'add': 4, 'sub': 3, 'cmp': 3, 'shl': 2, 'nop': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023cba5`

---

## Cluster #512: 1 functions (0.03%, cumul 96.20%)

- **Size bucket**: ?
- **Prologue**: `movzx -> lea -> dec -> cmp`
- **Top mnemonics**: `movups, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `js`

### Representative function: `0x18023cc30` (64 B)

- End VA: `0x18023cc70`
- Instructions: 17
- Top mnemonics: `{'mov': 4, 'movups': 3, 'movzx': 1, 'lea': 1, 'dec': 1, 'cmp': 1, 'je': 1, 'movdqa': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023cc30`

---

## Cluster #513: 1 functions (0.03%, cumul 96.23%)

- **Size bucket**: ?
- **Prologue**: `movsxd -> lea -> lea -> nop`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023cc70` (354 B)

- End VA: `0x18023cdd2`
- Instructions: 103
- Top mnemonics: `{'mov': 22, 'lea': 15, 'cmp': 14, 'sub': 5, 'je': 5, 'nop': 4, 'movzx': 4, 'inc': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023cc70`

---

## Cluster #514: 1 functions (0.03%, cumul 96.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jge`

### Representative function: `0x18023cdf0` (135 B)

- End VA: `0x18023ce77`
- Instructions: 43
- Top mnemonics: `{'mov': 7, 'sub': 4, 'cmp': 4, 'push': 3, 'movsxd': 3, 'lea': 3, 'pop': 3, 'jge': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18023cdf0`

---

## Cluster #515: 1 functions (0.03%, cumul 96.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023ce77` (196 B)

- End VA: `0x18023cf3b`
- Instructions: 56
- Top mnemonics: `{'mov': 30, 'lea': 6, 'cmp': 4, 'sub': 4, 'inc': 3, 'jge': 2, 'jbe': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023ce77`

---

## Cluster #516: 1 functions (0.03%, cumul 96.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023cf50` (335 B)

- End VA: `0x18023d09f`
- Instructions: 93
- Top mnemonics: `{'mov': 26, 'add': 9, 'lea': 6, 'nop': 6, 'cmp': 6, 'bsr': 5, 'movzx': 5, 'sub': 4}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023cf50`

---

## Cluster #517: 1 functions (0.03%, cumul 96.37%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sub`

### Representative function: `0x18023d0a0` (8 B)

- End VA: `0x18023d0a8`
- Instructions: 3
- Top mnemonics: `{'push': 2, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023d0a0`

---

## Cluster #518: 1 functions (0.03%, cumul 96.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> movsxd`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movsxd`

### Representative function: `0x18023d0a8` (156 B)

- End VA: `0x18023d144`
- Instructions: 39
- Top mnemonics: `{'mov': 15, 'cmp': 5, 'lea': 5, 'movsxd': 4, 'nop': 2, 'jl': 2, 'jne': 1, 'dec': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023d0a8`

---

## Cluster #519: 1 functions (0.03%, cumul 96.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> lea`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023d144` (144 B)

- End VA: `0x18023d1d4`
- Instructions: 43
- Top mnemonics: `{'mov': 17, 'lea': 4, 'add': 4, 'cmp': 3, 'inc': 3, 'jae': 2, 'dec': 2, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023d144`

---

## Cluster #520: 1 functions (0.03%, cumul 96.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `lea, movsxd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jl`

### Representative function: `0x18023d1d4` (37 B)

- End VA: `0x18023d1f9`
- Instructions: 9
- Top mnemonics: `{'mov': 5, 'lea': 1, 'movsxd': 1, 'cmp': 1, 'jl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023d1d4`

---

## Cluster #521: 1 functions (0.03%, cumul 96.51%)

- **Size bucket**: ?
- **Prologue**: `lea -> lea -> add -> nop`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023d1f9` (108 B)

- End VA: `0x18023d265`
- Instructions: 28
- Top mnemonics: `{'lea': 6, 'movzx': 4, 'mov': 3, 'add': 2, 'nop': 2, 'inc': 2, 'sub': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023d1f9`

---

## Cluster #522: 1 functions (0.03%, cumul 96.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x18023d270` (63 B)

- End VA: `0x18023d2af`
- Instructions: 16
- Top mnemonics: `{'mov': 8, 'push': 2, 'sub': 1, 'movzx': 1, 'lea': 1, 'xor': 1, 'cmp': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x18023d270`

---

## Cluster #523: 1 functions (0.03%, cumul 96.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jbe`

### Representative function: `0x18023d2af` (46 B)

- End VA: `0x18023d2dd`
- Instructions: 10
- Top mnemonics: `{'mov': 6, 'lea': 1, 'add': 1, 'cmp': 1, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023d2af`

---

## Cluster #524: 1 functions (0.03%, cumul 96.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> imul -> mov`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18023d2dd` (5830 B)

- End VA: `0x18023e9a3`
- Instructions: 1615
- Top mnemonics: `{'mov': 350, 'movzx': 307, 'shr': 217, 'add': 180, 'or': 144, 'lea': 88, 'movsxd': 57, 'and': 55}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcccccccccccccccd, 0xcccccccccccccccd, 0xaaaaaaaaaaaaaaab, 0x2492492492492493, 0xe38e38e38e38e38f`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18023d2dd`

---

## Cluster #525: 1 functions (0.03%, cumul 96.65%)

- **Size bucket**: ?
- **Prologue**: `test -> mov -> setne -> sub`
- **Top mnemonics**: `setne, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023e9a3` (28 B)

- End VA: `0x18023e9bf`
- Instructions: 8
- Top mnemonics: `{'mov': 2, 'test': 1, 'setne': 1, 'sub': 1, 'add': 1, 'jmp': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023e9a3`

---

## Cluster #526: 1 functions (0.03%, cumul 96.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023e9bf` (10 B)

- End VA: `0x18023e9c9`
- Instructions: 2
- Top mnemonics: `{'mov': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023e9bf`

---

## Cluster #527: 1 functions (0.03%, cumul 96.72%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> ret`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `nop`

### Representative function: `0x18023e9c9` (35 B)

- End VA: `0x18023e9ec`
- Instructions: 5
- Top mnemonics: `{'pop': 2, 'add': 1, 'ret': 1, 'nop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023e9c9`

---

## Cluster #528: 1 functions (0.03%, cumul 96.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, ja`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023e9f0` (382 B)

- End VA: `0x18023eb6e`
- Instructions: 101
- Top mnemonics: `{'mov': 39, 'cmp': 10, 'ja': 8, 'sub': 7, 'lea': 7, 'add': 7, 'push': 5, 'pop': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023e9f0`

---

## Cluster #529: 1 functions (0.03%, cumul 96.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023eb70` (146 B)

- End VA: `0x18023ec02`
- Instructions: 43
- Top mnemonics: `{'mov': 19, 'sub': 3, 'cmp': 3, 'add': 3, 'call': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18023eb70`

---

## Cluster #530: 1 functions (0.03%, cumul 96.82%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> cmp`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x18023f0a0` (19 B)

- End VA: `0x18023f0b3`
- Instructions: 5
- Top mnemonics: `{'push': 1, 'sub': 1, 'mov': 1, 'cmp': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023f0a0`

---

## Cluster #531: 1 functions (0.03%, cumul 96.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> movabs`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023f0b3` (330 B)

- End VA: `0x18023f1fd`
- Instructions: 79
- Top mnemonics: `{'imul': 20, 'mov': 16, 'add': 13, 'rol': 12, 'movabs': 6, 'xor': 4, 'sub': 3, 'lea': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x60ea27eeadc0b5d6, 0xc2b2ae3d27d4eb4f, 0x61c8864e7a143579, 0x9e3779b185ebca87, 0x7a1435883d4d519d`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f0b3`

---

## Cluster #532: 1 functions (0.03%, cumul 96.89%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> add -> mov`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023f1fd` (41 B)

- End VA: `0x18023f226`
- Instructions: 10
- Top mnemonics: `{'mov': 4, 'add': 3, 'movabs': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x27d4eb2f165667c5`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f1fd`

---

## Cluster #533: 1 functions (0.03%, cumul 96.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023f290` (80 B)

- End VA: `0x18023f2e0`
- Instructions: 27
- Top mnemonics: `{'mov': 6, 'add': 5, 'push': 3, 'pop': 3, 'lea': 2, 'sub': 1, 'test': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023f290`

---

## Cluster #534: 1 functions (0.03%, cumul 96.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> movabs -> mov -> movabs`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18023f2e0` (343 B)

- End VA: `0x18023f437`
- Instructions: 84
- Top mnemonics: `{'mov': 28, 'imul': 16, 'add': 12, 'rol': 8, 'lea': 5, 'cmp': 3, 'movabs': 2, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xc2b2ae3d27d4eb4f, 0x9e3779b185ebca87`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f2e0`

---

## Cluster #535: 1 functions (0.03%, cumul 96.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> sub -> call`
- **Top mnemonics**: `pop, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023f437` (34 B)

- End VA: `0x18023f459`
- Instructions: 13
- Top mnemonics: `{'mov': 4, 'pop': 3, 'sub': 2, 'call': 1, 'xor': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023f437`

---

## Cluster #536: 1 functions (0.03%, cumul 97.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `imul`

### Representative function: `0x18023f460` (59 B)

- End VA: `0x18023f49b`
- Instructions: 14
- Top mnemonics: `{'mov': 8, 'push': 1, 'sub': 1, 'cmp': 1, 'jb': 1, 'movabs': 1, 'imul': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xc2b2ae3d27d4eb4f`
- Callers: 1

### All 1 VAs in cluster:

`0x18023f460`

---

## Cluster #537: 1 functions (0.03%, cumul 97.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> imul -> mov`
- **Top mnemonics**: `imul, rol`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023f49b` (170 B)

- End VA: `0x18023f545`
- Instructions: 41
- Top mnemonics: `{'imul': 11, 'rol': 8, 'mov': 7, 'xor': 4, 'add': 3, 'movabs': 3, 'sub': 3, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x9e3779b185ebca87, 0x7a1435883d4d519d, 0x85ebca77c2b2ae63`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f49b`

---

## Cluster #538: 1 functions (0.03%, cumul 97.10%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> add -> lea`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023f545` (42 B)

- End VA: `0x18023f56f`
- Instructions: 10
- Top mnemonics: `{'add': 3, 'mov': 2, 'movabs': 1, 'lea': 1, 'xor': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x27d4eb2f165667c5`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f545`

---

## Cluster #539: 1 functions (0.03%, cumul 97.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> movabs -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023f570` (248 B)

- End VA: `0x18023f668`
- Instructions: 60
- Top mnemonics: `{'imul': 10, 'mov': 9, 'xor': 6, 'movabs': 5, 'shr': 4, 'add': 4, 'rol': 4, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xc2b2ae3d27d4eb4f, 0x9e3779b185ebca87, 0x7a1435883d4d519d, 0x165667b19e3779f9, 0x27d4eb2f165667c5`
- Callers: 0

### All 1 VAs in cluster:

`0x18023f570`

---

## Cluster #540: 1 functions (0.03%, cumul 97.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `lea`

### Representative function: `0x18023f670` (329 B)

- End VA: `0x18023f7b9`
- Instructions: 82
- Top mnemonics: `{'mov': 32, 'pop': 10, 'call': 7, 'push': 5, 'lea': 5, 'add': 4, 'cmp': 3, 'sub': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x18023f670`

---

## Cluster #541: 1 functions (0.03%, cumul 97.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> dec -> mov -> mov`
- **Top mnemonics**: `lea, movdqu`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18023f7b9` (431 B)

- End VA: `0x18023f968`
- Instructions: 97
- Top mnemonics: `{'mov': 29, 'lea': 12, 'movdqu': 12, 'cmp': 5, 'pop': 5, 'call': 4, 'add': 4, 'paddd': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023f7b9`

---

## Cluster #542: 1 functions (0.03%, cumul 97.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18023f970` (112 B)

- End VA: `0x18023f9e0`
- Instructions: 29
- Top mnemonics: `{'mov': 9, 'sub': 2, 'xor': 2, 'nop': 2, 'inc': 2, 'add': 2, 'push': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023f970`

---

## Cluster #543: 1 functions (0.03%, cumul 97.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x18023fb80` (82 B)

- End VA: `0x18023fbd2`
- Instructions: 20
- Top mnemonics: `{'mov': 8, 'push': 3, 'cmp': 2, 'sub': 1, 'xor': 1, 'shl': 1, 'jb': 1, 'jl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x18023fb80`

---

## Cluster #544: 1 functions (0.03%, cumul 97.30%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movq -> xorps`
- **Top mnemonics**: `movaps, pmovzxdq, vpmullq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movq`

### Representative function: `0x18023fbd2` (167 B)

- End VA: `0x18023fc79`
- Instructions: 37
- Top mnemonics: `{'movaps': 4, 'pmovzxdq': 4, 'vpmullq': 4, 'paddq': 4, 'mov': 2, 'movq': 2, 'xorps': 2, 'punpcklqdq': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023fbd2`

---

## Cluster #545: 1 functions (0.03%, cumul 97.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jae -> mov`
- **Top mnemonics**: `cmp, jae`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sub`

### Representative function: `0x18023fc79` (25 B)

- End VA: `0x18023fc92`
- Instructions: 6
- Top mnemonics: `{'mov': 3, 'cmp': 1, 'jae': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023fc79`

---

## Cluster #546: 1 functions (0.03%, cumul 97.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jb`
- **Top mnemonics**: `cmp, jb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x18023fc92` (22 B)

- End VA: `0x18023fca8`
- Instructions: 4
- Top mnemonics: `{'mov': 2, 'cmp': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18023fc92`

---

## Cluster #547: 1 functions (0.03%, cumul 97.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> lea`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x18023fca8` (122 B)

- End VA: `0x18023fd22`
- Instructions: 36
- Top mnemonics: `{'mov': 10, 'sub': 6, 'lea': 4, 'imul': 4, 'neg': 2, 'cmovs': 2, 'add': 2, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023fca8`

---

## Cluster #548: 1 functions (0.03%, cumul 97.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> imul -> imul`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18023fd22` (47 B)

- End VA: `0x18023fd51`
- Instructions: 13
- Top mnemonics: `{'mov': 4, 'imul': 2, 'add': 2, 'sub': 1, 'neg': 1, 'cmovs': 1, 'lea': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023fd22`

---

## Cluster #549: 1 functions (0.03%, cumul 97.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023fd70` (114 B)

- End VA: `0x18023fde2`
- Instructions: 28
- Top mnemonics: `{'mov': 12, 'push': 5, 'cmp': 3, 'xor': 2, 'jmp': 2, 'sub': 1, 'jne': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x18023fd70`

---

## Cluster #550: 1 functions (0.03%, cumul 97.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jge`
- **Top mnemonics**: `cmp, jb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18023fde2` (119 B)

- End VA: `0x18023fe59`
- Instructions: 26
- Top mnemonics: `{'mov': 6, 'cmp': 6, 'jb': 3, 'shr': 2, 'jge': 1, 'je': 1, 'sub': 1, 'movsxd': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023fde2`

---

## Cluster #551: 1 functions (0.03%, cumul 97.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> je`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ja`

### Representative function: `0x18023fe59` (490 B)

- End VA: `0x180240043`
- Instructions: 131
- Top mnemonics: `{'mov': 47, 'lea': 12, 'cmp': 9, 'add': 8, 'shl': 8, 'je': 5, 'sub': 5, 'shr': 5}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18023fe59`

---

## Cluster #552: 1 functions (0.03%, cumul 97.58%)

- **Size bucket**: ?
- **Prologue**: `cmp -> ja -> mov -> mov`
- **Top mnemonics**: `cmp, ja`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180240043` (58 B)

- End VA: `0x18024007d`
- Instructions: 15
- Top mnemonics: `{'mov': 8, 'cmp': 2, 'ja': 2, 'jmp': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180240043`

---

## Cluster #553: 1 functions (0.03%, cumul 97.62%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `je, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802400a0` (105 B)

- End VA: `0x180240109`
- Instructions: 32
- Top mnemonics: `{'mov': 8, 'pop': 6, 'je': 4, 'push': 3, 'sub': 3, 'add': 2, 'ret': 2, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x1802400a0`

---

## Cluster #554: 1 functions (0.03%, cumul 97.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180240109` (235 B)

- End VA: `0x1802401f4`
- Instructions: 56
- Top mnemonics: `{'mov': 37, 'cmp': 5, 'call': 4, 'dec': 2, 'ja': 2, 'movzx': 1, 'jbe': 1, 'xor': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180240109`

---

## Cluster #555: 1 functions (0.03%, cumul 97.68%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802401f4` (160 B)

- End VA: `0x180240294`
- Instructions: 45
- Top mnemonics: `{'mov': 14, 'pop': 12, 'add': 4, 'ret': 4, 'movzx': 2, 'call': 2, 'cmp': 2, 'ja': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802401f4`

---

## Cluster #556: 1 functions (0.03%, cumul 97.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> movzx`
- **Top mnemonics**: `lea, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802402b0` (212 B)

- End VA: `0x180240384`
- Instructions: 62
- Top mnemonics: `{'mov': 22, 'shl': 6, 'lea': 5, 'add': 3, 'cmp': 3, 'shr': 3, 'movzx': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x1802402b0`

---

## Cluster #557: 1 functions (0.03%, cumul 97.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> lea`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180240390` (94 B)

- End VA: `0x1802403ee`
- Instructions: 26
- Top mnemonics: `{'mov': 10, 'add': 3, 'sub': 2, 'jne': 2, 'lea': 1, 'xor': 1, 'inc': 1, 'movsx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x180240390`

---

## Cluster #558: 1 functions (0.03%, cumul 97.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802403f0` (55 B)

- End VA: `0x180240427`
- Instructions: 16
- Top mnemonics: `{'mov': 5, 'push': 2, 'add': 2, 'pop': 2, 'sub': 1, 'lea': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802403f0`

---

## Cluster #559: 1 functions (0.03%, cumul 97.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> lea`
- **Top mnemonics**: `lea, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ja`

### Representative function: `0x180240427` (1772 B)

- End VA: `0x180240b13`
- Instructions: 434
- Top mnemonics: `{'mov': 158, 'lea': 39, 'shr': 31, 'shl': 30, 'add': 30, 'movzx': 29, 'and': 25, 'cmp': 18}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180240427`

---

## Cluster #560: 1 functions (0.03%, cumul 97.86%)

- **Size bucket**: ?
- **Prologue**: `and -> cmp -> jae -> test`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180240b13` (50 B)

- End VA: `0x180240b45`
- Instructions: 15
- Top mnemonics: `{'test': 2, 'mov': 2, 'pop': 2, 'and': 1, 'cmp': 1, 'jae': 1, 'setne': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180240b13`

---

## Cluster #561: 1 functions (0.03%, cumul 97.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180240b50` (178 B)

- End VA: `0x180240c02`
- Instructions: 53
- Top mnemonics: `{'mov': 19, 'add': 5, 'cmp': 4, 'sub': 3, 'lea': 3, 'shl': 3, 'seta': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180240b50`

---

## Cluster #562: 1 functions (0.03%, cumul 97.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180240c90` (914 B)

- End VA: `0x180241022`
- Instructions: 235
- Top mnemonics: `{'mov': 83, 'cmp': 28, 'lea': 17, 'add': 11, 'sub': 9, 'jmp': 9, 'shl': 9, 'jne': 8}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180240c90`

---

## Cluster #563: 1 functions (0.03%, cumul 97.96%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> cmp`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x1802410d0` (100 B)

- End VA: `0x180241134`
- Instructions: 24
- Top mnemonics: `{'mov': 12, 'cmp': 2, 'add': 2, 'lea': 2, 'push': 1, 'sub': 1, 'jne': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x1802410d0`

---

## Cluster #564: 1 functions (0.03%, cumul 98.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `imul, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180241134` (398 B)

- End VA: `0x1802412c2`
- Instructions: 102
- Top mnemonics: `{'mov': 32, 'sub': 11, 'imul': 10, 'je': 9, 'movabs': 8, 'jmp': 8, 'cmp': 5, 'lea': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000`
- Callers: 0

### All 1 VAs in cluster:

`0x180241134`

---

## Cluster #565: 1 functions (0.03%, cumul 98.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x180241440` (76 B)

- End VA: `0x18024148c`
- Instructions: 21
- Top mnemonics: `{'mov': 9, 'push': 6, 'lea': 2, 'sub': 1, 'add': 1, 'cmp': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180241440`

---

## Cluster #566: 1 functions (0.03%, cumul 98.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180248e20` (863 B)

- End VA: `0x18024917f`
- Instructions: 216
- Top mnemonics: `{'mov': 73, 'sub': 16, 'movabs': 15, 'imul': 12, 'cmp': 11, 'jmp': 11, 'je': 10, 'push': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbfa56300, 0xcf1bbcdcb7a56463`
- Callers: 3

### All 1 VAs in cluster:

`0x180248e20`

---

## Cluster #567: 1 functions (0.03%, cumul 98.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802507a0` (483 B)

- End VA: `0x180250983`
- Instructions: 127
- Top mnemonics: `{'mov': 47, 'sub': 11, 'movabs': 10, 'imul': 10, 'jmp': 9, 'je': 8, 'push': 6, 'pop': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbfa56300, 0xcf1bbcdcbb000000, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbf9b0000`
- Callers: 1

### All 1 VAs in cluster:

`0x1802507a0`

---

## Cluster #568: 1 functions (0.03%, cumul 98.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x180250990` (106 B)

- End VA: `0x1802509fa`
- Instructions: 32
- Top mnemonics: `{'mov': 15, 'push': 5, 'cmp': 4, 'jae': 2, 'cmovb': 2, 'jmp': 1, 'shl': 1, 'dec': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180250990`

---

## Cluster #569: 1 functions (0.03%, cumul 98.17%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1802509fa` (281 B)

- End VA: `0x180250b13`
- Instructions: 73
- Top mnemonics: `{'mov': 23, 'movabs': 6, 'sub': 5, 'imul': 5, 'xor': 5, 'lea': 4, 'je': 4, 'jmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000, 0xcf1bbcdcb7a56463`
- Callers: 0

### All 1 VAs in cluster:

`0x1802509fa`

---

## Cluster #570: 1 functions (0.03%, cumul 98.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180250b30` (902 B)

- End VA: `0x180250eb6`
- Instructions: 258
- Top mnemonics: `{'mov': 85, 'sub': 23, 'cmp': 19, 'lea': 13, 'je': 12, 'imul': 10, 'movabs': 9, 'jmp': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcbb000000, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcb7a56463, 0xcf1bbcdcbb000000`
- Callers: 1

### All 1 VAs in cluster:

`0x180250b30`

---

## Cluster #571: 1 functions (0.03%, cumul 98.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `dec, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x180261560` (76 B)

- End VA: `0x1802615ac`
- Instructions: 22
- Top mnemonics: `{'mov': 11, 'push': 5, 'dec': 2, 'sub': 1, 'shl': 1, 'cmp': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x180261560`

---

## Cluster #572: 1 functions (0.03%, cumul 98.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180261a20` (367 B)

- End VA: `0x180261b8f`
- Instructions: 89
- Top mnemonics: `{'mov': 45, 'sub': 11, 'je': 5, 'imul': 5, 'push': 4, 'movabs': 4, 'jmp': 4, 'cmp': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000`
- Callers: 1

### All 1 VAs in cluster:

`0x180261a20`

---

## Cluster #573: 1 functions (0.03%, cumul 98.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180261b8f` (332 B)

- End VA: `0x180261cdb`
- Instructions: 83
- Top mnemonics: `{'mov': 31, 'lea': 10, 'cmp': 8, 'add': 8, 'sub': 5, 'pop': 4, 'jbe': 2, 'cmovb': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180261b8f`

---

## Cluster #574: 1 functions (0.03%, cumul 98.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> movzx -> cmp -> jbe`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180261cdb` (96 B)

- End VA: `0x180261d3b`
- Instructions: 22
- Top mnemonics: `{'mov': 13, 'cmp': 2, 'jmp': 2, 'movzx': 1, 'jbe': 1, 'jae': 1, 'add': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180261cdb`

---

## Cluster #575: 1 functions (0.03%, cumul 98.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180273550` (640 B)

- End VA: `0x1802737d0`
- Instructions: 189
- Top mnemonics: `{'mov': 67, 'cmp': 20, 'add': 12, 'sub': 10, 'push': 8, 'pop': 8, 'jne': 7, 'lea': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x180273550`

---

## Cluster #576: 1 functions (0.03%, cumul 98.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802764f0` (106 B)

- End VA: `0x18027655a`
- Instructions: 30
- Top mnemonics: `{'mov': 14, 'add': 3, 'sub': 2, 'cmp': 2, 'call': 2, 'lea': 2, 'push': 1, 'cmovb': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802764f0`

---

## Cluster #577: 1 functions (0.03%, cumul 98.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> nop -> mov`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180276595` (56 B)

- End VA: `0x1802765cd`
- Instructions: 17
- Top mnemonics: `{'mov': 9, 'add': 2, 'xor': 1, 'nop': 1, 'call': 1, 'cmp': 1, 'jb': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180276595`

---

## Cluster #578: 1 functions (0.03%, cumul 98.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802766b0` (210 B)

- End VA: `0x180276782`
- Instructions: 61
- Top mnemonics: `{'mov': 26, 'push': 5, 'cmp': 5, 'pop': 5, 'jne': 4, 'call': 4, 'sub': 3, 'xor': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802766b0`

---

## Cluster #579: 1 functions (0.03%, cumul 98.51%)

- **Size bucket**: ?
- **Prologue**: `sub -> xor -> mov -> mov`
- **Top mnemonics**: `cmp, paddd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x180276830` (123 B)

- End VA: `0x1802768ab`
- Instructions: 34
- Top mnemonics: `{'mov': 7, 'paddd': 5, 'cmp': 4, 'jb': 3, 'sub': 2, 'xorps': 2, 'movdqu': 2, 'movdqa': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180276830`

---

## Cluster #580: 1 functions (0.03%, cumul 98.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> nop -> nop`
- **Top mnemonics**: `add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x1802768ab` (48 B)

- End VA: `0x1802768db`
- Instructions: 12
- Top mnemonics: `{'add': 3, 'mov': 2, 'nop': 2, 'cmp': 2, 'lea': 1, 'jb': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802768ab`

---

## Cluster #581: 1 functions (0.03%, cumul 98.58%)

- **Size bucket**: ?
- **Prologue**: `add -> lea -> add -> add`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802768db` (24 B)

- End VA: `0x1802768f3`
- Instructions: 8
- Top mnemonics: `{'add': 4, 'ret': 2, 'lea': 1, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1802768db`

---

## Cluster #582: 1 functions (0.03%, cumul 98.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, paddd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180276900` (335 B)

- End VA: `0x180276a4f`
- Instructions: 100
- Top mnemonics: `{'mov': 30, 'lea': 8, 'paddd': 7, 'add': 7, 'cmp': 6, 'shr': 5, 'movdqa': 5, 'sub': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x180276900`

---

## Cluster #583: 1 functions (0.03%, cumul 98.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180276a50` (82 B)

- End VA: `0x180276aa2`
- Instructions: 22
- Top mnemonics: `{'mov': 8, 'cmp': 4, 'push': 3, 'jne': 2, 'lea': 1, 'sub': 1, 'xor': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180276a50`

---

## Cluster #584: 1 functions (0.03%, cumul 98.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180276aa2` (106 B)

- End VA: `0x180276b0c`
- Instructions: 26
- Top mnemonics: `{'mov': 15, 'add': 2, 'nop': 1, 'call': 1, 'test': 1, 'je': 1, 'sub': 1, 'shl': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180276aa2`

---

## Cluster #585: 1 functions (0.03%, cumul 98.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> add -> movzx`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180276b0c` (2262 B)

- End VA: `0x1802773e2`
- Instructions: 644
- Top mnemonics: `{'mov': 293, 'add': 78, 'test': 38, 'je': 38, 'shl': 38, 'lea': 37, 'sub': 36, 'shr': 35}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180276b0c`

---

## Cluster #586: 1 functions (0.03%, cumul 98.76%)

- **Size bucket**: ?
- **Prologue**: `movaps -> movdqa -> cmp -> je`
- **Top mnemonics**: `movups, paddd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `nop`

### Representative function: `0x1802773e2` (846 B)

- End VA: `0x180277730`
- Instructions: 183
- Top mnemonics: `{'mov': 59, 'movups': 31, 'paddd': 12, 'cmp': 9, 'add': 8, 'movdqa': 7, 'lea': 6, 'movdqu': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802773e2`

---

## Cluster #587: 1 functions (0.03%, cumul 98.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> inc -> mov`
- **Top mnemonics**: `call, paddd`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180277730` (677 B)

- End VA: `0x1802779d5`
- Instructions: 123
- Top mnemonics: `{'mov': 88, 'paddd': 5, 'call': 4, 'cmp': 3, 'movdqa': 3, 'pop': 3, 'xorps': 2, 'nop': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180277730`

---

## Cluster #588: 1 functions (0.03%, cumul 98.83%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> mov -> jne`
- **Top mnemonics**: `add, shl`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802779e0` (177 B)

- End VA: `0x180277a91`
- Instructions: 55
- Top mnemonics: `{'add': 9, 'mov': 7, 'shl': 7, 'bsr': 5, 'ret': 4, 'cmp': 3, 'sub': 2, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x1802779e0`

---

## Cluster #589: 1 functions (0.03%, cumul 98.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> mov -> mov`
- **Top mnemonics**: `add, inc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180277aa0` (181 B)

- End VA: `0x180277b55`
- Instructions: 52
- Top mnemonics: `{'mov': 16, 'inc': 8, 'add': 5, 'cmp': 3, 'movzx': 3, 'lea': 3, 'bsr': 3, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x180277aa0`

---

## Cluster #590: 1 functions (0.03%, cumul 98.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180277b60` (1143 B)

- End VA: `0x180277fd7`
- Instructions: 291
- Top mnemonics: `{'mov': 107, 'cmp': 29, 'add': 24, 'lea': 19, 'sub': 16, 'jmp': 11, 'je': 9, 'push': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcf1bbcdcb7a56463, 0xcf1bbcdcbfa56300, 0xcf1bbcdcbf9b0000, 0xcf1bbcdcbb000000`
- Callers: 13

### All 1 VAs in cluster:

`0x180277b60`

---

## Cluster #591: 1 functions (0.03%, cumul 98.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180277fe0` (84 B)

- End VA: `0x180278034`
- Instructions: 26
- Top mnemonics: `{'mov': 11, 'push': 4, 'pop': 4, 'sub': 1, 'xor': 1, 'lea': 1, 'cmp': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180277fe0`

---

## Cluster #592: 1 functions (0.03%, cumul 98.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> sub -> lea -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027de90` (188 B)

- End VA: `0x18027df4c`
- Instructions: 41
- Top mnemonics: `{'mov': 18, 'lea': 13, 'cmp': 2, 'add': 2, 'sub': 1, 'jae': 1, 'cmovb': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x18027de90`

---

## Cluster #593: 1 functions (0.03%, cumul 99.00%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> add`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027df50` (128 B)

- End VA: `0x18027dfd0`
- Instructions: 36
- Top mnemonics: `{'mov': 12, 'lea': 4, 'add': 3, 'cmp': 3, 'sub': 2, 'je': 2, 'movsd': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x18027df50`

---

## Cluster #594: 1 functions (0.03%, cumul 99.03%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x18027dfd0` (44 B)

- End VA: `0x18027dffc`
- Instructions: 12
- Top mnemonics: `{'mov': 5, 'push': 1, 'sub': 1, 'test': 1, 'je': 1, 'cmp': 1, 'jae': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x18027dfd0`

---

## Cluster #595: 1 functions (0.03%, cumul 99.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> movsd`
- **Top mnemonics**: `cmp, movsd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18027dffc` (106 B)

- End VA: `0x18027e066`
- Instructions: 28
- Top mnemonics: `{'mov': 11, 'movsd': 2, 'cmp': 2, 'sub': 2, 'jmp': 2, 'add': 2, 'lea': 1, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18027dffc`

---

## Cluster #596: 1 functions (0.03%, cumul 99.10%)

- **Size bucket**: ?
- **Prologue**: `lea -> mov -> lea -> mov`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18027e066` (34 B)

- End VA: `0x18027e088`
- Instructions: 12
- Top mnemonics: `{'mov': 5, 'lea': 3, 'jmp': 2, 'cmp': 1, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18027e066`

---

## Cluster #597: 1 functions (0.03%, cumul 99.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> pop -> ret`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18027e088` (14 B)

- End VA: `0x18027e096`
- Instructions: 4
- Top mnemonics: `{'mov': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18027e088`

---

## Cluster #598: 1 functions (0.03%, cumul 99.17%)

- **Size bucket**: ?
- **Prologue**: `movaps -> movsd -> nop -> nop`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `movaps`

### Representative function: `0x18027e1d7` (3238 B)

- End VA: `0x18027ee7d`
- Instructions: 854
- Top mnemonics: `{'mov': 298, 'lea': 73, 'cmp': 72, 'add': 46, 'jmp': 35, 'bsr': 28, 'sub': 26, 'inc': 25}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18027e1d7`

---

## Cluster #599: 1 functions (0.03%, cumul 99.21%)

- **Size bucket**: ?
- **Prologue**: `movaps -> movsd -> mov -> lea`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `movaps`

### Representative function: `0x18027efd5` (4526 B)

- End VA: `0x180280183`
- Instructions: 1214
- Top mnemonics: `{'mov': 415, 'cmp': 91, 'lea': 90, 'add': 74, 'shl': 58, 'jmp': 48, 'sub': 46, 'bsr': 44}`
- Direct calls: 11
- Indirect calls: 2
- IAT refs: []
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18027efd5`

---

## Cluster #600: 1 functions (0.03%, cumul 99.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802804b0` (536 B)

- End VA: `0x1802806c8`
- Instructions: 152
- Top mnemonics: `{'mov': 58, 'cmp': 13, 'sub': 12, 'lea': 10, 'add': 8, 'push': 7, 'pop': 7, 'jae': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1802804b0`

---

## Cluster #601: 1 functions (0.03%, cumul 99.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1802806d0` (1186 B)

- End VA: `0x180280b72`
- Instructions: 317
- Top mnemonics: `{'mov': 124, 'cmp': 29, 'sub': 20, 'lea': 18, 'add': 14, 'jmp': 11, 'xor': 11, 'call': 9}`
- Direct calls: 6
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1802806d0`

---

## Cluster #602: 1 functions (0.03%, cumul 99.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x180280d20` (374 B)

- End VA: `0x180280e96`
- Instructions: 91
- Top mnemonics: `{'mov': 46, 'push': 5, 'cmp': 5, 'lea': 5, 'pop': 5, 'shl': 4, 'sub': 3, 'add': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180280d20`

---

## Cluster #603: 1 functions (0.03%, cumul 99.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> add`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180281a28` (504 B)

- End VA: `0x180281c20`
- Instructions: 113
- Top mnemonics: `{'mov': 45, 'cmp': 10, 'add': 9, 'lea': 9, 'sub': 6, 'je': 5, 'jmp': 5, 'test': 4}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180281a28`

---

## Cluster #604: 1 functions (0.03%, cumul 99.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180281c40` (44 B)

- End VA: `0x180281c6c`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'push': 4, 'pop': 4, 'sub': 1, 'test': 1, 'jne': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180281c40`

---

## Cluster #605: 1 functions (0.03%, cumul 99.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> lea`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `je`

### Representative function: `0x180281c6c` (784 B)

- End VA: `0x180281f7c`
- Instructions: 177
- Top mnemonics: `{'mov': 68, 'cmp': 21, 'lea': 19, 'add': 13, 'call': 9, 'ja': 7, 'movzx': 7, 'jmp': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180281c6c`

---

## Cluster #606: 1 functions (0.03%, cumul 99.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> lea -> mov`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180281f7c` (35 B)

- End VA: `0x180281f9f`
- Instructions: 10
- Top mnemonics: `{'pop': 4, 'mov': 2, 'add': 2, 'lea': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180281f7c`

---

## Cluster #607: 1 functions (0.03%, cumul 99.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x180284f60` (43 B)

- End VA: `0x180284f8b`
- Instructions: 12
- Top mnemonics: `{'mov': 7, 'push': 2, 'sub': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180284f60`

---

## Cluster #608: 1 functions (0.03%, cumul 99.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180284f8b` (532 B)

- End VA: `0x18028519f`
- Instructions: 142
- Top mnemonics: `{'mov': 82, 'shr': 24, 'movzx': 9, 'add': 4, 'movups': 4, 'nop': 3, 'or': 2, 'test': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180284f8b`

---

## Cluster #609: 1 functions (0.03%, cumul 99.55%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> ret`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18028519f` (12 B)

- End VA: `0x1802851ab`
- Instructions: 4
- Top mnemonics: `{'pop': 2, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x18028519f`

---

## Cluster #610: 1 functions (0.03%, cumul 99.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180290f11` (402 B)

- End VA: `0x1802910a3`
- Instructions: 120
- Top mnemonics: `{'mov': 36, 'lea': 11, 'movzx': 7, 'add': 7, 'cmp': 6, 'pop': 6, 'sub': 5, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 0

### All 1 VAs in cluster:

`0x180290f11`

---

## Cluster #611: 1 functions (0.03%, cumul 99.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> test -> je`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1802910a3` (95 B)

- End VA: `0x180291102`
- Instructions: 31
- Top mnemonics: `{'mov': 6, 'cmp': 5, 'add': 3, 'test': 2, 'je': 2, 'nop': 2, 'and': 2, 'inc': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1802910a3`

---

## Cluster #612: 1 functions (0.03%, cumul 99.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `lea, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x180291120` (351 B)

- End VA: `0x18029127f`
- Instructions: 88
- Top mnemonics: `{'mov': 26, 'pop': 14, 'lea': 11, 'push': 7, 'cmp': 6, 'sub': 5, 'add': 5, 'ja': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180291120`

---

## Cluster #613: 1 functions (0.03%, cumul 99.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> je -> cmp -> jb`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x18029127f` (2613 B)

- End VA: `0x180291cb4`
- Instructions: 768
- Top mnemonics: `{'mov': 203, 'cmp': 68, 'sub': 68, 'shr': 64, 'lea': 50, 'movzx': 45, 'jmp': 40, 'add': 37}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18029127f`

---

## Cluster #614: 1 functions (0.03%, cumul 99.72%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> pop`
- **Top mnemonics**: `add, pop, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sbb`

### Representative function: `0x180291cb4` (64 B)

- End VA: `0x180291cf4`
- Instructions: 26
- Top mnemonics: `{'pop': 7, 'add': 5, 'sub': 5, 'sbb': 3, 'adc': 3, 'ret': 1, 'nop': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180291cb4`

---

## Cluster #615: 1 functions (0.03%, cumul 99.76%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> movzx`
- **Top mnemonics**: `cmp, je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180291d10` (103 B)

- End VA: `0x180291d77`
- Instructions: 31
- Top mnemonics: `{'test': 4, 'je': 3, 'cmp': 3, 'jne': 3, 'movabs': 2, 'lea': 2, 'and': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8080808080808080, 0xfefefefefefefeff`
- Callers: 0

### All 1 VAs in cluster:

`0x180291d10`

---

## Cluster #616: 1 functions (0.03%, cumul 99.79%)

- **Size bucket**: ?
- **Prologue**: `movzx -> imul -> movd -> pshufd`
- **Top mnemonics**: `cmp, je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180291d90` (144 B)

- End VA: `0x180291e20`
- Instructions: 45
- Top mnemonics: `{'cmp': 5, 'je': 4, 'sub': 4, 'add': 4, 'jne': 4, 'jb': 2, 'inc': 2, 'movdqa': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x180291d90`

---

## Cluster #617: 1 functions (0.03%, cumul 99.83%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jb -> test`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180291e30` (199 B)

- End VA: `0x180291ef7`
- Instructions: 69
- Top mnemonics: `{'jne': 12, 'mov': 10, 'cmp': 9, 'add': 5, 'je': 4, 'dec': 4, 'sbb': 4, 'test': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 48

### All 1 VAs in cluster:

`0x180291e30`

---

## Cluster #618: 1 functions (0.03%, cumul 99.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movdqu, vmovdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180291f30` (1645 B)

- End VA: `0x18029259d`
- Instructions: 342
- Top mnemonics: `{'mov': 62, 'vmovdqu': 43, 'movdqu': 30, 'ret': 21, 'movups': 17, 'cmp': 16, 'movzx': 16, 'sub': 15}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1345

### All 1 VAs in cluster:

`0x180291f30`

---

## Cluster #619: 1 functions (0.03%, cumul 99.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `push, rep stosb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802925c0` (16 B)

- End VA: `0x1802925d0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'rep stosb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1802925c0`

---

## Cluster #620: 1 functions (0.03%, cumul 99.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> movzx`
- **Top mnemonics**: `cmp, vmovntdq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1802925d0` (904 B)

- End VA: `0x180292958`
- Instructions: 176
- Top mnemonics: `{'mov': 31, 'vmovntdq': 15, 'cmp': 12, 'ret': 12, 'movdqu': 11, 'vmovdqu': 11, 'add': 10, 'sub': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 1674

### All 1 VAs in cluster:

`0x1802925d0`

---

## Cluster #621: 1 functions (0.03%, cumul 99.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> neg -> test -> je`
- **Top mnemonics**: `je, lea, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180292970` (168 B)

- End VA: `0x180292a18`
- Instructions: 57
- Top mnemonics: `{'test': 11, 'je': 10, 'lea': 8, 'ret': 8, 'mov': 5, 'shr': 3, 'jne': 2, 'movabs': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x7efefefefefefeff, 0x8101010101010100`
- Callers: 88

### All 1 VAs in cluster:

`0x180292970`

---

## Cluster #622: 1 functions (0.03%, cumul 100.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> lea -> call`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1803e1602` (95 B)

- End VA: `0x1803e1661`
- Instructions: 15
- Top mnemonics: `{'mov': 4, 'call': 3, 'lea': 3, 'jmp': 2, 'movabs': 1, 'and': 1, 'sub': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xba08144748a1f8be`
- Callers: 0

### All 1 VAs in cluster:

`0x1803e1602`

---

