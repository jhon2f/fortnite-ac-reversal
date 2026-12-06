# EAC — master IAT usage across all 4 binaries

219 unique IAT imports used across driver/bdll/adll/svc.

Each entry lists which binaries use the import + how many functions in each binary call it.

---

## `KERNEL32.dll!GetLastError`

Total callers: 82

- **adll** (3): `0x18008f1b6, 0x180097740, 0x18009bb6e`
- **svc** (79): `0x41978e, 0x419a96, 0x419cd4, 0x419efa, 0x41b106, 0x41bb76, 0x41bfe3, 0x41c934, 0x41ca29, 0x41e639` +69 more

---

## `KERNEL32.dll!LoadLibraryW`

Total callers: 32

- **adll** (26): `0x18001e005, 0x18001e3ba, 0x18001e6f6, 0x18001ead4, 0x18001eea3, 0x18001f218, 0x18001f5fc, 0x18001f9bb, 0x18001fd20, 0x1800200b8` +16 more
- **svc** (6): `0x409920, 0x417223, 0x417546, 0x418a9f, 0x423fd6, 0x44a690`

---

## `KERNEL32.dll!CloseHandle`

Total callers: 29

- **adll** (3): `0x18008e986, 0x180097740, 0x18009bb6e`
- **svc** (26): `0x40d7e0, 0x413d40, 0x413e20, 0x413ea0, 0x41aa4c, 0x41af5e, 0x41afb8, 0x41c834, 0x41ca29, 0x4241e6` +16 more

---

## `KERNEL32.dll!GetProcAddress`

Total callers: 16

- **svc** (16): `0x402956, 0x409920, 0x417193, 0x417293, 0x417313, 0x417546, 0x418a9f, 0x423fd6, 0x44a453, 0x44a690` +6 more

---

## `KERNEL32.dll!FreeLibrary`

Total callers: 14

- **svc** (14): `0x4011a0, 0x409049, 0x409920, 0x40a1d0, 0x40a60a, 0x4189d0, 0x423fd6, 0x424101, 0x4698e0, 0x4925a6` +4 more

---

## `KERNEL32.dll!CreateFileW`

Total callers: 13

- **svc** (13): `0x40d7e0, 0x41af5e, 0x41afb8, 0x424a59, 0x424b3f, 0x424b95, 0x424c62, 0x432a0b, 0x432a3f, 0x480963` +3 more

---

## `WS2_32.dll!WSAGetLastError`

Total callers: 12

- **svc** (12): `0x43e0f3, 0x447db0, 0x447e03, 0x447ef3, 0x448ec3, 0x449463, 0x4494d3, 0x4495d2, 0x449967, 0x44a123` +2 more

---

## `ADVAPI32.dll!CloseServiceHandle`

Total callers: 11

- **adll** (3): `0x18008ec70, 0x180097740, 0x1800a3d36`
- **svc** (8): `0x41b106, 0x41eea8, 0x4241e6, 0x42876b, 0x430bc6, 0x430f06, 0x430f7f, 0x4315bf`

---

## `KERNEL32.dll!Sleep`

Total callers: 10

- **svc** (10): `0x41aa4c, 0x41b106, 0x41e639, 0x424526, 0x424a59, 0x424b3f, 0x4253c0, 0x430d1c, 0x45de20, 0x4610e2`

---

## `KERNEL32.dll!SetLastError`

Total callers: 10

- **svc** (10): `0x437ce7, 0x437da1, 0x438251, 0x489182, 0x489246, 0x4960f3, 0x49daa5, 0x49db43, 0x49ef9b, 0x49f242`

---

## `KERNEL32.dll!EnterCriticalSection`

Total callers: 9

- **svc** (9): `0x413dc0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a688, 0x488ca8, 0x4961e3, 0x4a7bcd, 0x4a7f53`

---

## `KERNEL32.dll!LeaveCriticalSection`

Total callers: 9

- **svc** (9): `0x413de0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a696, 0x488cbc, 0x4961fa, 0x4a7bcd, 0x4a7f76`

---

## `KERNEL32.dll!GetLocaleInfoW`

Total callers: 8

- **adll** (1): `0x18001205c`
- **svc** (7): `0x49f78c, 0x4a4fd5, 0x4a5155, 0x4a5415, 0x4a5535, 0x4a55dc, 0x4a56df`

---

## `ADVAPI32.dll!OpenSCManagerW`

