# EAC `.rdata` → Code Pointer Byte-Scan

Generated: 2026-11-23 15:00:47

Every 8-byte little-endian value in each non-executable section that points to an address inside an executable section = a static function-pointer / vtable-entry / callback-array-entry.

| binary | total rdata->code pointers |
|---|---:|
| driver | 100 |
| bdll | 1,847 |
| adll | 237 |
| eossdk | 44,792 |
| launcher | 3,694 |

## driver

| section | pointer count | sample ptrs (first 5) |
|---|---:|---|
| `..rdata` | 53 | `0x14028f878` → `0x140810000`<br>`0x140292fc0` → `0x1418b0000`<br>`0x140293a50` → `0x1410f0000`<br>`0x1402d0098` → `0x140261940`<br>`0x1402d00a0` → `0x140261fe0` |
| `..data` | 47 | `0x1403271a0` → `0x1402610f0`<br>`0x1403271a8` → `0x140261100`<br>`0x1403271b0` → `0x140261110`<br>`0x1403271b8` → `0x140261100`<br>`0x1403271c0` → `0x140261120` |

## bdll

| section | pointer count | sample ptrs (first 5) |
|---|---:|---|
| `..rdata` | 1,842 | `0x1802945a0` → `0x1802412e0`<br>`0x1802945a8` → `0x1802412e0`<br>`0x1802945b0` → `0x180249180`<br>`0x1802945b8` → `0x180250ec0`<br>`0x1802945c0` → `0x180254c50` |
| `..data` | 5 | `0x18030a0e0` → `0x18022dda0`<br>`0x18030a0f0` → `0x18022ddb0`<br>`0x18030a100` → `0x18022ddc0`<br>`0x18030a110` → `0x18022de00`<br>`0x18030a120` → `0x18022ddd0` |

## adll

| section | pointer count | sample ptrs (first 5) |
|---|---:|---|
| `..rdata` | 230 | `0x1800ea0c0` → `0x1800cb500`<br>`0x1800ea0c8` → `0x1800cbba0`<br>`0x1800ea0f0` → `0x1800cd320`<br>`0x1800ea0f8` → `0x1800cd800`<br>`0x1800ea100` → `0x1800cde00` |
| `..data` | 7 | `0x1821c94d8` → `0x18001bf8b`<br>`0x1821d0668` → `0x1800cab80`<br>`0x1821d0670` → `0x1800cabe0`<br>`0x1821d0678` → `0x1800cac70`<br>`0x1821d0680` → `0x1800cac20` |

## eossdk

| section | pointer count | sample ptrs (first 5) |
|---|---:|---|
| `..rdata` | 44,409 | `0x181a791a8` → `0x181a6af10`<br>`0x181a791b0` → `0x181a6f560`<br>`0x181a791b8` → `0x181a6af10`<br>`0x181a791c0` → `0x181a6f580`<br>`0x181a791c8` → `0x181a6f580` |
| `..data` | 383 | `0x182c620c8` → `0x180061dc0`<br>`0x182c620d0` → `0x180061e30`<br>`0x182c62150` → `0x1800cec80`<br>`0x182c62160` → `0x1800ced70`<br>`0x182c62170` → `0x180007820` |

## launcher

| section | pointer count | sample ptrs (first 5) |
|---|---:|---|
| `..rdata` | 2,347 | `0x1402e5040` → `0x1401045c0`<br>`0x1402e5048` → `0x140081c10`<br>`0x1402e5050` → `0x140104610`<br>`0x1402e5058` → `0x140081d20`<br>`0x1402e5060` → `0x140081de0` |
| `..data` | 1,347 | `0x14049d000` → `0x1402c41b0`<br>`0x14049d008` → `0x1402c1fe0`<br>`0x14049d010` → `0x1402c61f0`<br>`0x14049d018` → `0x1402bac40`<br>`0x14049d020` → `0x1402bf630` |

