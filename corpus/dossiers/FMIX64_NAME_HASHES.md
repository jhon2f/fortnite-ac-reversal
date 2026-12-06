# EAC Driver — MurmurHash3 fmix64 API-Name Hash Dump

Generated: 2026-11-23 13:13:47

Every byte-literal copy of MurmurHash3 fmix64 M1 (`0xff51afd7ed558ccd`) in the driver's executable sections, plus the nearest `movabs reg, imm64` loaded within the ~96 bytes prior.  **Those imm64 values are the pre-hashed API names the driver is resolving** — if you brute-force hash every ntoskrnl/fltmgr export name through MurmurHash3 fmix64 with EAC's seed, each hit will map to one of these imm64 values.

## Summary

- **M1 (0xff51afd7ed558ccd) byte-literal occurrences**: 1,176
- **M2 (0xc4ceb9fe1a85ec53) byte-literal occurrences**: 0
- **Unique imm64 name-hash candidates**: 1,059

## Top-50 most-frequent name-hashes

These imm64 values are loaded most often into `rax`/`rcx` right before the fmix64 mix — they're the API names the driver resolves most frequently.

| rank | imm64 hash | occurrences |
|---:|---|---:|
| 1 | `0x0000ffffffffffff` | 17 |
| 2 | `0xa38d58e4a5270bb9` | 2 |
| 3 | `0x5c5834b745528d21` | 2 |
| 4 | `0x5a2d748305b8f764` | 2 |
| 5 | `0xde37d76e251011ec` | 2 |
| 6 | `0x08266e79a7b37da5` | 1 |
| 7 | `0x343ffb45761e5c82` | 1 |
| 8 | `0x5577c5699174d19f` | 1 |
| 9 | `0x3e44fa7be3e961ca` | 1 |
| 10 | `0xfc1657a726460b34` | 1 |
| 11 | `0xfbffb8c8ccf6eb8f` | 1 |
| 12 | `0xcf460b50df86d0f9` | 1 |
| 13 | `0x16f40de581d7a029` | 1 |
| 14 | `0xb5184b21807dc306` | 1 |
| 15 | `0x237316bdcf16f466` | 1 |
| 16 | `0x5d075fbd01ca0e30` | 1 |
| 17 | `0xbd0787c0b81b522b` | 1 |
| 18 | `0xbacb265b638547a3` | 1 |
| 19 | `0x38eee1401af6837b` | 1 |
| 20 | `0xcccedf2ae65a7eb0` | 1 |
| 21 | `0x44df8774eeb2151e` | 1 |
| 22 | `0x05ca6c8e8c721cdc` | 1 |
| 23 | `0x39e43b382dc1cebf` | 1 |
| 24 | `0xba043e2e0f619b90` | 1 |
| 25 | `0x092953dd2a0ea5e6` | 1 |
| 26 | `0x61753751bb0bb7aa` | 1 |
| 27 | `0xc21c72ec7667682f` | 1 |
| 28 | `0xca1197509585d3e6` | 1 |
| 29 | `0x3cd3912d58ab3d5c` | 1 |
| 30 | `0xfbc1790e23002d07` | 1 |
| 31 | `0xef1fd7b5f3316cc1` | 1 |
| 32 | `0x0cf1bf53ad75f205` | 1 |
| 33 | `0xd989454a4fd14cb8` | 1 |
| 34 | `0xcaab35e4170a506e` | 1 |
| 35 | `0xdb568081f2678cf8` | 1 |
| 36 | `0x8868ce2d8b3b10e5` | 1 |
| 37 | `0x716144b5f2efe44c` | 1 |
| 38 | `0x29566264f84224b5` | 1 |
| 39 | `0x5a0674709d04a2e5` | 1 |
| 40 | `0x893453185f816d07` | 1 |
| 41 | `0xd3c01500adee82c4` | 1 |
| 42 | `0x925d6b63ffb2ed75` | 1 |
| 43 | `0x59b47d5929fb33b8` | 1 |
| 44 | `0x27b72369566edc1e` | 1 |
| 45 | `0x62c927c0b0c683e5` | 1 |
| 46 | `0x5b93fe75c1b746db` | 1 |
| 47 | `0xa4a40a2bdb919772` | 1 |
| 48 | `0x6cdeda716842a76d` | 1 |
| 49 | `0x76d7bd1c1442848c` | 1 |
| 50 | `0x590511836ec0ebae` | 1 |

## First 100 call sites — detailed

