# svc.exe - IOCTL RECEIVE decoder carve (Stage 9)

Image base `0x00400000`, .rdata `0x004b0000..0x004d1200`.

## 1. IPC-identifying strings in .rdata

| string | ascii VAs | utf-16 VAs |
|---|---|---|
| `Global\EAC_EOSEventDriver` | _none_ | _none_ |
| `\\.\EasyAntiCheat_EOS` | _none_ | _none_ |
| `EasyAntiCheat_EOS` | `0x004bc5bf`, `0x004bc689`, `0x004bc82a`, `0x004bc8eb`, `0x004bcae8`, `0x004bcbf9`, `0x004bcc1a`, `0x004bcd88`, `0x004bd08a`, `0x004caa8c` | `0x004b1844`, `0x004b1b36`, `0x004bd220`, `0x004bd24c`, `0x004bd370`, `0x004bd4d6`, `0x004bdcce`, `0x004bde44`, `0x004bde88`, `0x004be14c` |
| `DeviceIoControl` | _none_ | _none_ |
| `CreateEventW` | `0x004cc386` | _none_ |
| `ReadFile` | `0x004ccb92` | _none_ |
| `GetOverlappedResult` | _none_ | _none_ |
| `OpenEvent` | _none_ | _none_ |
| `WaitForSingleObject` | `0x004ccdb2`, `0x004ccdc8` | _none_ |

## 2. String imm32 materialisation sites

Total materialisation sites across .text: **8** (push/mov imm32).

| string | refs | distinct enclosing fns |
|---|---:|---:|
| `Global\EAC_EOSEventDriver` | 0 | 0 |
| `\\.\EasyAntiCheat_EOS` | 0 | 0 |
| `EasyAntiCheat_EOS` | 8 | 5 |
| `DeviceIoControl` | 0 | 0 |
| `CreateEventW` | 0 | 0 |
| `ReadFile` | 0 | 0 |
| `GetOverlappedResult` | 0 | 0 |
| `OpenEvent` | 0 | 0 |
| `WaitForSingleObject` | 0 | 0 |

## 3. IAT slots and thunks for pipe/IO fns

| fn | IAT slot | #thunks | first thunk VA |
|---|---|---:|---|
| `DeviceIoControl` | _not imported_ | _n/a_ | _n/a_ |
| `ReadFile` | `0x004cc0f4` | 0 | _none_ |
| `GetOverlappedResult` | _not imported_ | _n/a_ | _n/a_ |
| `WaitForSingleObject` | `0x004cc168` | 0 | _none_ |
| `WaitForSingleObjectEx` | `0x004cc16c` | 0 | _none_ |
| `CreateEventW` | `0x004cbf40` | 0 | _none_ |
| `CreateFileW` | `0x004cbf48` | 0 | _none_ |
| `WriteFile` | `0x004cc17c` | 0 | _none_ |
| `OpenEventW` | _not imported_ | _n/a_ | _n/a_ |
| `CancelIo` | _not imported_ | _n/a_ | _n/a_ |

Note: `DeviceIoControl`, `GetOverlappedResult`, `OpenEventW` are NOT in svc's static IAT. Any usage will be via dynamic `GetProcAddress`; the ASCII name strings in .rdata catch those sites.

Finding: The literal strings `Global\EAC_EOSEventDriver` and `\\.\EasyAntiCheat_EOS` are ABSENT from svc's .rdata in both ASCII and UTF-16 encodings. They are either (a) built at runtime by snprintf/wsprintf from the shorter `EasyAntiCheat_EOS` stem (likely — 10 ASCII + 10 UTF-16 hits of that stem exist) or (b) stored encrypted and decrypted on demand. The imm32 materialisations of the ASCII/UTF-16 `EasyAntiCheat_EOS` VAs therefore pinpoint the pipe-name formation sites.

## 4. Candidate IOCTL receive handler functions (ranked)

