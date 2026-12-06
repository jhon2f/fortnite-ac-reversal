# svc.exe — ALL 1,341 functions manual-style interpretations

Each function: byte-verified disassembly + IAT call enumeration + semantic verdict.


## `0x401110` (33 insns, 103B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'sub': 3, 'add': 3, 'push': 2, 'cmp': 2}

## `0x401180` (76 insns, 253B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!FreeLibrary
- **Top mnemonics**: {'mov': 19, 'push': 17, 'call': 9, 'add': 7, 'pop': 4}

## `0x401280` (160 insns, 508B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 52, 'call': 20, 'mov': 19, 'je': 17, 'test': 14}

## `0x401500` (462 insns, 1796B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 90, 'cmp': 43, 'movdqu': 36, 'push': 35, 'add': 30}

## `0x401c10` (19 insns, 41B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 4, 'test': 2, 'je': 2, 'pop': 2}

## `0x401c40` (9 insns, 20B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 1, 'imul': 1, 'test': 1, 'cmove': 1}

## `0x401c60` (36 insns, 121B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 7, 'je': 3, 'call': 3, 'pop': 3}

## `0x401ce0` (43 insns, 116B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 15, 'mov': 7, 'call': 5, 'add': 4, 'pop': 4}

## `0x401d60` (45 insns, 117B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 8, 'add': 5, 'call': 5, 'je': 3}

## `0x401de0` (38 insns, 99B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 5, 'call': 5, 'add': 4, 'je': 3}

## `0x401e50` (45 insns, 130B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 6, 'call': 6, 'add': 5, 'je': 4}

## `0x401ee0` (39 insns, 101B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 5, 'call': 5, 'add': 4, 'je': 3}

## `0x401f50` (153 insns, 419B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 53, 'call': 19, 'mov': 18, 'je': 17, 'add': 16}

## `0x402100` (619 insns, 2116B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 201, 'push': 135, 'call': 64, 'add': 55, 'je': 40}

## `0x402950` (116 insns, 360B)
- **Verdict**: MEMORY — invokes 7 API calls (memory dominant)
- **Calls**: kernel32!LoadLibraryA, kernel32!GetProcAddress, kernel32!GetProcAddress, kernel32!GetProcAddress, kernel32!GlobalFree
- **Top mnemonics**: {'mov': 29, 'push': 25, 'call': 13, 'cmp': 9, 'je': 9}

## `0x402ac0` (47 insns, 139B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x402b50` (72 insns, 201B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 19, 'push': 10, 'call': 5, 'add': 5, 'movups': 4}

## `0x402c20` (36 insns, 107B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 13, 'push': 3, 'cmp': 3, 'add': 3, 'pop': 3}

## `0x402c90` (1084 insns, 4116B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 249, 'push': 103, 'add': 89, 'test': 79, 'lea': 75}

## `0x403cb0` (858 insns, 3239B)
- **Verdict**: MEMORY — invokes 2 API calls (memory dominant)
- **Calls**: kernel32!GlobalFree, kernel32!GlobalFree
- **Top mnemonics**: {'mov': 178, 'test': 87, 'push': 74, 'je': 63, 'add': 58}

## `0x404960` (37 insns, 115B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 13, 'add': 4, 'push': 3, 'cmp': 3, 'pop': 3}

## `0x4049e0` (78 insns, 218B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 22, 'push': 14, 'call': 7, 'add': 7, 'pop': 4}

## `0x404ac0` (230 insns, 676B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 71, 'cmp': 27, 'push': 23, 'add': 18, 'lea': 13}

## `0x404d70` (91 insns, 262B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 31, 'push': 13, 'add': 9, 'call': 7, 'cmp': 5}

## `0x404e80` (98 insns, 275B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 37, 'push': 13, 'add': 9, 'call': 7, 'cmp': 5}

## `0x404fa0` (57 insns, 179B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'cmp': 6, 'add': 5, 'jb': 4, 'push': 3}

## `0x405060` (231 insns, 756B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 75, 'push': 24, 'call': 17, 'add': 16, 'lea': 14}

## `0x405360` (80 insns, 226B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 24, 'push': 13, 'call': 6, 'add': 6, 'cmp': 4}

## `0x405450` (4 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1}

## `0x405460` (78 insns, 222B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 31, 'add': 7, 'call': 6, 'sub': 5, 'push': 4}

## `0x405540` (13 insns, 51B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 3, 'sub': 1, 'xor': 1, 'lea': 1}

## `0x405580` (19 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x4055c0` (19 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x405600` (18 insns, 52B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x405640` (9 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 2, 'mov': 2, 'add': 2, 'call': 1, 'pop': 1}

## `0x405660` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 6, 'pop': 3, 'call': 2, 'add': 2}

## `0x4056b0` (31 insns, 85B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 6, 'pop': 4, 'call': 3, 'cmp': 2}

## `0x405710` (57 insns, 180B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'cmp': 6, 'add': 5, 'jb': 4, 'push': 3}

## `0x4057d0` (8 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 2, 'mov': 2, 'call': 1, 'add': 1, 'pop': 1}

## `0x4057f0` (15 insns, 45B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 2, 'je': 2, 'call': 1, 'add': 1}

## `0x405820` (4 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1}

## `0x405830` (86 insns, 260B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 35, 'cmp': 7, 'call': 7, 'add': 5, 'push': 4}

## `0x405940` (76 insns, 231B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 19, 'push': 13, 'add': 8, 'call': 7, 'cmp': 6}

## `0x405a30` (429 insns, 1428B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 159, 'add': 40, 'push': 26, 'cmp': 24, 'call': 20}

## `0x405fd0` (46 insns, 125B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 13, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x406050` (235 insns, 772B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 77, 'push': 23, 'add': 18, 'call': 17, 'lea': 13}

## `0x406360` (80 insns, 276B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 32, 'cmp': 7, 'add': 5, 'movups': 5, 'push': 4}

## `0x406480` (297 insns, 1060B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 115, 'add': 24, 'movups': 19, 'movsd': 18, 'cmp': 16}

## `0x4068b0` (91 insns, 257B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 30, 'push': 12, 'add': 7, 'call': 7, 'cmp': 5}

## `0x4069c0` (4 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1}

## `0x4069d0` (120 insns, 357B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 42, 'push': 14, 'add': 12, 'cmp': 8, 'call': 8}

## `0x406b40` (190 insns, 518B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 54, 'push': 35, 'add': 23, 'call': 14, 'sub': 13}

## `0x406d50` (162 insns, 502B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 63, 'push': 18, 'cmp': 14, 'call': 7, 'add': 6}

## `0x406f50` (193 insns, 525B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (25 CMPs)
- **Top mnemonics**: {'mov': 107, 'cmp': 25, 'je': 17, 'jmp': 15, 'jne': 8}

## `0x407210` (351 insns, 1332B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 184, 'cmp': 32, 'sub': 20, 'jmp': 19, 'call': 14}

## `0x407750` (113 insns, 322B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 36, 'push': 14, 'add': 12, 'cmp': 8, 'call': 8}

## `0x4078b0` (101 insns, 324B)
- **Verdict**: MEMORY_MOVER — many mov operations (46 MOVs)
- **Top mnemonics**: {'mov': 46, 'jmp': 8, 'cmp': 7, 'add': 6, 'xor': 4}

## `0x407a00` (488 insns, 1884B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetSystemTimeAsFileTime
- **Top mnemonics**: {'push': 136, 'mov': 121, 'lea': 47, 'jne': 43, 'cmp': 38}

## `0x408160` (238 insns, 1053B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 101, 'movups': 33, 'cmp': 17, 'movsd': 14, 'add': 13}

## `0x408580` (139 insns, 520B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 61, 'cmp': 16, 'add': 13, 'jb': 10, 'sub': 9}

## `0x408790` (120 insns, 404B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 43, 'cmp': 11, 'add': 10, 'lea': 9, 'jb': 7}

## `0x408930` (151 insns, 392B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 44, 'push': 29, 'sub': 11, 'cmp': 9, 'lea': 9}

## `0x408ac0` (441 insns, 1404B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 181, 'push': 40, 'add': 31, 'lea': 28, 'cmp': 26}

## `0x409040` (587 insns, 2267B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!FreeLibrary, kernel32!FreeLibrary
- **Top mnemonics**: {'mov': 229, 'push': 69, 'call': 57, 'lea': 32, 'cmp': 20}

## `0x409920` (48 insns, 142B)
- **Verdict**: IO_OTHER — invokes 7 API calls (io_other dominant)
- **Calls**: kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!GetProcAddress
- **Top mnemonics**: {'push': 12, 'mov': 10, 'call': 7, 'test': 5, 'je': 5}

## `0x4099b0` (531 insns, 1716B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 223, 'push': 45, 'add': 40, 'cmp': 34, 'lea': 19}

## `0x40a070` (53 insns, 163B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 21, 'push': 4, 'cmp': 4, 'pop': 4, 'add': 3}

## `0x40a120` (71 insns, 164B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 14, 'add': 7, 'sub': 5, 'call': 4}

## `0x40a1d0` (36 insns, 78B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!FreeLibrary, kernel32!FreeLibrary
- **Top mnemonics**: {'push': 7, 'mov': 7, 'pop': 6, 'test': 4, 'je': 4}

## `0x40a220` (37 insns, 115B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'push': 3, 'cmp': 3, 'add': 3, 'pop': 3}

## `0x40a2a0` (507 insns, 1815B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!FreeLibrary, kernel32!FreeLibrary
- **Top mnemonics**: {'mov': 132, 'push': 59, 'add': 57, 'cmp': 42, 'lea': 39}

## `0x40a9c0` (555 insns, 1965B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 154, 'push': 55, 'cmp': 51, 'add': 48, 'lea': 37}

## `0x40b170` (38 insns, 71B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 9, 'push': 7, 'mov': 6, 'ret': 3, 'call': 2}

## `0x40b1c0` (57 insns, 181B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'cmp': 6, 'add': 5, 'jb': 4, 'push': 3}

## `0x40b280` (47 insns, 139B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x40b310` (129 insns, 404B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 48, 'push': 20, 'add': 10, 'call': 8, 'cmp': 6}

## `0x40b4b0` (93 insns, 298B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 36, 'cmp': 9, 'add': 7, 'call': 7, 'push': 4}

## `0x40b5e0` (104 insns, 283B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 27, 'push': 14, 'add': 13, 'sub': 8, 'call': 8}

## `0x40b700` (30 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'pop': 4, 'push': 3, 'movdqu': 2, 'pcmpeqb': 2}

## `0x40b760` (5 insns, 12B)
- **Verdict**: STUB — minimal helper (12B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x40b770` (5 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'xor': 1, 'pop': 1, 'ret': 1}

## `0x40b780` (65 insns, 204B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 27, 'push': 9, 'add': 6, 'sub': 4, 'call': 4}

## `0x40b850` (74 insns, 222B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 27, 'cmp': 8, 'add': 6, 'sub': 5, 'push': 4}

## `0x40b930` (930 insns, 4242B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 656, 'xor': 52, 'push': 40, 'add': 31, 'lea': 24}

## `0x40c9d0` (87 insns, 316B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 33, 'cmp': 7, 'add': 7, 'movsd': 6, 'lea': 6}

## `0x40cb10` (59 insns, 201B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'add': 7, 'cmp': 6, 'jb': 4, 'push': 3}

## `0x40cbe0` (100 insns, 299B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 34, 'push': 13, 'add': 11, 'call': 8, 'cmp': 7}

## `0x40cd10` (142 insns, 438B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 45, 'push': 20, 'add': 18, 'cmp': 11, 'call': 10}

## `0x40ced0` (75 insns, 246B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 27, 'cmp': 8, 'add': 7, 'sub': 5, 'push': 4}

## `0x40cfd0` (57 insns, 182B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'cmp': 6, 'add': 5, 'jb': 4, 'push': 3}

## `0x40d090` (10 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'sub': 2, 'sar': 1}

## `0x40d4b0` (53 insns, 174B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 21, 'sub': 5, 'add': 5, 'cmp': 4, 'call': 3}

## `0x40d5f0` (34 insns, 97B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!FindFirstFileW, kernel32!FindClose
- **Top mnemonics**: {'mov': 8, 'push': 5, 'xor': 4, 'call': 3, 'je': 2}

## `0x40d660` (29 insns, 69B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetFileAttributesW, kernel32!CreateDirectoryW
- **Top mnemonics**: {'mov': 7, 'push': 5, 'cmp': 3, 'jb': 2, 'call': 2}

## `0x40d6b0` (97 insns, 269B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!ExpandEnvironmentStringsW
- **Top mnemonics**: {'mov': 30, 'push': 13, 'cmp': 9, 'add': 6, 'pop': 6}

## `0x40d7c0` (37 insns, 113B)
- **Verdict**: FILE_IO — invokes 3 API calls (file_io dominant)
- **Calls**: kernel32!CreateFileW, kernel32!GetFileTime, kernel32!CloseHandle
- **Top mnemonics**: {'mov': 11, 'push': 8, 'call': 3, 'pop': 3, 'cmp': 2}

## `0x40d840` (124 insns, 436B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!FindFirstFileW, kernel32!FindClose
- **Top mnemonics**: {'mov': 30, 'push': 17, 'call': 9, 'add': 9, 'lea': 8}

## `0x40da00` (249 insns, 820B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (27 CMPs)
- **Top mnemonics**: {'mov': 70, 'cmp': 27, 'add': 19, 'push': 14, 'lea': 12}

## `0x40dd40` (201 insns, 697B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 63, 'add': 16, 'movups': 13, 'cmp': 12, 'je': 12}

## `0x40e000` (82 insns, 241B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 31, 'cmp': 8, 'add': 7, 'sub': 5, 'lea': 5}

## `0x40e100` (69 insns, 216B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'cmp': 7, 'add': 7, 'push': 4, 'pop': 4}

## `0x40e1f0` (50 insns, 178B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 7, 'pop': 5, 'add': 4, 'call': 3}

## `0x40e2b0` (20 insns, 68B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 6, 'add': 3, 'call': 2, 'pop': 2}

## `0x40e300` (10 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 2, 'pop': 2, 'add': 1, 'call': 1}

## `0x40e320` (5 insns, 12B)
- **Verdict**: STUB — minimal helper (12B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x40e380` (45 insns, 118B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 9, 'call': 5, 'xor': 4, 'pop': 4}

## `0x40e400` (181 insns, 612B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 57, 'push': 17, 'cmp': 17, 'lea': 14, 'add': 14}

## `0x40e670` (56 insns, 147B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 11, 'call': 6, 'xor': 4, 'pop': 4}

## `0x40e710` (104 insns, 324B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 32, 'push': 14, 'add': 9, 'cmp': 8, 'call': 8}

## `0x40e860` (54 insns, 150B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'xor': 7, 'push': 6, 'test': 4, 'cmp': 3}

## `0x40e900` (9 insns, 25B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 2, 'push': 1, 'mov': 1, 'cmp': 1, 'jne': 1}

## `0x40e950` (250 insns, 932B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 63, 'cmp': 18, 'movdqa': 13, 'pxor': 11, 'add': 11}

## `0x40ed00` (86 insns, 228B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 22, 'cmp': 11, 'push': 10, 'xor': 5, 'pop': 4}

## `0x40edf0` (90 insns, 238B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 23, 'push': 11, 'cmp': 11, 'add': 4, 'xor': 4}

## `0x40eee0` (27 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 6, 'call': 4, 'add': 3, 'pop': 2}

## `0x40ef40` (139 insns, 410B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 51, 'push': 14, 'cmp': 13, 'jmp': 6, 'xor': 6}

## `0x40f110` (22 insns, 50B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 6, 'mov': 5, 'pop': 3, 'xorps': 2, 'call': 2}

## `0x40f150` (105 insns, 378B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 42, 'push': 11, 'add': 11, 'pop': 8, 'call': 7}

## `0x40f2d0` (186 insns, 636B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 72, 'lea': 15, 'call': 15, 'cmp': 14, 'add': 13}

## `0x40f550` (104 insns, 356B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 30, 'push': 17, 'add': 12, 'call': 9, 'lea': 8}

## `0x40f6c0` (67 insns, 205B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 16, 'push': 9, 'cmp': 6, 'add': 6, 'call': 6}

## `0x40f790` (26 insns, 125B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'movups': 7, 'mov': 5, 'push': 3, 'movsd': 3, 'xorps': 2}

## `0x40f840` (59 insns, 154B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 8, 'xor': 4, 'call': 4, 'add': 4}

## `0x40f8e0` (332 insns, 1236B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 154, 'call': 26, 'sub': 23, 'cmp': 22, 'lea': 14}

## `0x40fdd0` (33 insns, 119B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'cmp': 3, 'add': 3, 'push': 2, 'sub': 2}

## `0x40fe50` (33 insns, 119B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'cmp': 3, 'add': 3, 'push': 2, 'sub': 2}

## `0x40fed0` (33 insns, 119B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'cmp': 3, 'add': 3, 'push': 2, 'sub': 2}

## `0x40ff50` (33 insns, 119B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'cmp': 3, 'add': 3, 'push': 2, 'sub': 2}

## `0x40ffd0` (150 insns, 489B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (19 CMPs)
- **Top mnemonics**: {'mov': 54, 'cmp': 19, 'push': 18, 'call': 11, 'jb': 7}

## `0x4101c0` (1260 insns, 5000B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 587, 'lea': 130, 'cmp': 121, 'sub': 72, 'jb': 71}

## `0x412740` (94 insns, 362B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 29, 'movups': 16, 'mov': 15, 'lea': 9, 'call': 8}

## `0x4128b0` (239 insns, 772B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 75, 'push': 29, 'add': 29, 'call': 18, 'lea': 12}

## `0x412bc0` (68 insns, 211B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 25, 'cmp': 7, 'add': 6, 'push': 4, 'sub': 4}

## `0x412ca0` (47 insns, 138B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x412d30` (296 insns, 1063B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 71, 'push': 40, 'lea': 37, 'add': 30, 'call': 28}

## `0x413160` (212 insns, 724B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 65, 'push': 24, 'cmp': 20, 'add': 19, 'call': 13}

## `0x413440` (199 insns, 962B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'movups': 77, 'cmp': 30, 'jmp': 23, 'mov': 17, 'je': 15}

## `0x413810` (162 insns, 470B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 59, 'push': 21, 'cmp': 11, 'add': 10, 'call': 8}

## `0x4139f0` (121 insns, 372B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 49, 'add': 13, 'call': 9, 'push': 6, 'pop': 6}

## `0x413b70` (49 insns, 139B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x413c00` (8 insns, 20B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 1, 'test': 1, 'je': 1, 'pop': 1}

## `0x413c20` (19 insns, 42B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 2, 'ret': 2, 'test': 1}

## `0x413c50` (10 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 1, 'cmp': 1, 'je': 1, 'call': 1}

## `0x413c70` (5 insns, 8B)
- **Verdict**: STUB — minimal helper (8B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'lea': 1, 'pop': 1, 'ret': 1}

## `0x413c80` (16 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'call': 4, 'add': 4, 'mov': 1, 'pop': 1}

## `0x413d10` (15 insns, 40B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!CreateEventW
- **Top mnemonics**: {'mov': 4, 'push': 2, 'sub': 2, 'pop': 2, 'movsd': 1}

## `0x413d40` (6 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Calls**: kernel32!CloseHandle
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x413d50` (6 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Calls**: kernel32!SetEvent
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x413d60` (6 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Calls**: kernel32!ResetEvent
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x413d70` (9 insns, 23B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!WaitForSingleObject
- **Top mnemonics**: {'push': 3, 'mov': 1, 'call': 1, 'test': 1, 'sete': 1}

## `0x413d90` (10 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Calls**: kernel32!InitializeCriticalSection
- **Top mnemonics**: {'push': 3, 'mov': 3, 'pop': 2, 'call': 1, 'ret': 1}

## `0x413db0` (6 insns, 12B)
- **Verdict**: STUB — minimal helper (12B)
- **Calls**: kernel32!DeleteCriticalSection
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x413dc0` (12 insns, 25B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!EnterCriticalSection
- **Top mnemonics**: {'mov': 5, 'push': 3, 'pop': 2, 'call': 1, 'ret': 1}

## `0x413de0` (6 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Calls**: kernel32!LeaveCriticalSection
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x413df0` (71 insns, 161B)
- **Verdict**: THREAD — invokes 2 API calls (thread dominant)
- **Calls**: kernel32!CreateThread, kernel32!CloseHandle
- **Top mnemonics**: {'push': 20, 'mov': 15, 'call': 7, 'pop': 7, 'test': 6}

## `0x413ea0` (16 insns, 39B)
- **Verdict**: FILE_IO — invokes 2 API calls (file_io dominant)
- **Calls**: kernel32!WaitForSingleObject, kernel32!CloseHandle
- **Top mnemonics**: {'push': 5, 'mov': 4, 'call': 2, 'pop': 2, 'test': 1}

## `0x413ed0` (36 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'pop': 6, 'jne': 3, 'cmp': 2}

## `0x413f20` (113 insns, 372B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 39, 'cmp': 10, 'add': 10, 'lea': 9, 'call': 7}

## `0x4140a0` (149 insns, 514B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: shell32!SHGetFolderPathW
- **Top mnemonics**: {'mov': 75, 'cmp': 12, 'call': 11, 'sub': 7, 'jb': 7}

## `0x4142b0` (125 insns, 378B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 41, 'push': 14, 'add': 13, 'cmp': 9, 'call': 8}

## `0x414430` (44 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'mov': 12, 'pop': 4, 'xor': 3, 'call': 3}

## `0x4144a0` (34 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'add': 5, 'push': 4, 'je': 3, 'pop': 3}

## `0x414500` (68 insns, 167B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'add': 10, 'push': 6, 'je': 4, 'sar': 4}

## `0x4145b0` (43 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 11, 'pop': 4, 'xor': 3, 'call': 3}

## `0x414620` (64 insns, 146B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'cmp': 7, 'movzx': 6, 'push': 5, 'je': 5}

## `0x4146c0` (360 insns, 1367B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 104, 'movups': 39, 'push': 27, 'cmp': 26, 'add': 22}

## `0x414c20` (143 insns, 441B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!WideCharToMultiByte, kernel32!WideCharToMultiByte
- **Top mnemonics**: {'mov': 47, 'push': 24, 'cmp': 10, 'call': 10, 'add': 9}

## `0x414de0` (94 insns, 263B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!MultiByteToWideChar, kernel32!MultiByteToWideChar
- **Top mnemonics**: {'push': 23, 'mov': 21, 'xorps': 7, 'cmp': 6, 'call': 6}

## `0x414ef0` (149 insns, 460B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 37, 'cmp': 14, 'add': 11, 'push': 10, 'je': 7}

## `0x4150c0` (60 insns, 132B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'push': 12, 'cmp': 7, 'pop': 4, 'jb': 3}

## `0x415150` (288 insns, 919B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 80, 'push': 37, 'add': 29, 'cmp': 24, 'lea': 23}

## `0x4154f0` (315 insns, 1047B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 88, 'push': 33, 'add': 33, 'cmp': 27, 'lea': 24}

## `0x415910` (310 insns, 936B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (48 CMPs)
- **Top mnemonics**: {'mov': 106, 'cmp': 48, 'add': 15, 'xor': 13, 'jne': 13}

## `0x415cc0` (5 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x415cd0` (201 insns, 679B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 63, 'add': 16, 'movups': 13, 'cmp': 12, 'je': 12}

## `0x415f80` (81 insns, 233B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 31, 'cmp': 8, 'add': 6, 'sub': 5, 'lea': 5}

## `0x416070` (240 insns, 855B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 55, 'cmp': 19, 'je': 14, 'test': 12, 'add': 12}

## `0x4163d0` (171 insns, 459B)
- **Verdict**: MEMORY_MOVER — many mov operations (63 MOVs)
- **Top mnemonics**: {'mov': 63, 'push': 22, 'lea': 15, 'add': 13, 'cmp': 10}

## `0x4165a0` (163 insns, 474B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 47, 'push': 26, 'add': 23, 'lea': 12, 'call': 12}

## `0x416780` (163 insns, 515B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 52, 'push': 21, 'cmp': 13, 'add': 13, 'call': 10}

## `0x4169c0` (191 insns, 675B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 70, 'push': 35, 'add': 27, 'rol': 12, 'call': 9}

## `0x416c70` (45 insns, 125B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetSystemTime
- **Top mnemonics**: {'push': 15, 'mov': 5, 'call': 4, 'movzx': 4, 'pop': 4}

## `0x416cf0` (11 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'pop': 2, 'call': 1, 'ret': 1}

## `0x416d10` (137 insns, 436B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!FileTimeToSystemTime
- **Top mnemonics**: {'mov': 57, 'push': 20, 'movzx': 9, 'sub': 6, 'call': 6}

## `0x416ed0` (23 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'rdtsc': 3, 'imul': 3, 'add': 3, 'shr': 3}

## `0x416f30` (131 insns, 378B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 41, 'push': 20, 'add': 16, 'call': 10, 'cmp': 8}

## `0x4170c0` (38 insns, 115B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 8, 'pop': 6, 'call': 4, 'add': 2}

## `0x417140` (24 insns, 73B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'pop': 4, 'call': 2, 'test': 2}

## `0x417190` (33 insns, 131B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetProcAddress
- **Top mnemonics**: {'mov': 13, 'push': 6, 'xor': 3, 'call': 3, 'add': 2}

## `0x417220` (27 insns, 100B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!LoadLibraryW
- **Top mnemonics**: {'mov': 9, 'movups': 4, 'xor': 3, 'push': 2, 'call': 2}

## `0x417290` (32 insns, 125B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetProcAddress
- **Top mnemonics**: {'mov': 12, 'push': 6, 'xor': 3, 'call': 3, 'add': 2}

## `0x417310` (32 insns, 119B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetProcAddress
- **Top mnemonics**: {'mov': 10, 'push': 6, 'xor': 3, 'call': 3, 'movups': 2}

## `0x417390` (284 insns, 979B)
- **Verdict**: IO_OTHER — invokes 17 API calls (io_other dominant)
- **Calls**: kernel32!GetSystemDirectoryW, kernel32!LoadLibraryW, kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!GetProcAddress
- **Top mnemonics**: {'push': 73, 'mov': 61, 'call': 36, 'test': 26, 'je': 21}

## `0x417770` (174 insns, 577B)
- **Verdict**: MEMORY — invokes 4 API calls (memory dominant)
- **Calls**: kernel32!LocalAlloc, kernel32!LocalAlloc, kernel32!LocalFree, kernel32!LocalFree
- **Top mnemonics**: {'push': 50, 'mov': 30, 'call': 25, 'test': 12, 'je': 11}

## `0x4179c0` (104 insns, 359B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 18, 'mov': 18, 'lea': 11, 'xorps': 10, 'call': 8}

## `0x417b30` (129 insns, 434B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 43, 'add': 20, 'cmp': 15, 'push': 13, 'jb': 10}

## `0x417cf0` (164 insns, 525B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (35 CMPs)
- **Top mnemonics**: {'cmp': 35, 'mov': 30, 'jne': 15, 'je': 12, 'jmp': 8}

## `0x417f10` (17 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'movzx': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x417f50` (45 insns, 153B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetCurrentProcess, kernel32!IsWow64Process2
- **Top mnemonics**: {'mov': 11, 'cmp': 5, 'push': 4, 'movzx': 4, 'xor': 3}

## `0x417ff0` (59 insns, 185B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 12, 'call': 5, 'add': 5, 'pop': 5}

## `0x4180b0` (251 insns, 836B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 74, 'push': 30, 'add': 30, 'lea': 19, 'call': 18}

## `0x418400` (79 insns, 244B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 22, 'push': 15, 'add': 8, 'call': 6, 'lea': 5}

## `0x418500` (183 insns, 596B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 53, 'push': 21, 'lea': 15, 'add': 15, 'call': 12}

## `0x418760` (131 insns, 456B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 54, 'add': 16, 'cmp': 15, 'jb': 10, 'sub': 6}

## `0x418930` (19 insns, 54B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'call': 3, 'add': 2, 'pop': 2}

## `0x418970` (4 insns, 5B)
- **Verdict**: STUB — minimal helper (5B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'ret': 1}

## `0x418980` (4 insns, 7B)
- **Verdict**: STUB — minimal helper (7B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'ret': 1}

## `0x4189d0` (27 insns, 61B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!FreeLibrary
- **Top mnemonics**: {'mov': 11, 'push': 5, 'call': 5, 'pop': 3, 'test': 1}

## `0x418a10` (10 insns, 28B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 3, 'xorps': 2, 'push': 1, 'movups': 1, 'movsd': 1}

## `0x418a30` (1034 insns, 4023B)
- **Verdict**: IO_OTHER — invokes 7 API calls (io_other dominant)
- **Calls**: kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!GetProcAddress, kernel32!GetProcAddress, kernel32!GetProcAddress
- **Top mnemonics**: {'mov': 369, 'lea': 92, 'cmp': 77, 'add': 73, 'call': 67}

## `0x4199f0` (60 insns, 150B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 10, 'call': 7, 'xor': 4, 'pop': 4}

## `0x419a90` (386 insns, 1332B)
- **Verdict**: IO_OTHER — invokes 4 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!GetLastError, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 114, 'push': 65, 'call': 35, 'lea': 19, 'movups': 18}

## `0x419fd0` (53 insns, 173B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 21, 'sub': 5, 'add': 5, 'cmp': 4, 'call': 3}

## `0x41a080` (3 insns, 5B)
- **Verdict**: STUB — minimal helper (5B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'ud2': 1}

## `0x41a090` (221 insns, 798B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 95, 'add': 20, 'cmp': 17, 'movsd': 16, 'je': 13}

## `0x41a3d0` (133 insns, 508B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 70, 'push': 11, 'lea': 11, 'add': 9, 'movups': 6}

## `0x41a5d0` (40 insns, 154B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'push': 7, 'pop': 4, 'call': 3, 'add': 3}

## `0x41a670` (45 insns, 190B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 20, 'push': 5, 'pop': 5, 'movups': 3, 'add': 3}

## `0x41a730` (142 insns, 524B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 48, 'push': 16, 'add': 13, 'cmp': 11, 'call': 9}

## `0x41a940` (57 insns, 190B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'push': 6, 'xor': 4, 'call': 4, 'cmp': 3}

## `0x41aa00` (328 insns, 1092B)
- **Verdict**: PROCESS — invokes 5 API calls (process dominant)
- **Calls**: kernel32!GetCurrentProcess, advapi32!OpenProcessToken, advapi32!GetTokenInformation, kernel32!Sleep, kernel32!CloseHandle
- **Top mnemonics**: {'mov': 75, 'push': 57, 'call': 29, 'cmp': 28, 'lea': 27}

## `0x41ae50` (192 insns, 684B)
- **Verdict**: FILE_IO — invokes 7 API calls (file_io dominant)
- **Calls**: kernel32!GetModuleFileNameW, kernel32!CreateFileW, kernel32!GetFileInformationByHandle, kernel32!CloseHandle, kernel32!CreateFileW
- **Top mnemonics**: {'mov': 54, 'push': 24, 'cmp': 17, 'call': 15, 'lea': 14}

## `0x41b100` (759 insns, 2669B)
- **Verdict**: SERVICE — invokes 5 API calls (service dominant)
- **Calls**: advapi32!OpenSCManagerW, kernel32!Sleep, kernel32!GetLastError, kernel32!GetLastError, advapi32!CloseServiceHandle
- **Top mnemonics**: {'mov': 181, 'push': 100, 'add': 95, 'cmp': 68, 'lea': 60}

## `0x41bb70` (608 insns, 2100B)
- **Verdict**: IO_OTHER — invokes 9 API calls (io_other dominant)
- **Calls**: kernel32!SetFileAttributesW, kernel32!GetLastError, kernel32!DeleteFileW, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 152, 'push': 74, 'add': 63, 'cmp': 60, 'call': 52}

## `0x41c3b0` (315 insns, 1143B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (49 CMPs)
- **Top mnemonics**: {'mov': 88, 'cmp': 49, 'add': 19, 'jne': 16, 'lea': 15}

## `0x41c830` (51 insns, 137B)
- **Verdict**: PROCESS — invokes 4 API calls (process dominant)
- **Calls**: kernel32!GetCurrentProcess, advapi32!OpenProcessToken, advapi32!GetTokenInformation, kernel32!CloseHandle
- **Top mnemonics**: {'push': 11, 'mov': 10, 'call': 5, 'xor': 4, 'test': 4}

## `0x41c8c0` (226 insns, 868B)
- **Verdict**: FILE_IO — invokes 8 API calls (file_io dominant)
- **Calls**: kernel32!GetModuleFileNameW, kernel32!GetLastError, shell32!ShellExecuteExW, kernel32!WaitForSingleObject, kernel32!GetExitCodeProcess
- **Top mnemonics**: {'mov': 64, 'push': 25, 'lea': 18, 'call': 18, 'cmp': 17}

## `0x41cc30` (42 insns, 161B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetCurrentProcessId
- **Top mnemonics**: {'mov': 15, 'cmp': 6, 'push': 4, 'jmp': 4, 'je': 3}

## `0x41d710` (336 insns, 1140B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 157, 'push': 21, 'call': 20, 'cmp': 15, 'add': 14}

## `0x41db90` (104 insns, 298B)
- **Verdict**: MEMORY_MOVER — many mov operations (54 MOVs)
- **Top mnemonics**: {'mov': 54, 'call': 15, 'push': 11, 'pop': 5, 'add': 4}

## `0x41dcc0` (212 insns, 756B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 88, 'add': 17, 'lea': 16, 'cmp': 16, 'call': 14}

## `0x41dfc0` (54 insns, 173B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 21, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x41e070` (8 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x41e090` (339 insns, 1108B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (14 CMPs)
- **Top mnemonics**: {'mov': 163, 'push': 21, 'call': 20, 'add': 14, 'cmp': 14}

## `0x41e4f0` (20 insns, 65B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'call': 4, 'add': 4, 'mov': 1, 'pop': 1}

## `0x41e540` (14 insns, 29B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x41e560` (471 insns, 1780B)
- **Verdict**: IO_OTHER — invokes 5 API calls (io_other dominant)
- **Calls**: kernel32!GetModuleFileNameW, kernel32!SetFileAttributesW, kernel32!Sleep, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 116, 'cmp': 61, 'push': 42, 'add': 41, 'lea': 30}

