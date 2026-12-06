# BDLL SSN XOR-Signature Clusters -> Nt* API Candidates

Stage 35 - For each of the 94 XOR-constant signature groups (from Stage 21 constant-folding over the 237 BDLL syscall sites), we pick a representative site, Capstone-disassemble `0x40` bytes backward from the `syscall` instruction, extract the Windows-kernel-ABI calling-convention fingerprint (which of r10/rdx/r8/r9 are loaded, stack-arg slot count, memcpy/zeroing/RIP-relative-load markers), and rank the top-3 most-likely Nt* APIs by a fit score.

- Image: `EasyAntiCheat_EOS.dll` (AMD64, VMP, ImageBase `0x180000000`)
- Signature groups: **94**
- Groups with a non-zero candidate match: **83**
- Unique top-candidate APIs: **6**
- Largest group: **129 sites**
- Most common top candidate: **`NtRaiseException`**

## Per-Group Table

| # | sites | xor_signature | repr_site | arg_regs | #reg | #stk | memcpy | xor_r10 | top-3 candidates (score) |
|---:|---:|---|---|---|---:|---:|:---:|:---:|---|
| 0 | 129 | `<none>` | `0x18001916b` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(11.8) / NtWaitForSingleObject(11.8) / NtContinue(9.8) |
| 1 | 1 | `0x66e9d20b__0xcc0c3bcd` | `0x1800272f7` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 2 | 1 | `0x9a54a8bd__0xc13e8e7d__0xc183ecff` | `0x180027410` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 3 | 1 | `0xbc59c081__0xc13e8e7d__0xc183ecff` | `0x180027578` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 4 | 1 | `0x53224cc1` | `0x18003bb0d` | `r10,rdx` | 2 | 1 |   |   | NtContinue(11.5) / NtDelayExecution(11.5) / NtGetContextThread(11.5) |
| 5 | 1 | `0x53224cc1__0xe1050f5c` | `0x18003bb15` | `r10,rdx` | 2 | 1 |   |   | NtContinue(11.5) / NtDelayExecution(11.5) / NtGetContextThread(11.5) |
| 6 | 2 | `0x3687cb5f__0x49c08da6` | `0x1800438c9` | `r10,rdx` | 2 | 1 |   |   | NtContinue(11.5) / NtDelayExecution(11.5) / NtGetContextThread(11.5) |
| 7 | 1 | `0x42ea42c0__0x891753f7__0xa504b313` | `0x180043ede` | `r9` | 1 | 7 |   |   | NtClose(8.0) / NtContinue(6.0) / NtDelayExecution(6.0) |
| 8 | 1 | `0x4e48459f__0x73c3b79f__0x7dfae2c4` | `0x1800441fa` | `r9` | 1 | 7 |   |   | NtClose(8.0) / NtContinue(6.0) / NtDelayExecution(6.0) |
| 9 | 1 | `0x1aa03be2__0xfb87fe21` | `0x1800443da` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 10 | 1 | `0x3b3b8163` | `0x180074cba` | `-` | 0 | 0 |   |   | NtClose(7.8) / NtContinue(5.8) / NtDelayExecution(5.8) |
| 11 | 2 | `0x150c62b5__0x432d5944` | `0x18008dde6` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 12 | 1 | `0x730c11e5__0xb6c8fba9` | `0x18008e649` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 13 | 4 | `0xfa2598__0x2bc54cb8__0x74ee48ae` | `0x18008e768` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 14 | 2 | `0xfa2598__0x2bc54cb8` | `0x18008f219` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 15 | 1 | `0xfa2598__0x2bc54cb8__0x9acd2ddd` | `0x18008f334` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 16 | 1 | `0xfa2598__0xd11a168__0x2bc54cb8` | `0x18008f44f` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 17 | 1 | `0xfa2598__0x2bc54cb8__0x5db8f000` | `0x18008fa31` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 18 | 1 | `0x62c759d__0x1543e399__0x8d425107__0x...` | `0x1800cca6f` | `r10,rdx,r8,r9` | 4 | 2 |   |   | NtAllocateVirtualMemory(12.1) / NtOpenFile(12.1) / NtQueryVirtualMemory(12.1) |
| 19 | 1 | `0x3aa408cb__0x7e929cae__0xc4208ddf` | `0x1800cd4b4` | `r10,rdx,r9` | 3 | 2 | Y |   | NtContinue(8.6) / NtDelayExecution(8.6) / NtGetContextThread(8.6) |
| 20 | 1 | `0x56a453e9__0x723eb66c` | `0x1800f47b2` | `r10,rdx,r8,r9` | 4 | 3 |   |   | NtAllocateVirtualMemory(11.2) / NtOpenFile(11.2) / NtQueryVirtualMemory(11.2) |
| 21 | 1 | `0x49bfb6d5` | `0x180126bad` | `r10,rdx,r8,r9` | 4 | 0 |   |   | NtFreeVirtualMemory(12.1) / NtOpenProcess(12.1) / NtOpenThread(12.1) |
| 22 | 1 | `0x50961737__0xc75c9d37` | `0x180177d15` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 23 | 1 | `0x588159a__0xd2714141` | `0x18019770a` | `r10,rdx` | 2 | 1 |   |   | NtContinue(11.5) / NtDelayExecution(11.5) / NtGetContextThread(11.5) |
| 24 | 1 | `0x3daa1c21__0x691e17ab` | `0x1801979b3` | `r10,rdx,r8,r9` | 4 | 0 |   |   | NtFreeVirtualMemory(12.1) / NtOpenProcess(12.1) / NtOpenThread(12.1) |
| 25 | 1 | `0x3748a51f__0xce378d63__0xfc2163c5` | `0x180198c07` | `r10,r8,r9` | 3 | 1 |   |   | NtRaiseException(9.2) / NtWaitForSingleObject(9.2) / NtProtectVirtualMemory(7.8) |
| 26 | 1 | `0x327f758b__0x4d9d60e8` | `0x180198d75` | `r10,rdx` | 2 | 1 |   |   | NtContinue(11.5) / NtDelayExecution(11.5) / NtGetContextThread(11.5) |
| 27 | 1 | `0xa7786651__0xde8229f1` | `0x180199367` | `-` | 0 | 6 |   |   | NtClose(6.0) / NtContinue(4.0) / NtDelayExecution(4.0) |
| 28 | 1 | `0x73f33535` | `0x18019941f` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 29 | 1 | `0x7774cc47__0xa693de84__0xb32a8a81` | `0x1801999a1` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.2) / NtWaitForSingleObject(11.2) / NtContinue(9.2) |
| 30 | 1 | `0x2a1d07ec__0x53a63343__0x6e8e8109` | `0x180199c61` | `-` | 0 | 7 |   |   | NtClose(6.0) / NtContinue(4.0) / NtDelayExecution(4.0) |
| 31 | 1 | `0x1e318572__0xc3a6c1a5__0xe134a059__0...` | `0x180199f86` | `r10,r8` | 2 | 0 |   |   | NtClose(10.1) / NtContinue(10.1) / NtDelayExecution(10.1) |
| 32 | 1 | `0x1eadc4ea__0x817dbb53__0xcffb8f13` | `0x18019a4e0` | `r10,rdx,r8` | 3 | 2 |   |   | NtRaiseException(10.6) / NtWaitForSingleObject(10.6) / NtContinue(8.6) |
| 33 | 1 | `0x1eadc4ea` | `0x18019a5ab` | `r10,r8` | 2 | 2 |   |   | NtClose(8.6) / NtContinue(8.6) / NtDelayExecution(8.6) |
| 34 | 1 | `0x1e318572__0x7c16db68__0xcffb8f13` | `0x18019a653` | `r10,r8,r9` | 3 | 1 |   |   | NtRaiseException(9.2) / NtWaitForSingleObject(9.2) / NtProtectVirtualMemory(7.8) |
| 35 | 1 | `0x682fd360__0x8cccdce6__0xd23d49d5` | `0x18019a9f7` | `r10,rdx,r8,r9` | 4 | 0 | Y |   | NtFreeVirtualMemory(11.8) / NtOpenProcess(11.8) / NtOpenThread(11.8) |
| 36 | 2 | `0x682fd360__0x8cccdce6__0xb06fff28` | `0x18019ab61` | `r10,rdx,r8,r9` | 4 | 0 |   |   | NtFreeVirtualMemory(11.8) / NtOpenProcess(11.8) / NtOpenThread(11.8) |
| 37 | 1 | `0x5b20b0f2__0xf8fd2a11` | `0x18019adde` | `r10,rdx,r8,r9` | 4 | 1 |   |   | NtProtectVirtualMemory(12.1) / NtQueryInformationProcess(12.1) / NtQueryInformationThread(12.1) |
| 38 | 1 | `0xe67562d__0x5f2dd2d8__0xb3d413dd` | `0x18019b031` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 39 | 1 | `0x58495e0d__0x76ab2ee8__0x859bc6df` | `0x18019b620` | `r10,rdx,r9` | 3 | 2 |   |   | NtContinue(8.6) / NtDelayExecution(8.6) / NtGetContextThread(8.6) |
| 40 | 1 | `0x432baf39__0x5fc1114e__0x6a6d7b3a` | `0x18019b959` | `r10,r8,r9` | 3 | 1 |   |   | NtRaiseException(9.2) / NtWaitForSingleObject(9.2) / NtProtectVirtualMemory(7.8) |
| 41 | 1 | `0x65054b5c__0x84c25c65__0xe99bf72f` | `0x18019bca8` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.5) / NtWaitForSingleObject(11.5) / NtContinue(9.5) |
| 42 | 1 | `0x2ad47027__0x65054b5c__0x9f800761` | `0x18019bedb` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.5) / NtWaitForSingleObject(11.5) / NtContinue(9.5) |
| 43 | 1 | `0x449b7a93__0xbe075d23` | `0x18019c106` | `rdx,r8,r9` | 3 | 5 |   |   | NtRaiseException(8.0) / NtWaitForSingleObject(8.0) / NtDeviceIoControlFile(7.2) |
| 44 | 1 | `0xbe075d23` | `0x18019c1af` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 45 | 1 | `0xee05535__0x6db5c3a4__0xc9a57dd3` | `0x18019c4fd` | `r10,rdx,r8` | 3 | 1 | Y |   | NtRaiseException(11.5) / NtWaitForSingleObject(11.5) / NtContinue(9.5) |
| 46 | 1 | `0x3b7851ef__0xa132c109__0xd17cf974` | `0x18019c6cc` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.5) / NtWaitForSingleObject(11.5) / NtContinue(9.5) |
| 47 | 1 | `0x31f8f8e__0x61268ff` | `0x18019ccaa` | `rdx,r8,r9` | 3 | 7 |   |   | NtRaiseException(8.0) / NtWaitForSingleObject(8.0) / NtCreateFile(7.8) |
| 48 | 1 | `0x2b330549__0x2b73a48f` | `0x18019d01d` | `r10,rdx,r8,r9` | 4 | 3 |   |   | NtAllocateVirtualMemory(11.5) / NtOpenFile(11.5) / NtQueryVirtualMemory(11.5) |
| 49 | 1 | `0x9a50ddeb__0xc043be60` | `0x18019d2bd` | `r10,rdx,r9` | 3 | 6 |   |   | NtContinue(8.0) / NtDelayExecution(8.0) / NtGetContextThread(8.0) |
| 50 | 1 | `0x9a3b4985__0xdba80b36` | `0x18019d441` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 51 | 1 | `0x9a3b4985` | `0x18019d5e3` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 52 | 1 | `0x3fc2d501__0x9bc715ac` | `0x18019d81d` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 53 | 1 | `0x1f8a5931__0x5438289f__0x8aed6b61__0...` | `0x18019d98d` | `r10,r8` | 2 | 1 |   |   | NtClose(9.2) / NtContinue(9.2) / NtDelayExecution(9.2) |
| 54 | 1 | `0xc5e04__0x187e130d__0x5b58b1d7` | `0x18019db10` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 55 | 1 | `0x10cbfa79__0x6755654b__0xf9f87a41` | `0x18019e488` | `r10,rdx,r8,r9` | 4 | 2 |   |   | NtAllocateVirtualMemory(11.8) / NtOpenFile(11.8) / NtQueryVirtualMemory(11.8) |
| 56 | 1 | `0x64e0b39e__0xc819b75d` | `0x18019ed4f` | `-` | 0 | 7 |   |   | NtClose(6.0) / NtContinue(4.0) / NtDelayExecution(4.0) |
| 57 | 1 | `0x4e64ccd5__0xa2d9af34` | `0x18019f321` | `r10,r8` | 2 | 0 |   |   | NtClose(10.1) / NtContinue(10.1) / NtDelayExecution(10.1) |
| 58 | 1 | `0xb5d64339__0xb680305a` | `0x1801a1fad` | `r10,rdx,r8` | 3 | 0 |   | Y | NtRaiseException(12.1) / NtWaitForSingleObject(11.6) / NtContinue(10.1) |
| 59 | 1 | `0x3b973e65__0x6811f592__0xafe5aa26` | `0x1801a216c` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.5) / NtWaitForSingleObject(11.5) / NtContinue(9.5) |
| 60 | 1 | `0x75be2da9__0x8353cd6f__0xc737d5c4` | `0x1801a24c1` | `r10,rdx,r8,r9` | 4 | 2 |   |   | NtAllocateVirtualMemory(12.1) / NtOpenFile(12.1) / NtQueryVirtualMemory(12.1) |
| 61 | 1 | `0xc4b0e45__0xd1248b53__0xdffe9460` | `0x1801a27f5` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(11.8) / NtWaitForSingleObject(11.8) / NtContinue(9.8) |
| 62 | 1 | `0x7e84dedc__0xd6513ac3` | `0x1801a2c3f` | `r10,rdx,r8,r9` | 4 | 2 |   |   | NtAllocateVirtualMemory(11.8) / NtOpenFile(11.8) / NtQueryVirtualMemory(11.8) |
| 63 | 1 | `0x7e84dedc` | `0x1801a2e36` | `r10,rdx,r8,r9` | 4 | 1 |   |   | NtProtectVirtualMemory(12.1) / NtQueryInformationProcess(12.1) / NtQueryInformationThread(12.1) |
| 64 | 1 | `0x11eec6fd__0x17c61c9d` | `0x1801a31b3` | `r10,rdx,r8,r9` | 4 | 2 |   |   | NtAllocateVirtualMemory(11.8) / NtOpenFile(11.8) / NtQueryVirtualMemory(11.8) |
| 65 | 1 | `0x42378fcc__0x780609b7` | `0x1801a34db` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 66 | 1 | `0x1cc32ddd__0x9189da1a` | `0x1801a362f` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 67 | 1 | `0xd6__0x9d92c41c__0xa10c3c0e__0xb6c17...` | `0x1801ab3fe` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 68 | 1 | `0x7a055fc8__0x9fab3136` | `0x1801ab8e3` | `r10,rdx` | 2 | 0 |   |   | NtContinue(12.1) / NtDelayExecution(12.1) / NtGetContextThread(12.1) |
| 69 | 1 | `0x7a055fc8__0x807ac53a__0x9fab3136` | `0x1801ab98c` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 70 | 1 | `0x9088e8b__0x377238f9__0x41cbea46__0x...` | `0x1801aba20` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 71 | 1 | `0x6044608a__0xb47865fd` | `0x1801abb5a` | `r10,r8` | 2 | 0 |   | Y | NtContinue(10.1) / NtDelayExecution(10.1) / NtGetContextThread(10.1) |
| 72 | 1 | `0x182466b3__0xb13496c1` | `0x1801ac06d` | `r10,r8` | 2 | 0 |   |   | NtClose(10.1) / NtContinue(10.1) / NtDelayExecution(10.1) |
| 73 | 1 | `0x3__0x970e46ee__0xe0dbb8cf` | `0x1801bb42b` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 74 | 1 | `0x7c759977__0x80f77c71` | `0x1801bce06` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 75 | 1 | `0x15118ead__0x273cfb19` | `0x1801cf3df` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 76 | 1 | `0x4f5584b9__0x568682b7` | `0x1801dbf3d` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 77 | 1 | `0x2b7e075__0xb53a2679__0xed9b7c03` | `0x1801f7187` | `r10,r8,r9` | 3 | 1 |   |   | NtRaiseException(9.5) / NtWaitForSingleObject(9.5) / NtProtectVirtualMemory(8.1) |
| 78 | 5 | `0x794f783__0x16a35115` | `0x180212b90` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 79 | 1 | `0x28a28dc4__0x345ef96f__0x8fb43db0` | `0x18021338d` | `r10,rdx,r8` | 3 | 1 |   |   | NtRaiseException(11.2) / NtWaitForSingleObject(11.2) / NtContinue(9.2) |
| 80 | 2 | `0x48be8221__0x4f9b4e38` | `0x180217932` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 81 | 1 | `0x6504cb0f__0x7e271d65` | `0x180223651` | `r10,rdx,r8` | 3 | 0 |   |   | NtRaiseException(12.1) / NtWaitForSingleObject(12.1) / NtContinue(10.1) |
| 82 | 3 | `0x1` | `0x180240ff0` | `r10,rdx,r8,r9` | 4 | 0 |   |   | NtFreeVirtualMemory(11.8) / NtOpenProcess(11.8) / NtOpenThread(11.8) |
| 83 | 1 | `0x68` | - | - | - | - | - | - | - |
| 84 | 1 | `0x4736e901__0x479ae901__0x47e5e901__0...` | - | - | - | - | - | - | - |
| 85 | 1 | `0x56__0x88` | - | - | - | - | - | - | - |
| 86 | 1 | `0x1860d9d5` | - | - | - | - | - | - | - |
| 87 | 1 | `0x863a20ac` | - | - | - | - | - | - | - |
| 88 | 1 | `0xf` | - | - | - | - | - | - | - |
| 89 | 1 | `0xe62af28b` | - | - | - | - | - | - | - |
| 90 | 1 | `0x8b56d37` | - | - | - | - | - | - | - |
| 91 | 1 | `0xf19456f` | - | - | - | - | - | - | - |
| 92 | 1 | `0x3b` | - | - | - | - | - | - | - |
| 93 | 1 | `0x30e0beeb__0x460f3c27__0x58be7aa7__0...` | - | - | - | - | - | - | - |

