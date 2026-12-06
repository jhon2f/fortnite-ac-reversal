# EOSSDK OnClientActionRequired final invoke trace (Stage 34)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- Holder vtable (Stage 20): `0x181bb55e8`
- Notify-manager singleton (Stage 29): `0x182d41b68`
- Direct `call [reg+0x18]` sites scanned: **1379**
- `mov rax,[reg+0x18]; call rax` sites scanned: **14**
- Candidate OnAction invoke sites (struct-build score >= 2): **365**

## 1. Public SDK CallbackInfo struct (Stage 4 extraction)

```c
struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {
    void* ClientData;                         // +0x00
    void* ClientHandle;                       // +0x08 (opaque)
    int   ClientAction;                       // +0x10 (2-value enum)
    int   ActionReasonCode;                   // +0x14 (11-value enum)
    const char* ActionReasonDetailsString;    // +0x18
};  // sizeof = 0x20, strictly 8-byte aligned
```

## 2. All `[reg+0x18]` invoke candidates (filtered)

| # | site VA | kind | reg | enclosing fn | callers | build score | writes matched |
|---|---------|------|-----|--------------|---------|-------------|-----------------|
| 1 | `0x180a305be` | direct | rax | `0x180a305b0` | 0 | 3 | 1/5 |
| 2 | `0x180ae4bd4` | direct | rax | `0x180ae4b80` | 0 | 2 | 1/5 |
| 3 | `0x180af34a1` | direct | rax | `0x180af2ab0` | 0 | 2 | 2/5 |
| 4 | `0x180af5f5a` | direct | rax | `0x180af5e0c` | 0 | 3 | 1/5 |
| 5 | `0x180b80f41` | direct | rax | `0x180b8089e` | 0 | 3 | 1/5 |
| 6 | `0x180b890a1` | direct | rax | `0x180b88ce9` | 0 | 3 | 1/5 |
| 7 | `0x180b89b61` | direct | rax | `0x180b89723` | 0 | 3 | 1/5 |
| 8 | `0x180b8a566` | direct | rax | `0x180b8a138` | 0 | 3 | 1/5 |
| 9 | `0x180bc8d58` | direct | rax | `0x180bc8d0d` | 0 | 2 | 1/5 |
| 10 | `0x180be9055` | direct | rax | `0x180be9037` | 0 | 2 | 1/5 |
| 11 | `0x180be9590` | direct | rax | `0x180be9037` | 0 | 2 | 2/5 |
| 12 | `0x180c50c5d` | direct | rax | `0x180c50c12` | 0 | 2 | 1/5 |
| 13 | `0x180c58450` | direct | rax | `0x180c583c3` | 0 | 6 | 4/5 |
| 14 | `0x180c584ab` | direct | rax | `0x180c583c3` | 0 | 6 | 4/5 |
| 15 | `0x180c59514` | direct | rax | `0x180c594a0` | 1 | 2 | 1/5 |
| 16 | `0x180c5b841` | direct | rax | `0x180c5b7f2` | 0 | 3 | 1/5 |
| 17 | `0x180c5dc17` | direct | rax | `0x180c5dace` | 0 | 2 | 1/5 |
| 18 | `0x180ec4ed8` | direct | rax | `0x180ec4eb7` | 0 | 2 | 1/5 |
| 19 | `0x181019179` | direct | rax | `0x181019000` | 3 | 2 | 1/5 |
| 20 | `0x181038001` | direct | rax | `0x181037e5f` | 0 | 2 | 0/5 |
| 21 | `0x1810802ee` | direct | rax | `0x1810802c0` | 1 | 3 | 1/5 |
| 22 | `0x181090f9f` | direct | rax | `0x181090f31` | 0 | 4 | 3/5 |
| 23 | `0x1811523c8` | direct | rax | `0x1811523b9` | 0 | 2 | 2/5 |
| 24 | `0x1811525be` | direct | rax | `0x1811525a0` | 0 | 2 | 2/5 |
| 25 | `0x181163b79` | direct | rax | `0x181163b50` | 0 | 2 | 1/5 |
| 26 | `0x181213f07` | direct | rax | `0x181213ed0` | 0 | 2 | 2/5 |
| 27 | `0x18131d302` | direct | rax | `0x18131d2d0` | 0 | 2 | 1/5 |
| 28 | `0x18131d36a` | direct | rax | `0x18131d2d0` | 0 | 2 | 1/5 |
| 29 | `0x18131d4ac` | direct | rax | `0x18131d470` | 0 | 4 | 1/5 |
| 30 | `0x18131e541` | direct | rax | `0x18131e510` | 0 | 2 | 1/5 |
| 31 | `0x18131e570` | direct | rax | `0x18131e510` | 0 | 2 | 1/5 |
| 32 | `0x18131ea92` | direct | rax | `0x18131ea60` | 0 | 2 | 1/5 |
| 33 | `0x18131ead3` | direct | rax | `0x18131ea60` | 0 | 2 | 1/5 |
| 34 | `0x18131f8fd` | direct | rax | `0x18131f8b0` | 0 | 2 | 1/5 |
| 35 | `0x181320121` | direct | rax | `0x1813200f0` | 0 | 4 | 1/5 |
| 36 | `0x181320150` | direct | rax | `0x1813200f0` | 0 | 2 | 1/5 |
| 37 | `0x1813204f4` | direct | rax | `0x181320459` | 0 | 3 | 2/5 |
| 38 | `0x1813bca1f` | direct | rax | `0x1813bc9a0` | 0 | 2 | 2/5 |
| 39 | `0x1814b8ff5` | direct | rax | `0x1814b8ce0` | 4 | 4 | 2/5 |
| 40 | `0x1814b9010` | direct | rax | `0x1814b8ce0` | 4 | 4 | 2/5 |
| 41 | `0x1814b925f` | direct | rax | `0x1814b8ce0` | 4 | 4 | 2/5 |
| 42 | `0x181606ca7` | direct | rax | `0x181606c5e` | 0 | 3 | 2/5 |
| 43 | `0x1816811c4` | direct | rax | `0x1816811a0` | 0 | 2 | 1/5 |
| 44 | `0x181684d1b` | direct | rax | `0x181684cd0` | 0 | 4 | 1/5 |
| 45 | `0x18168ab8a` | direct | rax | `0x18168ab41` | 0 | 2 | 1/5 |
| 46 | `0x18168b3c2` | direct | rax | `0x18168b377` | 0 | 2 | 1/5 |
| 47 | `0x18168d3ca` | direct | rax | `0x18168d38c` | 0 | 2 | 1/5 |
| 48 | `0x18168d961` | direct | rax | `0x18168d8d6` | 0 | 2 | 1/5 |
| 49 | `0x18169cd1a` | direct | rax | `0x18169ccad` | 0 | 2 | 2/5 |
| 50 | `0x1816b328d` | direct | rax | `0x1816b3216` | 0 | 2 | 1/5 |
| 51 | `0x1816fafa1` | direct | rax | `0x1816faf58` | 0 | 2 | 1/5 |
| 52 | `0x181717a17` | direct | rax | `0x181717850` | 0 | 2 | 1/5 |
| 53 | `0x18171cce9` | direct | rax | `0x18171ccc0` | 0 | 2 | 1/5 |
| 54 | `0x1817250ba` | direct | rax | `0x181724e10` | 0 | 2 | 1/5 |
| 55 | `0x181725127` | direct | rax | `0x181724e10` | 0 | 2 | 1/5 |
| 56 | `0x181736a9e` | direct | rax | `0x181735f60` | 0 | 2 | 0/5 |
| 57 | `0x181760db6` | direct | rax | `0x181760a10` | 2 | 2 | 1/5 |
| 58 | `0x181761155` | direct | rax | `0x181761120` | 7 | 2 | 1/5 |
| 59 | `0x181761162` | direct | rax | `0x181761120` | 7 | 2 | 1/5 |
| 60 | `0x18177cfeb` | direct | rax | `0x18177cfa0` | 0 | 2 | 1/5 |
| 61 | `0x1817818c8` | direct | rax | `0x181781838` | 0 | 4 | 3/5 |
| 62 | `0x181784c4e` | direct | rax | `0x18178466b` | 0 | 4 | 3/5 |
| 63 | `0x18178b36f` | direct | rax | `0x18178b324` | 0 | 2 | 1/5 |
| 64 | `0x18178c06d` | direct | rax | `0x18178c04b` | 0 | 2 | 1/5 |
| 65 | `0x1817b5ff5` | direct | rax | `0x1817b5f80` | 0 | 3 | 1/5 |
| 66 | `0x1817dc195` | direct | rax | `0x1817dc16f` | 0 | 2 | 0/5 |
| 67 | `0x1817e1c25` | direct | rax | `0x1817e1bd0` | 0 | 2 | 1/5 |
| 68 | `0x1817e1c42` | direct | rax | `0x1817e1bd0` | 0 | 2 | 1/5 |
| 69 | `0x1817f35ed` | direct | rax | `0x1817f35d0` | 1 | 3 | 2/5 |
| 70 | `0x1817f657b` | direct | rax | `0x1817f6570` | 0 | 2 | 1/5 |
| 71 | `0x1817f8379` | direct | rax | `0x1817f8360` | 0 | 2 | 1/5 |
| 72 | `0x1817f8fda` | direct | rax | `0x1817f8dc6` | 0 | 2 | 1/5 |
| 73 | `0x1817fcc19` | direct | rax | `0x1817fcbf0` | 0 | 3 | 2/5 |
| 74 | `0x1818105c2` | direct | rax | `0x18180f640` | 1 | 4 | 3/5 |
| 75 | `0x181810d03` | direct | rax | `0x181810cf8` | 0 | 2 | 2/5 |
| 76 | `0x18181259c` | direct | rax | `0x181811ce0` | 0 | 2 | 1/5 |
| 77 | `0x181818b4e` | direct | rax | `0x181818b46` | 0 | 2 | 2/5 |
| 78 | `0x181818ecb` | direct | rax | `0x181818ec3` | 0 | 2 | 2/5 |
| 79 | `0x181822bcd` | direct | rax | `0x181822b90` | 0 | 3 | 2/5 |
| 80 | `0x181831412` | direct | rax | `0x1818313ff` | 0 | 2 | 2/5 |
| 81 | `0x181831802` | direct | rax | `0x1818317ef` | 0 | 2 | 2/5 |
| 82 | `0x181831bf2` | direct | rax | `0x181831bdf` | 0 | 2 | 2/5 |
| 83 | `0x181838aca` | direct | rax | `0x1818389a1` | 0 | 2 | 2/5 |
| 84 | `0x181856209` | direct | rax | `0x1818561c0` | 2 | 2 | 1/5 |
| 85 | `0x18186e493` | direct | rax | `0x18186e410` | 0 | 2 | 1/5 |
| 86 | `0x181899e9c` | direct | rax | `0x181899e69` | 0 | 2 | 2/5 |
| 87 | `0x18189f8d4` | direct | rax | `0x18189f890` | 0 | 4 | 2/5 |
| 88 | `0x1818b381e` | direct | rax | `0x1818b37d0` | 0 | 2 | 1/5 |
| 89 | `0x1818b38ee` | direct | rax | `0x1818b38a0` | 0 | 2 | 1/5 |
| 90 | `0x1818c3ee5` | direct | rax | `0x1818c3e60` | 1 | 2 | 1/5 |
| 91 | `0x1818c4115` | direct | rax | `0x1818c40c0` | 0 | 3 | 3/5 |
| 92 | `0x181927041` | direct | rax | `0x181927020` | 0 | 2 | 1/5 |
| 93 | `0x1819565e6` | direct | rax | `0x181956590` | 1 | 3 | 2/5 |
| 94 | `0x180be9054` | direct | r8 | `0x180be9037` | 0 | 2 | 1/5 |
| 95 | `0x180be958f` | direct | r8 | `0x180be9037` | 0 | 2 | 2/5 |
| 96 | `0x1816811c3` | direct | r8 | `0x1816811a0` | 0 | 2 | 1/5 |
| 97 | `0x180a1248b` | direct | rcx | `0x180a12200` | 0 | 3 | 2/5 |
| 98 | `0x180a16c9d` | direct | rcx | `0x180a16b50` | 2 | 4 | 2/5 |
| 99 | `0x180a1966b` | direct | rcx | `0x180a193e0` | 0 | 3 | 2/5 |
| 100 | `0x180a9438b` | direct | rcx | `0x180a94100` | 0 | 3 | 2/5 |
| 101 | `0x180a95eed` | direct | rcx | `0x180a95da0` | 2 | 4 | 2/5 |
| 102 | `0x180a9661b` | direct | rcx | `0x180a96390` | 0 | 3 | 2/5 |
| 103 | `0x180adf3e9` | direct | rcx | `0x180adf380` | 2 | 2 | 1/5 |
| 104 | `0x180b04c5d` | direct | rcx | `0x180b04b10` | 2 | 4 | 2/5 |
| 105 | `0x180b0658b` | direct | rcx | `0x180b06300` | 0 | 3 | 2/5 |
| 106 | `0x180b0a48b` | direct | rcx | `0x180b0a200` | 0 | 3 | 2/5 |
| 107 | `0x180b179db` | direct | rcx | `0x180b17750` | 0 | 3 | 2/5 |
| 108 | `0x180b948bb` | direct | rcx | `0x180b94630` | 0 | 3 | 2/5 |
| 109 | `0x180b950eb` | direct | rcx | `0x180b94e60` | 0 | 3 | 2/5 |
| 110 | `0x180b9a16d` | direct | rcx | `0x180b9a020` | 2 | 4 | 2/5 |
| 111 | `0x180b9ad2d` | direct | rcx | `0x180b9abe0` | 2 | 4 | 2/5 |
| 112 | `0x180b9afbd` | direct | rcx | `0x180b9ae70` | 2 | 4 | 2/5 |
| 113 | `0x180b9b7bb` | direct | rcx | `0x180b9b530` | 0 | 3 | 2/5 |
| 114 | `0x180b9c0eb` | direct | rcx | `0x180b9be60` | 0 | 3 | 2/5 |
| 115 | `0x180c130db` | direct | rcx | `0x180c12e50` | 1 | 3 | 2/5 |
| 116 | `0x180c1454d` | direct | rcx | `0x180c14400` | 2 | 4 | 2/5 |
| 117 | `0x180c14cdb` | direct | rcx | `0x180c14a50` | 0 | 3 | 2/5 |
| 118 | `0x180c1518b` | direct | rcx | `0x180c14f00` | 0 | 3 | 2/5 |
| 119 | `0x180c8236b` | direct | rcx | `0x180c820e0` | 0 | 3 | 2/5 |
| 120 | `0x180f0813d` | direct | rcx | `0x180f07ff0` | 2 | 4 | 2/5 |
| 121 | `0x180f0d9fb` | direct | rcx | `0x180f0d770` | 0 | 3 | 2/5 |
| 122 | `0x180f956dd` | direct | rcx | `0x180f95590` | 1 | 4 | 2/5 |
| 123 | `0x180f95c7d` | direct | rcx | `0x180f95b30` | 1 | 4 | 2/5 |
| 124 | `0x180f9608d` | direct | rcx | `0x180f95f40` | 1 | 4 | 2/5 |
| 125 | `0x180f9644d` | direct | rcx | `0x180f96300` | 1 | 4 | 2/5 |
| 126 | `0x180f9687d` | direct | rcx | `0x180f96730` | 1 | 4 | 2/5 |
| 127 | `0x180f970bd` | direct | rcx | `0x180f96f70` | 2 | 4 | 2/5 |
| 128 | `0x180f97a0b` | direct | rcx | `0x180f97780` | 0 | 3 | 2/5 |
| 129 | `0x18104bf6d` | direct | rcx | `0x18104be20` | 2 | 4 | 2/5 |
| 130 | `0x18104c2cd` | direct | rcx | `0x18104c180` | 2 | 4 | 2/5 |
| 131 | `0x18104c87d` | direct | rcx | `0x18104c730` | 2 | 4 | 2/5 |
| 132 | `0x18104cdfd` | direct | rcx | `0x18104ccb0` | 1 | 4 | 2/5 |
| 133 | `0x18104d08d` | direct | rcx | `0x18104cf40` | 1 | 4 | 2/5 |
| 134 | `0x18104d84b` | direct | rcx | `0x18104d5c0` | 0 | 3 | 2/5 |
| 135 | `0x18104dcfb` | direct | rcx | `0x18104da70` | 0 | 3 | 2/5 |
| 136 | `0x18104e1ab` | direct | rcx | `0x18104df20` | 0 | 3 | 2/5 |
| 137 | `0x1810df1dd` | direct | rcx | `0x1810df090` | 1 | 4 | 2/5 |
| 138 | `0x1810dfd8d` | direct | rcx | `0x1810dfc40` | 2 | 4 | 2/5 |
| 139 | `0x1810e0beb` | direct | rcx | `0x1810e0960` | 0 | 3 | 2/5 |
| 140 | `0x1810e388d` | direct | rcx | `0x1810e3740` | 1 | 4 | 2/5 |
| 141 | `0x1810e665d` | direct | rcx | `0x1810e6510` | 1 | 4 | 2/5 |
| 142 | `0x1810e6d2d` | direct | rcx | `0x1810e6be0` | 1 | 4 | 2/5 |
| 143 | `0x18115103d` | direct | rcx | `0x181150ef0` | 2 | 4 | 2/5 |
| 144 | `0x1811512cd` | direct | rcx | `0x181151180` | 2 | 4 | 2/5 |
| 145 | `0x18115298b` | direct | rcx | `0x181152700` | 0 | 3 | 2/5 |
| 146 | `0x181152e3b` | direct | rcx | `0x181152bb0` | 0 | 3 | 2/5 |
| 147 | `0x18115b4cb` | direct | rcx | `0x18115b240` | 0 | 3 | 2/5 |
| 148 | `0x1811b5b4d` | direct | rcx | `0x1811b5a00` | 1 | 4 | 2/5 |
| 149 | `0x1811b602d` | direct | rcx | `0x1811b5ee0` | 1 | 4 | 2/5 |
| 150 | `0x1811b62bd` | direct | rcx | `0x1811b6170` | 1 | 4 | 2/5 |
| 151 | `0x1811b654d` | direct | rcx | `0x1811b6400` | 1 | 4 | 2/5 |
| 152 | `0x1811b6b2d` | direct | rcx | `0x1811b69e0` | 1 | 4 | 2/5 |
| 153 | `0x1811b6f3d` | direct | rcx | `0x1811b6df0` | 1 | 4 | 2/5 |
| 154 | `0x1811b77fb` | direct | rcx | `0x1811b7570` | 0 | 3 | 2/5 |
| 155 | `0x1811b7cab` | direct | rcx | `0x1811b7a20` | 0 | 3 | 2/5 |
| 156 | `0x18124029b` | direct | rcx | `0x181240010` | 0 | 3 | 2/5 |
| 157 | `0x1812420ad` | direct | rcx | `0x181241f60` | 2 | 4 | 2/5 |
| 158 | `0x181244a7d` | direct | rcx | `0x181244930` | 1 | 4 | 2/5 |
| 159 | `0x18124507b` | direct | rcx | `0x181244df0` | 0 | 3 | 2/5 |
| 160 | `0x1812b9943` | direct | rcx | `0x1812b96b0` | 0 | 3 | 2/5 |
| 161 | `0x1812bd42d` | direct | rcx | `0x1812bd2e0` | 2 | 4 | 2/5 |
| 162 | `0x1812bdf2d` | direct | rcx | `0x1812bdde0` | 2 | 4 | 2/5 |
| 163 | `0x1812be1bd` | direct | rcx | `0x1812be070` | 2 | 4 | 2/5 |
| 164 | `0x1812be51d` | direct | rcx | `0x1812be3d0` | 2 | 4 | 2/5 |
| 165 | `0x1812c0c7b` | direct | rcx | `0x1812c09f0` | 0 | 3 | 2/5 |
| 166 | `0x1812c112b` | direct | rcx | `0x1812c0ea0` | 0 | 3 | 2/5 |
| 167 | `0x1812c15db` | direct | rcx | `0x1812c1350` | 0 | 3 | 2/5 |
| 168 | `0x1812c1a8b` | direct | rcx | `0x1812c1800` | 0 | 3 | 2/5 |
| 169 | `0x1812c1f4b` | direct | rcx | `0x1812c1cc0` | 0 | 3 | 2/5 |
| 170 | `0x1812c32dd` | direct | rcx | `0x1812c3190` | 1 | 4 | 2/5 |
| 171 | `0x1812c356d` | direct | rcx | `0x1812c3420` | 1 | 4 | 2/5 |
| 172 | `0x1812c37fd` | direct | rcx | `0x1812c36b0` | 1 | 4 | 2/5 |
| 173 | `0x1812c3a8d` | direct | rcx | `0x1812c3940` | 1 | 4 | 2/5 |
| 174 | `0x1812c3d1d` | direct | rcx | `0x1812c3bd0` | 1 | 4 | 2/5 |
| 175 | `0x1812c3fad` | direct | rcx | `0x1812c3e60` | 1 | 4 | 2/5 |
| 176 | `0x1812c423d` | direct | rcx | `0x1812c40f0` | 1 | 4 | 2/5 |
| 177 | `0x18141e96d` | direct | rcx | `0x18141e820` | 2 | 4 | 2/5 |
| 178 | `0x18141ebfd` | direct | rcx | `0x18141eab0` | 2 | 4 | 2/5 |
| 179 | `0x18141f0eb` | direct | rcx | `0x18141ee60` | 0 | 3 | 2/5 |
| 180 | `0x18141f5ab` | direct | rcx | `0x18141f320` | 0 | 3 | 2/5 |
| 181 | `0x1814f299b` | direct | rcx | `0x1814f2710` | 0 | 3 | 2/5 |
| 182 | `0x1814fa88d` | direct | rcx | `0x1814fa740` | 2 | 4 | 2/5 |
| 183 | `0x1814fcbbb` | direct | rcx | `0x1814fc930` | 0 | 3 | 2/5 |
| 184 | `0x1815bec4d` | direct | rcx | `0x1815beb00` | 2 | 4 | 2/5 |
| 185 | `0x1815beedd` | direct | rcx | `0x1815bed90` | 1 | 4 | 2/5 |
| 186 | `0x1815bf16d` | direct | rcx | `0x1815bf020` | 1 | 4 | 2/5 |
| 187 | `0x1815bf57d` | direct | rcx | `0x1815bf430` | 1 | 4 | 2/5 |
| 188 | `0x1815bf9cd` | direct | rcx | `0x1815bf880` | 1 | 4 | 2/5 |
| 189 | `0x1815bfc5d` | direct | rcx | `0x1815bfb10` | 1 | 4 | 2/5 |
| 190 | `0x1815bfeed` | direct | rcx | `0x1815bfda0` | 1 | 4 | 2/5 |
| 191 | `0x1815c017d` | direct | rcx | `0x1815c0030` | 1 | 4 | 2/5 |
| 192 | `0x1815c040d` | direct | rcx | `0x1815c02c0` | 2 | 4 | 2/5 |
| 193 | `0x1815c07db` | direct | rcx | `0x1815c0550` | 0 | 3 | 2/5 |
| 194 | `0x1815c0c8b` | direct | rcx | `0x1815c0a00` | 0 | 3 | 2/5 |
| 195 | `0x181649a0b` | direct | rcx | `0x181649780` | 0 | 3 | 2/5 |
| 196 | `0x18164c2cd` | direct | rcx | `0x18164c180` | 2 | 4 | 2/5 |
| 197 | `0x18164c81d` | direct | rcx | `0x18164c6d0` | 2 | 4 | 2/5 |
| 198 | `0x18164caad` | direct | rcx | `0x18164c960` | 2 | 4 | 2/5 |
| 199 | `0x18164ce6d` | direct | rcx | `0x18164cd20` | 2 | 4 | 2/5 |
| 200 | `0x18164d78b` | direct | rcx | `0x18164d500` | 0 | 3 | 2/5 |
| 201 | `0x18164dc3b` | direct | rcx | `0x18164d9b0` | 0 | 3 | 2/5 |
| 202 | `0x18164e0eb` | direct | rcx | `0x18164de60` | 0 | 3 | 2/5 |
| 203 | `0x18164e5eb` | direct | rcx | `0x18164e360` | 0 | 3 | 2/5 |
| 204 | `0x1816c247e` | direct | rcx | `0x1816c2430` | 2 | 3 | 1/5 |
| 205 | `0x1816c2e1f` | direct | rcx | `0x1816c2de0` | 2 | 2 | 2/5 |
| 206 | `0x1816e8c78` | direct | rcx | `0x1816e8c50` | 0 | 2 | 1/5 |
| 207 | `0x1816e9617` | direct | rcx | `0x1816e95f0` | 1 | 2 | 1/5 |
| 208 | `0x18179793e` | direct | rcx | `0x181797815` | 0 | 2 | 2/5 |
| 209 | `0x1817da15b` | direct | rcx | `0x1817da142` | 0 | 2 | 1/5 |
| 210 | `0x180a1248a` | direct | r9 | `0x180a12200` | 0 | 3 | 2/5 |
| 211 | `0x180a16c9c` | direct | r9 | `0x180a16b50` | 2 | 4 | 2/5 |
| 212 | `0x180a1966a` | direct | r9 | `0x180a193e0` | 0 | 3 | 2/5 |
| 213 | `0x180a9438a` | direct | r9 | `0x180a94100` | 0 | 3 | 2/5 |
| 214 | `0x180a95eec` | direct | r9 | `0x180a95da0` | 2 | 4 | 2/5 |
| 215 | `0x180a9661a` | direct | r9 | `0x180a96390` | 0 | 3 | 2/5 |
| 216 | `0x180adf3e8` | direct | r9 | `0x180adf380` | 2 | 2 | 1/5 |
| 217 | `0x180b04c5c` | direct | r9 | `0x180b04b10` | 2 | 4 | 2/5 |
| 218 | `0x180b0658a` | direct | r9 | `0x180b06300` | 0 | 3 | 2/5 |
| 219 | `0x180b0a48a` | direct | r9 | `0x180b0a200` | 0 | 3 | 2/5 |
| 220 | `0x180b179da` | direct | r9 | `0x180b17750` | 0 | 3 | 2/5 |
| 221 | `0x180b948ba` | direct | r9 | `0x180b94630` | 0 | 3 | 2/5 |
| 222 | `0x180b950ea` | direct | r9 | `0x180b94e60` | 0 | 3 | 2/5 |
| 223 | `0x180b9a16c` | direct | r9 | `0x180b9a020` | 2 | 4 | 2/5 |
| 224 | `0x180b9ad2c` | direct | r9 | `0x180b9abe0` | 2 | 4 | 2/5 |
| 225 | `0x180b9afbc` | direct | r9 | `0x180b9ae70` | 2 | 4 | 2/5 |
| 226 | `0x180b9b7ba` | direct | r9 | `0x180b9b530` | 0 | 3 | 2/5 |
| 227 | `0x180b9c0ea` | direct | r9 | `0x180b9be60` | 0 | 3 | 2/5 |
| 228 | `0x180c130da` | direct | r9 | `0x180c12e50` | 1 | 3 | 2/5 |
| 229 | `0x180c1454c` | direct | r9 | `0x180c14400` | 2 | 4 | 2/5 |
| 230 | `0x180c14cda` | direct | r9 | `0x180c14a50` | 0 | 3 | 2/5 |
| 231 | `0x180c1518a` | direct | r9 | `0x180c14f00` | 0 | 3 | 2/5 |
| 232 | `0x180c8236a` | direct | r9 | `0x180c820e0` | 0 | 3 | 2/5 |
| 233 | `0x180f0813c` | direct | r9 | `0x180f07ff0` | 2 | 4 | 2/5 |
| 234 | `0x180f0d9fa` | direct | r9 | `0x180f0d770` | 0 | 3 | 2/5 |
| 235 | `0x180f956dc` | direct | r9 | `0x180f95590` | 1 | 4 | 2/5 |
| 236 | `0x180f95c7c` | direct | r9 | `0x180f95b30` | 1 | 4 | 2/5 |
| 237 | `0x180f9608c` | direct | r9 | `0x180f95f40` | 1 | 4 | 2/5 |
| 238 | `0x180f9644c` | direct | r9 | `0x180f96300` | 1 | 4 | 2/5 |
| 239 | `0x180f9687c` | direct | r9 | `0x180f96730` | 1 | 4 | 2/5 |
| 240 | `0x180f970bc` | direct | r9 | `0x180f96f70` | 2 | 4 | 2/5 |
| 241 | `0x180f97a0a` | direct | r9 | `0x180f97780` | 0 | 3 | 2/5 |
| 242 | `0x18104bf6c` | direct | r9 | `0x18104be20` | 2 | 4 | 2/5 |
| 243 | `0x18104c2cc` | direct | r9 | `0x18104c180` | 2 | 4 | 2/5 |
| 244 | `0x18104c87c` | direct | r9 | `0x18104c730` | 2 | 4 | 2/5 |
| 245 | `0x18104cdfc` | direct | r9 | `0x18104ccb0` | 1 | 4 | 2/5 |
| 246 | `0x18104d08c` | direct | r9 | `0x18104cf40` | 1 | 4 | 2/5 |
| 247 | `0x18104d84a` | direct | r9 | `0x18104d5c0` | 0 | 3 | 2/5 |
| 248 | `0x18104dcfa` | direct | r9 | `0x18104da70` | 0 | 3 | 2/5 |
| 249 | `0x18104e1aa` | direct | r9 | `0x18104df20` | 0 | 3 | 2/5 |
| 250 | `0x1810df1dc` | direct | r9 | `0x1810df090` | 1 | 4 | 2/5 |
| 251 | `0x1810dfd8c` | direct | r9 | `0x1810dfc40` | 2 | 4 | 2/5 |
| 252 | `0x1810e0bea` | direct | r9 | `0x1810e0960` | 0 | 3 | 2/5 |
| 253 | `0x1810e388c` | direct | r9 | `0x1810e3740` | 1 | 4 | 2/5 |
| 254 | `0x1810e665c` | direct | r9 | `0x1810e6510` | 1 | 4 | 2/5 |
| 255 | `0x1810e6d2c` | direct | r9 | `0x1810e6be0` | 1 | 4 | 2/5 |
| 256 | `0x18115103c` | direct | r9 | `0x181150ef0` | 2 | 4 | 2/5 |
| 257 | `0x1811512cc` | direct | r9 | `0x181151180` | 2 | 4 | 2/5 |
| 258 | `0x18115298a` | direct | r9 | `0x181152700` | 0 | 3 | 2/5 |
| 259 | `0x181152e3a` | direct | r9 | `0x181152bb0` | 0 | 3 | 2/5 |
| 260 | `0x18115b4ca` | direct | r9 | `0x18115b240` | 0 | 3 | 2/5 |
| 261 | `0x1811b5b4c` | direct | r9 | `0x1811b5a00` | 1 | 4 | 2/5 |
| 262 | `0x1811b602c` | direct | r9 | `0x1811b5ee0` | 1 | 4 | 2/5 |
| 263 | `0x1811b62bc` | direct | r9 | `0x1811b6170` | 1 | 4 | 2/5 |
| 264 | `0x1811b654c` | direct | r9 | `0x1811b6400` | 1 | 4 | 2/5 |
| 265 | `0x1811b6b2c` | direct | r9 | `0x1811b69e0` | 1 | 4 | 2/5 |
| 266 | `0x1811b6f3c` | direct | r9 | `0x1811b6df0` | 1 | 4 | 2/5 |
| 267 | `0x1811b77fa` | direct | r9 | `0x1811b7570` | 0 | 3 | 2/5 |
| 268 | `0x1811b7caa` | direct | r9 | `0x1811b7a20` | 0 | 3 | 2/5 |
| 269 | `0x18124029a` | direct | r9 | `0x181240010` | 0 | 3 | 2/5 |
| 270 | `0x1812420ac` | direct | r9 | `0x181241f60` | 2 | 4 | 2/5 |
| 271 | `0x181244a7c` | direct | r9 | `0x181244930` | 1 | 4 | 2/5 |
| 272 | `0x18124507a` | direct | r9 | `0x181244df0` | 0 | 3 | 2/5 |
| 273 | `0x1812b9942` | direct | r9 | `0x1812b96b0` | 0 | 3 | 2/5 |
| 274 | `0x1812bd42c` | direct | r9 | `0x1812bd2e0` | 2 | 4 | 2/5 |
| 275 | `0x1812bdf2c` | direct | r9 | `0x1812bdde0` | 2 | 4 | 2/5 |
| 276 | `0x1812be1bc` | direct | r9 | `0x1812be070` | 2 | 4 | 2/5 |
| 277 | `0x1812be51c` | direct | r9 | `0x1812be3d0` | 2 | 4 | 2/5 |
| 278 | `0x1812c0c7a` | direct | r9 | `0x1812c09f0` | 0 | 3 | 2/5 |
| 279 | `0x1812c112a` | direct | r9 | `0x1812c0ea0` | 0 | 3 | 2/5 |
| 280 | `0x1812c15da` | direct | r9 | `0x1812c1350` | 0 | 3 | 2/5 |
| 281 | `0x1812c1a8a` | direct | r9 | `0x1812c1800` | 0 | 3 | 2/5 |
| 282 | `0x1812c1f4a` | direct | r9 | `0x1812c1cc0` | 0 | 3 | 2/5 |
| 283 | `0x1812c32dc` | direct | r9 | `0x1812c3190` | 1 | 4 | 2/5 |
| 284 | `0x1812c356c` | direct | r9 | `0x1812c3420` | 1 | 4 | 2/5 |
| 285 | `0x1812c37fc` | direct | r9 | `0x1812c36b0` | 1 | 4 | 2/5 |
| 286 | `0x1812c3a8c` | direct | r9 | `0x1812c3940` | 1 | 4 | 2/5 |
| 287 | `0x1812c3d1c` | direct | r9 | `0x1812c3bd0` | 1 | 4 | 2/5 |
| 288 | `0x1812c3fac` | direct | r9 | `0x1812c3e60` | 1 | 4 | 2/5 |
| 289 | `0x1812c423c` | direct | r9 | `0x1812c40f0` | 1 | 4 | 2/5 |
| 290 | `0x18141e96c` | direct | r9 | `0x18141e820` | 2 | 4 | 2/5 |
| 291 | `0x18141ebfc` | direct | r9 | `0x18141eab0` | 2 | 4 | 2/5 |
| 292 | `0x18141f0ea` | direct | r9 | `0x18141ee60` | 0 | 3 | 2/5 |
| 293 | `0x18141f5aa` | direct | r9 | `0x18141f320` | 0 | 3 | 2/5 |
| 294 | `0x1814f299a` | direct | r9 | `0x1814f2710` | 0 | 3 | 2/5 |
| 295 | `0x1814fa88c` | direct | r9 | `0x1814fa740` | 2 | 4 | 2/5 |
| 296 | `0x1814fcbba` | direct | r9 | `0x1814fc930` | 0 | 3 | 2/5 |
| 297 | `0x1815bec4c` | direct | r9 | `0x1815beb00` | 2 | 4 | 2/5 |
| 298 | `0x1815beedc` | direct | r9 | `0x1815bed90` | 1 | 4 | 2/5 |
| 299 | `0x1815bf16c` | direct | r9 | `0x1815bf020` | 1 | 4 | 2/5 |
| 300 | `0x1815bf57c` | direct | r9 | `0x1815bf430` | 1 | 4 | 2/5 |
| 301 | `0x1815bf9cc` | direct | r9 | `0x1815bf880` | 1 | 4 | 2/5 |
| 302 | `0x1815bfc5c` | direct | r9 | `0x1815bfb10` | 1 | 4 | 2/5 |
| 303 | `0x1815bfeec` | direct | r9 | `0x1815bfda0` | 1 | 4 | 2/5 |
| 304 | `0x1815c017c` | direct | r9 | `0x1815c0030` | 1 | 4 | 2/5 |
| 305 | `0x1815c040c` | direct | r9 | `0x1815c02c0` | 2 | 4 | 2/5 |
| 306 | `0x1815c07da` | direct | r9 | `0x1815c0550` | 0 | 3 | 2/5 |
| 307 | `0x1815c0c8a` | direct | r9 | `0x1815c0a00` | 0 | 3 | 2/5 |
| 308 | `0x181649a0a` | direct | r9 | `0x181649780` | 0 | 3 | 2/5 |
| 309 | `0x18164c2cc` | direct | r9 | `0x18164c180` | 2 | 4 | 2/5 |
| 310 | `0x18164c81c` | direct | r9 | `0x18164c6d0` | 2 | 4 | 2/5 |
| 311 | `0x18164caac` | direct | r9 | `0x18164c960` | 2 | 4 | 2/5 |
| 312 | `0x18164ce6c` | direct | r9 | `0x18164cd20` | 2 | 4 | 2/5 |
| 313 | `0x18164d78a` | direct | r9 | `0x18164d500` | 0 | 3 | 2/5 |
| 314 | `0x18164dc3a` | direct | r9 | `0x18164d9b0` | 0 | 3 | 2/5 |
| 315 | `0x18164e0ea` | direct | r9 | `0x18164de60` | 0 | 3 | 2/5 |
| 316 | `0x18164e5ea` | direct | r9 | `0x18164e360` | 0 | 3 | 2/5 |
| 317 | `0x1816c247d` | direct | r9 | `0x1816c2430` | 2 | 3 | 1/5 |
| 318 | `0x1816c2e1e` | direct | r9 | `0x1816c2de0` | 2 | 2 | 2/5 |
| 319 | `0x1816e8c77` | direct | r9 | `0x1816e8c50` | 0 | 2 | 1/5 |
| 320 | `0x1816e9616` | direct | r9 | `0x1816e95f0` | 1 | 2 | 1/5 |
| 321 | `0x18179793d` | direct | r9 | `0x181797815` | 0 | 2 | 2/5 |
| 322 | `0x1817da15a` | direct | r9 | `0x1817da142` | 0 | 2 | 1/5 |
| 323 | `0x181210751` | direct | rdx | `0x1812106a1` | 0 | 2 | 1/5 |
| 324 | `0x1815da413` | direct | rdx | `0x1815da3b7` | 0 | 3 | 2/5 |
| 325 | `0x1815db243` | direct | rdx | `0x1815db1e7` | 0 | 3 | 2/5 |
| 326 | `0x1817f64cf` | direct | rdx | `0x1817f6410` | 0 | 2 | 1/5 |
| 327 | `0x181949e9e` | direct | rdx | `0x181949e80` | 2 | 2 | 2/5 |
| 328 | `0x1815da412` | direct | r10 | `0x1815da3b7` | 0 | 3 | 2/5 |
| 329 | `0x1815db242` | direct | r10 | `0x1815db1e7` | 0 | 3 | 2/5 |
| 330 | `0x18171cead` | direct | rbx | `0x18171ce80` | 0 | 2 | 0/5 |
| 331 | `0x18072418a` | direct | rbp | `0x180724090` | 3 | 2 | 1/5 |
| 332 | `0x1807241e9` | direct | rbp | `0x180724090` | 3 | 2 | 0/5 |
| 333 | `0x1811bff7a` | direct | rbp | `0x1811bf3fb` | 0 | 4 | 3/5 |
| 334 | `0x1811c0d37` | direct | rbp | `0x1811c01cb` | 0 | 4 | 2/5 |
| 335 | `0x1811ca540` | direct | rbp | `0x1811c9bbb` | 0 | 5 | 4/5 |
| 336 | `0x1815edcf5` | direct | rbp | `0x1815ed0fe` | 0 | 2 | 0/5 |
| 337 | `0x1818831ea` | direct | rbp | `0x181883100` | 0 | 3 | 1/5 |
| 338 | `0x180724189` | direct | r13 | `0x180724090` | 3 | 2 | 1/5 |
| 339 | `0x1807241e8` | direct | r13 | `0x180724090` | 3 | 2 | 0/5 |
| 340 | `0x1811bff79` | direct | r13 | `0x1811bf3fb` | 0 | 4 | 3/5 |
| 341 | `0x1811c0d36` | direct | r13 | `0x1811c01cb` | 0 | 4 | 2/5 |
| 342 | `0x1811ca53f` | direct | r13 | `0x1811c9bbb` | 0 | 5 | 4/5 |
| 343 | `0x1815edcf4` | direct | r13 | `0x1815ed0fe` | 0 | 2 | 0/5 |
| 344 | `0x18072411e` | direct | rsi | `0x180724090` | 3 | 4 | 1/5 |
| 345 | `0x1810eeb26` | direct | rsi | `0x1810ee8e6` | 0 | 2 | 1/5 |
| 346 | `0x1811bf256` | direct | rsi | `0x1811be8e9` | 0 | 4 | 4/5 |
| 347 | `0x1815c5104` | direct | rsi | `0x1815c4691` | 0 | 2 | 0/5 |
| 348 | `0x1815d0b09` | direct | rsi | `0x1815d0aad` | 0 | 10 | 4/5 |
| 349 | `0x1818b164e` | direct | rsi | `0x1818b1610` | 0 | 2 | 1/5 |
| 350 | `0x181949eee` | direct | rsi | `0x181949e80` | 2 | 2 | 2/5 |
| 351 | `0x18195f7c9` | direct | rsi | `0x18195f7a8` | 0 | 2 | 1/5 |
| 352 | `0x18072411d` | direct | r14 | `0x180724090` | 3 | 4 | 1/5 |
| 353 | `0x1810eeb25` | direct | r14 | `0x1810ee8e6` | 0 | 2 | 1/5 |
| 354 | `0x1811bf255` | direct | r14 | `0x1811be8e9` | 0 | 4 | 4/5 |
| 355 | `0x1815c5103` | direct | r14 | `0x1815c4691` | 0 | 2 | 0/5 |
| 356 | `0x1815d0b08` | direct | r14 | `0x1815d0aad` | 0 | 10 | 4/5 |
| 357 | `0x18129b902` | direct | rdi | `0x18129b03d` | 0 | 4 | 3/5 |
| 358 | `0x1814b6e18` | direct | rdi | `0x1814b6474` | 0 | 2 | 1/5 |
| 359 | `0x18183836d` | direct | rdi | `0x181838340` | 0 | 2 | 2/5 |
| 360 | `0x18129b901` | direct | r15 | `0x18129b03d` | 0 | 4 | 3/5 |
| 361 | `0x1814b6e17` | direct | r15 | `0x1814b6474` | 0 | 2 | 1/5 |
| 362 | `0x181a00579` | mov_then_call | rax | `0x181a00560` | 0 | 3 | 1/5 |
| 363 | `0x1819facc0` | mov_then_call | r8 | `0x1819fac90` | 41 | 2 | 1/5 |
| 364 | `0x181949d16` | mov_then_call | rdx | `0x181949cd0` | 1 | 2 | 1/5 |
| 365 | `0x18191a06e` | mov_then_call | rdi | `0x181919f60` | 1 | 2 | 1/5 |

