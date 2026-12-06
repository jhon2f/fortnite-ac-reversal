# EAC Imports — Categorized by Capability

Generated: 2026-11-23 13:53:57

Every imported function per PE classified by capability category.

## Per-PE capability matrix (import counts)

| binary | file-io | process | thread | memory | registry | crypto | network | debug | gui | time | string | module | ipc | tpm | misc | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| driver | · | · | · | · | · | · | · | · | · | · | · | · | · | · | 1 | **1** |
| bdll | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | **0** |
| adll | 1 | 2 | 1 | 2 | · | · | · | 1 | · | 3 | · | 2 | 6 | · | 13 | **31** |
| eossdk | 13 | 7 | 9 | 4 | 5 | 27 | 32 | 3 | 5 | 17 | 5 | 9 | 12 | · | 393 | **536** |
| launcher | 13 | 7 | 3 | 6 | 3 | 18 | 19 | 3 | 26 | 13 | 3 | 10 | 8 | · | 289 | **419** |
| svc | 12 | 8 | 2 | 4 | 6 | 20 | 17 | 1 | · | 11 | 2 | 11 | 6 | 6 | 142 | **245** |

## driver — 1 imports

### misc (1)

| dll | import |
|---|---|
| `FLTMGR.SYS` | `FltRegisterFilter` |

## bdll — 0 imports

## adll — 31 imports

### debug (1)

| dll | import |
|---|---|
| `KERNEL32.dll` | `OutputDebugStringA` |

### file-io (1)

| dll | import |
|---|---|
| `KERNEL32.dll` | `DeleteFileW` |

### ipc (6)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateEventW` |
| `KERNEL32.dll` | `MapViewOfFile` |
| `KERNEL32.dll` | `OpenEventW` |
| `KERNEL32.dll` | `OpenFileMappingW` |
| `KERNEL32.dll` | `SetEvent` |
| `KERNEL32.dll` | `UnmapViewOfFile` |

### memory (2)

| dll | import |
|---|---|
| `KERNEL32.dll` | `HeapAlloc` |
| `KERNEL32.dll` | `HeapFree` |

### misc (13)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CloseHandle` |
| `KERNEL32.dll` | `GetExitCodeProcess` |
| `KERNEL32.dll` | `GetLastError` |
| `KERNEL32.dll` | `GetLocaleInfoW` |
| `KERNEL32.dll` | `GetTempPathW` |
| `KERNEL32.dll` | `SetEnvironmentVariableW` |
| `ADVAPI32.dll` | `CloseServiceHandle` |
| `ADVAPI32.dll` | `ControlService` |
| `ADVAPI32.dll` | `OpenSCManagerW` |
| `ADVAPI32.dll` | `OpenServiceW` |
| `ADVAPI32.dll` | `QueryServiceConfigW` |
| `ADVAPI32.dll` | `QueryServiceStatus` |
| `ADVAPI32.dll` | `StartServiceW` |

### module (2)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetModuleHandleW` |
| `KERNEL32.dll` | `LoadLibraryW` |

### process (2)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetProcessHeap` |
| `KERNEL32.dll` | `OpenProcess` |

### thread (1)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateThread` |

### time (3)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetSystemTimeAsFileTime` |
| `KERNEL32.dll` | `WaitForSingleObject` |
| `KERNEL32.dll` | `WaitForSingleObjectEx` |

## eossdk — 536 imports

### crypto (27)

| dll | import |
|---|---|
| `WS2_32.dll` | `ioctlsocket` |
| `KERNEL32.dll` | `TlsAlloc` |
| `KERNEL32.dll` | `TlsFree` |
| `KERNEL32.dll` | `ReleaseSRWLockShared` |
| `KERNEL32.dll` | `TlsGetValue` |
| `KERNEL32.dll` | `TlsSetValue` |
| `KERNEL32.dll` | `AcquireSRWLockShared` |
| `ADVAPI32.dll` | `CryptAcquireContextW` |
| `ADVAPI32.dll` | `CryptExportKey` |
| `ADVAPI32.dll` | `CryptEncrypt` |
| `ADVAPI32.dll` | `CryptImportKey` |
| `ADVAPI32.dll` | `CryptHashData` |
| `ADVAPI32.dll` | `CryptAcquireContextA` |
| `ADVAPI32.dll` | `CryptSignHashW` |
| `ADVAPI32.dll` | `CryptCreateHash` |
| `ADVAPI32.dll` | `CryptDecrypt` |
| `IPHLPAPI.DLL` | `GetAdaptersAddresses` |
| `CRYPT32.dll` | `CertFreeCertificateChain` |
| `CRYPT32.dll` | `CertFreeCertificateChainEngine` |
| `CRYPT32.dll` | `CertOpenSystemStoreW` |
| `CRYPT32.dll` | `CertOpenStore` |
| `CRYPT32.dll` | `CertFindCertificateInStore` |
| `CRYPT32.dll` | `CertFreeCertificateContext` |
| `CRYPT32.dll` | `CryptStringToBinaryA` |
| `CRYPT32.dll` | `CertFindExtension` |
| `CRYPT32.dll` | `CertCreateCertificateChainEngine` |
| `bcrypt.dll` | `BCryptGenRandom` |