## Capability Summary (by top candidate per group)

| Nt* API | groups | capability |
|---|---:|---|
| `NtRaiseException` | 39 | exception dispatch |
| `NtContinue` | 19 | context resume |
| `NtClose` | 11 | handle close |
| `NtAllocateVirtualMemory` | 7 | memory allocation |
| `NtFreeVirtualMemory` | 5 | memory free |
| `NtProtectVirtualMemory` | 2 | memory permission change (shellcode staging) |

## Representative Disassembly Snippets

Showing the last up-to-12 insns preceding each representative `syscall` for the 20 largest groups.

### group `<none>`  (129 sites)

- representative site: `0x18001916b`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtRaiseException`  (score 11.80)
  - `NtWaitForSingleObject`  (score 11.80)
  - `NtContinue`  (score 9.80)

```
    shr r13, cl
    mov rdi, rdx
    xor r13, r8
    imul r13, rax
    xor r13, rbx
    movabs rax, 0x212a4d240e22fee9
    imul rax, r13
    movabs r14, 0x50f21640993cbc9
    xor r14, rax
    mov rcx, rdx
    xor edx, edx
    mov r8, r14
    syscall
```

### group `0x794f783__0x16a35115`  (5 sites)

- representative site: `0x180212b90`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    ror byte ptr [rsi], 0
    sub r8, rax
    mov rcx, rdi
    call r8
    imul ecx, r13d, 0xbe8c0797
    xor ecx, 0x794f783
    imul ecx, ebx
    imul eax, r13d, 0x9bd3372c
    xor eax, ecx
    xor eax, 0x16a35115
    mov r10, 0xffffffffffffffff
    mov edx, esi
    syscall
```

