# EAC PE CheckSum Validation + Overlay / Slack-Space Scan

Generated: 2026-11-23 15:25:26

Byte-level validation of IMAGE_OPTIONAL_HEADER.CheckSum and scan for bytes after the last section or gaps between sections.

## Checksum validation

| binary | stored | computed | match | file size | last section end | overlay |
|---|---|---|:-:|---:|---:|---:|
| driver | `0x2c11e7d` | `0x2c11e7d` | YES | 46,171,808 | 46,150,656 | 21,152 |
| bdll | `0x32219f` | `0x1727d6e` | **NO** | 24,245,760 | 24,245,760 | 0 |
| adll | `0x22c1f05` | `0x22c1f05` | YES | 36,403,128 | 36,392,448 | 10,680 |
| eossdk | `0x2da323e` | `0x2da323e` | YES | 47,839,632 | 47,818,240 | 21,392 |
| launcher | `0x4ff7cc` | `0x4ff7cc` | YES | 5,210,040 | 5,199,360 | 10,680 |
| svc | `0x101010` | `0x101010` | YES | 1,041,336 | 1,030,656 | 10,680 |

## Overlay data (bytes after last section)

### driver - 21,152 bytes overlay

First 64 bytes: `a0520000000202003082528f06092a864886f70d010702a08252803082527c020101310f300d06096086480165030402010500305c060a2b0601040182370201`

### adll - 10,680 bytes overlay

First 64 bytes: `b829000000020200308229aa06092a864886f70d010702a082299b30822997020101310f300d06096086480165030402010500305c060a2b0601040182370201`

### eossdk - 21,392 bytes overlay

First 64 bytes: `90530000000202003082537f06092a864886f70d010702a08253703082536c020101310f300d06096086480165030402010500305c060a2b0601040182370201`

### launcher - 10,680 bytes overlay

First 64 bytes: `b829000000020200308229aa06092a864886f70d010702a082299b30822997020101310f300d06096086480165030402010500305c060a2b0601040182370201`

### svc - 10,680 bytes overlay

First 64 bytes: `b829000000020200308229aa06092a864886f70d010702a082299b30822997020101310f300d06096086480165030402010500305c060a2b0601040182370201`


## Inter-section gaps > 32 bytes