Total callers: 8

- **adll** (3): `0x18008ec70, 0x180097740, 0x1800a3d36`
- **svc** (5): `0x41b106, 0x4284d6, 0x430bc6, 0x430f06, 0x431306`

---

## `KERNEL32.dll!DeleteCriticalSection`

Total callers: 8

- **svc** (8): `0x413db0, 0x43df93, 0x46a67a, 0x488cbc, 0x4961b0, 0x49e998, 0x4a1e02, 0x4a7e80`

---

## `KERNEL32.dll!GetCurrentProcess`

Total callers: 8

- **svc** (8): `0x417f53, 0x41aa4c, 0x41c834, 0x4242c0, 0x432194, 0x46025b, 0x4927b8, 0x495efa`

---

## `KERNEL32.dll!SetFileAttributesW`

Total callers: 8

- **svc** (8): `0x41bb76, 0x41bfe3, 0x41e639, 0x4249ff, 0x431bb2, 0x432970, 0x4329c0, 0x432b00`

---

## `ADVAPI32.dll!RegCloseKey`

Total callers: 8

- **svc** (8): `0x41f44e, 0x4251e2, 0x428ba4, 0x42c7fc, 0x42d641, 0x42d821, 0x42d9aa, 0x432b6f`

---

## `KERNEL32.dll!WaitForSingleObject`

Total callers: 7

- **adll** (2): `0x180097740, 0x18009bb6e`
- **svc** (5): `0x413d70, 0x413ea0, 0x41ca29, 0x423d36, 0x432194`

---

## `KERNEL32.dll!MultiByteToWideChar`

Total callers: 7

- **svc** (7): `0x414de0, 0x452ca3, 0x47cecc, 0x481104, 0x4832fa, 0x4834ee, 0x49ed33`

---

## `KERNEL32.dll!WriteFile`

Total callers: 7

- **svc** (7): `0x424b95, 0x432abd, 0x497afd, 0x497eaa, 0x4982f1, 0x4983cc, 0x498482`

---

## `KERNEL32.dll!IsProcessorFeaturePresent`

Total callers: 7

- **svc** (7): `0x460086, 0x460163, 0x46a131, 0x46a4ae, 0x495efa, 0x49914e, 0x4ad808`

---

## `KERNEL32.dll!SetEvent`

Total callers: 6

- **adll** (3): `0x180077d06, 0x18008e986, 0x18009bb6e`
- **svc** (3): `0x413d50, 0x424507, 0x424c62`

---

## `ADVAPI32.dll!OpenServiceW`

Total callers: 6

- **adll** (3): `0x18008ec70, 0x180097740, 0x1800a3d36`
- **svc** (3): `0x430bc6, 0x430f06, 0x431306`

---

## `ADVAPI32.dll!RegOpenKeyExW`

Total callers: 6

- **svc** (6): `0x41f44e, 0x4251e2, 0x42d506, 0x42d7d5, 0x42d9aa, 0x432b6f`

---

## `WS2_32.dll!closesocket`

Total callers: 6

- **svc** (6): `0x438cb0, 0x43937b, 0x43dd7a, 0x43df93, 0x4491e0, 0x45a4e3`

---

## `KERNEL32.dll!GetModuleHandleW`

Total callers: 5

- **adll** (1): `0x18008f1b6`
- **svc** (4): `0x431f56, 0x44a690, 0x46a458, 0x47d099`

---

## `KERNEL32.dll!GetProcessHeap`

Total callers: 5

- **adll** (2): `0x1800cab80, 0x1800cabe0`
- **svc** (3): `0x4315bf, 0x43173b, 0x4a0de6`

---

## `KERNEL32.dll!GetFileAttributesW`

Total callers: 5

- **svc** (5): `0x40d660, 0x42a1c6, 0x432970, 0x4329c0, 0x432b00`

---

## `KERNEL32.dll!WideCharToMultiByte`

Total callers: 5

- **svc** (5): `0x414c42, 0x452b8a, 0x47d053, 0x481184, 0x49ee42`

---

## `KERNEL32.dll!GetModuleFileNameW`

Total callers: 5

- **svc** (5): `0x41aeb2, 0x41c8c6, 0x41e566, 0x42b656, 0x4942e7`

---

## `KERNEL32.dll!DeleteFileW`

Total callers: 5

- **svc** (5): `0x41bfe3, 0x432970, 0x4329c0, 0x432b00, 0x4a85da`

