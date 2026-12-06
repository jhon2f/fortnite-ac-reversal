# adll Minidump — Loaded Modules + Resolver Pool Resolution

Dump: `C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp` (78,524,557 bytes)
Total loaded modules: 31

## All loaded modules

| name | base | size |
|---|---|---:|
| `python3.dll` | `0x21fdd4e0000` | 61,440 |
| `python.exe` | `0x7ff717530000` | 106,496 |
| `EasyAntiCheat.packed (1).dll` | `0x7ffd94a80000` | 36,687,872 |
| `python311.dll` | `0x7ffdceb90000` | 6,078,464 |
| `_ctypes.pyd` | `0x7ffe61d00000` | 126,976 |
| `libffi-8.dll` | `0x7ffe6b710000` | 45,056 |
| `version.dll` | `0x7ffe93da0000` | 40,960 |
| `VCRUNTIME140.dll` | `0x7ffe973a0000` | 110,592 |
| `dbgcore.dll` | `0x7ffe9ab10000` | 212,992 |
| `dbghelp.dll` | `0x7ffe9ad80000` | 2,101,248 |
| `KERNELBASE.dll` | `0x7ffe9b3a0000` | 3,104,768 |
| `bcryptprimitives.dll` | `0x7ffe9b6f0000` | 532,480 |
| `ucrtbase.dll` | `0x7ffe9b780000` | 1,048,576 |
| `msvcp_win.dll` | `0x7ffe9b9e0000` | 643,072 |
| `gdi32full.dll` | `0x7ffe9ba80000` | 1,150,976 |
| `win32u.dll` | `0x7ffe9bba0000` | 139,264 |
| `bcrypt.dll` | `0x7ffe9bd00000` | 159,744 |
| `advapi32.dll` | `0x7ffe9bd30000` | 724,992 |
| `msvcrt.dll` | `0x7ffe9bdf0000` | 647,168 |
| `rpcrt4.dll` | `0x7ffe9be90000` | 1,179,648 |
| `user32.dll` | `0x7ffe9bfb0000` | 1,708,032 |
| `ws2_32.dll` | `0x7ffe9c160000` | 438,272 |
| `kernel32.dll` | `0x7ffe9c950000` | 794,624 |
| `ole32.dll` | `0x7ffe9ca20000` | 1,224,704 |
| `imm32.dll` | `0x7ffe9cbb0000` | 192,512 |
| `sechost.dll` | `0x7ffe9cca0000` | 651,264 |
| `psapi.dll` | `0x7ffe9cd40000` | 32,768 |
| `combase.dll` | `0x7ffe9d770000` | 3,489,792 |
| `oleaut32.dll` | `0x7ffe9dad0000` | 839,680 |
| `gdi32.dll` | `0x7ffe9dc80000` | 176,128 |
| `ntdll.dll` | `0x7ffe9dd10000` | 2,064,384 |

## Pool pointers per module

| module | pool-pointer count |
|---|---:|
| `EasyAntiCheat.packed (1).dll` | 1625 |
| `ntdll.dll` | 1 |

## EXACT-match API resolution

Pool pointers found: 1626
EXACT-RVA-match resolved: **0** (0%)

| pool off | ptr VA | module | API name |
|---|---|---|---|