## `0x41ec60` (267 insns, 964B)
- **Verdict**: SERVICE — invokes 5 API calls (service dominant)
- **Calls**: advapi32!CreateServiceW, advapi32!ChangeServiceConfig2W, advapi32!CloseServiceHandle, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 112, 'cmp': 26, 'add': 18, 'jb': 17, 'call': 17}

## `0x41f030` (125 insns, 420B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 35, 'push': 16, 'call': 9, 'add': 9, 'lea': 8}

## `0x41f1e0` (148 insns, 484B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 50, 'push': 14, 'lea': 13, 'add': 10, 'cmp': 10}

## `0x41f3d0` (109 insns, 393B)
- **Verdict**: REGISTRY — invokes 3 API calls (registry dominant)
- **Calls**: advapi32!RegOpenKeyExW, advapi32!RegDeleteValueW, advapi32!RegCloseKey
- **Top mnemonics**: {'push': 33, 'movups': 16, 'call': 13, 'add': 11, 'mov': 9}

## `0x41f560` (125 insns, 436B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetTempPathW, kernel32!MoveFileW
- **Top mnemonics**: {'mov': 32, 'push': 14, 'cmp': 10, 'add': 9, 'lea': 8}

## `0x41f720` (37 insns, 117B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 13, 'add': 4, 'push': 3, 'cmp': 3, 'pop': 3}

## `0x41f7a0` (100 insns, 301B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 34, 'push': 13, 'add': 11, 'call': 8, 'cmp': 7}

## `0x41f8d0` (134 insns, 500B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: shell32!SHFileOperationW
- **Top mnemonics**: {'mov': 55, 'lea': 12, 'cmp': 10, 'call': 7, 'sub': 6}

## `0x41fad0` (78 insns, 236B)
- **Verdict**: MEMORY_MOVER — many mov operations (34 MOVs)
- **Top mnemonics**: {'mov': 34, 'push': 8, 'call': 7, 'je': 6, 'cmp': 4}

## `0x41fbc0` (52 insns, 172B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 8, 'add': 5, 'call': 4, 'pop': 4}

## `0x41fc70` (132 insns, 403B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 52, 'push': 14, 'cmp': 11, 'lea': 11, 'je': 8}

## `0x41fe10` (15 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'call': 2, 'pop': 2, 'cmp': 1}

## `0x41fe80` (207 insns, 555B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (20 CMPs)
- **Top mnemonics**: {'mov': 69, 'push': 25, 'cmp': 20, 'lea': 13, 'je': 12}

## `0x4200b0` (6 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'xor': 2, 'push': 1, 'mov': 1, 'pop': 1, 'ret': 1}

## `0x4200c0` (40 insns, 89B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 5, 'call': 4, 'pop': 4, 'je': 2}

## `0x420120` (239 insns, 756B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 77, 'cmp': 24, 'push': 22, 'lea': 18, 'add': 14}

## `0x420420` (92 insns, 241B)
- **Verdict**: MEMORY_MOVER — many mov operations (44 MOVs)
- **Top mnemonics**: {'mov': 44, 'push': 7, 'sbb': 5, 'add': 5, 'sub': 4}

## `0x420520` (85 insns, 228B)
- **Verdict**: MEMORY_MOVER — many mov operations (35 MOVs)
- **Top mnemonics**: {'mov': 35, 'push': 8, 'sbb': 5, 'add': 5, 'sub': 4}

## `0x420610` (156 insns, 457B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 62, 'push': 19, 'cmp': 10, 'je': 9, 'call': 8}

## `0x4207e0` (188 insns, 567B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 78, 'push': 23, 'lea': 13, 'cmp': 10, 'je': 9}

## `0x420a20` (29 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'pop': 4, 'call': 3, 'cmp': 2}

## `0x420a70` (44 insns, 134B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'lea': 6, 'push': 5, 'pop': 4, 'call': 3}

## `0x420b00` (49 insns, 118B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 10, 'call': 6, 'test': 4, 'je': 4}

## `0x420b80` (5 insns, 11B)
- **Verdict**: STUB — minimal helper (11B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x420b90` (5 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x420ba0` (29 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'pop': 6, 'push': 3, 'call': 2, 'ret': 2}

## `0x420be0` (9 insns, 30B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 4, 'push': 1, 'xorps': 1, 'movups': 1, 'pop': 1}

## `0x420c00` (9 insns, 30B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 4, 'push': 1, 'xorps': 1, 'movups': 1, 'pop': 1}

## `0x420c20` (5 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x420c30` (5 insns, 7B)
- **Verdict**: STUB — minimal helper (7B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'xor': 1, 'pop': 1, 'ret': 1}

## `0x420c40` (4 insns, 7B)
- **Verdict**: STUB — minimal helper (7B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'ret': 1}

## `0x420c50` (158 insns, 518B)
- **Verdict**: MEMORY_MOVER — many mov operations (56 MOVs)
- **Top mnemonics**: {'mov': 56, 'push': 17, 'call': 17, 'add': 11, 'lea': 10}

## `0x420e60` (13 insns, 51B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 3, 'sub': 1, 'xor': 1, 'lea': 1}

## `0x420ea0` (104 insns, 370B)
- **Verdict**: MEMORY_MOVER — many mov operations (43 MOVs)
- **Top mnemonics**: {'mov': 43, 'push': 15, 'add': 11, 'call': 10, 'test': 7}

## `0x421020` (76 insns, 250B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 13, 'call': 9, 'add': 9, 'test': 6}

## `0x421120` (14 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'pop': 2, 'cmp': 1, 'je': 1}

## `0x421140` (5 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'lock inc': 1, 'pop': 1, 'ret': 1}

## `0x421150` (7 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'xor': 1, 'lock dec': 1, 'cmove': 1}

## `0x421160` (5 insns, 8B)
- **Verdict**: STUB — minimal helper (8B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x421170` (7 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'xor': 1, 'cmp': 1, 'sete': 1}

## `0x421180` (74 insns, 202B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'push': 9, 'cmp': 6, 'je': 5, 'add': 5}

## `0x421250` (113 insns, 282B)
- **Verdict**: MEMORY_MOVER — many mov operations (43 MOVs)
- **Top mnemonics**: {'mov': 43, 'push': 15, 'add': 9, 'cmp': 7, 'jmp': 6}

## `0x421370` (66 insns, 163B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 11, 'xor': 5, 'add': 5, 'pop': 4}

## `0x421420` (59 insns, 153B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 9, 'add': 5, 'cmp': 4, 'pop': 4}

## `0x4214c0` (19 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x421500` (40 insns, 124B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'add': 4, 'pop': 4, 'call': 3}

## `0x421580` (97 insns, 283B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 27, 'push': 19, 'add': 9, 'call': 8, 'cmp': 8}

## `0x4216a0` (357 insns, 1148B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 99, 'push': 39, 'add': 32, 'cmp': 29, 'lea': 19}

## `0x421b20` (160 insns, 524B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 73, 'call': 19, 'push': 17, 'add': 8, 'test': 7}

## `0x421d30` (42 insns, 140B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'add': 5, 'pop': 4, 'sub': 3}

## `0x421dc0` (53 insns, 161B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'xor': 4, 'call': 4, 'cmp': 3}

## `0x421e70` (14 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'pop': 2, 'call': 1, 'ret': 1}

## `0x421ea0` (26 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 5, 'pop': 3, 'lea': 2, 'call': 1}

## `0x421ef0` (26 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 5, 'pop': 3, 'lea': 2, 'call': 1}

## `0x421f40` (23 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 5, 'pop': 3, 'lea': 2, 'movsd': 2}

## `0x421f90` (19 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x421fd0` (14 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'pop': 2, 'cmp': 1, 'je': 1}

## `0x421ff0` (5 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x422000` (35 insns, 114B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 11, 'push': 5, 'pop': 4, 'movsd': 3, 'call': 3}

## `0x422080` (8 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 5, 'push': 1, 'pop': 1, 'ret': 1}

## `0x4220a0` (57 insns, 137B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 8, 'xor': 7, 'pop': 6, 'call': 3}

## `0x422130` (70 insns, 212B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 24, 'push': 11, 'add': 6, 'call': 5, 'pop': 5}

## `0x422210` (147 insns, 434B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 51, 'push': 19, 'add': 12, 'call': 10, 'cmp': 9}

## `0x4223d0` (157 insns, 532B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 64, 'lea': 16, 'sub': 9, 'cmp': 9, 'call': 9}

## `0x4225f0` (125 insns, 404B)
- **Verdict**: MEMORY_MOVER — many mov operations (48 MOVs)
- **Top mnemonics**: {'mov': 48, 'call': 13, 'push': 12, 'lea': 7, 'cmp': 7}

## `0x422790` (85 insns, 278B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 25, 'push': 12, 'add': 8, 'call': 7, 'movups': 6}

## `0x4228b0` (26 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 5, 'call': 3, 'add': 3, 'pop': 3}

## `0x422900` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'add': 2, 'mov': 1, 'call': 1, 'pop': 1}

## `0x422920` (49 insns, 120B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 9, 'pop': 5, 'add': 4, 'call': 3}

## `0x4229a0` (36 insns, 88B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 6, 'pop': 4, 'cmp': 2, 'je': 2}

## `0x422a00` (37 insns, 88B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'add': 5, 'pop': 5, 'cmp': 2}

## `0x422a60` (37 insns, 88B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'add': 5, 'pop': 5, 'cmp': 2}

## `0x422ac0` (56 insns, 154B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 9, 'add': 4, 'pop': 4, 'xor': 3}

## `0x422b60` (129 insns, 360B)
- **Verdict**: MEMORY_MOVER — many mov operations (35 MOVs)
- **Top mnemonics**: {'mov': 35, 'push': 21, 'add': 10, 'xor': 9, 'pop': 8}

## `0x422cd0` (44 insns, 137B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 5, 'call': 5, 'pop': 4, 'test': 2}

## `0x422d60` (169 insns, 556B)
- **Verdict**: MEMORY_MOVER — many mov operations (65 MOVs)
- **Top mnemonics**: {'mov': 65, 'push': 15, 'call': 15, 'add': 11, 'test': 7}

## `0x422f90` (38 insns, 121B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'push': 5, 'pop': 4, 'call': 3, 'add': 2}

## `0x423010` (82 insns, 268B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 11, 'add': 6, 'call': 5, 'pop': 5}

## `0x423120` (191 insns, 604B)
- **Verdict**: MEMORY_MOVER — many mov operations (78 MOVs)
- **Top mnemonics**: {'mov': 78, 'push': 16, 'call': 15, 'add': 11, 'test': 8}

## `0x423380` (83 insns, 257B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 14, 'call': 6, 'xor': 5, 'lea': 5}

## `0x423490` (158 insns, 524B)
- **Verdict**: MEMORY_MOVER — many mov operations (94 MOVs)
- **Top mnemonics**: {'mov': 94, 'call': 14, 'push': 11, 'lea': 8, 'test': 6}

## `0x4236a0` (10 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 2, 'call': 2, 'add': 1, 'pop': 1}

## `0x423950` (37 insns, 124B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 7, 'add': 4, 'pop': 4, 'call': 3}

## `0x4239d0` (61 insns, 203B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'add': 8, 'cmp': 6, 'call': 4, 'jb': 4}

## `0x423aa0` (170 insns, 642B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 71, 'movups': 23, 'cmp': 13, 'call': 9, 'jb': 6}

## `0x423d50` (152 insns, 611B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 45, 'movups': 30, 'cmp': 12, 'call': 9, 'add': 8}

## `0x423fd0` (92 insns, 325B)
- **Verdict**: IO_OTHER — invokes 7 API calls (io_other dominant)
- **Calls**: kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!FreeLibrary
- **Top mnemonics**: {'mov': 22, 'push': 16, 'movups': 14, 'call': 11, 'test': 5}

## `0x424120` (51 insns, 187B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 20, 'push': 5, 'pop': 5, 'movups': 4, 'add': 4}

## `0x4241e0` (116 insns, 364B)
- **Verdict**: FILE_IO — invokes 10 API calls (file_io dominant)
- **Calls**: kernel32!CloseHandle, kernel32!UnmapViewOfFile, kernel32!CloseHandle, kernel32!CloseHandle, kernel32!CloseHandle
- **Top mnemonics**: {'mov': 33, 'push': 19, 'call': 16, 'test': 9, 'je': 9}

## `0x424350` (39 insns, 102B)
- **Verdict**: PROCESS — invokes 2 API calls (process dominant)
- **Calls**: kernel32!OpenProcess, kernel32!CreateEventW
- **Top mnemonics**: {'push': 10, 'mov': 6, 'pop': 6, 'call': 4, 'test': 3}

## `0x4243c0` (106 insns, 339B)
- **Verdict**: FILE_IO — invokes 8 API calls (file_io dominant)
- **Calls**: advapi32!ConvertStringSecurityDescriptorToSecurityDescriptorW, kernel32!CreateFileMappingW, kernel32!MapViewOfFile, kernel32!CreateEventW, kernel32!CreateEventW
- **Top mnemonics**: {'push': 29, 'mov': 29, 'call': 9, 'test': 7, 'je': 6}

## `0x424520` (144 insns, 452B)
- **Verdict**: PROCESS — invokes 5 API calls (process dominant)
- **Calls**: kernel32!WaitForMultipleObjects, kernel32!Sleep, kernel32!WaitForMultipleObjects, kernel32!Sleep, kernel32!OpenProcess
- **Top mnemonics**: {'mov': 38, 'push': 27, 'call': 12, 'add': 9, 'cmp': 8}

## `0x4246f0` (878 insns, 3268B)
- **Verdict**: CRYPTO — invokes 30 API calls (crypto dominant)
- **Calls**: kernel32!SetFileAttributesW, kernel32!CreateFileW, kernel32!GetLastError, kernel32!Sleep, kernel32!GetLastError
- **Top mnemonics**: {'mov': 227, 'push': 136, 'call': 78, 'add': 68, 'lea': 67}

## `0x4253c0` (6 insns, 20B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!Sleep
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'jmp': 1}

## `0x4253e0` (123 insns, 388B)
- **Verdict**: FILE_IO — invokes 5 API calls (file_io dominant)
- **Calls**: kernel32!K32GetProcessImageFileNameW, kernel32!WaitForMultipleObjects, kernel32!CloseHandle, kernel32!WaitForMultipleObjects, kernel32!CloseHandle
- **Top mnemonics**: {'mov': 30, 'push': 24, 'call': 11, 'add': 9, 'lea': 8}

## `0x425570` (1057 insns, 5000B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 511, 'lea': 140, 'call': 68, 'cmp': 49, 'movups': 35}

## `0x428150` (112 insns, 348B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 36, 'push': 15, 'add': 10, 'lea': 8, 'call': 8}

## `0x4282b0` (47 insns, 139B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x428340` (47 insns, 139B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 15, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x4283d0` (83 insns, 247B)
- **Verdict**: FILE_IO — invokes 4 API calls (file_io dominant)
- **Calls**: kernel32!K32EnumProcesses, kernel32!CloseHandle, kernel32!OpenProcess, kernel32!K32GetProcessImageFileNameW
- **Top mnemonics**: {'push': 18, 'mov': 13, 'call': 8, 'xor': 7, 'test': 5}

## `0x4284d0` (233 insns, 770B)
- **Verdict**: SERVICE — invokes 10 API calls (service dominant)
- **Calls**: advapi32!OpenSCManagerW, advapi32!CreateServiceW, advapi32!StartServiceW, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 48, 'push': 34, 'add': 28, 'cmp': 24, 'call': 20}

## `0x4287e0` (173 insns, 572B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 81, 'call': 24, 'push': 18, 'add': 10, 'lea': 7}

## `0x428a20` (83 insns, 259B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 35, 'add': 7, 'call': 7, 'cmp': 6, 'pop': 6}

## `0x428b30` (63 insns, 252B)
- **Verdict**: REGISTRY — invokes 2 API calls (registry dominant)
- **Calls**: advapi32!RegCreateKeyExW, advapi32!RegCloseKey
- **Top mnemonics**: {'movups': 17, 'push': 16, 'mov': 12, 'lea': 4, 'call': 4}

## `0x428c30` (250 insns, 905B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 87, 'movups': 25, 'movsd': 24, 'add': 17, 'cmp': 15}

## `0x428fc0` (297 insns, 1092B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 125, 'add': 21, 'cmp': 16, 'lea': 15, 'movsd': 15}