---

## `KERNEL32.dll!RemoveDirectoryW`

Total callers: 5

- **svc** (5): `0x41bfe3, 0x431be0, 0x432970, 0x4329c0, 0x432b00`

---

## `KERNEL32.dll!ReadFile`

Total callers: 5

- **svc** (5): `0x432a7c, 0x496347, 0x4968b8, 0x496a0a, 0x49a83a`

---

## `WS2_32.dll!recv`

Total callers: 5

- **svc** (5): `0x43a263, 0x447db0, 0x447e03, 0x44817b, 0x45a4e3`

---

## `WS2_32.dll!setsockopt`

Total callers: 5

- **svc** (5): `0x448e23, 0x4494d3, 0x44a123, 0x45a4e3, 0x45c0d3`

---

## `KERNEL32.dll!CreateThread`

Total callers: 4

- **adll** (1): `0x1800472bc`
- **svc** (3): `0x413e20, 0x432194, 0x4924c5`

---

## `KERNEL32.dll!GetSystemTimeAsFileTime`

Total callers: 4

- **adll** (1): `0x18007e860`
- **svc** (3): `0x407a09, 0x483898, 0x4976e3`

---

## `KERNEL32.dll!CreateEventW`

Total callers: 4

- **adll** (1): `0x18008f1b6`
- **svc** (3): `0x413d14, 0x424385, 0x424423`

---

## `KERNEL32.dll!HeapAlloc`

Total callers: 4

- **adll** (1): `0x1800cab80`
- **svc** (3): `0x4315bf, 0x49ece2, 0x4a08f2`

---

## `KERNEL32.dll!TerminateProcess`

Total callers: 4

- **svc** (4): `0x4242c0, 0x46025b, 0x4927b8, 0x495efa`

---

## `KERNEL32.dll!OpenProcess`

Total callers: 4

- **svc** (4): `0x424350, 0x424526, 0x432194, 0x432876`

---

## `WS2_32.dll!htons`

Total callers: 4

- **svc** (4): `0x449967, 0x461393, 0x47e643, 0x47f69f`

---

## `KERNEL32.dll!GetStringTypeW`

Total callers: 4

- **svc** (4): `0x452be6, 0x452c06, 0x4a0bf3, 0x4ab748`

---

## `KERNEL32.dll!SetUnhandledExceptionFilter`

Total callers: 4

- **svc** (4): `0x46025b, 0x46a49f, 0x46a4ae, 0x495f33`

---

## `CRYPT32.dll!CertFreeCertificateContext`

Total callers: 4

- **svc** (4): `0x462783, 0x4639dc, 0x464bc7, 0x464c83`

---

## `KERNEL32.dll!GetCPInfo`

Total callers: 4

- **svc** (4): `0x4832fa, 0x488615, 0x4a11bd, 0x4a175d`

---

## `KERNEL32.dll!GetFileType`

Total callers: 4

- **svc** (4): `0x4973c2, 0x4a1001, 0x4a10af, 0x4abefb`

---

## `KERNEL32.dll!EnumSystemLocalesW`

Total callers: 4

- **svc** (4): `0x49fe22, 0x4a50af, 0x4a53aa, 0x4a54e6`

---

## `KERNEL32.dll!FindClose`

Total callers: 3

- **svc** (3): `0x40d5f4, 0x40d846, 0x4a5b0d`

---

## `KERNEL32.dll!LocalFree`

Total callers: 3

- **svc** (3): `0x4178ad, 0x424423, 0x43173b`

---

## `KERNEL32.dll!GetFileInformationByHandle`

Total callers: 3

- **svc** (3): `0x41af5e, 0x41afb8, 0x4973c2`

---

## `KERNEL32.dll!GetCurrentProcessId`

Total callers: 3

- **svc** (3): `0x41cc36, 0x431f56, 0x483898`

---

## `KERNEL32.dll!WaitForMultipleObjects`

Total callers: 3

- **svc** (3): `0x424526, 0x42541b, 0x425498`

---

## `WS2_32.dll!send`

Total callers: 3

- **svc** (3): `0x43e0f3, 0x447ef3, 0x45a4e3`

---

## `WS2_32.dll!WSASetLastError`

Total callers: 3

- **svc** (3): `0x448782, 0x45de20, 0x461199`

---

## `WS2_32.dll!ntohs`

Total callers: 3

