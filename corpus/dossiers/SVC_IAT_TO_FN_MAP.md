# svc.exe — IAT import to function cross-reference

For each of the 215 IAT imports used, list every svc function that calls it.

Sorted by caller count (most-used imports first).

---

## `KERNEL32.dll!GetLastError` — called from 79 functions

`0x41978e, 0x419a96, 0x419cd4, 0x419efa, 0x41b106, 0x41bb76, 0x41bfe3, 0x41c934, 0x41ca29, 0x41e639, 0x41eef9, 0x424a59, 0x424b3f, 0x424b95, 0x424c62`

`0x428513, 0x42a1c6, 0x42a73d, 0x42a9a2, 0x42b656, 0x42c762, 0x42ce07, 0x42d641, 0x42d821, 0x42d9aa, 0x430f7f, 0x431186, 0x431306, 0x431470, 0x43150d`

`0x4315bf, 0x43173b, 0x431c14, 0x437c83, 0x437ce7, 0x437d73, 0x437da1, 0x437e03, 0x4639dc, 0x4804e9, 0x480963, 0x486835, 0x48690b, 0x489182, 0x489246`

`0x4924c5, 0x4925a6, 0x4960f3, 0x496347, 0x49674a, 0x4973c2, 0x497afd, 0x497eaa, 0x498256, 0x4982f1, 0x4983cc, 0x498482, 0x49daa5, 0x49db43, 0x49ec92`

`0x49ef9b, 0x49f242, 0x49faf5, 0x4a0955, 0x4a2a64, 0x4a3344, 0x4a6dd9, 0x4a824f, 0x4a82b5, 0x4a85da, 0x4a8667, 0x4a88b3, 0x4a91bd, 0x4a948f, 0x4a9ad2`

`0x4abefb, 0x4ac0dd, 0x4acbbe, 0x4ad2c7`

---

## `KERNEL32.dll!CloseHandle` — called from 26 functions

`0x40d7e0, 0x413d40, 0x413e20, 0x413ea0, 0x41aa4c, 0x41af5e, 0x41afb8, 0x41c834, 0x41ca29, 0x4241e6, 0x424b95, 0x424c62, 0x425498, 0x432194, 0x4327b1`

`0x432811, 0x4328f0, 0x432abd, 0x4618a0, 0x4925a6, 0x492660, 0x4972ec, 0x4a8667, 0x4abefb, 0x4ac038, 0x4acc30`

---

## `KERNEL32.dll!GetProcAddress` — called from 16 functions

`0x402956, 0x409920, 0x417193, 0x417293, 0x417313, 0x417546, 0x418a9f, 0x423fd6, 0x44a453, 0x44a690, 0x4639dc, 0x4698e0, 0x47d099, 0x492736, 0x49fb5d`

`0x4a9b1d`

---

## `KERNEL32.dll!FreeLibrary` — called from 14 functions

`0x4011a0, 0x409049, 0x409920, 0x40a1d0, 0x40a60a, 0x4189d0, 0x423fd6, 0x424101, 0x4698e0, 0x4925a6, 0x492736, 0x49f5f2, 0x49fb5d, 0x4a9b1d`

---

## `KERNEL32.dll!CreateFileW` — called from 13 functions

`0x40d7e0, 0x41af5e, 0x41afb8, 0x424a59, 0x424b3f, 0x424b95, 0x424c62, 0x432a0b, 0x432a3f, 0x480963, 0x4972ec, 0x4ac312, 0x4acc11`

---

## `WS2_32.dll!WSAGetLastError` — called from 12 functions

`0x43e0f3, 0x447db0, 0x447e03, 0x447ef3, 0x448ec3, 0x449463, 0x4494d3, 0x4495d2, 0x449967, 0x44a123, 0x4624f3, 0x46501a`

---

## `KERNEL32.dll!Sleep` — called from 10 functions

`0x41aa4c, 0x41b106, 0x41e639, 0x424526, 0x424a59, 0x424b3f, 0x4253c0, 0x430d1c, 0x45de20, 0x4610e2`

---

## `KERNEL32.dll!SetLastError` — called from 10 functions

`0x437ce7, 0x437da1, 0x438251, 0x489182, 0x489246, 0x4960f3, 0x49daa5, 0x49db43, 0x49ef9b, 0x49f242`

---

## `KERNEL32.dll!EnterCriticalSection` — called from 9 functions