### group `0xfa2598__0x2bc54cb8__0x74ee48ae`  (4 sites)

- representative site: `0x18008e768`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtContinue`  (score 12.10)
  - `NtDelayExecution`  (score 12.10)
  - `NtGetContextThread`  (score 12.10)

```
    and al, 0x68
    mov rcx, rsi
    mov rdx, qword ptr [rsp + 0x38]
    call rax
    imul ecx, r14d, 0xcc74c649
    xor ecx, 0xfa2598
    imul ecx, ebx
    imul eax, r14d, 0xa1b6ff0b
    xor eax, ecx
    xor eax, 0x2bc54cb8
    mov r10, 0xffffffffffffffff
    mov edx, edi
    syscall
```

### group `0x1`  (3 sites)

- representative site: `0x180240ff0`
- arg regs: `['r10', 'rdx', 'r8', 'r9']`  reg#=4  stk#=0  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtFreeVirtualMemory`  (score 11.80)
  - `NtOpenProcess`  (score 11.80)
  - `NtOpenThread`  (score 11.80)

```
    shr ecx, 0x10
    mov byte ptr [rdi + 2], cl
    lea rax, [rdx + r13]
    jmp 0x180241004
    mov rcx, qword ptr [rsp + 0xc8]
    mov r8d, 0x810
    mov rdx, qword ptr [rsp + 0xc0]
    call 0x180291f30
    mov r9, rbx
    mov r8, rsi
    mov rdx, r12
    mov rcx, rdi
    syscall
```