### debug (3)

| dll | import |
|---|---|
| `KERNEL32.dll` | `OutputDebugStringW` |
| `KERNEL32.dll` | `DebugBreak` |
| `KERNEL32.dll` | `OutputDebugStringA` |

### file-io (13)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateFileW` |
| `KERNEL32.dll` | `GetFileAttributesW` |
| `KERNEL32.dll` | `SetFilePointer` |
| `KERNEL32.dll` | `FlushFileBuffers` |
| `KERNEL32.dll` | `GetFileAttributesExW` |
| `KERNEL32.dll` | `DeleteFileW` |
| `KERNEL32.dll` | `MoveFileW` |
| `KERNEL32.dll` | `CreateFileMappingW` |
| `KERNEL32.dll` | `WriteFile` |
| `KERNEL32.dll` | `ReadFile` |
| `KERNEL32.dll` | `MoveFileExA` |
| `KERNEL32.dll` | `CreateFileA` |
| `KERNEL32.dll` | `SetFilePointerEx` |

### gui (5)

| dll | import |
|---|---|
| `USER32.dll` | `GetWindowRect` |
| `USER32.dll` | `DialogBoxParamW` |
| `USER32.dll` | `MessageBoxW` |
| `USER32.dll` | `DispatchMessageW` |
| `USER32.dll` | `TranslateMessage` |

### ipc (12)

| dll | import |
|---|---|
| `WS2_32.dll` | `WSAResetEvent` |
| `WS2_32.dll` | `WSASetEvent` |
| `WS2_32.dll` | `WSACreateEvent` |
| `WINMM.dll` | `timeSetEvent` |
| `KERNEL32.dll` | `CreateEventW` |
| `KERNEL32.dll` | `ResetEvent` |
| `KERNEL32.dll` | `MapViewOfFile` |
| `KERNEL32.dll` | `UnmapViewOfFile` |
| `KERNEL32.dll` | `CreateFileMappingW` |
| `KERNEL32.dll` | `SetEvent` |
| `KERNEL32.dll` | `ReleaseSemaphore` |
| `KERNEL32.dll` | `CreateSemaphoreA` |

### memory (4)

| dll | import |
|---|---|
| `KERNEL32.dll` | `VirtualProtect` |
| `KERNEL32.dll` | `VirtualAlloc` |
| `KERNEL32.dll` | `VirtualFree` |
| `KERNEL32.dll` | `VirtualQuery` |

### misc (393)

| dll | import |
|---|---|
| `WS2_32.dll` | `inet_pton` |
| `WS2_32.dll` | `getpeername` |
| `WS2_32.dll` | `getsockname` |
| `WS2_32.dll` | `ntohs` |
| `WS2_32.dll` | `getsockopt` |
| `WS2_32.dll` | `htonl` |
| `WS2_32.dll` | `htons` |
| `WS2_32.dll` | `shutdown` |
| `WS2_32.dll` | `getnameinfo` |
| `WS2_32.dll` | `setsockopt` |
| `WS2_32.dll` | `inet_addr` |
| `WS2_32.dll` | `getprotobyname` |
| `WS2_32.dll` | `ntohl` |
| `WS2_32.dll` | `select` |
| `WS2_32.dll` | `inet_ntop` |
| `WINMM.dll` | `timeEndPeriod` |
| `WINMM.dll` | `timeGetTime` |
| `WINMM.dll` | `timeKillEvent` |
| `KERNEL32.dll` | `SetLastError` |
| `KERNEL32.dll` | `GetCommandLineW` |
| `KERNEL32.dll` | `GetFullPathNameW` |
| `KERNEL32.dll` | `LocalFree` |
| `KERNEL32.dll` | `HeapSetInformation` |
| `KERNEL32.dll` | `SetHandleInformation` |
| `KERNEL32.dll` | `RaiseException` |
| `KERNEL32.dll` | `GetFileSizeEx` |
| `KERNEL32.dll` | `FileTimeToSystemTime` |
| `KERNEL32.dll` | `SystemTimeToFileTime` |
| `KERNEL32.dll` | `ReOpenFile` |
| `KERNEL32.dll` | `SetEndOfFile` |
| `KERNEL32.dll` | `SetFileAttributesW` |
| `KERNEL32.dll` | `SetFileTime` |
| `KERNEL32.dll` | `GetFinalPathNameByHandleW` |
| `KERNEL32.dll` | `CreateDirectoryW` |
| `KERNEL32.dll` | `RemoveDirectoryW` |
| `KERNEL32.dll` | `FindFirstFileW` |
| `KERNEL32.dll` | `FindNextFileW` |
| `KERNEL32.dll` | `FindClose` |
| `KERNEL32.dll` | `GlobalMemoryStatusEx` |
| `KERNEL32.dll` | `GetSystemInfo` |
| `KERNEL32.dll` | `VerSetConditionMask` |
| `KERNEL32.dll` | `VerifyVersionInfoW` |
| `KERNEL32.dll` | `GetNativeSystemInfo` |
| `KERNEL32.dll` | `GetVersionExW` |
| `KERNEL32.dll` | `GetEnvironmentVariableW` |
| `KERNEL32.dll` | `SetEnvironmentVariableW` |
| `KERNEL32.dll` | `GetCurrentThread` |
| `KERNEL32.dll` | `GetLogicalProcessorInformationEx` |
| `KERNEL32.dll` | `GetOverlappedResult` |
| `KERNEL32.dll` | `CreateToolhelp32Snapshot` |
| `KERNEL32.dll` | `Process32FirstW` |
| `KERNEL32.dll` | `Process32NextW` |
| `KERNEL32.dll` | `GetStdHandle` |
| `KERNEL32.dll` | `GetCurrentDirectoryW` |
| `KERNEL32.dll` | `GetTempPathW` |
| `KERNEL32.dll` | `GetLongPathNameW` |
| `KERNEL32.dll` | `SwitchToThread` |
| `KERNEL32.dll` | `PeekNamedPipe` |
| `KERNEL32.dll` | `TryEnterCriticalSection` |
| `KERNEL32.dll` | `FormatMessageA` |

