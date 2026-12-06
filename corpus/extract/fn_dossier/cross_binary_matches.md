# Cross-binary identical-byte function matches

Functions with identical 64-byte body (bytes 16-80) across ≥2 binaries. Indicates:
- MSVC CRT intrinsics / helpers (shared between binaries)
- Shared crypto primitives (SHA-1, SHA-256)
- Any code pattern embedded in multiple EAC binaries

**103 cross-binary matches found.**

## #1 hash `1d5b10ef8b6865b1` — 4 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140008640` (570 B)
- `driver` fn `0x140008880` (506 B)
- `adll` fn `0x1800012e0` (570 B)
- `adll` fn `0x180001520` (506 B)

## #2 hash `fd6a2c5f14a78b3e` — 4 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140262760` (1490 B)
- `driver` fn `0x140269e20` (1490 B)
- `adll` fn `0x1800cc320` (1490 B)
- `adll` fn `0x1800d39e0` (1490 B)

## #3 hash `d73a7ed88bfb540b` — 4 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x18022b8a0` (221 B)
- `bdll` fn `0x18022c310` (221 B)
- `adll` fn `0x1800c86b0` (221 B)
- `adll` fn `0x1800c87c0` (221 B)

## #4 hash `a5fc5b7549a6c016` — 3 fns across 3 binaries

Binaries: adll, bdll, driver

- `driver` fn `0x14027be40` (199 B)
- `bdll` fn `0x180291e30` (199 B)
- `adll` fn `0x1800e9380` (199 B)

## #5 hash `00f59f9a4f04a538` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140008360` (529 B)
- `adll` fn `0x180001000` (529 B)

## #6 hash `b6afac03d05b8f35` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140008a80` (651 B)
- `adll` fn `0x180001720` (651 B)

## #7 hash `1302a1e10fc0f782` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140008d20` (732 B)
- `adll` fn `0x1800019c0` (732 B)

## #8 hash `7c9593359ba54a28` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140009000` (745 B)
- `adll` fn `0x180001ca0` (745 B)

## #9 hash `a3160720d3aac725` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140009300` (1357 B)
- `adll` fn `0x180001fa0` (1357 B)

## #10 hash `cc1506f2dedd58d6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140009860` (1401 B)
- `adll` fn `0x180002500` (1401 B)

## #11 hash `dc92dcb9967c3024` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140009de0` (1399 B)
- `adll` fn `0x180002a80` (1399 B)

## #12 hash `4dd127e7511b2f87` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14000a360` (597 B)
- `adll` fn `0x180003000` (597 B)

## #13 hash `248f4c474ef322d6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14000a5c0` (598 B)
- `adll` fn `0x180003260` (598 B)

## #14 hash `972a21085c8742dd` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14000a820` (628 B)
- `adll` fn `0x1800034c0` (628 B)

## #15 hash `b8513079342ac52b` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x1402482a0` (794 B)
- `bdll` fn `0x18022c930` (794 B)

## #16 hash `f1bee4ee79eacca9` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c0c0` (215 B)
- `bdll` fn `0x18022dfc8` (215 B)

## #17 hash `3080411d814bde36` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c198` (241 B)
- `bdll` fn `0x18022e0a0` (241 B)

## #18 hash `a51551808a1db113` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c334` (109 B)
- `bdll` fn `0x18022e23c` (109 B)

## #19 hash `7a841ac9d444b8fe` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c494` (358 B)
- `bdll` fn `0x18022e39c` (358 B)

## #20 hash `3aeb29ef588770c2` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c5fc` (501 B)
- `bdll` fn `0x18022e504` (501 B)

## #21 hash `ea2aa2d6badd09bb` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c938` (160 B)
- `bdll` fn `0x18022e840` (160 B)

## #22 hash `f7a63d8d907ccaf6` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025c9d8` (273 B)
- `bdll` fn `0x18022e8e0` (273 B)

## #23 hash `96816514a3ab517a` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025cbac` (705 B)
- `bdll` fn `0x18022eab4` (705 B)

## #24 hash `43a9a71b7c99960b` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025cecc` (596 B)
- `bdll` fn `0x18022edd4` (596 B)

## #25 hash `42e6d2d1fa9f5eda` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025dd60` (1661 B)
- `bdll` fn `0x18022fc68` (1661 B)

## #26 hash `4cc82e85ab1cc0f0` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025e3e0` (554 B)
- `bdll` fn `0x1802302e8` (554 B)

## #27 hash `5f9e68786a3d1c84` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025e60c` (570 B)
- `bdll` fn `0x180230514` (570 B)

## #28 hash `5b5528ea32ebe701` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025e848` (773 B)
- `bdll` fn `0x180230750` (773 B)

## #29 hash `32a01f586cd8cd95` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025eb50` (102 B)
- `bdll` fn `0x180230a58` (102 B)

## #30 hash `7fb6c32fb4d9669c` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025ebb8` (561 B)
- `bdll` fn `0x180230ac0` (561 B)

## #31 hash `a79d96417a79fcc3` — 2 fns across 2 binaries

