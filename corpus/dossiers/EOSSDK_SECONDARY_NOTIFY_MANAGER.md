# EOSSDK secondary notify-manager carve (Stage 49)

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- primary notify-manager singleton (Stage 40): `0x182d1c9e8`
- primary notify-manager vtable (Stage 40): `0x181cdf888`
- primary FIRE fn (Stage 40 slot off 0x20): `0x180a305b0`
- sibling fn (holder-iteration loop): `0x180a305e0`
- [rip+disp] displacement: `0x2311558`

## 1. RIP-relative resolution

Scanned body of fn `0x180a305e0` for `[rip+0x2311558]`:

| insn VA | insn | target VA |
|---|---|---|
| `0x180a30609` | `mov rcx, qword ptr [rip + 0x2311558]` | `0x182d41b68` |

=> **secondary manager .data slot VA: `0x182d41b68`** (section `.data`)

## 2. Writers / Readers of the secondary slot

- writers: **1**
- readers: **54394**
- address-takers: **0**
- others (cmp/test/arith): **0**

### 2a. Writers
| site VA | insn | reg |
|---|---|---|
| `0x180be8ab9` | `mov qword ptr [rip + 0x21590a8], rax` | `rax` |

### 2b. Writer-source LEA chase
| writer VA | lea VA | obj VA | vtable VA | mode |
|---|---|---|---|---|
| `0x180be8ab9` | `0x180be8ab2` | `0x182c7b328` | `0x181c8cb40` | `indirect_obj` |

