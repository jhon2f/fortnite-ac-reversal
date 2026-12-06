# driver Dispatcher Tables - Top Clusters

Total .text matches: 943
Total clusters (>=2): 58

## Top-10 cluster sizes

| rank | span | entries |
|---:|---|---:|
| 1 | `0x1402471c0..0x140247ac6` | 38 |
| 2 | `0x140247b90..0x140248148` | 23 |
| 3 | `0x140008de5..0x140008f71` | 13 |
| 4 | `0x140012e40..0x14001311e` | 8 |
| 5 | `0x1401716af..0x1401718e2` | 8 |
| 6 | `0x140005c2f..0x140005e3f` | 6 |
| 7 | `0x1400b77c3..0x1400b783e` | 5 |
| 8 | `0x140165b9d..0x140165c6b` | 4 |
| 9 | `0x140167526..0x1401675e6` | 4 |
| 10 | `0x14014cfad..0x14014d09f` | 3 |

## Top cluster byte-decoded: `0x1402471c0..0x140247ac6` (38 dispatchers)

| # | VA | jmp -> | subtype | setup head |
|---:|---|---|---|---|
| 1 | `0x1402471c0` | `0x14040b046` | - | `jmp 0x14040b046 ; mov rax, qword ptr [r12 + 0x40] ; mov rcx, qword ptr [r12 + 0xa0]` |
| 2 | `0x140247236` | `0x1403d48ee` | - | `jmp 0x1403d48ee ; mov rax, qword ptr [r12] ; movabs rcx, 0xe63c8706e765bead` |
| 3 | `0x14024728e` | `0x140457a13` | - | `jmp 0x140457a13 ; mov eax, 0x42a292 ; add rax, qword ptr [r12 + 0xb8]` |
| 4 | `0x1402472bd` | `0x14047007a` | `0x-c8` | `jmp 0x14047007a ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff38` |
| 5 | `0x1402472f5` | `0x140457df8` | - | `jmp 0x140457df8 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 6 | `0x140247328` | `0x14043e316` | `0x-98` | `jmp 0x14043e316 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff68` |
| 7 | `0x140247368` | `0x14038e82d` | - | `jmp 0x14038e82d ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 8 | `0x1402473c3` | `0x1403a8366` | `0x-168` | `jmp 0x1403a8366 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xfffffffffffffe98` |
| 9 | `0x1402473f8` | `0x140472821` | - | `jmp 0x140472821 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 10 | `0x140247424` | `0x140392b74` | - | `jmp 0x140392b74 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 11 | `0x140247495` | `0x140421a38` | - | `jmp 0x140421a38 ; mov rax, qword ptr [r12 + 0xa0] ; mov ecx, 0x421c56` |
| 12 | `0x1402474c4` | `0x1403a0e02` | - | `jmp 0x1403a0e02 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 13 | `0x1402474f0` | `0x14042cd98` | `0x-188` | `jmp 0x14042cd98 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xfffffffffffffe78` |
| 14 | `0x140247526` | `0x14046b8c5` | - | `jmp 0x14046b8c5 ; mov rax, qword ptr [r12] ; movabs rcx, 0xf6233183390535be` |
| 15 | `0x140247575` | `0x140469a4d` | - | `jmp 0x140469a4d ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 16 | `0x1402475a1` | `0x1403c211c` | - | `jmp 0x1403c211c ; mov rax, qword ptr [r12] ; movabs rcx, 0xe891c696882d595` |
| 17 | `0x1402475e7` | `0x140409be0` | `0x-78` | `jmp 0x140409be0 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff88` |
| 18 | `0x14024761e` | `0x1403ab1e6` | - | `jmp 0x1403ab1e6 ; mov rax, qword ptr [r12] ; movabs rcx, 0x7ddab8c81c27debc` |
| 19 | `0x140247665` | `0x1403fac0c` | `0x-118` | `jmp 0x1403fac0c ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xfffffffffffffee8` |
| 20 | `0x1402476a0` | `0x1404764b2` | - | `jmp 0x1404764b2 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0x118], rax` |
| 21 | `0x1402476d8` | `0x14039f2cf` | - | `jmp 0x14039f2cf ; mov rax, qword ptr [r12 + 0x48] ; mov rcx, qword ptr [r12 + 0xa0]` |
| 22 | `0x140247713` | `0x1403c7ada` | - | `jmp 0x1403c7ada ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0x80], rax` |
| 23 | `0x140247751` | `0x14049dcbd` | - | `jmp 0x14049dcbd ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 24 | `0x140247780` | `0x1403bf221` | - | `jmp 0x1403bf221 ; mov rax, qword ptr [r12] ; movabs rcx, 0x9b2523b65207e046` |
| 25 | `0x1402477ce` | `0x140410118` | `0x-208` | `jmp 0x140410118 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xfffffffffffffdf8` |
| 26 | `0x140247800` | `0x140420107` | `0x-5c8` | `jmp 0x140420107 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xfffffffffffffa38` |
| 27 | `0x140247830` | `0x1404108b3` | - | `jmp 0x1404108b3 ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0x80], rax` |
| 28 | `0x14024785c` | `0x1403f5138` | - | `jmp 0x1403f5138 ; mov rax, qword ptr [r12] ; movabs rcx, 0x94c8e3457e999528` |
| 29 | `0x1402478b0` | `0x140490ecd` | - | `jmp 0x140490ecd ; mov rax, qword ptr [r12 + 0x190] ; mov qword ptr [r12 + 0xf8], rax` |
| 30 | `0x1402478dc` | `0x14042b90c` | - | `jmp 0x14042b90c ; mov rax, qword ptr [r12 + 0x80] ; mov ecx, eax` |
| 31 | `0x140247916` | `0x140398454` | `0x-d8` | `jmp 0x140398454 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffff28` |
| 32 | `0x140247952` | `0x14039ead2` | - | `jmp 0x14039ead2 ; mov rax, qword ptr [r12 + 0x40] ; movabs rcx, 0xc21c72ec7667682f` |
| 33 | `0x14024798a` | `0x14045463c` | - | `jmp 0x14045463c ; mov rax, qword ptr [r12 + 0xa0] ; mov ecx, 0x42046a` |
| 34 | `0x1402479c0` | `0x1403a4372` | `0x-48` | `jmp 0x1403a4372 ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffffb8` |
| 35 | `0x1402479f5` | `0x1403e1514` | - | `jmp 0x1403e1514 ; mov rax, qword ptr [r12 + 0xa0] ; mov rcx, qword ptr [r12 + 0xb8]` |
| 36 | `0x140247a38` | `0x1404729cb` | - | `jmp 0x1404729cb ; mov rax, qword ptr [r12 + 0xa0] ; xorps xmm0, xmm0` |
| 37 | `0x140247a79` | `0x140487ecf` | - | `jmp 0x140487ecf ; mov rax, qword ptr [r12] ; movabs rcx, 0xb63691708cc5a016` |
| 38 | `0x140247ac6` | `0x1403fe17e` | `0x-30` | `jmp 0x1403fe17e ; mov rax, qword ptr [r12 + 0xb8] ; mov qword ptr [r12 + 0x190], 0xffffffffffffffd0` |

## Top-cluster jmp-target distribution

| region | count |
|---|---:|
| `0x140300000..0x1403fffff` | 17 |
| `0x140400000..0x1404fffff` | 21 |