`0x413dc0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a688, 0x488ca8, 0x4961e3, 0x4a7bcd, 0x4a7f53`

---

## `KERNEL32.dll!LeaveCriticalSection` — called from 9 functions

`0x413de0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a696, 0x488cbc, 0x4961fa, 0x4a7bcd, 0x4a7f76`

---

## `KERNEL32.dll!DeleteCriticalSection` — called from 8 functions

`0x413db0, 0x43df93, 0x46a67a, 0x488cbc, 0x4961b0, 0x49e998, 0x4a1e02, 0x4a7e80`

---

## `KERNEL32.dll!GetCurrentProcess` — called from 8 functions

`0x417f53, 0x41aa4c, 0x41c834, 0x4242c0, 0x432194, 0x46025b, 0x4927b8, 0x495efa`

---

## `ADVAPI32.dll!CloseServiceHandle` — called from 8 functions

`0x41b106, 0x41eea8, 0x4241e6, 0x42876b, 0x430bc6, 0x430f06, 0x430f7f, 0x4315bf`

---

## `KERNEL32.dll!SetFileAttributesW` — called from 8 functions

`0x41bb76, 0x41bfe3, 0x41e639, 0x4249ff, 0x431bb2, 0x432970, 0x4329c0, 0x432b00`

---

## `ADVAPI32.dll!RegCloseKey` — called from 8 functions

`0x41f44e, 0x4251e2, 0x428ba4, 0x42c7fc, 0x42d641, 0x42d821, 0x42d9aa, 0x432b6f`

---

## `KERNEL32.dll!MultiByteToWideChar` — called from 7 functions

`0x414de0, 0x452ca3, 0x47cecc, 0x481104, 0x4832fa, 0x4834ee, 0x49ed33`

---

## `KERNEL32.dll!WriteFile` — called from 7 functions

`0x424b95, 0x432abd, 0x497afd, 0x497eaa, 0x4982f1, 0x4983cc, 0x498482`

---

## `KERNEL32.dll!IsProcessorFeaturePresent` — called from 7 functions

`0x460086, 0x460163, 0x46a131, 0x46a4ae, 0x495efa, 0x49914e, 0x4ad808`

---

## `KERNEL32.dll!GetLocaleInfoW` — called from 7 functions

`0x49f78c, 0x4a4fd5, 0x4a5155, 0x4a5415, 0x4a5535, 0x4a55dc, 0x4a56df`

---

## `KERNEL32.dll!LoadLibraryW` — called from 6 functions

`0x409920, 0x417223, 0x417546, 0x418a9f, 0x423fd6, 0x44a690`

---

## `ADVAPI32.dll!RegOpenKeyExW` — called from 6 functions

`0x41f44e, 0x4251e2, 0x42d506, 0x42d7d5, 0x42d9aa, 0x432b6f`

---

## `WS2_32.dll!closesocket` — called from 6 functions

`0x438cb0, 0x43937b, 0x43dd7a, 0x43df93, 0x4491e0, 0x45a4e3`

---

## `KERNEL32.dll!GetFileAttributesW` — called from 5 functions

`0x40d660, 0x42a1c6, 0x432970, 0x4329c0, 0x432b00`

---

## `KERNEL32.dll!WaitForSingleObject` — called from 5 functions

`0x413d70, 0x413ea0, 0x41ca29, 0x423d36, 0x432194`

---

## `KERNEL32.dll!WideCharToMultiByte` — called from 5 functions

`0x414c42, 0x452b8a, 0x47d053, 0x481184, 0x49ee42`

---

## `KERNEL32.dll!GetModuleFileNameW` — called from 5 functions

`0x41aeb2, 0x41c8c6, 0x41e566, 0x42b656, 0x4942e7`

---

## `ADVAPI32.dll!OpenSCManagerW` — called from 5 functions

`0x41b106, 0x4284d6, 0x430bc6, 0x430f06, 0x431306`

---

## `KERNEL32.dll!DeleteFileW` — called from 5 functions

`0x41bfe3, 0x432970, 0x4329c0, 0x432b00, 0x4a85da`

---

## `KERNEL32.dll!RemoveDirectoryW` — called from 5 functions

`0x41bfe3, 0x431be0, 0x432970, 0x4329c0, 0x432b00`

---

## `KERNEL32.dll!ReadFile` — called from 5 functions