- **svc** (3): `0x448d80, 0x449967, 0x47f69f`

---

## `WS2_32.dll!getsockname`

Total callers: 3

- **svc** (3): `0x448ec3, 0x449967, 0x45a4e3`

---

## `WS2_32.dll!socket`

Total callers: 3

- **svc** (3): `0x449292, 0x4547f0, 0x45a4e3`

---

## `KERNEL32.dll!QueryPerformanceCounter`

Total callers: 3

- **svc** (3): `0x452dae, 0x453f93, 0x483898`

---

## `KERNEL32.dll!UnhandledExceptionFilter`

Total callers: 3

- **svc** (3): `0x46025b, 0x46a4ae, 0x495f33`

---

## `ADVAPI32.dll!CryptAcquireContextW`

Total callers: 3

- **svc** (3): `0x461dd0, 0x465223, 0x465560`

---

## `ADVAPI32.dll!CryptReleaseContext`

Total callers: 3

- **svc** (3): `0x461dd0, 0x465223, 0x4655c0`

---

## `KERNEL32.dll!LCMapStringEx`

Total callers: 3

- **svc** (3): `0x47cecc, 0x47d02a, 0x47d175`

---

## `KERNEL32.dll!IsValidCodePage`

Total callers: 3

- **svc** (3): `0x4a11bd, 0x4a4549, 0x4a4e57`

---

## `KERNEL32.dll!GetACP`

Total callers: 3

- **svc** (3): `0x4a13c2, 0x4a4549, 0x4a55dc`

---

## `KERNEL32.dll!UnmapViewOfFile`

Total callers: 2

- **adll** (1): `0x18008e986`
- **svc** (1): `0x4241e6`

---

## `ADVAPI32.dll!ControlService`

Total callers: 2

- **adll** (1): `0x18008ec70`
- **svc** (1): `0x431186`

---

## `KERNEL32.dll!GetTempPathW`

Total callers: 2

- **adll** (1): `0x18008f1b6`
- **svc** (1): `0x41f566`

---

## `KERNEL32.dll!SetEnvironmentVariableW`

Total callers: 2

- **adll** (1): `0x18008f1b6`
- **svc** (1): `0x4a7758`

---

## `ADVAPI32.dll!QueryServiceStatus`

Total callers: 2

- **adll** (1): `0x180097740`
- **svc** (1): `0x430d1c`

---

## `ADVAPI32.dll!StartServiceW`

Total callers: 2

- **adll** (1): `0x180097740`
- **svc** (1): `0x428513`

---

## `KERNEL32.dll!GetExitCodeProcess`

Total callers: 2

- **adll** (1): `0x180097740`
- **svc** (1): `0x41ca29`

---

## `KERNEL32.dll!MapViewOfFile`

Total callers: 2

- **adll** (1): `0x18009bb6e`
- **svc** (1): `0x424423`

---

## `KERNEL32.dll!OutputDebugStringA`

Total callers: 2

- **adll** (2): `0x1800cac20, 0x1800cac70`

---

## `KERNEL32.dll!GlobalFree`

Total callers: 2

- **svc** (2): `0x402956, 0x4046a4`

---

## `KERNEL32.dll!FindFirstFileW`

Total callers: 2

- **svc** (2): `0x40d5f4, 0x40d846`

---

## `KERNEL32.dll!CreateDirectoryW`

Total callers: 2

- **svc** (2): `0x40d660, 0x431bf6`

---

## `KERNEL32.dll!FileTimeToSystemTime`

Total callers: 2

- **svc** (2): `0x416d16, 0x4975bc`

---

## `KERNEL32.dll!GetSystemDirectoryW`

Total callers: 2

- **svc** (2): `0x417546, 0x44a690`

---

## `KERNEL32.dll!LocalAlloc`

Total callers: 2

- **svc** (2): `0x4177a1, 0x4178ad`

---

## `ADVAPI32.dll!GetTokenInformation`

Total callers: 2

- **svc** (2): `0x41aa4c, 0x41c834`

---

## `ADVAPI32.dll!OpenProcessToken`

Total callers: 2

- **svc** (2): `0x41aa4c, 0x41c834`

---

## `ADVAPI32.dll!CreateServiceW`

Total callers: 2

- **svc** (2): `0x41ed00, 0x428513`

---

## `ADVAPI32.dll!DeleteService`

Total callers: 2

- **svc** (2): `0x42876b, 0x431186`