## `0x429410` (46 insns, 124B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 13, 'push': 4, 'cmp': 4, 'add': 4, 'pop': 4}

## `0x429490` (15 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'call': 2, 'pop': 2, 'cmp': 1}

## `0x4294c0` (73 insns, 219B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 24, 'push': 11, 'call': 7, 'add': 5, 'test': 4}

## `0x4295a0` (5 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x4295b0` (246 insns, 740B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (32 CMPs)
- **Top mnemonics**: {'mov': 95, 'cmp': 32, 'jmp': 13, 'and': 12, 'lea': 11}

## `0x4298a0` (177 insns, 532B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (19 CMPs)
- **Top mnemonics**: {'mov': 63, 'cmp': 19, 'add': 10, 'or': 8, 'lea': 8}

## `0x429ac0` (59 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 11, 'cmp': 5, 'sub': 4, 'jne': 4}

## `0x429b50` (356 insns, 1228B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 129, 'push': 33, 'cmp': 31, 'add': 26, 'lea': 21}

## `0x42a020` (15 insns, 43B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'call': 2, 'sub': 1, 'xor': 1}

## `0x42a050` (34 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 4, 'xor': 3, 'lea': 2, 'call': 2}

## `0x42a0c0` (19 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'add': 3, 'pop': 2, 'call': 1}

## `0x42a1c0` (304 insns, 972B)
- **Verdict**: IO_OTHER — invokes 9 API calls (io_other dominant)
- **Calls**: kernel32!GetFileAttributesW, kernel32!GetLastError, version!GetFileVersionInfoSizeW, version!GetFileVersionInfoW, version!VerQueryValueW
- **Top mnemonics**: {'mov': 74, 'push': 49, 'cmp': 32, 'add': 30, 'call': 22}

## `0x42a590` (114 insns, 340B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 38, 'push': 24, 'call': 9, 'add': 9, 'pop': 5}

## `0x42a700` (5 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}

## `0x42a710` (386 insns, 1431B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 81, 'push': 45, 'lea': 40, 'add': 39, 'call': 35}

## `0x42acb0` (676 insns, 2452B)
- **Verdict**: SERVICE — invokes 3 API calls (service dominant)
- **Calls**: kernel32!GetCurrentProcess, kernel32!IsWow64Process, advapi32!StartServiceCtrlDispatcherW
- **Top mnemonics**: {'mov': 168, 'push': 79, 'add': 55, 'call': 54, 'cmp': 54}

## `0x42b650` (231 insns, 900B)
- **Verdict**: SERVICE — invokes 7 API calls (service dominant)
- **Calls**: advapi32!RegisterServiceCtrlHandlerExW, advapi32!SetServiceStatus, advapi32!SetServiceStatus, kernel32!GetModuleFileNameW, kernel32!GetLastError
- **Top mnemonics**: {'mov': 61, 'push': 42, 'call': 25, 'add': 21, 'lea': 11}

## `0x42b9e0` (491 insns, 1962B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (38 CMPs)
- **Top mnemonics**: {'mov': 190, 'cmp': 38, 'lea': 36, 'push': 35, 'test': 28}

## `0x42c190` (207 insns, 660B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 55, 'push': 20, 'cmp': 20, 'add': 19, 'call': 12}

## `0x42c430` (26 insns, 117B)
- **Verdict**: SERVICE — invokes 1 API calls (service dominant)
- **Calls**: advapi32!SetServiceStatus
- **Top mnemonics**: {'mov': 11, 'push': 3, 'cmp': 2, 'call': 2, 'pop': 2}

## `0x42c4b0` (143 insns, 453B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (17 CMPs)
- **Top mnemonics**: {'mov': 34, 'cmp': 17, 'je': 9, 'test': 9, 'movzx': 9}

## `0x42c680` (9 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 2, 'mov': 2, 'call': 2, 'add': 1, 'pop': 1}

## `0x42c6e0` (199 insns, 708B)
- **Verdict**: REGISTRY — invokes 3 API calls (registry dominant)
- **Calls**: advapi32!RegCreateKeyExW, kernel32!GetLastError, advapi32!RegCloseKey
- **Top mnemonics**: {'mov': 57, 'push': 26, 'call': 18, 'add': 17, 'lea': 16}

## `0x42c9b0` (252 insns, 804B)
- **Verdict**: REGISTRY — invokes 2 API calls (registry dominant)
- **Calls**: advapi32!RegSetValueExW, kernel32!GetLastError
- **Top mnemonics**: {'mov': 75, 'push': 29, 'add': 26, 'cmp': 24, 'lea': 18}

## `0x42cce0` (360 insns, 1277B)
- **Verdict**: REGISTRY — invokes 2 API calls (registry dominant)
- **Calls**: advapi32!RegQueryValueExW, kernel32!GetLastError
- **Top mnemonics**: {'mov': 114, 'push': 46, 'lea': 31, 'add': 31, 'call': 28}

## `0x42d1e0` (245 insns, 760B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (35 CMPs)
- **Top mnemonics**: {'mov': 63, 'cmp': 35, 'add': 15, 'jmp': 13, 'movzx': 13}

## `0x42d4e0` (214 insns, 740B)
- **Verdict**: REGISTRY — invokes 5 API calls (registry dominant)
- **Calls**: advapi32!RegOpenKeyExW, advapi32!RegCloseKey, advapi32!RegDeleteKeyW, kernel32!GetLastError, advapi32!RegCloseKey
- **Top mnemonics**: {'mov': 54, 'push': 39, 'call': 21, 'add': 17, 'lea': 12}

## `0x42d7d0` (103 insns, 331B)
- **Verdict**: REGISTRY — invokes 5 API calls (registry dominant)
- **Calls**: advapi32!RegOpenKeyExW, advapi32!RegCloseKey, advapi32!RegDeleteKeyW, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'push': 20, 'mov': 20, 'add': 10, 'cmp': 9, 'call': 9}

## `0x42d920` (222 insns, 756B)
- **Verdict**: REGISTRY — invokes 3 API calls (registry dominant)
- **Calls**: advapi32!RegOpenKeyExW, kernel32!GetLastError, advapi32!RegCloseKey
- **Top mnemonics**: {'mov': 68, 'push': 28, 'cmp': 21, 'add': 20, 'call': 14}

## `0x42dc20` (197 insns, 664B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 95, 'push': 19, 'add': 13, 'cmp': 9, 'lea': 9}

## `0x42dec0` (72 insns, 220B)
- **Verdict**: MEMORY_MOVER — many mov operations (33 MOVs)
- **Top mnemonics**: {'mov': 33, 'push': 9, 'call': 8, 'lea': 4, 'add': 4}

## `0x42dfa0` (61 insns, 188B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 17, 'push': 11, 'add': 6, 'cmp': 5, 'pop': 4}

## `0x42e060` (103 insns, 348B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 43, 'push': 11, 'lea': 8, 'add': 6, 'call': 5}

## `0x42e1c0` (5 insns, 12B)
- **Verdict**: STUB — minimal helper (12B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'sub': 1, 'pop': 1, 'jmp': 1}

## `0x42e1d0` (80 insns, 252B)
- **Verdict**: MEMORY_MOVER — many mov operations (35 MOVs)
- **Top mnemonics**: {'mov': 35, 'push': 11, 'call': 9, 'add': 6, 'je': 4}

## `0x42e2d0` (42 insns, 140B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'add': 5, 'pop': 4, 'sub': 3}

## `0x42e360` (42 insns, 140B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'add': 5, 'pop': 4, 'sub': 3}

## `0x42e3f0` (98 insns, 283B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 37, 'push': 10, 'test': 7, 'add': 6, 'call': 6}

## `0x42e510` (37 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 7, 'call': 5, 'pop': 4, 'test': 3}

## `0x42e570` (51 insns, 129B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'push': 10, 'call': 7, 'test': 4, 'je': 4}

## `0x42e600` (160 insns, 486B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 73, 'cmp': 8, 'lea': 8, 'add': 8, 'test': 7}

## `0x42e7f0` (37 insns, 90B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'pop': 4, 'je': 3, 'cmp': 3, 'push': 2}

## `0x42e850` (46 insns, 106B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 4, 'pop': 4, 'test': 3, 'cmp': 3}

## `0x42e8c0` (188 insns, 548B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 83, 'test': 14, 'jne': 9, 'cmp': 9, 'sar': 9}

## `0x42eaf0` (123 insns, 334B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 55, 'test': 7, 'jne': 6, 'sete': 5, 'push': 4}

## `0x42ec40` (55 insns, 182B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 30, 'sub': 3, 'add': 3, 'push': 2, 'test': 2}

## `0x42ed00` (308 insns, 1020B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 146, 'call': 20, 'push': 16, 'cmp': 15, 'add': 12}

## `0x42f100` (282 insns, 926B)
- **Verdict**: MEMORY_MOVER — many mov operations (131 MOVs)
- **Top mnemonics**: {'mov': 131, 'call': 23, 'push': 17, 'test': 15, 'je': 13}

## `0x42f4a0` (357 insns, 1172B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 138, 'cmp': 36, 'je': 23, 'nop': 20, 'push': 19}

## `0x42f940` (125 insns, 409B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 42, 'cmp': 14, 'add': 10, 'call': 7, 'sub': 6}

## `0x42fae0` (44 insns, 129B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'add': 5, 'push': 4, 'cmp': 4, 'pop': 4}

## `0x42fb70` (326 insns, 1110B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (36 CMPs)
- **Top mnemonics**: {'mov': 108, 'cmp': 36, 'add': 16, 'jmp': 15, 'push': 13}

## `0x42ffd0` (91 insns, 251B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 33, 'cmp': 15, 'je': 11, 'push': 8, 'jmp': 6}

## `0x4300d0` (383 insns, 1274B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (50 CMPs)
- **Top mnemonics**: {'mov': 118, 'cmp': 50, 'add': 21, 'jmp': 21, 'movzx': 18}

## `0x4305d0` (446 insns, 1290B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 228, 'cmp': 65, 'je': 38, 'jmp': 30, 'jne': 25}

## `0x430bc0` (284 insns, 830B)
- **Verdict**: SERVICE — invokes 6 API calls (service dominant)
- **Calls**: advapi32!OpenSCManagerW, advapi32!OpenServiceW, advapi32!CloseServiceHandle, advapi32!QueryServiceStatus, kernel32!Sleep
- **Top mnemonics**: {'mov': 85, 'push': 54, 'call': 21, 'add': 21, 'imul': 16}

## `0x430f00` (189 insns, 627B)
- **Verdict**: SERVICE — invokes 7 API calls (service dominant)
- **Calls**: advapi32!OpenSCManagerW, advapi32!OpenServiceW, advapi32!CloseServiceHandle, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'mov': 42, 'push': 28, 'add': 20, 'cmp': 19, 'call': 16}

## `0x431180` (658 insns, 2209B)
- **Verdict**: SERVICE — invokes 39 API calls (service dominant)
- **Calls**: advapi32!ControlService, advapi32!DeleteService, kernel32!GetLastError, kernel32!GetLastError, advapi32!OpenSCManagerW
- **Top mnemonics**: {'push': 140, 'mov': 126, 'call': 72, 'add': 50, 'cmp': 42}

## `0x431a30` (239 insns, 871B)
- **Verdict**: IO_OTHER — invokes 6 API calls (io_other dominant)
- **Calls**: shell32!SHGetKnownFolderPath, ole32!CoTaskMemFree, kernel32!SetFileAttributesW, kernel32!RemoveDirectoryW, kernel32!CreateDirectoryW
- **Top mnemonics**: {'mov': 108, 'cmp': 25, 'movups': 15, 'sub': 14, 'call': 14}

## `0x431da0` (122 insns, 422B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: shell32!SHGetKnownFolderPath, ole32!CoTaskMemFree
- **Top mnemonics**: {'mov': 59, 'cmp': 10, 'call': 8, 'sub': 7, 'push': 4}

## `0x431f50` (747 insns, 2584B)
- **Verdict**: FILE_IO — invokes 19 API calls (file_io dominant)
- **Calls**: kernel32!GetModuleHandleW, kernel32!GetCurrentProcessId, kernel32!QueryDosDeviceW, kernel32!CloseHandle, kernel32!OpenProcess
- **Top mnemonics**: {'mov': 201, 'push': 114, 'add': 62, 'call': 59, 'cmp': 48}

## `0x432970` (36 insns, 76B)
- **Verdict**: IO_OTHER — invokes 4 API calls (io_other dominant)
- **Calls**: kernel32!GetFileAttributesW, kernel32!SetFileAttributesW, kernel32!DeleteFileW, kernel32!RemoveDirectoryW
- **Top mnemonics**: {'push': 8, 'mov': 6, 'pop': 6, 'call': 4, 'test': 3}

## `0x4329c0` (94 insns, 310B)
- **Verdict**: FILE_IO — invokes 10 API calls (file_io dominant)
- **Calls**: kernel32!GetFileAttributesW, kernel32!SetFileAttributesW, kernel32!DeleteFileW, kernel32!RemoveDirectoryW, kernel32!CreateFileW
- **Top mnemonics**: {'push': 21, 'mov': 20, 'call': 11, 'je': 6, 'test': 5}

## `0x432b00` (38 insns, 85B)
- **Verdict**: IO_OTHER — invokes 5 API calls (io_other dominant)
- **Calls**: kernel32!GetFileAttributesW, kernel32!SetFileAttributesW, kernel32!DeleteFileW, kernel32!RemoveDirectoryW, kernel32!MoveFileExW
- **Top mnemonics**: {'push': 12, 'mov': 6, 'call': 5, 'pop': 4, 'test': 3}

## `0x432b60` (89 insns, 324B)
- **Verdict**: REGISTRY — invokes 4 API calls (registry dominant)
- **Calls**: advapi32!RegOpenKeyExW, advapi32!RegQueryValueExW, advapi32!RegGetValueW, advapi32!RegCloseKey
- **Top mnemonics**: {'push': 23, 'movups': 20, 'mov': 7, 'lea': 5, 'call': 4}

## `0x432cb0` (37 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 9, 'xor': 4, 'pop': 4, 'call': 3}

## `0x432d20` (62 insns, 157B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 13, 'call': 5, 'add': 5, 'test': 4}

## `0x432dc0` (32 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'je': 4, 'test': 3, 'pop': 3}

## `0x432e20` (33 insns, 87B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 5, 'je': 4, 'test': 3, 'pop': 3}

## `0x432e80` (30 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'je': 4, 'test': 3, 'pop': 3, 'ret': 3}

## `0x432ed0` (32 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'je': 4, 'test': 3, 'pop': 3}

## `0x432f30` (32 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'je': 4, 'push': 3, 'test': 3, 'pop': 3}

## `0x432f90` (31 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'test': 3, 'je': 3, 'xor': 2}

## `0x432ff0` (28 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'je': 4, 'push': 3, 'test': 3, 'xor': 2}

## `0x433040` (41 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'je': 5, 'test': 4, 'call': 4}

## `0x4330b0` (89 insns, 277B)
- **Verdict**: MEMORY_MOVER — many mov operations (32 MOVs)
- **Top mnemonics**: {'mov': 32, 'push': 12, 'je': 8, 'test': 7, 'xor': 6}

## `0x4331d0` (85 insns, 245B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 26, 'mov': 13, 'call': 8, 'add': 8, 'je': 6}

## `0x4332f0` (45 insns, 126B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'cmp': 7, 'push': 5, 'jne': 5, 'test': 3}

## `0x433370` (60 insns, 150B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 19, 'mov': 8, 'pop': 8, 'add': 6, 'test': 5}

## `0x433410` (37 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'pop': 9, 'mov': 4, 'test': 3, 'ret': 3}

## `0x433470` (78 insns, 219B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'pop': 12, 'test': 9, 'mov': 8, 'call': 7}

## `0x433580` (126 insns, 444B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (20 CMPs)
- **Top mnemonics**: {'cmp': 20, 'je': 18, 'mov': 16, 'lea': 16, 'jmp': 15}

## `0x433740` (13 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'lea': 1, 'sub': 1, 'bswap': 1}

## `0x433770` (55 insns, 153B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 10, 'xor': 3, 'cmp': 3, 'jne': 3}

## `0x433810` (35 insns, 85B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 5, 'test': 5, 'je': 3, 'call': 3}

## `0x433870` (36 insns, 87B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'test': 4, 'pop': 4, 'je': 3, 'push': 2}

## `0x4338d0` (51 insns, 119B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'test': 6, 'pop': 6, 'je': 4, 'push': 3}

## `0x433950` (36 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'test': 4, 'pop': 4, 'je': 3, 'push': 2}

## `0x4339b0` (51 insns, 115B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'test': 6, 'pop': 6, 'je': 4, 'push': 3}

## `0x433a30` (37 insns, 90B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 8, 'pop': 6, 'xor': 3, 'test': 2}

## `0x433a90` (57 insns, 158B)
- **Verdict**: TPM — invokes 1 API calls (tpm dominant)
- **Calls**: tbs!Tbsip_Submit_Command
- **Top mnemonics**: {'push': 15, 'mov': 13, 'test': 4, 'jne': 4, 'pop': 4}

## `0x433b30` (22 insns, 68B)
- **Verdict**: TPM — invokes 1 API calls (tpm dominant)
- **Calls**: tbs!Tbsip_Context_Close
- **Top mnemonics**: {'mov': 6, 'push': 3, 'test': 2, 'je': 2, 'xor': 2}

## `0x433bb0` (69 insns, 257B)
- **Verdict**: TPM — invokes 3 API calls (tpm dominant)
- **Calls**: tbs!Tbsi_Context_Create, tbs!Tbsi_GetDeviceInfo, tbs!Tbsip_Context_Close
- **Top mnemonics**: {'mov': 25, 'push': 9, 'test': 5, 'call': 5, 'xor': 4}

## `0x433cc0` (196 insns, 743B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 41, 'push': 15, 'add': 14, 'cmp': 12, 'pinsrw': 12}

## `0x433fb0` (117 insns, 348B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 20, 'je': 9, 'jmp': 9, 'test': 8}

## `0x434110` (55 insns, 130B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'pop': 10, 'push': 7, 'ret': 5, 'test': 4}

## `0x4341a0` (97 insns, 301B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'cmp': 9, 'push': 8, 'add': 8, 'movzx': 7}

## `0x434460` (93 insns, 274B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 21, 'push': 16, 'movups': 8, 'test': 7, 'add': 5}

## `0x434580` (39 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'pop': 9, 'test': 4, 'je': 4, 'push': 3}

## `0x4345e0` (45 insns, 99B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'test': 6, 'pop': 6, 'je': 4, 'push': 3}

## `0x434650` (84 insns, 217B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'push': 11, 'test': 7, 'add': 7, 'je': 6}

## `0x434730` (87 insns, 247B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'push': 11, 'test': 6, 'add': 6, 'je': 5}

## `0x434890` (20 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 5, 'call': 4, 'pop': 4, 'ret': 1}

## `0x434930` (65 insns, 157B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 13, 'call': 9, 'pop': 9, 'add': 5}

## `0x4349d0` (33 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'pop': 6, 'push': 4, 'call': 3, 'ret': 3}

## `0x434a20` (16 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'test': 3, 'jne': 2, 'pop': 2, 'ret': 2}

## `0x434a40` (8 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'push': 3, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x434a60` (24 insns, 56B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'jne': 2, 'call': 2, 'add': 2}

## `0x434aa0` (8 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'push': 3, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x434ac0` (10 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 2, 'mov': 1, 'cmp': 1, 'je': 1, 'lea': 1}

## `0x434ae0` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x434b00` (99 insns, 340B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'push': 20, 'call': 12, 'pop': 12, 'test': 5}

## `0x434c60` (53 insns, 118B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'mov': 10, 'pop': 6, 'test': 4, 'jne': 4}

## `0x434ce0` (100 insns, 231B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 24, 'push': 19, 'mov': 16, 'call': 8, 'ret': 7}

## `0x434dd0` (16 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 3, 'pop': 2, 'ret': 2, 'test': 1}

## `0x434e00` (1975 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (88 CMPs)
- **Top mnemonics**: {'mov': 782, 'pop': 521, 'ret': 131, 'cmp': 88, 'push': 61}

## `0x437870` (424 insns, 1028B)
- **Verdict**: MEMORY_MOVER — many mov operations (90 MOVs)
- **Top mnemonics**: {'mov': 90, 'pop': 88, 'ret': 88, 'add': 77, 'jp': 26}

## `0x437c80` (155 insns, 371B)
- **Verdict**: IO_OTHER — invokes 6 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!GetLastError, kernel32!SetLastError, kernel32!GetLastError, kernel32!GetLastError
- **Top mnemonics**: {'push': 37, 'mov': 33, 'call': 22, 'pop': 12, 'add': 9}

## `0x437e00` (428 insns, 1630B)
- **Verdict**: IO_OTHER — invokes 3 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!GetLastError, kernel32!SetLastError
- **Top mnemonics**: {'mov': 100, 'jmp': 83, 'add': 77, 'or': 31, 'push': 25}

## `0x438460` (183 insns, 850B)
- **Verdict**: MEMORY_MOVER — many mov operations (60 MOVs)
- **Top mnemonics**: {'mov': 60, 'jmp': 50, 'add': 14, 'test': 12, 'inc': 10}

## `0x4387c0` (45 insns, 99B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!FormatMessageA
- **Top mnemonics**: {'push': 11, 'mov': 7, 'pop': 5, 'cmp': 4, 'test': 3}

## `0x4389d0` (154 insns, 427B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (14 CMPs)
- **Top mnemonics**: {'mov': 34, 'push': 23, 'je': 14, 'cmp': 14, 'pop': 14}

## `0x438b80` (114 insns, 296B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 23, 'push': 20, 'pop': 13, 'call': 9, 'movups': 9}

## `0x438cb0` (84 insns, 266B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!closesocket, ws2_32!closesocket
- **Top mnemonics**: {'push': 20, 'mov': 14, 'call': 12, 'pop': 8, 'cmp': 5}

## `0x438dc0` (43 insns, 99B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 7, 'pop': 7, 'call': 4, 'test': 2}

## `0x438e30` (18 insns, 50B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'pop': 3, 'je': 2, 'cmp': 2, 'ret': 2}

## `0x438e70` (132 insns, 344B)
- **Verdict**: MEMORY_MOVER — many mov operations (40 MOVs)
- **Top mnemonics**: {'mov': 40, 'pop': 28, 'je': 14, 'ret': 14, 'sub': 11}

## `0x438fd0` (117 insns, 353B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 28, 'push': 22, 'movups': 11, 'add': 10, 'call': 8}

## `0x439140` (45 insns, 150B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'mov': 7, 'add': 4, 'je': 3, 'cmp': 3}

## `0x4391e0` (1 insns, 5B)
- **Verdict**: THUNK — jumps to another function/trampoline
- **Top mnemonics**: {'jmp': 1}

## `0x4391f0` (82 insns, 238B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 16, 'push': 13, 'test': 7, 'cmp': 6, 'pop': 6}

## `0x4392e0` (15 insns, 40B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 4, 'lea': 2, 'call': 1, 'add': 1}

## `0x439310` (13 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1}

## `0x439330` (15 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'test': 3, 'je': 2, 'push': 1, 'jne': 1}

## `0x439360` (124 insns, 374B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!closesocket, ws2_32!closesocket
- **Top mnemonics**: {'push': 34, 'call': 20, 'mov': 17, 'pop': 10, 'lea': 10}

## `0x4394e0` (11 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1}

## `0x439500` (58 insns, 134B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 15, 'call': 5, 'pop': 5, 'add': 4}

## `0x439590` (265 insns, 728B)
- **Verdict**: MEMORY_MOVER — many mov operations (76 MOVs)
- **Top mnemonics**: {'mov': 76, 'push': 38, 'je': 21, 'test': 19, 'call': 15}

## `0x439870` (73 insns, 205B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 19, 'push': 10, 'movups': 9, 'pop': 8, 'test': 4}

## `0x439940` (83 insns, 218B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 17, 'movups': 9, 'pop': 9, 'cmp': 6, 'push': 5}

## `0x439a20` (48 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 18, 'mov': 9, 'pop': 6, 'call': 4, 'add': 3}

## `0x439a90` (7 insns, 20B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x439ab0` (23 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 3, 'cmp': 2, 'je': 2, 'call': 2}

## `0x439af0` (24 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'pop': 3, 'ret': 3, 'xor': 2}

## `0x439b30` (10 insns, 20B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 1, 'xor': 1, 'cmp': 1, 'sete': 1}

## `0x439b60` (54 insns, 142B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 17, 'call': 8, 'mov': 7, 'add': 6, 'test': 4}

## `0x439bf0` (12 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'call': 2, 'mov': 1, 'lea': 1, 'add': 1}

## `0x439c10` (12 insns, 29B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 2, 'pop': 2, 'add': 1}

## `0x439c30` (11 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x439c60` (14 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 3, 'add': 2, 'call': 1, 'xor': 1}

## `0x439c80` (257 insns, 902B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (22 CMPs)
- **Top mnemonics**: {'mov': 61, 'push': 45, 'call': 32, 'add': 23, 'cmp': 22}

## `0x43a010` (46 insns, 118B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'pop': 7, 'push': 6, 'cmp': 5, 'xor': 3}

## `0x43a090` (12 insns, 39B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 1, 'cmp': 1, 'cmovne': 1, 'pop': 1}

## `0x43a0c0` (23 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 4, 'test': 2, 'je': 2}