`0x432a7c, 0x496347, 0x4968b8, 0x496a0a, 0x49a83a`

---

## `WS2_32.dll!recv` — called from 5 functions

`0x43a263, 0x447db0, 0x447e03, 0x44817b, 0x45a4e3`

---

## `WS2_32.dll!setsockopt` — called from 5 functions

`0x448e23, 0x4494d3, 0x44a123, 0x45a4e3, 0x45c0d3`

---

## `KERNEL32.dll!TerminateProcess` — called from 4 functions

`0x4242c0, 0x46025b, 0x4927b8, 0x495efa`

---

## `KERNEL32.dll!OpenProcess` — called from 4 functions

`0x424350, 0x424526, 0x432194, 0x432876`

---

## `KERNEL32.dll!GetModuleHandleW` — called from 4 functions

`0x431f56, 0x44a690, 0x46a458, 0x47d099`

---

## `WS2_32.dll!htons` — called from 4 functions

`0x449967, 0x461393, 0x47e643, 0x47f69f`

---

## `KERNEL32.dll!GetStringTypeW` — called from 4 functions

`0x452be6, 0x452c06, 0x4a0bf3, 0x4ab748`

---

## `KERNEL32.dll!SetUnhandledExceptionFilter` — called from 4 functions

`0x46025b, 0x46a49f, 0x46a4ae, 0x495f33`

---

## `CRYPT32.dll!CertFreeCertificateContext` — called from 4 functions

`0x462783, 0x4639dc, 0x464bc7, 0x464c83`

---

## `KERNEL32.dll!GetCPInfo` — called from 4 functions

`0x4832fa, 0x488615, 0x4a11bd, 0x4a175d`

---

## `KERNEL32.dll!GetFileType` — called from 4 functions

`0x4973c2, 0x4a1001, 0x4a10af, 0x4abefb`

---

## `KERNEL32.dll!EnumSystemLocalesW` — called from 4 functions

`0x49fe22, 0x4a50af, 0x4a53aa, 0x4a54e6`

---

## `KERNEL32.dll!GetSystemTimeAsFileTime` — called from 3 functions

`0x407a09, 0x483898, 0x4976e3`

---

## `KERNEL32.dll!FindClose` — called from 3 functions

`0x40d5f4, 0x40d846, 0x4a5b0d`

---

## `KERNEL32.dll!CreateEventW` — called from 3 functions

`0x413d14, 0x424385, 0x424423`

---

## `KERNEL32.dll!SetEvent` — called from 3 functions

`0x413d50, 0x424507, 0x424c62`

---

## `KERNEL32.dll!CreateThread` — called from 3 functions

`0x413e20, 0x432194, 0x4924c5`

---

## `KERNEL32.dll!LocalFree` — called from 3 functions

`0x4178ad, 0x424423, 0x43173b`

---

## `KERNEL32.dll!GetFileInformationByHandle` — called from 3 functions

`0x41af5e, 0x41afb8, 0x4973c2`

---

## `KERNEL32.dll!GetCurrentProcessId` — called from 3 functions

`0x41cc36, 0x431f56, 0x483898`

---

## `KERNEL32.dll!WaitForMultipleObjects` — called from 3 functions

`0x424526, 0x42541b, 0x425498`

---

## `ADVAPI32.dll!OpenServiceW` — called from 3 functions

`0x430bc6, 0x430f06, 0x431306`

---

## `KERNEL32.dll!GetProcessHeap` — called from 3 functions

`0x4315bf, 0x43173b, 0x4a0de6`

---

## `KERNEL32.dll!HeapAlloc` — called from 3 functions

`0x4315bf, 0x49ece2, 0x4a08f2`

---

## `WS2_32.dll!send` — called from 3 functions

`0x43e0f3, 0x447ef3, 0x45a4e3`

---

## `WS2_32.dll!WSASetLastError` — called from 3 functions

`0x448782, 0x45de20, 0x461199`

---

## `WS2_32.dll!ntohs` — called from 3 functions

`0x448d80, 0x449967, 0x47f69f`

---

## `WS2_32.dll!getsockname` — called from 3 functions

`0x448ec3, 0x449967, 0x45a4e3`

---

## `WS2_32.dll!socket` — called from 3 functions

`0x449292, 0x4547f0, 0x45a4e3`

---

## `KERNEL32.dll!QueryPerformanceCounter` — called from 3 functions