| # | fmix64 site VA | nearest prior imm64 loads (candidate pre-hashed names) |
|---:|---|---|
| 1 | `0x14000aab3` | `0x08266e79a7b37da5` |
| 2 | `0x14000b5bb` | `0x343ffb45761e5c82`, `0x5577c5699174d19f`, `0x3e44fa7be3e961ca` |
| 3 | `0x14000b687` | _(no prior imm64 in window)_ |
| 4 | `0x14000babe` | `0xfc1657a726460b34`, `0xfbffb8c8ccf6eb8f`, `0xcf460b50df86d0f9` |
| 5 | `0x14000bb31` | `0x16f40de581d7a029`, `0xb5184b21807dc306`, `0x237316bdcf16f466` |
| 6 | `0x14000bbdc` | _(no prior imm64 in window)_ |
| 7 | `0x14000eaf4` | `0x5d075fbd01ca0e30`, `0xa38d58e4a5270bb9` |
| 8 | `0x14000ecb7` | `0xa38d58e4a5270bb9` |
| 9 | `0x14000eed3` | _(no prior imm64 in window)_ |
| 10 | `0x14000f264` | `0xbd0787c0b81b522b`, `0xbacb265b638547a3`, `0x38eee1401af6837b` |
| 11 | `0x14000f31f` | _(no prior imm64 in window)_ |
| 12 | `0x14000f5e8` | `0xcccedf2ae65a7eb0` |
| 13 | `0x14000f6a3` | _(no prior imm64 in window)_ |
| 14 | `0x14000f9e7` | _(no prior imm64 in window)_ |
| 15 | `0x14000fb94` | `0x44df8774eeb2151e`, `0x05ca6c8e8c721cdc` |
| 16 | `0x14000fc4f` | _(no prior imm64 in window)_ |
| 17 | `0x14000fcfe` | `0x39e43b382dc1cebf`, `0xba043e2e0f619b90`, `0x092953dd2a0ea5e6` |
| 18 | `0x1400126b8` | `0x61753751bb0bb7aa`, `0xc21c72ec7667682f` |
| 19 | `0x1400132ed` | `0xca1197509585d3e6`, `0x3cd3912d58ab3d5c` |
| 20 | `0x140013506` | `0xef1fd7b5f3316cc1`, `0x0cf1bf53ad75f205`, `0x0000ffffffffffff` |
| 21 | `0x1400152b8` | _(no prior imm64 in window)_ |
| 22 | `0x1400153ee` | `0xd989454a4fd14cb8` |
| 23 | `0x140015ef2` | _(no prior imm64 in window)_ |
| 24 | `0x140015fad` | _(no prior imm64 in window)_ |
| 25 | `0x14001604b` | `0xcaab35e4170a506e`, `0xdb568081f2678cf8`, `0x8868ce2d8b3b10e5` |
| 26 | `0x140016107` | _(no prior imm64 in window)_ |
| 27 | `0x1400165ae` | `0x716144b5f2efe44c` |
| 28 | `0x140016e46` | `0x29566264f84224b5`, `0x5a0674709d04a2e5`, `0x893453185f816d07` |
| 29 | `0x1400170a9` | _(no prior imm64 in window)_ |
| 30 | `0x140017efc` | `0xd3c01500adee82c4` |
| 31 | `0x1400181d7` | _(no prior imm64 in window)_ |
| 32 | `0x140018344` | _(no prior imm64 in window)_ |
| 33 | `0x1400193cc` | `0x925d6b63ffb2ed75` |
| 34 | `0x140019d83` | `0x59b47d5929fb33b8`, `0x27b72369566edc1e` |
| 35 | `0x14001a392` | `0x62c927c0b0c683e5` |
| 36 | `0x14001a9f1` | `0x5b93fe75c1b746db`, `0xa4a40a2bdb919772` |
| 37 | `0x14001ac35` | _(no prior imm64 in window)_ |
| 38 | `0x14001afbb` | `0x6cdeda716842a76d` |
| 39 | `0x14001b1a9` | `0x76d7bd1c1442848c` |
| 40 | `0x14001c61b` | _(no prior imm64 in window)_ |
| 41 | `0x14001c8cf` | _(no prior imm64 in window)_ |
| 42 | `0x14001cb4c` | `0x590511836ec0ebae`, `0x4f7222f9ddbcdf16`, `0x29b1358d8d8261fa` |
| 43 | `0x14001cc96` | `0x37ac053c109cacac`, `0x15a9e2786ad389e9`, `0x966001dc8cd012e6` |
| 44 | `0x14001cf55` | _(no prior imm64 in window)_ |
| 45 | `0x14001da09` | _(no prior imm64 in window)_ |
| 46 | `0x14001dc69` | _(no prior imm64 in window)_ |
| 47 | `0x14001e4bb` | `0x06e060638309e8c8`, `0x75af993e080fe834` |
| 48 | `0x14001f2a4` | `0xbd95b8186581a082`, `0xda5beeda5931536f`, `0x839e6b813c1f68ca` |
| 49 | `0x14001f6d9` | `0x826e1524b12d2ad6`, `0xfe2c1d820ec6fd3a`, `0x70595de27cdc1b49` |
| 50 | `0x14001fe78` | _(no prior imm64 in window)_ |
| 51 | `0x140022132` | `0x2043b9bd249a8c4c`, `0xcc4ad21710006d0a`, `0x957790ad3db4af97` |
| 52 | `0x14002224a` | `0x64c8db8cf256e1c1`, `0xb70b18b194b509e5`, `0x66f2ba699e66ebc0` |
| 53 | `0x140022305` | _(no prior imm64 in window)_ |
| 54 | `0x140022699` | _(no prior imm64 in window)_ |
| 55 | `0x140022985` | `0x7c7fbdc6e6e02f9c`, `0x484bae4e5ffc781a` |
| 56 | `0x140022a41` | _(no prior imm64 in window)_ |
| 57 | `0x140022ae3` | `0x7da6f395bd5b15a9`, `0x135948747137a740` |
| 58 | `0x140022dcd` | _(no prior imm64 in window)_ |
| 59 | `0x140022e89` | _(no prior imm64 in window)_ |
| 60 | `0x140022f1f` | `0xccad207a54049d4c`, `0xd17fa8b06451e54b`, `0x85c34b309837f171` |
| 61 | `0x140023095` | `0x384342a792c6a9f6`, `0x62ee59d526dc1b26`, `0x99dbc8ebf7c2e9bd` |
| 62 | `0x1400231cc` | _(no prior imm64 in window)_ |
| 63 | `0x1400232d6` | _(no prior imm64 in window)_ |
| 64 | `0x14002359d` | `0xe2a39e64feabaffc` |
| 65 | `0x140023669` | _(no prior imm64 in window)_ |
| 66 | `0x140023707` | `0xf03c161f920774c7`, `0x0b43d01defa977d4` |
| 67 | `0x140023bec` | `0x9347bb885494d8dd`, `0x928f816ffe590a10`, `0x729dc0cd709b2f53` |
| 68 | `0x140023ca7` | _(no prior imm64 in window)_ |
| 69 | `0x140023d45` | `0xe4a1431a3055724c`, `0x8c4f637347b69f7e`, `0x21093628ef1311a5` |
| 70 | `0x140023e01` | _(no prior imm64 in window)_ |
| 71 | `0x140023e9f` | `0xd1a63508266f9653`, `0x8429a265ba125b3e` |
| 72 | `0x1400243a0` | `0xd92351dc5d7fdd04`, `0xb690016ee935dd21`, `0xfc0d627496fdd4db` |
| 73 | `0x14002451f` | _(no prior imm64 in window)_ |
| 74 | `0x14002463a` | `0x18000a853a3f0d23` |
| 75 | `0x140024c1c` | `0x25a3d0ed89fc957f`, `0x7032dc25864d5981`, `0xe66a9d2c23881d5d` |
| 76 | `0x140024e59` | _(no prior imm64 in window)_ |
| 77 | `0x140025547` | _(no prior imm64 in window)_ |
| 78 | `0x140025613` | _(no prior imm64 in window)_ |
| 79 | `0x1400256b1` | _(no prior imm64 in window)_ |
| 80 | `0x14002576d` | _(no prior imm64 in window)_ |
| 81 | `0x14002582e` | `0x497059b3a5f8b360`, `0x0000ffffffffffff` |
| 82 | `0x140025c05` | `0x5280a7d583105379`, `0x9b442d6b98245c3c` |
| 83 | `0x140025cc1` | _(no prior imm64 in window)_ |
| 84 | `0x140025d60` | `0x8fa24b91a6ba61a5`, `0x3bcc354ce9fc737c` |
| 85 | `0x140025fa8` | `0x70719e38821216df`, `0x7daeb83cab1916d9`, `0x5946939064297fa9` |
| 86 | `0x140026063` | _(no prior imm64 in window)_ |
| 87 | `0x1400263fb` | _(no prior imm64 in window)_ |
| 88 | `0x140026a3c` | `0xae0b4a243e6fdc5d`, `0xa7cfbdbbda490501`, `0x0000ffffffffffff` |
| 89 | `0x140026dd2` | _(no prior imm64 in window)_ |
| 90 | `0x140026e8d` | _(no prior imm64 in window)_ |
| 91 | `0x140026f2b` | `0x86f0c741f7d68961`, `0xe4b2983fb5d6cb72` |
| 92 | `0x14002a3e4` | _(no prior imm64 in window)_ |
| 93 | `0x14002a506` | `0x0e2d08bc0de2f1fb`, `0xccb27d35ca911916` |
| 94 | `0x14002a6de` | `0xa5d8d7654aec62b6` |
| 95 | `0x14002a8d4` | _(no prior imm64 in window)_ |
| 96 | `0x14002aa4c` | `0xe1d32327ebdabc22` |
| 97 | `0x14002acd9` | _(no prior imm64 in window)_ |
| 98 | `0x14002cb48` | _(no prior imm64 in window)_ |
| 99 | `0x14002ce23` | _(no prior imm64 in window)_ |
| 100 | `0x14002cf5a` | _(no prior imm64 in window)_ |

_(…+1076 more sites; see full dump below)_

Full dump of all 1,176 sites: `FMIX64_NAME_HASHES.txt`

