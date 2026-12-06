# svc.exe — ALL 1,341 functions SEMANTICALLY classified

Byte-verified via IAT-call analysis per function.

## Semantic class distribution

| Class | Count | % |
|---|---|---|
| LOGIC_INTERNAL | 631 | 47.1% |
| HELPER_SMALL | 438 | 32.7% |
| STUB_THUNK | 101 | 7.5% |
| ERROR | 28 | 2.1% |
| NETWORK | 27 | 2.0% |
| MODULE | 21 | 1.6% |
| FILE_IO | 21 | 1.6% |
| THREAD | 13 | 1.0% |
| PROCESS | 11 | 0.8% |
| REGISTRY | 9 | 0.7% |
| TIMING | 8 | 0.6% |
| STRING_FORMAT | 7 | 0.5% |
| SCM | 7 | 0.5% |
| CRYPTO | 7 | 0.5% |
| MEMORY_ALLOC | 5 | 0.4% |
| SYNC | 4 | 0.3% |
| TPM | 3 | 0.2% |

## Per-function semantic (first 300)

| VA | Insns | Semantic | First 3 API calls |
|---|---|---|---|
| `0x401110` | 33 | **HELPER_SMALL** |  |
| `0x401180` | 76 | **MODULE** | kernel32!FreeLibrary |
| `0x401280` | 160 | **LOGIC_INTERNAL** |  |
| `0x401500` | 462 | **LOGIC_INTERNAL** |  |
| `0x401c10` | 19 | **HELPER_SMALL** |  |
| `0x401c40` | 9 | **STUB_THUNK** |  |
| `0x401c60` | 36 | **HELPER_SMALL** |  |
| `0x401ce0` | 43 | **HELPER_SMALL** |  |
| `0x401d60` | 45 | **HELPER_SMALL** |  |
| `0x401de0` | 38 | **HELPER_SMALL** |  |
| `0x401e50` | 45 | **HELPER_SMALL** |  |
| `0x401ee0` | 39 | **HELPER_SMALL** |  |
| `0x401f50` | 153 | **LOGIC_INTERNAL** |  |
| `0x402100` | 619 | **LOGIC_INTERNAL** |  |
| `0x402950` | 116 | **MODULE** | kernel32!LoadLibraryA, kernel32!GetProcAddress, kernel32!GetProcAddress |
| `0x402ac0` | 47 | **HELPER_SMALL** |  |
| `0x402b50` | 72 | **LOGIC_INTERNAL** |  |
| `0x402c20` | 36 | **HELPER_SMALL** |  |
| `0x402c90` | 1084 | **LOGIC_INTERNAL** |  |
| `0x403cb0` | 858 | **MEMORY_ALLOC** | kernel32!GlobalFree, kernel32!GlobalFree |
| `0x404960` | 37 | **HELPER_SMALL** |  |
| `0x4049e0` | 78 | **LOGIC_INTERNAL** |  |
| `0x404ac0` | 230 | **LOGIC_INTERNAL** |  |
| `0x404d70` | 91 | **LOGIC_INTERNAL** |  |
| `0x404e80` | 98 | **LOGIC_INTERNAL** |  |
| `0x404fa0` | 57 | **LOGIC_INTERNAL** |  |
| `0x405060` | 231 | **LOGIC_INTERNAL** |  |
| `0x405360` | 80 | **LOGIC_INTERNAL** |  |
| `0x405450` | 4 | **STUB_THUNK** |  |
| `0x405460` | 78 | **LOGIC_INTERNAL** |  |
| `0x405540` | 13 | **HELPER_SMALL** |  |
| `0x405580` | 19 | **HELPER_SMALL** |  |
| `0x4055c0` | 19 | **HELPER_SMALL** |  |
| `0x405600` | 18 | **HELPER_SMALL** |  |
| `0x405640` | 9 | **STUB_THUNK** |  |
| `0x405660` | 27 | **HELPER_SMALL** |  |
| `0x4056b0` | 31 | **HELPER_SMALL** |  |
| `0x405710` | 57 | **LOGIC_INTERNAL** |  |
| `0x4057d0` | 8 | **STUB_THUNK** |  |
| `0x4057f0` | 15 | **HELPER_SMALL** |  |
| `0x405820` | 4 | **STUB_THUNK** |  |
| `0x405830` | 86 | **LOGIC_INTERNAL** |  |
| `0x405940` | 76 | **LOGIC_INTERNAL** |  |
| `0x405a30` | 429 | **LOGIC_INTERNAL** |  |
| `0x405fd0` | 46 | **HELPER_SMALL** |  |
| `0x406050` | 235 | **LOGIC_INTERNAL** |  |
| `0x406360` | 80 | **LOGIC_INTERNAL** |  |
| `0x406480` | 297 | **LOGIC_INTERNAL** |  |
| `0x4068b0` | 91 | **LOGIC_INTERNAL** |  |
| `0x4069c0` | 4 | **STUB_THUNK** |  |
| `0x4069d0` | 120 | **LOGIC_INTERNAL** |  |
| `0x406b40` | 190 | **LOGIC_INTERNAL** |  |
| `0x406d50` | 162 | **LOGIC_INTERNAL** |  |
| `0x406f50` | 193 | **LOGIC_INTERNAL** |  |
| `0x407210` | 351 | **LOGIC_INTERNAL** |  |
| `0x407750` | 113 | **LOGIC_INTERNAL** |  |
| `0x4078b0` | 101 | **LOGIC_INTERNAL** |  |
| `0x407a00` | 488 | **TIMING** | kernel32!GetSystemTimeAsFileTime |
| `0x408160` | 238 | **LOGIC_INTERNAL** |  |
| `0x408580` | 139 | **LOGIC_INTERNAL** |  |
| `0x408790` | 120 | **LOGIC_INTERNAL** |  |
| `0x408930` | 151 | **LOGIC_INTERNAL** |  |
| `0x408ac0` | 441 | **LOGIC_INTERNAL** |  |
| `0x409040` | 587 | **MODULE** | kernel32!FreeLibrary, kernel32!FreeLibrary |
| `0x409920` | 48 | **MODULE** | kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!LoadLibraryW |
| `0x4099b0` | 531 | **LOGIC_INTERNAL** |  |
| `0x40a070` | 53 | **LOGIC_INTERNAL** |  |
| `0x40a120` | 71 | **LOGIC_INTERNAL** |  |
| `0x40a1d0` | 36 | **MODULE** | kernel32!FreeLibrary, kernel32!FreeLibrary |
| `0x40a220` | 37 | **HELPER_SMALL** |  |
| `0x40a2a0` | 507 | **MODULE** | kernel32!FreeLibrary, kernel32!FreeLibrary |
| `0x40a9c0` | 555 | **LOGIC_INTERNAL** |  |
| `0x40b170` | 38 | **HELPER_SMALL** |  |
| `0x40b1c0` | 57 | **LOGIC_INTERNAL** |  |
| `0x40b280` | 47 | **HELPER_SMALL** |  |
| `0x40b310` | 129 | **LOGIC_INTERNAL** |  |
| `0x40b4b0` | 93 | **LOGIC_INTERNAL** |  |
| `0x40b5e0` | 104 | **LOGIC_INTERNAL** |  |
| `0x40b700` | 30 | **HELPER_SMALL** |  |
| `0x40b760` | 5 | **STUB_THUNK** |  |
| `0x40b770` | 5 | **STUB_THUNK** |  |
| `0x40b780` | 65 | **LOGIC_INTERNAL** |  |
| `0x40b850` | 74 | **LOGIC_INTERNAL** |  |
| `0x40b930` | 930 | **LOGIC_INTERNAL** |  |
| `0x40c9d0` | 87 | **LOGIC_INTERNAL** |  |
| `0x40cb10` | 59 | **LOGIC_INTERNAL** |  |
| `0x40cbe0` | 100 | **LOGIC_INTERNAL** |  |
| `0x40cd10` | 142 | **LOGIC_INTERNAL** |  |
| `0x40ced0` | 75 | **LOGIC_INTERNAL** |  |
| `0x40cfd0` | 57 | **LOGIC_INTERNAL** |  |
| `0x40d090` | 10 | **HELPER_SMALL** |  |
| `0x40d4b0` | 53 | **LOGIC_INTERNAL** |  |
| `0x40d5f0` | 34 | **FILE_IO** | kernel32!FindFirstFileW, kernel32!FindClose |
| `0x40d660` | 29 | **FILE_IO** | kernel32!GetFileAttributesW, kernel32!CreateDirectoryW |
| `0x40d6b0` | 97 | **LOGIC_INTERNAL** | kernel32!ExpandEnvironmentStringsW |
| `0x40d7c0` | 37 | **FILE_IO** | kernel32!CreateFileW, kernel32!GetFileTime, kernel32!CloseHandle |
| `0x40d840` | 124 | **FILE_IO** | kernel32!FindFirstFileW, kernel32!FindClose |
| `0x40da00` | 249 | **LOGIC_INTERNAL** |  |
| `0x40dd40` | 201 | **LOGIC_INTERNAL** |  |
| `0x40e000` | 82 | **LOGIC_INTERNAL** |  |
| `0x40e100` | 69 | **LOGIC_INTERNAL** |  |
| `0x40e1f0` | 50 | **LOGIC_INTERNAL** |  |
| `0x40e2b0` | 20 | **HELPER_SMALL** |  |
| `0x40e300` | 10 | **HELPER_SMALL** |  |
| `0x40e320` | 5 | **STUB_THUNK** |  |
| `0x40e380` | 45 | **HELPER_SMALL** |  |
| `0x40e400` | 181 | **LOGIC_INTERNAL** |  |
| `0x40e670` | 56 | **LOGIC_INTERNAL** |  |
| `0x40e710` | 104 | **LOGIC_INTERNAL** |  |
| `0x40e860` | 54 | **LOGIC_INTERNAL** |  |
| `0x40e900` | 9 | **STUB_THUNK** |  |
| `0x40e950` | 250 | **LOGIC_INTERNAL** |  |
| `0x40ed00` | 86 | **LOGIC_INTERNAL** |  |
| `0x40edf0` | 90 | **LOGIC_INTERNAL** |  |
| `0x40eee0` | 27 | **HELPER_SMALL** |  |
| `0x40ef40` | 139 | **LOGIC_INTERNAL** |  |
| `0x40f110` | 22 | **HELPER_SMALL** |  |
| `0x40f150` | 105 | **LOGIC_INTERNAL** |  |
| `0x40f2d0` | 186 | **LOGIC_INTERNAL** |  |
| `0x40f550` | 104 | **LOGIC_INTERNAL** |  |
| `0x40f6c0` | 67 | **LOGIC_INTERNAL** |  |
| `0x40f790` | 26 | **HELPER_SMALL** |  |
| `0x40f840` | 59 | **LOGIC_INTERNAL** |  |
| `0x40f8e0` | 332 | **LOGIC_INTERNAL** |  |
| `0x40fdd0` | 33 | **HELPER_SMALL** |  |
| `0x40fe50` | 33 | **HELPER_SMALL** |  |
| `0x40fed0` | 33 | **HELPER_SMALL** |  |
| `0x40ff50` | 33 | **HELPER_SMALL** |  |
| `0x40ffd0` | 150 | **LOGIC_INTERNAL** |  |
| `0x4101c0` | 1260 | **LOGIC_INTERNAL** |  |
| `0x412740` | 94 | **LOGIC_INTERNAL** |  |
| `0x4128b0` | 239 | **LOGIC_INTERNAL** |  |
| `0x412bc0` | 68 | **LOGIC_INTERNAL** |  |
| `0x412ca0` | 47 | **HELPER_SMALL** |  |
| `0x412d30` | 296 | **LOGIC_INTERNAL** |  |
| `0x413160` | 212 | **LOGIC_INTERNAL** |  |
| `0x413440` | 199 | **LOGIC_INTERNAL** |  |
| `0x413810` | 162 | **LOGIC_INTERNAL** |  |
| `0x4139f0` | 121 | **LOGIC_INTERNAL** |  |
| `0x413b70` | 49 | **HELPER_SMALL** |  |
| `0x413c00` | 8 | **STUB_THUNK** |  |
| `0x413c20` | 19 | **HELPER_SMALL** |  |
| `0x413c50` | 10 | **HELPER_SMALL** |  |
| `0x413c70` | 5 | **STUB_THUNK** |  |
| `0x413c80` | 16 | **HELPER_SMALL** |  |
| `0x413d10` | 15 | **SYNC** | kernel32!CreateEventW |
| `0x413d40` | 6 | **FILE_IO** | kernel32!CloseHandle |
| `0x413d50` | 6 | **SYNC** | kernel32!SetEvent |
| `0x413d60` | 6 | **SYNC** | kernel32!ResetEvent |
| `0x413d70` | 9 | **PROCESS** | kernel32!WaitForSingleObject |
| `0x413d90` | 10 | **THREAD** | kernel32!InitializeCriticalSection |
| `0x413db0` | 6 | **THREAD** | kernel32!DeleteCriticalSection |
| `0x413dc0` | 12 | **THREAD** | kernel32!EnterCriticalSection |
| `0x413de0` | 6 | **THREAD** | kernel32!LeaveCriticalSection |
| `0x413df0` | 71 | **THREAD** | kernel32!CreateThread, kernel32!CloseHandle |
| `0x413ea0` | 16 | **PROCESS** | kernel32!WaitForSingleObject, kernel32!CloseHandle |
| `0x413ed0` | 36 | **HELPER_SMALL** |  |
| `0x413f20` | 113 | **LOGIC_INTERNAL** |  |
| `0x4140a0` | 149 | **LOGIC_INTERNAL** | shell32!SHGetFolderPathW |
| `0x4142b0` | 125 | **LOGIC_INTERNAL** |  |
| `0x414430` | 44 | **HELPER_SMALL** |  |
| `0x4144a0` | 34 | **HELPER_SMALL** |  |
| `0x414500` | 68 | **LOGIC_INTERNAL** |  |
| `0x4145b0` | 43 | **HELPER_SMALL** |  |
| `0x414620` | 64 | **LOGIC_INTERNAL** |  |
| `0x4146c0` | 360 | **LOGIC_INTERNAL** |  |
| `0x414c20` | 143 | **STRING_FORMAT** | kernel32!WideCharToMultiByte, kernel32!WideCharToMultiByte |
| `0x414de0` | 94 | **STRING_FORMAT** | kernel32!MultiByteToWideChar, kernel32!MultiByteToWideChar |
| `0x414ef0` | 149 | **LOGIC_INTERNAL** |  |
| `0x4150c0` | 60 | **LOGIC_INTERNAL** |  |
| `0x415150` | 288 | **LOGIC_INTERNAL** |  |
| `0x4154f0` | 315 | **LOGIC_INTERNAL** |  |
| `0x415910` | 310 | **LOGIC_INTERNAL** |  |
| `0x415cc0` | 5 | **STUB_THUNK** |  |
| `0x415cd0` | 201 | **LOGIC_INTERNAL** |  |
| `0x415f80` | 81 | **LOGIC_INTERNAL** |  |
| `0x416070` | 240 | **LOGIC_INTERNAL** |  |
| `0x4163d0` | 171 | **LOGIC_INTERNAL** |  |
| `0x4165a0` | 163 | **LOGIC_INTERNAL** |  |
| `0x416780` | 163 | **LOGIC_INTERNAL** |  |
| `0x4169c0` | 191 | **LOGIC_INTERNAL** |  |
| `0x416c70` | 45 | **TIMING** | kernel32!GetSystemTime |
| `0x416cf0` | 11 | **HELPER_SMALL** |  |
| `0x416d10` | 137 | **LOGIC_INTERNAL** | kernel32!FileTimeToSystemTime |
| `0x416ed0` | 23 | **HELPER_SMALL** |  |
| `0x416f30` | 131 | **LOGIC_INTERNAL** |  |
| `0x4170c0` | 38 | **HELPER_SMALL** |  |
| `0x417140` | 24 | **HELPER_SMALL** |  |
| `0x417190` | 33 | **MODULE** | kernel32!GetProcAddress |
| `0x417220` | 27 | **MODULE** | kernel32!LoadLibraryW |
| `0x417290` | 32 | **MODULE** | kernel32!GetProcAddress |
| `0x417310` | 32 | **MODULE** | kernel32!GetProcAddress |
| `0x417390` | 284 | **MODULE** | kernel32!GetSystemDirectoryW, kernel32!LoadLibraryW, kernel32!LoadLibraryW |
| `0x417770` | 174 | **MEMORY_ALLOC** | kernel32!LocalAlloc, kernel32!LocalAlloc, kernel32!LocalFree |
| `0x4179c0` | 104 | **LOGIC_INTERNAL** |  |
| `0x417b30` | 129 | **LOGIC_INTERNAL** |  |
| `0x417cf0` | 164 | **LOGIC_INTERNAL** |  |
| `0x417f10` | 17 | **HELPER_SMALL** |  |
| `0x417f50` | 45 | **PROCESS** | kernel32!GetCurrentProcess, kernel32!IsWow64Process2 |
| `0x417ff0` | 59 | **LOGIC_INTERNAL** |  |
| `0x4180b0` | 251 | **LOGIC_INTERNAL** |  |
| `0x418400` | 79 | **LOGIC_INTERNAL** |  |
| `0x418500` | 183 | **LOGIC_INTERNAL** |  |
| `0x418760` | 131 | **LOGIC_INTERNAL** |  |
| `0x418930` | 19 | **HELPER_SMALL** |  |
| `0x418970` | 4 | **STUB_THUNK** |  |
| `0x418980` | 4 | **STUB_THUNK** |  |
| `0x4189d0` | 27 | **MODULE** | kernel32!FreeLibrary |
| `0x418a10` | 10 | **HELPER_SMALL** |  |
| `0x418a30` | 1034 | **MODULE** | kernel32!LoadLibraryW, kernel32!GetProcAddress, kernel32!GetProcAddress |
| `0x4199f0` | 60 | **LOGIC_INTERNAL** |  |
| `0x419a90` | 386 | **ERROR** | kernel32!GetLastError, kernel32!GetLastError, kernel32!GetLastError |
| `0x419fd0` | 53 | **LOGIC_INTERNAL** |  |
| `0x41a080` | 3 | **STUB_THUNK** |  |
| `0x41a090` | 221 | **LOGIC_INTERNAL** |  |
| `0x41a3d0` | 133 | **LOGIC_INTERNAL** |  |
| `0x41a5d0` | 40 | **HELPER_SMALL** |  |
| `0x41a670` | 45 | **HELPER_SMALL** |  |
| `0x41a730` | 142 | **LOGIC_INTERNAL** |  |
| `0x41a940` | 57 | **LOGIC_INTERNAL** |  |
| `0x41aa00` | 328 | **PROCESS** | kernel32!GetCurrentProcess, advapi32!OpenProcessToken, advapi32!GetTokenInformat |
| `0x41ae50` | 192 | **FILE_IO** | kernel32!GetModuleFileNameW, kernel32!CreateFileW, kernel32!GetFileInformationBy |
| `0x41b100` | 759 | **SCM** | advapi32!OpenSCManagerW, kernel32!Sleep, kernel32!GetLastError |
| `0x41bb70` | 608 | **ERROR** | kernel32!SetFileAttributesW, kernel32!GetLastError, kernel32!DeleteFileW |
| `0x41c3b0` | 315 | **LOGIC_INTERNAL** |  |
| `0x41c830` | 51 | **PROCESS** | kernel32!GetCurrentProcess, advapi32!OpenProcessToken, advapi32!GetTokenInformat |
| `0x41c8c0` | 226 | **ERROR** | kernel32!GetModuleFileNameW, kernel32!GetLastError, shell32!ShellExecuteExW |
| `0x41cc30` | 42 | **PROCESS** | kernel32!GetCurrentProcessId |
| `0x41d710` | 336 | **LOGIC_INTERNAL** |  |
| `0x41db90` | 104 | **LOGIC_INTERNAL** |  |
| `0x41dcc0` | 212 | **LOGIC_INTERNAL** |  |
| `0x41dfc0` | 54 | **LOGIC_INTERNAL** |  |
| `0x41e070` | 8 | **STUB_THUNK** |  |
| `0x41e090` | 339 | **LOGIC_INTERNAL** |  |
| `0x41e4f0` | 20 | **HELPER_SMALL** |  |
| `0x41e540` | 14 | **HELPER_SMALL** |  |
| `0x41e560` | 471 | **ERROR** | kernel32!GetModuleFileNameW, kernel32!SetFileAttributesW, kernel32!Sleep |
| `0x41ec60` | 267 | **SCM** | advapi32!CreateServiceW, advapi32!ChangeServiceConfig2W, advapi32!CloseServiceHa |
| `0x41f030` | 125 | **LOGIC_INTERNAL** |  |
| `0x41f1e0` | 148 | **LOGIC_INTERNAL** |  |
| `0x41f3d0` | 109 | **REGISTRY** | advapi32!RegOpenKeyExW, advapi32!RegDeleteValueW, advapi32!RegCloseKey |
| `0x41f560` | 125 | **FILE_IO** | kernel32!GetTempPathW, kernel32!MoveFileW |
| `0x41f720` | 37 | **HELPER_SMALL** |  |
| `0x41f7a0` | 100 | **LOGIC_INTERNAL** |  |
| `0x41f8d0` | 134 | **LOGIC_INTERNAL** | shell32!SHFileOperationW |
| `0x41fad0` | 78 | **LOGIC_INTERNAL** |  |
| `0x41fbc0` | 52 | **LOGIC_INTERNAL** |  |
| `0x41fc70` | 132 | **LOGIC_INTERNAL** |  |
| `0x41fe10` | 15 | **HELPER_SMALL** |  |
| `0x41fe80` | 207 | **LOGIC_INTERNAL** |  |
| `0x4200b0` | 6 | **STUB_THUNK** |  |
| `0x4200c0` | 40 | **HELPER_SMALL** |  |
| `0x420120` | 239 | **LOGIC_INTERNAL** |  |
| `0x420420` | 92 | **LOGIC_INTERNAL** |  |
| `0x420520` | 85 | **LOGIC_INTERNAL** |  |
| `0x420610` | 156 | **LOGIC_INTERNAL** |  |
| `0x4207e0` | 188 | **LOGIC_INTERNAL** |  |
| `0x420a20` | 29 | **HELPER_SMALL** |  |
| `0x420a70` | 44 | **HELPER_SMALL** |  |
| `0x420b00` | 49 | **HELPER_SMALL** |  |
| `0x420b80` | 5 | **STUB_THUNK** |  |
| `0x420b90` | 5 | **STUB_THUNK** |  |
| `0x420ba0` | 29 | **HELPER_SMALL** |  |
| `0x420be0` | 9 | **STUB_THUNK** |  |
| `0x420c00` | 9 | **STUB_THUNK** |  |
| `0x420c20` | 5 | **STUB_THUNK** |  |
| `0x420c30` | 5 | **STUB_THUNK** |  |
| `0x420c40` | 4 | **STUB_THUNK** |  |
| `0x420c50` | 158 | **LOGIC_INTERNAL** |  |
| `0x420e60` | 13 | **HELPER_SMALL** |  |
| `0x420ea0` | 104 | **LOGIC_INTERNAL** |  |
| `0x421020` | 76 | **LOGIC_INTERNAL** |  |
| `0x421120` | 14 | **HELPER_SMALL** |  |
| `0x421140` | 5 | **STUB_THUNK** |  |
| `0x421150` | 7 | **STUB_THUNK** |  |
| `0x421160` | 5 | **STUB_THUNK** |  |
| `0x421170` | 7 | **STUB_THUNK** |  |
| `0x421180` | 74 | **LOGIC_INTERNAL** |  |
| `0x421250` | 113 | **LOGIC_INTERNAL** |  |
| `0x421370` | 66 | **LOGIC_INTERNAL** |  |
| `0x421420` | 59 | **LOGIC_INTERNAL** |  |
| `0x4214c0` | 19 | **HELPER_SMALL** |  |
| `0x421500` | 40 | **HELPER_SMALL** |  |
| `0x421580` | 97 | **LOGIC_INTERNAL** |  |
| `0x4216a0` | 357 | **LOGIC_INTERNAL** |  |
| `0x421b20` | 160 | **LOGIC_INTERNAL** |  |
| `0x421d30` | 42 | **HELPER_SMALL** |  |
| `0x421dc0` | 53 | **LOGIC_INTERNAL** |  |
| `0x421e70` | 14 | **HELPER_SMALL** |  |
| `0x421ea0` | 26 | **HELPER_SMALL** |  |
| `0x421ef0` | 26 | **HELPER_SMALL** |  |
| `0x421f40` | 23 | **HELPER_SMALL** |  |
| `0x421f90` | 19 | **HELPER_SMALL** |  |
| `0x421fd0` | 14 | **HELPER_SMALL** |  |
| `0x421ff0` | 5 | **STUB_THUNK** |  |
| `0x422000` | 35 | **HELPER_SMALL** |  |
| `0x422080` | 8 | **STUB_THUNK** |  |
| `0x4220a0` | 57 | **LOGIC_INTERNAL** |  |
| `0x422130` | 70 | **LOGIC_INTERNAL** |  |
| `0x422210` | 147 | **LOGIC_INTERNAL** |  |