## `0x43a100` (23 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 4, 'test': 2, 'je': 2}

## `0x43a140` (24 insns, 59B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 4, 'pop': 4, 'call': 2, 'ret': 2}

## `0x43a180` (88 insns, 220B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'pop': 16, 'mov': 12, 'add': 12, 'ret': 8}

## `0x43a260` (374 insns, 1241B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!recv
- **Top mnemonics**: {'mov': 131, 'je': 28, 'test': 25, 'push': 22, 'pop': 20}

## `0x43a740` (9 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 1, 'cmp': 1, 'je': 1, 'pop': 1}

## `0x43a760` (11 insns, 29B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'call': 1, 'add': 1, 'pop': 1}

## `0x43a780` (37 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'pop': 7, 'call': 3, 'test': 2}

## `0x43a7d0` (65 insns, 146B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 11, 'pop': 11, 'call': 5, 'ret': 4}

## `0x43a870` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 4, 'pop': 3, 'je': 2, 'call': 2}

## `0x43a8c0` (84 insns, 217B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'pop': 16, 'push': 10, 'cmp': 8, 'je': 7}

## `0x43a9a0` (1193 insns, 3652B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 271, 'mov': 216, 'call': 121, 'add': 108, 'cmp': 65}

## `0x43b7f0` (26 insns, 54B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'pop': 4, 'add': 2, 'test': 2}

## `0x43b830` (60 insns, 145B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'push': 10, 'movups': 6, 'test': 5, 'add': 4}

## `0x43b8e0` (15 insns, 37B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'call': 2, 'mov': 1, 'lea': 1, 'add': 1}

## `0x43b910` (1109 insns, 3688B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 249, 'push': 146, 'call': 104, 'test': 97, 'add': 83}

## `0x43c780` (141 insns, 378B)
- **Verdict**: MEMORY_MOVER — many mov operations (31 MOVs)
- **Top mnemonics**: {'mov': 31, 'push': 21, 'je': 17, 'test': 15, 'call': 13}

## `0x43c900` (17 insns, 36B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'test': 2, 'pop': 2, 'je': 1}

## `0x43c930` (21 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'pop': 3, 'test': 1, 'je': 1}

## `0x43c970` (55 insns, 124B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 5, 'pop': 4, 'test': 3, 'jne': 3}

## `0x43c9f0` (63 insns, 202B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'je': 8, 'call': 8, 'add': 6}

## `0x43cac0` (30 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 6, 'call': 5, 'add': 3, 'pop': 3}

## `0x43cb20` (191 insns, 542B)
- **Verdict**: MEMORY_MOVER — many mov operations (48 MOVs)
- **Top mnemonics**: {'mov': 48, 'push': 34, 'call': 20, 'test': 17, 'add': 15}

## `0x43cd40` (21 insns, 43B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 4, 'call': 3, 'pop': 3, 'add': 1}

## `0x43cd70` (44 insns, 124B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 6, 'call': 5, 'add': 4, 'test': 3}

## `0x43cdf0` (112 insns, 298B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'call': 19, 'push': 18, 'add': 11, 'pop': 11}

## `0x43cf20` (40 insns, 92B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 8, 'xor': 4, 'call': 4, 'pop': 4}

## `0x43cf80` (107 insns, 260B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 13, 'pop': 10, 'call': 10, 'test': 7}

## `0x43d090` (80 insns, 158B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 15, 'pop': 8, 'test': 6, 'add': 5}

## `0x43d130` (29 insns, 59B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 4, 'pop': 4, 'call': 3, 'test': 2}

## `0x43d170` (68 insns, 169B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 9, 'pop': 9, 'call': 7, 'jne': 5}

## `0x43d220` (22 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 5, 'call': 4, 'pop': 3, 'add': 2}

## `0x43d260` (60 insns, 142B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'push': 6, 'pop': 4, 'add': 3, 'test': 3}

## `0x43d2f0` (122 insns, 264B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'test': 14, 'jne': 10, 'pop': 10, 'push': 9}

## `0x43d400` (13 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'xor': 1, 'cmp': 1, 'setg': 1}

## `0x43d430` (202 insns, 566B)
- **Verdict**: MEMORY_MOVER — many mov operations (67 MOVs)
- **Top mnemonics**: {'mov': 67, 'push': 30, 'test': 22, 'call': 20, 'je': 18}

## `0x43d670` (238 insns, 652B)
- **Verdict**: MEMORY_MOVER — many mov operations (61 MOVs)
- **Top mnemonics**: {'mov': 61, 'push': 37, 'call': 28, 'add': 20, 'test': 17}

## `0x43d900` (82 insns, 195B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'pop': 14, 'push': 11, 'je': 6, 'call': 6}

## `0x43d9e0` (20 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x43da20` (23 insns, 61B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'pop': 3, 'add': 2, 'jmp': 2}

## `0x43da60` (80 insns, 194B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 19, 'push': 13, 'pop': 8, 'test': 4, 'call': 4}

## `0x43db30` (120 insns, 321B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!EnterCriticalSection, kernel32!LeaveCriticalSection
- **Top mnemonics**: {'mov': 33, 'pop': 16, 'push': 15, 'call': 9, 'add': 7}

## `0x43dc80` (9 insns, 21B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x43dca0` (72 insns, 195B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 18, 'push': 12, 'pop': 8, 'xor': 4, 'call': 4}

## `0x43dd70` (64 insns, 193B)
- **Verdict**: NETWORK — invokes 3 API calls (network dominant)
- **Calls**: kernel32!EnterCriticalSection, kernel32!LeaveCriticalSection, ws2_32!closesocket
- **Top mnemonics**: {'mov': 18, 'push': 14, 'call': 11, 'add': 5, 'pop': 4}

## `0x43de40` (98 insns, 301B)
- **Verdict**: MEMORY_MOVER — many mov operations (33 MOVs)
- **Top mnemonics**: {'mov': 33, 'push': 17, 'call': 14, 'pop': 12, 'add': 7}

## `0x43df70` (7 insns, 17B)
- **Verdict**: STUB — minimal helper (17B)
- **Top mnemonics**: {'mov': 3, 'push': 1, 'add': 1, 'pop': 1, 'ret': 1}

## `0x43df90` (126 insns, 344B)
- **Verdict**: NETWORK — invokes 3 API calls (network dominant)
- **Calls**: kernel32!DeleteCriticalSection, ws2_32!closesocket, kernel32!InitializeCriticalSectionEx
- **Top mnemonics**: {'push': 33, 'mov': 30, 'call': 18, 'pop': 11, 'add': 10}

## `0x43e0f0` (82 insns, 236B)
- **Verdict**: NETWORK — invokes 7 API calls (network dominant)
- **Calls**: ws2_32!WSAGetLastError, ws2_32!WSAGetLastError, kernel32!EnterCriticalSection, kernel32!LeaveCriticalSection, ws2_32!send
- **Top mnemonics**: {'push': 21, 'mov': 17, 'call': 13, 'lea': 5, 'test': 4}

## `0x43e1e0` (24 insns, 65B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 5, 'pop': 3, 'test': 2, 'xor': 1}

## `0x43e230` (51 insns, 139B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 10, 'call': 5, 'add': 5, 'test': 5}

## `0x43e2c0` (36 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'pop': 6, 'add': 4, 'test': 2}

## `0x43e310` (7 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Top mnemonics**: {'mov': 4, 'push': 1, 'pop': 1, 'ret': 1}

## `0x43e320` (44 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'pop': 8, 'test': 4, 'push': 3, 'ret': 3}

## `0x43e380` (138 insns, 412B)
- **Verdict**: MEMORY_MOVER — many mov operations (42 MOVs)
- **Top mnemonics**: {'mov': 42, 'pop': 12, 'movzx': 11, 'cmp': 9, 'add': 7}

## `0x43e520` (45 insns, 97B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 9, 'pop': 4, 'add': 3, 'test': 2}

## `0x43e590` (136 insns, 361B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 31, 'push': 16, 'add': 12, 'pop': 12, 'cmp': 11}

## `0x43e700` (19 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'or': 3, 'pop': 2, 'ret': 2, 'push': 1}

## `0x43e730` (48 insns, 138B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 12, 'push': 10, 'call': 6, 'add': 4, 'pop': 4}

## `0x43e7c0` (37 insns, 100B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'call': 6, 'add': 4, 'pop': 3}

## `0x43e830` (42 insns, 92B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'pop': 8, 'push': 6, 'test': 3, 'ret': 3}

## `0x43e890` (185 insns, 461B)
- **Verdict**: MEMORY_MOVER — many mov operations (48 MOVs)
- **Top mnemonics**: {'mov': 48, 'pop': 33, 'push': 24, 'call': 16, 'test': 14}

## `0x43ea60` (113 insns, 316B)
- **Verdict**: MEMORY_MOVER — many mov operations (36 MOVs)
- **Top mnemonics**: {'mov': 36, 'push': 14, 'pop': 12, 'call': 12, 'test': 8}

## `0x43eba0` (32 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'pop': 4, 'push': 3, 'test': 2, 'ret': 2}

## `0x43ebf0` (9 insns, 21B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x43ec10` (36 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'pop': 5, 'push': 4, 'je': 4, 'test': 3}

## `0x43ec60` (47 insns, 105B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 9, 'pop': 8, 'call': 4, 'test': 4}

## `0x43ecd0` (20 insns, 54B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 5, 'call': 2, 'pop': 2, 'lea': 1}

## `0x43ed10` (43 insns, 141B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 11, 'call': 10, 'add': 5, 'pop': 3}

## `0x43eda0` (69 insns, 190B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'test': 9, 'je': 9, 'push': 6, 'cmp': 6}

## `0x43ee60` (314 insns, 888B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 72, 'push': 56, 'test': 31, 'call': 29, 'jne': 26}

## `0x43f1e0` (98 insns, 215B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 23, 'mov': 21, 'pop': 13, 'add': 8, 'call': 7}

## `0x43f2c0` (54 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 8, 'push': 7, 'test': 4, 'lea': 3}

## `0x43f330` (196 insns, 497B)
- **Verdict**: MEMORY_MOVER — many mov operations (40 MOVs)
- **Top mnemonics**: {'push': 42, 'mov': 40, 'add': 20, 'pop': 18, 'test': 10}

## `0x43f530` (54 insns, 117B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'test': 5, 'je': 5, 'inc': 5, 'push': 4}

## `0x43f5b0` (65 insns, 123B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'mov': 10, 'pop': 10, 'test': 4, 'je': 4}

## `0x43f630` (48 insns, 124B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 9, 'pop': 8, 'call': 7, 'add': 4}

## `0x43f6b0` (35 insns, 84B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 6, 'mov': 5, 'cmp': 4, 'jne': 3, 'ret': 3}

## `0x43f710` (41 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 9, 'pop': 6, 'call': 3, 'add': 3}

## `0x43f770` (34 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'sub': 2, 'add': 2, 'adc': 2, 'test': 2}

## `0x43f7d0` (16 insns, 41B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 3, 'call': 2, 'add': 1}

## `0x43f800` (50 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'pop': 9, 'mov': 6, 'ret': 5, 'call': 3}

## `0x43f870` (34 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'pop': 6, 'mov': 4, 'jne': 3, 'ret': 3}

## `0x43f8c0` (80 insns, 184B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 15, 'pop': 11, 'add': 7, 'call': 5}

## `0x43f980` (91 insns, 250B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 14, 'cmp': 10, 'je': 8, 'pop': 8}

## `0x43fa80` (98 insns, 246B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'push': 16, 'add': 9, 'pop': 8, 'cmp': 6}

## `0x43fb80` (194 insns, 520B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 49, 'mov': 27, 'add': 21, 'call': 15, 'test': 11}

## `0x43fd90` (67 insns, 164B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 12, 'pop': 12, 'add': 4, 'call': 4}

## `0x43fe40` (49 insns, 101B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 10, 'push': 8, 'mov': 7, 'jne': 5, 'test': 4}

## `0x43feb0` (32 insns, 120B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 5, 'call': 3, 'pop': 3, 'add': 2}

## `0x43ff30` (36 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'test': 4, 'je': 4, 'pop': 4}

## `0x43ff90` (56 insns, 114B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'test': 7, 'jne': 4, 'pop': 4}

## `0x440010` (64 insns, 135B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'test': 8, 'pop': 6, 'push': 5, 'jne': 3}

## `0x4400a0` (18 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 5, 'test': 1, 'cmovne': 1, 'cmove': 1}

## `0x4400e0` (43 insns, 97B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 11, 'push': 10, 'mov': 9, 'call': 3, 'ret': 3}

## `0x440150` (10 insns, 21B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'pop': 2, 'push': 1, 'test': 1, 'je': 1}

## `0x440170` (62 insns, 158B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 12, 'pop': 8, 'call': 5, 'xor': 4}

## `0x440210` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 2, 'cmp': 1, 'je': 1, 'call': 1}

## `0x440230` (27 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 7, 'pop': 3, 'test': 2, 'je': 2}

## `0x440280` (50 insns, 126B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 12, 'mov': 8, 'call': 5, 'add': 4, 'pop': 4}

## `0x440300` (79 insns, 248B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 21, 'call': 8, 'add': 6, 'pop': 4}

## `0x440400` (53 insns, 148B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 11, 'je': 6, 'cmp': 5, 'call': 4}

## `0x4404a0` (81 insns, 203B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 17, 'mov': 16, 'call': 8, 'pop': 8, 'je': 7}

## `0x440570` (63 insns, 181B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 17, 'push': 7, 'movups': 6, 'cmp': 4, 'pop': 4}

## `0x440630` (111 insns, 316B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 27, 'push': 16, 'call': 8, 'cmp': 8, 'add': 7}

## `0x440770` (40 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'mov': 7, 'call': 6, 'add': 4, 'test': 3}

## `0x4407d0` (6 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 3, 'push': 1, 'pop': 1, 'ret': 1}

## `0x4407f0` (102 insns, 248B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 23, 'pop': 14, 'call': 8, 'add': 7}

## `0x4408f0` (1 insns, 5B)
- **Verdict**: THUNK — jumps to another function/trampoline
- **Top mnemonics**: {'jmp': 1}

## `0x440900` (29 insns, 99B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'cmp': 3, 'je': 3, 'jmp': 2}

## `0x440970` (23 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 4, 'test': 2, 'pop': 2, 'lea': 1}

## `0x4409b0` (44 insns, 97B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'pop': 6, 'mov': 5, 'call': 4, 'add': 4}

## `0x440a20` (31 insns, 72B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'lea': 3, 'call': 3, 'test': 3}

## `0x440a70` (121 insns, 387B)
- **Verdict**: MEMORY_MOVER — many mov operations (39 MOVs)
- **Top mnemonics**: {'mov': 39, 'push': 16, 'pop': 12, 'call': 7, 'xor': 6}

## `0x440c30` (22 insns, 55B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'call': 3, 'pop': 3, 'add': 2}

## `0x440c70` (23 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 5, 'call': 3, 'pop': 3, 'add': 2}

## `0x440cb0` (2 insns, 4B)
- **Verdict**: STUB — minimal helper (4B)
- **Top mnemonics**: {'or': 1, 'ret': 1}

## `0x440cc0` (22 insns, 52B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 4, 'call': 3, 'pop': 3, 'add': 2}

## `0x440d10` (21 insns, 51B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 4, 'call': 3, 'add': 2, 'pop': 2}

## `0x440d50` (32 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 4, 'call': 4, 'pop': 4, 'ret': 3}

## `0x440da0` (79 insns, 229B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 19, 'mov': 9, 'call': 8, 'add': 8, 'test': 8}

## `0x440e90` (177 insns, 441B)
- **Verdict**: MEMORY_MOVER — many mov operations (52 MOVs)
- **Top mnemonics**: {'mov': 52, 'pop': 36, 'test': 16, 'call': 16, 'push': 12}

## `0x441050` (65 insns, 244B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'call': 16, 'push': 11, 'add': 8, 'pop': 3}

## `0x441150` (23 insns, 62B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'pop': 3, 'ret': 3, 'cmp': 2, 'jne': 2}

## `0x4411e0` (102 insns, 268B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 24, 'push': 19, 'pop': 11, 'call': 10, 'add': 10}

## `0x4412f0` (14 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x441320` (37 insns, 102B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 8, 'push': 6, 'add': 3, 'call': 2}

## `0x441390` (14 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x4413c0` (65 insns, 155B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'pop': 14, 'push': 12, 'call': 6, 'ret': 5}

## `0x441460` (14 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x441490` (14 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x4414c0` (33 insns, 120B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 5, 'call': 3, 'pop': 3, 'test': 2}

## `0x441540` (33 insns, 76B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'pop': 8, 'push': 7, 'call': 3, 'add': 2}

## `0x441590` (90 insns, 237B)
- **Verdict**: MEMORY_MOVER — many mov operations (31 MOVs)
- **Top mnemonics**: {'mov': 31, 'push': 16, 'pop': 12, 'call': 8, 'add': 6}

## `0x441680` (39 insns, 86B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 8, 'test': 3, 'pop': 3, 'call': 2}

## `0x4416e0` (15 insns, 36B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'test': 2, 'je': 2, 'call': 1}

## `0x441710` (155 insns, 470B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (14 CMPs)
- **Top mnemonics**: {'mov': 51, 'cmp': 14, 'pop': 14, 'push': 12, 'je': 12}

## `0x4418f0` (207 insns, 664B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 85, 'push': 21, 'call': 21, 'add': 16, 'cmp': 11}

## `0x441b90` (27 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'pop': 4, 'push': 3, 'je': 2, 'cmp': 2}

## `0x441bd0` (15 insns, 37B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 4, 'call': 2, 'pop': 2, 'add': 1}

## `0x441c00` (381 insns, 1093B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (34 CMPs)
- **Top mnemonics**: {'mov': 93, 'push': 55, 'call': 36, 'cmp': 34, 'add': 29}

## `0x442070` (59 insns, 169B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 8, 'pop': 8, 'test': 5, 'je': 4}

## `0x442120` (31 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'cmp': 3, 'pop': 3, 'ret': 3}

## `0x442180` (44 insns, 117B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 9, 'push': 7, 'pop': 7, 'add': 4, 'jne': 3}

## `0x442200` (91 insns, 229B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 13, 'pop': 12, 'call': 7, 'je': 6}

## `0x4422f0` (55 insns, 236B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 19, 'push': 10, 'call': 4, 'movups': 4, 'je': 3}

## `0x4423e0` (99 insns, 333B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 28, 'push': 17, 'call': 17, 'pop': 11, 'add': 9}

## `0x442530` (80 insns, 562B)
- **Verdict**: MEMORY_MOVER — many mov operations (55 MOVs)
- **Top mnemonics**: {'mov': 55, 'push': 9, 'call': 5, 'pop': 4, 'lea': 3}

## `0x442770` (46 insns, 178B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 7, 'call': 6, 'add': 4, 'pop': 4}

## `0x442830` (21 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'pop': 4, 'ret': 4, 'sub': 3, 'je': 3}

## `0x442870` (167 insns, 670B)
- **Verdict**: MEMORY_MOVER — many mov operations (48 MOVs)
- **Top mnemonics**: {'mov': 48, 'call': 41, 'push': 37, 'add': 20, 'je': 7}

## `0x442b10` (78 insns, 189B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 19, 'mov': 18, 'pop': 12, 'call': 6, 'add': 4}

## `0x442bd0` (59 insns, 169B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'mov': 12, 'call': 8, 'test': 6, 'je': 6}

## `0x442c80` (106 insns, 338B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 25, 'push': 20, 'pop': 15, 'call': 11, 'add': 8}

## `0x442de0` (28 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'call': 5, 'pop': 3, 'add': 2}

## `0x442e50` (273 insns, 675B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 81, 'push': 32, 'call': 22, 'je': 21, 'test': 21}

## `0x443100` (21 insns, 50B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'call': 2, 'add': 2, 'pop': 2}

## `0x443140` (30 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 7, 'cmp': 4, 'je': 4, 'jmp': 3}

## `0x4431b0` (232 insns, 1099B)
- **Verdict**: MEMORY_MOVER — many mov operations (91 MOVs)
- **Top mnemonics**: {'mov': 91, 'call': 64, 'push': 38, 'add': 30, 'lea': 3}

## `0x443600` (211 insns, 745B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (23 CMPs)
- **Top mnemonics**: {'mov': 47, 'add': 27, 'pop': 24, 'cmp': 23, 'ret': 22}

## `0x4438f0` (25 insns, 74B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 4, 'pop': 3, 'add': 2, 'call': 2}

## `0x443940` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'call': 2, 'mov': 1, 'add': 1, 'pop': 1}

## `0x443960` (55 insns, 158B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'call': 9, 'mov': 6, 'add': 6, 'je': 5}

## `0x443a00` (17 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 2, 'pop': 2, 'call': 1, 'add': 1}

## `0x443a30` (50 insns, 131B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 7, 'cmp': 5, 'pop': 5, 'je': 4}

## `0x443ac0` (90 insns, 199B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'test': 15, 'mov': 12, 'jne': 10, 'pop': 8, 'je': 7}

## `0x443b90` (48 insns, 114B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 11, 'mov': 9, 'pop': 6, 'movups': 4, 'cmp': 3}

## `0x443c10` (69 insns, 180B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 16, 'mov': 14, 'pop': 8, 'call': 7, 'add': 4}

## `0x443cd0` (23 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 6, 'push': 5, 'mov': 5, 'ret': 2, 'call': 1}

## `0x443d00` (642 insns, 2129B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 133, 'test': 73, 'jne': 70, 'push': 69, 'cmp': 60}

## `0x444560` (219 insns, 861B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 81, 'push': 23, 'call': 18, 'pop': 13, 'je': 12}

## `0x4448c0` (30 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 5, 'je': 4, 'test': 3, 'call': 2}

## `0x444920` (63 insns, 185B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 14, 'call': 9, 'add': 4, 'test': 4}

## `0x4449e0` (297 insns, 958B)
- **Verdict**: MEMORY_MOVER — many mov operations (56 MOVs)
- **Top mnemonics**: {'push': 72, 'mov': 56, 'call': 34, 'add': 26, 'test': 24}

## `0x444da0` (62 insns, 201B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 8, 'pop': 7, 'call': 5, 'jne': 3}

## `0x444e70` (26 insns, 69B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'pop': 3, 'test': 2, 'call': 2}

## `0x444ec0` (130 insns, 332B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 31, 'push': 15, 'cmp': 11, 'test': 9, 'je': 9}

## `0x445010` (90 insns, 267B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 24, 'push': 18, 'call': 9, 'lea': 7, 'test': 7}

## `0x445120` (353 insns, 1129B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'push': 90, 'mov': 84, 'call': 39, 'add': 28, 'test': 20}

## `0x445590` (271 insns, 939B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'mov': 87, 'push': 38, 'call': 35, 'add': 22, 'test': 22}

## `0x445940` (47 insns, 131B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 10, 'xor': 4, 'call': 4, 'pop': 4}

## `0x4459d0` (252 insns, 797B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 84, 'push': 37, 'call': 25, 'pop': 20, 'je': 18}

## `0x445cf0` (177 insns, 472B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 39, 'push': 26, 'call': 17, 'test': 13, 'je': 13}

## `0x445ed0` (110 insns, 280B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 28, 'push': 22, 'pop': 12, 'call': 7, 'add': 7}

## `0x445ff0` (305 insns, 917B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 100, 'push': 52, 'pop': 36, 'call': 20, 'cmp': 15}

## `0x446390` (204 insns, 1000B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 93, 'call': 45, 'push': 30, 'add': 20, 'movups': 4}

## `0x446780` (492 insns, 1852B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (25 CMPs)
- **Top mnemonics**: {'mov': 145, 'push': 93, 'call': 51, 'add': 42, 'je': 36}

## `0x446ec0` (96 insns, 222B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 18, 'pop': 12, 'je': 11, 'test': 7}

## `0x446fa0` (60 insns, 418B)
- **Verdict**: MEMORY_MOVER — many mov operations (42 MOVs)
- **Top mnemonics**: {'mov': 42, 'push': 6, 'call': 5, 'pop': 3, 'add': 2}

## `0x447150` (117 insns, 305B)
- **Verdict**: MEMORY_MOVER — many mov operations (38 MOVs)
- **Top mnemonics**: {'mov': 38, 'or': 19, 'add': 13, 'pop': 11, 'ret': 10}

## `0x447290` (272 insns, 753B)
- **Verdict**: MEMORY_MOVER — many mov operations (98 MOVs)
- **Top mnemonics**: {'mov': 98, 'add': 36, 'xor': 27, 'pop': 27, 'ret': 27}

## `0x447590` (190 insns, 599B)
- **Verdict**: MEMORY_MOVER — many mov operations (96 MOVs)
- **Top mnemonics**: {'mov': 96, 'add': 17, 'pop': 17, 'ret': 17, 'xor': 16}

## `0x4477f0` (262 insns, 809B)
- **Verdict**: MEMORY_MOVER — many mov operations (74 MOVs)
- **Top mnemonics**: {'mov': 74, 'add': 36, 'pop': 27, 'ret': 17, 'xor': 15}

## `0x447b20` (24 insns, 55B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 5, 'pop': 4, 'call': 3, 'add': 2}

## `0x447b60` (27 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 6, 'call': 4, 'pop': 3, 'add': 2}

## `0x447bb0` (65 insns, 187B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 10, 'lea': 8, 'call': 4, 'sub': 3}