`0x452dae, 0x453f93, 0x483898`

---

## `KERNEL32.dll!UnhandledExceptionFilter` — called from 3 functions

`0x46025b, 0x46a4ae, 0x495f33`

---

## `ADVAPI32.dll!CryptAcquireContextW` — called from 3 functions

`0x461dd0, 0x465223, 0x465560`

---

## `ADVAPI32.dll!CryptReleaseContext` — called from 3 functions

`0x461dd0, 0x465223, 0x4655c0`

---

## `KERNEL32.dll!LCMapStringEx` — called from 3 functions

`0x47cecc, 0x47d02a, 0x47d175`

---

## `KERNEL32.dll!IsValidCodePage` — called from 3 functions

`0x4a11bd, 0x4a4549, 0x4a4e57`

---

## `KERNEL32.dll!GetACP` — called from 3 functions

`0x4a13c2, 0x4a4549, 0x4a55dc`

---

## `KERNEL32.dll!GlobalFree` — called from 2 functions

`0x402956, 0x4046a4`

---

## `KERNEL32.dll!FindFirstFileW` — called from 2 functions

`0x40d5f4, 0x40d846`

---

## `KERNEL32.dll!CreateDirectoryW` — called from 2 functions

`0x40d660, 0x431bf6`

---

## `KERNEL32.dll!FileTimeToSystemTime` — called from 2 functions

`0x416d16, 0x4975bc`

---

## `KERNEL32.dll!GetSystemDirectoryW` — called from 2 functions

`0x417546, 0x44a690`

---

## `KERNEL32.dll!LocalAlloc` — called from 2 functions

`0x4177a1, 0x4178ad`

---

## `ADVAPI32.dll!GetTokenInformation` — called from 2 functions

`0x41aa4c, 0x41c834`

---

## `ADVAPI32.dll!OpenProcessToken` — called from 2 functions

`0x41aa4c, 0x41c834`

---

## `ADVAPI32.dll!CreateServiceW` — called from 2 functions

`0x41ed00, 0x428513`

---

## `ADVAPI32.dll!DeleteService` — called from 2 functions

`0x42876b, 0x431186`

---

## `ADVAPI32.dll!RegCreateKeyExW` — called from 2 functions

`0x428ba4, 0x42c762`

---

## `ADVAPI32.dll!SetServiceStatus` — called from 2 functions

`0x42b656, 0x42c430`

---

## `ADVAPI32.dll!RegQueryValueExW` — called from 2 functions

`0x42cce9, 0x432b6f`

---

## `ADVAPI32.dll!RegDeleteKeyW` — called from 2 functions

`0x42d601, 0x42d821`

---

## `ADVAPI32.dll!LookupAccountSidW` — called from 2 functions

`0x431306, 0x43173b`

---

## `ADVAPI32.dll!QueryServiceObjectSecurity` — called from 2 functions

`0x431306, 0x4315bf`

---

## `KERNEL32.dll!HeapFree` — called from 2 functions

`0x43173b, 0x49ec92`

---

## `ole32.dll!CoTaskMemFree` — called from 2 functions

`0x431b6d, 0x431edd`

---

## `KERNEL32.dll!InitializeCriticalSectionEx` — called from 2 functions

`0x43e000, 0x46a665`

---

## `WS2_32.dll!getsockopt` — called from 2 functions

`0x448e23, 0x449463`

---

## `WS2_32.dll!WSAIoctl` — called from 2 functions

`0x4494d3, 0x45c0d3`

---

## `WS2_32.dll!connect` — called from 2 functions

`0x4495d2, 0x45a4e3`

---

## `WS2_32.dll!bind` — called from 2 functions

`0x449967, 0x45a4e3`

---

## `KERNEL32.dll!QueryPerformanceFrequency` — called from 2 functions

`0x44a453, 0x452dc5`

---

## `KERNEL32.dll!AcquireSRWLockExclusive` — called from 2 functions

`0x44c782, 0x44c7d1`

---

## `KERNEL32.dll!ReleaseSRWLockExclusive` — called from 2 functions

`0x44c782, 0x44c7d1`

---

## `WS2_32.dll!select` — called from 2 functions

`0x45d7a3, 0x45db03`

---

## `KERNEL32.dll!MoveFileExA` — called from 2 functions

`0x4610bf, 0x46110f`

---

## `CRYPT32.dll!CertOpenStore` — called from 2 functions

