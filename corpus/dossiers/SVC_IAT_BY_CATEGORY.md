# svc.exe — IAT imports categorized by capability

## Error (4 imports, 92 calling fns)

- `KERNEL32.dll!GetLastError` (79 callers): `0x41978e, 0x419a96, 0x419cd4, 0x419efa, 0x41b106, 0x41bb76, 0x41bfe3, 0x41c934, 0x41ca29, 0x41e639` +69 more
- `KERNEL32.dll!SetLastError` (10 callers): `0x437ce7, 0x437da1, 0x438251, 0x489182, 0x489246, 0x4960f3, 0x49daa5, 0x49db43, 0x49ef9b, 0x49f242`
- `KERNEL32.dll!IsDebuggerPresent` (2 callers): `0x46a4ae, 0x495f33`
- `KERNEL32.dll!FormatMessageA` (1 callers): `0x4387c0`

---

## File (26 imports, 79 calling fns)

- `KERNEL32.dll!CreateFileW` (13 callers): `0x40d7e0, 0x41af5e, 0x41afb8, 0x424a59, 0x424b3f, 0x424b95, 0x424c62, 0x432a0b, 0x432a3f, 0x480963` +3 more
- `KERNEL32.dll!SetFileAttributesW` (8 callers): `0x41bb76, 0x41bfe3, 0x41e639, 0x4249ff, 0x431bb2, 0x432970, 0x4329c0, 0x432b00`
- `KERNEL32.dll!WriteFile` (7 callers): `0x424b95, 0x432abd, 0x497afd, 0x497eaa, 0x4982f1, 0x4983cc, 0x498482`
- `KERNEL32.dll!GetFileAttributesW` (5 callers): `0x40d660, 0x42a1c6, 0x432970, 0x4329c0, 0x432b00`
- `KERNEL32.dll!GetModuleFileNameW` (5 callers): `0x41aeb2, 0x41c8c6, 0x41e566, 0x42b656, 0x4942e7`
- `KERNEL32.dll!DeleteFileW` (5 callers): `0x41bfe3, 0x432970, 0x4329c0, 0x432b00, 0x4a85da`
- `KERNEL32.dll!ReadFile` (5 callers): `0x432a7c, 0x496347, 0x4968b8, 0x496a0a, 0x49a83a`
- `KERNEL32.dll!GetFileType` (4 callers): `0x4973c2, 0x4a1001, 0x4a10af, 0x4abefb`
- `KERNEL32.dll!GetSystemTimeAsFileTime` (3 callers): `0x407a09, 0x483898, 0x4976e3`
- `KERNEL32.dll!GetFileInformationByHandle` (3 callers): `0x41af5e, 0x41afb8, 0x4973c2`
- `KERNEL32.dll!FindFirstFileW` (2 callers): `0x40d5f4, 0x40d846`
- `KERNEL32.dll!FileTimeToSystemTime` (2 callers): `0x416d16, 0x4975bc`
- `KERNEL32.dll!MoveFileExA` (2 callers): `0x4610bf, 0x46110f`
- `KERNEL32.dll!GetFileSizeEx` (2 callers): `0x480963, 0x4a8cdf`
- `KERNEL32.dll!SetFilePointerEx` (2 callers): `0x4a6dd9, 0x4a8cdf`
- `KERNEL32.dll!GetFileTime` (1 callers): `0x40d7e0`
- `KERNEL32.dll!MoveFileW` (1 callers): `0x41f5ef`
- `KERNEL32.dll!UnmapViewOfFile` (1 callers): `0x4241e6`
- `KERNEL32.dll!CreateFileMappingW` (1 callers): `0x4243c6`
- `KERNEL32.dll!MapViewOfFile` (1 callers): `0x424423`
- `KERNEL32.dll!MoveFileExW` (1 callers): `0x432b00`
- `KERNEL32.dll!GetFileAttributesExW` (1 callers): `0x4a3344`
- `KERNEL32.dll!FindFirstFileExW` (1 callers): `0x4a5b0d`
- `KERNEL32.dll!FindNextFileW` (1 callers): `0x4a5b0d`
- `KERNEL32.dll!FlushFileBuffers` (1 callers): `0x4a88b3`
- `KERNEL32.dll!SetEndOfFile` (1 callers): `0x4ad2c7`

---

## Winsock (24 imports, 66 calling fns)