## `0x447c70` (64 insns, 210B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 11, 'lea': 8, 'cmp': 5, 'jne': 4}

## `0x447d50` (19 insns, 41B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 2, 'test': 2, 'jne': 2, 'pop': 2}

## `0x447d80` (19 insns, 42B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'cmp': 3, 'je': 2, 'pop': 2, 'ret': 2}

## `0x447db0` (24 insns, 71B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!recv, ws2_32!WSAGetLastError
- **Top mnemonics**: {'mov': 8, 'push': 5, 'call': 2, 'cmp': 2, 'pop': 2}

## `0x447e00` (149 insns, 443B)
- **Verdict**: NETWORK — invokes 4 API calls (network dominant)
- **Calls**: ws2_32!recv, ws2_32!WSAGetLastError, ws2_32!send, ws2_32!WSAGetLastError
- **Top mnemonics**: {'mov': 48, 'push': 34, 'pop': 20, 'call': 15, 'xor': 8}

## `0x447fc0` (43 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 9, 'pop': 6, 'xor': 2, 'cmp': 2}

## `0x448030` (40 insns, 104B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 8, 'pop': 3, 'xor': 2, 'cmp': 2}

## `0x4480a0` (22 insns, 53B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 7, 'xor': 1, 'cmp': 1, 'lea': 1}

## `0x4480e0` (50 insns, 138B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 7, 'call': 6, 'pop': 5, 'add': 4}

## `0x448170` (78 insns, 219B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!recv
- **Top mnemonics**: {'mov': 22, 'push': 15, 'pop': 8, 'add': 6, 'test': 6}

## `0x448250` (54 insns, 139B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 8, 'pop': 7, 'add': 4, 'cmp': 3}

## `0x4482e0` (85 insns, 243B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 12, 'pop': 12, 'add': 6, 'lea': 5}

## `0x4483e0` (173 insns, 445B)
- **Verdict**: MEMORY_MOVER — many mov operations (39 MOVs)
- **Top mnemonics**: {'push': 40, 'mov': 39, 'pop': 28, 'call': 14, 'add': 11}

## `0x4485a0` (349 insns, 1246B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!WSASetLastError
- **Top mnemonics**: {'mov': 83, 'push': 72, 'call': 30, 'cmp': 23, 'pop': 20}

## `0x448a80` (120 insns, 348B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 38, 'push': 22, 'pop': 12, 'call': 10, 'test': 6}

## `0x448be0` (106 insns, 275B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 26, 'pop': 12, 'xor': 9, 'sub': 7, 'movups': 7}

## `0x448d00` (47 insns, 117B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 7, 'pop': 6, 'test': 4, 'je': 3}

## `0x448d80` (61 insns, 145B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: ws2_32!ntohs, ws2_32!ntohs
- **Top mnemonics**: {'push': 13, 'mov': 13, 'pop': 9, 'movzx': 5, 'call': 5}

## `0x448e20` (48 insns, 154B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: ws2_32!getsockopt, ws2_32!setsockopt
- **Top mnemonics**: {'push': 15, 'mov': 10, 'test': 3, 'call': 3, 'lea': 3}

## `0x448ec0` (178 insns, 569B)
- **Verdict**: NETWORK — invokes 4 API calls (network dominant)
- **Calls**: ws2_32!getpeername, ws2_32!WSAGetLastError, ws2_32!getsockname, ws2_32!WSAGetLastError
- **Top mnemonics**: {'push': 50, 'mov': 28, 'call': 25, 'pop': 20, 'lea': 15}

## `0x449100` (41 insns, 213B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 24, 'movups': 8, 'movq': 4, 'movzx': 2, 'push': 1}

## `0x4491e0` (49 insns, 135B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!closesocket
- **Top mnemonics**: {'push': 14, 'mov': 8, 'call': 7, 'pop': 6, 'je': 3}

## `0x449270` (130 insns, 398B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!socket
- **Top mnemonics**: {'mov': 41, 'push': 21, 'cmp': 11, 'pop': 10, 'call': 9}

## `0x449400` (39 insns, 82B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'pop': 6, 'mov': 4, 'test': 4, 'call': 3}

## `0x449460` (36 insns, 104B)
- **Verdict**: NETWORK — invokes 3 API calls (network dominant)
- **Calls**: kernel32!SleepEx, ws2_32!getsockopt, ws2_32!WSAGetLastError
- **Top mnemonics**: {'mov': 9, 'push': 8, 'je': 4, 'call': 3, 'test': 3}

## `0x4494d0` (77 insns, 221B)
- **Verdict**: NETWORK — invokes 3 API calls (network dominant)
- **Calls**: ws2_32!setsockopt, ws2_32!WSAIoctl, ws2_32!WSAGetLastError
- **Top mnemonics**: {'push': 26, 'mov': 15, 'call': 9, 'pop': 6, 'xor': 4}

## `0x4495b0` (288 insns, 917B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!connect, ws2_32!WSAGetLastError
- **Top mnemonics**: {'push': 66, 'mov': 59, 'call': 36, 'pop': 28, 'cmp': 18}

## `0x449950` (413 insns, 1433B)
- **Verdict**: NETWORK — invokes 10 API calls (network dominant)
- **Calls**: ws2_32!htons, ws2_32!htons, ws2_32!htons, ws2_32!htons, ws2_32!bind
- **Top mnemonics**: {'push': 97, 'mov': 97, 'call': 40, 'lea': 25, 'pop': 24}

## `0x449ef0` (77 insns, 215B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 27, 'push': 9, 'je': 7, 'cmp': 6, 'test': 5}

## `0x449fd0` (79 insns, 252B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 18, 'mov': 14, 'pop': 10, 'cmp': 7, 'jmp': 5}

## `0x44a0d0` (25 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 6, 'call': 3, 'pop': 3, 'add': 2}

## `0x44a120` (37 insns, 115B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!setsockopt, ws2_32!WSAGetLastError
- **Top mnemonics**: {'push': 13, 'mov': 8, 'call': 5, 'xor': 2, 'lea': 2}

## `0x44a1a0` (13 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x44a1c0` (5 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x44a1d0` (5 insns, 8B)
- **Verdict**: STUB — minimal helper (8B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x44a1e0` (6 insns, 13B)
- **Verdict**: STUB — minimal helper (13B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'and': 1, 'pop': 1, 'ret': 1}

## `0x44a1f0` (5 insns, 8B)
- **Verdict**: STUB — minimal helper (8B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x44a200` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 8, 'pop': 6, 'add': 5, 'test': 4}

## `0x44a270` (144 insns, 421B)
- **Verdict**: MEMORY_MOVER — many mov operations (53 MOVs)
- **Top mnemonics**: {'mov': 53, 'push': 24, 'call': 12, 'pop': 12, 'add': 10}

## `0x44a420` (13 insns, 38B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'lea': 2, 'pop': 2, 'call': 1}

## `0x44a450` (61 insns, 201B)
- **Verdict**: NETWORK — invokes 4 API calls (network dominant)
- **Calls**: ws2_32!WSAStartup, ws2_32!WSACleanup, kernel32!GetProcAddress, kernel32!QueryPerformanceFrequency
- **Top mnemonics**: {'mov': 12, 'push': 11, 'call': 9, 'test': 6, 'xor': 4}

## `0x44a520` (116 insns, 356B)
- **Verdict**: IO_OTHER — invokes 6 API calls (io_other dominant)
- **Calls**: kernel32!VerSetConditionMask, kernel32!VerSetConditionMask, kernel32!VerSetConditionMask, kernel32!VerSetConditionMask, kernel32!VerSetConditionMask
- **Top mnemonics**: {'push': 31, 'mov': 30, 'call': 9, 'jmp': 6, 'pop': 6}

## `0x44a690` (163 insns, 401B)
- **Verdict**: IO_OTHER — invokes 7 API calls (io_other dominant)
- **Calls**: kernel32!GetModuleHandleW, kernel32!GetProcAddress, kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!GetSystemDirectoryW
- **Top mnemonics**: {'mov': 35, 'push': 29, 'pop': 22, 'call': 18, 'test': 13}

## `0x44a830` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x44a840` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x44a850` (47 insns, 102B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 9, 'call': 4, 'pop': 4, 'test': 3}

## `0x44a8c0` (20 insns, 46B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'pop': 3, 'test': 2, 'je': 2, 'ret': 2}

## `0x44a8f0` (65 insns, 141B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 8, 'pop': 8, 'test': 5, 'call': 4}

## `0x44a980` (12 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'lea': 2, 'pop': 2, 'ret': 2, 'push': 1}

## `0x44a9a0` (27 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'pop': 4, 'sub': 2, 'cmp': 1}

## `0x44a9e0` (9 insns, 21B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 1, 'xor': 1, 'cmp': 1, 'cmovne': 1}

## `0x44aa00` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 2, 'call': 1, 'add': 1, 'pop': 1}

## `0x44aa20` (9 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 3, 'push': 1, 'neg': 1, 'sbb': 1, 'and': 1}

## `0x44aa40` (45 insns, 116B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 7, 'pop': 6, 'call': 4, 'ret': 3}

## `0x44aac0` (106 insns, 270B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 18, 'test': 10, 'pop': 8, 'call': 7}

## `0x44abd0` (59 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 13, 'pop': 7, 'call': 6, 'test': 3}

## `0x44ac60` (97 insns, 266B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'push': 11, 'test': 11, 'add': 10, 'pop': 8}

## `0x44ad70` (48 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 9, 'pop': 8, 'call': 6, 'add': 4}

## `0x44ade0` (49 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 9, 'pop': 8, 'je': 6, 'test': 5}

## `0x44ae50` (33 insns, 72B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 7, 'pop': 5, 'test': 3, 'ret': 2}

## `0x44aea0` (32 insns, 69B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 6, 'pop': 5, 'test': 3, 'ret': 2}

## `0x44aef0` (20 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 2, 'call': 2, 'or': 2, 'lea': 1}

## `0x44af30` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 1, 'lea': 1, 'call': 1, 'add': 1}

## `0x44af50` (11 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 1, 'lea': 1, 'call': 1, 'add': 1}

## `0x44af70` (34 insns, 89B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 5, 'cmp': 2, 'je': 2, 'pop': 2}

## `0x44afd0` (53 insns, 158B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 8, 'pop': 6, 'call': 5, 'cmp': 4}

## `0x44b070` (52 insns, 157B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 8, 'pop': 6, 'call': 5, 'cmp': 4}

## `0x44b110` (41 insns, 88B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 6, 'push': 5, 'mov': 5, 'test': 3, 'lea': 3}

## `0x44b170` (81 insns, 183B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'add': 49, 'push': 8, 'mov': 5, 'pop': 4, 'call': 2}

## `0x44b230` (486 insns, 1672B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (14 CMPs)
- **Top mnemonics**: {'mov': 146, 'lea': 60, 'add': 45, 'or': 41, 'jmp': 39}

## `0x44b8c0` (918 insns, 3412B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 297, 'push': 72, 'test': 70, 'je': 66, 'call': 51}

## `0x44c620` (17 insns, 36B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'inc': 2, 'pop': 2, 'ret': 2, 'push': 1}

## `0x44c650` (93 insns, 226B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 24, 'pop': 17, 'push': 12, 'call': 7, 'test': 5}

## `0x44c740` (81 insns, 247B)
- **Verdict**: IO_OTHER — invokes 6 API calls (io_other dominant)
- **Calls**: kernel32!AcquireSRWLockExclusive, kernel32!ReleaseSRWLockExclusive, kernel32!AcquireSRWLockExclusive, kernel32!ReleaseSRWLockExclusive, kernel32!WakeAllConditionVariable
- **Top mnemonics**: {'mov': 25, 'push': 19, 'pop': 10, 'call': 8, 'ret': 5}

## `0x44c840` (70 insns, 170B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'neg': 6, 'or': 4, 'push': 3, 'xor': 3}

## `0x44c8f0` (43 insns, 104B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'div': 3, 'push': 2, 'or': 2, 'jne': 2}

## `0x44cdb7` (26 insns, 64B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 4, 'pop': 4, 'test': 3, 'call': 3}

## `0x44ce00` (315 insns, 775B)
- **Verdict**: MEMORY_MOVER — many mov operations (98 MOVs)
- **Top mnemonics**: {'mov': 98, 'push': 59, 'call': 38, 'pop': 36, 'test': 16}

## `0x44d110` (102 insns, 280B)
- **Verdict**: MEMORY_MOVER — many mov operations (36 MOVs)
- **Top mnemonics**: {'mov': 36, 'call': 18, 'push': 15, 'pop': 11, 'ret': 5}

## `0x44d230` (100 insns, 261B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 29, 'mov': 12, 'call': 9, 'pop': 8, 'test': 6}

## `0x44dc40` (11 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'pop': 3, 'mov': 1, 'lea': 1, 'movzx': 1}

## `0x44dc60` (23 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'pop': 5, 'mov': 4, 'cmp': 2, 'je': 1}

## `0x44dc90` (11 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'pop': 3, 'mov': 1, 'lea': 1, 'movzx': 1}

## `0x44dcb0` (23 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'pop': 5, 'mov': 4, 'cmp': 2, 'je': 1}

## `0x44dce0` (5 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'ret': 1}

## `0x44dcf0` (18 insns, 42B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'pop': 2, 'ret': 2, 'sub': 1}

## `0x44dd20` (218 insns, 553B)
- **Verdict**: MEMORY_MOVER — many mov operations (58 MOVs)
- **Top mnemonics**: {'mov': 58, 'push': 40, 'call': 27, 'pop': 27, 'test': 10}

## `0x44e260` (94 insns, 275B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 22, 'lea': 14, 'call': 8, 'cmp': 3}

## `0x44e810` (24 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'lea': 2, 'movsd': 2, 'sub': 1}

## `0x44e940` (158 insns, 427B)
- **Verdict**: MEMORY_MOVER — many mov operations (47 MOVs)
- **Top mnemonics**: {'mov': 47, 'call': 22, 'push': 19, 'pop': 14, 'je': 12}

## `0x44ed80` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x44edf0` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x44ee60` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x44eed0` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x44f3a0` (635 insns, 1715B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (35 CMPs)
- **Top mnemonics**: {'mov': 198, 'push': 120, 'call': 61, 'lea': 43, 'cmp': 35}

## `0x44fa80` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x44faa0` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x44fac0` (20 insns, 54B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 4, 'call': 4, 'ret': 2, 'leave': 1}

## `0x44fb00` (104 insns, 305B)
- **Verdict**: MEMORY_MOVER — many mov operations (32 MOVs)
- **Top mnemonics**: {'mov': 32, 'call': 19, 'push': 14, 'pop': 9, 'test': 6}

## `0x44fc50` (12 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 2, 'pop': 2, 'ret': 1}

## `0x44fc70` (9 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 4, 'push': 2, 'pop': 2, 'ret': 1}

## `0x44fc90` (1370 insns, 3921B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (148 CMPs)
- **Top mnemonics**: {'mov': 434, 'call': 152, 'cmp': 148, 'push': 145, 'jne': 93}

## `0x451670` (11 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'pop': 2, 'call': 1, 'ret': 1}

## `0x451690` (33 insns, 76B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 9, 'pop': 6, 'call': 3, 'ret': 2}

## `0x4516e0` (24 insns, 58B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'pop': 3, 'call': 2, 'ret': 2}

## `0x451720` (204 insns, 511B)
- **Verdict**: MEMORY_MOVER — many mov operations (76 MOVs)
- **Top mnemonics**: {'mov': 76, 'push': 42, 'pop': 18, 'call': 14, 'ret': 9}

## `0x451924` (49 insns, 125B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 11, 'pop': 8, 'ret': 4, 'call': 3}

## `0x451a70` (110 insns, 323B)
- **Verdict**: MEMORY_MOVER — many mov operations (50 MOVs)
- **Top mnemonics**: {'mov': 50, 'push': 15, 'call': 13, 'pop': 11, 'lea': 5}

## `0x451bb8` (41 insns, 97B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 6, 'pop': 6, 'lea': 6, 'call': 2}

## `0x451c20` (2 insns, 6B)
- **Verdict**: STUB — minimal helper (6B)
- **Top mnemonics**: {'or': 1, 'ret': 1}

## `0x451c40` (23 insns, 51B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 2, 'call': 2, 'pop': 2, 'or': 1}

## `0x451c80` (192 insns, 475B)
- **Verdict**: MEMORY_MOVER — many mov operations (69 MOVs)
- **Top mnemonics**: {'mov': 69, 'push': 15, 'test': 14, 'sub': 8, 'jl': 8}

## `0x451e60` (12 insns, 37B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 1, 'xor': 1, 'pop': 1, 'ret': 1}

## `0x451e90` (12 insns, 37B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 1, 'xor': 1, 'pop': 1, 'ret': 1}

## `0x451ee0` (45 insns, 122B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 10, 'pop': 6, 'call': 5, 'je': 3}

## `0x451f5f` (35 insns, 103B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 4, 'call': 4, 'pop': 4, 'xor': 3}

## `0x451fd0` (123 insns, 300B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 27, 'push': 23, 'lea': 12, 'pop': 9, 'call': 8}

## `0x452100` (344 insns, 856B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (28 CMPs)
- **Top mnemonics**: {'mov': 87, 'push': 47, 'cmp': 28, 'call': 23, 'lea': 20}

## `0x452460` (165 insns, 424B)
- **Verdict**: MEMORY_MOVER — many mov operations (46 MOVs)
- **Top mnemonics**: {'mov': 46, 'push': 30, 'test': 10, 'cmp': 9, 'je': 9}

## `0x452610` (52 insns, 139B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 11, 'call': 4, 'pop': 4, 'je': 2}

## `0x4526a0` (33 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 5, 'jne': 3, 'pop': 3, 'cmp': 2}

## `0x4526f0` (27 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 4, 'call': 3, 'cmp': 2}

## `0x452730` (200 insns, 470B)
- **Verdict**: MEMORY_MOVER — many mov operations (74 MOVs)
- **Top mnemonics**: {'mov': 74, 'push': 35, 'pop': 17, 'call': 12, 'lea': 10}

## `0x452910` (56 insns, 148B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'push': 8, 'pop': 8, 'test': 3, 'je': 3}

## `0x452ed0` (65 insns, 186B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 11, 'cmp': 7, 'sub': 4, 'shr': 4, 'je': 4}

## `0x452f90` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x452fa0` (97 insns, 264B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 16, 'pop': 9, 'je': 7, 'add': 7, 'jne': 6}

## `0x4530b0` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x4530c0` (98 insns, 277B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 16, 'pop': 9, 'add': 8, 'je': 7, 'jne': 6}

## `0x4531e0` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x4531f0` (107 insns, 294B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 18, 'pop': 12, 'sub': 10, 'je': 8, 'test': 5}

## `0x453320` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x453330` (107 insns, 296B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 18, 'pop': 12, 'sub': 11, 'je': 8, 'test': 5}

## `0x453460` (59 insns, 153B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 11, 'pop': 7, 'cmp': 4, 'je': 3}

## `0x453500` (190 insns, 550B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 48, 'cmp': 22, 'push': 13, 'add': 12, 'jne': 11}

## `0x453730` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x453740` (604 insns, 1658B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 155, 'cmp': 55, 'push': 50, 'pop': 44, 'add': 40}

## `0x453dc0` (34 insns, 83B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 10, 'push': 3, 'cmp': 3, 'pop': 3, 'movups': 2}

## `0x453e20` (101 insns, 362B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'vmovdqu': 9, 'pop': 8, 'vpmovmskb': 8, 'push': 7}

## `0x453f90` (60 insns, 168B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!QueryPerformanceCounter, kernel32!GetTickCount
- **Top mnemonics**: {'mov': 20, 'push': 17, 'pop': 6, 'call': 5, 'sub': 2}

## `0x454040` (57 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 9, 'pop': 8, 'cmp': 4, 'ret': 3}

## `0x4540d0` (43 insns, 106B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 6, 'cmp': 4, 'pop': 4, 'ret': 3}

## `0x454140` (10 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 1, 'pop': 1, 'ret': 1}

## `0x454170` (49 insns, 116B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'pop': 8, 'inc': 4, 'ret': 4, 'push': 2}

## `0x4541f0` (50 insns, 134B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'test': 5, 'push': 4, 'jne': 4, 'jmp': 4}

## `0x454280` (6 insns, 11B)
- **Verdict**: STUB — minimal helper (11B)
- **Top mnemonics**: {'mov': 3, 'push': 1, 'pop': 1, 'ret': 1}

## `0x454290` (21 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 3, 'pop': 3, 'cmp': 2, 'test': 1}

## `0x4542c0` (140 insns, 332B)
- **Verdict**: MEMORY_MOVER — many mov operations (36 MOVs)
- **Top mnemonics**: {'mov': 36, 'push': 29, 'pop': 18, 'add': 11, 'test': 10}

## `0x454410` (60 insns, 132B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 15, 'pop': 8, 'call': 5, 'add': 5}

## `0x4544a0` (50 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 11, 'pop': 8, 'test': 4, 'call': 4}

## `0x454510` (34 insns, 87B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 7, 'add': 4, 'pop': 4, 'call': 3}

## `0x454570` (9 insns, 20B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x454590` (60 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 9, 'test': 5, 'je': 4, 'add': 4}

## `0x454620` (68 insns, 151B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'mov': 16, 'cmp': 12, 'pop': 6, 'jne': 6, 'push': 4}

## `0x4546c0` (9 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'pop': 1, 'ret': 1}

## `0x4546e0` (53 insns, 103B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'pop': 12, 'push': 4, 'test': 4, 'ret': 3}

## `0x454750` (27 insns, 73B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 5, 'call': 4, 'pop': 3, 'add': 2}

## `0x4547a0` (29 insns, 68B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'call': 3, 'pop': 3, 'lea': 2}

## `0x4547f0` (26 insns, 59B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!socket
- **Top mnemonics**: {'push': 6, 'mov': 6, 'pop': 3, 'ret': 3, 'call': 2}

## `0x454830` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'pop': 2, 'push': 1, 'cmp': 1, 'jne': 1}

## `0x454850` (199 insns, 565B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'push': 57, 'mov': 35, 'call': 22, 'add': 17, 'cmp': 11}

## `0x454a90` (21 insns, 55B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 4, 'cmp': 2, 'pop': 2, 'ret': 2}

## `0x454ad0` (30 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'je': 4, 'call': 4, 'add': 3, 'mov': 2}

## `0x454b30` (11 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x454b60` (35 insns, 104B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'cmp': 4, 'je': 4, 'call': 4, 'mov': 3}

## `0x454bd0` (13 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'test': 2, 'push': 1, 'xor': 1, 'je': 1}

## `0x454bf0` (27 insns, 71B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 7, 'pop': 3, 'test': 2, 'je': 2}

## `0x454c40` (31 insns, 73B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 5, 'add': 4, 'pop': 3, 'ret': 3}

## `0x454c90` (33 insns, 82B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 5, 'je': 3, 'call': 3, 'add': 3}

## `0x454cf0` (98 insns, 298B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'push': 18, 'call': 10, 'pop': 8, 'lea': 7}

## `0x454e20` (30 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'je': 4, 'call': 4, 'add': 3, 'mov': 2}

## `0x454e80` (309 insns, 1093B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (19 CMPs)
- **Top mnemonics**: {'push': 78, 'mov': 52, 'call': 28, 'lea': 27, 'add': 21}

## `0x4552d0` (12 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'pop': 2, 'jmp': 2, 'push': 1, 'cmp': 1}

## `0x455300` (12 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'pop': 2, 'push': 1, 'cmp': 1, 'je': 1}

## `0x455320` (18 insns, 46B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'add': 3, 'call': 3, 'pop': 2}

## `0x455350` (42 insns, 93B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'pop': 4, 'sub': 3, 'add': 3}

## `0x4553b0` (30 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'pop': 4, 'push': 2, 'test': 2, 'cmp': 2}

## `0x4553f0` (25 insns, 69B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'push': 4, 'xor': 2, 'call': 2, 'sub': 1}

## `0x455440` (106 insns, 308B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 26, 'mov': 17, 'lea': 13, 'call': 10, 'pop': 8}

## `0x455580` (131 insns, 372B)
- **Verdict**: MEMORY_MOVER — many mov operations (51 MOVs)
- **Top mnemonics**: {'mov': 51, 'push': 15, 'call': 11, 'pop': 10, 'lea': 8}

## `0x455700` (126 insns, 321B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (18 CMPs)
- **Top mnemonics**: {'mov': 53, 'cmp': 18, 'jl': 7, 'jg': 6, 'pop': 5}

## `0x455850` (112 insns, 286B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 42, 'pop': 16, 'movups': 10, 'cmp': 10, 'push': 6}

## `0x455970` (67 insns, 162B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 28, 'pop': 8, 'cmp': 6, 'ret': 4, 'movups': 4}

## `0x455a20` (113 insns, 261B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 40, 'pop': 21, 'cmp': 8, 'ret': 7, 'movups': 6}

## `0x455b30` (1493 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (88 CMPs)
- **Top mnemonics**: {'mov': 335, 'push': 294, 'call': 139, 'test': 121, 'add': 104}

## `0x457420` (65 insns, 213B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 9, 'pop': 8, 'add': 5, 'jne': 5}

## `0x457500` (50 insns, 134B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 6, 'call': 5, 'test': 5, 'jne': 5}

## `0x457590` (9 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'pop': 1, 'ret': 1}