### 2c. Readers (first 60)
| site VA | insn | reg |
|---|---|---|
| `0x1809c62e7` | `mov rcx, qword ptr [rip + 0x237b87a]` | `rcx` |
| `0x1809c6310` | `mov rcx, qword ptr [rip + 0x237b851]` | `rcx` |
| `0x1809d1ed7` | `mov rcx, qword ptr [rip + 0x236fc8a]` | `rcx` |
| `0x1809d1f00` | `mov rcx, qword ptr [rip + 0x236fc61]` | `rcx` |
| `0x1809d2377` | `mov rcx, qword ptr [rip + 0x236f7ea]` | `rcx` |
| `0x1809d23a0` | `mov rcx, qword ptr [rip + 0x236f7c1]` | `rcx` |
| `0x1809d26d7` | `mov rcx, qword ptr [rip + 0x236f48a]` | `rcx` |
| `0x1809d2700` | `mov rcx, qword ptr [rip + 0x236f461]` | `rcx` |
| `0x1809d2cb7` | `mov rcx, qword ptr [rip + 0x236eeaa]` | `rcx` |
| `0x1809d2ce0` | `mov rcx, qword ptr [rip + 0x236ee81]` | `rcx` |
| `0x1809d3347` | `mov rcx, qword ptr [rip + 0x236e81a]` | `rcx` |
| `0x1809d3370` | `mov rcx, qword ptr [rip + 0x236e7f1]` | `rcx` |
| `0x1809d37d7` | `mov rcx, qword ptr [rip + 0x236e38a]` | `rcx` |
| `0x1809d3800` | `mov rcx, qword ptr [rip + 0x236e361]` | `rcx` |
| `0x1809d3b37` | `mov rcx, qword ptr [rip + 0x236e02a]` | `rcx` |
| `0x1809d3b60` | `mov rcx, qword ptr [rip + 0x236e001]` | `rcx` |
| `0x1809d3fd9` | `mov rcx, qword ptr [rip + 0x236db88]` | `rcx` |
| `0x1809d4002` | `mov rcx, qword ptr [rip + 0x236db5f]` | `rcx` |
| `0x1809d4337` | `mov rcx, qword ptr [rip + 0x236d82a]` | `rcx` |
| `0x1809d4360` | `mov rcx, qword ptr [rip + 0x236d801]` | `rcx` |
| `0x1809d47c9` | `mov rcx, qword ptr [rip + 0x236d398]` | `rcx` |
| `0x1809d47f2` | `mov rcx, qword ptr [rip + 0x236d36f]` | `rcx` |
| `0x1809d4c69` | `mov rcx, qword ptr [rip + 0x236cef8]` | `rcx` |
| `0x1809d4c92` | `mov rcx, qword ptr [rip + 0x236cecf]` | `rcx` |
| `0x1809d4fc9` | `mov rcx, qword ptr [rip + 0x236cb98]` | `rcx` |
| `0x1809d4ff2` | `mov rcx, qword ptr [rip + 0x236cb6f]` | `rcx` |
| `0x1809d5329` | `mov rcx, qword ptr [rip + 0x236c838]` | `rcx` |
| `0x1809d5352` | `mov rcx, qword ptr [rip + 0x236c80f]` | `rcx` |
| `0x1809d5909` | `mov rcx, qword ptr [rip + 0x236c258]` | `rcx` |
| `0x1809d5932` | `mov rcx, qword ptr [rip + 0x236c22f]` | `rcx` |
| `0x1809d5c67` | `mov rcx, qword ptr [rip + 0x236befa]` | `rcx` |
| `0x1809d5c90` | `mov rcx, qword ptr [rip + 0x236bed1]` | `rcx` |
| `0x1809d5eb9` | `mov rcx, qword ptr [rip + 0x236bca8]` | `rcx` |
| `0x1809d5ee2` | `mov rcx, qword ptr [rip + 0x236bc7f]` | `rcx` |
| `0x1809d6659` | `mov rcx, qword ptr [rip + 0x236b508]` | `rcx` |
| `0x1809d6682` | `mov rcx, qword ptr [rip + 0x236b4df]` | `rcx` |
| `0x1809d68a7` | `mov rcx, qword ptr [rip + 0x236b2ba]` | `rcx` |
| `0x1809d68d0` | `mov rcx, qword ptr [rip + 0x236b291]` | `rcx` |
| `0x1809d8969` | `mov rcx, qword ptr [rip + 0x23691f8]` | `rcx` |
| `0x1809d8992` | `mov rcx, qword ptr [rip + 0x23691cf]` | `rcx` |
| `0x1809d8cd7` | `mov rcx, qword ptr [rip + 0x2368e8a]` | `rcx` |
| `0x1809d8d00` | `mov rcx, qword ptr [rip + 0x2368e61]` | `rcx` |
| `0x1809d9529` | `mov rcx, qword ptr [rip + 0x2368638]` | `rcx` |
| `0x1809d9552` | `mov rcx, qword ptr [rip + 0x236860f]` | `rcx` |
| `0x1809d9ad9` | `mov rcx, qword ptr [rip + 0x2368088]` | `rcx` |
| `0x1809d9b02` | `mov rcx, qword ptr [rip + 0x236805f]` | `rcx` |
| `0x1809d9ee9` | `mov rcx, qword ptr [rip + 0x2367c78]` | `rcx` |
| `0x1809d9f12` | `mov rcx, qword ptr [rip + 0x2367c4f]` | `rcx` |
| `0x1809dac27` | `mov rcx, qword ptr [rip + 0x2366f3a]` | `rcx` |
| `0x1809dac50` | `mov rcx, qword ptr [rip + 0x2366f11]` | `rcx` |
| `0x1809db1f8` | `mov rcx, qword ptr [rip + 0x2366969]` | `rcx` |
| `0x1809db51e` | `mov rcx, qword ptr [rip + 0x2366643]` | `rcx` |
| `0x1809db53e` | `mov rcx, qword ptr [rip + 0x2366623]` | `rcx` |
| `0x1809db753` | `mov rcx, qword ptr [rip + 0x236640e]` | `rcx` |
| `0x1809db775` | `mov rcx, qword ptr [rip + 0x23663ec]` | `rcx` |
| `0x1809db828` | `mov rcx, qword ptr [rip + 0x2366339]` | `rcx` |
| `0x1809db94c` | `mov rcx, qword ptr [rip + 0x2366215]` | `rcx` |
| `0x1809db976` | `mov rcx, qword ptr [rip + 0x23661eb]` | `rcx` |
| `0x1809db9b8` | `mov rcx, qword ptr [rip + 0x23661a9]` | `rcx` |
| `0x1809dba1d` | `mov rcx, qword ptr [rip + 0x2366144]` | `rcx` |
| ... | _(54334 more)_ | |

## 3. Secondary singleton object + vtable

- **object VA:** `0x182c7b328` (section `.data`)
- store layout: `indirect_obj`  (`*(slot) = &obj; obj[0] = vtable`)
- **vtable VA:** `0x181c8cb40` (section `.rdata`)
- **vtable slot count:** 128

## 4. Secondary vtable slot enumeration

