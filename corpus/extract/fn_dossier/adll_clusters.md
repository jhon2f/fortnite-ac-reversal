# adll — function cluster dossier

**689 functions analyzed, grouped into 300 behavioral clusters.**

Clustering key = (size bucket, first-4-mnemonic prologue, top-3 non-trivial mnemonics, call-pattern bucket, terminal).

---

## Cluster #1: 28 functions (4.06%, cumul 4.06%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180022c8e` (2536 B)

- End VA: `0x180023676`
- Instructions: 530
- Top mnemonics: `{'mov': 202, 'movabs': 54, 'xor': 44, 'imul': 39, 'cmp': 22, 'add': 22, 'je': 19, 'call': 19}`
- Direct calls: 2
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x502f4f41a07f3d89, 0xab290641c3cff9ff, 0xec7b153d70d75cb3, 0xd291ba510acb2201`
- Callers: 0

### All 28 VAs in cluster:

`0x180022c8e, 0x180003b1c, 0x1800046e8, 0x18004865c, 0x180044123, 0x1800c1664, 0x18003ffa5, 0x18003d7e5, 0x18001f218, 0x1800c0f3c, 0x180075d9a, 0x18003def9, 0x18003dbd9, 0x18001014a, 0x18004683a, 0x180010448, 0x1800b8fb3, 0x18002b300, 0x180066a5e, 0x180003734, 0x18003bbd6, 0x180065650, 0x1800c13fa, 0x18003b9b6, 0x1800b3784, 0x1800bb8e4, 0x1800c00d8, 0x180077aa8`

---

## Cluster #2: 26 functions (3.77%, cumul 7.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18004dd10` (6171 B)

- End VA: `0x18004f52b`
- Instructions: 1224
- Top mnemonics: `{'mov': 431, 'movabs': 200, 'xor': 189, 'imul': 150, 'add': 38, 'sub': 35, 'call': 35, 'shr': 25}`
- Direct calls: 7
- Indirect calls: 28
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x3c140fdd18774588`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 26 VAs in cluster:

`0x18004dd10, 0x180023676, 0x1800ab6f8, 0x18003f937, 0x18004d1f5, 0x18006c4c6, 0x1800b8803, 0x1800ad550, 0x18004b629, 0x180022552, 0x180065871, 0x18004c3fd, 0x1800a127c, 0x18006c098, 0x18006664a, 0x1800aaece, 0x1800c0798, 0x18001a8b6, 0x18003e320, 0x18004c092, 0x1800ac85c, 0x1800a3aca, 0x18004c85f, 0x18003b148, 0x18003b522, 0x18003b35c`

---

## Cluster #3: 24 functions (3.48%, cumul 11.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800403d0` (1035 B)

- End VA: `0x1800407db`
- Instructions: 225
- Top mnemonics: `{'mov': 65, 'xor': 30, 'movabs': 28, 'imul': 26, 'pop': 16, 'push': 8, 'sub': 7, 'shr': 6}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- Hot constants: `0xe9590660ecd83a4c, 0x4639cd9c54dc6ac3, 0x94d049bb133111eb, 0x2b9cc9fa0a846723, 0x3f2c072e3cdef90`
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 24 VAs in cluster:

`0x1800403d0, 0x1800407db, 0x18004fdc0, 0x18004fa20, 0x180020fe1, 0x18001e3ba, 0x1800b8d5b, 0x180073197, 0x180072b6b, 0x1800a20b8, 0x180007838, 0x180072dab, 0x1800bd09f, 0x180056b3b, 0x18007e5a8, 0x180070b6f, 0x1800705a3, 0x1800c408f, 0x18008e6d4, 0x1800bfd4e, 0x180070f56, 0x1800a16b3, 0x180011de2, 0x18000ff68`

---

## Cluster #4: 19 functions (2.76%, cumul 14.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800449a4` (1461 B)

- End VA: `0x180044f59`
- Instructions: 304
- Top mnemonics: `{'mov': 114, 'movabs': 38, 'imul': 32, 'xor': 25, 'call': 15, 'sub': 13, 'neg': 9, 'push': 8}`
- Direct calls: 0
- Indirect calls: 15
- IAT refs: []
- Hot constants: `0xd02a611dd64838ae, 0x820a9d764fd42eae, 0x338f6363ee9b51a9, 0x302ddebae5d37e9c, 0x94d049bb133111eb`
- Callers: 0

### All 19 VAs in cluster:

`0x1800449a4, 0x180065ee4, 0x1800b1e66, 0x1800b1bce, 0x180041ec2, 0x180004462, 0x1800057ba, 0x18002e644, 0x180044f59, 0x1800b1a10, 0x1800717fd, 0x180043549, 0x1800c1f62, 0x1800ac6dd, 0x1800adb43, 0x18002511a, 0x18002be96, 0x18006bf62, 0x1800b9250`

---

## Cluster #5: 19 functions (2.76%, cumul 16.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18001ead4` (975 B)

- End VA: `0x18001eea3`
- Instructions: 208
- Top mnemonics: `{'mov': 62, 'movabs': 27, 'imul': 26, 'xor': 26, 'pop': 16, 'push': 8, 'add': 6, 'sub': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- Hot constants: `0xecd984e27131f865, 0xdf63ff3356a6705a, 0x939514111a6af4f4, 0x245a7418eec6c910, 0x94d049bb133111eb`
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 19 VAs in cluster:

`0x18001ead4, 0x180020c37, 0x180040bc4, 0x18001f9bb, 0x180005d0c, 0x18004cf8a, 0x180011b37, 0x1800059e8, 0x18002238b, 0x1800221d9, 0x180005fe2, 0x1800c0b60, 0x180070803, 0x18000afec, 0x18008e5a9, 0x18003bf1c, 0x18003be01, 0x18002200d, 0x1800220f3`

---

## Cluster #6: 16 functions (2.32%, cumul 19.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18003c676` (1421 B)

- End VA: `0x18003cc03`
- Instructions: 290
- Top mnemonics: `{'mov': 87, 'xor': 49, 'movabs': 41, 'imul': 39, 'push': 8, 'pop': 8, 'lea': 7, 'add': 7}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- Hot constants: `0xf38b8aa3a81811ca, 0xb0c1801ce1d6836a, 0x7164d02c6733aacb, 0x94d049bb133111eb, 0xce9a2dcd55ac1316`
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 16 VAs in cluster:

`0x18003c676, 0x18003d28c, 0x18003cc04, 0x1800a0d64, 0x1800114c8, 0x1800a6088, 0x18002bba8, 0x18000b2b6, 0x18000f94a, 0x1800a0b7d, 0x18000fb90, 0x180007576, 0x180010c95, 0x180011ebe, 0x180006eb2, 0x18003b85c`

---

## Cluster #7: 14 functions (2.03%, cumul 21.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800515c3` (2873 B)

- End VA: `0x1800520fc`
- Instructions: 683
- Top mnemonics: `{'mov': 276, 'xor': 90, 'imul': 50, 'movabs': 36, 'sub': 35, 'shl': 26, 'shr': 20, 'add': 20}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xa86c00aebed0ffc4, 0x9a5d2c5fe6c8b6e4, 0x8bf4819f74e7b701, 0x674c703faabb0080, 0x653cb6a3e2aabc5c`
- Callers: 0

### All 14 VAs in cluster:

`0x1800515c3, 0x18005bf7c, 0x1800a9871, 0x1800a9b4b, 0x1800a9df6, 0x1800a9360, 0x1800aa095, 0x1800a95f8, 0x1800a90fa, 0x1800a8e95, 0x180007a20, 0x18004b4f8, 0x1800719a0, 0x18002b755`

---

## Cluster #8: 14 functions (2.03%, cumul 23.22%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180074b3a` (4704 B)

- End VA: `0x180075d9a`
- Instructions: 940
- Top mnemonics: `{'mov': 381, 'movabs': 86, 'xor': 70, 'imul': 62, 'lea': 44, 'call': 42, 'test': 42, 'sub': 39}`
- Direct calls: 8
- Indirect calls: 34
- IAT refs: []
- Hot constants: `0xa8fcccbde01398a9, 0x3385c8aad5beb924, 0x94d049bb133111eb, 0x801de2978ab13de4, 0x19c337f7bdd32461`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 14 VAs in cluster:

`0x180074b3a, 0x1800b4580, 0x1800478e3, 0x18006277d, 0x180021357, 0x1800760ed, 0x1800970ba, 0x1800af5eb, 0x1800b3aeb, 0x18007117d, 0x1800c6e2c, 0x180046b21, 0x1800b0e17, 0x18005d0f4`

---

## Cluster #9: 12 functions (1.74%, cumul 24.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180041a71` (1105 B)

- End VA: `0x180041ec2`
- Instructions: 239
- Top mnemonics: `{'mov': 78, 'movabs': 33, 'imul': 28, 'xor': 28, 'call': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0xa1e28f6a0d1035bc, 0x9b0c09ab13ce4dd5, 0x94d049bb133111eb, 0x38a9292d4ff80d5b, 0x3607fefa833d62a0`
- Callers: 0

### All 12 VAs in cluster:

`0x180041a71, 0x18004248f, 0x18001fd20, 0x18002b81e, 0x18000d238, 0x180044691, 0x1800421ae, 0x180041794, 0x1800ab2bb, 0x1800436d5, 0x18001dd0a, 0x1800c1c4e`

---

## Cluster #10: 11 functions (1.60%, cumul 26.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18008e986` (746 B)

- End VA: `0x18008ec70`
- Instructions: 164
- Top mnemonics: `{'mov': 44, 'movabs': 18, 'xor': 16, 'call': 16, 'imul': 15, 'test': 10, 'je': 10, 'sub': 8}`
- Direct calls: 0
- Indirect calls: 16
- IAT refs: ['KERNEL32.dll!CloseHandle', 'KERNEL32.dll!SetEvent', 'KERNEL32.dll!UnmapViewOfFile']
- Hot constants: `0x94d049bb133111eb, 0x825b0e2a7b46d9e, 0x7a00bf4bffeb3456, 0xf992150be5a0e9ec, 0x3b86f3db57c41d40`
- Callers: 1
- **Inferred role**: uses 3 IAT imports

### All 11 VAs in cluster:

`0x18008e986, 0x18003c155, 0x1800bfe50, 0x18005cdce, 0x1800b4081, 0x1800473fc, 0x1800b866d, 0x18000563e, 0x1800bb524, 0x18002ddb4, 0x1800ba730`

---

## Cluster #11: 9 functions (1.31%, cumul 27.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18005436a` (331 B)

- End VA: `0x1800544b5`
- Instructions: 72
- Top mnemonics: `{'movabs': 11, 'mov': 10, 'imul': 10, 'xor': 9, 'sub': 4, 'pop': 4, 'shr': 3, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9ec4dbc89d6218f7, 0x8fabf8b9df2587fe, 0x5d91960d41f1fda9, 0xf128d13a629af2d`
- Callers: 0

### All 9 VAs in cluster:

`0x18005436a, 0x18000738e, 0x18004669c, 0x180007744, 0x18000c430, 0x180066296, 0x1800a7742, 0x1800a6d36, 0x1800a6fe4`

---

## Cluster #12: 9 functions (1.31%, cumul 29.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180007c08` (13284 B)

- End VA: `0x18000afec`
- Instructions: 2540
- Top mnemonics: `{'mov': 977, 'movabs': 285, 'xor': 274, 'imul': 230, 'call': 127, 'lea': 109, 'sub': 96, 'cmp': 89}`
- Direct calls: 47
- Indirect calls: 80
- IAT refs: []
- String refs (1):
  - `0x180009260` -> `0x1801003ac`: `W:SysWOW64`
- Hot constants: `0x94d049bb133111eb, 0x164f7a482cd79fb2, 0xcdad0cf2a46dc5fd, 0x967618fa956e037f, 0x8c8c3faaa3e442eb`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 9 VAs in cluster:

`0x180007c08, 0x18001ad28, 0x18000d566, 0x1800a3d36, 0x1800734f8, 0x18002d090, 0x180064b40, 0x18001937e, 0x18008dfc4`

---

## Cluster #13: 9 functions (1.31%, cumul 30.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18000b658` (429 B)

- End VA: `0x18000b805`
- Instructions: 95
- Top mnemonics: `{'mov': 19, 'movabs': 18, 'imul': 12, 'xor': 12, 'push': 6, 'pop': 6, 'shr': 3, 'shl': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc7c9bd6f806fbbf7, 0xbe02c54a4ad5fb70, 0x878bb9db0199d191, 0x7b96cd4b0b799d41`
- Callers: 0

### All 9 VAs in cluster:

`0x18000b658, 0x1800ad3aa, 0x1800acc9d, 0x1800438ad, 0x1800c1df0, 0x1800c20e6, 0x180010a88, 0x1800a5ed1, 0x1800257db`

---

## Cluster #14: 9 functions (1.31%, cumul 31.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180066ce2` (15758 B)

- End VA: `0x18006aa70`
- Instructions: 2894
- Top mnemonics: `{'mov': 1399, 'xor': 272, 'movabs': 191, 'imul': 178, 'call': 173, 'lea': 166, 'sub': 137, 'cmp': 104}`
- Direct calls: 82
- Indirect calls: 91
- IAT refs: []
- String refs (5):
  - `0x180069986` -> `0x1800ff3ac`: `A:x86-32`
  - `0x1800699a5` -> `0x1800ff34d`: `A:x86-64`
  - `0x1800699ae` -> `0x1800ff340`: `A:ARM64`
  - `0x1800699b7` -> `0x1800fe8d1`: `A:Unknown`
  - `0x1800699e3` -> `0x1800ff58f`: `A:%u.%u %s (Build %u.%u)`
- Hot constants: `0xbc279df924c9627b, 0xb1c544be9116346d, 0x92b61012d02c43a5, 0x7876d2261b43fe23, 0x4ab5fbe7f2e63394`
- Callers: 1
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 9 VAs in cluster:

`0x180066ce2, 0x1800bdc44, 0x18006ac00, 0x18000c512, 0x180019dfc, 0x1800bd324, 0x180010e5e, 0x180025277, 0x18004bb40`

---

## Cluster #15: 8 functions (1.16%, cumul 32.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18004511c` (4783 B)

- End VA: `0x1800463cb`
- Instructions: 882
- Top mnemonics: `{'mov': 277, 'movabs': 131, 'xor': 81, 'imul': 75, 'lea': 74, 'shr': 49, 'and': 46, 'sub': 27}`
- Direct calls: 2
- Indirect calls: 14
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9cf877162fccdd28, 0x83a56e31248e2209, 0xf5cf09b7f840819, 0x67b3dc0102a72e61`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 8 VAs in cluster:

`0x18004511c, 0x18005fbe5, 0x18002c912, 0x1800aef0c, 0x18006052c, 0x1800475af, 0x180071aa3, 0x180060d76`

---

## Cluster #16: 7 functions (1.02%, cumul 33.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800501a0` (337 B)

- End VA: `0x1800502f1`
- Instructions: 75
- Top mnemonics: `{'mov': 20, 'movabs': 12, 'imul': 10, 'xor': 10, 'shr': 6, 'push': 3, 'sub': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0xd46c9987b53249fd`
- Callers: 0

### All 7 VAs in cluster:

`0x1800501a0, 0x180024c03, 0x18008e878, 0x18008f0ec, 0x18000bd92, 0x1800969b4, 0x180003968`

---

## Cluster #17: 7 functions (1.02%, cumul 34.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800b2592` (1809 B)

- End VA: `0x1800b2ca3`
- Instructions: 458
- Top mnemonics: `{'mov': 119, 'xor': 64, 'imul': 48, 'add': 42, 'cmp': 22, 'lea': 22, 'movabs': 20, 'movzx': 15}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe9eeb12bcff14cfc, 0x6a4527dfff97d411, 0xcfe508648103b627, 0xcfa8db760ef3ec37`
- Callers: 0

### All 7 VAs in cluster:

`0x1800b2592, 0x1800b2fea, 0x1800c4857, 0x180034c94, 0x180004df8, 0x1800b2dd9, 0x180022ba7`

---

## Cluster #18: 7 functions (1.02%, cumul 35.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18003d13f` (333 B)

- End VA: `0x18003d28c`
- Instructions: 72
- Top mnemonics: `{'mov': 15, 'movabs': 11, 'imul': 10, 'xor': 10, 'push': 4, 'pop': 4, 'shr': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe8b16e91692e4d94, 0xc22494fc3bd594b4, 0xff003b16b14654f, 0xcd874406e8cb3635`
- Callers: 0

### All 7 VAs in cluster:

`0x18003d13f, 0x18003c544, 0x1800bba9a, 0x1800778b5, 0x1800baeac, 0x1800bab58, 0x180007042`

---

## Cluster #19: 7 functions (1.02%, cumul 37.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800a179e` (2330 B)

- End VA: `0x1800a20b8`
- Instructions: 469
- Top mnemonics: `{'mov': 162, 'movabs': 66, 'imul': 47, 'xor': 42, 'call': 28, 'sub': 27, 'lea': 24, 'cmp': 17}`
- Direct calls: 6
- Indirect calls: 22
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8787e3965012c7a5, 0x3bc2992e5747268d, 0x5d41e08e5ab2e2df, 0xd284afd97ae81f0c`
- Callers: 0

### All 7 VAs in cluster:

`0x1800a179e, 0x180018c90, 0x1800428ac, 0x18001205c, 0x180096a7c, 0x1800c693c, 0x1800c66a0`

---

## Cluster #20: 7 functions (1.02%, cumul 38.03%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180043a29` (622 B)

- End VA: `0x180043c97`
- Instructions: 144
- Top mnemonics: `{'mov': 32, 'imul': 19, 'xor': 18, 'movabs': 15, 'push': 8, 'pop': 8, 'shr': 5, 'test': 5}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3781667276c2090d, 0xa283fd80a858f9c5, 0x60f685628c115f6e, 0x47c0c4ff201e200f`
- Callers: 0

### All 7 VAs in cluster:

`0x180043a29, 0x180043c97, 0x1800b555a, 0x180022a3d, 0x1800bbbbc, 0x1800bad66, 0x1800bac2a`

---

## Cluster #21: 7 functions (1.02%, cumul 39.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a7db2` (760 B)

- End VA: `0x1800a80aa`
- Instructions: 186
- Top mnemonics: `{'mov': 52, 'xor': 22, 'imul': 15, 'movabs': 13, 'cmp': 12, 'add': 12, 'push': 8, 'sub': 8}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8121172b896151d3, 0xc49cb890de74f9c9, 0x51b2d62dfad08e8a, 0xdce8874803844dab`
- Callers: 4

### All 7 VAs in cluster:

`0x1800a7db2, 0x1800a7ac2, 0x1800a8bb0, 0x1800a862c, 0x1800a80aa, 0x1800a77f0, 0x1800a8908`

---

## Cluster #22: 6 functions (0.87%, cumul 39.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800609cb` (939 B)

- End VA: `0x180060d76`
- Instructions: 206
- Top mnemonics: `{'mov': 58, 'movabs': 25, 'xor': 22, 'imul': 21, 'push': 8, 'sub': 8, 'shr': 8, 'call': 8}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8700634ce677a9c6, 0x773e2db798885ba1, 0xab82fe37a43f6cb2, 0x265e680271801c48`
- Callers: 0

### All 6 VAs in cluster:

`0x1800609cb, 0x180074897, 0x1800bb696, 0x180071d6a, 0x1800c2baa, 0x1800c04f0`

---

## Cluster #23: 6 functions (0.87%, cumul 40.78%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800a6c99` (18 B)

- End VA: `0x1800a6cab`
- Instructions: 9
- Top mnemonics: `{'mov': 3, 'push': 2, 'pop': 2, 'rep movsd': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 6 VAs in cluster:

`0x1800a6c99, 0x1800a6f28, 0x1800a7263, 0x1800c87a0, 0x1800c8b50, 0x1800e8c50`

---

## Cluster #24: 6 functions (0.87%, cumul 41.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800b7799` (1948 B)