## `0x4575b0` (19 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 3, 'call': 2, 'add': 2, 'pop': 2}

## `0x4575e0` (64 insns, 165B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'pop': 14, 'push': 11, 'ret': 4, 'call': 4}

## `0x457690` (90 insns, 183B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 17, 'mov': 15, 'test': 9, 'pop': 8, 'add': 7}

## `0x457750` (97 insns, 210B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 16, 'test': 11, 'call': 8, 'pop': 8}

## `0x457830` (53 insns, 116B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 8, 'push': 7, 'je': 6, 'test': 4}

## `0x4578b0` (10 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 2, 'call': 2, 'add': 1, 'pop': 1}

## `0x4578d0` (29 insns, 71B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'call': 4, 'pop': 4, 'test': 2}

## `0x457920` (325 insns, 907B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 114, 'push': 50, 'pop': 32, 'call': 24, 'add': 24}

## `0x457cb0` (121 insns, 322B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 27, 'push': 25, 'pop': 16, 'call': 9, 'lea': 7}

## `0x457e00` (254 insns, 793B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (17 CMPs)
- **Top mnemonics**: {'mov': 54, 'push': 42, 'test': 26, 'je': 21, 'jne': 20}

## `0x458120` (55 insns, 139B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 15, 'mov': 8, 'test': 5, 'call': 4, 'add': 4}

## `0x4581b0` (219 insns, 661B)
- **Verdict**: MEMORY_MOVER — many mov operations (42 MOVs)
- **Top mnemonics**: {'mov': 42, 'push': 34, 'test': 23, 'je': 17, 'call': 16}

## `0x458450` (1335 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (137 CMPs)
- **Top mnemonics**: {'mov': 263, 'push': 257, 'cmp': 137, 'call': 113, 'add': 110}

## `0x459850` (96 insns, 254B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 21, 'push': 17, 'pop': 12, 'cmp': 11, 'jne': 10}

## `0x459950` (26 insns, 85B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'cmp': 6, 'mov': 5, 'pop': 3, 'ret': 3, 'je': 2}

## `0x4599b0` (70 insns, 222B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 19, 'push': 17, 'lea': 7, 'call': 6, 'add': 4}

## `0x459a90` (99 insns, 278B)
- **Verdict**: MEMORY_MOVER — many mov operations (31 MOVs)
- **Top mnemonics**: {'mov': 31, 'push': 18, 'call': 9, 'pop': 8, 'add': 6}

## `0x459bb0` (25 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'call': 3, 'pop': 3, 'add': 1}

## `0x459c00` (55 insns, 173B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'pop': 7, 'ret': 7, 'test': 6, 'je': 6}

## `0x459cb0` (163 insns, 552B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (23 CMPs)
- **Top mnemonics**: {'mov': 39, 'cmp': 23, 'push': 17, 'je': 11, 'jne': 11}

## `0x459ee0` (150 insns, 406B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'push': 26, 'pop': 20, 'test': 14, 'jne': 10}

## `0x45a080` (102 insns, 297B)
- **Verdict**: MEMORY_MOVER — many mov operations (36 MOVs)
- **Top mnemonics**: {'mov': 36, 'pop': 18, 'push': 11, 'cmp': 7, 'ret': 6}

## `0x45a1b0` (13 insns, 36B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'call': 1, 'add': 1, 'test': 1}

## `0x45a1e0` (50 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'pop': 8, 'mov': 6, 'call': 4, 'add': 4}

## `0x45a270` (32 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 5, 'test': 3, 'lea': 2, 'inc': 2}

## `0x45a2c0` (49 insns, 113B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 15, 'push': 11, 'test': 4, 'pop': 4, 'cmp': 2}

## `0x45a340` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x45a360` (79 insns, 214B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 15, 'pop': 9, 'add': 8, 'call': 5}

## `0x45a440` (66 insns, 158B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 13, 'pop': 8, 'call': 6, 'add': 6}

## `0x45a4e0` (226 insns, 602B)
- **Verdict**: NETWORK — invokes 15 API calls (network dominant)
- **Calls**: ws2_32!socket, ws2_32!htonl, ws2_32!setsockopt, ws2_32!bind, ws2_32!getsockname
- **Top mnemonics**: {'push': 53, 'mov': 38, 'cmp': 21, 'call': 20, 'pop': 19}

## `0x45a740` (145 insns, 538B)
- **Verdict**: MEMORY_MOVER — many mov operations (51 MOVs)
- **Top mnemonics**: {'mov': 51, 'push': 20, 'call': 12, 'je': 9, 'pop': 8}

## `0x45a960` (201 insns, 691B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (20 CMPs)
- **Top mnemonics**: {'mov': 44, 'push': 34, 'cmp': 20, 'call': 18, 'je': 16}

## `0x45ac20` (279 insns, 804B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 53, 'push': 51, 'pop': 28, 'cmp': 18, 'call': 18}

## `0x45af50` (60 insns, 145B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'pop': 8, 'push': 7, 'xor': 4, 'jne': 4}

## `0x45aff0` (438 insns, 1436B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (23 CMPs)
- **Top mnemonics**: {'mov': 99, 'push': 90, 'call': 49, 'pop': 43, 'add': 34}

## `0x45b590` (97 insns, 322B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'push': 13, 'pop': 12, 'je': 9, 'call': 8}

## `0x45b6e0` (73 insns, 178B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'pop': 13, 'push': 11, 'cmp': 5, 'ret': 4}

## `0x45b7a0` (15 insns, 42B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 2, 'and': 1, 'cmp': 1, 'je': 1}

## `0x45b7d0` (103 insns, 337B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 28, 'push': 12, 'cmp': 12, 'jne': 9, 'pop': 8}

## `0x45b930` (28 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'add': 3, 'pop': 3, 'imul': 1}

## `0x45b980` (8 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 1, 'sub': 1, 'pop': 1, 'ret': 1}

## `0x45b9a0` (593 insns, 1826B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 131, 'push': 101, 'cmp': 58, 'jne': 43, 'pop': 42}

## `0x45c0d0` (27 insns, 71B)
- **Verdict**: NETWORK — invokes 2 API calls (network dominant)
- **Calls**: ws2_32!WSAIoctl, ws2_32!setsockopt
- **Top mnemonics**: {'push': 15, 'lea': 3, 'mov': 2, 'call': 2, 'sub': 1}

## `0x45c120` (252 insns, 859B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 61, 'push': 38, 'cmp': 20, 'pop': 20, 'jne': 19}

## `0x45c480` (15 insns, 37B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!ioctlsocket
- **Top mnemonics**: {'push': 5, 'mov': 3, 'xor': 1, 'cmp': 1, 'setne': 1}

## `0x45c4b0` (25 insns, 93B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 5, 'jne': 3, 'call': 2, 'add': 2}

## `0x45c510` (34 insns, 185B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 16, 'push': 4, 'movups': 4, 'sub': 2, 'call': 2}

## `0x45c5d0` (27 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 2, 'test': 2, 'pop': 2, 'sub': 1}

## `0x45c620` (27 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 2, 'test': 2, 'pop': 2, 'sub': 1}

## `0x45c670` (9 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'pop': 1, 'ret': 1}

## `0x45c690` (9 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'pop': 1, 'ret': 1}

## `0x45c6b0` (60 insns, 218B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'movups': 12, 'cmp': 6, 'jl': 4, 'jg': 4}

## `0x45c790` (124 insns, 428B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 29, 'mov': 25, 'call': 17, 'pop': 12, 'add': 8}

## `0x45c940` (210 insns, 542B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 40, 'push': 30, 'pop': 22, 'movups': 15, 'add': 13}

## `0x45cb60` (205 insns, 520B)
- **Verdict**: MEMORY_MOVER — many mov operations (62 MOVs)
- **Top mnemonics**: {'mov': 62, 'push': 41, 'pop': 14, 'add': 13, 'adc': 10}

## `0x45cd70` (230 insns, 590B)
- **Verdict**: MEMORY_MOVER — many mov operations (58 MOVs)
- **Top mnemonics**: {'mov': 58, 'push': 42, 'pop': 16, 'add': 15, 'shr': 11}

## `0x45cfc0` (247 insns, 770B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 81, 'push': 44, 'call': 14, 'test': 11, 'movups': 10}

## `0x45d2d0` (354 insns, 1222B)
- **Verdict**: MEMORY_MOVER — many mov operations (92 MOVs)
- **Top mnemonics**: {'push': 115, 'mov': 92, 'call': 29, 'test': 20, 'add': 12}

## `0x45d7a0` (263 insns, 852B)
- **Verdict**: NETWORK — invokes 7 API calls (network dominant)
- **Calls**: ws2_32!select, ws2_32!__WSAFDIsSet, ws2_32!__WSAFDIsSet, ws2_32!__WSAFDIsSet, ws2_32!__WSAFDIsSet
- **Top mnemonics**: {'mov': 65, 'cmp': 27, 'push': 22, 'je': 19, 'test': 16}

## `0x45db00` (274 insns, 839B)
- **Verdict**: NETWORK — invokes 6 API calls (network dominant)
- **Calls**: ws2_32!select, ws2_32!__WSAFDIsSet, ws2_32!__WSAFDIsSet, ws2_32!__WSAFDIsSet, ws2_32!WSASetLastError
- **Top mnemonics**: {'mov': 64, 'test': 23, 'xor': 22, 'push': 20, 'pop': 20}

## `0x45de50` (7 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'xorps': 1, 'movups': 1, 'pop': 1}

## `0x45de70` (76 insns, 243B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'push': 12, 'pop': 8, 'cmp': 6, 'movups': 6}

## `0x45df70` (35 insns, 84B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 4, 'call': 4, 'add': 4, 'jne': 3}

## `0x45dfd0` (85 insns, 312B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 16, 'cmp': 8, 'call': 7, 'jne': 5}

## `0x45e110` (14 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1}

## `0x45e140` (14 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'je': 2, 'pop': 2, 'ret': 2, 'push': 1}

## `0x45e170` (20 insns, 55B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 4, 'pop': 3, 'call': 2, 'test': 1}

## `0x45e1b0` (74 insns, 214B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 15, 'pop': 11, 'add': 5, 'call': 5}

## `0x45e290` (11 insns, 39B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'call': 1, 'add': 1, 'pop': 1}

## `0x45e2c0` (742 insns, 2746B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (40 CMPs)
- **Top mnemonics**: {'push': 171, 'mov': 163, 'call': 77, 'add': 65, 'cmp': 40}

## `0x45ed80` (86 insns, 182B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 15, 'pop': 12, 'add': 7, 'test': 7}

## `0x45ee40` (31 insns, 81B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'add': 9, 'pop': 2, 'ret': 2, 'inc': 2}

## `0x45eea0` (466 insns, 1444B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (20 CMPs)
- **Top mnemonics**: {'push': 115, 'mov': 92, 'call': 38, 'add': 31, 'movzx': 30}

## `0x45f450` (916 insns, 3100B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (46 CMPs)
- **Top mnemonics**: {'mov': 215, 'push': 175, 'pop': 84, 'call': 83, 'add': 73}

## `0x460070` (129 insns, 531B)
- **Verdict**: PROCESS — invokes 6 API calls (process dominant)
- **Calls**: kernel32!IsProcessorFeaturePresent, kernel32!IsProcessorFeaturePresent, kernel32!SetUnhandledExceptionFilter, kernel32!UnhandledExceptionFilter, kernel32!GetCurrentProcess
- **Top mnemonics**: {'mov': 63, 'push': 19, 'pop': 10, 'call': 9, 'ret': 5}

## `0x460290` (62 insns, 126B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 8, 'pop': 8, 'test': 7, 'je': 5}

## `0x460310` (81 insns, 187B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'pop': 16, 'push': 8, 'test': 5, 'call': 4}

## `0x4603d0` (50 insns, 100B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 8, 'pop': 8, 'test': 4, 'xor': 3}

## `0x460440` (19 insns, 36B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'cmp': 3, 'je': 2, 'dec': 2, 'push': 1}

## `0x460470` (100 insns, 244B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 11, 'pop': 11, 'je': 8, 'test': 7}

## `0x460570` (193 insns, 533B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 55, 'lea': 14, 'pop': 14, 'push': 12, 'cmp': 12}

## `0x460790` (30 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 3, 'sub': 3, 'je': 2, 'or': 2}

## `0x4607f0` (388 insns, 1178B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 108, 'cmp': 46, 'push': 31, 'jne': 25, 'lea': 22}

## `0x460c90` (82 insns, 179B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 16, 'mov': 15, 'push': 14, 'cmp': 7, 'add': 4}

## `0x460d50` (56 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'pop': 10, 'push': 9, 'test': 4, 'add': 3}

## `0x460dc0` (110 insns, 289B)
- **Verdict**: ARITH_COMPUTE — arithmetic-heavy
- **Top mnemonics**: {'mov': 35, 'add': 14, 'push': 9, 'imul': 9, 'sub': 7}

## `0x460ef0` (40 insns, 90B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'test': 4, 'pop': 4, 'jne': 3}

## `0x460f50` (65 insns, 165B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 18, 'pop': 8, 'push': 7, 'xor': 4, 'test': 3}

## `0x461000` (46 insns, 154B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 8, 'mov': 8, 'add': 5, 'call': 3, 'movups': 3}

## `0x4610a0` (58 insns, 142B)
- **Verdict**: IO_OTHER — invokes 3 API calls (io_other dominant)
- **Calls**: kernel32!MoveFileExA, kernel32!Sleep, kernel32!MoveFileExA
- **Top mnemonics**: {'push': 12, 'mov': 8, 'call': 6, 'movups': 6, 'pop': 6}

## `0x461130` (34 insns, 93B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'call': 6, 'add': 3, 'pop': 3}

## `0x461190` (163 insns, 506B)
- **Verdict**: NETWORK — invokes 3 API calls (network dominant)
- **Calls**: ws2_32!getaddrinfo, ws2_32!freeaddrinfo, ws2_32!WSASetLastError
- **Top mnemonics**: {'mov': 67, 'push': 20, 'call': 17, 'test': 13, 'je': 10}

## `0x461390` (130 insns, 387B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: ws2_32!htons
- **Top mnemonics**: {'mov': 54, 'push': 13, 'call': 12, 'pop': 10, 'test': 8}

## `0x461520` (88 insns, 249B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 32, 'call': 13, 'push': 12, 'add': 7, 'pop': 7}

## `0x461620` (60 insns, 141B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 10, 'call': 7, 'pop': 6, 'xor': 5}

## `0x4616b0` (103 insns, 260B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 28, 'push': 17, 'pop': 15, 'call': 12, 'add': 7}

## `0x4617c0` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x4617d0` (75 insns, 198B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 22, 'mov': 17, 'call': 5, 'add': 5, 'pop': 5}

## `0x4618a0` (6 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Calls**: kernel32!CloseHandle
- **Top mnemonics**: {'push': 2, 'mov': 1, 'call': 1, 'pop': 1, 'ret': 1}

## `0x4618b0` (34 insns, 82B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!WaitForSingleObjectEx
- **Top mnemonics**: {'push': 14, 'mov': 4, 'pop': 4, 'call': 3, 'add': 2}

## `0x461910` (13 insns, 34B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 1, 'call': 1, 'add': 1, 'xor': 1}

## `0x461940` (7 insns, 14B)
- **Verdict**: STUB — minimal helper (14B)
- **Top mnemonics**: {'mov': 4, 'push': 1, 'pop': 1, 'ret': 1}

## `0x461950` (10 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x461970` (13 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 2, 'lea': 1, 'call': 1, 'add': 1}

## `0x461990` (21 insns, 50B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'cmp': 4, 'add': 2, 'pop': 2, 'ret': 2}

## `0x4619d0` (14 insns, 37B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'pop': 2, 'push': 1, 'add': 1, 'cmp': 1}

## `0x461a00` (23 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 5, 'call': 4, 'pop': 3, 'add': 2}

## `0x461a40` (247 insns, 843B)
- **Verdict**: MEMORY_MOVER — many mov operations (77 MOVs)
- **Top mnemonics**: {'mov': 77, 'push': 62, 'call': 32, 'lea': 15, 'add': 14}

## `0x461da0` (1 insns, 5B)
- **Verdict**: THUNK — jumps to another function/trampoline
- **Top mnemonics**: {'jmp': 1}

## `0x461db0` (9 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x461dd0` (31 insns, 87B)
- **Verdict**: CRYPTO — invokes 4 API calls (crypto dominant)
- **Calls**: advapi32!CryptAcquireContextW, advapi32!CryptGenRandom, advapi32!CryptReleaseContext, advapi32!CryptReleaseContext
- **Top mnemonics**: {'push': 12, 'mov': 5, 'call': 4, 'test': 2, 'pop': 2}

## `0x461e30` (472 insns, 1719B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (33 CMPs)
- **Top mnemonics**: {'mov': 155, 'push': 93, 'cmp': 33, 'call': 32, 'add': 25}

## `0x4624f0` (233 insns, 651B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!WSAGetLastError
- **Top mnemonics**: {'mov': 63, 'push': 55, 'call': 24, 'add': 19, 'pop': 12}

## `0x462780` (116 insns, 360B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: crypt32!CertFreeCertificateContext
- **Top mnemonics**: {'mov': 29, 'push': 28, 'call': 12, 'test': 9, 'pop': 7}

## `0x4628f0` (11 insns, 25B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 1, 'pop': 1, 'ret': 1}

## `0x462910` (10 insns, 26B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 1, 'pop': 1, 'ret': 1}

## `0x462930` (78 insns, 236B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'cmp': 10, 'pop': 8, 'push': 6, 'jmp': 5}

## `0x462a20` (1351 insns, 3443B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 294, 'jne': 187, 'test': 145, 'xor': 97, 'add': 97}

## `0x4637a0` (49 insns, 114B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 8, 'pop': 6, 'test': 4, 'je': 4}

## `0x463820` (148 insns, 405B)
- **Verdict**: MEMORY_MOVER — many mov operations (33 MOVs)
- **Top mnemonics**: {'push': 33, 'mov': 33, 'add': 13, 'call': 12, 'pop': 12}

## `0x4639c0` (1260 insns, 4545B)
- **Verdict**: CRYPTO — invokes 9 API calls (crypto dominant)
- **Calls**: kernel32!GetModuleHandleA, kernel32!GetProcAddress, crypt32!CertOpenStore, kernel32!GetLastError, crypt32!CryptStringToBinaryW
- **Top mnemonics**: {'mov': 332, 'push': 276, 'call': 138, 'pop': 88, 'add': 77}

## `0x464b90` (17 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'je': 3, 'test': 2, 'cmp': 2, 'pop': 2}

## `0x464bc0` (30 insns, 65B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: crypt32!CertEnumCertificatesInStore, crypt32!CertFreeCertificateContext
- **Top mnemonics**: {'push': 9, 'mov': 5, 'call': 4, 'pop': 4, 'test': 2}

## `0x464c10` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 2, 'call': 1, 'add': 1, 'test': 1}

## `0x464c30` (34 insns, 78B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 8, 'add': 3, 'pop': 3, 'call': 2}

## `0x464c80` (268 insns, 909B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: crypt32!CertFreeCertificateContext
- **Top mnemonics**: {'mov': 62, 'push': 55, 'call': 29, 'pop': 20, 'add': 17}

## `0x465010` (182 insns, 522B)
- **Verdict**: NETWORK — invokes 1 API calls (network dominant)
- **Calls**: ws2_32!WSAGetLastError
- **Top mnemonics**: {'mov': 42, 'push': 26, 'pop': 24, 'cmp': 17, 'je': 10}

## `0x465220` (74 insns, 211B)
- **Verdict**: CRYPTO — invokes 7 API calls (crypto dominant)
- **Calls**: advapi32!CryptAcquireContextW, advapi32!CryptCreateHash, advapi32!CryptHashData, advapi32!CryptGetHashParam, advapi32!CryptGetHashParam
- **Top mnemonics**: {'push': 32, 'mov': 10, 'call': 8, 'test': 6, 'je': 6}

## `0x465300` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x465310` (66 insns, 148B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetEnvironmentVariableA
- **Top mnemonics**: {'mov': 16, 'push': 14, 'pop': 8, 'call': 7, 'add': 3}

## `0x4653b0` (61 insns, 130B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'add': 43, 'push': 2, 'mov': 2, 'movzx': 2, 'pop': 2}

## `0x465440` (115 insns, 274B)
- **Verdict**: MEMORY_MOVER — many mov operations (34 MOVs)
- **Top mnemonics**: {'mov': 34, 'push': 12, 'pop': 12, 'test': 8, 'call': 8}

## `0x465560` (22 insns, 53B)
- **Verdict**: CRYPTO — invokes 2 API calls (crypto dominant)
- **Calls**: advapi32!CryptAcquireContextW, advapi32!CryptCreateHash
- **Top mnemonics**: {'push': 12, 'mov': 2, 'call': 2, 'pop': 2, 'test': 1}

## `0x4655a0` (10 insns, 25B)
- **Verdict**: CRYPTO — invokes 1 API calls (crypto dominant)
- **Calls**: advapi32!CryptHashData
- **Top mnemonics**: {'push': 5, 'mov': 2, 'call': 1, 'pop': 1, 'ret': 1}

## `0x4655c0` (37 insns, 94B)
- **Verdict**: CRYPTO — invokes 4 API calls (crypto dominant)
- **Calls**: advapi32!CryptGetHashParam, advapi32!CryptGetHashParam, advapi32!CryptDestroyHash, advapi32!CryptReleaseContext
- **Top mnemonics**: {'push': 16, 'mov': 6, 'call': 4, 'lea': 2, 'test': 2}

## `0x465620` (53 insns, 121B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'pop': 11, 'push': 8, 'call': 8, 'add': 4}

## `0x4656a0` (17 insns, 39B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'call': 2, 'pop': 2, 'add': 1}

## `0x4656d0` (42 insns, 113B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 10, 'call': 7, 'add': 4, 'pop': 4}

## `0x465750` (12 insns, 33B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x465780` (108 insns, 268B)
- **Verdict**: MEMORY_MOVER — many mov operations (34 MOVs)
- **Top mnemonics**: {'mov': 34, 'pop': 12, 'push': 8, 'test': 6, 'jne': 6}

## `0x465890` (77 insns, 173B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 8, 'pop': 8, 'cmp': 6, 'xor': 5}

## `0x465940` (172 insns, 474B)
- **Verdict**: MEMORY_MOVER — many mov operations (41 MOVs)
- **Top mnemonics**: {'mov': 41, 'push': 27, 'add': 10, 'call': 10, 'movsx': 9}

## `0x465b20` (18 insns, 43B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 4, 'call': 3, 'add': 2, 'pop': 2}

## `0x465b50` (141 insns, 395B)
- **Verdict**: MEMORY_MOVER — many mov operations (44 MOVs)
- **Top mnemonics**: {'mov': 44, 'call': 21, 'test': 19, 'je': 18, 'push': 16}

## `0x465ce0` (401 insns, 1130B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 129, 'push': 38, 'test': 37, 'pop': 28, 'je': 27}

## `0x466260` (622 insns, 1692B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (20 CMPs)
- **Top mnemonics**: {'mov': 165, 'push': 58, 'pop': 52, 'call': 50, 'add': 47}

## `0x466900` (74 insns, 162B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 16, 'cmp': 11, 'pop': 8, 'je': 7, 'push': 6}

## `0x4669b0` (81 insns, 275B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'call': 24, 'push': 15, 'add': 12, 'pop': 3}

## `0x466ad0` (25 insns, 70B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 7, 'movups': 6, 'push': 4, 'call': 3, 'add': 2}

## `0x466b20` (54 insns, 120B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 10, 'test': 5, 'jne': 5, 'lea': 4}

## `0x466ba0` (27 insns, 57B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'pop': 4, 'call': 3, 'add': 3, 'test': 3}

## `0x466be0` (53 insns, 119B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 7, 'cmp': 6, 'add': 4, 'je': 4}

## `0x466c60` (73 insns, 177B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 11, 'cmp': 6, 'add': 6, 'je': 4}

## `0x466d20` (201 insns, 506B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 41, 'push': 30, 'add': 19, 'call': 18, 'je': 16}

## `0x466f20` (240 insns, 601B)
- **Verdict**: MEMORY_MOVER — many mov operations (59 MOVs)
- **Top mnemonics**: {'mov': 59, 'push': 38, 'pop': 24, 'call': 21, 'add': 15}

## `0x467180` (26 insns, 55B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 4, 'pop': 3, 'test': 2, 'je': 2}

## `0x4671c0` (142 insns, 392B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 34, 'push': 15, 'cmp': 13, 'pop': 12, 'call': 10}

## `0x467350` (607 insns, 1734B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (34 CMPs)
- **Top mnemonics**: {'mov': 143, 'push': 84, 'call': 57, 'test': 55, 'je': 48}

## `0x467a20` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467a40` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467a60` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467a80` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467aa0` (26 insns, 59B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'pop': 4, 'ret': 4, 'cmp': 3, 'push': 2}

## `0x467ae0` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467b00` (12 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 2, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x467b20` (106 insns, 281B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 33, 'mov': 17, 'pop': 16, 'call': 14, 'add': 10}

## `0x467c40` (472 insns, 1606B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (16 CMPs)
- **Top mnemonics**: {'mov': 153, 'push': 56, 'test': 42, 'call': 39, 'je': 39}

## `0x468290` (162 insns, 506B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 44, 'push': 23, 'cmp': 15, 'pop': 14, 'call': 12}