_(…+333 more)_

### module (9)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetModuleFileNameW` |
| `KERNEL32.dll` | `LoadLibraryW` |
| `KERNEL32.dll` | `GetProcAddress` |
| `KERNEL32.dll` | `GetModuleHandleW` |
| `KERNEL32.dll` | `GetModuleHandleExW` |
| `KERNEL32.dll` | `FreeLibrary` |
| `KERNEL32.dll` | `GetModuleHandleA` |
| `KERNEL32.dll` | `LoadLibraryA` |
| `KERNEL32.dll` | `LoadLibraryExA` |

### network (32)

| dll | import |
|---|---|
| `WS2_32.dll` | `listen` |
| `WS2_32.dll` | `getaddrinfo` |
| `WS2_32.dll` | `WSAStartup` |
| `WS2_32.dll` | `send` |
| `WS2_32.dll` | `socket` |
| `WS2_32.dll` | `connect` |
| `WS2_32.dll` | `gethostname` |
| `WS2_32.dll` | `recvfrom` |
| `WS2_32.dll` | `recv` |
| `WS2_32.dll` | `sendto` |
| `WS2_32.dll` | `ioctlsocket` |
| `WS2_32.dll` | `WSAWaitForMultipleEvents` |
| `WS2_32.dll` | `WSAEventSelect` |
| `WS2_32.dll` | `WSAResetEvent` |
| `WS2_32.dll` | `WSAEnumNetworkEvents` |
| `WS2_32.dll` | `WSASetEvent` |
| `WS2_32.dll` | `WSASetLastError` |
| `WS2_32.dll` | `gethostbyname` |
| `WS2_32.dll` | `__WSAFDIsSet` |
| `WS2_32.dll` | `WSAAddressToStringW` |
| `WS2_32.dll` | `WSAStringToAddressW` |
| `WS2_32.dll` | `closesocket` |
| `WS2_32.dll` | `WSAIoctl` |
| `WS2_32.dll` | `bind` |
| `WS2_32.dll` | `WSACloseEvent` |
| `WS2_32.dll` | `WSAGetLastError` |
| `WS2_32.dll` | `WSACleanup` |
| `WS2_32.dll` | `freeaddrinfo` |
| `WS2_32.dll` | `WSACreateEvent` |
| `WS2_32.dll` | `accept` |
| `WINHTTP.dll` | `WinHttpGetIEProxyConfigForCurrentUser` |
| `WINHTTP.dll` | `WinHttpGetDefaultProxyConfiguration` |

### process (7)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetCurrentProcessId` |
| `KERNEL32.dll` | `GetCurrentProcess` |
| `KERNEL32.dll` | `K32GetProcessMemoryInfo` |
| `KERNEL32.dll` | `CreateProcessW` |
| `KERNEL32.dll` | `GetProcessTimes` |
| `USER32.dll` | `GetProcessWindowStation` |
| `ADVAPI32.dll` | `OpenProcessToken` |

### registry (5)

| dll | import |
|---|---|
| `ADVAPI32.dll` | `RegOpenKeyExW` |
| `ADVAPI32.dll` | `RegCloseKey` |
| `ADVAPI32.dll` | `RegSetValueExW` |
| `ADVAPI32.dll` | `RegCreateKeyExW` |
| `ADVAPI32.dll` | `RegQueryValueExW` |

### string (5)

| dll | import |
|---|---|
| `KERNEL32.dll` | `WideCharToMultiByte` |
| `KERNEL32.dll` | `MultiByteToWideChar` |
| `api-ms-win-crt-string-l1-1-0.dll` | `strlen` |
| `api-ms-win-crt-string-l1-1-0.dll` | `strcpy` |
| `api-ms-win-crt-stdio-l1-1-0.dll` | `__stdio_common_vsprintf` |