`0x4639dc, 0x4804e9`

---

## `ADVAPI32.dll!CryptCreateHash` — called from 2 functions

`0x465223, 0x465560`

---

## `ADVAPI32.dll!CryptDestroyHash` — called from 2 functions

`0x465223, 0x4655c0`

---

## `ADVAPI32.dll!CryptGetHashParam` — called from 2 functions

`0x465223, 0x4655c0`

---

## `ADVAPI32.dll!CryptHashData` — called from 2 functions

`0x465223, 0x4655a0`

---

## `KERNEL32.dll!IsDebuggerPresent` — called from 2 functions

`0x46a4ae, 0x495f33`

---

## `KERNEL32.dll!EncodePointer` — called from 2 functions

`0x46a6a4, 0x49e7bc`

---

## `KERNEL32.dll!DecodePointer` — called from 2 functions

`0x46a6d3, 0x4ad515`

---

## `KERNEL32.dll!GetFileSizeEx` — called from 2 functions

`0x480963, 0x4a8cdf`

---

## `KERNEL32.dll!CompareStringEx` — called from 2 functions

`0x4834ee, 0x48356c`

---

## `KERNEL32.dll!RaiseException` — called from 2 functions

`0x4839af, 0x4950d2`

---

## `KERNEL32.dll!RtlUnwind` — called from 2 functions

`0x483abe, 0x49ec54`

---

## `KERNEL32.dll!GetModuleHandleExW` — called from 2 functions

`0x49255a, 0x492736`

---

## `KERNEL32.dll!ExitThread` — called from 2 functions

`0x4925a6, 0x492660`

---

## `KERNEL32.dll!GetConsoleMode` — called from 2 functions

`0x496347, 0x497e0e`

---

## `KERNEL32.dll!GetDriveTypeW` — called from 2 functions

`0x497189, 0x4ac9ce`

---

## `KERNEL32.dll!VirtualProtect` — called from 2 functions

`0x49f5c2, 0x49fb5d`

---

## `KERNEL32.dll!GetUserDefaultLCID` — called from 2 functions

`0x49f810, 0x4a4e57`

---

## `KERNEL32.dll!IsValidLocale` — called from 2 functions

`0x49f858, 0x4a4e57`

---

## `KERNEL32.dll!LoadLibraryExW` — called from 2 functions

`0x49faf5, 0x4a9ad2`

---

## `KERNEL32.dll!SetFilePointerEx` — called from 2 functions

`0x4a6dd9, 0x4a8cdf`

---

## `KERNEL32.dll!SetStdHandle` — called from 2 functions

`0x4a7ce2, 0x4a7d73`

---

## `KERNEL32.dll!GetFullPathNameW` — called from 2 functions

`0x4a824f, 0x4a82b5`

---

## `KERNEL32.dll!LoadLibraryA` — called from 1 functions

`0x402956`

---

## `KERNEL32.dll!ExpandEnvironmentStringsW` — called from 1 functions

`0x40d6e6`

---

## `KERNEL32.dll!GetFileTime` — called from 1 functions

`0x40d7e0`

---

## `KERNEL32.dll!ResetEvent` — called from 1 functions

`0x413d60`

---

## `KERNEL32.dll!InitializeCriticalSection` — called from 1 functions

`0x413d90`

---

## `SHELL32.dll!SHGetFolderPathW` — called from 1 functions

`0x4140a6`

---

## `KERNEL32.dll!GetSystemTime` — called from 1 functions

`0x416c76`

---

## `KERNEL32.dll!IsWow64Process2` — called from 1 functions

`0x417f53`

---

## `KERNEL32.dll!GetExitCodeProcess` — called from 1 functions

`0x41ca29`

---

## `SHELL32.dll!ShellExecuteExW` — called from 1 functions

`0x41ca29`

---

## `ADVAPI32.dll!ChangeServiceConfig2W` — called from 1 functions

`0x41ee81`

---

## `ADVAPI32.dll!RegDeleteValueW` — called from 1 functions

`0x41f44e`

---

## `KERNEL32.dll!GetTempPathW` — called from 1 functions

`0x41f566`

---

## `KERNEL32.dll!MoveFileW` — called from 1 functions

`0x41f5ef`

---

## `SHELL32.dll!SHFileOperationW` — called from 1 functions

`0x41f9ae`

---