---

## `ADVAPI32.dll!RegCreateKeyExW`

Total callers: 2

- **svc** (2): `0x428ba4, 0x42c762`

---

## `ADVAPI32.dll!SetServiceStatus`

Total callers: 2

- **svc** (2): `0x42b656, 0x42c430`

---

## `ADVAPI32.dll!RegQueryValueExW`

Total callers: 2

- **svc** (2): `0x42cce9, 0x432b6f`

---

## `ADVAPI32.dll!RegDeleteKeyW`

Total callers: 2

- **svc** (2): `0x42d601, 0x42d821`

---

## `ADVAPI32.dll!LookupAccountSidW`

Total callers: 2

- **svc** (2): `0x431306, 0x43173b`

---

## `ADVAPI32.dll!QueryServiceObjectSecurity`

Total callers: 2

- **svc** (2): `0x431306, 0x4315bf`

---

## `KERNEL32.dll!HeapFree`

Total callers: 2

- **svc** (2): `0x43173b, 0x49ec92`

---

## `ole32.dll!CoTaskMemFree`

Total callers: 2

- **svc** (2): `0x431b6d, 0x431edd`

---

## `KERNEL32.dll!InitializeCriticalSectionEx`

Total callers: 2

- **svc** (2): `0x43e000, 0x46a665`

---

## `WS2_32.dll!getsockopt`

Total callers: 2

- **svc** (2): `0x448e23, 0x449463`

---

## `WS2_32.dll!WSAIoctl`

Total callers: 2

- **svc** (2): `0x4494d3, 0x45c0d3`

---

## `WS2_32.dll!connect`

Total callers: 2

- **svc** (2): `0x4495d2, 0x45a4e3`

---

## `WS2_32.dll!bind`

Total callers: 2

- **svc** (2): `0x449967, 0x45a4e3`

---

## `KERNEL32.dll!QueryPerformanceFrequency`

Total callers: 2

- **svc** (2): `0x44a453, 0x452dc5`

---

## `KERNEL32.dll!AcquireSRWLockExclusive`

Total callers: 2

- **svc** (2): `0x44c782, 0x44c7d1`

---

## `KERNEL32.dll!ReleaseSRWLockExclusive`

Total callers: 2

- **svc** (2): `0x44c782, 0x44c7d1`

---

## `WS2_32.dll!select`

Total callers: 2

- **svc** (2): `0x45d7a3, 0x45db03`

---

## `KERNEL32.dll!MoveFileExA`

Total callers: 2

- **svc** (2): `0x4610bf, 0x46110f`

---

## `CRYPT32.dll!CertOpenStore`

Total callers: 2

- **svc** (2): `0x4639dc, 0x4804e9`

---

## `ADVAPI32.dll!CryptCreateHash`

Total callers: 2

- **svc** (2): `0x465223, 0x465560`

---

## `ADVAPI32.dll!CryptDestroyHash`

Total callers: 2

- **svc** (2): `0x465223, 0x4655c0`

---

## `ADVAPI32.dll!CryptGetHashParam`

Total callers: 2

- **svc** (2): `0x465223, 0x4655c0`

---

## `ADVAPI32.dll!CryptHashData`

Total callers: 2

- **svc** (2): `0x465223, 0x4655a0`

---

## `KERNEL32.dll!IsDebuggerPresent`

Total callers: 2

- **svc** (2): `0x46a4ae, 0x495f33`

---

## `KERNEL32.dll!EncodePointer`

Total callers: 2

- **svc** (2): `0x46a6a4, 0x49e7bc`

---

## `KERNEL32.dll!DecodePointer`

Total callers: 2

- **svc** (2): `0x46a6d3, 0x4ad515`

---

## `KERNEL32.dll!GetFileSizeEx`

Total callers: 2

- **svc** (2): `0x480963, 0x4a8cdf`

---

## `KERNEL32.dll!CompareStringEx`

Total callers: 2

- **svc** (2): `0x4834ee, 0x48356c`

---

## `KERNEL32.dll!RaiseException`

Total callers: 2

- **svc** (2): `0x4839af, 0x4950d2`

---

## `KERNEL32.dll!RtlUnwind`

Total callers: 2

- **svc** (2): `0x483abe, 0x49ec54`

---

## `KERNEL32.dll!GetModuleHandleExW`

Total callers: 2

- **svc** (2): `0x49255a, 0x492736`

