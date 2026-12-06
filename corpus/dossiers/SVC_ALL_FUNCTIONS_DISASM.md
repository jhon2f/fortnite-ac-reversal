# svc.exe - all functions byte-identified + disassembled

Function boundaries identified via int3-padding detection in .text section.

## Summary

- Functions detected: 1341
- Total instructions disassembled: 181,731
- Mean function size: 135 insns

## Size distribution

- Min: 1 insns
- Max: 1975 insns
- Median: 59 insns

## Top 50 largest functions

| VA | Insns | Size (B) | Last insn | Top mnems |
|---|---|---|---|---|
| `0x434e00` | 1975 | 5000 | `je 0x4361b4` | mov:782, pop:521, ret:131, cmp:88, push:61, test:61, setne:44, call:42 |
| `0x4a6bd0` | 1915 | 5000 | `mov ebp, esp` | mov:477, push:321, pop:154, call:140, je:86, test:81, jne:80, cmp:78,  |
| `0x48b3b2` | 1865 | 5000 | `lea edx, [esi + 0x448]` | mov:560, push:232, je:122, jmp:99, cmp:91, test:78, pop:74, lea:73, ca |
| `0x49c250` | 1749 | 4409 | `ret ` | mov:482, push:264, cmp:123, call:108, pop:107, je:72, lea:67, jmp:59,  |
| `0x4a7fa0` | 1713 | 4444 | `ret ` | mov:438, push:277, pop:153, call:122, test:84, cmp:65, je:65, add:58,  |
| `0x48d9b0` | 1667 | 5000 | `mov eax, dword ptr [ebp - 0x920]` | mov:519, push:161, cmp:107, xor:97, add:70, je:67, lea:67, pop:55, tes |
| `0x475aa0` | 1663 | 5000 | `push eax` | mov:541, push:188, call:180, cmp:153, jne:85, lea:84, je:60, test:59,  |
| `0x489240` | 1614 | 4290 | `ret ` | mov:468, push:236, cmp:109, je:97, jmp:90, jne:79, test:60, pop:57, ca |
| `0x4a9c20` | 1544 | 5000 | `test edi, edi` | mov:380, push:213, cmp:97, lea:88, pop:72, je:71, xor:67, test:62, cal |
| `0x455b30` | 1493 | 5000 | `call 0x45c620` | mov:335, push:294, call:139, test:121, add:104, je:92, cmp:88, jne:85, |
| `0x498254` | 1419 | 3901 | `call 0x4926cb` | mov:335, cmp:151, push:144, add:70, jmp:67, jb:65, lea:60, test:59, je |
| `0x44fc90` | 1370 | 3921 | `jae 0x450c15` | mov:434, call:152, cmp:148, push:145, jne:93, lea:63, je:62, test:60,  |
| `0x462a20` | 1351 | 3443 | `call 0x460153` | mov:294, jne:187, test:145, xor:97, add:97, cmp:97, call:51, lea:51, j |
| `0x48a307` | 1341 | 3666 | `ret ` | mov:421, push:157, cmp:98, je:85, jmp:76, jne:61, pop:59, lea:48, call |
| `0x458450` | 1335 | 5000 | `add esp, 0xc` | mov:263, push:257, cmp:137, call:113, add:110, jne:94, je:83, pop:60,  |
| `0x4101c0` | 1260 | 5000 | `call 0x44c724` | mov:587, lea:130, cmp:121, sub:72, jb:71, call:66, add:54, jae:35, mov |
| `0x4639c0` | 1260 | 4545 | `ret ` | mov:332, push:276, call:138, pop:88, add:77, cmp:63, je:55, lea:54, te |
| `0x43a9a0` | 1193 | 3652 | `mov dh, 0x43` | push:271, mov:216, call:121, add:108, cmp:65, je:62, test:58, jmp:57,  |
| `0x493ab0` | 1166 | 2825 | `ret ` | push:264, mov:234, pop:122, call:84, test:63, je:57, add:46, jne:46, c |
| `0x4961b0` | 1115 | 3224 | `ret ` | mov:333, push:136, cmp:85, call:68, pop:62, jmp:61, je:59, jne:42, tes |
| `0x43b910` | 1109 | 3688 | `inc ebx` | mov:249, push:146, call:104, test:97, add:83, jne:78, je:75, cmp:74, j |
| `0x47f680` | 1092 | 3649 | `ret ` | mov:322, push:252, call:168, add:68, lea:49, test:47, je:36, jne:32, j |
| `0x402c90` | 1084 | 4116 | `ret ` | mov:249, push:103, add:89, test:79, lea:75, cmp:68, call:57, je:55, jb |
| `0x425570` | 1057 | 5000 | `mov edi, ecx` | mov:511, lea:140, call:68, cmp:49, movups:35, sub:34, jb:24, test:21,  |
| `0x418a30` | 1034 | 4023 | `ret ` | mov:369, lea:92, cmp:77, add:73, call:67, movups:62, sub:53, jb:42, pu |
| `0x4abd50` | 975 | 2765 | `call 0x495efa` | mov:217, push:169, call:70, je:66, cmp:56, pop:55, test:42, and:42, jn |
| `0x47c5e0` | 949 | 2409 | `je 0x47cf65` | mov:255, push:132, cmp:88, call:65, pop:50, je:46, jne:42, test:38, jm |
| `0x4991a0` | 947 | 2414 | `ret ` | mov:225, push:141, pop:119, call:100, cmp:37, ret:35, test:33, je:33,  |
| `0x40b930` | 930 | 4242 | `ret ` | mov:656, xor:52, push:40, add:31, lea:24, movups:19, cmp:16, call:15,  |
| `0x44b8c0` | 918 | 3412 | `inc esp` | mov:297, push:72, test:70, je:66, call:51, cmp:50, inc:38, add:35, jmp |
| `0x45f450` | 916 | 3100 | `inc dword ptr [ebp]` | mov:215, push:175, pop:84, call:83, add:73, cmp:46, je:42, test:34, xo |
| `0x468da0` | 897 | 2869 | `ret ` | mov:291, push:125, call:116, add:57, test:55, je:44, pop:43, lea:41, j |
| `0x4246f0` | 878 | 3268 | `ret ` | mov:227, push:136, call:78, add:68, lea:67, cmp:47, movups:38, sub:32, |
| `0x403cb0` | 858 | 3239 | `ret ` | mov:178, test:87, push:74, je:63, add:58, cmp:52, lea:49, call:41, jne |
| `0x496e60` | 835 | 2076 | `ret ` | push:172, mov:164, call:74, pop:67, test:42, je:35, lea:35, cmp:34, xo |
| `0x495963` | 812 | 2032 | `ret ` | mov:198, push:168, pop:79, call:74, test:41, je:27, ret:25, xor:24, jn |
| `0x49e00f` | 808 | 2252 | `call 0x49914e` | push:173, mov:146, cmp:75, call:63, je:57, pop:47, test:45, jne:35, ad |
| `0x49a5d0` | 793 | 2202 | `ret ` | mov:220, push:143, pop:50, call:44, cmp:43, add:29, jne:27, jmp:23, je |
| `0x41b100` | 759 | 2669 | `ret ` | mov:181, push:100, add:95, cmp:68, lea:60, call:55, jb:37, sub:32, jae |
| `0x4a5530` | 758 | 1881 | `ret 4` | mov:154, push:143, pop:56, call:50, cmp:40, jne:39, add:36, test:35, x |
| `0x431f50` | 747 | 2584 | `call 0x44c771` | mov:201, push:114, add:62, call:59, cmp:48, lea:41, jb:25, sub:24, tes |
| `0x49f5f0` | 747 | 2059 | `ret ` | push:233, mov:112, call:99, pop:47, ret:44, test:42, jne:35, je:27, jm |
| `0x45e2c0` | 742 | 2746 | `ret ` | push:171, mov:163, call:77, add:65, cmp:40, test:39, je:34, jne:32, po |
| `0x497a80` | 700 | 1999 | `ret ` | mov:211, push:126, call:37, cmp:36, lea:32, je:25, pop:25, add:25, tes |
| `0x4a4160` | 690 | 1782 | `ret ` | push:121, mov:118, pop:70, je:58, call:53, test:52, cmp:36, jne:27, le |
| `0x4a3490` | 686 | 1766 | `ret ` | push:193, mov:135, call:72, lea:59, pop:45, je:29, cmp:28, or:27, jne: |
| `0x42acb0` | 676 | 2452 | `ret ` | mov:168, push:79, add:55, call:54, cmp:54, lea:39, jmp:32, je:21, sub: |
| `0x431180` | 658 | 2209 | `call 0x495efa` | push:140, mov:126, call:72, add:50, cmp:42, lea:42, je:25, test:23, mo |
| `0x481200` | 651 | 1989 | `ret ` | push:190, mov:100, call:81, add:67, test:42, je:40, lea:36, cmp:22, po |
| `0x443d00` | 642 | 2129 | `ret ` | mov:133, test:73, jne:70, push:69, cmp:60, je:56, add:43, call:30, jmp |