### group `0x3687cb5f__0x49c08da6`  (2 sites)

- representative site: `0x1800438c9`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=1  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtContinue`  (score 11.50)
  - `NtDelayExecution`  (score 11.50)
  - `NtGetContextThread`  (score 11.50)

```
    sub rax, r13
    mov rcx, qword ptr [rsp + 0x40]
    mov rdx, r15
    call rax
    imul ecx, edi, 0xc61eedbd
    xor ecx, 0x49c08da6
    imul ecx, ebp
    imul eax, edi, 0x10e5bc74
    xor eax, ecx
    xor eax, 0x3687cb5f
    lea rdx, [rsp + 0x2c]
    mov r10, qword ptr [rsp + 0x48]
    syscall
```

### group `0x150c62b5__0x432d5944`  (2 sites)

- representative site: `0x18008dde6`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov rax, qword ptr [rip + 0x26a6c2]
    sub rax, qword ptr [rsp + 0x68]
    mov rcx, rdi
    mov rdx, qword ptr [rsp + 0x38]
    call rax
    imul ecx, r14d, 0xe454bf63
    xor ecx, 0x432d5944
    imul ecx, ebx
    imul eax, r14d, 0xa492cefa
    xor eax, ecx
    xor eax, 0x150c62b5
    mov r10, rsi
    syscall
```

