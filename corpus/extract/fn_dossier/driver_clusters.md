# driver — function cluster dossier

**5602 functions analyzed, grouped into 462 behavioral clusters.**

Clustering key = (size bucket, first-4-mnemonic prologue, top-3 non-trivial mnemonics, call-pattern bucket, terminal).

---

## Cluster #1: 3374 functions (60.23%, cumul 60.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `jmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14038f750` (72 B)

- End VA: `0x14038f798`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'jmp': 3, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3374 VAs in cluster:

`0x14038f750, 0x1404082fc, 0x14043f08f, 0x140452526, 0x14048077b, 0x140465329, 0x14039fc28, 0x1403a00e3, 0x1403bafed, 0x1403c3275, 0x1403c9d4d, 0x1403cd9af, 0x1403d43eb, 0x1403f185c, 0x1403fabc7, 0x1403ff052, 0x1404051ec, 0x140408f9b, 0x140417a43, 0x140419f5a, 0x140422e0e, 0x140429008, 0x140440f71, 0x14046219c, 0x14046c804, 0x140471483, 0x140477a95, 0x14048736c, 0x140488854, 0x140488899, 0x14038d7b9, 0x140391ce5, 0x14039360a, 0x1403aae45, 0x1403bbd64, 0x1403c1af9, 0x1403d2662, 0x1403d63c9, 0x1403d6b7d, 0x1403d8cef, 0x1403db16d, 0x1403f40cb, 0x14040019e, 0x14040b668, 0x14040f6ac, 0x14041a7a5, 0x14042225b, 0x140424241, 0x14042fab6, 0x140431b4a, 0x14043288d, 0x140434e56, 0x140438792, 0x14043fad6, 0x140443b61, 0x140448916, 0x140449c0c, 0x14044cf42, 0x14044d573, 0x14045792b` ... **+3314 more**

---

## Cluster #2: 618 functions (11.03%, cumul 71.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> lea -> call`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1403914b5` (108 B)

- End VA: `0x140391521`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'lea': 4, 'call': 3, 'jmp': 3, 'and': 1, 'sub': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 618 VAs in cluster:

`0x1403914b5, 0x1403a8bf3, 0x1403bc3a3, 0x1403e3cfc, 0x1403e4ebb, 0x1403e7df8, 0x1403f5e84, 0x1403fc640, 0x14041199f, 0x14041a7e2, 0x14041f74a, 0x14042a5c8, 0x14042f935, 0x1404338af, 0x140437933, 0x140437f66, 0x14043dc4c, 0x14044ff3d, 0x14045fd76, 0x1404606ab, 0x140468f90, 0x14046d828, 0x14046edb0, 0x140488043, 0x14048fae2, 0x14038ea3a, 0x14038ee11, 0x14039102b, 0x14039152b, 0x140392a68, 0x14039369e, 0x1403946f8, 0x1403948d2, 0x140396125, 0x1403977cd, 0x1403982ff, 0x140398661, 0x140398bb1, 0x14039b42f, 0x14039c0b1, 0x14039cda4, 0x14039e341, 0x14039ff28, 0x1403a0844, 0x1403a0e67, 0x1403a2b6b, 0x1403a5e35, 0x1403a7091, 0x1403a8a24, 0x1403ab20e, 0x1403ab34c, 0x1403ab4f7, 0x1403ac654, 0x1403ad4c9, 0x1403aeb62, 0x1403b13af, 0x1403b18ad, 0x1403b2b2a, 0x1403b2c33, 0x1403b2e80` ... **+558 more**

---

## Cluster #3: 69 functions (1.23%, cumul 72.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400193c1` (497 B)

- End VA: `0x1400195b2`
- Instructions: 97
- Top mnemonics: `{'mov': 24, 'movabs': 18, 'imul': 17, 'xor': 10, 'neg': 7, 'sub': 6, 'shr': 4, 'push': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb2e1738577e50606, 0x73524af5a24c4736, 0xd3b53ab98123d748, 0x6228b7fa9dd6fb67`
- Callers: 0

### All 69 VAs in cluster:

`0x1400193c1, 0x1400ea023, 0x1400132e2, 0x1401ce78d, 0x1400c53bf, 0x140171b32, 0x1400bdebb, 0x1400be060, 0x1401a44c9, 0x14016faa0, 0x1400ccabd, 0x14018028e, 0x1400cc7f2, 0x1400126a5, 0x1400eae4f, 0x1401b82f1, 0x1401baf58, 0x1401b9172, 0x140077dcb, 0x14003b1ce, 0x140022a36, 0x140026058, 0x1401def68, 0x14008ed48, 0x14017284a, 0x1401dd50a, 0x14000b67c, 0x14000f314, 0x14000f698, 0x14000fc44, 0x140015fa2, 0x1400160fc, 0x1400222fa, 0x140022e7e, 0x14002365e, 0x140023c9c, 0x140023df6, 0x140025608, 0x140025762, 0x140025cb6, 0x140026e82, 0x14003ef16, 0x140055794, 0x1400558ee, 0x140055d2e, 0x14005645c, 0x1400566ca, 0x14008fb58, 0x14008fcb2, 0x1400bd8ca, 0x1400cd16c, 0x1400e023e, 0x1400ffb42, 0x14010e5bc, 0x1401726e4, 0x1401729b0, 0x1401895fc, 0x14018975c, 0x14018a684, 0x1401b8cfa` ... **+9 more**

---

## Cluster #4: 66 functions (1.18%, cumul 73.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140220000` (2705 B)

- End VA: `0x140220a91`
- Instructions: 542
- Top mnemonics: `{'mov': 168, 'movabs': 86, 'imul': 69, 'xor': 57, 'call': 24, 'sub': 17, 'cmp': 16, 'neg': 16}`
- Direct calls: 0
- Indirect calls: 24
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb0701d0aed15c66f, 0xffffffffffff, 0x597e6292c74ca372, 0x8ffef0bcd267eb86`
- Callers: 0

### All 66 VAs in cluster:

`0x140220000, 0x14001f6a4, 0x1401498f1, 0x1401ba6dc, 0x1401c7dc5, 0x14022115d, 0x1401b8417, 0x1400236ec, 0x1400bd356, 0x1401b9df3, 0x14011ab4c, 0x14019f628, 0x1401bb7f5, 0x14010e64a, 0x1400f55f9, 0x1401d75d8, 0x140050d5c, 0x1401bcc48, 0x1401e35a1, 0x1401bd27e, 0x14003f35f, 0x14023d5d4, 0x140119d5e, 0x1400d36de, 0x1401b8903, 0x1401bdc91, 0x140199aa0, 0x14023d92c, 0x14023cbee, 0x14023d306, 0x140055409, 0x14003e312, 0x14018d424, 0x1401bacce, 0x14001c8bb, 0x1400cecb6, 0x14001d9f6, 0x140194587, 0x1401bbe3f, 0x140025d44, 0x14013b412, 0x1400cd1fa, 0x1401bbc0c, 0x140133ca3, 0x140016599, 0x14010f955, 0x14001dc57, 0x14010d100, 0x140246b92, 0x14022f0be, 0x1401ae380, 0x140102f5a, 0x1400c1122, 0x1401b8fad, 0x1401b0104, 0x14000f9c6, 0x1401c75ae, 0x1401c7764, 0x14010deb0, 0x14021d5d8` ... **+6 more**

---

## Cluster #5: 53 functions (0.95%, cumul 74.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401894ed` (67 B)

- End VA: `0x140189530`
- Instructions: 25
- Top mnemonics: `{'push': 8, 'pop': 8, 'mov': 2, 'movaps': 2, 'sub': 1, 'lea': 1, 'nop': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 53 VAs in cluster:

`0x1401894ed, 0x1401cddc3, 0x140139011, 0x1401818bb, 0x140182023, 0x14000f991, 0x14005d275, 0x140084fc2, 0x1400953bb, 0x1400a12ec, 0x1400a164e, 0x1401beac4, 0x140233035, 0x140133523, 0x140021e16, 0x1400dc1e9, 0x14018a586, 0x1401d0242, 0x1401d6364, 0x140061e92, 0x1400dbb7d, 0x140132895, 0x1401d48c1, 0x140235653, 0x140088ab6, 0x1400b5cd0, 0x1400f52ef, 0x14019c457, 0x1401d25f2, 0x1401d5b08, 0x1401d6092, 0x14022e3d6, 0x14022e3fd, 0x14022e424, 0x14022e44b, 0x14022e472, 0x14022e499, 0x1401984dd, 0x14019b1eb, 0x1401c6e3f, 0x1401c6e64, 0x1401d45ce, 0x1401d53af, 0x1401d578b, 0x1400611e8, 0x1400dcc23, 0x1400dde4e, 0x1401d2dc7, 0x1401d3501, 0x14023bcc7, 0x1400585e5, 0x1400dde2c, 0x14014d337`

---

## Cluster #6: 51 functions (0.91%, cumul 75.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401226b2` (256 B)

- End VA: `0x1401227b2`
- Instructions: 67
- Top mnemonics: `{'mov': 15, 'push': 6, 'xor': 6, 'pop': 6, 'imul': 5, 'movabs': 4, 'add': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xfce0f7e84a005b4b, 0xcbc70aec785e510e, 0xaeb7e5b2c1b59d6`
- Callers: 0

### All 51 VAs in cluster:

`0x1401226b2, 0x1400565ee, 0x140015eca, 0x140172772, 0x14000b5aa, 0x14002358c, 0x140025536, 0x14018968a, 0x1400cd09c, 0x1401728e0, 0x1401be60a, 0x140016030, 0x14002296a, 0x140022db2, 0x140023d2a, 0x140025696, 0x140025bea, 0x1400556c8, 0x140055822, 0x140055c62, 0x140056390, 0x14008ec7c, 0x14008fa8c, 0x14008fbe6, 0x1400bd7fe, 0x1400e0172, 0x1400ffa76, 0x14010e4f0, 0x140189530, 0x14018a5b8, 0x1401b8c2e, 0x1401b965a, 0x1401bcaee, 0x1401d9342, 0x1401dd05e, 0x1401dda7a, 0x1401deffe, 0x140247066, 0x14000f24c, 0x14000f5d0, 0x14000fb7c, 0x140022232, 0x140023bd4, 0x140025f90, 0x140026dba, 0x14003ee4e, 0x14017261c, 0x1401dd442, 0x1401de670, 0x1401deea0, 0x140233e7a`

---

## Cluster #7: 51 functions (0.91%, cumul 76.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> movups -> movups`
- **Top mnemonics**: `jmp, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14038e2c1` (61 B)

- End VA: `0x14038e2fe`
- Instructions: 10
- Top mnemonics: `{'mov': 5, 'movups': 2, 'jmp': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 51 VAs in cluster:

`0x14038e2c1, 0x1403a055e, 0x1403ae098, 0x1403b63ad, 0x1403bdb9a, 0x1403e6b9c, 0x1403fba99, 0x14041daf5, 0x140422e53, 0x14042dfc8, 0x1404362b5, 0x140447544, 0x14044a300, 0x140454fff, 0x14046ace6, 0x140478cff, 0x14047c5fb, 0x1403cc271, 0x14039b893, 0x1403a3e92, 0x1403afbfb, 0x1403b8364, 0x1403bc5d9, 0x1403bfc0e, 0x1403cd309, 0x1403da11f, 0x1403f3cd9, 0x140405171, 0x140406992, 0x14040adaa, 0x14040b510, 0x14041b804, 0x14041c03e, 0x14042aa0a, 0x14042f460, 0x1404328ca, 0x14045725b, 0x140458947, 0x14045a31d, 0x14045ff8b, 0x140472fd7, 0x140473164, 0x140473de6, 0x14047787a, 0x1403da070, 0x1403f6e08, 0x140411c23, 0x140447fab, 0x140467527, 0x1404964c4, 0x14049b261`

---

## Cluster #8: 36 functions (0.64%, cumul 77.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140007d00` (335 B)

- End VA: `0x140007e4f`
- Instructions: 101
- Top mnemonics: `{'mov': 30, 'push': 8, 'test': 8, 'movups': 8, 'pop': 8, 'je': 6, 'xor': 5, 'lea': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 36 VAs in cluster:

`0x140007d00, 0x140007300, 0x140007440, 0x140007580, 0x1400076c0, 0x140007800, 0x140007940, 0x140007a80, 0x1400013d0, 0x140006e10, 0x140007030, 0x140001200, 0x140003f40, 0x140002ec0, 0x140003b70, 0x140001a70, 0x140004050, 0x1400012f0, 0x140002be0, 0x1400015a0, 0x140001990, 0x1400033e0, 0x140003570, 0x140001800, 0x140001e30, 0x1400025d0, 0x1400026a0, 0x140003260, 0x1400014e0, 0x140001680, 0x140001740, 0x1400018d0, 0x140003330, 0x1400034c0, 0x1400030d0, 0x1400031b0`

---

## Cluster #9: 35 functions (0.62%, cumul 77.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400d92b5` (3207 B)

- End VA: `0x1400d9f3c`
- Instructions: 806
- Top mnemonics: `{'mov': 232, 'xor': 98, 'imul': 73, 'cmp': 56, 'je': 44, 'jmp': 38, 'movzx': 32, 'test': 31}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xde2a89fd38bd7746, 0x8ca573b733af5eb8, 0xc0000000010101, 0x7775ca9c6a1e75dc`
- Callers: 0

### All 35 VAs in cluster:

`0x1400d92b5, 0x1400bb6e0, 0x1400dc584, 0x1401c6e8a, 0x14022fcfa, 0x14000ead2, 0x1400bb4ac, 0x1400dc21a, 0x1400ddfe0, 0x1400bbeea, 0x1400bbb06, 0x1401ef1de, 0x14019b210, 0x1400bb91c, 0x14022ff30, 0x1400dc3f6, 0x1402305ba, 0x1400bc0f8, 0x140230b7a, 0x1400bbd12, 0x14022fb22, 0x140230f36, 0x1400dde72, 0x14019b402, 0x140230744, 0x14023111a, 0x140230238, 0x140230a32, 0x14018e1c4, 0x1401c70c2, 0x1401c71f4, 0x14022f29c, 0x140230488, 0x140230db0, 0x140067bb2`

---

## Cluster #10: 30 functions (0.54%, cumul 78.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401ee216` (2080 B)

- End VA: `0x1401eea36`
- Instructions: 435
- Top mnemonics: `{'mov': 162, 'movabs': 40, 'imul': 38, 'xor': 37, 'add': 18, 'jmp': 17, 'je': 15, 'test': 14}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0x9d497177b647194f, 0xff51afd7ed558ccd, 0xf3d98946779be199, 0xcfa3e3312bc64c2d, 0xd378e5ecb8550642`
- Callers: 0

### All 30 VAs in cluster:

`0x1401ee216, 0x1401eea36, 0x1401e8db0, 0x14022ae5f, 0x1401e8696, 0x140224ada, 0x140225c6c, 0x1400269ff, 0x140067e7d, 0x1402335a7, 0x1400d1baa, 0x1400cd42f, 0x1400a6786, 0x140131fe0, 0x1400bc6f9, 0x140054abb, 0x14023cecb, 0x14000aa94, 0x14001e4a3, 0x140055133, 0x1401f623c, 0x14001cc7e, 0x140100864, 0x1400c4333, 0x1400eb65a, 0x140164052, 0x140132eef, 0x1400521e5, 0x1400d28b6, 0x1401803c2`

---

## Cluster #11: 29 functions (0.52%, cumul 78.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400d4122` (904 B)

- End VA: `0x1400d44aa`
- Instructions: 195
- Top mnemonics: `{'mov': 39, 'movabs': 29, 'imul': 23, 'xor': 23, 'lea': 13, 'add': 10, 'push': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb38c861f54973f03, 0xadc8f1c2012d559c, 0xfb74506a032063b9, 0x3ca010b90e6fc676`
- Callers: 0

### All 29 VAs in cluster:

`0x1400d4122, 0x14021a41f, 0x1400bced8, 0x1400bd117, 0x1401b097b, 0x1401f48d8, 0x14002ee90, 0x1401f919c, 0x1401a42f0, 0x1401c566d, 0x1401994e0, 0x1400f8272, 0x1401bb07d, 0x14003d5cf, 0x140066f8c, 0x14013d494, 0x1401cae1f, 0x1400ac61f, 0x14016169b, 0x140215de8, 0x14004d502, 0x14018e534, 0x1400b8996, 0x1400152aa, 0x1400bb2b8, 0x1401b0cb6, 0x14020ab7c, 0x14014ff6f, 0x1401719b0`

---

## Cluster #12: 27 functions (0.48%, cumul 79.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14013952b` (740 B)

- End VA: `0x14013980f`
- Instructions: 171
- Top mnemonics: `{'mov': 36, 'movabs': 18, 'xor': 17, 'imul': 15, 'cmp': 14, 'add': 10, 'push': 8, 'shr': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x121e5a9b1242cfdc, 0x145f1da6b85db70f, 0x5f073711c4c38699, 0x95ef3db314efdb5b`
- Callers: 0

### All 27 VAs in cluster:

`0x14013952b, 0x1401c8aa4, 0x14009010c, 0x140199d9e, 0x140045d8c, 0x1400c207a, 0x14017b2f1, 0x14013d140, 0x1401a466e, 0x140078042, 0x1400ccf09, 0x14006b014, 0x14012e2d2, 0x14002d140, 0x14002d7b6, 0x14002a8bc, 0x1401f951e, 0x1401e9868, 0x14006130b, 0x14011a0b4, 0x1401f7610, 0x140170be1, 0x1401a496c, 0x1401e328c, 0x14012d19a, 0x14012e1e0, 0x1400cc109`

---

## Cluster #13: 25 functions (0.45%, cumul 79.69%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140211a1c` (2829 B)

- End VA: `0x140212529`
- Instructions: 556
- Top mnemonics: `{'mov': 150, 'movabs': 88, 'xor': 78, 'imul': 75, 'sub': 24, 'call': 24, 'lea': 17, 'cmp': 12}`
- Direct calls: 4
- Indirect calls: 20
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x7b95047a2bd14eed, 0x1eb19d0fc9dd8321, 0xdcc8dbf05590eedc, 0xf5da99cc49583c1a`
- Callers: 0

### All 25 VAs in cluster:

`0x140211a1c, 0x1401cc960, 0x1401c5833, 0x14004e2e2, 0x14009a007, 0x1401e7d82, 0x1400aba85, 0x1401df158, 0x14013df84, 0x14006144a, 0x14023306a, 0x1401161b2, 0x1401b18c6, 0x14013f9e8, 0x1401cb556, 0x14013ccfe, 0x140217c2e, 0x14012e658, 0x14013fe86, 0x1400517ee, 0x1400cb129, 0x1401b7747, 0x1400efb5f, 0x1400153dd, 0x140024c02`

---

## Cluster #14: 23 functions (0.41%, cumul 80.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14023e1ff` (2093 B)

- End VA: `0x14023ea2c`
- Instructions: 433
- Top mnemonics: `{'mov': 120, 'movabs': 57, 'xor': 51, 'imul': 41, 'and': 22, 'lea': 21, 'sub': 19, 'shr': 17}`
- Direct calls: 0
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6cd69ba48e86ad51, 0x3c558d0f2ee0dc33, 0x576f0ee1d17aabd8, 0x29a925602b52f6ec`
- Callers: 0

### All 23 VAs in cluster:

`0x14023e1ff, 0x1401a5926, 0x140237671, 0x1401d985c, 0x1400513eb, 0x140086039, 0x14003b871, 0x1401f4af5, 0x14008aab8, 0x14004eb99, 0x1400a1d94, 0x1400d9f3c, 0x14002cf42, 0x1400c12ec, 0x1400ea8ee, 0x1401c73d5, 0x14005e6f3, 0x1401bc08d, 0x1400181bc, 0x1400ffe58, 0x1400cbe9a, 0x14002f270, 0x1401bb6c7`

---

## Cluster #15: 23 functions (0.41%, cumul 80.51%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400c5f46` (787 B)

- End VA: `0x1400c6259`
- Instructions: 182
- Top mnemonics: `{'mov': 48, 'xor': 28, 'imul': 20, 'movabs': 16, 'push': 8, 'shr': 8, 'pop': 8, 'sub': 5}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xb63aa828d6b3edb2, 0xff51afd7ed558ccd, 0x7f6d9947bcd27271, 0x27beefba51122a2b, 0x7af54678787eb172`
- Callers: 0

### All 23 VAs in cluster:

`0x1400c5f46, 0x1400d1928, 0x1401425ec, 0x1400ab5cc, 0x14015b35b, 0x14015bcdd, 0x140066ae7, 0x140120030, 0x1400c6fc6, 0x14002a6c6, 0x14002f3bc, 0x14012e462, 0x1401423f4, 0x14002d940, 0x14015b57e, 0x14015b74e, 0x14015fea4, 0x140146d84, 0x140067565, 0x140121f1a, 0x140216020, 0x14002a3d0, 0x14014635a`

---

## Cluster #16: 23 functions (0.41%, cumul 80.92%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14014c94c` (1633 B)

- End VA: `0x14014cfad`
- Instructions: 339
- Top mnemonics: `{'mov': 83, 'movabs': 59, 'xor': 40, 'imul': 36, 'and': 25, 'shr': 13, 'call': 9, 'or': 9}`
- Direct calls: 1
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x968fec565e184ce4, 0xd7d9cd6bcde68ccc, 0x90d3b0ca40d915d1, 0x5b6e01eb3d6702d6`
- Callers: 0

### All 23 VAs in cluster:

`0x14014c94c, 0x1400593ee, 0x1400ac156, 0x14022610a, 0x1401f776f, 0x1400db4a8, 0x140054de4, 0x14011c2ae, 0x140067908, 0x1401f99d3, 0x14002aa34, 0x1401b02c2, 0x14023c551, 0x14018f8b5, 0x14002a4f4, 0x14012bce6, 0x14023aa24, 0x14020ac96, 0x1400f08fa, 0x14014c7b8, 0x1400a3ff9, 0x14004def4, 0x14004e056`

---

## Cluster #17: 22 functions (0.39%, cumul 81.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1402053de` (542 B)

- End VA: `0x1402055fc`
- Instructions: 140
- Top mnemonics: `{'mov': 30, 'xor': 14, 'movabs': 13, 'imul': 13, 'push': 8, 'cmp': 8, 'add': 8, 'pop': 8}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb78656220ff5cd27, 0x3dc5424d421c6b1e, 0xde0421493a8bc7eb, 0x9ca238ff6df1e47b`
- Callers: 0

### All 22 VAs in cluster:

`0x1402053de, 0x14001a9d4, 0x1400b3946, 0x1401731f0, 0x140243208, 0x1402421de, 0x140242a16, 0x14002fbce, 0x14001af96, 0x14002d2ce, 0x1400607b4, 0x14004d33e, 0x14009a70d, 0x1401198d2, 0x140199087, 0x1401e96e6, 0x140119a72, 0x140119bec, 0x1401f60e5, 0x140066cec, 0x1401e41d8, 0x1400686a0`

---

## Cluster #18: 22 functions (0.39%, cumul 81.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140238e22` (2916 B)

- End VA: `0x140239986`
- Instructions: 565
- Top mnemonics: `{'mov': 231, 'movabs': 68, 'xor': 57, 'imul': 46, 'nop': 29, 'call': 21, 'sub': 20, 'lea': 11}`
- Direct calls: 1
- Indirect calls: 20
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6ee2cc2f25662417, 0x657ec25f26bce944, 0xa0d4ff61a6730ab6, 0xf05256323a04d084`
- Callers: 0

### All 22 VAs in cluster:

`0x140238e22, 0x140239edb, 0x1402362b2, 0x1401e47ba, 0x14017d19c, 0x1401d261b, 0x14012ea48, 0x140197e4f, 0x1401c4ed0, 0x1401e4301, 0x14019969e, 0x140146f02, 0x140054091, 0x140054419, 0x1401f9676, 0x14003ca78, 0x140180568, 0x14005597c, 0x1400873ad, 0x140130256, 0x1401db577, 0x1401886d3`

---

## Cluster #19: 21 functions (0.37%, cumul 82.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1402173f8` (2102 B)

- End VA: `0x140217c2e`
- Instructions: 410
- Top mnemonics: `{'mov': 133, 'movabs': 50, 'imul': 47, 'xor': 45, 'sub': 20, 'cmp': 14, 'add': 14, 'call': 12}`
- Direct calls: 1
- Indirect calls: 11
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x7393d4b090c974e1, 0x44a1bc93278b12d0, 0x4fd87b2c8292f802, 0xca13342130632bfb`
- Callers: 0

### All 21 VAs in cluster:

`0x1402173f8, 0x1400c45a9, 0x140024e27, 0x140220a91, 0x1400c4d6e, 0x1400263dd, 0x14019862f, 0x14014f98b, 0x140240d3e, 0x1401b71e9, 0x1400257f0, 0x1400d0c90, 0x14004d6d9, 0x1400cb459, 0x14019f340, 0x1401d949c, 0x140022684, 0x1400d6dbc, 0x1401c7a99, 0x14020a960, 0x1400b3b58`

---

## Cluster #20: 20 functions (0.36%, cumul 82.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14022bf08` (9422 B)

- End VA: `0x14022e3d6`
- Instructions: 1674
- Top mnemonics: `{'mov': 580, 'movabs': 238, 'xor': 190, 'imul': 168, 'nop': 116, 'call': 90, 'sub': 76, 'lea': 73}`
- Direct calls: 0
- Indirect calls: 90
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x19d59b395a86e18e, 0x5b8ece8e5c797ef9, 0x51e4a1843f3b3d44, 0x93041bab12d8d1a7`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 20 VAs in cluster:

`0x14022bf08, 0x140058607, 0x14018faf7, 0x14019d831, 0x14022f426, 0x1401b97b4, 0x14023596d, 0x140235ebd, 0x140054780, 0x140053d81, 0x140235689, 0x1400d3424, 0x1401ef43e, 0x14019606d, 0x140196953, 0x1401962ac, 0x1401964e4, 0x14019671c, 0x140195e5e, 0x140238b37`

---

## Cluster #21: 19 functions (0.34%, cumul 82.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401d9c7d` (6394 B)

- End VA: `0x1401db577`
- Instructions: 1275
- Top mnemonics: `{'mov': 381, 'xor': 148, 'movabs': 117, 'imul': 115, 'cmp': 100, 'movzx': 48, 'je': 47, 'lea': 44}`
- Direct calls: 5
- Indirect calls: 20
- IAT refs: []
- String refs (8):
  - `0x1401da35e` -> `0x14031d234`: `W:CD:%u`
  - `0x1401da57e` -> `0x14031d158`: `W:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x`
  - `0x1401dac40` -> `0x14031d240`: `W:%u.%u.%u.%u`
  - `0x1401dade9` -> `0x14031d1e8`: `W:%02x:%02x:%02x:%02x:%02x:%02x`
  - `0x1401daf61` -> `0x14031d112`: `W:%016llx-%016llx`
  - `0x1401db047` -> `0x14031d132`: `W::lun=%llx`
  - `0x1401db3b3` -> `0x14031d146`: `W:MBR:%08x`
  - `0x1401db412` -> `0x14031d224`: `W:Part:%u`
- Hot constants: `0xff51afd7ed558ccd, 0xa935053e0f121626, 0x7cc723749007ef20, 0x9d8b79f0c416105b, 0x84f10388854ef13b`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 19 VAs in cluster:

`0x1401d9c7d, 0x14001fe4e, 0x14017bf7e, 0x1400f59a7, 0x1400da77c, 0x14022e4c0, 0x14013bdc4, 0x140086946, 0x140244a2c, 0x14018ca3a, 0x140225418, 0x14011cbb7, 0x1400b6ad0, 0x140240628, 0x14002de7e, 0x140019d68, 0x140139049, 0x14013b649, 0x14023884c`

---

## Cluster #22: 16 functions (0.29%, cumul 83.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400a3e36` (292 B)

- End VA: `0x1400a3f5a`
- Instructions: 70
- Top mnemonics: `{'mov': 33, 'push': 8, 'pop': 8, 'lea': 7, 'xor': 5, 'call': 3, 'sub': 1, 'xorps': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 16 VAs in cluster:

`0x1400a3e36, 0x140004610, 0x1400ea564, 0x140006200, 0x140006400, 0x140006700, 0x140006900, 0x140006b00, 0x140006100, 0x140006300, 0x140004450, 0x140004c90, 0x140004980, 0x140004d70, 0x1400010a0, 0x140004720`

---

## Cluster #23: 15 functions (0.27%, cumul 83.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> lea -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400129f2` (20 B)

- End VA: `0x140012a06`
- Instructions: 6
- Top mnemonics: `{'mov': 2, 'push': 1, 'lea': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 15 VAs in cluster:

`0x1400129f2, 0x140012a48, 0x140012aed, 0x140012b43, 0x140012be7, 0x140012e98, 0x140012f4a, 0x140012fb8, 0x14001302e, 0x14001309d, 0x14001310a, 0x140013176, 0x140013220, 0x140013284, 0x1400d28a1`

---

## Cluster #24: 15 functions (0.27%, cumul 83.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14003c5af` (889 B)

- End VA: `0x14003c928`
- Instructions: 238
- Top mnemonics: `{'mov': 75, 'xor': 29, 'imul': 24, 'and': 10, 'or': 10, 'shr': 9, 'cmp': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6f04d343c0829f53, 0x6ef36c9f2ff77e05, 0xaff2afb5c2143520, 0x3a90f4770a545529`
- Callers: 0

### All 15 VAs in cluster:

`0x14003c5af, 0x1400438f0, 0x1400a2d45, 0x14020a6b4, 0x14003a612, 0x1401a7314, 0x1401227b2, 0x140146c3a, 0x1401623c2, 0x14005a6ac, 0x1400bddaf, 0x1400bdcb0, 0x1400be205, 0x1400ccdb2, 0x14006e086`