## 3. Per-site struct build + offset verification

### Site 1: `0x180a305be` (reg=rax, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a305b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 4 | reg ecx | `0x180a3052e` |
| `0x10` | ClientAction | 8 | reg rax | `0x180a3053b` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x180a3053f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 4 | reg eax | `0x180a30543` |
| `0x28` | 4 | imm 0xffffffff | `0x180a30559` |

### Site 2: `0x180ae4bd4` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180ae4b80`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x180ae4b80` |
| `0x10` | ClientAction | 8 | reg rsi | `0x180ae4b85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x180ae4b93` |
| `0x28` | 8 | reg rax | `0x180ae4b9c` |

### Site 3: `0x180af34a1` (reg=rax, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180af2ab0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 4 | reg eax | `0x180af3465` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x180af3441` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 4: `0x180af5f5a` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180af5e0c`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg r12 | `0x180af5eba` |
| `0x10` | ClientAction | 8 | reg r12 | `0x180af5ec2` |
| `0x18` | ActionReasonDetails | 4 | reg edi | `0x180af5efb` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

### Site 5: `0x180b80f41` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b8089e`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | imm 0x2 | `0x180b80ee6` |
| `0x0` | ClientData | 8 | reg rsi | `0x180b80f28` |
| `0x10` | ClientAction | 8 | reg rax | `0x180b80eee` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x18` | 8 | reg rax | `0x180b80efa` |

### Site 6: `0x180b890a1` (reg=rax, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b88ce9`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b89045` |
| `0x0` | ClientData | 8 | reg rax | `0x180b89079` |
| `0x10` | ClientAction | 8 | reg rax | `0x180b8905a` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 7: `0x180b89b61` (reg=rax, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b89723`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b89b04` |
| `0x0` | ClientData | 8 | reg rax | `0x180b89b38` |
| `0x10` | ClientAction | 8 | reg rax | `0x180b89b19` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 8: `0x180b8a566` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b8a138`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b8a508` |
| `0x0` | ClientData | 8 | reg rcx | `0x180b8a547` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b8a514` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 9: `0x180bc8d58` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180bc8d0d`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180bc8d30` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x180bc8d36` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x70` | 8 | reg rax | `0x180bc8cca` |
| `0x78` | 1 | reg sil | `0x180bc8cd1` |