Binaries: bdll, driver

- `driver` fn `0x14025edec` (712 B)
- `bdll` fn `0x180230cf4` (712 B)

## #32 hash `5bf8d156c2183957` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14025fac0` (869 B)
- `adll` fn `0x1800c9960` (869 B)

## #33 hash `8cd9d03778fa708e` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402611c0` (824 B)
- `adll` fn `0x1800cad80` (824 B)

## #34 hash `9e4efa9a10425ba7` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140261520` (360 B)
- `adll` fn `0x1800cb0e0` (360 B)

## #35 hash `ab89a86b7a44db87` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402616a0` (362 B)
- `adll` fn `0x1800cb260` (362 B)

## #36 hash `56c6009ef676c17d` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140261940` (1665 B)
- `adll` fn `0x1800cb500` (1665 B)

## #37 hash `da59093cde47f5d8` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140261fe0` (1880 B)
- `adll` fn `0x1800cbba0` (1880 B)

## #38 hash `0875e2e6b8417023` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140262d40` (379 B)
- `adll` fn `0x1800cc900` (379 B)

## #39 hash `3eb5db16ed2fde98` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402636a0` (180 B)
- `adll` fn `0x1800cd260` (180 B)

## #40 hash `5d90f627c13ddb41` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140263760` (1229 B)
- `adll` fn `0x1800cd320` (1229 B)

## #41 hash `174fd1287734076e` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140263c40` (1520 B)
- `adll` fn `0x1800cd800` (1520 B)

## #42 hash `32f39ae0cfb36132` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140264240` (1648 B)
- `adll` fn `0x1800cde00` (1648 B)

## #43 hash `483885d4aa13b06c` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402648c0` (2567 B)
- `adll` fn `0x1800ce480` (2567 B)

## #44 hash `f6b6c030ae9536bb` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402652e0` (1937 B)
- `adll` fn `0x1800ceea0` (1937 B)

## #45 hash `96e1f451e1898c9c` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140265a80` (3266 B)
- `adll` fn `0x1800cf640` (3266 B)

## #46 hash `5043afef06168e04` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140267480` (1991 B)
- `adll` fn `0x1800d1040` (1991 B)

## #47 hash `163b95fc3a302c0a` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140267c60` (2823 B)
- `adll` fn `0x1800d1820` (2823 B)

## #48 hash `81d4c0132b8c83dc` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140268780` (2257 B)
- `adll` fn `0x1800d2340` (2257 B)

## #49 hash `a5cf380b51b2504b` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140269060` (3490 B)
- `adll` fn `0x1800d2c20` (3490 B)

## #50 hash `2d42b5904a8c2dec` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026ae40` (734 B)
- `adll` fn `0x1800d4a00` (734 B)

## #51 hash `ae2788d77bf568cf` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026b120` (1364 B)
- `adll` fn `0x1800d4ce0` (1364 B)

## #52 hash `3b2a991cbdc8a296` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026b6ad` (286 B)
- `adll` fn `0x1800d526d` (286 B)

## #53 hash `b751ca5912ae9152` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026b7cb` (476 B)
- `adll` fn `0x1800d538b` (476 B)

## #54 hash `6bb5c7c2f1cc59c0` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026b9c0` (5337 B)
- `adll` fn `0x1800d5580` (5337 B)

## #55 hash `448ceeba4b3e9add` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14026cea0` (4995 B)
- `adll` fn `0x1800d6a60` (4995 B)

## #56 hash `fec1e434b25563bf` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140270ce0` (557 B)
- `adll` fn `0x1800da8a0` (557 B)

## #57 hash `58fd692417fd9fb5` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140270f60` (4264 B)
- `adll` fn `0x1800dab20` (4264 B)

## #58 hash `8d7f2e678b803e10` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140272102` (332 B)
- `adll` fn `0x1800deb02` (332 B)

## #59 hash `84a85a768fd00bdc` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027224e` (148 B)
- `adll` fn `0x1800dec4e` (148 B)

## #60 hash `c10f5105b87ba8ec` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140272320` (115 B)
- `adll` fn `0x1800ded20` (115 B)

## #61 hash `fc90d0fc15a71896` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140272393` (83 B)
- `adll` fn `0x1800ded93` (83 B)

## #62 hash `99bc8e24bee01d6b` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027248b` (1598 B)
- `adll` fn `0x1800dee8b` (1598 B)

## #63 hash `bcb97a39393bd3f4` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140272e60` (471 B)
- `adll` fn `0x1800df860` (471 B)

## #64 hash `fd12d573fe1ce6f5` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140273040` (421 B)
- `adll` fn `0x1800dfa40` (421 B)

## #65 hash `4e40ea5a18694d3a` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140273f40` (683 B)
- `adll` fn `0x1800e0940` (683 B)

## #66 hash `a0b419ce35f57404` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140274200` (1141 B)
- `adll` fn `0x1800e0c00` (1141 B)

## #67 hash `69da245aced45bcc` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140274680` (550 B)
- `adll` fn `0x1800e1080` (550 B)