### thread (9)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateThread` |
| `KERNEL32.dll` | `SetThreadErrorMode` |
| `KERNEL32.dll` | `SetThreadAffinityMask` |
| `KERNEL32.dll` | `SetThreadPriority` |
| `KERNEL32.dll` | `SuspendThread` |
| `KERNEL32.dll` | `ResumeThread` |
| `KERNEL32.dll` | `OpenThread` |
| `KERNEL32.dll` | `GetThreadId` |
| `KERNEL32.dll` | `GetThreadGroupAffinity` |

### time (17)

| dll | import |
|---|---|
| `WINMM.dll` | `timeBeginPeriod` |
| `KERNEL32.dll` | `WaitForSingleObject` |
| `KERNEL32.dll` | `QueryPerformanceFrequency` |
| `KERNEL32.dll` | `Sleep` |
| `KERNEL32.dll` | `GetLocalTime` |
| `KERNEL32.dll` | `GetSystemTime` |
| `KERNEL32.dll` | `GetSystemTimeAsFileTime` |
| `KERNEL32.dll` | `WaitForMultipleObjects` |
| `KERNEL32.dll` | `SleepConditionVariableSRW` |
| `KERNEL32.dll` | `GetTickCount` |
| `KERNEL32.dll` | `WaitForSingleObjectEx` |
| `KERNEL32.dll` | `SleepEx` |
| `KERNEL32.dll` | `SleepConditionVariableCS` |
| `KERNEL32.dll` | `QueryPerformanceCounter` |
| `USER32.dll` | `SetTimer` |
| `USER32.dll` | `KillTimer` |
| `USER32.dll` | `MsgWaitForMultipleObjectsEx` |

## launcher — 419 imports

### crypto (18)

| dll | import |
|---|---|
| `KERNEL32.dll` | `TlsAlloc` |
| `KERNEL32.dll` | `TlsFree` |
| `KERNEL32.dll` | `TlsGetValue` |
| `KERNEL32.dll` | `TlsSetValue` |
| `ADVAPI32.dll` | `CryptAcquireContextW` |
| `ADVAPI32.dll` | `CryptCreateHash` |
| `ADVAPI32.dll` | `CryptHashData` |
| `CRYPT32.dll` | `CertCreateCertificateChainEngine` |
| `CRYPT32.dll` | `CertFindCertificateInStore` |
| `CRYPT32.dll` | `CertFindExtension` |
| `CRYPT32.dll` | `CertFreeCertificateChain` |
| `CRYPT32.dll` | `CertFreeCertificateChainEngine` |
| `CRYPT32.dll` | `CertFreeCertificateContext` |
| `CRYPT32.dll` | `CertOpenStore` |
| `CRYPT32.dll` | `CertOpenSystemStoreW` |
| `CRYPT32.dll` | `CryptStringToBinaryW` |
| `WS2_32.dll` | `ioctlsocket` |
| `bcrypt.dll` | `BCryptGenRandom` |

### debug (3)

| dll | import |
|---|---|
| `KERNEL32.dll` | `DebugBreak` |
| `KERNEL32.dll` | `IsDebuggerPresent` |
| `KERNEL32.dll` | `OutputDebugStringW` |

### file-io (13)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateFileA` |
| `KERNEL32.dll` | `CreateFileW` |
| `KERNEL32.dll` | `DeleteFileA` |
| `KERNEL32.dll` | `DeleteFileW` |
| `KERNEL32.dll` | `FlushFileBuffers` |
| `KERNEL32.dll` | `GetFileAttributesExW` |
| `KERNEL32.dll` | `GetFileAttributesW` |
| `KERNEL32.dll` | `MoveFileExA` |
| `KERNEL32.dll` | `MoveFileW` |
| `KERNEL32.dll` | `ReadFile` |
| `KERNEL32.dll` | `SetFilePointer` |
| `KERNEL32.dll` | `SetFilePointerEx` |
| `KERNEL32.dll` | `WriteFile` |

### gui (26)

| dll | import |
|---|---|
| `USER32.dll` | `CreateWindowExA` |
| `USER32.dll` | `CreateWindowExW` |
| `USER32.dll` | `DialogBoxIndirectParamW` |
| `USER32.dll` | `DispatchMessageW` |
| `USER32.dll` | `EnumWindows` |
| `USER32.dll` | `GetDC` |
| `USER32.dll` | `GetWindowLongPtrW` |
| `USER32.dll` | `GetWindowLongW` |
| `USER32.dll` | `GetWindowRect` |
| `USER32.dll` | `GetWindowTextLengthW` |
| `USER32.dll` | `GetWindowTextW` |
| `USER32.dll` | `GetWindowThreadProcessId` |
| `USER32.dll` | `LoadCursorW` |
| `USER32.dll` | `LoadIconW` |
| `USER32.dll` | `MessageBoxA` |
| `USER32.dll` | `MessageBoxW` |
| `USER32.dll` | `PostMessageW` |
| `USER32.dll` | `RegisterClassExA` |
| `USER32.dll` | `RegisterClassExW` |
| `USER32.dll` | `RegisterClassW` |
| `USER32.dll` | `ReleaseDC` |
| `USER32.dll` | `SendMessageW` |
| `USER32.dll` | `ShowWindow` |
| `USER32.dll` | `TranslateMessage` |
| `USER32.dll` | `UnregisterClassA` |
| `USER32.dll` | `UnregisterClassW` |