---

## `KERNEL32.dll!ExitThread`

Total callers: 2

- **svc** (2): `0x4925a6, 0x492660`

---

## `KERNEL32.dll!GetConsoleMode`

Total callers: 2

- **svc** (2): `0x496347, 0x497e0e`

---

## `KERNEL32.dll!GetDriveTypeW`

Total callers: 2

- **svc** (2): `0x497189, 0x4ac9ce`

---

## `KERNEL32.dll!VirtualProtect`

Total callers: 2

- **svc** (2): `0x49f5c2, 0x49fb5d`

---

## `KERNEL32.dll!GetUserDefaultLCID`

Total callers: 2

- **svc** (2): `0x49f810, 0x4a4e57`

---

## `KERNEL32.dll!IsValidLocale`

Total callers: 2

- **svc** (2): `0x49f858, 0x4a4e57`

---

## `KERNEL32.dll!LoadLibraryExW`

Total callers: 2

- **svc** (2): `0x49faf5, 0x4a9ad2`

---

## `KERNEL32.dll!SetFilePointerEx`

Total callers: 2

- **svc** (2): `0x4a6dd9, 0x4a8cdf`

---

## `KERNEL32.dll!SetStdHandle`

Total callers: 2

- **svc** (2): `0x4a7ce2, 0x4a7d73`

---

## `KERNEL32.dll!GetFullPathNameW`

Total callers: 2

- **svc** (2): `0x4a824f, 0x4a82b5`

---

## `ADVAPI32.dll!QueryServiceConfigW`

Total callers: 1

- **adll** (1): `0x180097740`

---

## `KERNEL32.dll!OpenEventW`

Total callers: 1

- **adll** (1): `0x18009bb6e`

---

## `KERNEL32.dll!OpenFileMappingW`

Total callers: 1

- **adll** (1): `0x18009bb6e`

---

## `KERNEL32.dll!LoadLibraryA`

Total callers: 1

- **svc** (1): `0x402956`

---

## `KERNEL32.dll!ExpandEnvironmentStringsW`

Total callers: 1

- **svc** (1): `0x40d6e6`

---

## `KERNEL32.dll!GetFileTime`

Total callers: 1

- **svc** (1): `0x40d7e0`

---

## `KERNEL32.dll!ResetEvent`

Total callers: 1

- **svc** (1): `0x413d60`

---

## `KERNEL32.dll!InitializeCriticalSection`

Total callers: 1

- **svc** (1): `0x413d90`

---

## `SHELL32.dll!SHGetFolderPathW`

Total callers: 1

- **svc** (1): `0x4140a6`

---

## `KERNEL32.dll!GetSystemTime`

Total callers: 1

- **svc** (1): `0x416c76`

---

## `KERNEL32.dll!IsWow64Process2`

Total callers: 1

- **svc** (1): `0x417f53`

---

## `SHELL32.dll!ShellExecuteExW`

Total callers: 1

- **svc** (1): `0x41ca29`

---

## `ADVAPI32.dll!ChangeServiceConfig2W`

Total callers: 1

- **svc** (1): `0x41ee81`

---

## `ADVAPI32.dll!RegDeleteValueW`

Total callers: 1

- **svc** (1): `0x41f44e`

---

## `KERNEL32.dll!MoveFileW`

Total callers: 1

- **svc** (1): `0x41f5ef`

---

## `SHELL32.dll!SHFileOperationW`

Total callers: 1

- **svc** (1): `0x41f9ae`

---

## `KERNEL32.dll!CreateFileMappingW`

Total callers: 1

- **svc** (1): `0x4243c6`

---

## `ADVAPI32.dll!RegSetValueExW`

Total callers: 1

- **svc** (1): `0x4251e2`

---

## `ADVAPI32.dll!RegisterServiceCtrlHandlerExW`

Total callers: 1

- **svc** (1): `0x42b656`

---

## `ADVAPI32.dll!GetSecurityDescriptorDacl`

Total callers: 1

- **svc** (1): `0x431306`

---

## `ADVAPI32.dll!BuildExplicitAccessWithNameW`

Total callers: 1

- **svc** (1): `0x43173b`

---

## `ADVAPI32.dll!InitializeSecurityDescriptor`

Total callers: 1

- **svc** (1): `0x43173b`

---

## `ADVAPI32.dll!SetEntriesInAclW`

Total callers: 1