- `WS2_32.dll!WSAGetLastError` (12 callers): `0x43e0f3, 0x447db0, 0x447e03, 0x447ef3, 0x448ec3, 0x449463, 0x4494d3, 0x4495d2, 0x449967, 0x44a123` +2 more
- `WS2_32.dll!closesocket` (6 callers): `0x438cb0, 0x43937b, 0x43dd7a, 0x43df93, 0x4491e0, 0x45a4e3`
- `WS2_32.dll!recv` (5 callers): `0x43a263, 0x447db0, 0x447e03, 0x44817b, 0x45a4e3`
- `WS2_32.dll!setsockopt` (5 callers): `0x448e23, 0x4494d3, 0x44a123, 0x45a4e3, 0x45c0d3`
- `WS2_32.dll!htons` (4 callers): `0x449967, 0x461393, 0x47e643, 0x47f69f`
- `WS2_32.dll!send` (3 callers): `0x43e0f3, 0x447ef3, 0x45a4e3`
- `WS2_32.dll!WSASetLastError` (3 callers): `0x448782, 0x45de20, 0x461199`
- `WS2_32.dll!ntohs` (3 callers): `0x448d80, 0x449967, 0x47f69f`
- `WS2_32.dll!getsockname` (3 callers): `0x448ec3, 0x449967, 0x45a4e3`
- `WS2_32.dll!socket` (3 callers): `0x449292, 0x4547f0, 0x45a4e3`
- `WS2_32.dll!getsockopt` (2 callers): `0x448e23, 0x449463`
- `WS2_32.dll!WSAIoctl` (2 callers): `0x4494d3, 0x45c0d3`
- `WS2_32.dll!connect` (2 callers): `0x4495d2, 0x45a4e3`
- `WS2_32.dll!bind` (2 callers): `0x449967, 0x45a4e3`
- `WS2_32.dll!select` (2 callers): `0x45d7a3, 0x45db03`
- `WS2_32.dll!getpeername` (1 callers): `0x448ec3`
- `WS2_32.dll!WSACleanup` (1 callers): `0x44a453`
- `WS2_32.dll!WSAStartup` (1 callers): `0x44a453`
- `WS2_32.dll!accept` (1 callers): `0x45a4e3`
- `WS2_32.dll!htonl` (1 callers): `0x45a4e3`
- `WS2_32.dll!listen` (1 callers): `0x45a4e3`
- `WS2_32.dll!ioctlsocket` (1 callers): `0x45c480`
- `WS2_32.dll!freeaddrinfo` (1 callers): `0x461199`
- `WS2_32.dll!getaddrinfo` (1 callers): `0x461199`

---

## Module (8 imports, 46 calling fns)

- `KERNEL32.dll!GetProcAddress` (16 callers): `0x402956, 0x409920, 0x417193, 0x417293, 0x417313, 0x417546, 0x418a9f, 0x423fd6, 0x44a453, 0x44a690` +6 more
- `KERNEL32.dll!FreeLibrary` (14 callers): `0x4011a0, 0x409049, 0x409920, 0x40a1d0, 0x40a60a, 0x4189d0, 0x423fd6, 0x424101, 0x4698e0, 0x4925a6` +4 more
- `KERNEL32.dll!LoadLibraryW` (6 callers): `0x409920, 0x417223, 0x417546, 0x418a9f, 0x423fd6, 0x44a690`
- `KERNEL32.dll!GetModuleHandleW` (4 callers): `0x431f56, 0x44a690, 0x46a458, 0x47d099`
- `KERNEL32.dll!GetModuleHandleExW` (2 callers): `0x49255a, 0x492736`
- `KERNEL32.dll!LoadLibraryExW` (2 callers): `0x49faf5, 0x4a9ad2`
- `KERNEL32.dll!LoadLibraryA` (1 callers): `0x402956`
- `KERNEL32.dll!GetModuleHandleA` (1 callers): `0x4639dc`

---

## String/Locale (15 imports, 41 calling fns)

