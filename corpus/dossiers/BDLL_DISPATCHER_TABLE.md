# bdll Dispatcher-Table Enumeration (region `0x180228f00..0x180229400`)

Found 19 dispatcher-entry candidates.

| # | VA | jmp -> | subtype | dispatch +offset | context writes | ctx reads |
|---:|---|---|---|---|---|---|
| 1 | `0x180228f42` | `0x180406eff` | - | - | - | `rcx, qword ptr [r12 + 0xb8]` |
| 2 | `0x180228f6e` | `0x1803d5cb4` | - | - | - | - |
| 3 | `0x180228f9a` | `0x18039e0d2` | - | - | - | `rax, qword ptr [r12 + 0xb8]` |
| 4 | `0x180228fc6` | `0x1803a044f` | `0x-c8` | `+0x3982d9` | - | `rax, qword ptr [r12 + 0x48]` |
| 5 | `0x180228ff5` | `0x1803a0690` | - | - | - | `rcx, qword ptr [r12 + 0xb8]` |
| 6 | `0x180229021` | `0x1803cc472` | `0x30` | `+0x3a1504` | - | `rax, qword ptr [r12 + 0x48]` |
| 7 | `0x180229050` | `0x1803e70e5` | - | `+0x2f8` | - | `rax, qword ptr [r12]` |
| 8 | `0x180229080` | `0x18039095a` | `0x-88` | `+0x3982d9` | - | `rax, qword ptr [r12 + 0x48]` |
| 9 | `0x1802290b6` | `0x1803a60c3` | - | `+0x30` | qword ptr [rax + 0x30], rdx | `rax, qword ptr [r12 + 0xb8]`, `rcx, qword ptr [r12 + 0xf0]`, `rdx, qword ptr [r12 + 0x130]` |
| 10 | `0x18022911f` | `0x1803ca621` | - | - | - | - |
| 11 | `0x18022914c` | `0x1803c8c72` | - | - | - | `rax, qword ptr [r12 + 0x190]`, `rax, qword ptr [r12 + 0xb8]` |
| 12 | `0x1802291a4` | `0x1803ca8b2` | - | - | - | `rax, qword ptr [r12 + 0xb8]` |
| 13 | `0x1802291fc` | `0x1803da3a4` | - | - | - | `rax, qword ptr [r12]` |
| 14 | `0x180229246` | `0x1803e3e9c` | `0x-88` | `+0x3982d9` | - | `rax, qword ptr [r12 + 0x190]`, `rax, qword ptr [r12 + 0x48]` |
| 15 | `0x180229272` | `0x1803c24d3` | `0x-88` | `+0x3982d9` | - | `rax, qword ptr [r12 + 0x48]` |
| 16 | `0x1802292cc` | `0x1803a21c7` | - | - | - | - |
| 17 | `0x1802292f8` | `0x1803a16ba` | - | - | - | `rax, qword ptr [r12 + 0x118]` |
| 18 | `0x180229350` | `0x180393bf4` | - | - | - | `rcx, qword ptr [r12 + 0xb8]` |
| 19 | `0x18022937c` | `0x18040bf64` | - | - | - | - |