## #68 hash `4eb06ecf959ece03` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402748c0` (1135 B)
- `adll` fn `0x1800e12c0` (1135 B)

## #69 hash `9026e119c845404e` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140274d40` (1731 B)
- `adll` fn `0x1800e1740` (1731 B)

## #70 hash `664a10d01c66808a` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140275420` (149 B)
- `adll` fn `0x1800e1e20` (149 B)

## #71 hash `085638cd1c2cd5e4` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402754b5` (997 B)
- `adll` fn `0x1800e1eb5` (997 B)

## #72 hash `9c1b933f7e1ac153` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027589a` (91 B)
- `adll` fn `0x1800e229a` (91 B)

## #73 hash `7a45db21536a4ea6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140275900` (4567 B)
- `adll` fn `0x1800e2300` (4567 B)

## #74 hash `dab59be179c8fc3f` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140276ae0` (372 B)
- `adll` fn `0x1800e34e0` (372 B)

## #75 hash `b63dc8fc653427f6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140276c9b` (331 B)
- `adll` fn `0x1800e369b` (331 B)

## #76 hash `c18aa5797c097f3c` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140276f4a` (161 B)
- `adll` fn `0x1800e394a` (161 B)

## #77 hash `abcea2fdbc5c0043` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140277017` (391 B)
- `adll` fn `0x1800e3a17` (391 B)

## #78 hash `05c39dbe74edbdd6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140277200` (1435 B)
- `adll` fn `0x1800e3c00` (1435 B)

## #79 hash `111f6ca6f6aa0e32` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402779c0` (1116 B)
- `adll` fn `0x1800e43c0` (1116 B)

## #80 hash `69f387378be2c4d7` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140277e20` (440 B)
- `adll` fn `0x1800e4820` (440 B)

## #81 hash `c89608cc30ac7134` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140277fe0` (2242 B)
- `adll` fn `0x1800e49e0` (2242 B)

## #82 hash `5dff96e89509a401` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402788c0` (326 B)
- `adll` fn `0x1800e52c0` (326 B)

## #83 hash `e459e72ee78243c2` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140278a06` (582 B)
- `adll` fn `0x1800e5406` (582 B)

## #84 hash `509faaaee9c48876` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140278c4c` (149 B)
- `adll` fn `0x1800e564c` (149 B)

## #85 hash `483a02b173d9a6d6` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140278d00` (561 B)
- `adll` fn `0x1800e5700` (561 B)

## #86 hash `fab2ca3cb343e695` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140278f31` (317 B)
- `adll` fn `0x1800e5931` (317 B)

## #87 hash `d4d713e0f370b02d` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140279100` (1240 B)
- `adll` fn `0x1800e5b00` (1240 B)

## #88 hash `fe1b15029f689ed0` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x1402795e0` (2213 B)
- `adll` fn `0x1800e5fe0` (2213 B)

## #89 hash `b3fafb59701b5724` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140279ea0` (289 B)
- `adll` fn `0x1800e68a0` (289 B)

## #90 hash `3b7dcd37632d6d65` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x140279fe0` (118 B)
- `adll` fn `0x1800e69e0` (118 B)

## #91 hash `8b18497138cf77cc` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027a056` (612 B)
- `adll` fn `0x1800e6a56` (612 B)

## #92 hash `c429358a296e1eab` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027a2e0` (1451 B)
- `adll` fn `0x1800e6ce0` (1451 B)

## #93 hash `3e59f1726882f3cd` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027a8a0` (213 B)
- `adll` fn `0x1800e72a0` (213 B)

## #94 hash `c560cc54dd8f117a` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027a9e0` (268 B)
- `adll` fn `0x1800e73e0` (268 B)

## #95 hash `b07120cc8db08f3f` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027aaec` (579 B)
- `adll` fn `0x1800e74ec` (579 B)

## #96 hash `2bff26b42b5bee89` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027ad40` (3316 B)
- `adll` fn `0x1800e7740` (3316 B)

## #97 hash `0c25a70c03666ce2` — 2 fns across 2 binaries

Binaries: adll, driver

- `driver` fn `0x14027baa0` (145 B)
- `adll` fn `0x1800e84a0` (145 B)

## #98 hash `09caeb9105353340` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x180015fea` (5028 B)
- `adll` fn `0x1800b934e` (5090 B)

## #99 hash `ae3af80b4b0bb397` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x180131862` (202 B)
- `adll` fn `0x18005cd04` (202 B)

## #100 hash `c81817f1c8d22f1e` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x18022b500` (78 B)
- `adll` fn `0x1800dbbe0` (78 B)

## #101 hash `056052ba44870aca` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x180291d10` (103 B)
- `adll` fn `0x1800e9460` (103 B)

## #102 hash `a29423bc1bc0f409` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x180291d90` (144 B)
- `adll` fn `0x1800e92e0` (144 B)

## #103 hash `a73e6bd98a747795` — 2 fns across 2 binaries

Binaries: adll, bdll

- `bdll` fn `0x180292970` (168 B)
- `adll` fn `0x1800e87c0` (168 B)