- `KERNEL32.dll!MultiByteToWideChar` (7 callers): `0x414de0, 0x452ca3, 0x47cecc, 0x481104, 0x4832fa, 0x4834ee, 0x49ed33`
- `KERNEL32.dll!GetLocaleInfoW` (7 callers): `0x49f78c, 0x4a4fd5, 0x4a5155, 0x4a5415, 0x4a5535, 0x4a55dc, 0x4a56df`
- `KERNEL32.dll!WideCharToMultiByte` (5 callers): `0x414c42, 0x452b8a, 0x47d053, 0x481184, 0x49ee42`
- `KERNEL32.dll!GetStringTypeW` (4 callers): `0x452be6, 0x452c06, 0x4a0bf3, 0x4ab748`
- `KERNEL32.dll!EnumSystemLocalesW` (4 callers): `0x49fe22, 0x4a50af, 0x4a53aa, 0x4a54e6`
- `KERNEL32.dll!LCMapStringEx` (3 callers): `0x47cecc, 0x47d02a, 0x47d175`
- `KERNEL32.dll!CompareStringEx` (2 callers): `0x4834ee, 0x48356c`
- `KERNEL32.dll!IsValidLocale` (2 callers): `0x49f858, 0x4a4e57`
- `KERNEL32.dll!ExpandEnvironmentStringsW` (1 callers): `0x40d6e6`
- `CRYPT32.dll!CertGetNameStringW` (1 callers): `0x480d8c`
- `KERNEL32.dll!GetLocaleInfoEx` (1 callers): `0x482dd7`
- `KERNEL32.dll!CompareStringW` (1 callers): `0x49f647`
- `KERNEL32.dll!LCMapStringW` (1 callers): `0x49f890`
- `KERNEL32.dll!GetEnvironmentStringsW` (1 callers): `0x4a76c3`
- `KERNEL32.dll!FreeEnvironmentStringsW` (1 callers): `0x4a76f2`

---

## Thread (11 imports, 38 calling fns)

- `KERNEL32.dll!EnterCriticalSection` (9 callers): `0x413dc0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a688, 0x488ca8, 0x4961e3, 0x4a7bcd, 0x4a7f53`
- `KERNEL32.dll!LeaveCriticalSection` (9 callers): `0x413de0, 0x43db3a, 0x43dd7a, 0x43e0f3, 0x46a696, 0x488cbc, 0x4961fa, 0x4a7bcd, 0x4a7f76`
- `KERNEL32.dll!DeleteCriticalSection` (8 callers): `0x413db0, 0x43df93, 0x46a67a, 0x488cbc, 0x4961b0, 0x49e998, 0x4a1e02, 0x4a7e80`
- `KERNEL32.dll!CreateThread` (3 callers): `0x413e20, 0x432194, 0x4924c5`
- `KERNEL32.dll!InitializeCriticalSectionEx` (2 callers): `0x43e000, 0x46a665`
- `KERNEL32.dll!ExitThread` (2 callers): `0x4925a6, 0x492660`
- `KERNEL32.dll!InitializeCriticalSection` (1 callers): `0x413d90`
- `KERNEL32.dll!TerminateThread` (1 callers): `0x432194`
- `KERNEL32.dll!GetCurrentThreadId` (1 callers): `0x483898`
- `KERNEL32.dll!FreeLibraryAndExitThread` (1 callers): `0x492660`
- `KERNEL32.dll!InitializeCriticalSectionAndSpinCount` (1 callers): `0x4a9a8b`

---

## Process (10 imports, 34 calling fns)

- `KERNEL32.dll!GetCurrentProcess` (8 callers): `0x417f53, 0x41aa4c, 0x41c834, 0x4242c0, 0x432194, 0x46025b, 0x4927b8, 0x495efa`
- `KERNEL32.dll!IsProcessorFeaturePresent` (7 callers): `0x460086, 0x460163, 0x46a131, 0x46a4ae, 0x495efa, 0x49914e, 0x4ad808`
- `KERNEL32.dll!TerminateProcess` (4 callers): `0x4242c0, 0x46025b, 0x4927b8, 0x495efa`
- `KERNEL32.dll!OpenProcess` (4 callers): `0x424350, 0x424526, 0x432194, 0x432876`
- `KERNEL32.dll!GetCurrentProcessId` (3 callers): `0x41cc36, 0x431f56, 0x483898`
- `KERNEL32.dll!GetProcessHeap` (3 callers): `0x4315bf, 0x43173b, 0x4a0de6`
- `ADVAPI32.dll!OpenProcessToken` (2 callers): `0x41aa4c, 0x41c834`
- `KERNEL32.dll!IsWow64Process2` (1 callers): `0x417f53`
- `KERNEL32.dll!GetExitCodeProcess` (1 callers): `0x41ca29`
- `KERNEL32.dll!ExitProcess` (1 callers): `0x4927b8`

---

## Service (11 imports, 24 calling fns)

