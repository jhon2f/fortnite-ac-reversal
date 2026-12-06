# Driver — Stage 70: master dispatch table #2 full dump (`0x140318480`..`0x140318b00`)

**Source**: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys` (AMD64)

**Region**: `0x140318480` .. `0x140318b00` (span `0x680` = 1664 bytes = 208 qwords)

**Section**: .rdata (read-only data)

Stage 63 observation re-stated:

- 124 of the 208 qwords are actually touched as `call`-slot targets by Stage-43 fmix64-style API-wrapper functions.
- 42 distinct pdata wrappers reach into this region to load a qword that then feeds a subsequent `call` (direct or through-register).

## 1. Classification summary

| class | count | % |
|---|---:|---:|
| null (`0x0000000000000000`) | 0 | 0.0% |
| in-image value (any section) | 0 | 0.0% |
| in-image AND is a pdata fn start | 0 | 0.0% |
| non-ptr constant (outside image) | 208 | 100.0% |
| populated AS A CALL-SLOT (Stage 43 set) | 123 | 59.1% |
| matches a known fmix64 hash (`fmix64_hashes.txt`) | 0 | 0.0% |

## 2. Full 208-entry dump

`*` after VA = slot is in Stage 43's 1,902 call-through set (i.e. the driver actually reads this qword and uses it as a call target or operand-feeding load).

`tags` abbreviations:
- `null` = qword is zero
- `non-ptr` = qword is outside image range `0x140000000..0x141000000`
- `in-image(sec)` = qword lands inside PE section `sec`
- `exec` = target section is executable
- `pdata-fn-start` = qword matches a pdata function begin
- `long-handler(161)` = target is in VMP's 161 LONG handler set
- `vmp-handler-start` = target is a `mov rax, [r12]` handler-start
- `fmix64-wrapper` = target is a Stage-43 API wrapper
- `fmix64-known-hash` = qword value equals a known fmix64 output

```
  [  0] 0x140318480 * = 1d41a27113fe3f22   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  1] 0x140318488 * = 00f698fcfe7a0542   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  2] 0x140318490 * = e4d6bdbb40616c45   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  3] 0x140318498 * = 67e66d41423af10d   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  4] 0x1403184a0 * = e016b6b1651f2368   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  5] 0x1403184a8 * = 32e74c064609688e   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  6] 0x1403184b0 * = 15fecb4854aa4ba2   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  7] 0x1403184b8 * = fb0511c2ed668fca   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  8] 0x1403184c0 * = 57d9569498bb5680   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [  9] 0x1403184c8 * = d6b7215d8582d154   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 10] 0x1403184d0 * = faab412388ab722a   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 11] 0x1403184d8 * = 21b6caab0cd6b985   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 12] 0x1403184e0 * = 3f38424a2a749f1d   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 13] 0x1403184e8 * = da37c7f617830f3c   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 14] 0x1403184f0 * = 49d3443d0bdbc990   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 15] 0x1403184f8 * = 31091e9e852fa0d7   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 16] 0x140318500 * = 94095e3e4fa2f4bc   [non-ptr-constant]   wrappers[1]: 0x14022e4c0
  [ 17] 0x140318508 * = 235fe2756396ba9b   [non-ptr-constant]   wrappers[1]: 0x14022f0be
  [ 18] 0x140318510 * = 3a4ac3484150ea1f   [non-ptr-constant]   wrappers[1]: 0x14022f0be
  [ 19] 0x140318518 * = 9210041f28ae9926   [non-ptr-constant]   wrappers[1]: 0x14022f0be
  [ 20] 0x140318520 * = 08d9069561980630   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 21] 0x140318528 * = 355cbf448adeaf21   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 22] 0x140318530 * = 9cab96b615740ed2   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 23] 0x140318538 * = 69f0fb53c9c5fab6   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 24] 0x140318540 * = 10b1b235a29d6d6c   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 25] 0x140318548 * = 1255c43812eac2b6   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 26] 0x140318550 * = 4c2b0cb0171bedb7   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 27] 0x140318558 * = 575a6618947e648a   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 28] 0x140318560 * = 720163038090c9e2   [non-ptr-constant]   wrappers[1]: 0x14022f426
  [ 29] 0x140318568 * = 550707245d9f6858   [non-ptr-constant]   wrappers[1]: 0x140230118
  [ 30] 0x140318570 * = 7964cdb555be2760   [non-ptr-constant]   wrappers[1]: 0x14023306a
  [ 31] 0x140318578 * = 498abea50f0cf9b5   [non-ptr-constant]   wrappers[1]: 0x14023306a
  [ 32] 0x140318580 * = 23842d46294934d5   [non-ptr-constant]   wrappers[1]: 0x14023306a
  [ 33] 0x140318588 * = b6ff06d5549316af   [non-ptr-constant]   wrappers[1]: 0x14023306a
  [ 34] 0x140318590 * = 1bb5553911f83c59   [non-ptr-constant]   wrappers[1]: 0x14023306a
  [ 35] 0x140318598 * = 3e3e2ebe13530e79   [non-ptr-constant]   wrappers[1]: 0x1402335a7
  [ 36] 0x1403185a0 * = 3baca8b350a2ff98   [non-ptr-constant]   wrappers[1]: 0x140233c6d
  [ 37] 0x1403185a8 * = f975c5d9b80433b4   [non-ptr-constant]   wrappers[1]: 0x140233dfa
  [ 38] 0x1403185b0 * = 3491a2d40f4929f2   [non-ptr-constant]   wrappers[1]: 0x140233e7a
  [ 39] 0x1403185b8   = b58f01a2be5ddea0   [non-ptr-constant]
  [ 40] 0x1403185c0 * = 90b98f2313f4cee6   [non-ptr-constant]   wrappers[1]: 0x140234410
  [ 41] 0x1403185c8   = 204a34a4f305c7a7   [non-ptr-constant]
  [ 42] 0x1403185d0   = fca88f16d77fbf7a   [non-ptr-constant]
  [ 43] 0x1403185d8   = 9206ea9fc70de8c9   [non-ptr-constant]
  [ 44] 0x1403185e0   = 87248740c14110f3   [non-ptr-constant]
  [ 45] 0x1403185e8   = b1d7484deb938a97   [non-ptr-constant]
  [ 46] 0x1403185f0   = 34c9f50e816437d4   [non-ptr-constant]
  [ 47] 0x1403185f8   = 8a5d04f035a8d8d3   [non-ptr-constant]
  [ 48] 0x140318600   = 9fe62e2b3313ae1a   [non-ptr-constant]
  [ 49] 0x140318608   = 07798f4fac635778   [non-ptr-constant]
  [ 50] 0x140318610   = 0af6e87fa80b5dc7   [non-ptr-constant]
  [ 51] 0x140318618   = 95d9fc957519296e   [non-ptr-constant]
  [ 52] 0x140318620   = e48cb16d3df91251   [non-ptr-constant]
  [ 53] 0x140318628   = 5892bf3449e43ba5   [non-ptr-constant]
  [ 54] 0x140318630   = 79121cacc3b23fea   [non-ptr-constant]
  [ 55] 0x140318638   = 431b1a7695417d98   [non-ptr-constant]
  [ 56] 0x140318640   = b904649465473272   [non-ptr-constant]
  [ 57] 0x140318648   = e9997fe302adc00b   [non-ptr-constant]
  [ 58] 0x140318650   = 1183b4a8e867c4dd   [non-ptr-constant]
  [ 59] 0x140318658 * = b27577fd5e1ff631   [non-ptr-constant]   wrappers[1]: 0x14023596d
  [ 60] 0x140318660 * = b14840c3a69581f0   [non-ptr-constant]   wrappers[1]: 0x14023596d
  [ 61] 0x140318668 * = 85d31e82b4935c0d   [non-ptr-constant]   wrappers[1]: 0x14023596d
  [ 62] 0x140318670 * = 1416da15577e7f31   [non-ptr-constant]   wrappers[1]: 0x14023596d
  [ 63] 0x140318678 * = 7db1361face9e376   [non-ptr-constant]   wrappers[1]: 0x14023596d
  [ 64] 0x140318680 * = 8deb707b889a2d02   [non-ptr-constant]   wrappers[1]: 0x140235ebd
  [ 65] 0x140318688 * = 5fb209c4874ab1fe   [non-ptr-constant]   wrappers[1]: 0x140235ebd
  [ 66] 0x140318690 * = cc7741e907bd9ed2   [non-ptr-constant]   wrappers[1]: 0x1402362b2
  [ 67] 0x140318698 * = fe5e66344ea37cd0   [non-ptr-constant]   wrappers[1]: 0x1402362b2
  [ 68] 0x1403186a0 * = 9f156fba5134497d   [non-ptr-constant]   wrappers[1]: 0x1402362b2
  [ 69] 0x1403186a8 * = 80b59e0046d6a05b   [non-ptr-constant]   wrappers[1]: 0x1402362b2
  [ 70] 0x1403186b0 * = 3a3be48560ec7b02   [non-ptr-constant]   wrappers[1]: 0x1402362b2
  [ 71] 0x1403186b8   = b8e637685534503d   [non-ptr-constant]
  [ 72] 0x1403186c0   = d357d35b3e252f05   [non-ptr-constant]
  [ 73] 0x1403186c8   = 06729631b5653b7d   [non-ptr-constant]
  [ 74] 0x1403186d0   = eafbd7ad621a8762   [non-ptr-constant]
  [ 75] 0x1403186d8   = fb645e5f9875cc28   [non-ptr-constant]
  [ 76] 0x1403186e0   = 8e8d81d21fd9f7ce   [non-ptr-constant]
  [ 77] 0x1403186e8   = 192fce56615091dd   [non-ptr-constant]
  [ 78] 0x1403186f0 * = 1110c223a7b4e2f9   [non-ptr-constant]   wrappers[1]: 0x140237b30
  [ 79] 0x1403186f8   = 88581772382c2275   [non-ptr-constant]
  [ 80] 0x140318700   = b4f291f7b0637f24   [non-ptr-constant]
  [ 81] 0x140318708   = 360ae2704cb01c25   [non-ptr-constant]
  [ 82] 0x140318710   = fcbdf3a77ca44449   [non-ptr-constant]
  [ 83] 0x140318718   = dbc37115f9a94919   [non-ptr-constant]
  [ 84] 0x140318720   = 5da46fd7b4963477   [non-ptr-constant]
  [ 85] 0x140318728   = b6ab5a0a1c735a4a   [non-ptr-constant]
  [ 86] 0x140318730   = ca70953f8dcea112   [non-ptr-constant]
  [ 87] 0x140318738   = e70069ac839ec594   [non-ptr-constant]
  [ 88] 0x140318740   = b7a8fb7150a3eefd   [non-ptr-constant]
  [ 89] 0x140318748   = 62e1277bddf32952   [non-ptr-constant]
  [ 90] 0x140318750   = ce38f133eab3937c   [non-ptr-constant]
  [ 91] 0x140318758   = 990d18fa64e0c025   [non-ptr-constant]
  [ 92] 0x140318760   = 4f8376e0637ae2df   [non-ptr-constant]
  [ 93] 0x140318768 * = 2d8479dc16057753   [non-ptr-constant]   wrappers[1]: 0x14023884c
  [ 94] 0x140318770 * = d9a4d36ab487ef47   [non-ptr-constant]   wrappers[1]: 0x14023884c
  [ 95] 0x140318778 * = 7f26fd2ea38a7236   [non-ptr-constant]   wrappers[1]: 0x14023884c
  [ 96] 0x140318780 * = 218235f6c44af488   [non-ptr-constant]   wrappers[1]: 0x140238b37
  [ 97] 0x140318788 * = e2edc9ae8bde87fe   [non-ptr-constant]   wrappers[1]: 0x140238b37
  [ 98] 0x140318790 * = c092e7e7b1a9f26b   [non-ptr-constant]   wrappers[1]: 0x140238b37
  [ 99] 0x140318798   = d4eb9264dfddb7c5   [non-ptr-constant]
  [100] 0x1403187a0   = 1f1875ea9ed88670   [non-ptr-constant]
  [101] 0x1403187a8   = 4436efbe319513d6   [non-ptr-constant]
  [102] 0x1403187b0   = ff353bf6fea7ca3c   [non-ptr-constant]
  [103] 0x1403187b8   = 22976c78522cd9e2   [non-ptr-constant]
  [104] 0x1403187c0   = faf865b8ead81225   [non-ptr-constant]
  [105] 0x1403187c8   = af382e76d0d5b038   [non-ptr-constant]
  [106] 0x1403187d0   = 811e9b2126e703f8   [non-ptr-constant]
  [107] 0x1403187d8   = f528e574980ba860   [non-ptr-constant]
  [108] 0x1403187e0   = afa93845e36f0757   [non-ptr-constant]
  [109] 0x1403187e8   = 693cf2dcaccd26bb   [non-ptr-constant]
  [110] 0x1403187f0   = c4ac6cb582196ccd   [non-ptr-constant]
  [111] 0x1403187f8   = ab5f51c126b2e4db   [non-ptr-constant]
  [112] 0x140318800   = 669cc1f599fd7ea8   [non-ptr-constant]
  [113] 0x140318808   = 5298c80e4d81702f   [non-ptr-constant]
  [114] 0x140318810   = 4900362dbb7236bc   [non-ptr-constant]
  [115] 0x140318818   = 4f9e5e971cb9c62f   [non-ptr-constant]
  [116] 0x140318820 * = 42abdcb3ac72667d   [non-ptr-constant]   wrappers[1]: 0x140239a2b
  [117] 0x140318828 * = 9d2345efaae5ade1   [non-ptr-constant]   wrappers[1]: 0x140239a2b
  [118] 0x140318830 * = 285e74879e8997ba   [non-ptr-constant]   wrappers[1]: 0x140239beb
  [119] 0x140318838 * = d6c1678a77686caf   [non-ptr-constant]   wrappers[1]: 0x140239beb
  [120] 0x140318840 * = 600f84e52f5eba39   [non-ptr-constant]   wrappers[1]: 0x140239daf
  [121] 0x140318848   = d3a7ae3b9f1659bf   [non-ptr-constant]
  [122] 0x140318850   = 9da9a65f167b6a47   [non-ptr-constant]
  [123] 0x140318858   = c5e49e7d6cb2008c   [non-ptr-constant]
  [124] 0x140318860   = 9a9961021687382f   [non-ptr-constant]
  [125] 0x140318868   = 7902a198038e4f19   [non-ptr-constant]
  [126] 0x140318870   = 2b0016138cd467d9   [non-ptr-constant]
  [127] 0x140318878   = daaa6e9cc3dbec88   [non-ptr-constant]
  [128] 0x140318880   = 9c4cff9ab49eea9e   [non-ptr-constant]
  [129] 0x140318888   = 02d5781e3cde63df   [non-ptr-constant]
  [130] 0x140318890   = ef4ed996bf47a73b   [non-ptr-constant]
  [131] 0x140318898   = 9c476c0468498224   [non-ptr-constant]
  [132] 0x1403188a0   = 6d1137763d0294cc   [non-ptr-constant]
  [133] 0x1403188a8 * = 4272ef718edbfeff   [non-ptr-constant]   wrappers[1]: 0x14023aa24
  [134] 0x1403188b0 * = 319396c777b8262e   [non-ptr-constant]   wrappers[1]: 0x14023aa24
  [135] 0x1403188b8 * = d407be1b7f76669f   [non-ptr-constant]   wrappers[1]: 0x14023aa24
  [136] 0x1403188c0 * = 8772d934a5447067   [non-ptr-constant]   wrappers[1]: 0x14023aa24
  [137] 0x1403188c8   = e204e28f1de6624d   [non-ptr-constant]
  [138] 0x1403188d0   = c4bbaf41ed7ad592   [non-ptr-constant]
  [139] 0x1403188d8   = 32f2308472c59122   [non-ptr-constant]
  [140] 0x1403188e0   = a6efe590937e09a5   [non-ptr-constant]
  [141] 0x1403188e8   = dcbe5eb71ba582be   [non-ptr-constant]
  [142] 0x1403188f0   = ae8ce325d619ba2f   [non-ptr-constant]
  [143] 0x1403188f8   = 01b007990e1ed59d   [non-ptr-constant]
  [144] 0x140318900 * = 8480d84f26edd8bc   [non-ptr-constant]   wrappers[1]: 0x14023c551
  [145] 0x140318908 * = 3a1b40a9d498cebc   [non-ptr-constant]   wrappers[1]: 0x14023c551
  [146] 0x140318910 * = 32efb32c232ad5a9   [non-ptr-constant]   wrappers[1]: 0x14023c551
  [147] 0x140318918 * = 6fc3af4026591491   [non-ptr-constant]   wrappers[1]: 0x14023c7b0
  [148] 0x140318920 * = fe64a13a7b003b71   [non-ptr-constant]   wrappers[1]: 0x14023c7b0
  [149] 0x140318928 * = 977a26f4bcabee3d   [non-ptr-constant]   wrappers[1]: 0x14023c7b0
  [150] 0x140318930 * = b081249c5c36cbca   [non-ptr-constant]   wrappers[1]: 0x14023cbee
  [151] 0x140318938 * = 33fcb0d94a416c72   [non-ptr-constant]   wrappers[1]: 0x14023cecb
  [152] 0x140318940 * = 28e88aa4d718c031   [non-ptr-constant]   wrappers[1]: 0x14023d1c7
  [153] 0x140318948 * = 2dc5a89a0f176da5   [non-ptr-constant]   wrappers[1]: 0x14023d1c7
  [154] 0x140318950 * = d5ce80da65728403   [non-ptr-constant]   wrappers[1]: 0x14023d306
  [155] 0x140318958 * = 88c6134ab31e51f7   [non-ptr-constant]   wrappers[1]: 0x14023d5d4
  [156] 0x140318960 * = 209f273441bdce07   [non-ptr-constant]   wrappers[1]: 0x14023d5d4
  [157] 0x140318968 * = 5763a3d26379c771   [non-ptr-constant]   wrappers[1]: 0x14023d92c
  [158] 0x140318970 * = b9e63a499c483d5d   [non-ptr-constant]   wrappers[1]: 0x14023d92c
  [159] 0x140318978 * = 0f08f24edd6449e7   [non-ptr-constant]   wrappers[1]: 0x14023dc1b
  [160] 0x140318980 * = 4888fea09e81c468   [non-ptr-constant]   wrappers[1]: 0x14023dc1b
  [161] 0x140318988 * = 05b1d0006463d086   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [162] 0x140318990 * = 91cf4f14ed0267f4   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [163] 0x140318998 * = 3c94141d7d46dc09   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [164] 0x1403189a0 * = 35805cd523e2d297   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [165] 0x1403189a8 * = 867b9136c2497ec8   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [166] 0x1403189b0 * = daae624bb3786bdb   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [167] 0x1403189b8 * = 36e2ad5003c9b233   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [168] 0x1403189c0 * = c4810dc6e381b037   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [169] 0x1403189c8 * = ba702f011fd204f5   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [170] 0x1403189d0 * = d6733c306bd6cbed   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [171] 0x1403189d8 * = 93b8a80f46fefc4f   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [172] 0x1403189e0 * = 5afeef29859ac7fc   [non-ptr-constant]   wrappers[1]: 0x14023e1ff
  [173] 0x1403189e8 * = 9fff1e0793024c0e   [non-ptr-constant]   wrappers[1]: 0x140240628
  [174] 0x1403189f0 * = 5b13ce9d10d5d986   [non-ptr-constant]   wrappers[1]: 0x140240628
  [175] 0x1403189f8 * = 643d6625b9b0460d   [non-ptr-constant]   wrappers[1]: 0x140240628
  [176] 0x140318a00 * = 60845b3327195614   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [177] 0x140318a08 * = 6a7d883eb779dc8a   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [178] 0x140318a10 * = 12e3b62f444777b3   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [179] 0x140318a18 * = 07ded89447c2d02f   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [180] 0x140318a20 * = 84b28c08169d988e   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [181] 0x140318a28 * = a71d31e380fc0619   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [182] 0x140318a30 * = b949d5a42676ee26   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [183] 0x140318a38 * = 85c8b4e5524c920c   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [184] 0x140318a40 * = 16cb70f76b1c0ec4   [non-ptr-constant]   wrappers[1]: 0x140240d3e
  [185] 0x140318a48 * = cb57cbf20e468091   [non-ptr-constant]   wrappers[1]: 0x1402415c8
  [186] 0x140318a50 * = d038958c8d0e58c4   [non-ptr-constant]   wrappers[1]: 0x140241786
  [187] 0x140318a58 * = 1ba1b3ece7d2893e   [non-ptr-constant]   wrappers[1]: 0x140241b50
  [188] 0x140318a60 * = 57eab393fd07f77e   [non-ptr-constant]   wrappers[1]: 0x140241e96
  [189] 0x140318a68   = 35656501ebb46703   [non-ptr-constant]
  [190] 0x140318a70   = 78fb1ea166a731ae   [non-ptr-constant]
  [191] 0x140318a78   = da5aeed54b61cc9c   [non-ptr-constant]
  [192] 0x140318a80   = ad66774093ea723e   [non-ptr-constant]
  [193] 0x140318a88   = a9fcdd41503c1294   [non-ptr-constant]
  [194] 0x140318a90 * = 86ae291dbaa1dead   [non-ptr-constant]   wrappers[1]: 0x14024453e
  [195] 0x140318a98 * = ee8b5539eb9abbc6   [non-ptr-constant]   wrappers[1]: 0x14024453e
  [196] 0x140318aa0 * = b3ef8b931a8dab91   [non-ptr-constant]   wrappers[1]: 0x14024453e
  [197] 0x140318aa8 * = 6f2cdf8cbc3ec296   [non-ptr-constant]   wrappers[1]: 0x140244a2c
  [198] 0x140318ab0 * = fce7868655439fab   [non-ptr-constant]   wrappers[1]: 0x140244a2c
  [199] 0x140318ab8   = c8b1ae484a677aa6   [non-ptr-constant]
  [200] 0x140318ac0   = 7e066554e2dd4734   [non-ptr-constant]
  [201] 0x140318ac8   = b4fc69b4a8748f1a   [non-ptr-constant]
  [202] 0x140318ad0 * = 102bab2deb17ee8e   [non-ptr-constant]   wrappers[1]: 0x140244a2c
  [203] 0x140318ad8   = da9db85207e866b4   [non-ptr-constant]
  [204] 0x140318ae0 * = 047e3d5c9134330d   [non-ptr-constant]   wrappers[1]: 0x140244a2c
  [205] 0x140318ae8 * = 29415aad1108db40   [non-ptr-constant]   wrappers[1]: 0x140245448
  [206] 0x140318af0 * = 870109b1f437460f   [non-ptr-constant]   wrappers[1]: 0x140246b92
  [207] 0x140318af8 * = a17b47b05a76ed9e   [non-ptr-constant]   wrappers[1]: 0x140247066