---

## Cluster #25: 15 functions (0.27%, cumul 83.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14019e05c` (3679 B)

- End VA: `0x14019eebb`
- Instructions: 689
- Top mnemonics: `{'mov': 272, 'xor': 63, 'imul': 56, 'movabs': 52, 'cmp': 32, 'add': 23, 'movzx': 18, 'jmp': 17}`
- Direct calls: 4
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x85fc4c7697afd9a2, 0xec615c6238ee9df6, 0xbaaefc451b962119, 0xd865e34525f293b7`
- Callers: 0

### All 15 VAs in cluster:

`0x14019e05c, 0x1401603c6, 0x1400b08ad, 0x14014797b, 0x1401edb1c, 0x1401d19c4, 0x1400dd3ea, 0x14010e05d, 0x140116678, 0x1400bc2d2, 0x1400aa488, 0x1401b0537, 0x1401f9c64, 0x14008b794, 0x140147295`

---

## Cluster #26: 15 functions (0.27%, cumul 84.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `jmp, wrmsr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14038d9e3` (67 B)

- End VA: `0x14038da26`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'jmp': 2, 'wrmsr': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 15 VAs in cluster:

`0x14038d9e3, 0x14039d05f, 0x1403a3387, 0x1403b2894, 0x1403b35e8, 0x1403ba736, 0x1403bede3, 0x1403e3c43, 0x1403f5400, 0x1404485f0, 0x140453d19, 0x140457c66, 0x140467007, 0x14047c2d5, 0x14049eb69`

---

## Cluster #27: 15 functions (0.27%, cumul 84.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> xor`
- **Top mnemonics**: `jmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14039a9df` (52 B)

- End VA: `0x14039aa13`
- Instructions: 9
- Top mnemonics: `{'mov': 6, 'jmp': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 15 VAs in cluster:

`0x14039a9df, 0x14039b4e2, 0x1403bf470, 0x14040269b, 0x14040aaf3, 0x14041da9e, 0x140450b83, 0x14046b723, 0x140464940, 0x14039375c, 0x1403c5d09, 0x1403c7dce, 0x1403d9d47, 0x140466a8a, 0x14049231e`

---

## Cluster #28: 13 functions (0.23%, cumul 84.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14009762e` (1701 B)

- End VA: `0x140097cd3`
- Instructions: 416
- Top mnemonics: `{'mov': 157, 'xor': 49, 'imul': 35, 'cmp': 29, 'movabs': 20, 'add': 19, 'je': 17, 'shr': 13}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x4eba9a75a24c93bb, 0xff51afd7ed558ccd, 0x7b0ef944f82bb10, 0x12fa4b99824be520, 0xf107cbdb6f7d9185`
- Callers: 0

### All 13 VAs in cluster:

`0x14009762e, 0x1400890cd, 0x140093a00, 0x140216d2b, 0x1400b5f55, 0x1401196e1, 0x1400ccbff, 0x1401b8061, 0x1401195c4, 0x14017af8a, 0x1401a96d3, 0x140082708, 0x1400682a9`

---

## Cluster #29: 12 functions (0.21%, cumul 84.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140026f10` (13503 B)

- End VA: `0x14002a3cf`
- Instructions: 2384
- Top mnemonics: `{'mov': 954, 'lea': 206, 'xor': 197, 'movabs': 157, 'call': 130, 'imul': 123, 'sub': 111, 'test': 102}`
- Direct calls: 33
- Indirect calls: 97
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x43b7f1f4843f2c35, 0x2bcb23b2f70b61ae, 0xeaf75bdc06cf39c3, 0xf46764b7e5d439f`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 12 VAs in cluster:

`0x140026f10, 0x140033aa0, 0x1401288c4, 0x1401fa019, 0x140030c9e, 0x1401e4eea, 0x1401eadcf, 0x1401b2db2, 0x140068ad2, 0x14002acb8, 0x14012c032, 0x14012d294`

---

## Cluster #30: 11 functions (0.20%, cumul 85.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1400b641b` (1717 B)

- End VA: `0x1400b6ad0`
- Instructions: 356
- Top mnemonics: `{'mov': 91, 'movabs': 57, 'imul': 44, 'xor': 36, 'sub': 14, 'call': 14, 'neg': 11, 'test': 11}`
- Direct calls: 1
- Indirect calls: 13
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8003c56a9b41aa55, 0x47f465ccb436c34e, 0x6cfc773781bdfb3f, 0xf7ca4a8d1501f2b0`
- Callers: 0

### All 11 VAs in cluster:

`0x1400b641b, 0x140024611, 0x140023e84, 0x14023c7b0, 0x1401bc234, 0x1401bc610, 0x1400134c9, 0x1401e7a65, 0x1401ed81b, 0x140022acc, 0x1401a9011`

---

## Cluster #31: 11 functions (0.20%, cumul 85.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140053b2e` (350 B)

- End VA: `0x140053c8c`
- Instructions: 102
- Top mnemonics: `{'mov': 39, 'call': 9, 'push': 8, 'pop': 8, 'movabs': 6, 'and': 6, 'imul': 5, 'xor': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x459c9a0062a458d0, 0x160c3df0031aee6, 0xff51afd7ed558ccd, 0xcdd100e94bd16d48, 0x74d6d4227402989e`
- Callers: 0

### All 11 VAs in cluster:

`0x140053b2e, 0x14015aef6, 0x1401a561a, 0x140099a17, 0x140099d5e, 0x14005d4d3, 0x140103d25, 0x1401039c3, 0x14005a46a, 0x14009d6b8, 0x14010406f`

---

## Cluster #32: 10 functions (0.18%, cumul 85.42%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14017b16f` (386 B)

- End VA: `0x14017b2f1`
- Instructions: 85
- Top mnemonics: `{'imul': 14, 'mov': 13, 'movabs': 13, 'xor': 13, 'or': 4, 'shr': 4, 'lock or': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x57d880738cebdc47, 0x216119d32eff0d, 0xc6a2779b43a0edf9, 0xa2286aae6050f489`
- Callers: 0

### All 10 VAs in cluster:

`0x14017b16f, 0x14019a10f, 0x1400cc923, 0x1401b8e77, 0x1400cb878, 0x140163708, 0x14009c250, 0x1401e7984, 0x14015e9c5, 0x140052e61`

---

## Cluster #33: 10 functions (0.18%, cumul 85.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400eaadf` (286 B)

- End VA: `0x1400eabfd`
- Instructions: 65
- Top mnemonics: `{'mov': 11, 'movabs': 11, 'imul': 9, 'xor': 9, 'shr': 4, 'pop': 4, 'add': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8cfdbac77eacee0e, 0x77e8e4e5846734fc, 0x29a85dd46042c726, 0x1721b0b2596a5e5e`
- Callers: 0

### All 10 VAs in cluster:

`0x1400eaadf, 0x140197052, 0x14018e42e, 0x1400564ea, 0x1400b5e52, 0x14018dfae, 0x1401993dd, 0x1401ba276, 0x1401ba379, 0x1401ba47c`

---

## Cluster #34: 10 functions (0.18%, cumul 85.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14008bcf9` (315 B)

- End VA: `0x14008be34`
- Instructions: 71
- Top mnemonics: `{'xor': 13, 'mov': 12, 'movabs': 11, 'imul': 10, 'shr': 3, 'je': 3, 'cmp': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x44934a311ae0a87e, 0x7cb77de01f01c403, 0xe98e6fbdd19b87d1, 0xfb9b563c0579f6cb`
- Callers: 0

### All 10 VAs in cluster:

`0x14008bcf9, 0x140191f1b, 0x140239daf, 0x140233c6d, 0x140087612, 0x14008ee2d, 0x140087700, 0x140199325, 0x140067856, 0x140085851`

---

## Cluster #35: 10 functions (0.18%, cumul 85.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14017feb3` (224 B)

- End VA: `0x14017ff93`
- Instructions: 54
- Top mnemonics: `{'mov': 13, 'push': 8, 'pop': 8, 'movabs': 6, 'call': 4, 'movaps': 2, 'and': 2, 'shr': 2}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0x33447eb314d0ae79, 0x458b65c3046edfb6, 0x5821e087aeec9b89`
- Callers: 0

### All 10 VAs in cluster:

`0x14017feb3, 0x14017fdf3, 0x1400953f0, 0x14017fb39, 0x14017fbc6, 0x14017fc53, 0x14017ff93, 0x14021494c, 0x140184e76, 0x14013179f`

---

## Cluster #36: 10 functions (0.18%, cumul 86.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140275420` (149 B)

- End VA: `0x1402754b5`
- Instructions: 46
- Top mnemonics: `{'mov': 15, 'push': 6, 'pop': 6, 'sub': 4, 'add': 4, 'cqo': 2, 'and': 2, 'sar': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 10 VAs in cluster:

`0x140275420, 0x14017fd2d, 0x14017fd90, 0x1400dc199, 0x14017fce0, 0x140131753, 0x1400e6ff0, 0x140138fc6, 0x1402296f8, 0x14018d3f0`

---

## Cluster #37: 10 functions (0.18%, cumul 86.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140180020` (446 B)

- End VA: `0x1401801de`
- Instructions: 120
- Top mnemonics: `{'mov': 37, 'imul': 15, 'shr': 15, 'xor': 15, 'movabs': 11, 'push': 8, 'pop': 8, 'shl': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x23125882872b2604, 0x4f76e7d39f4fd7eb, 0x98d2db853407cea0, 0xd0b2109d50a2f051`
- Callers: 0

### All 10 VAs in cluster:

`0x140180020, 0x140195600, 0x1401706d8, 0x140148d90, 0x14016c7ea, 0x14017088a, 0x140170a38, 0x140170d08, 0x140170eb2, 0x1401bdae8`

---

## Cluster #38: 9 functions (0.16%, cumul 86.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140046024` (5717 B)

- End VA: `0x140047679`
- Instructions: 1803
- Top mnemonics: `{'mov': 729, 'xor': 329, 'add': 325, 'rol': 224, 'and': 63, 'or': 40, 'pop': 16, 'bswap': 16}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xe9917be94b49b299, 0xff51afd7ed558ccd, 0xaf8a47120a2998c0, 0xa81c17c52228022b, 0xcbdb1586be72f75b`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 9 VAs in cluster:

`0x140046024, 0x1400c26c2, 0x1401c8d7c, 0x1400903c6, 0x14001b184, 0x1400e7799, 0x140243e06, 0x1402424de, 0x140242ce6`

---

## Cluster #39: 9 functions (0.16%, cumul 86.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14001cb3d` (321 B)

- End VA: `0x14001cc7e`
- Instructions: 67
- Top mnemonics: `{'movabs': 14, 'mov': 13, 'imul': 11, 'xor': 9, 'shr': 4, 'push': 3, 'sub': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5a7c5b38cc18fc00, 0x3517ee2a901ecbe0, 0x9ff4e1f7929c305d, 0x3f8c9ca2666d624b`
- Callers: 0

### All 9 VAs in cluster:

`0x14001cb3d, 0x140081afa, 0x1400827b8, 0x140237b30, 0x14018e0b2, 0x1401d2070, 0x1401b087e, 0x1401b0bb9, 0x140171a7d`

---

## Cluster #40: 9 functions (0.16%, cumul 86.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14021e781` (1882 B)

- End VA: `0x14021eedb`
- Instructions: 442
- Top mnemonics: `{'mov': 139, 'xor': 71, 'imul': 53, 'movabs': 25, 'shr': 22, 'lea': 13, 'add': 13, 'cmp': 10}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xd32b2d5157441d1, 0xbc9933388fcd82fc, 0xf8bdca7eab3fea93, 0xc52850ee3b6549b9`
- Callers: 0

### All 9 VAs in cluster:

`0x14021e781, 0x140130d60, 0x14002cb30, 0x140077992, 0x140082b36, 0x1400828d6, 0x1400d3f3c, 0x140024387, 0x140022f0c`

---

## Cluster #41: 9 functions (0.16%, cumul 86.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14022973b` (1785 B)

- End VA: `0x140229e34`
- Instructions: 361
- Top mnemonics: `{'mov': 127, 'xor': 38, 'movabs': 34, 'imul': 33, 'add': 20, 'cmp': 15, 'shr': 9, 'and': 9}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x33826ede785a7c33, 0xff51afd7ed558ccd, 0x9855d998908890c1, 0xd1bcedb2c506b79c, 0xccf6ef909db75150`
- Callers: 0

### All 9 VAs in cluster:

`0x14022973b, 0x1400f49d7, 0x14014213e, 0x14014687a, 0x14014645d, 0x140239beb, 0x140239a2b, 0x14002ce10, 0x14006b26a`

---

## Cluster #42: 9 functions (0.16%, cumul 87.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140213286` (5743 B)

- End VA: `0x1402148f5`
- Instructions: 1040
- Top mnemonics: `{'mov': 406, 'xor': 147, 'imul': 119, 'movabs': 118, 'lea': 41, 'call': 40, 'sub': 25, 'nop': 19}`
- Direct calls: 11
- Indirect calls: 29
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1ea7e799c90dbf21, 0x20c13db3fb2d88fb, 0x1ba05923e26bb3c5, 0x9a00f306c83cd577`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 9 VAs in cluster:

`0x140213286, 0x140038566, 0x140134d16, 0x1400aa816, 0x14015c2e7, 0x1401203af, 0x14015ce6b, 0x1400dcc46, 0x14015d6a7`

---

## Cluster #43: 9 functions (0.16%, cumul 87.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1401c11dd` (1425 B)

- End VA: `0x1401c176e`
- Instructions: 289
- Top mnemonics: `{'mov': 80, 'movabs': 53, 'imul': 37, 'xor': 34, 'sub': 14, 'call': 14, 'shr': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0xedc684a2cdfec309, 0xd0fcce918b3993b7, 0xca17abd763bc6c25, 0x90c86695ca1de592, 0xff51afd7ed558ccd`
- Callers: 0

### All 9 VAs in cluster:

`0x1401c11dd, 0x14004f01e, 0x14004f4a0, 0x14003efa4, 0x14003f6c2, 0x1401a8da2, 0x1400eb407, 0x140092f8c, 0x140222deb`

---

## Cluster #44: 9 functions (0.16%, cumul 87.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14006e62c` (770 B)

- End VA: `0x14006e92e`
- Instructions: 188
- Top mnemonics: `{'mov': 37, 'xor': 25, 'imul': 19, 'add': 15, 'cmp': 14, 'movabs': 11, 'push': 8, 'ja': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb3462a1fba416093, 0x5bcd99fa94271b05, 0xe492b48b5fb8ef1f, 0x1bd2f1cf43ce4d3c`
- Callers: 0

### All 9 VAs in cluster:

`0x14006e62c, 0x14006ea65, 0x14013bb36, 0x14013a5aa, 0x1400d11ca, 0x14005a7d8, 0x140198c20, 0x1400cc694, 0x140214b5e`

---

## Cluster #45: 9 functions (0.16%, cumul 87.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140121b16` (555 B)

- End VA: `0x140121d41`
- Instructions: 119
- Top mnemonics: `{'imul': 20, 'mov': 18, 'xor': 17, 'movabs': 14, 'add': 8, 'shr': 4, 'pop': 4, 'movsx': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe84180344eed07e2, 0x8e43320896413110, 0x4855f83f8d2f2765, 0x7b693df222163d9e`
- Callers: 0

### All 9 VAs in cluster:

`0x140121b16, 0x140121d42, 0x1401e99ba, 0x140130c9e, 0x1400cef2a, 0x1401d674a, 0x1400aa3dd, 0x1401624f7, 0x1400bc668`

---

## Cluster #46: 9 functions (0.16%, cumul 87.75%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140241e96` (840 B)

- End VA: `0x1402421de`
- Instructions: 181
- Top mnemonics: `{'mov': 27, 'movabs': 23, 'xor': 18, 'imul': 15, 'movdqa': 12, 'psrlq': 9, 'push': 8, 'pop': 8}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xdcf2316d668a55c0, 0x7b1ad8a17b9bc188, 0xf46dfefa4e171118, 0x8ddf58ada1514ebf`
- Callers: 0

### All 9 VAs in cluster:

`0x140241e96, 0x140241b50, 0x1401d05b4, 0x1401d087e, 0x1401d0f8a, 0x1401d130a, 0x1401d15d4, 0x1400d1368, 0x14013d314`

---

## Cluster #47: 9 functions (0.16%, cumul 87.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> rdmsr -> mov`
- **Top mnemonics**: `jmp, rdmsr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14039c37f` (67 B)

- End VA: `0x14039c3c2`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'jmp': 2, 'rdmsr': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 9 VAs in cluster:

`0x14039c37f, 0x1403ae253, 0x1403eabde, 0x140407298, 0x140419a47, 0x14041e352, 0x140484c41, 0x14043fd44, 0x1404479a0`

---

## Cluster #48: 8 functions (0.14%, cumul 88.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14020065c` (15594 B)

- End VA: `0x140204346`
- Instructions: 2760
- Top mnemonics: `{'mov': 1155, 'movabs': 200, 'xor': 175, 'imul': 150, 'sub': 131, 'call': 131, 'cmp': 119, 'je': 115}`
- Direct calls: 16
- Indirect calls: 115
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9941d2477668bffc, 0xffffffffffff, 0x136319ec3805341b, 0xe00a7ee40fc7acc5`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 8 VAs in cluster:

`0x14020065c, 0x1401236a4, 0x14012609c, 0x140245448, 0x14021c2dd, 0x14002fece, 0x1401cc233, 0x14001a377`

---

## Cluster #49: 8 functions (0.14%, cumul 88.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248b50` (19 B)

- End VA: `0x140248b63`
- Instructions: 10
- Top mnemonics: `{'mov': 4, 'push': 2, 'pop': 2, 'cmpsw': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 8 VAs in cluster:

`0x140248b50, 0x140248b90, 0x140248f70, 0x140248fb0, 0x140248b30, 0x140248b70, 0x140248f50, 0x140248f90`

---

## Cluster #50: 7 functions (0.12%, cumul 88.33%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140003740` (337 B)

- End VA: `0x140003891`
- Instructions: 103
- Top mnemonics: `{'mov': 31, 'test': 13, 'xor': 8, 'lea': 8, 'push': 6, 'jne': 6, 'call': 6, 'pop': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x140003740, 0x140002770, 0x140004140, 0x140003c60, 0x140002890, 0x140003640, 0x140002dc0`

---

## Cluster #51: 7 functions (0.12%, cumul 88.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400cd7ae` (1060 B)

- End VA: `0x1400cdbd2`
- Instructions: 234
- Top mnemonics: `{'mov': 39, 'xor': 35, 'imul': 31, 'movabs': 24, 'cmp': 17, 'movzx': 15, 'call': 8, 'push': 7}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x375fed9029a36657, 0x7d64c15f58195098, 0xd464998deac35950, 0x42946f86ff0e61c1`
- Callers: 0

### All 7 VAs in cluster:

`0x1400cd7ae, 0x14015bef4, 0x14015b8f3, 0x14002db18, 0x1401f7d7a, 0x1400d25be, 0x14012bb26`

---

## Cluster #52: 7 functions (0.12%, cumul 88.58%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401ea788` (1607 B)

- End VA: `0x1401eadcf`
- Instructions: 337
- Top mnemonics: `{'mov': 126, 'xor': 29, 'movabs': 28, 'imul': 24, 'add': 19, 'cmp': 16, 'je': 11, 'sub': 10}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xae5f0acd168e9e24, 0xf3e80fd5e7d492c8, 0x4d3a18a0b2992486, 0xe1169050946de8ad`
- Callers: 0

### All 7 VAs in cluster:

`0x1401ea788, 0x140088ae2, 0x14021d23c, 0x1402415c8, 0x14021d468, 0x1401e8548, 0x14004e1b8`

---

## Cluster #53: 7 functions (0.12%, cumul 88.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140052ffd` (2216 B)

- End VA: `0x1400538a5`
- Instructions: 534
- Top mnemonics: `{'mov': 241, 'call': 37, 'lea': 34, 'movabs': 30, 'cmp': 30, 'xor': 22, 'add': 21, 'sub': 18}`
- Direct calls: 28
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xca49675b0fcbbe5e, 0xf2c8ab94b1e71040, 0xf7253220f8f707a9, 0x9d0e53ec2daf8f35`
- Callers: 0
- **Inferred role**: orchestrator

### All 7 VAs in cluster:

`0x140052ffd, 0x14008e024, 0x140103129, 0x14005b14c, 0x140098668, 0x140098fc2, 0x1400599ef`

---

## Cluster #54: 7 functions (0.12%, cumul 88.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400538a5` (649 B)

- End VA: `0x140053b2e`
- Instructions: 152
- Top mnemonics: `{'mov': 39, 'movabs': 20, 'lea': 20, 'imul': 11, 'xor': 11, 'push': 8, 'pop': 8, 'cmp': 7}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x14d33f55a682f2dd, 0x32ebd6f642e5babc, 0x21bc1b9bb3ee15b2, 0xfce71022bd80258f`
- Callers: 0

### All 7 VAs in cluster:

`0x1400538a5, 0x14008e8c3, 0x14005a223, 0x140103ae6, 0x14005d2aa, 0x140099b3e, 0x1400997f9`

---

## Cluster #55: 7 functions (0.12%, cumul 88.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14021d192` (93 B)

- End VA: `0x14021d1ef`
- Instructions: 31
- Top mnemonics: `{'push': 8, 'pop': 8, 'mov': 5, 'lea': 2, 'sub': 1, 'xor': 1, 'and': 1, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 7 VAs in cluster:

`0x14021d192, 0x1402148f5, 0x1402399d6, 0x140239986, 0x14021d1ef, 0x14013bab6, 0x14013baf8`

---

## Cluster #56: 6 functions (0.11%, cumul 89.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140007bc0` (307 B)

- End VA: `0x140007cf3`
- Instructions: 101
- Top mnemonics: `{'mov': 30, 'push': 8, 'pop': 8, 'sub': 6, 'lea': 6, 'test': 6, 'je': 6, 'xor': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 6 VAs in cluster:

`0x140007bc0, 0x1400052a0, 0x140001150, 0x140004be0, 0x140004e40, 0x140001ff0`

---

## Cluster #57: 6 functions (0.11%, cumul 89.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140006500` (251 B)

- End VA: `0x1400065fb`
- Instructions: 77
- Top mnemonics: `{'mov': 22, 'test': 7, 'je': 6, 'push': 5, 'movzx': 5, 'add': 5, 'pop': 5, 'xor': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x140006500, 0x140006600, 0x140006800, 0x140006a00, 0x140006c00, 0x140006010`

---

## Cluster #58: 6 functions (0.11%, cumul 89.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400bd958` (616 B)

- End VA: `0x1400bdbc0`
- Instructions: 136
- Top mnemonics: `{'mov': 25, 'movabs': 21, 'imul': 18, 'xor': 18, 'push': 8, 'pop': 8, 'cmp': 6, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xd68ab99c75ea9d8a, 0x63bf14594e0ff78a, 0xd036c2c033377ee, 0xf1851c5732c19156`
- Callers: 0

### All 6 VAs in cluster:

`0x1400bd958, 0x1400cbc6e, 0x14005a58b, 0x14002211e, 0x14019d720, 0x14002e576`

---

## Cluster #59: 6 functions (0.11%, cumul 89.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140101398` (7106 B)

- End VA: `0x140102f5a`
- Instructions: 1520
- Top mnemonics: `{'mov': 471, 'xor': 289, 'imul': 203, 'movabs': 94, 'shr': 76, 'add': 61, 'cmp': 44, 'lea': 31}`
- Direct calls: 2
- Indirect calls: 20
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb209232604abd4fe, 0x6c359a2354945ce2, 0x2317379485e51a39, 0x154abe756c3de628`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 6 VAs in cluster:

`0x140101398, 0x140083783, 0x1401cde03, 0x140215160, 0x1400232b1, 0x1401480b8`

---

## Cluster #60: 6 functions (0.11%, cumul 89.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400ab945` (320 B)

- End VA: `0x1400aba85`
- Instructions: 92
- Top mnemonics: `{'mov': 15, 'xor': 9, 'imul': 8, 'cmp': 8, 'je': 6, 'shr': 5, 'test': 5, 'movabs': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf3d4ac81fbc609f3, 0x5be6e2918f7c26ba, 0xbb42316400eaabea`
- Callers: 0

### All 6 VAs in cluster:

`0x1400ab945, 0x140024510, 0x1401a782f, 0x14005130d, 0x14011d4f6, 0x1400a3444`

---

## Cluster #61: 6 functions (0.11%, cumul 89.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14002e662` (2093 B)

- End VA: `0x14002ee8f`
- Instructions: 459
- Top mnemonics: `{'mov': 186, 'xor': 41, 'lea': 34, 'je': 24, 'cmp': 21, 'imul': 19, 'call': 19, 'test': 18}`
- Direct calls: 4
- Indirect calls: 15
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x3d657ebb987b5047, 0x456afb2ca86bd332, 0xf9cf38bae78b74d2, 0xe938919cd55be5a7`
- Callers: 0

### All 6 VAs in cluster:

`0x14002e662, 0x14012f92a, 0x14012f033, 0x1401cbc54, 0x1401cb295, 0x1401cb9c2`

---

## Cluster #62: 6 functions (0.11%, cumul 89.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400ac77b` (2445 B)

- End VA: `0x1400ad108`
- Instructions: 503
- Top mnemonics: `{'mov': 143, 'movabs': 72, 'imul': 68, 'xor': 64, 'call': 23, 'sub': 16, 'lea': 15, 'shr': 12}`
- Direct calls: 6
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x44b244651ce51f4d, 0xffffffffffff, 0xe51ea23a4af394d3, 0xeedbc81183a08e99`
- Callers: 0

### All 6 VAs in cluster:

`0x1400ac77b, 0x1400ad108, 0x140060998, 0x140149097, 0x140065831, 0x1401f7b36`

---

## Cluster #63: 6 functions (0.11%, cumul 89.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401b0ddb` (478 B)

- End VA: `0x1401b0fb9`
- Instructions: 106
- Top mnemonics: `{'movabs': 19, 'mov': 17, 'imul': 15, 'xor': 14, 'pop': 10, 'push': 5, 'shr': 5, 'neg': 4}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x84a22487d191c1b6, 0x50ce1824a0ce46, 0x23ee0d9f8c471eff, 0x79264560572c424d`
- Callers: 1

### All 6 VAs in cluster:

`0x1401b0ddb, 0x1400c5729, 0x1400c5587, 0x14015fd15, 0x140184efe, 0x140067403`

---

## Cluster #64: 6 functions (0.11%, cumul 89.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401e391c` (2236 B)

- End VA: `0x1401e41d8`
- Instructions: 466
- Top mnemonics: `{'mov': 121, 'xor': 71, 'imul': 64, 'movabs': 50, 'je': 18, 'sub': 16, 'call': 16, 'test': 14}`
- Direct calls: 2
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x68b27eedeb9231b1, 0xb5142f77bcc3f0, 0xe09dc4c9891990b5, 0xfaead48f5f6e086d`
- Callers: 0

### All 6 VAs in cluster:

`0x1401e391c, 0x1401e9b18, 0x1400842c4, 0x14011c659, 0x1401b561b, 0x140082eb0`

---

## Cluster #65: 5 functions (0.09%, cumul 90.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140002080` (257 B)

- End VA: `0x140002181`
- Instructions: 84
- Top mnemonics: `{'mov': 29, 'pop': 12, 'test': 10, 'call': 7, 'push': 6, 'je': 5, 'jne': 5, 'jmp': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x140002080, 0x140001f00, 0x140005060, 0x140004b00, 0x140002190`

---

## Cluster #66: 5 functions (0.09%, cumul 90.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movups, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140002aa0` (320 B)

- End VA: `0x140002be0`
- Instructions: 96
- Top mnemonics: `{'mov': 28, 'test': 11, 'movups': 9, 'xor': 7, 'push': 6, 'lea': 6, 'pop': 6, 'jne': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 5 VAs in cluster:

`0x140002aa0, 0x1400038a0, 0x140002fb0, 0x140002cc0, 0x1400029a0`

---

## Cluster #67: 5 functions (0.09%, cumul 90.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, movdqa, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140173402` (971 B)

- End VA: `0x1401737cd`
- Instructions: 193
- Top mnemonics: `{'movabs': 26, 'xor': 20, 'movdqa': 19, 'mov': 18, 'imul': 16, 'push': 7, 'psrlq': 7, 'pop': 7}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4a8eb5997fc69a3d, 0xdb5e7ecd779a8272, 0xa2b58cfec1012daa, 0x687b77d1c058b5b3`
- Callers: 0

### All 5 VAs in cluster:

`0x140173402, 0x140241786, 0x140043b16, 0x1400c2302, 0x14001abe8`

---

## Cluster #68: 5 functions (0.09%, cumul 90.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14002f71a` (398 B)

- End VA: `0x14002f8a8`
- Instructions: 104
- Top mnemonics: `{'mov': 35, 'xor': 11, 'push': 8, 'imul': 8, 'pop': 8, 'movabs': 7, 'add': 6, 'lea': 4}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x373c59b77c371b70, 0x9e0bf2ebadf2ebf0, 0xeeb8dae5286439f6, 0xfd5eb98e2bf13c14`
- Callers: 0

### All 5 VAs in cluster:

`0x14002f71a, 0x14002f5b2, 0x140104de8, 0x140067cc6, 0x1401ef386`

---

## Cluster #69: 5 functions (0.09%, cumul 90.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401404b9` (622 B)

- End VA: `0x140140727`
- Instructions: 148
- Top mnemonics: `{'mov': 33, 'xor': 25, 'movabs': 16, 'imul': 16, 'push': 8, 'pop': 8, 'add': 7, 'lea': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x506acae0daf0fbd, 0xe71c80128e726402, 0xb23462e70e8192e9, 0xfaccb7d13b5b68d7`
- Callers: 0