### group `0xfa2598__0x2bc54cb8`  (2 sites)

- representative site: `0x18008f219`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov r8, qword ptr [rip + 0x26928f]
    sub r8, rax
    mov rcx, rbx
    call r8
    imul ecx, r14d, 0xcc74c649
    xor ecx, 0xfa2598
    imul ecx, esi
    imul eax, r14d, 0xa1b6ff0b
    xor eax, ecx
    xor eax, 0x2bc54cb8
    mov r10, 0xffffffffffffffff
    mov edx, edi
    syscall
```

### group `0x682fd360__0x8cccdce6__0xb06fff28`  (2 sites)

- representative site: `0x18019ab61`
- arg regs: `['r10', 'rdx', 'r8', 'r9']`  reg#=4  stk#=0  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtFreeVirtualMemory`  (score 11.80)
  - `NtOpenProcess`  (score 11.80)
  - `NtOpenThread`  (score 11.80)

```
    mov word ptr [rdi + rcx - 0x51], es
    out 0x44, al
    imul edi, edi, 0xadd97457
    xor r12d, r15d
    xor r12d, 0x682fd360
    imul r13d, edi, 0x4cec47b0
    xor r13d, 0xb06fff28
    mov eax, r12d
    mov r10, 0xfffffffffffffffe
    mov edx, r13d
    mov r8, r14
    mov r9d, ebp
    syscall
```