### ipc (8)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateEventA` |
| `KERNEL32.dll` | `CreateEventW` |
| `KERNEL32.dll` | `CreateSemaphoreA` |
| `KERNEL32.dll` | `CreateSemaphoreW` |
| `KERNEL32.dll` | `DeviceIoControl` |
| `KERNEL32.dll` | `ReleaseSemaphore` |
| `KERNEL32.dll` | `ResetEvent` |
| `KERNEL32.dll` | `SetEvent` |

### memory (6)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GlobalAlloc` |
| `KERNEL32.dll` | `HeapAlloc` |
| `KERNEL32.dll` | `HeapFree` |
| `KERNEL32.dll` | `VirtualAlloc` |
| `KERNEL32.dll` | `VirtualFree` |
| `KERNEL32.dll` | `VirtualProtect` |

### misc (289)

| dll | import |
|---|---|
| `KERNEL32.dll` | `AcquireSRWLockExclusive` |
| `KERNEL32.dll` | `CancelIo` |
| `KERNEL32.dll` | `CloseHandle` |
| `KERNEL32.dll` | `CompareStringA` |
| `KERNEL32.dll` | `CompareStringEx` |
| `KERNEL32.dll` | `CompareStringW` |
| `KERNEL32.dll` | `CreateDirectoryW` |
| `KERNEL32.dll` | `CreateToolhelp32Snapshot` |
| `KERNEL32.dll` | `DecodePointer` |
| `KERNEL32.dll` | `DeleteCriticalSection` |
| `KERNEL32.dll` | `DuplicateHandle` |
| `KERNEL32.dll` | `EncodePointer` |
| `KERNEL32.dll` | `EnterCriticalSection` |
| `KERNEL32.dll` | `EnumSystemLocalesW` |
| `KERNEL32.dll` | `ExitProcess` |
| `KERNEL32.dll` | `ExitThread` |
| `KERNEL32.dll` | `FileTimeToSystemTime` |
| `KERNEL32.dll` | `FindClose` |
| `KERNEL32.dll` | `FindFirstFileExW` |
| `KERNEL32.dll` | `FindFirstFileW` |
| `KERNEL32.dll` | `FindNextFileW` |
| `KERNEL32.dll` | `FlsAlloc` |
| `KERNEL32.dll` | `FlsFree` |
| `KERNEL32.dll` | `FlsGetValue` |
| `KERNEL32.dll` | `FlsSetValue` |
| `KERNEL32.dll` | `FormatMessageA` |
| `KERNEL32.dll` | `FormatMessageW` |
| `KERNEL32.dll` | `FreeEnvironmentStringsW` |
| `KERNEL32.dll` | `GetACP` |
| `KERNEL32.dll` | `GetBinaryTypeW` |
| `KERNEL32.dll` | `GetCPInfo` |
| `KERNEL32.dll` | `GetCommandLineA` |
| `KERNEL32.dll` | `GetCommandLineW` |
| `KERNEL32.dll` | `GetConsoleMode` |
| `KERNEL32.dll` | `GetConsoleOutputCP` |
| `KERNEL32.dll` | `GetCurrentDirectoryW` |
| `KERNEL32.dll` | `GetCurrentThread` |
| `KERNEL32.dll` | `GetCurrentThreadId` |
| `KERNEL32.dll` | `GetDateFormatW` |
| `KERNEL32.dll` | `GetDriveTypeW` |
| `KERNEL32.dll` | `GetEnvironmentStringsW` |
| `KERNEL32.dll` | `GetEnvironmentVariableA` |
| `KERNEL32.dll` | `GetEnvironmentVariableW` |
| `KERNEL32.dll` | `GetExitCodeProcess` |
| `KERNEL32.dll` | `GetFileInformationByHandle` |
| `KERNEL32.dll` | `GetFileSizeEx` |
| `KERNEL32.dll` | `GetFileTime` |
| `KERNEL32.dll` | `GetFileType` |
| `KERNEL32.dll` | `GetFullPathNameW` |
| `KERNEL32.dll` | `GetLastError` |
| `KERNEL32.dll` | `GetLocaleInfoA` |
| `KERNEL32.dll` | `GetLocaleInfoW` |
| `KERNEL32.dll` | `GetOEMCP` |
| `KERNEL32.dll` | `GetOverlappedResult` |
| `KERNEL32.dll` | `GetStartupInfoW` |
| `KERNEL32.dll` | `GetStdHandle` |
| `KERNEL32.dll` | `GetStringTypeW` |
| `KERNEL32.dll` | `GetSystemDirectoryW` |
| `KERNEL32.dll` | `GetSystemInfo` |
| `KERNEL32.dll` | `GetTimeFormatW` |