- `ADVAPI32.dll!CloseServiceHandle` (8 callers): `0x41b106, 0x41eea8, 0x4241e6, 0x42876b, 0x430bc6, 0x430f06, 0x430f7f, 0x4315bf`
- `ADVAPI32.dll!OpenServiceW` (3 callers): `0x430bc6, 0x430f06, 0x431306`
- `ADVAPI32.dll!CreateServiceW` (2 callers): `0x41ed00, 0x428513`
- `ADVAPI32.dll!DeleteService` (2 callers): `0x42876b, 0x431186`
- `ADVAPI32.dll!SetServiceStatus` (2 callers): `0x42b656, 0x42c430`
- `ADVAPI32.dll!QueryServiceObjectSecurity` (2 callers): `0x431306, 0x4315bf`
- `ADVAPI32.dll!ChangeServiceConfig2W` (1 callers): `0x41ee81`
- `ADVAPI32.dll!StartServiceW` (1 callers): `0x428513`
- `ADVAPI32.dll!QueryServiceStatus` (1 callers): `0x430d1c`
- `ADVAPI32.dll!ControlService` (1 callers): `0x431186`
- `ADVAPI32.dll!SetServiceObjectSecurity` (1 callers): `0x43173b`

---

## Registry (9 imports, 24 calling fns)

- `ADVAPI32.dll!RegCloseKey` (8 callers): `0x41f44e, 0x4251e2, 0x428ba4, 0x42c7fc, 0x42d641, 0x42d821, 0x42d9aa, 0x432b6f`
- `ADVAPI32.dll!RegOpenKeyExW` (6 callers): `0x41f44e, 0x4251e2, 0x42d506, 0x42d7d5, 0x42d9aa, 0x432b6f`
- `ADVAPI32.dll!RegCreateKeyExW` (2 callers): `0x428ba4, 0x42c762`
- `ADVAPI32.dll!RegQueryValueExW` (2 callers): `0x42cce9, 0x432b6f`
- `ADVAPI32.dll!RegDeleteKeyW` (2 callers): `0x42d601, 0x42d821`
- `ADVAPI32.dll!RegDeleteValueW` (1 callers): `0x41f44e`
- `ADVAPI32.dll!RegSetValueExW` (1 callers): `0x4251e2`
- `ADVAPI32.dll!RegisterServiceCtrlHandlerExW` (1 callers): `0x42b656`
- `ADVAPI32.dll!RegGetValueW` (1 callers): `0x432b6f`

---

## Crypto (9 imports, 17 calling fns)

- `ADVAPI32.dll!CryptAcquireContextW` (3 callers): `0x461dd0, 0x465223, 0x465560`
- `ADVAPI32.dll!CryptReleaseContext` (3 callers): `0x461dd0, 0x465223, 0x4655c0`
- `ADVAPI32.dll!CryptCreateHash` (2 callers): `0x465223, 0x465560`
- `ADVAPI32.dll!CryptDestroyHash` (2 callers): `0x465223, 0x4655c0`
- `ADVAPI32.dll!CryptGetHashParam` (2 callers): `0x465223, 0x4655c0`
- `ADVAPI32.dll!CryptHashData` (2 callers): `0x465223, 0x4655a0`
- `ADVAPI32.dll!CryptGenRandom` (1 callers): `0x461dd0`
- `CRYPT32.dll!CryptStringToBinaryW` (1 callers): `0x4639dc`
- `CRYPT32.dll!CryptDecodeObjectEx` (1 callers): `0x480d8c`

---

## Wait/Event (6 imports, 16 calling fns)

- `KERNEL32.dll!WaitForSingleObject` (5 callers): `0x413d70, 0x413ea0, 0x41ca29, 0x423d36, 0x432194`
- `KERNEL32.dll!CreateEventW` (3 callers): `0x413d14, 0x424385, 0x424423`
- `KERNEL32.dll!SetEvent` (3 callers): `0x413d50, 0x424507, 0x424c62`
- `KERNEL32.dll!WaitForMultipleObjects` (3 callers): `0x424526, 0x42541b, 0x425498`
- `KERNEL32.dll!ResetEvent` (1 callers): `0x413d60`
- `KERNEL32.dll!WaitForSingleObjectEx` (1 callers): `0x4618b3`

---

## Memory (5 imports, 9 calling fns)

- `KERNEL32.dll!HeapAlloc` (3 callers): `0x4315bf, 0x49ece2, 0x4a08f2`
- `KERNEL32.dll!HeapFree` (2 callers): `0x43173b, 0x49ec92`
- `KERNEL32.dll!VirtualProtect` (2 callers): `0x49f5c2, 0x49fb5d`
- `KERNEL32.dll!HeapReAlloc` (1 callers): `0x4a9153`
- `KERNEL32.dll!HeapSize` (1 callers): `0x4abb42`

---

## Time (5 imports, 5 calling fns)