- **svc** (1): `0x43173b`

---

## `ADVAPI32.dll!SetSecurityDescriptorDacl`

Total callers: 1

- **svc** (1): `0x43173b`

---

## `ADVAPI32.dll!SetServiceObjectSecurity`

Total callers: 1

- **svc** (1): `0x43173b`

---

## `KERNEL32.dll!QueryDosDeviceW`

Total callers: 1

- **svc** (1): `0x431f56`

---

## `KERNEL32.dll!DuplicateHandle`

Total callers: 1

- **svc** (1): `0x432194`

---

## `KERNEL32.dll!TerminateThread`

Total callers: 1

- **svc** (1): `0x432194`

---

## `KERNEL32.dll!MoveFileExW`

Total callers: 1

- **svc** (1): `0x432b00`

---

## `ADVAPI32.dll!RegGetValueW`

Total callers: 1

- **svc** (1): `0x432b6f`

---

## `KERNEL32.dll!FormatMessageA`

Total callers: 1

- **svc** (1): `0x4387c0`

---

## `WS2_32.dll!getpeername`

Total callers: 1

- **svc** (1): `0x448ec3`

---

## `KERNEL32.dll!SleepEx`

Total callers: 1

- **svc** (1): `0x449463`

---

## `WS2_32.dll!WSACleanup`

Total callers: 1

- **svc** (1): `0x44a453`

---

## `WS2_32.dll!WSAStartup`

Total callers: 1

- **svc** (1): `0x44a453`

---

## `KERNEL32.dll!VerSetConditionMask`

Total callers: 1

- **svc** (1): `0x44a589`

---

## `KERNEL32.dll!VerifyVersionInfoW`

Total callers: 1

- **svc** (1): `0x44a589`

---

## `KERNEL32.dll!WakeAllConditionVariable`

Total callers: 1

- **svc** (1): `0x44c7d1`

---

## `KERNEL32.dll!SleepConditionVariableSRW`

Total callers: 1

- **svc** (1): `0x44c822`

---

## `KERNEL32.dll!GetTickCount`

Total callers: 1

- **svc** (1): `0x453f93`

---

## `WS2_32.dll!accept`

Total callers: 1

- **svc** (1): `0x45a4e3`

---

## `WS2_32.dll!htonl`

Total callers: 1

- **svc** (1): `0x45a4e3`

---

## `WS2_32.dll!listen`

Total callers: 1

- **svc** (1): `0x45a4e3`

---

## `WS2_32.dll!ioctlsocket`

Total callers: 1

- **svc** (1): `0x45c480`

---

## `WS2_32.dll!freeaddrinfo`

Total callers: 1

- **svc** (1): `0x461199`

---

## `WS2_32.dll!getaddrinfo`

Total callers: 1

- **svc** (1): `0x461199`

---

## `KERNEL32.dll!WaitForSingleObjectEx`

Total callers: 1

- **svc** (1): `0x4618b3`

---

## `ADVAPI32.dll!CryptGenRandom`

Total callers: 1

- **svc** (1): `0x461dd0`

---

## `CRYPT32.dll!CertCloseStore`

Total callers: 1

- **svc** (1): `0x4639dc`

---

## `CRYPT32.dll!CertFindCertificateInStore`

Total callers: 1

- **svc** (1): `0x4639dc`

---

## `CRYPT32.dll!CryptStringToBinaryW`

Total callers: 1

- **svc** (1): `0x4639dc`

---

## `KERNEL32.dll!GetModuleHandleA`

Total callers: 1

- **svc** (1): `0x4639dc`

---

## `CRYPT32.dll!CertEnumCertificatesInStore`

Total callers: 1

- **svc** (1): `0x464bc7`

---

## `KERNEL32.dll!GetEnvironmentVariableA`

Total callers: 1

- **svc** (1): `0x465337`

---

## `CRYPT32.dll!CertCreateCertificateChainEngine`

Total callers: 1

- **svc** (1): `0x4804e9`

---

## `CRYPT32.dll!CertGetCertificateChain`

Total callers: 1

- **svc** (1): `0x4804e9`

---

## `CRYPT32.dll!CertFindExtension`

Total callers: 1

- **svc** (1): `0x480d8c`

---

## `CRYPT32.dll!CertGetNameStringW`

Total callers: 1

- **svc** (1): `0x480d8c`

---

## `CRYPT32.dll!CryptDecodeObjectEx`