### group `0x48be8221__0x4f9b4e38`  (2 sites)

- representative site: `0x180217932`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov r8, qword ptr [rip + 0xe73e6]
    sub r8, rax
    mov rcx, r15
    call r8
    imul ecx, r14d, 0xc9317416
    xor ecx, 0x48be8221
    imul ecx, ebx
    imul eax, r14d, 0xfadca76d
    xor eax, ecx
    xor eax, 0x4f9b4e38
    mov r10, 0xffffffffffffffff
    mov edx, esi
    syscall
```

### group `0x66e9d20b__0xcc0c3bcd`  (1 sites)

- representative site: `0x1800272f7`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov rdx, qword ptr [rdi]
    mov r8, qword ptr [rsp + 0x40]
    call qword ptr [rsp + 0x70]
    mov ebp, eax
    mov rcx, r15
    mov rdx, qword ptr [rsp + 0x48]
    call rbx
    imul ebp, dword ptr [rsp + 0x38]
    xor ebp, dword ptr [rsp + 0x34]
    mov eax, ebp
    mov r10, r14
    xor edx, edx
    syscall
```

### group `0x9a54a8bd__0xc13e8e7d__0xc183ecff`  (1 sites)

- representative site: `0x180027410`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtContinue`  (score 12.10)
  - `NtDelayExecution`  (score 12.10)
  - `NtGetContextThread`  (score 12.10)

```
    sub rax, qword ptr [rsp + 0x60]
    mov rcx, r14
    mov rdx, qword ptr [rsp + 0x48]
    call rax
    imul ecx, esi, 0xc2957e66
    xor ecx, 0xc183ecff
    imul ecx, ebx
    imul eax, esi, 0x978a3752
    xor eax, ecx
    xor eax, 0xc13e8e7d
    mov r10, 0xffffffffffffffff
    mov edx, ebp
    syscall