| idx | off | fn VA | enc fn | fire hits | klass | primary fn @ same off | vs primary |
|---|---|---|---|---|---|---|---|
| 0 | `0x0` | `0x18112d960` | `0x18112d960` | 0 | unknown | `0x181394550` | DIFFERENT |
| 1 | `0x8` | `0x1809dc3b0` | `0x1809dc3b0` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 2 | `0x10` | `0x18112d8b0` | `0x18112d8b0` | 0 | unknown | `0x180a00050` | DIFFERENT |
| 3 | `0x18` | `0x180aac430` | `0x180aac430` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 4 | `0x20` | `0x18112d8e0` | `0x18112d8e0` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 5 | `0x28` | `0x18168c140` | `0x18168c140` | 0 | unknown | `0x1813bf0e0` | DIFFERENT |
| 6 | `0x30` | `0x18112d940` | `0x18112d940` | 0 | unknown | `0x181a6e1a8` | DIFFERENT |
| 7 | `0x38` | `0x18110ad50` | `0x18110ad50` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 8 | `0x40` | `0x1809dc3b0` | `0x1809dc3b0` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 9 | `0x48` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x1813bf0e0` | DIFFERENT |
| 10 | `0x50` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x1813b7a00` | DIFFERENT |
| 11 | `0x58` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x180a28d00` | DIFFERENT |
| 12 | `0x60` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 13 | `0x68` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x1813b8a70` | DIFFERENT |
| 14 | `0x70` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x181394670` | DIFFERENT |
| 15 | `0x78` | `0x18110ad60` | `0x18110ad60` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 16 | `0x80` | `0x1809dc3c0` | `0x1809dc3c0` | 0 | unknown | `0x181394630` | DIFFERENT |
| 17 | `0x88` | `0x1809dc3c0` | `0x1809dc3c0` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 18 | `0x90` | `0x18112d950` | `0x18112d950` | 0 | unknown | `0x1813c48a0` | DIFFERENT |
| 19 | `0x98` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x180a28bc0` | DIFFERENT |
| 20 | `0xa0` | `0x180a35e44` | `0x180a35e44` | 0 | unknown | `0x1813b1cc0` | DIFFERENT |
| 21 | `0xa8` | `0x180a35da8` | `0x180a35da8` | 0 | unknown | `0x180a28d00` | DIFFERENT |
| 22 | `0xb0` | `0x181162d80` | `0x181162d80` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 23 | `0xb8` | `0x181162bf4` | `0x181162bf4` | 0 | unknown | `0x1813b7170` | DIFFERENT |
| 24 | `0xc0` | `0x180a35cf0` | `0x180a35cf0` | 0 | unknown | `0x1813c36e0` | DIFFERENT |
| 25 | `0xc8` | `0x180a35c8c` | `0x180a35c8c` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 26 | `0xd0` | `0x180a35d3c` | `0x180a35d3c` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 27 | `0xd8` | `0x180a35d10` | `0x180a35d10` | 0 | unknown | `0x18132d390` | DIFFERENT |
| 28 | `0xe0` | `0x180a35bd0` | `0x180a35bd0` | 0 | unknown | `0x181396890` | DIFFERENT |
| 29 | `0xe8` | `0x180a35bf0` | `0x180a35bf0` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 30 | `0xf0` | `0x180a35cd0` | `0x180a35cd0` | 0 | unknown | `0x180a1c580` | DIFFERENT |
| 31 | `0xf8` | `0x181153070` | `0x181153070` | 0 | unknown | `0x1810093b0` | DIFFERENT |
| 32 | `0x100` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | unknown | `0x1813945b0` | DIFFERENT |
| 33 | `0x108` | `0x181162e84` | `0x181162e84` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 34 | `0x110` | `0x181162e1c` | `0x181162e1c` | 0 | unknown | `0x181a6e1a8` | DIFFERENT |
| 35 | `0x118` | `0x181162ce0` | `0x181162ce0` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 36 | `0x120` | `0x181162c40` | `0x181162c40` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 37 | `0x128` | `0x181162d30` | `0x181162d30` | 0 | unknown | `0x1813b71c0` | DIFFERENT |
| 38 | `0x130` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | `0x1813b1c00` | DIFFERENT |
| 39 | `0x138` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 40 | `0x140` | `0x181162d74` | `0x181162d74` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 41 | `0x148` | `0x181162cc8` | `0x181162cc8` | 0 | unknown | `0x1813b71c0` | DIFFERENT |
| 42 | `0x150` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x181394460` | DIFFERENT |
| 43 | `0x158` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x1809dbeb0` | DIFFERENT |
| 44 | `0x160` | `0x180a28b90` | `0x180a28b90` | 1 | fire-dispatch | `0x1813b1f60` | DIFFERENT |
| 45 | `0x168` | `0x180a28bd0` | `0x180a28bd0` | 1 | fire-dispatch | `0x180a2d1b0` | DIFFERENT |
| 46 | `0x170` | `0x180a99010` | `0x180a99010` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 47 | `0x178` | `0x180a99010` | `0x180a99010` | 0 | unknown | `0x1813b7050` | DIFFERENT |
| 48 | `0x180` | `0x181153ff0` | `0x181153ff0` | 0 | trampoline | `0x180a00050` | DIFFERENT |
| 49 | `0x188` | `0x181153ff0` | `0x181153ff0` | 0 | trampoline | `0x180a28d00` | DIFFERENT |
| 50 | `0x190` | `0x181153fe0` | `0x181153fe0` | 0 | trampoline | `0x180a28cf0` | DIFFERENT |
| 51 | `0x198` | `0x181127010` | `0x181127010` | 0 | unknown | `0x180bb3fc0` | DIFFERENT |
| 52 | `0x1a0` | `0x1809dccb0` | `0x1809dccb0` | 0 | unknown | `0x181a6e1a8` | DIFFERENT |
| 53 | `0x1a8` | `0x1809dccc0` | `0x1809dccc0` | 0 | unknown | `0x180a28d00` | DIFFERENT |
| 54 | `0x1b0` | `0x1809dc3c0` | `0x1809dc3c0` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 55 | `0x1b8` | `0x1809dc3c0` | `0x1809dc3c0` | 0 | unknown | `0x1813b70f0` | DIFFERENT |
| 56 | `0x1c0` | `0x1809dccd0` | `0x1809dccd0` | 0 | unknown | `0x1813b1340` | DIFFERENT |
| 57 | `0x1c8` | `0x18112b0f0` | `0x18112b0f0` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 58 | `0x1d0` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | `0x180a305b0` | DIFFERENT |
| 59 | `0x1d8` | `0x1814ead20` | `0x1814ead20` | 0 | unknown | `0x180c2b650` | DIFFERENT |
| 60 | `0x1e0` | `0x18114f890` | `0x18114f890` | 0 | unknown | `0x1813b2470` | DIFFERENT |
| 61 | `0x1e8` | `0x1814eb110` | `0x1814eb110` | 0 | unknown | `0x180a28d00` | DIFFERENT |
| 62 | `0x1f0` | `0x18114f7e0` | `0x18114f7e0` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 63 | `0x1f8` | `0x18114f870` | `0x18114f870` | 0 | unknown | `0x180a2b620` | DIFFERENT |
| 64 | `0x200` | `0x181126fa0` | `0x181126fa0` | 0 | unknown | `0x1813b16a0` | DIFFERENT |
| 65 | `0x208` | `0x1809dce60` | `0x1809dce60` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 66 | `0x210` | `0x180a11c80` | `0x180a11c80` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 67 | `0x218` | `0x18110b6e0` | `0x18110b6e0` | 0 | unknown | `0x180a35b20` | DIFFERENT |
| 68 | `0x220` | `0x18110b720` | `0x18110b720` | 0 | unknown | `0x181a6e1a8` | DIFFERENT |
| 69 | `0x228` | `0x18110d4d0` | `0x18110d4d0` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 70 | `0x230` | `0x18110df60` | `0x18110df60` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 71 | `0x238` | `0x18110f230` | `0x18110f230` | 0 | unknown | `0x1813b73c0` | DIFFERENT |
| 72 | `0x240` | `0x18110f080` | `0x18110f080` | 0 | unknown | `0x18137c9d0` | DIFFERENT |
| 73 | `0x248` | `0x18110f250` | `0x18110f250` | 0 | unknown | `0x18130dca0` | DIFFERENT |
| 74 | `0x250` | `0x181162cd4` | `0x181162cd4` | 0 | unknown | `0x181a6e1a8` | DIFFERENT |
| 75 | `0x258` | `0x181162c34` | `0x181162c34` | 0 | unknown | `0x180a2d1b0` | DIFFERENT |
| 76 | `0x260` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | `0x180a28eb0` | DIFFERENT |
| 77 | `0x268` | `0x181162d68` | `0x181162d68` | 0 | unknown | `0x1813b74b0` | DIFFERENT |
| 78 | `0x270` | `0x181162c58` | `0x181162c58` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 79 | `0x278` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 80 | `0x280` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 81 | `0x288` | `0x180a35c24` | `0x180a35c24` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 82 | `0x290` | `0x181162e3c` | `0x181162e3c` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 83 | `0x298` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 84 | `0x2a0` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 85 | `0x2a8` | `0x180a1c580` | `0x180a1c580` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 86 | `0x2b0` | `0x181141a90` | `0x181141a90` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 87 | `0x2b8` | `0x181141ad0` | `0x181141ad0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 88 | `0x2c0` | `0x181141b50` | `0x181141b50` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 89 | `0x2c8` | `0x181153e40` | `0x181153e40` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 90 | `0x2d0` | `0x181153fb0` | `0x181153fb0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 91 | `0x2d8` | `0x1809db9b0` | `0x1809db9b0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 92 | `0x2e0` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 93 | `0x2e8` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 94 | `0x2f0` | `0x1809db1d0` | `0x1809db1d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 95 | `0x2f8` | `0x180bbe710` | `0x180bbe710` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 96 | `0x300` | `0x180bbe710` | `0x180bbe710` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 97 | `0x308` | `0x180bbead0` | `0x180bbead0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 98 | `0x310` | `0x18115f850` | `0x18115f850` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 99 | `0x318` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 100 | `0x320` | `0x180a28eb0` | `0x180a28eb0` | 1 | fire-dispatch | - | ABSENT_IN_PRIMARY |
| 101 | `0x328` | `0x180c2b7d0` | `0x180c2b7d0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 102 | `0x330` | `0x1811609c0` | `0x1811609c0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 103 | `0x338` | `0x180a28bc0` | `0x180a28bc0` | 1 | fire-dispatch | - | ABSENT_IN_PRIMARY |
| 104 | `0x340` | `0x181153c90` | `0x181153c90` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 105 | `0x348` | `0x181153ce0` | `0x181153ce0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 106 | `0x350` | `0x18115f500` | `0x18115f500` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 107 | `0x358` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 108 | `0x360` | `0x180a28eb0` | `0x180a28eb0` | 1 | fire-dispatch | - | ABSENT_IN_PRIMARY |
| 109 | `0x368` | `0x181160910` | `0x181160910` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 110 | `0x370` | `0x181150a90` | `0x181150a90` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 111 | `0x378` | `0x180a1c580` | `0x180a1c580` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 112 | `0x380` | `0x18114f240` | `0x18114f240` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 113 | `0x388` | `0x18114f320` | `0x18114f320` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 114 | `0x390` | `0x18115f760` | `0x18115f760` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 115 | `0x398` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 116 | `0x3a0` | `0x180a28eb0` | `0x180a28eb0` | 1 | fire-dispatch | - | ABSENT_IN_PRIMARY |
| 117 | `0x3a8` | `0x181160800` | `0x181160800` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 118 | `0x3b0` | `0x1811377a0` | `0x1811377a0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 119 | `0x3b8` | `0x181137e60` | `0x181137e60` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 120 | `0x3c0` | `0x180a27ff0` | `0x180a27ff0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 121 | `0x3c8` | `0x180a00050` | `0x180a00050` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 122 | `0x3d0` | `0x180a1e1c0` | `0x180a1e1c0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 123 | `0x3d8` | `0x180a1e1b0` | `0x180a1e1b0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 124 | `0x3e0` | `0x180a1e110` | `0x180a1e110` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 125 | `0x3e8` | `0x1809dbf80` | `0x1809dbf80` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 126 | `0x3f0` | `0x180a1e0e0` | `0x180a1e0e0` | 0 | unknown | - | ABSENT_IN_PRIMARY |
| 127 | `0x3f8` | `0x180a19110` | `0x180a19110` | 0 | unknown | - | ABSENT_IN_PRIMARY |