## `KERNEL32.dll!UnmapViewOfFile` — called from 1 functions

`0x4241e6`

---

## `KERNEL32.dll!CreateFileMappingW` — called from 1 functions

`0x4243c6`

---

## `KERNEL32.dll!MapViewOfFile` — called from 1 functions

`0x424423`

---

## `ADVAPI32.dll!RegSetValueExW` — called from 1 functions

`0x4251e2`

---

## `ADVAPI32.dll!StartServiceW` — called from 1 functions

`0x428513`

---

## `ADVAPI32.dll!RegisterServiceCtrlHandlerExW` — called from 1 functions

`0x42b656`

---

## `ADVAPI32.dll!QueryServiceStatus` — called from 1 functions

`0x430d1c`

---

## `ADVAPI32.dll!ControlService` — called from 1 functions

`0x431186`

---

## `ADVAPI32.dll!GetSecurityDescriptorDacl` — called from 1 functions

`0x431306`

---

## `ADVAPI32.dll!BuildExplicitAccessWithNameW` — called from 1 functions

`0x43173b`

---

## `ADVAPI32.dll!InitializeSecurityDescriptor` — called from 1 functions

`0x43173b`

---

## `ADVAPI32.dll!SetEntriesInAclW` — called from 1 functions

`0x43173b`

---

## `ADVAPI32.dll!SetSecurityDescriptorDacl` — called from 1 functions

`0x43173b`

---

## `ADVAPI32.dll!SetServiceObjectSecurity` — called from 1 functions

`0x43173b`

---

## `KERNEL32.dll!QueryDosDeviceW` — called from 1 functions

`0x431f56`

---

## `KERNEL32.dll!DuplicateHandle` — called from 1 functions

`0x432194`

---

## `KERNEL32.dll!TerminateThread` — called from 1 functions

`0x432194`

---

## `KERNEL32.dll!MoveFileExW` — called from 1 functions

`0x432b00`

---

## `ADVAPI32.dll!RegGetValueW` — called from 1 functions

`0x432b6f`

---

## `KERNEL32.dll!FormatMessageA` — called from 1 functions

`0x4387c0`

---

## `WS2_32.dll!getpeername` — called from 1 functions

`0x448ec3`

---

## `KERNEL32.dll!SleepEx` — called from 1 functions

`0x449463`

---

## `WS2_32.dll!WSACleanup` — called from 1 functions

`0x44a453`

---

## `WS2_32.dll!WSAStartup` — called from 1 functions

`0x44a453`

---

## `KERNEL32.dll!VerSetConditionMask` — called from 1 functions

`0x44a589`

---

## `KERNEL32.dll!VerifyVersionInfoW` — called from 1 functions

`0x44a589`

---

## `KERNEL32.dll!WakeAllConditionVariable` — called from 1 functions

`0x44c7d1`

---

## `KERNEL32.dll!SleepConditionVariableSRW` — called from 1 functions

`0x44c822`

---

## `KERNEL32.dll!GetTickCount` — called from 1 functions

`0x453f93`

---

## `WS2_32.dll!accept` — called from 1 functions

`0x45a4e3`

---

## `WS2_32.dll!htonl` — called from 1 functions

`0x45a4e3`

---

## `WS2_32.dll!listen` — called from 1 functions

`0x45a4e3`

---

## `WS2_32.dll!ioctlsocket` — called from 1 functions

`0x45c480`

---

## `WS2_32.dll!freeaddrinfo` — called from 1 functions

`0x461199`

---

## `WS2_32.dll!getaddrinfo` — called from 1 functions

`0x461199`

---

## `KERNEL32.dll!WaitForSingleObjectEx` — called from 1 functions

`0x4618b3`

---

## `ADVAPI32.dll!CryptGenRandom` — called from 1 functions

`0x461dd0`

---

## `CRYPT32.dll!CertCloseStore` — called from 1 functions

`0x4639dc`

---

## `CRYPT32.dll!CertFindCertificateInStore` — called from 1 functions

`0x4639dc`

---

## `CRYPT32.dll!CryptStringToBinaryW` — called from 1 functions

`0x4639dc`

---

## `KERNEL32.dll!GetModuleHandleA` — called from 1 functions

`0x4639dc`

---

## `CRYPT32.dll!CertEnumCertificatesInStore` — called from 1 functions

`0x464bc7`

---

