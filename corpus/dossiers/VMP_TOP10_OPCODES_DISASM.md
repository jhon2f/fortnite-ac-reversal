# EAC driver VMP — top 10 opcode classes with full disassembly

## Opcode #1 — `8431868b58c78b56` — 8332 handlers, 65B body

Sample @ `0x14000ad87`:

```
14000ad87: mov      rax, qword ptr [r12]
14000ad8b: movabs   rcx, 0x7fe59f46f8a41126
14000ad95: add      rcx, rax
14000ad98: mov      qword ptr [r12], rcx
14000ad9c: movabs   rdx, 0x89df036df5766867
14000ada6: add      rdx, rax
14000ada9: mov      qword ptr [r12 + 0x198], rdx
14000adb1: add      rcx, qword ptr [r12 + 0xc0]
14000adb9: movabs   rax, 0x800dcad75dc6926f
14000adc3: add      rax, rcx
14000adc6: jmp      rax
```

## Opcode #2 — `09f7d47a3cf74582` — 1379 handlers, 83B body

Sample @ `0x14000aedd`:

```
14000aedd: mov      rax, qword ptr [r12]
14000aee1: movabs   rcx, 0xbbfccf601fe94949
14000aeeb: add      rcx, rax
14000aeee: mov      qword ptr [r12], rcx
14000aef2: movabs   rdx, 0x524ce45482016158
14000aefc: mov      qword ptr [r12 + 0x198], rdx
14000af04: movabs   rdx, 0xa3f176bc138b6872
14000af0e: add      rdx, rax
14000af11: mov      qword ptr [r12 + 0x1a0], rdx
14000af19: add      rcx, qword ptr [r12 + 0xc0]
14000af21: movabs   rax, 0x19387cf133bc0bc7
14000af2b: add      rax, rcx
14000af2e: jmp      rax
```

## Opcode #3 — `1d7ddf56d612d62d` — 940 handlers, 65B body

Sample @ `0x140010787`:

```
140010787: mov      rax, qword ptr [r12]
14001078b: movabs   rcx, 0x473e6ac55e2f399
140010795: add      rcx, rax
140010798: mov      qword ptr [r12], rcx
14001079c: movabs   rdx, 0x89b3bca59527463c
1400107a6: add      rdx, rax
1400107a9: mov      qword ptr [r12 + 0x1a0], rdx
1400107b1: add      rcx, qword ptr [r12 + 0xc0]
1400107b9: movabs   rax, 0xb4141e3aa83efa61
1400107c3: add      rax, rcx
1400107c6: jmp      rax
```

## Opcode #4 — `a3cbbb1ba9bd16ac` — 854 handlers, 65B body

Sample @ `0x14000ee06`:

```
14000ee06: mov      rax, qword ptr [r12]
14000ee0a: movabs   rcx, 0xf728fe4395434bce
14000ee14: add      rcx, rax
14000ee17: mov      qword ptr [r12], rcx
14000ee1b: movabs   rdx, 0xfea2413f4c23d97e
14000ee25: add      rdx, rax
14000ee28: mov      qword ptr [r12 + 0x1b0], rdx
14000ee30: add      rcx, qword ptr [r12 + 0xc0]
14000ee38: movabs   rax, 0xd65bf630c5dd2f0d
14000ee42: add      rax, rcx
14000ee45: jmp      rax
```

## Opcode #5 — `74f04ab16549dd93` — 444 handlers, 65B body

Sample @ `0x14000b8dc`:

```
14000b8dc: mov      rax, qword ptr [r12]
14000b8e0: movabs   rcx, 0xc30d0d7d050236fb
14000b8ea: add      rcx, rax
14000b8ed: mov      qword ptr [r12], rcx
14000b8f1: movabs   rdx, 0x8364696e0da74333
14000b8fb: add      rdx, rax
14000b8fe: mov      qword ptr [r12 + 0x1a8], rdx
14000b906: add      rcx, qword ptr [r12 + 0xc0]
14000b90e: movabs   rax, 0xd3f72a3536af8143
14000b918: add      rax, rcx
14000b91b: jmp      rax
```

## Opcode #6 — `bc4b8cf900340485` — 415 handlers, 119B body

Sample @ `0x14000af5b`:

```
14000af5b: mov      rax, qword ptr [r12]
14000af5f: movabs   rcx, 0xc6b9839ebe4495e0
14000af69: add      rcx, rax
14000af6c: mov      qword ptr [r12], rcx
14000af70: movabs   rdx, 0x6de35bcb76a2db78
14000af7a: mov      qword ptr [r12 + 0x198], rdx
14000af82: movabs   rdx, 0x31a626c485282270
14000af8c: mov      qword ptr [r12 + 0x1a0], rdx
14000af94: movabs   rdx, 0x20286903e6dbffc0
14000af9e: mov      qword ptr [r12 + 0x1a8], rdx
14000afa6: movabs   rdx, 0xe8618477541de54e
14000afb0: add      rdx, rax
14000afb3: mov      qword ptr [r12 + 0x1b0], rdx
14000afbb: add      rcx, qword ptr [r12 + 0xc0]
14000afc3: movabs   rax, 0x933c3563d412e33d
14000afcd: add      rax, rcx
14000afd0: jmp      rax
```

## Opcode #7 — `e4e24630e26bdbcf` — 234 handlers, 83B body

Sample @ `0x14000b7d7`:

```
14000b7d7: mov      rax, qword ptr [r12]
14000b7db: movabs   rcx, 0xe2d52be4ae6a827d
14000b7e5: add      rcx, rax
14000b7e8: mov      qword ptr [r12], rcx
14000b7ec: movabs   rdx, 0x5928d1c282bb5f34
14000b7f6: mov      qword ptr [r12 + 0x1a8], rdx
14000b7fe: movabs   rdx, 0xb9e251d31dc76861
14000b808: add      rdx, rax
14000b80b: mov      qword ptr [r12 + 0x1b0], rdx
14000b813: add      rcx, qword ptr [r12 + 0xc0]
14000b81b: movabs   rax, 0x5529af63b83ecdd0
14000b825: add      rax, rcx
14000b828: jmp      rax
```

## Opcode #8 — `9a389ab764a02871` — 200 handlers, 101B body

Sample @ `0x14000f00e`:

```
14000f00e: mov      rax, qword ptr [r12]
14000f012: movabs   rcx, 0x3e82796596e6c5c9
14000f01c: add      rcx, rax
14000f01f: mov      qword ptr [r12], rcx
14000f023: movabs   rdx, 0x73067f2145a31324
14000f02d: mov      qword ptr [r12 + 0x198], rdx
14000f035: movabs   rdx, 0xf9dec03be1b737bf
14000f03f: mov      qword ptr [r12 + 0x1a0], rdx
14000f047: movabs   rdx, 0x5797f532598d496e
14000f051: add      rdx, rax
14000f054: mov      qword ptr [r12 + 0x1a8], rdx
14000f05c: add      rcx, qword ptr [r12 + 0xc0]
14000f064: movabs   rax, 0x91f3c3e753157ac6
14000f06e: add      rax, rcx
14000f071: jmp      rax
```

## Opcode #9 — `7e9fd9eeb07f3317` — 160 handlers, 83B body

Sample @ `0x140018fe1`:

```
140018fe1: mov      rax, qword ptr [r12]
140018fe5: movabs   rcx, 0xb252d6a87acad4d1
140018fef: add      rcx, rax
140018ff2: mov      qword ptr [r12], rcx
140018ff6: movabs   rdx, 0x821e9e28a8776057
140019000: mov      qword ptr [r12 + 0x1a0], rdx
140019008: movabs   rdx, 0xd13eff0160a4e5da
140019012: add      rdx, rax
140019015: mov      qword ptr [r12 + 0x1a8], rdx
14001901d: add      rcx, qword ptr [r12 + 0xc0]
140019025: movabs   rax, 0x87b5edf800c713
14001902f: add      rax, rcx
140019032: jmp      rax
```

## Opcode #10 — `250a482fb10c4384` — 154 handlers, 101B body

Sample @ `0x14000f788`:

```
14000f788: mov      rax, qword ptr [r12]
14000f78c: movabs   rcx, 0x60ef5c9ff188fe88
14000f796: add      rcx, rax
14000f799: mov      qword ptr [r12], rcx
14000f79d: movabs   rdx, 0x59523c692a72bb93
14000f7a7: mov      qword ptr [r12 + 0x1a0], rdx
14000f7af: movabs   rdx, 0x4e2eec01fd643575
14000f7b9: mov      qword ptr [r12 + 0x1a8], rdx
14000f7c1: movabs   rdx, 0x30b7bfe000458a3d
14000f7cb: add      rdx, rax
14000f7ce: mov      qword ptr [r12 + 0x1b0], rdx
14000f7d6: add      rcx, qword ptr [r12 + 0xc0]
14000f7de: movabs   rax, 0x359a0400c6c8804
14000f7e8: add      rax, rcx
14000f7eb: jmp      rax
```