## `0x468490` (103 insns, 261B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 19, 'pop': 16, 'add': 8, 'call': 8}

## `0x4685a0` (190 insns, 626B)
- **Verdict**: MEMORY_MOVER — many mov operations (70 MOVs)
- **Top mnemonics**: {'mov': 70, 'push': 29, 'pop': 16, 'call': 15, 'add': 10}

## `0x468820` (13 insns, 38B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'lea': 2, 'pop': 2, 'call': 1}

## `0x468950` (60 insns, 150B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'or': 14, 'pop': 10, 'mov': 9, 'jne': 5, 'ret': 5}

## `0x4689f0` (26 insns, 69B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 3, 'call': 3, 'pop': 3, 'ret': 3}

## `0x468a40` (63 insns, 156B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 17, 'push': 10, 'lea': 5, 'pop': 5, 'xor': 4}

## `0x468ae0` (235 insns, 610B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 63, 'cmp': 25, 'lea': 18, 'push': 11, 'sub': 10}

## `0x468d50` (29 insns, 72B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'call': 4, 'pop': 3, 'test': 2}

## `0x468da0` (897 insns, 2869B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (19 CMPs)
- **Top mnemonics**: {'mov': 291, 'push': 125, 'call': 116, 'add': 57, 'test': 55}

## `0x4698e0` (36 insns, 104B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetProcAddress
- **Top mnemonics**: {'push': 8, 'mov': 7, 'call': 5, 'test': 4, 'jne': 2}

## `0x469980` (176 insns, 517B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 51, 'push': 28, 'call': 26, 'add': 20, 'pop': 11}

## `0x469b90` (37 insns, 92B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'pop': 7, 'ret': 7, 'wait': 3, 'inc': 3}

## `0x469bf0` (8 insns, 38B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 1, 'pop': 1, 'ret': 1}

## `0x469c20` (343 insns, 1092B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (26 CMPs)
- **Top mnemonics**: {'mov': 113, 'push': 33, 'pop': 32, 'cmp': 26, 'add': 20}

## `0x46a070` (439 insns, 1445B)
- **Verdict**: IO_OTHER — invokes 7 API calls (io_other dominant)
- **Calls**: kernel32!IsProcessorFeaturePresent, kernel32!GetModuleHandleW, kernel32!SetUnhandledExceptionFilter, kernel32!IsProcessorFeaturePresent, kernel32!IsDebuggerPresent
- **Top mnemonics**: {'mov': 155, 'push': 36, 'cmp': 33, 'pop': 20, 'xor': 19}

## `0x46bb00` (56 insns, 116B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'mov': 11, 'pop': 5, 'cmp': 4, 'jmp': 3}

## `0x46bb80` (98 insns, 249B)
- **Verdict**: MEMORY_MOVER — many mov operations (34 MOVs)
- **Top mnemonics**: {'mov': 34, 'push': 15, 'add': 8, 'cmp': 7, 'call': 4}

## `0x46bc80` (108 insns, 232B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 23, 'pop': 7, 'sub': 5, 'xor': 5}

## `0x46bd90` (132 insns, 316B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'push': 28, 'pop': 21, 'call': 15, 'lea': 7}

## `0x46bed0` (11 insns, 28B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 1, 'lea': 1, 'call': 1, 'add': 1}

## `0x46bef0` (29 insns, 61B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'pop': 4, 'cmp': 2, 'call': 2}

## `0x46bf30` (29 insns, 61B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 6, 'pop': 4, 'cmp': 2, 'je': 2}

## `0x46bf70` (10 insns, 21B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'pop': 3, 'mov': 1, 'lea': 1, 'call': 1}

## `0x46bf90` (34 insns, 69B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'pop': 8, 'mov': 5, 'cmp': 2, 'lea': 2}

## `0x46bfe0` (46 insns, 106B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 7, 'lea': 5, 'pop': 5, 'cmp': 2}

## `0x46c050` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 1, 'mov': 1, 'pop': 1, 'jmp': 1}

## `0x46c060` (56 insns, 137B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 11, 'pop': 5, 'lea': 4, 'cmp': 3}

## `0x46c0f0` (26 insns, 53B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 6, 'pop': 4, 'cmp': 2, 'je': 1}

## `0x46c130` (117 insns, 296B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'push': 24, 'call': 16, 'pop': 15, 'lea': 7}

## `0x46c470` (53 insns, 141B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 8, 'call': 8, 'pop': 6, 'test': 4}

## `0x46c810` (94 insns, 275B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 22, 'lea': 14, 'call': 8, 'cmp': 3}

## `0x46cdc0` (24 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'lea': 2, 'movsd': 2, 'sub': 1}

## `0x46d290` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x46d300` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x46d370` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x46d3e0` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x46d8b0` (522 insns, 1448B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (28 CMPs)
- **Top mnemonics**: {'mov': 153, 'push': 116, 'call': 59, 'lea': 43, 'cmp': 28}

## `0x46de80` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x46dea0` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x46dec0` (131 insns, 389B)
- **Verdict**: MEMORY_MOVER — many mov operations (42 MOVs)
- **Top mnemonics**: {'mov': 42, 'call': 22, 'push': 17, 'pop': 11, 'test': 7}

## `0x46e050` (78 insns, 209B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 20, 'call': 8, 'add': 4, 'test': 3}

## `0x46e130` (102 insns, 293B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'call': 19, 'push': 14, 'pop': 9, 'test': 6}

## `0x46e260` (2 insns, 6B)
- **Verdict**: STUB — minimal helper (6B)
- **Top mnemonics**: {'or': 1, 'ret': 1}

## `0x46e270` (95 insns, 281B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'call': 18, 'push': 13, 'lea': 5, 'test': 5}

## `0x46fd50` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x46fd80` (51 insns, 136B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 8, 'pop': 4, 'ret': 4, 'cmp': 4}

## `0x46fe10` (344 insns, 973B)
- **Verdict**: MEMORY_MOVER — many mov operations (109 MOVs)
- **Top mnemonics**: {'mov': 109, 'push': 76, 'call': 58, 'pop': 25, 'test': 14}

## `0x4707f0` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x470840` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x470ed0` (202 insns, 609B)
- **Verdict**: MEMORY_MOVER — many mov operations (66 MOVs)
- **Top mnemonics**: {'mov': 66, 'call': 41, 'push': 26, 'pop': 15, 'lea': 11}

## `0x471450` (94 insns, 275B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'push': 22, 'lea': 14, 'call': 8, 'cmp': 3}

## `0x471a00` (24 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 7, 'lea': 2, 'movsd': 2, 'sub': 1}

## `0x471e40` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x471eb0` (45 insns, 107B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 20, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x471f20` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x471f90` (46 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 21, 'mov': 8, 'call': 4, 'lea': 3, 'pop': 3}

## `0x472460` (466 insns, 1322B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (27 CMPs)
- **Top mnemonics**: {'mov': 134, 'push': 107, 'call': 57, 'lea': 40, 'cmp': 27}

## `0x472990` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x4729b0` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x4729d0` (131 insns, 389B)
- **Verdict**: MEMORY_MOVER — many mov operations (42 MOVs)
- **Top mnemonics**: {'mov': 42, 'call': 22, 'push': 17, 'pop': 11, 'test': 7}

## `0x472b60` (168 insns, 469B)
- **Verdict**: MEMORY_MOVER — many mov operations (48 MOVs)
- **Top mnemonics**: {'mov': 48, 'push': 30, 'call': 26, 'pop': 10, 'test': 9}

## `0x472d40` (95 insns, 281B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'call': 18, 'push': 13, 'lea': 5, 'test': 5}

## `0x474930` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x474950` (275 insns, 805B)
- **Verdict**: MEMORY_MOVER — many mov operations (91 MOVs)
- **Top mnemonics**: {'mov': 91, 'call': 52, 'push': 43, 'pop': 16, 'test': 14}

## `0x475280` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x4752d0` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x475940` (117 insns, 346B)
- **Verdict**: MEMORY_MOVER — many mov operations (37 MOVs)
- **Top mnemonics**: {'mov': 37, 'call': 21, 'push': 17, 'pop': 11, 'test': 6}

## `0x475aa0` (1663 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (153 CMPs)
- **Top mnemonics**: {'mov': 541, 'push': 188, 'call': 180, 'cmp': 153, 'jne': 85}

## `0x479470` (72 insns, 188B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 16, 'call': 6, 'stosd': 4, 'xor': 3}

## `0x479530` (11 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 2, 'sub': 1, 'call': 1, 'add': 1}

## `0x479550` (102 insns, 293B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'call': 19, 'push': 14, 'pop': 9, 'test': 6}

## `0x479680` (95 insns, 281B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'call': 18, 'push': 13, 'lea': 5, 'test': 5}

## `0x47b2b0` (9 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 3, 'mov': 3, 'call': 1, 'leave': 1, 'ret': 1}

## `0x47b2d0` (275 insns, 805B)
- **Verdict**: MEMORY_MOVER — many mov operations (91 MOVs)
- **Top mnemonics**: {'mov': 91, 'call': 52, 'push': 43, 'pop': 16, 'test': 14}

## `0x47bbb0` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x47bc00` (27 insns, 66B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'push': 6, 'lea': 2, 'call': 1, 'add': 1}

## `0x47c250` (134 insns, 387B)
- **Verdict**: MEMORY_MOVER — many mov operations (40 MOVs)
- **Top mnemonics**: {'mov': 40, 'call': 24, 'push': 22, 'pop': 13, 'lea': 7}

## `0x47c5e0` (949 insns, 2409B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!MultiByteToWideChar
- **Top mnemonics**: {'mov': 255, 'push': 132, 'cmp': 88, 'call': 65, 'pop': 50}

## `0x47d0c0` (15 insns, 52B)
- **Verdict**: IO_OTHER — invokes 3 API calls (io_other dominant)
- **Calls**: kernel32!GetModuleHandleW, kernel32!GetProcAddress, kernel32!GetProcAddress
- **Top mnemonics**: {'push': 6, 'call': 3, 'mov': 3, 'xor': 1, 'pop': 1}

## `0x47d100` (73 insns, 178B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!LCMapStringEx
- **Top mnemonics**: {'push': 14, 'mov': 13, 'pop': 5, 'xor': 3, 'div': 3}

## `0x47d1c0` (111 insns, 276B)
- **Verdict**: MEMORY_MOVER — many mov operations (35 MOVs)
- **Top mnemonics**: {'mov': 35, 'neg': 8, 'mul': 8, 'sbb': 6, 'or': 5}

## `0x47d2e0` (80 insns, 254B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 25, 'mov': 14, 'pop': 8, 'add': 7, 'call': 6}

## `0x47d3e0` (202 insns, 681B)
- **Verdict**: MEMORY_MOVER — many mov operations (39 MOVs)
- **Top mnemonics**: {'push': 44, 'mov': 39, 'call': 25, 'pop': 20, 'add': 19}

## `0x47d690` (11 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x47d6b0` (109 insns, 258B)
- **Verdict**: MEMORY_MOVER — many mov operations (32 MOVs)
- **Top mnemonics**: {'mov': 32, 'pop': 14, 'push': 9, 'add': 8, 'cmp': 7}

## `0x47d7c0` (36 insns, 77B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 7, 'pop': 6, 'add': 5, 'call': 2}

## `0x47d810` (36 insns, 117B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 5, 'call': 5, 'add': 3, 'pop': 2}

## `0x47d890` (423 insns, 1400B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'push': 117, 'mov': 78, 'test': 46, 'call': 43, 'add': 39}

## `0x47de10` (52 insns, 98B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 12, 'mov': 11, 'cmp': 5, 'push': 4, 'jb': 3}

## `0x47de80` (10 insns, 27B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'movzx': 2, 'push': 1, 'shl': 1, 'or': 1}

## `0x47dea0` (16 insns, 41B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'movzx': 4, 'shl': 3, 'or': 3, 'mov': 2, 'push': 1}

## `0x47ded0` (38 insns, 98B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 14, 'push': 4, 'lea': 4, 'pop': 4, 'cmp': 2}

## `0x47df40` (73 insns, 173B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'pop': 12, 'push': 11, 'call': 7, 'add': 7}

## `0x47dff0` (159 insns, 389B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 30, 'pop': 24, 'push': 21, 'jne': 10, 'test': 9}

## `0x47e180` (14 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 3, 'pop': 2, 'lea': 1, 'call': 1}

## `0x47e1b0` (278 insns, 746B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (24 CMPs)
- **Top mnemonics**: {'mov': 49, 'push': 42, 'pop': 35, 'add': 27, 'cmp': 24}

## `0x47e4a0` (122 insns, 402B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 28, 'mov': 27, 'add': 12, 'call': 7, 'cmp': 7}

## `0x47e640` (132 insns, 395B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: ws2_32!htons
- **Top mnemonics**: {'mov': 51, 'push': 13, 'call': 12, 'pop': 10, 'add': 8}

## `0x47e7d0` (8 insns, 22B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 1, 'cmp': 1, 'cmovne': 1, 'pop': 1}

## `0x47e7f0` (27 insns, 73B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 5, 'mov': 5, 'pop': 4, 'cmp': 2, 'lea': 2}

## `0x47e840` (238 insns, 637B)
- **Verdict**: MEMORY_MOVER — many mov operations (50 MOVs)
- **Top mnemonics**: {'push': 51, 'mov': 50, 'test': 31, 'add': 20, 'call': 19}

## `0x47eac0` (57 insns, 126B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'mov': 11, 'pop': 11, 'call': 7, 'add': 4}

## `0x47eb40` (29 insns, 72B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'call': 4, 'pop': 3, 'test': 2}

## `0x47eb90` (187 insns, 523B)
- **Verdict**: MEMORY_MOVER — many mov operations (49 MOVs)
- **Top mnemonics**: {'mov': 49, 'push': 47, 'call': 21, 'pop': 18, 'je': 14}

## `0x47eda0` (47 insns, 120B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'push': 7, 'lea': 3, 'test': 3, 'pop': 3}

## `0x47ee20` (189 insns, 586B)
- **Verdict**: MEMORY_MOVER — many mov operations (73 MOVs)
- **Top mnemonics**: {'mov': 73, 'push': 41, 'call': 26, 'pop': 11, 'add': 10}

## `0x47f070` (29 insns, 72B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'push': 7, 'call': 4, 'pop': 3, 'test': 2}

## `0x47f0c0` (344 insns, 1143B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 107, 'push': 64, 'call': 37, 'pop': 28, 'lea': 17}

## `0x47f540` (37 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 9, 'mov': 8, 'pop': 6, 'call': 3, 'add': 2}

## `0x47f5a0` (62 insns, 219B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'call': 13, 'push': 10, 'add': 5, 'pop': 3}

## `0x47f680` (1092 insns, 3649B)
- **Verdict**: IO_OTHER — invokes 4 API calls (io_other dominant)
- **Calls**: ws2_32!htons, ws2_32!ntohs, ws2_32!htons, ws2_32!ntohs
- **Top mnemonics**: {'mov': 322, 'push': 252, 'call': 168, 'add': 68, 'lea': 49}

## `0x4804d0` (297 insns, 1093B)
- **Verdict**: IO_OTHER — invokes 10 API calls (io_other dominant)
- **Calls**: crypt32!CertOpenStore, kernel32!GetLastError, crypt32!CertCreateCertificateChainEngine, kernel32!GetLastError, crypt32!CertGetCertificateChain
- **Top mnemonics**: {'push': 79, 'mov': 66, 'call': 32, 'je': 19, 'test': 18}

## `0x480920` (13 insns, 25B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'cmp': 2, 'je': 2, 'pop': 2, 'ret': 2}

## `0x480940` (299 insns, 1070B)
- **Verdict**: FILE_IO — invokes 13 API calls (file_io dominant)
- **Calls**: kernel32!GetLastError, kernel32!CreateFileW, kernel32!GetLastError, kernel32!GetFileSizeEx, kernel32!GetLastError
- **Top mnemonics**: {'push': 102, 'mov': 49, 'call': 42, 'add': 20, 'lea': 15}

## `0x480d70` (163 insns, 477B)
- **Verdict**: CRYPTO — invokes 3 API calls (crypto dominant)
- **Calls**: crypt32!CertGetNameStringW, crypt32!CertFindExtension, crypt32!CryptDecodeObjectEx
- **Top mnemonics**: {'mov': 36, 'push': 34, 'pop': 11, 'test': 10, 'add': 9}

## `0x480f50` (148 insns, 427B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 33, 'mov': 30, 'call': 16, 'add': 16, 'pop': 11}

## `0x481100` (56 insns, 124B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!MultiByteToWideChar, kernel32!MultiByteToWideChar
- **Top mnemonics**: {'push': 18, 'mov': 9, 'pop': 8, 'call': 6, 'test': 4}

## `0x481180` (59 insns, 126B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!WideCharToMultiByte, kernel32!WideCharToMultiByte
- **Top mnemonics**: {'push': 22, 'mov': 9, 'pop': 8, 'call': 6, 'test': 4}

## `0x481200` (651 insns, 1989B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'push': 190, 'mov': 100, 'call': 81, 'add': 67, 'test': 42}

## `0x4819d0` (104 insns, 219B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'pop': 12, 'cmp': 10, 'push': 7, 'je': 7}

## `0x481ab0` (48 insns, 103B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'test': 6, 'pop': 6, 'push': 5, 'jne': 5}

## `0x481b20` (24 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 3, 'pop': 3, 'cmp': 2, 'ret': 2}

## `0x481b60` (51 insns, 110B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 10, 'pop': 7, 'cmp': 3, 'call': 3}

## `0x481bd0` (14 insns, 30B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'pop': 2, 'push': 1, 'inc': 1, 'cmp': 1}

## `0x481bf0` (198 insns, 535B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'mov': 45, 'pop': 18, 'add': 18, 'push': 17, 'cmp': 12}

## `0x481e10` (18 insns, 41B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 4, 'lea': 1, 'call': 1, 'xor': 1}

## `0x481e40` (4 insns, 9B)
- **Verdict**: STUB — minimal helper (9B)
- **Top mnemonics**: {'push': 2, 'mov': 2}

## `0x481ea0` (5 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'push': 3, 'mov': 2}

## `0x481ead` (88 insns, 191B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'push': 15, 'pop': 8, 'add': 7, 'cmp': 7}

## `0x481f70` (75 insns, 173B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 16, 'mov': 14, 'pop': 13, 'call': 9, 'add': 6}

## `0x482020` (116 insns, 264B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'mov': 27, 'push': 19, 'cmp': 12, 'sub': 10, 'pop': 8}

## `0x482130` (72 insns, 149B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 14, 'mov': 10, 'pop': 10, 'cmp': 7, 'sub': 5}

## `0x4821d0` (108 insns, 286B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 24, 'add': 14, 'pop': 12, 'call': 10, 'ret': 10}

## `0x4822f0` (171 insns, 455B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 42, 'push': 24, 'cmp': 15, 'call': 12, 'add': 10}

## `0x4824c0` (38 insns, 86B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 10, 'mov': 7, 'pop': 5, 'call': 4, 'add': 3}

## `0x482520` (60 insns, 138B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 12, 'mov': 11, 'movzx': 8, 'lea': 5, 'add': 5}

## `0x4825b0` (81 insns, 198B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 25, 'mov': 16, 'call': 8, 'add': 7, 'pop': 7}

## `0x482680` (232 insns, 636B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 80, 'mov': 25, 'call': 25, 'add': 19, 'lea': 17}

## `0x482900` (263 insns, 668B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (17 CMPs)
- **Top mnemonics**: {'mov': 56, 'push': 26, 'add': 25, 'jne': 24, 'test': 23}

## `0x482ba0` (525 insns, 1204B)
- **Verdict**: MEMORY — invokes 1 API calls (memory dominant)
- **Calls**: kernel32!GetLocaleInfoEx
- **Top mnemonics**: {'mov': 101, 'push': 100, 'add': 59, 'pop': 38, 'test': 30}

## `0x483090` (73 insns, 185B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'push': 11, 'call': 9, 'pop': 9, 'je': 6}

## `0x483150` (292 insns, 757B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetCPInfo, kernel32!MultiByteToWideChar
- **Top mnemonics**: {'push': 50, 'mov': 49, 'test': 23, 'cmp': 21, 'call': 21}

## `0x4835e0` (52 insns, 170B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'call': 23, 'push': 9, 'pop': 5, 'test': 5, 'je': 3}

## `0x483980` (309 insns, 854B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!RaiseException, kernel32!RtlUnwind
- **Top mnemonics**: {'mov': 137, 'push': 43, 'pop': 21, 'call': 18, 'cmp': 12}

## `0x483ce0` (109 insns, 262B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 42, 'mov': 24, 'call': 7, 'pop': 7, 'xor': 5}

## `0x483ea0` (227 insns, 548B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (17 CMPs)
- **Top mnemonics**: {'mov': 52, 'push': 24, 'pop': 23, 'call': 22, 'ret': 17}

## `0x4840d0` (21 insns, 50B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'push': 3, 'pop': 3, 'add': 2, 'xor': 2}

## `0x484110` (119 insns, 349B)
- **Verdict**: MEMORY_MOVER — many mov operations (44 MOVs)
- **Top mnemonics**: {'mov': 44, 'push': 19, 'call': 13, 'je': 7, 'cmp': 6}

## `0x484270` (13 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'call': 4, 'mov': 3, 'push': 1, 'test': 1, 'je': 1}

## `0x485720` (333 insns, 1101B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 58, 'movdqa': 31, 'lea': 27, 'sub': 24, 'pop': 21}

## `0x485e00` (122 insns, 299B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'pop': 16, 'mov': 13, 'je': 12, 'xor': 8, 'cmp': 7}

## `0x485f30` (116 insns, 311B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'and': 9, 'add': 8, 'test': 7, 'xor': 5}

## `0x488610` (407 insns, 1237B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetCPInfo
- **Top mnemonics**: {'mov': 119, 'push': 80, 'call': 32, 'lea': 23, 'cmp': 20}

## `0x488b30` (17 insns, 46B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'call': 5, 'mov': 3, 'add': 1, 'pop': 1}

## `0x488b70` (10 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'push': 3, 'lea': 1, 'call': 1, 'leave': 1}

## `0x488b90` (119 insns, 318B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!EnterCriticalSection, kernel32!LeaveCriticalSection
- **Top mnemonics**: {'mov': 33, 'push': 21, 'pop': 17, 'call': 12, 'ret': 10}

## `0x488da0` (27 insns, 88B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!DeleteCriticalSection
- **Top mnemonics**: {'mov': 6, 'call': 5, 'push': 4, 'pop': 3, 'ret': 3}

## `0x488e50` (13 insns, 38B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'push': 1, 'and': 1, 'sub': 1, 'ror': 1}

## `0x488e80` (16 insns, 45B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'ret': 2, 'push': 1, 'pop': 1, 'int3': 1}

## `0x488eb0` (215 insns, 554B)
- **Verdict**: MEMORY_MOVER — many mov operations (41 MOVs)
- **Top mnemonics**: {'push': 59, 'mov': 41, 'call': 20, 'lea': 16, 'pop': 15}

## `0x4890e0` (30 insns, 93B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'pop': 2, 'ret': 2, 'push': 1, 'test': 1}

## `0x489140` (22 insns, 60B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'cmp': 3, 'push': 2, 'je': 2, 'call': 2}

## `0x489180` (36 insns, 91B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!SetLastError
- **Top mnemonics**: {'mov': 11, 'push': 7, 'call': 4, 'pop': 3, 'cmp': 2}

## `0x4891e0` (38 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 11, 'pop': 4, 'call': 3, 'lea': 2}

## `0x489240` (1614 insns, 4290B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!SetLastError
- **Top mnemonics**: {'mov': 468, 'push': 236, 'cmp': 109, 'je': 97, 'jmp': 90}

## `0x48a307` (1341 insns, 3666B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (98 CMPs)
- **Top mnemonics**: {'mov': 421, 'push': 157, 'cmp': 98, 'je': 85, 'jmp': 76}

## `0x48b15e` (236 insns, 591B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (12 CMPs)
- **Top mnemonics**: {'mov': 69, 'push': 49, 'pop': 19, 'lea': 12, 'test': 12}

## `0x48b3b2` (1865 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (91 CMPs)
- **Top mnemonics**: {'mov': 560, 'push': 232, 'je': 122, 'jmp': 99, 'cmp': 91}

## `0x48d9b0` (1667 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (107 CMPs)
- **Top mnemonics**: {'mov': 519, 'push': 161, 'cmp': 107, 'xor': 97, 'add': 70}

## `0x4927b6` (91 insns, 261B)
- **Verdict**: PROCESS — invokes 3 API calls (process dominant)
- **Calls**: kernel32!GetCurrentProcess, kernel32!TerminateProcess, kernel32!ExitProcess
- **Top mnemonics**: {'mov': 21, 'push': 19, 'call': 10, 'lea': 8, 'pop': 6}

## `0x492a20` (21 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 4, 'push': 3, 'call': 3, 'pop': 3, 'neg': 2}

## `0x492a60` (7 insns, 15B)
- **Verdict**: STUB — minimal helper (15B)
- **Top mnemonics**: {'mov': 4, 'push': 1, 'pop': 1, 'ret': 1}

## `0x493ab0` (1166 insns, 2825B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetModuleFileNameW
- **Top mnemonics**: {'push': 264, 'mov': 234, 'pop': 122, 'call': 84, 'test': 63}