### Site 10: `0x180be9055` (reg=rax, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180be9037`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg r12 | `0x180be8fe1` |
| `0x10` | ClientAction | 8 | reg r12 | `0x180be8fe5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 11: `0x180be9590` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180be9037`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r15 | `0x180be9527` |
| `0x8` | ClientHandle | 8 | reg r15 | `0x180be953c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 12: `0x180c50c5d` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180c50c12`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c50c35` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x180c50c3b` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 13: `0x180c58450` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **6**
- enclosing fn: `0x180c583c3`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c583ef` |
| `0x0` | ClientData | 8 | reg rax | `0x180c5842e` |
| `0x8` | ClientHandle | 8 | reg rax | `0x180c583f2` |
| `0x8` | ClientHandle | 8 | reg rax | `0x180c58440` |
| `0x10` | ClientAction | 4 | reg eax | `0x180c583fa` |
| `0x14` | ActionReasonCode | 4 | reg r8d | `0x180c583fd` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x1a` | 1 | imm 0x0 | `0x180c58401` |

### Site 14: `0x180c584ab` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **6**
- enclosing fn: `0x180c583c3`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c5842e` |
| `0x0` | ClientData | 8 | reg rax | `0x180c5848b` |
| `0x8` | ClientHandle | 8 | reg rax | `0x180c58440` |
| `0x8` | ClientHandle | 8 | reg rax | `0x180c5849c` |
| `0x10` | ClientAction | 4 | imm 0x11 | `0x180c58453` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x180c5845f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 15: `0x180c59514` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180c594a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x180c594a0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x180c594a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180c5946f` from fn `0x180c59460`

### Site 16: `0x180c5b841` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c5b7f2`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rdi | `0x180c5b80c` |
| `0x0` | ClientData | 8 | reg rcx | `0x180c5b827` |
| `0x8` | ClientHandle | 4 | imm 0x2 | `0x180c5b80f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 17: `0x180c5dc17` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180c5dace`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c5db95` |
| `0x10` | ClientAction | 8 | reg rax | `0x180c5dbc0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x50` | 8 | reg r15 | `0x180c5dbcc` |
| `0x60` | 8 | reg r15 | `0x180c5dbd0` |

### Site 18: `0x180ec4ed8` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180ec4eb7`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x180ec4e8d` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x180ec4eaa` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg r12 | `0x180ec4e91` |
| `-0x20` | 8 | reg r14 | `0x180ec4e9c` |
| `-0x28` | 8 | reg r15 | `0x180ec4ea6` |
| `-0x18` | 8 | reg r13 | `0x180ec4eb7` |

### Site 19: `0x181019179` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181019000`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rsi | `0x18101915c` |
| `0x10` | ClientAction | 8 | reg rsi | `0x181019131` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181016c59` from fn `0x181016520`
- call @ `0x181016c98` from fn `0x181016520`
- call @ `0x181035a2c` from fn `0x1810357b5`

### Site 20: `0x181038001` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181037e5f`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r13 | `0x181037f98` |
| `0x18` | ActionReasonDetails | 4 | reg ecx | `0x181037f8a` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xb0` | 4 | reg eax | `0x181037f69` |
| `0xb4` | 4 | reg eax | `0x181037f7d` |
| `0x30` | 8 | reg rax | `0x181037f94` |
| `0x1c` | 4 | reg r14d | `0x181037f9c` |
| `0x20` | 8 | reg r12 | `0x181037fa0` |
| `0x2c` | 4 | reg ebx | `0x181037fa4` |
| `-0x20` | 8 | reg rcx | `0x181037fb3` |
| `-0x58` | 4 | reg eax | `0x181037fb7` |
| `-0x40` | 8 | reg rbx | `0x181037ff7` |

### Site 21: `0x1810802ee` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1810802c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x181080280` |
| `0x8` | ClientHandle | 8 | reg rbx | `0x1810802c0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1810802c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18108028f` from fn `0x181080280`

### Site 22: `0x181090f9f` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181090f31`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181090f50` |
| `0x8` | ClientHandle | 4 | reg eax | `0x181090f54` |
| `0x10` | ClientAction | 4 | reg r13d | `0x181090f5e` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x181090f62` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x20` | 8 | reg rax | `0x181090f40` |
| `-0x18` | 8 | reg rax | `0x181090f4c` |
| `0xc` | 4 | imm 0x80 | `0x181090f57` |
| `0x20` | 8 | reg rax | `0x181090f65` |
| `0x28` | 4 | reg eax | `0x181090f69` |
| `0x30` | 8 | reg rax | `0x181090f6c` |
| `0x38` | 8 | reg rax | `0x181090f70` |

