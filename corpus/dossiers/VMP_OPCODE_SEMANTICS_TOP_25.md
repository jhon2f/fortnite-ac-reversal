# EAC driver — top 25 VMP opcodes with semantic disassembly

Byte-verified. Each class disassembled from a representative handler.

## Opcode #1 — hash `8431868b58c78b56` — **8332 handlers, 65 B body**

Sample handler @ `0x14000ad87`:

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

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #2 — hash `09f7d47a3cf74582` — **1379 handlers, 83 B body**

Sample handler @ `0x14000aedd`:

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

**Semantic**: Enhanced forwarding — likely 2-slot write variant.

## Opcode #3 — hash `1d7ddf56d612d62d` — **940 handlers, 65 B body**

Sample handler @ `0x140010787`:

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

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #4 — hash `a3cbbb1ba9bd16ac` — **854 handlers, 65 B body**

Sample handler @ `0x14000ee06`:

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

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #5 — hash `74f04ab16549dd93` — **444 handlers, 65 B body**

Sample handler @ `0x14000b8dc`:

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

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #6 — hash `bc4b8cf900340485` — **415 handlers, 119 B body**

Sample handler @ `0x14000af5b`:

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

**Semantic**: Complex op — probably memory LOAD or ARITH-with-sideeffect.

## Opcode #7 — hash `e4e24630e26bdbcf` — **234 handlers, 83 B body**

Sample handler @ `0x14000b7d7`:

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

**Semantic**: Enhanced forwarding — likely 2-slot write variant.

## Opcode #8 — hash `9a389ab764a02871` — **200 handlers, 101 B body**

Sample handler @ `0x14000f00e`:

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

**Semantic**: unknown, size=101B, 15 insns.

## Opcode #9 — hash `7e9fd9eeb07f3317` — **160 handlers, 83 B body**

Sample handler @ `0x140018fe1`:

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

**Semantic**: Enhanced forwarding — likely 2-slot write variant.

## Opcode #10 — hash `250a482fb10c4384` — **154 handlers, 101 B body**

Sample handler @ `0x14000f788`:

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

**Semantic**: unknown, size=101B, 15 insns.

## Opcode #11 — hash `7c6324e339848e67` — **98 handlers, 65 B body**

Sample handler @ `0x14001ec48`:

```
14001ec48: mov      rax, qword ptr [r12]
14001ec4c: movabs   rcx, 0x64dffb25e96e2ca9
14001ec56: add      rcx, rax
14001ec59: mov      qword ptr [r12], rcx
14001ec5d: movabs   rdx, 0x25c0181212a40a02
14001ec67: add      rdx, rax
14001ec6a: mov      qword ptr [r12 + 0x1ac], rdx
14001ec72: add      rcx, qword ptr [r12 + 0xc0]
14001ec7a: movabs   rax, 0xc7aba3229d4f81de
14001ec84: add      rax, rcx
14001ec87: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #12 — hash `cfcf5104311f2a2b` — **76 handlers, 145 B body**

Sample handler @ `0x14000b39a`:

```
14000b39a: mov      rax, qword ptr [r12]
14000b39e: mov      ecx, dword ptr [r12 + 0x198]
14000b3a6: mov      rdx, qword ptr [r12 + 0x19c]
14000b3ae: mov      rsi, qword ptr [r12 + 0x1a4]
14000b3b6: movabs   rdi, 0x4a1c94dcbee74070
14000b3c0: add      rdi, rax
14000b3c3: mov      qword ptr [r12], rdi
14000b3c7: mov      r8, rsi
14000b3ca: shld     r8, rdx, 0x20
14000b3cf: shl      rdx, 0x20
14000b3d3: or       rdx, rcx
14000b3d6: mov      qword ptr [r12 + 0x198], rdx
14000b3de: mov      qword ptr [r12 + 0x1a0], r8
14000b3e6: shr      rsi, 0x20
14000b3ea: movabs   rcx, 0xae53e5b900000000
14000b3f4: or       rcx, rsi
14000b3f7: mov      qword ptr [r12 + 0x1a8], rcx
14000b3ff: movabs   rcx, 0x7ef57a7c6b96b545
14000b409: add      rcx, rax
14000b40c: mov      qword ptr [r12 + 0x1b0], rcx
14000b414: add      rdi, qword ptr [r12 + 0xc0]
14000b41c: movabs   rax, 0x99cb7e01a90520b0
14000b426: add      rax, rdi
14000b429: jmp      rax
```

**Semantic**: unknown, size=145B, 24 insns.

## Opcode #13 — hash `1648e95e579f480a` — **61 handlers, 127 B body**

Sample handler @ `0x14003ab06`:

```
14003ab06: mov      rax, qword ptr [r12]
14003ab0a: mov      rcx, qword ptr [r12 + 0x198]
14003ab12: mov      rdx, qword ptr [r12 + 0x1a0]
14003ab1a: movabs   rsi, 0x67838c370eb3c067
14003ab24: add      rsi, rax
14003ab27: mov      qword ptr [r12], rsi
14003ab2b: mov      dword ptr [r12 + 0x198], ecx
14003ab33: shrd     rcx, rdx, 0x20
14003ab38: mov      qword ptr [r12 + 0x19c], rcx
14003ab40: shr      rdx, 0x20
14003ab44: movabs   rcx, 0xaec214f300000000
14003ab4e: or       rcx, rdx
14003ab51: mov      qword ptr [r12 + 0x1a4], rcx
14003ab59: movabs   rcx, 0xf989ac6a93f5089c
14003ab63: add      rcx, rax
14003ab66: mov      qword ptr [r12 + 0x1ac], rcx
14003ab6e: add      rsi, qword ptr [r12 + 0xc0]
14003ab76: movabs   rax, 0xeffef58b7c77055f
14003ab80: add      rax, rsi
14003ab83: jmp      rax
```

**Semantic**: unknown, size=127B, 20 insns.

## Opcode #14 — hash `a0b8ea2a0cac3c55` — **35 handlers, 106 B body**

Sample handler @ `0x140015ca0`:

```
140015ca0: mov      rax, qword ptr [r12]
140015ca4: mov      rcx, qword ptr [r12 + 0x198]
140015cac: movabs   rdx, 0xc1ecf733b1c758a9
140015cb6: add      rdx, rax
140015cb9: mov      qword ptr [r12], rdx
140015cbd: mov      dword ptr [r12 + 0x198], ecx
140015cc5: shr      rcx, 0x20
140015cc9: movabs   rsi, 0xeb306bca00000000
140015cd3: or       rsi, rcx
140015cd6: mov      qword ptr [r12 + 0x19c], rsi
140015cde: movabs   rcx, 0x97dd77941eba021e
140015ce8: add      rcx, rax
140015ceb: mov      qword ptr [r12 + 0x1a4], rcx
140015cf3: add      rdx, qword ptr [r12 + 0xc0]
140015cfb: movabs   rax, 0xb242b99fc51123df
140015d05: add      rax, rdx
140015d08: jmp      rax
```

**Semantic**: unknown, size=106B, 17 insns.

## Opcode #15 — hash `e232aaecd5a845b5` — **33 handlers, 65 B body**

Sample handler @ `0x140047d57`:

```
140047d57: mov      rax, qword ptr [r12]
140047d5b: movabs   rcx, 0xb34acc58f6146d32
140047d65: add      rcx, rax
140047d68: mov      qword ptr [r12], rcx
140047d6c: movabs   rdx, 0xfc4a672e104b7612
140047d76: add      rdx, rax
140047d79: mov      qword ptr [r12 + 0x1a4], rdx
140047d81: add      rcx, qword ptr [r12 + 0xc0]
140047d89: movabs   rax, 0x40626f998d6df2c4
140047d93: add      rax, rcx
140047d96: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #16 — hash `bab465fe7b51eef4` — **23 handlers, 124 B body**

Sample handler @ `0x14004372f`:

```
14004372f: mov      rax, qword ptr [r12]
140043733: mov      rcx, qword ptr [r12 + 0x198]
14004373b: movabs   rdx, 0xf848700d94dbb922
140043745: add      rdx, rax
140043748: mov      qword ptr [r12], rdx
14004374c: mov      dword ptr [r12 + 0x198], ecx
140043754: shr      rcx, 0x20
140043758: movabs   rsi, 0x71230f7000000000
140043762: or       rsi, rcx
140043765: mov      qword ptr [r12 + 0x19c], rsi
14004376d: movabs   rcx, 0x9891ace1e7cc25df
140043777: mov      qword ptr [r12 + 0x1a4], rcx
14004377f: movabs   rcx, 0x6ff463b86be2e0a1
140043789: add      rcx, rax
14004378c: mov      qword ptr [r12 + 0x1ac], rcx
140043794: add      rdx, qword ptr [r12 + 0xc0]
14004379c: movabs   rax, 0x34a3c22ff9a52e01
1400437a6: add      rax, rdx
1400437a9: jmp      rax
```

**Semantic**: unknown, size=124B, 19 insns.

## Opcode #17 — hash `782ca83baefffa9e` — **13 handlers, 65 B body**

Sample handler @ `0x140039c9b`:

```
140039c9b: mov      rax, qword ptr [r12]
140039c9f: movabs   rcx, 0x20ff6aae6a5592eb
140039ca9: add      rcx, rax
140039cac: mov      qword ptr [r12], rcx
140039cb0: movabs   rdx, 0x660e8e150c985347
140039cba: add      rdx, rax
140039cbd: mov      qword ptr [r12 + 0x1a9], rdx
140039cc5: add      rcx, qword ptr [r12 + 0xc0]
140039ccd: movabs   rax, 0xda2d4096668d8959
140039cd7: add      rax, rcx
140039cda: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #18 — hash `39fd7a2b667011cc` — **13 handlers, 65 B body**

Sample handler @ `0x1400a7a17`:

```
1400a7a17: mov      rax, qword ptr [r12]
1400a7a1b: movabs   rcx, 0x70e9ef9062ca4dc8
1400a7a25: add      rcx, rax
1400a7a28: mov      qword ptr [r12], rcx
1400a7a2c: movabs   rdx, 0x9adbb101b771749b
1400a7a36: add      rdx, rax
1400a7a39: mov      qword ptr [r12 + 0x19c], rdx
1400a7a41: add      rcx, qword ptr [r12 + 0xc0]
1400a7a49: movabs   rax, 0x9d31ad9656f9ecde
1400a7a53: add      rax, rcx
1400a7a56: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #19 — hash `b197ea1d256d9e5d` — **12 handlers, 124 B body**

Sample handler @ `0x1400101fd`:

```
1400101fd: mov      rax, qword ptr [r12]
140010201: mov      ecx, dword ptr [r12 + 0x198]
140010209: mov      rdx, qword ptr [r12 + 0x19c]
140010211: movabs   rsi, 0x512a157cdbe76a8b
14001021b: add      rsi, rax
14001021e: mov      qword ptr [r12], rsi
140010222: mov      rdi, rdx
140010225: shl      rdi, 0x20
140010229: or       rdi, rcx
14001022c: mov      qword ptr [r12 + 0x198], rdi
140010234: shr      rdx, 0x20
140010238: movabs   rcx, 0xd39a07af00000000
140010242: or       rcx, rdx
140010245: mov      qword ptr [r12 + 0x1a0], rcx
14001024d: movabs   rcx, 0x12e70a1c4f10834e
140010257: add      rcx, rax
14001025a: mov      qword ptr [r12 + 0x1a8], rcx
140010262: add      rsi, qword ptr [r12 + 0xc0]
14001026a: movabs   rax, 0x50620b459729e666
140010274: add      rax, rsi
140010277: jmp      rax
```

**Semantic**: unknown, size=124B, 21 insns.

## Opcode #20 — hash `e3e51184c2e3677f` — **10 handlers, 65 B body**

Sample handler @ `0x14132114f`:

```
14132114f: mov      rax, qword ptr [r12]
141321153: movabs   rcx, 0x5245b5906fe6747f
14132115d: add      rcx, rax
141321160: mov      qword ptr [r12], rcx
141321164: movabs   rdx, 0x827b95e25dcbe794
14132116e: add      rdx, rax
141321171: mov      qword ptr [r12 + 0x199], rdx
141321179: add      rcx, qword ptr [r12 + 0xc0]
141321181: movabs   rax, 0x394be90bc9be6c09
14132118b: add      rax, rcx
14132118e: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #21 — hash `d4e6ab3fcf88ab69` — **6 handlers, 94 B body**

Sample handler @ `0x14005faf5`:

```
14005faf5: mov      rax, qword ptr [r12]
14005faf9: mov      ecx, dword ptr [r12 + 0x198]
14005fb01: movabs   rdx, 0x8b76728719e4d707
14005fb0b: add      rdx, rax
14005fb0e: mov      qword ptr [r12], rdx
14005fb12: movabs   rsi, 0x77958f8900000000
14005fb1c: or       rsi, rcx
14005fb1f: mov      qword ptr [r12 + 0x198], rsi
14005fb27: movabs   rcx, 0xf07c059a17722270
14005fb31: add      rcx, rax
14005fb34: mov      qword ptr [r12 + 0x1a0], rcx
14005fb3c: add      rdx, qword ptr [r12 + 0xc0]
14005fb44: movabs   rax, 0x3aa7ba78e46409af
14005fb4e: add      rax, rdx
14005fb51: jmp      rax
```

**Semantic**: unknown, size=94B, 15 insns.

## Opcode #22 — hash `b0b0d56faa2eafca` — **6 handlers, 127 B body**

Sample handler @ `0x1410e3ad5`:

```
1410e3ad5: mov      rax, qword ptr [r12]
1410e3ad9: mov      rcx, qword ptr [r12 + 0x198]
1410e3ae1: mov      rdx, qword ptr [r12 + 0x1a0]
1410e3ae9: movabs   rsi, 0x8d6b4091452aebe4
1410e3af3: add      rsi, rax
1410e3af6: mov      qword ptr [r12], rsi
1410e3afa: mov      byte ptr [r12 + 0x198], cl
1410e3b02: shrd     rcx, rdx, 8
1410e3b07: mov      qword ptr [r12 + 0x199], rcx
1410e3b0f: shr      rdx, 8
1410e3b13: movabs   rcx, 0x6000000000000000
1410e3b1d: or       rcx, rdx
1410e3b20: mov      qword ptr [r12 + 0x1a1], rcx
1410e3b28: movabs   rcx, 0xb51b9aab5918d072
1410e3b32: add      rcx, rax
1410e3b35: mov      qword ptr [r12 + 0x1a9], rcx
1410e3b3d: add      rsi, qword ptr [r12 + 0xc0]
1410e3b45: movabs   rax, 0x42e61185afad7ac9
1410e3b4f: add      rax, rsi
1410e3b52: jmp      rax
```

**Semantic**: unknown, size=127B, 20 insns.

## Opcode #23 — hash `b29a6d06efcd8d9c` — **5 handlers, 65 B body**

Sample handler @ `0x1400bf8d6`:

```
1400bf8d6: mov      rax, qword ptr [r12]
1400bf8da: movabs   rcx, 0x177eee792076875f
1400bf8e4: add      rcx, rax
1400bf8e7: mov      qword ptr [r12], rcx
1400bf8eb: movabs   rdx, 0x43d98144dbc360a
1400bf8f5: add      rdx, rax
1400bf8f8: mov      qword ptr [r12 + 0x1b8], rdx
1400bf900: add      rcx, qword ptr [r12 + 0xc0]
1400bf908: movabs   rax, 0xc04f6827fdc57675
1400bf912: add      rax, rcx
1400bf915: jmp      rax
```

**Semantic**: Standard forwarding handler (FWD_STD) — step VIP, store K2+VIP vector, jump.

## Opcode #24 — hash `a630e55497f59996` — **5 handlers, 111 B body**

Sample handler @ `0x140f3f695`:

```
140f3f695: mov      rax, qword ptr [r12]
140f3f699: mov      rcx, qword ptr [r12 + 0x198]
140f3f6a1: movabs   rdx, 0x90ee92a9698e6cec
140f3f6ab: add      rdx, rax
140f3f6ae: mov      qword ptr [r12], rdx
140f3f6b2: mov      dword ptr [r12 + 0x198], ecx
140f3f6ba: shr      rcx, 0x20
140f3f6be: mov      dword ptr [r12 + 0x19c], ecx
140f3f6c6: movabs   rcx, 0x1fbbfcb55adc0b3
140f3f6d0: mov      qword ptr [r12 + 0x1a0], rcx
140f3f6d8: movabs   rcx, 0x104ea7efa8fcf453
140f3f6e2: add      rcx, rax
140f3f6e5: mov      qword ptr [r12 + 0x1a8], rcx
140f3f6ed: add      rdx, qword ptr [r12 + 0xc0]
140f3f6f5: movabs   rax, 0x8820f6941b00be14
140f3f6ff: add      rax, rdx
140f3f702: jmp      rax
```

**Semantic**: unknown, size=111B, 17 insns.

## Opcode #25 — hash `be5d109b50812f6d` — **4 handlers, 106 B body**

Sample handler @ `0x141541f14`:

```
141541f14: mov      rax, qword ptr [r12]
141541f18: mov      rcx, qword ptr [r12 + 0x198]
141541f20: movabs   rdx, 0xfecdbe8d2fe478bf
141541f2a: add      rdx, rax
141541f2d: mov      qword ptr [r12], rdx
141541f31: mov      byte ptr [r12 + 0x198], cl
141541f39: shr      rcx, 8
141541f3d: movabs   rsi, 0x6100000000000000
141541f47: or       rsi, rcx
141541f4a: mov      qword ptr [r12 + 0x199], rsi
141541f52: movabs   rcx, 0x4c0e6f6bf3d3ea06
141541f5c: add      rcx, rax
141541f5f: mov      qword ptr [r12 + 0x1a1], rcx
141541f67: add      rdx, qword ptr [r12 + 0xc0]
141541f6f: movabs   rax, 0x1e39dfce027d6feb
141541f79: add      rax, rdx
141541f7c: jmp      rax
```

**Semantic**: unknown, size=106B, 17 insns.