_(…+229 more)_

### module (10)

| dll | import |
|---|---|
| `KERNEL32.dll` | `FreeLibrary` |
| `KERNEL32.dll` | `FreeLibraryAndExitThread` |
| `KERNEL32.dll` | `GetModuleFileNameW` |
| `KERNEL32.dll` | `GetModuleHandleA` |
| `KERNEL32.dll` | `GetModuleHandleExW` |
| `KERNEL32.dll` | `GetModuleHandleW` |
| `KERNEL32.dll` | `GetProcAddress` |
| `KERNEL32.dll` | `LoadLibraryA` |
| `KERNEL32.dll` | `LoadLibraryExW` |
| `KERNEL32.dll` | `LoadLibraryW` |

### network (19)

| dll | import |
|---|---|
| `SHELL32.dll` | `DragAcceptFiles` |
| `USER32.dll` | `SendMessageW` |
| `WS2_32.dll` | `WSACleanup` |
| `WS2_32.dll` | `WSAGetLastError` |
| `WS2_32.dll` | `WSAIoctl` |
| `WS2_32.dll` | `WSASetLastError` |
| `WS2_32.dll` | `WSAStartup` |
| `WS2_32.dll` | `__WSAFDIsSet` |
| `WS2_32.dll` | `accept` |
| `WS2_32.dll` | `bind` |
| `WS2_32.dll` | `closesocket` |
| `WS2_32.dll` | `connect` |
| `WS2_32.dll` | `freeaddrinfo` |
| `WS2_32.dll` | `getaddrinfo` |
| `WS2_32.dll` | `ioctlsocket` |
| `WS2_32.dll` | `listen` |
| `WS2_32.dll` | `recv` |
| `WS2_32.dll` | `send` |
| `WS2_32.dll` | `socket` |

### process (7)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateProcessW` |
| `KERNEL32.dll` | `GetCurrentProcess` |
| `KERNEL32.dll` | `GetCurrentProcessId` |
| `KERNEL32.dll` | `GetProcessHeap` |
| `KERNEL32.dll` | `OpenProcess` |
| `KERNEL32.dll` | `TerminateProcess` |
| `USER32.dll` | `GetProcessWindowStation` |

### registry (3)

| dll | import |
|---|---|
| `ADVAPI32.dll` | `RegCloseKey` |
| `ADVAPI32.dll` | `RegOpenKeyExW` |
| `ADVAPI32.dll` | `RegQueryValueExW` |

### string (3)

| dll | import |
|---|---|
| `KERNEL32.dll` | `MultiByteToWideChar` |
| `KERNEL32.dll` | `WideCharToMultiByte` |
| `KERNEL32.dll` | `lstrlenA` |

### thread (3)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateThread` |
| `KERNEL32.dll` | `SetThreadExecutionState` |
| `KERNEL32.dll` | `SetThreadPriority` |

### time (13)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetSystemTime` |
| `KERNEL32.dll` | `GetSystemTimeAsFileTime` |
| `KERNEL32.dll` | `GetTickCount` |
| `KERNEL32.dll` | `QueryPerformanceCounter` |
| `KERNEL32.dll` | `QueryPerformanceFrequency` |
| `KERNEL32.dll` | `Sleep` |
| `KERNEL32.dll` | `SleepConditionVariableSRW` |
| `KERNEL32.dll` | `SleepEx` |
| `KERNEL32.dll` | `WaitForSingleObject` |
| `KERNEL32.dll` | `WaitForSingleObjectEx` |
| `USER32.dll` | `KillTimer` |
| `USER32.dll` | `SetTimer` |
| `WINMM.dll` | `timeBeginPeriod` |

## svc — 245 imports

### crypto (20)

| dll | import |
|---|---|
| `KERNEL32.dll` | `TlsAlloc` |
| `KERNEL32.dll` | `TlsFree` |
| `KERNEL32.dll` | `TlsGetValue` |
| `KERNEL32.dll` | `TlsSetValue` |
| `ADVAPI32.dll` | `CryptAcquireContextW` |
| `ADVAPI32.dll` | `CryptCreateHash` |
| `ADVAPI32.dll` | `CryptHashData` |
| `ncrypt.dll` | `NCryptExportKey` |
| `ncrypt.dll` | `NCryptFreeObject` |
| `ncrypt.dll` | `NCryptImportKey` |
| `ncrypt.dll` | `NCryptOpenStorageProvider` |
| `WS2_32.dll` | `ioctlsocket` |
| `CRYPT32.dll` | `CertCreateCertificateChainEngine` |
| `CRYPT32.dll` | `CertFindCertificateInStore` |
| `CRYPT32.dll` | `CertFindExtension` |
| `CRYPT32.dll` | `CertFreeCertificateChain` |
| `CRYPT32.dll` | `CertFreeCertificateChainEngine` |
| `CRYPT32.dll` | `CertFreeCertificateContext` |
| `CRYPT32.dll` | `CertOpenStore` |
| `CRYPT32.dll` | `CryptStringToBinaryW` |