### Site 23: `0x1811523c8` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1811523b9`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r15 | `0x181152365` |
| `0x8` | ClientHandle | 8 | reg r15 | `0x181152332` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 24: `0x1811525be` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1811525a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r15 | `0x181152560` |
| `0x8` | ClientHandle | 8 | reg r15 | `0x18115252d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 25: `0x181163b79` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181163b50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x181163b50` |
| `0x10` | ClientAction | 8 | reg rsi | `0x181163b55` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 26: `0x181213f07` (reg=rax, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181213ed0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181213ee3` |
| `0x8` | ClientHandle | 8 | reg rax | `0x181213eef` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 27: `0x18131d302` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131d2d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18131d2d0` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x18131d2d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 28: `0x18131d36a` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131d2d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18131d2d0` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x18131d2d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 29: `0x18131d4ac` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18131d470`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg eax | `0x18131d40e` |
| `0x0` | ClientData | 4 | reg eax | `0x18131d41d` |
| `0x8` | ClientHandle | 8 | reg rax | `0x18131d410` |
| `0x8` | ClientHandle | 8 | reg rax | `0x18131d41f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 30: `0x18131e541` (reg=rax, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131e510`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg ebp | `0x18131e4f3` |
| `0x8` | ClientHandle | 8 | reg rbp | `0x18131e4f8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 31: `0x18131e570` (reg=rax, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131e510`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg ebp | `0x18131e4f3` |
| `0x8` | ClientHandle | 8 | reg rbp | `0x18131e4f8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 32: `0x18131ea92` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131ea60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18131ea60` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x18131ea65` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 33: `0x18131ead3` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131ea60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18131ea60` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x18131ea65` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 34: `0x18131f8fd` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18131f8b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | imm 0x0 | `0x18131f88a` |
| `0x8` | ClientHandle | 8 | imm 0x0 | `0x18131f893` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 35: `0x181320121` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1813200f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 1 | reg al | `0x181320097` |
| `0x0` | ClientData | 4 | reg eax | `0x1813200a5` |
| `0x8` | ClientHandle | 8 | imm 0x1 | `0x181320099` |
| `0x8` | ClientHandle | 8 | reg rax | `0x1813200a7` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 36: `0x181320150` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1813200f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1813200f0` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x1813200f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rsi | `0x18132012b` |
| `0x28` | 8 | reg rbx | `0x181320130` |

### Site 37: `0x1813204f4` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181320459`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rsi | `0x181320483` |
| `0x10` | ClientAction | 8 | reg rax | `0x181320487` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x181320460` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x28` | 8 | reg rcx | `0x181320468` |
| `0x20` | 8 | reg rax | `0x18132046c` |
| `0x30` | 8 | reg rsi | `0x18132047b` |
| `0x38` | 8 | reg rax | `0x18132047f` |
| `-0x60` | 8 | reg rdi | `0x18132048b` |
| `-0x58` | 8 | reg rdi | `0x18132048f` |
| `-0x50` | 8 | reg rdi | `0x181320493` |
| `-0x48` | 8 | reg rdi | `0x181320497` |

### Site 38: `0x1813bca1f` (reg=rax, kind=direct)

- struct base register: **`r9`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1813bc9a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x1813bc9f9` |
| `0x8` | ClientHandle | 8 | reg r12 | `0x1813bc9f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 39: `0x1814b8ff5` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1814b8ce0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814b8fb8` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x1814b8fb1` |
| `0x10` | ClientAction | 8 | reg rdi | `0x1814b8fc2` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x1814b8fc6` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814b8fbb` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1814b903b` from fn `0x1814b8ce0`
- call @ `0x1814b9561` from fn `0x1814b8ce0`
- call @ `0x1814b9703` from fn `0x1814b8ce0`
- call @ `0x1814f75f8` from fn `0x1814f7340`

### Site 40: `0x1814b9010` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1814b8ce0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814b8fb8` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x1814b8fb1` |
| `0x10` | ClientAction | 8 | reg rdi | `0x1814b8fc2` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x1814b8fc6` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814b8fbb` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1814b903b` from fn `0x1814b8ce0`
- call @ `0x1814b9561` from fn `0x1814b8ce0`
- call @ `0x1814b9703` from fn `0x1814b8ce0`
- call @ `0x1814f75f8` from fn `0x1814f7340`

### Site 41: `0x1814b925f` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1814b8ce0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814b91fb` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x1814b91ed` |
| `0x10` | ClientAction | 8 | reg rdi | `0x1814b9215` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x1814b9219` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814b91fe` |
| `0x20` | 8 | reg rdi | `0x1814b9205` |
| `0x28` | 8 | reg rdi | `0x1814b9209` |
| `0x48` | 8 | reg rdi | `0x1814b920d` |
| `0x58` | 8 | reg rdi | `0x1814b9211` |
| `0x30` | 8 | reg rdi | `0x1814b921d` |
| `0x38` | 4 | reg edi | `0x1814b9221` |
| `0x3c` | 4 | imm 0x80 | `0x1814b9224` |
| `0x40` | 4 | imm 0xffffffff | `0x1814b922b` |
| `0x44` | 4 | reg edi | `0x1814b9232` |
| `0x50` | 8 | reg rdi | `0x1814b9235` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1814b903b` from fn `0x1814b8ce0`
- call @ `0x1814b9561` from fn `0x1814b8ce0`
- call @ `0x1814b9703` from fn `0x1814b8ce0`
- call @ `0x1814f75f8` from fn `0x1814f7340`

### Site 42: `0x181606ca7` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181606c5e`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rcx | `0x181606c50` |
| `0x10` | ClientAction | 8 | reg rdx | `0x181606c4c` |
| `0x18` | ActionReasonDetails | 8 | reg rbx | `0x181606c5e` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x18` | 8 | reg rbp | `0x181606c65` |
| `-0x20` | 8 | reg rsi | `0x181606c6c` |
| `-0x28` | 8 | reg r12 | `0x181606c70` |
| `-0x30` | 8 | reg r13 | `0x181606c74` |
| `-0x38` | 8 | reg r14 | `0x181606c78` |

### Site 43: `0x1816811c4` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816811a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816811a0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1816811a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 44: `0x181684d1b` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181684cd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181684c82` |
| `0x0` | ClientData | 8 | reg rcx | `0x181684c95` |
| `0x8` | ClientHandle | 4 | imm 0x0 | `0x181684c7b` |
| `0x10` | ClientAction | 8 | reg rbx | `0x181684c8c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x0 | `0x181684c98` |

### Site 45: `0x18168ab8a` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18168ab41`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18168ab20` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x18168ab25` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x30` | 8 | reg r14 | `0x18168ab41` |

### Site 46: `0x18168b3c2` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18168b377`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18168b39a` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x18168b3a0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 47: `0x18168d3ca` (reg=rax, kind=direct)

- struct base register: **`rdx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18168d38c`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18168d3b4` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x18168d3ac` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 48: `0x18168d961` (reg=rax, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18168d8d6`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbx | `0x18168d944` |
| `0x10` | ClientAction | 8 | reg r13 | `0x18168d940` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 49: `0x18169cd1a` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18169ccad`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18169ccd4` |
| `0x8` | ClientHandle | 8 | reg rcx | `0x18169ccd0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 50: `0x1816b328d` (reg=rax, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816b3216`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1816b3216` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x1816b321d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x10` | 8 | reg r14 | `0x1816b3221` |
| `-0x18` | 8 | reg r15 | `0x1816b322c` |

### Site 51: `0x1816fafa1` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816faf58`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1816faf30` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x1816faf35` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x30` | 8 | reg r14 | `0x1816faf58` |

### Site 52: `0x181717a17` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181717850`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x1817179fa` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1817179f6` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 53: `0x18171cce9` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18171ccc0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x18171ccc0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x18171ccc5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 54: `0x1817250ba` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181724e10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181725020` |
| `0x10` | ClientAction | 8 | reg r15 | `0x181725027` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x118` | 4 | reg r15d | `0x181725032` |
| `0x120` | 8 | reg rax | `0x18172503f` |
| `0x11c` | 4 | reg r15d | `0x181725049` |
| `0x128` | 8 | reg rbx | `0x181725050` |
| `0x130` | 4 | reg r15d | `0x181725057` |
| `0x138` | 8 | reg r15 | `0x18172505e` |
| `0x140` | 8 | reg r15 | `0x181725065` |
| `0x117` | 1 | imm 0x0 | `0x181725071` |
| `0x140` | 8 | reg rax | `0x18172508e` |
| `0x138` | 8 | reg rax | `0x1817250b0` |

### Site 55: `0x181725127` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181724e10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181725103` |
| `0x10` | ClientAction | 8 | reg r15 | `0x181725109` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 56: `0x181736a9e` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181735f60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r13 | `0x181736a50` |
| `0x10` | ClientAction | 8 | reg rbx | `0x181736a7e` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 57: `0x181760db6` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181760a10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r14 | `0x181760d5b` |
| `0x8` | ClientHandle | 4 | reg esi | `0x181760d61` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | reg r12d | `0x181760d64` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181762fc3` from fn `0x181762ee0`
- call @ `0x181763098` from fn `0x181763020`

### Site 58: `0x181761155` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181761120`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rcx | `0x181761125` |
| `0x10` | ClientAction | 8 | reg rbx | `0x181761120` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817610c8` |
| `0x28` | 8 | reg rax | `0x1817610ee` |
| `0x20` | 8 | reg rax | `0x181761104` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18176773f` from fn `0x181767677`
- call @ `0x181767762` from fn `0x181767677`
- call @ `0x1817678a6` from fn `0x18176788b`
- call @ `0x181767a1f` from fn `0x1817679d2`
- call @ `0x181767a3d` from fn `0x1817679d2`
- call @ `0x181767abe` from fn `0x181767a80`
- call @ `0x181767adc` from fn `0x181767a80`

### Site 59: `0x181761162` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181761120`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rcx | `0x181761125` |
| `0x10` | ClientAction | 8 | reg rbx | `0x181761120` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817610c8` |
| `0x28` | 8 | reg rax | `0x1817610ee` |
| `0x20` | 8 | reg rax | `0x181761104` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18176773f` from fn `0x181767677`
- call @ `0x181767762` from fn `0x181767677`
- call @ `0x1817678a6` from fn `0x18176788b`
- call @ `0x181767a1f` from fn `0x1817679d2`
- call @ `0x181767a3d` from fn `0x1817679d2`
- call @ `0x181767abe` from fn `0x181767a80`
- call @ `0x181767adc` from fn `0x181767a80`

### Site 60: `0x18177cfeb` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18177cfa0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18177cfc3` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x18177cfc9` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 61: `0x1817818c8` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181781838`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbp | `0x181781852` |
| `0x8` | ClientHandle | 8 | reg rbp | `0x181781855` |
| `0x10` | ClientAction | 8 | reg rbp | `0x18178185d` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x181781861` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rbp | `0x181781859` |

### Site 62: `0x181784c4e` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18178466b`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r14 | `0x181784bf7` |
| `0x8` | ClientHandle | 8 | imm 0x0 | `0x181784bfa` |
| `0x10` | ClientAction | 8 | reg r14 | `0x181784c02` |
| `0x18` | ActionReasonDetails | 8 | imm 0x0 | `0x181784c06` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | imm 0x0 | `0x181784bef` |

### Site 63: `0x18178b36f` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18178b324`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18178b347` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x18178b34d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 64: `0x18178c06d` (reg=rax, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18178c04b`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rsi | `0x18178c012` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18178c016` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 65: `0x1817b5ff5` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1817b5f80`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rdx | `0x1817b5fd0` |
| `0x8` | ClientHandle | 4 | imm 0x2 | `0x1817b5fd3` |
| `0x10` | ClientAction | 8 | imm 0x1 | `0x1817b5fda` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 66: `0x1817dc195` (reg=rax, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817dc16f`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x14` | ActionReasonCode | 1 | imm 0x0 | `0x1817dc166` |
| `0x14` | ActionReasonCode | 1 | imm 0x1 | `0x1817dc173` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | size_mismatch(want 4, got 1) |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x11` | 8 | reg rcx | `0x1817dc135` |
| `-0x5` | 4 | reg ecx | `0x1817dc13c` |
| `-0x19` | 8 | reg r8 | `0x1817dc13f` |
| `-0x9` | 4 | reg edx | `0x1817dc143` |
| `-0x1` | 4 | reg eax | `0x1817dc146` |
| `0x3` | 4 | reg ebx | `0x1817dc149` |
| `0x7` | 1 | imm 0x1 | `0x1817dc14c` |
| `0xf` | 1 | imm 0x0 | `0x1817dc150` |
| `0xb` | 4 | reg r14d | `0x1817dc156` |
| `0xf` | 1 | imm 0x1 | `0x1817dc15a` |
| `0x13` | 1 | reg r15b | `0x1817dc16f` |
| `0x17` | 4 | reg eax | `0x1817dc17f` |

### Site 67: `0x1817e1c25` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817e1bd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1817e1bd0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1817e1bd5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817e1beb` |
| `0x28` | 8 | reg rax | `0x1817e1bf4` |

### Site 68: `0x1817e1c42` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817e1bd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1817e1bd0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1817e1bd5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817e1beb` |
| `0x28` | 8 | reg rax | `0x1817e1bf4` |

### Site 69: `0x1817f35ed` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1817f35d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1817f3577` |
| `0x10` | ClientAction | 8 | reg rax | `0x1817f357b` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1817f357f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1817f359f` from fn `0x1817f3590`

### Site 70: `0x1817f657b` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817f6570`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rax | `0x1817f64f4` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1817f650d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817f6526` |
| `0x28` | 4 | reg eax | `0x1817f653c` |
| `0x2c` | 4 | reg eax | `0x1817f6551` |

### Site 71: `0x1817f8379` (reg=rax, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817f8360`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbp | `0x1817f82e3` |
| `0x0` | ClientData | 8 | reg rbp | `0x1817f82f7` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 72: `0x1817f8fda` (reg=rax, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817f8dc6`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1817f8f62` |
| `0x10` | ClientAction | 8 | reg rax | `0x1817f8f6c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xe8` | 8 | reg r15 | `0x1817f8f70` |
| `0xf0` | 8 | reg r15 | `0x1817f8f77` |
| `0xf8` | 8 | reg r15 | `0x1817f8f7e` |
| `0x100` | 1 | reg r15b | `0x1817f8f85` |

### Site 73: `0x1817fcc19` (reg=rax, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1817fcbf0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbp | `0x1817fcba8` |
| `0x0` | ClientData | 8 | reg rcx | `0x1817fcbb8` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1817fcbab` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 74: `0x1818105c2` (reg=rax, kind=direct)

- struct base register: **`r12`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18180f640`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbx | `0x181810537` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18181053b` |
| `0x10` | ClientAction | 8 | reg r15 | `0x181810549` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x181810540` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg r14 | `0x18181054e` |
| `0x30` | 8 | reg rax | `0x181810553` |
| `0x38` | 8 | reg rax | `0x18181055c` |
| `0x28` | 8 | reg r13 | `0x181810561` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18180d635` from fn `0x18180d540`

### Site 75: `0x181810d03` (reg=rax, kind=direct)

- struct base register: **`r15`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181810cf8`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 4 | reg eax | `0x181810cbb` |
| `0x14` | ActionReasonCode | 4 | reg r9d | `0x181810c9f` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 76: `0x18181259c` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181811ce0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181812574` |
| `0x10` | ClientAction | 8 | imm 0x0 | `0x18181257a` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 77: `0x181818b4e` (reg=rax, kind=direct)

- struct base register: **`r15`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181818b46`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181818b1b` |
| `0x8` | ClientHandle | 8 | reg rax | `0x181818b24` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 78: `0x181818ecb` (reg=rax, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181818ec3`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x181818e98` |
| `0x8` | ClientHandle | 8 | reg r12 | `0x181818ea1` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 79: `0x181822bcd` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181822b90`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg r13 | `0x181822b42` |
| `0x10` | ClientAction | 1 | reg r14b | `0x181822b46` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x181822b3e` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 1) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x15` | 2 | reg ax | `0x181822b32` |
| `0x17` | 1 | reg al | `0x181822b3b` |
| `0x20` | 8 | reg rdi | `0x181822b4a` |

### Site 80: `0x181831412` (reg=rax, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818313ff`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r13 | `0x1818313a5` |
| `0x8` | ClientHandle | 8 | reg r13 | `0x1818313a1` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 81: `0x181831802` (reg=rax, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818317ef`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r13 | `0x181831795` |
| `0x8` | ClientHandle | 8 | reg r13 | `0x181831791` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 82: `0x181831bf2` (reg=rax, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181831bdf`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r13 | `0x181831b85` |
| `0x8` | ClientHandle | 8 | reg r13 | `0x181831b81` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 83: `0x181838aca` (reg=rax, kind=direct)

- struct base register: **`r15`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818389a1`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181838a77` |
| `0x8` | ClientHandle | 8 | reg rcx | `0x181838a88` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 84: `0x181856209` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818561c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1818561c0` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x1818561c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181856748` from fn `0x1818566d1`
- call @ `0x18189bab5` from fn `0x18189b665`

### Site 85: `0x18186e493` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18186e410`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x18186e410` |
| `0x18` | ActionReasonDetails | 8 | reg rdi | `0x18186e415` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 86: `0x181899e9c` (reg=rax, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181899e69`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x181899e48` |
| `0x8` | ClientHandle | 8 | reg r12 | `0x181899e52` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 87: `0x18189f8d4` (reg=rax, kind=direct)

- struct base register: **`r8`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18189f890`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18189f842` |
| `0x0` | ClientData | 8 | reg rax | `0x18189f854` |
| `0x10` | ClientAction | 8 | reg rdx | `0x18189f850` |
| `0x18` | ActionReasonDetails | 8 | reg rcx | `0x18189f85b` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x18189f863` |
| `0x28` | 8 | reg rax | `0x18189f874` |
| `0x30` | 8 | reg rax | `0x18189f87c` |

### Site 88: `0x1818b381e` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818b37d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1818b37d0` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x1818b37d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xa0` | 8 | reg rax | `0x1818b37ec` |

### Site 89: `0x1818b38ee` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818b38a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x1818b38a0` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x1818b38a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xa0` | 8 | reg rax | `0x1818b38bc` |

### Site 90: `0x1818c3ee5` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818c3e60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1818c3e60` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1818c3e65` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812ea37a` from fn `0x1812ea369`

### Site 91: `0x1818c4115` (reg=rax, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1818c40c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rdx | `0x1818c4091` |
| `0x10` | ClientAction | 4 | reg ecx | `0x1818c4095` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x1818c4087` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 92: `0x181927041` (reg=rax, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181927020`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rax | `0x181926fbb` |
| `0x18` | ActionReasonDetails | 8 | reg rdx | `0x181926fb7` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

### Site 93: `0x1819565e6` (reg=rax, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181956590`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x181956590` |
| `0x10` | ClientAction | 8 | reg rbp | `0x181956595` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x18195659a` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181956b18` from fn `0x181956a00`

### Site 94: `0x180be9054` (reg=r8, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180be9037`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg r12 | `0x180be8fe1` |
| `0x10` | ClientAction | 8 | reg r12 | `0x180be8fe5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 95: `0x180be958f` (reg=r8, kind=direct)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180be9037`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r15 | `0x180be9527` |
| `0x8` | ClientHandle | 8 | reg r15 | `0x180be953c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 96: `0x1816811c3` (reg=r8, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816811a0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816811a0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1816811a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 97: `0x180a1248b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a12200`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a123ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a12410` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a12414` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a12409` |
| `0x20` | 8 | reg r14 | `0x180a12418` |
| `0x28` | 8 | reg r14 | `0x180a1241c` |
| `0x30` | 8 | reg r14 | `0x180a12420` |

### Site 98: `0x180a16c9d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180a16b50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180a16c12` |
| `0x0` | ClientData | 8 | reg rax | `0x180a16c22` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a16c15` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a16c25` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180a0ef72` from fn `0x180a0ef10`
- call @ `0x180a0f1c7` from fn `0x180a0f1aa`

### Site 99: `0x180a1966b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a193e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a195df` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a195f0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a195f4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a195e9` |
| `0x20` | 8 | reg r14 | `0x180a195f8` |
| `0x28` | 8 | reg r14 | `0x180a195fc` |
| `0x30` | 8 | reg r14 | `0x180a19600` |

### Site 100: `0x180a9438b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a94100`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a942ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a94310` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a94314` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a94309` |
| `0x20` | 8 | reg r14 | `0x180a94318` |
| `0x28` | 8 | reg r14 | `0x180a9431c` |
| `0x30` | 8 | reg r14 | `0x180a94320` |

### Site 101: `0x180a95eed` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180a95da0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180a95e62` |
| `0x0` | ClientData | 8 | reg rax | `0x180a95e72` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a95e65` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a95e75` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180a8fc57` from fn `0x180a8fc3a`
- call @ `0x180a918f2` from fn `0x180a91890`

### Site 102: `0x180a9661b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a96390`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a9658f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a965a0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a965a4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a96599` |
| `0x20` | 8 | reg r14 | `0x180a965a8` |
| `0x28` | 8 | reg r14 | `0x180a965ac` |
| `0x30` | 8 | reg r14 | `0x180a965b0` |

### Site 103: `0x180adf3e9` (reg=rcx, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180adf380`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x180adf380` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x180adf385` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180acabf9` from fn `0x180aca480`
- call @ `0x180ad1bc1` from fn `0x180ad1ba2`

### Site 104: `0x180b04c5d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b04b10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b04bd2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b04be2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b04bd5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b04be5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180af9357` from fn `0x180af933a`
- call @ `0x180af9e02` from fn `0x180af9da0`

### Site 105: `0x180b0658b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b06300`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b064ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b06510` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b06514` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b06509` |
| `0x20` | 8 | reg r14 | `0x180b06518` |
| `0x28` | 8 | reg r14 | `0x180b0651c` |
| `0x30` | 8 | reg r14 | `0x180b06520` |

### Site 106: `0x180b0a48b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b0a200`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b0a3ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b0a410` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b0a414` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b0a409` |
| `0x20` | 8 | reg r14 | `0x180b0a418` |
| `0x28` | 8 | reg r14 | `0x180b0a41c` |
| `0x30` | 8 | reg r14 | `0x180b0a420` |

### Site 107: `0x180b179db` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b17750`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b1794f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b17960` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b17964` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b17959` |
| `0x20` | 8 | reg r14 | `0x180b17968` |
| `0x28` | 8 | reg r14 | `0x180b1796c` |
| `0x30` | 8 | reg r14 | `0x180b17970` |

### Site 108: `0x180b948bb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b94630`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9482f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b94840` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b94844` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b94839` |
| `0x20` | 8 | reg r14 | `0x180b94848` |
| `0x28` | 8 | reg r14 | `0x180b9484c` |
| `0x30` | 8 | reg r14 | `0x180b94850` |

### Site 109: `0x180b950eb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b94e60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9505f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b95070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b95074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b95069` |
| `0x20` | 8 | reg r14 | `0x180b95078` |
| `0x28` | 8 | reg r14 | `0x180b9507c` |
| `0x30` | 8 | reg r14 | `0x180b95080` |

### Site 110: `0x180b9a16d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9a020`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9a0e2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9a0f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9a0e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9a0f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b91227` from fn `0x180b911d5`
- call @ `0x180b914e7` from fn `0x180b914ca`

### Site 111: `0x180b9ad2d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9abe0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9aca2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9acb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9aca5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9acb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b92a02` from fn `0x180b929a0`
- call @ `0x180b92c57` from fn `0x180b92c3a`

### Site 112: `0x180b9afbd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9ae70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9af32` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9af42` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9af35` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9af45` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b934a7` from fn `0x180b93455`
- call @ `0x180b93767` from fn `0x180b9374a`

### Site 113: `0x180b9b7bb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b9b530`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9b72f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b9b740` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b9b744` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b9b739` |
| `0x20` | 8 | reg r14 | `0x180b9b748` |
| `0x28` | 8 | reg r14 | `0x180b9b74c` |
| `0x30` | 8 | reg r14 | `0x180b9b750` |

### Site 114: `0x180b9c0eb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b9be60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9c05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b9c070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b9c074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b9c069` |
| `0x20` | 8 | reg r14 | `0x180b9c078` |
| `0x28` | 8 | reg r14 | `0x180b9c07c` |
| `0x30` | 8 | reg r14 | `0x180b9c080` |

### Site 115: `0x180c130db` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c12e50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c1304f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c13060` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c13064` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c13059` |
| `0x20` | 8 | reg r14 | `0x180c13068` |
| `0x28` | 8 | reg r14 | `0x180c1306c` |
| `0x30` | 8 | reg r14 | `0x180c13070` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b96e6` from fn `0x1812b96b0`

### Site 116: `0x180c1454d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180c14400`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c144c2` |
| `0x0` | ClientData | 8 | reg rax | `0x180c144d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180c144c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180c144d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180c0d972` from fn `0x180c0d910`
- call @ `0x180c0dbc7` from fn `0x180c0dbaa`

### Site 117: `0x180c14cdb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c14a50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c14c4f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c14c60` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c14c64` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c14c59` |
| `0x20` | 8 | reg r14 | `0x180c14c68` |
| `0x28` | 8 | reg r14 | `0x180c14c6c` |
| `0x30` | 8 | reg r14 | `0x180c14c70` |

### Site 118: `0x180c1518b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c14f00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c150ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c15110` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c15114` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c15109` |
| `0x20` | 8 | reg r14 | `0x180c15118` |
| `0x28` | 8 | reg r14 | `0x180c1511c` |
| `0x30` | 8 | reg r14 | `0x180c15120` |

### Site 119: `0x180c8236b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c820e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c822df` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c822f0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c822f4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c822e9` |
| `0x20` | 8 | reg r14 | `0x180c822f8` |
| `0x28` | 8 | reg r14 | `0x180c822fc` |
| `0x30` | 8 | reg r14 | `0x180c82300` |

### Site 120: `0x180f0813d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f07ff0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f080b2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f080c2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f080b5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f080c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f06482` from fn `0x180f06420`
- call @ `0x180f7fb87` from fn `0x180f7fb6a`

### Site 121: `0x180f0d9fb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180f0d770`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180f0d96f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180f0d980` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180f0d984` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180f0d979` |
| `0x20` | 8 | reg r14 | `0x180f0d988` |
| `0x28` | 8 | reg r14 | `0x180f0d98c` |
| `0x30` | 8 | reg r14 | `0x180f0d990` |

### Site 122: `0x180f956dd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95590`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f95652` |
| `0x0` | ClientData | 8 | reg rax | `0x180f95662` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95655` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95665` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f81293` from fn `0x180f8125e`

### Site 123: `0x180f95c7d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95b30`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f95bf2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f95c02` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95bf5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95c05` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f816c3` from fn `0x180f8168e`

### Site 124: `0x180f9608d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95f40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f96002` |
| `0x0` | ClientData | 8 | reg rax | `0x180f96012` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96005` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96015` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f82623` from fn `0x180f825ee`

### Site 125: `0x180f9644d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96300`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f963c2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f963d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f963c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f963d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f82eb3` from fn `0x180f82e7e`

### Site 126: `0x180f9687d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96730`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f967f2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f96802` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f967f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96805` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f84b13` from fn `0x180f84ade`

### Site 127: `0x180f970bd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96f70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f97032` |
| `0x0` | ClientData | 8 | reg rax | `0x180f97042` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f97035` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f97045` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f85db7` from fn `0x180f85d65`
- call @ `0x180f860a7` from fn `0x180f8608a`

### Site 128: `0x180f97a0b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180f97780`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180f9797f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180f97990` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180f97994` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180f97989` |
| `0x20` | 8 | reg r14 | `0x180f97998` |
| `0x28` | 8 | reg r14 | `0x180f9799c` |
| `0x30` | 8 | reg r14 | `0x180f979a0` |

### Site 129: `0x18104bf6d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104be20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104bee2` |
| `0x0` | ClientData | 8 | reg rax | `0x18104bef2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104bee5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104bef5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181041952` from fn `0x1810418f0`
- call @ `0x181041ba7` from fn `0x181041b8a`

### Site 130: `0x18104c2cd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104c180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104c242` |
| `0x0` | ClientData | 8 | reg rax | `0x18104c252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181042287` from fn `0x181042235`
- call @ `0x181042547` from fn `0x18104252a`

### Site 131: `0x18104c87d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104c730`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104c7f2` |
| `0x0` | ClientData | 8 | reg rax | `0x18104c802` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c7f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c805` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181042d17` from fn `0x181042cfa`
- call @ `0x1810436e2` from fn `0x181043680`

### Site 132: `0x18104cdfd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104ccb0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104cd72` |
| `0x0` | ClientData | 8 | reg rax | `0x18104cd82` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104cd75` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104cd85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181043433` from fn `0x1810433fe`

### Site 133: `0x18104d08d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104cf40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104d002` |
| `0x0` | ClientData | 8 | reg rax | `0x18104d012` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104d005` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104d015` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181043b33` from fn `0x181043afe`

### Site 134: `0x18104d84b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104d5c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104d7bf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104d7d0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104d7d4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104d7c9` |
| `0x20` | 8 | reg r14 | `0x18104d7d8` |
| `0x28` | 8 | reg r14 | `0x18104d7dc` |
| `0x30` | 8 | reg r14 | `0x18104d7e0` |

### Site 135: `0x18104dcfb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104da70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104dc6f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104dc80` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104dc84` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104dc79` |
| `0x20` | 8 | reg r14 | `0x18104dc88` |
| `0x28` | 8 | reg r14 | `0x18104dc8c` |
| `0x30` | 8 | reg r14 | `0x18104dc90` |

### Site 136: `0x18104e1ab` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104df20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104e11f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104e130` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104e134` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104e129` |
| `0x20` | 8 | reg r14 | `0x18104e138` |
| `0x28` | 8 | reg r14 | `0x18104e13c` |
| `0x30` | 8 | reg r14 | `0x18104e140` |

### Site 137: `0x1810df1dd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810df090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810df152` |
| `0x0` | ClientData | 8 | reg rax | `0x1810df162` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810df155` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810df165` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810d7373` from fn `0x1810d733e`

### Site 138: `0x1810dfd8d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810dfc40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810dfd02` |
| `0x0` | ClientData | 8 | reg rax | `0x1810dfd12` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810dfd05` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810dfd15` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810d8bc7` from fn `0x1810d8b75`
- call @ `0x1810d8f57` from fn `0x1810d8f3a`

### Site 139: `0x1810e0beb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1810e0960`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1810e0b5f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1810e0b70` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1810e0b74` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1810e0b69` |
| `0x20` | 8 | reg r14 | `0x1810e0b78` |
| `0x28` | 8 | reg r14 | `0x1810e0b7c` |
| `0x30` | 8 | reg r14 | `0x1810e0b80` |

### Site 140: `0x1810e388d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e3740`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e3802` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e3812` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e3805` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e3815` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810df8b3` from fn `0x1810df87e`

### Site 141: `0x1810e665d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e6510`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e65d2` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e65e2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e65d5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e65e5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810e0093` from fn `0x1810e005e`

### Site 142: `0x1810e6d2d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e6be0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e6ca2` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e6cb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e6ca5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e6cb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810e0423` from fn `0x1810e03ee`

### Site 143: `0x18115103d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181150ef0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181150fb2` |
| `0x0` | ClientData | 8 | reg rax | `0x181150fc2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181150fb5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181150fc5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18114da25` from fn `0x18114d9c0`
- call @ `0x181158967` from fn `0x1811586ea`

### Site 144: `0x1811512cd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181151180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181151242` |
| `0x0` | ClientData | 8 | reg rax | `0x181151252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181151245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181151255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18114dec2` from fn `0x18114de60`
- call @ `0x18114e0ee` from fn `0x18114df90`

### Site 145: `0x18115298b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181152700`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811528ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181152910` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181152914` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181152909` |
| `0x20` | 8 | reg r14 | `0x181152918` |
| `0x28` | 8 | reg r14 | `0x18115291c` |
| `0x30` | 8 | reg r14 | `0x181152920` |

### Site 146: `0x181152e3b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181152bb0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181152daf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181152dc0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181152dc4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181152db9` |
| `0x20` | 8 | reg r14 | `0x181152dc8` |
| `0x28` | 8 | reg r14 | `0x181152dcc` |
| `0x30` | 8 | reg r14 | `0x181152dd0` |

### Site 147: `0x18115b4cb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18115b240`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18115b43f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18115b450` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18115b454` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18115b449` |
| `0x20` | 8 | reg r14 | `0x18115b458` |
| `0x28` | 8 | reg r14 | `0x18115b45c` |
| `0x30` | 8 | reg r14 | `0x18115b460` |

### Site 148: `0x1811b5b4d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b5a00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b5ac2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b5ad2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5ac5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5ad5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811ae773` from fn `0x1811ae73e`

### Site 149: `0x1811b602d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b5ee0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b5fa2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b5fb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5fa5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5fb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811af733` from fn `0x1811af6fe`

### Site 150: `0x1811b62bd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6170`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6232` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6242` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6235` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6245` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811afac3` from fn `0x1811afa8e`

### Site 151: `0x1811b654d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6400`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b64c2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b64d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b64c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b64d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0223` from fn `0x1811b01ee`

### Site 152: `0x1811b6b2d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b69e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6aa2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6ab2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6aa5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6ab5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0643` from fn `0x1811b060e`

### Site 153: `0x1811b6f3d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6df0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6eb2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6ec2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6eb5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6ec5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0a63` from fn `0x1811b0a2e`

### Site 154: `0x1811b77fb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1811b7570`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811b776f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1811b7780` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1811b7784` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1811b7779` |
| `0x20` | 8 | reg r14 | `0x1811b7788` |
| `0x28` | 8 | reg r14 | `0x1811b778c` |
| `0x30` | 8 | reg r14 | `0x1811b7790` |

### Site 155: `0x1811b7cab` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1811b7a20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811b7c1f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1811b7c30` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1811b7c34` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1811b7c29` |
| `0x20` | 8 | reg r14 | `0x1811b7c38` |
| `0x28` | 8 | reg r14 | `0x1811b7c3c` |
| `0x30` | 8 | reg r14 | `0x1811b7c40` |

### Site 156: `0x18124029b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181240010`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18124020f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181240220` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181240224` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181240219` |
| `0x20` | 8 | reg r14 | `0x181240228` |
| `0x28` | 8 | reg r14 | `0x18124022c` |
| `0x30` | 8 | reg r14 | `0x181240230` |

### Site 157: `0x1812420ad` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181241f60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181242022` |
| `0x0` | ClientData | 8 | reg rax | `0x181242032` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181242025` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181242035` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18123d8a7` from fn `0x18123d855`
- call @ `0x18123dd37` from fn `0x18123dd1a`

### Site 158: `0x181244a7d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181244930`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812449f2` |
| `0x0` | ClientData | 8 | reg rax | `0x181244a02` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812449f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181244a05` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181242d06` from fn `0x181242cd1`

### Site 159: `0x18124507b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181244df0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181244fef` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181245000` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181245004` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181244ff9` |
| `0x20` | 8 | reg r14 | `0x181245008` |
| `0x28` | 8 | reg r14 | `0x18124500c` |
| `0x30` | 8 | reg r14 | `0x181245010` |

### Site 160: `0x1812b9943` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812b96b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812b98af` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812b98c0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812b98c4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812b98b9` |
| `0x20` | 8 | reg r14 | `0x1812b98c8` |
| `0x28` | 8 | reg r14 | `0x1812b98cc` |
| `0x30` | 8 | reg r14 | `0x1812b98d0` |
| `0x38` | 8 | reg r14 | `0x1812b98d4` |
| `0x40` | 8 | reg r14 | `0x1812b98d8` |

### Site 161: `0x1812bd42d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812bd2e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812bd3a2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812bd3b2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bd3a5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bd3b5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b6a77` from fn `0x1812b6a5a`
- call @ `0x1812b6e77` from fn `0x1812b6e25`

### Site 162: `0x1812bdf2d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812bdde0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812bdea2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812bdeb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bdea5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bdeb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7347` from fn `0x1812b72f5`
- call @ `0x1812b786e` from fn `0x1812b7710`

### Site 163: `0x1812be1bd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812be070`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812be132` |
| `0x0` | ClientData | 8 | reg rax | `0x1812be142` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be135` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be145` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7d12` from fn `0x1812b7cb0`
- call @ `0x1812c74f2` from fn `0x1812c7272`

### Site 164: `0x1812be51d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812be3d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812be492` |
| `0x0` | ClientData | 8 | reg rax | `0x1812be4a2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be495` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be4a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7f12` from fn `0x1812b7eb0`
- call @ `0x1812d8280` from fn `0x1812d8021`

### Site 165: `0x1812c0c7b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c09f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c0bef` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c0c00` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c0c04` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c0bf9` |
| `0x20` | 8 | reg r14 | `0x1812c0c08` |
| `0x28` | 8 | reg r14 | `0x1812c0c0c` |
| `0x30` | 8 | reg r14 | `0x1812c0c10` |

### Site 166: `0x1812c112b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c0ea0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c109f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c10b0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c10b4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c10a9` |
| `0x20` | 8 | reg r14 | `0x1812c10b8` |
| `0x28` | 8 | reg r14 | `0x1812c10bc` |
| `0x30` | 8 | reg r14 | `0x1812c10c0` |

### Site 167: `0x1812c15db` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1350`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c154f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1560` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1564` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1559` |
| `0x20` | 8 | reg r14 | `0x1812c1568` |
| `0x28` | 8 | reg r14 | `0x1812c156c` |
| `0x30` | 8 | reg r14 | `0x1812c1570` |

### Site 168: `0x1812c1a8b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1800`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c19ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1a10` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1a14` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1a09` |
| `0x20` | 8 | reg r14 | `0x1812c1a18` |
| `0x28` | 8 | reg r14 | `0x1812c1a1c` |
| `0x30` | 8 | reg r14 | `0x1812c1a20` |

### Site 169: `0x1812c1f4b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1cc0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c1ebf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1ed0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1ed4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1ec9` |
| `0x20` | 8 | reg r14 | `0x1812c1ed8` |
| `0x28` | 8 | reg r14 | `0x1812c1edc` |
| `0x30` | 8 | reg r14 | `0x1812c1ee0` |

### Site 170: `0x1812c32dd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3190`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3252` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3262` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3255` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3265` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bec13` from fn `0x1812bebde`

### Site 171: `0x1812c356d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3420`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c34e2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c34f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c34e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c34f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812befa3` from fn `0x1812bef6e`

### Site 172: `0x1812c37fd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c36b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3772` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3782` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3775` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3785` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bf333` from fn `0x1812bf2fe`

### Site 173: `0x1812c3a8d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3940`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3a02` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3a12` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3a05` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3a15` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bf6c3` from fn `0x1812bf68e`

### Site 174: `0x1812c3d1d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3bd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3c92` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3ca2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3c95` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3ca5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bfa53` from fn `0x1812bfa1e`

### Site 175: `0x1812c3fad` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3e60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3f22` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3f32` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3f25` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3f35` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bfde3` from fn `0x1812bfdae`

### Site 176: `0x1812c423d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c40f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c41b2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c41c2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c41b5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c41c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812c0173` from fn `0x1812c013e`

### Site 177: `0x18141e96d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18141e820`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18141e8e2` |
| `0x0` | ClientData | 8 | reg rax | `0x18141e8f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141e8e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141e8f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181419802` from fn `0x1814197a0`
- call @ `0x181419d2e` from fn `0x181419bd0`

### Site 178: `0x18141ebfd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18141eab0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18141eb72` |
| `0x0` | ClientData | 8 | reg rax | `0x18141eb82` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141eb75` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141eb85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18141a067` from fn `0x18141a04a`
- call @ `0x18141a632` from fn `0x18141a5d0`

### Site 179: `0x18141f0eb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18141ee60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18141f05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18141f070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18141f074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18141f069` |
| `0x20` | 8 | reg r14 | `0x18141f078` |
| `0x28` | 8 | reg r14 | `0x18141f07c` |
| `0x30` | 8 | reg r14 | `0x18141f080` |

### Site 180: `0x18141f5ab` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18141f320`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18141f51f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18141f530` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18141f534` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18141f529` |
| `0x20` | 8 | reg r14 | `0x18141f538` |
| `0x28` | 8 | reg r14 | `0x18141f53c` |
| `0x30` | 8 | reg r14 | `0x18141f540` |

### Site 181: `0x1814f299b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1814f2710`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814f290f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1814f2920` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1814f2924` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814f2919` |
| `0x20` | 8 | reg r14 | `0x1814f2928` |
| `0x28` | 8 | reg r14 | `0x1814f292c` |
| `0x30` | 8 | reg r14 | `0x1814f2930` |

### Site 182: `0x1814fa88d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1814fa740`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1814fa802` |
| `0x0` | ClientData | 8 | reg rax | `0x1814fa812` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1814fa805` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1814fa815` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1814f0312` from fn `0x1814f02b0`
- call @ `0x1814f053e` from fn `0x1814f03e0`

### Site 183: `0x1814fcbbb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1814fc930`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814fcb2f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1814fcb40` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1814fcb44` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814fcb39` |
| `0x20` | 8 | reg r14 | `0x1814fcb48` |
| `0x28` | 8 | reg r14 | `0x1814fcb4c` |
| `0x30` | 8 | reg r14 | `0x1814fcb50` |

### Site 184: `0x1815bec4d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815beb00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bebc2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bebd2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bebc5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bebd5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a87f2` from fn `0x1815a8790`
- call @ `0x1815a8f57` from fn `0x1815a8f3a`

### Site 185: `0x1815beedd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bed90`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bee52` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bee62` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bee55` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bee65` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a9363` from fn `0x1815a932e`

### Site 186: `0x1815bf16d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf020`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf0e2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf0f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf0e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf0f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a9983` from fn `0x1815a994e`

### Site 187: `0x1815bf57d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf430`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf4f2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf502` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf4f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf505` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aa073` from fn `0x1815aa03e`

### Site 188: `0x1815bf9cd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf880`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf942` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf952` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf945` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf955` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aa7d3` from fn `0x1815aa79e`

### Site 189: `0x1815bfc5d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bfb10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bfbd2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bfbe2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfbd5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfbe5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aaca3` from fn `0x1815aac6e`

### Site 190: `0x1815bfeed` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bfda0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bfe62` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bfe72` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfe65` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfe75` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815ab493` from fn `0x1815ab45e`

### Site 191: `0x1815c017d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815c0030`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815c00f2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815c0102` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c00f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0105` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815abc63` from fn `0x1815abc2e`

### Site 192: `0x1815c040d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815c02c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815c0382` |
| `0x0` | ClientData | 8 | reg rax | `0x1815c0392` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0385` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0395` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815abfd2` from fn `0x1815abf70`
- call @ `0x1815ac227` from fn `0x1815ac20a`

### Site 193: `0x1815c07db` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815c0550`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1815c074f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1815c0760` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1815c0764` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1815c0759` |
| `0x20` | 8 | reg r14 | `0x1815c0768` |
| `0x28` | 8 | reg r14 | `0x1815c076c` |
| `0x30` | 8 | reg r14 | `0x1815c0770` |

### Site 194: `0x1815c0c8b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815c0a00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1815c0bff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1815c0c10` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1815c0c14` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1815c0c09` |
| `0x20` | 8 | reg r14 | `0x1815c0c18` |
| `0x28` | 8 | reg r14 | `0x1815c0c1c` |
| `0x30` | 8 | reg r14 | `0x1815c0c20` |

### Site 195: `0x181649a0b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181649780`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164997f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181649990` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181649994` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181649989` |
| `0x20` | 8 | reg r14 | `0x181649998` |
| `0x28` | 8 | reg r14 | `0x18164999c` |
| `0x30` | 8 | reg r14 | `0x1816499a0` |

### Site 196: `0x18164c2cd` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164c242` |
| `0x0` | ClientData | 8 | reg rax | `0x18164c252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181645047` from fn `0x181644ff5`
- call @ `0x1816454b7` from fn `0x18164549a`

### Site 197: `0x18164c81d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c6d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164c792` |
| `0x0` | ClientData | 8 | reg rax | `0x18164c7a2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c795` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c7a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181645aa2` from fn `0x181645a40`
- call @ `0x181645d87` from fn `0x181645d6a`

### Site 198: `0x18164caad` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c960`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164ca22` |
| `0x0` | ClientData | 8 | reg rax | `0x18164ca32` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164ca25` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164ca35` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181646cb7` from fn `0x181646c9a`
- call @ `0x181646fe2` from fn `0x181646f80`

### Site 199: `0x18164ce6d` (reg=rcx, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164cd20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164cde2` |
| `0x0` | ClientData | 8 | reg rax | `0x18164cdf2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164cde5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164cdf5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181647967` from fn `0x18164794a`
- call @ `0x18164cc52` from fn `0x18164cbf0`

### Site 200: `0x18164d78b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164d500`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164d6ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164d710` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164d714` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164d709` |
| `0x20` | 8 | reg r14 | `0x18164d718` |
| `0x28` | 8 | reg r14 | `0x18164d71c` |
| `0x30` | 8 | reg r14 | `0x18164d720` |

### Site 201: `0x18164dc3b` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164d9b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164dbaf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164dbc0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164dbc4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164dbb9` |
| `0x20` | 8 | reg r14 | `0x18164dbc8` |
| `0x28` | 8 | reg r14 | `0x18164dbcc` |
| `0x30` | 8 | reg r14 | `0x18164dbd0` |

### Site 202: `0x18164e0eb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164de60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164e05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164e070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164e074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164e069` |
| `0x20` | 8 | reg r14 | `0x18164e078` |
| `0x28` | 8 | reg r14 | `0x18164e07c` |
| `0x30` | 8 | reg r14 | `0x18164e080` |

### Site 203: `0x18164e5eb` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164e360`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164e55f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164e570` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164e574` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164e569` |
| `0x20` | 8 | reg r14 | `0x18164e578` |
| `0x28` | 8 | reg r14 | `0x18164e57c` |
| `0x30` | 8 | reg r14 | `0x18164e580` |

### Site 204: `0x1816c247e` (reg=rcx, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1816c2430`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1816c240f` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x1816c2408` |
| `0x10` | ClientAction | 8 | reg rbx | `0x1816c2419` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1816c2412` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18169901e` from fn `0x181698e11`
- call @ `0x1816c3d4a` from fn `0x1816c3ae0`

### Site 205: `0x1816c2e1f` (reg=rcx, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816c2de0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816c2de0` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x1816c2de5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181699783` from fn `0x1816996c6`
- call @ `0x181699975` from fn `0x18169992c`

### Site 206: `0x1816e8c78` (reg=rcx, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816e8c50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816e8c10` |
| `0x10` | ClientAction | 8 | reg rdx | `0x1816e8c50` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 207: `0x1816e9617` (reg=rcx, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816e95f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816e95f0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1816e95f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x28` | 8 | reg rax | `0x1816e95be` |
| `0x20` | 8 | reg rax | `0x1816e95d4` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1816fae96` from fn `0x1816fae50`

### Site 208: `0x18179793e` (reg=rcx, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181797815`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r8 | `0x181797932` |
| `0x8` | ClientHandle | 8 | reg r8 | `0x18179792e` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 209: `0x1817da15b` (reg=rcx, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817da142`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rsi | `0x1817da142` |
| `0x18` | ActionReasonDetails | 8 | reg rbx | `0x1817da0f3` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rdi | `0x1817da0f7` |

### Site 210: `0x180a1248a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a12200`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a123ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a12410` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a12414` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a12409` |
| `0x20` | 8 | reg r14 | `0x180a12418` |
| `0x28` | 8 | reg r14 | `0x180a1241c` |
| `0x30` | 8 | reg r14 | `0x180a12420` |

### Site 211: `0x180a16c9c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180a16b50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180a16c12` |
| `0x0` | ClientData | 8 | reg rax | `0x180a16c22` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a16c15` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a16c25` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180a0ef72` from fn `0x180a0ef10`
- call @ `0x180a0f1c7` from fn `0x180a0f1aa`

### Site 212: `0x180a1966a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a193e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a195df` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a195f0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a195f4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a195e9` |
| `0x20` | 8 | reg r14 | `0x180a195f8` |
| `0x28` | 8 | reg r14 | `0x180a195fc` |
| `0x30` | 8 | reg r14 | `0x180a19600` |

### Site 213: `0x180a9438a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a94100`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a942ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a94310` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a94314` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a94309` |
| `0x20` | 8 | reg r14 | `0x180a94318` |
| `0x28` | 8 | reg r14 | `0x180a9431c` |
| `0x30` | 8 | reg r14 | `0x180a94320` |

### Site 214: `0x180a95eec` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180a95da0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180a95e62` |
| `0x0` | ClientData | 8 | reg rax | `0x180a95e72` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a95e65` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180a95e75` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180a8fc57` from fn `0x180a8fc3a`
- call @ `0x180a918f2` from fn `0x180a91890`

### Site 215: `0x180a9661a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180a96390`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180a9658f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180a965a0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180a965a4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180a96599` |
| `0x20` | 8 | reg r14 | `0x180a965a8` |
| `0x28` | 8 | reg r14 | `0x180a965ac` |
| `0x30` | 8 | reg r14 | `0x180a965b0` |

### Site 216: `0x180adf3e8` (reg=r9, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180adf380`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbx | `0x180adf380` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x180adf385` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180acabf9` from fn `0x180aca480`
- call @ `0x180ad1bc1` from fn `0x180ad1ba2`

### Site 217: `0x180b04c5c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b04b10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b04bd2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b04be2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b04bd5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b04be5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180af9357` from fn `0x180af933a`
- call @ `0x180af9e02` from fn `0x180af9da0`

### Site 218: `0x180b0658a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b06300`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b064ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b06510` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b06514` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b06509` |
| `0x20` | 8 | reg r14 | `0x180b06518` |
| `0x28` | 8 | reg r14 | `0x180b0651c` |
| `0x30` | 8 | reg r14 | `0x180b06520` |

### Site 219: `0x180b0a48a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b0a200`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b0a3ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b0a410` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b0a414` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b0a409` |
| `0x20` | 8 | reg r14 | `0x180b0a418` |
| `0x28` | 8 | reg r14 | `0x180b0a41c` |
| `0x30` | 8 | reg r14 | `0x180b0a420` |

### Site 220: `0x180b179da` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b17750`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b1794f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b17960` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b17964` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b17959` |
| `0x20` | 8 | reg r14 | `0x180b17968` |
| `0x28` | 8 | reg r14 | `0x180b1796c` |
| `0x30` | 8 | reg r14 | `0x180b17970` |

### Site 221: `0x180b948ba` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b94630`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9482f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b94840` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b94844` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b94839` |
| `0x20` | 8 | reg r14 | `0x180b94848` |
| `0x28` | 8 | reg r14 | `0x180b9484c` |
| `0x30` | 8 | reg r14 | `0x180b94850` |

### Site 222: `0x180b950ea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b94e60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9505f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b95070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b95074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b95069` |
| `0x20` | 8 | reg r14 | `0x180b95078` |
| `0x28` | 8 | reg r14 | `0x180b9507c` |
| `0x30` | 8 | reg r14 | `0x180b95080` |

### Site 223: `0x180b9a16c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9a020`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9a0e2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9a0f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9a0e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9a0f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b91227` from fn `0x180b911d5`
- call @ `0x180b914e7` from fn `0x180b914ca`

### Site 224: `0x180b9ad2c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9abe0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9aca2` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9acb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9aca5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9acb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b92a02` from fn `0x180b929a0`
- call @ `0x180b92c57` from fn `0x180b92c3a`

### Site 225: `0x180b9afbc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180b9ae70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180b9af32` |
| `0x0` | ClientData | 8 | reg rax | `0x180b9af42` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9af35` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180b9af45` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180b934a7` from fn `0x180b93455`
- call @ `0x180b93767` from fn `0x180b9374a`

### Site 226: `0x180b9b7ba` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b9b530`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9b72f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b9b740` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b9b744` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b9b739` |
| `0x20` | 8 | reg r14 | `0x180b9b748` |
| `0x28` | 8 | reg r14 | `0x180b9b74c` |
| `0x30` | 8 | reg r14 | `0x180b9b750` |

### Site 227: `0x180b9c0ea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180b9be60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180b9c05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180b9c070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180b9c074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180b9c069` |
| `0x20` | 8 | reg r14 | `0x180b9c078` |
| `0x28` | 8 | reg r14 | `0x180b9c07c` |
| `0x30` | 8 | reg r14 | `0x180b9c080` |

### Site 228: `0x180c130da` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c12e50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c1304f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c13060` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c13064` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c13059` |
| `0x20` | 8 | reg r14 | `0x180c13068` |
| `0x28` | 8 | reg r14 | `0x180c1306c` |
| `0x30` | 8 | reg r14 | `0x180c13070` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b96e6` from fn `0x1812b96b0`

### Site 229: `0x180c1454c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180c14400`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180c144c2` |
| `0x0` | ClientData | 8 | reg rax | `0x180c144d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180c144c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180c144d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180c0d972` from fn `0x180c0d910`
- call @ `0x180c0dbc7` from fn `0x180c0dbaa`

### Site 230: `0x180c14cda` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c14a50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c14c4f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c14c60` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c14c64` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c14c59` |
| `0x20` | 8 | reg r14 | `0x180c14c68` |
| `0x28` | 8 | reg r14 | `0x180c14c6c` |
| `0x30` | 8 | reg r14 | `0x180c14c70` |

### Site 231: `0x180c1518a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c14f00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c150ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c15110` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c15114` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c15109` |
| `0x20` | 8 | reg r14 | `0x180c15118` |
| `0x28` | 8 | reg r14 | `0x180c1511c` |
| `0x30` | 8 | reg r14 | `0x180c15120` |

### Site 232: `0x180c8236a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180c820e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180c822df` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180c822f0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180c822f4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180c822e9` |
| `0x20` | 8 | reg r14 | `0x180c822f8` |
| `0x28` | 8 | reg r14 | `0x180c822fc` |
| `0x30` | 8 | reg r14 | `0x180c82300` |

### Site 233: `0x180f0813c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f07ff0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f080b2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f080c2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f080b5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f080c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f06482` from fn `0x180f06420`
- call @ `0x180f7fb87` from fn `0x180f7fb6a`

### Site 234: `0x180f0d9fa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180f0d770`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180f0d96f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180f0d980` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180f0d984` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180f0d979` |
| `0x20` | 8 | reg r14 | `0x180f0d988` |
| `0x28` | 8 | reg r14 | `0x180f0d98c` |
| `0x30` | 8 | reg r14 | `0x180f0d990` |

### Site 235: `0x180f956dc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95590`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f95652` |
| `0x0` | ClientData | 8 | reg rax | `0x180f95662` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95655` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95665` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f81293` from fn `0x180f8125e`

### Site 236: `0x180f95c7c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95b30`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f95bf2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f95c02` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95bf5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f95c05` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f816c3` from fn `0x180f8168e`

### Site 237: `0x180f9608c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f95f40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f96002` |
| `0x0` | ClientData | 8 | reg rax | `0x180f96012` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96005` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96015` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f82623` from fn `0x180f825ee`

### Site 238: `0x180f9644c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96300`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f963c2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f963d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f963c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f963d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f82eb3` from fn `0x180f82e7e`

### Site 239: `0x180f9687c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96730`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f967f2` |
| `0x0` | ClientData | 8 | reg rax | `0x180f96802` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f967f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f96805` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f84b13` from fn `0x180f84ade`

### Site 240: `0x180f970bc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180f96f70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x180f97032` |
| `0x0` | ClientData | 8 | reg rax | `0x180f97042` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f97035` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x180f97045` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180f85db7` from fn `0x180f85d65`
- call @ `0x180f860a7` from fn `0x180f8608a`

### Site 241: `0x180f97a0a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x180f97780`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x180f9797f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x180f97990` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x180f97994` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x180f97989` |
| `0x20` | 8 | reg r14 | `0x180f97998` |
| `0x28` | 8 | reg r14 | `0x180f9799c` |
| `0x30` | 8 | reg r14 | `0x180f979a0` |

### Site 242: `0x18104bf6c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104be20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104bee2` |
| `0x0` | ClientData | 8 | reg rax | `0x18104bef2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104bee5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104bef5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181041952` from fn `0x1810418f0`
- call @ `0x181041ba7` from fn `0x181041b8a`

### Site 243: `0x18104c2cc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104c180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104c242` |
| `0x0` | ClientData | 8 | reg rax | `0x18104c252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181042287` from fn `0x181042235`
- call @ `0x181042547` from fn `0x18104252a`

### Site 244: `0x18104c87c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104c730`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104c7f2` |
| `0x0` | ClientData | 8 | reg rax | `0x18104c802` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c7f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104c805` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181042d17` from fn `0x181042cfa`
- call @ `0x1810436e2` from fn `0x181043680`

### Site 245: `0x18104cdfc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104ccb0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104cd72` |
| `0x0` | ClientData | 8 | reg rax | `0x18104cd82` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104cd75` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104cd85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181043433` from fn `0x1810433fe`

### Site 246: `0x18104d08c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18104cf40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18104d002` |
| `0x0` | ClientData | 8 | reg rax | `0x18104d012` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104d005` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18104d015` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181043b33` from fn `0x181043afe`

### Site 247: `0x18104d84a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104d5c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104d7bf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104d7d0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104d7d4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104d7c9` |
| `0x20` | 8 | reg r14 | `0x18104d7d8` |
| `0x28` | 8 | reg r14 | `0x18104d7dc` |
| `0x30` | 8 | reg r14 | `0x18104d7e0` |

### Site 248: `0x18104dcfa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104da70`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104dc6f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104dc80` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104dc84` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104dc79` |
| `0x20` | 8 | reg r14 | `0x18104dc88` |
| `0x28` | 8 | reg r14 | `0x18104dc8c` |
| `0x30` | 8 | reg r14 | `0x18104dc90` |

### Site 249: `0x18104e1aa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18104df20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18104e11f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18104e130` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18104e134` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18104e129` |
| `0x20` | 8 | reg r14 | `0x18104e138` |
| `0x28` | 8 | reg r14 | `0x18104e13c` |
| `0x30` | 8 | reg r14 | `0x18104e140` |

### Site 250: `0x1810df1dc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810df090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810df152` |
| `0x0` | ClientData | 8 | reg rax | `0x1810df162` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810df155` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810df165` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810d7373` from fn `0x1810d733e`

### Site 251: `0x1810dfd8c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810dfc40`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810dfd02` |
| `0x0` | ClientData | 8 | reg rax | `0x1810dfd12` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810dfd05` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810dfd15` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810d8bc7` from fn `0x1810d8b75`
- call @ `0x1810d8f57` from fn `0x1810d8f3a`

### Site 252: `0x1810e0bea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1810e0960`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1810e0b5f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1810e0b70` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1810e0b74` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1810e0b69` |
| `0x20` | 8 | reg r14 | `0x1810e0b78` |
| `0x28` | 8 | reg r14 | `0x1810e0b7c` |
| `0x30` | 8 | reg r14 | `0x1810e0b80` |

### Site 253: `0x1810e388c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e3740`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e3802` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e3812` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e3805` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e3815` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810df8b3` from fn `0x1810df87e`

### Site 254: `0x1810e665c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e6510`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e65d2` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e65e2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e65d5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e65e5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810e0093` from fn `0x1810e005e`

### Site 255: `0x1810e6d2c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1810e6be0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1810e6ca2` |
| `0x0` | ClientData | 8 | reg rax | `0x1810e6cb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e6ca5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1810e6cb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1810e0423` from fn `0x1810e03ee`

### Site 256: `0x18115103c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181150ef0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181150fb2` |
| `0x0` | ClientData | 8 | reg rax | `0x181150fc2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181150fb5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181150fc5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18114da25` from fn `0x18114d9c0`
- call @ `0x181158967` from fn `0x1811586ea`

### Site 257: `0x1811512cc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181151180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181151242` |
| `0x0` | ClientData | 8 | reg rax | `0x181151252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181151245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181151255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18114dec2` from fn `0x18114de60`
- call @ `0x18114e0ee` from fn `0x18114df90`

### Site 258: `0x18115298a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181152700`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811528ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181152910` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181152914` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181152909` |
| `0x20` | 8 | reg r14 | `0x181152918` |
| `0x28` | 8 | reg r14 | `0x18115291c` |
| `0x30` | 8 | reg r14 | `0x181152920` |

### Site 259: `0x181152e3a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181152bb0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181152daf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181152dc0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181152dc4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181152db9` |
| `0x20` | 8 | reg r14 | `0x181152dc8` |
| `0x28` | 8 | reg r14 | `0x181152dcc` |
| `0x30` | 8 | reg r14 | `0x181152dd0` |

### Site 260: `0x18115b4ca` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18115b240`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18115b43f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18115b450` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18115b454` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18115b449` |
| `0x20` | 8 | reg r14 | `0x18115b458` |
| `0x28` | 8 | reg r14 | `0x18115b45c` |
| `0x30` | 8 | reg r14 | `0x18115b460` |

### Site 261: `0x1811b5b4c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b5a00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b5ac2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b5ad2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5ac5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5ad5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811ae773` from fn `0x1811ae73e`

### Site 262: `0x1811b602c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b5ee0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b5fa2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b5fb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5fa5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b5fb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811af733` from fn `0x1811af6fe`

### Site 263: `0x1811b62bc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6170`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6232` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6242` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6235` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6245` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811afac3` from fn `0x1811afa8e`

### Site 264: `0x1811b654c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6400`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b64c2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b64d2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b64c5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b64d5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0223` from fn `0x1811b01ee`

### Site 265: `0x1811b6b2c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b69e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6aa2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6ab2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6aa5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6ab5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0643` from fn `0x1811b060e`

### Site 266: `0x1811b6f3c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811b6df0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811b6eb2` |
| `0x0` | ClientData | 8 | reg rax | `0x1811b6ec2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6eb5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1811b6ec5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1811b0a63` from fn `0x1811b0a2e`

### Site 267: `0x1811b77fa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1811b7570`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811b776f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1811b7780` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1811b7784` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1811b7779` |
| `0x20` | 8 | reg r14 | `0x1811b7788` |
| `0x28` | 8 | reg r14 | `0x1811b778c` |
| `0x30` | 8 | reg r14 | `0x1811b7790` |

### Site 268: `0x1811b7caa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1811b7a20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1811b7c1f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1811b7c30` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1811b7c34` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1811b7c29` |
| `0x20` | 8 | reg r14 | `0x1811b7c38` |
| `0x28` | 8 | reg r14 | `0x1811b7c3c` |
| `0x30` | 8 | reg r14 | `0x1811b7c40` |

### Site 269: `0x18124029a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181240010`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18124020f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181240220` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181240224` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181240219` |
| `0x20` | 8 | reg r14 | `0x181240228` |
| `0x28` | 8 | reg r14 | `0x18124022c` |
| `0x30` | 8 | reg r14 | `0x181240230` |

### Site 270: `0x1812420ac` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181241f60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181242022` |
| `0x0` | ClientData | 8 | reg rax | `0x181242032` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181242025` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181242035` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18123d8a7` from fn `0x18123d855`
- call @ `0x18123dd37` from fn `0x18123dd1a`

### Site 271: `0x181244a7c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x181244930`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812449f2` |
| `0x0` | ClientData | 8 | reg rax | `0x181244a02` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812449f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x181244a05` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181242d06` from fn `0x181242cd1`

### Site 272: `0x18124507a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181244df0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181244fef` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181245000` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181245004` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181244ff9` |
| `0x20` | 8 | reg r14 | `0x181245008` |
| `0x28` | 8 | reg r14 | `0x18124500c` |
| `0x30` | 8 | reg r14 | `0x181245010` |

### Site 273: `0x1812b9942` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812b96b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812b98af` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812b98c0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812b98c4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812b98b9` |
| `0x20` | 8 | reg r14 | `0x1812b98c8` |
| `0x28` | 8 | reg r14 | `0x1812b98cc` |
| `0x30` | 8 | reg r14 | `0x1812b98d0` |
| `0x38` | 8 | reg r14 | `0x1812b98d4` |
| `0x40` | 8 | reg r14 | `0x1812b98d8` |

### Site 274: `0x1812bd42c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812bd2e0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812bd3a2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812bd3b2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bd3a5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bd3b5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b6a77` from fn `0x1812b6a5a`
- call @ `0x1812b6e77` from fn `0x1812b6e25`

### Site 275: `0x1812bdf2c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812bdde0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812bdea2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812bdeb2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bdea5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812bdeb5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7347` from fn `0x1812b72f5`
- call @ `0x1812b786e` from fn `0x1812b7710`

### Site 276: `0x1812be1bc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812be070`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812be132` |
| `0x0` | ClientData | 8 | reg rax | `0x1812be142` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be135` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be145` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7d12` from fn `0x1812b7cb0`
- call @ `0x1812c74f2` from fn `0x1812c7272`

### Site 277: `0x1812be51c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812be3d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812be492` |
| `0x0` | ClientData | 8 | reg rax | `0x1812be4a2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be495` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812be4a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812b7f12` from fn `0x1812b7eb0`
- call @ `0x1812d8280` from fn `0x1812d8021`

### Site 278: `0x1812c0c7a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c09f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c0bef` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c0c00` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c0c04` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c0bf9` |
| `0x20` | 8 | reg r14 | `0x1812c0c08` |
| `0x28` | 8 | reg r14 | `0x1812c0c0c` |
| `0x30` | 8 | reg r14 | `0x1812c0c10` |

### Site 279: `0x1812c112a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c0ea0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c109f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c10b0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c10b4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c10a9` |
| `0x20` | 8 | reg r14 | `0x1812c10b8` |
| `0x28` | 8 | reg r14 | `0x1812c10bc` |
| `0x30` | 8 | reg r14 | `0x1812c10c0` |

### Site 280: `0x1812c15da` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1350`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c154f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1560` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1564` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1559` |
| `0x20` | 8 | reg r14 | `0x1812c1568` |
| `0x28` | 8 | reg r14 | `0x1812c156c` |
| `0x30` | 8 | reg r14 | `0x1812c1570` |

### Site 281: `0x1812c1a8a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1800`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c19ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1a10` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1a14` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1a09` |
| `0x20` | 8 | reg r14 | `0x1812c1a18` |
| `0x28` | 8 | reg r14 | `0x1812c1a1c` |
| `0x30` | 8 | reg r14 | `0x1812c1a20` |

### Site 282: `0x1812c1f4a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1812c1cc0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1812c1ebf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1812c1ed0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1812c1ed4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1812c1ec9` |
| `0x20` | 8 | reg r14 | `0x1812c1ed8` |
| `0x28` | 8 | reg r14 | `0x1812c1edc` |
| `0x30` | 8 | reg r14 | `0x1812c1ee0` |

### Site 283: `0x1812c32dc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3190`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3252` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3262` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3255` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3265` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bec13` from fn `0x1812bebde`

### Site 284: `0x1812c356c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3420`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c34e2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c34f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c34e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c34f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812befa3` from fn `0x1812bef6e`

### Site 285: `0x1812c37fc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c36b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3772` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3782` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3775` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3785` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bf333` from fn `0x1812bf2fe`

### Site 286: `0x1812c3a8c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3940`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3a02` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3a12` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3a05` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3a15` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bf6c3` from fn `0x1812bf68e`

### Site 287: `0x1812c3d1c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3bd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3c92` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3ca2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3c95` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3ca5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bfa53` from fn `0x1812bfa1e`

### Site 288: `0x1812c3fac` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c3e60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c3f22` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c3f32` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3f25` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c3f35` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812bfde3` from fn `0x1812bfdae`

### Site 289: `0x1812c423c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1812c40f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1812c41b2` |
| `0x0` | ClientData | 8 | reg rax | `0x1812c41c2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c41b5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1812c41c5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1812c0173` from fn `0x1812c013e`

### Site 290: `0x18141e96c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18141e820`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18141e8e2` |
| `0x0` | ClientData | 8 | reg rax | `0x18141e8f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141e8e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141e8f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181419802` from fn `0x1814197a0`
- call @ `0x181419d2e` from fn `0x181419bd0`

### Site 291: `0x18141ebfc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18141eab0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18141eb72` |
| `0x0` | ClientData | 8 | reg rax | `0x18141eb82` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141eb75` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18141eb85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18141a067` from fn `0x18141a04a`
- call @ `0x18141a632` from fn `0x18141a5d0`

### Site 292: `0x18141f0ea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18141ee60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18141f05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18141f070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18141f074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18141f069` |
| `0x20` | 8 | reg r14 | `0x18141f078` |
| `0x28` | 8 | reg r14 | `0x18141f07c` |
| `0x30` | 8 | reg r14 | `0x18141f080` |

### Site 293: `0x18141f5aa` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18141f320`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18141f51f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18141f530` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18141f534` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18141f529` |
| `0x20` | 8 | reg r14 | `0x18141f538` |
| `0x28` | 8 | reg r14 | `0x18141f53c` |
| `0x30` | 8 | reg r14 | `0x18141f540` |

### Site 294: `0x1814f299a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1814f2710`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814f290f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1814f2920` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1814f2924` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814f2919` |
| `0x20` | 8 | reg r14 | `0x1814f2928` |
| `0x28` | 8 | reg r14 | `0x1814f292c` |
| `0x30` | 8 | reg r14 | `0x1814f2930` |

### Site 295: `0x1814fa88c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1814fa740`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1814fa802` |
| `0x0` | ClientData | 8 | reg rax | `0x1814fa812` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1814fa805` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1814fa815` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1814f0312` from fn `0x1814f02b0`
- call @ `0x1814f053e` from fn `0x1814f03e0`

### Site 296: `0x1814fcbba` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1814fc930`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1814fcb2f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1814fcb40` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1814fcb44` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1814fcb39` |
| `0x20` | 8 | reg r14 | `0x1814fcb48` |
| `0x28` | 8 | reg r14 | `0x1814fcb4c` |
| `0x30` | 8 | reg r14 | `0x1814fcb50` |

### Site 297: `0x1815bec4c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815beb00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bebc2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bebd2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bebc5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bebd5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a87f2` from fn `0x1815a8790`
- call @ `0x1815a8f57` from fn `0x1815a8f3a`

### Site 298: `0x1815beedc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bed90`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bee52` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bee62` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bee55` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bee65` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a9363` from fn `0x1815a932e`

### Site 299: `0x1815bf16c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf020`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf0e2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf0f2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf0e5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf0f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815a9983` from fn `0x1815a994e`

### Site 300: `0x1815bf57c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf430`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf4f2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf502` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf4f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf505` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aa073` from fn `0x1815aa03e`

### Site 301: `0x1815bf9cc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bf880`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bf942` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bf952` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf945` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bf955` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aa7d3` from fn `0x1815aa79e`

### Site 302: `0x1815bfc5c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bfb10`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bfbd2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bfbe2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfbd5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfbe5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815aaca3` from fn `0x1815aac6e`

### Site 303: `0x1815bfeec` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815bfda0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815bfe62` |
| `0x0` | ClientData | 8 | reg rax | `0x1815bfe72` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfe65` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815bfe75` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815ab493` from fn `0x1815ab45e`

### Site 304: `0x1815c017c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815c0030`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815c00f2` |
| `0x0` | ClientData | 8 | reg rax | `0x1815c0102` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c00f5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0105` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815abc63` from fn `0x1815abc2e`

### Site 305: `0x1815c040c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1815c02c0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815c0382` |
| `0x0` | ClientData | 8 | reg rax | `0x1815c0392` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0385` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x1815c0395` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1815abfd2` from fn `0x1815abf70`
- call @ `0x1815ac227` from fn `0x1815ac20a`

### Site 306: `0x1815c07da` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815c0550`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1815c074f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1815c0760` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1815c0764` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1815c0759` |
| `0x20` | 8 | reg r14 | `0x1815c0768` |
| `0x28` | 8 | reg r14 | `0x1815c076c` |
| `0x30` | 8 | reg r14 | `0x1815c0770` |

### Site 307: `0x1815c0c8a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815c0a00`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1815c0bff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x1815c0c10` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x1815c0c14` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1815c0c09` |
| `0x20` | 8 | reg r14 | `0x1815c0c18` |
| `0x28` | 8 | reg r14 | `0x1815c0c1c` |
| `0x30` | 8 | reg r14 | `0x1815c0c20` |

### Site 308: `0x181649a0a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181649780`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164997f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x181649990` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x181649994` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x181649989` |
| `0x20` | 8 | reg r14 | `0x181649998` |
| `0x28` | 8 | reg r14 | `0x18164999c` |
| `0x30` | 8 | reg r14 | `0x1816499a0` |

### Site 309: `0x18164c2cc` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c180`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164c242` |
| `0x0` | ClientData | 8 | reg rax | `0x18164c252` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c245` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c255` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181645047` from fn `0x181644ff5`
- call @ `0x1816454b7` from fn `0x18164549a`

### Site 310: `0x18164c81c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c6d0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164c792` |
| `0x0` | ClientData | 8 | reg rax | `0x18164c7a2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c795` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164c7a5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181645aa2` from fn `0x181645a40`
- call @ `0x181645d87` from fn `0x181645d6a`

### Site 311: `0x18164caac` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164c960`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164ca22` |
| `0x0` | ClientData | 8 | reg rax | `0x18164ca32` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164ca25` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164ca35` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181646cb7` from fn `0x181646c9a`
- call @ `0x181646fe2` from fn `0x181646f80`

### Site 312: `0x18164ce6c` (reg=r9, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18164cd20`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x18164cde2` |
| `0x0` | ClientData | 8 | reg rax | `0x18164cdf2` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164cde5` |
| `0x8` | ClientHandle | 8 | reg rdi | `0x18164cdf5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181647967` from fn `0x18164794a`
- call @ `0x18164cc52` from fn `0x18164cbf0`

### Site 313: `0x18164d78a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164d500`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164d6ff` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164d710` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164d714` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164d709` |
| `0x20` | 8 | reg r14 | `0x18164d718` |
| `0x28` | 8 | reg r14 | `0x18164d71c` |
| `0x30` | 8 | reg r14 | `0x18164d720` |

### Site 314: `0x18164dc3a` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164d9b0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164dbaf` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164dbc0` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164dbc4` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164dbb9` |
| `0x20` | 8 | reg r14 | `0x18164dbc8` |
| `0x28` | 8 | reg r14 | `0x18164dbcc` |
| `0x30` | 8 | reg r14 | `0x18164dbd0` |

### Site 315: `0x18164e0ea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164de60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164e05f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164e070` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164e074` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164e069` |
| `0x20` | 8 | reg r14 | `0x18164e078` |
| `0x28` | 8 | reg r14 | `0x18164e07c` |
| `0x30` | 8 | reg r14 | `0x18164e080` |

### Site 316: `0x18164e5ea` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x18164e360`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18164e55f` |
| `0x10` | ClientAction | 8 | reg rcx | `0x18164e570` |
| `0x18` | ActionReasonDetails | 8 | reg r14 | `0x18164e574` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x18164e569` |
| `0x20` | 8 | reg r14 | `0x18164e578` |
| `0x28` | 8 | reg r14 | `0x18164e57c` |
| `0x30` | 8 | reg r14 | `0x18164e580` |

### Site 317: `0x1816c247d` (reg=r9, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1816c2430`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x1816c240f` |
| `0x8` | ClientHandle | 4 | imm 0x1 | `0x1816c2408` |
| `0x10` | ClientAction | 8 | reg rbx | `0x1816c2419` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | imm 0x1 | `0x1816c2412` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18169901e` from fn `0x181698e11`
- call @ `0x1816c3d4a` from fn `0x1816c3ae0`

### Site 318: `0x1816c2e1e` (reg=r9, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816c2de0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816c2de0` |
| `0x18` | ActionReasonDetails | 8 | reg rbp | `0x1816c2de5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181699783` from fn `0x1816996c6`
- call @ `0x181699975` from fn `0x18169992c`

### Site 319: `0x1816e8c77` (reg=r9, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816e8c50`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816e8c10` |
| `0x10` | ClientAction | 8 | reg rdx | `0x1816e8c50` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 320: `0x1816e9616` (reg=r9, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1816e95f0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x1816e95f0` |
| `0x10` | ClientAction | 8 | reg rsi | `0x1816e95f5` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x28` | 8 | reg rax | `0x1816e95be` |
| `0x20` | 8 | reg rax | `0x1816e95d4` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1816fae96` from fn `0x1816fae50`

### Site 321: `0x18179793d` (reg=r9, kind=direct)

- struct base register: **`r14`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181797815`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r8 | `0x181797932` |
| `0x8` | ClientHandle | 8 | reg r8 | `0x18179792e` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 322: `0x1817da15a` (reg=r9, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817da142`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rsi | `0x1817da142` |
| `0x18` | ActionReasonDetails | 8 | reg rbx | `0x1817da0f3` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rdi | `0x1817da0f7` |

### Site 323: `0x181210751` (reg=rdx, kind=direct)

- struct base register: **`r15`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1812106a1`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rbx | `0x1812106e8` |
| `0x0` | ClientData | 8 | reg rsi | `0x18121071c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 324: `0x1815da413` (reg=rdx, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815da3b7`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815da392` |
| `0x10` | ClientAction | 8 | reg rax | `0x1815da39a` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815da3a2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 8 | reg rax | `0x1815da373` |
| `0x4` | 4 | reg eax | `0x1815da384` |
| `0x20` | 4 | reg r11d | `0x1815da3d4` |
| `0x20` | 4 | imm 0x1 | `0x1815da3da` |
| `0x20` | 4 | imm 0x2 | `0x1815da3e3` |
| `0x20` | 4 | imm 0x3 | `0x1815da3ec` |
| `0x20` | 4 | imm 0x4 | `0x1815da3f5` |
| `0x20` | 4 | imm 0x5 | `0x1815da3fe` |
| `0x20` | 4 | imm 0x6 | `0x1815da407` |

### Site 325: `0x1815db243` (reg=rdx, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815db1e7`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815db1c2` |
| `0x10` | ClientAction | 8 | reg rax | `0x1815db1ca` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815db1d2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 8 | reg rax | `0x1815db1a3` |
| `0x4` | 4 | reg eax | `0x1815db1b4` |
| `0x20` | 4 | reg r11d | `0x1815db204` |
| `0x20` | 4 | imm 0x1 | `0x1815db20a` |
| `0x20` | 4 | imm 0x2 | `0x1815db213` |
| `0x20` | 4 | imm 0x3 | `0x1815db21c` |
| `0x20` | 4 | imm 0x4 | `0x1815db225` |
| `0x20` | 4 | imm 0x5 | `0x1815db22e` |
| `0x20` | 4 | imm 0x6 | `0x1815db237` |

### Site 326: `0x1817f64cf` (reg=rdx, kind=direct)

- struct base register: **`rdi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1817f6410`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rax | `0x1817f644a` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1817f6464` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1817f647e` |
| `0x28` | 4 | reg eax | `0x1817f6495` |
| `0x2c` | 4 | reg eax | `0x1817f64ab` |
| `0x30` | 4 | reg eax | `0x1817f64bd` |

### Site 327: `0x181949e9e` (reg=rdx, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181949e80`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x181949e80` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x181949e85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 4 | imm 0x12f | `0x181949e32` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181949a42` from fn `0x1819499c0`
- call @ `0x181949be1` from fn `0x1819499c0`

### Site 328: `0x1815da412` (reg=r10, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815da3b7`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815da392` |
| `0x10` | ClientAction | 8 | reg rax | `0x1815da39a` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815da3a2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x4` | 4 | reg eax | `0x1815da384` |
| `0x20` | 4 | reg r11d | `0x1815da3d4` |
| `0x20` | 4 | imm 0x1 | `0x1815da3da` |
| `0x20` | 4 | imm 0x2 | `0x1815da3e3` |
| `0x20` | 4 | imm 0x3 | `0x1815da3ec` |
| `0x20` | 4 | imm 0x4 | `0x1815da3f5` |
| `0x20` | 4 | imm 0x5 | `0x1815da3fe` |
| `0x20` | 4 | imm 0x6 | `0x1815da407` |

### Site 329: `0x1815db242` (reg=r10, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x1815db1e7`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815db1c2` |
| `0x10` | ClientAction | 8 | reg rax | `0x1815db1ca` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815db1d2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x4` | 4 | reg eax | `0x1815db1b4` |
| `0x20` | 4 | reg r11d | `0x1815db204` |
| `0x20` | 4 | imm 0x1 | `0x1815db20a` |
| `0x20` | 4 | imm 0x2 | `0x1815db213` |
| `0x20` | 4 | imm 0x3 | `0x1815db21c` |
| `0x20` | 4 | imm 0x4 | `0x1815db225` |
| `0x20` | 4 | imm 0x5 | `0x1815db22e` |
| `0x20` | 4 | imm 0x6 | `0x1815db237` |

### Site 330: `0x18171cead` (reg=rbx, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18171ce80`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 2 | imm 0x2 | `0x18171ce45` |
| `0x8` | ClientHandle | 2 | imm 0x17 | `0x18171ce53` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 2) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xc` | 4 | reg eax | `0x18171ce42` |

### Site 331: `0x18072418a` (reg=rbp, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x180724141` |
| `0x8` | ClientHandle | 4 | reg r9d | `0x180724144` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 332: `0x1807241e9` (reg=rbp, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r14 | `0x1807241a8` |
| `0x18` | ActionReasonDetails | 4 | reg ecx | `0x1807241ac` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 333: `0x1811bff7a` (reg=rbp, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811bf3fb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811bfee0` |
| `0x8` | ClientHandle | 8 | reg rax | `0x1811bfeef` |
| `0x10` | ClientAction | 8 | reg rax | `0x1811bfef7` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811bff08` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1811bff15` |
| `0x28` | 8 | reg rax | `0x1811bff23` |
| `0x30` | 4 | reg eax | `0x1811bff34` |
| `0x34` | 4 | reg eax | `0x1811bff40` |
| `0x34` | 4 | reg edi | `0x1811bff45` |
| `0x38` | 8 | reg rax | `0x1811bff63` |
| `0x48` | 4 | reg ecx | `0x1811bff6e` |
| `0x40` | 8 | reg rax | `0x1811bff75` |

### Site 334: `0x1811c0d37` (reg=rbp, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811c01cb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811c0cac` |
| `0x8` | ClientHandle | 4 | reg eax | `0x1811c0cbc` |
| `0x10` | ClientAction | 8 | reg rax | `0x1811c0cd0` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811c0cd8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 8 | reg rax | `0x1811c0ca4` |
| `0xc` | 4 | reg eax | `0x1811c0cc2` |
| `0x20` | 8 | reg rax | `0x1811c0ce8` |
| `0x28` | 8 | reg rax | `0x1811c0cf8` |
| `0x30` | 8 | reg rax | `0x1811c0d0f` |
| `0x38` | 8 | reg rax | `0x1811c0d20` |
| `0x48` | 4 | reg ecx | `0x1811c0d2b` |
| `0x40` | 8 | reg rax | `0x1811c0d32` |

### Site 335: `0x1811ca540` (reg=rbp, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **5**
- enclosing fn: `0x1811c9bbb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811ca4f4` |
| `0x8` | ClientHandle | 8 | reg rax | `0x1811ca4ff` |
| `0x10` | ClientAction | 4 | reg eax | `0x1811ca517` |
| `0x14` | ActionReasonCode | 8 | reg rdi | `0x1811ca4dd` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811ca529` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | size_mismatch(want 4, got 8) |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x80` | 8 | reg rdi | `0x1811ca4c8` |
| `-0x10` | 8 | reg rax | `0x1811ca4d5` |
| `0x1c` | 8 | reg rdi | `0x1811ca4e1` |
| `0x24` | 8 | reg rdi | `0x1811ca4e5` |
| `-0x8` | 8 | reg rax | `0x1811ca4ec` |
| `0x2c` | 4 | reg edi | `0x1811ca503` |
| `0x28` | 4 | reg ecx | `0x1811ca534` |
| `0x20` | 8 | reg rax | `0x1811ca53b` |

### Site 336: `0x1815edcf5` (reg=rbp, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1815ed0fe`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg eax | `0x1815edcd8` |
| `0x8` | ClientHandle | 4 | reg eax | `0x1815edcf1` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x18` | 8 | reg rax | `0x1815edcaf` |
| `-0x10` | 8 | reg rax | `0x1815edcb7` |
| `-0x1c` | 4 | reg ebx | `0x1815edcc0` |
| `0xc` | 4 | reg eax | `0x1815edcc6` |
| `-0x8` | 4 | reg eax | `0x1815edccc` |
| `-0x4` | 4 | reg eax | `0x1815edcd2` |
| `-0x20` | 4 | reg edi | `0x1815edce0` |
| `0x4` | 4 | reg eax | `0x1815edce9` |

### Site 337: `0x1818831ea` (reg=rbp, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181883100`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x181883179` |
| `0x0` | ClientData | 8 | reg rax | `0x1818831ad` |
| `0x10` | ClientAction | 8 | reg rax | `0x1818831a2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1818831b3` |
| `0x30` | 8 | reg rax | `0x1818831bb` |

### Site 338: `0x180724189` (reg=r13, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x180724141` |
| `0x8` | ClientHandle | 4 | reg r9d | `0x180724144` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 339: `0x1807241e8` (reg=r13, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r14 | `0x1807241a8` |
| `0x18` | ActionReasonDetails | 4 | reg ecx | `0x1807241ac` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 340: `0x1811bff79` (reg=r13, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811bf3fb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811bfee0` |
| `0x8` | ClientHandle | 8 | reg rax | `0x1811bfeef` |
| `0x10` | ClientAction | 8 | reg rax | `0x1811bfef7` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811bff08` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 4 | reg eax | `0x1811bfed9` |
| `0x20` | 8 | reg rax | `0x1811bff15` |
| `0x28` | 8 | reg rax | `0x1811bff23` |
| `0x30` | 4 | reg eax | `0x1811bff34` |
| `0x34` | 4 | reg eax | `0x1811bff40` |
| `0x34` | 4 | reg edi | `0x1811bff45` |
| `0x38` | 8 | reg rax | `0x1811bff63` |
| `0x48` | 4 | reg ecx | `0x1811bff6e` |
| `0x40` | 8 | reg rax | `0x1811bff75` |

### Site 341: `0x1811c0d36` (reg=r13, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811c01cb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811c0cac` |
| `0x8` | ClientHandle | 4 | reg eax | `0x1811c0cbc` |
| `0x10` | ClientAction | 8 | reg rax | `0x1811c0cd0` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811c0cd8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 8 | reg rax | `0x1811c0ca4` |
| `0xc` | 4 | reg eax | `0x1811c0cc2` |
| `0x20` | 8 | reg rax | `0x1811c0ce8` |
| `0x28` | 8 | reg rax | `0x1811c0cf8` |
| `0x30` | 8 | reg rax | `0x1811c0d0f` |
| `0x38` | 8 | reg rax | `0x1811c0d20` |
| `0x48` | 4 | reg ecx | `0x1811c0d2b` |
| `0x40` | 8 | reg rax | `0x1811c0d32` |

### Site 342: `0x1811ca53f` (reg=r13, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **5**
- enclosing fn: `0x1811c9bbb`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811ca4f4` |
| `0x8` | ClientHandle | 8 | reg rax | `0x1811ca4ff` |
| `0x10` | ClientAction | 4 | reg eax | `0x1811ca517` |
| `0x14` | ActionReasonCode | 8 | reg rdi | `0x1811ca4dd` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1811ca529` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | size_mismatch(want 4, got 8) |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x80` | 8 | reg rdi | `0x1811ca4c8` |
| `-0x10` | 8 | reg rax | `0x1811ca4d5` |
| `0x1c` | 8 | reg rdi | `0x1811ca4e1` |
| `0x24` | 8 | reg rdi | `0x1811ca4e5` |
| `-0x8` | 8 | reg rax | `0x1811ca4ec` |
| `0x2c` | 4 | reg edi | `0x1811ca503` |
| `0x28` | 4 | reg ecx | `0x1811ca534` |
| `0x20` | 8 | reg rax | `0x1811ca53b` |

### Site 343: `0x1815edcf4` (reg=r13, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1815ed0fe`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg eax | `0x1815edcd8` |
| `0x8` | ClientHandle | 4 | reg eax | `0x1815edcf1` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x18` | 8 | reg rax | `0x1815edcaf` |
| `-0x10` | 8 | reg rax | `0x1815edcb7` |
| `-0x1c` | 4 | reg ebx | `0x1815edcc0` |
| `0xc` | 4 | reg eax | `0x1815edcc6` |
| `-0x8` | 4 | reg eax | `0x1815edccc` |
| `-0x4` | 4 | reg eax | `0x1815edcd2` |
| `-0x20` | 4 | reg edi | `0x1815edce0` |
| `0x4` | 4 | reg eax | `0x1815edce9` |

### Site 344: `0x18072411e` (reg=rsi, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x1807240bc` |
| `0x8` | ClientHandle | 4 | reg r9d | `0x1807240c6` |
| `0x10` | ClientAction | 8 | reg r14 | `0x1807240ce` |
| `0x18` | ActionReasonDetails | 4 | reg r8d | `0x1807240e2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1807240d6` |
| `0x28` | 4 | reg r8d | `0x1807240de` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 345: `0x1810eeb26` (reg=rsi, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1810ee8e6`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r13 | `0x1810eeab6` |
| `0x18` | ActionReasonDetails | 8 | reg rcx | `0x1810eead0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 4 | reg r13d | `0x1810eeacc` |
| `-0x80` | 8 | reg rax | `0x1810eeb17` |

### Site 346: `0x1811bf256` (reg=rsi, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811be8e9`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811bf243` |
| `0x8` | ClientHandle | 8 | reg rcx | `0x1811bf238` |
| `0x10` | ClientAction | 4 | reg eax | `0x1811bf24c` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x1811bf252` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xa0` | 8 | reg rdi | `0x1811bf1d5` |
| `0xb0` | 4 | reg edi | `0x1811bf1ed` |
| `0xa8` | 8 | reg rcx | `0x1811bf1f3` |
| `-0x8` | 8 | reg rax | `0x1811bf230` |

### Site 347: `0x1815c5104` (reg=rsi, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1815c4691`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg eax | `0x1815c506d` |
| `0x0` | ClientData | 4 | reg eax | `0x1815c50f0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xb0` | 8 | reg rax | `0x1815c5074` |
| `0xb8` | 8 | reg rcx | `0x1815c508e` |
| `0xc0` | 4 | reg edx | `0x1815c5095` |
| `-0x20` | 8 | reg rax | `0x1815c50d2` |
| `-0x18` | 8 | reg rax | `0x1815c50dd` |
| `-0x10` | 8 | reg rax | `0x1815c50e8` |
| `-0x8` | 8 | reg rax | `0x1815c50ff` |

### Site 348: `0x1815d0b09` (reg=rsi, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **10**
- enclosing fn: `0x1815d0aad`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815d0a7c` |
| `0x10` | ClientAction | 4 | reg r10d | `0x1815d0aca` |
| `0x10` | ClientAction | 4 | imm 0x1 | `0x1815d0ad0` |
| `0x10` | ClientAction | 4 | imm 0x2 | `0x1815d0ad9` |
| `0x10` | ClientAction | 4 | imm 0x3 | `0x1815d0ae2` |
| `0x10` | ClientAction | 4 | imm 0x4 | `0x1815d0aeb` |
| `0x10` | ClientAction | 4 | imm 0x5 | `0x1815d0af4` |
| `0x10` | ClientAction | 4 | imm 0x6 | `0x1815d0afd` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x1815d0a86` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815d0a8d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 4 | reg eax | `0x1815d0a69` |
| `0x20` | 8 | reg rax | `0x1815d0a98` |

### Site 349: `0x1818b164e` (reg=rsi, kind=direct)

- struct base register: **`r13`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1818b1610`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rdi | `0x1818b15d1` |
| `0x0` | ClientData | 8 | reg rbx | `0x1818b15d7` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 350: `0x181949eee` (reg=rsi, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181949e80`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rbx | `0x181949e80` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x181949e85` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x48` | 8 | reg r8 | `0x181949ebe` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181949a42` from fn `0x1819499c0`
- call @ `0x181949be1` from fn `0x1819499c0`

### Site 351: `0x18195f7c9` (reg=rsi, kind=direct)

- struct base register: **`rsp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x18195f7a8`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rbp | `0x18195f770` |
| `0x18` | ActionReasonDetails | 8 | reg rsi | `0x18195f775` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rdi | `0x18195f77a` |
| `0x30` | 8 | reg rbx | `0x18195f7a8` |

### Site 352: `0x18072411d` (reg=r14, kind=direct)

- struct base register: **`rsi`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x180724090`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r12 | `0x1807240bc` |
| `0x8` | ClientHandle | 4 | reg r9d | `0x1807240c6` |
| `0x10` | ClientAction | 8 | reg r14 | `0x1807240ce` |
| `0x18` | ActionReasonDetails | 4 | reg r8d | `0x1807240e2` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | size_mismatch(want 8, got 4) |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rax | `0x1807240d6` |
| `0x28` | 4 | reg r8d | `0x1807240de` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x180971f7a` from fn `0x180970bc0`
- call @ `0x18097983e` from fn `0x1809796a0`
- call @ `0x18097997b` from fn `0x1809796a0`

### Site 353: `0x1810eeb25` (reg=r14, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1810ee8e6`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg r13 | `0x1810eeab6` |
| `0x18` | ActionReasonDetails | 8 | reg rcx | `0x1810eead0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 4 | reg r13d | `0x1810eeacc` |
| `-0x80` | 8 | reg rax | `0x1810eeb17` |

### Site 354: `0x1811bf255` (reg=r14, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x1811be8e9`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1811bf243` |
| `0x8` | ClientHandle | 8 | reg rcx | `0x1811bf238` |
| `0x10` | ClientAction | 4 | reg eax | `0x1811bf24c` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x1811bf252` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xa0` | 8 | reg rdi | `0x1811bf1d5` |
| `0xb0` | 4 | reg edi | `0x1811bf1ed` |
| `0xa8` | 8 | reg rcx | `0x1811bf1f3` |
| `-0x8` | 8 | reg rax | `0x1811bf230` |

### Site 355: `0x1815c5103` (reg=r14, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1815c4691`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1815c506c` |
| `0x0` | ClientData | 4 | reg eax | `0x1815c50f0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | size_mismatch(want 8, got 4) |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0xb0` | 8 | reg rax | `0x1815c5074` |
| `0xb8` | 8 | reg rcx | `0x1815c508e` |
| `0xc0` | 4 | reg edx | `0x1815c5095` |
| `-0x20` | 8 | reg rax | `0x1815c50d2` |
| `-0x18` | 8 | reg rax | `0x1815c50dd` |
| `-0x10` | 8 | reg rax | `0x1815c50e8` |
| `-0x8` | 8 | reg rax | `0x1815c50ff` |

### Site 356: `0x1815d0b08` (reg=r14, kind=direct)

- struct base register: **`rbp`**
- writes-to-struct-offset score: **10**
- enclosing fn: `0x1815d0aad`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x1815d0a7c` |
| `0x10` | ClientAction | 4 | reg r10d | `0x1815d0aca` |
| `0x10` | ClientAction | 4 | imm 0x1 | `0x1815d0ad0` |
| `0x10` | ClientAction | 4 | imm 0x2 | `0x1815d0ad9` |
| `0x10` | ClientAction | 4 | imm 0x3 | `0x1815d0ae2` |
| `0x10` | ClientAction | 4 | imm 0x4 | `0x1815d0aeb` |
| `0x10` | ClientAction | 4 | imm 0x5 | `0x1815d0af4` |
| `0x10` | ClientAction | 4 | imm 0x6 | `0x1815d0afd` |
| `0x14` | ActionReasonCode | 4 | reg eax | `0x1815d0a86` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1815d0a8d` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | ok |
| `0x14` | ActionReasonCode | 4 | ok |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `-0x8` | 8 | reg rax | `0x1815d0a68` |
| `0x20` | 8 | reg rax | `0x1815d0a98` |

### Site 357: `0x18129b902` (reg=rdi, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18129b03d`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18129b8cb` |
| `0x8` | ClientHandle | 8 | reg rsi | `0x18129b8b4` |
| `0x10` | ClientAction | 8 | reg rdi | `0x18129b8c0` |
| `0x18` | ActionReasonDetails | 8 | reg rcx | `0x18129b8b8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg r14 | `0x18129b8d1` |

### Site 358: `0x1814b6e18` (reg=rdi, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1814b6474`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1814b6dc6` |
| `0x0` | ClientData | 8 | reg rax | `0x1814b6de9` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 359: `0x18183836d` (reg=rdi, kind=direct)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181838340`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg r13 | `0x1818382fa` |
| `0x8` | ClientHandle | 8 | reg r13 | `0x181838305` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 360: `0x18129b901` (reg=r15, kind=direct)

- struct base register: **`rax`**
- writes-to-struct-offset score: **4**
- enclosing fn: `0x18129b03d`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x18129b8cb` |
| `0x8` | ClientHandle | 8 | reg rsi | `0x18129b8b4` |
| `0x10` | ClientAction | 8 | reg rdi | `0x18129b8c0` |
| `0x18` | ActionReasonDetails | 8 | reg rcx | `0x18129b8b8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg r14 | `0x18129b8d1` |

### Site 361: `0x1814b6e17` (reg=r15, kind=direct)

- struct base register: **`r11`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1814b6474`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rax | `0x1814b6dc6` |
| `0x0` | ClientData | 8 | reg rax | `0x1814b6de9` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 362: `0x181a00579` (reg=rax, kind=mov_then_call)

- struct base register: **`rdx`**
- writes-to-struct-offset score: **3**
- enclosing fn: `0x181a00560`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 8 | reg rcx | `0x181a004f2` |
| `0x8` | ClientHandle | 4 | reg eax | `0x181a004f5` |
| `0x10` | ClientAction | 8 | reg rax | `0x181a004f8` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | size_mismatch(want 8, got 4) |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

### Site 363: `0x1819facc0` (reg=r8, kind=mov_then_call)

- struct base register: **`rdx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x1819fac90`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x10` | ClientAction | 8 | reg rax | `0x1819fac40` |
| `0x18` | ActionReasonDetails | 8 | reg rax | `0x1819fac3c` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | ok |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x1819f8271` from fn `0x1819f8269`
- call @ `0x1819f8c7e` from fn `0x1819f8b50`
- call @ `0x1819f8d94` from fn `0x1819f8b50`
- call @ `0x1819f8e05` from fn `0x1819f8b50`
- call @ `0x1819fdde5` from fn `0x1819fccd0`
- call @ `0x1819fde26` from fn `0x1819fccd0`
- call @ `0x1819fdf32` from fn `0x1819fccd0`
- call @ `0x1819fe52d` from fn `0x1819fe493`

### Site 364: `0x181949d16` (reg=rdx, kind=mov_then_call)

- struct base register: **`rcx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181949cd0`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x0` | ClientData | 4 | reg eax | `0x181949cb9` |
| `0x0` | ClientData | 8 | imm 0x0 | `0x181949cc0` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | ok |
| `0x8` | ClientHandle | 8 | missing |
| `0x10` | ClientAction | 4 | missing |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x181949a4f` from fn `0x1819499c0`

### Site 365: `0x18191a06e` (reg=rdi, kind=mov_then_call)

- struct base register: **`rbx`**
- writes-to-struct-offset score: **2**
- enclosing fn: `0x181919f60`

Observed struct writes:

| offset | field | size | src | write VA |
|--------|-------|------|-----|----------|
| `0x8` | ClientHandle | 8 | reg rax | `0x181919fd7` |
| `0x10` | ClientAction | 8 | reg rax | `0x181919fea` |

Layout verification (against public SDK struct):

| offset | field | expected size | status |
|--------|-------|---------------|--------|
| `0x0` | ClientData | 8 | missing |
| `0x8` | ClientHandle | 8 | ok |
| `0x10` | ClientAction | 4 | size_mismatch(want 4, got 8) |
| `0x14` | ActionReasonCode | 4 | missing |
| `0x18` | ActionReasonDetails | 8 | missing |

Other writes to same base (likely scratch / padding / ClientData from arg copy):

| offset | size | src | va |
|--------|------|-----|----|
| `0x20` | 8 | reg rbp | `0x181919fee` |

Direct rel32 callers of enclosing fn (dispatcher candidates):

- call @ `0x18191a2b2` from fn `0x18191a210`

## 4. Invocation chain reconstruction

Each candidate yields a chain of the form:

```
user_callback                                    <- layer 0 (the OnClientActionRequired fn)
  call qword ptr [reg+0x18]                      <- layer 1 (the invoke site)
  enclosing fn (per-holder dispatch, holds `reg`)<- layer 2
    rel32 caller (notify-manager fire path)      <- layer 3
      caller of fire path (API handler path)     <- layer 4
```

Maximum observed chain depth: **5** layers.

## 5. Ban-blob entry point (where the signed payload joins the chain)

The public SDK carries only `ActionReasonCode` (enum) + `ActionReasonDetailsString`.
Neither of these transports a signed binary ban blob directly - they are
human-readable fields. The signed ban payload path is upstream:

```
EOS_AntiCheatServer_ReceiveMessageFromClient (or Unprotect variant)
     parse & verify server-signed message
           decide action = ClientAction::RemoveClient + reason
                   format ActionReasonDetailsString (optional)
                           call NotifyManager.Fire(kAntiCheatClient_ClientActionRequired, info)
                                   per-holder dispatch (layer 2)
                                           *holder[0x18](holder[0x20], &info)   <- layer 1
```
So: the ban-blob verification happens *before* this chain. By the time control
reaches `call [reg+0x18]` the payload has already been authenticated; what the
callback sees is the *decoded enum* (`ActionReasonCode`), not the raw signed
buffer. The signed buffer itself is consumed by:

- `EOS_AntiCheatServer_UnprotectMessage` @ `0x180e75e80` (verify + decrypt)
- `EOS_AntiCheatServer_ReceiveMessageFromClient` (ingest + dispatch)

These feed the notify-manager fan-out that eventually reaches the invoke sites
tabulated above. The ban-blob never crosses the SDK boundary into user code;
only its decoded verdict (ClientAction/ReasonCode/DetailsString) does.