### All 5 VAs in cluster:

`0x1401404b9, 0x14017b524, 0x14014f33b, 0x14013f860, 0x14005e8b3`

---

## Cluster #70: 5 functions (0.09%, cumul 90.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14006dbf8` (1166 B)

- End VA: `0x14006e086`
- Instructions: 269
- Top mnemonics: `{'mov': 62, 'xor': 42, 'imul': 32, 'movabs': 22, 'cmp': 20, 'je': 11, 'jne': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xeb67678a1ff7c6d5, 0x18a6b5b7004d0fb3, 0x7ffffffff, 0xa53e77e988b15fa4`
- Callers: 0

### All 5 VAs in cluster:

`0x14006dbf8, 0x1400bcac3, 0x14006e168, 0x14013c98c, 0x1401617f5`

---

## Cluster #71: 5 functions (0.09%, cumul 90.54%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140139a08` (2978 B)

- End VA: `0x14013a5aa`
- Instructions: 602
- Top mnemonics: `{'mov': 217, 'xor': 97, 'imul': 68, 'movabs': 65, 'lea': 23, 'call': 20, 'sub': 15, 'shr': 14}`
- Direct calls: 11
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb17edc14dcacc2c0, 0xe4c5ba714047d274, 0xee60b9a13547f8, 0x35402c95481f4283`
- Callers: 0

### All 5 VAs in cluster:

`0x140139a08, 0x14019b5a7, 0x14022b585, 0x14010fb5e, 0x1400d03f8`

---

## Cluster #72: 5 functions (0.09%, cumul 90.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140161516` (389 B)

- End VA: `0x14016169b`
- Instructions: 108
- Top mnemonics: `{'mov': 26, 'xor': 10, 'push': 8, 'imul': 8, 'pop': 8, 'movabs': 7, 'add': 7, 'shr': 5}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6db467936113eeeb, 0xc564ca3c64d55ec, 0x26fb28c613360afc, 0x8a43d028f87d133`
- Callers: 0

### All 5 VAs in cluster:

`0x140161516, 0x1401ba57f, 0x1401a7913, 0x1401a4819, 0x140230118`

---

## Cluster #73: 5 functions (0.09%, cumul 90.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402648c0` (2567 B)

- End VA: `0x1402652c7`
- Instructions: 605
- Top mnemonics: `{'mov': 138, 'add': 78, 'cmp': 40, 'lea': 31, 'sub': 28, 'movd': 28, 'movq': 24, 'and': 16}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x1402648c0, 0x140267480, 0x140264240, 0x140263c40, 0x140277e20`

---

## Cluster #74: 4 functions (0.07%, cumul 90.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140004ed0` (393 B)

- End VA: `0x140005059`
- Instructions: 122
- Top mnemonics: `{'mov': 46, 'pop': 16, 'test': 13, 'call': 11, 'push': 8, 'jne': 8, 'je': 5, 'xor': 3}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x140004ed0, 0x140004300, 0x140004830, 0x140005150`

---

## Cluster #75: 4 functions (0.07%, cumul 90.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400fa3f2` (453 B)

- End VA: `0x1400fa5b7`
- Instructions: 102
- Top mnemonics: `{'mov': 20, 'imul': 14, 'xor': 14, 'movabs': 11, 'cmp': 9, 'jmp': 5, 'shr': 4, 'push': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x80cee7b890b6fa7, 0xc04a265d8fe655d0, 0x44f46a331f24b89b, 0x265c5f40eddde736`
- Callers: 0

### All 4 VAs in cluster:

`0x1400fa3f2, 0x140231264, 0x14002fdbc, 0x140230380`

---

## Cluster #76: 4 functions (0.07%, cumul 90.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x1400f866b` (186 B)

- End VA: `0x1400f8725`
- Instructions: 52
- Top mnemonics: `{'mov': 12, 'imul': 5, 'xor': 5, 'push': 4, 'movabs': 4, 'cmp': 4, 'pop': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2b54264da2d57ee1, 0x21f094dae0ba411a, 0xef9e08e78775d07e`
- Callers: 0

### All 4 VAs in cluster:

`0x1400f866b, 0x14003cdad, 0x1401764c0, 0x140227243`

---

## Cluster #77: 4 functions (0.07%, cumul 91.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, jae`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14009c49e` (1640 B)

- End VA: `0x14009cb06`
- Instructions: 439
- Top mnemonics: `{'mov': 196, 'cmp': 44, 'jae': 22, 'movabs': 21, 'add': 19, 'shr': 14, 'sub': 13, 'imul': 13}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x155ba305af948f59, 0x870466d228b56eb4, 0x2c9beca9427123bc, 0x152b5f54721e55cd`
- Callers: 0

### All 4 VAs in cluster:

`0x14009c49e, 0x140048d6c, 0x14009cd6b, 0x1401fed7f`

---

## Cluster #78: 4 functions (0.07%, cumul 91.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14009cb06` (303 B)

- End VA: `0x14009cc35`
- Instructions: 85
- Top mnemonics: `{'mov': 24, 'movabs': 7, 'cmp': 7, 'push': 6, 'pop': 6, 'imul': 5, 'xor': 5, 'shl': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc725b70984c45dd, 0x7a04744712980156, 0xce97bd4ec1987046, 0x5a6b062dd1280eaf`
- Callers: 0

### All 4 VAs in cluster:

`0x14009cb06, 0x14009d37d, 0x1400493a1, 0x14020ae2f`

---

## Cluster #79: 4 functions (0.07%, cumul 91.15%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400510fc` (251 B)

- End VA: `0x1400511f7`
- Instructions: 50
- Top mnemonics: `{'movabs': 11, 'mov': 9, 'imul': 9, 'xor': 7, 'shr': 4, 'sub': 2, 'neg': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xbcb5c6ea29191de0, 0xe8398297f3ee5cf6, 0xbbd1e2df054d91a1, 0x1a8041050ffa293e`
- Callers: 0

### All 4 VAs in cluster:

`0x1400510fc, 0x1400b5cfa, 0x1401d2208, 0x1401d2dea`

---

## Cluster #80: 4 functions (0.07%, cumul 91.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400ab809` (316 B)

- End VA: `0x1400ab945`
- Instructions: 82
- Top mnemonics: `{'mov': 14, 'pop': 10, 'xor': 8, 'movabs': 7, 'imul': 7, 'je': 7, 'push': 5, 'test': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x30997718f3681399, 0x521ca673064a1fa3, 0xc72ff5d78f060f2f, 0x30997718f3681399`
- Callers: 0

### All 4 VAs in cluster:

`0x1400ab809, 0x1400511f7, 0x14023dc1b, 0x14011c562`

---

## Cluster #81: 4 functions (0.07%, cumul 91.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400a2b1f` (550 B)

- End VA: `0x1400a2d45`
- Instructions: 137
- Top mnemonics: `{'mov': 32, 'xor': 12, 'movabs': 11, 'imul': 11, 'push': 8, 'cmp': 8, 'add': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x3cd6548c884cd580, 0x390202a02d423a70, 0x599df96c0d86aaf6, 0x53837660389224d`
- Callers: 0

### All 4 VAs in cluster:

`0x1400a2b1f, 0x1401177d8, 0x14010a64d, 0x140053c8c`

---

## Cluster #82: 4 functions (0.07%, cumul 91.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14013a74e` (3071 B)

- End VA: `0x14013b34d`
- Instructions: 583
- Top mnemonics: `{'mov': 231, 'xor': 91, 'imul': 70, 'movabs': 64, 'call': 19, 'sub': 17, 'shr': 13, 'lea': 12}`
- Direct calls: 8
- Indirect calls: 11
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xaabb4d06e30b4718, 0xb3e5ef4168828595, 0xcd18991a332bf5a8, 0xa50bed8b626cba78`
- Callers: 0

### All 4 VAs in cluster:

`0x14013a74e, 0x14012290d, 0x140055dbc, 0x14024453e`

---

## Cluster #83: 4 functions (0.07%, cumul 91.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14010a94c` (338 B)

- End VA: `0x14010aa9e`
- Instructions: 92
- Top mnemonics: `{'mov': 15, 'xor': 14, 'push': 8, 'cmp': 8, 'pop': 8, 'movabs': 7, 'imul': 7, 'add': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1ada95a0fc4116eb, 0x37aadc91242dd235, 0x625ec305a13d63d4, 0xfb24eb5047b0e954`
- Callers: 0

### All 4 VAs in cluster:

`0x14010a94c, 0x140117fab, 0x1401fcfc6, 0x14006833e`

---

## Cluster #84: 4 functions (0.07%, cumul 91.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, shl`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140103e49` (550 B)

- End VA: `0x14010406f`
- Instructions: 140
- Top mnemonics: `{'mov': 43, 'movabs': 13, 'shl': 11, 'add': 9, 'push': 8, 'imul': 8, 'xor': 8, 'pop': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8f78239e39c1a79d, 0x6cb71f2e358f4c1c, 0xff48d2151ba76f39, 0xb1befad119f59646`
- Callers: 0

### All 4 VAs in cluster:

`0x140103e49, 0x14009d497, 0x140104190, 0x14015acdb`

---

## Cluster #85: 4 functions (0.07%, cumul 91.57%)