### debug (1)

| dll | import |
|---|---|
| `KERNEL32.dll` | `IsDebuggerPresent` |

### file-io (12)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateFileMappingW` |
| `KERNEL32.dll` | `CreateFileW` |
| `KERNEL32.dll` | `DeleteFileW` |
| `KERNEL32.dll` | `FlushFileBuffers` |
| `KERNEL32.dll` | `GetFileAttributesExW` |
| `KERNEL32.dll` | `GetFileAttributesW` |
| `KERNEL32.dll` | `MoveFileExA` |
| `KERNEL32.dll` | `MoveFileExW` |
| `KERNEL32.dll` | `MoveFileW` |
| `KERNEL32.dll` | `ReadFile` |
| `KERNEL32.dll` | `SetFilePointerEx` |
| `KERNEL32.dll` | `WriteFile` |

### ipc (6)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateEventW` |
| `KERNEL32.dll` | `CreateFileMappingW` |
| `KERNEL32.dll` | `MapViewOfFile` |
| `KERNEL32.dll` | `ResetEvent` |
| `KERNEL32.dll` | `SetEvent` |
| `KERNEL32.dll` | `UnmapViewOfFile` |

### memory (4)

| dll | import |
|---|---|
| `KERNEL32.dll` | `HeapAlloc` |
| `KERNEL32.dll` | `HeapFree` |
| `KERNEL32.dll` | `LocalAlloc` |
| `KERNEL32.dll` | `VirtualProtect` |

### misc (142)

| dll | import |
|---|---|
| `KERNEL32.dll` | `AcquireSRWLockExclusive` |
| `KERNEL32.dll` | `CloseHandle` |
| `KERNEL32.dll` | `CompareStringEx` |
| `KERNEL32.dll` | `CompareStringW` |
| `KERNEL32.dll` | `CreateDirectoryW` |
| `KERNEL32.dll` | `DecodePointer` |
| `KERNEL32.dll` | `DeleteCriticalSection` |
| `KERNEL32.dll` | `DuplicateHandle` |
| `KERNEL32.dll` | `EncodePointer` |
| `KERNEL32.dll` | `EnterCriticalSection` |
| `KERNEL32.dll` | `EnumSystemLocalesW` |
| `KERNEL32.dll` | `ExitProcess` |
| `KERNEL32.dll` | `ExitThread` |
| `KERNEL32.dll` | `ExpandEnvironmentStringsW` |
| `KERNEL32.dll` | `FileTimeToSystemTime` |
| `KERNEL32.dll` | `FindClose` |
| `KERNEL32.dll` | `FindFirstFileExW` |
| `KERNEL32.dll` | `FindFirstFileW` |
| `KERNEL32.dll` | `FindNextFileW` |
| `KERNEL32.dll` | `FlsAlloc` |
| `KERNEL32.dll` | `FlsFree` |
| `KERNEL32.dll` | `FlsGetValue` |
| `KERNEL32.dll` | `FlsSetValue` |
| `KERNEL32.dll` | `FormatMessageA` |
| `KERNEL32.dll` | `FreeEnvironmentStringsW` |
| `KERNEL32.dll` | `GetACP` |
| `KERNEL32.dll` | `GetCPInfo` |
| `KERNEL32.dll` | `GetCommandLineA` |
| `KERNEL32.dll` | `GetCommandLineW` |
| `KERNEL32.dll` | `GetConsoleMode` |
| `KERNEL32.dll` | `GetConsoleOutputCP` |
| `KERNEL32.dll` | `GetCurrentDirectoryW` |
| `KERNEL32.dll` | `GetCurrentThreadId` |
| `KERNEL32.dll` | `GetDateFormatW` |
| `KERNEL32.dll` | `GetDriveTypeW` |
| `KERNEL32.dll` | `GetEnvironmentStringsW` |
| `KERNEL32.dll` | `GetEnvironmentVariableA` |
| `KERNEL32.dll` | `GetExitCodeProcess` |
| `KERNEL32.dll` | `GetFileInformationByHandle` |
| `KERNEL32.dll` | `GetFileSizeEx` |
| `KERNEL32.dll` | `GetFileTime` |
| `KERNEL32.dll` | `GetFileType` |
| `KERNEL32.dll` | `GetFullPathNameW` |
| `KERNEL32.dll` | `GetLastError` |
| `KERNEL32.dll` | `GetLocaleInfoEx` |
| `KERNEL32.dll` | `GetLocaleInfoW` |
| `KERNEL32.dll` | `GetOEMCP` |
| `KERNEL32.dll` | `GetStartupInfoW` |
| `KERNEL32.dll` | `GetStdHandle` |
| `KERNEL32.dll` | `GetStringTypeW` |
| `KERNEL32.dll` | `GetSystemDirectoryW` |
| `KERNEL32.dll` | `GetTempPathW` |
| `KERNEL32.dll` | `GetTimeFormatW` |
| `KERNEL32.dll` | `GetTimeZoneInformation` |
| `KERNEL32.dll` | `GetUserDefaultLCID` |
| `KERNEL32.dll` | `GlobalFree` |
| `KERNEL32.dll` | `HeapReAlloc` |
| `KERNEL32.dll` | `HeapSize` |
| `KERNEL32.dll` | `InitializeCriticalSection` |
| `KERNEL32.dll` | `InitializeCriticalSectionAndSpinCount` |

