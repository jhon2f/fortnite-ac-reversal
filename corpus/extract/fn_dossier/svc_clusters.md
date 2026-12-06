# svc — function cluster dossier

**2730 functions analyzed, grouped into 1522 behavioral clusters.**

Clustering key = (size bucket, first-4-mnemonic prologue, top-3 non-trivial mnemonics, call-pattern bucket, terminal).

---

## Cluster #1: 37 functions (1.36%, cumul 1.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44dd6e` (152 B)

- End VA: `0x44de06`
- Instructions: 49
- Top mnemonics: `{'mov': 17, 'call': 11, 'push': 6, 'lea': 3, 'pop': 3, 'test': 2, 'je': 2, 'jne': 1}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 14

### All 37 VAs in cluster:

`0x44dd6e, 0x44e963, 0x44f821, 0x44fb2e, 0x44fca5, 0x46cee3, 0x46dc2a, 0x46deee, 0x46e152, 0x46e286, 0x46f178, 0x46fb3c, 0x46feb5, 0x46ffc3, 0x470efe, 0x470f96, 0x47102e, 0x471b23, 0x472779, 0x4729fe, 0x472c32, 0x472d56, 0x473c48, 0x474717, 0x4749f5, 0x474b03, 0x47596e, 0x475ac2, 0x475b5a, 0x479572, 0x479696, 0x47a633, 0x47b0b4, 0x47b375, 0x47b483, 0x47c27e, 0x47c602`

---

## Cluster #2: 34 functions (1.25%, cumul 2.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48b203` (116 B)

- End VA: `0x48b277`
- Instructions: 53
- Top mnemonics: `{'mov': 19, 'push': 13, 'pop': 6, 'je': 3, 'test': 2, 'movzx': 2, 'lea': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 34 VAs in cluster:

`0x48b203, 0x48a393, 0x4a4750, 0x4a142e, 0x48d6f1, 0x4a9ced, 0x4ad44f, 0x4a4160, 0x4a1ead, 0x486765, 0x49da00, 0x4a81d7, 0x4a9902, 0x49235b, 0x49ad25, 0x4a443f, 0x493ad7, 0x4959ee, 0x488c22, 0x49f456, 0x49f483, 0x495bed, 0x48928d, 0x4863f7, 0x4920ea, 0x49210b, 0x49212c, 0x49214d, 0x4a80a6, 0x4892b1, 0x4923fa, 0x4946c6, 0x49b39b, 0x49ce7c`

---

## Cluster #3: 34 functions (1.25%, cumul 3.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x499cd9` (268 B)

- End VA: `0x499de5`
- Instructions: 105
- Top mnemonics: `{'mov': 27, 'push': 19, 'lea': 8, 'cmp': 6, 'je': 6, 'jne': 4, 'call': 4, 'add': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 34 VAs in cluster:

`0x499cd9, 0x4a2955, 0x4a22db, 0x4a28cc, 0x4a8836, 0x493b06, 0x491218, 0x49932c, 0x48900f, 0x488f0b, 0x488f4c, 0x488f8d, 0x488fce, 0x4a6bf6, 0x4a6c36, 0x4985b2, 0x4985f1, 0x4a944c, 0x4a9169, 0x495400, 0x49543a, 0x49ae70, 0x49bac8, 0x4a2a1c, 0x4a2bf1, 0x497aa8, 0x4a2bba, 0x4ad281, 0x499e98, 0x499b10, 0x499ca5, 0x4991ab, 0x49a719, 0x4a8632`

---

## Cluster #4: 30 functions (1.10%, cumul 4.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46df86` (165 B)

- End VA: `0x46e02b`
- Instructions: 54
- Top mnemonics: `{'mov': 17, 'call': 8, 'push': 5, 'test': 4, 'je': 4, 'lea': 4, 'xor': 3, 'cmp': 2}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 30 VAs in cluster:

`0x46df86, 0x472a96, 0x4793ad, 0x451a92, 0x46c19b, 0x475a06, 0x47c316, 0x46fe3e, 0x47497e, 0x47b2fe, 0x46ff4d, 0x474a8d, 0x47b40d, 0x46be13, 0x44f946, 0x46dd24, 0x47284a, 0x470139, 0x474bd1, 0x47b551, 0x44dba1, 0x46fbec, 0x4747af, 0x47b14c, 0x44f90d, 0x46dceb, 0x472811, 0x470103, 0x474b9b, 0x47b51b`

---

## Cluster #5: 28 functions (1.03%, cumul 5.97%)

- **Size bucket**: ?
- **Prologue**: `jmp`
- **Top mnemonics**: `jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x47754c` (10 B)

- End VA: `0x477556`
- Instructions: 1
- Top mnemonics: `{'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 28 VAs in cluster:

`0x47754c, 0x4afdea, 0x4afdf0, 0x4afdf6, 0x4afdfc, 0x4afe02, 0x4afe08, 0x4afe0e, 0x4afe14, 0x4afe1a, 0x4afe20, 0x4afe26, 0x4afe2c, 0x4afe32, 0x4afe38, 0x4afe3e, 0x4afe44, 0x4afe4a, 0x4afe50, 0x4afe56, 0x44c76c, 0x4529b8, 0x46a122, 0x46a49a, 0x483ea0, 0x48642a, 0x4958f4, 0x49590d`

---

## Cluster #6: 27 functions (0.99%, cumul 6.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x407750` (352 B)

- End VA: `0x4078b0`
- Instructions: 132
- Top mnemonics: `{'mov': 37, 'int3': 20, 'push': 14, 'add': 12, 'cmp': 8, 'call': 8, 'jb': 5, 'jmp': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 27 VAs in cluster:

`0x407750, 0x40e710, 0x404e80, 0x404d70, 0x405710, 0x4068b0, 0x423380, 0x45de70, 0x405360, 0x405940, 0x43dc80, 0x402b50, 0x482faa, 0x40a120, 0x429410, 0x440400, 0x402ac0, 0x40b280, 0x412ca0, 0x428340, 0x440770, 0x44a850, 0x4056b0, 0x454c90, 0x43d130, 0x4679e0, 0x43cd40`

---

## Cluster #7: 27 functions (0.99%, cumul 7.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40a070` (176 B)

- End VA: `0x40a120`
- Instructions: 66
- Top mnemonics: `{'mov': 21, 'int3': 13, 'push': 4, 'cmp': 4, 'pop': 4, 'add': 3, 'movups': 3, 'sub': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 27 VAs in cluster:

`0x40a070, 0x40e860, 0x4150c0, 0x40a220, 0x43ff90, 0x466be0, 0x402c20, 0x4603d0, 0x4408a0, 0x460ef0, 0x421650, 0x43e1e0, 0x44dafc, 0x443a00, 0x454b30, 0x45a1b0, 0x461870, 0x465720, 0x465750, 0x481e10, 0x41e070, 0x434a40, 0x434ae0, 0x43ebf0, 0x454570, 0x45a340, 0x49ec70`

---

## Cluster #8: 27 functions (0.99%, cumul 8.94%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45a6e0` (128 B)

- End VA: `0x45a760`
- Instructions: 61
- Top mnemonics: `{'mov': 17, 'pop': 9, 'push': 8, 'int3': 6, 'test': 4, 'je': 4, 'ret': 3, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 27 VAs in cluster:

`0x45a6e0, 0x46aae2, 0x44d46f, 0x43f5b0, 0x460d50, 0x478ad0, 0x46fad7, 0x47b051, 0x46dbc9, 0x44f7c2, 0x47899d, 0x44f7f5, 0x46dbfe, 0x46fb10, 0x47b088, 0x47c90b, 0x46dcc2, 0x44f8b9, 0x451044, 0x484020, 0x476299, 0x4789cb, 0x4789e6, 0x46c215, 0x47c390, 0x45102b, 0x47c8f2`

---

## Cluster #9: 23 functions (0.84%, cumul 9.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x41fc70` (4064 B)

- End VA: `0x420c50`
- Instructions: 8
- Top mnemonics: `{'push': 4, 'mov': 2, 'sub': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4
- **Inferred role**: very short - likely stub/thunk

### All 23 VAs in cluster:

`0x41fc70, 0x431f50, 0x42b9e0, 0x431a30, 0x417540, 0x4140a0, 0x4163d0, 0x41f560, 0x417390, 0x431da0, 0x412740, 0x4243c0, 0x412d30, 0x432870, 0x42dec0, 0x40e670, 0x40f840, 0x4199f0, 0x416be0, 0x414430, 0x4145b0, 0x4283d0, 0x417770`

---

## Cluster #10: 23 functions (0.84%, cumul 10.62%)

- **Size bucket**: ?
- **Prologue**: `(none)`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `?`

### Representative function: `0x411a80` (3264 B)

- End VA: `0x412740`
- Instructions: 0
- Top mnemonics: `{}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 23 VAs in cluster:

`0x411a80, 0x412e4f, 0x480b03, 0x432b6f, 0x41579b, 0x41c496, 0x429a39, 0x42d20a, 0x437cb2, 0x42d3fd, 0x42b3af, 0x480881, 0x419995, 0x42ea85, 0x454dcf, 0x480d22, 0x42be2f, 0x447137, 0x434308, 0x49da3f, 0x44d1bf, 0x496cf8, 0x49fea7`

---

## Cluster #11: 23 functions (0.84%, cumul 11.47%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> ret`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49575b` (10 B)

- End VA: `0x495765`
- Instructions: 4
- Top mnemonics: `{'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 23 VAs in cluster:

`0x49575b, 0x49991a, 0x49adcd, 0x486418, 0x486421, 0x49937f, 0x49ffc0, 0x4a001d, 0x4a1ea4, 0x4a6eba, 0x4a7cd7, 0x4a7f48, 0x4a9de5, 0x496337, 0x497e04, 0x4992f8, 0x49979f, 0x499993, 0x499c9d, 0x49a0c2, 0x49cfce, 0x49d140, 0x4a6dcf`

---

## Cluster #12: 19 functions (0.70%, cumul 12.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3424` (58 B)

- End VA: `0x4a345e`
- Instructions: 21
- Top mnemonics: `{'mov': 4, 'push': 3, 'call': 2, 'movabs': 1, 'sub': 1, 'cld': 1, 'test': 1, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 19 VAs in cluster:

`0x4a3424, 0x4a8600, 0x488a74, 0x4a33fd, 0x488a9b, 0x48642f, 0x487586, 0x4abd81, 0x4abda1, 0x4910be, 0x4a6c76, 0x4a6c94, 0x4a8088, 0x49a170, 0x495770, 0x49c2d6, 0x49c2ed, 0x4926b5, 0x4926cb`

---

## Cluster #13: 19 functions (0.70%, cumul 12.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49f6f6` (12 B)

- End VA: `0x49f702`
- Instructions: 5
- Top mnemonics: `{'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 19 VAs in cluster:

`0x49f6f6, 0x49f702, 0x49f70e, 0x49f71a, 0x49f84a, 0x494288, 0x495765, 0x496e8f, 0x4991a0, 0x4997e3, 0x49a77f, 0x49b830, 0x49bf36, 0x4a6fc0, 0x4a6fcb, 0x4a83b8, 0x4a8955, 0x4a8cc1, 0x4a8ccc`

---

## Cluster #14: 18 functions (0.66%, cumul 13.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45a2c0` (128 B)

- End VA: `0x45a340`
- Instructions: 63
- Top mnemonics: `{'mov': 15, 'int3': 15, 'push': 11, 'test': 4, 'pop': 4, 'cmp': 2, 'call': 2, 'add': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 18 VAs in cluster:

`0x45a2c0, 0x481e40, 0x40e2b0, 0x439a60, 0x454bf0, 0x45a270, 0x43b7f0, 0x43c930, 0x43ecd0, 0x43f5f0, 0x4480a0, 0x468450, 0x44a420, 0x454290, 0x468820, 0x47e180, 0x40e300, 0x416cf0`

---

## Cluster #15: 17 functions (0.62%, cumul 14.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4946dc` (275 B)

- End VA: `0x4947ef`
- Instructions: 106
- Top mnemonics: `{'mov': 31, 'push': 17, 'call': 8, 'xor': 5, 'add': 5, 'test': 4, 'cmp': 4, 'pop': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 17 VAs in cluster:

`0x4946dc, 0x4a0b00, 0x490372, 0x49c396, 0x49c304, 0x491558, 0x491617, 0x49c42c, 0x49c4ac, 0x4a0513, 0x4abdc1, 0x4a4dd1, 0x49cc34, 0x49ccc6, 0x49cba8, 0x49cbee, 0x49cc80`

---

## Cluster #16: 17 functions (0.62%, cumul 14.76%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> pop`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4941ea` (12 B)

- End VA: `0x4941f6`
- Instructions: 5
- Top mnemonics: `{'mov': 1, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 17 VAs in cluster:

`0x4941ea, 0x494237, 0x494918, 0x499576, 0x499622, 0x499682, 0x499e8c, 0x49babc, 0x49f330, 0x49f38a, 0x49f3f5, 0x49f44a, 0x49fe89, 0x4a192d, 0x4a1ccf, 0x4a882a, 0x4a8949`

---

## Cluster #17: 15 functions (0.55%, cumul 15.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43a090` (48 B)

- End VA: `0x43a0c0`
- Instructions: 21
- Top mnemonics: `{'int3': 9, 'mov': 7, 'push': 1, 'cmp': 1, 'cmovne': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 15 VAs in cluster:

`0x43a090, 0x43f500, 0x447d50, 0x454140, 0x469bf0, 0x43df70, 0x43f690, 0x4546c0, 0x45b980, 0x45c670, 0x45c690, 0x4628f0, 0x462910, 0x4a9bf7, 0x454280`

---

## Cluster #18: 14 functions (0.51%, cumul 15.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x402c90` (4128 B)

- End VA: `0x403cb0`
- Instructions: 1094
- Top mnemonics: `{'mov': 247, 'push': 103, 'add': 89, 'test': 79, 'lea': 75, 'cmp': 68, 'call': 57, 'je': 55}`
- Direct calls: 57
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 14 VAs in cluster:

`0x402c90, 0x4099b0, 0x408ac0, 0x421730, 0x415150, 0x4180b0, 0x406050, 0x413160, 0x406b40, 0x41a730, 0x4165a0, 0x40cd10, 0x416f30, 0x405a30`

---

## Cluster #19: 13 functions (0.48%, cumul 16.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490fbb` (259 B)

- End VA: `0x4910be`
- Instructions: 110
- Top mnemonics: `{'push': 27, 'mov': 21, 'call': 8, 'lea': 8, 'cmp': 7, 'je': 7, 'pop': 6, 'add': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 13 VAs in cluster:

`0x490fbb, 0x4a9e72, 0x490e9f, 0x4ac51e, 0x49752f, 0x48d908, 0x4a0026, 0x490de2, 0x496ef4, 0x499de5, 0x490cd8, 0x49b0b5, 0x4949c6`

---

## Cluster #20: 12 functions (0.44%, cumul 16.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a8f56` (210 B)

- End VA: `0x4a9028`
- Instructions: 84
- Top mnemonics: `{'mov': 23, 'push': 17, 'pop': 5, 'add': 5, 'call': 4, 'je': 4, 'cmp': 4, 'test': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 12 VAs in cluster:

`0x4a8f56, 0x496fb6, 0x49d148, 0x4a1cdb, 0x4991db, 0x4a59b6, 0x486375, 0x48d1b2, 0x48b8e3, 0x4a7e03, 0x4a44f1, 0x49f091`

---

## Cluster #21: 12 functions (0.44%, cumul 17.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ab662` (174 B)

- End VA: `0x4ab710`
- Instructions: 71
- Top mnemonics: `{'mov': 16, 'push': 10, 'pop': 8, 'jne': 7, 'test': 6, 'jmp': 5, 'xor': 3, 'cmp': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 12 VAs in cluster:

`0x4ab662, 0x4993ed, 0x490b7a, 0x49f4b0, 0x499b44, 0x49fead, 0x49fed9, 0x49ff05, 0x4a3f5b, 0x494a48, 0x4959b8, 0x4959d3`

---

## Cluster #22: 11 functions (0.40%, cumul 17.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x46e528` (3152 B)

- End VA: `0x46f178`
- Instructions: 837
- Top mnemonics: `{'mov': 281, 'call': 102, 'cmp': 74, 'lea': 66, 'push': 60, 'jne': 39, 'je': 36, 'test': 29}`
- Direct calls: 78
- Indirect calls: 24
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 11 VAs in cluster:

`0x46e528, 0x472ff8, 0x477f78, 0x4504bb, 0x476645, 0x477a8c, 0x45007f, 0x475c1e, 0x450d87, 0x47607e, 0x477556`

---

## Cluster #23: 11 functions (0.40%, cumul 17.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> ret`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a44d` (11 B)

- End VA: `0x46a458`
- Instructions: 2
- Top mnemonics: `{'mov': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4
- **Inferred role**: very short - likely stub/thunk

### All 11 VAs in cluster:

`0x46a44d, 0x4838e2, 0x48393e, 0x483944, 0x488dec, 0x488e19, 0x4923ee, 0x4923f4, 0x49fe95, 0x49fe9b, 0x49fea1`

---

## Cluster #24: 10 functions (0.37%, cumul 18.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4169c0` (544 B)

- End VA: `0x416be0`
- Instructions: 130
- Top mnemonics: `{'mov': 38, 'add': 36, 'push': 21, 'call': 6, 'movabs': 6, 'xor': 6, 'rol': 6, 'sub': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 10 VAs in cluster:

`0x4169c0, 0x4142b0, 0x4069d0, 0x428150, 0x40cbe0, 0x401000, 0x40f1d0, 0x417ff0, 0x42dfa0, 0x423950`

---

## Cluster #25: 10 functions (0.37%, cumul 18.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x448030` (112 B)

- End VA: `0x4480a0`
- Instructions: 48
- Top mnemonics: `{'mov': 13, 'push': 8, 'int3': 8, 'pop': 3, 'xor': 2, 'cmp': 2, 'call': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 10 VAs in cluster:

`0x448030, 0x40d660, 0x4438f0, 0x444e70, 0x44ae50, 0x44aea0, 0x43d9e0, 0x413ea0, 0x413d90, 0x413dc0`

---

## Cluster #26: 10 functions (0.37%, cumul 19.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41e540` (32 B)

- End VA: `0x41e560`
- Instructions: 17
- Top mnemonics: `{'mov': 4, 'int3': 3, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'ja': 1, 'bt': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 10 VAs in cluster:

`0x41e540, 0x454830, 0x467a20, 0x467a40, 0x467a60, 0x467a80, 0x467ac0, 0x467ae0, 0x467b00, 0x47d690`

---

## Cluster #27: 10 functions (0.37%, cumul 19.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46ac94` (75 B)

- End VA: `0x46acdf`
- Instructions: 32
- Top mnemonics: `{'push': 10, 'mov': 8, 'pop': 3, 'cmp': 2, 'call': 2, 'jae': 1, 'lea': 1, 'jbe': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 10 VAs in cluster:

`0x46ac94, 0x44d601, 0x43f4c0, 0x451599, 0x44de34, 0x44de06, 0x452878, 0x46ad33, 0x44d69c, 0x46ad94`

---

## Cluster #28: 10 functions (0.37%, cumul 19.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46ba94` (799 B)

- End VA: `0x46bdb3`
- Instructions: 366
- Top mnemonics: `{'mov': 86, 'push': 61, 'int3': 51, 'pop': 22, 'call': 17, 'add': 16, 'cmp': 15, 'test': 12}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 10 VAs in cluster:

`0x46ba94, 0x44e710, 0x46ccc0, 0x471900, 0x4747ee, 0x46fc2b, 0x47b18b, 0x46dd91, 0x4728b7, 0x44f9b3`

---

## Cluster #29: 10 functions (0.37%, cumul 20.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a8702` (163 B)

- End VA: `0x4a87a5`
- Instructions: 59
- Top mnemonics: `{'mov': 20, 'push': 11, 'lea': 5, 'cmp': 2, 'and': 2, 'jmp': 2, 'test': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 10 VAs in cluster:

`0x4a8702, 0x49f0dc, 0x49bb35, 0x48d350, 0x49b03e, 0x4994aa, 0x4a0cde, 0x49b83b, 0x494655, 0x4a19f0`

---

## Cluster #30: 9 functions (0.33%, cumul 20.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, stosd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47461e` (63 B)

- End VA: `0x47465d`
- Instructions: 31
- Top mnemonics: `{'mov': 9, 'push': 5, 'stosd': 4, 'pop': 3, 'xor': 2, 'lea': 1, 'add': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 9 VAs in cluster:

`0x47461e, 0x46aa46, 0x4745b2, 0x44d43f, 0x45175a, 0x46aa82, 0x46aab2, 0x4745ee, 0x45178a`

---

## Cluster #31: 8 functions (0.29%, cumul 20.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x413f20` (384 B)

- End VA: `0x4140a0`
- Instructions: 123
- Top mnemonics: `{'mov': 37, 'int3': 12, 'cmp': 10, 'add': 10, 'lea': 9, 'call': 7, 'jb': 6, 'push': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 8 VAs in cluster:

`0x413f20, 0x406360, 0x405830, 0x40ced0, 0x40e100, 0x415f80, 0x404fa0, 0x40b1c0`

---

## Cluster #32: 8 functions (0.29%, cumul 21.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440da0` (240 B)

- End VA: `0x440e90`
- Instructions: 90
- Top mnemonics: `{'push': 19, 'int3': 11, 'mov': 9, 'call': 8, 'add': 8, 'test': 8, 'je': 8, 'pop': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 8 VAs in cluster:

`0x440da0, 0x405600, 0x457500, 0x439140, 0x43b830, 0x4637a0, 0x466b20, 0x45df70`

---

## Cluster #33: 8 functions (0.29%, cumul 21.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42fb70` (1120 B)

- End VA: `0x42ffd0`
- Instructions: 329
- Top mnemonics: `{'mov': 102, 'cmp': 36, 'add': 16, 'jmp': 15, 'push': 13, 'movzx': 13, 'jb': 11, 'int3': 10}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 8 VAs in cluster:

`0x42fb70, 0x40da00, 0x414ef0, 0x417b30, 0x42f940, 0x40c9d0, 0x40b4b0, 0x4239d0`

---

## Cluster #34: 8 functions (0.29%, cumul 21.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x442120` (96 B)

- End VA: `0x442180`
- Instructions: 46
- Top mnemonics: `{'int3': 15, 'push': 5, 'mov': 5, 'cmp': 3, 'pop': 3, 'ret': 3, 'je': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 8 VAs in cluster:

`0x442120, 0x454c40, 0x4400a0, 0x440970, 0x443a80, 0x4392e0, 0x4416b0, 0x4416e0`

---

## Cluster #35: 8 functions (0.29%, cumul 21.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d4e6` (149 B)

- End VA: `0x48d57b`
- Instructions: 61
- Top mnemonics: `{'mov': 19, 'push': 7, 'add': 5, 'lea': 4, 'pop': 4, 'test': 3, 'xor': 2, 'movzx': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 8 VAs in cluster:

`0x48d4e6, 0x48d2c5, 0x48d57b, 0x48d7e5, 0x48d601, 0x48a723, 0x48994d, 0x48b97b`

---

## Cluster #36: 8 functions (0.29%, cumul 22.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x49f645` (93 B)

- End VA: `0x49f6a2`
- Instructions: 34
- Top mnemonics: `{'push': 19, 'call': 5, 'mov': 4, 'pop': 2, 'test': 1, 'je': 1, 'jmp': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 8 VAs in cluster:

`0x49f645, 0x49f88e, 0x49f733, 0x4acbbc, 0x49f7c9, 0x49f78a, 0x49f80e, 0x49f856`

---

## Cluster #37: 7 functions (0.26%, cumul 22.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x416d10` (544 B)

- End VA: `0x416f30`
- Instructions: 173
- Top mnemonics: `{'mov': 59, 'push': 22, 'int3': 17, 'movzx': 9, 'add': 9, 'cmp': 7, 'sub': 6, 'call': 6}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 7 VAs in cluster:

`0x416d10, 0x4618b0, 0x414de0, 0x401e50, 0x401de0, 0x401ee0, 0x482610`

---

## Cluster #38: 7 functions (0.26%, cumul 22.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4078b0` (336 B)

- End VA: `0x407a00`
- Instructions: 113
- Top mnemonics: `{'mov': 41, 'int3': 12, 'add': 10, 'jmp': 8, 'cmp': 7, 'xor': 4, 'push': 3, 'sub': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 7 VAs in cluster:

`0x4078b0, 0x40e1f0, 0x414500, 0x42fae0, 0x404960, 0x41f720, 0x4144a0`

---

## Cluster #39: 7 functions (0.26%, cumul 23.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43fa80` (256 B)

- End VA: `0x43fb80`
- Instructions: 108
- Top mnemonics: `{'mov': 23, 'push': 16, 'int3': 10, 'add': 9, 'pop': 8, 'cmp': 6, 'test': 6, 'je': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x43fa80, 0x413e20, 0x422f90, 0x424350, 0x4824c0, 0x417100, 0x447b20`

---

## Cluster #40: 7 functions (0.26%, cumul 23.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x43df90` (112 B)

- End VA: `0x43e000`
- Instructions: 42
- Top mnemonics: `{'push': 11, 'mov': 9, 'call': 8, 'add': 4, 'je': 3, 'pop': 3, 'test': 2, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 6
- IAT refs: []
- Callers: 3

### All 7 VAs in cluster:

`0x43df90, 0x43f630, 0x434930, 0x4a9a8b, 0x4a9a4d, 0x4a99d7, 0x4a9a12`

---

## Cluster #41: 7 functions (0.26%, cumul 23.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x47e7f0` (80 B)

- End VA: `0x47e840`
- Instructions: 33
- Top mnemonics: `{'int3': 7, 'push': 5, 'mov': 5, 'pop': 4, 'cmp': 2, 'lea': 2, 'call': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 7 VAs in cluster:

`0x47e7f0, 0x43a0c0, 0x43a100, 0x43a140, 0x4656a0, 0x4578b0, 0x465b00`

---

## Cluster #42: 7 functions (0.26%, cumul 23.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x483ab8` (84 B)

- End VA: `0x483b0c`
- Instructions: 30
- Top mnemonics: `{'mov': 12, 'push': 10, 'pop': 3, 'call': 1, 'nop': 1, 'and': 1, 'leave': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 7 VAs in cluster:

`0x483ab8, 0x4512df, 0x47005b, 0x470093, 0x4700cb, 0x44db44, 0x46bdb3`

---

## Cluster #43: 7 functions (0.26%, cumul 24.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x486b6e` (351 B)

- End VA: `0x486ccd`
- Instructions: 138
- Top mnemonics: `{'mov': 35, 'push': 22, 'add': 13, 'sub': 10, 'lea': 9, 'pop': 9, 'jne': 8, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x486b6e, 0x486ccd, 0x4a0588, 0x4ae4e0, 0x486555, 0x4acc47, 0x48644f`

---

## Cluster #44: 7 functions (0.26%, cumul 24.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1dc4` (62 B)

- End VA: `0x4a1e02`
- Instructions: 29
- Top mnemonics: `{'mov': 8, 'push': 5, 'pop': 5, 'je': 2, 'cmp': 1, 'lea': 1, 'nop': 1, 'shr': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 7 VAs in cluster:

`0x4a1dc4, 0x488bf2, 0x49cd4e, 0x4a9c43, 0x4867db, 0x4867a4, 0x4a8216`

---

## Cluster #45: 7 functions (0.26%, cumul 24.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d233` (146 B)

- End VA: `0x48d2c5`
- Instructions: 59
- Top mnemonics: `{'mov': 21, 'push': 6, 'lea': 4, 'add': 4, 'pop': 3, 'test': 2, 'movzx': 2, 'cmove': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x48d233, 0x48d67d, 0x48d3d0, 0x4867be, 0x486816, 0x4a8160, 0x4a8230`

---

## Cluster #46: 7 functions (0.26%, cumul 24.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x488ee9` (34 B)

- End VA: `0x488f0b`
- Instructions: 15
- Top mnemonics: `{'mov': 4, 'pop': 2, 'ret': 2, 'push': 1, 'lea': 1, 'cmp': 1, 'ja': 1, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 7 VAs in cluster:

`0x488ee9, 0x4a704c, 0x4a706e, 0x4a700c, 0x4a702c, 0x4a7090, 0x4a70af`

---

## Cluster #47: 7 functions (0.26%, cumul 25.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a56d9` (117 B)

- End VA: `0x4a574e`
- Instructions: 47
- Top mnemonics: `{'push': 9, 'mov': 8, 'call': 3, 'je': 3, 'cmp': 3, 'pop': 3, 'xor': 3, 'lea': 2}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 7 VAs in cluster:

`0x4a56d9, 0x49f9e2, 0x49fa31, 0x489240, 0x49f95b, 0x49f8eb, 0x49f92a`

---

## Cluster #48: 7 functions (0.26%, cumul 25.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x499582` (160 B)

- End VA: `0x499622`
- Instructions: 55
- Top mnemonics: `{'mov': 19, 'push': 8, 'pop': 7, 'call': 5, 'lea': 5, 'je': 2, 'and': 1, 'movabs': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x499582, 0x4994f6, 0x494188, 0x49f396, 0x49f33c, 0x49f401, 0x49f2ea`

---

## Cluster #49: 7 functions (0.26%, cumul 25.60%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x499b71` (300 B)

- End VA: `0x499c9d`
- Instructions: 106
- Top mnemonics: `{'mov': 29, 'push': 22, 'call': 8, 'pop': 6, 'add': 5, 'cmp': 5, 'je': 5, 'test': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 7 VAs in cluster:

`0x499b71, 0x4a6cb2, 0x497cfb, 0x495787, 0x4ac15a, 0x4ac235, 0x49a03a`

---

## Cluster #50: 7 functions (0.26%, cumul 25.86%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> rol -> sal`
- **Top mnemonics**: `add, movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49fc4d` (43 B)

- End VA: `0x49fc78`
- Instructions: 12
- Top mnemonics: `{'add': 3, 'push': 2, 'movabs': 1, 'rol': 1, 'sal': 1, 'jo': 1, 'test': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 7 VAs in cluster:

`0x49fc4d, 0x49fc78, 0x49fcce, 0x49fcf9, 0x49fd24, 0x49fd7a, 0x49fc23`

---

## Cluster #51: 6 functions (0.22%, cumul 26.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x424520` (464 B)

- End VA: `0x4246f0`
- Instructions: 152
- Top mnemonics: `{'mov': 36, 'push': 27, 'call': 12, 'int3': 12, 'cmp': 8, 'add': 8, 'lea': 6, 'test': 5}`
- Direct calls: 7
- Indirect calls: 5
- IAT refs: []
- Callers: 0

### All 6 VAs in cluster:

`0x424520, 0x402950, 0x41db90, 0x43de40, 0x439b60, 0x43ed10`

---

## Cluster #52: 6 functions (0.22%, cumul 26.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43a8c0` (224 B)

- End VA: `0x43a9a0`
- Instructions: 91
- Top mnemonics: `{'mov': 20, 'pop': 16, 'push': 10, 'cmp': 8, 'je': 7, 'int3': 7, 'jne': 5, 'ret': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x43a8c0, 0x448250, 0x43ec60, 0x481b60, 0x40a1d0, 0x441540`

---

## Cluster #53: 6 functions (0.22%, cumul 26.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x40d7c0` (128 B)

- End VA: `0x40d840`
- Instructions: 52
- Top mnemonics: `{'int3': 15, 'mov': 11, 'push': 8, 'call': 3, 'pop': 3, 'cmp': 2, 'jb': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 6 VAs in cluster:

`0x40d7c0, 0x432b00, 0x447b60, 0x468d50, 0x47eb40, 0x47f070`

---

## Cluster #54: 6 functions (0.22%, cumul 26.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41a670` (192 B)

- End VA: `0x41a730`
- Instructions: 46
- Top mnemonics: `{'mov': 19, 'push': 5, 'pop': 5, 'add': 3, 'call': 2, 'movups': 2, 'ret': 2, 'int3': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 6 VAs in cluster:

`0x41a670, 0x43f900, 0x460290, 0x44ade0, 0x460c90, 0x443090`

---

## Cluster #55: 6 functions (0.22%, cumul 26.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d2eb` (46 B)

- End VA: `0x44d319`
- Instructions: 17
- Top mnemonics: `{'push': 8, 'call': 2, 'mov': 1, 'or': 1, 'add': 1, 'test': 1, 'cmovs': 1, 'pop': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x44d2eb, 0x44cf98, 0x438b80, 0x45c940, 0x45173b, 0x49dc7a`

---

## Cluster #56: 6 functions (0.22%, cumul 27.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4431b0` (1104 B)

- End VA: `0x443600`
- Instructions: 237
- Top mnemonics: `{'mov': 91, 'call': 64, 'push': 38, 'add': 30, 'int3': 5, 'lea': 3, 'pop': 3, 'test': 1}`
- Direct calls: 4
- Indirect calls: 60
- IAT refs: []
- Callers: 2

### All 6 VAs in cluster:

`0x4431b0, 0x446390, 0x45a760, 0x4423e0, 0x438cb0, 0x43e000`

---

## Cluster #57: 6 functions (0.22%, cumul 27.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43a9a0` (3664 B)

- End VA: `0x43b7f0`
- Instructions: 1197
- Top mnemonics: `{'push': 271, 'mov': 214, 'call': 121, 'add': 109, 'cmp': 65, 'je': 62, 'test': 58, 'jmp': 57}`
- Direct calls: 111
- Indirect calls: 10
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 6 VAs in cluster:

`0x43a9a0, 0x464410, 0x449950, 0x4495b0, 0x43d670, 0x448ec0`

---

## Cluster #58: 6 functions (0.22%, cumul 27.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454040` (144 B)

- End VA: `0x4540d0`
- Instructions: 65
- Top mnemonics: `{'mov': 14, 'push': 9, 'pop': 8, 'int3': 8, 'cmp': 4, 'ret': 3, 'sub': 2, 'jl': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 26

### All 6 VAs in cluster:

`0x454040, 0x43f2c0, 0x455350, 0x43eba0, 0x43ec10, 0x440870`

---

## Cluster #59: 6 functions (0.22%, cumul 27.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x446780` (1856 B)

- End VA: `0x446ec0`
- Instructions: 496
- Top mnemonics: `{'mov': 145, 'push': 93, 'call': 51, 'add': 42, 'je': 36, 'test': 33, 'cmp': 25, 'jne': 19}`
- Direct calls: 43
- Indirect calls: 8
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 6 VAs in cluster:

`0x446780, 0x441c00, 0x4449e0, 0x445590, 0x45c790, 0x480f50`

---

## Cluster #60: 6 functions (0.22%, cumul 28.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44e380` (912 B)

- End VA: `0x44e710`
- Instructions: 295
- Top mnemonics: `{'mov': 79, 'lea': 48, 'push': 47, 'int3': 29, 'call': 28, 'cmp': 13, 'je': 12, 'add': 8}`
- Direct calls: 28
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 6 VAs in cluster:

`0x44e380, 0x46c930, 0x471570, 0x46e31e, 0x472dee, 0x47972e`

---

## Cluster #61: 6 functions (0.22%, cumul 28.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x478a01` (207 B)

- End VA: `0x478ad0`
- Instructions: 77
- Top mnemonics: `{'mov': 29, 'push': 16, 'call': 8, 'lea': 6, 'add': 3, 'pop': 3, 'sub': 2, 'cmp': 2}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x478a01, 0x451068, 0x478e6b, 0x478b0c, 0x47900a, 0x451379`

---

## Cluster #62: 6 functions (0.22%, cumul 28.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x47a6cb` (788 B)

- End VA: `0x47a9df`
- Instructions: 269
- Top mnemonics: `{'mov': 76, 'push': 49, 'call': 34, 'lea': 22, 'int3': 20, 'cmp': 11, 'xor': 6, 'pop': 6}`
- Direct calls: 28
- Indirect calls: 6
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 6 VAs in cluster:

`0x47a6cb, 0x46f210, 0x473ce0, 0x4757c1, 0x47c0f1, 0x470d31`

---

## Cluster #63: 6 functions (0.22%, cumul 28.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ab804` (188 B)

- End VA: `0x4ab8c0`
- Instructions: 86
- Top mnemonics: `{'mov': 28, 'int3': 10, 'push': 9, 'xor': 6, 'pop': 6, 'cmp': 5, 'add': 3, 'jb': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x4ab804, 0x488e1f, 0x494fa0, 0x49b3b1, 0x48d989, 0x4acd50`

---

## Cluster #64: 6 functions (0.22%, cumul 28.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d9b0` (1239 B)

- End VA: `0x48de87`
- Instructions: 461
- Top mnemonics: `{'mov': 175, 'push': 37, 'cmp': 23, 'lea': 22, 'add': 22, 'pop': 21, 'xor': 19, 'test': 14}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 6 VAs in cluster:

`0x48d9b0, 0x4a24b0, 0x4916dc, 0x49887b, 0x48b3b2, 0x48a479`

---

## Cluster #65: 6 functions (0.22%, cumul 29.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48ba18` (402 B)

- End VA: `0x48bbaa`
- Instructions: 156
- Top mnemonics: `{'mov': 52, 'push': 19, 'je': 11, 'jmp': 9, 'pop': 6, 'shr': 6, 'test': 6, 'lea': 6}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x48ba18, 0x48bbaa, 0x48bd3c, 0x48bece, 0x48c05b, 0x48c1e8`

---

## Cluster #66: 6 functions (0.22%, cumul 29.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4948c9` (79 B)

- End VA: `0x494918`
- Instructions: 25
- Top mnemonics: `{'mov': 9, 'pop': 5, 'call': 4, 'push': 3, 'and': 2, 'leave': 1, 'ret': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 6 VAs in cluster:

`0x4948c9, 0x494924, 0x499e3d, 0x49b101, 0x49ba6d, 0x49bc6b`

---

## Cluster #67: 6 functions (0.22%, cumul 29.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a6dd7` (131 B)

- End VA: `0x4a6e5a`
- Instructions: 52
- Top mnemonics: `{'mov': 13, 'push': 13, 'pop': 5, 'call': 4, 'and': 3, 'cmp': 2, 'jne': 2, 'jmp': 2}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 6 VAs in cluster:

`0x4a6dd7, 0x497e0c, 0x49edf3, 0x498254, 0x4a7e7e, 0x49ed31`

---

## Cluster #68: 5 functions (0.18%, cumul 29.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x409040` (2272 B)

- End VA: `0x409920`
- Instructions: 590
- Top mnemonics: `{'mov': 226, 'push': 69, 'call': 57, 'lea': 31, 'cmp': 20, 'add': 20, 'movsd': 20, 'movups': 16}`
- Direct calls: 23
- Indirect calls: 34
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 5 VAs in cluster:

`0x409040, 0x402100, 0x430bc0, 0x423120, 0x420c50`

---

## Cluster #69: 5 functions (0.18%, cumul 29.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4049e0` (224 B)

- End VA: `0x404ac0`
- Instructions: 84
- Top mnemonics: `{'mov': 22, 'push': 14, 'call': 7, 'add': 7, 'int3': 6, 'pop': 4, 'xorps': 3, 'cmp': 3}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 52

### All 5 VAs in cluster:

`0x4049e0, 0x478bb0, 0x4511f2, 0x43cd70, 0x450fad`

---

## Cluster #70: 5 functions (0.18%, cumul 30.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47e4a0` (416 B)

- End VA: `0x47e640`
- Instructions: 132
- Top mnemonics: `{'push': 28, 'mov': 25, 'int3': 14, 'add': 12, 'call': 7, 'cmp': 7, 'movzx': 6, 'lea': 6}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x47e4a0, 0x447c70, 0x405540, 0x445940, 0x480440`

---

## Cluster #71: 5 functions (0.18%, cumul 30.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x406d50` (512 B)

- End VA: `0x406f50`
- Instructions: 169
- Top mnemonics: `{'mov': 58, 'push': 18, 'cmp': 13, 'int3': 10, 'xor': 7, 'call': 7, 'add': 6, 'jmp': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x406d50, 0x413810, 0x40edf0, 0x4305d0, 0x405fd0`

---

## Cluster #72: 5 functions (0.18%, cumul 30.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x413d40` (16 B)

- End VA: `0x413d50`
- Instructions: 9
- Top mnemonics: `{'int3': 3, 'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 5 VAs in cluster:

`0x413d40, 0x413d50, 0x413d60, 0x413db0, 0x4618a0`

---

## Cluster #73: 5 functions (0.18%, cumul 30.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4246f0` (113 B)

- End VA: `0x424761`
- Instructions: 24
- Top mnemonics: `{'mov': 15, 'push': 4, 'sub': 1, 'lea': 1, 'movabs': 1, 'adc': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x4246f0, 0x4253e0, 0x42a710, 0x418b50, 0x41a090`

---

## Cluster #74: 5 functions (0.18%, cumul 30.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x445c50` (160 B)

- End VA: `0x445cf0`
- Instructions: 57
- Top mnemonics: `{'mov': 18, 'pop': 8, 'push': 7, 'call': 4, 'test': 3, 'cmp': 3, 'jne': 3, 'int3': 3}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x445c50, 0x481100, 0x481180, 0x4544a0, 0x432970`

---

## Cluster #75: 5 functions (0.18%, cumul 31.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x438870` (352 B)

- End VA: `0x4389d0`
- Instructions: 114
- Top mnemonics: `{'mov': 33, 'pop': 14, 'push': 12, 'je': 9, 'int3': 8, 'cmp': 7, 'test': 5, 'ret': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 5 VAs in cluster:

`0x438870, 0x468490, 0x434ce0, 0x45ed80, 0x465890`

---

## Cluster #76: 5 functions (0.18%, cumul 31.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483fbd` (99 B)

- End VA: `0x484020`
- Instructions: 46
- Top mnemonics: `{'mov': 13, 'push': 9, 'pop': 6, 'je': 3, 'test': 3, 'call': 3, 'lea': 2, 'cmp': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 5 VAs in cluster:

`0x483fbd, 0x46ae78, 0x451330, 0x475a80, 0x439a20`

---

## Cluster #77: 5 functions (0.18%, cumul 31.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4414c0` (128 B)

- End VA: `0x441540`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'int3': 8, 'push': 5, 'call': 3, 'pop': 3, 'test': 2, 'add': 2, 'je': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 5 VAs in cluster:

`0x4414c0, 0x454510, 0x4547a0, 0x459bb0, 0x465b20`

---

## Cluster #78: 5 functions (0.18%, cumul 31.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x459850` (256 B)

- End VA: `0x459950`
- Instructions: 98
- Top mnemonics: `{'mov': 21, 'push': 17, 'pop': 12, 'cmp': 11, 'jne': 10, 'je': 6, 'test': 5, 'ret': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 5 VAs in cluster:

`0x459850, 0x481ea0, 0x442b10, 0x45a440, 0x44cd36`

---

## Cluster #79: 5 functions (0.18%, cumul 31.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a830` (16 B)

- End VA: `0x44a840`
- Instructions: 11
- Top mnemonics: `{'int3': 7, 'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x44a830, 0x44a840, 0x452f90, 0x4530b0, 0x4617c0`

---

## Cluster #80: 5 functions (0.18%, cumul 31.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x47632a` (795 B)

- End VA: `0x476645`
- Instructions: 278
- Top mnemonics: `{'mov': 77, 'push': 61, 'lea': 28, 'call': 27, 'cmp': 25, 'je': 8, 'cmova': 7, 'jmp': 6}`
- Direct calls: 25
- Indirect calls: 2
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 5 VAs in cluster:

`0x47632a, 0x477771, 0x46d90b, 0x4724bb, 0x44f509`

---

## Cluster #81: 5 functions (0.18%, cumul 32.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4892cb` (98 B)

- End VA: `0x48932d`
- Instructions: 41
- Top mnemonics: `{'mov': 18, 'push': 4, 'pop': 4, 'movzx': 3, 'jne': 3, 'cmp': 2, 'test': 2, 'lea': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 5 VAs in cluster:

`0x4892cb, 0x490426, 0x4869cb, 0x4a2d59, 0x4875a6`

---

## Cluster #82: 5 functions (0.18%, cumul 32.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48cf9f` (531 B)

- End VA: `0x48d1b2`
- Instructions: 215
- Top mnemonics: `{'mov': 62, 'push': 17, 'test': 16, 'cmp': 16, 'je': 14, 'jmp': 13, 'sub': 7, 'add': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x48cf9f, 0x48955f, 0x48b760, 0x4893eb, 0x48b5ec`

---

## Cluster #83: 5 functions (0.18%, cumul 32.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4a87a5` (133 B)

- End VA: `0x4a882a`
- Instructions: 44
- Top mnemonics: `{'mov': 17, 'pop': 7, 'push': 5, 'call': 4, 'and': 3, 'sar': 1, 'imul': 1, 'test': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x4a87a5, 0x4a1c73, 0x49962e, 0x492a80, 0x49ff75`

---

## Cluster #84: 5 functions (0.18%, cumul 32.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49a9b9` (459 B)

- End VA: `0x49ab84`
- Instructions: 180
- Top mnemonics: `{'mov': 58, 'push': 34, 'cmp': 11, 'jne': 8, 'add': 8, 'call': 7, 'pop': 7, 'jmp': 7}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 5 VAs in cluster:

`0x49a9b9, 0x4a2d9a, 0x49ab84, 0x49ca2c, 0x49cd7e`

---

## Cluster #85: 4 functions (0.15%, cumul 32.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43f2a0` (32 B)

- End VA: `0x43f2c0`
- Instructions: 19
- Top mnemonics: `{'int3': 9, 'push': 2, 'mov': 1, 'call': 1, 'add': 1, 'neg': 1, 'sbb': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x43f2a0, 0x405450, 0x405820, 0x4069c0`

---

## Cluster #86: 4 functions (0.15%, cumul 33.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4669b0` (288 B)

- End VA: `0x466ad0`
- Instructions: 94
- Top mnemonics: `{'mov': 26, 'call': 24, 'push': 15, 'int3': 13, 'add': 12, 'pop': 3, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 24
- IAT refs: []
- Callers: 3

### All 4 VAs in cluster:

`0x4669b0, 0x409920, 0x461130, 0x434980`

---

## Cluster #87: 4 functions (0.15%, cumul 33.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43e9b0` (176 B)

- End VA: `0x43ea60`
- Instructions: 67
- Top mnemonics: `{'mov': 18, 'push': 9, 'pop': 9, 'test': 5, 'jne': 4, 'call': 4, 'lea': 3, 'ret': 3}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x43e9b0, 0x4542c0, 0x43e830, 0x4170c0`

---

## Cluster #88: 4 functions (0.15%, cumul 33.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x421b20` (566 B)

- End VA: `0x421d56`
- Instructions: 178
- Top mnemonics: `{'mov': 73, 'push': 21, 'call': 19, 'add': 13, 'test': 7, 'je': 6, 'sub': 5, 'lea': 5}`
- Direct calls: 7
- Indirect calls: 12
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x421b20, 0x431300, 0x424120, 0x41fad0`

---

## Cluster #89: 4 functions (0.15%, cumul 33.44%)

- **Size bucket**: ?
- **Prologue**: `add`
- **Top mnemonics**: `add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x436d45` (2635 B)

- End VA: `0x437790`
- Instructions: 1
- Top mnemonics: `{'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 4 VAs in cluster:

`0x436d45, 0x4325cf, 0x437f34, 0x48deca`

---

## Cluster #90: 4 functions (0.15%, cumul 33.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x461390` (400 B)

- End VA: `0x461520`
- Instructions: 143
- Top mnemonics: `{'mov': 54, 'push': 13, 'int3': 13, 'call': 12, 'pop': 10, 'test': 8, 'add': 7, 'je': 6}`
- Direct calls: 1
- Indirect calls: 11
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x461390, 0x43cf80, 0x437790, 0x465220`

---

## Cluster #91: 4 functions (0.15%, cumul 33.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x438e30` (64 B)

- End VA: `0x438e70`
- Instructions: 32
- Top mnemonics: `{'int3': 14, 'mov': 5, 'pop': 3, 'je': 2, 'cmp': 2, 'ret': 2, 'push': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x438e30, 0x4394c0, 0x4394e0, 0x440150`

---

## Cluster #92: 4 functions (0.15%, cumul 33.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x482130` (160 B)

- End VA: `0x4821d0`
- Instructions: 81
- Top mnemonics: `{'push': 14, 'int3': 11, 'mov': 10, 'pop': 10, 'cmp': 7, 'sub': 5, 'lea': 5, 'xor': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x482130, 0x443100, 0x45e290, 0x43a760`

---

## Cluster #93: 4 functions (0.15%, cumul 34.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43cec0` (96 B)

- End VA: `0x43cf20`
- Instructions: 53
- Top mnemonics: `{'mov': 9, 'pop': 8, 'push': 6, 'int3': 6, 'test': 3, 'jne': 3, 'sub': 3, 'cmp': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x43cec0, 0x481bf0, 0x43d0f0, 0x45e1b0`

---

## Cluster #94: 4 functions (0.15%, cumul 34.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x448170` (224 B)

- End VA: `0x448250`
- Instructions: 83
- Top mnemonics: `{'mov': 22, 'push': 15, 'pop': 8, 'add': 6, 'test': 6, 'je': 6, 'int3': 5, 'call': 4}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x448170, 0x444da0, 0x43d170, 0x47df40`

---

## Cluster #95: 4 functions (0.15%, cumul 34.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x442770` (192 B)

- End VA: `0x442830`
- Instructions: 60
- Top mnemonics: `{'mov': 16, 'int3': 14, 'push': 7, 'call': 6, 'add': 4, 'pop': 4, 'lea': 2, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Callers: 3

### All 4 VAs in cluster:

`0x442770, 0x469b20, 0x4578d0, 0x43d220`

---

## Cluster #96: 4 functions (0.15%, cumul 34.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4437b0` (320 B)

- End VA: `0x4438f0`
- Instructions: 75
- Top mnemonics: `{'mov': 27, 'call': 17, 'push': 12, 'add': 8, 'int3': 7, 'pop': 3, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 16
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x4437b0, 0x483090, 0x43e730, 0x442de0`

---

## Cluster #97: 4 functions (0.15%, cumul 34.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x444590` (816 B)

- End VA: `0x4448c0`
- Instructions: 196
- Top mnemonics: `{'mov': 71, 'push': 19, 'call': 18, 'add': 12, 'pop': 11, 'lea': 10, 'je': 9, 'test': 8}`
- Direct calls: 6
- Indirect calls: 12
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x444590, 0x46a4ab, 0x466f20, 0x4610a0`

---

## Cluster #98: 4 functions (0.15%, cumul 34.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x45a4e0` (512 B)

- End VA: `0x45a6e0`
- Instructions: 177
- Top mnemonics: `{'push': 46, 'mov': 25, 'call': 19, 'cmp': 19, 'lea': 12, 'pop': 11, 'je': 11, 'jne': 9}`
- Direct calls: 4
- Indirect calls: 15
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x45a4e0, 0x469720, 0x4494d0, 0x44a450`

---

## Cluster #99: 4 functions (0.15%, cumul 34.91%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46e1ea` (156 B)

- End VA: `0x46e286`
- Instructions: 68
- Top mnemonics: `{'int3': 21, 'mov': 13, 'push': 7, 'call': 7, 'test': 3, 'je': 3, 'ret': 3, 'xor': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x46e1ea, 0x44d09d, 0x472cca, 0x47960a`

---

## Cluster #100: 4 functions (0.15%, cumul 35.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jbe`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d39b` (26 B)

- End VA: `0x44d3b5`
- Instructions: 12
- Top mnemonics: `{'push': 4, 'mov': 3, 'cmp': 1, 'jbe': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 4 VAs in cluster:

`0x44d39b, 0x44d3b5, 0x46a97c, 0x46a996`

---

## Cluster #101: 4 functions (0.15%, cumul 35.20%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x452b17` (115 B)

- End VA: `0x452b8a`
- Instructions: 45
- Top mnemonics: `{'mov': 11, 'push': 7, 'call': 5, 'xor': 4, 'pop': 4, 'test': 2, 'cmp': 2, 'add': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 15

### All 4 VAs in cluster:

`0x452b17, 0x46aba1, 0x44d51b, 0x44d4b7`

---

## Cluster #102: 4 functions (0.15%, cumul 35.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4617d0` (160 B)

- End VA: `0x461870`
- Instructions: 58
- Top mnemonics: `{'mov': 16, 'push': 15, 'call': 4, 'add': 4, 'pop': 4, 'test': 3, 'je': 3, 'xor': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x4617d0, 0x46ac0f, 0x474692, 0x44d581`

---

## Cluster #103: 4 functions (0.15%, cumul 35.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46aeca` (1206 B)

- End VA: `0x46b380`
- Instructions: 422
- Top mnemonics: `{'mov': 109, 'push': 106, 'call': 70, 'test': 31, 'jmp': 25, 'pop': 21, 'je': 20, 'add': 20}`
- Direct calls: 70
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 4 VAs in cluster:

`0x46aeca, 0x46b380, 0x4790ae, 0x44d880`

---

## Cluster #104: 4 functions (0.15%, cumul 35.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x452e0a` (96 B)

- End VA: `0x452e6a`
- Instructions: 37
- Top mnemonics: `{'mov': 10, 'push': 8, 'cmp': 3, 'lea': 3, 'je': 2, 'test': 2, 'add': 2, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 4 VAs in cluster:

`0x452e0a, 0x44dabb, 0x44e9fb, 0x46cf7b`

---

## Cluster #105: 4 functions (0.15%, cumul 35.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46cfde` (49 B)

- End VA: `0x46d00f`
- Instructions: 17
- Top mnemonics: `{'mov': 7, 'je': 2, 'push': 1, 'test': 1, 'call': 1, 'movzx': 1, 'cmp': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 100

### All 4 VAs in cluster:

`0x46cfde, 0x46cfb5, 0x44ea59, 0x44ea35`

---

## Cluster #106: 4 functions (0.15%, cumul 35.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454170` (128 B)

- End VA: `0x4541f0`
- Instructions: 61
- Top mnemonics: `{'mov': 25, 'int3': 12, 'pop': 8, 'inc': 4, 'ret': 4, 'push': 2, 'test': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 4 VAs in cluster:

`0x454170, 0x4552d0, 0x455300, 0x481bd0`

---

## Cluster #107: 4 functions (0.15%, cumul 36.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46adbc` (47 B)

- End VA: `0x46adeb`
- Instructions: 19
- Top mnemonics: `{'push': 4, 'mov': 3, 'call': 3, 'pop': 3, 'test': 1, 'je': 1, 'lea': 1, 'cmp': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x46adbc, 0x46adeb, 0x46ae1a, 0x46ae49`

---

## Cluster #108: 4 functions (0.15%, cumul 36.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> lea`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x46d108` (2051 B)

- End VA: `0x46d90b`
- Instructions: 773
- Top mnemonics: `{'push': 204, 'mov': 161, 'lea': 59, 'call': 59, 'add': 43, 'cmp': 41, 'pop': 27, 'int3': 22}`
- Direct calls: 55
- Indirect calls: 4
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 4 VAs in cluster:

`0x46d108, 0x471cb8, 0x46f66f, 0x47413f`

---

## Cluster #109: 4 functions (0.15%, cumul 36.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4976dc` (211 B)

- End VA: `0x4977af`
- Instructions: 86
- Top mnemonics: `{'mov': 23, 'push': 18, 'call': 7, 'pop': 6, 'cmp': 4, 'je': 3, 'leave': 3, 'ret': 3}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 6

### All 4 VAs in cluster:

`0x4976dc, 0x486833, 0x4a7d71, 0x492554`

---

## Cluster #110: 4 functions (0.15%, cumul 36.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4875d9` (108 B)

- End VA: `0x487645`
- Instructions: 51
- Top mnemonics: `{'mov': 20, 'push': 5, 'pop': 5, 'cmp': 3, 'add': 3, 'jmp': 2, 'sub': 2, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x4875d9, 0x49110d, 0x49cb30, 0x49cb6c`

---

## Cluster #111: 4 functions (0.15%, cumul 36.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x488e80` (16 B)

- End VA: `0x488e90`
- Instructions: 4
- Top mnemonics: `{'mov': 3, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 4 VAs in cluster:

`0x488e80, 0x492725, 0x496067, 0x496cfe`

---

## Cluster #112: 4 functions (0.15%, cumul 36.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a972b` (229 B)

- End VA: `0x4a9810`
- Instructions: 112
- Top mnemonics: `{'mov': 29, 'push': 24, 'int3': 15, 'je': 9, 'test': 7, 'cmp': 6, 'pop': 5, 'jmp': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x4a972b, 0x4a6330, 0x4891e0, 0x49d8a0`

---

## Cluster #113: 4 functions (0.15%, cumul 36.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x48ac48` (1302 B)

- End VA: `0x48b15e`
- Instructions: 7
- Top mnemonics: `{'push': 3, 'mov': 2, 'movabs': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 4 VAs in cluster:

`0x48ac48, 0x489ec8, 0x497e89, 0x4a6500`

---

## Cluster #114: 4 functions (0.15%, cumul 37.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49ed5b` (152 B)

- End VA: `0x49edf3`
- Instructions: 58
- Top mnemonics: `{'je': 16, 'sub': 16, 'mov': 8, 'cmp': 3, 'ja': 3, 'pop': 3, 'ret': 3, 'jmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x49ed5b, 0x4a1c09, 0x4a1709, 0x48b9e7`

---

## Cluster #115: 4 functions (0.15%, cumul 37.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4910dc` (49 B)

- End VA: `0x49110d`
- Instructions: 19
- Top mnemonics: `{'mov': 12, 'and': 2, 'push': 1, 'test': 1, 'je': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x4910dc, 0x4ab710, 0x4929a9, 0x4ab732`

---

## Cluster #116: 4 functions (0.15%, cumul 37.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a4b40` (282 B)

- End VA: `0x4a4c5a`
- Instructions: 122
- Top mnemonics: `{'push': 30, 'mov': 19, 'pop': 12, 'call': 8, 'int3': 8, 'lea': 6, 'jne': 6, 'xor': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x4a4b40, 0x4a5a3d, 0x493cad, 0x493d1f`

---

## Cluster #117: 4 functions (0.15%, cumul 37.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a7a4f` (190 B)

- End VA: `0x4a7b0d`
- Instructions: 85
- Top mnemonics: `{'push': 20, 'mov': 14, 'call': 7, 'pop': 6, 'test': 5, 'jne': 5, 'xor': 5, 'cmp': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 4 VAs in cluster:

`0x4a7a4f, 0x4a0239, 0x49410f, 0x4a009d`

---

## Cluster #118: 4 functions (0.15%, cumul 37.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a70ca` (294 B)

- End VA: `0x4a71f0`
- Instructions: 123
- Top mnemonics: `{'mov': 40, 'push': 21, 'pop': 10, 'ret': 6, 'lea': 6, 'movsd': 6, 'xor': 5, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x4a70ca, 0x4955cf, 0x4a80c7, 0x4945c0`

---

## Cluster #119: 4 functions (0.15%, cumul 37.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a3f80` (176 B)

- End VA: `0x4a4030`
- Instructions: 77
- Top mnemonics: `{'mov': 17, 'int3': 15, 'pop': 11, 'call': 6, 'je': 5, 'test': 4, 'ret': 4, 'push': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 4 VAs in cluster:

`0x4a3f80, 0x49b160, 0x49b1f0, 0x49b280`

---

## Cluster #120: 3 functions (0.11%, cumul 37.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x401180` (32 B)

- End VA: `0x4011a0`
- Instructions: 15
- Top mnemonics: `{'push': 6, 'mov': 3, 'call': 2, 'pop': 2, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x401180, 0x42d4e0, 0x44cf78`

---

## Cluster #121: 3 functions (0.11%, cumul 38.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x406480` (1072 B)

- End VA: `0x4068b0`
- Instructions: 234
- Top mnemonics: `{'mov': 100, 'add': 19, 'cmp': 14, 'movsd': 12, 'movups': 12, 'je': 11, 'lea': 9, 'sub': 8}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x406480, 0x405bb0, 0x428fc0`

---

## Cluster #122: 3 functions (0.11%, cumul 38.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41f030` (432 B)

- End VA: `0x41f1e0`
- Instructions: 132
- Top mnemonics: `{'mov': 30, 'push': 16, 'int3': 12, 'add': 10, 'call': 9, 'lea': 7, 'sub': 6, 'cmp': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x41f030, 0x413b70, 0x42a590`

---

## Cluster #123: 3 functions (0.11%, cumul 38.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x42f100` (494 B)

- End VA: `0x42f2ee`
- Instructions: 15
- Top mnemonics: `{'mov': 7, 'push': 4, 'sub': 1, 'lea': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x42f100, 0x422cd0, 0x4250a0`

---

## Cluster #124: 3 functions (0.11%, cumul 38.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434460` (288 B)

- End VA: `0x434580`
- Instructions: 106
- Top mnemonics: `{'mov': 19, 'push': 16, 'int3': 14, 'movups': 8, 'test': 7, 'add': 5, 'call': 4, 'pop': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x434460, 0x434380, 0x433370`

---

## Cluster #125: 3 functions (0.11%, cumul 38.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49c0a0` (128 B)

- End VA: `0x49c120`
- Instructions: 55
- Top mnemonics: `{'int3': 11, 'test': 5, 'mov': 4, 'je': 4, 'pop': 4, 'sub': 3, 'cmp': 3, 'jne': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 20

### All 3 VAs in cluster:

`0x49c0a0, 0x433870, 0x433950`

---

## Cluster #126: 3 functions (0.11%, cumul 38.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439af0` (96 B)

- End VA: `0x439b50`
- Instructions: 61
- Top mnemonics: `{'int3': 27, 'mov': 9, 'push': 6, 'pop': 4, 'ret': 4, 'xor': 3, 'cmp': 2, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x439af0, 0x447af0, 0x434ac0`

---

## Cluster #127: 3 functions (0.11%, cumul 38.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45b7d0` (432 B)

- End VA: `0x45b980`
- Instructions: 156
- Top mnemonics: `{'mov': 36, 'int3': 25, 'push': 18, 'cmp': 13, 'pop': 11, 'jne': 9, 'je': 7, 'or': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x45b7d0, 0x440570, 0x434c60`

---

## Cluster #128: 3 functions (0.11%, cumul 38.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465440` (480 B)

- End VA: `0x465620`
- Instructions: 215
- Top mnemonics: `{'push': 45, 'mov': 44, 'int3': 34, 'pop': 17, 'call': 15, 'test': 11, 'lea': 9, 'je': 8}`
- Direct calls: 4
- Indirect calls: 11
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x465440, 0x43dd70, 0x437d70`

---

## Cluster #129: 3 functions (0.11%, cumul 38.94%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443b90` (128 B)

- End VA: `0x443c10`
- Instructions: 62
- Top mnemonics: `{'int3': 14, 'push': 11, 'mov': 9, 'pop': 6, 'movups': 4, 'cmp': 3, 'call': 3, 'sub': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x443b90, 0x438dc0, 0x44a0d0`

---

## Cluster #130: 3 functions (0.11%, cumul 39.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45e140` (112 B)

- End VA: `0x45e1b0`
- Instructions: 58
- Top mnemonics: `{'int3': 24, 'mov': 11, 'push': 5, 'pop': 5, 'je': 3, 'ret': 3, 'test': 2, 'call': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 5

### All 3 VAs in cluster:

`0x45e140, 0x439ab0, 0x481b20`

---

## Cluster #131: 3 functions (0.11%, cumul 39.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43a820` (80 B)

- End VA: `0x43a870`
- Instructions: 41
- Top mnemonics: `{'int3': 14, 'mov': 10, 'push': 4, 'pop': 3, 'je': 2, 'call': 2, 'ret': 2, 'test': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x43a820, 0x43a870, 0x45de20`

---

## Cluster #132: 3 functions (0.11%, cumul 39.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x45e2c0` (2752 B)

- End VA: `0x45ed80`
- Instructions: 746
- Top mnemonics: `{'push': 171, 'mov': 163, 'call': 77, 'add': 65, 'cmp': 40, 'test': 39, 'je': 34, 'jne': 32}`
- Direct calls: 61
- Indirect calls: 16
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x45e2c0, 0x4814e0, 0x43cb20`

---

## Cluster #133: 3 functions (0.11%, cumul 39.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440300` (256 B)

- End VA: `0x440400`
- Instructions: 86
- Top mnemonics: `{'push': 21, 'mov': 19, 'call': 8, 'int3': 8, 'add': 6, 'pop': 4, 'test': 3, 'jne': 3}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x440300, 0x461620, 0x43cf20`

---

## Cluster #134: 3 functions (0.11%, cumul 39.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x449ef0` (224 B)

- End VA: `0x449fd0`
- Instructions: 86
- Top mnemonics: `{'mov': 27, 'push': 9, 'int3': 9, 'je': 7, 'cmp': 6, 'test': 5, 'pop': 4, 'jne': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x449ef0, 0x43d5c0, 0x47eda0`

---

## Cluster #135: 3 functions (0.11%, cumul 39.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x43e890` (96 B)

- End VA: `0x43e8f0`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'pop': 8, 'push': 5, 'call': 4, 'test': 3, 'ret': 3, 'jne': 2, 'add': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x43e890, 0x43e8f0, 0x43e950`

---

## Cluster #136: 3 functions (0.11%, cumul 39.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4407f0` (80 B)

- End VA: `0x440840`
- Instructions: 29
- Top mnemonics: `{'mov': 10, 'push': 5, 'call': 3, 'add': 3, 'pop': 3, 'ret': 2, 'test': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4407f0, 0x44fd3d, 0x440840`

---

## Cluster #137: 3 functions (0.11%, cumul 39.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x441390` (48 B)

- End VA: `0x4413c0`
- Instructions: 26
- Top mnemonics: `{'int3': 14, 'mov': 3, 'push': 2, 'call': 2, 'pop': 2, 'movabs': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x441390, 0x441460, 0x441490`

---

## Cluster #138: 3 functions (0.11%, cumul 39.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4454b0` (224 B)

- End VA: `0x445590`
- Instructions: 77
- Top mnemonics: `{'push': 27, 'mov': 9, 'lea': 8, 'call': 7, 'int3': 7, 'add': 5, 'test': 3, 'pop': 3}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4454b0, 0x447bb0, 0x468a40`

---

## Cluster #139: 3 functions (0.11%, cumul 40.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x447db0` (320 B)

- End VA: `0x447ef0`
- Instructions: 113
- Top mnemonics: `{'mov': 31, 'push': 23, 'pop': 14, 'call': 10, 'int3': 10, 'ret': 5, 'cmp': 4, 'xor': 4}`
- Direct calls: 6
- Indirect calls: 4
- IAT refs: []
- Callers: 6

### All 3 VAs in cluster:

`0x447db0, 0x454360, 0x47eac0`

---

## Cluster #140: 3 functions (0.11%, cumul 40.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45f450` (3104 B)

- End VA: `0x460070`
- Instructions: 905
- Top mnemonics: `{'mov': 213, 'push': 175, 'pop': 84, 'call': 83, 'add': 73, 'cmp': 46, 'je': 42, 'test': 34}`
- Direct calls: 83
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x45f450, 0x448a80, 0x457cb0`

---

## Cluster #141: 3 functions (0.11%, cumul 40.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> pop`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a1c0` (16 B)

- End VA: `0x44a1d0`
- Instructions: 12
- Top mnemonics: `{'int3': 7, 'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x44a1c0, 0x44a1d0, 0x44a1f0`

---

## Cluster #142: 3 functions (0.11%, cumul 40.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x457aa0` (528 B)

- End VA: `0x457cb0`
- Instructions: 177
- Top mnemonics: `{'mov': 70, 'push': 26, 'pop': 16, 'add': 12, 'cmp': 8, 'call': 8, 'je': 7, 'int3': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x457aa0, 0x460310, 0x44a8f0`

---

## Cluster #143: 3 functions (0.11%, cumul 40.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> lea -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44aef0` (64 B)

- End VA: `0x44af30`
- Instructions: 35
- Top mnemonics: `{'int3': 15, 'push': 8, 'mov': 2, 'call': 2, 'or': 2, 'lea': 1, 'add': 1, 'test': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x44aef0, 0x44af30, 0x44af50`

---

## Cluster #144: 3 functions (0.11%, cumul 40.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44ccb7` (76 B)

- End VA: `0x44cd03`
- Instructions: 27
- Top mnemonics: `{'mov': 8, 'push': 4, 'lea': 2, 'call': 2, 'je': 2, 'cmp': 2, 'xor': 1, 'test': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x44ccb7, 0x475bf2, 0x47c69a`

---

## Cluster #145: 3 functions (0.11%, cumul 40.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a9d7` (79 B)

- End VA: `0x46aa26`
- Instructions: 32
- Top mnemonics: `{'push': 7, 'mov': 6, 'cmp': 4, 'lea': 3, 'pop': 3, 'add': 2, 'jbe': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x46a9d7, 0x44d3cf, 0x46a9b0`

---

## Cluster #146: 3 functions (0.11%, cumul 40.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46ba26` (55 B)

- End VA: `0x46ba5d`
- Instructions: 26
- Top mnemonics: `{'mov': 8, 'push': 6, 'pop': 5, 'lea': 2, 'sub': 1, 'call': 1, 'rep movsd': 1, 'leave': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x46ba26, 0x46ba5d, 0x44db6b`

---

## Cluster #147: 3 functions (0.11%, cumul 40.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4710c6` (1194 B)

- End VA: `0x471570`
- Instructions: 429
- Top mnemonics: `{'mov': 111, 'push': 67, 'lea': 56, 'int3': 48, 'call': 43, 'je': 17, 'cmp': 17, 'test': 12}`
- Direct calls: 39
- Indirect calls: 4
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x4710c6, 0x44dede, 0x46c492`

---

## Cluster #148: 3 functions (0.11%, cumul 41.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x471bbb` (253 B)

- End VA: `0x471cb8`
- Instructions: 91
- Top mnemonics: `{'mov': 24, 'push': 13, 'call': 12, 'int3': 10, 'lea': 6, 'xor': 4, 'test': 4, 'stosd': 4}`
- Direct calls: 10
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x471bbb, 0x46d00f, 0x44ea80`

---

## Cluster #149: 3 functions (0.11%, cumul 41.14%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x44f8dd` (24 B)

- End VA: `0x44f8f5`
- Instructions: 12
- Top mnemonics: `{'mov': 5, 'push': 2, 'call': 2, 'pop': 2, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 19

### All 3 VAs in cluster:

`0x44f8dd, 0x44f8f5, 0x46fbd4`

---

## Cluster #150: 3 functions (0.11%, cumul 41.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46fde0` (94 B)

- End VA: `0x46fe3e`
- Instructions: 39
- Top mnemonics: `{'push': 9, 'int3': 8, 'mov': 6, 'call': 6, 'pop': 5, 'ret': 2, 'add': 1, 'test': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x46fde0, 0x470ea3, 0x44fad6`

---

## Cluster #151: 3 functions (0.11%, cumul 41.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45cfc0` (784 B)

- End VA: `0x45d2d0`
- Instructions: 260
- Top mnemonics: `{'mov': 81, 'push': 44, 'call': 14, 'int3': 14, 'test': 11, 'movups': 10, 'cmp': 9, 'pop': 8}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x45cfc0, 0x451418, 0x451122`

---

## Cluster #152: 3 functions (0.11%, cumul 41.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45151b` (35 B)

- End VA: `0x45153e`
- Instructions: 16
- Top mnemonics: `{'pop': 3, 'push': 2, 'mov': 2, 'ret': 2, 'call': 2, 'test': 1, 'jne': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 3 VAs in cluster:

`0x45151b, 0x451bb8, 0x47ceab`

---

## Cluster #153: 3 functions (0.11%, cumul 41.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `call, lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45160f` (32 B)

- End VA: `0x45162f`
- Instructions: 11
- Top mnemonics: `{'push': 4, 'lea': 2, 'call': 2, 'mov': 1, 'sub': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x45160f, 0x45162f, 0x4515f2`

---

## Cluster #154: 3 functions (0.11%, cumul 41.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4528c9` (169 B)

- End VA: `0x452972`
- Instructions: 77
- Top mnemonics: `{'mov': 31, 'push': 11, 'int3': 10, 'pop': 9, 'je': 4, 'ret': 3, 'test': 3, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4528c9, 0x4516fb, 0x4516bd`

---

## Cluster #155: 3 functions (0.11%, cumul 41.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x461520` (256 B)

- End VA: `0x461620`
- Instructions: 95
- Top mnemonics: `{'mov': 32, 'call': 13, 'push': 12, 'add': 7, 'pop': 7, 'int3': 7, 'je': 4, 'lea': 3}`
- Direct calls: 1
- Indirect calls: 12
- IAT refs: []
- Callers: 4

### All 3 VAs in cluster:

`0x461520, 0x4579b0, 0x457920`

---

## Cluster #156: 3 functions (0.11%, cumul 41.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x46a67a` (14 B)

- End VA: `0x46a688`
- Instructions: 6
- Top mnemonics: `{'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 3 VAs in cluster:

`0x46a67a, 0x46a688, 0x46a696`

---

## Cluster #157: 3 functions (0.11%, cumul 42.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4701a5` (2956 B)

- End VA: `0x470d31`
- Instructions: 1098
- Top mnemonics: `{'push': 275, 'mov': 198, 'lea': 126, 'call': 102, 'int3': 66, 'jmp': 43, 'je': 43, 'jne': 40}`
- Direct calls: 80
- Indirect calls: 22
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x4701a5, 0x474c3d, 0x47b5bd`

---

## Cluster #158: 3 functions (0.11%, cumul 42.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x499ece` (312 B)

- End VA: `0x49a006`
- Instructions: 118
- Top mnemonics: `{'push': 26, 'mov': 16, 'call': 13, 'pop': 11, 'cmp': 10, 'je': 8, 'add': 6, 'jmp': 4}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x499ece, 0x492253, 0x486669`

---

## Cluster #159: 3 functions (0.11%, cumul 42.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> xor`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48991c` (49 B)

- End VA: `0x48994d`
- Instructions: 22
- Top mnemonics: `{'push': 7, 'mov': 6, 'xor': 2, 'cmp': 1, 'jne': 1, 'call': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 3 VAs in cluster:

`0x48991c, 0x4868e5, 0x4ac9ad`

---

## Cluster #160: 3 functions (0.11%, cumul 42.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4885e7` (1165 B)

- End VA: `0x488a74`
- Instructions: 369
- Top mnemonics: `{'mov': 106, 'push': 72, 'call': 28, 'lea': 21, 'cmp': 20, 'je': 16, 'add': 15, 'test': 12}`
- Direct calls: 27
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 3 VAs in cluster:

`0x4885e7, 0x494293, 0x486909`

---

## Cluster #161: 3 functions (0.11%, cumul 42.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a817a` (93 B)

- End VA: `0x4a81d7`
- Instructions: 41
- Top mnemonics: `{'mov': 11, 'push': 11, 'test': 2, 'je': 2, 'and': 2, 'add': 2, 'call': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4a817a, 0x494066, 0x4877c0`

---

## Cluster #162: 3 functions (0.11%, cumul 42.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49a550` (128 B)

- End VA: `0x49a5d0`
- Instructions: 59
- Top mnemonics: `{'int3': 14, 'mov': 10, 'pop': 8, 'jne': 7, 'cmp': 5, 'ret': 5, 'test': 3, 'and': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x49a550, 0x49d310, 0x4890e0`

---

## Cluster #163: 3 functions (0.11%, cumul 42.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48a79c` (108 B)

- End VA: `0x48a808`
- Instructions: 37
- Top mnemonics: `{'mov': 32, 'xor': 2, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x48a79c, 0x4899bc, 0x4a6ec3`

---

## Cluster #164: 3 functions (0.11%, cumul 42.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49024b` (177 B)

- End VA: `0x4902fc`
- Instructions: 73
- Top mnemonics: `{'mov': 17, 'push': 12, 'cmp': 6, 'pop': 5, 'add': 5, 'sub': 2, 'je': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x49024b, 0x48aa44, 0x489cf7`

---

## Cluster #165: 3 functions (0.11%, cumul 42.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48c8f2` (60 B)

- End VA: `0x48c92e`
- Instructions: 20
- Top mnemonics: `{'mov': 5, 'lea': 2, 'and': 2, 'movzx': 2, 'push': 1, 'cmp': 1, 'ja': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x48c8f2, 0x48a6e8, 0x48b5b2`

---

## Cluster #166: 3 functions (0.11%, cumul 43.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48b999` (78 B)

- End VA: `0x48b9e7`
- Instructions: 35
- Top mnemonics: `{'mov': 6, 'je': 6, 'pop': 4, 'xor': 4, 'sub': 3, 'cmp': 3, 'ret': 3, 'push': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x48b999, 0x4a43ed, 0x4a4416`

---

## Cluster #167: 3 functions (0.11%, cumul 43.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x496e60` (47 B)

- End VA: `0x496e8f`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'je': 2, 'call': 2, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x496e60, 0x48c964, 0x48cf76`

---

## Cluster #168: 3 functions (0.11%, cumul 43.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490e4f` (80 B)

- End VA: `0x490e9f`
- Instructions: 34
- Top mnemonics: `{'mov': 7, 'cmp': 4, 'je': 4, 'sub': 3, 'push': 2, 'jmp': 2, 'pop': 2, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x490e4f, 0x490b5b, 0x4923d0`

---

## Cluster #169: 3 functions (0.11%, cumul 43.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4916a1` (59 B)

- End VA: `0x4916dc`
- Instructions: 22
- Top mnemonics: `{'mov': 12, 'call': 2, 'push': 1, 'lea': 1, 'test': 1, 'jne': 1, 'xor': 1, 'jmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4916a1, 0x4915e2, 0x49216e`

---

## Cluster #170: 3 functions (0.11%, cumul 43.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492412` (114 B)

- End VA: `0x492484`
- Instructions: 47
- Top mnemonics: `{'mov': 10, 'push': 10, 'pop': 6, 'call': 5, 'cmp': 2, 'leave': 2, 'ret': 2, 'je': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x492412, 0x499388, 0x49a749`

---

## Cluster #171: 3 functions (0.11%, cumul 43.55%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4929c4` (65 B)

- End VA: `0x492a05`
- Instructions: 20
- Top mnemonics: `{'mov': 5, 'pop': 5, 'call': 4, 'push': 3, 'and': 1, 'leave': 1, 'ret': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4929c4, 0x4941f6, 0x4a18ec`

---

## Cluster #172: 3 functions (0.11%, cumul 43.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> pop`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492a05` (27 B)

- End VA: `0x492a20`
- Instructions: 20
- Top mnemonics: `{'int3': 15, 'mov': 1, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x492a05, 0x49bcba, 0x49b150`

---

## Cluster #173: 3 functions (0.11%, cumul 43.77%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> ret`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492ace` (18 B)

- End VA: `0x492ae0`
- Instructions: 13
- Top mnemonics: `{'int3': 9, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x492ace, 0x49a15f, 0x49ae60`

---

## Cluster #174: 3 functions (0.11%, cumul 43.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x493271` (945 B)

- End VA: `0x493622`
- Instructions: 257
- Top mnemonics: `{'mov': 92, 'push': 36, 'call': 16, 'add': 16, 'lea': 16, 'cmp': 15, 'jne': 13, 'test': 8}`
- Direct calls: 14
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x493271, 0x4a0950, 0x4a00df`

---

## Cluster #175: 3 functions (0.11%, cumul 43.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a0280` (659 B)

- End VA: `0x4a0513`
- Instructions: 250
- Top mnemonics: `{'push': 55, 'mov': 41, 'call': 20, 'add': 18, 'pop': 17, 'cmp': 17, 'jne': 13, 'lea': 11}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4a0280, 0x497880, 0x493622`

---

## Cluster #176: 3 functions (0.11%, cumul 44.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x493e8c` (474 B)

- End VA: `0x494066`
- Instructions: 195
- Top mnemonics: `{'push': 36, 'pop': 32, 'mov': 26, 'lea': 18, 'call': 16, 'je': 16, 'test': 12, 'sub': 10}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x493e8c, 0x4ac820, 0x495d46`

---

## Cluster #177: 3 functions (0.11%, cumul 44.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4949e9` (95 B)

- End VA: `0x494a48`
- Instructions: 38
- Top mnemonics: `{'push': 7, 'mov': 5, 'cmp': 5, 'pop': 4, 'ja': 3, 'jmp': 3, 'add': 2, 'lea': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x4949e9, 0x4a2ffe, 0x4ab75f`

---

## Cluster #178: 3 functions (0.11%, cumul 44.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ab910` (448 B)

- End VA: `0x4abad0`
- Instructions: 160
- Top mnemonics: `{'mov': 46, 'push': 15, 'pop': 12, 'int3': 11, 'call': 10, 'movzx': 10, 'test': 8, 'jne': 8}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4ab910, 0x49999b, 0x495a49`

---

## Cluster #179: 3 functions (0.11%, cumul 44.43%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a574e` (84 B)

- End VA: `0x4a57a2`
- Instructions: 35
- Top mnemonics: `{'add': 6, 'mov': 4, 'push': 4, 'pop': 4, 'movzx': 3, 'test': 2, 'lea': 2, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x4a574e, 0x495d0c, 0x49bb02`

---

## Cluster #180: 3 functions (0.11%, cumul 44.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a19a1` (49 B)

- End VA: `0x4a19d2`
- Instructions: 24
- Top mnemonics: `{'mov': 6, 'push': 4, 'pop': 4, 'cmp': 2, 'je': 2, 'call': 2, 'test': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4a19a1, 0x495ebc, 0x495e91`

---

## Cluster #181: 3 functions (0.11%, cumul 44.65%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49dd1a` (340 B)

- End VA: `0x49de6e`
- Instructions: 115
- Top mnemonics: `{'mov': 55, 'push': 17, 'call': 12, 'pop': 7, 'xor': 4, 'cmp': 4, 'add': 3, 'imul': 3}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x49dd1a, 0x496226, 0x49968e`

---

## Cluster #182: 3 functions (0.11%, cumul 44.76%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4abb90` (96 B)

- End VA: `0x4abbf0`
- Instructions: 39
- Top mnemonics: `{'mov': 11, 'int3': 7, 'push': 5, 'pop': 3, 'cmp': 2, 'test': 2, 'je': 2, 'jmp': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 3 VAs in cluster:

`0x4abb90, 0x497830, 0x4ab8c0`

---

## Cluster #183: 3 functions (0.11%, cumul 44.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49d0ca` (118 B)

- End VA: `0x49d140`
- Instructions: 37
- Top mnemonics: `{'mov': 13, 'pop': 7, 'call': 6, 'push': 5, 'test': 1, 'jne': 1, 'jmp': 1, 'and': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 3 VAs in cluster:

`0x49d0ca, 0x499924, 0x49cf63`

---

## Cluster #184: 3 functions (0.11%, cumul 44.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1eed` (98 B)

- End VA: `0x4a1f4f`
- Instructions: 46
- Top mnemonics: `{'mov': 10, 'push': 6, 'cmp': 5, 'jne': 4, 'jmp': 4, 'pop': 4, 'and': 3, 'xor': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 3 VAs in cluster:

`0x4a1eed, 0x4a7711, 0x4a3154`

---

## Cluster #185: 3 functions (0.11%, cumul 45.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `and, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a6980` (592 B)

- End VA: `0x4a6bd0`
- Instructions: 205
- Top mnemonics: `{'mov': 43, 'and': 35, 'or': 19, 'int3': 14, 'cmp': 12, 'je': 11, 'jmp': 11, 'neg': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 3 VAs in cluster:

`0x4a6980, 0x4a67a0, 0x4a6690`

---

## Cluster #186: 2 functions (0.07%, cumul 45.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42ec40` (192 B)

- End VA: `0x42ed00`
- Instructions: 65
- Top mnemonics: `{'mov': 30, 'int3': 10, 'sub': 3, 'add': 3, 'push': 2, 'test': 2, 'cmp': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x42ec40, 0x401110`

---

## Cluster #187: 2 functions (0.07%, cumul 45.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4011a0` (224 B)

- End VA: `0x401280`
- Instructions: 64
- Top mnemonics: `{'mov': 16, 'push': 11, 'call': 7, 'add': 6, 'test': 4, 'je': 4, 'sub': 3, 'int3': 3}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4011a0, 0x4480e0`

---

## Cluster #188: 2 functions (0.07%, cumul 45.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x408790` (416 B)

- End VA: `0x408930`
- Instructions: 130
- Top mnemonics: `{'mov': 39, 'int3': 12, 'add': 11, 'cmp': 10, 'lea': 9, 'jb': 7, 'call': 7, 'push': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 2 VAs in cluster:

`0x408790, 0x40cb10`

---

## Cluster #189: 2 functions (0.07%, cumul 45.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x40a2a0` (1824 B)

- End VA: `0x40a9c0`
- Instructions: 511
- Top mnemonics: `{'mov': 128, 'push': 59, 'add': 58, 'cmp': 41, 'lea': 38, 'call': 32, 'sub': 22, 'jb': 19}`
- Direct calls: 30
- Indirect calls: 2
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x40a2a0, 0x463820`

---

## Cluster #190: 2 functions (0.07%, cumul 45.46%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x460cf0` (96 B)

- End VA: `0x460d50`
- Instructions: 51
- Top mnemonics: `{'int3': 13, 'pop': 8, 'push': 7, 'mov': 7, 'cmp': 3, 'add': 2, 'or': 2, 'cmovne': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x460cf0, 0x40b170`

---

## Cluster #191: 2 functions (0.07%, cumul 45.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42dc20` (191 B)

- End VA: `0x42dcdf`
- Instructions: 63
- Top mnemonics: `{'mov': 27, 'cmp': 7, 'push': 6, 'add': 5, 'je': 2, 'jb': 2, 'cmovae': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x42dc20, 0x40cfd0`

---

## Cluster #192: 2 functions (0.07%, cumul 45.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42a050` (368 B)

- End VA: `0x42a1c0`
- Instructions: 160
- Top mnemonics: `{'int3': 83, 'mov': 35, 'jmp': 12, 'push': 8, 'add': 5, 'pop': 4, 'xor': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x42a050, 0x40d4b0`

---

## Cluster #193: 2 functions (0.07%, cumul 45.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x40e000` (68 B)

- End VA: `0x40e044`
- Instructions: 24
- Top mnemonics: `{'mov': 10, 'push': 4, 'sub': 2, 'cmp': 2, 'test': 1, 'je': 1, 'jne': 1, 'jae': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x40e000, 0x41f7a0`

---

## Cluster #194: 2 functions (0.07%, cumul 45.75%)

- **Size bucket**: ?
- **Prologue**: `adc -> add -> add`
- **Top mnemonics**: `adc, add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x424761` (510 B)

- End VA: `0x42495f`
- Instructions: 3
- Top mnemonics: `{'add': 2, 'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x424761, 0x40e044`

---

## Cluster #195: 2 functions (0.07%, cumul 45.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x42e060` (767 B)

- End VA: `0x42e35f`
- Instructions: 83
- Top mnemonics: `{'mov': 38, 'push': 10, 'lea': 8, 'add': 4, 'call': 3, 'and': 3, 'movabs': 2, 'shl': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x42e060, 0x40f550`

---

## Cluster #196: 2 functions (0.07%, cumul 45.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x413d70` (32 B)

- End VA: `0x413d90`
- Instructions: 18
- Top mnemonics: `{'int3': 9, 'push': 3, 'mov': 1, 'call': 1, 'test': 1, 'sete': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x413d70, 0x439c10`

---

## Cluster #197: 2 functions (0.07%, cumul 45.97%)

- **Size bucket**: ?
- **Prologue**: `or`
- **Top mnemonics**: `or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `or`

### Representative function: `0x414c3b` (421 B)

- End VA: `0x414de0`
- Instructions: 1
- Top mnemonics: `{'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x414c3b, 0x42cb22`

---

## Cluster #198: 2 functions (0.07%, cumul 46.04%)

- **Size bucket**: ?
- **Prologue**: `push`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x415cc0` (2 B)

- End VA: `0x415cc2`
- Instructions: 1
- Top mnemonics: `{'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x415cc0, 0x434aa0`

---

## Cluster #199: 2 functions (0.07%, cumul 46.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x416780` (247 B)

- End VA: `0x416877`
- Instructions: 72
- Top mnemonics: `{'mov': 25, 'cmp': 9, 'push': 5, 'sub': 4, 'add': 4, 'movsd': 3, 'movups': 3, 'xorps': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x416780, 0x42c9b0`

---

## Cluster #200: 2 functions (0.07%, cumul 46.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x442bd0` (176 B)

- End VA: `0x442c80`
- Instructions: 66
- Top mnemonics: `{'push': 13, 'mov': 12, 'call': 8, 'int3': 7, 'test': 6, 'je': 6, 'add': 4, 'pop': 4}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 8

### All 2 VAs in cluster:

`0x442bd0, 0x416c70`

---

## Cluster #201: 2 functions (0.07%, cumul 46.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x417f10` (64 B)

- End VA: `0x417f50`
- Instructions: 23
- Top mnemonics: `{'mov': 12, 'int3': 6, 'movzx': 2, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x417f10, 0x47de80`

---

## Cluster #202: 2 functions (0.07%, cumul 46.34%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x41b100` (2672 B)

- End VA: `0x41bb70`
- Instructions: 761
- Top mnemonics: `{'mov': 178, 'push': 100, 'add': 95, 'cmp': 68, 'lea': 60, 'call': 55, 'jb': 37, 'sub': 32}`
- Direct calls: 50
- Indirect calls: 5
- IAT refs: []
- Callers: 3
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x41b100, 0x430f00`

---

## Cluster #203: 2 functions (0.07%, cumul 46.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x482020` (272 B)

- End VA: `0x482130`
- Instructions: 119
- Top mnemonics: `{'mov': 27, 'push': 19, 'cmp': 12, 'sub': 10, 'pop': 8, 'int3': 8, 'je': 5, 'lea': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x482020, 0x41dfc0`

---

## Cluster #204: 2 functions (0.07%, cumul 46.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x425570` (299 B)

- End VA: `0x42569b`
- Instructions: 44
- Top mnemonics: `{'mov': 21, 'movups': 9, 'push': 4, 'movaps': 3, 'and': 1, 'sub': 1, 'lea': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x425570, 0x41f3d0`

---

## Cluster #205: 2 functions (0.07%, cumul 46.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4553f0` (80 B)

- End VA: `0x455440`
- Instructions: 35
- Top mnemonics: `{'int3': 11, 'mov': 10, 'push': 4, 'call': 2, 'sub': 1, 'movabs': 1, 'cld': 1, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4553f0, 0x420e60`

---

## Cluster #206: 2 functions (0.07%, cumul 46.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x422130` (272 B)

- End VA: `0x422240`
- Instructions: 100
- Top mnemonics: `{'mov': 25, 'push': 16, 'int3': 12, 'add': 9, 'call': 8, 'pop': 7, 'sub': 4, 'lea': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 2 VAs in cluster:

`0x422130, 0x451a44`

---

## Cluster #207: 2 functions (0.07%, cumul 46.70%)

- **Size bucket**: ?
- **Prologue**: `add -> add`
- **Top mnemonics**: `add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x425498` (216 B)

- End VA: `0x425570`
- Instructions: 2
- Top mnemonics: `{'add': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x425498, 0x439f02`

---

## Cluster #208: 2 functions (0.07%, cumul 46.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sub`

### Representative function: `0x432b60` (15 B)

- End VA: `0x432b6f`
- Instructions: 6
- Top mnemonics: `{'push': 4, 'mov': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x432b60, 0x4282b0`

---

## Cluster #209: 2 functions (0.07%, cumul 46.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42f4a0` (549 B)

- End VA: `0x42f6c5`
- Instructions: 166
- Top mnemonics: `{'mov': 72, 'cmp': 17, 'push': 10, 'je': 10, 'jmp': 9, 'nop': 9, 'sub': 4, 'lea': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x42f4a0, 0x42ae10`

---

## Cluster #210: 2 functions (0.07%, cumul 46.92%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4331d0` (256 B)

- End VA: `0x4332d0`
- Instructions: 96
- Top mnemonics: `{'push': 26, 'mov': 11, 'add': 11, 'int3': 11, 'call': 8, 'je': 6, 'test': 4, 'cmp': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4331d0, 0x434310`

---

## Cluster #211: 2 functions (0.07%, cumul 47.00%)

- **Size bucket**: ?
- **Prologue**: `ret -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433460` (16 B)

- End VA: `0x433470`
- Instructions: 16
- Top mnemonics: `{'int3': 15, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x433460, 0x439b50`

---

## Cluster #212: 2 functions (0.07%, cumul 47.07%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4338d0` (128 B)

- End VA: `0x433950`
- Instructions: 60
- Top mnemonics: `{'mov': 12, 'int3': 9, 'test': 6, 'pop': 6, 'je': 4, 'push': 3, 'jne': 3, 'or': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 2 VAs in cluster:

`0x4338d0, 0x4345e0`

---

## Cluster #213: 2 functions (0.07%, cumul 47.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4387c0` (112 B)

- End VA: `0x438830`
- Instructions: 58
- Top mnemonics: `{'int3': 13, 'push': 11, 'mov': 7, 'pop': 5, 'cmp': 4, 'test': 3, 'jne': 3, 'ret': 3}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4387c0, 0x4547f0`

---

## Cluster #214: 2 functions (0.07%, cumul 47.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x438ba0` (272 B)

- End VA: `0x438cb0`
- Instructions: 108
- Top mnemonics: `{'mov': 20, 'push': 12, 'pop': 12, 'movups': 9, 'call': 8, 'int3': 8, 'test': 6, 'add': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x438ba0, 0x440170`

---

## Cluster #215: 2 functions (0.07%, cumul 47.29%)

- **Size bucket**: ?
- **Prologue**: `jmp -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4391e0` (16 B)

- End VA: `0x4391f0`
- Instructions: 12
- Top mnemonics: `{'int3': 11, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x4391e0, 0x49a370`

---

## Cluster #216: 2 functions (0.07%, cumul 47.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44ac60` (272 B)

- End VA: `0x44ad70`
- Instructions: 101
- Top mnemonics: `{'mov': 26, 'push': 11, 'test': 11, 'add': 10, 'pop': 8, 'jne': 7, 'call': 6, 'int3': 6}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x44ac60, 0x4391f0`

---

## Cluster #217: 2 functions (0.07%, cumul 47.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x464b90` (48 B)

- End VA: `0x464bc0`
- Instructions: 30
- Top mnemonics: `{'int3': 13, 'mov': 3, 'je': 3, 'test': 2, 'cmp': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x464b90, 0x439310`

---

## Cluster #218: 2 functions (0.07%, cumul 47.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439330` (48 B)

- End VA: `0x439360`
- Instructions: 28
- Top mnemonics: `{'int3': 13, 'mov': 6, 'test': 3, 'je': 2, 'push': 1, 'jne': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 28

### All 2 VAs in cluster:

`0x439330, 0x4430d0`

---

## Cluster #219: 2 functions (0.07%, cumul 47.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x45b170` (63 B)

- End VA: `0x45b1af`
- Instructions: 20
- Top mnemonics: `{'mov': 9, 'push': 6, 'sub': 1, 'movabs': 1, 'cld': 1, 'cmp': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x45b170, 0x439590`

---

## Cluster #220: 2 functions (0.07%, cumul 47.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xor`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43a010` (128 B)

- End VA: `0x43a090`
- Instructions: 55
- Top mnemonics: `{'mov': 11, 'int3': 10, 'pop': 7, 'push': 6, 'cmp': 5, 'xor': 3, 'jne': 2, 'ret': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x43a010, 0x441b90`

---

## Cluster #221: 2 functions (0.07%, cumul 47.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43a740` (32 B)

- End VA: `0x43a760`
- Instructions: 14
- Top mnemonics: `{'int3': 5, 'mov': 4, 'push': 1, 'cmp': 1, 'je': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x43a740, 0x47e7d0`

---

## Cluster #222: 2 functions (0.07%, cumul 47.80%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x467180` (64 B)

- End VA: `0x4671c0`
- Instructions: 34
- Top mnemonics: `{'int3': 9, 'mov': 5, 'push': 4, 'pop': 3, 'test': 2, 'je': 2, 'ret': 2, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x467180, 0x43c900`

---

## Cluster #223: 2 functions (0.07%, cumul 47.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43e7c0` (112 B)

- End VA: `0x43e830`
- Instructions: 49
- Top mnemonics: `{'int3': 12, 'mov': 9, 'push': 7, 'call': 6, 'add': 4, 'pop': 3, 'je': 2, 'cmp': 2}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x43e7c0, 0x43cac0`

---

## Cluster #224: 2 functions (0.07%, cumul 47.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x43cdf0` (208 B)

- End VA: `0x43cec0`
- Instructions: 63
- Top mnemonics: `{'mov': 20, 'call': 18, 'push': 12, 'add': 9, 'pop': 3, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 18
- IAT refs: []
- Callers: 6

### All 2 VAs in cluster:

`0x43cdf0, 0x44c7d1`

---

## Cluster #225: 2 functions (0.07%, cumul 48.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43d430` (400 B)

- End VA: `0x43d5c0`
- Instructions: 142
- Top mnemonics: `{'mov': 48, 'call': 19, 'test': 17, 'je': 16, 'push': 15, 'add': 10, 'pop': 8, 'movzx': 4}`
- Direct calls: 1
- Indirect calls: 18
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x43d430, 0x465b50`

---

## Cluster #226: 2 functions (0.07%, cumul 48.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x47d890` (1408 B)

- End VA: `0x47de10`
- Instructions: 431
- Top mnemonics: `{'push': 117, 'mov': 78, 'test': 46, 'call': 43, 'add': 39, 'jne': 35, 'je': 23, 'cmp': 13}`
- Direct calls: 37
- Indirect calls: 6
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x47d890, 0x43ee60`

---

## Cluster #227: 2 functions (0.07%, cumul 48.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4575b0` (224 B)

- End VA: `0x457690`
- Instructions: 98
- Top mnemonics: `{'push': 18, 'mov': 17, 'pop': 16, 'int3': 16, 'call': 6, 'add': 5, 'ret': 5, 'test': 4}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4575b0, 0x43f1e0`

---

## Cluster #228: 2 functions (0.07%, cumul 48.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43f6b0` (336 B)

- End VA: `0x43f800`
- Instructions: 164
- Top mnemonics: `{'int3': 39, 'mov': 28, 'push': 17, 'pop': 17, 'ret': 8, 'add': 7, 'cmp': 7, 'test': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x43f6b0, 0x457750`

---

## Cluster #229: 2 functions (0.07%, cumul 48.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43ff60` (48 B)

- End VA: `0x43ff90`
- Instructions: 19
- Top mnemonics: `{'mov': 5, 'push': 3, 'test': 2, 'je': 2, 'pop': 2, 'int3': 2, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x43ff60, 0x460d90`

---

## Cluster #230: 2 functions (0.07%, cumul 48.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440900` (112 B)

- End VA: `0x440970`
- Instructions: 42
- Top mnemonics: `{'int3': 13, 'mov': 9, 'push': 6, 'cmp': 3, 'je': 3, 'jmp': 2, 'jne': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x440900, 0x440210`

---

## Cluster #231: 2 functions (0.07%, cumul 48.46%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440630` (320 B)

- End VA: `0x440770`
- Instructions: 115
- Top mnemonics: `{'mov': 27, 'push': 16, 'call': 8, 'cmp': 8, 'add': 7, 'movups': 6, 'jne': 6, 'je': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x440630, 0x440280`

---

## Cluster #232: 2 functions (0.07%, cumul 48.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4413c0` (32 B)

- End VA: `0x4413e0`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'call': 2, 'pop': 2, 'push': 1, 'movabs': 1, 'add': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4413c0, 0x4413e0`

---

## Cluster #233: 2 functions (0.07%, cumul 48.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x447fc0` (112 B)

- End VA: `0x448030`
- Instructions: 48
- Top mnemonics: `{'mov': 13, 'push': 9, 'pop': 6, 'int3': 5, 'xor': 2, 'cmp': 2, 'call': 2, 'add': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x447fc0, 0x441400`

---

## Cluster #234: 2 functions (0.07%, cumul 48.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x441590` (240 B)

- End VA: `0x441680`
- Instructions: 92
- Top mnemonics: `{'mov': 31, 'push': 16, 'pop': 12, 'call': 8, 'add': 6, 'lea': 4, 'test': 3, 'jne': 3}`
- Direct calls: 4
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x441590, 0x442200`

---

## Cluster #235: 2 functions (0.07%, cumul 48.75%)

- **Size bucket**: ?
- **Prologue**: `movabs -> mov -> call -> call`
- **Top mnemonics**: `call, int3, movabs`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x442030` (32 B)

- End VA: `0x442050`
- Instructions: 17
- Top mnemonics: `{'int3': 11, 'call': 2, 'movabs': 1, 'mov': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x442030, 0x442050`

---

## Cluster #236: 2 functions (0.07%, cumul 48.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4459d0` (640 B)

- End VA: `0x445c50`
- Instructions: 198
- Top mnemonics: `{'mov': 66, 'push': 30, 'call': 21, 'je': 16, 'add': 13, 'cmp': 12, 'pop': 12, 'test': 10}`
- Direct calls: 5
- Indirect calls: 16
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4459d0, 0x442e50`

---

## Cluster #237: 2 functions (0.07%, cumul 48.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x443c10` (240 B)

- End VA: `0x443d00`
- Instructions: 108
- Top mnemonics: `{'push': 21, 'mov': 19, 'int3': 16, 'pop': 14, 'call': 8, 'add': 5, 'ret': 4, 'cmp': 3}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x443c10, 0x45a360`

---

## Cluster #238: 2 functions (0.07%, cumul 48.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x444ec0` (336 B)

- End VA: `0x445010`
- Instructions: 129
- Top mnemonics: `{'mov': 31, 'push': 15, 'cmp': 11, 'test': 9, 'je': 9, 'add': 8, 'pop': 8, 'sub': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x444ec0, 0x45ca90`

---

## Cluster #239: 2 functions (0.07%, cumul 49.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4485a0` (1248 B)

- End VA: `0x448a80`
- Instructions: 348
- Top mnemonics: `{'mov': 81, 'push': 72, 'call': 30, 'cmp': 23, 'pop': 20, 'add': 18, 'je': 14, 'xor': 12}`
- Direct calls: 29
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x4485a0, 0x454850`

---

## Cluster #240: 2 functions (0.07%, cumul 49.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x448be0` (288 B)

- End VA: `0x448d00`
- Instructions: 118
- Top mnemonics: `{'mov': 24, 'int3': 13, 'pop': 12, 'xor': 8, 'sub': 7, 'movups': 7, 'cmp': 6, 'push': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 2 VAs in cluster:

`0x448be0, 0x460f50`

---

## Cluster #241: 2 functions (0.07%, cumul 49.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x448d00` (128 B)

- End VA: `0x448d80`
- Instructions: 58
- Top mnemonics: `{'mov': 14, 'int3': 11, 'push': 7, 'pop': 6, 'test': 4, 'je': 3, 'jne': 3, 'cmp': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x448d00, 0x44af70`

---

## Cluster #242: 2 functions (0.07%, cumul 49.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44a9a0` (288 B)

- End VA: `0x44aac0`
- Instructions: 149
- Top mnemonics: `{'int3': 49, 'mov': 27, 'push': 19, 'pop': 13, 'ret': 7, 'call': 6, 'add': 4, 'cmp': 3}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x44a9a0, 0x448d80`

---

## Cluster #243: 2 functions (0.07%, cumul 49.34%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x464bc0` (192 B)

- End VA: `0x464c80`
- Instructions: 97
- Top mnemonics: `{'int3': 22, 'push': 19, 'mov': 17, 'pop': 8, 'call': 7, 'test': 5, 'add': 5, 'je': 3}`
- Direct calls: 3
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x464bc0, 0x4491e0`

---

## Cluster #244: 2 functions (0.07%, cumul 49.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x47cec9` (464 B)

- End VA: `0x47d099`
- Instructions: 175
- Top mnemonics: `{'push': 58, 'mov': 23, 'call': 14, 'je': 14, 'test': 13, 'pop': 8, 'cmp': 8, 'lea': 8}`
- Direct calls: 8
- Indirect calls: 6
- IAT refs: []
- Callers: 4

### All 2 VAs in cluster:

`0x47cec9, 0x449270`

---

## Cluster #245: 2 functions (0.07%, cumul 49.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45a1e0` (144 B)

- End VA: `0x45a270`
- Instructions: 58
- Top mnemonics: `{'push': 12, 'pop': 8, 'int3': 8, 'mov': 6, 'call': 4, 'add': 4, 'test': 3, 'ret': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x45a1e0, 0x449400`

---

## Cluster #246: 2 functions (0.07%, cumul 49.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465620` (128 B)

- End VA: `0x4656a0`
- Instructions: 60
- Top mnemonics: `{'mov': 14, 'pop': 11, 'push': 8, 'call': 8, 'int3': 7, 'add': 4, 'ret': 3, 'test': 2}`
- Direct calls: 0
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x465620, 0x44ad70`

---

## Cluster #247: 2 functions (0.07%, cumul 49.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44afd0` (160 B)

- End VA: `0x44b070`
- Instructions: 55
- Top mnemonics: `{'mov': 16, 'push': 8, 'pop': 6, 'call': 5, 'cmp': 4, 'add': 3, 'je': 3, 'ret': 3}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 34

### All 2 VAs in cluster:

`0x44afd0, 0x44b070`

---

## Cluster #248: 2 functions (0.07%, cumul 49.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44b8c0` (3636 B)

- End VA: `0x44c6f4`
- Instructions: 964
- Top mnemonics: `{'mov': 323, 'push': 80, 'test': 73, 'je': 68, 'call': 55, 'cmp': 53, 'add': 38, 'jmp': 31}`
- Direct calls: 9
- Indirect calls: 46
- IAT refs: []
- Callers: 4

### All 2 VAs in cluster:

`0x44b8c0, 0x467350`

---

## Cluster #249: 2 functions (0.07%, cumul 49.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44c763` (9 B)

- End VA: `0x44c76c`
- Instructions: 4
- Top mnemonics: `{'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x44c763, 0x49e00f`

---

## Cluster #250: 2 functions (0.07%, cumul 49.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44caed` (40 B)

- End VA: `0x44cb15`
- Instructions: 15
- Top mnemonics: `{'push': 3, 'pop': 3, 'mov': 2, 'cmp': 2, 'call': 2, 'je': 1, 'jne': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x44caed, 0x44cf59`

---

## Cluster #251: 2 functions (0.07%, cumul 49.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x478f83` (72 B)

- End VA: `0x478fcb`
- Instructions: 31
- Top mnemonics: `{'mov': 13, 'push': 4, 'pop': 3, 'cmp': 2, 'call': 2, 'je': 1, 'jle': 1, 'dec': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478f83, 0x44cd03`

---

## Cluster #252: 2 functions (0.07%, cumul 50.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4514ef` (44 B)

- End VA: `0x45151b`
- Instructions: 20
- Top mnemonics: `{'push': 5, 'pop': 5, 'mov': 3, 'lea': 2, 'call': 2, 'cmp': 1, 'jb': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 10

### All 2 VAs in cluster:

`0x4514ef, 0x44cef1`

---

## Cluster #253: 2 functions (0.07%, cumul 50.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `(none)`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d351` (30 B)

- End VA: `0x44d36f`
- Instructions: 6
- Top mnemonics: `{'mov': 5, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x44d351, 0x4515d4`

---

## Cluster #254: 2 functions (0.07%, cumul 50.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d648` (35 B)

- End VA: `0x44d66b`
- Instructions: 14
- Top mnemonics: `{'push': 4, 'mov': 2, 'call': 2, 'cmp': 1, 'ja': 1, 'jmp': 1, 'sub': 1, 'pop': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x44d648, 0x46acdf`

---

## Cluster #255: 2 functions (0.07%, cumul 50.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> or`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d66b` (49 B)

- End VA: `0x44d69c`
- Instructions: 23
- Top mnemonics: `{'mov': 7, 'cmp': 3, 'push': 2, 'ja': 2, 'pop': 2, 'or': 1, 'shr': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 2 VAs in cluster:

`0x44d66b, 0x46ad02`

---

## Cluster #256: 2 functions (0.07%, cumul 50.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jbe`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46ad5d` (55 B)

- End VA: `0x46ad94`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'push': 3, 'pop': 3, 'call': 2, 'cmp': 1, 'jbe': 1, 'lea': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 40

### All 2 VAs in cluster:

`0x46ad5d, 0x44d6c4`

---

## Cluster #257: 2 functions (0.07%, cumul 50.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> lea`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x46c152` (73 B)

- End VA: `0x46c19b`
- Instructions: 34
- Top mnemonics: `{'push': 8, 'mov': 5, 'pop': 5, 'lea': 3, 'call': 3, 'add': 2, 'test': 2, 'jne': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 2 VAs in cluster:

`0x46c152, 0x44de69`

---

## Cluster #258: 2 functions (0.07%, cumul 50.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> lea`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x47ab25` (259 B)

- End VA: `0x47ac28`
- Instructions: 89
- Top mnemonics: `{'mov': 36, 'call': 13, 'push': 11, 'lea': 10, 'pop': 8, 'cmp': 5, 'jbe': 2, 'jb': 2}`
- Direct calls: 5
- Indirect calls: 8
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x47ab25, 0x44eb75`

---

## Cluster #259: 2 functions (0.07%, cumul 50.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44fbc6` (122 B)

- End VA: `0x44fc40`
- Instructions: 51
- Top mnemonics: `{'int3': 15, 'mov': 10, 'call': 6, 'push': 4, 'test': 3, 'je': 3, 'xor': 2, 'pop': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x44fbc6, 0x451b47`

---

## Cluster #260: 2 functions (0.07%, cumul 50.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x478f16` (60 B)

- End VA: `0x478f52`
- Instructions: 27
- Top mnemonics: `{'mov': 10, 'pop': 3, 'push': 2, 'cmp': 2, 'movzx': 2, 'ret': 2, 'call': 2, 'je': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478f16, 0x451278`

---

## Cluster #261: 2 functions (0.07%, cumul 50.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x478f52` (49 B)

- End VA: `0x478f83`
- Instructions: 23
- Top mnemonics: `{'mov': 8, 'pop': 3, 'push': 2, 'movzx': 2, 'ret': 2, 'call': 2, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478f52, 0x4512b1`

---

## Cluster #262: 2 functions (0.07%, cumul 50.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45180f` (20 B)

- End VA: `0x451823`
- Instructions: 8
- Top mnemonics: `{'mov': 5, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x45180f, 0x49dc92`

---

## Cluster #263: 2 functions (0.07%, cumul 50.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x451f02` (93 B)

- End VA: `0x451f5f`
- Instructions: 11
- Top mnemonics: `{'push': 4, 'movabs': 2, 'mov': 1, 'and': 1, 'xor': 1, 'lea': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x451f02, 0x45195e`

---

## Cluster #264: 2 functions (0.07%, cumul 50.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x478cbf` (138 B)

- End VA: `0x478d49`
- Instructions: 55
- Top mnemonics: `{'push': 15, 'mov': 13, 'call': 6, 'pop': 5, 'lea': 3, 'add': 3, 'cmp': 2, 'ja': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478cbf, 0x4519f8`

---

## Cluster #265: 2 functions (0.07%, cumul 50.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4529bd` (236 B)

- End VA: `0x452aa9`
- Instructions: 91
- Top mnemonics: `{'mov': 20, 'push': 14, 'test': 8, 'jmp': 6, 'movzx': 6, 'jne': 5, 'call': 5, 'pop': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4529bd, 0x46a7fd`

---

## Cluster #266: 2 functions (0.07%, cumul 51.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x483a19` (111 B)

- End VA: `0x483a88`
- Instructions: 48
- Top mnemonics: `{'mov': 16, 'cmp': 6, 'push': 5, 'pop': 3, 'test': 2, 'add': 2, 'ja': 2, 'js': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x483a19, 0x452e6a`

---

## Cluster #267: 2 functions (0.07%, cumul 51.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4530c0` (288 B)

- End VA: `0x4531e0`
- Instructions: 109
- Top mnemonics: `{'mov': 16, 'int3': 11, 'pop': 9, 'add': 8, 'je': 7, 'jne': 6, 'test': 5, 'cmp': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4530c0, 0x452fa0`

---

## Cluster #268: 2 functions (0.07%, cumul 51.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4531e0` (320 B)

- End VA: `0x453320`
- Instructions: 127
- Top mnemonics: `{'mov': 19, 'int3': 17, 'pop': 13, 'sub': 10, 'je': 8, 'test': 5, 'jne': 5, 'cmp': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4531e0, 0x453320`

---

## Cluster #269: 2 functions (0.07%, cumul 51.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454ad0` (96 B)

- End VA: `0x454b30`
- Instructions: 45
- Top mnemonics: `{'int3': 15, 'push': 9, 'je': 4, 'call': 4, 'add': 3, 'mov': 2, 'test': 2, 'cmp': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 2 VAs in cluster:

`0x454ad0, 0x454e20`

---

## Cluster #270: 2 functions (0.07%, cumul 51.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45d2d0` (1232 B)

- End VA: `0x45d7a0`
- Instructions: 363
- Top mnemonics: `{'push': 115, 'mov': 90, 'call': 29, 'test': 20, 'add': 12, 'lea': 12, 'jmp': 11, 'jl': 10}`
- Direct calls: 29
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x45d2d0, 0x454e80`

---

## Cluster #271: 2 functions (0.07%, cumul 51.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x455a20` (6880 B)

- End VA: `0x457500`
- Instructions: 2150
- Top mnemonics: `{'mov': 488, 'push': 410, 'call': 184, 'test': 153, 'add': 148, 'je': 116, 'cmp': 115, 'jne': 110}`
- Direct calls: 148
- Indirect calls: 36
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 2 VAs in cluster:

`0x455a20, 0x45aff0`

---

## Cluster #272: 2 functions (0.07%, cumul 51.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x459950` (96 B)

- End VA: `0x4599b0`
- Instructions: 37
- Top mnemonics: `{'int3': 11, 'cmp': 6, 'mov': 5, 'pop': 3, 'ret': 3, 'je': 2, 'jne': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x459950, 0x49e9d0`

---

## Cluster #273: 2 functions (0.07%, cumul 51.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45a170` (64 B)

- End VA: `0x45a1b0`
- Instructions: 29
- Top mnemonics: `{'int3': 7, 'mov': 6, 'cmp': 4, 'je': 4, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x45a170, 0x480920`

---

## Cluster #274: 2 functions (0.07%, cumul 51.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45c510` (192 B)

- End VA: `0x45c5d0`
- Instructions: 41
- Top mnemonics: `{'mov': 16, 'int3': 7, 'push': 4, 'movups': 4, 'sub': 2, 'call': 2, 'pop': 2, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x45c510, 0x460790`

---

## Cluster #275: 2 functions (0.07%, cumul 51.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45c5d0` (80 B)

- End VA: `0x45c620`
- Instructions: 30
- Top mnemonics: `{'mov': 11, 'int3': 3, 'push': 2, 'test': 2, 'pop': 2, 'sub': 1, 'jl': 1, 'jg': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x45c5d0, 0x45c620`

---

## Cluster #276: 2 functions (0.07%, cumul 51.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45cd70` (592 B)

- End VA: `0x45cfc0`
- Instructions: 232
- Top mnemonics: `{'mov': 58, 'push': 42, 'pop': 16, 'add': 15, 'shr': 11, 'adc': 10, 'shrd': 9, 'cmp': 8}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 2 VAs in cluster:

`0x45cd70, 0x45cb60`

---

## Cluster #277: 2 functions (0.07%, cumul 51.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4671c0` (400 B)

- End VA: `0x467350`
- Instructions: 144
- Top mnemonics: `{'mov': 32, 'push': 15, 'cmp': 13, 'pop': 12, 'call': 10, 'jne': 9, 'int3': 8, 'test': 7}`
- Direct calls: 8
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4671c0, 0x45dfd0`

---

## Cluster #278: 2 functions (0.07%, cumul 51.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x461190` (512 B)

- End VA: `0x461390`
- Instructions: 169
- Top mnemonics: `{'mov': 67, 'push': 20, 'call': 17, 'test': 13, 'je': 10, 'add': 8, 'pop': 7, 'int3': 6}`
- Direct calls: 2
- Indirect calls: 15
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x461190, 0x47e640`

---

## Cluster #279: 2 functions (0.07%, cumul 51.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x461a00` (3456 B)

- End VA: `0x462780`
- Instructions: 1062
- Top mnemonics: `{'mov': 287, 'push': 221, 'call': 96, 'add': 63, 'int3': 59, 'cmp': 46, 'lea': 42, 'test': 38}`
- Direct calls: 59
- Indirect calls: 37
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x461a00, 0x4840d0`

---

## Cluster #280: 2 functions (0.07%, cumul 52.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x483b0c` (38 B)

- End VA: `0x483b32`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'push': 1, 'sub': 1, 'lea': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x483b0c, 0x466260`

---

## Cluster #281: 2 functions (0.07%, cumul 52.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x467b20` (288 B)

- End VA: `0x467c40`
- Instructions: 113
- Top mnemonics: `{'push': 33, 'mov': 17, 'pop': 16, 'call': 14, 'add': 10, 'int3': 7, 'test': 4, 'ret': 4}`
- Direct calls: 6
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x467b20, 0x481f70`

---

## Cluster #282: 2 functions (0.07%, cumul 52.20%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> ret`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x46a49f` (12 B)

- End VA: `0x46a4ab`
- Instructions: 3
- Top mnemonics: `{'push': 1, 'call': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x46a49f, 0x4838e8`

---

## Cluster #283: 2 functions (0.07%, cumul 52.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> lea -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x46a76e` (54 B)

- End VA: `0x46a7a4`
- Instructions: 10
- Top mnemonics: `{'push': 5, 'mov': 2, 'lea': 1, 'sub': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x46a76e, 0x46a7a4`

---

## Cluster #284: 2 functions (0.07%, cumul 52.34%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46e02b` (295 B)

- End VA: `0x46e152`
- Instructions: 129
- Top mnemonics: `{'push': 26, 'mov': 26, 'int3': 26, 'call': 11, 'pop': 8, 'ret': 5, 'add': 4, 'test': 4}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x46e02b, 0x472b3b`

---

## Cluster #285: 2 functions (0.07%, cumul 52.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> movzx`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x46f521` (334 B)

- End VA: `0x46f66f`
- Instructions: 108
- Top mnemonics: `{'mov': 30, 'lea': 12, 'push': 11, 'call': 11, 'cmp': 10, 'xor': 5, 'sub': 4, 'stosd': 4}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x46f521, 0x473ff1`

---

## Cluster #286: 2 functions (0.07%, cumul 52.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x478d49` (107 B)

- End VA: `0x478db4`
- Instructions: 46
- Top mnemonics: `{'push': 15, 'mov': 11, 'call': 6, 'pop': 5, 'add': 3, 'sub': 1, 'lea': 1, 'rep movsd': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478d49, 0x47c937`

---

## Cluster #287: 2 functions (0.07%, cumul 52.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x478db4` (100 B)

- End VA: `0x478e18`
- Instructions: 40
- Top mnemonics: `{'mov': 10, 'push': 8, 'pop': 7, 'call': 6, 'lea': 2, 'ret': 2, 'sub': 1, 'rep movsd': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x478db4, 0x4825b0`

---

## Cluster #288: 2 functions (0.07%, cumul 52.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x47ef80` (240 B)

- End VA: `0x47f070`
- Instructions: 10
- Top mnemonics: `{'push': 4, 'mov': 3, 'test': 1, 'je': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x47ef80, 0x47f5a0`

---

## Cluster #289: 2 functions (0.07%, cumul 52.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x483b6c` (106 B)

- End VA: `0x483bd6`
- Instructions: 25
- Top mnemonics: `{'mov': 16, 'push': 2, 'sub': 1, 'cmp': 1, 'jne': 1, 'xor': 1, 'jmp': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x483b6c, 0x480d70`

---

## Cluster #290: 2 functions (0.07%, cumul 52.78%)

- **Size bucket**: ?
- **Prologue**: `call -> add -> ret`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483ed8` (9 B)

- End VA: `0x483ee1`
- Instructions: 3
- Top mnemonics: `{'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x483ed8, 0x483ee1`

---

## Cluster #291: 2 functions (0.07%, cumul 52.86%)

- **Size bucket**: ?
- **Prologue**: `movabs -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x48428c` (20 B)

- End VA: `0x4842a0`
- Instructions: 12
- Top mnemonics: `{'int3': 11, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x48428c, 0x496e50`

---

## Cluster #292: 2 functions (0.07%, cumul 52.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x488c60` (70 B)

- End VA: `0x488ca6`
- Instructions: 30
- Top mnemonics: `{'mov': 10, 'test': 4, 'pop': 3, 'je': 3, 'push': 2, 'call': 2, 'ret': 2, 'lea': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x488c60, 0x499479`

---

## Cluster #293: 2 functions (0.07%, cumul 53.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x489180` (96 B)

- End VA: `0x4891e0`
- Instructions: 41
- Top mnemonics: `{'mov': 11, 'push': 7, 'int3': 5, 'call': 4, 'pop': 3, 'cmp': 2, 'jne': 2, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x489180, 0x492a20`

---

## Cluster #294: 2 functions (0.07%, cumul 53.08%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4896e2` (159 B)

- End VA: `0x489781`
- Instructions: 66
- Top mnemonics: `{'push': 23, 'mov': 15, 'cmp': 3, 'xor': 3, 'call': 3, 'add': 3, 'jmp': 3, 'pop': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4896e2, 0x489781`

---

## Cluster #295: 2 functions (0.07%, cumul 53.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> shr -> test`
- **Top mnemonics**: `shr, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48a630` (29 B)

- End VA: `0x48a64d`
- Instructions: 10
- Top mnemonics: `{'mov': 3, 'shr': 1, 'test': 1, 'je': 1, 'or': 1, 'push': 1, 'call': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 2 VAs in cluster:

`0x48a630, 0x48b57f`

---

## Cluster #296: 2 functions (0.07%, cumul 53.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48a64d` (22 B)

- End VA: `0x48a663`
- Instructions: 5
- Top mnemonics: `{'mov': 2, 'push': 1, 'call': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x48a64d, 0x48b59c`

---

## Cluster #297: 2 functions (0.07%, cumul 53.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1f4f` (384 B)

- End VA: `0x4a20cf`
- Instructions: 158
- Top mnemonics: `{'push': 59, 'mov': 24, 'jmp': 10, 'cmp': 10, 'je': 10, 'pop': 8, 'call': 7, 'add': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4a1f4f, 0x48a663`

---

## Cluster #298: 2 functions (0.07%, cumul 53.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `add`

### Representative function: `0x48c69a` (600 B)

- End VA: `0x48c8f2`
- Instructions: 185
- Top mnemonics: `{'mov': 48, 'push': 21, 'jmp': 18, 'je': 13, 'cmp': 10, 'or': 10, 'lea': 8, 'test': 8}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x48c69a, 0x48a808`

---

## Cluster #299: 2 functions (0.07%, cumul 53.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a9f2c` (249 B)

- End VA: `0x4aa025`
- Instructions: 112
- Top mnemonics: `{'push': 28, 'mov': 27, 'test': 9, 'jmp': 6, 'pop': 5, 'jne': 4, 'call': 4, 'add': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x4a9f2c, 0x48b15e`

---

## Cluster #300: 2 functions (0.07%, cumul 53.52%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> mov -> ret`
- **Top mnemonics**: `cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d898` (25 B)

- End VA: `0x48d8b1`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'ret': 2, 'cmp': 1, 'jne': 1, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x48d898, 0x48b963`

---

## Cluster #301: 2 functions (0.07%, cumul 53.59%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> call -> mov`
- **Top mnemonics**: `call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490470` (28 B)

- End VA: `0x49048c`
- Instructions: 9
- Top mnemonics: `{'call': 2, 'mov': 2, 'ret': 2, 'cmp': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x490470, 0x48c949`

---

## Cluster #302: 2 functions (0.07%, cumul 53.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, jb`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x498b2b` (1571 B)

- End VA: `0x49914e`
- Instructions: 505
- Top mnemonics: `{'cmp': 93, 'mov': 80, 'jb': 53, 'lea': 30, 'jmp': 30, 'add': 29, 'movzx': 28, 'push': 27}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x498b2b, 0x48c992`

---

## Cluster #303: 2 functions (0.07%, cumul 53.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d441` (165 B)

- End VA: `0x48d4e6`
- Instructions: 68
- Top mnemonics: `{'mov': 23, 'push': 9, 'add': 5, 'lea': 4, 'pop': 4, 'sub': 2, 'test': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x48d441, 0x48d753`

---

## Cluster #304: 2 functions (0.07%, cumul 53.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ab792` (114 B)

- End VA: `0x4ab804`
- Instructions: 49
- Top mnemonics: `{'mov': 11, 'push': 11, 'call': 6, 'pop': 5, 'jmp': 3, 'test': 2, 'cmp': 2, 'jne': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4ab792, 0x48d8b1`

---

## Cluster #305: 2 functions (0.07%, cumul 53.88%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> or -> mov`
- **Top mnemonics**: `cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48ded1` (23 B)

- End VA: `0x48dee8`
- Instructions: 8
- Top mnemonics: `{'mov': 2, 'ret': 2, 'cmp': 1, 'je': 1, 'or': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x48ded1, 0x48dee8`

---

## Cluster #306: 2 functions (0.07%, cumul 53.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, movzx`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48df34` (64 B)

- End VA: `0x48df74`
- Instructions: 23
- Top mnemonics: `{'mov': 6, 'call': 2, 'movzx': 2, 'shl': 2, 'or': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x48df34, 0x48deff`

---

## Cluster #307: 2 functions (0.07%, cumul 54.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x490644` (148 B)

- End VA: `0x4906d8`
- Instructions: 61
- Top mnemonics: `{'mov': 21, 'push': 7, 'cmp': 5, 'lea': 4, 'ja': 4, 'add': 4, 'movsx': 3, 'jmp': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x490644, 0x4a9dee`

---

## Cluster #308: 2 functions (0.07%, cumul 54.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490d9a` (72 B)

- End VA: `0x490de2`
- Instructions: 28
- Top mnemonics: `{'push': 6, 'mov': 5, 'call': 4, 'sub': 2, 'je': 2, 'jmp': 2, 'pop': 2, 'cmp': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x490d9a, 0x49a6de`

---

## Cluster #309: 2 functions (0.07%, cumul 54.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4913e0` (376 B)

- End VA: `0x491558`
- Instructions: 135
- Top mnemonics: `{'mov': 40, 'je': 14, 'cmp': 13, 'push': 12, 'jne': 8, 'lea': 8, 'call': 8, 'or': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4913e0, 0x491274`

---

## Cluster #310: 2 functions (0.07%, cumul 54.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x491c7d` (1133 B)

- End VA: `0x4920ea`
- Instructions: 413
- Top mnemonics: `{'mov': 137, 'cmp': 55, 'push': 27, 'call': 26, 'jmp': 25, 'sub': 24, 'je': 20, 'jne': 16}`
- Direct calls: 26
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x491c7d, 0x49c52c`

---

## Cluster #311: 2 functions (0.07%, cumul 54.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x493083` (65 B)

- End VA: `0x4930c4`
- Instructions: 33
- Top mnemonics: `{'push': 12, 'pop': 4, 'mov': 3, 'cmp': 2, 'lea': 2, 'call': 2, 'xor': 1, 'jle': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 2 VAs in cluster:

`0x493083, 0x492395`

---

## Cluster #312: 2 functions (0.07%, cumul 54.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494153` (53 B)

- End VA: `0x494188`
- Instructions: 25
- Top mnemonics: `{'push': 11, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1, 'test': 1, 'jne': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x494153, 0x492546`

---

## Cluster #313: 2 functions (0.07%, cumul 54.47%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> call`
- **Top mnemonics**: `add, call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4926e1` (15 B)

- End VA: `0x4926f0`
- Instructions: 6
- Top mnemonics: `{'push': 3, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x4926e1, 0x4926f0`

---

## Cluster #314: 2 functions (0.07%, cumul 54.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x493b70` (254 B)

- End VA: `0x493c6e`
- Instructions: 85
- Top mnemonics: `{'mov': 26, 'push': 13, 'test': 7, 'call': 6, 'add': 6, 'jne': 5, 'je': 4, 'pop': 4}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x493b70, 0x4a936f`

---

## Cluster #315: 2 functions (0.07%, cumul 54.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4a5042` (103 B)

- End VA: `0x4a50a9`
- Instructions: 49
- Top mnemonics: `{'mov': 13, 'push': 8, 'pop': 5, 'lea': 3, 'xor': 2, 'test': 2, 'cmovns': 2, 'add': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a5042, 0x493c6e`

---

## Cluster #316: 2 functions (0.07%, cumul 54.69%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> mov -> test`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49499c` (21 B)

- End VA: `0x4949b1`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'call': 1, 'test': 1, 'lea': 1, 'cmovne': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 234
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x49499c, 0x4949b1`

---

## Cluster #317: 2 functions (0.07%, cumul 54.76%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49a18d` (483 B)

- End VA: `0x49a370`
- Instructions: 184
- Top mnemonics: `{'mov': 43, 'push': 21, 'int3': 15, 'je': 14, 'cmp': 13, 'test': 10, 'call': 9, 'sub': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x49a18d, 0x494af0`

---

## Cluster #318: 2 functions (0.07%, cumul 54.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x495474` (130 B)

- End VA: `0x4954f6`
- Instructions: 59
- Top mnemonics: `{'mov': 17, 'cmp': 10, 'push': 4, 'jmp': 4, 'pop': 4, 'jg': 3, 'jl': 3, 'jae': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x495474, 0x4966cb`

---

## Cluster #319: 2 functions (0.07%, cumul 54.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4956bb` (160 B)

- End VA: `0x49575b`
- Instructions: 59
- Top mnemonics: `{'push': 14, 'mov': 13, 'call': 5, 'pop': 5, 'xor': 4, 'je': 4, 'cmp': 3, 'add': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4956bb, 0x49a0ca`

---

## Cluster #320: 2 functions (0.07%, cumul 54.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49611c` (148 B)

- End VA: `0x4961b0`
- Instructions: 73
- Top mnemonics: `{'int3': 28, 'push': 14, 'mov': 5, 'call': 5, 'lea': 3, 'add': 3, 'pop': 3, 'ret': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x49611c, 0x4acd70`

---

## Cluster #321: 2 functions (0.07%, cumul 55.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> imul`
- **Top mnemonics**: `imul, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4961e1` (23 B)

- End VA: `0x4961f8`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'push': 2, 'imul': 1, 'add': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 29
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x4961e1, 0x4961f8`

---

## Cluster #322: 2 functions (0.07%, cumul 55.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ac335` (112 B)

- End VA: `0x4ac3a5`
- Instructions: 43
- Top mnemonics: `{'cmp': 7, 'je': 7, 'mov': 6, 'push': 5, 'pop': 4, 'jmp': 3, 'ret': 3, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4ac335, 0x496d0d`

---

## Cluster #323: 2 functions (0.07%, cumul 55.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4aa025` (35 B)

- End VA: `0x4aa048`
- Instructions: 17
- Top mnemonics: `{'mov': 5, 'cmp': 2, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1, 'jmp': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x4aa025, 0x496e9a`

---

## Cluster #324: 2 functions (0.07%, cumul 55.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a236b` (178 B)

- End VA: `0x4a241d`
- Instructions: 70
- Top mnemonics: `{'mov': 16, 'and': 11, 'push': 5, 'pop': 5, 'xor': 5, 'cmp': 4, 'jmp': 3, 'movsx': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a236b, 0x496eb5`

---

## Cluster #325: 2 functions (0.07%, cumul 55.35%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49aeaa` (404 B)

- End VA: `0x49b03e`
- Instructions: 163
- Top mnemonics: `{'mov': 36, 'push': 26, 'test': 13, 'je': 11, 'pop': 9, 'cmp': 9, 'xor': 7, 'sub': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x49aeaa, 0x4970d6`

---

## Cluster #326: 2 functions (0.07%, cumul 55.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4975b7` (135 B)

- End VA: `0x49763e`
- Instructions: 53
- Top mnemonics: `{'push': 13, 'lea': 11, 'mov': 6, 'call': 4, 'cmp': 2, 'jne': 2, 'jmp': 2, 'test': 2}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x4975b7, 0x49f6a2`

---

## Cluster #327: 2 functions (0.07%, cumul 55.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49763e` (158 B)

- End VA: `0x4976dc`
- Instructions: 79
- Top mnemonics: `{'push': 21, 'mov': 16, 'pop': 9, 'movzx': 6, 'int3': 5, 'call': 4, 'test': 4, 'add': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x49763e, 0x4a9c6f`

---

## Cluster #328: 2 functions (0.07%, cumul 55.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4977af` (17 B)

- End VA: `0x4977c0`
- Instructions: 11
- Top mnemonics: `{'int3': 6, 'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4977af, 0x49b3e0`

---

## Cluster #329: 2 functions (0.07%, cumul 55.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ad49c` (116 B)

- End VA: `0x4ad510`
- Instructions: 63
- Top mnemonics: `{'push': 16, 'int3': 14, 'pop': 7, 'mov': 6, 'test': 5, 'call': 3, 'jle': 2, 'je': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4ad49c, 0x4977c0`

---

## Cluster #330: 2 functions (0.07%, cumul 55.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x499300` (44 B)

- End VA: `0x49932c`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'call': 2, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x499300, 0x4a3180`

---

## Cluster #331: 2 functions (0.07%, cumul 55.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49ad57` (118 B)

- End VA: `0x49adcd`
- Instructions: 43
- Top mnemonics: `{'mov': 12, 'push': 11, 'pop': 7, 'call': 5, 'xor': 1, 'cmp': 1, 'jne': 1, 'add': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x49ad57, 0x4a6e5a`

---

## Cluster #332: 2 functions (0.07%, cumul 55.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> xor`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49bef0` (70 B)

- End VA: `0x49bf36`
- Instructions: 35
- Top mnemonics: `{'push': 10, 'mov': 6, 'add': 4, 'or': 3, 'lea': 2, 'je': 2, 'xor': 1, 'bts': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 2 VAs in cluster:

`0x49bef0, 0x49c290`

---

## Cluster #333: 2 functions (0.07%, cumul 55.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `movzx, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49ce8f` (212 B)

- End VA: `0x49cf63`
- Instructions: 66
- Top mnemonics: `{'movzx': 12, 'mov': 9, 'push': 9, 'cmp': 6, 'jmp': 6, 'je': 4, 'lea': 4, 'jne': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 2 VAs in cluster:

`0x49ce8f, 0x49c954`

---

## Cluster #334: 2 functions (0.07%, cumul 56.01%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a6160` (256 B)

- End VA: `0x4a6260`
- Instructions: 99
- Top mnemonics: `{'mov': 21, 'int3': 14, 'movzx': 13, 'or': 11, 'test': 7, 'cmove': 6, 'push': 4, 'cmp': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a6160, 0x49d390`

---

## Cluster #335: 2 functions (0.07%, cumul 56.08%)

- **Size bucket**: ?
- **Prologue**: `call -> test -> je -> ret`
- **Top mnemonics**: `call, je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49da97` (14 B)

- End VA: `0x49daa5`
- Instructions: 4
- Top mnemonics: `{'call': 1, 'test': 1, 'je': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 42
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x49da97, 0x49ef4a`

---

## Cluster #336: 2 functions (0.07%, cumul 56.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49dcad` (19 B)

- End VA: `0x49dcc0`
- Instructions: 8
- Top mnemonics: `{'push': 3, 'mov': 2, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 2 VAs in cluster:

`0x49dcad, 0x49dc9d`

---

## Cluster #337: 2 functions (0.07%, cumul 56.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49ec90` (80 B)

- End VA: `0x49ece0`
- Instructions: 36
- Top mnemonics: `{'int3': 13, 'push': 6, 'mov': 4, 'call': 4, 'pop': 3, 'cmp': 1, 'je': 1, 'test': 1}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 178

### All 2 VAs in cluster:

`0x49ec90, 0x4abb40`

---

## Cluster #338: 2 functions (0.07%, cumul 56.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a08f0` (96 B)

- End VA: `0x4a0950`
- Instructions: 39
- Top mnemonics: `{'push': 7, 'test': 5, 'mov': 4, 'je': 4, 'pop': 4, 'call': 4, 'xor': 3, 'jmp': 2}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 30

### All 2 VAs in cluster:

`0x4a08f0, 0x49ece0`

---

## Cluster #339: 2 functions (0.07%, cumul 56.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a948a` (673 B)

- End VA: `0x4a972b`
- Instructions: 236
- Top mnemonics: `{'mov': 56, 'push': 48, 'cmp': 20, 'test': 17, 'je': 14, 'jne': 14, 'jmp': 10, 'add': 10}`
- Direct calls: 8
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a948a, 0x4a11b8`

---

## Cluster #340: 2 functions (0.07%, cumul 56.45%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> ret`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a1510` (33 B)

- End VA: `0x4a1531`
- Instructions: 15
- Top mnemonics: `{'pop': 5, 'mov': 3, 'call': 2, 'ret': 2, 'push': 1, 'leave': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a1510, 0x4a44d0`

---

## Cluster #341: 2 functions (0.07%, cumul 56.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a2c29` (304 B)

- End VA: `0x4a2d59`
- Instructions: 109
- Top mnemonics: `{'push': 22, 'mov': 20, 'cmp': 11, 'test': 7, 'xor': 7, 'je': 6, 'jmp': 6, 'jne': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 2 VAs in cluster:

`0x4a2c29, 0x4a2f53`

---

## Cluster #342: 2 functions (0.07%, cumul 56.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4ad2b8` (407 B)

- End VA: `0x4ad44f`
- Instructions: 151
- Top mnemonics: `{'push': 32, 'mov': 30, 'call': 12, 'pop': 12, 'cmp': 10, 'test': 9, 'je': 8, 'jmp': 7}`
- Direct calls: 10
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4ad2b8, 0x4a333f`

---

## Cluster #343: 2 functions (0.07%, cumul 56.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a37f1` (796 B)

- End VA: `0x4a3b0d`
- Instructions: 286
- Top mnemonics: `{'mov': 62, 'push': 58, 'call': 31, 'pop': 30, 'je': 18, 'cmp': 18, 'lea': 13, 'jne': 9}`
- Direct calls: 31
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 2 VAs in cluster:

`0x4a37f1, 0x4a42a5`

---

## Cluster #344: 2 functions (0.07%, cumul 56.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a54e1` (242 B)

- End VA: `0x4a55d3`
- Instructions: 96
- Top mnemonics: `{'mov': 19, 'push': 18, 'pop': 11, 'call': 9, 'jne': 4, 'test': 4, 'int3': 4, 'xor': 3}`
- Direct calls: 7
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a54e1, 0x4a8662`

---

## Cluster #345: 2 functions (0.07%, cumul 56.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a6430` (32 B)

- End VA: `0x4a6450`
- Instructions: 23
- Top mnemonics: `{'int3': 13, 'mov': 3, 'push': 2, 'fnstsw': 1, 'fnclex': 1, 'movsx': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4a6430, 0x4a6480`

---

## Cluster #346: 2 functions (0.07%, cumul 56.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a824a` (102 B)

- End VA: `0x4a82b0`
- Instructions: 41
- Top mnemonics: `{'push': 13, 'mov': 7, 'call': 6, 'pop': 4, 'test': 3, 'jne': 2, 'jmp': 1, 'cmp': 1}`
- Direct calls: 3
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 2 VAs in cluster:

`0x4a824a, 0x4a82b0`

---

## Cluster #347: 2 functions (0.07%, cumul 56.96%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> test -> je`
- **Top mnemonics**: `and, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ac1ef` (70 B)

- End VA: `0x4ac235`
- Instructions: 23
- Top mnemonics: `{'mov': 8, 'and': 3, 'je': 2, 'sar': 2, 'imul': 2, 'cmp': 1, 'test': 1, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 2 VAs in cluster:

`0x4ac1ef, 0x4ac2ca`

---

## Cluster #348: 1 functions (0.04%, cumul 57.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x401280` (512 B)

- End VA: `0x401480`
- Instructions: 164
- Top mnemonics: `{'push': 52, 'call': 20, 'mov': 19, 'je': 17, 'test': 14, 'add': 13, 'cmp': 6, 'pop': 6}`
- Direct calls: 18
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x401280`

---

## Cluster #349: 1 functions (0.04%, cumul 57.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x401480` (2016 B)

- End VA: `0x401c60`
- Instructions: 574
- Top mnemonics: `{'mov': 103, 'push': 56, 'int3': 46, 'cmp': 43, 'movdqu': 36, 'add': 34, 'lea': 28, 'call': 24}`
- Direct calls: 22
- Indirect calls: 2
- IAT refs: []
- Callers: 5
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x401480`

---

## Cluster #350: 1 functions (0.04%, cumul 57.07%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x401c60` (384 B)

- End VA: `0x401de0`
- Instructions: 154
- Top mnemonics: `{'push': 36, 'int3': 30, 'mov': 28, 'call': 13, 'add': 11, 'pop': 10, 'je': 9, 'test': 6}`
- Direct calls: 9
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x401c60`

---

## Cluster #351: 1 functions (0.04%, cumul 57.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x401f50` (224 B)

- End VA: `0x402030`
- Instructions: 86
- Top mnemonics: `{'push': 28, 'je': 11, 'mov': 10, 'call': 9, 'add': 8, 'test': 7, 'cmp': 5, 'pop': 3}`
- Direct calls: 7
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x401f50`

---

## Cluster #352: 1 functions (0.04%, cumul 57.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x402030` (208 B)

- End VA: `0x402100`
- Instructions: 80
- Top mnemonics: `{'push': 25, 'int3': 13, 'call': 10, 'mov': 8, 'add': 8, 'je': 6, 'test': 4, 'pop': 3}`
- Direct calls: 6
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x402030`

---

## Cluster #353: 1 functions (0.04%, cumul 57.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x403cb0` (3248 B)

- End VA: `0x404960`
- Instructions: 864
- Top mnemonics: `{'mov': 175, 'test': 87, 'push': 74, 'je': 63, 'add': 59, 'cmp': 52, 'lea': 49, 'call': 41}`
- Direct calls: 33
- Indirect calls: 8
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x403cb0`

---

## Cluster #354: 1 functions (0.04%, cumul 57.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jae`

### Representative function: `0x404ac0` (134 B)

- End VA: `0x404b46`
- Instructions: 40
- Top mnemonics: `{'mov': 20, 'push': 5, 'cmp': 4, 'lea': 3, 'jb': 2, 'jae': 2, 'sub': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x404ac0`

---

## Cluster #355: 1 functions (0.04%, cumul 57.25%)

- **Size bucket**: ?
- **Prologue**: `jmp -> mov -> sub -> movzx`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x404b46` (554 B)

- End VA: `0x404d70`
- Instructions: 200
- Top mnemonics: `{'mov': 49, 'cmp': 23, 'push': 18, 'add': 17, 'int3': 12, 'sub': 10, 'lea': 10, 'call': 9}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x404b46`

---

## Cluster #356: 1 functions (0.04%, cumul 57.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x405060` (768 B)

- End VA: `0x405360`
- Instructions: 240
- Top mnemonics: `{'mov': 72, 'push': 24, 'call': 18, 'add': 17, 'lea': 13, 'cmp': 12, 'int3': 12, 'movups': 11}`
- Direct calls: 18
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x405060`

---

## Cluster #357: 1 functions (0.04%, cumul 57.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x405460` (224 B)

- End VA: `0x405540`
- Instructions: 80
- Top mnemonics: `{'mov': 31, 'add': 7, 'call': 6, 'sub': 5, 'push': 4, 'cmp': 4, 'pop': 4, 'test': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x405460`

---

## Cluster #358: 1 functions (0.04%, cumul 57.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x406f50` (512 B)

- End VA: `0x407150`
- Instructions: 189
- Top mnemonics: `{'mov': 106, 'cmp': 25, 'je': 17, 'jmp': 15, 'jne': 8, 'push': 4, 'lea': 4, 'pop': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x406f50`

---

## Cluster #359: 1 functions (0.04%, cumul 57.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x407150` (192 B)

- End VA: `0x407210`
- Instructions: 95
- Top mnemonics: `{'int3': 69, 'mov': 12, 'jmp': 11, 'push': 2, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x407150`

---

## Cluster #360: 1 functions (0.04%, cumul 57.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x407210` (1344 B)

- End VA: `0x407750`
- Instructions: 358
- Top mnemonics: `{'mov': 181, 'cmp': 33, 'sub': 20, 'jmp': 19, 'call': 14, 'lea': 12, 'movzx': 12, 'int3': 12}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x407210`

---

## Cluster #361: 1 functions (0.04%, cumul 57.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x407a00` (1888 B)

- End VA: `0x408160`
- Instructions: 492
- Top mnemonics: `{'push': 136, 'mov': 121, 'lea': 47, 'jne': 43, 'cmp': 38, 'call': 31, 'test': 20, 'je': 15}`
- Direct calls: 30
- Indirect calls: 1
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x407a00`

---

## Cluster #362: 1 functions (0.04%, cumul 57.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x408160` (699 B)

- End VA: `0x40841b`
- Instructions: 172
- Top mnemonics: `{'mov': 68, 'movups': 22, 'cmp': 15, 'movsd': 12, 'lea': 12, 'add': 10, 'jb': 9, 'sub': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x408160`

---

## Cluster #363: 1 functions (0.04%, cumul 57.55%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> xchg -> add`
- **Top mnemonics**: `add, xchg`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x40841b` (66 B)

- End VA: `0x40845d`
- Instructions: 21
- Top mnemonics: `{'add': 18, 'xchg': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40841b`

---

## Cluster #364: 1 functions (0.04%, cumul 57.58%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> xchg -> add`
- **Top mnemonics**: `add, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40845d` (291 B)

- End VA: `0x408580`
- Instructions: 65
- Top mnemonics: `{'mov': 20, 'add': 13, 'movups': 11, 'pop': 4, 'int3': 3, 'xchg': 2, 'call': 2, 'movsd': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40845d`

---

## Cluster #365: 1 functions (0.04%, cumul 57.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x408580` (175 B)

- End VA: `0x40862f`
- Instructions: 44
- Top mnemonics: `{'mov': 18, 'sub': 5, 'cmp': 4, 'add': 4, 'push': 3, 'test': 2, 'je': 2, 'jb': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x408580`

---

## Cluster #366: 1 functions (0.04%, cumul 57.66%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> xchg -> add`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40862f` (353 B)

- End VA: `0x408790`
- Instructions: 106
- Top mnemonics: `{'mov': 40, 'add': 16, 'cmp': 11, 'int3': 8, 'jb': 7, 'call': 5, 'lea': 4, 'sub': 4}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40862f`

---

## Cluster #367: 1 functions (0.04%, cumul 57.69%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x408930` (400 B)

- End VA: `0x408ac0`
- Instructions: 159
- Top mnemonics: `{'mov': 44, 'push': 29, 'sub': 11, 'cmp': 9, 'lea': 9, 'call': 9, 'add': 8, 'int3': 8}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x408930`

---

## Cluster #368: 1 functions (0.04%, cumul 57.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `fbstp`

### Representative function: `0x40a9c0` (1968 B)

- End VA: `0x40b170`
- Instructions: 20
- Top mnemonics: `{'mov': 8, 'push': 4, 'movabs': 2, 'add': 2, 'and': 1, 'sub': 1, 'lea': 1, 'fbstp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40a9c0`

---

## Cluster #369: 1 functions (0.04%, cumul 57.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x40b310` (129 B)

- End VA: `0x40b391`
- Instructions: 37
- Top mnemonics: `{'mov': 16, 'push': 7, 'add': 5, 'lea': 2, 'test': 2, 'sub': 1, 'movabs': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40b310`

---

## Cluster #370: 1 functions (0.04%, cumul 57.80%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40b391` (287 B)

- End VA: `0x40b4b0`
- Instructions: 103
- Top mnemonics: `{'mov': 28, 'push': 12, 'int3': 12, 'add': 8, 'cmp': 6, 'call': 6, 'sub': 4, 'jb': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40b391`

---

## Cluster #371: 1 functions (0.04%, cumul 57.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x40b5e0` (624 B)

- End VA: `0x40b850`
- Instructions: 227
- Top mnemonics: `{'mov': 62, 'push': 27, 'int3': 22, 'add': 18, 'call': 14, 'sub': 12, 'pop': 12, 'cmp': 10}`
- Direct calls: 12
- Indirect calls: 2
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x40b5e0`

---

## Cluster #372: 1 functions (0.04%, cumul 57.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `call`

### Representative function: `0x40b850` (66 B)

- End VA: `0x40b892`
- Instructions: 23
- Top mnemonics: `{'mov': 8, 'push': 4, 'sub': 2, 'cmp': 2, 'test': 1, 'je': 1, 'jne': 1, 'jae': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x40b850`

---

## Cluster #373: 1 functions (0.04%, cumul 57.91%)

- **Size bucket**: ?
- **Prologue**: `add -> adc -> add -> add`
- **Top mnemonics**: `adc, add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x40b892` (3074 B)

- End VA: `0x40c494`
- Instructions: 4
- Top mnemonics: `{'add': 3, 'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x40b892`

---

## Cluster #374: 1 functions (0.04%, cumul 57.95%)

- **Size bucket**: ?
- **Prologue**: `stc -> and -> or -> add`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40c494` (1340 B)

- End VA: `0x40c9d0`
- Instructions: 293
- Top mnemonics: `{'mov': 200, 'add': 20, 'int3': 14, 'push': 10, 'sub': 8, 'pop': 8, 'ret': 7, 'nop': 6}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40c494`

---

## Cluster #375: 1 functions (0.04%, cumul 57.99%)

- **Size bucket**: ?
- **Prologue**: `and -> mov -> lea -> cmp`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40d025` (107 B)

- End VA: `0x40d090`
- Instructions: 38
- Top mnemonics: `{'mov': 10, 'int3': 10, 'add': 3, 'pop': 3, 'cmp': 2, 'call': 2, 'and': 1, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40d025`

---

## Cluster #376: 1 functions (0.04%, cumul 58.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movsd, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40d090` (1056 B)

- End VA: `0x40d4b0`
- Instructions: 288
- Top mnemonics: `{'mov': 92, 'movups': 33, 'movsd': 32, 'add': 18, 'cmp': 17, 'je': 14, 'int3': 12, 'xorps': 9}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40d090`

---

## Cluster #377: 1 functions (0.04%, cumul 58.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x40d5f0` (112 B)

- End VA: `0x40d660`
- Instructions: 49
- Top mnemonics: `{'int3': 15, 'mov': 8, 'push': 5, 'xor': 4, 'call': 3, 'je': 2, 'cmp': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40d5f0`

---

## Cluster #378: 1 functions (0.04%, cumul 58.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x40d6b0` (48 B)

- End VA: `0x40d6e0`
- Instructions: 21
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'push': 2, 'je': 2, 'pop': 2, 'nop': 1, 'movzx': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40d6b0`

---

## Cluster #379: 1 functions (0.04%, cumul 58.13%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x40d6e0` (224 B)

- End VA: `0x40d7c0`
- Instructions: 79
- Top mnemonics: `{'mov': 26, 'push': 11, 'cmp': 6, 'add': 5, 'call': 5, 'xor': 4, 'jb': 4, 'pop': 4}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x40d6e0`

---

## Cluster #380: 1 functions (0.04%, cumul 58.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x40d840` (448 B)

- End VA: `0x40da00`
- Instructions: 136
- Top mnemonics: `{'mov': 30, 'push': 17, 'int3': 12, 'call': 9, 'add': 9, 'lea': 8, 'cmp': 8, 'xorps': 7}`
- Direct calls: 6
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40d840`

---

## Cluster #381: 1 functions (0.04%, cumul 58.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movups`

### Representative function: `0x40dd40` (288 B)

- End VA: `0x40de60`
- Instructions: 92
- Top mnemonics: `{'mov': 36, 'add': 8, 'push': 6, 'lea': 6, 'sub': 5, 'cmp': 5, 'je': 4, 'test': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40dd40`

---

## Cluster #382: 1 functions (0.04%, cumul 58.24%)

- **Size bucket**: ?
- **Prologue**: `movsd -> movsd -> movups -> movups`
- **Top mnemonics**: `movsd, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40de60` (416 B)

- End VA: `0x40e000`
- Instructions: 115
- Top mnemonics: `{'mov': 27, 'movups': 12, 'movsd': 11, 'je': 8, 'add': 8, 'cmp': 7, 'xorps': 7, 'int3': 7}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40de60`

---

## Cluster #383: 1 functions (0.04%, cumul 58.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> pop`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x40e320` (224 B)

- End VA: `0x40e400`
- Instructions: 49
- Top mnemonics: `{'int3': 13, 'mov': 12, 'push': 10, 'pop': 4, 'ret': 2, 'cmp': 1, 'jne': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40e320`

---

## Cluster #384: 1 functions (0.04%, cumul 58.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40e400` (624 B)

- End VA: `0x40e670`
- Instructions: 190
- Top mnemonics: `{'mov': 55, 'push': 17, 'cmp': 16, 'lea': 14, 'add': 14, 'int3': 12, 'call': 10, 'sub': 8}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40e400`

---

## Cluster #385: 1 functions (0.04%, cumul 58.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40e900` (32 B)

- End VA: `0x40e920`
- Instructions: 16
- Top mnemonics: `{'int3': 7, 'pop': 2, 'push': 1, 'mov': 1, 'cmp': 1, 'jne': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40e900`

---

## Cluster #386: 1 functions (0.04%, cumul 58.39%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> push -> mov`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movdqa`

### Representative function: `0x40e920` (589 B)

- End VA: `0x40eb6d`
- Instructions: 162
- Top mnemonics: `{'mov': 38, 'int3': 11, 'cmp': 10, 'movdqa': 9, 'push': 7, 'pxor': 7, 'movdqu': 6, 'add': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40e920`

---

## Cluster #387: 1 functions (0.04%, cumul 58.42%)

- **Size bucket**: ?
- **Prologue**: `adc -> add -> outsd -> adc`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40eb6d` (403 B)

- End VA: `0x40ed00`
- Instructions: 123
- Top mnemonics: `{'mov': 25, 'int3': 12, 'add': 9, 'cmp': 8, 'call': 7, 'lea': 5, 'sub': 5, 'pop': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40eb6d`

---

## Cluster #388: 1 functions (0.04%, cumul 58.46%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40ed00` (240 B)

- End VA: `0x40edf0`
- Instructions: 98
- Top mnemonics: `{'mov': 22, 'int3': 12, 'cmp': 11, 'push': 10, 'xor': 5, 'pop': 4, 'jb': 3, 'jmp': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x40ed00`

---

## Cluster #389: 1 functions (0.04%, cumul 58.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movups`

### Representative function: `0x40ef40` (328 B)

- End VA: `0x40f088`
- Instructions: 113
- Top mnemonics: `{'mov': 37, 'cmp': 13, 'push': 11, 'xor': 6, 'jmp': 5, 'test': 4, 'je': 3, 'jne': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40ef40`

---

## Cluster #390: 1 functions (0.04%, cumul 58.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40f088` (136 B)

- End VA: `0x40f110`
- Instructions: 56
- Top mnemonics: `{'int3': 24, 'mov': 17, 'pop': 4, 'jmp': 4, 'push': 3, 'call': 2, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40f088`

---

## Cluster #391: 1 functions (0.04%, cumul 58.57%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x40f110` (192 B)

- End VA: `0x40f1d0`
- Instructions: 41
- Top mnemonics: `{'int3': 14, 'push': 8, 'mov': 6, 'pop': 3, 'xorps': 2, 'call': 2, 'movsd': 1, 'movups': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x40f110`

---

## Cluster #392: 1 functions (0.04%, cumul 58.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x40f2d0` (295 B)

- End VA: `0x40f3f7`
- Instructions: 79
- Top mnemonics: `{'mov': 38, 'lea': 10, 'call': 6, 'sub': 5, 'push': 4, 'cmp': 4, 'je': 3, 'movups': 2}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40f2d0`

---

## Cluster #393: 1 functions (0.04%, cumul 58.64%)

- **Size bucket**: ?
- **Prologue**: `sar -> int1 -> cmp -> jae`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40f3f7` (345 B)

- End VA: `0x40f550`
- Instructions: 109
- Top mnemonics: `{'mov': 32, 'add': 11, 'cmp': 10, 'call': 9, 'jb': 6, 'lea': 5, 'sub': 5, 'pop': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40f3f7`

---

## Cluster #394: 1 functions (0.04%, cumul 58.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `add`

### Representative function: `0x40f6c0` (384 B)

- End VA: `0x40f840`
- Instructions: 84
- Top mnemonics: `{'mov': 17, 'push': 11, 'add': 11, 'call': 7, 'cmp': 6, 'movups': 4, 'pop': 4, 'xorps': 3}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x40f6c0`

---

## Cluster #395: 1 functions (0.04%, cumul 58.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movups`

### Representative function: `0x40f8e0` (1631 B)

- End VA: `0x40ff3f`
- Instructions: 462
- Top mnemonics: `{'mov': 179, 'int3': 36, 'add': 32, 'call': 31, 'sub': 29, 'cmp': 25, 'push': 14, 'lea': 13}`
- Direct calls: 31
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x40f8e0`

---

## Cluster #396: 1 functions (0.04%, cumul 58.75%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> or`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x40ff3f` (145 B)

- End VA: `0x40ffd0`
- Instructions: 54
- Top mnemonics: `{'int3': 18, 'mov': 11, 'add': 8, 'push': 2, 'sub': 2, 'call': 2, 'pop': 2, 'or': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x40ff3f`

---

## Cluster #397: 1 functions (0.04%, cumul 58.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x40ffd0` (496 B)

- End VA: `0x4101c0`
- Instructions: 125
- Top mnemonics: `{'mov': 46, 'cmp': 16, 'push': 15, 'call': 9, 'jb': 7, 'sub': 5, 'add': 5, 'movzx': 4}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x40ffd0`

---

## Cluster #398: 1 functions (0.04%, cumul 58.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x4101c0` (123 B)

- End VA: `0x41023b`
- Instructions: 17
- Top mnemonics: `{'mov': 8, 'push': 4, 'sub': 1, 'lea': 1, 'movabs': 1, 'add': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4101c0`

---

## Cluster #399: 1 functions (0.04%, cumul 58.86%)

- **Size bucket**: ?
- **Prologue**: `and -> pop -> add -> shl`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41023b` (428 B)

- End VA: `0x4103e7`
- Instructions: 98
- Top mnemonics: `{'mov': 48, 'lea': 9, 'cmp': 7, 'sub': 5, 'je': 4, 'call': 4, 'add': 3, 'jmp': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41023b`

---

## Cluster #400: 1 functions (0.04%, cumul 58.90%)

- **Size bucket**: ?
- **Prologue**: `ret -> add -> add -> add`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4103e7` (1064 B)

- End VA: `0x41080f`
- Instructions: 275
- Top mnemonics: `{'mov': 122, 'lea': 29, 'cmp': 29, 'jb': 18, 'add': 17, 'sub': 16, 'call': 14, 'jae': 8}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4103e7`

---

## Cluster #401: 1 functions (0.04%, cumul 58.94%)

- **Size bucket**: ?
- **Prologue**: `sbb -> add -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `call`

### Representative function: `0x41080f` (780 B)

- End VA: `0x410b1b`
- Instructions: 199
- Top mnemonics: `{'mov': 89, 'cmp': 21, 'lea': 21, 'jb': 13, 'add': 12, 'call': 12, 'sub': 11, 'jae': 7}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41080f`

---

## Cluster #402: 1 functions (0.04%, cumul 58.97%)

- **Size bucket**: ?
- **Prologue**: `add -> test -> jmp -> add`
- **Top mnemonics**: `add, jmp, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x410b1b` (1479 B)

- End VA: `0x4110e2`
- Instructions: 5
- Top mnemonics: `{'add': 2, 'test': 2, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x410b1b`

---

## Cluster #403: 1 functions (0.04%, cumul 59.01%)

- **Size bucket**: ?
- **Prologue**: `inc -> and -> cmp -> jb`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4110e2` (1219 B)

- End VA: `0x4115a5`
- Instructions: 311
- Top mnemonics: `{'mov': 140, 'lea': 32, 'cmp': 30, 'jb': 18, 'sub': 18, 'call': 16, 'add': 14, 'jae': 9}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4110e2`

---

## Cluster #404: 1 functions (0.04%, cumul 59.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jb -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4115a5` (1243 B)

- End VA: `0x411a80`
- Instructions: 320
- Top mnemonics: `{'mov': 142, 'lea': 36, 'cmp': 33, 'jb': 19, 'sub': 18, 'call': 17, 'add': 14, 'jae': 9}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4115a5`

---

## Cluster #405: 1 functions (0.04%, cumul 59.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4128b0` (626 B)

- End VA: `0x412b22`
- Instructions: 194
- Top mnemonics: `{'mov': 70, 'push': 26, 'add': 22, 'call': 12, 'cmp': 12, 'lea': 9, 'test': 8, 'jb': 8}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4128b0`

---

## Cluster #406: 1 functions (0.04%, cumul 59.12%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> add`
- **Top mnemonics**: `add, int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x412b22` (158 B)

- End VA: `0x412bc0`
- Instructions: 57
- Top mnemonics: `{'int3': 12, 'add': 9, 'pop': 7, 'call': 6, 'mov': 4, 'ret': 4, 'sub': 4, 'nop': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x412b22`

---

## Cluster #407: 1 functions (0.04%, cumul 59.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jb`

### Representative function: `0x412bc0` (136 B)

- End VA: `0x412c48`
- Instructions: 44
- Top mnemonics: `{'mov': 16, 'cmp': 6, 'push': 4, 'sub': 3, 'add': 3, 'jb': 3, 'je': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x412bc0`

---

## Cluster #408: 1 functions (0.04%, cumul 59.19%)

- **Size bucket**: ?
- **Prologue**: `cld -> add -> sub -> cmp`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x412c48` (88 B)

- End VA: `0x412ca0`
- Instructions: 37
- Top mnemonics: `{'int3': 13, 'mov': 8, 'pop': 4, 'add': 3, 'call': 2, 'cld': 1, 'sub': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x412c48`

---

## Cluster #409: 1 functions (0.04%, cumul 59.23%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `cmp, jmp, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x413440` (976 B)

- End VA: `0x413810`
- Instructions: 213
- Top mnemonics: `{'movups': 77, 'cmp': 30, 'jmp': 23, 'mov': 17, 'je': 15, 'int3': 14, 'jne': 9, 'movsd': 6}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x413440`

---

## Cluster #410: 1 functions (0.04%, cumul 59.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4139f0` (384 B)

- End VA: `0x413b70`
- Instructions: 131
- Top mnemonics: `{'mov': 48, 'add': 12, 'int3': 12, 'call': 9, 'push': 6, 'sub': 5, 'je': 5, 'pop': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4139f0`

---

## Cluster #411: 1 functions (0.04%, cumul 59.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x413d10` (47 B)

- End VA: `0x413d3f`
- Instructions: 22
- Top mnemonics: `{'int3': 7, 'mov': 4, 'push': 2, 'sub': 2, 'pop': 2, 'movsd': 1, 'movups': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x413d10`

---

## Cluster #412: 1 functions (0.04%, cumul 59.34%)

- **Size bucket**: ?
- **Prologue**: `int3`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x413d3f` (1 B)

- End VA: `0x413d40`
- Instructions: 1
- Top mnemonics: `{'int3': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x413d3f`

---

## Cluster #413: 1 functions (0.04%, cumul 59.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x413de0` (64 B)

- End VA: `0x413e20`
- Instructions: 31
- Top mnemonics: `{'push': 8, 'mov': 5, 'call': 4, 'pop': 4, 'int3': 3, 'ret': 2, 'add': 2, 'test': 1}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x413de0`

---

## Cluster #414: 1 functions (0.04%, cumul 59.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x413ed0` (80 B)

- End VA: `0x413f20`
- Instructions: 39
- Top mnemonics: `{'mov': 9, 'push': 6, 'pop': 6, 'jne': 3, 'int3': 3, 'cmp': 2, 'call': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 15

### All 1 VAs in cluster:

`0x413ed0`

---

## Cluster #415: 1 functions (0.04%, cumul 59.45%)

- **Size bucket**: ?
- **Prologue**: `int3 -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4142a9` (7 B)

- End VA: `0x4142b0`
- Instructions: 7
- Top mnemonics: `{'int3': 7}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4142a9`

---

## Cluster #416: 1 functions (0.04%, cumul 59.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movzx, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x414620` (18 B)

- End VA: `0x414632`
- Instructions: 10
- Top mnemonics: `{'push': 5, 'mov': 3, 'movzx': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x414620`

---

## Cluster #417: 1 functions (0.04%, cumul 59.52%)

- **Size bucket**: ?
- **Prologue**: `je -> jmp -> nop -> movzx`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x414632` (142 B)

- End VA: `0x4146c0`
- Instructions: 65
- Top mnemonics: `{'int3': 14, 'mov': 9, 'cmp': 7, 'je': 5, 'movzx': 5, 'add': 5, 'or': 4, 'cmovae': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x414632`

---

## Cluster #418: 1 functions (0.04%, cumul 59.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4146c0` (1376 B)

- End VA: `0x414c20`
- Instructions: 313
- Top mnemonics: `{'mov': 98, 'movups': 38, 'cmp': 26, 'push': 24, 'movzx': 20, 'add': 16, 'lea': 14, 'jb': 10}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4146c0`

---

## Cluster #419: 1 functions (0.04%, cumul 59.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x414c20` (27 B)

- End VA: `0x414c3b`
- Instructions: 11
- Top mnemonics: `{'push': 5, 'mov': 4, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x414c20`

---

## Cluster #420: 1 functions (0.04%, cumul 59.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `push`

### Representative function: `0x4154f0` (436 B)

- End VA: `0x4156a4`
- Instructions: 141
- Top mnemonics: `{'mov': 45, 'push': 20, 'lea': 11, 'cmp': 11, 'add': 8, 'call': 7, 'sub': 6, 'jb': 6}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4154f0`

---

## Cluster #421: 1 functions (0.04%, cumul 59.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> add`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x4156a4` (247 B)

- End VA: `0x41579b`
- Instructions: 71
- Top mnemonics: `{'mov': 19, 'add': 8, 'lea': 7, 'cmp': 7, 'push': 6, 'call': 4, 'movsd': 4, 'movups': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4156a4`

---

## Cluster #422: 1 functions (0.04%, cumul 59.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x415910` (301 B)

- End VA: `0x415a3d`
- Instructions: 98
- Top mnemonics: `{'mov': 26, 'cmp': 18, 'xor': 7, 'jne': 6, 'push': 4, 'test': 4, 'sete': 4, 'add': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x415910`

---

## Cluster #423: 1 functions (0.04%, cumul 59.74%)

- **Size bucket**: ?
- **Prologue**: `nop -> mov -> movzx -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x415a3d` (213 B)

- End VA: `0x415b12`
- Instructions: 65
- Top mnemonics: `{'mov': 28, 'cmp': 11, 'add': 3, 'jb': 3, 'movzx': 2, 'jl': 2, 'sbb': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x415a3d`

---

## Cluster #424: 1 functions (0.04%, cumul 59.78%)

- **Size bucket**: ?
- **Prologue**: `ror -> test`
- **Top mnemonics**: `ror, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x415b12` (120 B)

- End VA: `0x415b8a`
- Instructions: 2
- Top mnemonics: `{'ror': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x415b12`

---

## Cluster #425: 1 functions (0.04%, cumul 59.82%)

- **Size bucket**: ?
- **Prologue**: `jne -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x415b8a` (310 B)

- End VA: `0x415cc0`
- Instructions: 109
- Top mnemonics: `{'mov': 38, 'cmp': 15, 'jmp': 8, 'int3': 8, 'jne': 4, 'add': 4, 'pop': 4, 'je': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x415b8a`

---

## Cluster #426: 1 functions (0.04%, cumul 59.85%)

- **Size bucket**: ?
- **Prologue**: `in -> mov -> pop -> ret`
- **Top mnemonics**: `in, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x415cc2` (14 B)

- End VA: `0x415cd0`
- Instructions: 10
- Top mnemonics: `{'int3': 6, 'in': 1, 'mov': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x415cc2`

---

## Cluster #427: 1 functions (0.04%, cumul 59.89%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x415cd0` (688 B)

- End VA: `0x415f80`
- Instructions: 209
- Top mnemonics: `{'mov': 63, 'add': 16, 'movups': 13, 'cmp': 12, 'je': 12, 'movsd': 12, 'push': 9, 'xorps': 9}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x415cd0`

---

## Cluster #428: 1 functions (0.04%, cumul 59.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x416070` (208 B)

- End VA: `0x416140`
- Instructions: 68
- Top mnemonics: `{'mov': 23, 'cmp': 7, 'add': 6, 'push': 4, 'pop': 4, 'sub': 3, 'je': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x416070`

---

## Cluster #429: 1 functions (0.04%, cumul 59.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x416140` (656 B)

- End VA: `0x4163d0`
- Instructions: 180
- Top mnemonics: `{'mov': 32, 'cmp': 12, 'test': 11, 'je': 11, 'pxor': 9, 'int3': 9, 'movdqa': 8, 'pcmpgtd': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x416140`

---

## Cluster #430: 1 functions (0.04%, cumul 60.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> jb -> mov -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x416877` (329 B)

- End VA: `0x4169c0`
- Instructions: 128
- Top mnemonics: `{'int3': 31, 'mov': 30, 'push': 16, 'call': 9, 'add': 9, 'lea': 7, 'jb': 5, 'jmp': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x416877`

---

## Cluster #431: 1 functions (0.04%, cumul 60.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x417140` (592 B)

- End VA: `0x417390`
- Instructions: 184
- Top mnemonics: `{'int3': 44, 'mov': 26, 'push': 25, 'add': 20, 'call': 17, 'pop': 8, 'movabs': 8, 'movups': 6}`
- Direct calls: 12
- Indirect calls: 5
- IAT refs: []
- Callers: 22

### All 1 VAs in cluster:

`0x417140`

---

## Cluster #432: 1 functions (0.04%, cumul 60.07%)

- **Size bucket**: ?
- **Prologue**: `xorps -> movups -> movups -> movups`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4177a1` (543 B)

- End VA: `0x4179c0`
- Instructions: 175
- Top mnemonics: `{'push': 46, 'mov': 25, 'call': 24, 'int3': 15, 'test': 11, 'je': 10, 'movups': 8, 'lea': 7}`
- Direct calls: 2
- Indirect calls: 22
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4177a1`

---

## Cluster #433: 1 functions (0.04%, cumul 60.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4179c0` (368 B)

- End VA: `0x417b30`
- Instructions: 113
- Top mnemonics: `{'push': 18, 'mov': 16, 'lea': 11, 'xorps': 10, 'int3': 9, 'call': 8, 'add': 6, 'cmp': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4179c0`

---

## Cluster #434: 1 functions (0.04%, cumul 60.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x417cf0` (544 B)

- End VA: `0x417f10`
- Instructions: 173
- Top mnemonics: `{'cmp': 35, 'mov': 31, 'jne': 15, 'je': 12, 'jmp': 9, 'int3': 9, 'add': 7, 'nop': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x417cf0`

---

## Cluster #435: 1 functions (0.04%, cumul 60.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x417f50` (160 B)

- End VA: `0x417ff0`
- Instructions: 51
- Top mnemonics: `{'mov': 9, 'int3': 7, 'cmp': 5, 'push': 4, 'movzx': 4, 'je': 3, 'jne': 3, 'jmp': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x417f50`

---

## Cluster #436: 1 functions (0.04%, cumul 60.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x418400` (256 B)

- End VA: `0x418500`
- Instructions: 58
- Top mnemonics: `{'mov': 19, 'push': 14, 'add': 5, 'lea': 4, 'call': 4, 'cmp': 3, 'sub': 2, 'jb': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x418400`

---

## Cluster #437: 1 functions (0.04%, cumul 60.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x418500` (129 B)

- End VA: `0x418581`
- Instructions: 40
- Top mnemonics: `{'mov': 14, 'push': 8, 'lea': 3, 'cmp': 2, 'jb': 2, 'xorps': 2, 'sub': 1, 'movabs': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x418500`

---

## Cluster #438: 1 functions (0.04%, cumul 60.29%)

- **Size bucket**: ?
- **Prologue**: `lock add -> add -> mov -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `xorps`

### Representative function: `0x418581` (96 B)

- End VA: `0x4185e1`
- Instructions: 30
- Top mnemonics: `{'mov': 9, 'push': 4, 'lea': 4, 'xorps': 4, 'call': 2, 'movsd': 2, 'lock add': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x418581`

---

## Cluster #439: 1 functions (0.04%, cumul 60.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jb -> mov`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4185e1` (383 B)

- End VA: `0x418760`
- Instructions: 123
- Top mnemonics: `{'mov': 25, 'add': 14, 'int3': 12, 'push': 11, 'call': 9, 'lea': 8, 'sub': 7, 'pop': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4185e1`

---

## Cluster #440: 1 functions (0.04%, cumul 60.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x418760` (47 B)

- End VA: `0x41878f`
- Instructions: 17
- Top mnemonics: `{'mov': 5, 'push': 3, 'cmp': 3, 'sub': 2, 'jb': 2, 'lea': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x418760`

---

## Cluster #441: 1 functions (0.04%, cumul 60.40%)

- **Size bucket**: ?
- **Prologue**: `jae -> add -> add -> mov`
- **Top mnemonics**: `add, jae`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41878f` (47 B)

- End VA: `0x4187be`
- Instructions: 11
- Top mnemonics: `{'mov': 7, 'add': 2, 'jae': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41878f`

---

## Cluster #442: 1 functions (0.04%, cumul 60.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jb -> mov`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4187be` (434 B)

- End VA: `0x418970`
- Instructions: 140
- Top mnemonics: `{'mov': 47, 'int3': 19, 'add': 15, 'cmp': 13, 'jb': 8, 'call': 8, 'pop': 6, 'lea': 5}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4187be`

---

## Cluster #443: 1 functions (0.04%, cumul 60.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> ret`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x418970` (96 B)

- End VA: `0x4189d0`
- Instructions: 60
- Top mnemonics: `{'int3': 44, 'mov': 6, 'jmp': 4, 'push': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x418970`

---

## Cluster #444: 1 functions (0.04%, cumul 60.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4189d0` (64 B)

- End VA: `0x418a10`
- Instructions: 30
- Top mnemonics: `{'mov': 11, 'push': 5, 'call': 5, 'pop': 3, 'int3': 3, 'test': 1, 'je': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4189d0`

---

## Cluster #445: 1 functions (0.04%, cumul 60.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, xorps`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x418a10` (32 B)

- End VA: `0x418a30`
- Instructions: 14
- Top mnemonics: `{'int3': 4, 'mov': 3, 'xorps': 2, 'push': 1, 'movups': 1, 'movsd': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x418a10`

---

## Cluster #446: 1 functions (0.04%, cumul 60.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `movsd, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movups`

### Representative function: `0x418a30` (111 B)

- End VA: `0x418a9f`
- Instructions: 21
- Top mnemonics: `{'mov': 13, 'push': 2, 'movsd': 2, 'sub': 1, 'movabs': 1, 'clc': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x418a30`

---

## Cluster #447: 1 functions (0.04%, cumul 60.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> movups -> movsd -> movups`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `call`

### Representative function: `0x418a9f` (177 B)

- End VA: `0x418b50`
- Instructions: 60
- Top mnemonics: `{'push': 11, 'mov': 10, 'call': 7, 'lea': 6, 'test': 6, 'je': 5, 'movups': 3, 'xor': 3}`
- Direct calls: 1
- Indirect calls: 6
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x418a9f`

---

## Cluster #448: 1 functions (0.04%, cumul 60.66%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> add -> lea`
- **Top mnemonics**: `add, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movups`

### Representative function: `0x418b7c` (358 B)

- End VA: `0x418ce2`
- Instructions: 70
- Top mnemonics: `{'mov': 22, 'movups': 15, 'add': 6, 'lea': 6, 'call': 6, 'xorps': 4, 'sub': 3, 'cmp': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x418b7c`

---

## Cluster #449: 1 functions (0.04%, cumul 60.70%)

- **Size bucket**: ?
- **Prologue**: `dec -> push -> ror -> cwde`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x418ce2` (820 B)

- End VA: `0x419016`
- Instructions: 204
- Top mnemonics: `{'mov': 85, 'lea': 21, 'cmp': 17, 'movups': 13, 'call': 10, 'sub': 10, 'movsd': 8, 'jb': 7}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x418ce2`

---

## Cluster #450: 1 functions (0.04%, cumul 60.73%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> call`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `lea`

### Representative function: `0x419016` (1353 B)

- End VA: `0x41955f`
- Instructions: 353
- Top mnemonics: `{'mov': 143, 'cmp': 34, 'lea': 32, 'add': 24, 'movups': 24, 'jb': 20, 'call': 19, 'sub': 17}`
- Direct calls: 19
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x419016`

---

## Cluster #451: 1 functions (0.04%, cumul 60.77%)

- **Size bucket**: ?
- **Prologue**: `adc -> movups -> movups -> movups`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `lea`

### Representative function: `0x41955f` (133 B)

- End VA: `0x4195e4`
- Instructions: 40
- Top mnemonics: `{'mov': 16, 'lea': 5, 'cmp': 4, 'movups': 3, 'jmp': 3, 'jb': 2, 'sub': 2, 'adc': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41955f`

---

## Cluster #452: 1 functions (0.04%, cumul 60.81%)

- **Size bucket**: ?
- **Prologue**: `ror -> and -> mov -> call`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `pop`

### Representative function: `0x4195e4` (617 B)

- End VA: `0x41984d`
- Instructions: 159
- Top mnemonics: `{'mov': 66, 'cmp': 18, 'add': 16, 'call': 11, 'jb': 11, 'lea': 9, 'sub': 7, 'jae': 7}`
- Direct calls: 8
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4195e4`

---

## Cluster #453: 1 functions (0.04%, cumul 60.84%)

- **Size bucket**: ?
- **Prologue**: `pop -> pop -> ret -> xorps`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `sub`

### Representative function: `0x41984d` (328 B)

- End VA: `0x419995`
- Instructions: 91
- Top mnemonics: `{'add': 18, 'pop': 11, 'ret': 10, 'call': 10, 'nop': 10, 'push': 10, 'sub': 10, 'lea': 9}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41984d`

---

## Cluster #454: 1 functions (0.04%, cumul 60.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `cmp`

### Representative function: `0x419a90` (485 B)

- End VA: `0x419c75`
- Instructions: 126
- Top mnemonics: `{'mov': 31, 'push': 24, 'movups': 16, 'call': 11, 'cmp': 7, 'test': 6, 'lea': 5, 'je': 5}`
- Direct calls: 0
- Indirect calls: 11
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x419a90`

---

## Cluster #455: 1 functions (0.04%, cumul 60.92%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> iretd`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x419c75` (859 B)

- End VA: `0x419fd0`
- Instructions: 268
- Top mnemonics: `{'mov': 78, 'push': 41, 'call': 24, 'add': 17, 'lea': 14, 'sub': 12, 'int3': 12, 'cmp': 10}`
- Direct calls: 9
- Indirect calls: 15
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x419c75`

---

## Cluster #456: 1 functions (0.04%, cumul 60.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x419fd0` (192 B)

- End VA: `0x41a090`
- Instructions: 70
- Top mnemonics: `{'mov': 22, 'int3': 14, 'sub': 5, 'add': 5, 'cmp': 4, 'push': 3, 'call': 3, 'test': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x419fd0`

---

## Cluster #457: 1 functions (0.04%, cumul 60.99%)

- **Size bucket**: ?
- **Prologue**: `add -> rol -> add -> mov`
- **Top mnemonics**: `add, rol`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41a09f` (817 B)

- End VA: `0x41a3d0`
- Instructions: 4
- Top mnemonics: `{'add': 2, 'rol': 1, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x41a09f`

---

## Cluster #458: 1 functions (0.04%, cumul 61.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41a3d0` (392 B)

- End VA: `0x41a558`
- Instructions: 98
- Top mnemonics: `{'mov': 59, 'lea': 11, 'push': 8, 'movups': 6, 'add': 3, 'call': 3, 'je': 2, 'xorps': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41a3d0`

---

## Cluster #459: 1 functions (0.04%, cumul 61.06%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x41a558` (280 B)

- End VA: `0x41a670`
- Instructions: 55
- Top mnemonics: `{'mov': 15, 'add': 10, 'push': 7, 'pop': 5, 'int3': 4, 'sub': 3, 'ret': 2, 'nop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41a558`

---

## Cluster #460: 1 functions (0.04%, cumul 61.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41a940` (192 B)

- End VA: `0x41aa00`
- Instructions: 56
- Top mnemonics: `{'mov': 13, 'push': 6, 'call': 4, 'test': 3, 'jne': 3, 'sub': 2, 'movabs': 2, 'cmp': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41a940`

---

## Cluster #461: 1 functions (0.04%, cumul 61.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x41aa00` (1104 B)

- End VA: `0x41ae50`
- Instructions: 260
- Top mnemonics: `{'mov': 66, 'push': 49, 'cmp': 25, 'lea': 22, 'call': 22, 'add': 14, 'je': 11, 'jb': 9}`
- Direct calls: 17
- Indirect calls: 5
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41aa00`

---

## Cluster #462: 1 functions (0.04%, cumul 61.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x41ae50` (98 B)

- End VA: `0x41aeb2`
- Instructions: 21
- Top mnemonics: `{'mov': 10, 'push': 5, 'lea': 2, 'sub': 1, 'movabs': 1, 'adc': 1, 'movups': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41ae50`

---

## Cluster #463: 1 functions (0.04%, cumul 61.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> lea`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x41aeb2` (590 B)

- End VA: `0x41b100`
- Instructions: 174
- Top mnemonics: `{'mov': 42, 'push': 19, 'cmp': 17, 'call': 15, 'add': 14, 'lea': 12, 'sub': 7, 'je': 6}`
- Direct calls: 8
- Indirect calls: 7
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41aeb2`

---

## Cluster #464: 1 functions (0.04%, cumul 61.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `sub`

### Representative function: `0x41bb70` (895 B)

- End VA: `0x41beef`
- Instructions: 242
- Top mnemonics: `{'mov': 63, 'push': 34, 'cmp': 24, 'add': 24, 'lea': 18, 'call': 18, 'jb': 11, 'je': 10}`
- Direct calls: 16
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x41bb70`

---

## Cluster #465: 1 functions (0.04%, cumul 61.28%)

- **Size bucket**: ?
- **Prologue**: `movzx -> mov -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x41beef` (1217 B)

- End VA: `0x41c3b0`
- Instructions: 376
- Top mnemonics: `{'mov': 87, 'add': 40, 'push': 40, 'cmp': 36, 'call': 34, 'lea': 29, 'jb': 22, 'sub': 15}`
- Direct calls: 27
- Indirect calls: 7
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x41beef`

---

## Cluster #466: 1 functions (0.04%, cumul 61.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movdqu, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jne`

### Representative function: `0x41c3b0` (230 B)

- End VA: `0x41c496`
- Instructions: 47
- Top mnemonics: `{'mov': 27, 'push': 4, 'movdqu': 4, 'lea': 3, 'cmp': 3, 'sub': 1, 'movabs': 1, 'jb': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x41c3b0`

---

## Cluster #467: 1 functions (0.04%, cumul 61.36%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> movd -> movq`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41c5d2` (606 B)

- End VA: `0x41c830`
- Instructions: 189
- Top mnemonics: `{'mov': 37, 'cmp': 27, 'add': 17, 'jne': 10, 'lea': 10, 'call': 9, 'int3': 9, 'jb': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41c5d2`

---

## Cluster #468: 1 functions (0.04%, cumul 61.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x41c830` (144 B)

- End VA: `0x41c8c0`
- Instructions: 57
- Top mnemonics: `{'push': 11, 'mov': 8, 'int3': 7, 'call': 5, 'test': 4, 'lea': 3, 'je': 3, 'xor': 3}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41c830`

---

## Cluster #469: 1 functions (0.04%, cumul 61.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x41c8c0` (880 B)

- End VA: `0x41cc30`
- Instructions: 235
- Top mnemonics: `{'mov': 61, 'push': 25, 'lea': 18, 'call': 18, 'cmp': 17, 'add': 17, 'int3': 12, 'sub': 9}`
- Direct calls: 10
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41c8c0`

---

## Cluster #470: 1 functions (0.04%, cumul 61.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, sub`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `sub`

### Representative function: `0x41cc30` (600 B)

- End VA: `0x41ce88`
- Instructions: 138
- Top mnemonics: `{'mov': 53, 'lea': 16, 'sub': 9, 'cmp': 8, 'call': 7, 'jmp': 5, 'push': 4, 'add': 4}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 14

### All 1 VAs in cluster:

`0x41cc30`

---

## Cluster #471: 1 functions (0.04%, cumul 61.50%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> movzx -> mov`
- **Top mnemonics**: `lea, movsd`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41ce88` (573 B)

- End VA: `0x41d0c5`
- Instructions: 133
- Top mnemonics: `{'mov': 68, 'lea': 13, 'movsd': 8, 'movups': 8, 'cmp': 7, 'call': 6, 'sub': 6, 'movzx': 4}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41ce88`

---

## Cluster #472: 1 functions (0.04%, cumul 61.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> lsl -> add`
- **Top mnemonics**: `and, dec`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `dec`

### Representative function: `0x41d0c5` (780 B)

- End VA: `0x41d3d1`
- Instructions: 6
- Top mnemonics: `{'dec': 2, 'mov': 1, 'and': 1, 'lsl': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x41d0c5`

---

## Cluster #473: 1 functions (0.04%, cumul 61.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> call -> mov`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41d3d1` (831 B)

- End VA: `0x41d710`
- Instructions: 231
- Top mnemonics: `{'mov': 50, 'add': 35, 'call': 21, 'lea': 18, 'sub': 15, 'pop': 15, 'cmp': 14, 'ret': 12}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x41d3d1`

---

## Cluster #474: 1 functions (0.04%, cumul 61.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cld`

### Representative function: `0x41d710` (1152 B)

- End VA: `0x41db90`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'push': 4, 'sub': 1, 'lea': 1, 'movabs': 1, 'cwde': 1, 'cld': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41d710`

---

## Cluster #475: 1 functions (0.04%, cumul 61.65%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x41dcc0` (413 B)

- End VA: `0x41de5d`
- Instructions: 108
- Top mnemonics: `{'mov': 53, 'lea': 8, 'call': 6, 'cmp': 6, 'movsd': 5, 'push': 4, 'sub': 4, 'jb': 4}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41dcc0`

---

## Cluster #476: 1 functions (0.04%, cumul 61.68%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> cmp -> jb`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41de5d` (355 B)

- End VA: `0x41dfc0`
- Instructions: 115
- Top mnemonics: `{'mov': 31, 'add': 15, 'int3': 12, 'cmp': 10, 'call': 8, 'sub': 6, 'lea': 6, 'pop': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41de5d`

---

## Cluster #477: 1 functions (0.04%, cumul 61.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `push`

### Representative function: `0x41e090` (543 B)

- End VA: `0x41e2af`
- Instructions: 157
- Top mnemonics: `{'mov': 89, 'cmp': 9, 'push': 6, 'call': 6, 'sbb': 5, 'test': 5, 'je': 4, 'jmp': 4}`
- Direct calls: 1
- Indirect calls: 5
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x41e090`

---

## Cluster #478: 1 functions (0.04%, cumul 61.76%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `cmp, or`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `and`

### Representative function: `0x41e2af` (269 B)

- End VA: `0x41e3bc`
- Instructions: 85
- Top mnemonics: `{'mov': 44, 'cmp': 5, 'or': 4, 'push': 3, 'call': 3, 'xor': 3, 'shl': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41e2af`

---

## Cluster #479: 1 functions (0.04%, cumul 61.79%)

- **Size bucket**: ?
- **Prologue**: `jne -> call -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x41e3bc` (308 B)

- End VA: `0x41e4f0`
- Instructions: 103
- Top mnemonics: `{'mov': 26, 'int3': 12, 'push': 11, 'call': 10, 'add': 10, 'pop': 7, 'test': 4, 'ret': 4}`
- Direct calls: 8
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41e3bc`

---

## Cluster #480: 1 functions (0.04%, cumul 61.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41e4f0` (80 B)

- End VA: `0x41e540`
- Instructions: 35
- Top mnemonics: `{'int3': 15, 'push': 9, 'call': 4, 'add': 4, 'mov': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41e4f0`

---

## Cluster #481: 1 functions (0.04%, cumul 61.87%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ja`

### Representative function: `0x41e560` (1275 B)

- End VA: `0x41ea5b`
- Instructions: 324
- Top mnemonics: `{'mov': 84, 'cmp': 44, 'push': 32, 'lea': 20, 'add': 19, 'call': 16, 'jb': 14, 'jne': 12}`
- Direct calls: 11
- Indirect calls: 5
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41e560`

---

## Cluster #482: 1 functions (0.04%, cumul 61.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> jmp -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41ea5b` (517 B)

- End VA: `0x41ec60`
- Instructions: 155
- Top mnemonics: `{'mov': 29, 'add': 23, 'cmp': 17, 'int3': 12, 'lea': 10, 'push': 10, 'jb': 8, 'call': 8}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41ea5b`

---

## Cluster #483: 1 functions (0.04%, cumul 61.94%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, jb`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x41ec60` (665 B)

- End VA: `0x41eef9`
- Instructions: 179
- Top mnemonics: `{'mov': 84, 'cmp': 18, 'jb': 13, 'lea': 10, 'sub': 9, 'call': 9, 'add': 9, 'movups': 5}`
- Direct calls: 6
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x41ec60`

---

## Cluster #484: 1 functions (0.04%, cumul 61.98%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> cmp -> jne`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x41eef9` (311 B)

- End VA: `0x41f030`
- Instructions: 100
- Top mnemonics: `{'mov': 28, 'int3': 12, 'add': 9, 'call': 8, 'cmp': 8, 'pop': 5, 'lea': 4, 'jb': 4}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41eef9`

---

## Cluster #485: 1 functions (0.04%, cumul 62.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41f1e0` (496 B)

- End VA: `0x41f3d0`
- Instructions: 157
- Top mnemonics: `{'mov': 48, 'push': 14, 'lea': 12, 'int3': 12, 'add': 10, 'cmp': 10, 'call': 9, 'sub': 8}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x41f1e0`

---

## Cluster #486: 1 functions (0.04%, cumul 62.05%)

- **Size bucket**: ?
- **Prologue**: `lea -> lea -> push -> push`
- **Top mnemonics**: `call, lea, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `push`

### Representative function: `0x41f44e` (154 B)

- End VA: `0x41f4e8`
- Instructions: 48
- Top mnemonics: `{'push': 17, 'call': 7, 'lea': 5, 'mov': 5, 'test': 4, 'add': 4, 'je': 3, 'jne': 2}`
- Direct calls: 4
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41f44e`

---

## Cluster #487: 1 functions (0.04%, cumul 62.09%)

- **Size bucket**: ?
- **Prologue**: `call -> add -> test -> jne`
- **Top mnemonics**: `add, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41f4e8` (120 B)

- End VA: `0x41f560`
- Instructions: 43
- Top mnemonics: `{'push': 12, 'add': 7, 'int3': 7, 'call': 6, 'pop': 4, 'lea': 2, 'mov': 2, 'test': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41f4e8`

---

## Cluster #488: 1 functions (0.04%, cumul 62.12%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> mov -> cmp`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `lea`

### Representative function: `0x41f7e4` (164 B)

- End VA: `0x41f888`
- Instructions: 53
- Top mnemonics: `{'mov': 18, 'add': 7, 'cmp': 6, 'push': 5, 'call': 3, 'jb': 2, 'cmovae': 2, 'lea': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41f7e4`

---

## Cluster #489: 1 functions (0.04%, cumul 62.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> push -> push`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41f888` (72 B)

- End VA: `0x41f8d0`
- Instructions: 26
- Top mnemonics: `{'mov': 5, 'call': 4, 'pop': 4, 'add': 3, 'push': 3, 'int3': 3, 'ret': 1, 'sub': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41f888`

---

## Cluster #490: 1 functions (0.04%, cumul 62.20%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x41f8d0` (512 B)

- End VA: `0x41fad0`
- Instructions: 143
- Top mnemonics: `{'mov': 53, 'lea': 12, 'int3': 12, 'cmp': 10, 'call': 7, 'sub': 6, 'push': 5, 'add': 5}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x41f8d0`

---

## Cluster #491: 1 functions (0.04%, cumul 62.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> lea`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x41fbf8` (120 B)

- End VA: `0x41fc70`
- Instructions: 37
- Top mnemonics: `{'mov': 9, 'call': 4, 'push': 4, 'add': 4, 'int3': 4, 'pop': 3, 'lea': 2, 'cmp': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x41fbf8`

---

## Cluster #492: 1 functions (0.04%, cumul 62.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x420ea0` (384 B)

- End VA: `0x421020`
- Instructions: 38
- Top mnemonics: `{'mov': 23, 'push': 6, 'movabs': 2, 'call': 2, 'sub': 1, 'lea': 1, 'test': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 43

### All 1 VAs in cluster:

`0x420ea0`

---

## Cluster #493: 1 functions (0.04%, cumul 62.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x421020` (398 B)

- End VA: `0x4211ae`
- Instructions: 154
- Top mnemonics: `{'mov': 38, 'int3': 27, 'push': 24, 'add': 11, 'call': 9, 'pop': 9, 'je': 7, 'test': 6}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 41

### All 1 VAs in cluster:

`0x421020`

---

## Cluster #494: 1 functions (0.04%, cumul 62.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sub`

### Representative function: `0x4211ae` (80 B)

- End VA: `0x4211fe`
- Instructions: 27
- Top mnemonics: `{'mov': 15, 'cmp': 3, 'je': 3, 'add': 3, 'jmp': 1, 'nop': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4211ae`

---

## Cluster #495: 1 functions (0.04%, cumul 62.38%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4211fe` (898 B)

- End VA: `0x421580`
- Instructions: 48
- Top mnemonics: `{'push': 9, 'mov': 9, 'int3': 6, 'pop': 4, 'cmp': 3, 'xor': 3, 'call': 2, 'add': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4211fe`

---

## Cluster #496: 1 functions (0.04%, cumul 62.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x421580` (208 B)

- End VA: `0x421650`
- Instructions: 69
- Top mnemonics: `{'mov': 20, 'push': 11, 'add': 8, 'call': 6, 'cmp': 6, 'jb': 4, 'lea': 3, 'sub': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x421580`

---

## Cluster #497: 1 functions (0.04%, cumul 62.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x4216a0` (144 B)

- End VA: `0x421730`
- Instructions: 49
- Top mnemonics: `{'mov': 12, 'push': 11, 'call': 5, 'add': 5, 'cmp': 3, 'pop': 3, 'lea': 2, 'jb': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4216a0`

---

## Cluster #498: 1 functions (0.04%, cumul 62.49%)

- **Size bucket**: ?
- **Prologue**: `call -> add -> sub -> mov`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x421d56` (106 B)

- End VA: `0x421dc0`
- Instructions: 33
- Top mnemonics: `{'add': 5, 'mov': 5, 'call': 4, 'push': 4, 'int3': 4, 'pop': 3, 'sub': 2, 'cmp': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x421d56`

---

## Cluster #499: 1 functions (0.04%, cumul 62.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x421dc0` (143 B)

- End VA: `0x421e4f`
- Instructions: 46
- Top mnemonics: `{'mov': 12, 'push': 4, 'xor': 3, 'cmp': 3, 'or': 2, 'and': 2, 'jne': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x421dc0`

---

## Cluster #500: 1 functions (0.04%, cumul 62.56%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x421e4f` (33 B)

- End VA: `0x421e70`
- Instructions: 21
- Top mnemonics: `{'int3': 15, 'push': 4, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x421e4f`

---

## Cluster #501: 1 functions (0.04%, cumul 62.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x421e70` (704 B)

- End VA: `0x422130`
- Instructions: 263
- Top mnemonics: `{'mov': 76, 'int3': 70, 'push': 41, 'pop': 23, 'ret': 11, 'call': 9, 'add': 9, 'lea': 6}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x421e70`

---

## Cluster #502: 1 functions (0.04%, cumul 62.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `push`

### Representative function: `0x422240` (319 B)

- End VA: `0x42237f`
- Instructions: 106
- Top mnemonics: `{'mov': 40, 'push': 13, 'add': 9, 'cmp': 8, 'lea': 6, 'jb': 5, 'call': 5, 'sub': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x422240`

---

## Cluster #503: 1 functions (0.04%, cumul 62.67%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> add -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42237f` (81 B)

- End VA: `0x4223d0`
- Instructions: 35
- Top mnemonics: `{'int3': 14, 'mov': 7, 'pop': 4, 'call': 3, 'push': 1, 'add': 1, 'lea': 1, 'ret': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42237f`

---

## Cluster #504: 1 functions (0.04%, cumul 62.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `sub`

### Representative function: `0x4223d0` (122 B)

- End VA: `0x42244a`
- Instructions: 30
- Top mnemonics: `{'mov': 13, 'push': 4, 'sub': 3, 'lea': 3, 'movabs': 1, 'fmul': 1, 'je': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4223d0`

---

## Cluster #505: 1 functions (0.04%, cumul 62.75%)

- **Size bucket**: ?
- **Prologue**: `jmp -> lea -> mov -> lea`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x42244a` (422 B)

- End VA: `0x4225f0`
- Instructions: 136
- Top mnemonics: `{'mov': 47, 'lea': 13, 'int3': 12, 'cmp': 8, 'call': 8, 'add': 8, 'sub': 6, 'pop': 6}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42244a`

---

## Cluster #506: 1 functions (0.04%, cumul 62.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `lea`

### Representative function: `0x4225f0` (127 B)

- End VA: `0x42266f`
- Instructions: 34
- Top mnemonics: `{'mov': 12, 'push': 5, 'lea': 3, 'add': 3, 'movabs': 2, 'cmp': 2, 'sub': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 14

### All 1 VAs in cluster:

`0x4225f0`

---

## Cluster #507: 1 functions (0.04%, cumul 62.82%)

- **Size bucket**: ?
- **Prologue**: `movsd -> add -> mov -> mov`
- **Top mnemonics**: `call, int3`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42266f` (289 B)

- End VA: `0x422790`
- Instructions: 100
- Top mnemonics: `{'mov': 31, 'int3': 12, 'call': 10, 'add': 7, 'push': 6, 'cmp': 5, 'pop': 5, 'jne': 4}`
- Direct calls: 6
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42266f`

---

## Cluster #508: 1 functions (0.04%, cumul 62.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x422790` (133 B)

- End VA: `0x422815`
- Instructions: 40
- Top mnemonics: `{'mov': 13, 'add': 6, 'push': 5, 'test': 3, 'lea': 2, 'call': 2, 'je': 2, 'jmp': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x422790`

---

## Cluster #509: 1 functions (0.04%, cumul 62.89%)

- **Size bucket**: ?
- **Prologue**: `add -> lock add -> add -> lea`
- **Top mnemonics**: `add, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x422815` (122 B)

- End VA: `0x42288f`
- Instructions: 34
- Top mnemonics: `{'mov': 7, 'add': 6, 'movups': 6, 'call': 4, 'lea': 3, 'push': 3, 'pop': 2, 'lock add': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x422815`

---

## Cluster #510: 1 functions (0.04%, cumul 62.93%)

- **Size bucket**: ?
- **Prologue**: `add -> in -> or -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42288f` (363 B)

- End VA: `0x4229fa`
- Instructions: 167
- Top mnemonics: `{'int3': 38, 'mov': 29, 'push': 28, 'pop': 14, 'add': 13, 'call': 10, 'ret': 6, 'cmp': 5}`
- Direct calls: 6
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42288f`

---

## Cluster #511: 1 functions (0.04%, cumul 62.97%)

- **Size bucket**: ?
- **Prologue**: `int3 -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4229fa` (271 B)

- End VA: `0x422b09`
- Instructions: 104
- Top mnemonics: `{'int3': 22, 'push': 22, 'mov': 16, 'add': 10, 'pop': 10, 'cmp': 4, 'movzx': 4, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4229fa`

---

## Cluster #512: 1 functions (0.04%, cumul 63.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> lea -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x422b09` (379 B)

- End VA: `0x422c84`
- Instructions: 86
- Top mnemonics: `{'mov': 21, 'push': 16, 'lea': 6, 'pop': 6, 'int3': 6, 'add': 5, 'xor': 5, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x422b09`

---

## Cluster #513: 1 functions (0.04%, cumul 63.04%)

- **Size bucket**: ?
- **Prologue**: `add -> lea -> lea -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x422c84` (76 B)

- End VA: `0x422cd0`
- Instructions: 34
- Top mnemonics: `{'int3': 8, 'push': 4, 'mov': 4, 'add': 3, 'lea': 2, 'call': 2, 'cmp': 2, 'xor': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x422c84`

---

## Cluster #514: 1 functions (0.04%, cumul 63.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `pop`

### Representative function: `0x422d60` (392 B)

- End VA: `0x422ee8`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'push': 4, 'sub': 1, 'lea': 1, 'movabs': 1, 'add': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x422d60`

---

## Cluster #515: 1 functions (0.04%, cumul 63.11%)

- **Size bucket**: ?
- **Prologue**: `add -> loop -> add -> mov`
- **Top mnemonics**: `add, loop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x422ee8` (168 B)

- End VA: `0x422f90`
- Instructions: 4
- Top mnemonics: `{'add': 2, 'loop': 1, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x422ee8`

---

## Cluster #516: 1 functions (0.04%, cumul 63.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x423010` (272 B)

- End VA: `0x423120`
- Instructions: 84
- Top mnemonics: `{'mov': 26, 'push': 11, 'add': 6, 'call': 5, 'pop': 4, 'int3': 4, 'sub': 3, 'lea': 3}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x423010`

---

## Cluster #517: 1 functions (0.04%, cumul 63.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x423490` (1216 B)

- End VA: `0x423950`
- Instructions: 498
- Top mnemonics: `{'int3': 252, 'mov': 130, 'jmp': 41, 'call': 16, 'push': 13, 'lea': 8, 'add': 8, 'test': 7}`
- Direct calls: 4
- Indirect calls: 12
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x423490`

---

## Cluster #518: 1 functions (0.04%, cumul 63.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x423aa0` (261 B)

- End VA: `0x423ba5`
- Instructions: 79
- Top mnemonics: `{'mov': 42, 'cmp': 7, 'call': 5, 'push': 4, 'jb': 4, 'lea': 4, 'je': 4, 'sub': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x423aa0`

---

## Cluster #519: 1 functions (0.04%, cumul 63.26%)

- **Size bucket**: ?
- **Prologue**: `xor -> jb -> mov -> mov`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x423ba5` (395 B)

- End VA: `0x423d30`
- Instructions: 105
- Top mnemonics: `{'mov': 29, 'movups': 23, 'int3': 14, 'cmp': 5, 'jmp': 5, 'call': 4, 'movsd': 4, 'pop': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x423ba5`

---

## Cluster #520: 1 functions (0.04%, cumul 63.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x423d30` (244 B)

- End VA: `0x423e24`
- Instructions: 72
- Top mnemonics: `{'mov': 22, 'push': 7, 'call': 5, 'cmp': 5, 'test': 4, 'int3': 4, 'je': 3, 'lea': 3}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x423d30`

---

## Cluster #521: 1 functions (0.04%, cumul 63.33%)

- **Size bucket**: ?
- **Prologue**: `sub -> add -> add -> adc`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x423e24` (764 B)

- End VA: `0x424120`
- Instructions: 134
- Top mnemonics: `{'mov': 31, 'movups': 28, 'int3': 19, 'add': 10, 'cmp': 7, 'lea': 5, 'call': 5, 'sub': 4}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x423e24`

---

## Cluster #522: 1 functions (0.04%, cumul 63.37%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> add`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4242c0` (144 B)

- End VA: `0x424350`
- Instructions: 47
- Top mnemonics: `{'mov': 9, 'add': 8, 'call': 7, 'push': 5, 'int3': 4, 'sub': 3, 'pop': 3, 'cmp': 1}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4242c0`

---

## Cluster #523: 1 functions (0.04%, cumul 63.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x424500` (32 B)

- End VA: `0x424520`
- Instructions: 22
- Top mnemonics: `{'int3': 13, 'mov': 2, 'push': 2, 'test': 1, 'je': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x424500`

---

## Cluster #524: 1 functions (0.04%, cumul 63.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> movsd -> movsd -> movups`
- **Top mnemonics**: `movsd, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42495f` (84 B)

- End VA: `0x4249b3`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'movups': 4, 'movsd': 2, 'add': 2, 'jmp': 1, 'cmp': 1, 'je': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42495f`

---

## Cluster #525: 1 functions (0.04%, cumul 63.48%)

- **Size bucket**: ?
- **Prologue**: `rol -> mov -> test -> je`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4249b3` (76 B)

- End VA: `0x4249ff`
- Instructions: 23
- Top mnemonics: `{'mov': 4, 'add': 4, 'lea': 3, 'sub': 3, 'je': 2, 'neg': 2, 'rol': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4249b3`

---

## Cluster #526: 1 functions (0.04%, cumul 63.52%)

- **Size bucket**: ?
- **Prologue**: `ret -> sar -> fimul -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `push`

### Representative function: `0x4249ff` (194 B)

- End VA: `0x424ac1`
- Instructions: 51
- Top mnemonics: `{'mov': 13, 'push': 7, 'call': 6, 'cmp': 3, 'jb': 3, 'add': 2, 'lea': 2, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 5
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4249ff`

---

## Cluster #527: 1 functions (0.04%, cumul 63.55%)

- **Size bucket**: ?
- **Prologue**: `add -> call -> rcr -> add`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `movups`

### Representative function: `0x424ac1` (358 B)

- End VA: `0x424c27`
- Instructions: 96
- Top mnemonics: `{'mov': 24, 'call': 10, 'push': 9, 'add': 7, 'cmp': 7, 'lea': 5, 'movups': 5, 'je': 4}`
- Direct calls: 1
- Indirect calls: 9
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x424ac1`

---

## Cluster #528: 1 functions (0.04%, cumul 63.59%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> test`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x424c27` (1145 B)

- End VA: `0x4250a0`
- Instructions: 3
- Top mnemonics: `{'add': 2, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x424c27`

---

## Cluster #529: 1 functions (0.04%, cumul 63.63%)

- **Size bucket**: ?
- **Prologue**: `shr -> push -> cmp -> add`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x4250d6` (268 B)

- End VA: `0x4251e2`
- Instructions: 75
- Top mnemonics: `{'push': 23, 'mov': 20, 'call': 7, 'lea': 6, 'test': 5, 'je': 5, 'jmp': 4, 'add': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4250d6`

---

## Cluster #530: 1 functions (0.04%, cumul 63.66%)

- **Size bucket**: ?
- **Prologue**: `ror -> mov -> jne -> jmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4251e2` (510 B)

- End VA: `0x4253e0`
- Instructions: 160
- Top mnemonics: `{'push': 29, 'int3': 24, 'mov': 23, 'movups': 17, 'call': 13, 'sub': 6, 'add': 6, 'pop': 6}`
- Direct calls: 9
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4251e2`

---

## Cluster #531: 1 functions (0.04%, cumul 63.70%)

- **Size bucket**: ?
- **Prologue**: `jge -> lea -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `call`

### Representative function: `0x42541b` (125 B)

- End VA: `0x425498`
- Instructions: 37
- Top mnemonics: `{'push': 10, 'mov': 5, 'lea': 4, 'call': 4, 'xorps': 2, 'jge': 1, 'test': 1, 'sete': 1}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42541b`

---

## Cluster #532: 1 functions (0.04%, cumul 63.74%)

- **Size bucket**: ?
- **Prologue**: `rol -> add -> and -> dec`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42569b` (1673 B)

- End VA: `0x425d24`
- Instructions: 353
- Top mnemonics: `{'mov': 168, 'lea': 43, 'call': 23, 'cmp': 15, 'add': 12, 'movups': 10, 'test': 9, 'sub': 9}`
- Direct calls: 23
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x42569b`

---

## Cluster #533: 1 functions (0.04%, cumul 63.77%)

- **Size bucket**: ?
- **Prologue**: `sbb -> enter -> cmp -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x425d24` (2360 B)

- End VA: `0x42665c`
- Instructions: 506
- Top mnemonics: `{'mov': 245, 'lea': 74, 'call': 35, 'cmp': 22, 'movups': 15, 'sub': 14, 'jb': 11, 'test': 11}`
- Direct calls: 35
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x425d24`

---

## Cluster #534: 1 functions (0.04%, cumul 63.81%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> mov -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42665c` (233 B)

- End VA: `0x426745`
- Instructions: 41
- Top mnemonics: `{'mov': 25, 'lea': 8, 'call': 4, 'sub': 3, 'add': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42665c`

---

## Cluster #535: 1 functions (0.04%, cumul 63.85%)

- **Size bucket**: ?
- **Prologue**: `lea -> mov -> mov -> lea`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jb`

### Representative function: `0x426745` (983 B)

- End VA: `0x426b1c`
- Instructions: 238
- Top mnemonics: `{'mov': 102, 'cmp': 31, 'add': 20, 'jb': 20, 'lea': 18, 'sub': 13, 'call': 12, 'jae': 8}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x426745`

---

## Cluster #536: 1 functions (0.04%, cumul 63.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> sub -> cmp`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x426b1c` (310 B)

- End VA: `0x426c52`
- Instructions: 87
- Top mnemonics: `{'mov': 35, 'cmp': 14, 'add': 10, 'jb': 9, 'sub': 5, 'jae': 5, 'call': 5, 'lea': 4}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x426b1c`

---

## Cluster #537: 1 functions (0.04%, cumul 63.92%)

- **Size bucket**: ?
- **Prologue**: `push -> add -> add -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `lea`

### Representative function: `0x426c52` (198 B)

- End VA: `0x426d18`
- Instructions: 55
- Top mnemonics: `{'mov': 21, 'add': 8, 'cmp': 8, 'jb': 5, 'sub': 3, 'jae': 3, 'call': 3, 'lea': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x426c52`

---

## Cluster #538: 1 functions (0.04%, cumul 63.96%)

- **Size bucket**: ?
- **Prologue**: `add -> jb -> mov -> add`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movsd`

### Representative function: `0x426d18` (682 B)

- End VA: `0x426fc2`
- Instructions: 154
- Top mnemonics: `{'mov': 61, 'cmp': 13, 'lea': 12, 'call': 9, 'add': 8, 'jb': 7, 'movups': 7, 'movsd': 6}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x426d18`

---

## Cluster #539: 1 functions (0.04%, cumul 63.99%)

- **Size bucket**: ?
- **Prologue**: `movsd -> mov -> mov -> add`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x426fc2` (1972 B)

- End VA: `0x427776`
- Instructions: 467
- Top mnemonics: `{'mov': 193, 'cmp': 55, 'add': 36, 'jb': 31, 'lea': 29, 'call': 26, 'sub': 25, 'jae': 14}`
- Direct calls: 26
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x426fc2`

---

## Cluster #540: 1 functions (0.04%, cumul 64.03%)

- **Size bucket**: ?
- **Prologue**: `jo -> and -> mov -> call`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `call`

### Representative function: `0x427776` (379 B)

- End VA: `0x4278f1`
- Instructions: 81
- Top mnemonics: `{'mov': 39, 'call': 14, 'lea': 5, 'cmp': 4, 'add': 3, 'pop': 3, 'je': 2, 'sub': 2}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x427776`

---

## Cluster #541: 1 functions (0.04%, cumul 64.07%)

- **Size bucket**: ?
- **Prologue**: `and -> add -> call -> nop`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4278f1` (433 B)

- End VA: `0x427aa2`
- Instructions: 108
- Top mnemonics: `{'mov': 35, 'lea': 11, 'add': 10, 'call': 7, 'sub': 7, 'cmp': 7, 'nop': 6, 'push': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4278f1`

---

## Cluster #542: 1 functions (0.04%, cumul 64.10%)

- **Size bucket**: ?
- **Prologue**: `xor -> add -> add -> insb`
- **Top mnemonics**: `add, insb, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `and`

### Representative function: `0x427aa2` (863 B)

- End VA: `0x427e01`
- Instructions: 7
- Top mnemonics: `{'add': 2, 'xor': 1, 'insb': 1, 'mov': 1, 'dec': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x427aa2`

---

## Cluster #543: 1 functions (0.04%, cumul 64.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> add -> xchg`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x427e01` (289 B)

- End VA: `0x427f22`
- Instructions: 82
- Top mnemonics: `{'lea': 16, 'mov': 10, 'add': 9, 'call': 9, 'push': 8, 'sub': 8, 'pop': 7, 'ret': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x427e01`

---

## Cluster #544: 1 functions (0.04%, cumul 64.18%)

- **Size bucket**: ?
- **Prologue**: `and -> add -> mov -> call`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `sub`

### Representative function: `0x427f22` (180 B)

- End VA: `0x427fd6`
- Instructions: 51
- Top mnemonics: `{'mov': 15, 'lea': 6, 'add': 5, 'call': 4, 'pop': 4, 'ret': 4, 'nop': 4, 'push': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x427f22`

---

## Cluster #545: 1 functions (0.04%, cumul 64.21%)

- **Size bucket**: ?
- **Prologue**: `adc`
- **Top mnemonics**: `adc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `adc`

### Representative function: `0x427fd6` (124 B)

- End VA: `0x428052`
- Instructions: 1
- Top mnemonics: `{'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x427fd6`

---

## Cluster #546: 1 functions (0.04%, cumul 64.25%)

- **Size bucket**: ?
- **Prologue**: `and -> pop -> ret -> nop`
- **Top mnemonics**: `lea, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x428052` (254 B)

- End VA: `0x428150`
- Instructions: 73
- Top mnemonics: `{'lea': 13, 'mov': 12, 'pop': 7, 'ret': 7, 'call': 7, 'push': 6, 'sub': 6, 'add': 6}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x428052`

---

## Cluster #547: 1 functions (0.04%, cumul 64.29%)

- **Size bucket**: ?
- **Prologue**: `cmp`
- **Top mnemonics**: `cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4282ba` (134 B)

- End VA: `0x428340`
- Instructions: 1
- Top mnemonics: `{'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4282ba`

---

## Cluster #548: 1 functions (0.04%, cumul 64.32%)

- **Size bucket**: ?
- **Prologue**: `std`
- **Top mnemonics**: `std`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `std`

### Representative function: `0x428422` (174 B)

- End VA: `0x4284d0`
- Instructions: 1
- Top mnemonics: `{'std': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x428422`

---

## Cluster #549: 1 functions (0.04%, cumul 64.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x4284d0` (667 B)

- End VA: `0x42876b`
- Instructions: 198
- Top mnemonics: `{'mov': 43, 'push': 29, 'add': 23, 'cmp': 22, 'call': 15, 'jb': 13, 'lea': 9, 'movups': 8}`
- Direct calls: 8
- Indirect calls: 7
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4284d0`

---

## Cluster #550: 1 functions (0.04%, cumul 64.40%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> cmp -> jb`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42876b` (117 B)

- End VA: `0x4287e0`
- Instructions: 50
- Top mnemonics: `{'int3': 14, 'add': 7, 'mov': 5, 'push': 5, 'call': 5, 'pop': 4, 'cmp': 2, 'sub': 2}`
- Direct calls: 2
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42876b`

---

## Cluster #551: 1 functions (0.04%, cumul 64.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4287e0` (280 B)

- End VA: `0x4288f8`
- Instructions: 72
- Top mnemonics: `{'mov': 33, 'push': 10, 'lea': 7, 'add': 7, 'call': 6, 'movups': 2, 'sub': 1, 'movabs': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4287e0`

---

## Cluster #552: 1 functions (0.04%, cumul 64.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4288f8` (296 B)

- End VA: `0x428a20`
- Instructions: 104
- Top mnemonics: `{'mov': 42, 'call': 18, 'push': 9, 'pop': 6, 'test': 5, 'je': 5, 'add': 5, 'int3': 4}`
- Direct calls: 4
- Indirect calls: 14
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4288f8`

---

## Cluster #553: 1 functions (0.04%, cumul 64.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x428a20` (272 B)

- End VA: `0x428b30`
- Instructions: 96
- Top mnemonics: `{'mov': 35, 'int3': 13, 'add': 7, 'call': 7, 'cmp': 6, 'pop': 6, 'jb': 4, 'push': 3}`
- Direct calls: 3
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x428a20`

---

## Cluster #554: 1 functions (0.04%, cumul 64.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x428b30` (256 B)

- End VA: `0x428c30`
- Instructions: 67
- Top mnemonics: `{'movups': 17, 'push': 16, 'mov': 12, 'lea': 4, 'call': 4, 'int3': 4, 'pop': 3, 'sub': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x428b30`

---

## Cluster #555: 1 functions (0.04%, cumul 64.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movsd, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x428c30` (679 B)

- End VA: `0x428ed7`
- Instructions: 189
- Top mnemonics: `{'mov': 69, 'movsd': 18, 'movups': 18, 'cmp': 13, 'add': 12, 'je': 10, 'sub': 7, 'xorps': 6}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x428c30`

---

## Cluster #556: 1 functions (0.04%, cumul 64.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> mov -> mov`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x428ed7` (233 B)

- End VA: `0x428fc0`
- Instructions: 67
- Top mnemonics: `{'mov': 18, 'movups': 7, 'int3': 7, 'movsd': 6, 'add': 5, 'pop': 4, 'call': 3, 'je': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x428ed7`

---

## Cluster #557: 1 functions (0.04%, cumul 64.65%)

- **Size bucket**: ?
- **Prologue**: `adc -> add -> add -> xor`
- **Top mnemonics**: `adc, add, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `xor`

### Representative function: `0x4293bf` (81 B)

- End VA: `0x429410`
- Instructions: 4
- Top mnemonics: `{'add': 2, 'adc': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4293bf`

---

## Cluster #558: 1 functions (0.04%, cumul 64.69%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `test`

### Representative function: `0x4294c0` (175 B)

- End VA: `0x42956f`
- Instructions: 54
- Top mnemonics: `{'mov': 16, 'push': 11, 'call': 6, 'add': 5, 'test': 4, 'je': 3, 'jne': 2, 'lea': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4294c0`

---

## Cluster #559: 1 functions (0.04%, cumul 64.73%)

- **Size bucket**: ?
- **Prologue**: `je -> mov -> mov -> xor`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42956f` (65 B)

- End VA: `0x4295b0`
- Instructions: 33
- Top mnemonics: `{'int3': 11, 'mov': 7, 'pop': 5, 'xor': 2, 'ret': 2, 'je': 1, 'cmp': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42956f`

---

## Cluster #560: 1 functions (0.04%, cumul 64.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `and, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4295b0` (311 B)

- End VA: `0x4296e7`
- Instructions: 110
- Top mnemonics: `{'mov': 41, 'cmp': 17, 'and': 5, 'jmp': 5, 'push': 4, 'pop': 4, 'lea': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4295b0`

---

## Cluster #561: 1 functions (0.04%, cumul 64.80%)

- **Size bucket**: ?
- **Prologue**: `add -> or -> cmp -> jg`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `nop`

### Representative function: `0x4296e7` (523 B)

- End VA: `0x4298f2`
- Instructions: 174
- Top mnemonics: `{'mov': 62, 'cmp': 18, 'int3': 12, 'or': 10, 'jmp': 8, 'and': 7, 'lea': 7, 'add': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4296e7`

---

## Cluster #562: 1 functions (0.04%, cumul 64.84%)

- **Size bucket**: ?
- **Prologue**: `sbb -> clc -> add -> lea`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4298f2` (327 B)

- End VA: `0x429a39`
- Instructions: 110
- Top mnemonics: `{'mov': 42, 'cmp': 12, 'add': 10, 'lea': 7, 'shr': 5, 'or': 5, 'ja': 4, 'and': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4298f2`

---

## Cluster #563: 1 functions (0.04%, cumul 64.87%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `push`

### Representative function: `0x429b50` (271 B)

- End VA: `0x429c5f`
- Instructions: 79
- Top mnemonics: `{'mov': 36, 'push': 12, 'add': 8, 'lea': 5, 'cmp': 3, 'sub': 2, 'movabs': 2, 'call': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429b50`

---

## Cluster #564: 1 functions (0.04%, cumul 64.91%)

- **Size bucket**: ?
- **Prologue**: `adc -> jne -> push -> call`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `sub`

### Representative function: `0x429c5f` (347 B)

- End VA: `0x429dba`
- Instructions: 104
- Top mnemonics: `{'mov': 40, 'cmp': 12, 'lea': 6, 'push': 5, 'add': 5, 'call': 4, 'sub': 4, 'jae': 3}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429c5f`

---

## Cluster #565: 1 functions (0.04%, cumul 64.95%)

- **Size bucket**: ?
- **Prologue**: `jmp -> jae -> add -> mov`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x429dba` (165 B)

- End VA: `0x429e5f`
- Instructions: 48
- Top mnemonics: `{'mov': 15, 'jmp': 6, 'push': 6, 'add': 5, 'call': 3, 'cmp': 3, 'jb': 2, 'jae': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429dba`

---

## Cluster #566: 1 functions (0.04%, cumul 64.98%)

- **Size bucket**: ?
- **Prologue**: `nop -> mov -> cmp -> ja`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x429e5f` (134 B)

- End VA: `0x429ee5`
- Instructions: 33
- Top mnemonics: `{'mov': 13, 'lea': 5, 'cmp': 4, 'sub': 2, 'jmp': 2, 'jb': 2, 'nop': 1, 'ja': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429e5f`

---

## Cluster #567: 1 functions (0.04%, cumul 65.02%)

- **Size bucket**: ?
- **Prologue**: `add -> adc -> movups -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x429ee5` (108 B)

- End VA: `0x429f51`
- Instructions: 32
- Top mnemonics: `{'mov': 8, 'add': 4, 'cmp': 4, 'movups': 3, 'jmp': 2, 'jne': 2, 'push': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429ee5`

---

## Cluster #568: 1 functions (0.04%, cumul 65.05%)

- **Size bucket**: ?
- **Prologue**: `sub -> cmp -> jae -> add`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x429f51` (98 B)

- End VA: `0x429fb3`
- Instructions: 31
- Top mnemonics: `{'mov': 8, 'add': 5, 'cmp': 4, 'push': 4, 'sub': 2, 'jae': 2, 'call': 2, 'jb': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429f51`

---

## Cluster #569: 1 functions (0.04%, cumul 65.09%)

- **Size bucket**: ?
- **Prologue**: `sub -> xorps -> movups -> mov`
- **Top mnemonics**: `add, call, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x429fb3` (109 B)

- End VA: `0x42a020`
- Instructions: 29
- Top mnemonics: `{'call': 7, 'add': 4, 'int3': 4, 'push': 3, 'sub': 2, 'mov': 2, 'lea': 2, 'xorps': 1}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x429fb3`

---

## Cluster #570: 1 functions (0.04%, cumul 65.13%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42a020` (48 B)

- End VA: `0x42a050`
- Instructions: 20
- Top mnemonics: `{'push': 5, 'mov': 5, 'int3': 5, 'call': 2, 'sub': 1, 'xor': 1, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x42a020`

---

## Cluster #571: 1 functions (0.04%, cumul 65.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `push`

### Representative function: `0x42a1c0` (753 B)

- End VA: `0x42a4b1`
- Instructions: 237
- Top mnemonics: `{'mov': 60, 'push': 42, 'cmp': 25, 'add': 20, 'call': 17, 'jb': 14, 'lea': 13, 'je': 7}`
- Direct calls: 12
- Indirect calls: 5
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x42a1c0`

---

## Cluster #572: 1 functions (0.04%, cumul 65.20%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> add`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42a4b1` (223 B)

- End VA: `0x42a590`
- Instructions: 70
- Top mnemonics: `{'mov': 14, 'add': 10, 'push': 7, 'cmp': 7, 'call': 5, 'jb': 4, 'int3': 4, 'sub': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42a4b1`

---

## Cluster #573: 1 functions (0.04%, cumul 65.24%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> push -> sal`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jb`

### Representative function: `0x42a73d` (463 B)

- End VA: `0x42a90c`
- Instructions: 111
- Top mnemonics: `{'mov': 29, 'push': 13, 'lea': 12, 'cmp': 9, 'movups': 7, 'call': 7, 'je': 6, 'add': 5}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42a73d`

---

## Cluster #574: 1 functions (0.04%, cumul 65.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `test`

### Representative function: `0x42a90c` (150 B)

- End VA: `0x42a9a2`
- Instructions: 43
- Top mnemonics: `{'mov': 10, 'push': 9, 'lea': 7, 'call': 5, 'add': 3, 'cmp': 3, 'test': 2, 'jb': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42a90c`

---

## Cluster #575: 1 functions (0.04%, cumul 65.31%)

- **Size bucket**: ?
- **Prologue**: `or -> test -> add -> add`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x42a9a2` (782 B)

- End VA: `0x42acb0`
- Instructions: 233
- Top mnemonics: `{'add': 36, 'mov': 32, 'call': 23, 'push': 20, 'lea': 20, 'cmp': 16, 'sub': 12, 'pop': 12}`
- Direct calls: 22
- Indirect calls: 1
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x42a9a2`

---

## Cluster #576: 1 functions (0.04%, cumul 65.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x42acb0` (352 B)

- End VA: `0x42ae10`
- Instructions: 121
- Top mnemonics: `{'mov': 26, 'cmp': 14, 'add': 7, 'jmp': 7, 'movzx': 7, 'push': 5, 'xor': 5, 'lea': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42acb0`

---

## Cluster #577: 1 functions (0.04%, cumul 65.38%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> and -> out`
- **Top mnemonics**: `add, and, out`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `out`

### Representative function: `0x42afe2` (356 B)

- End VA: `0x42b146`
- Instructions: 4
- Top mnemonics: `{'add': 2, 'and': 1, 'out': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42afe2`

---

## Cluster #578: 1 functions (0.04%, cumul 65.42%)

- **Size bucket**: ?
- **Prologue**: `test -> add -> cmp -> je`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x42b146` (238 B)

- End VA: `0x42b234`
- Instructions: 53
- Top mnemonics: `{'mov': 23, 'push': 5, 'test': 4, 'add': 3, 'cmp': 3, 'je': 3, 'call': 3, 'movaps': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b146`

---

## Cluster #579: 1 functions (0.04%, cumul 65.46%)

- **Size bucket**: ?
- **Prologue**: `add -> cmp -> jg -> cmp`
- **Top mnemonics**: `cmp, jg`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42b234` (112 B)

- End VA: `0x42b2a4`
- Instructions: 28
- Top mnemonics: `{'cmp': 9, 'mov': 5, 'jg': 3, 'je': 3, 'jne': 3, 'jmp': 2, 'add': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b234`

---

## Cluster #580: 1 functions (0.04%, cumul 65.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `add`

### Representative function: `0x42b2a4` (267 B)

- End VA: `0x42b3af`
- Instructions: 70
- Top mnemonics: `{'mov': 19, 'push': 12, 'call': 9, 'jmp': 6, 'add': 6, 'test': 5, 'je': 4, 'lea': 3}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b2a4`

---

## Cluster #581: 1 functions (0.04%, cumul 65.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> lea -> lea -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x42b45f` (1072 B)

- End VA: `0x42b88f`
- Instructions: 166
- Top mnemonics: `{'push': 30, 'mov': 20, 'call': 20, 'add': 20, 'int3': 12, 'lea': 10, 'jmp': 8, 'sub': 8}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b45f`

---

## Cluster #582: 1 functions (0.04%, cumul 65.57%)

- **Size bucket**: ?
- **Prologue**: `movsd -> xorps -> movups -> push`
- **Top mnemonics**: `movsd, push, xorps`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `push`

### Representative function: `0x42b88f` (54 B)

- End VA: `0x42b8c5`
- Instructions: 16
- Top mnemonics: `{'push': 4, 'xorps': 3, 'movsd': 2, 'movups': 2, 'call': 2, 'add': 1, 'lea': 1, 'mov': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b88f`

---

## Cluster #583: 1 functions (0.04%, cumul 65.60%)

- **Size bucket**: ?
- **Prologue**: `add -> lock add -> add -> lea`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42b8c5` (283 B)

- End VA: `0x42b9e0`
- Instructions: 102
- Top mnemonics: `{'mov': 18, 'add': 15, 'int3': 12, 'push': 11, 'lea': 7, 'call': 7, 'cmp': 7, 'sub': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42b8c5`

---

## Cluster #584: 1 functions (0.04%, cumul 65.64%)

- **Size bucket**: ?
- **Prologue**: `test`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x42be65` (76 B)

- End VA: `0x42beb1`
- Instructions: 1
- Top mnemonics: `{'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42be65`

---

## Cluster #585: 1 functions (0.04%, cumul 65.68%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `inc`

### Representative function: `0x42beb1` (306 B)

- End VA: `0x42bfe3`
- Instructions: 72
- Top mnemonics: `{'mov': 30, 'jne': 9, 'cmp': 8, 'jmp': 7, 'test': 6, 'je': 4, 'movzx': 3, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42beb1`

---

## Cluster #586: 1 functions (0.04%, cumul 65.71%)

- **Size bucket**: ?
- **Prologue**: `xchg -> mov -> jmp -> mov`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sub`

### Representative function: `0x42bfe3` (220 B)

- End VA: `0x42c0bf`
- Instructions: 58
- Top mnemonics: `{'mov': 27, 'cmp': 8, 'jmp': 5, 'je': 4, 'lea': 4, 'add': 3, 'jne': 3, 'xchg': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42bfe3`

---

## Cluster #587: 1 functions (0.04%, cumul 65.75%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> mov -> mov`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x42c0bf` (60 B)

- End VA: `0x42c0fb`
- Instructions: 13
- Top mnemonics: `{'mov': 6, 'add': 2, 'lea': 2, 'test': 1, 'cmovne': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42c0bf`

---

## Cluster #588: 1 functions (0.04%, cumul 65.79%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42c0fb` (149 B)

- End VA: `0x42c190`
- Instructions: 49
- Top mnemonics: `{'mov': 9, 'push': 9, 'add': 6, 'int3': 6, 'call': 4, 'lea': 4, 'pop': 4, 'xor': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42c0fb`

---

## Cluster #589: 1 functions (0.04%, cumul 65.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x42c190` (800 B)

- End VA: `0x42c4b0`
- Instructions: 254
- Top mnemonics: `{'mov': 60, 'int3': 23, 'add': 22, 'push': 21, 'cmp': 21, 'call': 14, 'lea': 11, 'jb': 9}`
- Direct calls: 13
- Indirect calls: 1
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x42c190`

---

## Cluster #590: 1 functions (0.04%, cumul 65.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x42c4b0` (19 B)

- End VA: `0x42c4c3`
- Instructions: 9
- Top mnemonics: `{'push': 4, 'mov': 3, 'sub': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42c4b0`

---

## Cluster #591: 1 functions (0.04%, cumul 65.90%)

- **Size bucket**: ?
- **Prologue**: `js -> cmp -> je -> mov`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42c4c3` (541 B)

- End VA: `0x42c6e0`
- Instructions: 187
- Top mnemonics: `{'int3': 39, 'mov': 37, 'cmp': 16, 'jmp': 10, 'je': 9, 'test': 9, 'movzx': 9, 'jne': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42c4c3`

---

## Cluster #592: 1 functions (0.04%, cumul 65.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x42c6e0` (130 B)

- End VA: `0x42c762`
- Instructions: 17
- Top mnemonics: `{'mov': 8, 'push': 4, 'add': 2, 'sub': 1, 'lea': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42c6e0`

---

## Cluster #593: 1 functions (0.04%, cumul 65.97%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `movups`

### Representative function: `0x42c762` (544 B)

- End VA: `0x42c982`
- Instructions: 157
- Top mnemonics: `{'mov': 38, 'push': 21, 'add': 17, 'call': 16, 'lea': 12, 'cmp': 9, 'movups': 7, 'jmp': 6}`
- Direct calls: 13
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42c762`

---

## Cluster #594: 1 functions (0.04%, cumul 66.01%)

- **Size bucket**: ?
- **Prologue**: `and -> add -> add -> call`
- **Top mnemonics**: `add, call, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42c982` (46 B)

- End VA: `0x42c9b0`
- Instructions: 25
- Top mnemonics: `{'int3': 12, 'add': 4, 'call': 2, 'and': 1, 'nop': 1, 'push': 1, 'sub': 1, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42c982`

---

## Cluster #595: 1 functions (0.04%, cumul 66.04%)

- **Size bucket**: ?
- **Prologue**: `jae -> jmp -> nop -> lea`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42ca8a` (152 B)

- End VA: `0x42cb22`
- Instructions: 48
- Top mnemonics: `{'mov': 13, 'cmp': 6, 'add': 6, 'lea': 5, 'push': 5, 'jb': 3, 'jae': 2, 'nop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42ca8a`

---

## Cluster #596: 1 functions (0.04%, cumul 66.08%)

- **Size bucket**: ?
- **Prologue**: `or -> adc -> movsd -> movups`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42cbe0` (256 B)

- End VA: `0x42cce0`
- Instructions: 92
- Top mnemonics: `{'mov': 14, 'add': 13, 'int3': 12, 'cmp': 6, 'push': 6, 'pop': 6, 'sub': 5, 'call': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42cbe0`

---

## Cluster #597: 1 functions (0.04%, cumul 66.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `lea`

### Representative function: `0x42cce0` (897 B)

- End VA: `0x42d061`
- Instructions: 258
- Top mnemonics: `{'mov': 75, 'push': 38, 'add': 27, 'lea': 20, 'cmp': 19, 'call': 15, 'jb': 11, 'jmp': 9}`
- Direct calls: 13
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x42cce0`

---

## Cluster #598: 1 functions (0.04%, cumul 66.15%)

- **Size bucket**: ?
- **Prologue**: `add -> push -> mov -> lea`
- **Top mnemonics**: `lea, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42d061` (64 B)

- End VA: `0x42d0a1`
- Instructions: 18
- Top mnemonics: `{'mov': 9, 'lea': 2, 'test': 2, 'je': 2, 'add': 1, 'push': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d061`

---

## Cluster #599: 1 functions (0.04%, cumul 66.19%)

- **Size bucket**: ?
- **Prologue**: `mov -> call -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `lea`

### Representative function: `0x42d0a1` (80 B)

- End VA: `0x42d0f1`
- Instructions: 20
- Top mnemonics: `{'mov': 8, 'call': 5, 'push': 3, 'test': 1, 'je': 1, 'add': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d0a1`

---

## Cluster #600: 1 functions (0.04%, cumul 66.23%)

- **Size bucket**: ?
- **Prologue**: `add -> xchg -> add -> add`
- **Top mnemonics**: `add, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42d0f1` (239 B)

- End VA: `0x42d1e0`
- Instructions: 74
- Top mnemonics: `{'add': 13, 'mov': 12, 'lea': 7, 'call': 6, 'pop': 6, 'sub': 5, 'push': 5, 'cmp': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d0f1`

---

## Cluster #601: 1 functions (0.04%, cumul 66.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42d1e0` (42 B)

- End VA: `0x42d20a`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'push': 4, 'cmp': 2, 'sub': 1, 'jne': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x42d1e0`

---

## Cluster #602: 1 functions (0.04%, cumul 66.30%)

- **Size bucket**: ?
- **Prologue**: `leave -> movzx -> cmp -> mov`
- **Top mnemonics**: `cmp, jne, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x42d31f` (48 B)

- End VA: `0x42d34f`
- Instructions: 14
- Top mnemonics: `{'cmp': 4, 'jne': 3, 'movzx': 2, 'mov': 2, 'leave': 1, 'jae': 1, 'nop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d31f`

---

## Cluster #603: 1 functions (0.04%, cumul 66.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jb -> jmp`
- **Top mnemonics**: `cmp, jb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x42d34f` (80 B)

- End VA: `0x42d39f`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'cmp': 4, 'jb': 2, 'movzx': 2, 'jmp': 1, 'not': 1, 'tzcnt': 1, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d34f`

---

## Cluster #604: 1 functions (0.04%, cumul 66.37%)

- **Size bucket**: ?
- **Prologue**: `or -> adc -> add`
- **Top mnemonics**: `adc, add, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x42d39f` (94 B)

- End VA: `0x42d3fd`
- Instructions: 3
- Top mnemonics: `{'or': 1, 'adc': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42d39f`

---

## Cluster #605: 1 functions (0.04%, cumul 66.41%)

- **Size bucket**: ?
- **Prologue**: `movzx -> mov -> cmp -> setb`
- **Top mnemonics**: `int3, movzx, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42d4b1` (47 B)

- End VA: `0x42d4e0`
- Instructions: 23
- Top mnemonics: `{'int3': 8, 'pop': 4, 'movzx': 2, 'mov': 2, 'add': 2, 'cmp': 1, 'setb': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d4b1`

---

## Cluster #606: 1 functions (0.04%, cumul 66.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `or`

### Representative function: `0x42d500` (257 B)

- End VA: `0x42d601`
- Instructions: 75
- Top mnemonics: `{'mov': 21, 'push': 16, 'add': 8, 'lea': 6, 'call': 6, 'test': 5, 'je': 2, 'sete': 2}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42d500`

---

## Cluster #607: 1 functions (0.04%, cumul 66.48%)

- **Size bucket**: ?
- **Prologue**: `fmul -> test -> add -> add`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42d601` (463 B)

- End VA: `0x42d7d0`
- Instructions: 140
- Top mnemonics: `{'mov': 25, 'add': 16, 'push': 16, 'call': 12, 'int3': 12, 'cmp': 8, 'movups': 7, 'jmp': 6}`
- Direct calls: 9
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d601`

---

## Cluster #608: 1 functions (0.04%, cumul 66.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `je`

### Representative function: `0x42d7d0` (81 B)

- End VA: `0x42d821`
- Instructions: 23
- Top mnemonics: `{'push': 8, 'mov': 8, 'cmp': 2, 'sub': 1, 'jb': 1, 'lea': 1, 'call': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42d7d0`

---

## Cluster #609: 1 functions (0.04%, cumul 66.56%)

- **Size bucket**: ?
- **Prologue**: `test -> jne -> push -> call`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42d821` (255 B)

- End VA: `0x42d920`
- Instructions: 85
- Top mnemonics: `{'push': 12, 'mov': 12, 'add': 10, 'call': 8, 'cmp': 7, 'int3': 5, 'lea': 4, 'jb': 4}`
- Direct calls: 4
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d821`

---

## Cluster #610: 1 functions (0.04%, cumul 66.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `lea`

### Representative function: `0x42d920` (138 B)

- End VA: `0x42d9aa`
- Instructions: 35
- Top mnemonics: `{'mov': 12, 'push': 6, 'add': 4, 'cmp': 3, 'lea': 2, 'sub': 1, 'movabs': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x42d920`

---

## Cluster #611: 1 functions (0.04%, cumul 66.63%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> add -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42d9aa` (630 B)

- End VA: `0x42dc20`
- Instructions: 194
- Top mnemonics: `{'mov': 50, 'push': 22, 'add': 18, 'cmp': 17, 'call': 13, 'int3': 12, 'je': 9, 'jmp': 8}`
- Direct calls: 10
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42d9aa`

---

## Cluster #612: 1 functions (0.04%, cumul 66.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `pop`

### Representative function: `0x42dcdf` (46 B)

- End VA: `0x42dd0d`
- Instructions: 18
- Top mnemonics: `{'mov': 6, 'pop': 4, 'push': 3, 'add': 2, 'lea': 1, 'call': 1, 'movzx': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42dcdf`

---

## Cluster #613: 1 functions (0.04%, cumul 66.70%)

- **Size bucket**: ?
- **Prologue**: `ret -> call -> call -> sub`
- **Top mnemonics**: `call, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42dd0d` (35 B)

- End VA: `0x42dd30`
- Instructions: 9
- Top mnemonics: `{'call': 3, 'ret': 1, 'sub': 1, 'xorps': 1, 'movups': 1, 'mov': 1, 'int3': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42dd0d`

---

## Cluster #614: 1 functions (0.04%, cumul 66.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x42dd30` (400 B)

- End VA: `0x42dec0`
- Instructions: 83
- Top mnemonics: `{'mov': 56, 'push': 8, 'lea': 7, 'movups': 3, 'movabs': 2, 'call': 2, 'sub': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42dd30`

---

## Cluster #615: 1 functions (0.04%, cumul 66.78%)

- **Size bucket**: ?
- **Prologue**: `int3 -> push -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42e35f` (145 B)

- End VA: `0x42e3f0`
- Instructions: 46
- Top mnemonics: `{'mov': 9, 'push': 8, 'add': 7, 'int3': 5, 'call': 3, 'pop': 3, 'sub': 2, 'movabs': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e35f`

---

## Cluster #616: 1 functions (0.04%, cumul 66.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `test`

### Representative function: `0x42e3f0` (98 B)

- End VA: `0x42e452`
- Instructions: 32
- Top mnemonics: `{'mov': 7, 'push': 6, 'test': 3, 'sete': 2, 'cmp': 2, 'add': 2, 'and': 1, 'js': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42e3f0`

---

## Cluster #617: 1 functions (0.04%, cumul 66.85%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> and -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42e452` (93 B)

- End VA: `0x42e4af`
- Instructions: 33
- Top mnemonics: `{'mov': 15, 'add': 4, 'push': 4, 'test': 3, 'call': 2, 'jne': 2, 'and': 1, 'jmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e452`

---

## Cluster #618: 1 functions (0.04%, cumul 66.89%)

- **Size bucket**: ?
- **Prologue**: `xlatb -> mov -> mov -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42e4af` (97 B)

- End VA: `0x42e510`
- Instructions: 37
- Top mnemonics: `{'mov': 14, 'int3': 5, 'pop': 4, 'call': 3, 'sub': 2, 'xlatb': 1, 'sar': 1, 'test': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e4af`

---

## Cluster #619: 1 functions (0.04%, cumul 66.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `push`

### Representative function: `0x42e510` (97 B)

- End VA: `0x42e571`
- Instructions: 51
- Top mnemonics: `{'mov': 13, 'int3': 13, 'push': 8, 'call': 5, 'pop': 4, 'test': 3, 'je': 3, 'add': 1}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e510`

---

## Cluster #620: 1 functions (0.04%, cumul 66.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x42e571` (274 B)

- End VA: `0x42e683`
- Instructions: 111
- Top mnemonics: `{'mov': 35, 'int3': 15, 'push': 13, 'test': 8, 'call': 7, 'je': 5, 'add': 4, 'pop': 4}`
- Direct calls: 3
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e571`

---

## Cluster #621: 1 functions (0.04%, cumul 67.00%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> mov -> call`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `sub`

### Representative function: `0x42e683` (556 B)

- End VA: `0x42e8af`
- Instructions: 207
- Top mnemonics: `{'mov': 84, 'int3': 16, 'cmp': 12, 'pop': 12, 'add': 11, 'test': 8, 'je': 7, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e683`

---

## Cluster #622: 1 functions (0.04%, cumul 67.03%)

- **Size bucket**: ?
- **Prologue**: `sar -> mov -> mov -> mov`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42e8af` (289 B)

- End VA: `0x42e9d0`
- Instructions: 99
- Top mnemonics: `{'mov': 46, 'test': 7, 'int3': 6, 'jne': 5, 'je': 5, 'cmp': 5, 'jmp': 4, 'push': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e8af`

---

## Cluster #623: 1 functions (0.04%, cumul 67.07%)

- **Size bucket**: ?
- **Prologue**: `in -> mov -> sar -> sar`
- **Top mnemonics**: `sar, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sete`

### Representative function: `0x42e9d0` (67 B)

- End VA: `0x42ea13`
- Instructions: 24
- Top mnemonics: `{'mov': 8, 'sar': 3, 'xor': 2, 'cmp': 2, 'in': 1, 'jmp': 1, 'add': 1, 'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42e9d0`

---

## Cluster #624: 1 functions (0.04%, cumul 67.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> sete -> mov`
- **Top mnemonics**: `sete, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42ea13` (114 B)

- End VA: `0x42ea85`
- Instructions: 41
- Top mnemonics: `{'mov': 19, 'test': 4, 'sete': 4, 'jne': 3, 'or': 3, 'add': 2, 'je': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42ea13`

---

## Cluster #625: 1 functions (0.04%, cumul 67.14%)

- **Size bucket**: ?
- **Prologue**: `cli`
- **Top mnemonics**: `cli`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cli`

### Representative function: `0x42eae0` (352 B)

- End VA: `0x42ec40`
- Instructions: 1
- Top mnemonics: `{'cli': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x42eae0`

---

## Cluster #626: 1 functions (0.04%, cumul 67.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x42ed00` (1024 B)

- End VA: `0x42f100`
- Instructions: 233
- Top mnemonics: `{'mov': 128, 'cmp': 15, 'call': 14, 'je': 10, 'jmp': 9, 'test': 7, 'movzx': 6, 'push': 5}`
- Direct calls: 2
- Indirect calls: 12
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42ed00`

---

## Cluster #627: 1 functions (0.04%, cumul 67.22%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> mov -> mov`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `push`

### Representative function: `0x42f2ee` (324 B)

- End VA: `0x42f432`
- Instructions: 90
- Top mnemonics: `{'mov': 38, 'call': 6, 'test': 5, 'push': 5, 'cmp': 4, 'jmp': 4, 'pop': 4, 'cmove': 4}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42f2ee`

---

## Cluster #628: 1 functions (0.04%, cumul 67.25%)

- **Size bucket**: ?
- **Prologue**: `in -> or -> rol -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x42f432` (110 B)

- End VA: `0x42f4a0`
- Instructions: 40
- Top mnemonics: `{'mov': 14, 'call': 5, 'push': 4, 'add': 4, 'pop': 2, 'ret': 2, 'int3': 2, 'in': 1}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42f432`

---

## Cluster #629: 1 functions (0.04%, cumul 67.29%)

- **Size bucket**: ?
- **Prologue**: `nop -> mov -> dec -> je`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x42f6c5` (455 B)

- End VA: `0x42f88c`
- Instructions: 133
- Top mnemonics: `{'mov': 51, 'cmp': 15, 'je': 12, 'nop': 9, 'jmp': 9, 'push': 7, 'lea': 5, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42f6c5`

---

## Cluster #630: 1 functions (0.04%, cumul 67.33%)

- **Size bucket**: ?
- **Prologue**: `add -> je -> mov -> cmp`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42f88c` (180 B)

- End VA: `0x42f940`
- Instructions: 63
- Top mnemonics: `{'int3': 12, 'mov': 10, 'add': 8, 'pop': 5, 'sub': 4, 'cmp': 3, 'lea': 3, 'ret': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x42f88c`

---

## Cluster #631: 1 functions (0.04%, cumul 67.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x42ffd0` (256 B)

- End VA: `0x4300d0`
- Instructions: 95
- Top mnemonics: `{'mov': 33, 'cmp': 15, 'je': 11, 'push': 8, 'jmp': 6, 'int3': 5, 'nop': 4, 'jne': 4}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x42ffd0`

---

## Cluster #632: 1 functions (0.04%, cumul 67.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4300d0` (1280 B)

- End VA: `0x4305d0`
- Instructions: 386
- Top mnemonics: `{'mov': 118, 'cmp': 50, 'add': 21, 'jmp': 21, 'movzx': 18, 'nop': 14, 'movdqu': 12, 'jne': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4300d0`

---

## Cluster #633: 1 functions (0.04%, cumul 67.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4306a0` (1312 B)

- End VA: `0x430bc0`
- Instructions: 492
- Top mnemonics: `{'mov': 220, 'int3': 90, 'cmp': 57, 'jmp': 42, 'je': 35, 'jne': 23, 'nop': 6, 'movzx': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4306a0`

---

## Cluster #634: 1 functions (0.04%, cumul 67.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x431180` (384 B)

- End VA: `0x431300`
- Instructions: 116
- Top mnemonics: `{'mov': 28, 'push': 15, 'cmp': 10, 'add': 10, 'call': 9, 'movups': 7, 'sub': 5, 'jb': 5}`
- Direct calls: 5
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x431180`

---

## Cluster #635: 1 functions (0.04%, cumul 67.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> jmp -> mov -> mov`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x43150d` (178 B)

- End VA: `0x4315bf`
- Instructions: 46
- Top mnemonics: `{'mov': 11, 'movups': 6, 'push': 5, 'add': 5, 'cmp': 4, 'call': 3, 'jmp': 2, 'lea': 2}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43150d`

---

## Cluster #636: 1 functions (0.04%, cumul 67.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> jmp -> call -> cmp`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x4315bf` (380 B)

- End VA: `0x43173b`
- Instructions: 112
- Top mnemonics: `{'push': 22, 'mov': 19, 'add': 13, 'call': 12, 'cmp': 11, 'lea': 6, 'jb': 6, 'jmp': 5}`
- Direct calls: 4
- Indirect calls: 8
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4315bf`

---

## Cluster #637: 1 functions (0.04%, cumul 67.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> jmp -> call -> lea`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43173b` (757 B)

- End VA: `0x431a30`
- Instructions: 252
- Top mnemonics: `{'push': 63, 'call': 36, 'mov': 35, 'lea': 18, 'add': 17, 'int3': 15, 'test': 13, 'je': 12}`
- Direct calls: 17
- Indirect calls: 19
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43173b`

---

## Cluster #638: 1 functions (0.04%, cumul 67.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x4329c0` (188 B)

- End VA: `0x432a7c`
- Instructions: 51
- Top mnemonics: `{'mov': 17, 'push': 9, 'call': 7, 'je': 4, 'cmp': 3, 'test': 2, 'sub': 2, 'movaps': 2}`
- Direct calls: 1
- Indirect calls: 6
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x4329c0`

---

## Cluster #639: 1 functions (0.04%, cumul 67.66%)

- **Size bucket**: ?
- **Prologue**: `lea -> nop -> push -> lea`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x432a7c` (132 B)

- End VA: `0x432b00`
- Instructions: 53
- Top mnemonics: `{'push': 12, 'int3': 10, 'call': 4, 'pop': 4, 'lea': 3, 'test': 3, 'mov': 3, 'sete': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x432a7c`

---

## Cluster #640: 1 functions (0.04%, cumul 67.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> mov -> cmp`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x432ce9` (55 B)

- End VA: `0x432d20`
- Instructions: 25
- Top mnemonics: `{'int3': 8, 'mov': 4, 'pop': 4, 'xor': 3, 'cmp': 1, 'jne': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x432ce9`

---

## Cluster #641: 1 functions (0.04%, cumul 67.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x432d20` (800 B)

- End VA: `0x433040`
- Instructions: 355
- Top mnemonics: `{'int3': 76, 'mov': 68, 'push': 38, 'je': 30, 'test': 25, 'pop': 22, 'ret': 19, 'xor': 16}`
- Direct calls: 4
- Indirect calls: 9
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x432d20`

---

## Cluster #642: 1 functions (0.04%, cumul 67.77%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> test`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x433040` (112 B)

- End VA: `0x4330b0`
- Instructions: 43
- Top mnemonics: `{'mov': 9, 'push': 6, 'je': 5, 'test': 4, 'call': 4, 'add': 4, 'xor': 2, 'pop': 2}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433040`

---

## Cluster #643: 1 functions (0.04%, cumul 67.80%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4330b0` (288 B)

- End VA: `0x4331d0`
- Instructions: 99
- Top mnemonics: `{'mov': 30, 'push': 12, 'int3': 11, 'je': 8, 'test': 7, 'call': 6, 'add': 6, 'xor': 5}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4330b0`

---

## Cluster #644: 1 functions (0.04%, cumul 67.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> mov -> cmovae`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4332d0` (32 B)

- End VA: `0x4332f0`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'int3': 3, 'cmp': 1, 'cmovae': 1, 'add': 1, 'test': 1, 'cmovne': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4332d0`

---

## Cluster #645: 1 functions (0.04%, cumul 67.88%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4332f0` (95 B)

- End VA: `0x43334f`
- Instructions: 31
- Top mnemonics: `{'mov': 8, 'cmp': 7, 'jne': 4, 'test': 3, 'je': 3, 'push': 2, 'sete': 2, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4332f0`

---

## Cluster #646: 1 functions (0.04%, cumul 67.91%)

- **Size bucket**: ?
- **Prologue**: `sbb`
- **Top mnemonics**: `sbb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `sbb`

### Representative function: `0x43334f` (33 B)

- End VA: `0x433370`
- Instructions: 1
- Top mnemonics: `{'sbb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x43334f`

---

## Cluster #647: 1 functions (0.04%, cumul 67.95%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x433410` (80 B)

- End VA: `0x433460`
- Instructions: 36
- Top mnemonics: `{'push': 10, 'pop': 9, 'mov': 4, 'test': 3, 'call': 2, 'add': 2, 'je': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433410`

---

## Cluster #648: 1 functions (0.04%, cumul 67.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `pop, push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433470` (224 B)

- End VA: `0x433550`
- Instructions: 83
- Top mnemonics: `{'push': 21, 'pop': 12, 'test': 9, 'mov': 8, 'call': 7, 'add': 7, 'je': 5, 'int3': 5}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433470`

---

## Cluster #649: 1 functions (0.04%, cumul 68.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> mov -> ret`
- **Top mnemonics**: `and`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x433550` (16 B)

- End VA: `0x433560`
- Instructions: 4
- Top mnemonics: `{'mov': 2, 'and': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x433550`

---

## Cluster #650: 1 functions (0.04%, cumul 68.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> lea -> mov`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433560` (32 B)

- End VA: `0x433580`
- Instructions: 18
- Top mnemonics: `{'int3': 11, 'mov': 4, 'lea': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x433560`

---

## Cluster #651: 1 functions (0.04%, cumul 68.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> test -> je`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x433580` (246 B)

- End VA: `0x433676`
- Instructions: 70
- Top mnemonics: `{'mov': 12, 'cmp': 11, 'je': 10, 'lea': 6, 'push': 5, 'jmp': 5, 'add': 3, 'xor': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433580`

---

## Cluster #652: 1 functions (0.04%, cumul 68.13%)

- **Size bucket**: ?
- **Prologue**: `je -> cmp -> je -> cmp`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433676` (410 B)

- End VA: `0x433810`
- Instructions: 149
- Top mnemonics: `{'int3': 26, 'mov': 25, 'lea': 13, 'cmp': 12, 'jmp': 11, 'push': 11, 'je': 9, 'add': 7}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x433676`

---

## Cluster #653: 1 functions (0.04%, cumul 68.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433810` (96 B)

- End VA: `0x433870`
- Instructions: 46
- Top mnemonics: `{'int3': 11, 'push': 6, 'mov': 5, 'test': 5, 'je': 3, 'call': 3, 'add': 3, 'jne': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433810`

---

## Cluster #654: 1 functions (0.04%, cumul 68.21%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4339b0` (784 B)

- End VA: `0x433cc0`
- Instructions: 311
- Top mnemonics: `{'int3': 67, 'mov': 66, 'push': 39, 'test': 20, 'pop': 20, 'jne': 13, 'xor': 13, 'call': 13}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x4339b0`

---

## Cluster #655: 1 functions (0.04%, cumul 68.24%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, pinsrw`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ja`

### Representative function: `0x433cc0` (549 B)

- End VA: `0x433ee5`
- Instructions: 123
- Top mnemonics: `{'mov': 20, 'pinsrw': 12, 'cmp': 10, 'paddd': 9, 'add': 6, 'movzx': 6, 'movd': 5, 'push': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433cc0`

---

## Cluster #656: 1 functions (0.04%, cumul 68.28%)

- **Size bucket**: ?
- **Prologue**: `sub -> add -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x433ee5` (203 B)

- End VA: `0x433fb0`
- Instructions: 79
- Top mnemonics: `{'mov': 18, 'push': 10, 'int3': 9, 'add': 8, 'call': 4, 'xor': 4, 'pop': 4, 'lea': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x433ee5`

---

## Cluster #657: 1 functions (0.04%, cumul 68.32%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x433fb0` (352 B)

- End VA: `0x434110`
- Instructions: 120
- Top mnemonics: `{'mov': 28, 'push': 20, 'je': 9, 'jmp': 9, 'test': 8, 'cmp': 7, 'lea': 6, 'call': 5}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x433fb0`

---

## Cluster #658: 1 functions (0.04%, cumul 68.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> test`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x434110` (144 B)

- End VA: `0x4341a0`
- Instructions: 69
- Top mnemonics: `{'int3': 14, 'mov': 13, 'pop': 10, 'push': 7, 'ret': 5, 'test': 4, 'je': 4, 'cmp': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x434110`

---

## Cluster #659: 1 functions (0.04%, cumul 68.39%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4341a0` (304 B)

- End VA: `0x4342d0`
- Instructions: 98
- Top mnemonics: `{'mov': 19, 'cmp': 9, 'push': 8, 'add': 8, 'movzx': 7, 'jne': 6, 'test': 5, 'lea': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4341a0`

---

## Cluster #660: 1 functions (0.04%, cumul 68.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> cmp -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4342d0` (32 B)

- End VA: `0x4342f0`
- Instructions: 9
- Top mnemonics: `{'mov': 3, 'cmp': 2, 'xor': 1, 'cmovne': 1, 'cmove': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4342d0`

---

## Cluster #661: 1 functions (0.04%, cumul 68.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> cmp -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4342f0` (24 B)

- End VA: `0x434308`
- Instructions: 6
- Top mnemonics: `{'mov': 2, 'cmp': 2, 'xor': 1, 'cmovne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4342f0`

---

## Cluster #662: 1 functions (0.04%, cumul 68.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434580` (96 B)

- End VA: `0x4345e0`
- Instructions: 53
- Top mnemonics: `{'int3': 15, 'mov': 10, 'pop': 9, 'test': 4, 'je': 4, 'push': 3, 'ret': 3, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x434580`

---

## Cluster #663: 1 functions (0.04%, cumul 68.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434650` (224 B)

- End VA: `0x434730`
- Instructions: 90
- Top mnemonics: `{'mov': 21, 'push': 11, 'test': 7, 'add': 7, 'int3': 7, 'je': 6, 'movzx': 5, 'pop': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x434650`

---

## Cluster #664: 1 functions (0.04%, cumul 68.57%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `push`

### Representative function: `0x434730` (501 B)

- End VA: `0x434925`
- Instructions: 204
- Top mnemonics: `{'int3': 60, 'mov': 34, 'push': 27, 'call': 17, 'pop': 14, 'ret': 8, 'test': 6, 'add': 6}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x434730`

---

## Cluster #665: 1 functions (0.04%, cumul 68.61%)

- **Size bucket**: ?
- **Prologue**: `call -> pop -> ret -> int3`
- **Top mnemonics**: `call, int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434925` (11 B)

- End VA: `0x434930`
- Instructions: 7
- Top mnemonics: `{'int3': 4, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x434925`

---

## Cluster #666: 1 functions (0.04%, cumul 68.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4349d0` (80 B)

- End VA: `0x434a20`
- Instructions: 38
- Top mnemonics: `{'mov': 11, 'pop': 6, 'int3': 5, 'push': 4, 'call': 3, 'ret': 3, 'add': 2, 'test': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4349d0`

---

## Cluster #667: 1 functions (0.04%, cumul 68.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x434a20` (4 B)

- End VA: `0x434a24`
- Instructions: 2
- Top mnemonics: `{'push': 1, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x434a20`

---

## Cluster #668: 1 functions (0.04%, cumul 68.72%)

- **Size bucket**: ?
- **Prologue**: `or -> ret -> mov -> test`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434a24` (28 B)

- End VA: `0x434a40`
- Instructions: 13
- Top mnemonics: `{'mov': 3, 'ret': 2, 'test': 2, 'int3': 2, 'or': 1, 'je': 1, 'jne': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x434a24`

---

## Cluster #669: 1 functions (0.04%, cumul 68.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434a60` (64 B)

- End VA: `0x434aa0`
- Instructions: 32
- Top mnemonics: `{'int3': 8, 'push': 4, 'mov': 4, 'jne': 2, 'call': 2, 'add': 2, 'test': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x434a60`

---

## Cluster #670: 1 functions (0.04%, cumul 68.79%)

- **Size bucket**: ?
- **Prologue**: `in -> push -> push -> call`
- **Top mnemonics**: `in, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434aa2` (30 B)

- End VA: `0x434ac0`
- Instructions: 21
- Top mnemonics: `{'int3': 14, 'push': 2, 'in': 1, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x434aa2`

---

## Cluster #671: 1 functions (0.04%, cumul 68.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x434b00` (192 B)

- End VA: `0x434bc0`
- Instructions: 57
- Top mnemonics: `{'push': 17, 'mov': 10, 'call': 9, 'pop': 7, 'lea': 2, 'movups': 2, 'add': 2, 'ret': 2}`
- Direct calls: 7
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x434b00`

---

## Cluster #672: 1 functions (0.04%, cumul 68.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `nop`

### Representative function: `0x434bc0` (160 B)

- End VA: `0x434c60`
- Instructions: 23
- Top mnemonics: `{'add': 10, 'movabs': 3, 'mov': 2, 'push': 1, 'rcr': 1, 'jge': 1, 'loopne': 1, 'jo': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x434bc0`

---

## Cluster #673: 1 functions (0.04%, cumul 68.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x434dd0` (17 B)

- End VA: `0x434de1`
- Instructions: 8
- Top mnemonics: `{'mov': 3, 'push': 1, 'test': 1, 'jne': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 51
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x434dd0`

---

## Cluster #674: 1 functions (0.04%, cumul 68.94%)

- **Size bucket**: ?
- **Prologue**: `lea -> push -> push -> push`
- **Top mnemonics**: `int3, lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434de1` (31 B)

- End VA: `0x434e00`
- Instructions: 21
- Top mnemonics: `{'int3': 13, 'push': 3, 'lea': 1, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x434de1`

---

## Cluster #675: 1 functions (0.04%, cumul 68.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `pop`

### Representative function: `0x434e00` (137 B)

- End VA: `0x434e89`
- Instructions: 51
- Top mnemonics: `{'mov': 15, 'pop': 7, 'push': 6, 'call': 6, 'add': 3, 'test': 3, 'je': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x434e00`

---

## Cluster #676: 1 functions (0.04%, cumul 69.01%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> ret -> int3`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x434e89` (7 B)

- End VA: `0x434e90`
- Instructions: 4
- Top mnemonics: `{'add': 2, 'ret': 1, 'int3': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x434e89`

---

## Cluster #677: 1 functions (0.04%, cumul 69.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x434e90` (789 B)

- End VA: `0x4351a5`
- Instructions: 322
- Top mnemonics: `{'mov': 135, 'pop': 92, 'ret': 23, 'cmp': 20, 'setne': 14, 'test': 9, 'js': 5, 'push': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x434e90`

---

## Cluster #678: 1 functions (0.04%, cumul 69.08%)

- **Size bucket**: ?
- **Prologue**: `je -> mov -> mov -> pop`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x4351a5` (1528 B)

- End VA: `0x43579d`
- Instructions: 594
- Top mnemonics: `{'mov': 232, 'pop': 160, 'ret': 40, 'cmp': 30, 'test': 19, 'js': 12, 'je': 11, 'jg': 9}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4351a5`

---

## Cluster #679: 1 functions (0.04%, cumul 69.12%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> test -> jne`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x43579d` (581 B)

- End VA: `0x4359e2`
- Instructions: 230
- Top mnemonics: `{'mov': 97, 'pop': 68, 'ret': 17, 'cmp': 15, 'setne': 6, 'test': 5, 'js': 4, 'add': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43579d`

---

## Cluster #680: 1 functions (0.04%, cumul 69.16%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> ret -> pop`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x4359e2` (478 B)

- End VA: `0x435bc0`
- Instructions: 194
- Top mnemonics: `{'mov': 81, 'pop': 53, 'ret': 14, 'test': 9, 'cmp': 7, 'setne': 6, 'je': 4, 'call': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4359e2`

---

## Cluster #681: 1 functions (0.04%, cumul 69.19%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> add`
- **Top mnemonics**: `add`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x435bc0` (2399 B)

- End VA: `0x43651f`
- Instructions: 3
- Top mnemonics: `{'add': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x435bc0`

---

## Cluster #682: 1 functions (0.04%, cumul 69.23%)

- **Size bucket**: ?
- **Prologue**: `xor -> or -> add -> shr`
- **Top mnemonics**: `add, or, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `shr`

### Representative function: `0x43651f` (1366 B)

- End VA: `0x436a75`
- Instructions: 4
- Top mnemonics: `{'xor': 1, 'or': 1, 'add': 1, 'shr': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x43651f`

---

## Cluster #683: 1 functions (0.04%, cumul 69.27%)

- **Size bucket**: ?
- **Prologue**: `or -> add`
- **Top mnemonics**: `add, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x436a75` (720 B)

- End VA: `0x436d45`
- Instructions: 2
- Top mnemonics: `{'or': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x436a75`

---

## Cluster #684: 1 functions (0.04%, cumul 69.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x437870` (37 B)

- End VA: `0x437895`
- Instructions: 12
- Top mnemonics: `{'mov': 4, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'ja': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 27

### All 1 VAs in cluster:

`0x437870`

---

## Cluster #685: 1 functions (0.04%, cumul 69.34%)

- **Size bucket**: ?
- **Prologue**: `cmp -> add -> mov -> pop`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x437895` (1003 B)

- End VA: `0x437c80`
- Instructions: 405
- Top mnemonics: `{'mov': 85, 'pop': 85, 'ret': 85, 'add': 79, 'jp': 26, 'jns': 18, 'js': 13, 'int3': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x437895`

---

## Cluster #686: 1 functions (0.04%, cumul 69.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x437c80` (50 B)

- End VA: `0x437cb2`
- Instructions: 21
- Top mnemonics: `{'mov': 8, 'push': 4, 'call': 2, 'pop': 2, 'sub': 1, 'test': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x437c80`

---

## Cluster #687: 1 functions (0.04%, cumul 69.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x437e00` (308 B)

- End VA: `0x437f34`
- Instructions: 86
- Top mnemonics: `{'mov': 23, 'push': 17, 'jmp': 14, 'call': 6, 'lea': 5, 'pop': 4, 'test': 2, 'xor': 2}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 10

### All 1 VAs in cluster:

`0x437e00`

---

## Cluster #688: 1 functions (0.04%, cumul 69.45%)

- **Size bucket**: ?
- **Prologue**: `call -> mov`
- **Top mnemonics**: `call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4380c1` (279 B)

- End VA: `0x4381d8`
- Instructions: 2
- Top mnemonics: `{'call': 1, 'mov': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4380c1`

---

## Cluster #689: 1 functions (0.04%, cumul 69.49%)

- **Size bucket**: ?
- **Prologue**: `adc -> add -> sahf -> cld`
- **Top mnemonics**: `adc, add, sahf`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cld`

### Representative function: `0x4381d8` (121 B)

- End VA: `0x438251`
- Instructions: 4
- Top mnemonics: `{'adc': 1, 'add': 1, 'sahf': 1, 'cld': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4381d8`

---

## Cluster #690: 1 functions (0.04%, cumul 69.52%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> push -> call`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `add`

### Representative function: `0x438251` (152 B)

- End VA: `0x4382e9`
- Instructions: 37
- Top mnemonics: `{'add': 15, 'pop': 4, 'mov': 3, 'jg': 3, 'call': 2, 'cmp': 1, 'je': 1, 'push': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x438251`

---

## Cluster #691: 1 functions (0.04%, cumul 69.56%)

- **Size bucket**: ?
- **Prologue**: `add -> pop -> jg -> add`
- **Top mnemonics**: `add, jg, jle`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x4382e9` (264 B)

- End VA: `0x4383f1`
- Instructions: 71
- Top mnemonics: `{'add': 47, 'jg': 10, 'jle': 4, 'cmc': 4, 'pop': 1, 'idiv': 1, 'out': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4382e9`

---

## Cluster #692: 1 functions (0.04%, cumul 69.60%)

- **Size bucket**: ?
- **Prologue**: `add -> int -> add -> add`
- **Top mnemonics**: `add, int, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `or`

### Representative function: `0x4383f1` (111 B)

- End VA: `0x438460`
- Instructions: 40
- Top mnemonics: `{'or': 31, 'add': 6, 'int': 1, 'xlatb': 1, 'cmc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4383f1`

---

## Cluster #693: 1 functions (0.04%, cumul 69.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x438460` (124 B)

- End VA: `0x4384dc`
- Instructions: 28
- Top mnemonics: `{'mov': 10, 'jmp': 6, 'push': 3, 'je': 2, 'cmp': 2, 'test': 1, 'jg': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x438460`

---

## Cluster #694: 1 functions (0.04%, cumul 69.67%)

- **Size bucket**: ?
- **Prologue**: `add -> xchg -> add -> add`
- **Top mnemonics**: `add, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4384dc` (133 B)

- End VA: `0x438561`
- Instructions: 28
- Top mnemonics: `{'jmp': 12, 'mov': 12, 'add': 3, 'xchg': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4384dc`

---

## Cluster #695: 1 functions (0.04%, cumul 69.71%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> jmp -> mov`
- **Top mnemonics**: `add, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x438561` (178 B)

- End VA: `0x438613`
- Instructions: 39
- Top mnemonics: `{'jmp': 19, 'mov': 18, 'add': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x438561`

---

## Cluster #696: 1 functions (0.04%, cumul 69.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> jmp -> mov -> jmp`
- **Top mnemonics**: `jmp, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `je`

### Representative function: `0x438613` (76 B)

- End VA: `0x43865f`
- Instructions: 22
- Top mnemonics: `{'mov': 9, 'jmp': 9, 'sub': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x438613`

---

## Cluster #697: 1 functions (0.04%, cumul 69.78%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> add -> or`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x43865f` (60 B)

- End VA: `0x43869b`
- Instructions: 26
- Top mnemonics: `{'pop': 7, 'mov': 4, 'add': 4, 'call': 2, 'or': 2, 'ret': 2, 'push': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43865f`

---

## Cluster #698: 1 functions (0.04%, cumul 69.82%)

- **Size bucket**: ?
- **Prologue**: `add -> test`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x43869b` (84 B)

- End VA: `0x4386ef`
- Instructions: 2
- Top mnemonics: `{'add': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x43869b`

---

## Cluster #699: 1 functions (0.04%, cumul 69.85%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> test -> mov`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `test`

### Representative function: `0x4386ef` (60 B)

- End VA: `0x43872b`
- Instructions: 9
- Top mnemonics: `{'add': 4, 'test': 3, 'mov': 1, 'rol': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4386ef`

---

## Cluster #700: 1 functions (0.04%, cumul 69.89%)

- **Size bucket**: ?
- **Prologue**: `add -> xchg -> sbb -> add`
- **Top mnemonics**: `add, sbb, xchg`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x43872b` (149 B)

- End VA: `0x4387c0`
- Instructions: 14
- Top mnemonics: `{'add': 6, 'xchg': 5, 'sbb': 1, 'cmp': 1, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43872b`

---

## Cluster #701: 1 functions (0.04%, cumul 69.93%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> movabs`
- **Top mnemonics**: `add, or, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x438830` (64 B)

- End VA: `0x438870`
- Instructions: 15
- Top mnemonics: `{'push': 2, 'add': 2, 'or': 2, 'ret': 2, 'call': 1, 'movabs': 1, 'cwde': 1, 'mov': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x438830`

---

## Cluster #702: 1 functions (0.04%, cumul 69.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4389d0` (432 B)

- End VA: `0x438b80`
- Instructions: 159
- Top mnemonics: `{'mov': 34, 'push': 23, 'je': 14, 'cmp': 14, 'pop': 14, 'call': 10, 'test': 9, 'add': 9}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4389d0`

---

## Cluster #703: 1 functions (0.04%, cumul 70.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `je, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x438e70` (352 B)

- End VA: `0x438fd0`
- Instructions: 140
- Top mnemonics: `{'mov': 40, 'pop': 28, 'je': 14, 'ret': 14, 'sub': 11, 'cmp': 8, 'int3': 8, 'jne': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x438e70`

---

## Cluster #704: 1 functions (0.04%, cumul 70.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movups`

### Representative function: `0x438fd0` (194 B)

- End VA: `0x439092`
- Instructions: 64
- Top mnemonics: `{'mov': 20, 'push': 14, 'add': 6, 'call': 4, 'movups': 4, 'sub': 2, 'lea': 2, 'movd': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 1 VAs in cluster:

`0x438fd0`

---

## Cluster #705: 1 functions (0.04%, cumul 70.07%)

- **Size bucket**: ?
- **Prologue**: `or -> add -> je -> movups`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439092` (174 B)

- End VA: `0x439140`
- Instructions: 68
- Top mnemonics: `{'int3': 15, 'mov': 8, 'push': 8, 'movups': 7, 'add': 5, 'call': 4, 'pop': 4, 'sub': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439092`

---

## Cluster #706: 1 functions (0.04%, cumul 70.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `call`

### Representative function: `0x439360` (27 B)

- End VA: `0x43937b`
- Instructions: 9
- Top mnemonics: `{'push': 4, 'mov': 3, 'call': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x439360`

---

## Cluster #707: 1 functions (0.04%, cumul 70.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> add -> test -> jne`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `push`

### Representative function: `0x43937b` (278 B)

- End VA: `0x439491`
- Instructions: 85
- Top mnemonics: `{'push': 25, 'call': 14, 'mov': 9, 'lea': 9, 'add': 7, 'test': 7, 'pop': 5, 'jne': 4}`
- Direct calls: 12
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43937b`

---

## Cluster #708: 1 functions (0.04%, cumul 70.18%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> lea -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x439491` (47 B)

- End VA: `0x4394c0`
- Instructions: 19
- Top mnemonics: `{'push': 4, 'call': 4, 'pop': 3, 'add': 2, 'mov': 2, 'lea': 1, 'xor': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439491`

---

## Cluster #709: 1 functions (0.04%, cumul 70.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x439500` (32 B)

- End VA: `0x439520`
- Instructions: 12
- Top mnemonics: `{'mov': 6, 'push': 2, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439500`

---

## Cluster #710: 1 functions (0.04%, cumul 70.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x439520` (112 B)

- End VA: `0x439590`
- Instructions: 56
- Top mnemonics: `{'push': 14, 'int3': 10, 'mov': 9, 'test': 4, 'je': 4, 'call': 4, 'pop': 4, 'add': 3}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x439520`

---

## Cluster #711: 1 functions (0.04%, cumul 70.29%)

- **Size bucket**: ?
- **Prologue**: `inc -> in`
- **Top mnemonics**: `in, inc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `in`

### Representative function: `0x4395ba` (637 B)

- End VA: `0x439837`
- Instructions: 2
- Top mnemonics: `{'inc': 1, 'in': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4395ba`

---

## Cluster #712: 1 functions (0.04%, cumul 70.33%)

- **Size bucket**: ?
- **Prologue**: `in -> add -> push -> lea`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439837` (57 B)

- End VA: `0x439870`
- Instructions: 30
- Top mnemonics: `{'int3': 8, 'mov': 5, 'pop': 4, 'add': 3, 'push': 3, 'call': 2, 'xor': 2, 'in': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439837`

---

## Cluster #713: 1 functions (0.04%, cumul 70.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x439870` (169 B)

- End VA: `0x439919`
- Instructions: 57
- Top mnemonics: `{'mov': 16, 'push': 8, 'movups': 7, 'test': 4, 'pop': 4, 'add': 3, 'jne': 3, 'xor': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x439870`

---

## Cluster #714: 1 functions (0.04%, cumul 70.40%)

- **Size bucket**: ?
- **Prologue**: `movups -> push -> push -> sub`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439919` (39 B)

- End VA: `0x439940`
- Instructions: 19
- Top mnemonics: `{'pop': 4, 'mov': 3, 'int3': 3, 'movups': 2, 'push': 2, 'sub': 1, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439919`

---

## Cluster #715: 1 functions (0.04%, cumul 70.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `movups, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439940` (224 B)

- End VA: `0x439a20`
- Instructions: 89
- Top mnemonics: `{'mov': 17, 'movups': 9, 'pop': 9, 'cmp': 6, 'int3': 6, 'push': 5, 'sub': 4, 'xor': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x439940`

---

## Cluster #716: 1 functions (0.04%, cumul 70.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439bf0` (32 B)

- End VA: `0x439c10`
- Instructions: 14
- Top mnemonics: `{'push': 5, 'call': 2, 'int3': 2, 'mov': 1, 'lea': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x439bf0`

---

## Cluster #717: 1 functions (0.04%, cumul 70.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x439c30` (10 B)

- End VA: `0x439c3a`
- Instructions: 3
- Top mnemonics: `{'push': 2, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x439c30`

---

## Cluster #718: 1 functions (0.04%, cumul 70.55%)

- **Size bucket**: ?
- **Prologue**: `wait -> add -> wait -> add`
- **Top mnemonics**: `add, int3, wait`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439c3a` (38 B)

- End VA: `0x439c60`
- Instructions: 24
- Top mnemonics: `{'int3': 14, 'add': 3, 'wait': 2, 'jne': 1, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439c3a`

---

## Cluster #719: 1 functions (0.04%, cumul 70.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439c60` (32 B)

- End VA: `0x439c80`
- Instructions: 16
- Top mnemonics: `{'push': 5, 'mov': 3, 'add': 2, 'int3': 2, 'call': 1, 'xor': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439c60`

---

## Cluster #720: 1 functions (0.04%, cumul 70.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `cmp`

### Representative function: `0x439c80` (423 B)

- End VA: `0x439e27`
- Instructions: 119
- Top mnemonics: `{'mov': 33, 'push': 22, 'call': 17, 'add': 12, 'cmp': 9, 'je': 8, 'test': 4, 'pop': 4}`
- Direct calls: 9
- Indirect calls: 8
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x439c80`

---

## Cluster #721: 1 functions (0.04%, cumul 70.66%)

- **Size bucket**: ?
- **Prologue**: `clc`
- **Top mnemonics**: `clc`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `clc`

### Representative function: `0x439e27` (219 B)

- End VA: `0x439f02`
- Instructions: 1
- Top mnemonics: `{'clc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x439e27`

---

## Cluster #722: 1 functions (0.04%, cumul 70.70%)

- **Size bucket**: ?
- **Prologue**: `div -> add -> add -> cmp`
- **Top mnemonics**: `add, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x439fb6` (90 B)

- End VA: `0x43a010`
- Instructions: 42
- Top mnemonics: `{'int3': 10, 'push': 6, 'add': 5, 'call': 4, 'mov': 4, 'pop': 4, 'test': 2, 'div': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x439fb6`

---

## Cluster #723: 1 functions (0.04%, cumul 70.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `add, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43a180` (224 B)

- End VA: `0x43a260`
- Instructions: 84
- Top mnemonics: `{'push': 16, 'pop': 16, 'add': 11, 'mov': 8, 'ret': 8, 'call': 7, 'cmp': 3, 'movabs': 3}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43a180`

---

## Cluster #724: 1 functions (0.04%, cumul 70.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43a260` (1248 B)

- End VA: `0x43a740`
- Instructions: 371
- Top mnemonics: `{'mov': 129, 'je': 28, 'test': 25, 'push': 22, 'pop': 20, 'cmp': 19, 'call': 16, 'add': 16}`
- Direct calls: 11
- Indirect calls: 5
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43a260`

---

## Cluster #725: 1 functions (0.04%, cumul 70.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43a780` (80 B)

- End VA: `0x43a7d0`
- Instructions: 42
- Top mnemonics: `{'mov': 9, 'push': 7, 'pop': 7, 'int3': 5, 'call': 3, 'test': 2, 'je': 2, 'add': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43a780`

---

## Cluster #726: 1 functions (0.04%, cumul 70.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x43a7d0` (80 B)

- End VA: `0x43a820`
- Instructions: 38
- Top mnemonics: `{'mov': 9, 'pop': 8, 'push': 7, 'call': 3, 'test': 2, 'add': 2, 'jne': 2, 'ret': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43a7d0`

---

## Cluster #727: 1 functions (0.04%, cumul 70.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> ret -> int3 -> int3`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43b8d0` (16 B)

- End VA: `0x43b8e0`
- Instructions: 12
- Top mnemonics: `{'int3': 10, 'mov': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43b8d0`

---

## Cluster #728: 1 functions (0.04%, cumul 70.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> lea -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43b8e0` (48 B)

- End VA: `0x43b910`
- Instructions: 26
- Top mnemonics: `{'int3': 11, 'push': 8, 'call': 2, 'mov': 1, 'lea': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 1 VAs in cluster:

`0x43b8e0`

---

## Cluster #729: 1 functions (0.04%, cumul 70.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> call`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `push`

### Representative function: `0x43b910` (2514 B)

- End VA: `0x43c2e2`
- Instructions: 739
- Top mnemonics: `{'mov': 161, 'push': 103, 'test': 66, 'call': 65, 'add': 56, 'cmp': 56, 'jne': 56, 'je': 50}`
- Direct calls: 43
- Indirect calls: 22
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x43b910`

---

## Cluster #730: 1 functions (0.04%, cumul 70.99%)

- **Size bucket**: ?
- **Prologue**: `add -> je -> mov -> jmp`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `call`

### Representative function: `0x43c2e2` (874 B)

- End VA: `0x43c64c`
- Instructions: 259
- Top mnemonics: `{'mov': 61, 'push': 35, 'test': 29, 'je': 25, 'jne': 21, 'call': 19, 'cmp': 18, 'add': 17}`
- Direct calls: 12
- Indirect calls: 7
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43c2e2`

---

## Cluster #731: 1 functions (0.04%, cumul 71.03%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> add -> mov`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x43c64c` (308 B)

- End VA: `0x43c780`
- Instructions: 85
- Top mnemonics: `{'mov': 25, 'call': 19, 'add': 9, 'push': 8, 'movups': 8, 'pop': 4, 'nop': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 17
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43c64c`

---

## Cluster #732: 1 functions (0.04%, cumul 71.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43c780` (384 B)

- End VA: `0x43c900`
- Instructions: 145
- Top mnemonics: `{'mov': 31, 'push': 21, 'je': 17, 'test': 15, 'call': 13, 'add': 11, 'pop': 8, 'cmp': 6}`
- Direct calls: 9
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43c780`

---

## Cluster #733: 1 functions (0.04%, cumul 71.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43c970` (128 B)

- End VA: `0x43c9f0`
- Instructions: 58
- Top mnemonics: `{'mov': 22, 'push': 5, 'pop': 4, 'int3': 4, 'test': 3, 'jne': 3, 'cmp': 3, 'je': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x43c970`

---

## Cluster #734: 1 functions (0.04%, cumul 71.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43c9f0` (208 B)

- End VA: `0x43cac0`
- Instructions: 69
- Top mnemonics: `{'push': 20, 'mov': 8, 'je': 8, 'call': 8, 'add': 6, 'int3': 6, 'test': 5, 'cmp': 3}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43c9f0`

---

## Cluster #735: 1 functions (0.04%, cumul 71.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43d090` (96 B)

- End VA: `0x43d0f0`
- Instructions: 48
- Top mnemonics: `{'push': 10, 'mov': 9, 'test': 6, 'je': 4, 'pop': 4, 'sub': 3, 'add': 3, 'xor': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43d090`

---

## Cluster #736: 1 functions (0.04%, cumul 71.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43d260` (144 B)

- End VA: `0x43d2f0`
- Instructions: 62
- Top mnemonics: `{'mov': 23, 'push': 6, 'pop': 4, 'add': 3, 'test': 3, 'jne': 3, 'sub': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x43d260`

---

## Cluster #737: 1 functions (0.04%, cumul 71.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43d2f0` (320 B)

- End VA: `0x43d430`
- Instructions: 151
- Top mnemonics: `{'mov': 26, 'int3': 23, 'test': 14, 'pop': 11, 'push': 10, 'jne': 10, 'xor': 9, 'lea': 8}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43d2f0`

---

## Cluster #738: 1 functions (0.04%, cumul 71.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43d900` (208 B)

- End VA: `0x43d9d0`
- Instructions: 95
- Top mnemonics: `{'mov': 19, 'pop': 14, 'int3': 13, 'push': 11, 'je': 6, 'call': 6, 'xor': 5, 'test': 5}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43d900`

---

## Cluster #739: 1 functions (0.04%, cumul 71.32%)

- **Size bucket**: ?
- **Prologue**: `xor -> ret -> int3 -> int3`
- **Top mnemonics**: `int3, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43d9d0` (16 B)

- End VA: `0x43d9e0`
- Instructions: 15
- Top mnemonics: `{'int3': 13, 'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x43d9d0`

---

## Cluster #740: 1 functions (0.04%, cumul 71.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> add -> pop`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x43da20` (16 B)

- End VA: `0x43da30`
- Instructions: 5
- Top mnemonics: `{'push': 1, 'mov': 1, 'add': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x43da20`

---

## Cluster #741: 1 functions (0.04%, cumul 71.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43da30` (592 B)

- End VA: `0x43dc80`
- Instructions: 250
- Top mnemonics: `{'mov': 56, 'push': 32, 'int3': 32, 'pop': 26, 'call': 14, 'test': 10, 'add': 10, 'cmp': 8}`
- Direct calls: 12
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43da30`

---

## Cluster #742: 1 functions (0.04%, cumul 71.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43e0c0` (288 B)

- End VA: `0x43e1e0`
- Instructions: 109
- Top mnemonics: `{'push': 27, 'mov': 19, 'call': 15, 'int3': 12, 'pop': 6, 'lea': 5, 'add': 4, 'test': 4}`
- Direct calls: 6
- Indirect calls: 9
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43e0c0`

---

## Cluster #743: 1 functions (0.04%, cumul 71.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43e230` (1280 B)

- End VA: `0x43e730`
- Instructions: 518
- Top mnemonics: `{'mov': 123, 'push': 53, 'pop': 49, 'int3': 45, 'add': 31, 'cmp': 25, 'je': 20, 'test': 19}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43e230`

---

## Cluster #744: 1 functions (0.04%, cumul 71.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x43ea60` (320 B)

- End VA: `0x43eba0`
- Instructions: 116
- Top mnemonics: `{'mov': 34, 'push': 14, 'pop': 12, 'call': 12, 'test': 8, 'add': 7, 'jne': 6, 'xor': 4}`
- Direct calls: 8
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43ea60`

---

## Cluster #745: 1 functions (0.04%, cumul 71.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43eda0` (192 B)

- End VA: `0x43ee60`
- Instructions: 71
- Top mnemonics: `{'mov': 20, 'test': 9, 'je': 9, 'push': 6, 'cmp': 6, 'pop': 6, 'jne': 5, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43eda0`

---

## Cluster #746: 1 functions (0.04%, cumul 71.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `hlt`

### Representative function: `0x43f330` (400 B)

- End VA: `0x43f4c0`
- Instructions: 141
- Top mnemonics: `{'push': 35, 'mov': 28, 'add': 18, 'call': 8, 'pop': 8, 'test': 7, 'jmp': 6, 'jne': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x43f330`

---

## Cluster #747: 1 functions (0.04%, cumul 71.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43f530` (128 B)

- End VA: `0x43f5b0`
- Instructions: 60
- Top mnemonics: `{'mov': 14, 'int3': 11, 'test': 5, 'je': 5, 'push': 4, 'cmp': 4, 'jne': 4, 'xor': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43f530`

---

## Cluster #748: 1 functions (0.04%, cumul 71.65%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x43f800` (256 B)

- End VA: `0x43f900`
- Instructions: 111
- Top mnemonics: `{'push': 22, 'pop': 18, 'mov': 17, 'ret': 9, 'call': 8, 'add': 7, 'int3': 6, 'cmp': 4}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43f800`

---

## Cluster #749: 1 functions (0.04%, cumul 71.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43f980` (256 B)

- End VA: `0x43fa80`
- Instructions: 97
- Top mnemonics: `{'mov': 17, 'push': 14, 'cmp': 10, 'je': 8, 'pop': 8, 'test': 6, 'int3': 6, 'call': 4}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43f980`

---

## Cluster #750: 1 functions (0.04%, cumul 71.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x43fb80` (528 B)

- End VA: `0x43fd90`
- Instructions: 194
- Top mnemonics: `{'push': 49, 'mov': 27, 'add': 22, 'call': 15, 'test': 11, 'jmp': 10, 'lea': 8, 'pop': 8}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43fb80`

---

## Cluster #751: 1 functions (0.04%, cumul 71.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x43fd90` (288 B)

- End VA: `0x43feb0`
- Instructions: 139
- Top mnemonics: `{'int3': 23, 'mov': 22, 'pop': 22, 'push': 20, 'test': 7, 'add': 6, 'call': 6, 'jne': 6}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x43fd90`

---

## Cluster #752: 1 functions (0.04%, cumul 71.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x43feb0` (176 B)

- End VA: `0x43ff60`
- Instructions: 59
- Top mnemonics: `{'mov': 18, 'push': 9, 'int3': 8, 'call': 5, 'pop': 5, 'add': 4, 'test': 3, 'je': 3}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x43feb0`

---

## Cluster #753: 1 functions (0.04%, cumul 71.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440010` (144 B)

- End VA: `0x4400a0`
- Instructions: 72
- Top mnemonics: `{'mov': 15, 'int3': 9, 'test': 8, 'pop': 6, 'push': 5, 'jne': 3, 'xor': 3, 'lea': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x440010`

---

## Cluster #754: 1 functions (0.04%, cumul 71.87%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4400e0` (112 B)

- End VA: `0x440150`
- Instructions: 58
- Top mnemonics: `{'int3': 15, 'pop': 11, 'push': 10, 'mov': 9, 'call': 3, 'ret': 3, 'test': 2, 'add': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4400e0`

---

## Cluster #755: 1 functions (0.04%, cumul 71.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x440230` (25 B)

- End VA: `0x440249`
- Instructions: 11
- Top mnemonics: `{'push': 6, 'mov': 3, 'test': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x440230`

---

## Cluster #756: 1 functions (0.04%, cumul 71.94%)

- **Size bucket**: ?
- **Prologue**: `lodsb -> add -> mov -> add`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440249` (55 B)

- End VA: `0x440280`
- Instructions: 30
- Top mnemonics: `{'int3': 13, 'mov': 4, 'add': 3, 'pop': 3, 'push': 2, 'lodsb': 1, 'test': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x440249`

---

## Cluster #757: 1 functions (0.04%, cumul 71.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4404a0` (208 B)

- End VA: `0x440570`
- Instructions: 86
- Top mnemonics: `{'push': 17, 'mov': 16, 'call': 8, 'pop': 8, 'je': 7, 'add': 6, 'test': 5, 'int3': 5}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4404a0`

---

## Cluster #758: 1 functions (0.04%, cumul 72.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4409b0` (112 B)

- End VA: `0x440a20`
- Instructions: 59
- Top mnemonics: `{'int3': 15, 'push': 10, 'pop': 6, 'mov': 5, 'call': 4, 'add': 4, 'test': 3, 'je': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4409b0`

---

## Cluster #759: 1 functions (0.04%, cumul 72.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x440a20` (880 B)

- End VA: `0x440d90`
- Instructions: 360
- Top mnemonics: `{'int3': 90, 'mov': 59, 'push': 41, 'pop': 30, 'call': 29, 'ret': 19, 'add': 17, 'test': 15}`
- Direct calls: 17
- Indirect calls: 12
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x440a20`

---

## Cluster #760: 1 functions (0.04%, cumul 72.09%)

- **Size bucket**: ?
- **Prologue**: `movabs -> call -> int3 -> int3`
- **Top mnemonics**: `call, int3, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x440d90` (16 B)

- End VA: `0x440da0`
- Instructions: 4
- Top mnemonics: `{'int3': 2, 'movabs': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x440d90`

---

## Cluster #761: 1 functions (0.04%, cumul 72.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x440e90` (448 B)

- End VA: `0x441050`
- Instructions: 184
- Top mnemonics: `{'mov': 52, 'pop': 36, 'test': 16, 'call': 16, 'push': 12, 'ret': 9, 'je': 8, 'add': 8}`
- Direct calls: 0
- Indirect calls: 16
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x440e90`

---

## Cluster #762: 1 functions (0.04%, cumul 72.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, int3`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x441050` (320 B)

- End VA: `0x441190`
- Instructions: 102
- Top mnemonics: `{'mov': 37, 'call': 16, 'int3': 14, 'push': 12, 'add': 8, 'pop': 6, 'ret': 4, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 16
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x441050`

---

## Cluster #763: 1 functions (0.04%, cumul 72.20%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> movabs -> add`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x441190` (32 B)

- End VA: `0x4411b0`
- Instructions: 18
- Top mnemonics: `{'int3': 14, 'push': 1, 'call': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x441190`

---

## Cluster #764: 1 functions (0.04%, cumul 72.23%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> mov -> ret`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4411b0` (48 B)

- End VA: `0x4411e0`
- Instructions: 17
- Top mnemonics: `{'int3': 5, 'mov': 3, 'ret': 2, 'call': 2, 'cmp': 1, 'je': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4411b0`

---

## Cluster #765: 1 functions (0.04%, cumul 72.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `xor`

### Representative function: `0x4411e0` (128 B)

- End VA: `0x441260`
- Instructions: 32
- Top mnemonics: `{'push': 8, 'mov': 7, 'add': 3, 'pop': 3, 'call': 2, 'test': 2, 'jne': 2, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4411e0`

---

## Cluster #766: 1 functions (0.04%, cumul 72.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x441260` (144 B)

- End VA: `0x4412f0`
- Instructions: 49
- Top mnemonics: `{'mov': 10, 'push': 6, 'add': 5, 'call': 5, 'pop': 4, 'int3': 4, 'test': 3, 'je': 2}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x441260`

---

## Cluster #767: 1 functions (0.04%, cumul 72.34%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4412f0` (160 B)

- End VA: `0x441390`
- Instructions: 71
- Top mnemonics: `{'int3': 24, 'mov': 13, 'pop': 10, 'push': 7, 'call': 4, 'add': 4, 'ret': 3, 'movabs': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4412f0`

---

## Cluster #768: 1 functions (0.04%, cumul 72.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x441680` (48 B)

- End VA: `0x4416b0`
- Instructions: 22
- Top mnemonics: `{'push': 7, 'mov': 4, 'pop': 2, 'lea': 1, 'nop': 1, 'test': 1, 'jne': 1, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 1 VAs in cluster:

`0x441680`

---

## Cluster #769: 1 functions (0.04%, cumul 72.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x441710` (480 B)

- End VA: `0x4418f0`
- Instructions: 164
- Top mnemonics: `{'mov': 51, 'cmp': 14, 'pop': 14, 'push': 12, 'je': 12, 'test': 10, 'int3': 10, 'jne': 9}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x441710`

---

## Cluster #770: 1 functions (0.04%, cumul 72.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x4418f0` (224 B)

- End VA: `0x4419d0`
- Instructions: 66
- Top mnemonics: `{'mov': 29, 'push': 7, 'call': 6, 'cmp': 4, 'add': 4, 'pop': 4, 'jne': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4418f0`

---

## Cluster #771: 1 functions (0.04%, cumul 72.49%)

- **Size bucket**: ?
- **Prologue**: `dec -> add -> add -> add`
- **Top mnemonics**: `add, call`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4419d0` (320 B)

- End VA: `0x441b10`
- Instructions: 100
- Top mnemonics: `{'mov': 39, 'add': 12, 'call': 8, 'cmp': 7, 'push': 7, 'jmp': 4, 'pop': 4, 'je': 3}`
- Direct calls: 2
- Indirect calls: 6
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4419d0`

---

## Cluster #772: 1 functions (0.04%, cumul 72.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x441b10` (128 B)

- End VA: `0x441b90`
- Instructions: 10
- Top mnemonics: `{'push': 4, 'mov': 3, 'test': 1, 'je': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x441b10`

---

## Cluster #773: 1 functions (0.04%, cumul 72.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x441bd0` (48 B)

- End VA: `0x441c00`
- Instructions: 24
- Top mnemonics: `{'int3': 11, 'push': 3, 'mov': 3, 'call': 2, 'pop': 2, 'movabs': 1, 'add': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x441bd0`

---

## Cluster #774: 1 functions (0.04%, cumul 72.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x442070` (176 B)

- End VA: `0x442120`
- Instructions: 60
- Top mnemonics: `{'mov': 9, 'push': 8, 'pop': 7, 'int3': 7, 'test': 5, 'je': 4, 'jne': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x442070`

---

## Cluster #775: 1 functions (0.04%, cumul 72.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x442180` (128 B)

- End VA: `0x442200`
- Instructions: 33
- Top mnemonics: `{'mov': 7, 'push': 4, 'add': 4, 'jne': 3, 'pop': 3, 'movups': 3, 'lea': 2, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x442180`

---

## Cluster #776: 1 functions (0.04%, cumul 72.67%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4422f0` (240 B)

- End VA: `0x4423e0`
- Instructions: 59
- Top mnemonics: `{'mov': 19, 'push': 10, 'call': 4, 'movups': 4, 'int3': 4, 'je': 3, 'cmp': 3, 'test': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4422f0`

---

## Cluster #777: 1 functions (0.04%, cumul 72.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x442530` (94 B)

- End VA: `0x44258e`
- Instructions: 21
- Top mnemonics: `{'push': 9, 'mov': 8, 'call': 3, 'lea': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x442530`

---

## Cluster #778: 1 functions (0.04%, cumul 72.75%)

- **Size bucket**: ?
- **Prologue**: `add -> sub -> add -> add`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44258e` (482 B)

- End VA: `0x442770`
- Instructions: 76
- Top mnemonics: `{'mov': 45, 'int3': 14, 'add': 5, 'pop': 4, 'call': 2, 'lea': 2, 'sub': 1, 'rep movsd': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x44258e`

---

## Cluster #779: 1 functions (0.04%, cumul 72.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x442830` (64 B)

- End VA: `0x442870`
- Instructions: 36
- Top mnemonics: `{'int3': 15, 'mov': 6, 'pop': 4, 'ret': 4, 'sub': 3, 'je': 3, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x442830`

---

## Cluster #780: 1 functions (0.04%, cumul 72.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `push`

### Representative function: `0x442870` (442 B)

- End VA: `0x442a2a`
- Instructions: 107
- Top mnemonics: `{'mov': 32, 'call': 25, 'push': 24, 'add': 13, 'je': 6, 'test': 4, 'cmp': 2, 'lea': 1}`
- Direct calls: 9
- Indirect calls: 16
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x442870`

---

## Cluster #781: 1 functions (0.04%, cumul 72.86%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> add -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x442a2a` (230 B)

- End VA: `0x442b10`
- Instructions: 61
- Top mnemonics: `{'mov': 16, 'call': 15, 'push': 13, 'add': 8, 'pop': 3, 'int3': 2, 'cmp': 1, 'je': 1}`
- Direct calls: 5
- Indirect calls: 10
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x442a2a`

---

## Cluster #782: 1 functions (0.04%, cumul 72.89%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x442c80` (352 B)

- End VA: `0x442de0`
- Instructions: 120
- Top mnemonics: `{'mov': 25, 'push': 20, 'pop': 15, 'int3': 14, 'call': 11, 'add': 8, 'test': 4, 'je': 4}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x442c80`

---

## Cluster #783: 1 functions (0.04%, cumul 72.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443140` (112 B)

- End VA: `0x4431b0`
- Instructions: 33
- Top mnemonics: `{'push': 7, 'mov': 7, 'cmp': 4, 'je': 4, 'jmp': 3, 'int3': 3, 'add': 2, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x443140`

---

## Cluster #784: 1 functions (0.04%, cumul 72.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x443600` (432 B)

- End VA: `0x4437b0`
- Instructions: 137
- Top mnemonics: `{'cmp': 23, 'pop': 21, 'ret': 21, 'mov': 20, 'add': 18, 'je': 17, 'ja': 7, 'jne': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x443600`

---

## Cluster #785: 1 functions (0.04%, cumul 73.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443940` (32 B)

- End VA: `0x443960`
- Instructions: 15
- Top mnemonics: `{'push': 5, 'int3': 4, 'call': 2, 'mov': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x443940`

---

## Cluster #786: 1 functions (0.04%, cumul 73.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443960` (160 B)

- End VA: `0x443a00`
- Instructions: 57
- Top mnemonics: `{'push': 21, 'call': 9, 'mov': 6, 'add': 6, 'je': 5, 'cmp': 4, 'pop': 2, 'int3': 2}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x443960`

---

## Cluster #787: 1 functions (0.04%, cumul 73.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443a30` (80 B)

- End VA: `0x443a80`
- Instructions: 28
- Top mnemonics: `{'mov': 6, 'push': 4, 'je': 3, 'cmp': 3, 'pop': 3, 'test': 2, 'xor': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x443a30`

---

## Cluster #788: 1 functions (0.04%, cumul 73.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `jne, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x443ac0` (208 B)

- End VA: `0x443b90`
- Instructions: 99
- Top mnemonics: `{'test': 15, 'mov': 12, 'jne': 10, 'int3': 9, 'pop': 8, 'je': 7, 'xor': 7, 'push': 6}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x443ac0`

---

## Cluster #789: 1 functions (0.04%, cumul 73.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `movups, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x443d00` (176 B)

- End VA: `0x443db0`
- Instructions: 60
- Top mnemonics: `{'push': 15, 'mov': 10, 'movups': 8, 'call': 5, 'sub': 3, 'lea': 3, 'add': 3, 'test': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x443d00`

---

## Cluster #790: 1 functions (0.04%, cumul 73.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `jne, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x443db0` (1800 B)

- End VA: `0x4444b8`
- Instructions: 524
- Top mnemonics: `{'mov': 107, 'test': 67, 'jne': 67, 'cmp': 55, 'je': 50, 'push': 48, 'add': 36, 'call': 21}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x443db0`

---

## Cluster #791: 1 functions (0.04%, cumul 73.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> test -> jne`
- **Top mnemonics**: `jmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4444b8` (28 B)

- End VA: `0x4444d4`
- Instructions: 8
- Top mnemonics: `{'mov': 2, 'jne': 2, 'jmp': 2, 'test': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4444b8`

---

## Cluster #792: 1 functions (0.04%, cumul 73.26%)

- **Size bucket**: ?
- **Prologue**: `dec -> je -> cmp -> je`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4444d4` (140 B)

- End VA: `0x444560`
- Instructions: 63
- Top mnemonics: `{'int3': 15, 'mov': 12, 'pop': 8, 'push': 6, 'je': 5, 'call': 4, 'add': 4, 'cmp': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4444d4`

---

## Cluster #793: 1 functions (0.04%, cumul 73.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x444560` (48 B)

- End VA: `0x444590`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'test': 3, 'je': 3, 'push': 2, 'jne': 2, 'pop': 2, 'lea': 1, 'sub': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x444560`

---

## Cluster #794: 1 functions (0.04%, cumul 73.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4448c0` (96 B)

- End VA: `0x444920`
- Instructions: 32
- Top mnemonics: `{'mov': 8, 'push': 5, 'je': 4, 'test': 3, 'call': 2, 'add': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4448c0`

---

## Cluster #795: 1 functions (0.04%, cumul 73.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x444920` (192 B)

- End VA: `0x4449e0`
- Instructions: 70
- Top mnemonics: `{'push': 16, 'mov': 14, 'call': 9, 'int3': 7, 'add': 4, 'test': 4, 'jne': 3, 'lea': 2}`
- Direct calls: 5
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x444920`

---

## Cluster #796: 1 functions (0.04%, cumul 73.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jl`

### Representative function: `0x445010` (272 B)

- End VA: `0x445120`
- Instructions: 32
- Top mnemonics: `{'mov': 7, 'push': 5, 'add': 4, 'movabs': 2, 'lea': 2, 'test': 2, 'int1': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x445010`

---

## Cluster #797: 1 functions (0.04%, cumul 73.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x445120` (912 B)

- End VA: `0x4454b0`
- Instructions: 280
- Top mnemonics: `{'mov': 72, 'push': 63, 'call': 32, 'add': 23, 'test': 16, 'jne': 14, 'jmp': 14, 'je': 12}`
- Direct calls: 20
- Indirect calls: 12
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x445120`

---

## Cluster #798: 1 functions (0.04%, cumul 73.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x445cf0` (480 B)

- End VA: `0x445ed0`
- Instructions: 180
- Top mnemonics: `{'mov': 39, 'push': 26, 'call': 17, 'test': 13, 'je': 13, 'cmp': 13, 'add': 13, 'jne': 12}`
- Direct calls: 9
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x445cf0`

---

## Cluster #799: 1 functions (0.04%, cumul 73.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x445ed0` (288 B)

- End VA: `0x445ff0`
- Instructions: 116
- Top mnemonics: `{'mov': 28, 'push': 22, 'pop': 12, 'int3': 8, 'call': 7, 'add': 7, 'jne': 6, 'cmp': 5}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x445ed0`

---

## Cluster #800: 1 functions (0.04%, cumul 73.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x445ff0` (240 B)

- End VA: `0x4460e0`
- Instructions: 78
- Top mnemonics: `{'mov': 22, 'push': 16, 'test': 6, 'call': 5, 'jne': 4, 'add': 4, 'pop': 4, 'xor': 3}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x445ff0`

---

## Cluster #801: 1 functions (0.04%, cumul 73.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4460e0` (688 B)

- End VA: `0x446390`
- Instructions: 238
- Top mnemonics: `{'mov': 78, 'push': 36, 'pop': 32, 'call': 15, 'cmp': 13, 'int3': 11, 'add': 10, 'je': 8}`
- Direct calls: 7
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4460e0`

---

## Cluster #802: 1 functions (0.04%, cumul 73.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x446ec0` (224 B)

- End VA: `0x446fa0`
- Instructions: 98
- Top mnemonics: `{'push': 20, 'mov': 18, 'pop': 12, 'je': 11, 'test': 7, 'cmp': 6, 'call': 6, 'add': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x446ec0`

---

## Cluster #803: 1 functions (0.04%, cumul 73.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x446fa0` (407 B)

- End VA: `0x447137`
- Instructions: 53
- Top mnemonics: `{'mov': 42, 'push': 6, 'call': 4, 'add': 1}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x446fa0`

---

## Cluster #804: 1 functions (0.04%, cumul 73.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `add, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `or`

### Representative function: `0x447150` (320 B)

- End VA: `0x447290`
- Instructions: 110
- Top mnemonics: `{'mov': 38, 'or': 15, 'add': 13, 'pop': 10, 'ret': 10, 'xor': 9, 'jno': 5, 'jb': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x447150`

---

## Cluster #805: 1 functions (0.04%, cumul 73.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `add, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x447290` (768 B)

- End VA: `0x447590`
- Instructions: 280
- Top mnemonics: `{'mov': 98, 'add': 36, 'xor': 27, 'pop': 27, 'ret': 27, 'int3': 15, 'cmp': 7, 'jae': 7}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x447290`

---

## Cluster #806: 1 functions (0.04%, cumul 73.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x447590` (608 B)

- End VA: `0x4477f0`
- Instructions: 185
- Top mnemonics: `{'mov': 96, 'add': 17, 'pop': 17, 'ret': 17, 'xor': 16, 'jbe': 7, 'ja': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x447590`

---

## Cluster #807: 1 functions (0.04%, cumul 73.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `add, movsd`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `or`

### Representative function: `0x4477f0` (512 B)

- End VA: `0x4479f0`
- Instructions: 136
- Top mnemonics: `{'mov': 50, 'add': 15, 'movsd': 9, 'pop': 9, 'ret': 9, 'xor': 8, 'jmp': 7, 'call': 7}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4477f0`

---

## Cluster #808: 1 functions (0.04%, cumul 73.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4479f0` (256 B)

- End VA: `0x447af0`
- Instructions: 68
- Top mnemonics: `{'mov': 15, 'pop': 10, 'push': 8, 'add': 6, 'xor': 5, 'ret': 4, 'lea': 3, 'cmp': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4479f0`

---

## Cluster #809: 1 functions (0.04%, cumul 73.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> lea`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x447d80` (48 B)

- End VA: `0x447db0`
- Instructions: 25
- Top mnemonics: `{'int3': 6, 'mov': 4, 'cmp': 3, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x447d80`

---

## Cluster #810: 1 functions (0.04%, cumul 73.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x447ef0` (208 B)

- End VA: `0x447fc0`
- Instructions: 72
- Top mnemonics: `{'mov': 21, 'push': 16, 'pop': 8, 'call': 7, 'int3': 5, 'xor': 3, 'add': 2, 'cmp': 2}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x447ef0`

---

## Cluster #811: 1 functions (0.04%, cumul 73.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4482e0` (704 B)

- End VA: `0x4485a0`
- Instructions: 273
- Top mnemonics: `{'mov': 61, 'push': 52, 'pop': 40, 'call': 18, 'add': 17, 'int3': 16, 'je': 14, 'test': 12}`
- Direct calls: 12
- Indirect calls: 6
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4482e0`

---

## Cluster #812: 1 functions (0.04%, cumul 73.99%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x448e20` (160 B)

- End VA: `0x448ec0`
- Instructions: 54
- Top mnemonics: `{'push': 15, 'mov': 8, 'int3': 6, 'test': 3, 'call': 3, 'lea': 3, 'add': 2, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x448e20`

---

## Cluster #813: 1 functions (0.04%, cumul 74.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x449100` (224 B)

- End VA: `0x4491e0`
- Instructions: 52
- Top mnemonics: `{'mov': 24, 'int3': 11, 'movups': 8, 'movq': 4, 'movzx': 2, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x449100`

---

## Cluster #814: 1 functions (0.04%, cumul 74.07%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4493b0` (80 B)

- End VA: `0x449400`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'cmp': 4, 'je': 3, 'jne': 3, 'push': 2, 'test': 2, 'pop': 2, 'int3': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 26

### All 1 VAs in cluster:

`0x4493b0`

---

## Cluster #815: 1 functions (0.04%, cumul 74.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x449460` (112 B)

- End VA: `0x4494d0`
- Instructions: 44
- Top mnemonics: `{'mov': 9, 'push': 8, 'int3': 8, 'je': 4, 'call': 3, 'test': 3, 'lea': 2, 'jmp': 2}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x449460`

---

## Cluster #816: 1 functions (0.04%, cumul 74.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x449fd0` (256 B)

- End VA: `0x44a0d0`
- Instructions: 81
- Top mnemonics: `{'push': 18, 'mov': 14, 'pop': 10, 'cmp': 7, 'add': 6, 'jmp': 5, 'je': 4, 'ret': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x449fd0`

---

## Cluster #817: 1 functions (0.04%, cumul 74.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44a120` (160 B)

- End VA: `0x44a1c0`
- Instructions: 66
- Top mnemonics: `{'int3': 17, 'push': 14, 'mov': 11, 'call': 5, 'pop': 4, 'ret': 3, 'lea': 2, 'xor': 2}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44a120`

---

## Cluster #818: 1 functions (0.04%, cumul 74.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> and`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a1e0` (16 B)

- End VA: `0x44a1f0`
- Instructions: 9
- Top mnemonics: `{'int3': 3, 'mov': 2, 'push': 1, 'and': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x44a1e0`

---

## Cluster #819: 1 functions (0.04%, cumul 74.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a200` (112 B)

- End VA: `0x44a270`
- Instructions: 49
- Top mnemonics: `{'push': 9, 'mov': 8, 'pop': 6, 'add': 5, 'int3': 5, 'test': 4, 'call': 3, 'jne': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44a200`

---

## Cluster #820: 1 functions (0.04%, cumul 74.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44a270` (432 B)

- End VA: `0x44a420`
- Instructions: 155
- Top mnemonics: `{'mov': 53, 'push': 24, 'call': 12, 'pop': 12, 'int3': 11, 'add': 10, 'cmp': 5, 'je': 5}`
- Direct calls: 4
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44a270`

---

## Cluster #821: 1 functions (0.04%, cumul 74.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44a520` (368 B)

- End VA: `0x44a690`
- Instructions: 121
- Top mnemonics: `{'push': 31, 'mov': 28, 'int3': 11, 'call': 9, 'jmp': 6, 'add': 6, 'pop': 6, 'xor': 4}`
- Direct calls: 3
- Indirect calls: 6
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x44a520`

---

## Cluster #822: 1 functions (0.04%, cumul 74.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44a690` (416 B)

- End VA: `0x44a830`
- Instructions: 178
- Top mnemonics: `{'mov': 35, 'push': 29, 'pop': 22, 'call': 18, 'int3': 15, 'test': 13, 'add': 8, 'je': 8}`
- Direct calls: 1
- Indirect calls: 17
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x44a690`

---

## Cluster #823: 1 functions (0.04%, cumul 74.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a8c0` (48 B)

- End VA: `0x44a8f0`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'pop': 3, 'test': 2, 'je': 2, 'ret': 2, 'int3': 2, 'push': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x44a8c0`

---

## Cluster #824: 1 functions (0.04%, cumul 74.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> lea`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44a980` (32 B)

- End VA: `0x44a9a0`
- Instructions: 22
- Top mnemonics: `{'int3': 10, 'mov': 3, 'lea': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 1 VAs in cluster:

`0x44a980`

---

## Cluster #825: 1 functions (0.04%, cumul 74.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44aac0` (272 B)

- End VA: `0x44abd0`
- Instructions: 106
- Top mnemonics: `{'mov': 22, 'push': 18, 'test': 10, 'pop': 8, 'call': 7, 'add': 7, 'jne': 7, 'je': 7}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44aac0`

---

## Cluster #826: 1 functions (0.04%, cumul 74.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44abd0` (48 B)

- End VA: `0x44ac00`
- Instructions: 24
- Top mnemonics: `{'push': 6, 'mov': 6, 'pop': 3, 'ret': 2, 'call': 2, 'test': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x44abd0`

---

## Cluster #827: 1 functions (0.04%, cumul 74.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44ac00` (96 B)

- End VA: `0x44ac60`
- Instructions: 43
- Top mnemonics: `{'mov': 13, 'int3': 8, 'push': 7, 'call': 4, 'pop': 4, 'test': 2, 'add': 2, 'je': 1}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x44ac00`

---

## Cluster #828: 1 functions (0.04%, cumul 74.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44b110` (96 B)

- End VA: `0x44b170`
- Instructions: 47
- Top mnemonics: `{'int3': 8, 'pop': 6, 'push': 5, 'mov': 5, 'test': 3, 'lea': 3, 'xor': 2, 'movzx': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x44b110`

---

## Cluster #829: 1 functions (0.04%, cumul 74.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44b170` (192 B)

- End VA: `0x44b230`
- Instructions: 90
- Top mnemonics: `{'add': 49, 'int3': 9, 'push': 8, 'mov': 5, 'pop': 4, 'call': 2, 'test': 2, 'je': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x44b170`

---

## Cluster #830: 1 functions (0.04%, cumul 74.65%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `jmp, lea`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `add`

### Representative function: `0x44b230` (1680 B)

- End VA: `0x44b8c0`
- Instructions: 427
- Top mnemonics: `{'mov': 136, 'lea': 60, 'jmp': 39, 'add': 33, 'or': 28, 'push': 24, 'test': 17, 'cmp': 14}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44b230`

---

## Cluster #831: 1 functions (0.04%, cumul 74.69%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> jmp -> push`
- **Top mnemonics**: `je, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44c6f4` (48 B)

- End VA: `0x44c724`
- Instructions: 18
- Top mnemonics: `{'push': 3, 'pop': 3, 'je': 3, 'jmp': 2, 'call': 2, 'test': 2, 'mov': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 216

### All 1 VAs in cluster:

`0x44c6f4`

---

## Cluster #832: 1 functions (0.04%, cumul 74.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44c724` (63 B)

- End VA: `0x44c763`
- Instructions: 37
- Top mnemonics: `{'int3': 14, 'push': 6, 'pop': 6, 'mov': 5, 'call': 2, 'ret': 2, 'test': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 490

### All 1 VAs in cluster:

`0x44c724`

---

## Cluster #833: 1 functions (0.04%, cumul 74.76%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> ret -> jmp`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44c771` (14 B)

- End VA: `0x44c77f`
- Instructions: 4
- Top mnemonics: `{'cmp': 1, 'jne': 1, 'ret': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 455
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x44c771`

---

## Cluster #834: 1 functions (0.04%, cumul 74.80%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x44c77f` (82 B)

- End VA: `0x44c7d1`
- Instructions: 26
- Top mnemonics: `{'push': 5, 'mov': 5, 'call': 3, 'pop': 3, 'cmp': 2, 'jmp': 2, 'jne': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44c77f`

---

## Cluster #835: 1 functions (0.04%, cumul 74.84%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44c822` (30 B)

- End VA: `0x44c840`
- Instructions: 15
- Top mnemonics: `{'int3': 9, 'push': 4, 'call': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44c822`

---

## Cluster #836: 1 functions (0.04%, cumul 74.87%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> xor`
- **Top mnemonics**: `int3, neg`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44c840` (176 B)

- End VA: `0x44c8f0`
- Instructions: 72
- Top mnemonics: `{'mov': 21, 'neg': 6, 'int3': 6, 'or': 4, 'push': 3, 'xor': 3, 'sbb': 3, 'jne': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 52

### All 1 VAs in cluster:

`0x44c840`

---

## Cluster #837: 1 functions (0.04%, cumul 74.91%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> or`
- **Top mnemonics**: `div, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44c8f0` (112 B)

- End VA: `0x44c960`
- Instructions: 50
- Top mnemonics: `{'mov': 14, 'int3': 8, 'div': 3, 'push': 2, 'or': 2, 'jne': 2, 'xor': 2, 'shr': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x44c8f0`

---

## Cluster #838: 1 functions (0.04%, cumul 74.95%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> sub -> sbb`
- **Top mnemonics**: `and, sub`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44c960` (43 B)

- End VA: `0x44c98b`
- Instructions: 19
- Top mnemonics: `{'mov': 4, 'sub': 2, 'and': 2, 'push': 1, 'lea': 1, 'sbb': 1, 'not': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x44c960`

---

## Cluster #839: 1 functions (0.04%, cumul 74.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `neg, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44c98b` (21 B)

- End VA: `0x44c9a0`
- Instructions: 10
- Top mnemonics: `{'push': 2, 'neg': 2, 'pop': 2, 'mov': 1, 'call': 1, 'sbb': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 15

### All 1 VAs in cluster:

`0x44c98b`

---

## Cluster #840: 1 functions (0.04%, cumul 75.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44c9a0` (46 B)

- End VA: `0x44c9ce`
- Instructions: 17
- Top mnemonics: `{'push': 3, 'pop': 3, 'mov': 2, 'call': 2, 'cmp': 1, 'jne': 1, 'jmp': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44c9a0`

---

## Cluster #841: 1 functions (0.04%, cumul 75.05%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44c9ce` (151 B)

- End VA: `0x44ca65`
- Instructions: 47
- Top mnemonics: `{'mov': 14, 'pop': 6, 'push': 4, 'cmp': 4, 'jne': 3, 'call': 2, 'add': 2, 'xor': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x44c9ce`

---

## Cluster #842: 1 functions (0.04%, cumul 75.09%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> test -> je`
- **Top mnemonics**: `je, test, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44ca65` (50 B)

- End VA: `0x44ca97`
- Instructions: 19
- Top mnemonics: `{'test': 2, 'je': 2, 'xor': 2, 'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44ca65`

---

## Cluster #843: 1 functions (0.04%, cumul 75.13%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> test`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44ca97` (29 B)

- End VA: `0x44cab4`
- Instructions: 12
- Top mnemonics: `{'mov': 2, 'push': 1, 'call': 1, 'test': 1, 'je': 1, 'cmp': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x44ca97`

---

## Cluster #844: 1 functions (0.04%, cumul 75.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `call, jne`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cab4` (57 B)

- End VA: `0x44caed`
- Instructions: 22
- Top mnemonics: `{'call': 4, 'mov': 3, 'jne': 3, 'pop': 3, 'push': 2, 'test': 2, 'ret': 2, 'cmp': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cab4`

---

## Cluster #845: 1 functions (0.04%, cumul 75.20%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44cb15` (135 B)

- End VA: `0x44cb9c`
- Instructions: 45
- Top mnemonics: `{'mov': 11, 'push': 5, 'pop': 5, 'test': 5, 'je': 4, 'call': 4, 'jne': 3, 'cmp': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cb15`

---

## Cluster #846: 1 functions (0.04%, cumul 75.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44cb9c` (66 B)

- End VA: `0x44cbde`
- Instructions: 29
- Top mnemonics: `{'mov': 6, 'add': 5, 'cmp': 3, 'push': 2, 'movzx': 2, 'jmp': 2, 'jb': 2, 'pop': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cb9c`

---

## Cluster #847: 1 functions (0.04%, cumul 75.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cbde` (49 B)

- End VA: `0x44cc0f`
- Instructions: 21
- Top mnemonics: `{'mov': 5, 'push': 3, 'pop': 3, 'call': 2, 'test': 1, 'jne': 1, 'jmp': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 48

### All 1 VAs in cluster:

`0x44cbde`

---

## Cluster #848: 1 functions (0.04%, cumul 75.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> cmp`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cc0f` (31 B)

- End VA: `0x44cc2e`
- Instructions: 11
- Top mnemonics: `{'mov': 1, 'test': 1, 'je': 1, 'cmp': 1, 'jge': 1, 'imul': 1, 'add': 1, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 51

### All 1 VAs in cluster:

`0x44cc0f`

---

## Cluster #849: 1 functions (0.04%, cumul 75.35%)

- **Size bucket**: ?
- **Prologue**: `xor -> push -> mov -> lock xadd`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cc2e` (84 B)

- End VA: `0x44cc82`
- Instructions: 30
- Top mnemonics: `{'push': 5, 'pop': 5, 'mov': 4, 'jne': 3, 'lock xadd': 2, 'call': 2, 'add': 2, 'cmp': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x44cc2e`

---

## Cluster #850: 1 functions (0.04%, cumul 75.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> test -> je`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44cc82` (53 B)

- End VA: `0x44ccb7`
- Instructions: 24
- Top mnemonics: `{'mov': 10, 'call': 4, 'push': 3, 'test': 2, 'je': 2, 'pop': 2, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 76

### All 1 VAs in cluster:

`0x44cc82`

---

## Cluster #851: 1 functions (0.04%, cumul 75.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cdb7` (108 B)

- End VA: `0x44ce23`
- Instructions: 51
- Top mnemonics: `{'mov': 11, 'int3': 9, 'push': 8, 'pop': 8, 'test': 4, 'call': 4, 'je': 3, 'ret': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x44cdb7`

---

## Cluster #852: 1 functions (0.04%, cumul 75.46%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44ce23` (45 B)

- End VA: `0x44ce50`
- Instructions: 15
- Top mnemonics: `{'push': 3, 'mov': 2, 'call': 2, 'pop': 1, 'test': 1, 'je': 1, 'movabs': 1, 'or': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 39

### All 1 VAs in cluster:

`0x44ce23`

---

## Cluster #853: 1 functions (0.04%, cumul 75.49%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44ce50` (85 B)

- End VA: `0x44cea5`
- Instructions: 36
- Top mnemonics: `{'mov': 13, 'call': 5, 'push': 4, 'pop': 4, 'test': 2, 'ret': 2, 'je': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x44ce50`

---

## Cluster #854: 1 functions (0.04%, cumul 75.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cea5` (76 B)

- End VA: `0x44cef1`
- Instructions: 32
- Top mnemonics: `{'push': 8, 'pop': 6, 'mov': 5, 'call': 4, 'test': 3, 'cmovne': 2, 'lea': 2, 'je': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cea5`

---

## Cluster #855: 1 functions (0.04%, cumul 75.57%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x44cf0b` (78 B)

- End VA: `0x44cf59`
- Instructions: 36
- Top mnemonics: `{'push': 8, 'mov': 6, 'pop': 5, 'je': 4, 'cmp': 3, 'call': 3, 'test': 2, 'jne': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x44cf0b`

---

## Cluster #856: 1 functions (0.04%, cumul 75.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44cfbb` (48 B)

- End VA: `0x44cfeb`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'call': 4, 'push': 3, 'pop': 1, 'xor': 1, 'test': 1, 'je': 1, 'ret': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cfbb`

---

## Cluster #857: 1 functions (0.04%, cumul 75.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44cfeb` (113 B)

- End VA: `0x44d05c`
- Instructions: 48
- Top mnemonics: `{'mov': 15, 'push': 9, 'call': 7, 'test': 4, 'pop': 4, 'lea': 3, 'je': 3, 'jne': 1}`
- Direct calls: 3
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44cfeb`

---

## Cluster #858: 1 functions (0.04%, cumul 75.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d05c` (65 B)

- End VA: `0x44d09d`
- Instructions: 23
- Top mnemonics: `{'mov': 13, 'push': 4, 'xor': 1, 'lea': 1, 'call': 1, 'pop': 1, 'leave': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44d05c`

---

## Cluster #859: 1 functions (0.04%, cumul 75.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> xor`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44d132` (141 B)

- End VA: `0x44d1bf`
- Instructions: 44
- Top mnemonics: `{'mov': 16, 'call': 11, 'push': 5, 'lea': 3, 'pop': 2, 'xor': 1, 'test': 1, 'jne': 1}`
- Direct calls: 7
- Indirect calls: 4
- IAT refs: []
- Callers: 10

### All 1 VAs in cluster:

`0x44d132`

---

## Cluster #860: 1 functions (0.04%, cumul 75.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x44d1c5` (40 B)

- End VA: `0x44d1ed`
- Instructions: 9
- Top mnemonics: `{'mov': 3, 'push': 2, 'cmp': 1, 'jne': 1, 'call': 1, 'pop': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x44d1c5`

---

## Cluster #861: 1 functions (0.04%, cumul 75.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x44d1ed` (112 B)

- End VA: `0x44d25d`
- Instructions: 50
- Top mnemonics: `{'mov': 14, 'push': 8, 'int3': 8, 'call': 7, 'pop': 4, 'test': 2, 'je': 2, 'ret': 2}`
- Direct calls: 3
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44d1ed`

---

## Cluster #862: 1 functions (0.04%, cumul 75.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d25d` (142 B)

- End VA: `0x44d2eb`
- Instructions: 56
- Top mnemonics: `{'push': 11, 'mov': 8, 'pop': 5, 'test': 5, 'je': 4, 'jmp': 3, 'cmp': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44d25d`

---

## Cluster #863: 1 functions (0.04%, cumul 75.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> lea -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d319` (56 B)

- End VA: `0x44d351`
- Instructions: 29
- Top mnemonics: `{'int3': 11, 'push': 7, 'mov': 2, 'lea': 2, 'call': 2, 'pop': 2, 'ret': 2, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 22

### All 1 VAs in cluster:

`0x44d319`

---

## Cluster #864: 1 functions (0.04%, cumul 75.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x44d36f` (44 B)

- End VA: `0x44d39b`
- Instructions: 22
- Top mnemonics: `{'push': 6, 'mov': 6, 'add': 2, 'sub': 1, 'cmp': 1, 'ja': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 22

### All 1 VAs in cluster:

`0x44d36f`

---

## Cluster #865: 1 functions (0.04%, cumul 75.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44d3f6` (73 B)

- End VA: `0x44d43f`
- Instructions: 32
- Top mnemonics: `{'push': 7, 'mov': 6, 'add': 5, 'cmp': 4, 'pop': 3, 'jbe': 1, 'je': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x44d3f6`

---

## Cluster #866: 1 functions (0.04%, cumul 75.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x44d6f3` (211 B)

- End VA: `0x44d7c6`
- Instructions: 71
- Top mnemonics: `{'mov': 31, 'call': 12, 'push': 6, 'lea': 3, 'cmp': 3, 'pop': 3, 'test': 3, 'je': 3}`
- Direct calls: 6
- Indirect calls: 6
- IAT refs: []
- Callers: 49

### All 1 VAs in cluster:

`0x44d6f3`

---

## Cluster #867: 1 functions (0.04%, cumul 76.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x44d7c6` (186 B)

- End VA: `0x44d880`
- Instructions: 59
- Top mnemonics: `{'mov': 18, 'call': 11, 'push': 8, 'lea': 5, 'test': 4, 'je': 3, 'jne': 2, 'jmp': 2}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44d7c6`

---

## Cluster #868: 1 functions (0.04%, cumul 76.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x44da78` (43 B)

- End VA: `0x44daa3`
- Instructions: 21
- Top mnemonics: `{'mov': 10, 'push': 4, 'pop': 4, 'call': 2, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 70

### All 1 VAs in cluster:

`0x44da78`

---

## Cluster #869: 1 functions (0.04%, cumul 76.08%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> mov`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44daa3` (24 B)

- End VA: `0x44dabb`
- Instructions: 10
- Top mnemonics: `{'mov': 3, 'test': 2, 'ret': 2, 'je': 1, 'jne': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 34

### All 1 VAs in cluster:

`0x44daa3`

---

## Cluster #870: 1 functions (0.04%, cumul 76.12%)

- **Size bucket**: ?
- **Prologue**: `xor -> ret`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44db40` (4 B)

- End VA: `0x44db44`
- Instructions: 2
- Top mnemonics: `{'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x44db40`

---

## Cluster #871: 1 functions (0.04%, cumul 76.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44dc07` (359 B)

- End VA: `0x44dd6e`
- Instructions: 190
- Top mnemonics: `{'int3': 55, 'push': 34, 'mov': 27, 'pop': 27, 'call': 11, 'ret': 10, 'lea': 4, 'movzx': 4}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44dc07`

---

## Cluster #872: 1 functions (0.04%, cumul 76.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `cmp, jne, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44dead` (49 B)

- End VA: `0x44dede`
- Instructions: 22
- Top mnemonics: `{'push': 3, 'cmp': 3, 'jne': 3, 'pop': 3, 'mov': 2, 'ret': 2, 'jmp': 1, 'jl': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x44dead`

---

## Cluster #873: 1 functions (0.04%, cumul 76.23%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `lea`

### Representative function: `0x44ec3a` (1048 B)

- End VA: `0x44f052`
- Instructions: 414
- Top mnemonics: `{'push': 120, 'mov': 81, 'call': 29, 'lea': 28, 'int3': 24, 'add': 23, 'cmp': 18, 'pop': 16}`
- Direct calls: 29
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x44ec3a`

---

## Cluster #874: 1 functions (0.04%, cumul 76.26%)

- **Size bucket**: ?
- **Prologue**: `loopne -> rol -> add -> add`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44f052` (937 B)

- End VA: `0x44f3fb`
- Instructions: 348
- Top mnemonics: `{'push': 82, 'mov': 72, 'add': 25, 'lea': 25, 'call': 25, 'cmp': 22, 'pop': 11, 'cmova': 9}`
- Direct calls: 25
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x44f052`

---

## Cluster #875: 1 functions (0.04%, cumul 76.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44f3fb` (153 B)

- End VA: `0x44f494`
- Instructions: 55
- Top mnemonics: `{'mov': 18, 'cmp': 6, 'jmp': 5, 'test': 4, 'je': 4, 'jne': 4, 'push': 3, 'lea': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x44f3fb`

---

## Cluster #876: 1 functions (0.04%, cumul 76.34%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44f494` (117 B)

- End VA: `0x44f509`
- Instructions: 47
- Top mnemonics: `{'mov': 17, 'push': 4, 'je': 4, 'pop': 4, 'cmp': 3, 'jmp': 3, 'lea': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 1 VAs in cluster:

`0x44f494`

---

## Cluster #877: 1 functions (0.04%, cumul 76.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> ret -> int3 -> int3`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x44fc40` (101 B)

- End VA: `0x44fca5`
- Instructions: 65
- Top mnemonics: `{'int3': 33, 'mov': 15, 'push': 5, 'pop': 5, 'ret': 4, 'sub': 1, 'cmp': 1, 'cmovb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x44fc40`

---

## Cluster #878: 1 functions (0.04%, cumul 76.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x44fd6e` (785 B)

- End VA: `0x45007f`
- Instructions: 275
- Top mnemonics: `{'mov': 76, 'push': 61, 'call': 27, 'lea': 27, 'cmp': 25, 'je': 8, 'add': 7, 'cmova': 7}`
- Direct calls: 25
- Indirect calls: 2
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x44fd6e`

---

## Cluster #879: 1 functions (0.04%, cumul 76.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> lea`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45153e` (54 B)

- End VA: `0x451574`
- Instructions: 25
- Top mnemonics: `{'push': 7, 'mov': 4, 'lea': 2, 'call': 2, 'pop': 2, 'cmp': 1, 'jbe': 1, 'test': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45153e`

---

## Cluster #880: 1 functions (0.04%, cumul 76.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x451574` (37 B)

- End VA: `0x451599`
- Instructions: 15
- Top mnemonics: `{'mov': 5, 'cmp': 2, 'pop': 2, 'ret': 2, 'push': 1, 'je': 1, 'add': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451574`

---

## Cluster #881: 1 functions (0.04%, cumul 76.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45164f` (110 B)

- End VA: `0x4516bd`
- Instructions: 48
- Top mnemonics: `{'push': 12, 'mov': 9, 'int3': 7, 'pop': 7, 'call': 5, 'lea': 3, 'ret': 2, 'sub': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x45164f`

---

## Cluster #882: 1 functions (0.04%, cumul 76.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4517b7` (88 B)

- End VA: `0x45180f`
- Instructions: 40
- Top mnemonics: `{'mov': 13, 'push': 10, 'sub': 3, 'pop': 3, 'cmp': 2, 'lea': 2, 'call': 2, 'cmovb': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4517b7`

---

## Cluster #883: 1 functions (0.04%, cumul 76.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x451823` (106 B)

- End VA: `0x45188d`
- Instructions: 41
- Top mnemonics: `{'push': 10, 'mov': 7, 'lea': 3, 'call': 3, 'pop': 3, 'and': 2, 'je': 2, 'test': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x451823`

---

## Cluster #884: 1 functions (0.04%, cumul 76.63%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> mov -> mov`
- **Top mnemonics**: `xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45188d` (44 B)

- End VA: `0x4518b9`
- Instructions: 15
- Top mnemonics: `{'mov': 13, 'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45188d`

---

## Cluster #885: 1 functions (0.04%, cumul 76.67%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4518b9` (107 B)

- End VA: `0x451924`
- Instructions: 39
- Top mnemonics: `{'mov': 17, 'push': 5, 'call': 5, 'int3': 5, 'pop': 2, 'xor': 1, 'test': 1, 'je': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4518b9`

---

## Cluster #886: 1 functions (0.04%, cumul 76.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x451924` (32 B)

- End VA: `0x451944`
- Instructions: 16
- Top mnemonics: `{'mov': 5, 'pop': 3, 'push': 2, 'ret': 2, 'call': 1, 'cmp': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451924`

---

## Cluster #887: 1 functions (0.04%, cumul 76.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> movsx`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x451944` (26 B)

- End VA: `0x45195e`
- Instructions: 12
- Top mnemonics: `{'push': 3, 'pop': 3, 'mov': 1, 'movsx': 1, 'call': 1, 'cmp': 1, 'setne': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451944`

---

## Cluster #888: 1 functions (0.04%, cumul 76.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4519a6` (82 B)

- End VA: `0x4519f8`
- Instructions: 25
- Top mnemonics: `{'mov': 9, 'call': 7, 'push': 4, 'lea': 3, 'pop': 1, 'ret': 1}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4519a6`

---

## Cluster #889: 1 functions (0.04%, cumul 76.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> pop -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x451b25` (34 B)

- End VA: `0x451b47`
- Instructions: 11
- Top mnemonics: `{'mov': 6, 'lea': 2, 'push': 1, 'pop': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451b25`

---

## Cluster #890: 1 functions (0.04%, cumul 76.85%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x451bd9` (167 B)

- End VA: `0x451c80`
- Instructions: 96
- Top mnemonics: `{'int3': 41, 'mov': 23, 'lea': 7, 'push': 5, 'pop': 5, 'ret': 4, 'xor': 3, 'or': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x451bd9`

---

## Cluster #891: 1 functions (0.04%, cumul 76.89%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x451c80` (240 B)

- End VA: `0x451d70`
- Instructions: 96
- Top mnemonics: `{'mov': 36, 'push': 7, 'test': 7, 'sub': 4, 'jl': 4, 'jg': 4, 'je': 4, 'lea': 4}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451c80`

---

## Cluster #892: 1 functions (0.04%, cumul 76.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x451d70` (402 B)

- End VA: `0x451f02`
- Instructions: 188
- Top mnemonics: `{'mov': 53, 'int3': 51, 'push': 14, 'pop': 9, 'test': 8, 'ret': 6, 'je': 5, 'call': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x451d70`

---

## Cluster #893: 1 functions (0.04%, cumul 76.96%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x451f5f` (2029 B)

- End VA: `0x45274c`
- Instructions: 829
- Top mnemonics: `{'mov': 203, 'push': 132, 'call': 54, 'pop': 54, 'cmp': 50, 'int3': 43, 'je': 38, 'lea': 37}`
- Direct calls: 44
- Indirect calls: 10
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x451f5f`

---

## Cluster #894: 1 functions (0.04%, cumul 77.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45274c` (125 B)

- End VA: `0x4527c9`
- Instructions: 46
- Top mnemonics: `{'mov': 18, 'push': 8, 'lea': 3, 'pop': 3, 'cmp': 2, 'call': 2, 'add': 2, 'sub': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x45274c`

---

## Cluster #895: 1 functions (0.04%, cumul 77.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x4527c9` (175 B)

- End VA: `0x452878`
- Instructions: 72
- Top mnemonics: `{'mov': 16, 'push': 13, 'je': 6, 'call': 6, 'sub': 5, 'cmp': 5, 'lea': 5, 'xor': 3}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4527c9`

---

## Cluster #896: 1 functions (0.04%, cumul 77.07%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> lea -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4528a6` (35 B)

- End VA: `0x4528c9`
- Instructions: 17
- Top mnemonics: `{'mov': 8, 'push': 2, 'pop': 2, 'lea': 1, 'cmp': 1, 'jne': 1, 'sub': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x4528a6`

---

## Cluster #897: 1 functions (0.04%, cumul 77.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x452972` (70 B)

- End VA: `0x4529b8`
- Instructions: 32
- Top mnemonics: `{'mov': 13, 'int3': 12, 'push': 2, 'pop': 2, 'ret': 1, 'sub': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x452972`

---

## Cluster #898: 1 functions (0.04%, cumul 77.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x452aa9` (110 B)

- End VA: `0x452b17`
- Instructions: 41
- Top mnemonics: `{'mov': 14, 'push': 7, 'pop': 7, 'call': 6, 'test': 2, 'je': 2, 'rep movsd': 1, 'jmp': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x452aa9`

---

## Cluster #899: 1 functions (0.04%, cumul 77.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452b8a` (92 B)

- End VA: `0x452be6`
- Instructions: 38
- Top mnemonics: `{'push': 11, 'mov': 8, 'cmp': 3, 'je': 3, 'xor': 2, 'lea': 2, 'call': 2, 'ja': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x452b8a`

---

## Cluster #900: 1 functions (0.04%, cumul 77.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> lea`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452be6` (32 B)

- End VA: `0x452c06`
- Instructions: 15
- Top mnemonics: `{'push': 6, 'lea': 2, 'mov': 1, 'call': 1, 'neg': 1, 'sbb': 1, 'and': 1, 'leave': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x452be6`

---

## Cluster #901: 1 functions (0.04%, cumul 77.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452c06` (31 B)

- End VA: `0x452c25`
- Instructions: 13
- Top mnemonics: `{'push': 5, 'mov': 3, 'sub': 1, 'sar': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x452c06`

---

## Cluster #902: 1 functions (0.04%, cumul 77.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `and, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x452c25` (87 B)

- End VA: `0x452c7c`
- Instructions: 42
- Top mnemonics: `{'mov': 10, 'and': 6, 'pop': 5, 'ret': 4, 'push': 3, 'cmp': 3, 'jne': 3, 'movzx': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x452c25`

---

## Cluster #903: 1 functions (0.04%, cumul 77.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> cmp`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452c7c` (306 B)

- End VA: `0x452dae`
- Instructions: 116
- Top mnemonics: `{'mov': 22, 'push': 21, 'jne': 8, 'cmp': 7, 'xor': 7, 'pop': 7, 'jmp': 6, 'test': 5}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x452c7c`

---

## Cluster #904: 1 functions (0.04%, cumul 77.36%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452dae` (23 B)

- End VA: `0x452dc5`
- Instructions: 11
- Top mnemonics: `{'push': 4, 'mov': 3, 'lea': 1, 'call': 1, 'leave': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x452dae`

---

## Cluster #905: 1 functions (0.04%, cumul 77.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movq, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x452dc5` (69 B)

- End VA: `0x452e0a`
- Instructions: 23
- Top mnemonics: `{'mov': 9, 'push': 4, 'movq': 4, 'or': 1, 'jne': 1, 'lea': 1, 'call': 1, 'leave': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x452dc5`

---

## Cluster #906: 1 functions (0.04%, cumul 77.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x452ed0` (192 B)

- End VA: `0x452f90`
- Instructions: 69
- Top mnemonics: `{'mov': 11, 'cmp': 7, 'int3': 6, 'sub': 4, 'shr': 4, 'je': 4, 'add': 4, 'movups': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x452ed0`

---

## Cluster #907: 1 functions (0.04%, cumul 77.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> add`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x453460` (144 B)

- End VA: `0x4534f0`
- Instructions: 53
- Top mnemonics: `{'push': 10, 'mov': 9, 'pop': 6, 'add': 4, 'cmp': 4, 'je': 3, 'jne': 3, 'test': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453460`

---

## Cluster #908: 1 functions (0.04%, cumul 77.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4534f0` (576 B)

- End VA: `0x453730`
- Instructions: 204
- Top mnemonics: `{'mov': 46, 'cmp': 22, 'int3': 17, 'push': 14, 'add': 14, 'jne': 11, 'sub': 10, 'jmp': 8}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4534f0`

---

## Cluster #909: 1 functions (0.04%, cumul 77.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x453730` (592 B)

- End VA: `0x453980`
- Instructions: 204
- Top mnemonics: `{'mov': 49, 'cmp': 22, 'add': 16, 'push': 14, 'sub': 11, 'jne': 11, 'lea': 10, 'jmp': 8}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x453730`

---

## Cluster #910: 1 functions (0.04%, cumul 77.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> and`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x453980` (464 B)

- End VA: `0x453b50`
- Instructions: 171
- Top mnemonics: `{'mov': 55, 'push': 17, 'add': 13, 'pop': 12, 'cmp': 9, 'call': 8, 'lea': 7, 'movaps': 7}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453980`

---

## Cluster #911: 1 functions (0.04%, cumul 77.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> and`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x453b50` (448 B)

- End VA: `0x453d10`
- Instructions: 161
- Top mnemonics: `{'mov': 33, 'pop': 20, 'push': 18, 'add': 10, 'cmp': 8, 'jne': 7, 'and': 5, 'call': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453b50`

---

## Cluster #912: 1 functions (0.04%, cumul 77.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x453d10` (176 B)

- End VA: `0x453dc0`
- Instructions: 77
- Top mnemonics: `{'cmp': 16, 'mov': 12, 'pop': 8, 'ret': 8, 'ja': 6, 'sbb': 6, 'neg': 6, 'int3': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453d10`

---

## Cluster #913: 1 functions (0.04%, cumul 77.69%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> movaps`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x453dc0` (96 B)

- End VA: `0x453e20`
- Instructions: 47
- Top mnemonics: `{'int3': 13, 'mov': 10, 'push': 3, 'cmp': 3, 'pop': 3, 'movups': 2, 'pcmpestri': 2, 'jae': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453dc0`

---

## Cluster #914: 1 functions (0.04%, cumul 77.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> and`
- **Top mnemonics**: `pop, vmovdqu`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x453e20` (368 B)

- End VA: `0x453f90`
- Instructions: 104
- Top mnemonics: `{'mov': 18, 'vmovdqu': 9, 'pop': 8, 'vpmovmskb': 8, 'push': 7, 'vpinsrd': 6, 'int3': 6, 'cmp': 5}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x453e20`

---

## Cluster #915: 1 functions (0.04%, cumul 77.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x453f90` (176 B)

- End VA: `0x454040`
- Instructions: 68
- Top mnemonics: `{'mov': 20, 'push': 17, 'int3': 8, 'pop': 6, 'call': 5, 'sub': 2, 'ret': 2, 'imul': 2}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 31

### All 1 VAs in cluster:

`0x453f90`

---

## Cluster #916: 1 functions (0.04%, cumul 77.80%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4540d0` (112 B)

- End VA: `0x454140`
- Instructions: 49
- Top mnemonics: `{'mov': 9, 'push': 6, 'int3': 6, 'cmp': 4, 'pop': 4, 'ret': 3, 'sub': 2, 'sbb': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4540d0`

---

## Cluster #917: 1 functions (0.04%, cumul 77.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4541f0` (144 B)

- End VA: `0x454280`
- Instructions: 60
- Top mnemonics: `{'mov': 21, 'int3': 10, 'test': 5, 'push': 4, 'jne': 4, 'jmp': 4, 'je': 3, 'cmp': 2}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x4541f0`

---

## Cluster #918: 1 functions (0.04%, cumul 77.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x454410` (144 B)

- End VA: `0x4544a0`
- Instructions: 72
- Top mnemonics: `{'mov': 16, 'push': 15, 'int3': 12, 'pop': 8, 'call': 5, 'add': 5, 'test': 3, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x454410`

---

## Cluster #919: 1 functions (0.04%, cumul 77.91%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x454590` (304 B)

- End VA: `0x4546c0`
- Instructions: 143
- Top mnemonics: `{'mov': 35, 'int3': 17, 'cmp': 14, 'push': 13, 'pop': 10, 'je': 8, 'add': 8, 'jne': 7}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x454590`

---

## Cluster #920: 1 functions (0.04%, cumul 77.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4546e0` (192 B)

- End VA: `0x4547a0`
- Instructions: 95
- Top mnemonics: `{'mov': 26, 'int3': 16, 'pop': 15, 'push': 9, 'test': 5, 'add': 4, 'ret': 4, 'call': 4}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x4546e0`

---

## Cluster #921: 1 functions (0.04%, cumul 77.99%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454a90` (64 B)

- End VA: `0x454ad0`
- Instructions: 30
- Top mnemonics: `{'int3': 9, 'push': 6, 'mov': 4, 'cmp': 2, 'pop': 2, 'ret': 2, 'jg': 1, 'jl': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x454a90`

---

## Cluster #922: 1 functions (0.04%, cumul 78.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454b60` (112 B)

- End VA: `0x454bd0`
- Instructions: 43
- Top mnemonics: `{'push': 12, 'int3': 8, 'cmp': 4, 'je': 4, 'call': 4, 'mov': 3, 'add': 3, 'pop': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x454b60`

---

## Cluster #923: 1 functions (0.04%, cumul 78.06%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xor`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x454bd0` (32 B)

- End VA: `0x454bf0`
- Instructions: 18
- Top mnemonics: `{'int3': 6, 'mov': 3, 'test': 2, 'push': 1, 'xor': 1, 'je': 1, 'nop': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x454bd0`

---

## Cluster #924: 1 functions (0.04%, cumul 78.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `push`

### Representative function: `0x454cf0` (223 B)

- End VA: `0x454dcf`
- Instructions: 64
- Top mnemonics: `{'mov': 17, 'push': 16, 'lea': 7, 'call': 5, 'add': 4, 'test': 3, 'jne': 3, 'sub': 2}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x454cf0`

---

## Cluster #925: 1 functions (0.04%, cumul 78.13%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x455320` (48 B)

- End VA: `0x455350`
- Instructions: 20
- Top mnemonics: `{'push': 4, 'mov': 4, 'add': 3, 'call': 3, 'pop': 2, 'int3': 2, 'jne': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x455320`

---

## Cluster #926: 1 functions (0.04%, cumul 78.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4553b0` (64 B)

- End VA: `0x4553f0`
- Instructions: 34
- Top mnemonics: `{'mov': 9, 'pop': 4, 'int3': 4, 'push': 2, 'test': 2, 'cmp': 2, 'ret': 2, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4553b0`

---

## Cluster #927: 1 functions (0.04%, cumul 78.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x455440` (320 B)

- End VA: `0x455580`
- Instructions: 115
- Top mnemonics: `{'push': 26, 'mov': 15, 'lea': 13, 'int3': 12, 'call': 10, 'pop': 8, 'add': 6, 'test': 5}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x455440`

---

## Cluster #928: 1 functions (0.04%, cumul 78.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x455580` (384 B)

- End VA: `0x455700`
- Instructions: 139
- Top mnemonics: `{'mov': 51, 'push': 15, 'int3': 12, 'call': 11, 'pop': 10, 'lea': 8, 'add': 7, 'test': 4}`
- Direct calls: 3
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x455580`

---

## Cluster #929: 1 functions (0.04%, cumul 78.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x455700` (336 B)

- End VA: `0x455850`
- Instructions: 140
- Top mnemonics: `{'mov': 51, 'cmp': 18, 'int3': 15, 'jl': 7, 'jg': 6, 'pop': 5, 'je': 5, 'push': 4}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x455700`

---

## Cluster #930: 1 functions (0.04%, cumul 78.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `movups, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x455850` (288 B)

- End VA: `0x455970`
- Instructions: 114
- Top mnemonics: `{'mov': 42, 'pop': 16, 'movups': 10, 'cmp': 10, 'push': 6, 'jl': 6, 'jg': 5, 'ret': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x455850`

---

## Cluster #931: 1 functions (0.04%, cumul 78.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x455970` (176 B)

- End VA: `0x455a20`
- Instructions: 81
- Top mnemonics: `{'mov': 28, 'int3': 14, 'pop': 8, 'cmp': 6, 'ret': 4, 'movups': 4, 'push': 3, 'jl': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x455970`

---

## Cluster #932: 1 functions (0.04%, cumul 78.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x457690` (192 B)

- End VA: `0x457750`
- Instructions: 94
- Top mnemonics: `{'push': 17, 'mov': 15, 'test': 9, 'int3': 9, 'pop': 8, 'add': 7, 'jne': 6, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x457690`

---

## Cluster #933: 1 functions (0.04%, cumul 78.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x457830` (128 B)

- End VA: `0x4578b0`
- Instructions: 64
- Top mnemonics: `{'mov': 12, 'int3': 12, 'pop': 8, 'push': 7, 'je': 6, 'test': 4, 'cmp': 4, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x457830`

---

## Cluster #934: 1 functions (0.04%, cumul 78.46%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x457e00` (800 B)

- End VA: `0x458120`
- Instructions: 256
- Top mnemonics: `{'mov': 54, 'push': 42, 'test': 26, 'je': 21, 'jne': 20, 'call': 19, 'add': 18, 'cmp': 17}`
- Direct calls: 15
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x457e00`

---

## Cluster #935: 1 functions (0.04%, cumul 78.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x458120` (144 B)

- End VA: `0x4581b0`
- Instructions: 59
- Top mnemonics: `{'push': 15, 'mov': 8, 'test': 5, 'int3': 5, 'call': 4, 'add': 4, 'jne': 4, 'pop': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x458120`

---

## Cluster #936: 1 functions (0.04%, cumul 78.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4581b0` (672 B)

- End VA: `0x458450`
- Instructions: 227
- Top mnemonics: `{'mov': 42, 'push': 34, 'test': 23, 'je': 17, 'call': 16, 'add': 14, 'pop': 12, 'jne': 11}`
- Direct calls: 14
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4581b0`

---

## Cluster #937: 1 functions (0.04%, cumul 78.57%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x458450` (592 B)

- End VA: `0x4586a0`
- Instructions: 175
- Top mnemonics: `{'mov': 40, 'cmp': 24, 'push': 20, 'pop': 16, 'je': 14, 'call': 13, 'jne': 10, 'add': 9}`
- Direct calls: 7
- Indirect calls: 6
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x458450`

---

## Cluster #938: 1 functions (0.04%, cumul 78.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `add`

### Representative function: `0x4586a0` (1605 B)

- End VA: `0x458ce5`
- Instructions: 410
- Top mnemonics: `{'push': 97, 'mov': 76, 'cmp': 43, 'call': 36, 'add': 34, 'jne': 33, 'je': 25, 'lea': 19}`
- Direct calls: 32
- Indirect calls: 4
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x4586a0`

---

## Cluster #939: 1 functions (0.04%, cumul 78.64%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> cmp -> je`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x458ce5` (2923 B)

- End VA: `0x459850`
- Instructions: 792
- Top mnemonics: `{'mov': 154, 'push': 147, 'cmp': 72, 'add': 69, 'call': 66, 'jne': 53, 'pop': 52, 'je': 46}`
- Direct calls: 58
- Indirect calls: 8
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x458ce5`

---

## Cluster #940: 1 functions (0.04%, cumul 78.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x4599b0` (224 B)

- End VA: `0x459a90`
- Instructions: 15
- Top mnemonics: `{'push': 2, 'mov': 2, 'movabs': 2, 'cmp': 2, 'add': 2, 'sub': 1, 'cld': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4599b0`

---

## Cluster #941: 1 functions (0.04%, cumul 78.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x459a90` (288 B)

- End VA: `0x459bb0`
- Instructions: 108
- Top mnemonics: `{'mov': 31, 'push': 18, 'int3': 10, 'call': 9, 'pop': 8, 'add': 6, 'lea': 5, 'cmp': 4}`
- Direct calls: 3
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x459a90`

---

## Cluster #942: 1 functions (0.04%, cumul 78.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x459c00` (176 B)

- End VA: `0x459cb0`
- Instructions: 58
- Top mnemonics: `{'mov': 25, 'pop': 7, 'ret': 7, 'test': 6, 'je': 6, 'int3': 3, 'and': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x459c00`

---

## Cluster #943: 1 functions (0.04%, cumul 78.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x459cb0` (310 B)

- End VA: `0x459de6`
- Instructions: 84
- Top mnemonics: `{'mov': 31, 'cmp': 13, 'je': 8, 'push': 4, 'sub': 4, 'jne': 4, 'jmp': 3, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x459cb0`

---

## Cluster #944: 1 functions (0.04%, cumul 78.83%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> jne -> push`
- **Top mnemonics**: `add, cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x459de6` (250 B)

- End VA: `0x459ee0`
- Instructions: 82
- Top mnemonics: `{'push': 13, 'add': 11, 'cmp': 9, 'mov': 8, 'pop': 8, 'int3': 7, 'jne': 6, 'call': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x459de6`

---

## Cluster #945: 1 functions (0.04%, cumul 78.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x459ee0` (656 B)

- End VA: `0x45a170`
- Instructions: 240
- Top mnemonics: `{'mov': 59, 'push': 36, 'pop': 36, 'test': 14, 'cmp': 12, 'add': 12, 'jne': 11, 'call': 11}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x459ee0`

---

## Cluster #946: 1 functions (0.04%, cumul 78.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x45a960` (704 B)

- End VA: `0x45ac20`
- Instructions: 214
- Top mnemonics: `{'mov': 44, 'push': 34, 'cmp': 20, 'call': 18, 'je': 16, 'pop': 16, 'add': 13, 'int3': 13}`
- Direct calls: 10
- Indirect calls: 8
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x45a960`

---

## Cluster #947: 1 functions (0.04%, cumul 78.94%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45ac20` (816 B)

- End VA: `0x45af50`
- Instructions: 291
- Top mnemonics: `{'mov': 53, 'push': 51, 'pop': 28, 'cmp': 18, 'call': 18, 'add': 17, 'movups': 15, 'jne': 14}`
- Direct calls: 18
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x45ac20`

---

## Cluster #948: 1 functions (0.04%, cumul 78.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45af50` (160 B)

- End VA: `0x45aff0`
- Instructions: 75
- Top mnemonics: `{'mov': 18, 'int3': 15, 'pop': 8, 'push': 7, 'xor': 4, 'jne': 4, 'test': 3, 'cmp': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45af50`

---

## Cluster #949: 1 functions (0.04%, cumul 79.01%)

- **Size bucket**: ?
- **Prologue**: `call -> add -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x45b1af` (660 B)

- End VA: `0x45b443`
- Instructions: 194
- Top mnemonics: `{'mov': 49, 'push': 32, 'call': 26, 'pop': 24, 'add': 16, 'jne': 8, 'cmp': 8, 'test': 7}`
- Direct calls: 22
- Indirect calls: 4
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x45b1af`

---

## Cluster #950: 1 functions (0.04%, cumul 79.05%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45b443` (333 B)

- End VA: `0x45b590`
- Instructions: 99
- Top mnemonics: `{'mov': 21, 'push': 17, 'call': 8, 'add': 8, 'cmp': 7, 'jne': 7, 'lea': 5, 'je': 4}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x45b443`

---

## Cluster #951: 1 functions (0.04%, cumul 79.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x45b590` (336 B)

- End VA: `0x45b6e0`
- Instructions: 111
- Top mnemonics: `{'mov': 26, 'int3': 14, 'push': 13, 'pop': 12, 'je': 9, 'call': 8, 'add': 7, 'cmp': 5}`
- Direct calls: 4
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45b590`

---

## Cluster #952: 1 functions (0.04%, cumul 79.12%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x45b6e0` (112 B)

- End VA: `0x45b750`
- Instructions: 48
- Top mnemonics: `{'mov': 11, 'pop': 8, 'push': 7, 'cmp': 4, 'je': 3, 'or': 2, 'jg': 2, 'jl': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45b6e0`

---

## Cluster #953: 1 functions (0.04%, cumul 79.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x45b750` (26 B)

- End VA: `0x45b76a`
- Instructions: 8
- Top mnemonics: `{'push': 4, 'mov': 2, 'cmp': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x45b750`

---

## Cluster #954: 1 functions (0.04%, cumul 79.19%)

- **Size bucket**: ?
- **Prologue**: `and -> mov -> call -> call`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45b76a` (54 B)

- End VA: `0x45b7a0`
- Instructions: 31
- Top mnemonics: `{'int3': 14, 'pop': 5, 'mov': 3, 'call': 2, 'ret': 2, 'and': 1, 'add': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x45b76a`

---

## Cluster #955: 1 functions (0.04%, cumul 79.23%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> and`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45b7a0` (48 B)

- End VA: `0x45b7d0`
- Instructions: 21
- Top mnemonics: `{'int3': 6, 'mov': 3, 'push': 2, 'and': 1, 'cmp': 1, 'je': 1, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x45b7a0`

---

## Cluster #956: 1 functions (0.04%, cumul 79.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45b9a0` (48 B)

- End VA: `0x45b9d0`
- Instructions: 20
- Top mnemonics: `{'mov': 5, 'push': 3, 'test': 2, 'jne': 2, 'pop': 2, 'ret': 2, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45b9a0`

---

## Cluster #957: 1 functions (0.04%, cumul 79.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> xor`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x45b9d0` (149 B)

- End VA: `0x45ba65`
- Instructions: 50
- Top mnemonics: `{'mov': 21, 'push': 9, 'cmp': 4, 'sub': 2, 'je': 2, 'test': 2, 'xor': 1, 'and': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45b9d0`

---

## Cluster #958: 1 functions (0.04%, cumul 79.34%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> add -> xor`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x45ba65` (1643 B)

- End VA: `0x45c0d0`
- Instructions: 534
- Top mnemonics: `{'mov': 104, 'push': 89, 'cmp': 54, 'jne': 40, 'pop': 40, 'add': 36, 'call': 32, 'je': 26}`
- Direct calls: 26
- Indirect calls: 6
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x45ba65`

---

## Cluster #959: 1 functions (0.04%, cumul 79.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `int3, lea, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45c0d0` (80 B)

- End VA: `0x45c120`
- Instructions: 36
- Top mnemonics: `{'push': 15, 'int3': 9, 'lea': 3, 'mov': 2, 'call': 2, 'sub': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45c0d0`

---

## Cluster #960: 1 functions (0.04%, cumul 79.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45c120` (864 B)

- End VA: `0x45c480`
- Instructions: 254
- Top mnemonics: `{'mov': 61, 'push': 38, 'cmp': 20, 'pop': 20, 'jne': 19, 'add': 18, 'call': 16, 'test': 11}`
- Direct calls: 14
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45c120`

---

## Cluster #961: 1 functions (0.04%, cumul 79.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> xor`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45c480` (48 B)

- End VA: `0x45c4b0`
- Instructions: 26
- Top mnemonics: `{'int3': 11, 'push': 5, 'mov': 3, 'xor': 1, 'cmp': 1, 'setne': 1, 'lea': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x45c480`

---

## Cluster #962: 1 functions (0.04%, cumul 79.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45c4b0` (96 B)

- End VA: `0x45c510`
- Instructions: 28
- Top mnemonics: `{'mov': 6, 'push': 5, 'jne': 3, 'int3': 3, 'call': 2, 'add': 2, 'test': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45c4b0`

---

## Cluster #963: 1 functions (0.04%, cumul 79.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movups -> push`
- **Top mnemonics**: `cmp, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45c6b0` (224 B)

- End VA: `0x45c790`
- Instructions: 66
- Top mnemonics: `{'mov': 14, 'movups': 12, 'cmp': 6, 'int3': 6, 'jl': 4, 'jg': 4, 'sub': 4, 'push': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45c6b0`

---

## Cluster #964: 1 functions (0.04%, cumul 79.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `retf`

### Representative function: `0x45c960` (304 B)

- End VA: `0x45ca90`
- Instructions: 106
- Top mnemonics: `{'mov': 23, 'pop': 15, 'add': 11, 'movups': 11, 'leave': 6, 'sub': 5, 'jmp': 5, 'ret': 5}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 10

### All 1 VAs in cluster:

`0x45c960`

---

## Cluster #965: 1 functions (0.04%, cumul 79.60%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45d7a0` (864 B)

- End VA: `0x45db00`
- Instructions: 268
- Top mnemonics: `{'mov': 63, 'cmp': 27, 'push': 22, 'je': 19, 'test': 16, 'pop': 15, 'xor': 14, 'call': 12}`
- Direct calls: 11
- Indirect calls: 1
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x45d7a0`

---

## Cluster #966: 1 functions (0.04%, cumul 79.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `test, xor`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45db00` (800 B)

- End VA: `0x45de20`
- Instructions: 247
- Top mnemonics: `{'mov': 60, 'test': 22, 'xor': 20, 'je': 18, 'cmp': 18, 'pop': 18, 'push': 17, 'call': 11}`
- Direct calls: 10
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45db00`

---

## Cluster #967: 1 functions (0.04%, cumul 79.67%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xorps`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45de50` (32 B)

- End VA: `0x45de70`
- Instructions: 21
- Top mnemonics: `{'int3': 14, 'mov': 2, 'push': 1, 'xorps': 1, 'movups': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45de50`

---

## Cluster #968: 1 functions (0.04%, cumul 79.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `int3, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45e110` (48 B)

- End VA: `0x45e140`
- Instructions: 29
- Top mnemonics: `{'int3': 15, 'mov': 4, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x45e110`

---

## Cluster #969: 1 functions (0.04%, cumul 79.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x45e1f0` (160 B)

- End VA: `0x45e290`
- Instructions: 52
- Top mnemonics: `{'mov': 15, 'int3': 10, 'push': 7, 'pop': 6, 'call': 3, 'jne': 2, 'add': 2, 'ret': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45e1f0`

---

## Cluster #970: 1 functions (0.04%, cumul 79.78%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x45ee40` (96 B)

- End VA: `0x45eea0`
- Instructions: 44
- Top mnemonics: `{'int3': 15, 'mov': 9, 'add': 9, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x45ee40`

---

## Cluster #971: 1 functions (0.04%, cumul 79.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `add`

### Representative function: `0x45eea0` (1456 B)

- End VA: `0x45f450`
- Instructions: 466
- Top mnemonics: `{'push': 115, 'mov': 90, 'call': 38, 'add': 35, 'movzx': 30, 'pop': 28, 'cmp': 20, 'lea': 18}`
- Direct calls: 38
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x45eea0`

---

## Cluster #972: 1 functions (0.04%, cumul 79.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x460070` (19 B)

- End VA: `0x460083`
- Instructions: 9
- Top mnemonics: `{'mov': 4, 'push': 1, 'cmp': 1, 'je': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 17
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x460070`

---

## Cluster #973: 1 functions (0.04%, cumul 79.89%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x460083` (208 B)

- End VA: `0x460153`
- Instructions: 50
- Top mnemonics: `{'add': 15, 'mov': 10, 'push': 4, 'movabs': 3, 'call': 2, 'pop': 2, 'sub': 1, 'test': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x460083`

---

## Cluster #974: 1 functions (0.04%, cumul 79.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x460153` (264 B)

- End VA: `0x46025b`
- Instructions: 71
- Top mnemonics: `{'add': 18, 'mov': 13, 'push': 9, 'pop': 6, 'call': 3, 'movabs': 3, 'nop': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x460153`

---

## Cluster #975: 1 functions (0.04%, cumul 79.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x46025b` (53 B)

- End VA: `0x460290`
- Instructions: 25
- Top mnemonics: `{'int3': 13, 'push': 5, 'call': 4, 'mov': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x46025b`

---

## Cluster #976: 1 functions (0.04%, cumul 80.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x460440` (48 B)

- End VA: `0x460470`
- Instructions: 29
- Top mnemonics: `{'int3': 12, 'mov': 4, 'cmp': 3, 'je': 2, 'push': 1, 'test': 1, 'add': 1, 'jb': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x460440`

---

## Cluster #977: 1 functions (0.04%, cumul 80.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x460470` (64 B)

- End VA: `0x4604b0`
- Instructions: 24
- Top mnemonics: `{'push': 5, 'mov': 3, 'call': 3, 'pop': 3, 'ret': 3, 'sub': 2, 'je': 2, 'add': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x460470`

---

## Cluster #978: 1 functions (0.04%, cumul 80.07%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4604b0` (192 B)

- End VA: `0x460570`
- Instructions: 85
- Top mnemonics: `{'mov': 17, 'int3': 12, 'pop': 8, 'test': 7, 'push': 6, 'je': 6, 'cmp': 5, 'xor': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4604b0`

---

## Cluster #979: 1 functions (0.04%, cumul 80.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x460570` (80 B)

- End VA: `0x4605c0`
- Instructions: 24
- Top mnemonics: `{'mov': 10, 'push': 4, 'cmp': 2, 'jne': 2, 'sub': 1, 'movabs': 1, 'cld': 1, 'xorps': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x460570`

---

## Cluster #980: 1 functions (0.04%, cumul 80.15%)

- **Size bucket**: ?
- **Prologue**: `movsx -> test -> je -> lea`
- **Top mnemonics**: `lea, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4605c0` (400 B)

- End VA: `0x460750`
- Instructions: 143
- Top mnemonics: `{'mov': 38, 'lea': 12, 'pop': 12, 'cmp': 10, 'jne': 9, 'test': 8, 'push': 6, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4605c0`

---

## Cluster #981: 1 functions (0.04%, cumul 80.18%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> lea -> push`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x460750` (64 B)

- End VA: `0x460790`
- Instructions: 32
- Top mnemonics: `{'int3': 11, 'mov': 5, 'movups': 4, 'push': 2, 'pop': 2, 'ret': 2, 'lea': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x460750`

---

## Cluster #982: 1 functions (0.04%, cumul 80.22%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4607f0` (1184 B)

- End VA: `0x460c90`
- Instructions: 390
- Top mnemonics: `{'mov': 106, 'cmp': 46, 'push': 31, 'jne': 25, 'lea': 22, 'call': 20, 'add': 19, 'pop': 12}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4607f0`

---

## Cluster #983: 1 functions (0.04%, cumul 80.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x460dc0` (304 B)

- End VA: `0x460ef0`
- Instructions: 125
- Top mnemonics: `{'mov': 35, 'int3': 15, 'add': 14, 'push': 9, 'imul': 9, 'sub': 7, 'adc': 6, 'sar': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x460dc0`

---

## Cluster #984: 1 functions (0.04%, cumul 80.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x461000` (160 B)

- End VA: `0x4610a0`
- Instructions: 39
- Top mnemonics: `{'push': 8, 'mov': 5, 'add': 5, 'call': 3, 'movups': 3, 'sub': 2, 'cmp': 2, 'jne': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x461000`

---

## Cluster #985: 1 functions (0.04%, cumul 80.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4616b0` (272 B)

- End VA: `0x4617c0`
- Instructions: 114
- Top mnemonics: `{'mov': 28, 'push': 17, 'pop': 15, 'call': 12, 'int3': 12, 'add': 7, 'lea': 5, 'ret': 4}`
- Direct calls: 2
- Indirect calls: 10
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4616b0`

---

## Cluster #986: 1 functions (0.04%, cumul 80.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x462780` (368 B)

- End VA: `0x4628f0`
- Instructions: 32
- Top mnemonics: `{'mov': 11, 'push': 7, 'pop': 3, 'movabs': 2, 'sub': 1, 'cld': 1, 'test': 1, 'jne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x462780`

---

## Cluster #987: 1 functions (0.04%, cumul 80.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `sub`

### Representative function: `0x462930` (240 B)

- End VA: `0x462a20`
- Instructions: 71
- Top mnemonics: `{'mov': 17, 'cmp': 10, 'pop': 8, 'push': 6, 'jmp': 5, 'jne': 3, 'je': 3, 'or': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x462930`

---

## Cluster #988: 1 functions (0.04%, cumul 80.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `jne, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x462a20` (3456 B)

- End VA: `0x4637a0`
- Instructions: 1361
- Top mnemonics: `{'mov': 292, 'jne': 187, 'test': 145, 'add': 97, 'cmp': 97, 'xor': 96, 'call': 51, 'lea': 51}`
- Direct calls: 51
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x462a20`

---

## Cluster #989: 1 functions (0.04%, cumul 80.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `add`

### Representative function: `0x4639c0` (2640 B)

- End VA: `0x464410`
- Instructions: 723
- Top mnemonics: `{'mov': 177, 'push': 169, 'call': 86, 'add': 49, 'pop': 45, 'cmp': 34, 'lea': 33, 'je': 31}`
- Direct calls: 51
- Indirect calls: 35
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x4639c0`

---

## Cluster #990: 1 functions (0.04%, cumul 80.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x464c80` (912 B)

- End VA: `0x465010`
- Instructions: 74
- Top mnemonics: `{'push': 17, 'mov': 16, 'add': 6, 'call': 6, 'test': 5, 'jne': 5, 'pop': 4, 'cmp': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x464c80`

---

## Cluster #991: 1 functions (0.04%, cumul 80.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x465010` (528 B)

- End VA: `0x465220`
- Instructions: 188
- Top mnemonics: `{'mov': 42, 'push': 26, 'pop': 24, 'cmp': 17, 'je': 10, 'add': 9, 'jne': 9, 'call': 9}`
- Direct calls: 8
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x465010`

---

## Cluster #992: 1 functions (0.04%, cumul 80.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> pop -> jmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465300` (176 B)

- End VA: `0x4653b0`
- Instructions: 89
- Top mnemonics: `{'int3': 19, 'mov': 17, 'push': 15, 'pop': 9, 'call': 7, 'add': 3, 'test': 3, 'je': 3}`
- Direct calls: 0
- Indirect calls: 7
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x465300`

---

## Cluster #993: 1 functions (0.04%, cumul 80.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movzx -> add`
- **Top mnemonics**: `add, int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4653b0` (144 B)

- End VA: `0x465440`
- Instructions: 73
- Top mnemonics: `{'add': 44, 'int3': 13, 'push': 2, 'mov': 2, 'movzx': 2, 'pop': 2, 'ret': 2, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4653b0`

---

## Cluster #994: 1 functions (0.04%, cumul 80.66%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4656d0` (80 B)

- End VA: `0x465720`
- Instructions: 30
- Top mnemonics: `{'mov': 9, 'push': 7, 'call': 6, 'add': 3, 'pop': 3, 'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4656d0`

---

## Cluster #995: 1 functions (0.04%, cumul 80.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465780` (272 B)

- End VA: `0x465890`
- Instructions: 108
- Top mnemonics: `{'mov': 34, 'pop': 12, 'push': 8, 'test': 6, 'jne': 6, 'cmp': 6, 'je': 5, 'call': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x465780`

---

## Cluster #996: 1 functions (0.04%, cumul 80.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465940` (448 B)

- End VA: `0x465b00`
- Instructions: 156
- Top mnemonics: `{'mov': 39, 'push': 24, 'add': 9, 'movsx': 9, 'call': 8, 'pop': 8, 'test': 7, 'movzx': 6}`
- Direct calls: 4
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x465940`

---

## Cluster #997: 1 functions (0.04%, cumul 80.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x465ce0` (1408 B)

- End VA: `0x466260`
- Instructions: 506
- Top mnemonics: `{'mov': 153, 'push': 56, 'test': 43, 'pop': 43, 'call': 31, 'je': 27, 'add': 24, 'jne': 21}`
- Direct calls: 21
- Indirect calls: 10
- IAT refs: []
- Callers: 19
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x465ce0`

---

## Cluster #998: 1 functions (0.04%, cumul 80.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `nop`

### Representative function: `0x46627f` (1665 B)

- End VA: `0x466900`
- Instructions: 571
- Top mnemonics: `{'mov': 160, 'push': 55, 'pop': 51, 'call': 50, 'add': 41, 'test': 40, 'jne': 31, 'jmp': 26}`
- Direct calls: 22
- Indirect calls: 28
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x46627f`

---

## Cluster #999: 1 functions (0.04%, cumul 80.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x466900` (176 B)

- End VA: `0x4669b0`
- Instructions: 86
- Top mnemonics: `{'mov': 16, 'int3': 14, 'cmp': 11, 'pop': 8, 'je': 7, 'push': 6, 'test': 4, 'sub': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x466900`

---

## Cluster #1000: 1 functions (0.04%, cumul 80.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, movups`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x466ad0` (80 B)

- End VA: `0x466b20`
- Instructions: 35
- Top mnemonics: `{'int3': 10, 'mov': 7, 'movups': 6, 'push': 4, 'call': 3, 'add': 2, 'pop': 2, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x466ad0`

---

## Cluster #1001: 1 functions (0.04%, cumul 80.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> movzx`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x466ba0` (64 B)

- End VA: `0x466be0`
- Instructions: 34
- Top mnemonics: `{'int3': 7, 'push': 5, 'pop': 4, 'call': 3, 'add': 3, 'test': 3, 'jne': 3, 'mov': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x466ba0`

---

## Cluster #1002: 1 functions (0.04%, cumul 80.95%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> cmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x466c60` (192 B)

- End VA: `0x466d20`
- Instructions: 86
- Top mnemonics: `{'mov': 21, 'int3': 15, 'push': 11, 'cmp': 6, 'add': 6, 'je': 4, 'jmp': 4, 'pop': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x466c60`

---

## Cluster #1003: 1 functions (0.04%, cumul 80.99%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x466d20` (512 B)

- End VA: `0x466f20`
- Instructions: 203
- Top mnemonics: `{'mov': 41, 'push': 30, 'add': 19, 'call': 18, 'je': 16, 'test': 15, 'cmp': 13, 'jne': 11}`
- Direct calls: 10
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x466d20`

---

## Cluster #1004: 1 functions (0.04%, cumul 81.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x467020` (50 B)

- End VA: `0x467052`
- Instructions: 19
- Top mnemonics: `{'push': 8, 'mov': 3, 'lea': 2, 'sub': 1, 'movabs': 1, 'cld': 1, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x467020`

---

## Cluster #1005: 1 functions (0.04%, cumul 81.06%)

- **Size bucket**: ?
- **Prologue**: `jne -> mov -> cmp -> je`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x467052` (302 B)

- End VA: `0x467180`
- Instructions: 125
- Top mnemonics: `{'mov': 24, 'pop': 16, 'push': 15, 'call': 11, 'add': 8, 'jne': 7, 'cmp': 7, 'lea': 7}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x467052`

---

## Cluster #1006: 1 functions (0.04%, cumul 81.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x467aa0` (32 B)

- End VA: `0x467ac0`
- Instructions: 14
- Top mnemonics: `{'mov': 2, 'cmp': 2, 'pop': 2, 'ret': 2, 'push': 1, 'ja': 1, 'je': 1, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x467aa0`

---

## Cluster #1007: 1 functions (0.04%, cumul 81.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> call`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x467c40` (1280 B)

- End VA: `0x468140`
- Instructions: 354
- Top mnemonics: `{'mov': 109, 'push': 39, 'je': 34, 'call': 33, 'test': 31, 'add': 25, 'cmp': 14, 'jne': 14}`
- Direct calls: 17
- Indirect calls: 16
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x467c40`

---

## Cluster #1008: 1 functions (0.04%, cumul 81.17%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x468140` (336 B)

- End VA: `0x468290`
- Instructions: 125
- Top mnemonics: `{'mov': 42, 'push': 17, 'test': 11, 'int3': 10, 'pop': 8, 'add': 7, 'call': 6, 'je': 5}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x468140`

---

## Cluster #1009: 1 functions (0.04%, cumul 81.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x468290` (448 B)

- End VA: `0x468450`
- Instructions: 147
- Top mnemonics: `{'mov': 39, 'push': 20, 'cmp': 15, 'pop': 12, 'jne': 11, 'call': 11, 'add': 9, 'test': 6}`
- Direct calls: 5
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468290`

---

## Cluster #1010: 1 functions (0.04%, cumul 81.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4685a0` (640 B)

- End VA: `0x468820`
- Instructions: 204
- Top mnemonics: `{'mov': 70, 'push': 29, 'pop': 16, 'call': 15, 'int3': 14, 'add': 10, 'cmp': 9, 'je': 7}`
- Direct calls: 5
- Indirect calls: 10
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4685a0`

---

## Cluster #1011: 1 functions (0.04%, cumul 81.28%)

- **Size bucket**: ?
- **Prologue**: `test -> jne -> vmovq -> vcvttpd2qq`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x468850` (72 B)

- End VA: `0x468898`
- Instructions: 21
- Top mnemonics: `{'mov': 4, 'ret': 2, 'test': 1, 'jne': 1, 'vmovq': 1, 'vcvttpd2qq': 1, 'vmovd': 1, 'vpextrd': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468850`

---

## Cluster #1012: 1 functions (0.04%, cumul 81.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> bts -> shr -> and`
- **Top mnemonics**: `je, neg`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x468898` (104 B)

- End VA: `0x468900`
- Instructions: 37
- Top mnemonics: `{'ret': 4, 'neg': 3, 'je': 3, 'mov': 2, 'shr': 2, 'xor': 2, 'shrd': 2, 'cvttss2si': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468898`

---

## Cluster #1013: 1 functions (0.04%, cumul 81.36%)

- **Size bucket**: ?
- **Prologue**: `test -> jne -> vmovd -> vpinsrd`
- **Top mnemonics**: `int3, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x468900` (80 B)

- End VA: `0x468950`
- Instructions: 29
- Top mnemonics: `{'int3': 14, 'test': 2, 'ret': 2, 'jne': 1, 'vmovd': 1, 'vpinsrd': 1, 'vcvtqq2pd': 1, 'movd': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 13

### All 1 VAs in cluster:

`0x468900`

---

## Cluster #1014: 1 functions (0.04%, cumul 81.39%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, or, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x468950` (160 B)

- End VA: `0x4689f0`
- Instructions: 70
- Top mnemonics: `{'or': 14, 'pop': 10, 'int3': 10, 'mov': 9, 'jne': 5, 'ret': 5, 'cmp': 3, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468950`

---

## Cluster #1015: 1 functions (0.04%, cumul 81.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4689f0` (80 B)

- End VA: `0x468a40`
- Instructions: 37
- Top mnemonics: `{'int3': 11, 'push': 7, 'mov': 3, 'call': 3, 'pop': 3, 'ret': 3, 'sub': 2, 'je': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4689f0`

---

## Cluster #1016: 1 functions (0.04%, cumul 81.47%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x468ae0` (624 B)

- End VA: `0x468d50`
- Instructions: 242
- Top mnemonics: `{'mov': 61, 'cmp': 25, 'lea': 18, 'int3': 14, 'push': 11, 'sub': 10, 'je': 10, 'add': 9}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468ae0`

---

## Cluster #1017: 1 functions (0.04%, cumul 81.50%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x468da0` (352 B)

- End VA: `0x468f00`
- Instructions: 121
- Top mnemonics: `{'mov': 26, 'push': 17, 'pop': 12, 'test': 11, 'call': 10, 'lea': 7, 'je': 7, 'add': 7}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468da0`

---

## Cluster #1018: 1 functions (0.04%, cumul 81.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x468f00` (662 B)

- End VA: `0x469196`
- Instructions: 139
- Top mnemonics: `{'mov': 43, 'test': 14, 'je': 14, 'cmp': 9, 'jne': 9, 'push': 8, 'call': 7, 'add': 6}`
- Direct calls: 1
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x468f00`

---

## Cluster #1019: 1 functions (0.04%, cumul 81.58%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x469196` (1258 B)

- End VA: `0x469680`
- Instructions: 216
- Top mnemonics: `{'mov': 73, 'call': 35, 'push': 33, 'add': 17, 'test': 12, 'lea': 10, 'jne': 8, 'pop': 8}`
- Direct calls: 11
- Indirect calls: 24
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x469196`

---

## Cluster #1020: 1 functions (0.04%, cumul 81.61%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `movabs`

### Representative function: `0x469680` (160 B)

- End VA: `0x469720`
- Instructions: 18
- Top mnemonics: `{'mov': 7, 'push': 5, 'call': 2, 'add': 1, 'test': 1, 'je': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x469680`

---

## Cluster #1021: 1 functions (0.04%, cumul 81.65%)

- **Size bucket**: ?
- **Prologue**: `cmp -> push -> jne -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4698e0` (160 B)

- End VA: `0x469980`
- Instructions: 57
- Top mnemonics: `{'int3': 19, 'push': 9, 'mov': 7, 'call': 6, 'movabs': 3, 'ret': 3, 'test': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 4
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4698e0`

---

## Cluster #1022: 1 functions (0.04%, cumul 81.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> xorps`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x469980` (416 B)

- End VA: `0x469b20`
- Instructions: 144
- Top mnemonics: `{'mov': 40, 'push': 22, 'call': 20, 'add': 17, 'test': 9, 'pop': 8, 'je': 5, 'sub': 4}`
- Direct calls: 8
- Indirect calls: 12
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x469980`

---

## Cluster #1023: 1 functions (0.04%, cumul 81.72%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x469b90` (96 B)

- End VA: `0x469bf0`
- Instructions: 35
- Top mnemonics: `{'mov': 9, 'pop': 7, 'ret': 7, 'int3': 3, 'wait': 2, 'add': 2, 'push': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x469b90`

---

## Cluster #1024: 1 functions (0.04%, cumul 81.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x469c20` (1104 B)

- End VA: `0x46a070`
- Instructions: 345
- Top mnemonics: `{'mov': 112, 'push': 33, 'pop': 32, 'cmp': 26, 'add': 20, 'jne': 17, 'je': 15, 'jmp': 14}`
- Direct calls: 9
- Indirect calls: 4
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x469c20`

---

## Cluster #1025: 1 functions (0.04%, cumul 81.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> or -> jne`
- **Top mnemonics**: `mul, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x46a070` (178 B)

- End VA: `0x46a122`
- Instructions: 67
- Top mnemonics: `{'mov': 22, 'push': 4, 'mul': 4, 'div': 3, 'sub': 3, 'sbb': 3, 'or': 2, 'jne': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x46a070`

---

## Cluster #1026: 1 functions (0.04%, cumul 81.83%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> or -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `add`

### Representative function: `0x46a127` (794 B)

- End VA: `0x46a441`
- Instructions: 202
- Top mnemonics: `{'mov': 63, 'add': 16, 'push': 15, 'cmp': 14, 'xor': 12, 'pop': 10, 'or': 9, 'je': 9}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46a127`

---

## Cluster #1027: 1 functions (0.04%, cumul 81.87%)

- **Size bucket**: ?
- **Prologue**: `xor -> cmp -> setne -> ret`
- **Top mnemonics**: `cmp, setne, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a441` (12 B)

- End VA: `0x46a44d`
- Instructions: 4
- Top mnemonics: `{'xor': 1, 'cmp': 1, 'setne': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x46a441`

---

## Cluster #1028: 1 functions (0.04%, cumul 81.90%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> test -> je`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `cmp`

### Representative function: `0x46a458` (59 B)

- End VA: `0x46a493`
- Instructions: 17
- Top mnemonics: `{'cmp': 5, 'mov': 3, 'jne': 3, 'push': 1, 'call': 1, 'test': 1, 'je': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46a458`

---

## Cluster #1029: 1 functions (0.04%, cumul 81.94%)

- **Size bucket**: ?
- **Prologue**: `setne -> ret -> xor -> ret`
- **Top mnemonics**: `setne, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a493` (7 B)

- End VA: `0x46a49a`
- Instructions: 4
- Top mnemonics: `{'ret': 2, 'setne': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x46a493`

---

## Cluster #1030: 1 functions (0.04%, cumul 81.98%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x46a620` (69 B)

- End VA: `0x46a665`
- Instructions: 10
- Top mnemonics: `{'push': 5, 'mov': 2, 'lea': 1, 'sub': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 64

### All 1 VAs in cluster:

`0x46a620`

---

## Cluster #1031: 1 functions (0.04%, cumul 82.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x46a665` (21 B)

- End VA: `0x46a67a`
- Instructions: 8
- Top mnemonics: `{'push': 4, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x46a665`

---

## Cluster #1032: 1 functions (0.04%, cumul 82.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x46a6a4` (151 B)

- End VA: `0x46a73b`
- Instructions: 45
- Top mnemonics: `{'mov': 11, 'push': 7, 'int3': 5, 'call': 4, 'pop': 3, 'cmp': 2, 'je': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46a6a4`

---

## Cluster #1033: 1 functions (0.04%, cumul 82.09%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> lea -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `lea`

### Representative function: `0x46a73b` (51 B)

- End VA: `0x46a76e`
- Instructions: 13
- Top mnemonics: `{'push': 5, 'mov': 3, 'lea': 2, 'sub': 1, 'movabs': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 117

### All 1 VAs in cluster:

`0x46a73b`

---

## Cluster #1034: 1 functions (0.04%, cumul 82.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> pop -> pop`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a7da` (20 B)

- End VA: `0x46a7ee`
- Instructions: 11
- Top mnemonics: `{'pop': 6, 'mov': 3, 'push': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 111

### All 1 VAs in cluster:

`0x46a7da`

---

## Cluster #1035: 1 functions (0.04%, cumul 82.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> call -> jmp`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x46a7ee` (15 B)

- End VA: `0x46a7fd`
- Instructions: 4
- Top mnemonics: `{'mov': 1, 'xor': 1, 'call': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 71
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x46a7ee`

---

## Cluster #1036: 1 functions (0.04%, cumul 82.20%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xor`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a8e9` (40 B)

- End VA: `0x46a911`
- Instructions: 17
- Top mnemonics: `{'mov': 4, 'push': 2, 'xor': 2, 'cmp': 2, 'pop': 2, 'jbe': 1, 'movzx': 1, 'imul': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x46a8e9`

---

## Cluster #1037: 1 functions (0.04%, cumul 82.23%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> test`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46a911` (42 B)

- End VA: `0x46a93b`
- Instructions: 20
- Top mnemonics: `{'mov': 6, 'push': 2, 'pop': 2, 'test': 1, 'je': 1, 'movzx': 1, 'shl': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x46a911`

---

## Cluster #1038: 1 functions (0.04%, cumul 82.27%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x46a93b` (33 B)

- End VA: `0x46a95c`
- Instructions: 15
- Top mnemonics: `{'mov': 4, 'push': 3, 'call': 2, 'pop': 2, 'cmp': 1, 'jb': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46a93b`

---

## Cluster #1039: 1 functions (0.04%, cumul 82.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x46a95c` (32 B)

- End VA: `0x46a97c`
- Instructions: 13
- Top mnemonics: `{'push': 2, 'mov': 2, 'call': 2, 'pop': 2, 'cmp': 1, 'ja': 1, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x46a95c`

---

## Cluster #1040: 1 functions (0.04%, cumul 82.34%)

- **Size bucket**: ?
- **Prologue**: `push -> xor -> mov -> stosd`
- **Top mnemonics**: `stosd, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46aa26` (32 B)

- End VA: `0x46aa46`
- Instructions: 14
- Top mnemonics: `{'mov': 5, 'stosd': 4, 'xor': 2, 'push': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x46aa26`

---

## Cluster #1041: 1 functions (0.04%, cumul 82.38%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46ab32` (111 B)

- End VA: `0x46aba1`
- Instructions: 48
- Top mnemonics: `{'push': 14, 'mov': 13, 'lea': 5, 'call': 3, 'pop': 3, 'cmp': 2, 'sub': 1, 'ja': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x46ab32`

---

## Cluster #1042: 1 functions (0.04%, cumul 82.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46b836` (277 B)

- End VA: `0x46b94b`
- Instructions: 103
- Top mnemonics: `{'mov': 26, 'push': 15, 'lea': 9, 'pop': 8, 'call': 7, 'cmp': 6, 'add': 5, 'xor': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x46b836`

---

## Cluster #1043: 1 functions (0.04%, cumul 82.45%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46b94b` (51 B)

- End VA: `0x46b97e`
- Instructions: 20
- Top mnemonics: `{'push': 6, 'mov': 3, 'lea': 3, 'sub': 1, 'xor': 1, 'xorps': 1, 'movlpd': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x46b94b`

---

## Cluster #1044: 1 functions (0.04%, cumul 82.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x46b97e` (168 B)

- End VA: `0x46ba26`
- Instructions: 73
- Top mnemonics: `{'push': 16, 'mov': 11, 'test': 6, 'lea': 5, 'add': 5, 'pop': 5, 'sub': 4, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 10

### All 1 VAs in cluster:

`0x46b97e`

---

## Cluster #1045: 1 functions (0.04%, cumul 82.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46bdda` (57 B)

- End VA: `0x46be13`
- Instructions: 31
- Top mnemonics: `{'push': 7, 'pop': 6, 'mov': 4, 'lea': 4, 'movsd': 4, 'call': 2, 'sub': 1, 'rep movsd': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x46bdda`

---

## Cluster #1046: 1 functions (0.04%, cumul 82.56%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `pop`

### Representative function: `0x46be86` (24 B)

- End VA: `0x46be9e`
- Instructions: 8
- Top mnemonics: `{'push': 2, 'mov': 2, 'cmp': 1, 'je': 1, 'call': 1, 'pop': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x46be86`

---

## Cluster #1047: 1 functions (0.04%, cumul 82.60%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> mov`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x46be9e` (369 B)

- End VA: `0x46c00f`
- Instructions: 191
- Top mnemonics: `{'int3': 38, 'push': 37, 'pop': 30, 'mov': 29, 'call': 11, 'ret': 9, 'cmp': 8, 'lea': 6}`
- Direct calls: 7
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x46be9e`

---

## Cluster #1048: 1 functions (0.04%, cumul 82.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46c00f` (132 B)

- End VA: `0x46c093`
- Instructions: 64
- Top mnemonics: `{'int3': 13, 'push': 12, 'mov': 11, 'lea': 5, 'pop': 5, 'call': 2, 'jmp': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46c00f`

---

## Cluster #1049: 1 functions (0.04%, cumul 82.67%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46c093` (191 B)

- End VA: `0x46c152`
- Instructions: 89
- Top mnemonics: `{'int3': 18, 'push': 16, 'mov': 14, 'pop': 9, 'call': 5, 'lea': 3, 'movzx': 3, 'cmp': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x46c093`

---

## Cluster #1050: 1 functions (0.04%, cumul 82.71%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46c22f` (611 B)

- End VA: `0x46c492`
- Instructions: 226
- Top mnemonics: `{'mov': 56, 'push': 39, 'lea': 24, 'call': 17, 'int3': 15, 'pop': 13, 'cmp': 13, 'add': 8}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x46c22f`

---

## Cluster #1051: 1 functions (0.04%, cumul 82.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `cmp, ja`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x46fd9f` (65 B)

- End VA: `0x46fde0`
- Instructions: 23
- Top mnemonics: `{'mov': 7, 'cmp': 4, 'ja': 3, 'lea': 2, 'push': 1, 'jne': 1, 'imul': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x46fd9f`

---

## Cluster #1052: 1 functions (0.04%, cumul 82.78%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> int3`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4745a7` (11 B)

- End VA: `0x4745b2`
- Instructions: 3
- Top mnemonics: `{'push': 1, 'call': 1, 'int3': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4745a7`

---

## Cluster #1053: 1 functions (0.04%, cumul 82.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `push, stosd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x47465d` (53 B)

- End VA: `0x474692`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'push': 5, 'stosd': 4, 'pop': 3, 'xor': 1, 'call': 1, 'ret': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x47465d`

---

## Cluster #1054: 1 functions (0.04%, cumul 82.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x475e45` (569 B)

- End VA: `0x47607e`
- Instructions: 208
- Top mnemonics: `{'mov': 68, 'push': 24, 'call': 24, 'cmp': 22, 'lea': 10, 'jne': 9, 'jmp': 5, 'movzx': 5}`
- Direct calls: 16
- Indirect calls: 8
- IAT refs: []
- Callers: 14

### All 1 VAs in cluster:

`0x475e45`

---

## Cluster #1055: 1 functions (0.04%, cumul 82.89%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4762b4` (47 B)

- End VA: `0x4762e3`
- Instructions: 21
- Top mnemonics: `{'push': 5, 'mov': 4, 'sub': 2, 'sar': 2, 'pop': 2, 'cmp': 1, 'jg': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4762b4`

---

## Cluster #1056: 1 functions (0.04%, cumul 82.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4762e3` (71 B)

- End VA: `0x47632a`
- Instructions: 30
- Top mnemonics: `{'cmp': 5, 'mov': 3, 'jmp': 3, 'push': 2, 'movzx': 2, 'add': 2, 'xor': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4762e3`

---

## Cluster #1057: 1 functions (0.04%, cumul 82.97%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `lea`

### Representative function: `0x476b31` (2587 B)

- End VA: `0x47754c`
- Instructions: 774
- Top mnemonics: `{'mov': 238, 'cmp': 88, 'call': 75, 'jne': 57, 'push': 56, 'test': 49, 'je': 35, 'pop': 26}`
- Direct calls: 71
- Indirect calls: 4
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x476b31`

---

## Cluster #1058: 1 functions (0.04%, cumul 83.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x478c37` (136 B)

- End VA: `0x478cbf`
- Instructions: 57
- Top mnemonics: `{'mov': 16, 'push': 15, 'call': 6, 'pop': 5, 'lea': 3, 'add': 3, 'cmp': 2, 'ja': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x478c37`

---

## Cluster #1059: 1 functions (0.04%, cumul 83.04%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x478e18` (83 B)

- End VA: `0x478e6b`
- Instructions: 36
- Top mnemonics: `{'push': 13, 'mov': 7, 'lea': 4, 'pop': 4, 'add': 3, 'call': 3, 'sub': 1, 'ret': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x478e18`

---

## Cluster #1060: 1 functions (0.04%, cumul 83.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x478fcb` (63 B)

- End VA: `0x47900a`
- Instructions: 28
- Top mnemonics: `{'push': 10, 'mov': 5, 'lea': 4, 'pop': 4, 'call': 2, 'add': 1, 'xor': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x478fcb`

---

## Cluster #1061: 1 functions (0.04%, cumul 83.11%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x479452` (288 B)

- End VA: `0x479572`
- Instructions: 118
- Top mnemonics: `{'mov': 28, 'push': 26, 'call': 10, 'int3': 10, 'pop': 8, 'ret': 5, 'add': 4, 'test': 4}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x479452`

---

## Cluster #1062: 1 functions (0.04%, cumul 83.15%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x479930` (1935 B)

- End VA: `0x47a0bf`
- Instructions: 507
- Top mnemonics: `{'mov': 178, 'call': 59, 'push': 40, 'cmp': 40, 'lea': 36, 'je': 20, 'jne': 20, 'test': 16}`
- Direct calls: 49
- Indirect calls: 10
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x479930`

---

## Cluster #1063: 1 functions (0.04%, cumul 83.19%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> mov -> mov`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `mov`

### Representative function: `0x47a0bf` (435 B)

- End VA: `0x47a272`
- Instructions: 112
- Top mnemonics: `{'mov': 44, 'call': 14, 'lea': 12, 'push': 9, 'cmp': 7, 'or': 5, 'pop': 5, 'je': 3}`
- Direct calls: 8
- Indirect calls: 6
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x47a0bf`

---

## Cluster #1064: 1 functions (0.04%, cumul 83.22%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> mov -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x47a272` (961 B)

- End VA: `0x47a633`
- Instructions: 270
- Top mnemonics: `{'mov': 87, 'cmp': 32, 'call': 30, 'push': 19, 'lea': 19, 'jne': 17, 'je': 13, 'test': 11}`
- Direct calls: 24
- Indirect calls: 6
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x47a272`

---

## Cluster #1065: 1 functions (0.04%, cumul 83.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x47a9df` (326 B)

- End VA: `0x47ab25`
- Instructions: 105
- Top mnemonics: `{'mov': 31, 'lea': 12, 'push': 11, 'call': 11, 'cmp': 10, 'xor': 4, 'sub': 4, 'stosd': 4}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x47a9df`

---

## Cluster #1066: 1 functions (0.04%, cumul 83.30%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x47ac28` (1065 B)

- End VA: `0x47b051`
- Instructions: 341
- Top mnemonics: `{'mov': 79, 'push': 69, 'lea': 35, 'call': 28, 'cmp': 23, 'sub': 15, 'jmp': 13, 'add': 13}`
- Direct calls: 26
- Indirect calls: 2
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x47ac28`

---

## Cluster #1067: 1 functions (0.04%, cumul 83.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47c3aa` (600 B)

- End VA: `0x47c602`
- Instructions: 237
- Top mnemonics: `{'mov': 58, 'push': 39, 'int3': 28, 'call': 17, 'lea': 16, 'cmp': 14, 'add': 14, 'pop': 13}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x47c3aa`

---

## Cluster #1068: 1 functions (0.04%, cumul 83.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x47c6c6` (556 B)

- End VA: `0x47c8f2`
- Instructions: 199
- Top mnemonics: `{'mov': 68, 'cmp': 22, 'push': 21, 'call': 21, 'lea': 10, 'jne': 10, 'test': 5, 'jmp': 5}`
- Direct calls: 15
- Indirect calls: 6
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x47c6c6`

---

## Cluster #1069: 1 functions (0.04%, cumul 83.41%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47c9a2` (179 B)

- End VA: `0x47ca55`
- Instructions: 71
- Top mnemonics: `{'mov': 13, 'cmp': 11, 'push': 10, 'jne': 6, 'jmp': 4, 'pop': 4, 'call': 3, 'test': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x47c9a2`

---

## Cluster #1070: 1 functions (0.04%, cumul 83.44%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47ca55` (372 B)

- End VA: `0x47cbc9`
- Instructions: 149
- Top mnemonics: `{'mov': 38, 'cmp': 17, 'je': 14, 'push': 12, 'test': 10, 'jmp': 8, 'pop': 8, 'jne': 7}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 10

### All 1 VAs in cluster:

`0x47ca55`

---

## Cluster #1071: 1 functions (0.04%, cumul 83.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47cbc9` (224 B)

- End VA: `0x47cca9`
- Instructions: 88
- Top mnemonics: `{'mov': 22, 'cmp': 12, 'push': 9, 'jne': 7, 'jmp': 5, 'pop': 4, 'call': 3, 'je': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x47cbc9`

---

## Cluster #1072: 1 functions (0.04%, cumul 83.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47cca9` (514 B)

- End VA: `0x47ceab`
- Instructions: 200
- Top mnemonics: `{'mov': 56, 'push': 24, 'cmp': 19, 'je': 15, 'test': 11, 'jmp': 10, 'pop': 9, 'jne': 9}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x47cca9`

---

## Cluster #1073: 1 functions (0.04%, cumul 83.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> sub`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x47d099` (103 B)

- End VA: `0x47d100`
- Instructions: 50
- Top mnemonics: `{'int3': 26, 'push': 7, 'call': 3, 'mov': 2, 'pop': 2, 'ret': 2, 'test': 1, 'je': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x47d099`

---

## Cluster #1074: 1 functions (0.04%, cumul 83.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> or -> jne`
- **Top mnemonics**: `div, sbb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47d100` (117 B)

- End VA: `0x47d175`
- Instructions: 44
- Top mnemonics: `{'mov': 10, 'div': 3, 'sbb': 3, 'or': 2, 'jne': 2, 'xor': 2, 'shr': 2, 'rcr': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47d100`

---

## Cluster #1075: 1 functions (0.04%, cumul 83.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x47d175` (75 B)

- End VA: `0x47d1c0`
- Instructions: 43
- Top mnemonics: `{'int3': 14, 'push': 13, 'pop': 4, 'mov': 3, 'call': 2, 'test': 1, 'jle': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x47d175`

---

## Cluster #1076: 1 functions (0.04%, cumul 83.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> xor`
- **Top mnemonics**: `neg, sbb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47d1c0` (224 B)

- End VA: `0x47d2a0`
- Instructions: 86
- Top mnemonics: `{'mov': 28, 'neg': 8, 'sbb': 6, 'xor': 4, 'or': 4, 'mul': 4, 'push': 3, 'jne': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x47d1c0`

---

## Cluster #1077: 1 functions (0.04%, cumul 83.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> or -> mov`
- **Top mnemonics**: `int3, mul`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47d2a0` (64 B)

- End VA: `0x47d2e0`
- Instructions: 31
- Top mnemonics: `{'int3': 12, 'mov': 7, 'mul': 4, 'ret': 2, 'add': 2, 'or': 1, 'jne': 1, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 19

### All 1 VAs in cluster:

`0x47d2a0`

---

## Cluster #1078: 1 functions (0.04%, cumul 83.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x47d2e0` (944 B)

- End VA: `0x47d690`
- Instructions: 289
- Top mnemonics: `{'push': 69, 'mov': 51, 'call': 31, 'pop': 28, 'add': 26, 'lea': 13, 'cmp': 11, 'jne': 10}`
- Direct calls: 29
- Indirect calls: 2
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x47d2e0`

---

## Cluster #1079: 1 functions (0.04%, cumul 83.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47d6b0` (480 B)

- End VA: `0x47d890`
- Instructions: 204
- Top mnemonics: `{'mov': 44, 'push': 31, 'int3': 28, 'pop': 22, 'add': 16, 'cmp': 9, 'call': 9, 'ret': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47d6b0`

---

## Cluster #1080: 1 functions (0.04%, cumul 83.81%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47de10` (112 B)

- End VA: `0x47de80`
- Instructions: 65
- Top mnemonics: `{'int3': 14, 'pop': 12, 'mov': 11, 'cmp': 5, 'push': 4, 'jb': 3, 'ret': 3, 'lea': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x47de10`

---

## Cluster #1081: 1 functions (0.04%, cumul 83.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `int3, movzx, shl`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47dea0` (48 B)

- End VA: `0x47ded0`
- Instructions: 23
- Top mnemonics: `{'int3': 7, 'movzx': 4, 'shl': 3, 'or': 3, 'mov': 2, 'push': 1, 'add': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47dea0`

---

## Cluster #1082: 1 functions (0.04%, cumul 83.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x47ded0` (48 B)

- End VA: `0x47df00`
- Instructions: 19
- Top mnemonics: `{'mov': 8, 'push': 2, 'lea': 2, 'pop': 2, 'cmp': 1, 'jge': 1, 'inc': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47ded0`

---

## Cluster #1083: 1 functions (0.04%, cumul 83.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47df00` (64 B)

- End VA: `0x47df40`
- Instructions: 33
- Top mnemonics: `{'int3': 14, 'mov': 6, 'push': 2, 'lea': 2, 'movups': 2, 'pop': 2, 'cmp': 1, 'jge': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47df00`

---

## Cluster #1084: 1 functions (0.04%, cumul 83.96%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47dff0` (272 B)

- End VA: `0x47e100`
- Instructions: 112
- Top mnemonics: `{'mov': 28, 'pop': 20, 'push': 10, 'jne': 7, 'cmp': 6, 'lea': 6, 'test': 6, 'ret': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47dff0`

---

## Cluster #1085: 1 functions (0.04%, cumul 83.99%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movzx -> sub`
- **Top mnemonics**: `int3, je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47e100` (128 B)

- End VA: `0x47e180`
- Instructions: 56
- Top mnemonics: `{'push': 11, 'int3': 11, 'je': 5, 'pop': 4, 'ret': 4, 'sub': 3, 'jne': 3, 'call': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47e100`

---

## Cluster #1086: 1 functions (0.04%, cumul 84.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `cmp`

### Representative function: `0x47e1b0` (709 B)

- End VA: `0x47e475`
- Instructions: 254
- Top mnemonics: `{'mov': 44, 'push': 42, 'add': 27, 'cmp': 23, 'pop': 23, 'test': 15, 'call': 15, 'jne': 13}`
- Direct calls: 15
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47e1b0`

---

## Cluster #1087: 1 functions (0.04%, cumul 84.07%)

- **Size bucket**: ?
- **Prologue**: `adc -> or -> pop -> mov`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47e475` (43 B)

- End VA: `0x47e4a0`
- Instructions: 28
- Top mnemonics: `{'pop': 11, 'int3': 6, 'mov': 5, 'ret': 3, 'adc': 1, 'or': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x47e475`

---

## Cluster #1088: 1 functions (0.04%, cumul 84.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x47e840` (640 B)

- End VA: `0x47eac0`
- Instructions: 241
- Top mnemonics: `{'push': 51, 'mov': 50, 'test': 31, 'add': 20, 'call': 19, 'jne': 19, 'je': 16, 'pop': 7}`
- Direct calls: 19
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47e840`

---

## Cluster #1089: 1 functions (0.04%, cumul 84.14%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `movabs`

### Representative function: `0x47eb90` (344 B)

- End VA: `0x47ece8`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'push': 6, 'call': 3, 'pop': 3, 'add': 2, 'movabs': 2, 'sub': 1, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47eb90`

---

## Cluster #1090: 1 functions (0.04%, cumul 84.18%)

- **Size bucket**: ?
- **Prologue**: `fadd -> add -> add -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x47ece8` (184 B)

- End VA: `0x47eda0`
- Instructions: 68
- Top mnemonics: `{'push': 15, 'mov': 9, 'pop': 9, 'call': 5, 'je': 5, 'int3': 5, 'cmp': 4, 'add': 3}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x47ece8`

---

## Cluster #1091: 1 functions (0.04%, cumul 84.21%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x47ee20` (352 B)

- End VA: `0x47ef80`
- Instructions: 35
- Top mnemonics: `{'mov': 16, 'push': 8, 'lea': 3, 'movabs': 2, 'sub': 1, 'cld': 1, 'call': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47ee20`

---

## Cluster #1092: 1 functions (0.04%, cumul 84.25%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `movabs`

### Representative function: `0x47f0c0` (1152 B)

- End VA: `0x47f540`
- Instructions: 75
- Top mnemonics: `{'mov': 24, 'push': 10, 'pop': 8, 'call': 6, 'cmp': 4, 'movabs': 3, 'xor': 3, 'je': 3}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47f0c0`

---

## Cluster #1093: 1 functions (0.04%, cumul 84.29%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x47f540` (96 B)

- End VA: `0x47f5a0`
- Instructions: 50
- Top mnemonics: `{'int3': 13, 'push': 9, 'mov': 8, 'pop': 6, 'call': 3, 'add': 2, 'test': 2, 'je': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47f540`

---

## Cluster #1094: 1 functions (0.04%, cumul 84.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `movabs`

### Representative function: `0x47f680` (2938 B)

- End VA: `0x4801fa`
- Instructions: 146
- Top mnemonics: `{'mov': 53, 'push': 27, 'call': 13, 'lea': 10, 'add': 10, 'test': 8, 'sub': 4, 'jne': 4}`
- Direct calls: 5
- Indirect calls: 8
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x47f680`

---

## Cluster #1095: 1 functions (0.04%, cumul 84.36%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> add -> in`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `movabs`

### Representative function: `0x4801fa` (582 B)

- End VA: `0x480440`
- Instructions: 22
- Top mnemonics: `{'add': 5, 'push': 4, 'mov': 3, 'call': 3, 'movabs': 2, 'test': 2, 'je': 2, 'in': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4801fa`

---

## Cluster #1096: 1 functions (0.04%, cumul 84.40%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4804d0` (945 B)

- End VA: `0x480881`
- Instructions: 38
- Top mnemonics: `{'mov': 15, 'push': 7, 'cmp': 3, 'movabs': 2, 'lea': 2, 'sub': 1, 'cld': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4804d0`

---

## Cluster #1097: 1 functions (0.04%, cumul 84.43%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `push`

### Representative function: `0x480940` (451 B)

- End VA: `0x480b03`
- Instructions: 134
- Top mnemonics: `{'push': 45, 'mov': 25, 'call': 18, 'lea': 9, 'add': 7, 'test': 4, 'jne': 4, 'pop': 4}`
- Direct calls: 9
- Indirect calls: 9
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x480940`

---

## Cluster #1098: 1 functions (0.04%, cumul 84.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> call -> add`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x480d8c` (452 B)

- End VA: `0x480f50`
- Instructions: 156
- Top mnemonics: `{'mov': 33, 'push': 29, 'pop': 11, 'test': 10, 'add': 9, 'jne': 8, 'call': 7, 'cmp': 7}`
- Direct calls: 4
- Indirect calls: 3
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x480d8c`

---

## Cluster #1099: 1 functions (0.04%, cumul 84.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x481200` (736 B)

- End VA: `0x4814e0`
- Instructions: 228
- Top mnemonics: `{'push': 64, 'mov': 34, 'lea': 20, 'call': 20, 'add': 19, 'test': 19, 'je': 19, 'pop': 8}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x481200`

---

## Cluster #1100: 1 functions (0.04%, cumul 84.54%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4819d0` (224 B)

- End VA: `0x481ab0`
- Instructions: 105
- Top mnemonics: `{'mov': 21, 'pop': 12, 'cmp': 10, 'push': 7, 'je': 7, 'test': 6, 'int3': 5, 'sub': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 35

### All 1 VAs in cluster:

`0x4819d0`

---

## Cluster #1101: 1 functions (0.04%, cumul 84.58%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> movabs -> add`
- **Top mnemonics**: `add, int3, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x481ab0` (112 B)

- End VA: `0x481b20`
- Instructions: 51
- Top mnemonics: `{'int3': 9, 'pop': 6, 'add': 5, 'test': 5, 'mov': 4, 'jne': 4, 'push': 3, 'or': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x481ab0`

---

## Cluster #1102: 1 functions (0.04%, cumul 84.62%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, pop`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x481c50` (448 B)

- End VA: `0x481e10`
- Instructions: 160
- Top mnemonics: `{'mov': 39, 'add': 17, 'pop': 12, 'push': 10, 'or': 10, 'cmp': 9, 'int3': 8, 'movzx': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x481c50`

---

## Cluster #1103: 1 functions (0.04%, cumul 84.65%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> cmp`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `and`

### Representative function: `0x4821d0` (288 B)

- End VA: `0x4822f0`
- Instructions: 82
- Top mnemonics: `{'push': 21, 'pop': 11, 'call': 10, 'add': 10, 'ret': 10, 'mov': 5, 'and': 4, 'cmp': 2}`
- Direct calls: 8
- Indirect calls: 2
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x4821d0`

---

## Cluster #1104: 1 functions (0.04%, cumul 84.69%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4822f0` (464 B)

- End VA: `0x4824c0`
- Instructions: 174
- Top mnemonics: `{'mov': 42, 'push': 24, 'cmp': 15, 'call': 12, 'add': 10, 'je': 10, 'test': 9, 'int3': 9}`
- Direct calls: 8
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4822f0`

---

## Cluster #1105: 1 functions (0.04%, cumul 84.73%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xor`
- **Top mnemonics**: `movzx, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x482520` (144 B)

- End VA: `0x4825b0`
- Instructions: 65
- Top mnemonics: `{'pop': 12, 'mov': 11, 'movzx': 8, 'int3': 6, 'lea': 5, 'add': 5, 'test': 4, 'je': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x482520`

---

## Cluster #1106: 1 functions (0.04%, cumul 84.76%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x482680` (640 B)

- End VA: `0x482900`
- Instructions: 233
- Top mnemonics: `{'push': 80, 'mov': 25, 'call': 25, 'add': 19, 'lea': 17, 'test': 16, 'je': 15, 'pop': 12}`
- Direct calls: 23
- Indirect calls: 2
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x482680`

---

## Cluster #1107: 1 functions (0.04%, cumul 84.80%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x482900` (672 B)

- End VA: `0x482ba0`
- Instructions: 260
- Top mnemonics: `{'mov': 56, 'push': 26, 'add': 25, 'jne': 24, 'test': 23, 'cmp': 17, 'call': 16, 'je': 12}`
- Direct calls: 6
- Indirect calls: 10
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482900`

---

## Cluster #1108: 1 functions (0.04%, cumul 84.84%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x482ba0` (80 B)

- End VA: `0x482bf0`
- Instructions: 37
- Top mnemonics: `{'push': 8, 'pop': 8, 'mov': 6, 'call': 4, 'add': 3, 'ret': 3, 'test': 2, 'jne': 2}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482ba0`

---

## Cluster #1109: 1 functions (0.04%, cumul 84.87%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x482bf0` (311 B)

- End VA: `0x482d27`
- Instructions: 136
- Top mnemonics: `{'add': 45, 'mov': 29, 'cmp': 8, 'pop': 8, 'test': 7, 'je': 7, 'xor': 6, 'jne': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x482bf0`

---

## Cluster #1110: 1 functions (0.04%, cumul 84.91%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x482d27` (143 B)

- End VA: `0x482db6`
- Instructions: 57
- Top mnemonics: `{'push': 14, 'mov': 10, 'call': 5, 'test': 4, 'jne': 4, 'pop': 4, 'sub': 3, 'jmp': 3}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482d27`

---

## Cluster #1111: 1 functions (0.04%, cumul 84.95%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x482db6` (33 B)

- End VA: `0x482dd7`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'call': 3, 'push': 2, 'pop': 2, 'test': 1, 'je': 1, 'ret': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x482db6`

---

## Cluster #1112: 1 functions (0.04%, cumul 84.98%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x482dd7` (75 B)

- End VA: `0x482e22`
- Instructions: 33
- Top mnemonics: `{'push': 8, 'je': 4, 'mov': 3, 'sub': 3, 'leave': 3, 'ret': 3, 'call': 2, 'xor': 2}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x482dd7`

---

## Cluster #1113: 1 functions (0.04%, cumul 85.02%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x482e22` (61 B)

- End VA: `0x482e5f`
- Instructions: 29
- Top mnemonics: `{'mov': 5, 'push': 4, 'pop': 4, 'sub': 2, 'movzx': 2, 'cmp': 2, 'jne': 2, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482e22`

---

## Cluster #1114: 1 functions (0.04%, cumul 85.05%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x482e5f` (132 B)

- End VA: `0x482ee3`
- Instructions: 52
- Top mnemonics: `{'push': 12, 'mov': 8, 'test': 4, 'jne': 4, 'call': 4, 'sub': 3, 'cmp': 3, 'pop': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482e5f`

---

## Cluster #1115: 1 functions (0.04%, cumul 85.09%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x482ee3` (199 B)

- End VA: `0x482faa`
- Instructions: 83
- Top mnemonics: `{'push': 22, 'mov': 19, 'test': 6, 'call': 6, 'pop': 5, 'jne': 4, 'add': 3, 'sub': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x482ee3`

---

## Cluster #1116: 1 functions (0.04%, cumul 85.13%)

- **Size bucket**: ?
- **Prologue**: `push -> lea -> sub -> and`
- **Top mnemonics**: `int3, lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x483060` (48 B)

- End VA: `0x483090`
- Instructions: 22
- Top mnemonics: `{'int3': 4, 'push': 2, 'lea': 2, 'sub': 2, 'and': 2, 'add': 2, 'sbb': 2, 'or': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x483060`

---

## Cluster #1117: 1 functions (0.04%, cumul 85.16%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483150` (423 B)

- End VA: `0x4832f7`
- Instructions: 166
- Top mnemonics: `{'push': 33, 'mov': 26, 'call': 16, 'pop': 15, 'test': 12, 'add': 12, 'sub': 8, 'jne': 6}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483150`

---

## Cluster #1118: 1 functions (0.04%, cumul 85.20%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> movabs`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x4832f7` (629 B)

- End VA: `0x48356c`
- Instructions: 223
- Top mnemonics: `{'push': 47, 'mov': 35, 'test': 19, 'cmp': 19, 'je': 19, 'call': 17, 'lea': 12, 'pop': 10}`
- Direct calls: 11
- Indirect calls: 6
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4832f7`

---

## Cluster #1119: 1 functions (0.04%, cumul 85.24%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ror`

### Representative function: `0x48356c` (734 B)

- End VA: `0x48384a`
- Instructions: 153
- Top mnemonics: `{'call': 33, 'push': 29, 'int3': 29, 'pop': 14, 'test': 11, 'mov': 10, 'je': 6, 'ret': 4}`
- Direct calls: 32
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x48356c`

---

## Cluster #1120: 1 functions (0.04%, cumul 85.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48384a` (75 B)

- End VA: `0x483895`
- Instructions: 26
- Top mnemonics: `{'mov': 7, 'jne': 3, 'push': 2, 'cmp': 2, 'test': 2, 'or': 2, 'pop': 2, 'je': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48384a`

---

## Cluster #1121: 1 functions (0.04%, cumul 85.31%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> lea`
- **Top mnemonics**: `call, xor`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x483895` (77 B)

- End VA: `0x4838e2`
- Instructions: 25
- Top mnemonics: `{'xor': 6, 'mov': 4, 'call': 4, 'push': 3, 'lea': 3, 'sub': 1, 'xorps': 1, 'movlpd': 1}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483895`

---

## Cluster #1122: 1 functions (0.04%, cumul 85.35%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> call`
- **Top mnemonics**: `add, call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4838f4` (33 B)

- End VA: `0x483915`
- Instructions: 11
- Top mnemonics: `{'push': 4, 'call': 2, 'add': 1, 'test': 1, 'jne': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4838f4`

---

## Cluster #1123: 1 functions (0.04%, cumul 85.38%)

- **Size bucket**: ?
- **Prologue**: `call -> mov -> or -> mov`
- **Top mnemonics**: `call, or`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483915` (29 B)

- End VA: `0x483932`
- Instructions: 9
- Top mnemonics: `{'mov': 4, 'call': 2, 'or': 2, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x483915`

---

## Cluster #1124: 1 functions (0.04%, cumul 85.42%)

- **Size bucket**: ?
- **Prologue**: `xor -> cmp -> sete -> ret`
- **Top mnemonics**: `cmp, sete, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483932` (12 B)

- End VA: `0x48393e`
- Instructions: 4
- Top mnemonics: `{'xor': 1, 'cmp': 1, 'sete': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x483932`

---

## Cluster #1125: 1 functions (0.04%, cumul 85.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x48394a` (98 B)

- End VA: `0x4839ac`
- Instructions: 50
- Top mnemonics: `{'int3': 10, 'mov': 8, 'push': 6, 'pop': 6, 'cmp': 4, 'call': 4, 'jae': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48394a`

---

## Cluster #1126: 1 functions (0.04%, cumul 85.49%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4839ac` (109 B)

- End VA: `0x483a19`
- Instructions: 43
- Top mnemonics: `{'mov': 15, 'push': 9, 'test': 4, 'je': 3, 'call': 3, 'pop': 3, 'sub': 2, 'cmovne': 1}`
- Direct calls: 0
- Indirect calls: 3
- IAT refs: []
- Callers: 23

### All 1 VAs in cluster:

`0x4839ac`

---

## Cluster #1127: 1 functions (0.04%, cumul 85.53%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483a88` (48 B)

- End VA: `0x483ab8`
- Instructions: 19
- Top mnemonics: `{'mov': 6, 'push': 3, 'pop': 2, 'add': 1, 'movabs': 1, 'or': 1, 'insd': 1, 'cld': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483a88`

---

## Cluster #1128: 1 functions (0.04%, cumul 85.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> movabs`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x483b32` (58 B)

- End VA: `0x483b6c`
- Instructions: 13
- Top mnemonics: `{'mov': 5, 'push': 3, 'movabs': 2, 'call': 2, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x483b32`

---

## Cluster #1129: 1 functions (0.04%, cumul 85.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> movabs`
- **Top mnemonics**: `movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x483bd6` (149 B)

- End VA: `0x483c6b`
- Instructions: 3
- Top mnemonics: `{'mov': 2, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x483bd6`

---

## Cluster #1130: 1 functions (0.04%, cumul 85.64%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483c6b` (36 B)

- End VA: `0x483c8f`
- Instructions: 15
- Top mnemonics: `{'mov': 8, 'push': 2, 'call': 2, 'pop': 2, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483c6b`

---

## Cluster #1131: 1 functions (0.04%, cumul 85.68%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> call`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x483c8f` (353 B)

- End VA: `0x483df0`
- Instructions: 155
- Top mnemonics: `{'push': 44, 'mov': 32, 'int3': 20, 'call': 11, 'pop': 9, 'jmp': 6, 'add': 5, 'xor': 5}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483c8f`

---

## Cluster #1132: 1 functions (0.04%, cumul 85.71%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x483df0` (176 B)

- End VA: `0x483ea0`
- Instructions: 64
- Top mnemonics: `{'mov': 13, 'int3': 8, 'push': 7, 'je': 7, 'pop': 6, 'call': 5, 'test': 5, 'cmp': 5}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x483df0`

---

## Cluster #1133: 1 functions (0.04%, cumul 85.75%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x483ea5` (13 B)

- End VA: `0x483eb2`
- Instructions: 6
- Top mnemonics: `{'mov': 2, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x483ea5`

---

## Cluster #1134: 1 functions (0.04%, cumul 85.79%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483eb2` (38 B)

- End VA: `0x483ed8`
- Instructions: 18
- Top mnemonics: `{'mov': 4, 'test': 2, 'je': 2, 'xor': 2, 'pop': 2, 'ret': 2, 'push': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483eb2`

---

## Cluster #1135: 1 functions (0.04%, cumul 85.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x483eea` (37 B)

- End VA: `0x483f0f`
- Instructions: 18
- Top mnemonics: `{'mov': 8, 'add': 3, 'push': 2, 'pop': 2, 'test': 1, 'js': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x483eea`

---

## Cluster #1136: 1 functions (0.04%, cumul 85.86%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x483f0f` (86 B)

- End VA: `0x483f65`
- Instructions: 30
- Top mnemonics: `{'mov': 6, 'call': 5, 'cmp': 4, 'push': 3, 'je': 3, 'pop': 3, 'jmp': 1, 'jle': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483f0f`

---

## Cluster #1137: 1 functions (0.04%, cumul 85.90%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x483f65` (88 B)

- End VA: `0x483fbd`
- Instructions: 30
- Top mnemonics: `{'mov': 6, 'cmp': 6, 'je': 4, 'push': 3, 'pop': 3, 'call': 3, 'jne': 2, 'xor': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x483f65`

---

## Cluster #1138: 1 functions (0.04%, cumul 85.93%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x484042` (76 B)

- End VA: `0x48408e`
- Instructions: 35
- Top mnemonics: `{'mov': 6, 'jne': 4, 'ret': 4, 'add': 4, 'cmp': 3, 'test': 3, 'xor': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x484042`

---

## Cluster #1139: 1 functions (0.04%, cumul 85.97%)

- **Size bucket**: ?
- **Prologue**: `call -> test -> jne -> xor`
- **Top mnemonics**: `call, jne, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48408e` (31 B)

- End VA: `0x4840ad`
- Instructions: 12
- Top mnemonics: `{'call': 3, 'test': 2, 'jne': 2, 'ret': 2, 'xor': 1, 'jmp': 1, 'mov': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48408e`

---

## Cluster #1140: 1 functions (0.04%, cumul 86.01%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> jne`
- **Top mnemonics**: `call, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4840ad` (35 B)

- End VA: `0x4840d0`
- Instructions: 21
- Top mnemonics: `{'int3': 12, 'mov': 2, 'call': 2, 'push': 1, 'cmp': 1, 'jne': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4840ad`

---

## Cluster #1141: 1 functions (0.04%, cumul 86.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> test -> je`
- **Top mnemonics**: `je, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4842a0` (173 B)

- End VA: `0x48434d`
- Instructions: 76
- Top mnemonics: `{'je': 11, 'mov': 10, 'xor': 10, 'pop': 10, 'add': 7, 'ret': 5, 'sub': 4, 'lea': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 12

### All 1 VAs in cluster:

`0x4842a0`

---

## Cluster #1142: 1 functions (0.04%, cumul 86.08%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `movzx, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x48434d` (5075 B)

- End VA: `0x485720`
- Instructions: 1775
- Top mnemonics: `{'mov': 358, 'movzx': 316, 'test': 307, 'je': 196, 'sub': 160, 'cmovg': 154, 'jne': 152, 'cmp': 39}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 14
- **Inferred role**: huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x48434d`

---

## Cluster #1143: 1 functions (0.04%, cumul 86.12%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `lea, movdqa`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x485720` (1408 B)

- End VA: `0x485ca0`
- Instructions: 424
- Top mnemonics: `{'mov': 77, 'movdqa': 47, 'lea': 38, 'sub': 27, 'movdqu': 25, 'pop': 24, 'test': 17, 'jne': 17}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 286

### All 1 VAs in cluster:

`0x485720`

---

## Cluster #1144: 1 functions (0.04%, cumul 86.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> movzx -> mov -> mov`
- **Top mnemonics**: `movdqa, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x485ca0` (352 B)

- End VA: `0x485e00`
- Instructions: 94
- Top mnemonics: `{'mov': 13, 'test': 8, 'movdqa': 8, 'sub': 6, 'lea': 6, 'int3': 6, 'je': 5, 'cmp': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 89

### All 1 VAs in cluster:

`0x485ca0`

---

## Cluster #1145: 1 functions (0.04%, cumul 86.19%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jb -> movzx -> mov`
- **Top mnemonics**: `je, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x485e00` (304 B)

- End VA: `0x485f30`
- Instructions: 127
- Top mnemonics: `{'pop': 16, 'mov': 13, 'je': 12, 'xor': 8, 'cmp': 7, 'ret': 7, 'test': 7, 'and': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 61

### All 1 VAs in cluster:

`0x485e00`

---

## Cluster #1146: 1 functions (0.04%, cumul 86.23%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> cmp`
- **Top mnemonics**: `and, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x485f30` (320 B)

- End VA: `0x486070`
- Instructions: 123
- Top mnemonics: `{'mov': 10, 'and': 9, 'int3': 9, 'add': 8, 'test': 7, 'xor': 5, 'pmovmskb': 5, 'je': 5}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x485f30`

---

## Cluster #1147: 1 functions (0.04%, cumul 86.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> push -> push`
- **Top mnemonics**: `add, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x486070` (619 B)

- End VA: `0x4862db`
- Instructions: 218
- Top mnemonics: `{'mov': 30, 'add': 24, 'je': 19, 'pop': 18, 'cmp': 17, 'test': 17, 'jne': 10, 'jmp': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x486070`

---

## Cluster #1148: 1 functions (0.04%, cumul 86.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> mov`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4862db` (154 B)

- End VA: `0x486375`
- Instructions: 60
- Top mnemonics: `{'mov': 7, 'cmp': 5, 'pop': 5, 'push': 4, 'movzx': 4, 'test': 4, 'je': 4, 'add': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x4862db`

---

## Cluster #1149: 1 functions (0.04%, cumul 86.34%)

- **Size bucket**: ?
- **Prologue**: `xor -> cmp -> je -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x486802` (20 B)

- End VA: `0x486816`
- Instructions: 8
- Top mnemonics: `{'mov': 4, 'xor': 1, 'cmp': 1, 'je': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x486802`

---

## Cluster #1150: 1 functions (0.04%, cumul 86.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x486a0e` (352 B)

- End VA: `0x486b6e`
- Instructions: 120
- Top mnemonics: `{'mov': 32, 'push': 12, 'call': 9, 'je': 9, 'test': 8, 'cmp': 8, 'jne': 7, 'xor': 7}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x486a0e`

---

## Cluster #1151: 1 functions (0.04%, cumul 86.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x486e2c` (1882 B)

- End VA: `0x487586`
- Instructions: 650
- Top mnemonics: `{'mov': 220, 'push': 65, 'jne': 62, 'add': 57, 'lea': 50, 'sub': 41, 'cmp': 40, 'test': 35}`
- Direct calls: 21
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x486e2c`

---

## Cluster #1152: 1 functions (0.04%, cumul 86.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x487645` (148 B)

- End VA: `0x4876d9`
- Instructions: 62
- Top mnemonics: `{'mov': 18, 'push': 8, 'pop': 4, 'movzx': 3, 'test': 3, 'add': 3, 'sub': 2, 'jne': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x487645`

---

## Cluster #1153: 1 functions (0.04%, cumul 86.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4876d9` (153 B)

- End VA: `0x487772`
- Instructions: 65
- Top mnemonics: `{'cmp': 9, 'push': 8, 'pop': 8, 'mov': 7, 'lea': 5, 'cdq': 4, 'idiv': 4, 'je': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4876d9`

---

## Cluster #1154: 1 functions (0.04%, cumul 86.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x487772` (78 B)

- End VA: `0x4877c0`
- Instructions: 34
- Top mnemonics: `{'push': 10, 'mov': 5, 'add': 4, 'call': 3, 'pop': 3, 'test': 2, 'jne': 1, 'sub': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x487772`

---

## Cluster #1155: 1 functions (0.04%, cumul 86.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `or`

### Representative function: `0x4877ee` (2504 B)

- End VA: `0x4881b6`
- Instructions: 826
- Top mnemonics: `{'push': 335, 'mov': 89, 'call': 50, 'cmp': 46, 'jmp': 41, 'je': 38, 'add': 32, 'sub': 25}`
- Direct calls: 50
- Indirect calls: 0
- IAT refs: []
- Callers: 18
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x4877ee`

---

## Cluster #1156: 1 functions (0.04%, cumul 86.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4881b6` (1073 B)

- End VA: `0x4885e7`
- Instructions: 366
- Top mnemonics: `{'mov': 81, 'push': 55, 'je': 41, 'jmp': 29, 'sub': 26, 'cmp': 22, 'add': 15, 'test': 14}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4881b6`

---

## Cluster #1157: 1 functions (0.04%, cumul 86.63%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x488ac0` (288 B)

- End VA: `0x488be0`
- Instructions: 126
- Top mnemonics: `{'int3': 46, 'mov': 23, 'push': 20, 'call': 16, 'ret': 8, 'pop': 6, 'lea': 2, 'leave': 2}`
- Direct calls: 16
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x488ac0`

---

## Cluster #1158: 1 functions (0.04%, cumul 86.67%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> pop`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x488be0` (18 B)

- End VA: `0x488bf2`
- Instructions: 6
- Top mnemonics: `{'push': 2, 'pop': 2, 'call': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x488be0`

---

## Cluster #1159: 1 functions (0.04%, cumul 86.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> imul`
- **Top mnemonics**: `imul, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x488c50` (16 B)

- End VA: `0x488c60`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'push': 1, 'imul': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 11
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x488c50`

---

## Cluster #1160: 1 functions (0.04%, cumul 86.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x488ca6` (20 B)

- End VA: `0x488cba`
- Instructions: 9
- Top mnemonics: `{'mov': 3, 'push': 2, 'add': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 20
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x488ca6`

---

## Cluster #1161: 1 functions (0.04%, cumul 86.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `movabs`

### Representative function: `0x488cba` (306 B)

- End VA: `0x488dec`
- Instructions: 50
- Top mnemonics: `{'push': 9, 'mov': 7, 'add': 6, 'movabs': 5, 'call': 3, 'jne': 3, 'pop': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 21

### All 1 VAs in cluster:

`0x488cba`

---

## Cluster #1162: 1 functions (0.04%, cumul 86.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> ret -> int3 -> int3`
- **Top mnemonics**: `int3`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x488df2` (39 B)

- End VA: `0x488e19`
- Instructions: 15
- Top mnemonics: `{'int3': 8, 'mov': 2, 'ret': 2, 'call': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x488df2`

---

## Cluster #1163: 1 functions (0.04%, cumul 86.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `int3, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x488e50` (48 B)

- End VA: `0x488e80`
- Instructions: 17
- Top mnemonics: `{'int3': 8, 'mov': 3, 'movabs': 2, 'push': 1, 'add': 1, 'ror': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x488e50`

---

## Cluster #1164: 1 functions (0.04%, cumul 86.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> and -> xor`
- **Top mnemonics**: `and, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x488e90` (32 B)

- End VA: `0x488eb0`
- Instructions: 11
- Top mnemonics: `{'int3': 3, 'mov': 2, 'and': 1, 'xor': 1, 'ror': 1, 'test': 1, 'setne': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x488e90`

---

## Cluster #1165: 1 functions (0.04%, cumul 86.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x488eb0` (57 B)

- End VA: `0x488ee9`
- Instructions: 23
- Top mnemonics: `{'mov': 5, 'pop': 4, 'push': 3, 'xor': 2, 'ret': 2, 'call': 2, 'and': 1, 'ror': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x488eb0`

---

## Cluster #1166: 1 functions (0.04%, cumul 86.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x489053` (141 B)

- End VA: `0x4890e0`
- Instructions: 57
- Top mnemonics: `{'mov': 12, 'int3': 6, 'cmp': 5, 'je': 5, 'push': 4, 'pop': 4, 'call': 3, 'test': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x489053`

---

## Cluster #1167: 1 functions (0.04%, cumul 87.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x489140` (64 B)

- End VA: `0x489180`
- Instructions: 26
- Top mnemonics: `{'mov': 8, 'int3': 4, 'cmp': 3, 'push': 2, 'je': 2, 'call': 2, 'pop': 2, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 35

### All 1 VAs in cluster:

`0x489140`

---

## Cluster #1168: 1 functions (0.04%, cumul 87.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48932d` (106 B)

- End VA: `0x489397`
- Instructions: 48
- Top mnemonics: `{'mov': 18, 'je': 6, 'test': 5, 'cmp': 5, 'push': 3, 'jne': 3, 'pop': 3, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x48932d`

---

## Cluster #1169: 1 functions (0.04%, cumul 87.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x489397` (84 B)

- End VA: `0x4893eb`
- Instructions: 35
- Top mnemonics: `{'add': 8, 'mov': 4, 'push': 4, 'pop': 4, 'jmp': 3, 'ret': 3, 'xchg': 3, 'xor': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x489397`

---

## Cluster #1170: 1 functions (0.04%, cumul 87.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48981b` (257 B)

- End VA: `0x48991c`
- Instructions: 102
- Top mnemonics: `{'push': 29, 'mov': 23, 'jne': 8, 'cmp': 8, 'test': 6, 'call': 4, 'add': 4, 'jmp': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48981b`

---

## Cluster #1171: 1 functions (0.04%, cumul 87.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `xlatb`

### Representative function: `0x489a23` (724 B)

- End VA: `0x489cf7`
- Instructions: 236
- Top mnemonics: `{'mov': 77, 'push': 32, 'jmp': 21, 'je': 13, 'cmp': 12, 'or': 11, 'call': 10, 'test': 9}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x489a23`

---

## Cluster #1172: 1 functions (0.04%, cumul 87.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jne -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x489d6f` (345 B)

- End VA: `0x489ec8`
- Instructions: 117
- Top mnemonics: `{'mov': 27, 'cmp': 24, 'jne': 14, 'jmp': 13, 'je': 12, 'push': 10, 'xor': 3, 'and': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x489d6f`

---

## Cluster #1173: 1 functions (0.04%, cumul 87.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48a307` (140 B)

- End VA: `0x48a393`
- Instructions: 52
- Top mnemonics: `{'mov': 15, 'push': 12, 'test': 5, 'lea': 3, 'call': 3, 'cmove': 3, 'pop': 3, 'movzx': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48a307`

---

## Cluster #1174: 1 functions (0.04%, cumul 87.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48a406` (115 B)

- End VA: `0x48a479`
- Instructions: 47
- Top mnemonics: `{'mov': 15, 'push': 11, 'pop': 5, 'call': 3, 'test': 3, 'jne': 2, 'lea': 1, 'cmp': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48a406`

---

## Cluster #1175: 1 functions (0.04%, cumul 87.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> movzx -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48aabe` (394 B)

- End VA: `0x48ac48`
- Instructions: 129
- Top mnemonics: `{'mov': 27, 'cmp': 24, 'jne': 14, 'push': 13, 'jmp': 13, 'je': 12, 'pop': 7, 'add': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x48aabe`

---

## Cluster #1176: 1 functions (0.04%, cumul 87.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48b277` (117 B)

- End VA: `0x48b2ec`
- Instructions: 47
- Top mnemonics: `{'mov': 15, 'push': 11, 'pop': 5, 'call': 3, 'test': 3, 'jne': 2, 'lea': 1, 'cmp': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48b277`

---

## Cluster #1177: 1 functions (0.04%, cumul 87.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `or`

### Representative function: `0x48b2ec` (198 B)

- End VA: `0x48b3b2`
- Instructions: 10
- Top mnemonics: `{'push': 3, 'movabs': 3, 'mov': 2, 'hlt': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48b2ec`

---

## Cluster #1178: 1 functions (0.04%, cumul 87.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `add`

### Representative function: `0x48c375` (744 B)

- End VA: `0x48c65d`
- Instructions: 243
- Top mnemonics: `{'mov': 69, 'push': 37, 'jmp': 21, 'je': 16, 'cmp': 14, 'or': 12, 'call': 10, 'test': 9}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48c375`

---

## Cluster #1179: 1 functions (0.04%, cumul 87.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, movzx`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48c65d` (61 B)

- End VA: `0x48c69a`
- Instructions: 21
- Top mnemonics: `{'mov': 5, 'and': 2, 'movzx': 2, 'push': 1, 'lea': 1, 'cmp': 1, 'ja': 1, 'movsx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48c65d`

---

## Cluster #1180: 1 functions (0.04%, cumul 87.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48c92e` (27 B)

- End VA: `0x48c949`
- Instructions: 13
- Top mnemonics: `{'mov': 8, 'push': 1, 'test': 1, 'je': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x48c92e`

---

## Cluster #1181: 1 functions (0.04%, cumul 87.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> test`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48d864` (52 B)

- End VA: `0x48d898`
- Instructions: 21
- Top mnemonics: `{'mov': 3, 'test': 3, 'pop': 3, 'ret': 3, 'je': 2, 'cmp': 2, 'push': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x48d864`

---

## Cluster #1182: 1 functions (0.04%, cumul 87.55%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> mov -> ret`
- **Top mnemonics**: `cmp, je, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x48de87` (37 B)

- End VA: `0x48deac`
- Instructions: 11
- Top mnemonics: `{'push': 5, 'cmp': 1, 'je': 1, 'mov': 1, 'ret': 1, 'call': 1, 'int3': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x48de87`

---

## Cluster #1183: 1 functions (0.04%, cumul 87.58%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jne`

### Representative function: `0x48deac` (7 B)

- End VA: `0x48deb3`
- Instructions: 2
- Top mnemonics: `{'cmp': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x48deac`

---

## Cluster #1184: 1 functions (0.04%, cumul 87.62%)

- **Size bucket**: ?
- **Prologue**: `add -> push -> push -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x48deb3` (23 B)

- End VA: `0x48deca`
- Instructions: 5
- Top mnemonics: `{'push': 4, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x48deb3`

---

## Cluster #1185: 1 functions (0.04%, cumul 87.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movzx`
- **Top mnemonics**: `or, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48df74` (33 B)

- End VA: `0x48df95`
- Instructions: 14
- Top mnemonics: `{'mov': 5, 'or': 2, 'push': 1, 'movzx': 1, 'cdq': 1, 'xor': 1, 'shl': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48df74`

---

## Cluster #1186: 1 functions (0.04%, cumul 87.69%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jg`

### Representative function: `0x48df95` (125 B)

- End VA: `0x48e012`
- Instructions: 47
- Top mnemonics: `{'mov': 17, 'push': 6, 'cmp': 4, 'sub': 3, 'jmp': 3, 'ja': 2, 'bsr': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x48df95`

---

## Cluster #1187: 1 functions (0.04%, cumul 87.73%)

- **Size bucket**: ?
- **Prologue**: `cmp -> push -> pop -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48e012` (796 B)

- End VA: `0x48e32e`
- Instructions: 300
- Top mnemonics: `{'mov': 85, 'cmp': 31, 'push': 18, 'je': 16, 'jmp': 15, 'xor': 14, 'and': 14, 'call': 14}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48e012`

---

## Cluster #1188: 1 functions (0.04%, cumul 87.77%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movzx`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48e32e` (66 B)

- End VA: `0x48e370`
- Instructions: 25
- Top mnemonics: `{'mov': 7, 'xor': 4, 'push': 2, 'and': 2, 'shl': 2, 'pop': 2, 'movzx': 1, 'cdq': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48e32e`

---

## Cluster #1189: 1 functions (0.04%, cumul 87.80%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48e370` (63 B)

- End VA: `0x48e3af`
- Instructions: 25
- Top mnemonics: `{'mov': 7, 'xor': 5, 'and': 3, 'push': 2, 'shl': 2, 'pop': 2, 'movzx': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48e370`

---

## Cluster #1190: 1 functions (0.04%, cumul 87.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `push`

### Representative function: `0x48e3af` (69 B)

- End VA: `0x48e3f4`
- Instructions: 30
- Top mnemonics: `{'mov': 9, 'push': 6, 'cmp': 4, 'xor': 3, 'pop': 2, 'jbe': 2, 'sub': 1, 'cmovne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x48e3af`

---

## Cluster #1191: 1 functions (0.04%, cumul 87.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> xor`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x48e3f4` (344 B)

- End VA: `0x48e54c`
- Instructions: 130
- Top mnemonics: `{'mov': 41, 'push': 19, 'xor': 10, 'add': 10, 'call': 5, 'lea': 5, 'adc': 4, 'cmp': 4}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x48e3f4`

---

## Cluster #1192: 1 functions (0.04%, cumul 87.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `push`

### Representative function: `0x48e54c` (7253 B)

- End VA: `0x4901a1`
- Instructions: 1913
- Top mnemonics: `{'mov': 538, 'push': 190, 'xor': 149, 'lea': 140, 'cmp': 134, 'je': 109, 'add': 91, 'test': 89}`
- Direct calls: 43
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x48e54c`

---

## Cluster #1193: 1 functions (0.04%, cumul 87.95%)

- **Size bucket**: ?
- **Prologue**: `push -> leave -> cmp -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4901a1` (170 B)

- End VA: `0x49024b`
- Instructions: 52
- Top mnemonics: `{'push': 11, 'mov': 5, 'add': 5, 'call': 4, 'cmp': 3, 'movzx': 3, 'xor': 3, 'pop': 3}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4901a1`

---

## Cluster #1194: 1 functions (0.04%, cumul 87.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x4902fc` (83 B)

- End VA: `0x49034f`
- Instructions: 34
- Top mnemonics: `{'add': 9, 'push': 4, 'pop': 4, 'mov': 3, 'jmp': 3, 'ret': 3, 'xor': 2, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4902fc`

---

## Cluster #1195: 1 functions (0.04%, cumul 88.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49034f` (35 B)

- End VA: `0x490372`
- Instructions: 19
- Top mnemonics: `{'mov': 3, 'push': 3, 'je': 3, 'pop': 3, 'cmp': 2, 'ret': 2, 'test': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49034f`

---

## Cluster #1196: 1 functions (0.04%, cumul 88.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49048c` (280 B)

- End VA: `0x4905a4`
- Instructions: 93
- Top mnemonics: `{'mov': 40, 'call': 7, 'cmp': 6, 'jne': 6, 'push': 5, 'test': 5, 'pop': 4, 'je': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49048c`

---

## Cluster #1197: 1 functions (0.04%, cumul 88.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> ja -> movzx`
- **Top mnemonics**: `add`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x4905a4` (78 B)

- End VA: `0x4905f2`
- Instructions: 27
- Top mnemonics: `{'add': 6, 'ret': 4, 'mov': 2, 'cmp': 2, 'xor': 2, 'push': 2, 'call': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4905a4`

---

## Cluster #1198: 1 functions (0.04%, cumul 88.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4905f2` (82 B)

- End VA: `0x490644`
- Instructions: 30
- Top mnemonics: `{'mov': 16, 'push': 2, 'xor': 2, 'pop': 2, 'call': 1, 'movzx': 1, 'cmp': 1, 'jge': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4905f2`

---

## Cluster #1199: 1 functions (0.04%, cumul 88.17%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> ja`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4906d8` (277 B)

- End VA: `0x4907ed`
- Instructions: 87
- Top mnemonics: `{'mov': 24, 'cmp': 21, 'je': 11, 'ret': 10, 'jne': 9, 'lea': 3, 'add': 3, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4906d8`

---

## Cluster #1200: 1 functions (0.04%, cumul 88.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jne`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4907ed` (30 B)

- End VA: `0x49080b`
- Instructions: 13
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'jne': 2, 'lea': 1, 'jmp': 1, 'je': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4907ed`

---

## Cluster #1201: 1 functions (0.04%, cumul 88.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jne -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49080b` (33 B)

- End VA: `0x49082c`
- Instructions: 13
- Top mnemonics: `{'cmp': 4, 'mov': 3, 'jne': 2, 'ret': 2, 'je': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49080b`

---

## Cluster #1202: 1 functions (0.04%, cumul 88.28%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `je, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49082c` (716 B)

- End VA: `0x490af8`
- Instructions: 233
- Top mnemonics: `{'mov': 79, 'je': 25, 'sub': 20, 'cmp': 18, 'jmp': 14, 'jne': 13, 'push': 10, 'pop': 9}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49082c`

---

## Cluster #1203: 1 functions (0.04%, cumul 88.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `movzx, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490af8` (43 B)

- End VA: `0x490b23`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'push': 2, 'movzx': 2, 'pop': 2, 'shr': 1, 'and': 1, 'jns': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x490af8`

---

## Cluster #1204: 1 functions (0.04%, cumul 88.35%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> jne -> call`
- **Top mnemonics**: `call`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490b23` (34 B)

- End VA: `0x490b45`
- Instructions: 12
- Top mnemonics: `{'mov': 3, 'call': 2, 'ret': 2, 'test': 1, 'jne': 1, 'xor': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x490b23`

---

## Cluster #1205: 1 functions (0.04%, cumul 88.39%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> cmp -> jne`
- **Top mnemonics**: `cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490b45` (22 B)

- End VA: `0x490b5b`
- Instructions: 9
- Top mnemonics: `{'mov': 3, 'ret': 2, 'cmp': 1, 'jne': 1, 'or': 1, 'movzx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 10
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x490b45`

---

## Cluster #1206: 1 functions (0.04%, cumul 88.42%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `call, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x490bbe` (133 B)

- End VA: `0x490c43`
- Instructions: 53
- Top mnemonics: `{'mov': 13, 'call': 8, 'test': 6, 'je': 5, 'push': 4, 'jne': 3, 'or': 3, 'pop': 3}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x490bbe`

---

## Cluster #1207: 1 functions (0.04%, cumul 88.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x490c43` (66 B)

- End VA: `0x490c85`
- Instructions: 27
- Top mnemonics: `{'je': 5, 'pop': 4, 'mov': 3, 'sub': 3, 'ret': 2, 'cmp': 2, 'jmp': 2, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x490c43`

---

## Cluster #1208: 1 functions (0.04%, cumul 88.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> lea`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490c85` (83 B)

- End VA: `0x490cd8`
- Instructions: 37
- Top mnemonics: `{'mov': 7, 'push': 7, 'call': 5, 'pop': 5, 'lea': 3, 'ret': 2, 'cmp': 2, 'jmp': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x490c85`

---

## Cluster #1209: 1 functions (0.04%, cumul 88.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> ja -> jmp`
- **Top mnemonics**: `add, jmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `add`

### Representative function: `0x490d26` (116 B)

- End VA: `0x490d9a`
- Instructions: 39
- Top mnemonics: `{'push': 12, 'jmp': 9, 'add': 7, 'ret': 3, 'call': 2, 'xor': 2, 'mov': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x490d26`

---

## Cluster #1210: 1 functions (0.04%, cumul 88.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `jmp, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x490f4c` (111 B)

- End VA: `0x490fbb`
- Instructions: 42
- Top mnemonics: `{'mov': 17, 'jmp': 4, 'sub': 4, 'call': 3, 'je': 3, 'push': 2, 'jne': 2, 'pop': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x490f4c`

---

## Cluster #1211: 1 functions (0.04%, cumul 88.61%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> call -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49114a` (33 B)

- End VA: `0x49116b`
- Instructions: 11
- Top mnemonics: `{'cmp': 2, 'call': 2, 'mov': 2, 'ret': 2, 'jne': 1, 'xor': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49114a`

---

## Cluster #1212: 1 functions (0.04%, cumul 88.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> add -> push`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49116b` (65 B)

- End VA: `0x4911ac`
- Instructions: 27
- Top mnemonics: `{'mov': 7, 'cmp': 3, 'xor': 2, 'pop': 2, 'ret': 2, 'add': 1, 'push': 1, 'adc': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 32

### All 1 VAs in cluster:

`0x49116b`

---

## Cluster #1213: 1 functions (0.04%, cumul 88.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jb`

### Representative function: `0x4911ac` (39 B)

- End VA: `0x4911d3`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'push': 2, 'add': 1, 'adc': 1, 'or': 1, 'je': 1, 'cmp': 1, 'ja': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 1 VAs in cluster:

`0x4911ac`

---

## Cluster #1214: 1 functions (0.04%, cumul 88.72%)

- **Size bucket**: ?
- **Prologue**: `cmp -> ja -> mov -> test`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4911d3` (32 B)

- End VA: `0x4911f3`
- Instructions: 14
- Top mnemonics: `{'cmp': 2, 'mov': 2, 'je': 2, 'pop': 2, 'ja': 1, 'test': 1, 'movsx': 1, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4911d3`

---

## Cluster #1215: 1 functions (0.04%, cumul 88.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4911f3` (37 B)

- End VA: `0x491218`
- Instructions: 16
- Top mnemonics: `{'mov': 7, 'cmp': 2, 'jne': 2, 'push': 1, 'jmp': 1, 'xor': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4911f3`

---

## Cluster #1216: 1 functions (0.04%, cumul 88.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `nop`

### Representative function: `0x4919d0` (328 B)

- End VA: `0x491b18`
- Instructions: 94
- Top mnemonics: `{'mov': 36, 'jmp': 10, 'push': 9, 'cmp': 7, 'and': 7, 'pop': 6, 'cmovne': 5, 'or': 5}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4919d0`

---

## Cluster #1217: 1 functions (0.04%, cumul 88.83%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `neg`

### Representative function: `0x491b18` (292 B)

- End VA: `0x491c3c`
- Instructions: 96
- Top mnemonics: `{'mov': 18, 'push': 10, 'pop': 9, 'xor': 8, 'jmp': 7, 'cmp': 6, 'setne': 5, 'shl': 5}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x491b18`

---

## Cluster #1218: 1 functions (0.04%, cumul 88.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> test`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x491c3c` (65 B)

- End VA: `0x491c7d`
- Instructions: 25
- Top mnemonics: `{'cmp': 4, 'mov': 3, 'test': 3, 'ja': 3, 'je': 2, 'jb': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x491c3c`

---

## Cluster #1219: 1 functions (0.04%, cumul 88.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x492198` (187 B)

- End VA: `0x492253`
- Instructions: 68
- Top mnemonics: `{'mov': 25, 'push': 8, 'call': 7, 'cmp': 6, 'lea': 4, 'jne': 4, 'pop': 4, 'xor': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x492198`

---

## Cluster #1220: 1 functions (0.04%, cumul 88.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492484` (63 B)

- End VA: `0x4924c3`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'push': 2, 'call': 2, 'cmp': 2, 'je': 2, 'sub': 1, 'lea': 1, 'xor': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x492484`

---

## Cluster #1221: 1 functions (0.04%, cumul 88.97%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4924c3` (131 B)

- End VA: `0x492546`
- Instructions: 51
- Top mnemonics: `{'push': 13, 'mov': 9, 'call': 7, 'pop': 4, 'test': 3, 'jne': 2, 'xor': 2, 'leave': 2}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4924c3`

---

## Cluster #1222: 1 functions (0.04%, cumul 89.01%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4925a4` (186 B)

- End VA: `0x49265e`
- Instructions: 69
- Top mnemonics: `{'push': 14, 'call': 14, 'mov': 13, 'int3': 6, 'pop': 5, 'je': 3, 'cmp': 3, 'test': 2}`
- Direct calls: 8
- Indirect calls: 6
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4925a4`

---

## Cluster #1223: 1 functions (0.04%, cumul 89.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x49265e` (87 B)

- End VA: `0x4926b5`
- Instructions: 31
- Top mnemonics: `{'je': 7, 'push': 6, 'mov': 5, 'call': 5, 'test': 4, 'cmp': 3, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49265e`

---

## Cluster #1224: 1 functions (0.04%, cumul 89.08%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `pop`

### Representative function: `0x4926ff` (38 B)

- End VA: `0x492725`
- Instructions: 11
- Top mnemonics: `{'mov': 2, 'push': 2, 'add': 2, 'movabs': 1, 'test': 1, 'movsd': 1, 'call': 1, 'pop': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4926ff`

---

## Cluster #1225: 1 functions (0.04%, cumul 89.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x492734` (130 B)

- End VA: `0x4927b6`
- Instructions: 43
- Top mnemonics: `{'push': 11, 'mov': 6, 'call': 5, 'int3': 5, 'je': 3, 'movabs': 2, 'lea': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 5
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x492734`

---

## Cluster #1226: 1 functions (0.04%, cumul 89.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x4927b6` (46 B)

- End VA: `0x4927e4`
- Instructions: 15
- Top mnemonics: `{'push': 5, 'call': 4, 'mov': 2, 'cmp': 1, 'je': 1, 'pop': 1, 'int3': 1}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4927b6`

---

## Cluster #1227: 1 functions (0.04%, cumul 89.19%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4927e4` (31 B)

- End VA: `0x492803`
- Instructions: 10
- Top mnemonics: `{'mov': 2, 'push': 1, 'movabs': 1, 'and': 1, 'enter': 1, 'ror': 1, 'xor': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x4927e4`

---

## Cluster #1228: 1 functions (0.04%, cumul 89.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492803` (190 B)

- End VA: `0x4928c1`
- Instructions: 64
- Top mnemonics: `{'mov': 12, 'push': 10, 'lea': 7, 'call': 6, 'int3': 6, 'movabs': 3, 'jne': 3, 'pop': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x492803`

---

## Cluster #1229: 1 functions (0.04%, cumul 89.27%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4928c1` (232 B)

- End VA: `0x4929a9`
- Instructions: 77
- Top mnemonics: `{'mov': 22, 'push': 12, 'pop': 10, 'call': 8, 'cmp': 6, 'jne': 5, 'xor': 3, 'ret': 2}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4928c1`

---

## Cluster #1230: 1 functions (0.04%, cumul 89.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492a60` (32 B)

- End VA: `0x492a80`
- Instructions: 20
- Top mnemonics: `{'int3': 15, 'mov': 3, 'push': 1, 'movabs': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x492a60`

---

## Cluster #1231: 1 functions (0.04%, cumul 89.34%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x492ae0` (92 B)

- End VA: `0x492b3c`
- Instructions: 17
- Top mnemonics: `{'push': 5, 'call': 4, 'pop': 3, 'and': 2, 'mov': 2, 'movabs': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x492ae0`

---

## Cluster #1232: 1 functions (0.04%, cumul 89.38%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> ret`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492b3c` (33 B)

- End VA: `0x492b5d`
- Instructions: 19
- Top mnemonics: `{'int3': 11, 'push': 2, 'call': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x492b3c`

---

## Cluster #1233: 1 functions (0.04%, cumul 89.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492b5d` (96 B)

- End VA: `0x492bbd`
- Instructions: 46
- Top mnemonics: `{'push': 15, 'pop': 6, 'mov': 5, 'call': 4, 'cmp': 2, 'je': 2, 'lea': 2, 'test': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x492b5d`

---

## Cluster #1234: 1 functions (0.04%, cumul 89.45%)

- **Size bucket**: ?
- **Prologue**: `xor -> mov -> xchg -> ret`
- **Top mnemonics**: `xchg, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492bbd` (11 B)

- End VA: `0x492bc8`
- Instructions: 4
- Top mnemonics: `{'xor': 1, 'mov': 1, 'xchg': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x492bbd`

---

## Cluster #1235: 1 functions (0.04%, cumul 89.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492bc8` (98 B)

- End VA: `0x492c2a`
- Instructions: 34
- Top mnemonics: `{'mov': 7, 'je': 4, 'push': 3, 'call': 3, 'pop': 3, 'cmp': 3, 'or': 3, 'jmp': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x492bc8`

---

## Cluster #1236: 1 functions (0.04%, cumul 89.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x492c2a` (131 B)

- End VA: `0x492cad`
- Instructions: 43
- Top mnemonics: `{'mov': 12, 'lea': 10, 'call': 6, 'push': 4, 'and': 2, 'leave': 2, 'ret': 2, 'sub': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x492c2a`

---

## Cluster #1237: 1 functions (0.04%, cumul 89.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x492cad` (982 B)

- End VA: `0x493083`
- Instructions: 302
- Top mnemonics: `{'push': 51, 'mov': 46, 'lea': 32, 'jne': 25, 'cmp': 23, 'call': 23, 'test': 19, 'add': 15}`
- Direct calls: 23
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x492cad`

---

## Cluster #1238: 1 functions (0.04%, cumul 89.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `add, call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4930c4` (112 B)

- End VA: `0x493134`
- Instructions: 45
- Top mnemonics: `{'push': 21, 'call': 4, 'add': 4, 'mov': 3, 'pop': 3, 'cmp': 2, 'je': 2, 'xor': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4930c4`

---

## Cluster #1239: 1 functions (0.04%, cumul 89.63%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x493134` (317 B)

- End VA: `0x493271`
- Instructions: 124
- Top mnemonics: `{'push': 35, 'mov': 11, 'cmp': 11, 'jne': 10, 'pop': 9, 'test': 8, 'call': 6, 'je': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x493134`

---

## Cluster #1240: 1 functions (0.04%, cumul 89.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4937bf` (792 B)

- End VA: `0x493ad7`
- Instructions: 246
- Top mnemonics: `{'mov': 47, 'push': 43, 'test': 17, 'add': 15, 'cmp': 15, 'jne': 15, 'lea': 15, 'je': 14}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4937bf`

---

## Cluster #1241: 1 functions (0.04%, cumul 89.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x493d8f` (190 B)

- End VA: `0x493e4d`
- Instructions: 79
- Top mnemonics: `{'push': 27, 'mov': 8, 'jne': 7, 'call': 7, 'pop': 5, 'test': 5, 'add': 5, 'cmp': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x493d8f`

---

## Cluster #1242: 1 functions (0.04%, cumul 89.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x493e4d` (63 B)

- End VA: `0x493e8c`
- Instructions: 30
- Top mnemonics: `{'push': 10, 'mov': 5, 'xor': 2, 'pop': 2, 'ret': 2, 'add': 2, 'call': 2, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x493e4d`

---

## Cluster #1243: 1 functions (0.04%, cumul 89.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494095` (74 B)

- End VA: `0x4940df`
- Instructions: 37
- Top mnemonics: `{'push': 13, 'mov': 11, 'pop': 4, 'add': 2, 'call': 2, 'xor': 1, 'test': 1, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494095`

---

## Cluster #1244: 1 functions (0.04%, cumul 89.82%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> push -> mov`
- **Top mnemonics**: `add, jne, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4940df` (48 B)

- End VA: `0x49410f`
- Instructions: 21
- Top mnemonics: `{'push': 9, 'jne': 2, 'add': 2, 'call': 2, 'cmp': 1, 'mov': 1, 'test': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4940df`

---

## Cluster #1245: 1 functions (0.04%, cumul 89.85%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x494243` (54 B)

- End VA: `0x494279`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'pop': 4, 'call': 3, 'push': 2, 'and': 1, 'leave': 1, 'ret': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494243`

---

## Cluster #1246: 1 functions (0.04%, cumul 89.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> and`
- **Top mnemonics**: `and`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x494279` (15 B)

- End VA: `0x494288`
- Instructions: 5
- Top mnemonics: `{'mov': 3, 'and': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x494279`

---

## Cluster #1247: 1 functions (0.04%, cumul 89.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494418` (424 B)

- End VA: `0x4945c0`
- Instructions: 175
- Top mnemonics: `{'mov': 35, 'je': 20, 'test': 18, 'push': 14, 'pop': 13, 'cmp': 13, 'add': 12, 'jne': 9}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x494418`

---

## Cluster #1248: 1 functions (0.04%, cumul 89.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `jne, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `or`

### Representative function: `0x49462c` (41 B)

- End VA: `0x494655`
- Instructions: 15
- Top mnemonics: `{'mov': 4, 'jne': 2, 'or': 2, 'push': 1, 'test': 1, 'pop': 1, 'ret': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x49462c`

---

## Cluster #1249: 1 functions (0.04%, cumul 90.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> lea`
- **Top mnemonics**: `int3, lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494688` (62 B)

- End VA: `0x4946c6`
- Instructions: 25
- Top mnemonics: `{'push': 5, 'lea': 5, 'int3': 5, 'mov': 4, 'call': 3, 'and': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494688`

---

## Cluster #1250: 1 functions (0.04%, cumul 90.04%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4947ef` (218 B)

- End VA: `0x4948c9`
- Instructions: 87
- Top mnemonics: `{'mov': 39, 'xor': 6, 'cmp': 6, 'push': 5, 'ror': 5, 'je': 5, 'pop': 4, 'call': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4947ef`

---

## Cluster #1251: 1 functions (0.04%, cumul 90.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> pop`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494973` (13 B)

- End VA: `0x494980`
- Instructions: 6
- Top mnemonics: `{'mov': 1, 'push': 1, 'call': 1, 'pop': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x494973`

---

## Cluster #1252: 1 functions (0.04%, cumul 90.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movsd`
- **Top mnemonics**: `movsd, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x494980` (28 B)

- End VA: `0x49499c`
- Instructions: 10
- Top mnemonics: `{'mov': 2, 'movsd': 2, 'push': 1, 'sub': 1, 'call': 1, 'add': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x494980`

---

## Cluster #1253: 1 functions (0.04%, cumul 90.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494a6c` (132 B)

- End VA: `0x494af0`
- Instructions: 59
- Top mnemonics: `{'mov': 16, 'cmp': 6, 'lea': 5, 'int3': 5, 'push': 4, 'xor': 3, 'je': 3, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494a6c`

---

## Cluster #1254: 1 functions (0.04%, cumul 90.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, sub`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494c30` (64 B)

- End VA: `0x494c70`
- Instructions: 33
- Top mnemonics: `{'int3': 15, 'mov': 5, 'sub': 3, 'je': 2, 'call': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494c30`

---

## Cluster #1255: 1 functions (0.04%, cumul 90.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `and, movsd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `mov`

### Representative function: `0x494c70` (590 B)

- End VA: `0x494ebe`
- Instructions: 154
- Top mnemonics: `{'mov': 37, 'movsd': 21, 'and': 14, 'test': 11, 'je': 10, 'jmp': 9, 'cmp': 6, 'comisd': 5}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x494c70`

---

## Cluster #1256: 1 functions (0.04%, cumul 90.26%)

- **Size bucket**: ?
- **Prologue**: `or -> or -> fadd -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494ebe` (226 B)

- End VA: `0x494fa0`
- Instructions: 79
- Top mnemonics: `{'mov': 12, 'je': 9, 'test': 9, 'int3': 7, 'movsd': 6, 'cmp': 5, 'jmp': 4, 'or': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x494ebe`

---

## Cluster #1257: 1 functions (0.04%, cumul 90.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x494fd0` (256 B)

- End VA: `0x4950d0`
- Instructions: 84
- Top mnemonics: `{'mov': 29, 'push': 7, 'sub': 7, 'call': 7, 'je': 6, 'pop': 6, 'fld': 4, 'ret': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x494fd0`

---

## Cluster #1258: 1 functions (0.04%, cumul 90.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, or`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `nop`

### Representative function: `0x4950d0` (816 B)

- End VA: `0x495400`
- Instructions: 264
- Top mnemonics: `{'mov': 89, 'and': 31, 'or': 25, 'je': 23, 'test': 16, 'xor': 12, 'jmp': 12, 'push': 8}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4950d0`

---

## Cluster #1259: 1 functions (0.04%, cumul 90.37%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4954f6` (217 B)

- End VA: `0x4955cf`
- Instructions: 92
- Top mnemonics: `{'mov': 23, 'push': 12, 'cmp': 11, 'jl': 4, 'nop': 3, 'test': 3, 'jne': 3, 'add': 3}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4954f6`

---

## Cluster #1260: 1 functions (0.04%, cumul 90.40%)

- **Size bucket**: ?
- **Prologue**: `test -> jne -> push -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x495827` (182 B)

- End VA: `0x4958dd`
- Instructions: 62
- Top mnemonics: `{'mov': 14, 'call': 10, 'push': 9, 'pop': 7, 'jne': 4, 'test': 3, 'jmp': 3, 'cmp': 3}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495827`

---

## Cluster #1261: 1 functions (0.04%, cumul 90.44%)

- **Size bucket**: ?
- **Prologue**: `test -> jne -> push -> call`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4958dd` (23 B)

- End VA: `0x4958f4`
- Instructions: 9
- Top mnemonics: `{'push': 2, 'call': 2, 'pop': 2, 'test': 1, 'jne': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4958dd`

---

## Cluster #1262: 1 functions (0.04%, cumul 90.48%)

- **Size bucket**: ?
- **Prologue**: `movabs -> call`
- **Top mnemonics**: `call, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `call`

### Representative function: `0x4958f9` (20 B)

- End VA: `0x49590d`
- Instructions: 2
- Top mnemonics: `{'movabs': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4958f9`

---

## Cluster #1263: 1 functions (0.04%, cumul 90.51%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> and`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x495912` (81 B)

- End VA: `0x495963`
- Instructions: 21
- Top mnemonics: `{'call': 6, 'int3': 5, 'push': 4, 'mov': 3, 'and': 1, 'add': 1, 'ret': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495912`

---

## Cluster #1264: 1 functions (0.04%, cumul 90.55%)

- **Size bucket**: ?
- **Prologue**: `cmp -> je -> xor -> ret`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x495963` (85 B)

- End VA: `0x4959b8`
- Instructions: 35
- Top mnemonics: `{'pop': 7, 'push': 6, 'call': 5, 'ret': 3, 'mov': 2, 'test': 2, 'jne': 2, 'or': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495963`

---

## Cluster #1265: 1 functions (0.04%, cumul 90.59%)

- **Size bucket**: ?
- **Prologue**: `movabs -> cmp -> je -> call`
- **Top mnemonics**: `call, je, movabs`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x495a1d` (44 B)

- End VA: `0x495a49`
- Instructions: 10
- Top mnemonics: `{'movabs': 2, 'je': 2, 'call': 2, 'test': 2, 'cmp': 1, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495a1d`

---

## Cluster #1266: 1 functions (0.04%, cumul 90.62%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x495b6c` (129 B)

- End VA: `0x495bed`
- Instructions: 63
- Top mnemonics: `{'push': 22, 'mov': 6, 'test': 6, 'call': 6, 'pop': 6, 'je': 5, 'add': 4, 'xor': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495b6c`

---

## Cluster #1267: 1 functions (0.04%, cumul 90.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x495c15` (62 B)

- End VA: `0x495c53`
- Instructions: 24
- Top mnemonics: `{'mov': 6, 'call': 4, 'push': 3, 'test': 3, 'pop': 3, 'jne': 2, 'je': 1, 'xor': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495c15`

---

## Cluster #1268: 1 functions (0.04%, cumul 90.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x495c53` (185 B)

- End VA: `0x495d0c`
- Instructions: 78
- Top mnemonics: `{'mov': 32, 'push': 13, 'pop': 6, 'call': 4, 'test': 4, 'imul': 2, 'sub': 2, 'sbb': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x495c53`

---

## Cluster #1269: 1 functions (0.04%, cumul 90.73%)

- **Size bucket**: ?
- **Prologue**: `xor -> push -> push -> push`
- **Top mnemonics**: `call, push, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x495eea` (16 B)

- End VA: `0x495efa`
- Instructions: 9
- Top mnemonics: `{'push': 5, 'xor': 1, 'call': 1, 'add': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 120
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x495eea`

---

## Cluster #1270: 1 functions (0.04%, cumul 90.77%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> test -> je`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x495efa` (52 B)

- End VA: `0x495f2e`
- Instructions: 20
- Top mnemonics: `{'push': 8, 'call': 4, 'pop': 2, 'test': 1, 'je': 1, 'int': 1, 'mov': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 203

### All 1 VAs in cluster:

`0x495efa`

---

## Cluster #1271: 1 functions (0.04%, cumul 90.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x495f2e` (313 B)

- End VA: `0x496067`
- Instructions: 76
- Top mnemonics: `{'mov': 30, 'push': 12, 'call': 8, 'lea': 6, 'pop': 4, 'cmp': 2, 'je': 2, 'test': 2}`
- Direct calls: 5
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x495f2e`

---

## Cluster #1272: 1 functions (0.04%, cumul 90.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x496076` (125 B)

- End VA: `0x4960f3`
- Instructions: 45
- Top mnemonics: `{'push': 13, 'mov': 10, 'call': 5, 'test': 4, 'pop': 3, 'jne': 2, 'je': 2, 'add': 1}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 65

### All 1 VAs in cluster:

`0x496076`

---

## Cluster #1273: 1 functions (0.04%, cumul 90.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4960f3` (41 B)

- End VA: `0x49611c`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'push': 2, 'call': 2, 'pop': 2, 'ret': 2, 'cmp': 1, 'jne': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4960f3`

---

## Cluster #1274: 1 functions (0.04%, cumul 90.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> test`
- **Top mnemonics**: `push, sub`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4961b0` (49 B)

- End VA: `0x4961e1`
- Instructions: 18
- Top mnemonics: `{'mov': 3, 'push': 3, 'sub': 2, 'pop': 2, 'test': 1, 'je': 1, 'imul': 1, 'lea': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4961b0`

---

## Cluster #1275: 1 functions (0.04%, cumul 90.95%)

- **Size bucket**: ?
- **Prologue**: `call -> push -> call -> pop`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49620f` (23 B)

- End VA: `0x496226`
- Instructions: 9
- Top mnemonics: `{'call': 3, 'push': 2, 'pop': 2, 'ret': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49620f`

---

## Cluster #1276: 1 functions (0.04%, cumul 90.99%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x49633f` (908 B)

- End VA: `0x4966cb`
- Instructions: 284
- Top mnemonics: `{'mov': 91, 'push': 38, 'call': 29, 'cmp': 18, 'je': 18, 'test': 15, 'jmp': 13, 'jne': 10}`
- Direct calls: 24
- Indirect calls: 5
- IAT refs: []
- Callers: 4
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x49633f`

---

## Cluster #1277: 1 functions (0.04%, cumul 91.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x496748` (343 B)

- End VA: `0x49689f`
- Instructions: 119
- Top mnemonics: `{'mov': 30, 'push': 20, 'cmp': 8, 'jmp': 7, 'call': 6, 'test': 5, 'jne': 5, 'add': 4}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x496748`

---

## Cluster #1278: 1 functions (0.04%, cumul 91.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49689f` (339 B)

- End VA: `0x4969f2`
- Instructions: 120
- Top mnemonics: `{'mov': 42, 'push': 13, 'cmp': 12, 'je': 8, 'jmp': 8, 'jne': 5, 'test': 4, 'add': 4}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49689f`

---

## Cluster #1279: 1 functions (0.04%, cumul 91.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4969f2` (448 B)

- End VA: `0x496bb2`
- Instructions: 158
- Top mnemonics: `{'mov': 53, 'push': 22, 'pop': 12, 'cmp': 12, 'je': 8, 'jmp': 8, 'movzx': 6, 'jne': 5}`
- Direct calls: 1
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4969f2`

---

## Cluster #1280: 1 functions (0.04%, cumul 91.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x496bb2` (326 B)

- End VA: `0x496cf8`
- Instructions: 114
- Top mnemonics: `{'mov': 30, 'cmp': 16, 'jmp': 13, 'je': 12, 'push': 8, 'jne': 7, 'pop': 6, 'call': 5}`
- Direct calls: 1
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x496bb2`

---

## Cluster #1281: 1 functions (0.04%, cumul 91.17%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x496d4a` (45 B)

- End VA: `0x496d77`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'push': 2, 'call': 2, 'pop': 2, 'test': 1, 'jne': 1, 'ret': 1, 'movabs': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x496d4a`

---

## Cluster #1282: 1 functions (0.04%, cumul 91.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x496d77` (217 B)

- End VA: `0x496e50`
- Instructions: 75
- Top mnemonics: `{'mov': 26, 'int3': 8, 'cmp': 7, 'push': 6, 'jmp': 5, 'je': 4, 'and': 3, 'jne': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x496d77`

---

## Cluster #1283: 1 functions (0.04%, cumul 91.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x496f54` (98 B)

- End VA: `0x496fb6`
- Instructions: 42
- Top mnemonics: `{'mov': 7, 'cmp': 6, 'test': 4, 'je': 4, 'push': 3, 'movzx': 2, 'xor': 2, 'jb': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x496f54`

---

## Cluster #1284: 1 functions (0.04%, cumul 91.28%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49707a` (92 B)

- End VA: `0x4970d6`
- Instructions: 39
- Top mnemonics: `{'mov': 7, 'cmp': 6, 'push': 4, 'pop': 4, 'lea': 3, 'xor': 2, 'ja': 2, 'jne': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49707a`

---

## Cluster #1285: 1 functions (0.04%, cumul 91.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x497184` (313 B)

- End VA: `0x4972bd`
- Instructions: 121
- Top mnemonics: `{'push': 25, 'mov': 20, 'pop': 14, 'call': 13, 'cmp': 6, 'xor': 5, 'je': 5, 'test': 4}`
- Direct calls: 12
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x497184`

---

## Cluster #1286: 1 functions (0.04%, cumul 91.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `jmp`

### Representative function: `0x4972bd` (256 B)

- End VA: `0x4973bd`
- Instructions: 98
- Top mnemonics: `{'push': 30, 'call': 14, 'mov': 11, 'pop': 8, 'lea': 6, 'test': 4, 'jne': 4, 'jmp': 4}`
- Direct calls: 11
- Indirect calls: 3
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4972bd`

---

## Cluster #1287: 1 functions (0.04%, cumul 91.39%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4973bd` (370 B)

- End VA: `0x49752f`
- Instructions: 135
- Top mnemonics: `{'push': 35, 'mov': 33, 'call': 14, 'xor': 7, 'je': 7, 'test': 6, 'lea': 6, 'pop': 6}`
- Direct calls: 10
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4973bd`

---

## Cluster #1288: 1 functions (0.04%, cumul 91.43%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x497a30` (80 B)

- End VA: `0x497a80`
- Instructions: 40
- Top mnemonics: `{'mov': 8, 'lea': 6, 'int3': 5, 'push': 4, 'pop': 4, 'cmp': 3, 'movzx': 2, 'cmova': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x497a30`

---

## Cluster #1289: 1 functions (0.04%, cumul 91.47%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x497a80` (40 B)

- End VA: `0x497aa8`
- Instructions: 13
- Top mnemonics: `{'mov': 4, 'cmp': 2, 'call': 2, 'push': 1, 'je': 1, 'jne': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x497a80`

---

## Cluster #1290: 1 functions (0.04%, cumul 91.50%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x497adf` (540 B)

- End VA: `0x497cfb`
- Instructions: 196
- Top mnemonics: `{'mov': 46, 'push': 45, 'je': 12, 'call': 11, 'jmp': 10, 'test': 9, 'lea': 9, 'sub': 8}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x497adf`

---

## Cluster #1291: 1 functions (0.04%, cumul 91.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4982bc` (219 B)

- End VA: `0x498397`
- Instructions: 76
- Top mnemonics: `{'mov': 24, 'push': 9, 'cmp': 6, 'lea': 5, 'call': 4, 'stosd': 3, 'jb': 3, 'pop': 3}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4982bc`

---

## Cluster #1292: 1 functions (0.04%, cumul 91.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x498397` (233 B)

- End VA: `0x498480`
- Instructions: 81
- Top mnemonics: `{'mov': 23, 'push': 10, 'add': 6, 'lea': 5, 'cmp': 5, 'call': 4, 'pop': 4, 'stosd': 3}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x498397`

---

## Cluster #1293: 1 functions (0.04%, cumul 91.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x498480` (306 B)

- End VA: `0x4985b2`
- Instructions: 103
- Top mnemonics: `{'mov': 26, 'push': 18, 'add': 7, 'cmp': 6, 'lea': 6, 'call': 5, 'pop': 4, 'xor': 3}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x498480`

---

## Cluster #1294: 1 functions (0.04%, cumul 91.65%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `call`

### Representative function: `0x498630` (66 B)

- End VA: `0x498672`
- Instructions: 28
- Top mnemonics: `{'push': 9, 'mov': 6, 'call': 2, 'test': 2, 'je': 2, 'cmp': 2, 'sub': 1, 'lea': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x498630`

---

## Cluster #1295: 1 functions (0.04%, cumul 91.68%)

- **Size bucket**: ?
- **Prologue**: `add -> mov -> test -> je`
- **Top mnemonics**: `add, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x498672` (41 B)

- End VA: `0x49869b`
- Instructions: 13
- Top mnemonics: `{'mov': 7, 'add': 1, 'test': 1, 'je': 1, 'jmp': 1, 'and': 1, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x498672`

---

## Cluster #1296: 1 functions (0.04%, cumul 91.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> mov -> jne`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49869b` (480 B)

- End VA: `0x49887b`
- Instructions: 194
- Top mnemonics: `{'mov': 57, 'cmp': 15, 'jmp': 14, 'test': 14, 'je': 12, 'push': 10, 'add': 8, 'or': 7}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x49869b`

---

## Cluster #1297: 1 functions (0.04%, cumul 91.76%)

- **Size bucket**: ?
- **Prologue**: `call -> test -> je -> push`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49914e` (82 B)

- End VA: `0x4991a0`
- Instructions: 37
- Top mnemonics: `{'int3': 15, 'push': 7, 'call': 5, 'test': 3, 'je': 3, 'pop': 2, 'int': 1, 'add': 1}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 17

### All 1 VAs in cluster:

`0x49914e`

---

## Cluster #1298: 1 functions (0.04%, cumul 91.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x499269` (143 B)

- End VA: `0x4992f8`
- Instructions: 55
- Top mnemonics: `{'mov': 16, 'push': 11, 'pop': 8, 'call': 6, 'test': 2, 'xor': 2, 'jmp': 2, 'jne': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x499269`

---

## Cluster #1299: 1 functions (0.04%, cumul 91.83%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x499456` (35 B)

- End VA: `0x499479`
- Instructions: 18
- Top mnemonics: `{'mov': 5, 'and': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'jne': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x499456`

---

## Cluster #1300: 1 functions (0.04%, cumul 91.87%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4997a7` (60 B)

- End VA: `0x4997e3`
- Instructions: 25
- Top mnemonics: `{'mov': 7, 'pop': 4, 'call': 3, 'ret': 3, 'push': 2, 'test': 1, 'jne': 1, 'or': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4997a7`

---

## Cluster #1301: 1 functions (0.04%, cumul 91.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4997ee` (89 B)

- End VA: `0x499847`
- Instructions: 33
- Top mnemonics: `{'mov': 7, 'call': 5, 'pop': 4, 'push': 3, 'jne': 3, 'cmp': 2, 'or': 2, 'ret': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4997ee`

---

## Cluster #1302: 1 functions (0.04%, cumul 91.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `cmp, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x499847` (211 B)

- End VA: `0x49991a`
- Instructions: 75
- Top mnemonics: `{'mov': 21, 'cmp': 9, 'pop': 8, 'call': 7, 'je': 7, 'push': 6, 'xor': 5, 'jmp': 4}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x499847`

---

## Cluster #1303: 1 functions (0.04%, cumul 91.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49a006` (52 B)

- End VA: `0x49a03a`
- Instructions: 21
- Top mnemonics: `{'mov': 7, 'push': 4, 'add': 3, 'pop': 2, 'ret': 2, 'jns': 1, 'movzx': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49a006`

---

## Cluster #1304: 1 functions (0.04%, cumul 92.01%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49a380` (464 B)

- End VA: `0x49a550`
- Instructions: 155
- Top mnemonics: `{'mov': 37, 'int3': 15, 'pop': 12, 'movsd': 10, 'push': 9, 'and': 9, 'je': 6, 'test': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x49a380`

---

## Cluster #1305: 1 functions (0.04%, cumul 92.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movsd`
- **Top mnemonics**: `and, movsd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49a5d0` (270 B)

- End VA: `0x49a6de`
- Instructions: 83
- Top mnemonics: `{'mov': 25, 'and': 7, 'movsd': 6, 'pop': 5, 'or': 5, 'push': 4, 'sub': 3, 'test': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49a5d0`

---

## Cluster #1306: 1 functions (0.04%, cumul 92.09%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49a78a` (105 B)

- End VA: `0x49a7f3`
- Instructions: 42
- Top mnemonics: `{'mov': 10, 'cmp': 6, 'je': 4, 'add': 4, 'push': 3, 'xorps': 2, 'movlpd': 2, 'jne': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49a78a`

---

## Cluster #1307: 1 functions (0.04%, cumul 92.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49a7f3` (454 B)

- End VA: `0x49a9b9`
- Instructions: 132
- Top mnemonics: `{'mov': 28, 'push': 24, 'cmp': 15, 'jne': 8, 'call': 7, 'add': 6, 'lea': 6, 'pop': 4}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49a7f3`

---

## Cluster #1308: 1 functions (0.04%, cumul 92.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49add7` (137 B)

- End VA: `0x49ae60`
- Instructions: 49
- Top mnemonics: `{'mov': 15, 'push': 11, 'pop': 7, 'call': 5, 'cmp': 1, 'jne': 1, 'xor': 1, 'add': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49add7`

---

## Cluster #1309: 1 functions (0.04%, cumul 92.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jo`

### Representative function: `0x49b310` (139 B)

- End VA: `0x49b39b`
- Instructions: 14
- Top mnemonics: `{'push': 4, 'mov': 3, 'cmp': 2, 'lea': 1, 'jne': 1, 'ja': 1, 'movabs': 1, 'jo': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49b310`

---

## Cluster #1310: 1 functions (0.04%, cumul 92.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x49b3f0` (1088 B)

- End VA: `0x49b830`
- Instructions: 319
- Top mnemonics: `{'mov': 133, 'cmp': 24, 'push': 22, 'sub': 19, 'add': 14, 'test': 13, 'call': 13, 'je': 10}`
- Direct calls: 4
- Indirect calls: 9
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49b3f0`

---

## Cluster #1311: 1 functions (0.04%, cumul 92.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49b873` (155 B)

- End VA: `0x49b90e`
- Instructions: 72
- Top mnemonics: `{'push': 26, 'pop': 9, 'call': 7, 'je': 7, 'mov': 5, 'cmp': 5, 'test': 3, 'jmp': 2}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49b873`

---

## Cluster #1312: 1 functions (0.04%, cumul 92.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49b90e` (351 B)

- End VA: `0x49ba6d`
- Instructions: 140
- Top mnemonics: `{'mov': 39, 'push': 27, 'add': 12, 'je': 10, 'call': 9, 'pop': 9, 'test': 6, 'lea': 5}`
- Direct calls: 9
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49b90e`

---

## Cluster #1313: 1 functions (0.04%, cumul 92.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49bbcb` (160 B)

- End VA: `0x49bc6b`
- Instructions: 63
- Top mnemonics: `{'push': 20, 'mov': 16, 'call': 5, 'add': 4, 'test': 3, 'jmp': 3, 'pop': 3, 'jne': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49bbcb`

---

## Cluster #1314: 1 functions (0.04%, cumul 92.38%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> test -> jne`
- **Top mnemonics**: `je, jne, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49bcd0` (144 B)

- End VA: `0x49bd60`
- Instructions: 62
- Top mnemonics: `{'test': 10, 'jne': 9, 'je': 8, 'mov': 7, 'cmp': 7, 'int3': 7, 'add': 6, 'ret': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49bcd0`

---

## Cluster #1315: 1 functions (0.04%, cumul 92.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> jmp -> lea`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49bd60` (256 B)

- End VA: `0x49be60`
- Instructions: 98
- Top mnemonics: `{'mov': 24, 'test': 16, 'je': 14, 'add': 8, 'int3': 8, 'jmp': 7, 'lea': 5, 'xor': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49bd60`

---

## Cluster #1316: 1 functions (0.04%, cumul 92.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49be60` (144 B)

- End VA: `0x49bef0`
- Instructions: 57
- Top mnemonics: `{'mov': 15, 'pop': 11, 'call': 6, 'test': 5, 'ret': 4, 'push': 3, 'je': 3, 'jne': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 18

### All 1 VAs in cluster:

`0x49be60`

---

## Cluster #1317: 1 functions (0.04%, cumul 92.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49bf41` (207 B)

- End VA: `0x49c010`
- Instructions: 81
- Top mnemonics: `{'push': 19, 'mov': 15, 'call': 11, 'pop': 6, 'cmp': 5, 'int3': 5, 'jmp': 3, 'test': 3}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49bf41`

---

## Cluster #1318: 1 functions (0.04%, cumul 92.53%)

- **Size bucket**: ?
- **Prologue**: `mov -> test -> je -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49c010` (144 B)

- End VA: `0x49c0a0`
- Instructions: 51
- Top mnemonics: `{'mov': 9, 'test': 8, 'je': 7, 'lea': 6, 'int3': 5, 'add': 4, 'sub': 4, 'ret': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 1 VAs in cluster:

`0x49c010`

---

## Cluster #1319: 1 functions (0.04%, cumul 92.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> test -> je`
- **Top mnemonics**: `add, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49c120` (368 B)

- End VA: `0x49c290`
- Instructions: 154
- Top mnemonics: `{'mov': 30, 'je': 15, 'add': 14, 'push': 13, 'test': 12, 'int3': 12, 'jne': 11, 'pop': 10}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x49c120`

---

## Cluster #1320: 1 functions (0.04%, cumul 92.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49c97a` (178 B)

- End VA: `0x49ca2c`
- Instructions: 66
- Top mnemonics: `{'mov': 26, 'push': 8, 'cmp': 6, 'lea': 4, 'jne': 4, 'call': 4, 'pop': 4, 'xor': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49c97a`

---

## Cluster #1321: 1 functions (0.04%, cumul 92.64%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> call`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49cd12` (60 B)

- End VA: `0x49cd4e`
- Instructions: 18
- Top mnemonics: `{'call': 5, 'mov': 4, 'push': 2, 'test': 1, 'je': 1, 'and': 1, 'jmp': 1, 'xor': 1}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x49cd12`

---

## Cluster #1322: 1 functions (0.04%, cumul 92.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49cfd6` (244 B)

- End VA: `0x49d0ca`
- Instructions: 98
- Top mnemonics: `{'mov': 21, 'cmp': 11, 'je': 8, 'push': 7, 'jne': 7, 'pop': 7, 'lea': 4, 'nop': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49cfd6`

---

## Cluster #1323: 1 functions (0.04%, cumul 92.71%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49d1fe` (274 B)

- End VA: `0x49d310`
- Instructions: 106
- Top mnemonics: `{'mov': 32, 'push': 14, 'pop': 9, 'call': 6, 'add': 6, 'cmp': 5, 'jmp': 3, 'xor': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49d1fe`

---

## Cluster #1324: 1 functions (0.04%, cumul 92.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49d3e0` (304 B)

- End VA: `0x49d510`
- Instructions: 129
- Top mnemonics: `{'mov': 15, 'cmp': 14, 'int3': 14, 'je': 11, 'add': 9, 'jmp': 7, 'sub': 7, 'jne': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 30

### All 1 VAs in cluster:

`0x49d3e0`

---

## Cluster #1325: 1 functions (0.04%, cumul 92.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49d510` (480 B)

- End VA: `0x49d6f0`
- Instructions: 198
- Top mnemonics: `{'cmp': 30, 'mov': 29, 'je': 18, 'pop': 15, 'add': 13, 'jne': 13, 'sub': 13, 'lea': 11}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 11

### All 1 VAs in cluster:

`0x49d510`

---

## Cluster #1326: 1 functions (0.04%, cumul 92.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movabs`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49d6f0` (352 B)

- End VA: `0x49d850`
- Instructions: 138
- Top mnemonics: `{'mov': 29, 'cmp': 24, 'je': 12, 'sub': 11, 'jne': 11, 'add': 9, 'pop': 9, 'and': 6}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49d6f0`

---

## Cluster #1327: 1 functions (0.04%, cumul 92.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49d850` (80 B)

- End VA: `0x49d8a0`
- Instructions: 43
- Top mnemonics: `{'int3': 13, 'mov': 5, 'jne': 3, 'pop': 3, 'sub': 3, 'movzx': 3, 'push': 2, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 14

### All 1 VAs in cluster:

`0x49d850`

---

## Cluster #1328: 1 functions (0.04%, cumul 92.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49d8f0` (272 B)

- End VA: `0x49da00`
- Instructions: 121
- Top mnemonics: `{'mov': 28, 'pop': 21, 'test': 11, 'jne': 11, 'int3': 9, 'ret': 6, 'push': 5, 'je': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 27

### All 1 VAs in cluster:

`0x49d8f0`

---

## Cluster #1329: 1 functions (0.04%, cumul 92.93%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> movabs -> jne`
- **Top mnemonics**: `call, jne, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49da46` (51 B)

- End VA: `0x49da79`
- Instructions: 17
- Top mnemonics: `{'push': 3, 'call': 3, 'jne': 2, 'ret': 2, 'pop': 2, 'movabs': 1, 'xor': 1, 'test': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49da46`

---

## Cluster #1330: 1 functions (0.04%, cumul 92.97%)

- **Size bucket**: ?
- **Prologue**: `movabs -> adc -> movabs -> add`
- **Top mnemonics**: `adc, add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x49da79` (30 B)

- End VA: `0x49da97`
- Instructions: 4
- Top mnemonics: `{'movabs': 2, 'adc': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Hot constants: `0x4d267005c7590000`
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49da79`

---

## Cluster #1331: 1 functions (0.04%, cumul 93.00%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> xor -> ret`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49daa5` (146 B)

- End VA: `0x49db37`
- Instructions: 60
- Top mnemonics: `{'push': 14, 'pop': 13, 'call': 8, 'mov': 5, 'jne': 4, 'xor': 4, 'test': 4, 'cmp': 2}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49daa5`

---

## Cluster #1332: 1 functions (0.04%, cumul 93.04%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> xor -> ret`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49db37` (85 B)

- End VA: `0x49db8c`
- Instructions: 34
- Top mnemonics: `{'push': 6, 'mov': 5, 'pop': 5, 'call': 4, 'cmp': 3, 'ret': 3, 'xor': 2, 'je': 2}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49db37`

---

## Cluster #1333: 1 functions (0.04%, cumul 93.08%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49db8c` (212 B)

- End VA: `0x49dc60`
- Instructions: 64
- Top mnemonics: `{'mov': 17, 'push': 15, 'call': 8, 'cmp': 5, 'pop': 5, 'add': 3, 'je': 2, 'jmp': 2}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49db8c`

---

## Cluster #1334: 1 functions (0.04%, cumul 93.11%)

- **Size bucket**: ?
- **Prologue**: `call -> cmp -> jle -> call`
- **Top mnemonics**: `call, cmp, jle`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49dc60` (26 B)

- End VA: `0x49dc7a`
- Instructions: 8
- Top mnemonics: `{'call': 3, 'cmp': 1, 'jle': 1, 'dec': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49dc60`

---

## Cluster #1335: 1 functions (0.04%, cumul 93.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> mov`
- **Top mnemonics**: `push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49dcc0` (59 B)

- End VA: `0x49dcfb`
- Instructions: 19
- Top mnemonics: `{'mov': 9, 'push': 3, 'ret': 2, 'int3': 2, 'pop': 2, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49dcc0`

---

## Cluster #1336: 1 functions (0.04%, cumul 93.19%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> add`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49dcfb` (31 B)

- End VA: `0x49dd1a`
- Instructions: 15
- Top mnemonics: `{'push': 3, 'pop': 3, 'mov': 2, 'add': 1, 'lea': 1, 'call': 1, 'neg': 1, 'sbb': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49dcfb`

---

## Cluster #1337: 1 functions (0.04%, cumul 93.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49de6e` (123 B)

- End VA: `0x49dee9`
- Instructions: 40
- Top mnemonics: `{'mov': 7, 'cmp': 7, 'call': 5, 'push': 4, 'pop': 4, 'jne': 4, 'je': 4, 'test': 2}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49de6e`

---

## Cluster #1338: 1 functions (0.04%, cumul 93.26%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49dee9` (74 B)

- End VA: `0x49df33`
- Instructions: 25
- Top mnemonics: `{'cmp': 6, 'mov': 5, 'jne': 4, 'je': 2, 'xor': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49dee9`

---

## Cluster #1339: 1 functions (0.04%, cumul 93.30%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49df33` (154 B)

- End VA: `0x49dfcd`
- Instructions: 63
- Top mnemonics: `{'mov': 28, 'push': 7, 'test': 5, 'add': 5, 'pop': 3, 'sub': 2, 'jle': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49df33`

---

## Cluster #1340: 1 functions (0.04%, cumul 93.33%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> call`
- **Top mnemonics**: `call, int3`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49dfcd` (66 B)

- End VA: `0x49e00f`
- Instructions: 21
- Top mnemonics: `{'call': 6, 'int3': 6, 'mov': 4, 'push': 3, 'cmp': 1, 'jne': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49dfcd`

---

## Cluster #1341: 1 functions (0.04%, cumul 93.37%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> push`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49e018` (142 B)

- End VA: `0x49e0a6`
- Instructions: 64
- Top mnemonics: `{'test': 12, 'je': 12, 'mov': 10, 'push': 4, 'cmp': 4, 'jne': 4, 'xor': 4, 'pop': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49e018`

---

## Cluster #1342: 1 functions (0.04%, cumul 93.41%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49e0a6` (318 B)

- End VA: `0x49e1e4`
- Instructions: 115
- Top mnemonics: `{'mov': 19, 'push': 15, 'test': 15, 'je': 14, 'pop': 9, 'call': 8, 'cmp': 6, 'jmp': 6}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49e0a6`

---

## Cluster #1343: 1 functions (0.04%, cumul 93.44%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49e1e4` (414 B)

- End VA: `0x49e382`
- Instructions: 152
- Top mnemonics: `{'push': 41, 'mov': 21, 'cmp': 14, 'call': 13, 'pop': 13, 'je': 7, 'jne': 7, 'add': 5}`
- Direct calls: 11
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49e1e4`

---

## Cluster #1344: 1 functions (0.04%, cumul 93.48%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49e382` (931 B)

- End VA: `0x49e725`
- Instructions: 297
- Top mnemonics: `{'mov': 64, 'push': 55, 'cmp': 38, 'call': 29, 'jne': 18, 'je': 15, 'add': 12, 'pop': 12}`
- Direct calls: 29
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x49e382`

---

## Cluster #1345: 1 functions (0.04%, cumul 93.52%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49e725` (129 B)

- End VA: `0x49e7a6`
- Instructions: 51
- Top mnemonics: `{'push': 26, 'mov': 6, 'call': 6, 'pop': 4, 'cmp': 2, 'je': 2, 'add': 2, 'cmovne': 1}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49e725`

---

## Cluster #1346: 1 functions (0.04%, cumul 93.55%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49e7a6` (314 B)

- End VA: `0x49e8e0`
- Instructions: 115
- Top mnemonics: `{'push': 31, 'mov': 22, 'cmp': 11, 'call': 7, 'add': 7, 'je': 6, 'int3': 5, 'lea': 4}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49e7a6`

---

## Cluster #1347: 1 functions (0.04%, cumul 93.59%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> sub -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49e8e0` (76 B)

- End VA: `0x49e92c`
- Instructions: 34
- Top mnemonics: `{'mov': 10, 'push': 9, 'pop': 6, 'call': 3, 'sub': 1, 'add': 1, 'cmp': 1, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49e8e0`

---

## Cluster #1348: 1 functions (0.04%, cumul 93.63%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> cmp -> je`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49e92c` (48 B)

- End VA: `0x49e95c`
- Instructions: 16
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'push': 2, 'pop': 2, 'je': 1, 'jb': 1, 'jbe': 1, 'int': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49e92c`

---

## Cluster #1349: 1 functions (0.04%, cumul 93.66%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> xor`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49e95c` (60 B)

- End VA: `0x49e998`
- Instructions: 23
- Top mnemonics: `{'push': 5, 'add': 3, 'mov': 2, 'xor': 2, 'call': 2, 'pop': 2, 'test': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49e95c`

---

## Cluster #1350: 1 functions (0.04%, cumul 93.70%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> test -> je`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49e998` (56 B)

- End VA: `0x49e9d0`
- Instructions: 26
- Top mnemonics: `{'int3': 9, 'push': 3, 'mov': 2, 'sub': 2, 'pop': 2, 'test': 1, 'je': 1, 'imul': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49e998`

---

## Cluster #1351: 1 functions (0.04%, cumul 93.74%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> xor`
- **Top mnemonics**: `add, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49ea10` (80 B)

- End VA: `0x49ea60`
- Instructions: 45
- Top mnemonics: `{'int3': 13, 'mov': 6, 'add': 5, 'push': 4, 'pop': 4, 'cmp': 3, 'jb': 3, 'xor': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x49ea10`

---

## Cluster #1352: 1 functions (0.04%, cumul 93.77%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x49ea60` (192 B)

- End VA: `0x49eb20`
- Instructions: 10
- Top mnemonics: `{'push': 7, 'movabs': 2, 'mov': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ea60`

---

## Cluster #1353: 1 functions (0.04%, cumul 93.81%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49eb20` (240 B)

- End VA: `0x49ec10`
- Instructions: 79
- Top mnemonics: `{'mov': 23, 'push': 15, 'int3': 11, 'pop': 5, 'cmp': 4, 'call': 4, 'je': 3, 'xor': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x49eb20`

---

## Cluster #1354: 1 functions (0.04%, cumul 93.85%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> push -> push`
- **Top mnemonics**: `int3, push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49ec10` (32 B)

- End VA: `0x49ec30`
- Instructions: 25
- Top mnemonics: `{'int3': 9, 'xor': 5, 'push': 4, 'pop': 4, 'mov': 1, 'call': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ec10`

---

## Cluster #1355: 1 functions (0.04%, cumul 93.88%)

- **Size bucket**: ?
- **Prologue**: `mov -> mov -> mov -> push`
- **Top mnemonics**: `int3, xor`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49ec30` (32 B)

- End VA: `0x49ec50`
- Instructions: 18
- Top mnemonics: `{'int3': 7, 'xor': 5, 'mov': 3, 'push': 1, 'call': 1, 'jmp': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ec30`

---

## Cluster #1356: 1 functions (0.04%, cumul 93.92%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `int3, pop, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x49ec50` (32 B)

- End VA: `0x49ec70`
- Instructions: 21
- Top mnemonics: `{'push': 8, 'int3': 6, 'pop': 4, 'mov': 1, 'call': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ec50`

---

## Cluster #1357: 1 functions (0.04%, cumul 93.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, je, sub`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49ee5d` (211 B)

- End VA: `0x49ef30`
- Instructions: 83
- Top mnemonics: `{'je': 15, 'sub': 15, 'int3': 13, 'mov': 8, 'cmp': 4, 'jmp': 4, 'ret': 4, 'push': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ee5d`

---

## Cluster #1358: 1 functions (0.04%, cumul 93.99%)

- **Size bucket**: ?
- **Prologue**: `movabs -> or -> add -> or`
- **Top mnemonics**: `add, movabs, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49ef30` (26 B)

- End VA: `0x49ef4a`
- Instructions: 6
- Top mnemonics: `{'or': 2, 'movabs': 1, 'add': 1, 'mov': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49ef30`

---

## Cluster #1359: 1 functions (0.04%, cumul 94.03%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> and`
- **Top mnemonics**: `call, int3, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49ef58` (67 B)

- End VA: `0x49ef9b`
- Instructions: 23
- Top mnemonics: `{'int3': 6, 'call': 4, 'test': 2, 'je': 2, 'push': 1, 'mov': 1, 'and': 1, 'movabs': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49ef58`

---

## Cluster #1360: 1 functions (0.04%, cumul 94.07%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x49ef9b` (140 B)

- End VA: `0x49f027`
- Instructions: 7
- Top mnemonics: `{'push': 1, 'mov': 1, 'call': 1, 'cmp': 1, 'je': 1, 'and': 1, 'movabs': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 9
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49ef9b`

---

## Cluster #1361: 1 functions (0.04%, cumul 94.10%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> call -> movabs`
- **Top mnemonics**: `call, int3, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49f027` (106 B)

- End VA: `0x49f091`
- Instructions: 39
- Top mnemonics: `{'call': 6, 'push': 5, 'int3': 5, 'mov': 4, 'je': 4, 'cmp': 3, 'pop': 3, 'test': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49f027`

---

## Cluster #1362: 1 functions (0.04%, cumul 94.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49f175` (205 B)

- End VA: `0x49f242`
- Instructions: 69
- Top mnemonics: `{'mov': 19, 'push': 19, 'call': 12, 'lea': 10, 'pop': 3, 'sub': 1, 'cmp': 1, 'je': 1}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49f175`

---

## Cluster #1363: 1 functions (0.04%, cumul 94.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x49f242` (168 B)

- End VA: `0x49f2ea`
- Instructions: 62
- Top mnemonics: `{'push': 21, 'call': 13, 'pop': 8, 'mov': 5, 'xor': 4, 'test': 3, 'jne': 3, 'ret': 2}`
- Direct calls: 9
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49f242`

---

## Cluster #1364: 1 functions (0.04%, cumul 94.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x49f4e1` (63 B)

- End VA: `0x49f520`
- Instructions: 32
- Top mnemonics: `{'int3': 14, 'mov': 7, 'push': 2, 'pop': 2, 'cmp': 1, 'je': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49f4e1`

---

## Cluster #1365: 1 functions (0.04%, cumul 94.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49f520` (262 B)

- End VA: `0x49f626`
- Instructions: 117
- Top mnemonics: `{'int3': 24, 'mov': 20, 'pop': 13, 'push': 12, 'call': 8, 'test': 6, 'ret': 6, 'je': 5}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 23

### All 1 VAs in cluster:

`0x49f520`

---

## Cluster #1366: 1 functions (0.04%, cumul 94.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> mov`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49f626` (31 B)

- End VA: `0x49f645`
- Instructions: 14
- Top mnemonics: `{'mov': 3, 'call': 3, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1, 'je': 1, 'xor': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49f626`

---

## Cluster #1367: 1 functions (0.04%, cumul 94.32%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov`
- **Top mnemonics**: `push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49f726` (13 B)

- End VA: `0x49f733`
- Instructions: 3
- Top mnemonics: `{'mov': 2, 'push': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49f726`

---

## Cluster #1368: 1 functions (0.04%, cumul 94.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49f9a5` (61 B)

- End VA: `0x49f9e2`
- Instructions: 21
- Top mnemonics: `{'push': 5, 'mov': 4, 'call': 3, 'je': 2, 'test': 2, 'cmp': 1, 'jne': 1, 'add': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49f9a5`

---

## Cluster #1369: 1 functions (0.04%, cumul 94.40%)

- **Size bucket**: ?
- **Prologue**: `call -> test -> setne -> ret`
- **Top mnemonics**: `call, setne, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49fa80` (11 B)

- End VA: `0x49fa8b`
- Instructions: 4
- Top mnemonics: `{'call': 1, 'test': 1, 'setne': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x49fa80`

---

## Cluster #1370: 1 functions (0.04%, cumul 94.43%)

- **Size bucket**: ?
- **Prologue**: `call -> call -> call -> call`
- **Top mnemonics**: `call, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x49fa8b` (55 B)

- End VA: `0x49fac2`
- Instructions: 11
- Top mnemonics: `{'call': 10, 'jmp': 1}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49fa8b`

---

## Cluster #1371: 1 functions (0.04%, cumul 94.47%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> shr -> test`
- **Top mnemonics**: `add, push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49fac2` (49 B)

- End VA: `0x49faf3`
- Instructions: 14
- Top mnemonics: `{'push': 4, 'add': 2, 'test': 2, 'movabs': 1, 'shr': 1, 'jne': 1, 'call': 1, 'setne': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49fac2`

---

## Cluster #1372: 1 functions (0.04%, cumul 94.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x49faf3` (99 B)

- End VA: `0x49fb56`
- Instructions: 35
- Top mnemonics: `{'push': 13, 'call': 5, 'test': 3, 'mov': 2, 'jne': 2, 'add': 2, 'je': 2, 'pop': 2}`
- Direct calls: 2
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49faf3`

---

## Cluster #1373: 1 functions (0.04%, cumul 94.54%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `int3`

### Representative function: `0x49fb56` (205 B)

- End VA: `0x49fc23`
- Instructions: 83
- Top mnemonics: `{'push': 20, 'mov': 14, 'call': 8, 'pop': 7, 'test': 6, 'lea': 4, 'je': 4, 'jmp': 3}`
- Direct calls: 4
- Indirect calls: 4
- IAT refs: []
- Callers: 15

### All 1 VAs in cluster:

`0x49fb56`

---

## Cluster #1374: 1 functions (0.04%, cumul 94.58%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> rol -> sal`
- **Top mnemonics**: `add, movabs, rol`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49fca3` (43 B)

- End VA: `0x49fcce`
- Instructions: 11
- Top mnemonics: `{'add': 4, 'movabs': 1, 'rol': 1, 'sal': 1, 'mov': 1, 'hlt': 1, 'call': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49fca3`

---

## Cluster #1375: 1 functions (0.04%, cumul 94.62%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> rol -> sal`
- **Top mnemonics**: `add, push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49fd4f` (43 B)

- End VA: `0x49fd7a`
- Instructions: 12
- Top mnemonics: `{'add': 3, 'test': 2, 'push': 2, 'movabs': 1, 'rol': 1, 'sal': 1, 'call': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49fd4f`

---

## Cluster #1376: 1 functions (0.04%, cumul 94.65%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> rol -> sal`
- **Top mnemonics**: `add, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `mov`

### Representative function: `0x49fda5` (43 B)

- End VA: `0x49fdd0`
- Instructions: 10
- Top mnemonics: `{'mov': 3, 'add': 2, 'movabs': 1, 'rol': 1, 'sal': 1, 'sbb': 1, 'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x49fda5`

---

## Cluster #1377: 1 functions (0.04%, cumul 94.69%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> rol -> sal`
- **Top mnemonics**: `add, int3, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x49fdd0` (82 B)

- End VA: `0x49fe22`
- Instructions: 30
- Top mnemonics: `{'int3': 5, 'push': 5, 'add': 4, 'mov': 4, 'call': 3, 'rol': 2, 'ret': 2, 'pop': 2}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49fdd0`

---

## Cluster #1378: 1 functions (0.04%, cumul 94.73%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x49fe22` (103 B)

- End VA: `0x49fe89`
- Instructions: 30
- Top mnemonics: `{'mov': 11, 'pop': 5, 'call': 4, 'push': 3, 'and': 3, 'movabs': 1, 'dec': 1, 'leave': 1}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x49fe22`

---

## Cluster #1379: 1 functions (0.04%, cumul 94.76%)

- **Size bucket**: ?
- **Prologue**: `movabs -> int3 -> int3 -> int3`
- **Top mnemonics**: `int3, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49ff31` (68 B)

- End VA: `0x49ff75`
- Instructions: 14
- Top mnemonics: `{'int3': 6, 'mov': 5, 'movabs': 1, 'xor': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49ff31`

---

## Cluster #1380: 1 functions (0.04%, cumul 94.80%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> movabs`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x49ffc9` (84 B)

- End VA: `0x4a001d`
- Instructions: 22
- Top mnemonics: `{'pop': 5, 'push': 3, 'call': 3, 'mov': 3, 'movabs': 2, 'and': 1, 'or': 1, 'sbb': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x49ffc9`

---

## Cluster #1381: 1 functions (0.04%, cumul 94.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a06d3` (541 B)

- End VA: `0x4a08f0`
- Instructions: 189
- Top mnemonics: `{'push': 56, 'mov': 26, 'cmp': 22, 'movzx': 16, 'xor': 10, 'jmp': 7, 'add': 7, 'call': 6}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a06d3`

---

## Cluster #1382: 1 functions (0.04%, cumul 94.87%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a0be0` (254 B)

- End VA: `0x4a0cde`
- Instructions: 98
- Top mnemonics: `{'push': 27, 'mov': 16, 'call': 9, 'je': 7, 'test': 6, 'pop': 6, 'cmp': 4, 'add': 4}`
- Direct calls: 8
- Indirect calls: 1
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4a0be0`

---

## Cluster #1383: 1 functions (0.04%, cumul 94.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x4a0d27` (672 B)

- End VA: `0x4a0fc7`
- Instructions: 282
- Top mnemonics: `{'push': 67, 'int3': 47, 'mov': 36, 'call': 22, 'test': 18, 'pop': 17, 'je': 15, 'xor': 10}`
- Direct calls: 21
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x4a0d27`

---

## Cluster #1384: 1 functions (0.04%, cumul 94.95%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> pop -> ret`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a0fc7` (53 B)

- End VA: `0x4a0ffc`
- Instructions: 20
- Top mnemonics: `{'push': 3, 'pop': 3, 'mov': 3, 'call': 2, 'ret': 2, 'xor': 1, 'test': 1, 'je': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a0fc7`

---

## Cluster #1385: 1 functions (0.04%, cumul 94.98%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a0ffc` (176 B)

- End VA: `0x4a10ac`
- Instructions: 63
- Top mnemonics: `{'mov': 15, 'push': 7, 'je': 7, 'cmp': 6, 'test': 5, 'pop': 4, 'call': 3, 'add': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a0ffc`

---

## Cluster #1386: 1 functions (0.04%, cumul 95.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a10ac` (176 B)

- End VA: `0x4a115c`
- Instructions: 62
- Top mnemonics: `{'mov': 10, 'push': 8, 'je': 7, 'cmp': 6, 'jmp': 5, 'or': 4, 'pop': 4, 'sub': 3}`
- Direct calls: 0
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a10ac`

---

## Cluster #1387: 1 functions (0.04%, cumul 95.05%)

- **Size bucket**: ?
- **Prologue**: `call -> push -> push -> call`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a115c` (20 B)

- End VA: `0x4a1170`
- Instructions: 8
- Top mnemonics: `{'call': 2, 'push': 2, 'pop': 2, 'ret': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a115c`

---

## Cluster #1388: 1 functions (0.04%, cumul 95.09%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jne -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1170` (72 B)

- End VA: `0x4a11b8`
- Instructions: 15
- Top mnemonics: `{'mov': 5, 'push': 4, 'call': 2, 'cmp': 1, 'jne': 1, 'add': 1, 'ret': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1170`

---

## Cluster #1389: 1 functions (0.04%, cumul 95.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a13bd` (113 B)

- End VA: `0x4a142e`
- Instructions: 30
- Top mnemonics: `{'mov': 9, 'cmp': 4, 'call': 3, 'jne': 3, 'push': 2, 'and': 2, 'jmp': 2, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a13bd`

---

## Cluster #1390: 1 functions (0.04%, cumul 95.16%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4a1491` (127 B)

- End VA: `0x4a1510`
- Instructions: 42
- Top mnemonics: `{'mov': 12, 'je': 6, 'push': 4, 'call': 4, 'cmp': 3, 'test': 2, 'jmp': 2, 'pop': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a1491`

---

## Cluster #1391: 1 functions (0.04%, cumul 95.20%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `movabs`

### Representative function: `0x4a1531` (341 B)

- End VA: `0x4a1686`
- Instructions: 106
- Top mnemonics: `{'mov': 33, 'push': 19, 'call': 10, 'lea': 8, 'jne': 6, 'cmp': 5, 'pop': 5, 'add': 3}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1531`

---

## Cluster #1392: 1 functions (0.04%, cumul 95.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1686` (131 B)

- End VA: `0x4a1709`
- Instructions: 49
- Top mnemonics: `{'mov': 24, 'push': 10, 'add': 3, 'call': 3, 'pop': 2, 'or': 1, 'lock xadd': 1, 'jne': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1686`

---

## Cluster #1393: 1 functions (0.04%, cumul 95.27%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a1747` (421 B)

- End VA: `0x4a18ec`
- Instructions: 136
- Top mnemonics: `{'push': 34, 'mov': 23, 'lea': 14, 'cmp': 7, 'jmp': 7, 'pop': 6, 'sub': 5, 'call': 5}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1747`

---

## Cluster #1394: 1 functions (0.04%, cumul 95.31%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, je`
- **Call pattern**: direct=0, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a1939` (104 B)

- End VA: `0x4a19a1`
- Instructions: 48
- Top mnemonics: `{'mov': 9, 'je': 7, 'cmp': 6, 'push': 5, 'pop': 5, 'call': 4, 'test': 3, 'add': 2}`
- Direct calls: 0
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1939`

---

## Cluster #1395: 1 functions (0.04%, cumul 95.35%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x4a19d2` (30 B)

- End VA: `0x4a19f0`
- Instructions: 6
- Top mnemonics: `{'mov': 3, 'push': 1, 'movabs': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a19d2`

---

## Cluster #1396: 1 functions (0.04%, cumul 95.38%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `call, je`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `cld`

### Representative function: `0x4a1a17` (394 B)

- End VA: `0x4a1ba1`
- Instructions: 115
- Top mnemonics: `{'mov': 26, 'je': 12, 'call': 10, 'push': 8, 'cmp': 8, 'jne': 8, 'sub': 7, 'and': 6}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1a17`

---

## Cluster #1397: 1 functions (0.04%, cumul 95.42%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> push -> call`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4a1ba1` (104 B)

- End VA: `0x4a1c09`
- Instructions: 42
- Top mnemonics: `{'mov': 8, 'pop': 7, 'call': 6, 'je': 4, 'push': 4, 'cmp': 4, 'test': 2, 'ret': 2}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4a1ba1`

---

## Cluster #1398: 1 functions (0.04%, cumul 95.46%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> imul`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1c4b` (40 B)

- End VA: `0x4a1c73`
- Instructions: 17
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'add': 2, 'je': 2, 'push': 1, 'imul': 1, 'jne': 1, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a1c4b`

---

## Cluster #1399: 1 functions (0.04%, cumul 95.49%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a1d86` (62 B)

- End VA: `0x4a1dc4`
- Instructions: 29
- Top mnemonics: `{'pop': 7, 'push': 5, 'call': 4, 'mov': 3, 'ret': 3, 'cmp': 2, 'je': 1, 'jne': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a1d86`

---

## Cluster #1400: 1 functions (0.04%, cumul 95.53%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `and, call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `sbb`

### Representative function: `0x4a1e02` (162 B)

- End VA: `0x4a1ea4`
- Instructions: 32
- Top mnemonics: `{'push': 5, 'call': 3, 'and': 3, 'pop': 3, 'movabs': 3, 'je': 2, 'mov': 1, 'cmp': 1}`
- Direct calls: 2
- Indirect calls: 1
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4a1e02`

---

## Cluster #1401: 1 functions (0.04%, cumul 95.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a20cf` (52 B)

- End VA: `0x4a2103`
- Instructions: 26
- Top mnemonics: `{'mov': 6, 'push': 6, 'lea': 3, 'pop': 3, 'test': 2, 'je': 1, 'jne': 1, 'sub': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4a20cf`

---

## Cluster #1402: 1 functions (0.04%, cumul 95.60%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a2103` (149 B)

- End VA: `0x4a2198`
- Instructions: 63
- Top mnemonics: `{'push': 14, 'mov': 13, 'add': 5, 'pop': 4, 'cmp': 3, 'test': 3, 'lea': 3, 'movzx': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a2103`

---

## Cluster #1403: 1 functions (0.04%, cumul 95.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> xor`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a2198` (323 B)

- End VA: `0x4a22db`
- Instructions: 136
- Top mnemonics: `{'mov': 29, 'push': 28, 'add': 12, 'cmp': 12, 'xor': 7, 'pop': 7, 'call': 6, 'jne': 5}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a2198`

---

## Cluster #1404: 1 functions (0.04%, cumul 95.68%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `call`

### Representative function: `0x4a241d` (79 B)

- End VA: `0x4a246c`
- Instructions: 30
- Top mnemonics: `{'push': 8, 'mov': 6, 'and': 3, 'call': 3, 'cmp': 2, 'jne': 2, 'movsx': 1, 'movzx': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a241d`

---

## Cluster #1405: 1 functions (0.04%, cumul 95.71%)

- **Size bucket**: ?
- **Prologue**: `add -> jmp -> cmp -> jne`
- **Top mnemonics**: `cmp, jmp, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a246c` (68 B)

- End VA: `0x4a24b0`
- Instructions: 31
- Top mnemonics: `{'cmp': 6, 'pop': 4, 'jmp': 3, 'xor': 3, 'jne': 2, 'test': 2, 'je': 2, 'jl': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4a246c`

---

## Cluster #1406: 1 functions (0.04%, cumul 95.75%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a27ec` (224 B)

- End VA: `0x4a28cc`
- Instructions: 92
- Top mnemonics: `{'mov': 24, 'push': 19, 'cmp': 9, 'jne': 7, 'add': 5, 'call': 5, 'test': 4, 'pop': 4}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a27ec`

---

## Cluster #1407: 1 functions (0.04%, cumul 95.79%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4a2a56` (356 B)

- End VA: `0x4a2bba`
- Instructions: 138
- Top mnemonics: `{'push': 33, 'mov': 23, 'test': 13, 'je': 13, 'cmp': 10, 'call': 7, 'jne': 6, 'jmp': 6}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a2a56`

---

## Cluster #1408: 1 functions (0.04%, cumul 95.82%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4a3041` (275 B)

- End VA: `0x4a3154`
- Instructions: 103
- Top mnemonics: `{'mov': 26, 'push': 19, 'cmp': 6, 'lea': 6, 'add': 6, 'je': 5, 'call': 5, 'jmp': 5}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a3041`

---

## Cluster #1409: 1 functions (0.04%, cumul 95.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> xor -> or -> cmp`
- **Top mnemonics**: `or, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a31a7` (21 B)

- End VA: `0x4a31bc`
- Instructions: 6
- Top mnemonics: `{'mov': 1, 'xor': 1, 'or': 1, 'cmp': 1, 'sete': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a31a7`

---

## Cluster #1410: 1 functions (0.04%, cumul 95.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `movzx, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a31bc` (105 B)

- End VA: `0x4a3225`
- Instructions: 40
- Top mnemonics: `{'mov': 8, 'push': 8, 'movzx': 4, 'cmp': 2, 'je': 2, 'and': 2, 'jmp': 2, 'xor': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a31bc`

---

## Cluster #1411: 1 functions (0.04%, cumul 95.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `push, xor`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3225` (203 B)

- End VA: `0x4a32f0`
- Instructions: 76
- Top mnemonics: `{'mov': 18, 'push': 13, 'xor': 6, 'cmp': 5, 'lea': 4, 'pop': 4, 'call': 3, 'movzx': 3}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4a3225`

---

## Cluster #1412: 1 functions (0.04%, cumul 95.97%)

- **Size bucket**: ?
- **Prologue**: `call -> push -> call -> add`
- **Top mnemonics**: `add, call, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a32f0` (16 B)

- End VA: `0x4a3300`
- Instructions: 6
- Top mnemonics: `{'call': 2, 'push': 1, 'add': 1, 'ret': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 5
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a32f0`

---

## Cluster #1413: 1 functions (0.04%, cumul 96.01%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jae -> cmp -> jae`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a3300` (32 B)

- End VA: `0x4a3320`
- Instructions: 16
- Top mnemonics: `{'ret': 3, 'xor': 3, 'cmp': 2, 'jae': 2, 'shl': 2, 'shld': 1, 'mov': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x4a3300`

---

## Cluster #1414: 1 functions (0.04%, cumul 96.04%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jae -> cmp -> jae`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3320` (31 B)

- End VA: `0x4a333f`
- Instructions: 15
- Top mnemonics: `{'ret': 3, 'xor': 3, 'cmp': 2, 'jae': 2, 'shr': 2, 'shrd': 1, 'mov': 1, 'and': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 9

### All 1 VAs in cluster:

`0x4a3320`

---

## Cluster #1415: 1 functions (0.04%, cumul 96.08%)

- **Size bucket**: ?
- **Prologue**: `movabs -> push -> add`
- **Top mnemonics**: `add, movabs, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `add`

### Representative function: `0x4a345e` (18 B)

- End VA: `0x4a3470`
- Instructions: 3
- Top mnemonics: `{'movabs': 1, 'push': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a345e`

---

## Cluster #1416: 1 functions (0.04%, cumul 96.12%)

- **Size bucket**: ?
- **Prologue**: `movabs -> adc`
- **Top mnemonics**: `adc, movabs`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `adc`

### Representative function: `0x4a3470` (897 B)

- End VA: `0x4a37f1`
- Instructions: 2
- Top mnemonics: `{'movabs': 1, 'adc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a3470`

---

## Cluster #1417: 1 functions (0.04%, cumul 96.15%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3b0d` (238 B)

- End VA: `0x4a3bfb`
- Instructions: 99
- Top mnemonics: `{'push': 19, 'pop': 18, 'mov': 16, 'call': 11, 'int3': 10, 'je': 7, 'cmp': 6, 'test': 3}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a3b0d`

---

## Cluster #1418: 1 functions (0.04%, cumul 96.19%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3bfb` (228 B)

- End VA: `0x4a3cdf`
- Instructions: 65
- Top mnemonics: `{'push': 29, 'call': 17, 'lea': 9, 'mov': 3, 'add': 2, 'pop': 2, 'test': 1, 'je': 1}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a3bfb`

---

## Cluster #1419: 1 functions (0.04%, cumul 96.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a3cdf` (636 B)

- End VA: `0x4a3f5b`
- Instructions: 247
- Top mnemonics: `{'push': 104, 'lea': 34, 'mov': 31, 'call': 20, 'or': 19, 'add': 16, 'pop': 8, 'sub': 3}`
- Direct calls: 20
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a3cdf`

---

## Cluster #1420: 1 functions (0.04%, cumul 96.26%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a4030` (304 B)

- End VA: `0x4a4160`
- Instructions: 122
- Top mnemonics: `{'mov': 23, 'pop': 23, 'test': 11, 'jne': 11, 'je': 8, 'call': 8, 'ret': 7, 'xor': 6}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4a4030`

---

## Cluster #1421: 1 functions (0.04%, cumul 96.30%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, lock inc`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a41a7` (125 B)

- End VA: `0x4a4224`
- Instructions: 46
- Top mnemonics: `{'mov': 9, 'je': 8, 'lock inc': 7, 'test': 6, 'push': 4, 'pop': 4, 'cmp': 2, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a41a7`

---

## Cluster #1422: 1 functions (0.04%, cumul 96.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a4224` (129 B)

- End VA: `0x4a42a5`
- Instructions: 48
- Top mnemonics: `{'mov': 9, 'je': 9, 'test': 7, 'lock dec': 7, 'push': 4, 'pop': 4, 'cmp': 2, 'lea': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a4224`

---

## Cluster #1423: 1 functions (0.04%, cumul 96.37%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> and`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4a4470` (96 B)

- End VA: `0x4a44d0`
- Instructions: 29
- Top mnemonics: `{'mov': 6, 'push': 5, 'call': 5, 'test': 3, 'pop': 3, 'and': 2, 'je': 2, 'lea': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a4470`

---

## Cluster #1424: 1 functions (0.04%, cumul 96.41%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4a4541` (527 B)

- End VA: `0x4a4750`
- Instructions: 194
- Top mnemonics: `{'push': 50, 'mov': 20, 'call': 20, 'je': 16, 'test': 13, 'lea': 12, 'xor': 11, 'cmp': 11}`
- Direct calls: 18
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a4541`

---

## Cluster #1425: 1 functions (0.04%, cumul 96.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a47bd` (899 B)

- End VA: `0x4a4b40`
- Instructions: 324
- Top mnemonics: `{'push': 55, 'mov': 50, 'jne': 26, 'cmp': 25, 'lea': 23, 'pop': 20, 'call': 17, 'test': 15}`
- Direct calls: 17
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a47bd`

---

## Cluster #1426: 1 functions (0.04%, cumul 96.48%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a4c5a` (135 B)

- End VA: `0x4a4ce1`
- Instructions: 50
- Top mnemonics: `{'push': 14, 'lea': 6, 'mov': 5, 'call': 4, 'sub': 2, 'cmp': 2, 'xor': 2, 'add': 2}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a4c5a`

---

## Cluster #1427: 1 functions (0.04%, cumul 96.52%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4a4ce1` (240 B)

- End VA: `0x4a4dd1`
- Instructions: 93
- Top mnemonics: `{'push': 16, 'mov': 15, 'test': 10, 'jne': 8, 'je': 7, 'pop': 7, 'cmp': 6, 'add': 5}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a4ce1`

---

## Cluster #1428: 1 functions (0.04%, cumul 96.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a4e1e` (52 B)

- End VA: `0x4a4e52`
- Instructions: 23
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'xor': 2, 'pop': 2, 'ret': 2, 'add': 2, 'push': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a4e1e`

---

## Cluster #1429: 1 functions (0.04%, cumul 96.59%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a4e52` (496 B)

- End VA: `0x4a5042`
- Instructions: 173
- Top mnemonics: `{'push': 36, 'mov': 22, 'je': 19, 'call': 18, 'lea': 14, 'test': 13, 'xor': 8, 'pop': 8}`
- Direct calls: 13
- Indirect calls: 5
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a4e52`

---

## Cluster #1430: 1 functions (0.04%, cumul 96.63%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a50a9` (763 B)

- End VA: `0x4a53a4`
- Instructions: 283
- Top mnemonics: `{'mov': 49, 'push': 46, 'pop': 22, 'cmp': 20, 'call': 18, 'jne': 17, 'test': 15, 'xor': 12}`
- Direct calls: 14
- Indirect calls: 4
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a50a9`

---

## Cluster #1431: 1 functions (0.04%, cumul 96.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a53a4` (317 B)

- End VA: `0x4a54e1`
- Instructions: 135
- Top mnemonics: `{'push': 27, 'mov': 22, 'pop': 15, 'int3': 13, 'call': 11, 'jne': 7, 'test': 7, 'lea': 4}`
- Direct calls: 9
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a53a4`

---

## Cluster #1432: 1 functions (0.04%, cumul 96.70%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a55d3` (225 B)

- End VA: `0x4a56b4`
- Instructions: 85
- Top mnemonics: `{'mov': 16, 'push': 13, 'test': 10, 'jne': 9, 'je': 6, 'cmp': 5, 'jmp': 5, 'add': 4}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a55d3`

---

## Cluster #1433: 1 functions (0.04%, cumul 96.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movzx`
- **Top mnemonics**: `cmp, xor`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a56b4` (37 B)

- End VA: `0x4a56d9`
- Instructions: 16
- Top mnemonics: `{'xor': 3, 'mov': 2, 'cmp': 2, 'pop': 2, 'ret': 2, 'push': 1, 'movzx': 1, 'je': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a56b4`

---

## Cluster #1434: 1 functions (0.04%, cumul 96.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `add, cmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a57a2` (44 B)

- End VA: `0x4a57ce`
- Instructions: 18
- Top mnemonics: `{'mov': 4, 'cmp': 3, 'add': 2, 'push': 1, 'xor': 1, 'movzx': 1, 'jb': 1, 'jbe': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a57a2`

---

## Cluster #1435: 1 functions (0.04%, cumul 96.81%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a57ce` (451 B)

- End VA: `0x4a5991`
- Instructions: 185
- Top mnemonics: `{'mov': 54, 'push': 31, 'call': 13, 'pop': 11, 'jne': 11, 'lea': 10, 'add': 10, 'test': 8}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a57ce`

---

## Cluster #1436: 1 functions (0.04%, cumul 96.85%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> push -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a5991` (37 B)

- End VA: `0x4a59b6`
- Instructions: 18
- Top mnemonics: `{'push': 4, 'pop': 4, 'mov': 3, 'call': 2, 'jmp': 1, 'add': 1, 'cmp': 1, 'jne': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a5991`

---

## Cluster #1437: 1 functions (0.04%, cumul 96.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=3-8, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a5af1` (372 B)

- End VA: `0x4a5c65`
- Instructions: 126
- Top mnemonics: `{'push': 31, 'mov': 18, 'cmp': 10, 'call': 10, 'jne': 9, 'lea': 7, 'sub': 6, 'xor': 5}`
- Direct calls: 6
- Indirect calls: 4
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a5af1`

---

## Cluster #1438: 1 functions (0.04%, cumul 96.92%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a5c65` (75 B)

- End VA: `0x4a5cb0`
- Instructions: 42
- Top mnemonics: `{'int3': 15, 'mov': 6, 'cmp': 4, 'je': 3, 'pop': 3, 'ret': 3, 'push': 2, 'xor': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a5c65`

---

## Cluster #1439: 1 functions (0.04%, cumul 96.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `or, test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a5cb0` (288 B)

- End VA: `0x4a5dd0`
- Instructions: 111
- Top mnemonics: `{'mov': 23, 'test': 18, 'or': 16, 'cmove': 12, 'int3': 7, 'je': 6, 'pop': 5, 'and': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a5cb0`

---

## Cluster #1440: 1 functions (0.04%, cumul 97.00%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `or, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a5dd0` (912 B)

- End VA: `0x4a6160`
- Instructions: 285
- Top mnemonics: `{'mov': 51, 'or': 48, 'test': 27, 'cmove': 22, 'and': 17, 'cmp': 17, 'je': 16, 'jmp': 14}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a5dd0`

---

## Cluster #1441: 1 functions (0.04%, cumul 97.03%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a6260` (208 B)

- End VA: `0x4a6330`
- Instructions: 74
- Top mnemonics: `{'mov': 12, 'or': 11, 'int3': 9, 'test': 6, 'cmp': 6, 'pop': 6, 'cmove': 5, 'je': 4}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a6260`

---

## Cluster #1442: 1 functions (0.04%, cumul 97.07%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a63c0` (112 B)

- End VA: `0x4a6430`
- Instructions: 47
- Top mnemonics: `{'mov': 14, 'int3': 6, 'pop': 5, 'ret': 5, 'jne': 4, 'and': 3, 'or': 3, 'movsd': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a63c0`

---

## Cluster #1443: 1 functions (0.04%, cumul 97.11%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `and, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a6450` (48 B)

- End VA: `0x4a6480`
- Instructions: 22
- Top mnemonics: `{'mov': 6, 'int3': 4, 'and': 2, 'push': 1, 'sub': 1, 'wait': 1, 'fnstcw': 1, 'not': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x4a6450`

---

## Cluster #1444: 1 functions (0.04%, cumul 97.14%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `je, test, wait`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a64a0` (96 B)

- End VA: `0x4a6500`
- Instructions: 44
- Top mnemonics: `{'wait': 7, 'test': 5, 'je': 5, 'int3': 5, 'mov': 4, 'fstp': 4, 'fld': 3, 'fnstsw': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a64a0`

---

## Cluster #1445: 1 functions (0.04%, cumul 97.18%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `and, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a65e0` (176 B)

- End VA: `0x4a6690`
- Instructions: 76
- Top mnemonics: `{'mov': 16, 'and': 13, 'or': 13, 'shr': 6, 'shl': 6, 'push': 4, 'int3': 4, 'pop': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a65e0`

---

## Cluster #1446: 1 functions (0.04%, cumul 97.22%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, shr`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a6bd0` (38 B)

- End VA: `0x4a6bf6`
- Instructions: 14
- Top mnemonics: `{'mov': 4, 'shr': 2, 'and': 2, 'push': 1, 'or': 1, 'cmp': 1, 'cmove': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a6bd0`

---

## Cluster #1447: 1 functions (0.04%, cumul 97.25%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4a6efe` (194 B)

- End VA: `0x4a6fc0`
- Instructions: 78
- Top mnemonics: `{'mov': 19, 'push': 14, 'call': 6, 'pop': 6, 'add': 5, 'test': 4, 'jne': 4, 'lea': 3}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a6efe`

---

## Cluster #1448: 1 functions (0.04%, cumul 97.29%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, jne`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a6fd6` (54 B)

- End VA: `0x4a700c`
- Instructions: 24
- Top mnemonics: `{'mov': 10, 'jne': 2, 'and': 2, 'or': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a6fd6`

---

## Cluster #1449: 1 functions (0.04%, cumul 97.33%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `jmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a71f0` (577 B)

- End VA: `0x4a7431`
- Instructions: 208
- Top mnemonics: `{'mov': 32, 'push': 32, 'jmp': 21, 'je': 19, 'call': 14, 'jne': 13, 'test': 12, 'sub': 12}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a71f0`

---

## Cluster #1450: 1 functions (0.04%, cumul 97.36%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a7431` (658 B)

- End VA: `0x4a76c3`
- Instructions: 241
- Top mnemonics: `{'mov': 40, 'push': 38, 'je': 19, 'jmp': 18, 'jne': 17, 'cmp': 15, 'call': 14, 'pop': 12}`
- Direct calls: 14
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a7431`

---

## Cluster #1451: 1 functions (0.04%, cumul 97.40%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> call -> mov`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a76c3` (78 B)

- End VA: `0x4a7711`
- Instructions: 37
- Top mnemonics: `{'push': 10, 'pop': 7, 'call': 6, 'mov': 5, 'test': 2, 'ret': 2, 'jne': 1, 'sub': 1}`
- Direct calls: 4
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a76c3`

---

## Cluster #1452: 1 functions (0.04%, cumul 97.44%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `inc`

### Representative function: `0x4a7748` (661 B)

- End VA: `0x4a79dd`
- Instructions: 44
- Top mnemonics: `{'mov': 12, 'push': 7, 'pop': 3, 'test': 3, 'call': 3, 'jmp': 2, 'jne': 2, 'je': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a7748`

---

## Cluster #1453: 1 functions (0.04%, cumul 97.47%)

- **Size bucket**: ?
- **Prologue**: `movabs -> add -> push -> call`
- **Top mnemonics**: `add, movabs, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `pop`

### Representative function: `0x4a79dd` (26 B)

- End VA: `0x4a79f7`
- Instructions: 5
- Top mnemonics: `{'movabs': 1, 'add': 1, 'push': 1, 'call': 1, 'pop': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a79dd`

---

## Cluster #1454: 1 functions (0.04%, cumul 97.51%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4a79f7` (88 B)

- End VA: `0x4a7a4f`
- Instructions: 41
- Top mnemonics: `{'mov': 9, 'push': 7, 'test': 4, 'pop': 4, 'je': 3, 'add': 2, 'jne': 2, 'sub': 2}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4a79f7`

---

## Cluster #1455: 1 functions (0.04%, cumul 97.55%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `call, cmp`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a7b0d` (86 B)

- End VA: `0x4a7b63`
- Instructions: 28
- Top mnemonics: `{'mov': 7, 'call': 3, 'cmp': 2, 'and': 2, 'pop': 2, 'ret': 2, 'push': 1, 'jne': 1}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a7b0d`

---

## Cluster #1456: 1 functions (0.04%, cumul 97.58%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, call`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a7b63` (106 B)

- End VA: `0x4a7bcd`
- Instructions: 33
- Top mnemonics: `{'mov': 8, 'call': 5, 'and': 3, 'cmp': 2, 'test': 2, 'pop': 2, 'ret': 2, 'push': 1}`
- Direct calls: 5
- Indirect calls: 0
- IAT refs: []
- Callers: 8

### All 1 VAs in cluster:

`0x4a7b63`

---

## Cluster #1457: 1 functions (0.04%, cumul 97.62%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x4a7bcd` (266 B)

- End VA: `0x4a7cd7`
- Instructions: 85
- Top mnemonics: `{'mov': 28, 'push': 9, 'pop': 9, 'call': 7, 'test': 4, 'je': 3, 'jmp': 3, 'cmp': 2}`
- Direct calls: 5
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a7bcd`

---

## Cluster #1458: 1 functions (0.04%, cumul 97.66%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a7ce0` (145 B)

- End VA: `0x4a7d71`
- Instructions: 54
- Top mnemonics: `{'push': 10, 'mov': 8, 'je': 4, 'call': 4, 'pop': 4, 'cmp': 3, 'sub': 3, 'jmp': 3}`
- Direct calls: 3
- Indirect calls: 1
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a7ce0`

---

## Cluster #1459: 1 functions (0.04%, cumul 97.69%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> cmp`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `xor`

### Representative function: `0x4a7eb3` (149 B)

- End VA: `0x4a7f48`
- Instructions: 29
- Top mnemonics: `{'mov': 7, 'pop': 6, 'push': 4, 'call': 4, 'xor': 2, 'cmp': 1, 'jb': 1, 'leave': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a7eb3`

---

## Cluster #1460: 1 functions (0.04%, cumul 97.73%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `and, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a7f51` (35 B)

- End VA: `0x4a7f74`
- Instructions: 13
- Top mnemonics: `{'mov': 4, 'push': 2, 'and': 1, 'sar': 1, 'imul': 1, 'add': 1, 'call': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x4a7f51`

---

## Cluster #1461: 1 functions (0.04%, cumul 97.77%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a7f74` (66 B)

- End VA: `0x4a7fb6`
- Instructions: 27
- Top mnemonics: `{'int3': 9, 'mov': 5, 'push': 2, 'ret': 2, 'and': 1, 'sar': 1, 'imul': 1, 'add': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 7

### All 1 VAs in cluster:

`0x4a7f74`

---

## Cluster #1462: 1 functions (0.04%, cumul 97.80%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a7fb6` (164 B)

- End VA: `0x4a805a`
- Instructions: 60
- Top mnemonics: `{'push': 16, 'call': 9, 'pop': 8, 'mov': 7, 'lea': 4, 'xor': 2, 'jmp': 2, 'test': 2}`
- Direct calls: 7
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a7fb6`

---

## Cluster #1463: 1 functions (0.04%, cumul 97.84%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `cmp, lea`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a805a` (46 B)

- End VA: `0x4a8088`
- Instructions: 20
- Top mnemonics: `{'mov': 4, 'cmp': 2, 'lea': 2, 'pop': 2, 'ret': 2, 'push': 1, 'movzx': 1, 'test': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a805a`

---

## Cluster #1464: 1 functions (0.04%, cumul 97.88%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `cmp, jmp`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a8316` (162 B)

- End VA: `0x4a83b8`
- Instructions: 62
- Top mnemonics: `{'mov': 9, 'cmp': 6, 'jmp': 6, 'jne': 5, 'add': 4, 'push': 3, 'xor': 3, 'movzx': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a8316`

---

## Cluster #1465: 1 functions (0.04%, cumul 97.91%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a83c3` (533 B)

- End VA: `0x4a85d8`
- Instructions: 186
- Top mnemonics: `{'mov': 46, 'push': 22, 'cmp': 14, 'pop': 13, 'call': 12, 'add': 10, 'test': 7, 'adc': 7}`
- Direct calls: 12
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a83c3`

---

## Cluster #1466: 1 functions (0.04%, cumul 97.95%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a85d8` (40 B)

- End VA: `0x4a8600`
- Instructions: 17
- Top mnemonics: `{'push': 3, 'call': 3, 'pop': 3, 'mov': 2, 'ret': 2, 'test': 1, 'jne': 1, 'or': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a85d8`

---

## Cluster #1467: 1 functions (0.04%, cumul 97.99%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> call -> xor`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `mov`

### Representative function: `0x4a88b3` (150 B)

- End VA: `0x4a8949`
- Instructions: 48
- Top mnemonics: `{'mov': 18, 'call': 8, 'pop': 6, 'push': 5, 'test': 2, 'xor': 1, 'sar': 1, 'and': 1}`
- Direct calls: 6
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a88b3`

---

## Cluster #1468: 1 functions (0.04%, cumul 98.02%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a8960` (865 B)

- End VA: `0x4a8cc1`
- Instructions: 318
- Top mnemonics: `{'mov': 87, 'push': 36, 'pop': 26, 'test': 20, 'call': 18, 'jne': 16, 'je': 15, 'nop': 14}`
- Direct calls: 18
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a8960`

---

## Cluster #1469: 1 functions (0.04%, cumul 98.06%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a8cd7` (639 B)

- End VA: `0x4a8f56`
- Instructions: 256
- Top mnemonics: `{'mov': 68, 'push': 39, 'pop': 27, 'test': 18, 'je': 13, 'call': 13, 'add': 12, 'nop': 11}`
- Direct calls: 11
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a8cd7`

---

## Cluster #1470: 1 functions (0.04%, cumul 98.10%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a9028` (216 B)

- End VA: `0x4a9100`
- Instructions: 88
- Top mnemonics: `{'mov': 23, 'push': 17, 'add': 6, 'pop': 5, 'cmp': 5, 'call': 4, 'je': 4, 'int3': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a9028`

---

## Cluster #1471: 1 functions (0.04%, cumul 98.13%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, pop, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4a9100` (105 B)

- End VA: `0x4a9169`
- Instructions: 44
- Top mnemonics: `{'push': 10, 'call': 6, 'pop': 6, 'mov': 5, 'test': 5, 'jmp': 3, 'je': 3, 'jne': 2}`
- Direct calls: 5
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a9100`

---

## Cluster #1472: 1 functions (0.04%, cumul 98.17%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `push, test`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4a91a6` (457 B)

- End VA: `0x4a936f`
- Instructions: 159
- Top mnemonics: `{'mov': 37, 'push': 35, 'test': 13, 'jne': 10, 'jmp': 8, 'je': 7, 'call': 7, 'cmp': 7}`
- Direct calls: 6
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a91a6`

---

## Cluster #1473: 1 functions (0.04%, cumul 98.21%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop, test`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a9810` (242 B)

- End VA: `0x4a9902`
- Instructions: 108
- Top mnemonics: `{'mov': 30, 'pop': 21, 'test': 11, 'jne': 11, 'ret': 6, 'push': 5, 'je': 5, 'call': 4}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a9810`

---

## Cluster #1474: 1 functions (0.04%, cumul 98.24%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> inc`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a9940` (92 B)

- End VA: `0x4a999c`
- Instructions: 36
- Top mnemonics: `{'mov': 10, 'push': 8, 'pop': 5, 'call': 2, 'lea': 2, 'lock or': 2, 'inc': 1, 'add': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 6

### All 1 VAs in cluster:

`0x4a9940`

---

## Cluster #1475: 1 functions (0.04%, cumul 98.28%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4a999c` (59 B)

- End VA: `0x4a99d7`
- Instructions: 22
- Top mnemonics: `{'push': 7, 'pop': 4, 'mov': 3, 'call': 3, 'add': 1, 'test': 1, 'je': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a999c`

---

## Cluster #1476: 1 functions (0.04%, cumul 98.32%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `call, push, test`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4a9ad2` (75 B)

- End VA: `0x4a9b1d`
- Instructions: 27
- Top mnemonics: `{'push': 10, 'call': 4, 'test': 2, 'jne': 2, 'pop': 2, 'ret': 2, 'mov': 1, 'cmp': 1}`
- Direct calls: 1
- Indirect calls: 3
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a9ad2`

---

## Cluster #1477: 1 functions (0.04%, cumul 98.35%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> push`
- **Top mnemonics**: `jne, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4a9b1d` (160 B)

- End VA: `0x4a9bbd`
- Instructions: 67
- Top mnemonics: `{'mov': 15, 'push': 10, 'jne': 5, 'test': 5, 'jmp': 4, 'pop': 4, 'xchg': 4, 'lea': 3}`
- Direct calls: 1
- Indirect calls: 2
- IAT refs: []
- Callers: 5

### All 1 VAs in cluster:

`0x4a9b1d`

---

## Cluster #1478: 1 functions (0.04%, cumul 98.39%)

- **Size bucket**: ?
- **Prologue**: `push -> call -> mov -> test`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=1-2, indirect=1-2
- **Terminal**: `int3`

### Representative function: `0x4a9bbd` (29 B)

- End VA: `0x4a9bda`
- Instructions: 10
- Top mnemonics: `{'call': 4, 'mov': 2, 'push': 1, 'test': 1, 'je': 1, 'int3': 1}`
- Direct calls: 2
- Indirect calls: 2
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a9bbd`

---

## Cluster #1479: 1 functions (0.04%, cumul 98.42%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> mov -> mov`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a9bda` (29 B)

- End VA: `0x4a9bf7`
- Instructions: 12
- Top mnemonics: `{'mov': 4, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1, 'jg': 1, 'movsx': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4a9bda`

---

## Cluster #1480: 1 functions (0.04%, cumul 98.46%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> jmp`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a9c10` (16 B)

- End VA: `0x4a9c20`
- Instructions: 8
- Top mnemonics: `{'int3': 4, 'push': 2, 'mov': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a9c10`

---

## Cluster #1481: 1 functions (0.04%, cumul 98.50%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> mov -> mov`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4a9c20` (32 B)

- End VA: `0x4a9c40`
- Instructions: 17
- Top mnemonics: `{'push': 5, 'mov': 5, 'pop': 5, 'ret': 1, 'int3': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a9c20`

---

## Cluster #1482: 1 functions (0.04%, cumul 98.53%)

- **Size bucket**: ?
- **Prologue**: `call -> ret`
- **Top mnemonics**: `call`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4a9c40` (3 B)

- End VA: `0x4a9c43`
- Instructions: 2
- Top mnemonics: `{'call': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4a9c40`

---

## Cluster #1483: 1 functions (0.04%, cumul 98.57%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4a9d41` (67 B)

- End VA: `0x4a9d84`
- Instructions: 30
- Top mnemonics: `{'mov': 7, 'push': 3, 'lea': 3, 'pop': 3, 'sub': 2, 'cmovns': 2, 'xor': 1, 'cdq': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4a9d41`

---

## Cluster #1484: 1 functions (0.04%, cumul 98.61%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> pop`
- **Top mnemonics**: `pop, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4a9d84` (97 B)

- End VA: `0x4a9de5`
- Instructions: 33
- Top mnemonics: `{'mov': 9, 'push': 8, 'pop': 6, 'call': 4, 'and': 2, 'jmp': 1, 'add': 1, 'leave': 1}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4a9d84`

---

## Cluster #1485: 1 functions (0.04%, cumul 98.64%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> cmp`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jne`

### Representative function: `0x4aa048` (62 B)

- End VA: `0x4aa086`
- Instructions: 26
- Top mnemonics: `{'mov': 5, 'push': 3, 'cmp': 3, 'jne': 3, 'pop': 3, 'call': 2, 'test': 2, 'setge': 1}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4aa048`

---

## Cluster #1486: 1 functions (0.04%, cumul 98.68%)

- **Size bucket**: ?
- **Prologue**: `or -> jmp -> pop -> ret`
- **Top mnemonics**: `cmp, pop, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4aa086` (80 B)

- End VA: `0x4aa0d6`
- Instructions: 33
- Top mnemonics: `{'pop': 7, 'cmp': 4, 'push': 4, 'je': 4, 'ret': 3, 'jmp': 2, 'jne': 2, 'call': 2}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4aa086`

---

## Cluster #1487: 1 functions (0.04%, cumul 98.72%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `lea, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `mov`

### Representative function: `0x4aa0d6` (1682 B)

- End VA: `0x4aa768`
- Instructions: 431
- Top mnemonics: `{'mov': 131, 'push': 46, 'lea': 27, 'cmp': 24, 'and': 23, 'xor': 21, 'jmp': 20, 'je': 17}`
- Direct calls: 13
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4aa0d6`

---

## Cluster #1488: 1 functions (0.04%, cumul 98.75%)

- **Size bucket**: ?
- **Prologue**: `add -> add -> add -> add`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4aa768` (3656 B)

- End VA: `0x4ab5b0`
- Instructions: 966
- Top mnemonics: `{'mov': 254, 'push': 107, 'cmp': 79, 'lea': 73, 'je': 54, 'add': 52, 'xor': 52, 'test': 36}`
- Direct calls: 27
- Indirect calls: 0
- IAT refs: []
- Callers: 0
- **Inferred role**: orchestrator

### All 1 VAs in cluster:

`0x4aa768`

---

## Cluster #1489: 1 functions (0.04%, cumul 98.79%)

- **Size bucket**: ?
- **Prologue**: `push -> push -> xor -> mov`
- **Top mnemonics**: `neg, sbb`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ab5b0` (178 B)

- End VA: `0x4ab662`
- Instructions: 66
- Top mnemonics: `{'mov': 17, 'neg': 6, 'sbb': 5, 'or': 4, 'xor': 3, 'div': 3, 'push': 2, 'jge': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4ab5b0`

---

## Cluster #1490: 1 functions (0.04%, cumul 98.83%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4ab746` (25 B)

- End VA: `0x4ab75f`
- Instructions: 10
- Top mnemonics: `{'push': 5, 'mov': 2, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ab746`

---

## Cluster #1491: 1 functions (0.04%, cumul 98.86%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `int3, pop`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4abad0` (112 B)

- End VA: `0x4abb40`
- Instructions: 54
- Top mnemonics: `{'mov': 9, 'int3': 9, 'pop': 6, 'lea': 5, 'push': 4, 'jne': 3, 'cmp': 3, 'test': 2}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 4

### All 1 VAs in cluster:

`0x4abad0`

---

## Cluster #1492: 1 functions (0.04%, cumul 98.90%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4abbf0` (401 B)

- End VA: `0x4abd81`
- Instructions: 145
- Top mnemonics: `{'mov': 45, 'pop': 18, 'call': 11, 'push': 9, 'int3': 9, 'jne': 7, 'test': 6, 'ret': 6}`
- Direct calls: 11
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4abbf0`

---

## Cluster #1493: 1 functions (0.04%, cumul 98.94%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `shr`

### Representative function: `0x4abe2f` (144 B)

- End VA: `0x4abebf`
- Instructions: 49
- Top mnemonics: `{'mov': 14, 'push': 9, 'call': 6, 'lea': 3, 'and': 3, 'sub': 2, 'cmp': 2, 'jne': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4abe2f`

---

## Cluster #1494: 1 functions (0.04%, cumul 98.97%)

- **Size bucket**: ?
- **Prologue**: `shl -> shr -> mov -> mov`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=9+, indirect=3+
- **Terminal**: `ret`

### Representative function: `0x4abebf` (667 B)

- End VA: `0x4ac15a`
- Instructions: 221
- Top mnemonics: `{'mov': 63, 'push': 24, 'call': 18, 'and': 17, 'pop': 13, 'jne': 10, 'test': 9, 'sar': 9}`
- Direct calls: 12
- Indirect calls: 6
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4abebf`

---

## Cluster #1495: 1 functions (0.04%, cumul 99.01%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> mov`
- **Top mnemonics**: `or, push`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `ret`

### Representative function: `0x4ac310` (37 B)

- End VA: `0x4ac335`
- Instructions: 15
- Top mnemonics: `{'push': 8, 'mov': 3, 'or': 1, 'call': 1, 'pop': 1, 'ret': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4ac310`

---

## Cluster #1496: 1 functions (0.04%, cumul 99.05%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `je, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ac3a5` (377 B)

- End VA: `0x4ac51e`
- Instructions: 132
- Top mnemonics: `{'mov': 21, 'push': 15, 'je': 15, 'test': 12, 'or': 11, 'jmp': 9, 'sub': 8, 'call': 7}`
- Direct calls: 7
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ac3a5`

---

## Cluster #1497: 1 functions (0.04%, cumul 99.08%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `cmp, push`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ac5c8` (600 B)

- End VA: `0x4ac820`
- Instructions: 208
- Top mnemonics: `{'push': 38, 'mov': 34, 'cmp': 23, 'je': 21, 'jne': 14, 'call': 10, 'jmp': 10, 'and': 8}`
- Direct calls: 10
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ac5c8`

---

## Cluster #1498: 1 functions (0.04%, cumul 99.12%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jmp`

### Representative function: `0x4ac9c9` (127 B)

- End VA: `0x4aca48`
- Instructions: 43
- Top mnemonics: `{'mov': 11, 'call': 5, 'push': 4, 'xor': 4, 'cmp': 2, 'test': 2, 'jmp': 2, 'pop': 2}`
- Direct calls: 4
- Indirect calls: 1
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ac9c9`

---

## Cluster #1499: 1 functions (0.04%, cumul 99.16%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `jne`

### Representative function: `0x4aca48` (208 B)

- End VA: `0x4acb18`
- Instructions: 71
- Top mnemonics: `{'mov': 22, 'push': 10, 'call': 8, 'test': 6, 'lea': 5, 'xor': 4, 'pop': 4, 'jmp': 3}`
- Direct calls: 8
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4aca48`

---

## Cluster #1500: 1 functions (0.04%, cumul 99.19%)

- **Size bucket**: ?
- **Prologue**: `fsubr -> pop -> mov -> dec`
- **Top mnemonics**: `call, pop`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4acb18` (133 B)

- End VA: `0x4acb9d`
- Instructions: 49
- Top mnemonics: `{'mov': 13, 'pop': 6, 'call': 6, 'xor': 4, 'push': 3, 'jmp': 3, 'lea': 3, 'je': 2}`
- Direct calls: 6
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4acb18`

---

## Cluster #1501: 1 functions (0.04%, cumul 99.23%)

- **Size bucket**: ?
- **Prologue**: `mov -> cmp -> jne -> call`
- **Top mnemonics**: `cmp, jne`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4acb9d` (31 B)

- End VA: `0x4acbbc`
- Instructions: 9
- Top mnemonics: `{'mov': 2, 'cmp': 2, 'jne': 1, 'call': 1, 'xor': 1, 'setne': 1, 'ret': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4acb9d`

---

## Cluster #1502: 1 functions (0.04%, cumul 99.27%)

- **Size bucket**: ?
- **Prologue**: `xor -> push -> push -> push`
- **Top mnemonics**: `call, push, xor`
- **Call pattern**: direct=0, indirect=1-2
- **Terminal**: `call`

### Representative function: `0x4acc11` (31 B)

- End VA: `0x4acc30`
- Instructions: 9
- Top mnemonics: `{'push': 7, 'xor': 1, 'call': 1}`
- Direct calls: 0
- Indirect calls: 1
- IAT refs: []
- Callers: 2
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4acc11`

---

## Cluster #1503: 1 functions (0.04%, cumul 99.30%)

- **Size bucket**: ?
- **Prologue**: `movabs -> or -> clc`
- **Top mnemonics**: `clc, movabs, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `clc`

### Representative function: `0x4acc30` (23 B)

- End VA: `0x4acc47`
- Instructions: 3
- Top mnemonics: `{'movabs': 1, 'or': 1, 'clc': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4acc30`

---

## Cluster #1504: 1 functions (0.04%, cumul 99.34%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `call, push`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4acdd0` (96 B)

- End VA: `0x4ace30`
- Instructions: 36
- Top mnemonics: `{'mov': 13, 'push': 3, 'call': 3, 'lea': 2, 'add': 2, 'test': 2, 'jne': 2, 'pop': 2}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4acdd0`

---

## Cluster #1505: 1 functions (0.04%, cumul 99.38%)

- **Size bucket**: ?
- **Prologue**: `sub -> stmxcsr -> mov -> and`
- **Top mnemonics**: `cmp, movapd`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4ace30` (752 B)

- End VA: `0x4ad120`
- Instructions: 168
- Top mnemonics: `{'movapd': 21, 'mov': 17, 'cmp': 13, 'movlpd': 10, 'add': 9, 'and': 8, 'mulpd': 8, 'addpd': 7}`
- Direct calls: 2
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ace30`

---

## Cluster #1506: 1 functions (0.04%, cumul 99.41%)

- **Size bucket**: ?
- **Prologue**: `cmp -> jb -> movq -> roundsd`
- **Top mnemonics**: `cmp, movq`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ad120` (353 B)

- End VA: `0x4ad281`
- Instructions: 111
- Top mnemonics: `{'mov': 17, 'cmp': 11, 'movq': 7, 'ret': 7, 'fld': 6, 'add': 6, 'je': 5, 'jb': 4}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ad120`

---

## Cluster #1507: 1 functions (0.04%, cumul 99.45%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `movsd, pop`
- **Call pattern**: direct=1-2, indirect=3+
- **Terminal**: `nop`

### Representative function: `0x4ad510` (751 B)

- End VA: `0x4ad7ff`
- Instructions: 144
- Top mnemonics: `{'mov': 46, 'movsd': 28, 'pop': 14, 'jmp': 12, 'call': 9, 'push': 7, 'ret': 5, 'cmp': 4}`
- Direct calls: 2
- Indirect calls: 7
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4ad510`

---

## Cluster #1508: 1 functions (0.04%, cumul 99.49%)

- **Size bucket**: ?
- **Prologue**: `lea -> call`
- **Top mnemonics**: `call, lea`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `call`

### Representative function: `0x4ad7ff` (9 B)

- End VA: `0x4ad808`
- Instructions: 2
- Top mnemonics: `{'lea': 1, 'call': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4ad7ff`

---

## Cluster #1509: 1 functions (0.04%, cumul 99.52%)

- **Size bucket**: ?
- **Prologue**: `push -> wait -> fnstcw -> je`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=9+, indirect=1-2
- **Terminal**: `movlpd`

### Representative function: `0x4ad808` (486 B)

- End VA: `0x4ad9ee`
- Instructions: 156
- Top mnemonics: `{'push': 16, 'int3': 13, 'mov': 12, 'call': 12, 'jne': 10, 'pop': 9, 'movsd': 9, 'sub': 8}`
- Direct calls: 10
- Indirect calls: 2
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4ad808`

---

## Cluster #1510: 1 functions (0.04%, cumul 99.56%)

- **Size bucket**: ?
- **Prologue**: `mov -> movapd -> unpcklpd -> psrlq`
- **Top mnemonics**: `jmp, movapd`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ad9ee` (975 B)

- End VA: `0x4addbd`
- Instructions: 259
- Top mnemonics: `{'movapd': 21, 'mov': 20, 'jmp': 16, 'ret': 12, 'cmp': 11, 'or': 11, 'fstp': 11, 'je': 10}`
- Direct calls: 4
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ad9ee`

---

## Cluster #1511: 1 functions (0.04%, cumul 99.60%)

- **Size bucket**: ?
- **Prologue**: `fld -> fabs -> fld -> fcompp`
- **Top mnemonics**: `fld, fnstsw, wait`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4addbd` (67 B)

- End VA: `0x4ade00`
- Instructions: 24
- Top mnemonics: `{'wait': 5, 'fld': 3, 'fnstsw': 3, 'fabs': 2, 'ftst': 2, 'fcompp': 1, 'test': 1, 'jne': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4addbd`

---

## Cluster #1512: 1 functions (0.04%, cumul 99.63%)

- **Size bucket**: ?
- **Prologue**: `fld -> frndint -> fcomp -> wait`
- **Top mnemonics**: `fstp, int3`
- **Call pattern**: direct=3-8, indirect=1-2
- **Terminal**: `jg`

### Representative function: `0x4ade00` (659 B)

- End VA: `0x4ae093`
- Instructions: 219
- Top mnemonics: `{'mov': 35, 'fstp': 15, 'int3': 13, 'jmp': 11, 'ret': 10, 'fld': 9, 'lea': 9, 'push': 8}`
- Direct calls: 3
- Indirect calls: 2
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4ade00`

---

## Cluster #1513: 1 functions (0.04%, cumul 99.67%)

- **Size bucket**: ?
- **Prologue**: `mov -> or -> ret -> lea`
- **Top mnemonics**: `int3, or`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ae093` (105 B)

- End VA: `0x4ae0fc`
- Instructions: 48
- Top mnemonics: `{'int3': 12, 'or': 5, 'ret': 5, 'mov': 3, 'fstp': 3, 'fld': 3, 'je': 3, 'fchs': 3}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 2

### All 1 VAs in cluster:

`0x4ae093`

---

## Cluster #1514: 1 functions (0.04%, cumul 99.71%)

- **Size bucket**: ?
- **Prologue**: `test -> je -> mov -> ret`
- **Top mnemonics**: `test`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ae0fc` (25 B)

- End VA: `0x4ae115`
- Instructions: 7
- Top mnemonics: `{'mov': 2, 'ret': 2, 'test': 1, 'je': 1, 'fadd': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4ae0fc`

---

## Cluster #1515: 1 functions (0.04%, cumul 99.74%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> cmp -> je`
- **Top mnemonics**: `fld`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ae115` (67 B)

- End VA: `0x4ae158`
- Instructions: 21
- Top mnemonics: `{'mov': 8, 'fld': 2, 'ret': 2, 'and': 1, 'cmp': 1, 'je': 1, 'sub': 1, 'or': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ae115`

---

## Cluster #1516: 1 functions (0.04%, cumul 99.78%)

- **Size bucket**: ?
- **Prologue**: `mov -> and -> cmp -> je`
- **Top mnemonics**: `je`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ae158` (264 B)

- End VA: `0x4ae260`
- Instructions: 95
- Top mnemonics: `{'mov': 10, 'je': 10, 'ret': 8, 'and': 7, 'cmp': 6, 'pop': 6, 'wait': 4, 'fnstsw': 4}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 0

### All 1 VAs in cluster:

`0x4ae158`

---

## Cluster #1517: 1 functions (0.04%, cumul 99.82%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> add -> mov`
- **Top mnemonics**: `add, push`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4ae260` (23 B)

- End VA: `0x4ae277`
- Instructions: 9
- Top mnemonics: `{'mov': 6, 'push': 1, 'add': 1, 'jmp': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: very short - likely stub/thunk

### All 1 VAs in cluster:

`0x4ae260`

---

## Cluster #1518: 1 functions (0.04%, cumul 99.85%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> add -> mov`
- **Top mnemonics**: `int3, push`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ae277` (73 B)

- End VA: `0x4ae2c0`
- Instructions: 36
- Top mnemonics: `{'int3': 13, 'mov': 7, 'push': 4, 'add': 2, 'lea': 2, 'fstp': 1, 'call': 1, 'fld': 1}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4ae277`

---

## Cluster #1519: 1 functions (0.04%, cumul 99.89%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> sub`
- **Top mnemonics**: `fld, int3`
- **Call pattern**: direct=0, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ae2c0` (32 B)

- End VA: `0x4ae2e0`
- Instructions: 20
- Top mnemonics: `{'int3': 9, 'mov': 3, 'fld': 2, 'push': 1, 'sub': 1, 'frndint': 1, 'fstp': 1, 'pop': 1}`
- Direct calls: 0
- Indirect calls: 0
- IAT refs: []
- Callers: 3

### All 1 VAs in cluster:

`0x4ae2c0`

---

## Cluster #1520: 1 functions (0.04%, cumul 99.93%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> movsd`
- **Top mnemonics**: `int3, movsd`
- **Call pattern**: direct=3-8, indirect=0
- **Terminal**: `int3`

### Representative function: `0x4ae2e0` (512 B)

- End VA: `0x4ae4e0`
- Instructions: 159
- Top mnemonics: `{'movsd': 28, 'mov': 24, 'int3': 13, 'jne': 11, 'xor': 9, 'comisd': 8, 'pop': 8, 'ret': 8}`
- Direct calls: 3
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ae2e0`

---

## Cluster #1521: 1 functions (0.04%, cumul 99.96%)

- **Size bucket**: ?
- **Prologue**: `mov -> push -> mov -> push`
- **Top mnemonics**: `pop`
- **Call pattern**: direct=1-2, indirect=0
- **Terminal**: `ret`

### Representative function: `0x4ae620` (193 B)

- End VA: `0x4ae6e1`
- Instructions: 71
- Top mnemonics: `{'mov': 15, 'pop': 14, 'ret': 7, 'sub': 4, 'je': 4, 'test': 4, 'and': 3, 'movsd': 3}`
- Direct calls: 1
- Indirect calls: 0
- IAT refs: []
- Callers: 1

### All 1 VAs in cluster:

`0x4ae620`

---

## Cluster #1522: 1 functions (0.04%, cumul 100.00%)

- **Size bucket**: ?
- **Prologue**: `push -> mov -> push -> cmp`
- **Top mnemonics**: `int3, jmp`
- **Call pattern**: direct=9+, indirect=0
- **Terminal**: `jmp`

### Representative function: `0x4ae6e1` (5897 B)

- End VA: `0x4afdea`
- Instructions: 2002
- Top mnemonics: `{'int3': 435, 'mov': 365, 'jmp': 263, 'lea': 245, 'nop': 176, 'call': 154, 'xor': 137, 'and': 52}`
- Direct calls: 154
- Indirect calls: 0
- IAT refs: []
- Callers: 1
- **Inferred role**: orchestrator; huge - probably state machine or large dispatcher

### All 1 VAs in cluster:

`0x4ae6e1`

---