## `0x4945c0` (104 insns, 257B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 28, 'push': 17, 'lea': 11, 'pop': 10, 'call': 9}

## `0x4946c6` (418 insns, 1061B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (21 CMPs)
- **Top mnemonics**: {'mov': 138, 'push': 51, 'pop': 37, 'call': 30, 'cmp': 21}

## `0x494af0` (114 insns, 310B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'push': 19, 'call': 9, 'je': 8, 'pop': 8}

## `0x494c30` (18 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'sub': 3, 'je': 2, 'call': 2, 'pop': 2}

## `0x494c70` (230 insns, 809B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 51, 'movsd': 27, 'test': 20, 'je': 20, 'and': 17}

## `0x494fa0` (14 insns, 35B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 8, 'mov': 2, 'call': 1, 'add': 1, 'pop': 1}

## `0x494fd0` (356 insns, 1060B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!RaiseException
- **Top mnemonics**: {'mov': 118, 'and': 31, 'je': 29, 'or': 25, 'test': 18}

## `0x495400` (525 insns, 1374B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (33 CMPs)
- **Top mnemonics**: {'mov': 121, 'push': 93, 'call': 46, 'pop': 42, 'cmp': 33}

## `0x495963` (812 insns, 2032B)
- **Verdict**: PROCESS — invokes 8 API calls (process dominant)
- **Calls**: kernel32!IsProcessorFeaturePresent, kernel32!GetCurrentProcess, kernel32!TerminateProcess, kernel32!IsDebuggerPresent, kernel32!SetUnhandledExceptionFilter
- **Top mnemonics**: {'mov': 198, 'push': 168, 'pop': 79, 'call': 74, 'test': 41}

## `0x496160` (25 insns, 65B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 6, 'mov': 3, 'pop': 3, 'xor': 2, 'call': 2}

## `0x4961b0` (1115 insns, 3224B)
- **Verdict**: FILE_IO — invokes 11 API calls (file_io dominant)
- **Calls**: kernel32!DeleteCriticalSection, kernel32!EnterCriticalSection, kernel32!LeaveCriticalSection, kernel32!GetConsoleMode, kernel32!ReadConsoleW
- **Top mnemonics**: {'mov': 333, 'push': 136, 'cmp': 85, 'call': 68, 'pop': 62}

## `0x496e60` (835 insns, 2076B)
- **Verdict**: FILE_IO — invokes 10 API calls (file_io dominant)
- **Calls**: kernel32!GetDriveTypeW, kernel32!CreateFileW, kernel32!CloseHandle, kernel32!CloseHandle, kernel32!GetFileType
- **Top mnemonics**: {'push': 172, 'mov': 164, 'call': 74, 'pop': 67, 'test': 42}

## `0x497680` (140 insns, 314B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetSystemTimeAsFileTime
- **Top mnemonics**: {'mov': 32, 'push': 32, 'pop': 15, 'call': 10, 'test': 6}

## `0x4977c0` (50 insns, 100B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 13, 'pop': 8, 'mov': 7, 'test': 4, 'lea': 3}

## `0x497830` (26 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 4, 'pop': 3, 'test': 2, 'je': 2}

## `0x497880` (144 insns, 425B)
- **Verdict**: MEMORY_MOVER — many mov operations (50 MOVs)
- **Top mnemonics**: {'mov': 50, 'push': 14, 'call': 10, 'movzx': 10, 'pop': 9}

## `0x497a30` (35 insns, 75B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'lea': 6, 'push': 4, 'pop': 4, 'cmp': 3}

## `0x497a80` (700 insns, 1999B)
- **Verdict**: FILE_IO — invokes 7 API calls (file_io dominant)
- **Calls**: kernel32!WriteFile, kernel32!GetLastError, kernel32!GetConsoleMode, kernel32!GetConsoleOutputCP, kernel32!WriteFile
- **Top mnemonics**: {'mov': 211, 'push': 126, 'call': 37, 'cmp': 36, 'lea': 32}

## `0x498254` (1419 insns, 3901B)
- **Verdict**: FILE_IO — invokes 8 API calls (file_io dominant)
- **Calls**: kernel32!GetLastError, kernel32!WriteFile, kernel32!GetLastError, kernel32!WriteFile, kernel32!GetLastError
- **Top mnemonics**: {'mov': 335, 'cmp': 151, 'push': 144, 'add': 70, 'jmp': 67}

## `0x4991a0` (947 insns, 2414B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (37 CMPs)
- **Top mnemonics**: {'mov': 225, 'push': 141, 'pop': 119, 'call': 100, 'cmp': 37}

## `0x499b10` (614 insns, 1623B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (25 CMPs)
- **Top mnemonics**: {'mov': 145, 'push': 138, 'call': 59, 'pop': 49, 'add': 27}

## `0x49a170` (184 insns, 497B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 45, 'push': 27, 'je': 14, 'cmp': 13, 'call': 10}

## `0x49a370` (1 insns, 5B)
- **Verdict**: THUNK — jumps to another function/trampoline
- **Top mnemonics**: {'jmp': 1}

## `0x49a380` (140 insns, 449B)
- **Verdict**: MEMORY_MOVER — many mov operations (37 MOVs)
- **Top mnemonics**: {'mov': 37, 'pop': 12, 'movsd': 10, 'push': 9, 'and': 9}

## `0x49a550` (45 insns, 114B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 10, 'pop': 8, 'jne': 7, 'cmp': 5, 'ret': 5}

## `0x49a5d0` (793 insns, 2202B)
- **Verdict**: FILE_IO — invokes 1 API calls (file_io dominant)
- **Calls**: kernel32!ReadFile
- **Top mnemonics**: {'mov': 220, 'push': 143, 'pop': 50, 'call': 44, 'cmp': 43}

## `0x49ae70` (303 insns, 748B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (11 CMPs)
- **Top mnemonics**: {'mov': 77, 'push': 62, 'call': 19, 'pop': 19, 'test': 14}

## `0x49b160` (57 insns, 132B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 12, 'push': 9, 'cmp': 4, 'ret': 4}

## `0x49b1f0` (57 insns, 132B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 12, 'push': 9, 'cmp': 4, 'ret': 4}

## `0x49b280` (57 insns, 132B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'pop': 12, 'push': 9, 'cmp': 4, 'ret': 4}

## `0x49b310` (84 insns, 201B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'pop': 17, 'push': 16, 'ret': 6, 'call': 6}

## `0x49b3e0` (5 insns, 11B)
- **Verdict**: STUB — minimal helper (11B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}

## `0x49b3f0` (320 insns, 1084B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (24 CMPs)
- **Top mnemonics**: {'mov': 135, 'cmp': 24, 'push': 22, 'sub': 19, 'add': 14}

## `0x49b830` (467 insns, 1174B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (13 CMPs)
- **Top mnemonics**: {'mov': 123, 'push': 106, 'call': 38, 'pop': 37, 'lea': 24}

## `0x49bd60` (90 insns, 248B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 24, 'test': 16, 'je': 14, 'add': 8, 'jmp': 7}

## `0x49be60` (173 insns, 427B)
- **Verdict**: MEMORY_MOVER — many mov operations (38 MOVs)
- **Top mnemonics**: {'mov': 38, 'push': 33, 'pop': 19, 'call': 17, 'test': 8}

## `0x49c0a0` (40 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'test': 5, 'mov': 4, 'je': 4, 'sub': 3, 'cmp': 3}

## `0x49c250` (1749 insns, 4409B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (123 CMPs)
- **Top mnemonics**: {'mov': 482, 'push': 264, 'cmp': 123, 'call': 108, 'pop': 107}

## `0x49d390` (31 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 7, 'movzx': 4, 'sub': 4, 'push': 3, 'pop': 3}

## `0x49d3e0` (117 insns, 290B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (15 CMPs)
- **Top mnemonics**: {'mov': 16, 'cmp': 15, 'je': 11, 'add': 9, 'jmp': 7}

## `0x49d510` (189 insns, 469B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (31 CMPs)
- **Top mnemonics**: {'cmp': 31, 'mov': 30, 'je': 18, 'pop': 15, 'jne': 13}

## `0x49d6f0` (175 insns, 419B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (26 CMPs)
- **Top mnemonics**: {'mov': 35, 'cmp': 26, 'sub': 14, 'je': 14, 'jne': 14}

## `0x49d8a0` (35 insns, 70B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 12, 'mov': 7, 'pop': 4, 'call': 3, 'add': 3}

## `0x49d8f0` (112 insns, 263B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 28, 'pop': 21, 'test': 11, 'jne': 11, 'ret': 6}

## `0x49da00` (269 insns, 734B)
- **Verdict**: IO_OTHER — invokes 4 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!SetLastError, kernel32!GetLastError, kernel32!SetLastError
- **Top mnemonics**: {'push': 55, 'mov': 53, 'pop': 37, 'call': 32, 'ret': 19}

## `0x49dce0` (289 insns, 809B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (18 CMPs)
- **Top mnemonics**: {'mov': 105, 'push': 38, 'call': 28, 'pop': 21, 'cmp': 18}

## `0x49e00f` (808 insns, 2252B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!EncodePointer
- **Top mnemonics**: {'push': 173, 'mov': 146, 'cmp': 75, 'call': 63, 'je': 57}

## `0x49e8e0` (90 insns, 231B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!DeleteCriticalSection
- **Top mnemonics**: {'push': 19, 'mov': 18, 'pop': 12, 'call': 6, 'cmp': 5}

## `0x49e9d0` (19 insns, 49B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'cmp': 3, 'jne': 2, 'xor': 2, 'pop': 2}

## `0x49ea10` (33 insns, 67B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'add': 5, 'push': 4, 'pop': 4, 'cmp': 3}

## `0x49ea60` (65 insns, 186B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 20, 'push': 12, 'pop': 10, 'xor': 4, 'ret': 3}

## `0x49eb20` (70 insns, 230B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 25, 'push': 15, 'pop': 5, 'cmp': 4, 'call': 4}

## `0x49ec10` (16 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'xor': 5, 'push': 4, 'pop': 4, 'mov': 1, 'call': 1}

## `0x49ec50` (15 insns, 26B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!RtlUnwind
- **Top mnemonics**: {'push': 8, 'pop': 4, 'mov': 1, 'call': 1, 'ret': 1}

## `0x49ec70` (9 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 4, 'mov': 1, 'call': 1, 'add': 1, 'pop': 1}

## `0x49ec90` (22 insns, 58B)
- **Verdict**: MEMORY — invokes 2 API calls (memory dominant)
- **Calls**: kernel32!HeapFree, kernel32!GetLastError
- **Top mnemonics**: {'push': 6, 'mov': 4, 'call': 4, 'pop': 3, 'cmp': 1}

## `0x49ece0` (208 insns, 525B)
- **Verdict**: MEMORY — invokes 3 API calls (memory dominant)
- **Calls**: kernel32!HeapAlloc, kernel32!MultiByteToWideChar, kernel32!WideCharToMultiByte
- **Top mnemonics**: {'je': 38, 'push': 32, 'sub': 31, 'mov': 28, 'pop': 16}

## `0x49f070` (425 insns, 1186B)
- **Verdict**: IO_OTHER — invokes 4 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError, kernel32!SetLastError, kernel32!SetLastError, kernel32!SetLastError
- **Top mnemonics**: {'mov': 118, 'push': 87, 'pop': 59, 'call': 55, 'lea': 21}

## `0x49f520` (58 insns, 149B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'pop': 11, 'call': 6, 'test': 5, 'ret': 4}

## `0x49f5c0` (14 insns, 35B)
- **Verdict**: MEMORY — invokes 1 API calls (memory dominant)
- **Calls**: kernel32!VirtualProtect
- **Top mnemonics**: {'push': 6, 'mov': 2, 'lea': 1, 'call': 1, 'test': 1}

## `0x49f5f0` (747 insns, 2059B)
- **Verdict**: MEMORY — invokes 15 API calls (memory dominant)
- **Calls**: kernel32!FreeLibrary, kernel32!CompareStringW, kernel32!GetDateFormatW, kernel32!GetLocaleInfoW, kernel32!GetTimeFormatW
- **Top mnemonics**: {'push': 233, 'mov': 112, 'call': 99, 'pop': 47, 'ret': 44}

## `0x49fe00` (114 insns, 311B)
- **Verdict**: MEMORY — invokes 1 API calls (memory dominant)
- **Calls**: kernel32!EnumSystemLocalesW
- **Top mnemonics**: {'mov': 40, 'push': 17, 'pop': 17, 'ret': 14, 'call': 13}

## `0x4a08f0` (226 insns, 624B)
- **Verdict**: MEMORY — invokes 2 API calls (memory dominant)
- **Calls**: kernel32!HeapAlloc, kernel32!GetLastError
- **Top mnemonics**: {'push': 64, 'mov': 40, 'call': 22, 'test': 16, 'je': 15}

## `0x4a0f50` (3 insns, 10B)
- **Verdict**: STUB — minimal helper (10B)
- **Top mnemonics**: {'and': 1, 'mov': 1, 'ret': 1}

## `0x4a3490` (686 insns, 1766B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (28 CMPs)
- **Top mnemonics**: {'push': 193, 'mov': 135, 'call': 72, 'lea': 59, 'pop': 45}

## `0x4a3b80` (445 insns, 1185B)
- **Verdict**: MEMORY_MOVER — many mov operations (63 MOVs)
- **Top mnemonics**: {'push': 152, 'mov': 63, 'call': 50, 'lea': 45, 'pop': 36}

## `0x4a4030` (120 insns, 302B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'pop': 23, 'test': 11, 'jne': 11, 'je': 8}

## `0x4a4160` (690 insns, 1782B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!GetACP, kernel32!IsValidCodePage
- **Top mnemonics**: {'push': 121, 'mov': 118, 'pop': 70, 'je': 58, 'call': 53}

## `0x4a4860` (292 insns, 825B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (22 CMPs)
- **Top mnemonics**: {'push': 54, 'mov': 47, 'jne': 25, 'lea': 22, 'cmp': 22}

## `0x4a4ba0` (572 insns, 1444B)
- **Verdict**: MEMORY — invokes 6 API calls (memory dominant)
- **Calls**: kernel32!GetUserDefaultLCID, kernel32!IsValidCodePage, kernel32!IsValidLocale, kernel32!GetLocaleInfoW, kernel32!GetLocaleInfoW
- **Top mnemonics**: {'push': 116, 'mov': 101, 'call': 40, 'pop': 37, 'lea': 34}

## `0x4a5150` (251 insns, 691B)
- **Verdict**: MEMORY — invokes 4 API calls (memory dominant)
- **Calls**: kernel32!GetLocaleInfoW, kernel32!GetLocaleInfoW, kernel32!GetLocaleInfoW, kernel32!EnumSystemLocalesW
- **Top mnemonics**: {'mov': 46, 'push': 46, 'pop': 22, 'call': 18, 'cmp': 17}

## `0x4a5410` (114 insns, 284B)
- **Verdict**: MEMORY — invokes 2 API calls (memory dominant)
- **Calls**: kernel32!GetLocaleInfoW, kernel32!EnumSystemLocalesW
- **Top mnemonics**: {'push': 24, 'mov': 22, 'pop': 12, 'call': 10, 'test': 7}

## `0x4a5530` (758 insns, 1881B)
- **Verdict**: MEMORY — invokes 9 API calls (memory dominant)
- **Calls**: kernel32!GetLocaleInfoW, kernel32!GetLocaleInfoW, kernel32!GetLocaleInfoW, kernel32!GetACP, kernel32!GetLocaleInfoW
- **Top mnemonics**: {'mov': 154, 'push': 143, 'pop': 56, 'call': 50, 'cmp': 40}

## `0x4a5c90` (13 insns, 24B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'pop': 2, 'ret': 2, 'push': 1, 'cmp': 1}

## `0x4a5cb0` (104 insns, 281B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 23, 'test': 18, 'or': 16, 'cmove': 12, 'je': 6}

## `0x4a5dd0` (279 insns, 906B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (17 CMPs)
- **Top mnemonics**: {'mov': 51, 'or': 48, 'test': 27, 'cmove': 22, 'and': 17}

## `0x4a6160` (85 insns, 242B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 21, 'movzx': 13, 'or': 11, 'test': 7, 'cmove': 6}

## `0x4a6260` (65 insns, 199B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 12, 'or': 11, 'test': 6, 'cmp': 6, 'pop': 6}

## `0x4a6330` (52 insns, 109B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 11, 'mov': 8, 'pop': 8, 'call': 4, 'test': 3}

## `0x4a63b0` (5 insns, 11B)
- **Verdict**: STUB — minimal helper (11B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}

## `0x4a63c0` (41 insns, 106B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 14, 'pop': 5, 'ret': 5, 'jne': 4, 'and': 3}

## `0x4a6430` (10 insns, 19B)
- **Verdict**: STUB — minimal helper (19B)
- **Top mnemonics**: {'mov': 3, 'push': 2, 'fnstsw': 1, 'fnclex': 1, 'movsx': 1}

## `0x4a6450` (18 insns, 44B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 6, 'and': 2, 'push': 1, 'sub': 1, 'wait': 1}

## `0x4a6480` (10 insns, 18B)
- **Verdict**: STUB — minimal helper (18B)
- **Top mnemonics**: {'mov': 3, 'push': 2, 'wait': 1, 'fnstsw': 1, 'movsx': 1}

## `0x4a64a0` (39 insns, 91B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'wait': 7, 'test': 5, 'je': 5, 'mov': 4, 'fstp': 4}

## `0x4a6500` (75 insns, 222B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 26, 'pop': 15, 'push': 9, 'ret': 5, 'cmp': 4}

## `0x4a65e0` (72 insns, 172B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 16, 'and': 13, 'or': 13, 'shr': 6, 'shl': 6}

## `0x4a6690` (99 insns, 265B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'and': 26, 'mov': 20, 'or': 12, 'neg': 10, 'sbb': 10}

## `0x4a67a0` (155 insns, 471B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 38, 'and': 22, 'or': 19, 'cmp': 11, 'jmp': 11}

## `0x4a6980` (191 insns, 578B)
- **Verdict**: SIMD_COMPUTE — uses XMM/SIMD operations
- **Top mnemonics**: {'mov': 43, 'and': 35, 'or': 19, 'cmp': 12, 'je': 11}

## `0x4a6bd0` (1915 insns, 5000B)
- **Verdict**: IO_OTHER — invokes 10 API calls (io_other dominant)
- **Calls**: kernel32!SetFilePointerEx, kernel32!GetLastError, kernel32!GetEnvironmentStringsW, kernel32!FreeEnvironmentStringsW, kernel32!SetEnvironmentVariableW
- **Top mnemonics**: {'mov': 477, 'push': 321, 'pop': 154, 'call': 140, 'je': 86}

## `0x4a7fa0` (1713 insns, 4444B)
- **Verdict**: FILE_IO — invokes 16 API calls (file_io dominant)
- **Calls**: kernel32!GetCurrentDirectoryW, kernel32!GetCurrentDirectoryW, kernel32!GetFullPathNameW, kernel32!GetLastError, kernel32!GetFullPathNameW
- **Top mnemonics**: {'mov': 438, 'push': 277, 'pop': 153, 'call': 122, 'test': 84}

## `0x4a9100` (237 insns, 618B)
- **Verdict**: MEMORY — invokes 2 API calls (memory dominant)
- **Calls**: kernel32!HeapReAlloc, kernel32!GetLastError
- **Top mnemonics**: {'push': 56, 'mov': 51, 'test': 19, 'call': 16, 'jne': 12}

## `0x4a936f` (466 insns, 1170B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetLastError
- **Top mnemonics**: {'mov': 117, 'push': 105, 'cmp': 32, 'test': 31, 'je': 30}

## `0x4a9810` (408 insns, 1013B)
- **Verdict**: THREAD — invokes 9 API calls (thread dominant)
- **Calls**: kernel32!TlsFree, kernel32!TlsGetValue, kernel32!TlsSetValue, kernel32!InitializeCriticalSectionAndSpinCount, kernel32!LoadLibraryExW
- **Top mnemonics**: {'push': 89, 'mov': 85, 'pop': 51, 'call': 38, 'test': 25}

## `0x4a9c10` (4 insns, 12B)
- **Verdict**: STUB — minimal helper (12B)
- **Top mnemonics**: {'push': 2, 'mov': 1, 'jmp': 1}

## `0x4a9c20` (1544 insns, 5000B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (97 CMPs)
- **Top mnemonics**: {'mov': 380, 'push': 213, 'cmp': 97, 'lea': 88, 'pop': 72}

## `0x4ab5b0` (320 insns, 774B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!GetStringTypeW
- **Top mnemonics**: {'mov': 88, 'push': 46, 'pop': 24, 'cmp': 14, 'xor': 13}

## `0x4ab8c0` (29 insns, 73B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'push': 7, 'mov': 6, 'pop': 3, 'test': 2, 'je': 2}

## `0x4ab910` (150 insns, 437B)
- **Verdict**: MEMORY_MOVER — many mov operations (50 MOVs)
- **Top mnemonics**: {'mov': 50, 'push': 15, 'pop': 12, 'call': 10, 'movzx': 10}

## `0x4abad0` (45 insns, 103B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 9, 'pop': 6, 'lea': 5, 'push': 4, 'jne': 3}

## `0x4abb40` (17 insns, 51B)
- **Verdict**: MEMORY — invokes 1 API calls (memory dominant)
- **Calls**: kernel32!HeapSize
- **Top mnemonics**: {'push': 4, 'mov': 3, 'call': 3, 'pop': 2, 'ret': 2}

## `0x4abb80` (5 insns, 11B)
- **Verdict**: STUB — minimal helper (11B)
- **Top mnemonics**: {'mov': 2, 'push': 1, 'pop': 1, 'jmp': 1}

## `0x4abb90` (32 insns, 89B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 11, 'push': 5, 'pop': 3, 'cmp': 2, 'test': 2}

## `0x4abbf0` (122 insns, 343B)
- **Verdict**: MEMORY_MOVER — many mov operations (45 MOVs)
- **Top mnemonics**: {'mov': 45, 'pop': 17, 'call': 9, 'push': 8, 'jne': 7}

## `0x4abd50` (975 insns, 2765B)
- **Verdict**: FILE_IO — invokes 7 API calls (file_io dominant)
- **Calls**: kernel32!GetLastError, kernel32!GetFileType, kernel32!GetLastError, kernel32!CloseHandle, kernel32!CloseHandle
- **Top mnemonics**: {'mov': 217, 'push': 169, 'call': 70, 'je': 66, 'cmp': 56}

## `0x4ac820` (494 insns, 1326B)
- **Verdict**: FILE_IO — invokes 6 API calls (file_io dominant)
- **Calls**: kernel32!GetDriveTypeW, kernel32!WriteConsoleW, kernel32!GetLastError, kernel32!WriteConsoleW, kernel32!CreateFileW
- **Top mnemonics**: {'mov': 139, 'push': 78, 'call': 46, 'pop': 40, 'cmp': 22}

## `0x4acd50` (13 insns, 29B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 5, 'push': 2, 'call': 2, 'pop': 2, 'xor': 1}

## `0x4acd70` (34 insns, 84B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 8, 'push': 5, 'pop': 4, 'call': 3, 'jne': 2}

## `0x4acdd0` (34 insns, 94B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 3, 'call': 3, 'lea': 2, 'add': 2}

## `0x4ace30` (228 insns, 1005B)
- **Verdict**: COMPARE_LOGIC — comparison-heavy (18 CMPs)
- **Top mnemonics**: {'movapd': 25, 'mov': 23, 'cmp': 18, 'add': 11, 'movlpd': 10}

## `0x4ad220` (307 insns, 738B)
- **Verdict**: IO_OTHER — invokes 2 API calls (io_other dominant)
- **Calls**: kernel32!SetEndOfFile, kernel32!GetLastError
- **Top mnemonics**: {'push': 71, 'mov': 65, 'pop': 27, 'call': 20, 'cmp': 16}

## `0x4ad510` (144 insns, 660B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!DecodePointer
- **Top mnemonics**: {'mov': 46, 'movsd': 28, 'pop': 14, 'jmp': 12, 'call': 9}

## `0x4ad7b0` (159 insns, 531B)
- **Verdict**: IO_OTHER — invokes 1 API calls (io_other dominant)
- **Calls**: kernel32!IsProcessorFeaturePresent
- **Top mnemonics**: {'mov': 16, 'push': 16, 'call': 13, 'jne': 12, 'cmp': 9}

## `0x4ad9d0` (147 insns, 653B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'movapd': 21, 'mov': 14, 'movlpd': 10, 'mulpd': 8, 'cmp': 8}

## `0x4ae260` (32 insns, 83B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 13, 'push': 5, 'add': 3, 'lea': 2, 'jmp': 1}

## `0x4ae2c0` (11 insns, 23B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 3, 'fld': 2, 'push': 1, 'sub': 1, 'frndint': 1}

## `0x4ae2e0` (146 insns, 499B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'movsd': 28, 'mov': 24, 'jne': 11, 'xor': 9, 'comisd': 8}

## `0x4ae4e0` (109 insns, 312B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 22, 'push': 17, 'add': 11, 'call': 7, 'jmp': 6}

## `0x4ae620` (126 insns, 360B)
- **Verdict**: INTERNAL_LOGIC — mixed internal computation
- **Top mnemonics**: {'mov': 29, 'pop': 14, 'ret': 12, 'test': 10, 'je': 7}