## `KERNEL32.dll!GetEnvironmentVariableA` — called from 1 functions

`0x465337`

---

## `CRYPT32.dll!CertCreateCertificateChainEngine` — called from 1 functions

`0x4804e9`

---

## `CRYPT32.dll!CertGetCertificateChain` — called from 1 functions

`0x4804e9`

---

## `CRYPT32.dll!CertFindExtension` — called from 1 functions

`0x480d8c`

---

## `CRYPT32.dll!CertGetNameStringW` — called from 1 functions

`0x480d8c`

---

## `CRYPT32.dll!CryptDecodeObjectEx` — called from 1 functions

`0x480d8c`

---

## `KERNEL32.dll!GetLocaleInfoEx` — called from 1 functions

`0x482dd7`

---

## `KERNEL32.dll!GetCurrentThreadId` — called from 1 functions

`0x483898`

---

## `KERNEL32.dll!InitializeSListHead` — called from 1 functions

`0x4838e8`

---

## `KERNEL32.dll!GetCommandLineA` — called from 1 functions

`0x488df2`

---

## `KERNEL32.dll!GetCommandLineW` — called from 1 functions

`0x488df2`

---

## `KERNEL32.dll!FreeLibraryAndExitThread` — called from 1 functions

`0x492660`

---

## `KERNEL32.dll!ExitProcess` — called from 1 functions

`0x4927b8`

---

## `KERNEL32.dll!ReadConsoleW` — called from 1 functions

`0x496347`

---

## `KERNEL32.dll!PeekNamedPipe` — called from 1 functions

`0x4973c2`

---

## `KERNEL32.dll!SystemTimeToTzSpecificLocalTime` — called from 1 functions

`0x4975bc`

---

## `KERNEL32.dll!GetConsoleOutputCP` — called from 1 functions

`0x497eaa`

---

## `KERNEL32.dll!CompareStringW` — called from 1 functions

`0x49f647`

---

## `KERNEL32.dll!GetDateFormatW` — called from 1 functions

`0x49f735`

---

## `KERNEL32.dll!GetTimeFormatW` — called from 1 functions

`0x49f7cb`

---

## `KERNEL32.dll!LCMapStringW` — called from 1 functions

`0x49f890`

---

## `KERNEL32.dll!GetTimeZoneInformation` — called from 1 functions

`0x4a00e8`

---

## `KERNEL32.dll!GetStartupInfoW` — called from 1 functions

`0x4a1001`

---

## `KERNEL32.dll!GetStdHandle` — called from 1 functions

`0x4a10af`

---

## `KERNEL32.dll!GetOEMCP` — called from 1 functions

`0x4a13c2`

---

## `KERNEL32.dll!GetFileAttributesExW` — called from 1 functions

`0x4a3344`

---

## `KERNEL32.dll!FindFirstFileExW` — called from 1 functions

`0x4a5b0d`

---

## `KERNEL32.dll!FindNextFileW` — called from 1 functions

`0x4a5b0d`

---

## `KERNEL32.dll!GetEnvironmentStringsW` — called from 1 functions

`0x4a76c3`

---

## `KERNEL32.dll!FreeEnvironmentStringsW` — called from 1 functions

`0x4a76f2`

---

## `KERNEL32.dll!SetEnvironmentVariableW` — called from 1 functions

`0x4a7758`

---

## `KERNEL32.dll!GetCurrentDirectoryW` — called from 1 functions

`0x4a7fbb`

---

## `KERNEL32.dll!FlushFileBuffers` — called from 1 functions

`0x4a88b3`

---

## `KERNEL32.dll!HeapReAlloc` — called from 1 functions

`0x4a9153`

---

## `KERNEL32.dll!TlsFree` — called from 1 functions

`0x4a99d7`

---

## `KERNEL32.dll!TlsGetValue` — called from 1 functions

`0x4a9a12`

---

## `KERNEL32.dll!TlsSetValue` — called from 1 functions

`0x4a9a4d`

---

## `KERNEL32.dll!InitializeCriticalSectionAndSpinCount` — called from 1 functions

`0x4a9a8b`

---

## `KERNEL32.dll!HeapSize` — called from 1 functions

`0x4abb42`

---

## `KERNEL32.dll!WriteConsoleW` — called from 1 functions

`0x4acbbe`

---

## `KERNEL32.dll!SetEndOfFile` — called from 1 functions

`0x4ad2c7`

---