- `KERNEL32.dll!GetSystemTime` (1 callers): `0x416c76`
- `KERNEL32.dll!GetTickCount` (1 callers): `0x453f93`
- `KERNEL32.dll!SystemTimeToTzSpecificLocalTime` (1 callers): `0x4975bc`
- `KERNEL32.dll!GetTimeFormatW` (1 callers): `0x49f7cb`
- `KERNEL32.dll!GetTimeZoneInformation` (1 callers): `0x4a00e8`

---

## Other / uncategorized (72)

- `ADVAPI32.dll!BuildExplicitAccessWithNameW`
- `ADVAPI32.dll!GetSecurityDescriptorDacl`
- `ADVAPI32.dll!GetTokenInformation`
- `ADVAPI32.dll!InitializeSecurityDescriptor`
- `ADVAPI32.dll!LookupAccountSidW`
- `ADVAPI32.dll!OpenSCManagerW`
- `ADVAPI32.dll!SetEntriesInAclW`
- `ADVAPI32.dll!SetSecurityDescriptorDacl`
- `CRYPT32.dll!CertCloseStore`
- `CRYPT32.dll!CertCreateCertificateChainEngine`
- `CRYPT32.dll!CertEnumCertificatesInStore`
- `CRYPT32.dll!CertFindCertificateInStore`
- `CRYPT32.dll!CertFindExtension`
- `CRYPT32.dll!CertFreeCertificateContext`
- `CRYPT32.dll!CertGetCertificateChain`
- `CRYPT32.dll!CertOpenStore`
- `KERNEL32.dll!AcquireSRWLockExclusive`
- `KERNEL32.dll!CloseHandle`
- `KERNEL32.dll!CreateDirectoryW`
- `KERNEL32.dll!DecodePointer`
- `KERNEL32.dll!DuplicateHandle`
- `KERNEL32.dll!EncodePointer`
- `KERNEL32.dll!FindClose`
- `KERNEL32.dll!GetACP`
- `KERNEL32.dll!GetCPInfo`
- `KERNEL32.dll!GetCommandLineA`
- `KERNEL32.dll!GetCommandLineW`
- `KERNEL32.dll!GetConsoleMode`
- `KERNEL32.dll!GetConsoleOutputCP`
- `KERNEL32.dll!GetCurrentDirectoryW`
- `KERNEL32.dll!GetDateFormatW`
- `KERNEL32.dll!GetDriveTypeW`
- `KERNEL32.dll!GetEnvironmentVariableA`
- `KERNEL32.dll!GetFullPathNameW`
- `KERNEL32.dll!GetOEMCP`
- `KERNEL32.dll!GetStartupInfoW`
- `KERNEL32.dll!GetStdHandle`
- `KERNEL32.dll!GetSystemDirectoryW`
- `KERNEL32.dll!GetTempPathW`
- `KERNEL32.dll!GetUserDefaultLCID`
- `KERNEL32.dll!GlobalFree`
- `KERNEL32.dll!InitializeSListHead`
- `KERNEL32.dll!IsValidCodePage`
- `KERNEL32.dll!LocalAlloc`
- `KERNEL32.dll!LocalFree`
- `KERNEL32.dll!PeekNamedPipe`
- `KERNEL32.dll!QueryDosDeviceW`
- `KERNEL32.dll!QueryPerformanceCounter`
- `KERNEL32.dll!QueryPerformanceFrequency`
- `KERNEL32.dll!RaiseException`
- `KERNEL32.dll!ReadConsoleW`
- `KERNEL32.dll!ReleaseSRWLockExclusive`
- `KERNEL32.dll!RemoveDirectoryW`
- `KERNEL32.dll!RtlUnwind`
- `KERNEL32.dll!SetEnvironmentVariableW`
- `KERNEL32.dll!SetStdHandle`
- `KERNEL32.dll!SetUnhandledExceptionFilter`
- `KERNEL32.dll!Sleep`
- `KERNEL32.dll!SleepConditionVariableSRW`
- `KERNEL32.dll!SleepEx`
- `KERNEL32.dll!TlsFree`
- `KERNEL32.dll!TlsGetValue`
- `KERNEL32.dll!TlsSetValue`
- `KERNEL32.dll!UnhandledExceptionFilter`
- `KERNEL32.dll!VerSetConditionMask`
- `KERNEL32.dll!VerifyVersionInfoW`
- `KERNEL32.dll!WakeAllConditionVariable`
- `KERNEL32.dll!WriteConsoleW`
- `SHELL32.dll!SHFileOperationW`
- `SHELL32.dll!SHGetFolderPathW`
- `SHELL32.dll!ShellExecuteExW`
- `ole32.dll!CoTaskMemFree`