Scoring: +4 Global\EAC_EOSEventDriver, +2 pipe-path, +2 EasyAntiCheat_EOS, +2 backward-jump loop, +2 strong IAT (ReadFile/DeviceIoControl/GetOverlappedResult), +1 weak IAT.

| rank | fn VA | score | strong strings | IAT calls | loop | #refs |
|---:|---|---:|---|---|:---:|---:|
| 1 | `0x004246f0` | 5 | `EasyAntiCheat_EOS` | CreateFileW:4, WriteFile:1 | Y | 2 |
| 2 | `0x0041b100` | 4 | `EasyAntiCheat_EOS` | _none_ | Y | 3 |
| 3 | `0x0041bb70` | 4 | `EasyAntiCheat_EOS` | _none_ | Y | 1 |
| 4 | `0x0042ae10` | 4 | `EasyAntiCheat_EOS` | _none_ | Y | 1 |
| 5 | `0x0042b650` | 2 | `EasyAntiCheat_EOS` | _none_ | N | 1 |

## 5. Hash-cmp candidates inside top receivers

### fn `0x004246f0` (score 5, end ~`0x00424f9b`)

| cmp VA | hash value (u32) | event-name match (short/full) |
|---|---|---|
| `0x004248a6` | `0x05ffffe5` | _no match_ |

### fn `0x0041b100` (score 4, end ~`0x0041b9d1`)

_no plausible cmp-imm32 hash candidates (imm >= 0x10000 and not in image range)_

### fn `0x0041bb70` (score 4, end ~`0x0041c309`)

_no plausible cmp-imm32 hash candidates (imm >= 0x10000 and not in image range)_

### fn `0x0042ae10` (score 4, end ~`0x0042b448`)

_no plausible cmp-imm32 hash candidates (imm >= 0x10000 and not in image range)_

### fn `0x0042b650` (score 2, end ~`0x0042b86b`)

_no plausible cmp-imm32 hash candidates (imm >= 0x10000 and not in image range)_

## 6. 24-entry flat u32 tables in .rdata (hash-table candidates)

Total 24-entry candidate tables: **1**

### table @ `0x004b1d18`  (0 / 24 entries match event-name hashes)

| idx | value | event match |
|---:|---|---|
| 0 | `0x01010102` | _no match_ |
| 1 | `0x01010101` | _no match_ |
| 2 | `0x01010101` | _no match_ |
| 3 | `0x01010101` | _no match_ |
| 4 | `0x01010101` | _no match_ |
| 5 | `0x01010101` | _no match_ |
| 6 | `0x01010101` | _no match_ |
| 7 | `0x01010001` | _no match_ |
| 8 | `0x01010101` | _no match_ |
| 9 | `0x01010101` | _no match_ |
| 10 | `0x01010101` | _no match_ |
| 11 | `0x01010101` | _no match_ |
| 12 | `0x01010101` | _no match_ |
| 13 | `0x01010101` | _no match_ |
| 14 | `0x01010101` | _no match_ |
| 15 | `0x01010101` | _no match_ |
| 16 | `0x01010101` | _no match_ |
| 17 | `0x01010101` | _no match_ |
| 18 | `0x01010101` | _no match_ |
| 19 | `0x01010101` | _no match_ |
| 20 | `0x01010101` | _no match_ |
| 21 | `0x01010101` | _no match_ |
| 22 | `0x01010101` | _no match_ |
| 23 | `0x00010101` | _no match_ |

## 7. Cross-reference summary

Hash values collected from cmp-imm in top-12 candidates: **1**.
Cross-reference matches against AntiCheat.* event-name hash corpus (fmix64 M1/M1+M2, fnv1a 32/64, crc32, fmix64(fnv1a_64)): **0**.
24-entry-table entries matching corpus: **0**.

No event-name hash match found with the attempted algorithm set. The real hash is likely a non-standard rotation (e.g. seeded Murmur3_128 lower-64, XxHash32/64 with a specific seed, or EOS-internal). Pivot to seeded-hash brute-force in a follow-up stage.

## Reproducibility

```
python svc_ioctl_receiver_carve.py
```