```

### group `0xbc59c081__0xc13e8e7d__0xc183ecff`  (1 sites)

- representative site: `0x180027578`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtContinue`  (score 12.10)
  - `NtDelayExecution`  (score 12.10)
  - `NtGetContextThread`  (score 12.10)

```
    mov rax, qword ptr [rip + 0x2cf38e]
    sub rax, rcx
    mov rcx, r14
    call rax
    imul ecx, esi, 0xc2957e66
    xor ecx, 0xc183ecff
    imul ecx, ebx
    imul eax, esi, 0x978a3752
    xor eax, ecx
    xor eax, 0xc13e8e7d
    mov r10, 0xffffffffffffffff
    mov edx, r15d
    syscall
```

### group `0x53224cc1`  (1 sites)

- representative site: `0x18003bb0d`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=1  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtContinue`  (score 11.50)
  - `NtDelayExecution`  (score 11.50)
  - `NtGetContextThread`  (score 11.50)

```
    mov qword ptr [rsp + 0x20], r15
    sub rax, r15
    mov rcx, qword ptr [rsp + 0x28]
    mov rdx, rbx
    call rax
    imul ecx, r12d, 0x9da01b0c
    xor ecx, 0x53224cc1
    imul ecx, ebp
    imul eax, r12d, 0x9ff548e6
    xor eax, ecx
    xor eax, 0xe1050f5c
    mov r10, qword ptr [rsp + 0x30]
    syscall
```

### group `0x53224cc1__0xe1050f5c`  (1 sites)

- representative site: `0x18003bb15`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=1  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtContinue`  (score 11.50)
  - `NtDelayExecution`  (score 11.50)
  - `NtGetContextThread`  (score 11.50)

```
    mov qword ptr [rsp + 0x20], r15
    sub rax, r15
    mov rcx, qword ptr [rsp + 0x28]
    mov rdx, rbx
    call rax
    imul ecx, r12d, 0x9da01b0c
    xor ecx, 0x53224cc1
    imul ecx, ebp
    imul eax, r12d, 0x9ff548e6
    xor eax, ecx
    xor eax, 0xe1050f5c
    mov r10, qword ptr [rsp + 0x30]
    syscall
```

### group `0x42ea42c0__0x891753f7__0xa504b313`  (1 sites)

- representative site: `0x180043ede`
- arg regs: `['r9']`  reg#=1  stk#=7  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtClose`  (score 8.00)
  - `NtContinue`  (score 6.00)
  - `NtDelayExecution`  (score 6.00)

```
    xor eax, eax
    mov r9, 0xffffffffffffffff
    sub rsp, 0x60
    mov qword ptr [rsp + 0x28], r13
    mov qword ptr [rsp + 0x30], r14
    mov qword ptr [rsp + 0x38], r15
    mov qword ptr [rsp + 0x40], 0
    mov qword ptr [rsp + 0x48], 0
    mov qword ptr [rsp + 0x50], 0
    mov qword ptr [rsp + 0x58], 0
    syscall
```

### group `0x4e48459f__0x73c3b79f__0x7dfae2c4`  (1 sites)