- End VA: `0x1800b7f35`
- Instructions: 401
- Top mnemonics: `{'mov': 153, 'imul': 34, 'xor': 34, 'movabs': 31, 'lea': 18, 'test': 17, 'sub': 16, 'call': 15}`
- Direct calls: 0
- Indirect calls: 15
- IAT refs: []
- Hot constants: `0xcd7ba30641a8e488, 0xa12eedd1f96b8b3f, 0x94d049bb133111eb, 0x644fb3994c592680, 0x9277960156b7d801`
- Callers: 0

### All 6 VAs in cluster:

`0x1800b7799, 0x1800c43cd, 0x1800b220f, 0x1800ba85a, 0x1800aa831, 0x1800ac472`

---

## Cluster #25: 5 functions (0.73%, cumul 42.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18008ed5a` (913 B)

- End VA: `0x18008f0eb`
- Instructions: 184
- Top mnemonics: `{'mov': 36, 'movabs': 33, 'imul': 23, 'xor': 22, 'sub': 17, 'call': 15, 'lea': 13, 'push': 6}`
- Direct calls: 0
- Indirect calls: 15
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3a2b63149bfa9bc2, 0xd0153f7db7be5c97, 0xb83fd92a3bfff53d, 0xfa99242789444898`
- Callers: 0

### All 5 VAs in cluster:

`0x18008ed5a, 0x18000544e, 0x180071636, 0x18002e386, 0x1800b11ec`

---

## Cluster #26: 5 functions (0.73%, cumul 43.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180072f62` (565 B)

- End VA: `0x180073197`
- Instructions: 141
- Top mnemonics: `{'mov': 33, 'movabs': 18, 'xor': 16, 'imul': 12, 'push': 7, 'shr': 7, 'cmp': 7, 'pop': 7}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd13690b56ac425f6, 0x7e4ef7df9379e998, 0xd2417f960d13b93d, 0x1133868b7d370cb6`
- Callers: 0

### All 5 VAs in cluster:

`0x180072f62, 0x1800a6388, 0x1800c27b1, 0x180070ce3, 0x18000bba9`

---

## Cluster #27: 5 functions (0.73%, cumul 43.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800b1778` (331 B)

- End VA: `0x1800b18c3`
- Instructions: 83
- Top mnemonics: `{'mov': 30, 'push': 7, 'pop': 7, 'movabs': 6, 'imul': 6, 'shr': 5, 'xor': 4, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4a8846d8779a6123, 0xb98060907137cd31, 0xbcaef81ef90bd94e, 0x21b43ed74834ed1d`
- Callers: 0

### All 5 VAs in cluster:

`0x1800b1778, 0x18000be5a, 0x18003c418, 0x1800b1660, 0x180021f2a`

---

## Cluster #28: 5 functions (0.73%, cumul 44.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18004f8e6` (314 B)

- End VA: `0x18004fa20`
- Instructions: 81
- Top mnemonics: `{'mov': 23, 'xor': 8, 'push': 7, 'pop': 7, 'movabs': 6, 'imul': 6, 'shr': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x93e1b6ad5a68bcf7, 0x6a1a2240b2862c5c, 0xe058f0c1bedf4599, 0xc680003d15610732`
- Callers: 0

### All 5 VAs in cluster:

`0x18004f8e6, 0x18001002a, 0x1800aadc3, 0x1800aacd1, 0x1800c1b88`

---

## Cluster #29: 5 functions (0.73%, cumul 45.28%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18002084c` (1003 B)

- End VA: `0x180020c37`
- Instructions: 216
- Top mnemonics: `{'mov': 62, 'movabs': 27, 'imul': 26, 'xor': 26, 'pop': 16, 'push': 8, 'jne': 7, 'sub': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- Hot constants: `0xee9dd9927c2ef59e, 0x7fc683380052fe4f, 0x701b2750cb57a42b, 0x4107877db35d682f, 0x94d049bb133111eb`
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 5 VAs in cluster:

`0x18002084c, 0x18001e6f6, 0x180040f50, 0x1800412ff, 0x1800ad1e6`

---

## Cluster #30: 5 functions (0.73%, cumul 46.01%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180042f6e` (1499 B)

- End VA: `0x180043549`
- Instructions: 313
- Top mnemonics: `{'mov': 94, 'xor': 44, 'imul': 43, 'movabs': 37, 'call': 10, 'sub': 9, 'push': 8, 'shr': 8}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x97f648849b9add8c, 0x2f0ddf5bdf77460d, 0x2178c4dd6b7276f2, 0x80ca739a56163a46`
- Callers: 0

### All 5 VAs in cluster:

`0x180042f6e, 0x1800baf98, 0x1800200b8, 0x18002bfce, 0x18008ec70`

---

## Cluster #31: 5 functions (0.73%, cumul 46.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800b14e0` (383 B)

- End VA: `0x1800b165f`
- Instructions: 97
- Top mnemonics: `{'mov': 33, 'push': 7, 'imul': 7, 'pop': 7, 'movabs': 6, 'shr': 6, 'xor': 6, 'test': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x16e6c9388ec9bde2, 0x140aa1d145e0ab37, 0x3dbfebdfb329e321, 0xd35673c4e802c408`
- Callers: 0

### All 5 VAs in cluster:

`0x1800b14e0, 0x1800b1366, 0x18003c03a, 0x180021e45, 0x18008e808`

---

## Cluster #32: 5 functions (0.73%, cumul 47.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800ade19` (1840 B)

- End VA: `0x1800ae549`
- Instructions: 412
- Top mnemonics: `{'mov': 106, 'xor': 45, 'imul': 43, 'movabs': 39, 'cmp': 25, 'jne': 24, 'lea': 18, 'sub': 15}`
- Direct calls: 2
- Indirect calls: 9
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x819be11613ca4c20, 0xe439f3fa73d4381f, 0xf88f039774bfa536, 0x1aff979522ce09c5`
- Callers: 0

### All 5 VAs in cluster:

`0x1800ade19, 0x18002c312, 0x1800b7f35, 0x1800aa31d, 0x1800a59f7`

---

## Cluster #33: 5 functions (0.73%, cumul 48.19%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800c260e` (419 B)

- End VA: `0x1800c27b1`
- Instructions: 100
- Top mnemonics: `{'mov': 21, 'xor': 15, 'imul': 13, 'movabs': 12, 'cmp': 4, 'push': 3, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x15e069e9a984da39, 0xdb4be784e381ceb6, 0x70fd837e05daf107, 0xe527ddc2a166d197`
- Callers: 0

### All 5 VAs in cluster:

`0x1800c260e, 0x1800c2a65, 0x1800b20fe, 0x18003e220, 0x1800a74ca`

---

## Cluster #34: 5 functions (0.73%, cumul 48.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800ce480` (2567 B)

- End VA: `0x1800cee87`
- Instructions: 605
- Top mnemonics: `{'mov': 138, 'add': 78, 'cmp': 40, 'lea': 31, 'sub': 28, 'movd': 28, 'movq': 24, 'and': 16}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x1800ce480, 0x1800d1040, 0x1800cde00, 0x1800cd800, 0x1800e4820`

---

## Cluster #35: 4 functions (0.58%, cumul 49.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18000b510` (327 B)

- End VA: `0x18000b657`
- Instructions: 85
- Top mnemonics: `{'mov': 16, 'pop': 12, 'movabs': 11, 'imul': 8, 'xor': 8, 'push': 6, 'sub': 4, 'add': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x896fc53bc29a413c, 0xe268a4e7a96fd041, 0x4373108b7262c89b, 0x16f8c4a6dead4a4f`
- Callers: 2

### All 4 VAs in cluster:

`0x18000b510, 0x180018b48, 0x180007258, 0x18003e8fe`

---

## Cluster #36: 4 functions (0.58%, cumul 50.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x18007e860` (63331 B)

- End VA: `0x18008dfc3`
- Instructions: 3186
- Top mnemonics: `{'mov': 1209, 'movabs': 451, 'xor': 341, 'imul': 305, 'lea': 205, 'call': 199, 'sub': 150, 'cmp': 79}`
- Direct calls: 77
- Indirect calls: 122
- IAT refs: ['KERNEL32.dll!GetSystemTimeAsFileTime']
- String refs (26):
  - `0x18007ee81` -> `0x180100258`: `W:Software\Wow6432Node\EasyAntiCheat_EOS`
  - `0x18007ef0c` -> `0x1800ffe66`: `W:ErrRpt_ServiceState`
  - `0x18007efe6` -> `0x1800ffec0`: `W:ErrRpt_LastInitTime`
  - `0x18007f05b` -> `0x180100484`: `W:ErrRpt_LastInitInfo1`
  - `0x18007f086` -> `0x18010041a`: `W:ErrRpt_LastInitInfo2`
  - `0x18007f0cc` -> `0x1801000fe`: `W:ErrRpt_LastInitProductId`
  - `0x18007f0f2` -> `0x18010006a`: `W:ErrRpt_LastInitSandboxId`
  - `0x18007f118` -> `0x18010009c`: `W:ErrRpt_LastInitDeploymentId`
- Hot constants: `0x94d049bb133111eb, 0x45ccda8176b1a8e5, 0x2b20c67fe16d7d1e, 0xa1457f53fbaa7263, 0xf537d1d848d34e6e`
- Callers: 1
- **Inferred role**: uses 1 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 4 VAs in cluster:

`0x18007e860, 0x180034dc0, 0x1800126e6, 0x1800258d4`

---

## Cluster #37: 4 functions (0.58%, cumul 50.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18002046b` (993 B)

- End VA: `0x18002084c`
- Instructions: 216
- Top mnemonics: `{'mov': 60, 'xor': 29, 'movabs': 27, 'imul': 27, 'pop': 16, 'push': 8, 'jne': 7, 'lea': 6}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- Hot constants: `0xc2b5dce08f9eeb2b, 0xa28ee0b77faa4ec3, 0x6a6e3a1476691517, 0x35330f2c5057f41e, 0x94d049bb133111eb`
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 4 VAs in cluster:

`0x18002046b, 0x18001f5fc, 0x18001e005, 0x18001eea3`

---

## Cluster #38: 4 functions (0.58%, cumul 51.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18003f3b0` (785 B)

- End VA: `0x18003f6c1`
- Instructions: 176
- Top mnemonics: `{'mov': 54, 'xor': 24, 'imul': 20, 'movabs': 18, 'push': 8, 'pop': 8, 'sub': 6, 'call': 6}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x13d177f063cc03ff, 0x123ed7d44a1b4795, 0x94d049bb133111eb, 0x5905ac8daa75bf5f, 0xf00552cbba36455d`
- Callers: 0

### All 4 VAs in cluster:

`0x18003f3b0, 0x18003edaa, 0x18003f0b8, 0x18003eabc`

---

## Cluster #39: 4 functions (0.58%, cumul 51.81%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18006cb6c` (140 B)

- End VA: `0x18006cbf8`
- Instructions: 36
- Top mnemonics: `{'mov': 9, 'imul': 5, 'xor': 5, 'movabs': 4, 'shr': 4, 'sub': 2, 'push': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9d6fe0f6c9302d9c, 0xa32f7c5c0c3dfd7c, 0x846bb8d0d2afd54b`
- Callers: 0

### All 4 VAs in cluster:

`0x18006cb6c, 0x1800c0354, 0x1800c070c, 0x1800c0eb0`

---

## Cluster #40: 4 functions (0.58%, cumul 52.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800a22aa` (6175 B)

- End VA: `0x1800a3ac9`
- Instructions: 1913
- Top mnemonics: `{'mov': 713, 'xor': 328, 'add': 322, 'rol': 224, 'and': 65, 'or': 40, 'movaps': 31, 'sha1rnds4': 20}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x7683de2d6fd7f5a2, 0x94d049bb133111eb, 0xe52284d806ca23c3, 0xa1b508f7718c21e0, 0xa1b508f7718c21e0`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 4 VAs in cluster:

`0x1800a22aa, 0x18006ea61, 0x1800c2dbe, 0x1800bbd14`

---

## Cluster #41: 4 functions (0.58%, cumul 52.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c2258` (642 B)

- End VA: `0x1800c24da`
- Instructions: 152
- Top mnemonics: `{'mov': 22, 'movabs': 19, 'xor': 18, 'imul': 15, 'movzx': 13, 'cmp': 12, 'shl': 7, 'or': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x9bcd74e3778b8fc9, 0x94d049bb133111eb, 0x887609d863411a8, 0xe8367e5f8571d487, 0x10c4b5bb6e049ef0`
- Callers: 0

### All 4 VAs in cluster:

`0x1800c2258, 0x1800746cb, 0x1800b3992, 0x180071043`

---

## Cluster #42: 4 functions (0.58%, cumul 53.56%)

