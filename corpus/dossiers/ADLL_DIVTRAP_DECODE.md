# adll Divide-Trap Anti-Debug Sites — byte-decoded

Generated: 2026-11-23 14:04:21

Two adll divide-by-register sites halt 99 of 627 chains with `#DE` divide-by-zero.  Byte-decode the surrounding instructions to see the anti-debug setup.

## `div r8` @ `0x18005c69d`

Raw bytes at VA (first 16): `49f7f031ff4989d3eb0231ff4c89d049`

Preceding + trap insns (byte-decoded):

```asm
  0x18005c635: imul rsi, r11
  0x18005c639: mov rax, rsi
  0x18005c63c: shr rax, 0x20
  0x18005c640: mov rcx, rsi
  0x18005c643: shr rcx, 0x3c
  0x18005c647: shr rax, cl
  0x18005c64a: xor rax, rsi
  0x18005c64d: imul rax, r11
  0x18005c651: xor rax, rdx
  0x18005c654: movabs rdx, 0xf4fa9f918dfc782e
  0x18005c65e: imul rdx, rax
  0x18005c662: movabs rcx, 0x9b4a8e4bc2b7741b
  0x18005c66c: xor rcx, rdx
  0x18005c66f: test r9, r9
  0x18005c672: je 0x18005c6cf
  0x18005c674: movabs rdx, 0xcf8a6cf61653ad36
  0x18005c67e: imul rax, rdx
  0x18005c682: movabs rsi, 0x6589e9e37fdd6f0
  0x18005c68c: xor rsi, rax
  0x18005c68f: mov r11, rcx
  0x18005c692: test r9, rcx
  0x18005c695: je 0x18005c6a7
  0x18005c697: mov rax, r11
  0x18005c69a: mul r10
  0x18005c69d: div r8  → TRAP
  0x18005c6a0: xor edi, edi
  0x18005c6a2: mov r11, rdx
  0x18005c6a5: jmp 0x18005c6a9
  0x18005c6a7: xor edi, edi
  0x18005c6a9: mov rax, r10
```

### What sets `r8` before the trap

## `div r11` @ `0x180006220`

Raw bytes at VA (first 16): `49f7f331ff4989d2eb0231ff4c89c849`

Preceding + trap insns (byte-decoded):

```asm
  0x1800061a9: shr r10, 0x20
  0x1800061ad: mov rcx, rdx
  0x1800061b0: shr rcx, 0x3c
  0x1800061b4: shr r10, cl
  0x1800061b7: xor r10, rdx
  0x1800061ba: imul r10, rax
  0x1800061be: xor r10, r8
  0x1800061c1: movabs rax, 0x684e6b858579b8e2
  0x1800061cb: imul rax, r10
  0x1800061cf: movabs rcx, 0xfc057f02570e88ef
  0x1800061d9: xor rcx, rax
  0x1800061dc: movabs rax, 0xcd2d5ba07b038669
  0x1800061e6: imul rax, r10
  0x1800061ea: movabs r8, 0xfae17c40f9298f3c
  0x1800061f4: xor r8, rax
  0x1800061f7: movabs rax, 0xe1393629d88c40c1
  0x180006201: imul rax, r10
  0x180006205: movabs rsi, 0x85be2fffd60990a5
  0x18000620f: xor rsi, rax
  0x180006212: mov r10, rcx
  0x180006215: test r8, rcx
  0x180006218: je 0x18000622a
  0x18000621a: mov rax, r10
  0x18000621d: mul r9
  0x180006220: div r11  → TRAP
  0x180006223: xor edi, edi
  0x180006225: mov r10, rdx
  0x180006228: jmp 0x18000622c
  0x18000622a: xor edi, edi
  0x18000622c: mov rax, r9
```

### What sets `r11` before the trap