Total callers: 1

- **svc** (1): `0x480d8c`

---

## `KERNEL32.dll!GetLocaleInfoEx`

Total callers: 1

- **svc** (1): `0x482dd7`

---

## `KERNEL32.dll!GetCurrentThreadId`

Total callers: 1

- **svc** (1): `0x483898`

---

## `KERNEL32.dll!InitializeSListHead`

Total callers: 1

- **svc** (1): `0x4838e8`

---

## `KERNEL32.dll!GetCommandLineA`

Total callers: 1

- **svc** (1): `0x488df2`

---

## `KERNEL32.dll!GetCommandLineW`

Total callers: 1

- **svc** (1): `0x488df2`

---

## `KERNEL32.dll!FreeLibraryAndExitThread`

Total callers: 1

- **svc** (1): `0x492660`

---

## `KERNEL32.dll!ExitProcess`

Total callers: 1

- **svc** (1): `0x4927b8`

---

## `KERNEL32.dll!ReadConsoleW`

Total callers: 1

- **svc** (1): `0x496347`

---

## `KERNEL32.dll!PeekNamedPipe`

Total callers: 1

- **svc** (1): `0x4973c2`

---

## `KERNEL32.dll!SystemTimeToTzSpecificLocalTime`

Total callers: 1

- **svc** (1): `0x4975bc`

---

## `KERNEL32.dll!GetConsoleOutputCP`

Total callers: 1

- **svc** (1): `0x497eaa`

---

## `KERNEL32.dll!CompareStringW`

Total callers: 1

- **svc** (1): `0x49f647`

---

## `KERNEL32.dll!GetDateFormatW`

Total callers: 1

- **svc** (1): `0x49f735`

---

## `KERNEL32.dll!GetTimeFormatW`

Total callers: 1

- **svc** (1): `0x49f7cb`

---

## `KERNEL32.dll!LCMapStringW`

Total callers: 1

- **svc** (1): `0x49f890`

---

## `KERNEL32.dll!GetTimeZoneInformation`

Total callers: 1

- **svc** (1): `0x4a00e8`

---

## `KERNEL32.dll!GetStartupInfoW`

Total callers: 1

- **svc** (1): `0x4a1001`

---

## `KERNEL32.dll!GetStdHandle`

Total callers: 1

- **svc** (1): `0x4a10af`

---

## `KERNEL32.dll!GetOEMCP`

Total callers: 1

- **svc** (1): `0x4a13c2`

---

## `KERNEL32.dll!GetFileAttributesExW`

Total callers: 1

- **svc** (1): `0x4a3344`

---

## `KERNEL32.dll!FindFirstFileExW`

Total callers: 1

- **svc** (1): `0x4a5b0d`

---

## `KERNEL32.dll!FindNextFileW`

Total callers: 1

- **svc** (1): `0x4a5b0d`

---

## `KERNEL32.dll!GetEnvironmentStringsW`

Total callers: 1

- **svc** (1): `0x4a76c3`

---

## `KERNEL32.dll!FreeEnvironmentStringsW`

Total callers: 1

- **svc** (1): `0x4a76f2`

---

## `KERNEL32.dll!GetCurrentDirectoryW`

Total callers: 1

- **svc** (1): `0x4a7fbb`

---

## `KERNEL32.dll!FlushFileBuffers`

Total callers: 1

- **svc** (1): `0x4a88b3`

---

## `KERNEL32.dll!HeapReAlloc`

Total callers: 1

- **svc** (1): `0x4a9153`

---

## `KERNEL32.dll!TlsFree`

Total callers: 1

- **svc** (1): `0x4a99d7`

---

## `KERNEL32.dll!TlsGetValue`

Total callers: 1

- **svc** (1): `0x4a9a12`

---

## `KERNEL32.dll!TlsSetValue`

Total callers: 1

- **svc** (1): `0x4a9a4d`

---

## `KERNEL32.dll!InitializeCriticalSectionAndSpinCount`

Total callers: 1

- **svc** (1): `0x4a9a8b`

---

## `KERNEL32.dll!HeapSize`

Total callers: 1

- **svc** (1): `0x4abb42`

---

## `KERNEL32.dll!WriteConsoleW`

Total callers: 1

- **svc** (1): `0x4acbbe`

---

## `KERNEL32.dll!SetEndOfFile`

Total callers: 1

- **svc** (1): `0x4ad2c7`

---