- **Size bucket**: ?
- **Prologue**: `sub -> movss -> xorps -> movaps`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402738d0` (359 B)

- End VA: `0x140273a37`
- Instructions: 69
- Top mnemonics: `{'movaps': 21, 'addss': 19, 'mulss': 17, 'xorps': 4, 'cvtsi2ss': 4, 'sub': 1, 'movss': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 4 VAs in cluster:

`0x1402738d0, 0x140273a40, 0x140273bb0, 0x140273d20`

---

## Cluster #86: 3 functions (0.05%, cumul 91.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140002490` (315 B)

- End VA: `0x1400025cb`
- Instructions: 96
- Top mnemonics: `{'mov': 30, 'test': 10, 'push': 8, 'pop': 8, 'lea': 6, 'xor': 5, 'je': 4, 'jne': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x140002490, 0x140002360, 0x140002260`

---

## Cluster #87: 3 functions (0.05%, cumul 91.68%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140006f10` (276 B)

- End VA: `0x140007024`
- Instructions: 84
- Top mnemonics: `{'mov': 30, 'test': 6, 'je': 6, 'push': 5, 'pop': 5, 'xor': 4, 'cmp': 4, 'sub': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x140006f10, 0x140007130, 0x140006d00`

---

## Cluster #88: 3 functions (0.05%, cumul 91.74%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14001f28f` (1045 B)

- End VA: `0x14001f6a4`
- Instructions: 243
- Top mnemonics: `{'xor': 42, 'imul': 37, 'mov': 28, 'movabs': 22, 'add': 19, 'cmp': 12, 'movzx': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1eaf8d04eef12a4e, 0x831ccfc32ac0ce47, 0x95a5dc7eab9a55f8, 0x9d3aac4f54988578`
- Callers: 0

### All 3 VAs in cluster:

`0x14001f28f, 0x140140953, 0x1402423e6`

---

## Cluster #89: 3 functions (0.05%, cumul 91.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14002d4b2` (771 B)

- End VA: `0x14002d7b5`
- Instructions: 188
- Top mnemonics: `{'mov': 65, 'xor': 23, 'imul': 19, 'movabs': 15, 'cmp': 9, 'add': 9, 'push': 8, 'pop': 8}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x747bdbee9b4930e3, 0x509139470e2d0440, 0x1d9f4d19ea8b77ae, 0x3283a46ac5117da8`
- Callers: 0

### All 3 VAs in cluster:

`0x14002d4b2, 0x140088d56, 0x1400e75e7`

---

## Cluster #90: 3 functions (0.05%, cumul 91.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14003fa4f` (3613 B)

- End VA: `0x14004086c`
- Instructions: 732
- Top mnemonics: `{'mov': 229, 'movabs': 108, 'imul': 90, 'xor': 83, 'call': 35, 'sub': 31, 'neg': 19, 'shr': 18}`
- Direct calls: 3
- Indirect calls: 32
- IAT refs: []
- Hot constants: `0xcd50c1477a23612c, 0x937ebad3df07a9c7, 0xff51afd7ed558ccd, 0x3d498865ccab30d4, 0xffffffffffff`
- Callers: 0

### All 3 VAs in cluster:

`0x14003fa4f, 0x140094026, 0x1401c07d6`

---

## Cluster #91: 3 functions (0.05%, cumul 91.90%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1402149d8` (188 B)

- End VA: `0x140214a94`
- Instructions: 48
- Top mnemonics: `{'mov': 20, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'sub': 2, 'je': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe9291e4f80f779e5, 0x4b2c8a3d43147ecb, 0xa99fd5a3004eb881`
- Callers: 0

### All 3 VAs in cluster:

`0x1402149d8, 0x14004c8f0, 0x14004d657`

---

## Cluster #92: 3 functions (0.05%, cumul 91.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140052d16` (331 B)

- End VA: `0x140052e61`
- Instructions: 86
- Top mnemonics: `{'mov': 19, 'xor': 8, 'push': 6, 'movabs': 6, 'pop': 6, 'imul': 5, 'add': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xdeb39fa58fc72b9, 0xdfa7962fe7f91426, 0x7b3247ffc87231e6, 0xaf659c7fc7219d9c`
- Callers: 0

### All 3 VAs in cluster:

`0x140052d16, 0x1401e151a, 0x140088fbd`

---

## Cluster #93: 3 functions (0.05%, cumul 92.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> lea`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400612ec` (31 B)

- End VA: `0x14006130b`
- Instructions: 8
- Top mnemonics: `{'mov': 2, 'push': 1, 'sub': 1, 'lea': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 3 VAs in cluster:

`0x1400612ec, 0x1400b81da, 0x1400d2848`

---

## Cluster #94: 3 functions (0.05%, cumul 92.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401e3388` (537 B)

- End VA: `0x1401e35a1`
- Instructions: 135
- Top mnemonics: `{'mov': 30, 'pop': 16, 'movabs': 14, 'xor': 14, 'imul': 11, 'push': 8, 'je': 6, 'cmp': 6}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc3c519dc8685bdcc, 0x238340216c78896f, 0xd479098c1bd953e0, 0x427c495441ba1ce7`
- Callers: 0

### All 3 VAs in cluster:

`0x1401e3388, 0x1401f938a, 0x140061ec0`

---

## Cluster #95: 3 functions (0.05%, cumul 92.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140066e22` (260 B)

- End VA: `0x140066f26`
- Instructions: 62
- Top mnemonics: `{'mov': 11, 'xor': 9, 'movabs': 8, 'imul': 8, 'shr': 4, 'push': 3, 'lea': 3, 'add': 3}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6665679395ab62a8, 0xcebaaed98e7134a6, 0xffffffffffff, 0xc3fb66b880dc7311`
- Callers: 0

### All 3 VAs in cluster:

`0x140066e22, 0x1400d903e, 0x14020a872`

---

## Cluster #96: 3 functions (0.05%, cumul 92.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400676bd` (247 B)

- End VA: `0x1400677b4`
- Instructions: 68
- Top mnemonics: `{'mov': 15, 'xor': 7, 'push': 5, 'imul': 5, 'pop': 5, 'movabs': 4, 'movzx': 4, 'shr': 3}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x36da0476308af1bd, 0xb6ac50abed42ee41, 0x8fe0089d5c542a92`
- Callers: 0

### All 3 VAs in cluster:

`0x1400676bd, 0x1400687b4, 0x14007bde4`

---

## Cluster #97: 3 functions (0.05%, cumul 92.22%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14006b1a6` (195 B)

- End VA: `0x14006b269`
- Instructions: 41
- Top mnemonics: `{'mov': 18, 'xor': 5, 'movabs': 4, 'imul': 4, 'shr': 3, 'sub': 2, 'push': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8b8708bae2d7d0a1, 0x969f7dadec75edde, 0xb7bbfee82008fe38`
- Callers: 0

### All 3 VAs in cluster:

`0x14006b1a6, 0x14017d7c6, 0x140162594`

---

## Cluster #98: 3 functions (0.05%, cumul 92.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140150062` (227 B)

- End VA: `0x140150145`
- Instructions: 58
- Top mnemonics: `{'mov': 12, 'movabs': 9, 'xor': 8, 'imul': 7, 'shr': 4, 'push': 3, 'pop': 3, 'mul': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa0febea400399587, 0x453557b0bdc78910, 0xf94e79399f2bbf2e, 0x7101d462fc71f301`
- Callers: 0

### All 3 VAs in cluster:

`0x140150062, 0x140097d8e, 0x140097cd4`

---

## Cluster #99: 3 functions (0.05%, cumul 92.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400fffd5` (2191 B)

- End VA: `0x140100864`
- Instructions: 527
- Top mnemonics: `{'mov': 240, 'call': 35, 'movabs': 31, 'cmp': 31, 'lea': 24, 'sub': 22, 'imul': 19, 'xor': 19}`
- Direct calls: 26
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6b7671832119875b, 0x3f7412c978a3386a, 0xec428ab927bb9d13, 0x2baf5bad8e8b32a2`
- Callers: 0
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x1400fffd5, 0x140156a6b, 0x14009a8b6`

---

## Cluster #100: 3 functions (0.05%, cumul 92.38%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140212529` (202 B)

- End VA: `0x1402125f3`
- Instructions: 52
- Top mnemonics: `{'mov': 11, 'imul': 6, 'xor': 6, 'cmp': 5, 'movabs': 4, 'shr': 3, 'jne': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x56a007c797aa84f8, 0xe0ba2929e4903d40, 0x127fce7961219684`
- Callers: 0

### All 3 VAs in cluster:

`0x140212529, 0x1400a338f, 0x1401a748e`

---

## Cluster #101: 3 functions (0.05%, cumul 92.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400c7788` (14753 B)

- End VA: `0x1400cb129`
- Instructions: 3306
- Top mnemonics: `{'mov': 516, 'xor': 443, 'lea': 314, 'jmp': 300, 'movabs': 294, 'imul': 267, 'cmp': 187, 'movzx': 119}`
- Direct calls: 11
- Indirect calls: 36
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xba656882851e9bd, 0xfc02f8c4d8f43ab7, 0x9984839c9b75db6a, 0xc25df24c0f4de90a`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 3 VAs in cluster:

`0x1400c7788, 0x1401f820e, 0x140116a61`

---

## Cluster #102: 3 functions (0.05%, cumul 92.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14016a2c3` (4893 B)

- End VA: `0x14016b5e0`
- Instructions: 903
- Top mnemonics: `{'mov': 298, 'movabs': 128, 'xor': 127, 'imul': 111, 'call': 47, 'sub': 39, 'lea': 37, 'shr': 14}`
- Direct calls: 13
- Indirect calls: 34
- IAT refs: []
- String refs (1):
  - `0x14016a743` -> `0x14031d47e`: `W:\EasyAntiCheat_EOS\`
- Hot constants: `0xff51afd7ed558ccd, 0xadee894398553717, 0x8d27df1d23e71df7, 0x738d27f49a331179, 0xbe09094f60ec9d85`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 3 VAs in cluster:

`0x14016a2c3, 0x1400cdbd2, 0x140122044`

---

## Cluster #103: 3 functions (0.05%, cumul 92.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401be860` (33 B)

- End VA: `0x1401be881`
- Instructions: 10
- Top mnemonics: `{'mov': 2, 'push': 2, 'pop': 2, 'sub': 1, 'lea': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1401be860, 0x1401d5c82, 0x1400d5500`

---

## Cluster #104: 3 functions (0.05%, cumul 92.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140100b07` (2192 B)

- End VA: `0x140101397`
- Instructions: 530
- Top mnemonics: `{'mov': 243, 'call': 35, 'cmp': 31, 'movabs': 29, 'lea': 23, 'sub': 22, 'add': 20, 'imul': 19}`
- Direct calls: 26
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf46593a7e68db0c9, 0x4549ca323a064314, 0xc9fa25f4cd394bd, 0xf2914a2daafdd5f8`
- Callers: 0
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x140100b07, 0x1401b2045, 0x1401a5182`

---

## Cluster #105: 3 functions (0.05%, cumul 92.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1401a367d` (3187 B)

- End VA: `0x1401a42f0`
- Instructions: 831
- Top mnemonics: `{'mov': 224, 'xor': 106, 'imul': 76, 'cmp': 62, 'je': 48, 'jmp': 40, 'movzx': 32, 'or': 28}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xd1dabdbd47174ef4, 0x3da98d401a4060b1, 0xc0000000010101, 0x915541ea470a220`
- Callers: 0

### All 3 VAs in cluster:

`0x1401a367d, 0x1401a311f, 0x14021170a`

---

## Cluster #106: 3 functions (0.05%, cumul 92.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140262760` (1490 B)

- End VA: `0x140262d32`
- Instructions: 351
- Top mnemonics: `{'mov': 150, 'cmp': 29, 'jmp': 19, 'call': 16, 'lea': 15, 'sub': 11, 'add': 11, 'test': 10}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x140262760, 0x140269e20, 0x14025e848`

---

## Cluster #107: 3 functions (0.05%, cumul 92.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `jmp, lock cmpxchg`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14038ed52` (79 B)

- End VA: `0x14038eda1`
- Instructions: 14
- Top mnemonics: `{'mov': 8, 'jmp': 2, 'lock cmpxchg': 1, 'pushfq': 1, 'pop': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x14038ed52, 0x1403a99e2, 0x14041ab57`

---

## Cluster #108: 3 functions (0.05%, cumul 92.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `jmp, xsetbv`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140443fb2` (68 B)

- End VA: `0x140443ff6`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'jmp': 2, 'xsetbv': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x140443fb2, 0x140396c53, 0x1403d00f3`

---

## Cluster #109: 2 functions (0.04%, cumul 92.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140003d80` (446 B)

- End VA: `0x140003f3e`
- Instructions: 132
- Top mnemonics: `{'mov': 43, 'test': 17, 'lea': 12, 'xor': 10, 'jne': 9, 'call': 9, 'push': 8, 'pop': 8}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x140003d80, 0x1400039c0`

---

## Cluster #110: 2 functions (0.04%, cumul 92.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140004550` (183 B)

- End VA: `0x140004607`
- Instructions: 43
- Top mnemonics: `{'mov': 24, 'test': 4, 'call': 3, 'push': 2, 'je': 2, 'jne': 2, 'pop': 2, 'sub': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x140004550, 0x140004a60`

---

## Cluster #111: 2 functions (0.04%, cumul 92.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140008640` (570 B)

- End VA: `0x14000887a`
- Instructions: 164
- Top mnemonics: `{'mov': 39, 'movzx': 39, 'add': 19, 'shl': 15, 'or': 15, 'push': 8, 'pop': 8, 'and': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x140008640, 0x140008880`

---

## Cluster #112: 2 functions (0.04%, cumul 92.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140008d20` (732 B)

- End VA: `0x140008ffc`
- Instructions: 216
- Top mnemonics: `{'mov': 55, 'sub': 24, 'shr': 21, 'movzx': 18, 'and': 18, 'nop': 15, 'shrx': 15, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x140008d20, 0x140008a80`

---

## Cluster #113: 2 functions (0.04%, cumul 92.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140009860` (1401 B)

- End VA: `0x140009dd9`
- Instructions: 396
- Top mnemonics: `{'mov': 75, 'movzx': 42, 'shr': 42, 'shrx': 30, 'andn': 30, 'nop': 29, 'add': 20, 'cmp': 12}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 2 VAs in cluster:

`0x140009860, 0x140009300`

---

## Cluster #114: 2 functions (0.04%, cumul 93.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14000a820` (628 B)

- End VA: `0x14000aa94`
- Instructions: 175
- Top mnemonics: `{'mov': 54, 'shr': 22, 'add': 20, 'shrx': 14, 'bzhi': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 2 VAs in cluster:

`0x14000a820, 0x14000a360`

---

## Cluster #115: 2 functions (0.04%, cumul 93.06%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14008091f` (222 B)

- End VA: `0x1400809fd`
- Instructions: 67
- Top mnemonics: `{'mov': 24, 'xor': 8, 'imul': 5, 'shr': 5, 'movabs': 3, 'nop': 3, 'shl': 2, 'rdmsr': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb9c159918a73a19c, 0xe8da7f1eaba4b118`
- Callers: 0

### All 2 VAs in cluster:

`0x14008091f, 0x14000eec4`

---

## Cluster #116: 2 functions (0.04%, cumul 93.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14000fcd2` (782 B)

- End VA: `0x14000ffe0`
- Instructions: 189
- Top mnemonics: `{'mov': 63, 'xor': 36, 'imul': 20, 'movabs': 11, 'push': 8, 'pop': 8, 'lea': 7, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xba043e2e0f619b90, 0x92953dd2a0ea5e6, 0xff51afd7ed558ccd, 0x52dcc829f7821a63, 0x7c4afcf09d63c612`
- Callers: 0

### All 2 VAs in cluster:

`0x14000fcd2, 0x1402403f7`

---

## Cluster #117: 2 functions (0.04%, cumul 93.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14002f08e` (481 B)

- End VA: `0x14002f26f`
- Instructions: 120
- Top mnemonics: `{'mov': 22, 'pop': 16, 'xor': 14, 'movabs': 13, 'imul': 13, 'push': 8, 'sub': 6, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2ef50a4f78d53122, 0xe876712cf4385f8d, 0x7b04835edbd2beb8, 0xb8bfe569f8608144`
- Callers: 0

### All 2 VAs in cluster:

`0x14002f08e, 0x14012bea4`

---

## Cluster #118: 2 functions (0.04%, cumul 93.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int`

### Representative function: `0x14003d76f` (2115 B)

- End VA: `0x14003dfb2`
- Instructions: 465
- Top mnemonics: `{'mov': 149, 'movabs': 56, 'xor': 54, 'imul': 50, 'cmp': 25, 'add': 19, 'sub': 13, 'jne': 12}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Hot constants: `0x722900f48251e4c0, 0xff51afd7ed558ccd, 0xd7b9fbd32c685620, 0xaf06cb2734c2a8c9, 0x7f6dfe1badc80836`
- Callers: 0

### All 2 VAs in cluster:

`0x14003d76f, 0x14004ede7`

---

## Cluster #119: 2 functions (0.04%, cumul 93.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int`

### Representative function: `0x14004b82e` (4154 B)

- End VA: `0x14004c868`
- Instructions: 844
- Top mnemonics: `{'mov': 315, 'xor': 66, 'movabs': 60, 'cmp': 56, 'imul': 54, 'lea': 47, 'jne': 31, 'je': 26}`
- Direct calls: 4
- Indirect calls: 15
- IAT refs: []
- Hot constants: `0xaadba254931fb033, 0xff51afd7ed558ccd, 0x15415b016bd25dbe, 0x97ffdba1742126e8, 0x53b4135084e6d2b1`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x14004b82e, 0x1401e1640`

---

## Cluster #120: 2 functions (0.04%, cumul 93.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movaps, pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14018c520` (82 B)

- End VA: `0x14018c572`
- Instructions: 30
- Top mnemonics: `{'push': 8, 'pop': 8, 'movaps': 7, 'mov': 2, 'sub': 1, 'lea': 1, 'xorps': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x14018c520, 0x14004d2f4`

---

## Cluster #121: 2 functions (0.04%, cumul 93.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14006718f` (206 B)

- End VA: `0x14006725d`
- Instructions: 55
- Top mnemonics: `{'mov': 9, 'xor': 6, 'shr': 5, 'test': 5, 'movabs': 4, 'imul': 4, 'push': 2, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x85819f0639bcd922, 0xc06cb06deca7bda7, 0xfc47ee651e20209b`
- Callers: 0

### All 2 VAs in cluster:

`0x14006718f, 0x140234410`

---

## Cluster #122: 2 functions (0.04%, cumul 93.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> test`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14006725d` (180 B)

- End VA: `0x140067311`
- Instructions: 50
- Top mnemonics: `{'xor': 8, 'mov': 7, 'imul': 4, 'add': 4, 'test': 3, 'je': 3, 'movabs': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x16cb25eac92a24b2, 0x4a74564646757415`
- Callers: 0

### All 2 VAs in cluster:

`0x14006725d, 0x1400d105c`

---

## Cluster #123: 2 functions (0.04%, cumul 93.34%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400685c6` (218 B)

- End VA: `0x1400686a0`
- Instructions: 57
- Top mnemonics: `{'mov': 14, 'xor': 7, 'imul': 6, 'movabs': 4, 'shr': 4, 'sub': 3, 'je': 3, 'test': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x12225a1d9db265e1, 0x7e568a7181aeaadb, 0xead0544fb592866e`
- Callers: 0

### All 2 VAs in cluster:

`0x1400685c6, 0x1401a7a6b`

---

## Cluster #124: 2 functions (0.04%, cumul 93.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140242c08` (222 B)

- End VA: `0x140242ce6`
- Instructions: 51
- Top mnemonics: `{'mov': 11, 'imul': 9, 'xor': 9, 'movabs': 5, 'shr': 3, 'push': 2, 'xchg': 2, 'pop': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xa5cfc3fdf59edfce, 0xff51afd7ed558ccd, 0x8608f199981988e4, 0xc69b32a95db6c554, 0x6e5b372b62f64f82`
- Callers: 0

### All 2 VAs in cluster:

`0x140242c08, 0x1400808bb`

---

## Cluster #125: 2 functions (0.04%, cumul 93.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400819cf` (299 B)

- End VA: `0x140081afa`
- Instructions: 90
- Top mnemonics: `{'mov': 18, 'push': 8, 'pop': 8, 'lea': 7, 'add': 7, 'xor': 6, 'test': 5, 'imul': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 2 VAs in cluster:

`0x1400819cf, 0x14011d5bc`

---

## Cluster #126: 2 functions (0.04%, cumul 93.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14009cc83` (232 B)

- End VA: `0x14009cd6b`
- Instructions: 66
- Top mnemonics: `{'mov': 15, 'add': 7, 'xor': 7, 'movabs': 5, 'imul': 4, 'shr': 4, 'cmp': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2fd1fa1f63dc7d4c, 0x295612c29089c501, 0x99696724421b1718, 0x168e716d55ca95ff`
- Callers: 0

### All 2 VAs in cluster:

`0x14009cc83, 0x14009c3b9`

---

## Cluster #127: 2 functions (0.04%, cumul 93.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1400a1ffd` (2115 B)

- End VA: `0x1400a2840`
- Instructions: 446
- Top mnemonics: `{'mov': 196, 'xor': 41, 'nop': 37, 'movabs': 35, 'imul': 31, 'call': 18, 'sub': 12, 'je': 12}`
- Direct calls: 0
- Indirect calls: 18
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xff4526ed9a56c0f, 0xacdec66330c8ae26, 0x64dcd69173bdc4bb, 0x4069e52832f4c458`
- Callers: 0

### All 2 VAs in cluster:

`0x1400a1ffd, 0x1400c74b2`

---

## Cluster #128: 2 functions (0.04%, cumul 93.52%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400f68da` (252 B)

- End VA: `0x1400f69d6`
- Instructions: 51
- Top mnemonics: `{'movabs': 11, 'mov': 10, 'imul': 9, 'xor': 7, 'shr': 4, 'sub': 2, 'neg': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xfc2d95a2fde60f21, 0xd937788eecb5b446, 0xc0c17d1d84a1a8f5, 0x734525b8a405bd87`
- Callers: 0

### All 2 VAs in cluster:

`0x1400f68da, 0x1400c4183`

---

## Cluster #129: 2 functions (0.04%, cumul 93.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400cb9a9` (709 B)

- End VA: `0x1400cbc6e`
- Instructions: 156
- Top mnemonics: `{'mov': 42, 'movabs': 20, 'xor': 20, 'imul': 14, 'push': 8, 'pop': 8, 'cmp': 6, 'lea': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x287a4fde9c2c4ce4, 0x23ef1ac0e7e12848, 0xaec41ceac1d3bc2, 0x78b67cc8da25a1f7`
- Callers: 0

### All 2 VAs in cluster:

`0x1400cb9a9, 0x1401d0d8e`

---

## Cluster #130: 2 functions (0.04%, cumul 93.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400f9498` (3930 B)

- End VA: `0x1400fa3f2`
- Instructions: 831
- Top mnemonics: `{'mov': 163, 'xor': 137, 'imul': 122, 'movabs': 76, 'cmp': 75, 'jmp': 39, 'je': 31, 'movzx': 28}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x254013974bec6e99, 0xa4da706b48eda4c4, 0xfb02d142b88c83f7, 0xa1da51b9bb283c69`
- Callers: 2

### All 2 VAs in cluster:

`0x1400f9498, 0x1400d3a1c`

---

## Cluster #131: 2 functions (0.04%, cumul 93.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140214a94` (202 B)

- End VA: `0x140214b5e`
- Instructions: 64
- Top mnemonics: `{'pop': 14, 'mov': 11, 'push': 7, 'imul': 5, 'movabs': 4, 'xor': 4, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xef118cf8892a9589, 0x4d75a93f86dacf8d, 0x87c2863234ed2f45`
- Callers: 0

### All 2 VAs in cluster:

`0x140214a94, 0x1400d4704`

---

## Cluster #132: 2 functions (0.04%, cumul 93.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `lea, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400dc117` (65 B)

- End VA: `0x1400dc158`
- Instructions: 24
- Top mnemonics: `{'push': 7, 'pop': 7, 'lea': 2, 'mov': 1, 'sub': 1, 'movabs': 1, 'xor': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x351b0dc60422d885`
- Callers: 0

### All 2 VAs in cluster:

`0x1400dc117, 0x1400dc158`

---

## Cluster #133: 2 functions (0.04%, cumul 93.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1401ce974` (2152 B)

- End VA: `0x1401cf1dc`
- Instructions: 429
- Top mnemonics: `{'mov': 125, 'movabs': 74, 'imul': 59, 'xor': 45, 'sub': 23, 'call': 20, 'neg': 14, 'shr': 11}`
- Direct calls: 1
- Indirect calls: 19
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4f226cb873900752, 0xcf3e0c0630fce07, 0x2f7fd266f46d41ee, 0xb72fd2e133bbc52`
- Callers: 0

### All 2 VAs in cluster:

`0x1401ce974, 0x1400eb03b`

---

## Cluster #134: 2 functions (0.04%, cumul 93.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400ee067` (6666 B)

- End VA: `0x1400efa71`
- Instructions: 1381
- Top mnemonics: `{'mov': 395, 'xor': 279, 'imul': 195, 'movabs': 163, 'cmp': 57, 'lea': 47, 'add': 44, 'jne': 39}`
- Direct calls: 25
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf980b099ac3e91cc, 0x770805b78a5274a4, 0xe33b432ba784f798, 0x3d9a608eb0dbc6c3`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1400ee067, 0x140240062`

---

## Cluster #135: 2 functions (0.04%, cumul 93.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400f149b` (155 B)

- End VA: `0x1400f1536`
- Instructions: 38
- Top mnemonics: `{'mov': 13, 'movabs': 4, 'push': 3, 'pop': 3, 'call': 2, 'xor': 2, 'cmp': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0xde8d1dfb974e3a23, 0x7de51aed2d35c1f4`
- Callers: 0

### All 2 VAs in cluster:

`0x1400f149b, 0x14023f98a`

---

## Cluster #136: 2 functions (0.04%, cumul 93.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14012f743` (487 B)

- End VA: `0x14012f92a`
- Instructions: 111
- Top mnemonics: `{'mov': 31, 'movabs': 13, 'imul': 12, 'xor': 12, 'push': 7, 'pop': 7, 'sub': 4, 'shr': 4}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xdde8d5d3ef5c982a, 0xb1d87b31c6ec9c92, 0xc0d06d08bee85877, 0xe8fae4037c6d79aa`
- Callers: 0

### All 2 VAs in cluster:

`0x14012f743, 0x140109174`

---

## Cluster #137: 2 functions (0.04%, cumul 93.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14011142e` (179 B)

- End VA: `0x1401114e1`
- Instructions: 46
- Top mnemonics: `{'mov': 17, 'lea': 7, 'push': 5, 'pop': 5, 'call': 3, 'xor': 2, 'sub': 1, 'xorps': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x14011142e, 0x1401114e2`

---

## Cluster #138: 2 functions (0.04%, cumul 93.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14011736f` (1129 B)

- End VA: `0x1401177d8`
- Instructions: 271
- Top mnemonics: `{'mov': 124, 'sub': 25, 'call': 24, 'lea': 23, 'movabs': 17, 'xor': 15, 'imul': 12, 'push': 8}`
- Direct calls: 0
- Indirect calls: 24
- IAT refs: []
- Hot constants: `0x2001e3811035bd46, 0x193b3d74ab005e9c, 0xff51afd7ed558ccd, 0xfe84f51d44fec923, 0xa7aac916a4151ed6`
- Callers: 0

### All 2 VAs in cluster:

`0x14011736f, 0x14011790b`

---

## Cluster #139: 2 functions (0.04%, cumul 93.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140118a48` (2940 B)

- End VA: `0x1401195c4`
- Instructions: 668
- Top mnemonics: `{'mov': 280, 'imul': 117, 'add': 97, 'movabs': 51, 'xor': 46, 'shl': 11, 'sub': 10, 'and': 10}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x388fd77a3096f019, 0x84525626a19b8391, 0x5e9041bfb7f0cd92, 0xf62dcfec2530cb2f`
- Callers: 0

### All 2 VAs in cluster:

`0x140118a48, 0x1401180f3`

---

## Cluster #140: 2 functions (0.04%, cumul 93.95%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140134390` (181 B)

- End VA: `0x140134445`
- Instructions: 40
- Top mnemonics: `{'mov': 11, 'movabs': 6, 'xor': 6, 'imul': 5, 'shr': 3, 'sub': 2, 'push': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc918fdfe437f9f7d, 0x7e128d867dc607d5, 0x273b4dda18da3c4, 0x2e5ea7e8c490bbe4`
- Callers: 0

### All 2 VAs in cluster:

`0x140134390, 0x1401a7271`

---

## Cluster #141: 2 functions (0.04%, cumul 93.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14013c84c` (320 B)

- End VA: `0x14013c98c`
- Instructions: 85
- Top mnemonics: `{'xor': 16, 'mov': 13, 'imul': 11, 'movabs': 9, 'shr': 6, 'je': 5, 'cmp': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x96decbc3eeaae0e, 0x5554e9bcfb195e01, 0xfb4b3338cb4ac6e4, 0x5a3e4e2bec7cc57b`
- Callers: 0

### All 2 VAs in cluster:

`0x14013c84c, 0x14013b34d`

---

## Cluster #142: 2 functions (0.04%, cumul 94.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140229e34` (698 B)

- End VA: `0x14022a0ee`
- Instructions: 178
- Top mnemonics: `{'mov': 36, 'xor': 14, 'cmp': 14, 'add': 12, 'movabs': 11, 'imul': 9, 'push': 8, 'lea': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x799175ffe478a4cc, 0xcdd93527cc3f5b57, 0xb02ba06b2c30e679, 0x7fabd8d90062efbf`
- Callers: 0

### All 2 VAs in cluster:

`0x140229e34, 0x14014f514`

---

## Cluster #143: 2 functions (0.04%, cumul 94.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140160cbd` (1703 B)

- End VA: `0x140161364`
- Instructions: 417
- Top mnemonics: `{'mov': 99, 'xor': 52, 'cmp': 35, 'imul': 33, 'or': 21, 'je': 18, 'movabs': 17, 'lea': 17}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xcf8a309526eb9530, 0x29269a4049f91f78, 0x83d7bad349140d1f, 0xdff787a217d58ece`
- Callers: 0

### All 2 VAs in cluster:

`0x140160cbd, 0x1401b7c90`

---

## Cluster #144: 2 functions (0.04%, cumul 94.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movdqa, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401737ce` (2568 B)

- End VA: `0x1401741d6`
- Instructions: 549
- Top mnemonics: `{'mov': 148, 'xor': 48, 'movdqa': 45, 'paddd': 32, 'sha256rnds2': 32, 'add': 23, 'pshufd': 21, 'movabs': 20}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xebc2339d9ee6b116, 0xff51afd7ed558ccd, 0xc81b19fa6aaa61af, 0x7719378bbc597985, 0xc3eb744c95098c8e`
- Callers: 0

### All 2 VAs in cluster:

`0x1401737ce, 0x140243410`

---

## Cluster #145: 2 functions (0.04%, cumul 94.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402412ca` (766 B)

- End VA: `0x1402415c8`
- Instructions: 196
- Top mnemonics: `{'mov': 58, 'xor': 36, 'movabs': 17, 'add': 12, 'imul': 11, 'push': 8, 'cmp': 8, 'jne': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xdccfa3141b022e22, 0x28357bfed91626ba, 0xff51afd7ed558ccd, 0x6e381dcd8ed616ff, 0xd01c423d6660f01b`
- Callers: 0

### All 2 VAs in cluster:

`0x1402412ca, 0x1401b1d83`

---

## Cluster #146: 2 functions (0.04%, cumul 94.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401c60d9` (3430 B)

- End VA: `0x1401c6e3f`
- Instructions: 627
- Top mnemonics: `{'mov': 219, 'movabs': 85, 'xor': 66, 'imul': 62, 'nop': 47, 'call': 28, 'sub': 27, 'lea': 18}`
- Direct calls: 2
- Indirect calls: 26
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb553d3ebc658fa7c, 0x837a3bb00ea05132, 0x1762ba9b140eabe1, 0x6e3306fc5c9c393f`
- Callers: 0

### All 2 VAs in cluster:

`0x1401c60d9, 0x1401bb223`

---

## Cluster #147: 2 functions (0.04%, cumul 94.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401d6395` (949 B)

- End VA: `0x1401d674a`
- Instructions: 220
- Top mnemonics: `{'mov': 83, 'movabs': 26, 'xor': 22, 'imul': 21, 'nop': 17, 'sub': 9, 'call': 9, 'shr': 6}`
- Direct calls: 0
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8f081149e845b893, 0x262db536c47184e6, 0xe1822bd25c86df38, 0xeb045abb86facc9c`
- Callers: 0

### All 2 VAs in cluster:

`0x1401d6395, 0x14023c109`

---

## Cluster #148: 2 functions (0.04%, cumul 94.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401ea386` (1026 B)

- End VA: `0x1401ea788`
- Instructions: 227
- Top mnemonics: `{'mov': 54, 'movabs': 30, 'xor': 26, 'imul': 25, 'pop': 16, 'push': 8, 'add': 8, 'jmp': 8}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x57960457ccfb6bc0, 0x8d655d4ae5aeaca2, 0xd8b0f83b9b03abd2, 0xaca1ad3e9f3cd958`
- Callers: 0

### All 2 VAs in cluster:

`0x1401ea386, 0x1402154b2`

---

## Cluster #149: 2 functions (0.04%, cumul 94.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c5fc` (501 B)

- End VA: `0x14025c7f1`
- Instructions: 129
- Top mnemonics: `{'mov': 61, 'and': 18, 'shr': 12, 'jne': 8, 'cmp': 7, 'not': 6, 'jmp': 4, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x14025c5fc, 0x14025c494`

---

## Cluster #150: 2 functions (0.04%, cumul 94.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140261940` (1665 B)

- End VA: `0x140261fc1`
- Instructions: 410
- Top mnemonics: `{'mov': 160, 'cmp': 48, 'lea': 38, 'add': 32, 'sub': 18, 'nop': 9, 'jb': 9, 'jl': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x140261940, 0x140266760`

---

## Cluster #151: 2 functions (0.04%, cumul 94.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140261fe0` (1880 B)

- End VA: `0x140262738`
- Instructions: 450
- Top mnemonics: `{'mov': 139, 'cmp': 50, 'lea': 40, 'add': 34, 'movq': 33, 'sub': 21, 'paddb': 11, 'jne': 10}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x140261fe0, 0x140266d80`

---

## Cluster #152: 2 functions (0.04%, cumul 94.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140275900` (4567 B)

- End VA: `0x140276ad7`
- Instructions: 1101
- Top mnemonics: `{'mov': 371, 'cmp': 105, 'lea': 77, 'sub': 64, 'add': 49, 'and': 36, 'movzx': 34, 'jne': 34}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- String refs (1):
  - `0x1402759d3` -> `0x14031dbc8`: `A: identity`
- Callers: 3
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x140275900, 0x140262ec0`

---

## Cluster #153: 2 functions (0.04%, cumul 94.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140269060` (3490 B)

- End VA: `0x140269e02`
- Instructions: 786
- Top mnemonics: `{'mov': 400, 'add': 51, 'lea': 46, 'and': 46, 'sub': 38, 'cmp': 30, 'movzx': 26, 'inc': 22}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x140269060, 0x140267c60`

---

## Cluster #154: 2 functions (0.04%, cumul 94.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14026a400` (2610 B)

- End VA: `0x14026ae32`
- Instructions: 619
- Top mnemonics: `{'mov': 240, 'cmp': 54, 'lea': 39, 'add': 29, 'sub': 28, 'jne': 20, 'movzx': 18, 'jmp': 17}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5555555555555556, 0x6666666666666667`
- Callers: 1

### All 2 VAs in cluster:

`0x14026a400, 0x140274d40`

---

## Cluster #155: 2 functions (0.04%, cumul 94.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14026b9c0` (5337 B)

- End VA: `0x14026ce99`
- Instructions: 1395
- Top mnemonics: `{'mov': 366, 'lea': 129, 'add': 129, 'cmp': 90, 'movzx': 85, 'movq': 81, 'and': 63, 'shr': 61}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x14026b9c0, 0x14026cea0`

---

## Cluster #156: 2 functions (0.04%, cumul 94.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14026e240` (4751 B)

- End VA: `0x14026f4cf`
- Instructions: 1264
- Top mnemonics: `{'mov': 284, 'lea': 127, 'add': 117, 'cmp': 90, 'movq': 81, 'movzx': 81, 'and': 63, 'shr': 60}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x14026e240, 0x14026f4e0`

---

## Cluster #157: 2 functions (0.04%, cumul 94.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140270f60` (4264 B)

- End VA: `0x140272008`
- Instructions: 1114
- Top mnemonics: `{'mov': 291, 'add': 139, 'cmp': 128, 'sub': 98, 'lea': 74, 'movzx': 44, 'jmp': 39, 'and': 34}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x140270f60, 0x140270600`

---

## Cluster #158: 1 functions (0.02%, cumul 94.57%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> test`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140001020` (121 B)

- End VA: `0x140001099`
- Instructions: 37
- Top mnemonics: `{'mov': 9, 'cmp': 7, 'je': 5, 'jne': 4, 'test': 3, 'call': 2, 'push': 1, 'sub': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140001020`

---

## Cluster #159: 1 functions (0.02%, cumul 94.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140001b60` (316 B)

- End VA: `0x140001c9c`
- Instructions: 97
- Top mnemonics: `{'mov': 38, 'test': 10, 'call': 7, 'push': 6, 'lea': 6, 'jne': 6, 'pop': 6, 'je': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140001b60`

---

## Cluster #160: 1 functions (0.02%, cumul 94.61%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140001ca0` (398 B)

- End VA: `0x140001e2e`
- Instructions: 116
- Top mnemonics: `{'mov': 41, 'test': 15, 'lea': 9, 'call': 8, 'push': 7, 'pop': 7, 'jne': 6, 'cmove': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140001ca0`

---

## Cluster #161: 1 functions (0.02%, cumul 94.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> test`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140004280` (112 B)

- End VA: `0x1400042f0`
- Instructions: 39
- Top mnemonics: `{'mov': 10, 'test': 5, 'call': 4, 'jne': 4, 'pop': 4, 'push': 2, 'xor': 2, 'add': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x140004280`

---

## Cluster #162: 1 functions (0.02%, cumul 94.64%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400047d0` (85 B)

- End VA: `0x140004825`
- Instructions: 32
- Top mnemonics: `{'mov': 9, 'pop': 6, 'push': 3, 'test': 3, 'call': 2, 'je': 2, 'add': 2, 'jmp': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1400047d0`

---

## Cluster #163: 1 functions (0.02%, cumul 94.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> test`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400055d0` (470 B)

- End VA: `0x1400057a6`
- Instructions: 131
- Top mnemonics: `{'mov': 20, 'cmp': 20, 'add': 19, 'je': 17, 'jmp': 13, 'lea': 10, 'jne': 4, 'xor': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x1400055d0`

---

## Cluster #164: 1 functions (0.02%, cumul 94.68%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400057d0` (166 B)

- End VA: `0x140005876`
- Instructions: 49
- Top mnemonics: `{'mov': 18, 'xor': 4, 'cmp': 3, 'jne': 3, 'lea': 3, 'call': 3, 'push': 2, 'sub': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 1 VAs in cluster:

`0x1400057d0`

---

## Cluster #165: 1 functions (0.02%, cumul 94.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140005880` (94 B)

- End VA: `0x1400058de`
- Instructions: 35
- Top mnemonics: `{'mov': 8, 'test': 5, 'pop': 4, 'je': 3, 'jne': 3, 'push': 2, 'call': 2, 'add': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x140005880`

---

## Cluster #166: 1 functions (0.02%, cumul 94.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140007e50` (424 B)

- End VA: `0x140007ff8`
- Instructions: 122
- Top mnemonics: `{'mov': 36, 'add': 9, 'push': 8, 'movzx': 8, 'pop': 8, 'xor': 7, 'cmp': 7, 'test': 6}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140007e50`

---

## Cluster #167: 1 functions (0.02%, cumul 94.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, jmp`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140008000` (381 B)

- End VA: `0x14000817d`
- Instructions: 113
- Top mnemonics: `{'mov': 46, 'je': 9, 'jmp': 9, 'test': 8, 'cmp': 7, 'lea': 6, 'push': 5, 'call': 5}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140008000`

---

## Cluster #168: 1 functions (0.02%, cumul 94.75%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> test -> je`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140008180` (136 B)

- End VA: `0x140008208`
- Instructions: 43
- Top mnemonics: `{'mov': 17, 'test': 4, 'je': 4, 'jmp': 4, 'cmp': 2, 'jne': 2, 'add': 2, 'pop': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140008180`

---

## Cluster #169: 1 functions (0.02%, cumul 94.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140008210` (329 B)

- End VA: `0x140008359`
- Instructions: 94
- Top mnemonics: `{'mov': 23, 'movzx': 8, 'cmp': 7, 'add': 7, 'push': 6, 'test': 6, 'pop': 6, 'je': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140008210`

---

## Cluster #170: 1 functions (0.02%, cumul 94.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `inc, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140008360` (529 B)

- End VA: `0x140008571`
- Instructions: 131
- Top mnemonics: `{'movzx': 18, 'inc': 17, 'mov': 16, 'add': 11, 'push': 8, 'pop': 8, 'sub': 7, 'paddd': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140008360`

---

## Cluster #171: 1 functions (0.02%, cumul 94.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140009000` (745 B)

- End VA: `0x1400092e9`
- Instructions: 190
- Top mnemonics: `{'mov': 27, 'sub': 27, 'nop': 15, 'andn': 15, 'vpinsrb': 15, 'movzx': 15, 'shrx': 15, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140009000`

---

## Cluster #172: 1 functions (0.02%, cumul 94.82%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `andn, shrx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140009de0` (1399 B)

- End VA: `0x14000a357`
- Instructions: 328
- Top mnemonics: `{'mov': 44, 'shrx': 30, 'andn': 30, 'vpinsrb': 30, 'movzx': 30, 'add': 20, 'cmp': 12, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x140009de0`

---

## Cluster #173: 1 functions (0.02%, cumul 94.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, shrx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14000a5c0` (598 B)

- End VA: `0x14000a816`
- Instructions: 165
- Top mnemonics: `{'mov': 54, 'add': 20, 'shrx': 14, 'shr': 12, 'bzhi': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x14000a5c0`

---

## Cluster #174: 1 functions (0.02%, cumul 94.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14000bb97` (10772 B)

- End VA: `0x14000e5ab`
- Instructions: 2434
- Top mnemonics: `{'mov': 697, 'xor': 329, 'imul': 253, 'cmp': 168, 'add': 123, 'jmp': 117, 'movabs': 83, 'lea': 57}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xb440d90790a101eb, 0xff51afd7ed558ccd, 0x68c18aa1d101d8b4, 0xf5dd0c2e6ece937a, 0xf7ffff81fc03e52b`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x14000bb97`

---

## Cluster #175: 1 functions (0.02%, cumul 94.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x140016e3a` (447 B)

- End VA: `0x140016ff9`
- Instructions: 113
- Top mnemonics: `{'mov': 22, 'xor': 18, 'imul': 16, 'cmp': 10, 'jne': 10, 'movabs': 6, 'movzx': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe573c74a9531684e, 0x374e2c085b2dc184, 0x5ae14e8d8a43fb1d, 0xfbcdd701e101e4de`
- Callers: 0

### All 1 VAs in cluster:

`0x140016e3a`

---

## Cluster #176: 1 functions (0.02%, cumul 94.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140017084` (3657 B)

- End VA: `0x140017ecd`
- Instructions: 744
- Top mnemonics: `{'mov': 214, 'cmp': 74, 'add': 61, 'movabs': 59, 'xor': 54, 'imul': 48, 'je': 34, 'test': 27}`
- Direct calls: 4
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9cb7129344ff04a7, 0x7ca745b2ebae896, 0x4f2175f5c54634f8, 0x65f863868f0b61bd`
- Callers: 0

### All 1 VAs in cluster:

`0x140017084`

---

## Cluster #177: 1 functions (0.02%, cumul 94.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140017ecd` (751 B)

- End VA: `0x1400181bc`
- Instructions: 182
- Top mnemonics: `{'mov': 44, 'cmp': 18, 'add': 11, 'movabs': 9, 'push': 8, 'imul': 8, 'pop': 8, 'xor': 7}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x95cc3dc5a1ded096, 0x9fd5e7df019398c3, 0x509f2411c9805d5d, 0x3e04d92f46b14550`
- Callers: 0

### All 1 VAs in cluster:

`0x140017ecd`

---

## Cluster #178: 1 functions (0.02%, cumul 94.93%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> movaps -> movaps`
- **Top mnemonics**: `movaps, sha1nexte, sha1rnds4`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14001c5fc` (703 B)

- End VA: `0x14001c8bb`
- Instructions: 163
- Top mnemonics: `{'movaps': 29, 'sha1rnds4': 20, 'sha1nexte': 20, 'sha1msg1': 16, 'sha1msg2': 16, 'xorps': 15, 'mov': 9, 'movdqu': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe8826a274880000a, 0x4bba14fd8e9d36e1`
- Callers: 0

### All 1 VAs in cluster:

`0x14001c5fc`

---

## Cluster #179: 1 functions (0.02%, cumul 94.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int`

### Representative function: `0x14001cf3d` (2745 B)

- End VA: `0x14001d9f6`
- Instructions: 626
- Top mnemonics: `{'mov': 183, 'imul': 82, 'xor': 77, 'movabs': 58, 'je': 37, 'call': 36, 'sub': 25, 'test': 22}`
- Direct calls: 8
- Indirect calls: 28
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xba081193770236d9, 0x427d6ab44d48554f, 0xec3bdf3d546bf832, 0xd6482339380d8e52`
- Callers: 0

### All 1 VAs in cluster:

`0x14001cf3d`

---

## Cluster #180: 1 functions (0.02%, cumul 94.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14002308a` (315 B)

- End VA: `0x1400231c5`
- Instructions: 90
- Top mnemonics: `{'xor': 11, 'mov': 9, 'je': 9, 'imul': 7, 'cmp': 7, 'movzx': 6, 'push': 5, 'movabs': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5a235858a59faefe, 0xb2c874463b03eccb, 0xd545e8bf7398de40, 0xb82548b80af74d81`
- Callers: 0

### All 1 VAs in cluster:

`0x14002308a`

---

## Cluster #181: 1 functions (0.02%, cumul 94.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400231c5` (236 B)

- End VA: `0x1400232b1`
- Instructions: 61
- Top mnemonics: `{'xor': 9, 'mov': 8, 'imul': 7, 'movabs': 5, 'shr': 4, 'movzx': 4, 'test': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x79efd1f8309a5fd1, 0xfca80315c69fce8b, 0x97c860132520410d, 0xfc02ff6afcfb7a5b`
- Callers: 0

### All 1 VAs in cluster:

`0x1400231c5`

---

## Cluster #182: 1 functions (0.02%, cumul 95.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14002f8a8` (806 B)

- End VA: `0x14002fbce`
- Instructions: 183
- Top mnemonics: `{'mov': 47, 'movabs': 23, 'pop': 16, 'imul': 15, 'xor': 15, 'add': 13, 'lea': 11, 'call': 9}`
- Direct calls: 7
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf3370107ffb167bf, 0x8a01b47cbd1380ad, 0x876e36f4237827ab, 0xf34571016b317864`
- Callers: 0

### All 1 VAs in cluster:

`0x14002f8a8`

---

## Cluster #183: 1 functions (0.02%, cumul 95.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140039b13` (257 B)

- End VA: `0x140039c14`
- Instructions: 73
- Top mnemonics: `{'mov': 15, 'xor': 11, 'imul': 9, 'add': 5, 'cmp': 4, 'push': 3, 'shl': 3, 'shr': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x140039b13`

---

## Cluster #184: 1 functions (0.02%, cumul 95.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14003c507` (168 B)

- End VA: `0x14003c5af`
- Instructions: 47
- Top mnemonics: `{'mov': 15, 'push': 5, 'pop': 5, 'movabs': 4, 'lea': 2, 'call': 2, 'xor': 2, 'cmp': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0xe9e196d7fad3ca5d, 0x1a55a29e62a5dd8b`
- Callers: 0

### All 1 VAs in cluster:

`0x14003c507`

---

## Cluster #185: 1 functions (0.02%, cumul 95.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14003c928` (335 B)

- End VA: `0x14003ca77`
- Instructions: 102
- Top mnemonics: `{'mov': 31, 'xor': 9, 'cmp': 8, 'push': 7, 'pop': 7, 'imul': 5, 'jne': 5, 'movabs': 4}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb22e39e62e7096d2, 0x9cb6fb1cc99541ee, 0x145ba9d86bcf3c7a`
- Callers: 0

### All 1 VAs in cluster:

`0x14003c928`

---

## Cluster #186: 1 functions (0.02%, cumul 95.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400479f8` (159 B)

- End VA: `0x140047a97`
- Instructions: 37
- Top mnemonics: `{'mov': 10, 'movabs': 6, 'push': 4, 'pop': 4, 'xor': 2, 'jmp': 2, 'add': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0x9f9b3815d9f1fd03, 0x89fd3846dac2d1d4, 0xbb9714381cf24942`
- Callers: 0

### All 1 VAs in cluster:

`0x1400479f8`

---

## Cluster #187: 1 functions (0.02%, cumul 95.09%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140047a97` (325 B)

- End VA: `0x140047bdc`
- Instructions: 75
- Top mnemonics: `{'mov': 18, 'movabs': 13, 'add': 9, 'imul': 8, 'xor': 8, 'cmp': 4, 'shr': 3, 'jbe': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2c0579717a7b3630, 0xe26b1bf93506e1a7, 0xdb1ade34a1705911, 0xf468142732059a86`
- Callers: 0

### All 1 VAs in cluster:

`0x140047a97`

---

## Cluster #188: 1 functions (0.02%, cumul 95.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int`

### Representative function: `0x14004ea0f` (394 B)

- End VA: `0x14004eb99`
- Instructions: 103
- Top mnemonics: `{'mov': 27, 'xor': 11, 'imul': 10, 'movabs': 9, 'push': 8, 'pop': 8, 'sub': 5, 'call': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xc603f7ecae78aa9b, 0x7a53d83a66144ec5, 0x4d533fff058be3b2, 0xff51afd7ed558ccd, 0x9028d29357bd44df`
- Callers: 0

### All 1 VAs in cluster:

`0x14004ea0f`

---

## Cluster #189: 1 functions (0.02%, cumul 95.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400523e7` (1726 B)

- End VA: `0x140052aa5`
- Instructions: 416
- Top mnemonics: `{'mov': 184, 'cmp': 29, 'movabs': 27, 'sub': 21, 'add': 19, 'lea': 16, 'imul': 15, 'xor': 15}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x3e525120dc3c505d, 0x8233504de00fed86, 0xdefa0ed9a960ed3, 0x10c07a81c946a08`
- Callers: 0

### All 1 VAs in cluster:

`0x1400523e7`

---

## Cluster #190: 1 functions (0.02%, cumul 95.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140052aa5` (315 B)

- End VA: `0x140052be0`
- Instructions: 89
- Top mnemonics: `{'mov': 28, 'push': 7, 'movabs': 7, 'cmp': 7, 'pop': 7, 'imul': 5, 'xor': 5, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5583948c63dbed8a, 0xc7b6a51a4bc00371, 0xc51e7f0e15579fb3, 0xdc5df2df25cc1460`
- Callers: 0

### All 1 VAs in cluster:

`0x140052aa5`

---

## Cluster #191: 1 functions (0.02%, cumul 95.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140052c20` (246 B)

- End VA: `0x140052d16`
- Instructions: 68
- Top mnemonics: `{'mov': 13, 'xor': 9, 'cmp': 6, 'movabs': 5, 'imul': 5, 'shr': 4, 'add': 4, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9ddacbe33ecbee58, 0x60e09a0dd8fa3749, 0xf9dc6bab6cfbe758, 0xcf2b3dd9c704fa4a`
- Callers: 0

### All 1 VAs in cluster:

`0x140052c20`

---

## Cluster #192: 1 functions (0.02%, cumul 95.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140052f14` (233 B)

- End VA: `0x140052ffd`
- Instructions: 57
- Top mnemonics: `{'mov': 11, 'xor': 8, 'movabs': 7, 'imul': 7, 'push': 3, 'sub': 3, 'shr': 3, 'add': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x3ae2f2a11a36e8a7, 0xa556ad6bba8ff50b, 0xfead1406fe0ba14a, 0x28ce7782287395a5`
- Callers: 0

### All 1 VAs in cluster:

`0x140052f14`

---

## Cluster #193: 1 functions (0.02%, cumul 95.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14005b07f` (205 B)

- End VA: `0x14005b14c`
- Instructions: 53
- Top mnemonics: `{'mov': 14, 'xor': 7, 'shr': 6, 'movabs': 5, 'imul': 5, 'push': 3, 'pop': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xcd1bfc787124ef7f, 0xfdeb4772967b3e8a, 0xffffffffffffff, 0xefc784b11232f2b7`
- Callers: 0

### All 1 VAs in cluster:

`0x14005b07f`

---

## Cluster #194: 1 functions (0.02%, cumul 95.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int`

### Representative function: `0x14005dc5b` (2581 B)

- End VA: `0x14005e670`
- Instructions: 536
- Top mnemonics: `{'mov': 167, 'xor': 63, 'cmp': 39, 'imul': 38, 'movabs': 32, 'jne': 32, 'lea': 21, 'call': 18}`
- Direct calls: 8
- Indirect calls: 10
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4cbbfbab23d1328c, 0x52465e091c0a5063, 0x7830305961911e22, 0x29b3fa6b1966a421`
- Callers: 0

### All 1 VAs in cluster:

`0x14005dc5b`

---

## Cluster #195: 1 functions (0.02%, cumul 95.23%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14006203c` (99 B)

- End VA: `0x14006209f`
- Instructions: 24
- Top mnemonics: `{'mov': 6, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'sub': 1, 'call': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe68021a060d7812c, 0xda616de122e87318`
- Callers: 0

### All 1 VAs in cluster:

`0x14006203c`

---

## Cluster #196: 1 functions (0.02%, cumul 95.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140065eb1` (428 B)

- End VA: `0x14006605d`
- Instructions: 94
- Top mnemonics: `{'mov': 33, 'imul': 14, 'movabs': 13, 'neg': 9, 'xor': 6, 'push': 3, 'shr': 3, 'pop': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x35619757107307ab, 0x10f38d3d2729993f, 0x99c2ff9d61c6ba41, 0xe0d18fa70bdd00d6`
- Callers: 0

### All 1 VAs in cluster:

`0x140065eb1`

---

## Cluster #197: 1 functions (0.02%, cumul 95.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movzx, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400668ec` (429 B)

- End VA: `0x140066a99`
- Instructions: 103
- Top mnemonics: `{'xor': 14, 'movzx': 13, 'imul': 11, 'cmp': 11, 'mov': 9, 'jne': 9, 'movabs': 6, 'push': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x69d4b14253a52854, 0x3052cd0bd37f015d, 0xa0c9493737dde2e0, 0xb1d79b47c10ecae0`
- Callers: 0

### All 1 VAs in cluster:

`0x1400668ec`

---

## Cluster #198: 1 functions (0.02%, cumul 95.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> shl -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400670fe` (145 B)

- End VA: `0x14006718f`
- Instructions: 38
- Top mnemonics: `{'mov': 7, 'xor': 6, 'imul': 4, 'movabs': 3, 'shr': 3, 'lea': 2, 'cmp': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x41d5ff29d62f26cf, 0xa4a45b8125962294`
- Callers: 0

### All 1 VAs in cluster:

`0x1400670fe`

---

## Cluster #199: 1 functions (0.02%, cumul 95.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, test, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140067311` (242 B)

- End VA: `0x140067403`
- Instructions: 74
- Top mnemonics: `{'xor': 9, 'je': 8, 'test': 7, 'mov': 6, 'movzx': 6, 'shr': 5, 'push': 4, 'imul': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x140067311`

---

## Cluster #200: 1 functions (0.02%, cumul 95.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400677b4` (162 B)

- End VA: `0x140067856`
- Instructions: 43
- Top mnemonics: `{'mov': 8, 'xor': 5, 'movabs': 4, 'imul': 4, 'shr': 3, 'test': 3, 'je': 3, 'sete': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x79c38b89521c5c86, 0x15bd5d11e3fad7a6, 0xcf60b84ad9dc6fd0`
- Callers: 0

### All 1 VAs in cluster:

`0x1400677b4`

---

## Cluster #201: 1 functions (0.02%, cumul 95.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140067d9e` (223 B)

- End VA: `0x140067e7d`
- Instructions: 58
- Top mnemonics: `{'mov': 8, 'xor': 7, 'movabs': 5, 'imul': 5, 'shr': 4, 'test': 4, 'cmp': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf010e5263abc0c37, 0x71eb733e17756c79, 0x2a01b3354afc5a62, 0xd565247a8e3de715`
- Callers: 0

### All 1 VAs in cluster:

`0x140067d9e`

---

## Cluster #202: 1 functions (0.02%, cumul 95.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> test -> je`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400683e8` (152 B)

- End VA: `0x140068480`
- Instructions: 46
- Top mnemonics: `{'xor': 8, 'mov': 7, 'imul': 4, 'test': 3, 'je': 3, 'movabs': 3, 'shr': 3, 'cmp': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc8797bc5575707a3, 0xe84b7459558e643e`
- Callers: 0

### All 1 VAs in cluster:

`0x1400683e8`

---

## Cluster #203: 1 functions (0.02%, cumul 95.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> movabs -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140068480` (135 B)

- End VA: `0x140068507`
- Instructions: 40
- Top mnemonics: `{'mov': 9, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'push': 2, 'shl': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x79a3f308dcb3a1af, 0x505c5dacc53af8bb, 0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x140068480`

---

## Cluster #204: 1 functions (0.02%, cumul 95.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14006e4ef` (317 B)

- End VA: `0x14006e62c`
- Instructions: 76
- Top mnemonics: `{'mov': 16, 'movabs': 9, 'xor': 8, 'imul': 7, 'add': 6, 'shr': 4, 'test': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x879db4dd93e4c8df, 0xb8400e14f71d557c, 0x27479536b884f858, 0x8fcfe700352a3c10`
- Callers: 0

### All 1 VAs in cluster:

`0x14006e4ef`

---

## Cluster #205: 1 functions (0.02%, cumul 95.41%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14006e930` (309 B)

- End VA: `0x14006ea65`
- Instructions: 67
- Top mnemonics: `{'mov': 28, 'movabs': 7, 'imul': 7, 'xor': 7, 'jmp': 4, 'shr': 3, 'movzx': 3, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xff51afd7ed558ccd, 0xe291d799f4f687c1, 0x108331ecd133f1be, 0x108331ecd133f1be`
- Callers: 0

### All 1 VAs in cluster:

`0x14006e930`

---

## Cluster #206: 1 functions (0.02%, cumul 95.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14007792e` (100 B)

- End VA: `0x140077992`
- Instructions: 31
- Top mnemonics: `{'mov': 10, 'test': 3, 'push': 2, 'cmp': 2, 'jne': 2, 'xor': 2, 'pop': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfbf2afa3761e188a`
- Callers: 0

### All 1 VAs in cluster:

`0x14007792e`

---

## Cluster #207: 1 functions (0.02%, cumul 95.45%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14008085d` (94 B)

- End VA: `0x1400808bb`
- Instructions: 29
- Top mnemonics: `{'mov': 7, 'xor': 4, 'lea': 3, 'shr': 3, 'imul': 2, 'add': 2, 'push': 1, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x14008085d`

---

## Cluster #208: 1 functions (0.02%, cumul 95.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1400877c5` (3583 B)

- End VA: `0x1400885c4`
- Instructions: 763
- Top mnemonics: `{'mov': 353, 'nop': 74, 'xor': 56, 'movabs': 41, 'imul': 38, 'shr': 28, 'call': 28, 'cmp': 27}`
- Direct calls: 4
- Indirect calls: 24
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x545cb7ff2e4c54a7, 0xd9d2a8e72133f8e9, 0xdfe95c6f7bc934a0, 0xabbb616eaaea6aca`
- Callers: 0

### All 1 VAs in cluster:

`0x1400877c5`

---

## Cluster #209: 1 functions (0.02%, cumul 95.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140089db9` (3327 B)

- End VA: `0x14008aab8`
- Instructions: 752
- Top mnemonics: `{'mov': 384, 'sub': 41, 'movabs': 39, 'cmp': 34, 'lea': 32, 'shr': 31, 'xor': 31, 'call': 30}`
- Direct calls: 1
- Indirect calls: 29
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5d333fbd8b897a69, 0xbe60a040924894c7, 0xb76cbad908b10c5a, 0x6d98f115f95f673d`
- Callers: 0

### All 1 VAs in cluster:

`0x140089db9`

---

## Cluster #210: 1 functions (0.02%, cumul 95.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, shr`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14008ad9f` (447 B)

- End VA: `0x14008af5e`
- Instructions: 130
- Top mnemonics: `{'mov': 56, 'shr': 9, 'push': 8, 'pop': 8, 'sub': 7, 'xor': 7, 'lea': 6, 'and': 6}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc6e4e018f100ebc0, 0x1ffffffffffff, 0x46683d1f231a19a7, 0x2f36d6141afe5ac4`
- Callers: 0

### All 1 VAs in cluster:

`0x14008ad9f`

---

## Cluster #211: 1 functions (0.02%, cumul 95.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14008ba8a` (623 B)

- End VA: `0x14008bcf9`
- Instructions: 163
- Top mnemonics: `{'mov': 54, 'xor': 15, 'add': 11, 'lea': 10, 'movabs': 9, 'push': 8, 'pop': 8, 'imul': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb86eb9c6a3b456bb, 0xce7b0a73bfcddadc, 0x12596f26bf5e47f9, 0x473292a9cf1540b2`
- Callers: 0

### All 1 VAs in cluster:

`0x14008ba8a`

---

## Cluster #212: 1 functions (0.02%, cumul 95.54%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14008eb29` (338 B)

- End VA: `0x14008ec7b`
- Instructions: 101
- Top mnemonics: `{'mov': 30, 'pop': 16, 'push': 8, 'movabs': 7, 'imul': 7, 'xor': 7, 'call': 5, 'sub': 4}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x7795196051406076, 0xff51afd7ed558ccd, 0x9c2246fab53ccb8, 0x2dce71abff259dba, 0xe2c11db3bfca7ad2`
- Callers: 0

### All 1 VAs in cluster:

`0x14008eb29`

---

## Cluster #213: 1 functions (0.02%, cumul 95.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, movdqa`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14008fd40` (972 B)

- End VA: `0x14009010c`
- Instructions: 191
- Top mnemonics: `{'movabs': 27, 'movdqa': 19, 'mov': 19, 'xor': 19, 'imul': 18, 'psrlq': 7, 'push': 6, 'packuswb': 6}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x30a8ef5c52b60c82, 0xd754cc8377a7f0c8, 0x29cf91c87675a26c, 0x19e62801d0c47b37`
- Callers: 1

### All 1 VAs in cluster:

`0x14008fd40`

---

## Cluster #214: 1 functions (0.02%, cumul 95.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14009291d` (193 B)

- End VA: `0x1400929de`
- Instructions: 56
- Top mnemonics: `{'mov': 10, 'xor': 6, 'movabs': 5, 'imul': 5, 'test': 4, 'cmp': 4, 'je': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xdf738f38e81fe8ea, 0x9741079190da4d37, 0xdfe72e9b2255342b, 0x2681db7ca56632c6`
- Callers: 0

### All 1 VAs in cluster:

`0x14009291d`

---

## Cluster #215: 1 functions (0.02%, cumul 95.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140093e43` (483 B)

- End VA: `0x140094026`
- Instructions: 138
- Top mnemonics: `{'mov': 38, 'pop': 16, 'xor': 15, 'imul': 12, 'shr': 10, 'push': 8, 'add': 8, 'movabs': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x30c58936db917abc, 0xe6b56e7ea9fa9575, 0x8e7161359c08ab67, 0x3a5f2335ce49206`
- Callers: 0

### All 1 VAs in cluster:

`0x140093e43`

---

## Cluster #216: 1 functions (0.02%, cumul 95.61%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1400a2847` (728 B)

- End VA: `0x1400a2b1f`
- Instructions: 182
- Top mnemonics: `{'mov': 76, 'xor': 15, 'nop': 13, 'movabs': 12, 'imul': 12, 'shr': 7, 'call': 7, 'add': 5}`
- Direct calls: 2
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa36d5ac595b26a00, 0xe3477c2a2038e823, 0xaa67cd7d27e2c6a1, 0x11a87789656e34fe`
- Callers: 0

### All 1 VAs in cluster:

`0x1400a2847`

---

## Cluster #217: 1 functions (0.02%, cumul 95.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400a2f28` (1120 B)

- End VA: `0x1400a3388`
- Instructions: 270
- Top mnemonics: `{'mov': 111, 'xor': 27, 'movabs': 24, 'nop': 21, 'imul': 19, 'call': 12, 'shr': 10, 'lea': 7}`
- Direct calls: 2
- Indirect calls: 10
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa8012a09ca29b4be, 0xd402d6e097249418, 0xaa48b8adb5218422, 0x55a66c6b219cc9db`
- Callers: 0

### All 1 VAs in cluster:

`0x1400a2f28`

---

## Cluster #218: 1 functions (0.02%, cumul 95.64%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400a3f5a` (159 B)

- End VA: `0x1400a3ff9`
- Instructions: 34
- Top mnemonics: `{'mov': 7, 'imul': 5, 'xor': 5, 'movabs': 4, 'lea': 4, 'shr': 3, 'sub': 2, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xebc96b4feab23b55, 0xb7a19b7ef62d53db, 0xe6b1fdff4c176735`
- Callers: 0

### All 1 VAs in cluster:

`0x1400a3f5a`

---

## Cluster #219: 1 functions (0.02%, cumul 95.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400b61de` (573 B)

- End VA: `0x1400b641b`
- Instructions: 120
- Top mnemonics: `{'mov': 26, 'movabs': 22, 'imul': 19, 'xor': 15, 'neg': 7, 'pop': 6, 'sub': 4, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2da60cfbc234ab69, 0xe1c0c7fda85495d8, 0x2632c2832c1689d3, 0x4133bd6a6ceb1eea`
- Callers: 0

### All 1 VAs in cluster:

`0x1400b61de`

---

## Cluster #220: 1 functions (0.02%, cumul 95.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> shl -> or`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400bb3eb` (192 B)

- End VA: `0x1400bb4ab`
- Instructions: 43
- Top mnemonics: `{'mov': 7, 'xor': 6, 'movabs': 5, 'imul': 4, 'shr': 3, 'movdqa': 2, 'packuswb': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6d3317a7818cefbe, 0x15630ccd42193f46, 0xc72b5b496a165c01, 0x5275d8de1ba57c77`
- Callers: 0

### All 1 VAs in cluster:

`0x1400bb3eb`

---

## Cluster #221: 1 functions (0.02%, cumul 95.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400c5904` (282 B)

- End VA: `0x1400c5a1e`
- Instructions: 58
- Top mnemonics: `{'movabs': 12, 'mov': 11, 'imul': 10, 'xor': 9, 'shr': 3, 'and': 3, 'push': 1, 'neg': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x50057c69799a25b1, 0x450572e0037c6e6c, 0x9a04d6adadb33a51, 0xe4c011b21f57472e`
- Callers: 0

### All 1 VAs in cluster:

`0x1400c5904`

---

## Cluster #222: 1 functions (0.02%, cumul 95.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> test`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400d10ef` (219 B)

- End VA: `0x1400d11ca`
- Instructions: 56
- Top mnemonics: `{'mov': 11, 'xor': 7, 'add': 6, 'movabs': 5, 'imul': 5, 'shr': 4, 'cmp': 4, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xce05bf8cf16c5965, 0x54fc003df4b2b0dc, 0xc5fd4d872b218f97, 0x5cc7a2d3166fe840`
- Callers: 0

### All 1 VAs in cluster:

`0x1400d10ef`

---

## Cluster #223: 1 functions (0.02%, cumul 95.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400da253` (1321 B)

- End VA: `0x1400da77c`
- Instructions: 327
- Top mnemonics: `{'mov': 122, 'xor': 35, 'nop': 29, 'imul': 28, 'movabs': 24, 'je': 11, 'shr': 10, 'cmp': 10}`
- Direct calls: 1
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x3b4b80e023eb95a, 0x87620d8786c37120, 0x6200279a4c8711a0, 0x988b5f786b1d9124`
- Callers: 0

### All 1 VAs in cluster:

`0x1400da253`

---

## Cluster #224: 1 functions (0.02%, cumul 95.75%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400dd90a` (694 B)

- End VA: `0x1400ddbc0`
- Instructions: 180
- Top mnemonics: `{'mov': 50, 'xor': 16, 'nop': 15, 'imul': 14, 'cmp': 14, 'movabs': 13, 'je': 9, 'shr': 6}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x63d29c4cc936e91c, 0xe71bdb21b9afb093, 0x98cab2523666778, 0xa299071435e3ccb2`
- Callers: 0

### All 1 VAs in cluster:

`0x1400dd90a`

---

## Cluster #225: 1 functions (0.02%, cumul 95.77%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400e56c9` (238 B)

- End VA: `0x1400e57b7`
- Instructions: 54
- Top mnemonics: `{'mov': 13, 'movabs': 7, 'xor': 7, 'imul': 6, 'shr': 5, 'sub': 3, 'je': 2, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4e29422595db356f, 0x52129f27d0e04079, 0x67ef13a7f6d92e1c, 0xe81fce8ea76695f9`
- Callers: 0

### All 1 VAs in cluster:

`0x1400e56c9`

---

## Cluster #226: 1 functions (0.02%, cumul 95.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400e8b72` (692 B)

- End VA: `0x1400e8e26`
- Instructions: 206
- Top mnemonics: `{'mov': 99, 'shr': 21, 'xor': 21, 'imul': 15, 'push': 8, 'movabs': 8, 'pop': 8, 'add': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x9f85aa0d1e43b022, 0xff51afd7ed558ccd, 0x881b1edd9f7fde0b, 0x881b1edd9f7fde0b, 0x2cfbe312ba95e24d`
- Callers: 0

### All 1 VAs in cluster:

`0x1400e8b72`

---

## Cluster #227: 1 functions (0.02%, cumul 95.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1400f3b3f` (1226 B)

- End VA: `0x1400f4009`
- Instructions: 280
- Top mnemonics: `{'mov': 92, 'test': 16, 'lea': 14, 'cmp': 14, 'movabs': 14, 'je': 13, 'call': 12, 'add': 11}`
- Direct calls: 9
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xc182e89334313f3e, 0xff8a532a5fc9059f, 0x9d2d959f70ac29ef, 0xf950650523a06ee1, 0x292485e5c19cbcef`
- Callers: 1

### All 1 VAs in cluster:

`0x1400f3b3f`

---

## Cluster #228: 1 functions (0.02%, cumul 95.82%)

- **Size bucket**: ?
- **Prologue**: `push -> xor -> lea -> lea`
- **Top mnemonics**: `je, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400f4284` (98 B)

- End VA: `0x1400f42e6`
- Instructions: 26
- Top mnemonics: `{'mov': 7, 'je': 3, 'lea': 2, 'test': 2, 'jmp': 2, 'add': 2, 'cmp': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1400f4284`

---

## Cluster #229: 1 functions (0.02%, cumul 95.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400f4c6a` (408 B)

- End VA: `0x1400f4e02`
- Instructions: 90
- Top mnemonics: `{'mov': 15, 'imul': 13, 'xor': 13, 'movabs': 11, 'cmp': 6, 'shr': 4, 'push': 3, 'jne': 3}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4c382fc6ef52e33f, 0x85b0f20afe7bb2b, 0x798a88d800e7fd63, 0x51c4a119f6a33d54`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f4c6a`

---

## Cluster #230: 1 functions (0.02%, cumul 95.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400f69d6` (341 B)

- End VA: `0x1400f6b2b`
- Instructions: 101
- Top mnemonics: `{'mov': 20, 'pop': 14, 'xor': 11, 'imul': 9, 'push': 7, 'movabs': 6, 'test': 5, 'sub': 4}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xcf24139e17e2df24, 0xcb15d51988048e69, 0x7fe3b8e622f09f56, 0xbf5e55ae97d65d80`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f69d6`

---

## Cluster #231: 1 functions (0.02%, cumul 95.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1400f6c50` (622 B)

- End VA: `0x1400f6ebe`
- Instructions: 149
- Top mnemonics: `{'mov': 38, 'movabs': 15, 'cmp': 12, 'imul': 11, 'xor': 11, 'push': 8, 'pop': 8, 'sub': 5}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xbcfc21660b6843c8, 0x8b85c740d6f2f11b, 0x40efa37da6341bc, 0x9ed2ffd43c44bbf6`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f6c50`

---

## Cluster #232: 1 functions (0.02%, cumul 95.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1400f6ebe` (4387 B)

- End VA: `0x1400f7fe1`
- Instructions: 856
- Top mnemonics: `{'mov': 297, 'cmp': 86, 'xor': 66, 'movabs': 60, 'imul': 49, 'je': 38, 'add': 38, 'jne': 25}`
- Direct calls: 6
- Indirect calls: 18
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe57797c62327be4b, 0xb635a525fc41aa35, 0x971e1cd74fb1abcd, 0x2797dd6802adfab6`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1400f6ebe`

---

## Cluster #233: 1 functions (0.02%, cumul 95.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1400f7fe1` (657 B)

- End VA: `0x1400f8272`
- Instructions: 158
- Top mnemonics: `{'mov': 42, 'movabs': 16, 'cmp': 14, 'xor': 12, 'imul': 11, 'push': 8, 'add': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xcf472a19c0e459ba, 0x304e9e8257398e12, 0xb01cf67c05108e7c, 0x289f9124785986ba`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f7fe1`

---

## Cluster #234: 1 functions (0.02%, cumul 95.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1400f8428` (331 B)

- End VA: `0x1400f8573`
- Instructions: 88
- Top mnemonics: `{'cmp': 13, 'xor': 12, 'mov': 9, 'imul': 9, 'je': 6, 'movabs': 5, 'jne': 5, 'seta': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x10f42760ed4d1c4e, 0xaba45c0cebf2fb7a, 0xf55082202c316417, 0xd7e7c9f8b593f9d1`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f8428`

---

## Cluster #235: 1 functions (0.02%, cumul 95.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1400f8930` (490 B)

- End VA: `0x1400f8b1a`
- Instructions: 106
- Top mnemonics: `{'mov': 17, 'movabs': 17, 'xor': 17, 'imul': 16, 'shr': 5, 'and': 4, 'push': 3, 'cmp': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4f3c6d18a1d39728, 0xce844b7410b1a118, 0x123374d1ea3e547a, 0xd4c030769efdaeea`
- Callers: 0

### All 1 VAs in cluster:

`0x1400f8930`

---

## Cluster #236: 1 functions (0.02%, cumul 95.97%)

- **Size bucket**: ?
- **Prologue**: `push -> shl -> or -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1400fa5b7` (369 B)

- End VA: `0x1400fa728`
- Instructions: 87
- Top mnemonics: `{'mov': 13, 'imul': 12, 'xor': 10, 'movabs': 9, 'movzx': 7, 'cmp': 5, 'shr': 4, 'jmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x18a918cbb931dcf0, 0xa6ad67c33caa5902, 0x40a73c6c0be2c55c, 0x49382d7928e16450`
- Callers: 0

### All 1 VAs in cluster:

`0x1400fa5b7`

---

## Cluster #237: 1 functions (0.02%, cumul 95.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1401043ae` (2142 B)

- End VA: `0x140104c0c`
- Instructions: 505
- Top mnemonics: `{'mov': 153, 'cmp': 66, 'je': 34, 'lea': 26, 'jmp': 23, 'xor': 20, 'or': 19, 'jne': 15}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8202820282028202, 0x1ffffffffff, 0xaf8889579d1d2637, 0xd43767926f2895f8, 0x297572bba38864dc`
- Callers: 0

### All 1 VAs in cluster:

`0x1401043ae`

---

## Cluster #238: 1 functions (0.02%, cumul 96.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140117c87` (804 B)

- End VA: `0x140117fab`
- Instructions: 201
- Top mnemonics: `{'mov': 83, 'sub': 13, 'call': 13, 'movabs': 12, 'imul': 12, 'xor': 12, 'cmp': 11, 'push': 8}`
- Direct calls: 2
- Indirect calls: 11
- IAT refs: []
- Hot constants: `0x4e43a9c5a8157213, 0xff51afd7ed558ccd, 0x64a10c490f11f44b, 0xae7533ddba11c47b, 0x4d4d56fe510765d5`
- Callers: 0

### All 1 VAs in cluster:

`0x140117c87`

---

## Cluster #239: 1 functions (0.02%, cumul 96.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14011d406` (240 B)

- End VA: `0x14011d4f6`
- Instructions: 72
- Top mnemonics: `{'mov': 19, 'push': 8, 'pop': 8, 'add': 7, 'xor': 6, 'imul': 5, 'movabs': 3, 'shr': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xff9d3ef18ba50834, 0xfd3ec823625ddfc1`
- Callers: 0

### All 1 VAs in cluster:

`0x14011d406`

---

## Cluster #240: 1 functions (0.02%, cumul 96.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14011d6a8` (10632 B)

- End VA: `0x140120030`
- Instructions: 1934
- Top mnemonics: `{'mov': 830, 'xor': 156, 'cmp': 105, 'imul': 101, 'lea': 98, 'je': 91, 'movabs': 83, 'call': 79}`
- Direct calls: 41
- Indirect calls: 38
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xde66cf50689e225e, 0x384f9f49450b4b14, 0x221b41b65d1e292c, 0x13d70bf9adffb35b`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x14011d6a8`

---

## Cluster #241: 1 functions (0.02%, cumul 96.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `add, cmp, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140120232` (381 B)

- End VA: `0x1401203af`
- Instructions: 90
- Top mnemonics: `{'movabs': 13, 'cmp': 11, 'add': 10, 'mov': 9, 'imul': 8, 'je': 7, 'jmp': 7, 'xor': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6871e16988d5fe7d, 0xab4de6065dac594a, 0xa76143ce582cf6b5, 0xcaf3bf65d11fae12`
- Callers: 0

### All 1 VAs in cluster:

`0x140120232`

---

## Cluster #242: 1 functions (0.02%, cumul 96.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, je`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140120edb` (3131 B)

- End VA: `0x140121b16`
- Instructions: 671
- Top mnemonics: `{'mov': 312, 'imul': 48, 'je': 45, 'test': 44, 'movabs': 38, 'sub': 30, 'call': 28, 'xor': 27}`
- Direct calls: 14
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x10e29f3e7f448cef, 0xd16b7e7dbc5fc2e0, 0xa4625dd50a69e61e, 0x28fdb8ccbc440f98`
- Callers: 0

### All 1 VAs in cluster:

`0x140120edb`

---

## Cluster #243: 1 functions (0.02%, cumul 96.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401234a9` (206 B)

- End VA: `0x140123577`
- Instructions: 52
- Top mnemonics: `{'mov': 11, 'xor': 7, 'imul': 6, 'cmp': 4, 'movabs': 3, 'shr': 3, 'or': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xce62f57a6f800605, 0xd335a5e97c1fcbce`
- Callers: 0

### All 1 VAs in cluster:

`0x1401234a9`

---

## Cluster #244: 1 functions (0.02%, cumul 96.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1401300a8` (430 B)

- End VA: `0x140130256`
- Instructions: 125
- Top mnemonics: `{'mov': 20, 'xor': 18, 'pop': 16, 'imul': 11, 'push': 8, 'movabs': 7, 'cmp': 6, 'jne': 6}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1b9fd86e7d9165ee, 0x1546b8f518d8800a, 0x7d1e8d890e59e97b, 0x51615f3358e71d95`
- Callers: 0

### All 1 VAs in cluster:

`0x1401300a8`

---

## Cluster #245: 1 functions (0.02%, cumul 96.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, shr`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14013980f` (504 B)

- End VA: `0x140139a07`
- Instructions: 124
- Top mnemonics: `{'mov': 49, 'movabs': 10, 'shr': 9, 'xor': 9, 'push': 8, 'imul': 8, 'pop': 8, 'and': 6}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x7548260ace8e29f7, 0xdb71931dc4852093, 0xc171ea2889258154, 0x781e5c2203d91764`
- Callers: 0

### All 1 VAs in cluster:

`0x14013980f`

---

## Cluster #246: 1 functions (0.02%, cumul 96.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140140240` (633 B)

- End VA: `0x1401404b9`
- Instructions: 152
- Top mnemonics: `{'mov': 37, 'movabs': 18, 'pop': 16, 'xor': 15, 'imul': 14, 'push': 8, 'add': 6, 'lea': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xaf66d79ba0061271, 0x68a296605208e4bb, 0x476de62e93d14333, 0x154f87fb69f81cb4`
- Callers: 0

### All 1 VAs in cluster:

`0x140140240`

---

## Cluster #247: 1 functions (0.02%, cumul 96.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140140b41` (175 B)

- End VA: `0x140140bf0`
- Instructions: 50
- Top mnemonics: `{'mov': 8, 'xor': 6, 'add': 5, 'imul': 4, 'movabs': 3, 'shr': 3, 'test': 3, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xf972e43c85caf7e9, 0xde566962f5a7339a`
- Callers: 0

### All 1 VAs in cluster:

`0x140140b41`

---

## Cluster #248: 1 functions (0.02%, cumul 96.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140140bf5` (5342 B)

- End VA: `0x1401420d3`
- Instructions: 1070
- Top mnemonics: `{'mov': 438, 'nop': 120, 'xor': 85, 'movabs': 82, 'imul': 59, 'call': 49, 'cmp': 43, 'je': 33}`
- Direct calls: 7
- Indirect calls: 42
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xebcab2f421780696, 0xbbdc2b77f11252a0, 0x64fb0ec8e9eb30d0, 0x37277323ef1ebd27`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x140140bf5`

---

## Cluster #249: 1 functions (0.02%, cumul 96.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140146674` (518 B)

- End VA: `0x14014687a`
- Instructions: 144
- Top mnemonics: `{'mov': 31, 'pop': 16, 'xor': 15, 'imul': 10, 'movzx': 10, 'cmp': 10, 'push': 8, 'movabs': 7}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1af2399177007ea, 0xe1bbb6ffae31ebf0, 0xdbdc059e8a812a22, 0xd0e1e1e7ba834f1b`
- Callers: 0

### All 1 VAs in cluster:

`0x140146674`

---

## Cluster #250: 1 functions (0.02%, cumul 96.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14014751d` (1118 B)

- End VA: `0x14014797b`
- Instructions: 254
- Top mnemonics: `{'mov': 101, 'xor': 24, 'lea': 18, 'imul': 13, 'call': 11, 'and': 11, 'movabs': 10, 'shr': 9}`
- Direct calls: 6
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa1168fee37e089c8, 0x597e05f9c64ab04a, 0x91efbb998b36cd14, 0x1512c14807bc27ac`
- Callers: 0

### All 1 VAs in cluster:

`0x14014751d`

---

## Cluster #251: 1 functions (0.02%, cumul 96.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, shr`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14015f56c` (1671 B)

- End VA: `0x14015fbf3`
- Instructions: 391
- Top mnemonics: `{'mov': 159, 'add': 49, 'shr': 29, 'movabs': 24, 'xor': 24, 'and': 21, 'imul': 16, 'lea': 13}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x233b4fb0c69540d2, 0xf27cb8e16d785711, 0x9b870fda8dbab937, 0x4c4b1394e6b32215`
- Callers: 0

### All 1 VAs in cluster:

`0x14015f56c`

---

## Cluster #252: 1 functions (0.02%, cumul 96.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `jmp, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140161b13` (2223 B)

- End VA: `0x1401623c2`
- Instructions: 494
- Top mnemonics: `{'mov': 83, 'jmp': 71, 'xor': 70, 'imul': 67, 'movabs': 45, 'and': 36, 'shl': 19, 'or': 17}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xbf02e9e93f9362dc, 0x53195d5ec960beb4, 0x38e1c31b7f84e731, 0x9c6a8bcc9750f588`
- Callers: 0

### All 1 VAs in cluster:

`0x140161b13`

---

## Cluster #253: 1 functions (0.02%, cumul 96.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14018089c` (423 B)

- End VA: `0x140180a43`
- Instructions: 119
- Top mnemonics: `{'mov': 28, 'xor': 16, 'pop': 16, 'imul': 13, 'movabs': 9, 'push': 8, 'call': 6, 'sub': 5}`
- Direct calls: 3
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xeefc0385b7d04ede, 0xe58c642120a976b8, 0xd2f8a0d637233bdd, 0x4ff5cad67d3a5488`
- Callers: 0

### All 1 VAs in cluster:

`0x14018089c`

---

## Cluster #254: 1 functions (0.02%, cumul 96.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401897ea` (559 B)

- End VA: `0x140189a19`
- Instructions: 132
- Top mnemonics: `{'mov': 50, 'xor': 13, 'movabs': 12, 'imul': 11, 'nop': 9, 'call': 6, 'shr': 5, 'sub': 4}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc8a109fd04ff442b, 0x8e2387fdfab7624a, 0x8266862af29dd4b7, 0x33255d6295cd68df`
- Callers: 0

### All 1 VAs in cluster:

`0x1401897ea`

---

## Cluster #255: 1 functions (0.02%, cumul 96.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `movaps, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14018df04` (89 B)

- End VA: `0x14018df5d`
- Instructions: 24
- Top mnemonics: `{'movaps': 7, 'mov': 4, 'push': 4, 'pop': 4, 'sub': 1, 'lea': 1, 'xorps': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14018df04`

---

## Cluster #256: 1 functions (0.02%, cumul 96.32%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14018e34c` (129 B)

- End VA: `0x14018e3cd`
- Instructions: 30
- Top mnemonics: `{'mov': 11, 'imul': 5, 'xor': 5, 'shr': 3, 'sub': 2, 'movabs': 2, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa6e5dac24fc47016`
- Callers: 0

### All 1 VAs in cluster:

`0x14018e34c`

---

## Cluster #257: 1 functions (0.02%, cumul 96.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14018f62c` (649 B)

- End VA: `0x14018f8b5`
- Instructions: 144
- Top mnemonics: `{'mov': 48, 'movabs': 22, 'imul': 17, 'xor': 15, 'sub': 7, 'nop': 7, 'call': 5, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x78e9b91109327a87, 0x625c3b1588e02754, 0xd093609e4ad488bf, 0x7a9b0e182245b4f1`
- Callers: 0

### All 1 VAs in cluster:

`0x14018f62c`

---

## Cluster #258: 1 functions (0.02%, cumul 96.36%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14019048d` (227 B)

- End VA: `0x140190570`
- Instructions: 53
- Top mnemonics: `{'mov': 20, 'imul': 8, 'xor': 7, 'and': 6, 'shr': 3, 'sub': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x14019048d`

---

## Cluster #259: 1 functions (0.02%, cumul 96.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14019317d` (180 B)

- End VA: `0x140193231`
- Instructions: 67
- Top mnemonics: `{'mov': 18, 'cmp': 7, 'test': 5, 'je': 5, 'push': 3, 'jne': 3, 'pop': 3, 'pause': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14019317d`

---

## Cluster #260: 1 functions (0.02%, cumul 96.39%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140194e3b` (292 B)

- End VA: `0x140194f5f`
- Instructions: 71
- Top mnemonics: `{'mov': 28, 'xor': 7, 'movabs': 6, 'imul': 6, 'shr': 5, 'nop': 4, 'sub': 2, 'lea': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x57d551d1f304b55e, 0x72625708333aa0b0, 0x9874a7bb55314b3, 0x855acecaa488cbb5`
- Callers: 0

### All 1 VAs in cluster:

`0x140194e3b`

---

## Cluster #261: 1 functions (0.02%, cumul 96.41%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140195a5b` (56 B)

- End VA: `0x140195a93`
- Instructions: 19
- Top mnemonics: `{'mov': 4, 'nop': 3, 'lea': 2, 'push': 1, 'sub': 1, 'xor': 1, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140195a5b`

---

## Cluster #262: 1 functions (0.02%, cumul 96.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401972c7` (142 B)

- End VA: `0x140197355`
- Instructions: 48
- Top mnemonics: `{'mov': 13, 'xor': 9, 'imul': 4, 'nop': 4, 'shr': 3, 'xchg': 2, 'shl': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x1401972c7`

---

## Cluster #263: 1 functions (0.02%, cumul 96.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `imul`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140198502` (301 B)

- End VA: `0x14019862f`
- Instructions: 80
- Top mnemonics: `{'mov': 32, 'nop': 7, 'imul': 6, 'xor': 6, 'movabs': 4, 'shr': 3, 'test': 3, 'sete': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x80482eb38742af74, 0xc6343f38645e1e47, 0xe8a285e561a2a986`
- Callers: 0

### All 1 VAs in cluster:

`0x140198502`

---

## Cluster #264: 1 functions (0.02%, cumul 96.47%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> shl`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140198d81` (190 B)

- End VA: `0x140198e3f`
- Instructions: 50
- Top mnemonics: `{'mov': 18, 'xor': 6, 'imul': 5, 'movabs': 4, 'shr': 3, 'nop': 3, 'sub': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4766ae1b6d278ebd, 0xcc2331b20d95e8ad, 0x6719931910684d92`
- Callers: 0

### All 1 VAs in cluster:

`0x140198d81`

---

## Cluster #265: 1 functions (0.02%, cumul 96.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140199225` (256 B)

- End VA: `0x140199325`
- Instructions: 70
- Top mnemonics: `{'mov': 26, 'nop': 6, 'imul': 5, 'xor': 5, 'movabs': 4, 'push': 3, 'shr': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb96e7b9a39eea4d5, 0x2d68644abc2788a7, 0x7f5360f9f7451102`
- Callers: 0

### All 1 VAs in cluster:

`0x140199225`

---

## Cluster #266: 1 functions (0.02%, cumul 96.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14019a039` (214 B)

- End VA: `0x14019a10f`
- Instructions: 65
- Top mnemonics: `{'mov': 10, 'cmp': 8, 'add': 5, 'test': 4, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x73f8b9491df41d81, 0x83957bce2c169a7`
- Callers: 0

### All 1 VAs in cluster:

`0x14019a039`

---

## Cluster #267: 1 functions (0.02%, cumul 96.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14019c480` (459 B)

- End VA: `0x14019c64b`
- Instructions: 127
- Top mnemonics: `{'mov': 26, 'pop': 16, 'xor': 15, 'imul': 14, 'movabs': 11, 'push': 8, 'je': 6, 'sub': 5}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xde09ab2d845141af, 0xd7fba70c6a34a507, 0xb99d4a5e92e6b24f, 0x3e9fff6d518c0161`
- Callers: 0

### All 1 VAs in cluster:

`0x14019c480`

---

## Cluster #268: 1 functions (0.02%, cumul 96.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x14019df60` (252 B)

- End VA: `0x14019e05c`
- Instructions: 62
- Top mnemonics: `{'mov': 24, 'push': 6, 'pop': 6, 'xor': 5, 'call': 5, 'lea': 2, 'movaps': 2, 'and': 2}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xffffffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x14019df60`

---

## Cluster #269: 1 functions (0.02%, cumul 96.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1401a4a8b` (1216 B)

- End VA: `0x1401a4f4b`
- Instructions: 282
- Top mnemonics: `{'mov': 116, 'movabs': 24, 'imul': 18, 'xor': 17, 'call': 15, 'sub': 13, 'lea': 12, 'cmp': 11}`
- Direct calls: 10
- Indirect calls: 5
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x148faade4b6181f6, 0xc233aa9e151073fe, 0xef20240c64057d4, 0x6b24c35c516bc04`
- Callers: 0

### All 1 VAs in cluster:

`0x1401a4a8b`

---

## Cluster #270: 1 functions (0.02%, cumul 96.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1401a4f4b` (567 B)

- End VA: `0x1401a5182`
- Instructions: 133
- Top mnemonics: `{'mov': 34, 'imul': 18, 'movabs': 14, 'xor': 9, 'push': 8, 'add': 8, 'pop': 8, 'cmp': 7}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5f6771fa3c1299d, 0x8cafb4bebbe61161, 0x3f7d379b7472982d, 0xe48d92c1e999d8ff`
- Callers: 0

### All 1 VAs in cluster:

`0x1401a4f4b`

---

## Cluster #271: 1 functions (0.02%, cumul 96.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `cmp, movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401aaad1` (791 B)

- End VA: `0x1401aade8`
- Instructions: 171
- Top mnemonics: `{'movabs': 24, 'xor': 22, 'cmp': 19, 'mov': 16, 'imul': 16, 'jmp': 9, 'lea': 5, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x72d602a399ea47f4, 0xc93df1913124302a, 0xe978b2afc544c916, 0xe63b56902488d5f`
- Callers: 0

### All 1 VAs in cluster:

`0x1401aaad1`

---

## Cluster #272: 1 functions (0.02%, cumul 96.61%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401b2683` (442 B)

- End VA: `0x1401b283d`
- Instructions: 132
- Top mnemonics: `{'mov': 45, 'call': 9, 'xor': 8, 'push': 7, 'pop': 7, 'or': 6, 'cmp': 6, 'lea': 6}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x62a5ba4fbea4e072, 0x6a66b5d5091a7897, 0xa2d1f24c69e3952c, 0x87efdf12de395a04`
- Callers: 0

### All 1 VAs in cluster:

`0x1401b2683`

---

## Cluster #273: 1 functions (0.02%, cumul 96.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401b2b52` (608 B)

- End VA: `0x1401b2db2`
- Instructions: 149
- Top mnemonics: `{'mov': 48, 'pop': 16, 'xor': 14, 'movabs': 12, 'imul': 12, 'push': 8, 'sub': 7, 'add': 6}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x7e90a85844a33633, 0xff51afd7ed558ccd, 0x6a74cdb4c93a7da5, 0x4c26c9589c4132f8, 0x47d9e04859a4a999`
- Callers: 0

### All 1 VAs in cluster:

`0x1401b2b52`

---

## Cluster #274: 1 functions (0.02%, cumul 96.64%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401b767b` (204 B)

- End VA: `0x1401b7747`
- Instructions: 51
- Top mnemonics: `{'mov': 10, 'movabs': 6, 'push': 5, 'imul': 5, 'xor': 5, 'pop': 5, 'shr': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4bf9f7f2d11b0ba9, 0x54bce231b8b7ca00, 0x6094b93fb99bab09, 0xe423b6c7db45ca9f`
- Callers: 0

### All 1 VAs in cluster:

`0x1401b767b`

---

## Cluster #275: 1 functions (0.02%, cumul 96.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movabs`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401b81d1` (288 B)

- End VA: `0x1401b82f1`
- Instructions: 61
- Top mnemonics: `{'movabs': 13, 'imul': 8, 'xor': 8, 'mov': 6, 'add': 6, 'cmp': 4, 'crc32': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8c05de73443eba10, 0x1869a29a43aa1717, 0xb22d29174e07c12e, 0xe7a50d755bc67f76`
- Callers: 0

### All 1 VAs in cluster:

`0x1401b81d1`

---

## Cluster #276: 1 functions (0.02%, cumul 96.68%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int`

### Representative function: `0x1401bf08d` (2728 B)

- End VA: `0x1401bfb35`
- Instructions: 519
- Top mnemonics: `{'mov': 135, 'movabs': 110, 'imul': 79, 'xor': 69, 'sub': 30, 'call': 20, 'neg': 11, 'shr': 9}`
- Direct calls: 3
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0xf9535b3d8c601ced, 0xd978e6844a3067d2, 0xcb02bfd030d6d50c, 0xb19a482b85b66696, 0x6ef42737eb89cd2a`
- Callers: 0

### All 1 VAs in cluster:

`0x1401bf08d`

---

## Cluster #277: 1 functions (0.02%, cumul 96.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401c176e` (170 B)

- End VA: `0x1401c1818`
- Instructions: 37
- Top mnemonics: `{'mov': 11, 'movabs': 6, 'add': 4, 'xor': 4, 'rol': 2, 'lea': 2, 'push': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5b6aa7b0f6dfe3a0, 0x228f6c1c4dd4719f, 0x50845428cff6d3c7, 0x7361bd0b3ef6b087, 0x8f01e3eb3a79e5d6`
- Callers: 0

### All 1 VAs in cluster:

`0x1401c176e`

---

## Cluster #278: 1 functions (0.02%, cumul 96.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401c5fd6` (259 B)

- End VA: `0x1401c60d9`
- Instructions: 71
- Top mnemonics: `{'mov': 19, 'push': 6, 'test': 6, 'pop': 6, 'movabs': 4, 'jne': 3, 'movzx': 2, 'cmp': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0xe9e196d7fad3ca5d, 0x1a55a29e62a5dd8b`
- Callers: 0

### All 1 VAs in cluster:

`0x1401c5fd6`

---

## Cluster #279: 1 functions (0.02%, cumul 96.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401cf1dc` (309 B)

- End VA: `0x1401cf311`
- Instructions: 76
- Top mnemonics: `{'mov': 28, 'imul': 8, 'xor': 8, 'movabs': 6, 'shr': 5, 'nop': 4, 'push': 2, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc29a0a794f95680d, 0xfd484cb4fa39156c, 0x871dcb5af822332b, 0x2718c88c6bd75da6`
- Callers: 0

### All 1 VAs in cluster:

`0x1401cf1dc`

---

## Cluster #280: 1 functions (0.02%, cumul 96.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401d0273` (132 B)

- End VA: `0x1401d02f7`
- Instructions: 34
- Top mnemonics: `{'xor': 10, 'mov': 8, 'imul': 6, 'shr': 4, 'push': 1, 'movabs': 1, 'lea': 1, 'neg': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d0273`

---

## Cluster #281: 1 functions (0.02%, cumul 96.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> shl`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401d04cf` (154 B)

- End VA: `0x1401d0569`
- Instructions: 40
- Top mnemonics: `{'mov': 8, 'xor': 7, 'movabs': 5, 'imul': 4, 'shr': 3, 'cmp': 3, 'jne': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x4ed1108b8c05d8dc, 0xff51afd7ed558ccd, 0x86f7138ae5fc603c, 0xb3e2a2af1ce75d31, 0x14422aa6971d2ff3`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d04cf`

---

## Cluster #282: 1 functions (0.02%, cumul 96.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401d0b47` (583 B)

- End VA: `0x1401d0d8e`
- Instructions: 128
- Top mnemonics: `{'mov': 35, 'movabs': 17, 'imul': 13, 'xor': 13, 'push': 8, 'pop': 8, 'lea': 7, 'sub': 6}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb8a52f5a72395bbb, 0xdb729bbb373705ca, 0x92a3155f5c3f6e1a, 0xf282204fc1c33ea8`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d0b47`

---

## Cluster #283: 1 functions (0.02%, cumul 96.80%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401d189e` (281 B)

- End VA: `0x1401d19b7`
- Instructions: 59
- Top mnemonics: `{'movabs': 11, 'xor': 11, 'imul': 10, 'mov': 9, 'shr': 4, 'sub': 2, 'neg': 2, 'call': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8f33bbcf1663545c, 0xfedebcf75f0d260, 0x6bb523f540b35770, 0xa378cdc8e4119ae9`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d189e`

---

## Cluster #284: 1 functions (0.02%, cumul 96.82%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> shl`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401d1f6c` (259 B)

- End VA: `0x1401d206f`
- Instructions: 53
- Top mnemonics: `{'movabs': 11, 'mov': 10, 'imul': 9, 'xor': 7, 'shr': 4, 'sub': 2, 'neg': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1704378fb631a573, 0x146431f54c7ec162, 0xeb1603d80c991f2, 0xe775eeb3bc6a0e32`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d1f6c`

---

## Cluster #285: 1 functions (0.02%, cumul 96.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1401d31db` (300 B)

- End VA: `0x1401d3307`
- Instructions: 74
- Top mnemonics: `{'mov': 29, 'xor': 7, 'movabs': 6, 'imul': 6, 'shr': 5, 'lea': 3, 'nop': 3, 'push': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x63e6e3cb7098c7af, 0x332f1fbb45a0ebd9, 0x86edfba228897673, 0x17fd82d400da3451`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d31db`

---

## Cluster #286: 1 functions (0.02%, cumul 96.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1401d3595` (3428 B)

- End VA: `0x1401d42f9`
- Instructions: 687
- Top mnemonics: `{'mov': 290, 'nop': 67, 'xor': 56, 'movabs': 55, 'imul': 44, 'cmp': 30, 'call': 23, 'jne': 17}`
- Direct calls: 4
- Indirect calls: 19
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xfd98d6bd3923f4cb, 0xd945a5cb236c2a67, 0x7fc9ff9e1c1a6262, 0x9e8e7d725c28ea79`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d3595`

---

## Cluster #287: 1 functions (0.02%, cumul 96.88%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401d9783` (217 B)

- End VA: `0x1401d985c`
- Instructions: 50
- Top mnemonics: `{'mov': 9, 'xor': 8, 'movabs': 6, 'imul': 6, 'sub': 3, 'shr': 3, 'lea': 3, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xd81c6bbcdce95b9d, 0xbbd5219dc6467122, 0xc9068e00a8489f83, 0xfa0b96ad23ffea7f`
- Callers: 0

### All 1 VAs in cluster:

`0x1401d9783`

---

## Cluster #288: 1 functions (0.02%, cumul 96.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401e1496` (132 B)

- End VA: `0x1401e151a`
- Instructions: 47
- Top mnemonics: `{'mov': 7, 'xor': 7, 'push': 3, 'test': 3, 'sete': 3, 'shr': 3, 'pop': 3, 'je': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd`
- Callers: 0

### All 1 VAs in cluster:

`0x1401e1496`

---

## Cluster #289: 1 functions (0.02%, cumul 96.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1401e1b9a` (498 B)

- End VA: `0x1401e1d8c`
- Instructions: 107
- Top mnemonics: `{'movabs': 19, 'imul': 18, 'xor': 18, 'mov': 17, 'push': 6, 'pop': 6, 'call': 5, 'sub': 4}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x254cea4f4c90f17f, 0x59354cc8944546e6, 0x284083683f9aad8d, 0x86904acd59a31863`
- Callers: 0

### All 1 VAs in cluster:

`0x1401e1b9a`

---

## Cluster #290: 1 functions (0.02%, cumul 96.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1401e9541` (421 B)

- End VA: `0x1401e96e6`
- Instructions: 109
- Top mnemonics: `{'mov': 27, 'xor': 9, 'add': 8, 'push': 7, 'imul': 7, 'shl': 7, 'pop': 7, 'lea': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x64af808699641079, 0x404dd656aaaee366, 0xb9cbda19d1a1b389, 0xb94c650a670dff0e`
- Callers: 0

### All 1 VAs in cluster:

`0x1401e9541`

---

## Cluster #291: 1 functions (0.02%, cumul 96.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x1401ef684` (21002 B)

- End VA: `0x1401f488e`
- Instructions: 3015
- Top mnemonics: `{'mov': 1094, 'xor': 338, 'movabs': 310, 'imul': 276, 'lea': 179, 'sub': 153, 'call': 142, 'test': 100}`
- Direct calls: 34
- Indirect calls: 108
- IAT refs: []
- Hot constants: `0x682382c05e2522c4, 0x147baaf09b4557b9, 0x833701a8477d056, 0xffffffffffff, 0xff51afd7ed558ccd`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1401ef684`

---

## Cluster #292: 1 functions (0.02%, cumul 96.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1401f4de8` (429 B)

- End VA: `0x1401f4f95`
- Instructions: 111
- Top mnemonics: `{'mov': 20, 'xor': 16, 'imul': 12, 'movabs': 7, 'cmp': 7, 'test': 6, 'je': 6, 'shl': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x2e2950b576541f91, 0x9e60c6756d1402b, 0x5ec349666ccce52d, 0x89e7e328292b5645`
- Callers: 0

### All 1 VAs in cluster:

`0x1401f4de8`

---

## Cluster #293: 1 functions (0.02%, cumul 96.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `and, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1401f650c` (4356 B)

- End VA: `0x1401f7610`
- Instructions: 962
- Top mnemonics: `{'mov': 326, 'xor': 87, 'and': 60, 'imul': 51, 'shr': 40, 'cmp': 37, 'je': 35, 'movabs': 31}`
- Direct calls: 1
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x6f3982534b1c4b59, 0xcba705acc2532422, 0xd80de76709c1100b, 0x17acd572a606c887`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1401f650c`

---

## Cluster #294: 1 functions (0.02%, cumul 97.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1401f9f9e` (123 B)

- End VA: `0x1401fa019`
- Instructions: 28
- Top mnemonics: `{'mov': 8, 'movabs': 4, 'push': 2, 'lea': 2, 'call': 2, 'pop': 2, 'sub': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- String refs (1):
  - `0x1401f9ffd` -> `0x14031d40a`: `W:%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`
- Hot constants: `0xffffffffffff, 0x6e0ef6515c7010d0, 0xe9e196d7fad3ca5d, 0x1a55a29e62a5dd8b`
- Callers: 0

### All 1 VAs in cluster:

`0x1401f9f9e`

---

## Cluster #295: 1 functions (0.02%, cumul 97.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140204346` (195 B)

- End VA: `0x140204409`
- Instructions: 58
- Top mnemonics: `{'mov': 10, 'xor': 6, 'je': 5, 'add': 5, 'test': 4, 'movabs': 3, 'imul': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xbd762c3b6748984a, 0x833d64c8b3337155`
- Callers: 0

### All 1 VAs in cluster:

`0x140204346`

---

## Cluster #296: 1 functions (0.02%, cumul 97.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `call`

### Representative function: `0x1402058f2` (19905 B)

- End VA: `0x14020a6b3`
- Instructions: 3079
- Top mnemonics: `{'mov': 1439, 'call': 170, 'xor': 169, 'cmp': 168, 'je': 157, 'lea': 134, 'sub': 122, 'test': 113}`
- Direct calls: 49
- Indirect calls: 121
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x5b64e547098e89fc, 0x4e322c0ccf385ca0, 0x6c9de2981ef5d0ed, 0x5950556ec26f92ef`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1402058f2`

---

## Cluster #297: 1 functions (0.02%, cumul 97.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> shl`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140215f3e` (225 B)

- End VA: `0x14021601f`
- Instructions: 57
- Top mnemonics: `{'mov': 12, 'imul': 8, 'xor': 7, 'movabs': 4, 'shr': 3, 'cmp': 3, 'add': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9ad0c614509b9e71, 0x3f53ba00ed01195d, 0xc558300d944048d8`
- Callers: 0

### All 1 VAs in cluster:

`0x140215f3e`

---

## Cluster #298: 1 functions (0.02%, cumul 97.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1402167e8` (311 B)

- End VA: `0x14021691f`
- Instructions: 73
- Top mnemonics: `{'mov': 21, 'movabs': 9, 'push': 7, 'pop': 7, 'call': 5, 'xor': 4, 'add': 3, 'cmp': 2}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x6e0ef6515c7010d0, 0xffffffffffff, 0x450f59eb4ff97a4f, 0x3b3185c5b6f3d8d0, 0xeaf9759c97bbf899`
- Callers: 0

### All 1 VAs in cluster:

`0x1402167e8`

---

## Cluster #299: 1 functions (0.02%, cumul 97.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14021691f` (224 B)

- End VA: `0x1402169ff`
- Instructions: 58
- Top mnemonics: `{'mov': 17, 'push': 7, 'pop': 7, 'jne': 5, 'xor': 5, 'cmp': 4, 'lea': 2, 'jmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xbb9714381cf24942, 0x78bb7aeabba68be2`
- Callers: 0

### All 1 VAs in cluster:

`0x14021691f`

---

## Cluster #300: 1 functions (0.02%, cumul 97.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14021b1b6` (128 B)

- End VA: `0x14021b236`
- Instructions: 26
- Top mnemonics: `{'mov': 6, 'movabs': 4, 'push': 2, 'xor': 2, 'add': 2, 'pop': 2, 'sub': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x3cd3912d58ab3d5c, 0x133ec837f2fba2b8, 0x1909b722f2c34f59, 0xbce58db74a752fe0`
- Callers: 0

### All 1 VAs in cluster:

`0x14021b1b6`

---

## Cluster #301: 1 functions (0.02%, cumul 97.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14021c189` (340 B)

- End VA: `0x14021c2dd`
- Instructions: 83
- Top mnemonics: `{'movabs': 13, 'xor': 12, 'mov': 11, 'imul': 11, 'push': 8, 'pop': 8, 'cmp': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x8cfc17f3d394fdd7, 0xc7a2994359adb243, 0x1e66d74e16b773fb, 0x35543de2a9c54714`
- Callers: 0

### All 1 VAs in cluster:

`0x14021c189`

---

## Cluster #302: 1 functions (0.02%, cumul 97.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x14021ff1b` (229 B)

- End VA: `0x140220000`
- Instructions: 49
- Top mnemonics: `{'mov': 9, 'movabs': 8, 'xor': 8, 'imul': 6, 'shr': 4, 'push': 2, 'call': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc2c081fa47d7030c, 0x4f01497efe63caba, 0xffffffffffff, 0xcf5276f9d6498477`
- Callers: 0

### All 1 VAs in cluster:

`0x14021ff1b`

---

## Cluster #303: 1 functions (0.02%, cumul 97.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140228370` (177 B)

- End VA: `0x140228421`
- Instructions: 50
- Top mnemonics: `{'mov': 14, 'lea': 4, 'push': 3, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xae5c1abfea60310, 0x3a2c8a6c65a69b4a`
- Callers: 0

### All 1 VAs in cluster:

`0x140228370`

---

## Cluster #304: 1 functions (0.02%, cumul 97.18%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> lea -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140233952` (651 B)

- End VA: `0x140233bdd`
- Instructions: 159
- Top mnemonics: `{'mov': 50, 'imul': 16, 'xor': 15, 'nop': 15, 'cmp': 14, 'movabs': 11, 'movzx': 7, 'jne': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x44cd056d7db72192, 0xa7c897ab8cb5251c, 0x11abbd58dd788e66, 0xed59a1e88606ef0c`
- Callers: 0

### All 1 VAs in cluster:

`0x140233952`

---

## Cluster #305: 1 functions (0.02%, cumul 97.20%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140233dfa` (128 B)

- End VA: `0x140233e7a`
- Instructions: 30
- Top mnemonics: `{'mov': 8, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'sub': 2, 'call': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9dd49e85d4af1e4f, 0x20be3da3f9a5d3a8, 0x2809f65ab16e7ee1`
- Callers: 0

### All 1 VAs in cluster:

`0x140233dfa`

---

## Cluster #306: 1 functions (0.02%, cumul 97.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140233f2f` (243 B)

- End VA: `0x140234022`
- Instructions: 57
- Top mnemonics: `{'mov': 19, 'xor': 6, 'shr': 4, 'or': 3, 'movabs': 3, 'imul': 3, 'push': 2, 'shl': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xca71387847235ffc, 0x1c23ae431185252a`
- Callers: 0

### All 1 VAs in cluster:

`0x140233f2f`

---

## Cluster #307: 1 functions (0.02%, cumul 97.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x140234022` (836 B)

- End VA: `0x140234366`
- Instructions: 188
- Top mnemonics: `{'mov': 57, 'xor': 16, 'cmp': 14, 'imul': 11, 'add': 11, 'push': 8, 'movabs': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe0ccefeeb0d05be2, 0x16be6da3ac233ca6, 0x6718868a1eaee84b, 0x96e31254c9b3c238`
- Callers: 1

### All 1 VAs in cluster:

`0x140234022`

---

## Cluster #308: 1 functions (0.02%, cumul 97.25%)

- **Size bucket**: ?
- **Prologue**: `push -> movzx -> test -> je`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140234366` (170 B)

- End VA: `0x140234410`
- Instructions: 45
- Top mnemonics: `{'mov': 7, 'xor': 5, 'imul': 4, 'add': 4, 'movabs': 3, 'shr': 3, 'movzx': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x9e20fbf40f7cf20f, 0x9d50f5d117a9ebd6`
- Callers: 0

### All 1 VAs in cluster:

`0x140234366`

---

## Cluster #309: 1 functions (0.02%, cumul 97.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> movzx -> test`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402344c4` (183 B)

- End VA: `0x14023457b`
- Instructions: 50
- Top mnemonics: `{'mov': 8, 'xor': 6, 'add': 6, 'movabs': 5, 'imul': 4, 'shr': 3, 'push': 2, 'movzx': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x1719af1f63c07724, 0x8fab28630aa09d8c, 0xd32e7606910d1b3f, 0x73d3418fc7c3c382`
- Callers: 0

### All 1 VAs in cluster:

`0x1402344c4`

---

## Cluster #310: 1 functions (0.02%, cumul 97.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14023457b` (2346 B)

- End VA: `0x140234ea5`
- Instructions: 510
- Top mnemonics: `{'mov': 212, 'xor': 47, 'nop': 47, 'movabs': 43, 'imul': 32, 'shr': 23, 'call': 23, 'and': 20}`
- Direct calls: 0
- Indirect calls: 23
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xc3b2379fc6a3f404, 0xfb22fd4a8a971319, 0x258f4b505433242, 0xf46f178236523222`
- Callers: 0

### All 1 VAs in cluster:

`0x14023457b`

---

## Cluster #311: 1 functions (0.02%, cumul 97.30%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140234eff` (451 B)

- End VA: `0x1402350c2`
- Instructions: 104
- Top mnemonics: `{'mov': 38, 'movabs': 12, 'imul': 10, 'xor': 10, 'nop': 7, 'shr': 5, 'sub': 4, 'call': 3}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xe4ff91ac804b030b, 0x44768e11b089a265, 0x1aebccb845800101, 0x321585ac5a75d7c0`
- Callers: 0

### All 1 VAs in cluster:

`0x140234eff`

---

## Cluster #312: 1 functions (0.02%, cumul 97.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1402350c2` (352 B)

- End VA: `0x140235222`
- Instructions: 83
- Top mnemonics: `{'mov': 31, 'movabs': 9, 'xor': 9, 'imul': 8, 'shr': 5, 'nop': 4, 'sub': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xb3c44c0e12715ec2, 0x16f3a462c9e52a7f, 0x8c7c6abbfcb0d0b3, 0xc947e09cd3e796c4`
- Callers: 0

### All 1 VAs in cluster:

`0x1402350c2`

---

## Cluster #313: 1 functions (0.02%, cumul 97.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140237c43` (406 B)

- End VA: `0x140237dd9`
- Instructions: 96
- Top mnemonics: `{'mov': 37, 'movabs': 11, 'imul': 9, 'xor': 9, 'nop': 4, 'sub': 3, 'lea': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xa45ad4516d77a259, 0xa6d49c552d52cbf2, 0xe2b3381d97778c14, 0x86d0a0333f2ec477`
- Callers: 0

### All 1 VAs in cluster:

`0x140237c43`

---

## Cluster #314: 1 functions (0.02%, cumul 97.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140237ec3` (1271 B)

- End VA: `0x1402383ba`
- Instructions: 277
- Top mnemonics: `{'mov': 116, 'movabs': 27, 'xor': 26, 'imul': 24, 'nop': 20, 'cmp': 10, 'sub': 7, 'shr': 7}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x48d159dd32d40d74, 0xc82e9d186af0c240, 0xba8d14ca506fba58, 0xc66a122be6bc5848`
- Callers: 0

### All 1 VAs in cluster:

`0x140237ec3`

---

## Cluster #315: 1 functions (0.02%, cumul 97.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x140238408` (1079 B)

- End VA: `0x14023883f`
- Instructions: 262
- Top mnemonics: `{'mov': 112, 'xor': 25, 'movabs': 23, 'nop': 23, 'imul': 22, 'cmp': 10, 'call': 10, 'je': 9}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x4e7df7d99929f070, 0x68079f565f27e5ef, 0x4f1461e55c1a6933, 0xd218b76d0703d14b`
- Callers: 0

### All 1 VAs in cluster:

`0x140238408`

---

## Cluster #316: 1 functions (0.02%, cumul 97.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> lea`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14023b6f2` (898 B)

- End VA: `0x14023ba74`
- Instructions: 227
- Top mnemonics: `{'mov': 78, 'nop': 23, 'xor': 20, 'imul': 16, 'movabs': 13, 'cmp': 9, 'shr': 8, 'je': 7}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0xd6fc5e3d5ff09bb8, 0xcfdc4878652a464e, 0x97eec6f30fe05d8b, 0xe2795ff78c994b39`
- Callers: 0

### All 1 VAs in cluster:

`0x14023b6f2`

---

## Cluster #317: 1 functions (0.02%, cumul 97.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14023d1c7` (319 B)

- End VA: `0x14023d306`
- Instructions: 90
- Top mnemonics: `{'mov': 26, 'pop': 16, 'push': 8, 'movabs': 7, 'xor': 7, 'imul': 6, 'sub': 4, 'shr': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xff51afd7ed558ccd, 0x58b4be87fbeab7ca, 0xc9d56d57cc0cf4dd, 0x8a59f205bcac68fa, 0x90e0678f9511335a`
- Callers: 0

### All 1 VAs in cluster:

`0x14023d1c7`

---

## Cluster #318: 1 functions (0.02%, cumul 97.43%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140248220` (25 B)

- End VA: `0x140248239`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'push': 2, 'pop': 2, 'popfq': 1, 'call': 1, 'pushfq': 1, 'cld': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x140248220`

---

## Cluster #319: 1 functions (0.02%, cumul 97.45%)

- **Size bucket**: ?
- **Prologue**: `pushfq -> pop -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248240` (93 B)

- End VA: `0x14024829d`
- Instructions: 27
- Top mnemonics: `{'mov': 13, 'lea': 2, 'cmp': 2, 'je': 2, 'jmp': 2, 'pushfq': 1, 'pop': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x140248240`

---

## Cluster #320: 1 functions (0.02%, cumul 97.47%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movaps`
- **Top mnemonics**: `movaps, movups`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1402482a0` (794 B)

- End VA: `0x1402485ba`
- Instructions: 118
- Top mnemonics: `{'mov': 55, 'movups': 32, 'movaps': 24, 'sub': 2, 'call': 2, 'add': 2, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402482a0`

---

## Cluster #321: 1 functions (0.02%, cumul 97.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmpxchg16b, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248c40` (37 B)

- End VA: `0x140248c65`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'push': 1, 'cmpxchg16b': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140248c40`

---

## Cluster #322: 1 functions (0.02%, cumul 97.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `lock cmpxchg16b, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248c70` (38 B)

- End VA: `0x140248c96`
- Instructions: 12
- Top mnemonics: `{'mov': 8, 'push': 1, 'lock cmpxchg16b': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140248c70`

---

## Cluster #323: 1 functions (0.02%, cumul 97.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insb`
- **Top mnemonics**: `insb, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248ef0` (16 B)

- End VA: `0x140248f00`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140248ef0`

---

## Cluster #324: 1 functions (0.02%, cumul 97.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insw`
- **Top mnemonics**: `insw, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248f00` (17 B)

- End VA: `0x140248f11`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140248f00`

---

## Cluster #325: 1 functions (0.02%, cumul 97.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> insd`
- **Top mnemonics**: `insd, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140248f20` (16 B)

- End VA: `0x140248f30`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'insd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140248f20`

---

## Cluster #326: 1 functions (0.02%, cumul 97.57%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsb`
- **Top mnemonics**: `outsb, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402491a0` (16 B)

- End VA: `0x1402491b0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402491a0`

---

## Cluster #327: 1 functions (0.02%, cumul 97.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsw`
- **Top mnemonics**: `outsw, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402491b0` (17 B)

- End VA: `0x1402491c1`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402491b0`

---

## Cluster #328: 1 functions (0.02%, cumul 97.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> outsd`
- **Top mnemonics**: `outsd, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402491d0` (16 B)

- End VA: `0x1402491e0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'outsd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402491d0`

---

## Cluster #329: 1 functions (0.02%, cumul 97.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasb`
- **Top mnemonics**: `push, scasb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402493b0` (16 B)

- End VA: `0x1402493c0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402493b0`

---

## Cluster #330: 1 functions (0.02%, cumul 97.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasw`
- **Top mnemonics**: `push, scasw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402493c0` (17 B)

- End VA: `0x1402493d1`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402493c0`

---

## Cluster #331: 1 functions (0.02%, cumul 97.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasd`
- **Top mnemonics**: `push, scasd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402493e0` (16 B)

- End VA: `0x1402493f0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402493e0`

---

## Cluster #332: 1 functions (0.02%, cumul 97.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> scasq`
- **Top mnemonics**: `push, scasq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402493f0` (17 B)

- End VA: `0x140249401`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'scasq': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402493f0`

---

## Cluster #333: 1 functions (0.02%, cumul 97.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosb`
- **Top mnemonics**: `push, stosb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140249490` (16 B)

- End VA: `0x1402494a0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140249490`

---

## Cluster #334: 1 functions (0.02%, cumul 97.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosw`
- **Top mnemonics**: `push, stosw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402494a0` (17 B)

- End VA: `0x1402494b1`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosw': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402494a0`

---

## Cluster #335: 1 functions (0.02%, cumul 97.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosd`
- **Top mnemonics**: `push, stosd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402494c0` (16 B)

- End VA: `0x1402494d0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402494c0`

---

## Cluster #336: 1 functions (0.02%, cumul 97.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> stosq`
- **Top mnemonics**: `push, stosq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402494d0` (17 B)

- End VA: `0x1402494e1`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'stosq': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402494d0`

---

## Cluster #337: 1 functions (0.02%, cumul 97.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> cmp -> lea`
- **Top mnemonics**: `cmp, push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140249890` (48 B)

- End VA: `0x1402498c0`
- Instructions: 15
- Top mnemonics: `{'sub': 3, 'push': 2, 'cmp': 2, 'test': 2, 'pop': 2, 'lea': 1, 'jb': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x140249890`

---

## Cluster #338: 1 functions (0.02%, cumul 97.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> je -> lea`
- **Top mnemonics**: `lea, movaps`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402498d0` (223 B)

- End VA: `0x1402499af`
- Instructions: 37
- Top mnemonics: `{'mov': 12, 'movaps': 12, 'lea': 3, 'sub': 2, 'call': 2, 'add': 2, 'jmp': 2, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1402498d0`

---

## Cluster #339: 1 functions (0.02%, cumul 97.80%)

- **Size bucket**: ?
- **Prologue**: `(none)`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `?`

### Representative function: `0x14025bc00` (52 B)

- End VA: `0x14025bc34`
- Instructions: 0
- Top mnemonics: `{}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14025bc00`

---

## Cluster #340: 1 functions (0.02%, cumul 97.82%)

- **Size bucket**: ?
- **Prologue**: `pop -> add -> add -> add`
- **Top mnemonics**: `add, je, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x14025bc34` (47 B)

- End VA: `0x14025bc63`
- Instructions: 16
- Top mnemonics: `{'add': 6, 'je': 2, 'jne': 2, 'pop': 1, 'xor': 1, 'or': 1, 'popfq': 1, 'cpuid': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14025bc34`

---

## Cluster #341: 1 functions (0.02%, cumul 97.84%)

- **Size bucket**: ?
- **Prologue**: `sti -> lea -> pushfq -> sub`
- **Top mnemonics**: `lea, movaps`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14025bc70` (537 B)

- End VA: `0x14025be89`
- Instructions: 81
- Top mnemonics: `{'mov': 35, 'movaps': 32, 'lea': 2, 'sti': 1, 'pushfq': 1, 'sub': 1, 'call': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14025bc70`

---

## Cluster #342: 1 functions (0.02%, cumul 97.86%)

- **Size bucket**: ?
- **Prologue**: `je -> jne -> xor -> adc`
- **Top mnemonics**: `add, je, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x14025c053` (26 B)

- End VA: `0x14025c06d`
- Instructions: 8
- Top mnemonics: `{'add': 3, 'je': 1, 'jne': 1, 'xor': 1, 'adc': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14025c053`

---

## Cluster #343: 1 functions (0.02%, cumul 97.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c0c0` (215 B)

- End VA: `0x14025c197`
- Instructions: 56
- Top mnemonics: `{'mov': 18, 'test': 7, 'je': 6, 'jmp': 3, 'lea': 3, 'add': 3, 'sub': 2, 'jne': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x14025c0c0`

---

## Cluster #344: 1 functions (0.02%, cumul 97.89%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `sub, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c198` (241 B)

- End VA: `0x14025c289`
- Instructions: 65
- Top mnemonics: `{'mov': 28, 'test': 7, 'sub': 4, 'jne': 4, 'lea': 4, 'je': 3, 'inc': 3, 'jmp': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14025c198`

---

## Cluster #345: 1 functions (0.02%, cumul 97.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> movzx -> movzx`
- **Top mnemonics**: `add, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c334` (109 B)

- End VA: `0x14025c3a1`
- Instructions: 32
- Top mnemonics: `{'mov': 12, 'movzx': 3, 'add': 3, 'cmp': 2, 'jmp': 2, 'inc': 2, 'sub': 2, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x14025c334`

---

## Cluster #346: 1 functions (0.02%, cumul 97.93%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c938` (160 B)

- End VA: `0x14025c9d8`
- Instructions: 44
- Top mnemonics: `{'mov': 11, 'lea': 4, 'call': 4, 'test': 4, 'js': 4, 'cmp': 3, 'je': 3, 'jmp': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14025c938`

---

## Cluster #347: 1 functions (0.02%, cumul 97.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025c9d8` (273 B)

- End VA: `0x14025cae9`
- Instructions: 68
- Top mnemonics: `{'mov': 20, 'lea': 9, 'test': 7, 'je': 4, 'call': 4, 'js': 4, 'jmp': 4, 'movzx': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14025c9d8`

---

## Cluster #348: 1 functions (0.02%, cumul 97.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025cbac` (705 B)

- End VA: `0x14025ce6d`
- Instructions: 200
- Top mnemonics: `{'mov': 51, 'je': 36, 'sub': 24, 'movzx': 19, 'jmp': 18, 'cmp': 14, 'jne': 9, 'test': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025cbac`

---

## Cluster #349: 1 functions (0.02%, cumul 97.98%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `cmp, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025ce70` (89 B)

- End VA: `0x14025cec9`
- Instructions: 27
- Top mnemonics: `{'mov': 9, 'cmp': 2, 'movzx': 2, 'add': 2, 'jmp': 2, 'push': 1, 'sub': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025ce70`

---

## Cluster #350: 1 functions (0.02%, cumul 98.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025cecc` (596 B)

- End VA: `0x14025d120`
- Instructions: 166
- Top mnemonics: `{'mov': 68, 'cmp': 18, 'jne': 14, 'test': 7, 'je': 6, 'neg': 6, 'movzx': 5, 'lea': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x14025cecc`

---

## Cluster #351: 1 functions (0.02%, cumul 98.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025d120` (2015 B)

- End VA: `0x14025d8ff`
- Instructions: 531
- Top mnemonics: `{'mov': 148, 'jmp': 58, 'je': 55, 'sub': 43, 'cmp': 35, 'movzx': 28, 'jne': 23, 'add': 17}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x400060006000000`
- Callers: 0

### All 1 VAs in cluster:

`0x14025d120`

---

## Cluster #352: 1 functions (0.02%, cumul 98.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> movzx`
- **Top mnemonics**: `je, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025d900` (1120 B)

- End VA: `0x14025dd60`
- Instructions: 292
- Top mnemonics: `{'mov': 77, 'je': 38, 'jmp': 27, 'test': 26, 'movabs': 20, 'bts': 16, 'lea': 14, 'movzx': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x40004000000, 0x20004000000, 0x8004000000, 0x4004000000, 0x2004000000`
- Callers: 1

### All 1 VAs in cluster:

`0x14025d900`

---

## Cluster #353: 1 functions (0.02%, cumul 98.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025dd60` (1661 B)

- End VA: `0x14025e3dd`
- Instructions: 414
- Top mnemonics: `{'mov': 92, 'je': 73, 'sub': 57, 'movzx': 46, 'jmp': 41, 'lea': 24, 'cmp': 22, 'and': 14}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025dd60`

---

## Cluster #354: 1 functions (0.02%, cumul 98.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> xor -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025e3e0` (554 B)

- End VA: `0x14025e60a`
- Instructions: 144
- Top mnemonics: `{'mov': 58, 'cmp': 15, 'je': 15, 'jmp': 9, 'jne': 7, 'movzx': 5, 'test': 5, 'and': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x80000000000, 0x100000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x14025e3e0`

---

## Cluster #355: 1 functions (0.02%, cumul 98.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025e60c` (570 B)

- End VA: `0x14025e846`
- Instructions: 165
- Top mnemonics: `{'mov': 60, 'test': 16, 'je': 14, 'cmp': 13, 'jne': 9, 'jmp': 7, 'call': 6, 'js': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025e60c`

---

## Cluster #356: 1 functions (0.02%, cumul 98.11%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> mov -> jne`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025eb50` (102 B)

- End VA: `0x14025ebb6`
- Instructions: 26
- Top mnemonics: `{'mov': 11, 'shr': 2, 'and': 2, 'sub': 1, 'cmp': 1, 'jne': 1, 'lea': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14025eb50`

---

## Cluster #357: 1 functions (0.02%, cumul 98.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movzx, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025ebb8` (561 B)

- End VA: `0x14025ede9`
- Instructions: 163
- Top mnemonics: `{'mov': 43, 'test': 16, 'movzx': 12, 'cmp': 12, 'je': 10, 'jne': 9, 'or': 8, 'jmp': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025ebb8`

---

## Cluster #358: 1 functions (0.02%, cumul 98.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025edec` (712 B)

- End VA: `0x14025f0b4`
- Instructions: 210
- Top mnemonics: `{'mov': 53, 'je': 32, 'cmp': 27, 'and': 17, 'test': 14, 'jmp': 10, 'shr': 9, 'jne': 8}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025edec`

---

## Cluster #359: 1 functions (0.02%, cumul 98.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `je, movzx`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025f0b4` (1990 B)

- End VA: `0x14025f87a`
- Instructions: 554
- Top mnemonics: `{'mov': 157, 'je': 56, 'movzx': 47, 'jmp': 43, 'sub': 35, 'cmp': 34, 'shr': 26, 'call': 20}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x80000000000, 0x100000000000, 0xfffff7ffffffffff`
- Callers: 1

### All 1 VAs in cluster:

`0x14025f0b4`

---

## Cluster #360: 1 functions (0.02%, cumul 98.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x14025fac0` (869 B)

- End VA: `0x14025fe25`
- Instructions: 222
- Top mnemonics: `{'mov': 73, 'cmp': 20, 'test': 17, 'je': 16, 'lea': 13, 'call': 13, 'jne': 8, 'push': 7}`
- Direct calls: 11
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xffffffffffffff0`
- Callers: 0

### All 1 VAs in cluster:

`0x14025fac0`

---

## Cluster #361: 1 functions (0.02%, cumul 98.20%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> shr -> test`
- **Top mnemonics**: `add, call, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14025fe40` (60 B)

- End VA: `0x14025fe7c`
- Instructions: 18
- Top mnemonics: `{'call': 3, 'add': 3, 'xor': 2, 'ret': 2, 'sub': 1, 'mov': 1, 'shr': 1, 'test': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14025fe40`

---

## Cluster #362: 1 functions (0.02%, cumul 98.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x14025fe80` (2108 B)

- End VA: `0x1402606bc`
- Instructions: 504
- Top mnemonics: `{'mov': 191, 'cmp': 51, 'je': 36, 'test': 26, 'call': 26, 'sub': 23, 'lea': 19, 'jmp': 18}`
- Direct calls: 20
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14025fe80`

---

## Cluster #363: 1 functions (0.02%, cumul 98.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402606c0` (1031 B)

- End VA: `0x140260ac7`
- Instructions: 247
- Top mnemonics: `{'mov': 53, 'cmp': 29, 'test': 17, 'sub': 14, 'jl': 11, 'lea': 11, 'call': 11, 'nop': 11}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402606c0`

---

## Cluster #364: 1 functions (0.02%, cumul 98.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140260b20` (220 B)

- End VA: `0x140260bfc`
- Instructions: 68
- Top mnemonics: `{'mov': 20, 'test': 7, 'je': 5, 'cmp': 4, 'jmp': 4, 'add': 4, 'push': 3, 'jne': 3}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x140260b20`

---

## Cluster #365: 1 functions (0.02%, cumul 98.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140260c00` (242 B)

- End VA: `0x140260cf2`
- Instructions: 62
- Top mnemonics: `{'mov': 32, 'call': 5, 'sub': 3, 'test': 3, 'movsxd': 2, 'xor': 2, 'jmp': 2, 'add': 2}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xabadf00dc0cac01a`
- Callers: 1

### All 1 VAs in cluster:

`0x140260c00`

---

## Cluster #366: 1 functions (0.02%, cumul 98.29%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x140261120` (19 B)

- End VA: `0x140261133`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'sub': 1, 'call': 1, 'xor': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140261120`

---

## Cluster #367: 1 functions (0.02%, cumul 98.30%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> test -> jne`
- **Top mnemonics**: `sub, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140261170` (44 B)

- End VA: `0x14026119c`
- Instructions: 10
- Top mnemonics: `{'mov': 4, 'sub': 1, 'test': 1, 'jne': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140261170`

---

## Cluster #368: 1 functions (0.02%, cumul 98.32%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> movzx -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `adc`

### Representative function: `0x1402611c0` (824 B)

- End VA: `0x1402614f8`
- Instructions: 252
- Top mnemonics: `{'mov': 73, 'add': 22, 'cmp': 20, 'lea': 19, 'and': 15, 'pop': 15, 'ret': 15, 'shr': 13}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x1402611c0`

---

## Cluster #369: 1 functions (0.02%, cumul 98.34%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> and -> add`
- **Top mnemonics**: `and, call, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140261500` (19 B)

- End VA: `0x140261513`
- Instructions: 5
- Top mnemonics: `{'sub': 1, 'call': 1, 'and': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140261500`

---

## Cluster #370: 1 functions (0.02%, cumul 98.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140261520` (360 B)

- End VA: `0x140261688`
- Instructions: 100
- Top mnemonics: `{'mov': 33, 'movzx': 9, 'lea': 8, 'cmp': 8, 'call': 4, 'jne': 4, 'jmp': 4, 'sub': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x140261520`

---

## Cluster #371: 1 functions (0.02%, cumul 98.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402616a0` (362 B)

- End VA: `0x14026180a`
- Instructions: 101
- Top mnemonics: `{'mov': 34, 'lea': 8, 'cmp': 8, 'movzx': 7, 'call': 4, 'shl': 4, 'or': 4, 'jne': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1402616a0`

---

## Cluster #372: 1 functions (0.02%, cumul 98.39%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> call -> lea`
- **Top mnemonics**: `call, lea, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402618f0` (50 B)

- End VA: `0x140261922`
- Instructions: 13
- Top mnemonics: `{'call': 3, 'lea': 3, 'sub': 1, 'xor': 1, 'test': 1, 'je': 1, 'int3': 1, 'nop': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402618f0`

---

## Cluster #373: 1 functions (0.02%, cumul 98.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140262d40` (379 B)

- End VA: `0x140262ebb`
- Instructions: 97
- Top mnemonics: `{'mov': 33, 'cmp': 10, 'sub': 5, 'lea': 5, 'jmp': 5, 'movzx': 4, 'jne': 4, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x140262d40`

---

## Cluster #374: 1 functions (0.02%, cumul 98.43%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> cmp`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402636a0` (180 B)

- End VA: `0x140263754`
- Instructions: 50
- Top mnemonics: `{'mov': 14, 'test': 5, 'call': 5, 'lea': 4, 'add': 4, 'sub': 3, 'jne': 3, 'ret': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402636a0`

---

## Cluster #375: 1 functions (0.02%, cumul 98.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140263760` (1229 B)

- End VA: `0x140263c2d`
- Instructions: 323
- Top mnemonics: `{'mov': 107, 'cmp': 37, 'add': 27, 'lea': 25, 'sub': 17, 'jbe': 10, 'nop': 8, 'movdqu': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140263760`

---

## Cluster #376: 1 functions (0.02%, cumul 98.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402652e0` (1937 B)

- End VA: `0x140265a71`
- Instructions: 482
- Top mnemonics: `{'mov': 162, 'movzx': 37, 'cmp': 35, 'lea': 32, 'add': 24, 'inc': 22, 'sub': 19, 'movups': 16}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402652e0`

---

## Cluster #377: 1 functions (0.02%, cumul 98.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140265a80` (3266 B)

- End VA: `0x140266742`
- Instructions: 729
- Top mnemonics: `{'mov': 367, 'add': 54, 'sub': 35, 'cmp': 35, 'lea': 33, 'and': 32, 'movzx': 26, 'inc': 24}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140265a80`

---

## Cluster #378: 1 functions (0.02%, cumul 98.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140268780` (2257 B)

- End VA: `0x140269051`
- Instructions: 548
- Top mnemonics: `{'mov': 195, 'lea': 43, 'movzx': 37, 'cmp': 30, 'sub': 29, 'add': 23, 'and': 20, 'inc': 20}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140268780`

---

## Cluster #379: 1 functions (0.02%, cumul 98.52%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jg -> mov`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14026ae40` (734 B)

- End VA: `0x14026b11e`
- Instructions: 208
- Top mnemonics: `{'mov': 89, 'test': 16, 'add': 15, 'sub': 13, 'jne': 13, 'call': 13, 'ret': 13, 'cmp': 12}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14026ae40`

---

## Cluster #380: 1 functions (0.02%, cumul 98.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14026b120` (1364 B)

- End VA: `0x14026b674`
- Instructions: 324
- Top mnemonics: `{'mov': 125, 'cmp': 29, 'call': 16, 'lea': 15, 'jmp': 15, 'sub': 12, 'add': 10, 'test': 10}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14026b120`

---

## Cluster #381: 1 functions (0.02%, cumul 98.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x14026b680` (45 B)

- End VA: `0x14026b6ad`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'push': 3, 'pop': 3, 'xor': 2, 'sub': 1, 'test': 1, 'jne': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14026b680`

---

## Cluster #382: 1 functions (0.02%, cumul 98.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14026b6ad` (286 B)

- End VA: `0x14026b7cb`
- Instructions: 74
- Top mnemonics: `{'mov': 18, 'cmp': 11, 'add': 6, 'lea': 5, 'jg': 5, 'and': 4, 'movsxd': 3, 'movzx': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14026b6ad`

---

## Cluster #383: 1 functions (0.02%, cumul 98.59%)

- **Size bucket**: ?
- **Prologue**: `test -> js -> lea -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14026b7cb` (476 B)

- End VA: `0x14026b9a7`
- Instructions: 123
- Top mnemonics: `{'mov': 24, 'cmp': 17, 'add': 17, 'inc': 11, 'movzx': 8, 'shl': 7, 'jg': 6, 'lea': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14026b7cb`

---

## Cluster #384: 1 functions (0.02%, cumul 98.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140270ce0` (557 B)

- End VA: `0x140270f0d`
- Instructions: 149
- Top mnemonics: `{'mov': 58, 'lea': 11, 'movups': 9, 'movaps': 9, 'jne': 9, 'cmp': 8, 'call': 6, 'push': 5}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140270ce0`

---

## Cluster #385: 1 functions (0.02%, cumul 98.63%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> xor -> xor`
- **Top mnemonics**: `bt, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x140272010` (181 B)

- End VA: `0x1402720c5`
- Instructions: 60
- Top mnemonics: `{'mov': 17, 'xor': 7, 'bt': 4, 'or': 4, 'cpuid': 3, 'jae': 3, 'movzx': 3, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140272010`

---

## Cluster #386: 1 functions (0.02%, cumul 98.64%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> xor -> xor`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x1402720e0` (27 B)

- End VA: `0x1402720fb`
- Instructions: 6
- Top mnemonics: `{'xor': 2, 'sub': 1, 'mov': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402720e0`

---

## Cluster #387: 1 functions (0.02%, cumul 98.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1402720fb` (7 B)

- End VA: `0x140272102`
- Instructions: 2
- Top mnemonics: `{'mov': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402720fb`

---

## Cluster #388: 1 functions (0.02%, cumul 98.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> cpuid -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x140272102` (332 B)

- End VA: `0x14027224e`
- Instructions: 92
- Top mnemonics: `{'mov': 23, 'cmp': 11, 'jne': 8, 'and': 8, 'or': 6, 'test': 5, 'xor': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140272102`

---

## Cluster #389: 1 functions (0.02%, cumul 98.70%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> cpuid -> mov`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x14027224e` (148 B)

- End VA: `0x1402722e2`
- Instructions: 39
- Top mnemonics: `{'mov': 9, 'test': 4, 'cmp': 4, 'bts': 4, 'je': 3, 'jne': 3, 'bt': 2, 'and': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027224e`

---

## Cluster #390: 1 functions (0.02%, cumul 98.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> cmp -> je`
- **Top mnemonics**: `and, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402722e2` (36 B)

- End VA: `0x140272306`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'and': 1, 'cmp': 1, 'je': 1, 'btr': 1, 'or': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402722e2`

---

## Cluster #391: 1 functions (0.02%, cumul 98.73%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `shl, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x140272320` (115 B)

- End VA: `0x140272393`
- Instructions: 34
- Top mnemonics: `{'mov': 15, 'shl': 2, 'sub': 2, 'lea': 2, 'cmp': 2, 'jb': 2, 'xor': 2, 'movzx': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140272320`

---

## Cluster #392: 1 functions (0.02%, cumul 98.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x140272393` (83 B)

- End VA: `0x1402723e6`
- Instructions: 26
- Top mnemonics: `{'mov': 9, 'add': 5, 'shl': 3, 'cmp': 2, 'jae': 1, 'nop': 1, 'movzx': 1, 'inc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140272393`

---

## Cluster #393: 1 functions (0.02%, cumul 98.77%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402723e6` (21 B)

- End VA: `0x1402723fb`
- Instructions: 6
- Top mnemonics: `{'mov': 4, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402723e6`

---

## Cluster #394: 1 functions (0.02%, cumul 98.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> shl -> add -> jmp`
- **Top mnemonics**: `add, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402723fb` (11 B)

- End VA: `0x140272406`
- Instructions: 4
- Top mnemonics: `{'mov': 1, 'shl': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402723fb`

---

## Cluster #395: 1 functions (0.02%, cumul 98.80%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140272410` (41 B)

- End VA: `0x140272439`
- Instructions: 12
- Top mnemonics: `{'mov': 5, 'push': 1, 'sub': 1, 'lea': 1, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x140272410`

---

## Cluster #396: 1 functions (0.02%, cumul 98.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `movaps, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movdqa`

### Representative function: `0x140272440` (75 B)

- End VA: `0x14027248b`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'movdqa': 4, 'movaps': 3, 'push': 1, 'sub': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xaaaaaaaaaaaaaaab`
- Callers: 1

### All 1 VAs in cluster:

`0x140272440`

---

## Cluster #397: 1 functions (0.02%, cumul 98.84%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movd -> and`
- **Top mnemonics**: `movdqa, orps, paddd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x14027248b` (1598 B)

- End VA: `0x140272ac9`
- Instructions: 349
- Top mnemonics: `{'movdqa': 61, 'paddd': 37, 'orps': 36, 'psubd': 25, 'psrld': 24, 'pslld': 24, 'xorps': 24, 'pshuflw': 12}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027248b`

---

## Cluster #398: 1 functions (0.02%, cumul 98.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> call -> mov`
- **Top mnemonics**: `rol, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140272ac9` (895 B)

- End VA: `0x140272e48`
- Instructions: 243
- Top mnemonics: `{'mov': 33, 'sub': 25, 'rol': 25, 'xor': 25, 'movdqa': 21, 'lea': 17, 'add': 13, 'movd': 12}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140272ac9`

---

## Cluster #399: 1 functions (0.02%, cumul 98.88%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140272e60` (471 B)

- End VA: `0x140273037`
- Instructions: 130
- Top mnemonics: `{'mov': 19, 'cmp': 18, 'add': 10, 'lea': 9, 'sub': 8, 'and': 7, 'jg': 6, 'pop': 6}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x140272e60`

---

## Cluster #400: 1 functions (0.02%, cumul 98.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140273040` (421 B)

- End VA: `0x1402731e5`
- Instructions: 113
- Top mnemonics: `{'mov': 41, 'cmp': 16, 'sub': 6, 'call': 6, 'jmp': 5, 'jne': 5, 'lea': 4, 'and': 4}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 22

### All 1 VAs in cluster:

`0x140273040`

---

## Cluster #401: 1 functions (0.02%, cumul 98.91%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> xorps -> cvtsi2ss`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402734d0` (173 B)

- End VA: `0x14027357d`
- Instructions: 37
- Top mnemonics: `{'addss': 11, 'movaps': 9, 'mulss': 9, 'xorps': 3, 'cvtsi2ss': 2, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1402734d0`

---

## Cluster #402: 1 functions (0.02%, cumul 98.93%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> xorps -> movaps`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140273750` (261 B)

- End VA: `0x140273855`
- Instructions: 51
- Top mnemonics: `{'addss': 15, 'movaps': 14, 'mulss': 13, 'xorps': 3, 'cvtsi2ss': 3, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140273750`

---

## Cluster #403: 1 functions (0.02%, cumul 98.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140273f40` (683 B)

- End VA: `0x1402741eb`
- Instructions: 186
- Top mnemonics: `{'mov': 49, 'add': 20, 'sub': 15, 'lea': 15, 'cmp': 12, 'and': 8, 'shr': 8, 'push': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140273f40`

---

## Cluster #404: 1 functions (0.02%, cumul 98.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140274200` (1141 B)

- End VA: `0x140274675`
- Instructions: 280
- Top mnemonics: `{'mov': 100, 'sub': 20, 'add': 19, 'movzx': 19, 'and': 18, 'cmp': 15, 'lea': 12, 'rol': 12}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x808080808080, 0xfffffdfdfdfdfdfd, 0xffffefefefefefef, 0x808080808080, 0xfffffdfdfdfdfdfd`
- Callers: 1

### All 1 VAs in cluster:

`0x140274200`

---

## Cluster #405: 1 functions (0.02%, cumul 98.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140274680` (550 B)

- End VA: `0x1402748a6`
- Instructions: 152
- Top mnemonics: `{'mov': 51, 'sub': 15, 'cmp': 8, 'lea': 8, 'add': 8, 'shr': 6, 'and': 6, 'push': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140274680`

---

## Cluster #406: 1 functions (0.02%, cumul 99.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `shr, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402748c0` (1135 B)

- End VA: `0x140274d2f`
- Instructions: 285
- Top mnemonics: `{'mov': 123, 'shr': 26, 'sub': 20, 'and': 18, 'add': 16, 'movzx': 12, 'rol': 12, 'lea': 11}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x808080808080, 0xffff979797979797, 0xffffd7d7d7d7d7d7, 0x808080808080, 0xffffd7d7d7d7d7d7`
- Callers: 1

### All 1 VAs in cluster:

`0x1402748c0`

---

## Cluster #407: 1 functions (0.02%, cumul 99.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> sub -> mov`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402754b5` (997 B)

- End VA: `0x14027589a`
- Instructions: 253
- Top mnemonics: `{'mov': 74, 'sub': 40, 'lea': 22, 'add': 18, 'cmp': 15, 'shr': 12, 'sar': 9, 'or': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000, 0x8000000000000, 0x8000000000000, 0x8000000000000, 0x8000000000000`
- Callers: 0

### All 1 VAs in cluster:

`0x1402754b5`

---

## Cluster #408: 1 functions (0.02%, cumul 99.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> sub -> cqo -> and`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14027589a` (91 B)

- End VA: `0x1402758f5`
- Instructions: 29
- Top mnemonics: `{'mov': 4, 'sub': 4, 'cmp': 4, 'add': 3, 'sar': 3, 'cqo': 2, 'and': 2, 'jmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027589a`

---

## Cluster #409: 1 functions (0.02%, cumul 99.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140276ae0` (372 B)

- End VA: `0x140276c54`
- Instructions: 92
- Top mnemonics: `{'mov': 38, 'lea': 9, 'push': 5, 'cmp': 5, 'pop': 5, 'test': 4, 'sub': 3, 'je': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140276ae0`

---

## Cluster #410: 1 functions (0.02%, cumul 99.07%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> movaps -> xor`
- **Top mnemonics**: `movaps, push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x140276c60` (15 B)

- End VA: `0x140276c6f`
- Instructions: 4
- Top mnemonics: `{'push': 1, 'sub': 1, 'movaps': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140276c60`

---

## Cluster #411: 1 functions (0.02%, cumul 99.09%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movd -> mov`
- **Top mnemonics**: `movd, pshufd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jl`

### Representative function: `0x140276c6f` (44 B)

- End VA: `0x140276c9b`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'movd': 2, 'pshufd': 2, 'movaps': 1, 'cmp': 1, 'jl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140276c6f`

---

## Cluster #412: 1 functions (0.02%, cumul 99.11%)

- **Size bucket**: ?
- **Prologue**: `movaps -> lea -> movaps -> mov`
- **Top mnemonics**: `movaps, movdqa, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movaps`

### Representative function: `0x140276c9b` (331 B)

- End VA: `0x140276de6`
- Instructions: 69
- Top mnemonics: `{'movdqu': 9, 'movaps': 8, 'movdqa': 8, 'pmuludq': 8, 'pshufd': 8, 'psrldq': 5, 'punpckldq': 4, 'psubd': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140276c9b`

---

## Cluster #413: 1 functions (0.02%, cumul 99.13%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> sub -> cmp`
- **Top mnemonics**: `movaps, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jge`

### Representative function: `0x140276de6` (21 B)

- End VA: `0x140276dfb`
- Instructions: 5
- Top mnemonics: `{'movaps': 1, 'mov': 1, 'sub': 1, 'cmp': 1, 'jge': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140276de6`

---

## Cluster #414: 1 functions (0.02%, cumul 99.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jb`
- **Top mnemonics**: `lea, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x140276dfb` (282 B)

- End VA: `0x140276f15`
- Instructions: 66
- Top mnemonics: `{'lea': 10, 'movdqu': 8, 'mov': 7, 'cmp': 7, 'pmovzxbd': 4, 'pmulld': 4, 'psubd': 4, 'jl': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140276dfb`

---

## Cluster #415: 1 functions (0.02%, cumul 99.16%)

- **Size bucket**: ?
- **Prologue**: `movaps -> add -> pop -> ret`
- **Top mnemonics**: `add, movaps, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140276f15` (12 B)

- End VA: `0x140276f21`
- Instructions: 4
- Top mnemonics: `{'movaps': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140276f15`

---

## Cluster #416: 1 functions (0.02%, cumul 99.18%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> lea`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x140276f40` (10 B)

- End VA: `0x140276f4a`
- Instructions: 4
- Top mnemonics: `{'push': 3, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x140276f40`

---

## Cluster #417: 1 functions (0.02%, cumul 99.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> cdqe -> xor -> mov`
- **Top mnemonics**: `lea, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movsxd`

### Representative function: `0x140276f4a` (161 B)

- End VA: `0x140276feb`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'lea': 4, 'movdqu': 4, 'sub': 3, 'nop': 2, 'cmp': 2, 'movsxd': 2, 'cdqe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140276f4a`

---

## Cluster #418: 1 functions (0.02%, cumul 99.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> lea -> lea`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x140276feb` (44 B)

- End VA: `0x140277017`
- Instructions: 10
- Top mnemonics: `{'lea': 5, 'cmp': 2, 'mov': 1, 'ja': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140276feb`

---

## Cluster #419: 1 functions (0.02%, cumul 99.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movq, punpcklbw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x140277017` (391 B)

- End VA: `0x14027719e`
- Instructions: 96
- Top mnemonics: `{'mov': 10, 'punpcklbw': 10, 'movq': 9, 'lea': 8, 'cmp': 6, 'sub': 6, 'add': 5, 'psllw': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140277017`

---

## Cluster #420: 1 functions (0.02%, cumul 99.25%)

- **Size bucket**: ?
- **Prologue**: `mov`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x14027719e` (5 B)

- End VA: `0x1402771a3`
- Instructions: 1
- Top mnemonics: `{'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027719e`

---

## Cluster #421: 1 functions (0.02%, cumul 99.27%)

- **Size bucket**: ?
- **Prologue**: `movsxd -> mov -> movsxd -> cmp`
- **Top mnemonics**: `cmp, movsxd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jge`

### Representative function: `0x1402771a3` (16 B)

- End VA: `0x1402771b3`
- Instructions: 5
- Top mnemonics: `{'movsxd': 2, 'mov': 1, 'cmp': 1, 'jge': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1402771a3`

---

## Cluster #422: 1 functions (0.02%, cumul 99.29%)

- **Size bucket**: ?
- **Prologue**: `sub -> lea -> sub -> lea`
- **Top mnemonics**: `lea, pop, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402771b3` (56 B)

- End VA: `0x1402771eb`
- Instructions: 17
- Top mnemonics: `{'lea': 4, 'sub': 3, 'pop': 3, 'movzx': 2, 'shl': 1, 'or': 1, 'mov': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1402771b3`

---

## Cluster #423: 1 functions (0.02%, cumul 99.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140277200` (1435 B)

- End VA: `0x14027779b`
- Instructions: 361
- Top mnemonics: `{'mov': 116, 'lea': 32, 'test': 27, 'sub': 17, 'jmp': 17, 'movzx': 15, 'call': 15, 'xor': 13}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140277200`

---

## Cluster #424: 1 functions (0.02%, cumul 99.32%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> lea -> movaps`
- **Top mnemonics**: `movdqa, movq, punpcklwd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402777a0` (536 B)

- End VA: `0x1402779b8`
- Instructions: 96
- Top mnemonics: `{'movq': 16, 'movdqa': 12, 'punpcklwd': 12, 'punpckhwd': 12, 'movaps': 10, 'punpcklbw': 8, 'movdqu': 8, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1402777a0`

---

## Cluster #425: 1 functions (0.02%, cumul 99.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movzx, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1402779c0` (1116 B)

- End VA: `0x140277e1c`
- Instructions: 300
- Top mnemonics: `{'mov': 98, 'sub': 26, 'movzx': 24, 'cmp': 19, 'shr': 18, 'lea': 15, 'and': 15, 'or': 11}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402779c0`

---

## Cluster #426: 1 functions (0.02%, cumul 99.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140277fe0` (2242 B)

- End VA: `0x1402788a2`
- Instructions: 633
- Top mnemonics: `{'mov': 103, 'lea': 57, 'jmp': 50, 'shl': 45, 'test': 44, 'xor': 44, 'movzx': 41, 'jle': 40}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x100000000000000, 0x100000000000000, 0x7fffffffffffff`
- Callers: 1

### All 1 VAs in cluster:

`0x140277fe0`

---

## Cluster #427: 1 functions (0.02%, cumul 99.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1402788c0` (326 B)

- End VA: `0x140278a06`
- Instructions: 90
- Top mnemonics: `{'mov': 36, 'lea': 9, 'sub': 7, 'cmp': 6, 'push': 5, 'shr': 4, 'add': 3, 'inc': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402788c0`

---

## Cluster #428: 1 functions (0.02%, cumul 99.39%)

- **Size bucket**: ?
- **Prologue**: `movaps -> sub -> movaps -> movaps`
- **Top mnemonics**: `jmp, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x140278a06` (582 B)

- End VA: `0x140278c4c`
- Instructions: 144
- Top mnemonics: `{'mov': 19, 'movdqa': 13, 'jmp': 9, 'shl': 9, 'lea': 9, 'movaps': 8, 'test': 8, 'jle': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140278a06`

---

## Cluster #429: 1 functions (0.02%, cumul 99.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> lea`
- **Top mnemonics**: `inc, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140278c4c` (149 B)

- End VA: `0x140278ce1`
- Instructions: 41
- Top mnemonics: `{'mov': 12, 'pop': 5, 'inc': 4, 'lea': 3, 'movzx': 3, 'movdqu': 1, 'call': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140278c4c`

---

## Cluster #430: 1 functions (0.02%, cumul 99.43%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jl`

### Representative function: `0x140278d00` (561 B)

- End VA: `0x140278f31`
- Instructions: 146
- Top mnemonics: `{'mov': 33, 'lea': 17, 'test': 9, 'sub': 8, 'movzx': 8, 'shl': 8, 'jle': 8, 'jmp': 7}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140278d00`

---

## Cluster #431: 1 functions (0.02%, cumul 99.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `and, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jns`

### Representative function: `0x140278f31` (317 B)

- End VA: `0x14027906e`
- Instructions: 79
- Top mnemonics: `{'mov': 41, 'lea': 7, 'and': 7, 'add': 5, 'shr': 5, 'sub': 3, 'call': 2, 'sar': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140278f31`

---

## Cluster #432: 1 functions (0.02%, cumul 99.46%)

- **Size bucket**: ?
- **Prologue**: `bt -> jae -> call -> jmp`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027906e` (123 B)

- End VA: `0x1402790e9`
- Instructions: 39
- Top mnemonics: `{'pop': 12, 'call': 6, 'mov': 4, 'jmp': 3, 'test': 2, 'add': 2, 'ret': 2, 'bt': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027906e`

---

## Cluster #433: 1 functions (0.02%, cumul 99.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movzx, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140279100` (1240 B)

- End VA: `0x1402795d8`
- Instructions: 326
- Top mnemonics: `{'mov': 112, 'movzx': 30, 'sub': 26, 'shr': 20, 'add': 17, 'or': 16, 'cmp': 15, 'lea': 14}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140279100`

---

## Cluster #434: 1 functions (0.02%, cumul 99.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, movdqu`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1402795e0` (2213 B)

- End VA: `0x140279e85`
- Instructions: 552
- Top mnemonics: `{'movdqu': 104, 'mov': 92, 'add': 45, 'lea': 44, 'cmp': 40, 'sub': 25, 'movzx': 16, 'and': 16}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1402795e0`

---

## Cluster #435: 1 functions (0.02%, cumul 99.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `movzx, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x140279ea0` (289 B)

- End VA: `0x140279fc1`
- Instructions: 83
- Top mnemonics: `{'mov': 28, 'movzx': 5, 'pop': 4, 'and': 4, 'test': 3, 'lea': 3, 'cmp': 3, 'jae': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x140279ea0`

---

## Cluster #436: 1 functions (0.02%, cumul 99.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x140279fe0` (118 B)

- End VA: `0x14027a056`
- Instructions: 32
- Top mnemonics: `{'mov': 12, 'push': 5, 'cmp': 3, 'sub': 2, 'movsxd': 1, 'ja': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x140279fe0`

---

## Cluster #437: 1 functions (0.02%, cumul 99.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> cmovl`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14027a056` (612 B)

- End VA: `0x14027a2ba`
- Instructions: 163
- Top mnemonics: `{'mov': 44, 'lea': 16, 'add': 12, 'sub': 10, 'xor': 10, 'cmp': 10, 'shl': 9, 'and': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfff00000fff, 0x707070707070707, 0x3f003f003f003f, 0xff000000ff, 0x303030303030303`
- Callers: 0

### All 1 VAs in cluster:

`0x14027a056`

---

## Cluster #438: 1 functions (0.02%, cumul 99.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> add -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027a2ba` (28 B)

- End VA: `0x14027a2d6`
- Instructions: 9
- Top mnemonics: `{'pop': 5, 'mov': 2, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027a2ba`

---

## Cluster #439: 1 functions (0.02%, cumul 99.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027a2e0` (1451 B)

- End VA: `0x14027a88b`
- Instructions: 414
- Top mnemonics: `{'mov': 106, 'jmp': 33, 'lea': 31, 'movzx': 30, 'test': 29, 'shl': 29, 'jle': 24, 'or': 23}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x14027a2e0`

---

## Cluster #440: 1 functions (0.02%, cumul 99.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> xor -> sub`
- **Top mnemonics**: `jle, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027a8a0` (213 B)

- End VA: `0x14027a975`
- Instructions: 67
- Top mnemonics: `{'mov': 11, 'test': 8, 'jle': 8, 'movzx': 8, 'jmp': 7, 'shl': 7, 'or': 7, 'lea': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14027a8a0`

---

## Cluster #441: 1 functions (0.02%, cumul 99.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `dec`

### Representative function: `0x14027a9e0` (268 B)

- End VA: `0x14027aaec`
- Instructions: 73
- Top mnemonics: `{'mov': 25, 'lea': 12, 'push': 7, 'cmp': 5, 'add': 4, 'cmovbe': 3, 'sub': 2, 'movsxd': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14027a9e0`

---

## Cluster #442: 1 functions (0.02%, cumul 99.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> nop -> mov`
- **Top mnemonics**: `shl, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x14027aaec` (579 B)

- End VA: `0x14027ad2f`
- Instructions: 147
- Top mnemonics: `{'mov': 45, 'shl': 10, 'sub': 10, 'movzx': 9, 'add': 9, 'nop': 7, 'lea': 7, 'shr': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027aaec`

---

## Cluster #443: 1 functions (0.02%, cumul 99.66%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027ad2f` (15 B)

- End VA: `0x14027ad3e`
- Instructions: 9
- Top mnemonics: `{'pop': 7, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027ad2f`

---

## Cluster #444: 1 functions (0.02%, cumul 99.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027ad40` (3316 B)

- End VA: `0x14027ba34`
- Instructions: 910
- Top mnemonics: `{'mov': 257, 'lea': 74, 'jmp': 65, 'shl': 59, 'test': 55, 'movzx': 54, 'jle': 50, 'or': 50}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14027ad40`

---

## Cluster #445: 1 functions (0.02%, cumul 99.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movaps, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x14027baa0` (145 B)

- End VA: `0x14027bb31`
- Instructions: 37
- Top mnemonics: `{'mov': 11, 'movaps': 10, 'push': 7, 'cmp': 3, 'sub': 2, 'jae': 2, 'add': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14027baa0`

---

## Cluster #446: 1 functions (0.02%, cumul 99.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> cmovae`
- **Top mnemonics**: `cmovae, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x14027bb31` (77 B)

- End VA: `0x14027bb7e`
- Instructions: 17
- Top mnemonics: `{'mov': 7, 'lea': 4, 'cmovae': 1, 'sub': 1, 'je': 1, 'call': 1, 'xorps': 1, 'movups': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027bb31`

---

## Cluster #447: 1 functions (0.02%, cumul 99.73%)

- **Size bucket**: ?
- **Prologue**: `movdqa -> movdqa -> test -> je`
- **Top mnemonics**: `movaps, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027bb7e` (549 B)

- End VA: `0x14027bda3`
- Instructions: 125
- Top mnemonics: `{'movdqa': 19, 'movaps': 10, 'mov': 7, 'pop': 7, 'paddb': 6, 'pshufb': 6, 'movdqu': 5, 'lea': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027bb7e`

---

## Cluster #448: 1 functions (0.02%, cumul 99.75%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> rol -> test`
- **Top mnemonics**: `cmp, jne, rol`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14027bdd0` (30 B)

- End VA: `0x14027bdee`
- Instructions: 8
- Top mnemonics: `{'jne': 2, 'cmp': 1, 'rol': 1, 'test': 1, 'ret': 1, 'ror': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 76
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027bdd0`

---

## Cluster #449: 1 functions (0.02%, cumul 99.77%)

- **Size bucket**: ?
- **Prologue**: `jmp -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x14027be00` (5 B)

- End VA: `0x14027be05`
- Instructions: 4
- Top mnemonics: `{'int3': 3, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027be00`

---

## Cluster #450: 1 functions (0.02%, cumul 99.79%)

- **Size bucket**: ?
- **Prologue**: `jmp`
- **Top mnemonics**: `jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14027be20` (6 B)

- End VA: `0x14027be26`
- Instructions: 1
- Top mnemonics: `{'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x14027be20`

---

## Cluster #451: 1 functions (0.02%, cumul 99.80%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jb -> test`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027be40` (199 B)

- End VA: `0x14027bf07`
- Instructions: 69
- Top mnemonics: `{'jne': 12, 'mov': 10, 'cmp': 9, 'add': 5, 'je': 4, 'dec': 4, 'sbb': 4, 'test': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 171

### All 1 VAs in cluster:

`0x14027be40`

---

## Cluster #452: 1 functions (0.02%, cumul 99.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jb -> cmp`
- **Top mnemonics**: `movaps, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027bf40` (682 B)

- End VA: `0x14027c1ea`
- Instructions: 166
- Top mnemonics: `{'movups': 28, 'mov': 17, 'movaps': 17, 'nop': 16, 'je': 9, 'sub': 9, 'dec': 8, 'add': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1300

### All 1 VAs in cluster:

`0x14027bf40`

---

## Cluster #453: 1 functions (0.02%, cumul 99.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> movzx -> movabs -> imul`
- **Top mnemonics**: `cmp, movaps`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027c200` (263 B)

- End VA: `0x14027c307`
- Instructions: 68
- Top mnemonics: `{'mov': 7, 'movaps': 7, 'cmp': 6, 'movups': 6, 'lea': 5, 'jb': 4, 'and': 4, 'ret': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 875

### All 1 VAs in cluster:

`0x14027c200`

---

## Cluster #454: 1 functions (0.02%, cumul 99.86%)

- **Size bucket**: ?
- **Prologue**: `push -> test -> je -> mov`
- **Top mnemonics**: `add, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14027c340` (67 B)

- End VA: `0x14027c383`
- Instructions: 21
- Top mnemonics: `{'mov': 4, 'movups': 4, 'add': 2, 'push': 1, 'test': 1, 'je': 1, 'and': 1, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027c340`

---

## Cluster #455: 1 functions (0.02%, cumul 99.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movaps, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x14027c3c0` (38 B)

- End VA: `0x14027c3e6`
- Instructions: 16
- Top mnemonics: `{'push': 5, 'pop': 5, 'movaps': 2, 'sub': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x14027c3c0`

---

## Cluster #456: 1 functions (0.02%, cumul 99.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x14027c438` (44 B)

- End VA: `0x14027c464`
- Instructions: 14
- Top mnemonics: `{'mov': 6, 'call': 2, 'push': 1, 'sub': 1, 'add': 1, 'pop': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14027c438`

---

## Cluster #457: 1 functions (0.02%, cumul 99.91%)

- **Size bucket**: ?
- **Prologue**: `and -> mov -> mov -> and`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x140385000` (31744 B)

- End VA: `0x14038cc00`
- Instructions: 141
- Top mnemonics: `{'mov': 27, 'movabs': 24, 'push': 20, 'jmp': 11, 'pop': 9, 'lea': 8, 'xchg': 4, 'call': 4}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0xfffffffff4f2db72, 0xfffffffff4f32df3, 0xfffffffff4f2cccf, 0xfffffffff4f2ba1e, 0xfffffffff4cba77d`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x140385000`

---

## Cluster #458: 1 functions (0.02%, cumul 99.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> sti -> xor -> mov`
- **Top mnemonics**: `jmp, sti`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1403c7c13` (42 B)

- End VA: `0x1403c7c3d`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'jmp': 2, 'sti': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1403c7c13`

---

## Cluster #459: 1 functions (0.02%, cumul 99.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lock inc -> pushfq`
- **Top mnemonics**: `jmp, lock inc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1403e134d` (62 B)

- End VA: `0x1403e138b`
- Instructions: 12
- Top mnemonics: `{'mov': 6, 'jmp': 2, 'lock inc': 1, 'pushfq': 1, 'pop': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1403e134d`

---

## Cluster #460: 1 functions (0.02%, cumul 99.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> int3 -> xor -> mov`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1404035f3` (42 B)

- End VA: `0x14040361d`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'jmp': 2, 'int3': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1404035f3`

---

## Cluster #461: 1 functions (0.02%, cumul 99.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> xchg`
- **Top mnemonics**: `jmp, xchg`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x140419a8a` (67 B)

- End VA: `0x140419acd`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'jmp': 2, 'xchg': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x140419a8a`

---

## Cluster #462: 1 functions (0.02%, cumul 100.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> rdpmc -> mov`
- **Top mnemonics**: `jmp, rdpmc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x14045efc9` (59 B)

- End VA: `0x14045f004`
- Instructions: 10
- Top mnemonics: `{'mov': 6, 'jmp': 2, 'rdpmc': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x14045efc9`

---