- representative site: `0x1800441fa`
- arg regs: `['r9']`  reg#=1  stk#=7  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtClose`  (score 8.00)
  - `NtContinue`  (score 6.00)
  - `NtDelayExecution`  (score 6.00)

```
    xor eax, eax
    mov r9, 0xffffffffffffffff
    sub rsp, 0x60
    mov qword ptr [rsp + 0x28], r13
    mov qword ptr [rsp + 0x30], rbx
    mov qword ptr [rsp + 0x38], r12
    mov qword ptr [rsp + 0x40], 0
    mov qword ptr [rsp + 0x48], 0
    mov qword ptr [rsp + 0x50], 0
    mov qword ptr [rsp + 0x58], 0
    syscall
```

### group `0x1aa03be2__0xfb87fe21`  (1 sites)

- representative site: `0x1800443da`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=1
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov r8, qword ptr [rip + 0x2b2cce]
    sub r8, rax
    mov rcx, rdi
    call r8
    imul ecx, r14d, 0xfb20a437
    xor ecx, 0xfb87fe21
    imul ecx, ebx
    imul eax, r14d, 0x206232df
    xor eax, ecx
    xor eax, 0x1aa03be2
    mov r10, 0xfffffffffffffffe
    xor edx, edx
    syscall
```

### group `0x3b3b8163`  (1 sites)

- representative site: `0x180074cba`
- arg regs: `[]`  reg#=0  stk#=0  mov_r10_rcx=False  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtClose`  (score 7.80)
  - `NtContinue`  (score 5.80)
  - `NtDelayExecution`  (score 5.80)

```
    test dword ptr [rbp + 0xf], ecx
    scasd eax, dword ptr [rdi]
    syscall
```

### group `0x730c11e5__0xb6c8fba9`  (1 sites)

- representative site: `0x18008e649`
- arg regs: `['r10', 'rdx', 'r8']`  reg#=3  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtRaiseException`  (score 12.10)
  - `NtWaitForSingleObject`  (score 12.10)
  - `NtContinue`  (score 10.10)

```
    mov rdx, qword ptr [r12]
    mov r8, qword ptr [rsp + 0x50]
    call qword ptr [rsp + 0x90]
    mov ebx, eax
    mov rcx, rdi
    mov rdx, qword ptr [rsp + 0x38]
    call r14
    imul ebx, dword ptr [rsp + 0xa8]
    xor ebx, dword ptr [rsp + 0x98]
    mov eax, ebx
    mov r10, rsi
    xor edx, edx
    syscall
```

### group `0xfa2598__0x2bc54cb8__0x9acd2ddd`  (1 sites)

- representative site: `0x18008f334`
- arg regs: `['r10', 'rdx']`  reg#=2  stk#=0  mov_r10_rcx=True  xor_r10=False  rip_loads=0
- top-3 candidates:
  - `NtContinue`  (score 12.10)
  - `NtDelayExecution`  (score 12.10)
  - `NtGetContextThread`  (score 12.10)

```
    and al, 0x68
    mov rcx, rsi
    mov rdx, qword ptr [rsp + 0x38]
    call rax
    imul ecx, r14d, 0xcc74c649
    xor ecx, 0xfa2598
    imul ecx, ebx
    imul eax, r14d, 0xa1b6ff0b
    xor eax, ecx
    xor eax, 0x2bc54cb8
    mov r10, 0xffffffffffffffff
    mov edx, edi
    syscall
```

## Caveats

- VMP syscall gadgets routinely interleave junk insns, indirect reg->reg movs through scratch regs, and mutate the 4-register ABI prep across non-adjacent basic blocks. A `0x40`-byte backward window captures the *last* prep stanza only; registers set further back than that are invisible and inflate the apparent count for `NtClose`/`NtTerminateProcess`.
- The group keyed `<none>` holds 129 sites whose XOR constants were either elided by constant folding (pure symbolic ops) or hidden behind reg-reg xors. Those sites get a representative fingerprint too, but the XOR signature itself is not discriminating.
- Scores are a *fit heuristic*, not a proof. Use the top-3 as a shortlist; confirm against the kernel-side SSN table once the per-group SSN is recovered (Stage 36+).
