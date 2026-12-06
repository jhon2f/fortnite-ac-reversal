# EAC IMAGE_TLS_DIRECTORY Full Byte-Decode

Generated: 2026-11-23 15:31:11

| binary | has TLS | callbacks | template bytes | zerofill | index VA | cb-array VA |
|---|:-:|---:|---:|---:|---|---|
| driver | - | - | - | - | - | - |
| bdll | - | - | - | - | - | - |
| adll | - | - | - | - | - | - |
| eossdk | YES | 2 | 344 | 0 | `0x182cd6cfc` | `0x181a7da00` |
| launcher | YES | 0 | 8 | 0 | `0x1404ac680` | `0x140469d78` |
| svc | YES | 0 | 8 | 0 | `0x4d4900` | `0x4cba4c` |

## eossdk

- StartAddressOfRawData: `0x182b7a8b0`
- EndAddressOfRawData:   `0x182b7aa08`
- Template size:         344 bytes
- SizeOfZeroFill:        0 bytes
- AddressOfIndex:        `0x182cd6cfc`
- AddressOfCallBacks:    `0x181a7da00`
- Characteristics:       `0x00500000`
- Template first bytes:  `0000000000000000000000000000000000000000000000000000000000000000000000000000000060e5b781010000000000000000000080000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`

### Callbacks (2)

- #0: `0x181a6d630`
- #1: `0x181a6dd40`

## launcher

- StartAddressOfRawData: `0x1404d7000`
- EndAddressOfRawData:   `0x1404d7008`
- Template size:         8 bytes
- SizeOfZeroFill:        0 bytes
- AddressOfIndex:        `0x1404ac680`
- AddressOfCallBacks:    `0x140469d78`
- Characteristics:       `0x00300000`
- Template first bytes:  `0000000000000080`

### Callbacks (0)

_(none)_

## svc

- StartAddressOfRawData: `0x4d7000`
- EndAddressOfRawData:   `0x4d7008`
- Template size:         8 bytes
- SizeOfZeroFill:        0 bytes
- AddressOfIndex:        `0x4d4900`
- AddressOfCallBacks:    `0x4cba4c`
- Characteristics:       `0x00300000`
- Template first bytes:  `0000000000000080`

### Callbacks (0)

_(none)_