## 5. Comparison with primary vtable (Stage 40)

- primary vtable VA: `0x181cdf888`  (slots: 78)
- secondary vtable VA: `0x181c8cb40` (slots: 128)
- shared offsets (both have a fn at the same offset): **78**
- IDENTICAL slots (same fn at same offset): **0**
- DIFFERENT slots (same offset, diff fn): **78**
- shared fn VAs anywhere in both vtables: **6**
- inferred relationship: **RELATED_SIBLINGS**

## 6. Role summary

- slot classification histogram: `{'unknown': 119, 'fire-dispatch': 6, 'trampoline': 3}`
- secondary FIRE slot: idx 44 (off `0x160`) -> fn `0x180a28b90`, body contains **1** `call [reg+0x18]` sites

The primary notify-manager's slot at offset `0x20` fans out via
fn `0x180a305b0` for one notify class, while its sibling
fn `0x180a305e0` (offset 0x30 further in) hard-codes a
reference to this secondary manager at `[rip+0x2311558]`.
This gives the two-level hierarchy:

```
  PRIMARY  singleton @ 0x182d1c9e8
    -> vtable @ 0x181cdf888  (top-level dispatch; 64 slots)
       -> sibling fn 0x180a305e0 forwards to:
  SECONDARY slot @ 0x182d41b68
    -> obj @ 0x182c7b328
    -> vtable @ 0x181c8cb40  (128 slots)
```