- **Size bucket**: ?
- **Prologue**: `sub -> movss -> xorps -> movaps`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e02d0` (359 B)

- End VA: `0x1800e0437`
- Instructions: 69
- Top mnemonics: `{'movaps': 21, 'addss': 19, 'mulss': 17, 'xorps': 4, 'cvtsi2ss': 4, 'sub': 1, 'movss': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 4 VAs in cluster:

`0x1800e02d0, 0x1800e0440, 0x1800e05b0, 0x1800e0720`

---

## Cluster #43: 3 functions (0.44%, cumul 53.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180006258` (234 B)

- End VA: `0x180006342`
- Instructions: 60
- Top mnemonics: `{'mov': 12, 'movabs': 9, 'xor': 8, 'imul': 7, 'shr': 4, 'push': 3, 'pop': 3, 'mul': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc2411f893d3d452a, 0xae08eb9a3b59cc8f, 0xb9e1a33a3cd02803, 0xe59f43c20aeab742`
- Callers: 0

### All 3 VAs in cluster:

`0x180006258, 0x18000618c, 0x18005c622`

---

## Cluster #44: 3 functions (0.44%, cumul 54.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800065fb` (2231 B)

- End VA: `0x180006eb2`
- Instructions: 463
- Top mnemonics: `{'mov': 151, 'movabs': 66, 'imul': 55, 'xor': 51, 'call': 23, 'sub': 20, 'neg': 13, 'shr': 9}`
- Direct calls: 2
- Indirect calls: 21
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5a9f3c1579e36784, 0x11980c4325d89c5e, 0xc829f2d9c0c88f5f, 0xfe73dfbf81c65590`
- Callers: 0

### All 3 VAs in cluster:

`0x1800065fb, 0x1800ace9f, 0x18002e0d4`

---

## Cluster #45: 3 functions (0.44%, cumul 54.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18000710e` (329 B)

- End VA: `0x180007257`
- Instructions: 86
- Top mnemonics: `{'mov': 23, 'movabs': 9, 'push': 8, 'pop': 8, 'imul': 7, 'xor': 6, 'add': 5, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xb14efe7a7c05ab36, 0xf5d5878b5f688ba3, 0x6f1eb4b0112fe08e, 0x2cdd13bf22a64a63`
- Callers: 0

### All 3 VAs in cluster:

`0x18000710e, 0x18003e7b4, 0x1800aabe1`

---

## Cluster #46: 3 functions (0.44%, cumul 55.30%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180070701` (258 B)

- End VA: `0x180070803`
- Instructions: 63
- Top mnemonics: `{'mov': 13, 'movabs': 8, 'xor': 8, 'imul': 7, 'add': 5, 'pop': 4, 'shr': 3, 'test': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5150ac2f6699b3e4, 0xbfbab4e49609922b, 0x55eb849db24c93df, 0x695113cd308600e5`
- Callers: 0

### All 3 VAs in cluster:

`0x180070701, 0x1800a5fe6, 0x18000bc6a`

---

## Cluster #47: 3 functions (0.44%, cumul 55.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800aaac5` (284 B)

- End VA: `0x1800aabe1`
- Instructions: 83
- Top mnemonics: `{'mov': 15, 'pop': 14, 'push': 7, 'imul': 7, 'xor': 7, 'movabs': 4, 'cmp': 4, 'jne': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x24de4dc2de89de69, 0xa743b8165fcd178f, 0xeaf865737e66c613`
- Callers: 0

### All 3 VAs in cluster:

`0x1800aaac5, 0x18000fd75, 0x18000bd00`

---

## Cluster #48: 3 functions (0.44%, cumul 56.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a65b3` (118 B)

- End VA: `0x1800a6629`
- Instructions: 28
- Top mnemonics: `{'mov': 9, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 1, 'sub': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe98fee4da492cefa, 0x29c7a255c7e2174e, 0x51257c36b777b2bb`
- Callers: 0

### All 3 VAs in cluster:

`0x1800a65b3, 0x18000bf96, 0x18000c00c`

---

## Cluster #49: 3 functions (0.44%, cumul 56.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a6b25` (129 B)

- End VA: `0x1800a6ba6`
- Instructions: 29
- Top mnemonics: `{'mov': 7, 'movabs': 5, 'imul': 4, 'shr': 4, 'xor': 4, 'push': 1, 'and': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3bec2a7696ebe603, 0x737209da4518de37, 0xffffffffffffff, 0x191ed2e71fe4bf4b`
- Callers: 0

### All 3 VAs in cluster:

`0x1800a6b25, 0x180024af2, 0x1800a7457`

---

## Cluster #50: 3 functions (0.44%, cumul 57.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18006aa70` (400 B)

- End VA: `0x18006ac00`
- Instructions: 102
- Top mnemonics: `{'mov': 17, 'pop': 16, 'movabs': 14, 'imul': 10, 'xor': 10, 'push': 8, 'sub': 5, 'add': 4}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x76f355fc376cc4cc, 0x32dea426ca52a100, 0xf1dceb3a2e096308, 0x7b796e2858dcea6b`
- Callers: 0

### All 3 VAs in cluster:

`0x18006aa70, 0x1800ab57e, 0x18002e4e2`

---

## Cluster #51: 3 functions (0.44%, cumul 57.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800b5715` (291 B)

- End VA: `0x1800b5838`
- Instructions: 75
- Top mnemonics: `{'mov': 19, 'xor': 9, 'imul': 8, 'movabs': 6, 'cmp': 4, 'sub': 3, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcada539d58a79be7, 0x6da32b83dd8719fa, 0x2108a5fb1b26331a, 0x8de1ecbd7fc634fa`
- Callers: 0

### All 3 VAs in cluster:

`0x1800b5715, 0x180053865, 0x1800a70e1`

---

## Cluster #52: 3 functions (0.44%, cumul 57.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800c55fe` (4258 B)

- End VA: `0x1800c66a0`
- Instructions: 864
- Top mnemonics: `{'mov': 294, 'movabs': 130, 'imul': 90, 'xor': 86, 'call': 51, 'sub': 38, 'cmp': 35, 'lea': 31}`
- Direct calls: 19
- Indirect calls: 32
- IAT refs: []
- String refs (1):
  - `0x1800c5c40` -> `0x1800ff6ae`: `A:POST `
- Hot constants: `0x94d049bb133111eb, 0x3afffb12b548b078, 0x58261e09237478d0, 0x4e3835b02308d42b, 0x5638262d09f55b3`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 3 VAs in cluster:

`0x1800c55fe, 0x1800c4b00, 0x18005394a`

---

## Cluster #53: 3 functions (0.44%, cumul 58.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180056674` (459 B)

- End VA: `0x18005683f`
- Instructions: 122
- Top mnemonics: `{'mov': 25, 'pop': 14, 'xor': 12, 'movabs': 11, 'imul': 11, 'add': 9, 'push': 7, 'sub': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf0f5ff00f0edba06, 0x2f526b5b1edf8360, 0x8d1dec88c129b7a4, 0x61e6938540f2af0`
- Callers: 0

### All 3 VAs in cluster:

`0x180056674, 0x1800701ad, 0x1800c3ca8`

---

## Cluster #54: 3 functions (0.44%, cumul 58.78%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18005683f` (764 B)

- End VA: `0x180056b3b`
- Instructions: 234
- Top mnemonics: `{'mov': 131, 'shr': 35, 'xor': 13, 'imul': 11, 'push': 8, 'pop': 8, 'movabs': 6, 'sub': 5}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf22d30d234b83d63, 0x76a7f460329718c8, 0x95fe4ef7fa9bc775, 0x2dc8beded697edf7`
- Callers: 0

### All 3 VAs in cluster:

`0x18005683f, 0x180070374, 0x1800c3e64`

---

## Cluster #55: 3 functions (0.44%, cumul 59.22%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800a5e9f` (50 B)

- End VA: `0x1800a5ed1`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'add': 2, 'sub': 1, 'call': 1, 'test': 1, 'je': 1, 'xor': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1800a5e9f, 0x1800a6998, 0x1800a758a`

---

## Cluster #56: 3 functions (0.44%, cumul 59.65%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `movups, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800a6ba6` (59 B)

- End VA: `0x1800a6be1`
- Instructions: 15
- Top mnemonics: `{'movups': 5, 'mov': 3, 'sub': 1, 'call': 1, 'test': 1, 'je': 1, 'xorps': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x1800a6ba6, 0x1800a7173, 0x1800a6e39`

---

## Cluster #57: 2 functions (0.29%, cumul 59.94%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800012e0` (570 B)

- End VA: `0x18000151a`
- Instructions: 164
- Top mnemonics: `{'mov': 39, 'movzx': 39, 'add': 19, 'shl': 15, 'or': 15, 'push': 8, 'pop': 8, 'and': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x1800012e0, 0x180001520`

---

## Cluster #58: 2 functions (0.29%, cumul 60.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800019c0` (732 B)

- End VA: `0x180001c9c`
- Instructions: 216
- Top mnemonics: `{'mov': 55, 'sub': 24, 'shr': 21, 'movzx': 18, 'and': 18, 'nop': 15, 'shrx': 15, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1800019c0, 0x180001720`

---

## Cluster #59: 2 functions (0.29%, cumul 60.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180002500` (1401 B)

- End VA: `0x180002a79`
- Instructions: 396
- Top mnemonics: `{'mov': 75, 'movzx': 42, 'shr': 42, 'shrx': 30, 'andn': 30, 'nop': 29, 'add': 20, 'cmp': 12}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 2 VAs in cluster:

`0x180002500, 0x180001fa0`

---

## Cluster #60: 2 functions (0.29%, cumul 60.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800034c0` (628 B)

- End VA: `0x180003734`
- Instructions: 175
- Top mnemonics: `{'mov': 54, 'shr': 22, 'add': 20, 'shrx': 14, 'bzhi': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 2 VAs in cluster:

`0x1800034c0, 0x180003000`

---

## Cluster #61: 2 functions (0.29%, cumul 61.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180004ef8` (1300 B)

- End VA: `0x18000540c`
- Instructions: 331
- Top mnemonics: `{'mov': 140, 'cmp': 33, 'movabs': 22, 'xor': 22, 'jne': 22, 'imul': 15, 'je': 13, 'call': 11}`
- Direct calls: 0
- Indirect calls: 11
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xebeb2c10ec8ccbee, 0x3ed8b74f420acf64, 0xe69cc8ef7b050ee4, 0xcffa6ccf5673efc5`
- Callers: 0

### All 2 VAs in cluster:

`0x180004ef8, 0x18001079c`

---

## Cluster #62: 2 functions (0.29%, cumul 61.39%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18000b15a` (198 B)

- End VA: `0x18000b220`
- Instructions: 50
- Top mnemonics: `{'mov': 13, 'movabs': 6, 'xor': 6, 'imul': 5, 'shr': 3, 'cmp': 3, 'sub': 2, 'jbe': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xee1596997cd1a7a, 0x27321740607394e1, 0xd5027e0ab014a626, 0x16feea3e314b9ef9`
- Callers: 0

### All 2 VAs in cluster:

`0x18000b15a, 0x1800465f5`

---

## Cluster #63: 2 functions (0.29%, cumul 61.68%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000fe48` (287 B)

- End VA: `0x18000ff67`
- Instructions: 80
- Top mnemonics: `{'mov': 14, 'push': 7, 'movabs': 7, 'xor': 7, 'pop': 7, 'imul': 5, 'cmp': 5, 'shr': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa952268c2694dcdd, 0x1c9375fdf6a0822f, 0x85629de0001833d, 0x43885fe889681df`
- Callers: 0

### All 2 VAs in cluster:

`0x18000fe48, 0x18004bfbe`

---

## Cluster #64: 2 functions (0.29%, cumul 61.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18001889f` (681 B)

- End VA: `0x180018b48`
- Instructions: 169
- Top mnemonics: `{'mov': 35, 'movabs': 14, 'xor': 14, 'imul': 11, 'push': 8, 'add': 8, 'jmp': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc168596e5d08a297, 0x7f799d6441ac8330, 0xe739983a54ff895d, 0xf7099c6f610d00c4`
- Callers: 0

### All 2 VAs in cluster:

`0x18001889f, 0x1800b18c4`

---

## Cluster #65: 2 functions (0.29%, cumul 62.26%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18003b706` (341 B)

- End VA: `0x18003b85b`
- Instructions: 89
- Top mnemonics: `{'mov': 29, 'movabs': 9, 'push': 8, 'xor': 8, 'pop': 8, 'imul': 6, 'shr': 5, 'call': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x56317464c62d980c, 0x651bc80410e85160, 0x28eddf4d4de02aa6, 0x54d9e495412e2eaf`
- Callers: 1

### All 2 VAs in cluster:

`0x18003b706, 0x18001ac3e`

---

## Cluster #66: 2 functions (0.29%, cumul 62.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18002ae06` (237 B)

- End VA: `0x18002aef3`
- Instructions: 58
- Top mnemonics: `{'mov': 12, 'movabs': 8, 'imul': 7, 'xor': 7, 'pop': 6, 'shr': 4, 'push': 3, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1ab0d099fcd230b5, 0x1ae35fa7597c64a3, 0x7ffffffffffff, 0x53fede0fb3c54741`
- Callers: 0

### All 2 VAs in cluster:

`0x18002ae06, 0x1800bd23e`

---

## Cluster #67: 2 functions (0.29%, cumul 62.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800a6629` (879 B)

- End VA: `0x1800a6998`
- Instructions: 207
- Top mnemonics: `{'mov': 89, 'imul': 19, 'xor': 18, 'movabs': 13, 'sub': 10, 'add': 9, 'push': 8, 'pop': 8}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6ebc0b2e88cc088d, 0xf1d0b4bfb07a1348, 0x1945d8cc92f1766e, 0x5bcdd3a88238bd42`
- Callers: 0

### All 2 VAs in cluster:

`0x1800a6629, 0x18002aef3`

---

## Cluster #68: 2 functions (0.29%, cumul 63.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18005d293` (640 B)

- End VA: `0x18005d513`
- Instructions: 160
- Top mnemonics: `{'mov': 32, 'pop': 24, 'movabs': 19, 'xor': 17, 'imul': 16, 'push': 8, 'add': 7, 'sub': 6}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe9e42efe66237e18, 0x70ac66ca3dbd932c, 0x37c5e6897bc09f07, 0x7e7c0f04f9cb1470`
- Callers: 0

### All 2 VAs in cluster:

`0x18005d293, 0x18002df18`

---

## Cluster #69: 2 functions (0.29%, cumul 63.43%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800c41d9` (500 B)

- End VA: `0x1800c43cd`
- Instructions: 131
- Top mnemonics: `{'mov': 40, 'movabs': 12, 'push': 8, 'imul': 8, 'xor': 8, 'test': 8, 'jne': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4aa52087d4ec37a3, 0x9cc2e8d07fbebf5b, 0x6d81173976d6b271, 0x34a3a09dbb25ed53`
- Callers: 0

### All 2 VAs in cluster:

`0x1800c41d9, 0x18003e69c`

---

## Cluster #70: 2 functions (0.29%, cumul 63.72%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, shr`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800bcad3` (1484 B)

- End VA: `0x1800bd09f`
- Instructions: 412
- Top mnemonics: `{'mov': 250, 'shr': 73, 'movabs': 24, 'imul': 16, 'xor': 16, 'push': 8, 'pop': 8, 'sub': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xef10954c358f74ab, 0xa4135f585c1b5266, 0x19fb8c6aa621fcd8, 0xaab2d5224951f58f`
- Callers: 0

### All 2 VAs in cluster:

`0x1800bcad3, 0x1800463cb`

---

## Cluster #71: 2 functions (0.29%, cumul 64.01%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180049fa2` (309 B)

- End VA: `0x18004a0d7`
- Instructions: 67
- Top mnemonics: `{'movabs': 12, 'mov': 11, 'imul': 8, 'xor': 8, 'shr': 5, 'sub': 4, 'add': 4, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- String refs (1):
  - `0x18004a07c` -> `0x1800ffc26`: `W:.dll`
- Hot constants: `0x94d049bb133111eb, 0x753f2592457ba167, 0x98c5df525807008c, 0xd301a51230dbc11c, 0xbb8ba19cc8fd75df`
- Callers: 0

### All 2 VAs in cluster:

`0x180049fa2, 0x1800a7309`

---

## Cluster #72: 2 functions (0.29%, cumul 64.30%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18006cbf8` (7785 B)

- End VA: `0x18006ea61`
- Instructions: 1615
- Top mnemonics: `{'mov': 503, 'xor': 322, 'imul': 223, 'movabs': 201, 'cmp': 49, 'lea': 46, 'add': 43, 'call': 42}`
- Direct calls: 38
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2290bccce5897058, 0xb97f3678252d8ba1, 0xff57dc346d580abc, 0x9bef89ef4b51c61e`
- Callers: 1
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x18006cbf8, 0x1800b934e`

---

## Cluster #73: 2 functions (0.29%, cumul 64.59%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800bc8c1` (530 B)

- End VA: `0x1800bcad3`
- Instructions: 136
- Top mnemonics: `{'mov': 27, 'pop': 16, 'movabs': 15, 'xor': 13, 'imul': 12, 'add': 9, 'push': 8, 'sub': 6}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x55a30b375ded73e7, 0xead23ba245f4abd5, 0xb204f713f98e1be6, 0xe80ffe1d11d950b7`
- Callers: 0

### All 2 VAs in cluster:

`0x1800bc8c1, 0x180070987`

---

## Cluster #74: 2 functions (0.29%, cumul 64.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800afc01` (4053 B)

- End VA: `0x1800b0bd6`
- Instructions: 885
- Top mnemonics: `{'mov': 293, 'xor': 89, 'lea': 76, 'movabs': 75, 'imul': 63, 'call': 61, 'test': 51, 'sub': 37}`
- Direct calls: 25
- Indirect calls: 36
- IAT refs: []
- Hot constants: `0xc81cb46d07939f68, 0xffffffffffffff, 0x94d049bb133111eb, 0xb0aba424f98bff31, 0x882f99c73517657b`
- Callers: 0
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x1800afc01, 0x180076893`

---

## Cluster #75: 2 functions (0.29%, cumul 65.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800acb56` (322 B)

- End VA: `0x1800acc98`
- Instructions: 81
- Top mnemonics: `{'mov': 21, 'sub': 8, 'movabs': 8, 'imul': 7, 'push': 6, 'call': 6, 'pop': 6, 'xor': 5}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8cdacfd308cff509, 0x4f67700750f10d6c, 0xd30af4c1ee08f23e, 0xbd2ae01c72fa9872`
- Callers: 0

### All 2 VAs in cluster:

`0x1800acb56, 0x1800adcbc`

---

## Cluster #76: 2 functions (0.29%, cumul 65.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800ae549` (2499 B)

- End VA: `0x1800aef0c`
- Instructions: 545
- Top mnemonics: `{'mov': 168, 'xor': 66, 'imul': 55, 'movabs': 53, 'call': 29, 'sub': 22, 'je': 21, 'test': 21}`
- Direct calls: 7
- Indirect calls: 22
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x89a605cb3899b1db, 0x347191744ab72749, 0x4c417daac34deebe, 0x4c417daac34deebe`
- Callers: 0

### All 2 VAs in cluster:

`0x1800ae549, 0x1800b655f`

---

## Cluster #77: 2 functions (0.29%, cumul 65.75%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800c065c` (75 B)

- End VA: `0x1800c06a7`
- Instructions: 22
- Top mnemonics: `{'mov': 8, 'xor': 4, 'call': 2, 'push': 1, 'sub': 1, 'movabs': 1, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xd86fbb4ac10c3082`
- Callers: 0

### All 2 VAs in cluster:

`0x1800c065c, 0x1800c161c`

---

## Cluster #78: 2 functions (0.29%, cumul 66.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800c28f8` (365 B)

- End VA: `0x1800c2a65`
- Instructions: 98
- Top mnemonics: `{'mov': 26, 'xor': 13, 'imul': 12, 'movabs': 8, 'push': 5, 'pop': 5, 'cmp': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc2b8fad4be9c7075, 0x4d73f4e99b7c2e82, 0xb51917a3f4509208, 0xd181c7ab3e70739a`
- Callers: 0

### All 2 VAs in cluster:

`0x1800c28f8, 0x1800c24da`

---

## Cluster #79: 2 functions (0.29%, cumul 66.33%)

- **Size bucket**: ?
- **Prologue**: `movups -> sub -> add -> movups`
- **Top mnemonics**: `movaps, movups, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c86b0` (221 B)

- End VA: `0x1800c878d`
- Instructions: 57
- Top mnemonics: `{'movups': 17, 'movaps': 11, 'sub': 6, 'je': 4, 'mov': 4, 'and': 3, 'shr': 2, 'nop': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x1800c86b0, 0x1800c87c0`

---

## Cluster #80: 2 functions (0.29%, cumul 66.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `vmovdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c8b70` (1041 B)

- End VA: `0x1800c8f81`
- Instructions: 217
- Top mnemonics: `{'mov': 55, 'vmovdqu': 43, 'ret': 19, 'movzx': 16, 'vmovntdq': 15, 'cmp': 11, 'add': 8, 'vmovdqa': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x1800c8b70, 0x1800c9250`

---

## Cluster #81: 2 functions (0.29%, cumul 66.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c8fa0` (663 B)

- End VA: `0x1800c9237`
- Instructions: 164
- Top mnemonics: `{'mov': 53, 'movdqu': 30, 'ret': 18, 'movzx': 16, 'cmp': 8, 'movdqa': 8, 'nop': 6, 'add': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x1800c8fa0, 0x1800c9680`

---

## Cluster #82: 2 functions (0.29%, cumul 67.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cb500` (1665 B)

- End VA: `0x1800cbb81`
- Instructions: 410
- Top mnemonics: `{'mov': 160, 'cmp': 48, 'lea': 38, 'add': 32, 'sub': 18, 'nop': 9, 'jb': 9, 'jl': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1800cb500, 0x1800d0320`

---

## Cluster #83: 2 functions (0.29%, cumul 67.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cbba0` (1880 B)

- End VA: `0x1800cc2f8`
- Instructions: 450
- Top mnemonics: `{'mov': 139, 'cmp': 50, 'lea': 40, 'add': 34, 'movq': 33, 'sub': 21, 'paddb': 11, 'jne': 10}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1800cbba0, 0x1800d0940`

---

## Cluster #84: 2 functions (0.29%, cumul 67.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cc320` (1490 B)

- End VA: `0x1800cc8f2`
- Instructions: 351
- Top mnemonics: `{'mov': 150, 'cmp': 29, 'jmp': 19, 'call': 16, 'lea': 15, 'sub': 11, 'add': 11, 'test': 10}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1800cc320, 0x1800d39e0`

---

## Cluster #85: 2 functions (0.29%, cumul 68.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e2300` (4567 B)

- End VA: `0x1800e34d7`
- Instructions: 1101
- Top mnemonics: `{'mov': 371, 'cmp': 105, 'lea': 77, 'sub': 64, 'add': 49, 'and': 36, 'movzx': 34, 'jne': 34}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- String refs (1):
  - `0x1800e23d3` -> `0x180100680`: `A: identity`
- Callers: 3
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1800e2300, 0x1800cca80`

---

## Cluster #86: 2 functions (0.29%, cumul 68.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d2c20` (3490 B)

- End VA: `0x1800d39c2`
- Instructions: 786
- Top mnemonics: `{'mov': 400, 'add': 51, 'lea': 46, 'and': 46, 'sub': 38, 'cmp': 30, 'movzx': 26, 'inc': 22}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x1800d2c20, 0x1800d1820`

---

## Cluster #87: 2 functions (0.29%, cumul 68.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d3fc0` (2610 B)

- End VA: `0x1800d49f2`
- Instructions: 619
- Top mnemonics: `{'mov': 240, 'cmp': 54, 'lea': 39, 'add': 29, 'sub': 28, 'jne': 20, 'movzx': 18, 'jmp': 17}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x5555555555555556, 0x6666666666666667`
- Callers: 1

### All 2 VAs in cluster:

`0x1800d3fc0, 0x1800e1740`

---

## Cluster #88: 2 functions (0.29%, cumul 68.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d5580` (5337 B)

- End VA: `0x1800d6a59`
- Instructions: 1395
- Top mnemonics: `{'mov': 366, 'lea': 129, 'add': 129, 'cmp': 90, 'movzx': 85, 'movq': 81, 'and': 63, 'shr': 61}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1800d5580, 0x1800d6a60`

---

## Cluster #89: 2 functions (0.29%, cumul 69.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d7e00` (4751 B)

- End VA: `0x1800d908f`
- Instructions: 1264
- Top mnemonics: `{'mov': 284, 'lea': 127, 'add': 117, 'cmp': 90, 'movq': 81, 'movzx': 81, 'and': 63, 'shr': 60}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1800d7e00, 0x1800d90a0`

---

## Cluster #90: 2 functions (0.29%, cumul 69.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dab20` (4264 B)

- End VA: `0x1800dbbc8`
- Instructions: 1114
- Top mnemonics: `{'mov': 291, 'add': 139, 'cmp': 128, 'sub': 98, 'lea': 74, 'movzx': 44, 'jmp': 39, 'and': 34}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x1800dab20, 0x1800da1c0`

---

## Cluster #91: 1 functions (0.15%, cumul 69.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `inc, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180001000` (529 B)

- End VA: `0x180001211`
- Instructions: 131
- Top mnemonics: `{'movzx': 18, 'inc': 17, 'mov': 16, 'add': 11, 'push': 8, 'pop': 8, 'sub': 7, 'paddd': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180001000`

---

## Cluster #92: 1 functions (0.15%, cumul 69.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180001ca0` (745 B)

- End VA: `0x180001f89`
- Instructions: 190
- Top mnemonics: `{'mov': 27, 'sub': 27, 'nop': 15, 'andn': 15, 'vpinsrb': 15, 'movzx': 15, 'shrx': 15, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x180001ca0`

---

## Cluster #93: 1 functions (0.15%, cumul 69.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `andn, shrx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180002a80` (1399 B)

- End VA: `0x180002ff7`
- Instructions: 328
- Top mnemonics: `{'mov': 44, 'shrx': 30, 'andn': 30, 'vpinsrb': 30, 'movzx': 30, 'add': 20, 'cmp': 12, 'push': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x180002a80`

---

## Cluster #94: 1 functions (0.15%, cumul 70.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, shrx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180003260` (598 B)

- End VA: `0x1800034b6`
- Instructions: 165
- Top mnemonics: `{'mov': 54, 'add': 20, 'shrx': 14, 'shr': 12, 'bzhi': 10, 'push': 8, 'pop': 8, 'sub': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000000`
- Callers: 1

### All 1 VAs in cluster:

`0x180003260`

---

## Cluster #95: 1 functions (0.15%, cumul 70.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180003a24` (75 B)

- End VA: `0x180003a6f`
- Instructions: 19
- Top mnemonics: `{'mov': 7, 'push': 2, 'movabs': 2, 'call': 2, 'pop': 2, 'sub': 1, 'xchg': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xcd05d604e71a5191, 0xab543cead5a0d873`
- Callers: 0

### All 1 VAs in cluster:

`0x180003a24`

---

## Cluster #96: 1 functions (0.15%, cumul 70.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180003a70` (171 B)

- End VA: `0x180003b1b`
- Instructions: 44
- Top mnemonics: `{'mov': 12, 'sub': 5, 'xor': 5, 'movabs': 4, 'imul': 4, 'push': 3, 'shr': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf08c8f4eed45075e, 0xe7ce6e8db738939c, 0x86cbbed717e86616`
- Callers: 0

### All 1 VAs in cluster:

`0x180003a70`

---

## Cluster #97: 1 functions (0.15%, cumul 70.54%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180005bfc` (271 B)

- End VA: `0x180005d0b`
- Instructions: 64
- Top mnemonics: `{'mov': 10, 'movabs': 10, 'xor': 10, 'imul': 9, 'add': 4, 'pop': 4, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd54d631b5d899232, 0xc130cfd30333048d, 0x8f5fa15ef13a500e, 0xd098c89117352009`
- Callers: 0

### All 1 VAs in cluster:

`0x180005bfc`

---

## Cluster #98: 1 functions (0.15%, cumul 70.68%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180006342` (697 B)

- End VA: `0x1800065fb`
- Instructions: 172
- Top mnemonics: `{'mov': 62, 'movabs': 17, 'imul': 13, 'xor': 12, 'push': 8, 'shl': 8, 'pop': 8, 'cmp': 7}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xc7e14262b14aa10f, 0x9bfa6aa68a62f4b2, 0x6400e59e851f016d, 0x94d049bb133111eb, 0x422a1f3478515ef4`
- Callers: 0

### All 1 VAs in cluster:

`0x180006342`

---

## Cluster #99: 1 functions (0.15%, cumul 70.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000b220` (150 B)

- End VA: `0x18000b2b6`
- Instructions: 46
- Top mnemonics: `{'mov': 12, 'xor': 4, 'push': 3, 'movabs': 3, 'imul': 3, 'shr': 3, 'pop': 3, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x96c02e9eac1fb641, 0x1f3f98b85901a038`
- Callers: 0

### All 1 VAs in cluster:

`0x18000b220`

---

## Cluster #100: 1 functions (0.15%, cumul 70.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18000c0f0` (269 B)

- End VA: `0x18000c1fd`
- Instructions: 73
- Top mnemonics: `{'mov': 17, 'push': 8, 'pop': 8, 'movabs': 7, 'shr': 5, 'xor': 5, 'imul': 4, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1ffffffff, 0x2d081258ea82de7c, 0xd3c7a8c5433951a3, 0x85e0bafe19f49ae9`
- Callers: 1

### All 1 VAs in cluster:

`0x18000c0f0`

---

## Cluster #101: 1 functions (0.15%, cumul 71.12%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18000c1fe` (561 B)

- End VA: `0x18000c42f`
- Instructions: 128
- Top mnemonics: `{'mov': 38, 'movabs': 17, 'sub': 11, 'imul': 11, 'xor': 9, 'push': 8, 'call': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xae0bf67943279485, 0x71cc8efd580fa6a0, 0x22dcc8a3badefd29, 0x3fffffffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x18000c1fe`

---

## Cluster #102: 1 functions (0.15%, cumul 71.26%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `cmp, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180010704` (151 B)

- End VA: `0x18001079b`
- Instructions: 43
- Top mnemonics: `{'mov': 11, 'cmp': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'push': 2, 'jbe': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf58ff420d1942910, 0x6f071d362379a44f`
- Callers: 0

### All 1 VAs in cluster:

`0x180010704`

---

## Cluster #103: 1 functions (0.15%, cumul 71.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180010bf6` (159 B)

- End VA: `0x180010c95`
- Instructions: 41
- Top mnemonics: `{'mov': 9, 'movabs': 5, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 2, 'sub': 2, 'test': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5c16b803f85f31a9, 0xec74c7d21914d062, 0xfa54f99bbfd00f21, 0x4d7a4d692f2b047a`
- Callers: 0

### All 1 VAs in cluster:

`0x180010bf6`

---

## Cluster #104: 1 functions (0.15%, cumul 71.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18001183a` (765 B)

- End VA: `0x180011b37`
- Instructions: 198
- Top mnemonics: `{'mov': 70, 'add': 16, 'movabs': 15, 'xor': 14, 'imul': 12, 'call': 11, 'sub': 9, 'push': 8}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xf6437b16be6d1886, 0xef6236a049858b4b, 0xbee3e0c3c1b084c1, 0x4b28c2f7393b9356, 0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x18001183a`

---

## Cluster #105: 1 functions (0.15%, cumul 71.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> movaps`
- **Top mnemonics**: `movaps, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18001deb8` (333 B)

- End VA: `0x18001e005`
- Instructions: 83
- Top mnemonics: `{'mov': 31, 'xor': 7, 'movaps': 6, 'shr': 6, 'lea': 3, 'movups': 3, 'shl': 3, 'and': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x61d97c002`
- Callers: 0

### All 1 VAs in cluster:

`0x18001deb8`

---

## Cluster #106: 1 functions (0.15%, cumul 71.84%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180024b69` (154 B)

- End VA: `0x180024c03`
- Instructions: 37
- Top mnemonics: `{'mov': 9, 'movabs': 4, 'imul': 4, 'shr': 4, 'xor': 4, 'sub': 2, 'push': 1, 'shl': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9c8efe98dada3c6a, 0xbc151afe55a1fecd, 0xe39f8330cdf717c4`
- Callers: 0

### All 1 VAs in cluster:

`0x180024b69`

---

## Cluster #107: 1 functions (0.15%, cumul 71.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180024d0d` (1037 B)

- End VA: `0x18002511a`
- Instructions: 237
- Top mnemonics: `{'mov': 68, 'sub': 29, 'lea': 29, 'call': 28, 'movabs': 20, 'imul': 13, 'xor': 13, 'push': 7}`
- Direct calls: 0
- Indirect calls: 28
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x35dd8fc306ed594a, 0xb0c9e10d7b1823f0, 0xf703a05bf24de27c, 0x44e8d85239425d7`
- Callers: 0

### All 1 VAs in cluster:

`0x180024d0d`

---

## Cluster #108: 1 functions (0.15%, cumul 72.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18002b085` (635 B)

- End VA: `0x18002b300`
- Instructions: 152
- Top mnemonics: `{'mov': 46, 'imul': 19, 'movabs': 12, 'xor': 11, 'sub': 11, 'shr': 6, 'add': 6, 'push': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xee83d01f4a2a5831, 0x9453d9ab812ec9b8, 0x245480deea9fbd81, 0x192f84fe5fc08d51, 0x1420b14537013c36`
- Callers: 0

### All 1 VAs in cluster:

`0x18002b085`

---

## Cluster #109: 1 functions (0.15%, cumul 72.28%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18002b58a` (459 B)

- End VA: `0x18002b755`
- Instructions: 117
- Top mnemonics: `{'mov': 33, 'pop': 16, 'movabs': 14, 'xor': 12, 'imul': 10, 'push': 8, 'sub': 5, 'cmp': 4}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xcb9f51131c0c9320, 0x2dedd94283bf944f, 0x5477b5f67d271113, 0xc8837382fbac9340`
- Callers: 0

### All 1 VAs in cluster:

`0x18002b58a`

---

## Cluster #110: 1 functions (0.15%, cumul 72.42%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x18002e840` (25683 B)

- End VA: `0x180034c93`
- Instructions: 3030
- Top mnemonics: `{'mov': 1125, 'movabs': 416, 'imul': 319, 'xor': 293, 'sub': 115, 'call': 115, 'lea': 102, 'cmp': 78}`
- Direct calls: 26
- Indirect calls: 89
- IAT refs: ['KERNEL32.dll!LoadLibraryW']
- String refs (34):
  - `0x18002f6ef` -> `0x1800fe8b9`: `A:bugreport.lbl_header`
  - `0x18002f6fb` -> `0x1800f5370`: `A:Couldn't start the game`
  - `0x18002f7ab` -> `0x180100198`: `W:Static`
  - `0x18002f9d4` -> `0x1800ff37f`: `A:bugreport.lbl_body2`
  - `0x18002f9e0` -> `0x1800f5390`: `A:Please help us by reporting this issue.`
  - `0x18002fa56` -> `0x1800ff3d3`: `A:bugreport.lbl_body1`
  - `0x18002fa62` -> `0x1800f53c0`: `A:We're sorry, we had a problem starting your game`
  - `0x18002fd75` -> `0x180100198`: `W:Static`
- Hot constants: `0x94d049bb133111eb, 0x82534043c1cc3635, 0x4a2133bf1214dfd9, 0xd032acf98083b56e, 0xbfc774d9311e44be`
- Callers: 0
- **Inferred role**: uses 1 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18002e840`

---

## Cluster #111: 1 functions (0.15%, cumul 72.57%)

- **Size bucket**: ?
- **Prologue**: `sub -> movapd -> movapd -> movq`
- **Top mnemonics**: `addsd, movapd, mulsd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x18003f6c1` (482 B)

- End VA: `0x18003f8a3`
- Instructions: 105
- Top mnemonics: `{'movapd': 12, 'addsd': 12, 'mulsd': 11, 'mov': 8, 'movsd': 7, 'shr': 4, 'add': 4, 'subsd': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfffffffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x18003f6c1`

---

## Cluster #112: 1 functions (0.15%, cumul 72.71%)

- **Size bucket**: ?
- **Prologue**: `push -> movd -> mov -> shr`
- **Top mnemonics**: `movss, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18003f8a3` (131 B)

- End VA: `0x18003f926`
- Instructions: 38
- Top mnemonics: `{'mov': 5, 'movss': 5, 'test': 3, 'movd': 2, 'shr': 2, 'cmp': 2, 'add': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x18003f8a3`

---

## Cluster #113: 1 functions (0.15%, cumul 72.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18004165f` (309 B)

- End VA: `0x180041794`
- Instructions: 84
- Top mnemonics: `{'mov': 21, 'push': 7, 'xor': 7, 'test': 7, 'pop': 7, 'movabs': 6, 'imul': 5, 'je': 5}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3d9baafc923e4e10, 0x1d22cff5590f330, 0x3129761a1f33fde2, 0x67f30248985f68a1`
- Callers: 0

### All 1 VAs in cluster:

`0x18004165f`

---

## Cluster #114: 1 functions (0.15%, cumul 73.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180043eee` (565 B)

- End VA: `0x180044123`
- Instructions: 149
- Top mnemonics: `{'mov': 35, 'pop': 16, 'xor': 14, 'add': 11, 'imul': 10, 'movabs': 9, 'push': 8, 'cmp': 8}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x362c3a485a6ec583, 0x37cd23169bafd89a, 0x35494a9a2d9160a3, 0x42a01bf993b7147`
- Callers: 1

### All 1 VAs in cluster:

`0x180043eee`

---

## Cluster #115: 1 functions (0.15%, cumul 73.15%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> movabs -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180046796` (164 B)

- End VA: `0x18004683a`
- Instructions: 35
- Top mnemonics: `{'mov': 6, 'movabs': 6, 'xor': 6, 'imul': 5, 'shr': 3, 'sub': 2, 'xorps': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x75c790b37624b3bc, 0xcf06f9761166a30, 0x9b45913ccaec69d6, 0x71f4c1a73370b880`
- Callers: 0

### All 1 VAs in cluster:

`0x180046796`

---

## Cluster #116: 1 functions (0.15%, cumul 73.29%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> mov`
- **Top mnemonics**: `je, sub, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180046f38` (32 B)

- End VA: `0x180046f58`
- Instructions: 9
- Top mnemonics: `{'sub': 1, 'test': 1, 'je': 1, 'mov': 1, 'movabs': 1, 'call': 1, 'xor': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x384e18f2235d6fe9`
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x180046f38`

---

## Cluster #117: 1 functions (0.15%, cumul 73.44%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180046f58` (47 B)

- End VA: `0x180046f87`
- Instructions: 11
- Top mnemonics: `{'mov': 3, 'movabs': 2, 'push': 1, 'sub': 1, 'call': 1, 'add': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xf3742b7fba6d199, 0xab543cead5a0d873`
- Callers: 0

### All 1 VAs in cluster:

`0x180046f58`

---

## Cluster #118: 1 functions (0.15%, cumul 73.58%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180047008` (347 B)

- End VA: `0x180047163`
- Instructions: 73
- Top mnemonics: `{'mov': 13, 'movabs': 13, 'imul': 11, 'xor': 11, 'sub': 5, 'call': 4, 'push': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x8027f4ba18b882cd, 0x2470fa3068d2838b, 0x7f7a24670d4f805d, 0x42915b8cf057fdfa`
- Callers: 0

### All 1 VAs in cluster:

`0x180047008`

---

## Cluster #119: 1 functions (0.15%, cumul 73.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180047164` (343 B)

- End VA: `0x1800472bb`
- Instructions: 74
- Top mnemonics: `{'mov': 15, 'movabs': 14, 'imul': 11, 'xor': 10, 'sub': 7, 'push': 3, 'shr': 3, 'call': 3}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x82eaccd704c54eaa, 0x149a74aba62d0441, 0xe8ee08ea70d68ce6, 0x2d380cd728d8bb95`
- Callers: 0

### All 1 VAs in cluster:

`0x180047164`

---

## Cluster #120: 1 functions (0.15%, cumul 73.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800472bc` (320 B)

- End VA: `0x1800473fc`
- Instructions: 74
- Top mnemonics: `{'mov': 15, 'xor': 12, 'movabs': 10, 'imul': 8, 'sub': 4, 'lea': 4, 'call': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: ['KERNEL32.dll!CreateThread']
- Hot constants: `0x94d049bb133111eb, 0x7c8c99cf3d7c9e36, 0xcf93d61ad623296d, 0x64825341ca52e31f, 0xe445172e76388106`
- Callers: 1
- **Inferred role**: uses 1 IAT imports

### All 1 VAs in cluster:

`0x1800472bc`

---

## Cluster #121: 1 functions (0.15%, cumul 74.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800484da` (386 B)

- End VA: `0x18004865c`
- Instructions: 104
- Top mnemonics: `{'mov': 25, 'xor': 10, 'push': 8, 'pop': 8, 'movabs': 7, 'je': 7, 'imul': 6, 'test': 6}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2528bbaf08261671, 0x7fcc848edf1ffb3f, 0x36206be04772850e, 0x4d2b10f46dffa816`
- Callers: 0

### All 1 VAs in cluster:

`0x1800484da`

---

## Cluster #122: 1 functions (0.15%, cumul 74.17%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180048c24` (119 B)

- End VA: `0x180048c9b`
- Instructions: 33
- Top mnemonics: `{'mov': 9, 'xor': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'push': 2, 'sub': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5beb7902390a7a8f, 0xf33c62fa990e3e5`
- Callers: 0

### All 1 VAs in cluster:

`0x180048c24`

---

## Cluster #123: 1 functions (0.15%, cumul 74.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180048c9b` (104 B)

- End VA: `0x180048d03`
- Instructions: 29
- Top mnemonics: `{'mov': 7, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 3, 'add': 2, 'inc': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xaefd8979b4882d16, 0x3a6506410b657d37`
- Callers: 0

### All 1 VAs in cluster:

`0x180048c9b`

---

## Cluster #124: 1 functions (0.15%, cumul 74.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x180048d03` (4580 B)

- End VA: `0x180049ee7`
- Instructions: 1189
- Top mnemonics: `{'mov': 403, 'cmp': 126, 'add': 60, 'jmp': 48, 'test': 47, 'je': 46, 'xor': 41, 'lea': 39}`
- Direct calls: 26
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x12ced025c967eb19, 0xbf17cc4b88750c68, 0x28a7370e3cfd4018, 0x28a7370e3cfd4018, 0x3a6a66e535c8c0b6`
- Callers: 1
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180048d03`

---

## Cluster #125: 1 functions (0.15%, cumul 74.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180049ee7` (187 B)

- End VA: `0x180049fa2`
- Instructions: 54
- Top mnemonics: `{'mov': 12, 'add': 5, 'imul': 4, 'xor': 4, 'shl': 3, 'movabs': 3, 'shr': 3, 'je': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x318fad2c46344949, 0x83ece72482662556`
- Callers: 0

### All 1 VAs in cluster:

`0x180049ee7`

---

## Cluster #126: 1 functions (0.15%, cumul 74.75%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18004a0d7` (4944 B)

- End VA: `0x18004b427`
- Instructions: 1204
- Top mnemonics: `{'mov': 359, 'cmp': 125, 'add': 94, 'movzx': 76, 'je': 47, 'jmp': 43, 'test': 39, 'jne': 38}`
- Direct calls: 24
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x12ced025c967eb19, 0xacbf1bc516948d7e, 0x18bbadc2796ed84a, 0x18bbadc2796ed84a, 0xfe8fd57482ba87ce`
- Callers: 0
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18004a0d7`

---

## Cluster #127: 1 functions (0.15%, cumul 74.89%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18004b427` (209 B)

- End VA: `0x18004b4f8`
- Instructions: 71
- Top mnemonics: `{'mov': 9, 'xor': 9, 'cmp': 7, 'imul': 5, 'push': 4, 'movzx': 4, 'or': 4, 'pop': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x18004b427`

---

## Cluster #128: 1 functions (0.15%, cumul 75.04%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, pop`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18004caa1` (1257 B)

- End VA: `0x18004cf8a`
- Instructions: 328
- Top mnemonics: `{'mov': 115, 'movabs': 24, 'pop': 24, 'lea': 24, 'cmp': 17, 'imul': 16, 'xor': 16, 'sub': 14}`
- Direct calls: 10
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x830e4ee30e06adfc, 0x172fdc0b846e0933, 0x232edb3f20557753, 0xf7aa28f33f61810a`
- Callers: 0

### All 1 VAs in cluster:

`0x18004caa1`

---

## Cluster #129: 1 functions (0.15%, cumul 75.18%)

- **Size bucket**: ?
- **Prologue**: `push -> shl -> or -> movabs`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18004d790` (106 B)

- End VA: `0x18004d7fa`
- Instructions: 25
- Top mnemonics: `{'mov': 8, 'movabs': 3, 'imul': 3, 'shr': 3, 'xor': 2, 'push': 1, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0xbc0d89f846bd52ea`
- Callers: 0

### All 1 VAs in cluster:

`0x18004d790`

---

## Cluster #130: 1 functions (0.15%, cumul 75.33%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> shl -> or`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18004d800` (212 B)

- End VA: `0x18004d8d4`
- Instructions: 48
- Top mnemonics: `{'mov': 13, 'movabs': 7, 'imul': 6, 'shr': 6, 'xor': 6, 'sub': 2, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x505936043c86f0b1`
- Callers: 0

### All 1 VAs in cluster:

`0x18004d800`

---

## Cluster #131: 1 functions (0.15%, cumul 75.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x18004d8e0` (641 B)

- End VA: `0x18004db61`
- Instructions: 135
- Top mnemonics: `{'mov': 35, 'movabs': 24, 'xor': 23, 'imul': 21, 'shr': 6, 'sub': 5, 'lea': 4, 'call': 4}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x8a0dc1da218fa1b0`
- Callers: 0

### All 1 VAs in cluster:

`0x18004d8e0`

---

## Cluster #132: 1 functions (0.15%, cumul 75.62%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> movabs`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18004dbc0` (322 B)

- End VA: `0x18004dd02`
- Instructions: 68
- Top mnemonics: `{'mov': 23, 'movabs': 9, 'xor': 9, 'imul': 8, 'shr': 7, 'sub': 2, 'lea': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x3ef2049ed1827f8a`
- Callers: 0

### All 1 VAs in cluster:

`0x18004dbc0`

---

## Cluster #133: 1 functions (0.15%, cumul 75.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800520fc` (2967 B)

- End VA: `0x180052c93`
- Instructions: 716
- Top mnemonics: `{'mov': 364, 'xor': 74, 'sub': 66, 'shr': 63, 'and': 48, 'imul': 23, 'movzx': 16, 'shl': 14}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xf6e654aa11ebb108, 0x48c6776fe3743251, 0x94d049bb133111eb, 0x6d69ddce9480c96b, 0x83e7255ce2394091`
- Callers: 0

### All 1 VAs in cluster:

`0x1800520fc`

---

## Cluster #134: 1 functions (0.15%, cumul 75.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180052c93` (3026 B)

- End VA: `0x180053865`
- Instructions: 706
- Top mnemonics: `{'mov': 341, 'xor': 76, 'sub': 67, 'shr': 65, 'and': 50, 'imul': 24, 'movzx': 16, 'movabs': 14}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3240b5d4cd733e0f, 0xa54ea1a8f3aa8e92, 0xfffffffff, 0xc9a544a08ea5909b`
- Callers: 0

### All 1 VAs in cluster:

`0x180052c93`

---

## Cluster #135: 1 functions (0.15%, cumul 76.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180054284` (230 B)

- End VA: `0x18005436a`
- Instructions: 52
- Top mnemonics: `{'movabs': 7, 'imul': 7, 'xor': 7, 'mov': 6, 'pop': 4, 'sub': 3, 'shr': 3, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x2ef82cd82d266931, 0xd27be420b4079d98, 0xa562f739aed7aefd, 0xb5c46da56e858ee8`
- Callers: 0

### All 1 VAs in cluster:

`0x180054284`

---

## Cluster #136: 1 functions (0.15%, cumul 76.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800544b5` (245 B)

- End VA: `0x1800545aa`
- Instructions: 58
- Top mnemonics: `{'mov': 9, 'xor': 8, 'movabs': 7, 'imul': 7, 'pop': 6, 'push': 3, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7c37314e9663681a, 0x355594ee2bedcd2f, 0xa2ccdccb3d771e03, 0x89c2df90e4f3c05d`
- Callers: 0

### All 1 VAs in cluster:

`0x1800544b5`

---

## Cluster #137: 1 functions (0.15%, cumul 76.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `shr, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800548a0` (764 B)

- End VA: `0x180054b9c`
- Instructions: 203
- Top mnemonics: `{'mov': 90, 'xor': 22, 'shr': 20, 'imul': 13, 'movabs': 11, 'push': 8, 'pop': 8, 'shl': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x6914c223f6385571, 0x94d049bb133111eb, 0xbf2209a7da69ccbe, 0xffd5cee94737cb8a, 0xa69047c0f5504a6a`
- Callers: 0

### All 1 VAs in cluster:

`0x1800548a0`

---

## Cluster #138: 1 functions (0.15%, cumul 76.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180054f29` (5963 B)

- End VA: `0x180056674`
- Instructions: 1410
- Top mnemonics: `{'mov': 666, 'xor': 175, 'add': 144, 'rol': 128, 'movabs': 56, 'and': 48, 'or': 43, 'lea': 37}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xb50c3507ef24fe10, 0x94d049bb133111eb, 0xed8e42f804eda0f3, 0xd69d9084510d32a0, 0xa6732e75834cd896`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180054f29`

---

## Cluster #139: 1 functions (0.15%, cumul 76.63%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180056cd0` (826 B)

- End VA: `0x18005700a`
- Instructions: 175
- Top mnemonics: `{'mov': 59, 'movabs': 27, 'imul': 19, 'xor': 18, 'jmp': 8, 'sub': 7, 'shr': 7, 'add': 5}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x94d049bb133111eb, 0x8586ef1884e07e28`
- Callers: 0

### All 1 VAs in cluster:

`0x180056cd0`

---

## Cluster #140: 1 functions (0.15%, cumul 76.78%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int`

### Representative function: `0x18005c6da` (1389 B)

- End VA: `0x18005cc47`
- Instructions: 350
- Top mnemonics: `{'mov': 133, 'xor': 28, 'cmp': 25, 'movabs': 24, 'imul': 19, 'jmp': 13, 'je': 12, 'add': 9}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc39160e2cef67fc7, 0x42475c441f97b342, 0x493cd5dfa7669beb, 0xf860eaf113e66f01`
- Callers: 0

### All 1 VAs in cluster:

`0x18005c6da`

---

## Cluster #141: 1 functions (0.15%, cumul 76.92%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int`

### Representative function: `0x18005cc48` (188 B)

- End VA: `0x18005cd04`
- Instructions: 53
- Top mnemonics: `{'mov': 15, 'xor': 5, 'imul': 4, 'cmp': 4, 'movabs': 3, 'shr': 3, 'add': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1d977f45e3b26db0, 0xd374e912800626b3`
- Callers: 0

### All 1 VAs in cluster:

`0x18005cc48`

---

## Cluster #142: 1 functions (0.15%, cumul 77.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18005cd04` (202 B)

- End VA: `0x18005cdce`
- Instructions: 57
- Top mnemonics: `{'mov': 14, 'xor': 6, 'pop': 6, 'imul': 5, 'sub': 4, 'movabs': 4, 'shr': 4, 'push': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xa7292f94519a6644, 0xebe0d4b1b30aa465, 0x8b738f9edce86b61`
- Callers: 0

### All 1 VAs in cluster:

`0x18005cd04`

---

## Cluster #143: 1 functions (0.15%, cumul 77.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18005d025` (207 B)

- End VA: `0x18005d0f4`
- Instructions: 61
- Top mnemonics: `{'mov': 16, 'pop': 8, 'push': 4, 'sub': 4, 'movabs': 4, 'imul': 4, 'xor': 4, 'add': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf30eb7f74dd2ae1a, 0xaf21ddde4bb31b12, 0x23b60293003c468`
- Callers: 0

### All 1 VAs in cluster:

`0x18005d025`

---

## Cluster #144: 1 functions (0.15%, cumul 77.36%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x18005d513` (9938 B)

- End VA: `0x18005fbe5`
- Instructions: 1864
- Top mnemonics: `{'mov': 752, 'movabs': 154, 'lea': 136, 'xor': 122, 'call': 116, 'sub': 104, 'imul': 98, 'test': 81}`
- Direct calls: 16
- Indirect calls: 100
- IAT refs: []
- Hot constants: `0xb48e45c2a1e02cb2, 0x94d049bb133111eb, 0x8c22b7452b7e61d6, 0xf167e4ac095dd02d, 0x1004c1f0e137bd53`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18005d513`

---

## Cluster #145: 1 functions (0.15%, cumul 77.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, movabs`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180060f5a` (6179 B)

- End VA: `0x18006277d`
- Instructions: 1220
- Top mnemonics: `{'mov': 465, 'lea': 101, 'movabs': 98, 'call': 78, 'sub': 72, 'xor': 67, 'test': 66, 'imul': 61}`
- Direct calls: 7
- Indirect calls: 71
- IAT refs: []
- Hot constants: `0xe805b9ac1eb26215, 0x94d049bb133111eb, 0x861f4ba0cb9c547a, 0x9712a45bdee8fc1b, 0xe6b8827ffa321a07`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180060f5a`

---

## Cluster #146: 1 functions (0.15%, cumul 77.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x180063312` (5767 B)

- End VA: `0x180064999`
- Instructions: 1145
- Top mnemonics: `{'mov': 474, 'lea': 94, 'call': 73, 'movabs': 70, 'xor': 64, 'sub': 63, 'test': 63, 'imul': 51}`
- Direct calls: 13
- Indirect calls: 60
- IAT refs: []
- Hot constants: `0x1617ce9ad960c2b1, 0x94d049bb133111eb, 0x3665a28de73c2f28, 0x1ba3ae4fbde43be1, 0x2fbf99b41f1e46ce`
- Callers: 0
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180063312`

---

## Cluster #147: 1 functions (0.15%, cumul 77.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180064999` (423 B)

- End VA: `0x180064b40`
- Instructions: 122
- Top mnemonics: `{'mov': 34, 'xor': 16, 'push': 8, 'imul': 8, 'pop': 8, 'movabs': 7, 'add': 7, 'shr': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xd97e99839780c368, 0x77feae05cf5dd5d9, 0xfce8077ab6c8de71, 0x6b6f5e9361f57fd1`
- Callers: 0

### All 1 VAs in cluster:

`0x180064999`

---

## Cluster #148: 1 functions (0.15%, cumul 77.94%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `pop, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180065d11` (467 B)

- End VA: `0x180065ee4`
- Instructions: 122
- Top mnemonics: `{'mov': 30, 'pop': 16, 'xor': 11, 'movabs': 9, 'lea': 9, 'push': 8, 'imul': 7, 'sub': 5}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc998d05791f8df39, 0x12696455cc6a87f3, 0x7a482c82f0da4969, 0x8aed37588eb31d20`
- Callers: 0

### All 1 VAs in cluster:

`0x180065d11`

---

## Cluster #149: 1 functions (0.15%, cumul 78.08%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> mov`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18006ca22` (117 B)

- End VA: `0x18006ca97`
- Instructions: 30
- Top mnemonics: `{'mov': 7, 'xor': 5, 'movabs': 3, 'imul': 3, 'shr': 3, 'add': 2, 'sub': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf45bded3226f82, 0x55cbf16fcd19453`
- Callers: 0

### All 1 VAs in cluster:

`0x18006ca22`

---

## Cluster #150: 1 functions (0.15%, cumul 78.23%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x180070e10` (326 B)

- End VA: `0x180070f56`
- Instructions: 95
- Top mnemonics: `{'mov': 29, 'push': 8, 'xor': 8, 'pop': 8, 'movabs': 7, 'imul': 5, 'shr': 4, 'test': 4}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x5c41618231a55cb0, 0x9b535395e357473d, 0x292558c0606a0e2b, 0x7ffffffffff`
- Callers: 0

### All 1 VAs in cluster:

`0x180070e10`

---

## Cluster #151: 1 functions (0.15%, cumul 78.37%)

- **Size bucket**: ?
- **Prologue**: `push -> test -> je -> mov`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x180071f98` (165 B)

- End VA: `0x18007203d`
- Instructions: 46
- Top mnemonics: `{'mov': 11, 'xor': 5, 'sub': 4, 'movabs': 3, 'imul': 3, 'shr': 3, 'test': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x27350e81eb7be477, 0x64eaa4302d30adb8`
- Callers: 0

### All 1 VAs in cluster:

`0x180071f98`

---

## Cluster #152: 1 functions (0.15%, cumul 78.52%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, imul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18007203d` (2862 B)

- End VA: `0x180072b6b`
- Instructions: 839
- Top mnemonics: `{'mov': 185, 'add': 161, 'imul': 114, 'shr': 81, 'xor': 66, 'shl': 50, 'setb': 50, 'adc': 50}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xd76f889879ac5c44, 0xad33ab8f1bdc5e92, 0x83404fff6fdab439, 0x41e065a4b6393ef3, 0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x18007203d`

---

## Cluster #153: 1 functions (0.15%, cumul 78.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800733db` (285 B)

- End VA: `0x1800734f8`
- Instructions: 91
- Top mnemonics: `{'mov': 19, 'xor': 11, 'imul': 7, 'test': 7, 'je': 5, 'cmp': 4, 'jne': 4, 'jmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x3d6e15cad37403db, 0x1085c086002c3e56, 0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800733db`

---

## Cluster #154: 1 functions (0.15%, cumul 78.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800779c9` (223 B)

- End VA: `0x180077aa8`
- Instructions: 66
- Top mnemonics: `{'mov': 13, 'push': 6, 'imul': 6, 'xor': 6, 'pop': 6, 'test': 5, 'movabs': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xf855ca042527047f, 0xd2b7ab07bfadede3, 0xba23df6b15d8df7f`
- Callers: 0

### All 1 VAs in cluster:

`0x1800779c9`

---

## Cluster #155: 1 functions (0.15%, cumul 78.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x180077c37` (134 B)

- End VA: `0x180077cbd`
- Instructions: 47
- Top mnemonics: `{'mov': 17, 'call': 5, 'push': 4, 'pop': 4, 'test': 3, 'je': 3, 'movsxd': 3, 'add': 2}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180077c37`

---

## Cluster #156: 1 functions (0.15%, cumul 79.10%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> test`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x180077cbd` (73 B)

- End VA: `0x180077d06`
- Instructions: 28
- Top mnemonics: `{'mov': 8, 'pop': 4, 'test': 3, 'je': 3, 'push': 2, 'add': 2, 'sub': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x180077cbd`

---

## Cluster #157: 1 functions (0.15%, cumul 79.25%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `imul`

### Representative function: `0x180077d06` (26566 B)

- End VA: `0x18007e4cc`
- Instructions: 3132
- Top mnemonics: `{'mov': 948, 'movabs': 520, 'imul': 333, 'xor': 323, 'lea': 216, 'call': 167, 'cmp': 127, 'sub': 102}`
- Direct calls: 74
- Indirect calls: 93
- IAT refs: ['KERNEL32.dll!SetEvent']
- String refs (38):
  - `0x1800781a0` -> `0x1800fee42`: `A:launcher_error.error_kernel_modified`
  - `0x1800781e1` -> `0x1800f76e0`: `A:Forbidden Windows kernel modification detected`
  - `0x18007847b` -> `0x1800fe9db`: `A:game_error.error_tool_forbidden`
  - `0x1800784bc` -> `0x1800f784b`: `A:Forbidden tool`
  - `0x180078749` -> `0x1800fe872`: `A:launcher_error.error_debugger`
  - `0x18007878a` -> `0x1800f75e0`: `A:Debugger has been detected. Please unload it and try again`
  - `0x180078a17` -> `0x1800fe62f`: `A:launcher_error.error_instance_count_limit`
  - `0x180078a58` -> `0x1800f7760`: `A:Maximum simultaneous game instances reached!`
- Hot constants: `0x94d049bb133111eb, 0xff6c15874ca66629, 0xc8ac1a17c470be92, 0x70436b9fe8f8cd67, 0x3793fa047c83506e`
- Callers: 0
- **Inferred role**: uses 1 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180077d06`

---

## Cluster #158: 1 functions (0.15%, cumul 79.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x18007e4cc` (219 B)

- End VA: `0x18007e5a7`
- Instructions: 58
- Top mnemonics: `{'mov': 18, 'movabs': 6, 'push': 5, 'imul': 5, 'xor': 5, 'pop': 5, 'sub': 3, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc936c991ed6299c5, 0x5383968d6a8de125, 0xa26bde80fa70c175, 0xf924b3c27dd72708`
- Callers: 0

### All 1 VAs in cluster:

`0x18007e4cc`

---

## Cluster #159: 1 functions (0.15%, cumul 79.54%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x18007e72c` (308 B)

- End VA: `0x18007e860`
- Instructions: 84
- Top mnemonics: `{'mov': 25, 'xor': 11, 'push': 8, 'movabs': 8, 'pop': 8, 'imul': 7, 'shr': 4, 'call': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xc2edd18c8b9707cc, 0xc606528d2009b736, 0xce4eca600f7a9cd9, 0x4b6d266ad4ff9009`
- Callers: 0

### All 1 VAs in cluster:

`0x18007e72c`

---

## Cluster #160: 1 functions (0.15%, cumul 79.68%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> add`
- **Top mnemonics**: `add, movabs, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x18008e946` (63 B)

- End VA: `0x18008e985`
- Instructions: 16
- Top mnemonics: `{'add': 3, 'movabs': 2, 'pop': 2, 'push': 1, 'sub': 1, 'mov': 1, 'call': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xf3742b7fba6d199, 0xcbf87c094aafb6b2`
- Callers: 0

### All 1 VAs in cluster:

`0x18008e946`

---

## Cluster #161: 1 functions (0.15%, cumul 79.83%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `lea`

### Representative function: `0x18008f1b6` (30718 B)

- End VA: `0x1800969b4`
- Instructions: 3115
- Top mnemonics: `{'mov': 1133, 'lea': 331, 'cmp': 256, 'call': 220, 'movabs': 187, 'jb': 162, 'add': 89, 'movaps': 83}`
- Direct calls: 211
- Indirect calls: 9
- IAT refs: ['KERNEL32.dll!CreateEventW', 'KERNEL32.dll!GetLastError', 'KERNEL32.dll!GetModuleHandleW', 'KERNEL32.dll!GetTempPathW', 'KERNEL32.dll!LoadLibraryW', 'KERNEL32.dll!SetEnvironmentVariableW']
- String refs (42):
  - `0x18008f622` -> `0x1800ffbec`: `W:gdi32.dll`
  - `0x18008f7fb` -> `0x1800ff2ec`: `A:launcher_error.error_unsupported_arm64`
  - `0x18008f824` -> `0x1800f7940`: `A:ARM64 CPU is not supported.`
  - `0x18008fa5b` -> `0x1800feda1`: `A:launcher_error.error_win10_22h2_required`
  - `0x18008fa70` -> `0x1800f8070`: `A:Windows 10 version 22H2 or newer is required. Please upgrade your OS.`
  - `0x18008fb7c` -> `0x1800fea9e`: `A:%i.%i.%i`
  - `0x1800900a8` -> `0x1800feda1`: `A:launcher_error.error_win10_22h2_required`
  - `0x1800900bd` -> `0x1800f8070`: `A:Windows 10 version 22H2 or newer is required. Please upgrade your OS.`
- Hot constants: `0xa99fba97b1dd18e7, 0x9ef146136ff723e7, 0x61709b98583c490c, 0x804a6765203cd8e4, 0x74b60fc63c364c6e`
- Callers: 0
- **Inferred role**: uses 6 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18008f1b6`

---

## Cluster #162: 1 functions (0.15%, cumul 79.97%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `call`

### Representative function: `0x180097740` (17454 B)

- End VA: `0x18009bb6e`
- Instructions: 3120
- Top mnemonics: `{'mov': 996, 'movabs': 527, 'xor': 358, 'imul': 344, 'call': 180, 'lea': 152, 'sub': 119, 'cmp': 111}`
- Direct calls: 59
- Indirect calls: 121
- IAT refs: ['ADVAPI32.dll!CloseServiceHandle', 'ADVAPI32.dll!OpenSCManagerW', 'ADVAPI32.dll!OpenServiceW', 'ADVAPI32.dll!QueryServiceConfigW', 'ADVAPI32.dll!QueryServiceStatus', 'ADVAPI32.dll!StartServiceW', 'KERNEL32.dll!CloseHandle', 'KERNEL32.dll!GetExitCodeProcess', 'KERNEL32.dll!GetLastError', 'KERNEL32.dll!WaitForSingleObject']
- String refs (27):
  - `0x180097949` -> `0x1800f7e90`: `A:An incompatible Easy Anti-Cheat service is already running. Please exit other running games or reb`
  - `0x18009795a` -> `0x1800fed2e`: `A:launcher_error.error_incompatible_service`
  - `0x180098555` -> `0x1800f7ac0`: `A:Easy Anti-Cheat cannot run under Windows Safe Mode`
  - `0x180098566` -> `0x1800fecfa`: `A:launcher_error.error_safe_mode`
  - `0x180098bfc` -> `0x1800fe540`: `A:setup_error.error_service_ex`
  - `0x180098eca` -> `0x1800f7f00`: `A:Easy Anti-Cheat is not installed.`
  - `0x180098edb` -> `0x1800fedca`: `A:setup_error.error_not_installed`
  - `0x180099a8a` -> `0x1800f7e70`: `A:Cannot create service {0}`
- Hot constants: `0x94d049bb133111eb, 0x7dc4a846a6631552, 0x2af52f042784208e, 0x2fcf6271ace4308b, 0x4fcf7b652b60c79e`
- Callers: 0
- **Inferred role**: uses 10 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x180097740`

---

## Cluster #163: 1 functions (0.15%, cumul 80.12%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `je`

### Representative function: `0x18009bb6e` (20495 B)

- End VA: `0x1800a0b7d`
- Instructions: 3107
- Top mnemonics: `{'mov': 1000, 'movabs': 532, 'xor': 330, 'imul': 325, 'call': 158, 'lea': 141, 'sub': 113, 'cmp': 109}`
- Direct calls: 45
- Indirect calls: 113
- IAT refs: ['KERNEL32.dll!CloseHandle', 'KERNEL32.dll!GetLastError', 'KERNEL32.dll!MapViewOfFile', 'KERNEL32.dll!OpenEventW', 'KERNEL32.dll!OpenFileMappingW', 'KERNEL32.dll!SetEvent', 'KERNEL32.dll!WaitForSingleObject']
- String refs (17):
  - `0x18009c994` -> `0x1800fe55d`: `A:launcher_error.error_generic_ex`
  - `0x18009c9dd` -> `0x1800f7860`: `A:Unexpected error. {0}`
  - `0x18009cee4` -> `0x1800fe55d`: `A:launcher_error.error_generic_ex`
  - `0x18009cf2d` -> `0x1800f7860`: `A:Unexpected error. {0}`
  - `0x18009dba4` -> `0x1800fe55d`: `A:launcher_error.error_generic_ex`
  - `0x18009dbed` -> `0x1800f7860`: `A:Unexpected error. {0}`
  - `0x18009e1ed` -> `0x1800ff4b0`: `A:(Code: {0})`
  - `0x18009e68c` -> `0x1800fe55d`: `A:launcher_error.error_generic_ex`
- Hot constants: `0x94d049bb133111eb, 0x527e2464e445f8ca, 0x7f785cde20e3158b, 0xfa2f798fb2047ef0, 0x8638058b9947ef38`
- Callers: 0
- **Inferred role**: uses 7 IAT imports; orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x18009bb6e`

---

## Cluster #164: 1 functions (0.15%, cumul 80.26%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> shl -> or`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a6a9b` (138 B)

- End VA: `0x1800a6b25`
- Instructions: 34
- Top mnemonics: `{'mov': 9, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 2, 'shl': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x644b221efbd9c641, 0x2d07497153d713ad, 0x1d65757833b12032`
- Callers: 0

### All 1 VAs in cluster:

`0x1800a6a9b`

---

## Cluster #165: 1 functions (0.15%, cumul 80.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a6f3a` (133 B)

- End VA: `0x1800a6fbf`
- Instructions: 33
- Top mnemonics: `{'mov': 8, 'movabs': 4, 'imul': 4, 'xor': 4, 'shr': 3, 'push': 2, 'shl': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x1b7368560f0be966, 0xac02f1c586fb0345, 0xd549a92c5cfc1726`
- Callers: 0

### All 1 VAs in cluster:

`0x1800a6f3a`

---

## Cluster #166: 1 functions (0.15%, cumul 80.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `imul, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a73ce` (137 B)

- End VA: `0x1800a7457`
- Instructions: 36
- Top mnemonics: `{'mov': 11, 'movabs': 4, 'imul': 4, 'xor': 4, 'push': 3, 'shr': 3, 'pop': 3, 'shl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x77829e127fa85af3, 0xc41d54651b0ab792, 0xc522bbbd014b3887`
- Callers: 0

### All 1 VAs in cluster:

`0x1800a73ce`

---

## Cluster #167: 1 functions (0.15%, cumul 80.70%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800a8382` (682 B)

- End VA: `0x1800a862c`
- Instructions: 177
- Top mnemonics: `{'mov': 46, 'xor': 20, 'movabs': 13, 'imul': 13, 'cmp': 12, 'add': 12, 'push': 8, 'sub': 8}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6744ac9b64a82fbf, 0x4f338870e812a4a5, 0x3521a16a462f6849, 0x33514b7760f30ddc`
- Callers: 3

### All 1 VAs in cluster:

`0x1800a8382`

---

## Cluster #168: 1 functions (0.15%, cumul 80.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800abd9e` (216 B)

- End VA: `0x1800abe76`
- Instructions: 57
- Top mnemonics: `{'mov': 14, 'imul': 6, 'xor': 6, 'movabs': 5, 'je': 5, 'test': 4, 'pop': 4, 'shr': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x81c6c89c3eb62b7c, 0x894d225e54c159ac, 0xbcb697850a147c5b, 0x1bda5637a3155dc7`
- Callers: 0

### All 1 VAs in cluster:

`0x1800abd9e`

---

## Cluster #169: 1 functions (0.15%, cumul 80.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800ac14a` (808 B)

- End VA: `0x1800ac472`
- Instructions: 210
- Top mnemonics: `{'mov': 69, 'xor': 15, 'test': 14, 'cmp': 12, 'jne': 11, 'imul': 10, 'je': 10, 'jmp': 10}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xef5fcb00fbf42507, 0xaf0dd2ee3a084d88, 0x10c9c036168aed4d, 0x9256604ceee50c79`
- Callers: 0

### All 1 VAs in cluster:

`0x1800ac14a`

---

## Cluster #170: 1 functions (0.15%, cumul 81.13%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800ada9c` (167 B)

- End VA: `0x1800adb43`
- Instructions: 44
- Top mnemonics: `{'mov': 12, 'imul': 4, 'sub': 3, 'movabs': 3, 'shr': 3, 'push': 2, 'xor': 2, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xb738d0d8f7d70714, 0x94d049bb133111eb, 0x782b6cbcc5e1bd40`
- Callers: 0

### All 1 VAs in cluster:

`0x1800ada9c`

---

## Cluster #171: 1 functions (0.15%, cumul 81.28%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b0bd6` (53 B)

- End VA: `0x1800b0c0b`
- Instructions: 16
- Top mnemonics: `{'mov': 6, 'call': 2, 'push': 1, 'sub': 1, 'test': 1, 'je': 1, 'xor': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800b0bd6`

---

## Cluster #172: 1 functions (0.15%, cumul 81.42%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800b0c0b` (444 B)

- End VA: `0x1800b0dc7`
- Instructions: 107
- Top mnemonics: `{'mov': 32, 'sub': 15, 'lea': 13, 'call': 13, 'movabs': 7, 'imul': 6, 'xor': 6, 'push': 5}`
- Direct calls: 0
- Indirect calls: 13
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7df130340dd966b0, 0xa095f7831c8dc1a3, 0x4915260ba4e00ece, 0xeecbee9a7c544735`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b0c0b`

---

## Cluster #173: 1 functions (0.15%, cumul 81.57%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `call, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b117b` (113 B)

- End VA: `0x1800b11ec`
- Instructions: 26
- Top mnemonics: `{'mov': 11, 'movups': 4, 'call': 2, 'push': 1, 'sub': 1, 'test': 1, 'je': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800b117b`

---

## Cluster #174: 1 functions (0.15%, cumul 81.71%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800b2ed6` (276 B)

- End VA: `0x1800b2fea`
- Instructions: 76
- Top mnemonics: `{'mov': 17, 'xor': 7, 'push': 6, 'imul': 6, 'pop': 6, 'test': 5, 'je': 5, 'cmp': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b2ed6`

---

## Cluster #175: 1 functions (0.15%, cumul 81.86%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> movabs`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800b3252` (273 B)

- End VA: `0x1800b3363`
- Instructions: 73
- Top mnemonics: `{'xor': 12, 'mov': 9, 'imul': 8, 'movabs': 7, 'cmp': 7, 'add': 4, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x9aceef0a1e1c1f39, 0xe888bc8ad33b3d79, 0x61411ca7c0b9ac0b, 0x261e1f723dfb8f3`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b3252`

---

## Cluster #176: 1 functions (0.15%, cumul 82.00%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> movzx -> test`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b3363` (190 B)

- End VA: `0x1800b3421`
- Instructions: 53
- Top mnemonics: `{'mov': 9, 'xor': 6, 'movabs': 5, 'add': 5, 'imul': 4, 'shr': 3, 'sub': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x4314ad075897c2f3, 0x8d65a777653dd104, 0xdff76566e509b4b5, 0x4a32bef19c2dcf05`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b3363`

---

## Cluster #177: 1 functions (0.15%, cumul 82.15%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800b3421` (507 B)

- End VA: `0x1800b361c`
- Instructions: 131
- Top mnemonics: `{'mov': 28, 'test': 11, 'xor': 11, 'add': 10, 'push': 8, 'movabs': 8, 'imul': 8, 'pop': 8}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xe9f9781722980850, 0x2d2e63b0fefd2540, 0xe64b5a7edf01cdec, 0x74fb94557e78f16f`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b3421`

---

## Cluster #178: 1 functions (0.15%, cumul 82.29%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b4256` (351 B)

- End VA: `0x1800b43b5`
- Instructions: 100
- Top mnemonics: `{'mov': 20, 'xor': 14, 'cmp': 11, 'imul': 10, 'je': 9, 'jmp': 7, 'jne': 4, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b4256`

---

## Cluster #179: 1 functions (0.15%, cumul 82.44%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800b43b5` (459 B)

- End VA: `0x1800b4580`
- Instructions: 115
- Top mnemonics: `{'mov': 22, 'xor': 20, 'imul': 12, 'movabs': 8, 'cmp': 7, 'jne': 7, 'add': 5, 'je': 4}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x8f374cd97350e231, 0x87907c0d401bc024, 0x94d049bb133111eb, 0x48cbef2a395cd023, 0x7b483a9dccb4a306`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b43b5`

---

## Cluster #180: 1 functions (0.15%, cumul 82.58%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movabs, test`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800b52b8` (674 B)

- End VA: `0x1800b555a`
- Instructions: 177
- Top mnemonics: `{'mov': 60, 'movabs': 14, 'test': 13, 'jne': 13, 'imul': 9, 'xor': 9, 'push': 8, 'je': 8}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Hot constants: `0x682f4b97debb7abd, 0x94d049bb133111eb, 0x989a64915433a618, 0x2090f95650a1c188, 0xb3d54d643b7b11a9`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b52b8`

---

## Cluster #181: 1 functions (0.15%, cumul 82.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800b5838` (3367 B)

- End VA: `0x1800b655f`
- Instructions: 720
- Top mnemonics: `{'mov': 284, 'cmp': 54, 'xor': 50, 'imul': 37, 'jne': 35, 'jmp': 30, 'sub': 29, 'movabs': 28}`
- Direct calls: 4
- Indirect calls: 17
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x3d013f97bda2fc9e, 0xefec0a25e525e60a, 0x1af1515f3b4830e8, 0xa052cfc21a8e4dc0`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b5838`

---

## Cluster #182: 1 functions (0.15%, cumul 82.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b6c8f` (410 B)

- End VA: `0x1800b6e29`
- Instructions: 114
- Top mnemonics: `{'mov': 19, 'xor': 18, 'imul': 10, 'cmp': 9, 'push': 7, 'movabs': 7, 'pop': 7, 'jne': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0xed1c6044052c45fd, 0x9db7772cd2103b7b, 0x5f06b5ff9462677, 0x62e25652536afe69`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b6c8f`

---

## Cluster #183: 1 functions (0.15%, cumul 83.02%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> sub -> mov`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800b6e29` (183 B)

- End VA: `0x1800b6ee0`
- Instructions: 55
- Top mnemonics: `{'mov': 9, 'xor': 9, 'imul': 6, 'cmp': 5, 'je': 3, 'add': 3, 'shr': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b6e29`

---

## Cluster #184: 1 functions (0.15%, cumul 83.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800b6ee0` (398 B)

- End VA: `0x1800b706e`
- Instructions: 119
- Top mnemonics: `{'mov': 27, 'cmp': 14, 'jne': 12, 'xor': 11, 'push': 8, 'imul': 8, 'je': 8, 'pop': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x40d9004b9a26262, 0xc8845e93674d1beb`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b6ee0`

---

## Cluster #185: 1 functions (0.15%, cumul 83.31%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `imul, xor`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800b706e` (1835 B)

- End VA: `0x1800b7799`
- Instructions: 364
- Top mnemonics: `{'mov': 116, 'xor': 28, 'imul': 26, 'movabs': 22, 'call': 19, 'test': 19, 'lea': 18, 'sub': 15}`
- Direct calls: 3
- Indirect calls: 16
- IAT refs: []
- Hot constants: `0xd194a93a652ba6f2, 0x26ce162786909005, 0x94d049bb133111eb, 0xbc40ebaec37c1833, 0xf9576539c9a1341f`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b706e`

---

## Cluster #186: 1 functions (0.15%, cumul 83.45%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x1800b8510` (349 B)

- End VA: `0x1800b866d`
- Instructions: 95
- Top mnemonics: `{'mov': 30, 'xor': 10, 'push': 8, 'pop': 8, 'movabs': 6, 'imul': 6, 'shr': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x6e1aa712521f601e, 0x618e0437bf88518b, 0xc50a6ccf97a74e26, 0xecff036a3f312baa`
- Callers: 0

### All 1 VAs in cluster:

`0x1800b8510`

---

## Cluster #187: 1 functions (0.15%, cumul 83.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `movabs, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800c03e0` (272 B)

- End VA: `0x1800c04f0`
- Instructions: 64
- Top mnemonics: `{'mov': 16, 'movabs': 10, 'xor': 8, 'imul': 7, 'push': 3, 'shr': 3, 'add': 3, 'pop': 3}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0x94d049bb133111eb, 0x7fe18db8b0306479, 0xb597e6e6a156e66, 0xaccf31d9e7aa9657, 0xf9eb2c4d9de4fd88`
- Callers: 0

### All 1 VAs in cluster:

`0x1800c03e0`

---

## Cluster #188: 1 functions (0.15%, cumul 83.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `and, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800c88a0` (661 B)

- End VA: `0x1800c8b35`
- Instructions: 155
- Top mnemonics: `{'mov': 55, 'and': 13, 'cmp': 12, 'xor': 10, 'or': 9, 'bt': 9, 'jae': 9, 'cpuid': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x100010001`
- Callers: 1

### All 1 VAs in cluster:

`0x1800c88a0`

---

## Cluster #189: 1 functions (0.15%, cumul 83.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800c9960` (869 B)

- End VA: `0x1800c9cc5`
- Instructions: 222
- Top mnemonics: `{'mov': 73, 'cmp': 20, 'test': 17, 'je': 16, 'lea': 13, 'call': 13, 'jne': 8, 'push': 7}`
- Direct calls: 11
- Indirect calls: 2
- IAT refs: []
- Hot constants: `0xffffffffffffff0`
- Callers: 1

### All 1 VAs in cluster:

`0x1800c9960`

---

## Cluster #190: 1 functions (0.15%, cumul 84.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x1800c9ce0` (2108 B)

- End VA: `0x1800ca51c`
- Instructions: 504
- Top mnemonics: `{'mov': 191, 'cmp': 51, 'je': 36, 'test': 26, 'call': 26, 'sub': 23, 'lea': 19, 'jmp': 18}`
- Direct calls: 20
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800c9ce0`

---

## Cluster #191: 1 functions (0.15%, cumul 84.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800ca520` (1031 B)

- End VA: `0x1800ca927`
- Instructions: 247
- Top mnemonics: `{'mov': 53, 'cmp': 29, 'test': 17, 'sub': 14, 'jl': 11, 'lea': 11, 'call': 11, 'nop': 11}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800ca520`

---

## Cluster #192: 1 functions (0.15%, cumul 84.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800ca980` (220 B)

- End VA: `0x1800caa5c`
- Instructions: 68
- Top mnemonics: `{'mov': 20, 'test': 7, 'je': 5, 'cmp': 4, 'jmp': 4, 'add': 4, 'push': 3, 'jne': 3}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800ca980`

---

## Cluster #193: 1 functions (0.15%, cumul 84.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800caa60` (242 B)

- End VA: `0x1800cab52`
- Instructions: 62
- Top mnemonics: `{'mov': 32, 'call': 5, 'sub': 3, 'test': 3, 'movsxd': 2, 'xor': 2, 'jmp': 2, 'add': 2}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Hot constants: `0xabadf00dc0cac01a`
- Callers: 1

### All 1 VAs in cluster:

`0x1800caa60`

---

## Cluster #194: 1 functions (0.15%, cumul 84.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> sub -> movsxd`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cab80` (91 B)

- End VA: `0x1800cabdb`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'add': 4, 'lea': 3, 'call': 2, 'pop': 2, 'ret': 2, 'push': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: ['KERNEL32.dll!GetProcessHeap', 'KERNEL32.dll!HeapAlloc']
- Callers: 0
- **Inferred role**: uses 2 IAT imports

### All 1 VAs in cluster:

`0x1800cab80`

---

## Cluster #195: 1 functions (0.15%, cumul 84.76%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> call`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x1800cabe0` (39 B)

- End VA: `0x1800cac07`
- Instructions: 10
- Top mnemonics: `{'mov': 3, 'push': 1, 'sub': 1, 'call': 1, 'xor': 1, 'add': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: ['KERNEL32.dll!GetProcessHeap']
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 1 VAs in cluster:

`0x1800cabe0`

---

## Cluster #196: 1 functions (0.15%, cumul 84.91%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jge -> mov -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cac20` (71 B)

- End VA: `0x1800cac67`
- Instructions: 16
- Top mnemonics: `{'mov': 5, 'call': 3, 'lea': 3, 'cmp': 1, 'jge': 1, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: ['KERNEL32.dll!OutputDebugStringA']
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 1 VAs in cluster:

`0x1800cac20`

---

## Cluster #197: 1 functions (0.15%, cumul 85.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> sub -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cac70` (71 B)

- End VA: `0x1800cacb7`
- Instructions: 15
- Top mnemonics: `{'mov': 6, 'call': 3, 'lea': 3, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: ['KERNEL32.dll!OutputDebugStringA']
- Callers: 0
- **Inferred role**: uses 1 IAT imports

### All 1 VAs in cluster:

`0x1800cac70`

---

## Cluster #198: 1 functions (0.15%, cumul 85.20%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> call`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x1800cacc0` (19 B)

- End VA: `0x1800cacd3`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'sub': 1, 'call': 1, 'xor': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800cacc0`

---

## Cluster #199: 1 functions (0.15%, cumul 85.34%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> test -> jne`
- **Top mnemonics**: `sub, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cad30` (44 B)

- End VA: `0x1800cad5c`
- Instructions: 10
- Top mnemonics: `{'mov': 4, 'sub': 1, 'test': 1, 'jne': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800cad30`

---

## Cluster #200: 1 functions (0.15%, cumul 85.49%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> movzx -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `or`

### Representative function: `0x1800cad80` (824 B)

- End VA: `0x1800cb0b8`
- Instructions: 243
- Top mnemonics: `{'mov': 73, 'cmp': 20, 'lea': 19, 'add': 17, 'and': 15, 'pop': 15, 'ret': 15, 'shr': 13}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x1800cad80`

---

## Cluster #201: 1 functions (0.15%, cumul 85.63%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> and -> add`
- **Top mnemonics**: `and, call, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cb0c0` (19 B)

- End VA: `0x1800cb0d3`
- Instructions: 5
- Top mnemonics: `{'sub': 1, 'call': 1, 'and': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800cb0c0`

---

## Cluster #202: 1 functions (0.15%, cumul 85.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800cb0e0` (360 B)

- End VA: `0x1800cb248`
- Instructions: 100
- Top mnemonics: `{'mov': 33, 'movzx': 9, 'lea': 8, 'cmp': 8, 'call': 4, 'jne': 4, 'jmp': 4, 'sub': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800cb0e0`

---

## Cluster #203: 1 functions (0.15%, cumul 85.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800cb260` (362 B)

- End VA: `0x1800cb3ca`
- Instructions: 101
- Top mnemonics: `{'mov': 34, 'lea': 8, 'cmp': 8, 'movzx': 7, 'call': 4, 'shl': 4, 'or': 4, 'jne': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800cb260`

---

## Cluster #204: 1 functions (0.15%, cumul 86.07%)

- **Size bucket**: ?
- **Prologue**: `sub -> call -> call -> lea`
- **Top mnemonics**: `call, lea, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800cb4b0` (50 B)

- End VA: `0x1800cb4e2`
- Instructions: 13
- Top mnemonics: `{'call': 3, 'lea': 3, 'sub': 1, 'xor': 1, 'test': 1, 'je': 1, 'int3': 1, 'nop': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800cb4b0`

---

## Cluster #205: 1 functions (0.15%, cumul 86.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cc900` (379 B)

- End VA: `0x1800cca7b`
- Instructions: 97
- Top mnemonics: `{'mov': 33, 'cmp': 10, 'sub': 5, 'lea': 5, 'jmp': 5, 'movzx': 4, 'jne': 4, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x1800cc900`

---

## Cluster #206: 1 functions (0.15%, cumul 86.36%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> cmp`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cd260` (180 B)

- End VA: `0x1800cd314`
- Instructions: 50
- Top mnemonics: `{'mov': 14, 'test': 5, 'call': 5, 'lea': 4, 'add': 4, 'sub': 3, 'jne': 3, 'ret': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800cd260`

---

## Cluster #207: 1 functions (0.15%, cumul 86.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cd320` (1229 B)

- End VA: `0x1800cd7ed`
- Instructions: 323
- Top mnemonics: `{'mov': 107, 'cmp': 37, 'add': 27, 'lea': 25, 'sub': 17, 'jbe': 10, 'nop': 8, 'movdqu': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800cd320`

---

## Cluster #208: 1 functions (0.15%, cumul 86.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800ceea0` (1937 B)

- End VA: `0x1800cf631`
- Instructions: 482
- Top mnemonics: `{'mov': 162, 'movzx': 37, 'cmp': 35, 'lea': 32, 'add': 24, 'inc': 22, 'sub': 19, 'movups': 16}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800ceea0`

---

## Cluster #209: 1 functions (0.15%, cumul 86.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800cf640` (3266 B)

- End VA: `0x1800d0302`
- Instructions: 729
- Top mnemonics: `{'mov': 367, 'add': 54, 'sub': 35, 'cmp': 35, 'lea': 33, 'and': 32, 'movzx': 26, 'inc': 24}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800cf640`

---

## Cluster #210: 1 functions (0.15%, cumul 86.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d2340` (2257 B)

- End VA: `0x1800d2c11`
- Instructions: 548
- Top mnemonics: `{'mov': 195, 'lea': 43, 'movzx': 37, 'cmp': 30, 'sub': 29, 'add': 23, 'and': 20, 'inc': 20}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800d2340`

---

## Cluster #211: 1 functions (0.15%, cumul 87.08%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jg -> mov`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d4a00` (734 B)

- End VA: `0x1800d4cde`
- Instructions: 208
- Top mnemonics: `{'mov': 89, 'test': 16, 'add': 15, 'sub': 13, 'jne': 13, 'call': 13, 'ret': 13, 'cmp': 12}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800d4a00`

---

## Cluster #212: 1 functions (0.15%, cumul 87.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800d4ce0` (1364 B)

- End VA: `0x1800d5234`
- Instructions: 324
- Top mnemonics: `{'mov': 125, 'cmp': 29, 'call': 16, 'lea': 15, 'jmp': 15, 'sub': 12, 'add': 10, 'test': 10}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800d4ce0`

---

## Cluster #213: 1 functions (0.15%, cumul 87.37%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1800d5240` (45 B)

- End VA: `0x1800d526d`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'push': 3, 'pop': 3, 'xor': 2, 'sub': 1, 'test': 1, 'jne': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800d5240`

---

## Cluster #214: 1 functions (0.15%, cumul 87.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800d526d` (286 B)

- End VA: `0x1800d538b`
- Instructions: 74
- Top mnemonics: `{'mov': 18, 'cmp': 11, 'add': 6, 'lea': 5, 'jg': 5, 'and': 4, 'movsxd': 3, 'movzx': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800d526d`

---

## Cluster #215: 1 functions (0.15%, cumul 87.66%)

- **Size bucket**: ?
- **Prologue**: `test -> js -> lea -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800d538b` (476 B)

- End VA: `0x1800d5567`
- Instructions: 123
- Top mnemonics: `{'mov': 24, 'cmp': 17, 'add': 17, 'inc': 11, 'movzx': 8, 'shl': 7, 'jg': 6, 'lea': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800d538b`

---

## Cluster #216: 1 functions (0.15%, cumul 87.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800da8a0` (557 B)

- End VA: `0x1800daacd`
- Instructions: 149
- Top mnemonics: `{'mov': 58, 'lea': 11, 'movups': 9, 'movaps': 9, 'jne': 9, 'cmp': 8, 'call': 6, 'push': 5}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800da8a0`

---

## Cluster #217: 1 functions (0.15%, cumul 87.95%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> mov -> xor`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dbbe0` (78 B)

- End VA: `0x1800dbc2e`
- Instructions: 19
- Top mnemonics: `{'mov': 6, 'sub': 2, 'lea': 2, 'cmp': 2, 'xor': 1, 'cmovb': 1, 'jae': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x1800dbbe0`

---

## Cluster #218: 1 functions (0.15%, cumul 88.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `shr, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x1800dbc40` (304 B)

- End VA: `0x1800dbd70`
- Instructions: 75
- Top mnemonics: `{'mov': 31, 'shr': 7, 'test': 6, 'jne': 4, 'push': 3, 'sar': 3, 'nop': 3, 'movabs': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfffffffffffff, 0x7fffffffffffffff, 0x8000000000000`
- Callers: 3

### All 1 VAs in cluster:

`0x1800dbc40`

---

## Cluster #219: 1 functions (0.15%, cumul 88.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> test`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x1800dbd70` (7 B)

- End VA: `0x1800dbd77`
- Instructions: 2
- Top mnemonics: `{'mov': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dbd70`

---

## Cluster #220: 1 functions (0.15%, cumul 88.39%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> jns -> imul`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `je`

### Representative function: `0x1800dbd77` (676 B)

- End VA: `0x1800dc01b`
- Instructions: 175
- Top mnemonics: `{'mov': 38, 'cmp': 17, 'lea': 9, 'imul': 9, 'add': 9, 'je': 7, 'sub': 6, 'test': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xde0b6b3a7640000, 0x20c49ba5e353f7cf, 0x55e63b88c230e77f`
- Callers: 0

### All 1 VAs in cluster:

`0x1800dbd77`

---

## Cluster #221: 1 functions (0.15%, cumul 88.53%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> inc -> dec`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800dc01b` (28 B)

- End VA: `0x1800dc037`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'cmp': 1, 'jne': 1, 'inc': 1, 'dec': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dc01b`

---

## Cluster #222: 1 functions (0.15%, cumul 88.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> add`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dc037` (22 B)

- End VA: `0x1800dc04d`
- Instructions: 8
- Top mnemonics: `{'mov': 3, 'pop': 3, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dc037`

---

## Cluster #223: 1 functions (0.15%, cumul 88.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `nop`

### Representative function: `0x1800dc060` (7460 B)

- End VA: `0x1800ddd84`
- Instructions: 1959
- Top mnemonics: `{'mov': 606, 'test': 139, 'add': 121, 'lea': 120, 'cmp': 107, 'je': 102, 'sub': 87, 'jmp': 81}`
- Direct calls: 13
- Indirect calls: 10
- IAT refs: []
- String refs (12):
  - `0x1800dc3ec` -> `0x180100608`: `A:null`
  - `0x1800dc4ea` -> `0x1821d07f8`: `A:0123456789ABCDEFXP`
  - `0x1800dc4f3` -> `0x1821d07e0`: `A:0123456789abcdefxp`
  - `0x1800dc7c5` -> `0x1821d07f8`: `A:0123456789ABCDEFXP`
  - `0x1800dc7ce` -> `0x1821d07e0`: `A:0123456789abcdefxp`
  - `0x1800dc905` -> `0x1821d07f8`: `A:0123456789ABCDEFXP`
  - `0x1800dc90e` -> `0x1821d07e0`: `A:0123456789abcdefxp`
  - `0x1800dcb3a` -> `0x1821d07f8`: `A:0123456789ABCDEFXP`
- Hot constants: `0xfffffffffffff, 0x10000000000000, 0x800000000000000, 0xabcc77118461cefd`
- Callers: 2
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x1800dc060`

---

## Cluster #224: 1 functions (0.15%, cumul 88.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dde20` (215 B)

- End VA: `0x1800ddef7`
- Instructions: 61
- Top mnemonics: `{'mov': 26, 'lea': 6, 'test': 5, 'je': 4, 'cmp': 3, 'sub': 2, 'movsxd': 2, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800dde20`

---

## Cluster #225: 1 functions (0.15%, cumul 89.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800ddf00` (202 B)

- End VA: `0x1800ddfca`
- Instructions: 60
- Top mnemonics: `{'mov': 21, 'lea': 6, 'test': 5, 'je': 4, 'push': 3, 'cmp': 3, 'pop': 3, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800ddf00`

---

## Cluster #226: 1 functions (0.15%, cumul 89.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800ddfe0` (484 B)

- End VA: `0x1800de1c4`
- Instructions: 118
- Top mnemonics: `{'mov': 58, 'shr': 21, 'movzx': 8, 'movaps': 7, 'mulsd': 5, 'movsd': 3, 'subsd': 3, 'addsd': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800ddfe0`

---

## Cluster #227: 1 functions (0.15%, cumul 89.40%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movaps -> neg`
- **Top mnemonics**: `movzx, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800de1c4` (847 B)

- End VA: `0x1800de513`
- Instructions: 200
- Top mnemonics: `{'mov': 89, 'shr': 34, 'movzx': 16, 'movaps': 13, 'mulsd': 8, 'subsd': 5, 'addsd': 5, 'test': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800de1c4`

---

## Cluster #228: 1 functions (0.15%, cumul 89.55%)

- **Size bucket**: ?
- **Prologue**: `movaps -> cmp -> mov -> cmovg`
- **Top mnemonics**: `movaps, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movaps`

### Representative function: `0x1800de513` (912 B)

- End VA: `0x1800de8a3`
- Instructions: 225
- Top mnemonics: `{'mov': 105, 'shr': 42, 'movaps': 16, 'movzx': 16, 'mulsd': 11, 'subsd': 8, 'addsd': 8, 'movsd': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800de513`

---

## Cluster #229: 1 functions (0.15%, cumul 89.70%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> movsxd -> movaps`
- **Top mnemonics**: `movaps, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movaps`

### Representative function: `0x1800de8a3` (494 B)

- End VA: `0x1800dea91`
- Instructions: 119
- Top mnemonics: `{'mov': 52, 'shr': 21, 'movaps': 11, 'movzx': 8, 'mulsd': 7, 'addsd': 6, 'subsd': 5, 'movsd': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800de8a3`

---

## Cluster #230: 1 functions (0.15%, cumul 89.84%)

- **Size bucket**: ?
- **Prologue**: `movaps -> addsd -> movsd -> subsd`
- **Top mnemonics**: `movaps, movsd, subsd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dea91` (51 B)

- End VA: `0x1800deac4`
- Instructions: 12
- Top mnemonics: `{'movaps': 3, 'movsd': 2, 'subsd': 2, 'addsd': 1, 'mov': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800dea91`

---

## Cluster #231: 1 functions (0.15%, cumul 89.99%)

- **Size bucket**: ?
- **Prologue**: `sub -> mov -> xor -> xor`
- **Top mnemonics**: `sub, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x1800deae0` (27 B)

- End VA: `0x1800deafb`
- Instructions: 6
- Top mnemonics: `{'xor': 2, 'sub': 1, 'mov': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800deae0`

---

## Cluster #232: 1 functions (0.15%, cumul 90.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1800deafb` (7 B)

- End VA: `0x1800deb02`
- Instructions: 2
- Top mnemonics: `{'mov': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800deafb`

---

## Cluster #233: 1 functions (0.15%, cumul 90.28%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> cpuid -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x1800deb02` (332 B)

- End VA: `0x1800dec4e`
- Instructions: 92
- Top mnemonics: `{'mov': 23, 'cmp': 11, 'jne': 8, 'and': 8, 'or': 6, 'test': 5, 'xor': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800deb02`

---

## Cluster #234: 1 functions (0.15%, cumul 90.42%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> cpuid -> mov`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jae`

### Representative function: `0x1800dec4e` (148 B)

- End VA: `0x1800dece2`
- Instructions: 39
- Top mnemonics: `{'mov': 9, 'test': 4, 'cmp': 4, 'bts': 4, 'je': 3, 'jne': 3, 'bt': 2, 'and': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800dec4e`

---

## Cluster #235: 1 functions (0.15%, cumul 90.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> cmp -> je`
- **Top mnemonics**: `and, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dece2` (36 B)

- End VA: `0x1800ded06`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'and': 1, 'cmp': 1, 'je': 1, 'btr': 1, 'or': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dece2`

---

## Cluster #236: 1 functions (0.15%, cumul 90.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `shl, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1800ded20` (115 B)

- End VA: `0x1800ded93`
- Instructions: 34
- Top mnemonics: `{'mov': 15, 'shl': 2, 'sub': 2, 'lea': 2, 'cmp': 2, 'jb': 2, 'xor': 2, 'movzx': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800ded20`

---

## Cluster #237: 1 functions (0.15%, cumul 90.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800ded93` (83 B)

- End VA: `0x1800dede6`
- Instructions: 26
- Top mnemonics: `{'mov': 9, 'add': 5, 'shl': 3, 'cmp': 2, 'jae': 1, 'nop': 1, 'movzx': 1, 'inc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800ded93`

---

## Cluster #238: 1 functions (0.15%, cumul 91.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dede6` (21 B)

- End VA: `0x1800dedfb`
- Instructions: 6
- Top mnemonics: `{'mov': 4, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dede6`

---

## Cluster #239: 1 functions (0.15%, cumul 91.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> shl -> add -> jmp`
- **Top mnemonics**: `add, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800dedfb` (11 B)

- End VA: `0x1800dee06`
- Instructions: 4
- Top mnemonics: `{'mov': 1, 'shl': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800dedfb`

---

## Cluster #240: 1 functions (0.15%, cumul 91.29%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dee10` (41 B)

- End VA: `0x1800dee39`
- Instructions: 12
- Top mnemonics: `{'mov': 5, 'push': 1, 'sub': 1, 'lea': 1, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800dee10`

---

## Cluster #241: 1 functions (0.15%, cumul 91.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> sub`
- **Top mnemonics**: `movaps, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movdqa`

### Representative function: `0x1800dee40` (75 B)

- End VA: `0x1800dee8b`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'movdqa': 4, 'movaps': 3, 'push': 1, 'sub': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xaaaaaaaaaaaaaaab`
- Callers: 1

### All 1 VAs in cluster:

`0x1800dee40`

---

## Cluster #242: 1 functions (0.15%, cumul 91.58%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movd -> and`
- **Top mnemonics**: `movdqa, orps, paddd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x1800dee8b` (1598 B)

- End VA: `0x1800df4c9`
- Instructions: 349
- Top mnemonics: `{'movdqa': 61, 'paddd': 37, 'orps': 36, 'psubd': 25, 'psrld': 24, 'pslld': 24, 'xorps': 24, 'pshuflw': 12}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800dee8b`

---

## Cluster #243: 1 functions (0.15%, cumul 91.73%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> call -> mov`
- **Top mnemonics**: `rol, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800df4c9` (895 B)

- End VA: `0x1800df848`
- Instructions: 243
- Top mnemonics: `{'mov': 33, 'sub': 25, 'rol': 25, 'xor': 25, 'movdqa': 21, 'lea': 17, 'add': 13, 'movd': 12}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800df4c9`

---

## Cluster #244: 1 functions (0.15%, cumul 91.87%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800df860` (471 B)

- End VA: `0x1800dfa37`
- Instructions: 130
- Top mnemonics: `{'mov': 19, 'cmp': 18, 'add': 10, 'lea': 9, 'sub': 8, 'and': 7, 'jg': 6, 'pop': 6}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x1800df860`

---

## Cluster #245: 1 functions (0.15%, cumul 92.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800dfa40` (421 B)

- End VA: `0x1800dfbe5`
- Instructions: 113
- Top mnemonics: `{'mov': 41, 'cmp': 16, 'sub': 6, 'call': 6, 'jmp': 5, 'jne': 5, 'lea': 4, 'and': 4}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 22

### All 1 VAs in cluster:

`0x1800dfa40`

---

## Cluster #246: 1 functions (0.15%, cumul 92.16%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> xorps -> cvtsi2ss`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800dfed0` (173 B)

- End VA: `0x1800dff7d`
- Instructions: 37
- Top mnemonics: `{'addss': 11, 'movaps': 9, 'mulss': 9, 'xorps': 3, 'cvtsi2ss': 2, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800dfed0`

---

## Cluster #247: 1 functions (0.15%, cumul 92.31%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> xorps -> movaps`
- **Top mnemonics**: `addss, movaps, mulss`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e0150` (261 B)

- End VA: `0x1800e0255`
- Instructions: 51
- Top mnemonics: `{'addss': 15, 'movaps': 14, 'mulss': 13, 'xorps': 3, 'cvtsi2ss': 3, 'sub': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e0150`

---

## Cluster #248: 1 functions (0.15%, cumul 92.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e0940` (683 B)

- End VA: `0x1800e0beb`
- Instructions: 186
- Top mnemonics: `{'mov': 49, 'add': 20, 'sub': 15, 'lea': 15, 'cmp': 12, 'and': 8, 'shr': 8, 'push': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e0940`

---

## Cluster #249: 1 functions (0.15%, cumul 92.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `add, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e0c00` (1141 B)

- End VA: `0x1800e1075`
- Instructions: 280
- Top mnemonics: `{'mov': 100, 'sub': 20, 'add': 19, 'movzx': 19, 'and': 18, 'cmp': 15, 'lea': 12, 'rol': 12}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x808080808080, 0xfffffdfdfdfdfdfd, 0xffffefefefefefef, 0x808080808080, 0xfffffdfdfdfdfdfd`
- Callers: 1

### All 1 VAs in cluster:

`0x1800e0c00`

---

## Cluster #250: 1 functions (0.15%, cumul 92.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e1080` (550 B)

- End VA: `0x1800e12a6`
- Instructions: 152
- Top mnemonics: `{'mov': 51, 'sub': 15, 'cmp': 8, 'lea': 8, 'add': 8, 'shr': 6, 'and': 6, 'push': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e1080`

---

## Cluster #251: 1 functions (0.15%, cumul 92.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `shr, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e12c0` (1135 B)

- End VA: `0x1800e172f`
- Instructions: 285
- Top mnemonics: `{'mov': 123, 'shr': 26, 'sub': 20, 'and': 18, 'add': 16, 'movzx': 12, 'rol': 12, 'lea': 11}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x808080808080, 0xffff979797979797, 0xffffd7d7d7d7d7d7, 0x808080808080, 0xffffd7d7d7d7d7d7`
- Callers: 1

### All 1 VAs in cluster:

`0x1800e12c0`

---

## Cluster #252: 1 functions (0.15%, cumul 93.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e1e20` (149 B)

- End VA: `0x1800e1eb5`
- Instructions: 46
- Top mnemonics: `{'mov': 15, 'push': 6, 'pop': 6, 'sub': 4, 'add': 4, 'cqo': 2, 'and': 2, 'sar': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e1e20`

---

## Cluster #253: 1 functions (0.15%, cumul 93.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> sub -> mov`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e1eb5` (997 B)

- End VA: `0x1800e229a`
- Instructions: 253
- Top mnemonics: `{'mov': 74, 'sub': 40, 'lea': 22, 'add': 18, 'cmp': 15, 'shr': 12, 'sar': 9, 'or': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8000000000000, 0x8000000000000, 0x8000000000000, 0x8000000000000, 0x8000000000000`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e1eb5`

---

## Cluster #254: 1 functions (0.15%, cumul 93.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> sub -> cqo -> and`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e229a` (91 B)

- End VA: `0x1800e22f5`
- Instructions: 29
- Top mnemonics: `{'mov': 4, 'sub': 4, 'cmp': 4, 'add': 3, 'sar': 3, 'cqo': 2, 'and': 2, 'jmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e229a`

---

## Cluster #255: 1 functions (0.15%, cumul 93.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e34e0` (372 B)

- End VA: `0x1800e3654`
- Instructions: 92
- Top mnemonics: `{'mov': 38, 'lea': 9, 'push': 5, 'cmp': 5, 'pop': 5, 'test': 4, 'sub': 3, 'je': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e34e0`

---

## Cluster #256: 1 functions (0.15%, cumul 93.61%)

- **Size bucket**: ?
- **Prologue**: `push -> sub -> movaps -> xor`
- **Top mnemonics**: `movaps, push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x1800e3660` (15 B)

- End VA: `0x1800e366f`
- Instructions: 4
- Top mnemonics: `{'push': 1, 'sub': 1, 'movaps': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e3660`

---

## Cluster #257: 1 functions (0.15%, cumul 93.76%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> movd -> mov`
- **Top mnemonics**: `movd, pshufd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jl`

### Representative function: `0x1800e366f` (44 B)

- End VA: `0x1800e369b`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'movd': 2, 'pshufd': 2, 'movaps': 1, 'cmp': 1, 'jl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e366f`

---

## Cluster #258: 1 functions (0.15%, cumul 93.90%)

- **Size bucket**: ?
- **Prologue**: `movaps -> lea -> movaps -> mov`
- **Top mnemonics**: `movaps, movdqa, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movaps`

### Representative function: `0x1800e369b` (331 B)

- End VA: `0x1800e37e6`
- Instructions: 69
- Top mnemonics: `{'movdqu': 9, 'movaps': 8, 'movdqa': 8, 'pmuludq': 8, 'pshufd': 8, 'psrldq': 5, 'punpckldq': 4, 'psubd': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e369b`

---

## Cluster #259: 1 functions (0.15%, cumul 94.05%)

- **Size bucket**: ?
- **Prologue**: `movaps -> mov -> sub -> cmp`
- **Top mnemonics**: `movaps, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jge`

### Representative function: `0x1800e37e6` (21 B)

- End VA: `0x1800e37fb`
- Instructions: 5
- Top mnemonics: `{'movaps': 1, 'mov': 1, 'sub': 1, 'cmp': 1, 'jge': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e37e6`

---

## Cluster #260: 1 functions (0.15%, cumul 94.19%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jb`
- **Top mnemonics**: `lea, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e37fb` (282 B)

- End VA: `0x1800e3915`
- Instructions: 66
- Top mnemonics: `{'lea': 10, 'movdqu': 8, 'mov': 7, 'cmp': 7, 'pmovzxbd': 4, 'pmulld': 4, 'psubd': 4, 'jl': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e37fb`

---

## Cluster #261: 1 functions (0.15%, cumul 94.34%)

- **Size bucket**: ?
- **Prologue**: `movaps -> add -> pop -> ret`
- **Top mnemonics**: `add, movaps, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e3915` (12 B)

- End VA: `0x1800e3921`
- Instructions: 4
- Top mnemonics: `{'movaps': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e3915`

---

## Cluster #262: 1 functions (0.15%, cumul 94.48%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> lea`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x1800e3940` (10 B)

- End VA: `0x1800e394a`
- Instructions: 4
- Top mnemonics: `{'push': 3, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e3940`

---

## Cluster #263: 1 functions (0.15%, cumul 94.63%)

- **Size bucket**: ?
- **Prologue**: `mov -> cdqe -> xor -> mov`
- **Top mnemonics**: `lea, movdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movsxd`

### Representative function: `0x1800e394a` (161 B)

- End VA: `0x1800e39eb`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'lea': 4, 'movdqu': 4, 'sub': 3, 'nop': 2, 'cmp': 2, 'movsxd': 2, 'cdqe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e394a`

---

## Cluster #264: 1 functions (0.15%, cumul 94.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> lea -> lea`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x1800e39eb` (44 B)

- End VA: `0x1800e3a17`
- Instructions: 10
- Top mnemonics: `{'lea': 5, 'cmp': 2, 'mov': 1, 'ja': 1, 'jae': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e39eb`

---

## Cluster #265: 1 functions (0.15%, cumul 94.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movq, punpcklbw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e3a17` (391 B)

- End VA: `0x1800e3b9e`
- Instructions: 96
- Top mnemonics: `{'mov': 10, 'punpcklbw': 10, 'movq': 9, 'lea': 8, 'cmp': 6, 'sub': 6, 'add': 5, 'psllw': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e3a17`

---

## Cluster #266: 1 functions (0.15%, cumul 95.07%)

- **Size bucket**: ?
- **Prologue**: `mov`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e3b9e` (5 B)

- End VA: `0x1800e3ba3`
- Instructions: 1
- Top mnemonics: `{'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e3b9e`

---

## Cluster #267: 1 functions (0.15%, cumul 95.21%)

- **Size bucket**: ?
- **Prologue**: `movsxd -> mov -> movsxd -> cmp`
- **Top mnemonics**: `cmp, movsxd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jge`

### Representative function: `0x1800e3ba3` (16 B)

- End VA: `0x1800e3bb3`
- Instructions: 5
- Top mnemonics: `{'movsxd': 2, 'mov': 1, 'cmp': 1, 'jge': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e3ba3`

---

## Cluster #268: 1 functions (0.15%, cumul 95.36%)

- **Size bucket**: ?
- **Prologue**: `sub -> lea -> sub -> lea`
- **Top mnemonics**: `lea, pop, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e3bb3` (56 B)

- End VA: `0x1800e3beb`
- Instructions: 17
- Top mnemonics: `{'lea': 4, 'sub': 3, 'pop': 3, 'movzx': 2, 'shl': 1, 'or': 1, 'mov': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e3bb3`

---

## Cluster #269: 1 functions (0.15%, cumul 95.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e3c00` (1435 B)

- End VA: `0x1800e419b`
- Instructions: 361
- Top mnemonics: `{'mov': 116, 'lea': 32, 'test': 27, 'sub': 17, 'jmp': 17, 'movzx': 15, 'call': 15, 'xor': 13}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e3c00`

---

## Cluster #270: 1 functions (0.15%, cumul 95.65%)

- **Size bucket**: ?
- **Prologue**: `sub -> movaps -> lea -> movaps`
- **Top mnemonics**: `movdqa, movq, punpcklwd`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e41a0` (536 B)

- End VA: `0x1800e43b8`
- Instructions: 96
- Top mnemonics: `{'movq': 16, 'movdqa': 12, 'punpcklwd': 12, 'punpckhwd': 12, 'movaps': 10, 'punpcklbw': 8, 'movdqu': 8, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800e41a0`

---

## Cluster #271: 1 functions (0.15%, cumul 95.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movzx, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e43c0` (1116 B)

- End VA: `0x1800e481c`
- Instructions: 300
- Top mnemonics: `{'mov': 98, 'sub': 26, 'movzx': 24, 'cmp': 19, 'shr': 18, 'lea': 15, 'and': 15, 'or': 11}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e43c0`

---

## Cluster #272: 1 functions (0.15%, cumul 95.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e49e0` (2242 B)

- End VA: `0x1800e52a2`
- Instructions: 633
- Top mnemonics: `{'mov': 103, 'lea': 57, 'jmp': 50, 'shl': 45, 'test': 44, 'xor': 44, 'movzx': 41, 'jle': 40}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x100000000000000, 0x100000000000000, 0x7fffffffffffff`
- Callers: 1

### All 1 VAs in cluster:

`0x1800e49e0`

---

## Cluster #273: 1 functions (0.15%, cumul 96.08%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e52c0` (326 B)

- End VA: `0x1800e5406`
- Instructions: 90
- Top mnemonics: `{'mov': 36, 'lea': 9, 'sub': 7, 'cmp': 6, 'push': 5, 'shr': 4, 'add': 3, 'inc': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e52c0`

---

## Cluster #274: 1 functions (0.15%, cumul 96.23%)

- **Size bucket**: ?
- **Prologue**: `movaps -> sub -> movaps -> movaps`
- **Top mnemonics**: `jmp, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x1800e5406` (582 B)

- End VA: `0x1800e564c`
- Instructions: 144
- Top mnemonics: `{'mov': 19, 'movdqa': 13, 'jmp': 9, 'shl': 9, 'lea': 9, 'movaps': 8, 'test': 8, 'jle': 8}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e5406`

---

## Cluster #275: 1 functions (0.15%, cumul 96.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> lea`
- **Top mnemonics**: `inc, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e564c` (149 B)

- End VA: `0x1800e56e1`
- Instructions: 41
- Top mnemonics: `{'mov': 12, 'pop': 5, 'inc': 4, 'lea': 3, 'movzx': 3, 'movdqu': 1, 'call': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e564c`

---

## Cluster #276: 1 functions (0.15%, cumul 96.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jl`

### Representative function: `0x1800e5700` (561 B)

- End VA: `0x1800e5931`
- Instructions: 146
- Top mnemonics: `{'mov': 33, 'lea': 17, 'test': 9, 'sub': 8, 'movzx': 8, 'shl': 8, 'jle': 8, 'jmp': 7}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e5700`

---

## Cluster #277: 1 functions (0.15%, cumul 96.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> mov`
- **Top mnemonics**: `and, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jns`

### Representative function: `0x1800e5931` (317 B)

- End VA: `0x1800e5a6e`
- Instructions: 79
- Top mnemonics: `{'mov': 41, 'lea': 7, 'and': 7, 'add': 5, 'shr': 5, 'sub': 3, 'call': 2, 'sar': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e5931`

---

## Cluster #278: 1 functions (0.15%, cumul 96.81%)

- **Size bucket**: ?
- **Prologue**: `bt -> jae -> call -> jmp`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e5a6e` (123 B)

- End VA: `0x1800e5ae9`
- Instructions: 39
- Top mnemonics: `{'pop': 12, 'call': 6, 'mov': 4, 'jmp': 3, 'test': 2, 'add': 2, 'ret': 2, 'bt': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e5a6e`

---

## Cluster #279: 1 functions (0.15%, cumul 96.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `movzx, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e5b00` (1240 B)

- End VA: `0x1800e5fd8`
- Instructions: 326
- Top mnemonics: `{'mov': 112, 'movzx': 30, 'sub': 26, 'shr': 20, 'add': 17, 'or': 16, 'cmp': 15, 'lea': 14}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e5b00`

---

## Cluster #280: 1 functions (0.15%, cumul 97.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `add, movdqu`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e5fe0` (2213 B)

- End VA: `0x1800e6885`
- Instructions: 552
- Top mnemonics: `{'movdqu': 104, 'mov': 92, 'add': 45, 'lea': 44, 'cmp': 40, 'sub': 25, 'movzx': 16, 'and': 16}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e5fe0`

---

## Cluster #281: 1 functions (0.15%, cumul 97.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `movzx, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e68a0` (289 B)

- End VA: `0x1800e69c1`
- Instructions: 83
- Top mnemonics: `{'mov': 28, 'movzx': 5, 'pop': 4, 'and': 4, 'test': 3, 'lea': 3, 'cmp': 3, 'jae': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800e68a0`

---

## Cluster #282: 1 functions (0.15%, cumul 97.39%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x1800e69e0` (118 B)

- End VA: `0x1800e6a56`
- Instructions: 32
- Top mnemonics: `{'mov': 12, 'push': 5, 'cmp': 3, 'sub': 2, 'movsxd': 1, 'ja': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e69e0`

---

## Cluster #283: 1 functions (0.15%, cumul 97.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> cmovl`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x1800e6a56` (612 B)

- End VA: `0x1800e6cba`
- Instructions: 163
- Top mnemonics: `{'mov': 44, 'lea': 16, 'add': 12, 'sub': 10, 'xor': 10, 'cmp': 10, 'shl': 9, 'and': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0xfff00000fff, 0x707070707070707, 0x3f003f003f003f, 0xff000000ff, 0x303030303030303`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e6a56`

---

## Cluster #284: 1 functions (0.15%, cumul 97.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> add -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e6cba` (28 B)

- End VA: `0x1800e6cd6`
- Instructions: 9
- Top mnemonics: `{'pop': 5, 'mov': 2, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e6cba`

---

## Cluster #285: 1 functions (0.15%, cumul 97.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e6ce0` (1451 B)

- End VA: `0x1800e728b`
- Instructions: 414
- Top mnemonics: `{'mov': 106, 'jmp': 33, 'lea': 31, 'movzx': 30, 'test': 29, 'shl': 29, 'jle': 24, 'or': 23}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x1800e6ce0`

---

## Cluster #286: 1 functions (0.15%, cumul 97.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> xor -> sub`
- **Top mnemonics**: `jle, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e72a0` (213 B)

- End VA: `0x1800e7375`
- Instructions: 67
- Top mnemonics: `{'mov': 11, 'test': 8, 'jle': 8, 'movzx': 8, 'jmp': 7, 'shl': 7, 'or': 7, 'lea': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e72a0`

---

## Cluster #287: 1 functions (0.15%, cumul 98.11%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `dec`

### Representative function: `0x1800e73e0` (268 B)

- End VA: `0x1800e74ec`
- Instructions: 73
- Top mnemonics: `{'mov': 25, 'lea': 12, 'push': 7, 'cmp': 5, 'add': 4, 'cmovbe': 3, 'sub': 2, 'movsxd': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e73e0`

---

## Cluster #288: 1 functions (0.15%, cumul 98.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> nop -> mov`
- **Top mnemonics**: `shl, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e74ec` (579 B)

- End VA: `0x1800e772f`
- Instructions: 147
- Top mnemonics: `{'mov': 45, 'shl': 10, 'sub': 10, 'movzx': 9, 'add': 9, 'nop': 7, 'lea': 7, 'shr': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e74ec`

---

## Cluster #289: 1 functions (0.15%, cumul 98.40%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> pop -> pop`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e772f` (15 B)

- End VA: `0x1800e773e`
- Instructions: 9
- Top mnemonics: `{'pop': 7, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e772f`

---

## Cluster #290: 1 functions (0.15%, cumul 98.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e7740` (3316 B)

- End VA: `0x1800e8434`
- Instructions: 910
- Top mnemonics: `{'mov': 257, 'lea': 74, 'jmp': 65, 'shl': 59, 'test': 55, 'movzx': 54, 'jle': 50, 'or': 50}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e7740`

---

## Cluster #291: 1 functions (0.15%, cumul 98.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `movaps, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x1800e84a0` (145 B)

- End VA: `0x1800e8531`
- Instructions: 37
- Top mnemonics: `{'mov': 11, 'movaps': 10, 'push': 7, 'cmp': 3, 'sub': 2, 'jae': 2, 'add': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x1800e84a0`

---

## Cluster #292: 1 functions (0.15%, cumul 98.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> mov -> cmovae`
- **Top mnemonics**: `cmovae, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x1800e8531` (77 B)

- End VA: `0x1800e857e`
- Instructions: 17
- Top mnemonics: `{'mov': 7, 'lea': 4, 'cmovae': 1, 'sub': 1, 'je': 1, 'call': 1, 'xorps': 1, 'movups': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e8531`

---

## Cluster #293: 1 functions (0.15%, cumul 98.98%)

- **Size bucket**: ?
- **Prologue**: `movdqa -> movdqa -> test -> je`
- **Top mnemonics**: `movaps, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e857e` (549 B)

- End VA: `0x1800e87a3`
- Instructions: 125
- Top mnemonics: `{'movdqa': 19, 'movaps': 10, 'mov': 7, 'pop': 7, 'paddb': 6, 'pshufb': 6, 'movdqu': 5, 'lea': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x1800e857e`

---

## Cluster #294: 1 functions (0.15%, cumul 99.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> neg -> test -> je`
- **Top mnemonics**: `je, lea, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e87c0` (168 B)

- End VA: `0x1800e8868`
- Instructions: 57
- Top mnemonics: `{'test': 11, 'je': 10, 'lea': 8, 'ret': 8, 'mov': 5, 'shr': 3, 'jne': 2, 'movabs': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x7efefefefefefeff, 0x8101010101010100`
- Callers: 75

### All 1 VAs in cluster:

`0x1800e87c0`

---

## Cluster #295: 1 functions (0.15%, cumul 99.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `push, rep stosb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e8890` (16 B)

- End VA: `0x1800e88a0`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'push': 1, 'rep stosb': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x1800e8890`

---

## Cluster #296: 1 functions (0.15%, cumul 99.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> movzx`
- **Top mnemonics**: `cmp, vmovntdq`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e88a0` (904 B)

- End VA: `0x1800e8c28`
- Instructions: 176
- Top mnemonics: `{'mov': 31, 'vmovntdq': 15, 'cmp': 12, 'ret': 12, 'movdqu': 11, 'vmovdqu': 11, 'add': 10, 'sub': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x101010101010101`
- Callers: 959

### All 1 VAs in cluster:

`0x1800e88a0`

---

## Cluster #297: 1 functions (0.15%, cumul 99.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> cmp -> ja`
- **Top mnemonics**: `movdqu, vmovdqu`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e8c60` (1645 B)

- End VA: `0x1800e92cd`
- Instructions: 342
- Top mnemonics: `{'mov': 62, 'vmovdqu': 43, 'movdqu': 30, 'ret': 21, 'movups': 17, 'cmp': 16, 'movzx': 16, 'sub': 15}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 503

### All 1 VAs in cluster:

`0x1800e8c60`

---

## Cluster #298: 1 functions (0.15%, cumul 99.71%)

- **Size bucket**: ?
- **Prologue**: `movzx -> imul -> movd -> pshufd`
- **Top mnemonics**: `cmp, je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e92e0` (144 B)

- End VA: `0x1800e9370`
- Instructions: 45
- Top mnemonics: `{'cmp': 5, 'je': 4, 'sub': 4, 'add': 4, 'jne': 4, 'jb': 2, 'inc': 2, 'movdqa': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x1800e92e0`

---

## Cluster #299: 1 functions (0.15%, cumul 99.85%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jb -> test`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e9380` (199 B)

- End VA: `0x1800e9447`
- Instructions: 69
- Top mnemonics: `{'jne': 12, 'mov': 10, 'cmp': 9, 'add': 5, 'je': 4, 'dec': 4, 'sbb': 4, 'test': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 29

### All 1 VAs in cluster:

`0x1800e9380`

---

## Cluster #300: 1 functions (0.15%, cumul 100.00%)

- **Size bucket**: ?
- **Prologue**: `sub -> test -> je -> movzx`
- **Top mnemonics**: `cmp, je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x1800e9460` (103 B)

- End VA: `0x1800e94c7`
- Instructions: 31
- Top mnemonics: `{'test': 4, 'je': 3, 'cmp': 3, 'jne': 3, 'movabs': 2, 'lea': 2, 'and': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x8080808080808080, 0xfefefefefefefeff`
- Callers: 0

### All 1 VAs in cluster:

`0x1800e9460`

---