_(…+82 more)_

### module (11)

| dll | import |
|---|---|
| `KERNEL32.dll` | `FreeLibrary` |
| `KERNEL32.dll` | `FreeLibraryAndExitThread` |
| `KERNEL32.dll` | `GetModuleFileNameW` |
| `KERNEL32.dll` | `GetModuleHandleA` |
| `KERNEL32.dll` | `GetModuleHandleExW` |
| `KERNEL32.dll` | `GetModuleHandleW` |
| `KERNEL32.dll` | `GetProcAddress` |
| `KERNEL32.dll` | `K32GetModuleFileNameExW` |
| `KERNEL32.dll` | `LoadLibraryA` |
| `KERNEL32.dll` | `LoadLibraryExW` |
| `KERNEL32.dll` | `LoadLibraryW` |

### network (17)

| dll | import |
|---|---|
| `WS2_32.dll` | `WSACleanup` |
| `WS2_32.dll` | `WSAGetLastError` |
| `WS2_32.dll` | `WSAIoctl` |
| `WS2_32.dll` | `WSASetLastError` |
| `WS2_32.dll` | `WSAStartup` |
| `WS2_32.dll` | `__WSAFDIsSet` |
| `WS2_32.dll` | `accept` |
| `WS2_32.dll` | `bind` |
| `WS2_32.dll` | `closesocket` |
| `WS2_32.dll` | `connect` |
| `WS2_32.dll` | `freeaddrinfo` |
| `WS2_32.dll` | `getaddrinfo` |
| `WS2_32.dll` | `ioctlsocket` |
| `WS2_32.dll` | `listen` |
| `WS2_32.dll` | `recv` |
| `WS2_32.dll` | `send` |
| `WS2_32.dll` | `socket` |

### process (8)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetCurrentProcess` |
| `KERNEL32.dll` | `GetCurrentProcessId` |
| `KERNEL32.dll` | `GetProcessHeap` |
| `KERNEL32.dll` | `K32EnumProcesses` |
| `KERNEL32.dll` | `K32GetProcessImageFileNameW` |
| `KERNEL32.dll` | `OpenProcess` |
| `KERNEL32.dll` | `TerminateProcess` |
| `ADVAPI32.dll` | `OpenProcessToken` |

### registry (6)

| dll | import |
|---|---|
| `ADVAPI32.dll` | `RegCloseKey` |
| `ADVAPI32.dll` | `RegCreateKeyExW` |
| `ADVAPI32.dll` | `RegDeleteKeyW` |
| `ADVAPI32.dll` | `RegOpenKeyExW` |
| `ADVAPI32.dll` | `RegQueryValueExW` |
| `ADVAPI32.dll` | `RegSetValueExW` |

### string (2)

| dll | import |
|---|---|
| `KERNEL32.dll` | `MultiByteToWideChar` |
| `KERNEL32.dll` | `WideCharToMultiByte` |

### thread (2)

| dll | import |
|---|---|
| `KERNEL32.dll` | `CreateThread` |
| `KERNEL32.dll` | `TerminateThread` |

### time (11)

| dll | import |
|---|---|
| `KERNEL32.dll` | `GetSystemTime` |
| `KERNEL32.dll` | `GetSystemTimeAsFileTime` |
| `KERNEL32.dll` | `GetTickCount` |
| `KERNEL32.dll` | `QueryPerformanceCounter` |
| `KERNEL32.dll` | `QueryPerformanceFrequency` |
| `KERNEL32.dll` | `Sleep` |
| `KERNEL32.dll` | `SleepConditionVariableSRW` |
| `KERNEL32.dll` | `SleepEx` |
| `KERNEL32.dll` | `WaitForMultipleObjects` |
| `KERNEL32.dll` | `WaitForSingleObject` |
| `KERNEL32.dll` | `WaitForSingleObjectEx` |

### tpm (6)

| dll | import |
|---|---|
| `ncrypt.dll` | `NCryptImportKey` |
| `tbs.dll` | `Tbsi_Context_Create` |
| `tbs.dll` | `Tbsi_GetDeviceInfo` |
| `tbs.dll` | `Tbsip_Cancel_Commands` |
| `tbs.dll` | `Tbsip_Context_Close` |
| `tbs.dll` | `Tbsip_Submit_Command` |

