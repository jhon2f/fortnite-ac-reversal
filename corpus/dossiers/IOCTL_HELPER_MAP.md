# EAC IOCTL Handler — Native Helper Map

| IOCTL | Handler VA | Native helper calls |
|---|---|---|
| `0x22E007` | `0x1400C79C0` | `0x14027BF40` (memmove), `0x14027BF40` (memmove) |
| `0x22E017` | `0x1400CAEC3` | `0x140248220` (SafeDispatch_PreserveFlags), `0x140248220` (SafeDispatch_PreserveFlags), `0x14027C200` (memset), `0x14027C200` (memset) |
| `0x22E01B` | `0x1400CB391` | `0x1402482A0` (SafeDispatch_UserCallback) |
| `0x22E01F` | `0x1400CB637` | `0x1402482A0` (SafeDispatch_UserCallback) |
| `0x22E023` | `0x1400CC32F` | none in first 0x400 bytes |
| `0x22E04F` | `0x1400CD26C` | none in first 0x400 bytes |
| `0x22E053` | `0x1400CD4FA` | `0x14027BE40` (memcmp) |
| `0x22E05B` | `0x1400CD89E` | `0x14027BE40` (memcmp), `0x14027BE40` (memcmp), `0x14027BF40` (memmove), `0x14027BF40` (memmove), `0x14027BF40` (memmove), `0x14027C200` (memset) |
| `0x22E063` | `0x1400CDD2E` | none in first 0x400 bytes |
| `0x22E067` | `0x1400CE12D` | `0x14027C200` (memset), `0x14027C200` (memset), `0x14027C200` (memset), `0x14027C200` (memset), `0x14027C200` (memset), `0x14027C200` (memset) |
| `0x22E06B` | `0x1400CE405` | none in first 0x400 bytes |