```

## 3. The 41 wrappers that reach into table-2

| # | wrapper_va | size | insns | push_count | frame_size | ref_table2 | fmix_M1 | fmix_M2 | #strings | #tail_calls |
|---:|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|
| 1 | `0x14022e4c0` | 3070 | 634 | 8 | `0x178` | 17 | YES | . | 0 | 0 |
| 2 | `0x14022f0be` | 478 | 100 | 4 | `0x28` | 3 | YES | . | 0 | 0 |
| 3 | `0x14022f426` | 1788 | 364 | 8 | `0xb8` | 9 | YES | . | 0 | 0 |
| 4 | `0x140230118` | 287 | 82 | 7 | `0x30` | 1 | YES | . | 0 | 0 |
| 5 | `0x14023306a` | 1242 | 268 | 8 | `0x98` | 5 | YES | . | 0 | 0 |
| 6 | `0x1402335a7` | 939 | 209 | 8 | `0x28` | 1 | YES | . | 0 | 0 |
| 7 | `0x140233c6d` | 262 | 62 | 2 | `0x28` | 1 | YES | . | 0 | 0 |
| 8 | `0x140233dfa` | 128 | 30 | 0 | `0x28` | 1 | YES | . | 0 | 0 |
| 9 | `0x140233e7a` | 181 | 52 | 4 | `0x28` | 1 | YES | . | 0 | 0 |
| 10 | `0x140234410` | 180 | 48 | 2 | `0x28` | 1 | YES | . | 0 | 0 |
| 11 | `0x14023596d` | 1360 | 329 | 8 | `0x78` | 5 | YES | . | 0 | 0 |
| 12 | `0x140235ebd` | 1013 | 228 | 8 | `0x38` | 2 | YES | . | 0 | 0 |
| 13 | `0x1402362b2` | 1889 | 410 | 8 | `0xc8` | 5 | YES | . | 0 | 0 |
| 14 | `0x140237b30` | 275 | 60 | 3 | `0x20` | 1 | YES | . | 0 | 0 |
| 15 | `0x14023884c` | 747 | 179 | 7 | `0x2a0` | 3 | YES | . | 0 | 0 |
| 16 | `0x140238b37` | 431 | 95 | 4 | `0x38` | 3 | YES | . | 0 | 0 |
| 17 | `0x140239a2b` | 448 | 107 | 4 | `0x38` | 2 | YES | . | 0 | 0 |
| 18 | `0x140239beb` | 452 | 108 | 4 | `0x38` | 2 | YES | . | 0 | 0 |
| 19 | `0x140239daf` | 300 | 78 | 2 | `0x38` | 1 | YES | . | 0 | 0 |
| 20 | `0x14023aa24` | 445 | 106 | 7 | `0x30` | 4 | YES | . | 0 | 0 |
| 21 | `0x14023c551` | 607 | 135 | 7 | `0x20` | 3 | YES | . | 0 | 0 |
| 22 | `0x14023c7b0` | 1086 | 248 | 8 | `0x38` | 3 | YES | . | 0 | 0 |
| 23 | `0x14023cbee` | 733 | 169 | 8 | `0x28` | 1 | YES | . | 0 | 0 |
| 24 | `0x14023cecb` | 764 | 176 | 8 | `0x28` | 1 | YES | . | 0 | 0 |
| 25 | `0x14023d1c7` | 319 | 90 | 8 | `0x38` | 2 | YES | . | 0 | 0 |
| 26 | `0x14023d306` | 718 | 168 | 8 | `0x28` | 1 | YES | . | 0 | 0 |
| 27 | `0x14023d5d4` | 856 | 200 | 8 | `0x28` | 2 | YES | . | 0 | 0 |
| 28 | `0x14023d92c` | 751 | 165 | 8 | `0x28` | 2 | YES | . | 0 | 0 |
| 29 | `0x14023dc1b` | 251 | 66 | 4 | `0x28` | 2 | YES | . | 0 | 0 |
| 30 | `0x14023e1ff` | 2093 | 433 | 8 | `0x228` | 12 | YES | . | 0 | 0 |
| 31 | `0x140240628` | 1814 | 396 | 8 | `0x288` | 3 | YES | . | 0 | 0 |
| 32 | `0x140240d3e` | 1419 | 293 | 7 | `0x60` | 9 | YES | . | 0 | 0 |
| 33 | `0x1402415c8` | 446 | 109 | 8 | `0x28` | 1 | YES | . | 0 | 1 |
| 34 | `0x140241786` | 970 | 192 | 6 | `0x138` | 1 | YES | . | 0 | 0 |
| 35 | `0x140241b50` | 838 | 176 | 8 | `0x1a8` | 1 | YES | . | 0 | 0 |
| 36 | `0x140241e96` | 840 | 181 | 8 | `0x1b8` | 1 | YES | . | 0 | 0 |
| 37 | `0x14024453e` | 1262 | 292 | 8 | `0xb8` | 3 | YES | . | 0 | 0 |
| 38 | `0x140244a2c` | 2588 | 559 | 8 | `0x98` | 8 | YES | . | 0 | 0 |
| 39 | `0x140245448` | 5962 | 1190 | 8 | `0x198` | 1 | YES | . | 0 | 0 |
| 40 | `0x140246b92` | 485 | 114 | 6 | `0x28` | 1 | YES | . | 0 | 0 |
| 41 | `0x140247066` | 203 | 57 | 4 | `0x28` | 1 | YES | . | 0 | 0 |

## 4. Common wrapper signature

- fmix64 M1 constant `0xff51afd7ed558ccd` used by: **41/41** wrappers (100.0%).
- fmix64 M2 constant `0xc4ceb9fe1a85ec53` used by: **0/41** wrappers.

### 4.1 Frame-size distribution (`sub rsp, N`)

| frame_size | #wrappers |
|---:|---:|
| `0x20` | 2 |
| `0x28` | 15 |
| `0x30` | 2 |
| `0x38` | 7 |
| `0x60` | 1 |
| `0x78` | 1 |
| `0x98` | 2 |
| `0xb8` | 2 |
| `0xc8` | 1 |
| `0x138` | 1 |
| `0x178` | 1 |
| `0x198` | 1 |
| `0x1a8` | 1 |
| `0x1b8` | 1 |
| `0x228` | 1 |
| `0x288` | 1 |
| `0x2a0` | 1 |

### 4.2 Prologue push-count (saved reg count)

| push_count | #wrappers |
|---:|---:|
| 0 | 1 |
| 2 | 3 |
| 3 | 1 |
| 4 | 7 |
| 6 | 2 |
| 7 | 5 |
| 8 | 22 |

### 4.3 Per-wrapper table-2 reference count

| table-2 refs | #wrappers |
|---:|---:|
| 1 | 18 |
| 2 | 7 |
| 3 | 7 |
| 4 | 1 |
| 5 | 3 |
| 8 | 1 |
| 9 | 2 |
| 12 | 1 |
| 17 | 1 |

## 5. Cross-references

- Table-2 callers that ARE themselves in the 161-LONG VMP set: **0**
- Table-2 callers that ARE themselves VMP handler-starts (prefix `49 8b 04 24`): **0**
- Table-2 callers that ARE in the global fmix64-wrapper registry (Stage 43): **41** (expected all, since the wrapper set was built from the same scan).

- Populated entry VALUES that are in-image addresses: **0**
- Populated entry VALUES that equal a fmix64 API-wrapper function begin: **0**
- Populated entry VALUES that equal a 161-LONG VMP handler: **0**
- Populated entry VALUES that equal a VMP handler-start: **0**

## 6. Inferred role

fmix64 name-hash / seed constant table consumed by fmix64-style API-name resolvers (MinaMeow-style). Entries are 64-bit scrambled constants (plausibly fmix64 outputs or pre-hashed name-table keys).

Rationale:

- `208` of `208` qwords (100.0%) are NOT in-image pointers — they are opaque 64-bit values.
- `0` qwords in the region equal a pdata function-begin address.
- `0` entry VALUES match a known fmix64 API-wrapper begin.
- `0` entry VALUES match a 161-LONG VMP handler VA.
- `0` entry VALUES match a VMP handler-start (`mov rax, [r12]`).
- `41/41` wrappers load the fmix64 M1 constant `0xff51afd7ed558ccd` locally.

Candidate semantic classes considered and the evidence for each:

| hypothesis | evidence | verdict |
|---|---|---|
| Protocol handler (code-pointer) dispatch | in-image fraction 0.0%, pdata-fn matches 0 | REJECTED |
| Detection-category router | same in-image fraction required | REJECTED |
| Crypto primitive pointer / crypto S-box | pattern should be either small-integer consts (0..255) or fixed-pattern constants — 64-bit random-looking values do not match standard crypto S-box layouts (AES/SHA). | REJECTED (values are 64-bit, not the 8/32-bit tables typical of crypto S-boxes) |
| Oodle codec entry points | would be in-image code pointers | REJECTED |
| fmix64 name-hash/seed constant pool (MinaMeow-style) | 100.0% non-ptr 64-bit opaque values, fmix64 M1 used by 41/41 referencing wrappers | SUPPORTED |
